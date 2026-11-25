/* Spreadsheet formula parser and renderers.
   Shared by tools/sheets-formula/ (paste a formula, read it as maths) and
   tools/spreadsheet-explorer/ (read a whole .xlsx and trace its formula chains).
   Extracted from the first of those so there is one parser, not two that drift.
   There is one maths renderer for the same reason: if KaTeX can't be reached,
   both pages show the formula as typed rather than keeping a second renderer
   in step with the first.

   window.Formula:
     tokenize(src)        "=A1+B2" or "A1+B2"  -> token list        (throws on bad input)
     parse(tokens)        token list           -> syntax tree       (throws on bad input)
     L(tree, O)           tree                 -> LaTeX, for KaTeX
     collectKeys(tree)    tree -> ["Inputs!H8", "H167:H178", ...] in formula order
     funcNames(tree)      tree -> ["IF", "SUM", ...], each function named once
     refsOf(tree)         tree -> the cells and ranges it rests on, sheet-aware
     refKey / rangeKey    a ref or range node -> its key string
     strip                unwraps paren nodes
     escT / E             escape for LaTeX \text{} / for HTML

   O (render options): { sub, frac, cases, sigma, mul, alias }
     sub    cell refs as subscripts, J22 -> J(22)
     frac   division as a fraction rather than a/b
     cases  IF / IFS as a cases brace
     sigma  SUM / PRODUCT as Sigma / Pi
     mul    "cdot" or "times"
     alias  { [key]: label } replacing a ref or range with a name
*/
(() => {
/* ---------- tokenizer ---------- */
function tokenize(s){
  s = s.trim(); if (s.startsWith('=')) s = s.slice(1);
  const toks = []; let i = 0;
  const NUM = /^(\d+\.?\d*(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?)/;
  const ID  = /^[A-Za-z_\\$][A-Za-z0-9_.$]*/;
  while (i < s.length){
    const c = s[i], rest = s.slice(i); let m;
    if (/\s/.test(c)) { i++; continue; }
    if (c === '"'){
      let j = i+1, v = '';
      while (j < s.length){ if (s[j]==='"'){ if (s[j+1]==='"'){ v+='"'; j+=2; continue; } break; } v += s[j++]; }
      if (j >= s.length) throw Error('Unclosed string');
      toks.push({t:'str', v}); i = j+1; continue;
    }
    if (c === "'"){
      let j = i+1, v = '';
      while (j < s.length){ if (s[j]==="'"){ if (s[j+1]==="'"){ v+="'"; j+=2; continue; } break; } v += s[j++]; }
      if (s[j+1] !== '!') throw Error("Expected ! after quoted sheet name");
      toks.push({t:'sheet', v}); i = j+2; continue;
    }
    if ((m = rest.match(NUM))){ toks.push({t:'num', v:m[0]}); i += m[0].length; continue; }
    if ((m = rest.match(ID))){
      const v = m[0]; i += v.length;
      if (s[i] === '!'){ toks.push({t:'sheet', v}); i++; continue; }
      toks.push({t:'id', v}); continue;
    }
    const two = rest.slice(0,2);
    if (['<>','<=','>='].includes(two)){ toks.push({t:'op', v:two}); i += 2; continue; }
    if ('+-*/^&%=<>:(),;{}'.includes(c)){ toks.push({t:'op', v:c}); i++; continue; }
    throw Error(`Unexpected character "${c}"`);
  }
  return toks;
}

/* ---------- parser (Sheets precedence) ---------- */
function parse(toks){
  let p = 0;
  const isOp = v => toks[p] && toks[p].t==='op' && toks[p].v===v;
  const next = () => toks[p++];
  const expect = v => { if (!isOp(v)) throw Error(`Expected "${v}"` + (toks[p] ? ` near "${toks[p].v}"` : ' at end')); p++; };
  const level = (ops, sub) => () => {
    let l = sub();
    while (toks[p] && toks[p].t==='op' && ops.includes(toks[p].v)){ const op = next().v; l = {t:'bin', op, l, r:sub()}; }
    return l;
  };
  const range = () => { let l = primary(); while (isOp(':')){ p++; l = {t:'range', a:l, b:primary()}; } return l; };
  const postfix = () => { let e = range(); while (isOp('%')){ p++; e = {t:'pct', e}; } return e; };
  const unary = () => { if (isOp('-')){ p++; return {t:'neg', e:unary()}; } if (isOp('+')){ p++; return unary(); } return postfix(); };
  const power = level(['^'], unary);
  const mul = level(['*','/'], power);
  const add = level(['+','-'], mul);
  const cat = level(['&'], add);
  const cmp = level(['=','<>','<','>','<=','>='], cat);

  function primary(){
    const tk = next(); if (!tk) throw Error('Formula ends unexpectedly');
    if (tk.t==='num') return {t:'num', v:tk.v};
    if (tk.t==='str') return {t:'str', v:tk.v};
    if (tk.t==='sheet'){ const r = primary(); r.sheet = tk.v; return r; }
    if (tk.t==='op' && tk.v==='('){ const e = cmp(); expect(')'); return {t:'paren', e}; }
    if (tk.t==='op' && tk.v==='{'){
      const rows = [[]];
      for(;;){ rows[rows.length-1].push(cmp()); if (isOp(',')){ p++; continue; } if (isOp(';')){ p++; rows.push([]); continue; } break; }
      expect('}'); return {t:'arr', rows};
    }
    if (tk.t==='id'){
      if (isOp('(')){
        p++; const args = [];
        if (!isOp(')')) for(;;){
          if (isOp(',')||isOp(';')||isOp(')')) args.push({t:'empty'}); else args.push(cmp());
          if (isOp(',')||isOp(';')){ p++; continue; } break;
        }
        expect(')');
        return {t:'func', name:tk.v.toUpperCase().replace(/^_XLFN\./,''), args};
      }
      const v = tk.v, bare = v.replace(/\$/g,'');
      if (/^(TRUE|FALSE)$/i.test(v)) return {t:'bool', v:v.toUpperCase()};
      let m = bare.match(/^([A-Za-z]{1,3})(\d+)$/);
      if (m) return {t:'ref', col:m[1].toUpperCase(), row:m[2]};
      const prevColon = toks[p-2] && toks[p-2].t==='op' && toks[p-2].v===':';
      if (/^[A-Za-z]{1,3}$/.test(bare) && (isOp(':') || prevColon)) return {t:'ref', col:bare.toUpperCase(), row:''};
      return {t:'name', v};
    }
    throw Error(`Unexpected "${tk.v}"`);
  }

  const tree = cmp();
  if (p < toks.length) throw Error(`Unexpected "${toks[p].v}"`);
  return tree;
}

/* ---------- helpers ---------- */
const strip = n => { while (n && n.t==='paren') n = n.e; return n; };
const isFrac = (n, O) => O.frac && n.t==='bin' && n.op==='/';
const ATOMS = ['num','ref','name','func','bool','str','pct','range'];
function parenNeeded(inner, O){
  if (ATOMS.includes(inner.t)) return false;
  if (isFrac(inner, O)) return false;
  return true;
}
function casesRows(n){
  // flattens IF(c,a,IF(c2,b,d)) and IFS(c1,v1,c2,v2,...)
  const rows = [];
  for(;;){
    n = strip(n);
    if (n.t==='func' && n.name==='IF' && n.args.length>=2){
      rows.push([n.args[1], n.args[0]]);
      n = n.args[2] && n.args[2].t!=='empty' ? n.args[2] : {t:'bool', v:'FALSE'};
      continue;
    }
    if (n.t==='func' && n.name==='IFS' && n.args.length>=2){
      for (let k=0; k+1<n.args.length; k+=2) rows.push([n.args[k+1], n.args[k]]);
      return rows;
    }
    rows.push([n, null]); return rows;
  }
}

/* ---------- aliases ---------- */
const refKey = n => (n.sheet ? n.sheet + '!' : '') + n.col + n.row;
const rangeKey = n => (n.a.t==='ref' && n.b.t==='ref') ? refKey(n.a) + ':' + n.b.col + n.b.row : null;
const GREEK = {alpha:'α',beta:'β',gamma:'γ',delta:'δ',epsilon:'ε',zeta:'ζ',eta:'η',theta:'θ',kappa:'κ',lambda:'λ',mu:'μ',nu:'ν',xi:'ξ',pi:'π',rho:'ρ',sigma:'σ',tau:'τ',phi:'φ',chi:'χ',psi:'ψ',omega:'ω',Gamma:'Γ',Delta:'Δ',Theta:'Θ',Lambda:'Λ',Pi:'Π',Sigma:'Σ',Phi:'Φ',Psi:'Ψ',Omega:'Ω'};
const isRawTeX = s => /[\\_^{}]/.test(s);
// alias → LaTeX: raw LaTeX is passed through (wrapped in braces); a plain word becomes a variable name
function aliasL(s){
  s = s.trim();
  if (isRawTeX(s)) return `{${s}}`;
  if (GREEK[s]) return `\\${s}`;
  if (/^[A-Za-z]$/.test(s)) return s;
  if (/^[A-Za-z]+$/.test(s)) return `\\mathit{${s}}`;
  return `\\text{${escT(s)}}`;
}
function bigOpL(n, O){
  const sym = n.name === 'SUM' ? '\\sum' : '\\prod';
  const a = n.args.map(strip);
  if (a.length === 1 && a[0].t === 'range'){
    const r = a[0], k = rangeKey(r);
    if (k && O.alias[k]) return `${sym} ${aliasL(O.alias[k])}`;
    const A = r.a, B = r.b;
    if (A.t==='ref' && B.t==='ref' && A.col===B.col && A.row && B.row && !A.sheet === !B.sheet){
      const sh = A.sheet ? `\\text{${escT(A.sheet)}!}` : '';
      return `${sym}_{i=${A.row}}^{${B.row}} ${sh}\\mathit{${A.col}}_{i}`;
    }
    if (A.t==='ref' && B.t==='ref' && A.row && A.row===B.row && A.col!==B.col){
      const sh = A.sheet ? `\\text{${escT(A.sheet)}!}` : '';
      return `${sym}_{c=\\mathrm{${A.col}}}^{\\mathrm{${B.col}}} ${sh}c_{${A.row}}`;
    }
  }
  return `${sym}\\left(${a.map(x => L(x, O)).join(',\\ ')}\\right)`;
}
/* Every cell a formula names, in the order it names them:
     { sheet, a1 }         one reference, e.g. { sheet:'Main CEA', a1:'H135' }
     { sheet, from, to }   a range, for the caller to expand against the sheet
                           it actually has; an endpoint may be a bare column
                           ('H' in H:H), meaning the whole of it
   sheet is null when the formula didn't name one, which means its own sheet.
   Unlike collectKeys this drops the $ markers and keeps ranges unexpanded, so
   it answers "which cells does this rest on" rather than "what did it say". */
function refsOf(n, out = []){
  if (!n || typeof n !== 'object') return out;
  if (Array.isArray(n)){ n.forEach(x => refsOf(x, out)); return out; }
  if (n.t==='ref'){ out.push({ sheet: n.sheet || null, a1: n.col + n.row }); return out; }
  if (n.t==='range' && n.a.t==='ref' && n.b.t==='ref'){
    out.push({ sheet: n.a.sheet || n.b.sheet || null, from: n.a.col + n.a.row, to: n.b.col + n.b.row });
    return out;
  }
  for (const v of Object.values(n)) if (v && typeof v === 'object') refsOf(v, out);
  return out;
}
function funcNames(n, out = []){
  if (!n || typeof n !== 'object') return out;
  if (Array.isArray(n)){ n.forEach(x => funcNames(x, out)); return out; }
  if (n.t==='func' && !out.includes(n.name)) out.push(n.name);
  for (const v of Object.values(n)) if (v && typeof v === 'object') funcNames(v, out);
  return out;
}
function collectKeys(n, out = []){
  if (!n || typeof n !== 'object') return out;
  if (Array.isArray(n)){ n.forEach(x => collectKeys(x, out)); return out; }
  if (n.t==='ref'){ const k = refKey(n); if (!out.includes(k)) out.push(k); return out; }
  if (n.t==='range'){ const k = rangeKey(n); if (k){ if (!out.includes(k)) out.push(k); return out; } }
  for (const v of Object.values(n)) if (v && typeof v === 'object') collectKeys(v, out);
  return out;
}

/* ---------- LaTeX ---------- */
const escT = s => s.replace(/[\\{}_&%$#^~]/g, c => ({'\\':'\\textbackslash{}','~':'\\textasciitilde{}','^':'\\textasciicircum{}'}[c] || '\\'+c));
const REL_L = {'=':'=','<>':'\\neq','<':'<','>':'>','<=':'\\leq','>=':'\\geq'};

function L(n, O){
  const R = x => L(x, O);
  const sheet = n.sheet ? `\\text{${escT(n.sheet)}!}` : '';
  switch (n.t){
    case 'num': return n.v;
    case 'str': return `\\text{\`\`${escT(n.v)}''}`;
    case 'bool': return `\\mathrm{${n.v}}`;
    case 'empty': return '';
    case 'ref': { const al = O.alias[refKey(n)]; if (al) return aliasL(al);
      return sheet + (O.sub && n.row ? `\\mathit{${n.col}}_{${n.row}}` : `\\mathrm{${n.col}${n.row}}`); }
    case 'name': return sheet + `\\mathrm{${escT(n.v)}}`;
    case 'range': { const al = O.alias[rangeKey(n)]; if (al) return aliasL(al); return `${R(n.a)}{:}${R(n.b)}`; }
    case 'paren': { const inner = strip(n); return parenNeeded(inner, O) ? `\\left(${R(inner)}\\right)` : R(inner); }
    case 'neg': return `-${R(n.e)}`;
    case 'pct': return `${R(n.e)}\\%`;
    case 'arr': return `\\begin{bmatrix}${n.rows.map(r => r.map(R).join(' & ')).join(' \\\\ ')}\\end{bmatrix}`;
    case 'bin': {
      if (n.op==='/' && O.frac) return `\\frac{${R(strip(n.l))}}{${R(strip(n.r))}}`;
      if (n.op==='^') return powL(n.l, n.r, O);
      const sym = n.op==='*' ? (O.mul==='times' ? '\\times' : '\\cdot')
                : n.op==='&' ? '\\mathbin{\\&}'
                : REL_L[n.op] || n.op;
      return `${R(n.l)} ${sym} ${R(n.r)}`;
    }
    case 'func': return funcL(n, O);
  }
  return '';
}
function powL(base, exp, O){
  const b = strip(base);
  const bl = (b.t==='bin' || b.t==='neg') ? `\\left(${L(b,O)}\\right)` : L(b,O);
  return `{${bl}}^{${L(strip(exp),O)}}`;
}
function funcL(n, O){
  const a = n.args.map(x => strip(x)), R = x => L(x, O);
  const pl = x => `\\left(${x}\\right)`;
  switch (n.name){
    case 'SQRT': if (a.length===1) return `\\sqrt{${R(a[0])}}`; break;
    case 'ABS': if (a.length===1) return `\\left|${R(a[0])}\\right|`; break;
    case 'POWER': if (a.length===2) return powL(a[0], a[1], O); break;
    case 'EXP': if (a.length===1) return `e^{${R(a[0])}}`; break;
    case 'LN': if (a.length===1) return `\\ln${pl(R(a[0]))}`; break;
    case 'LOG10': if (a.length===1) return `\\log_{10}${pl(R(a[0]))}`; break;
    case 'LOG': if (a.length===2) return `\\log_{${R(a[1])}}${pl(R(a[0]))}`; if (a.length===1) return `\\log_{10}${pl(R(a[0]))}`; break;
    case 'PI': if (a.length===0) return '\\pi'; break;
    case 'SUM': case 'PRODUCT': if (O.sigma && a.length) return bigOpL(n, O); break;
    case 'IF': case 'IFS':
      if (O.cases && a.length>=2){
        const rows = casesRows(n);
        return `\\begin{cases} ${rows.map(([v,c]) => `${R(strip(v))} & ${c ? `\\text{if } ${R(strip(c))}` : '\\text{otherwise}'}`).join(' \\\\ ')} \\end{cases}`;
      }
  }
  return `\\operatorname{${escT(n.name)}}${pl(n.args.map(x => R(strip(x))).join(',\\ '))}`;
}

/* ---------- shared by both: escaping ---------- */
const E = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

window.Formula = {
  tokenize, parse, L,
  collectKeys, refsOf, funcNames, refKey, rangeKey, strip, escT, E,
};
})();

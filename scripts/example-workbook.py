#!/usr/bin/env python3
"""Builds tools/spreadsheet-explorer/example.xlsx, the workbook that page opens on.

Run by hand from the repo root, like scripts/thumbnails.py:

    python3 scripts/example-workbook.py

The explorer reads this file through exactly the path a dropped file takes, so
the example exercises the real reader rather than a second code path that can
quietly drift away from it. That is the whole reason it is a file and not a
table of numbers inside the page.

The numbers and the programme are invented. The shape is borrowed from a
cost-effectiveness analysis — a case column resting on a column of figures
shared across cases, an IF, sums over ranges, references out to two other
sheets, one of them with a space in its name so the quoting is exercised, and a
GOOGLEFINANCE cell that an .xlsx can only carry as a number — so that every mark
the explorer draws, and both reasons it flags a formula, are there to be found.
"""

import pathlib
import zipfile

OUT = pathlib.Path(__file__).resolve().parent.parent / "tools/spreadsheet-explorer/example.xlsx"

# style indices into cellXfs below
GEN, INT, FOUR, TWO = 0, 1, 2, 3

# address, style, and either ("n", value) or ("t", text) or ("f", formula, value)
SHEETS = {
    "Summary": [
        ("A1",  GEN,  ("t", "Cost per outcome, worked example")),
        ("H3",  GEN,  ("t", "Shared")),
        ("J3",  GEN,  ("t", "Programme A")),
        ("A5",  GEN,  ("t", "Cost per person reached")),
        ("H5",  TWO,  ("f", "'Cost inputs'!H4", 6.4)),
        ("J5",  TWO,  ("f", "'Cost inputs'!J4", 7.9)),
        ("A7",  GEN,  ("t", "Outcomes per person reached")),
        ("J7",  FOUR, ("f", "J9*J10*J11", 0.004 * 0.72 * 0.73)),
        ("A9",  GEN,  ("t", "Baseline risk")),
        ("J9",  FOUR, ("n", 0.004)),
        ("A10", GEN,  ("t", "Efficacy")),
        ("J10", TWO,  ("n", 0.72)),
        ("A11", GEN,  ("t", "Coverage")),
        ("J11", TWO,  ("n", 0.73)),
        ("A13", GEN,  ("t", "Cost per outcome")),
        ("J13", INT,  ("f", 'IF(J5="-",$H5/J7,J5/J7)', 7.9 / (0.004 * 0.72 * 0.73))),
        ("A15", GEN,  ("t", "Programme adjustments")),
        ("J15", TWO,  ("f", "Model!J40", 0.08)),
        ("A16", GEN,  ("t", "Organisation adjustments")),
        ("J16", TWO,  ("f", "Model!$H22", -0.12)),
        ("A18", GEN,  ("t", "Adjusted cost per outcome")),
        ("J18", INT,  ("f", "J13/(1+SUM(J15:J16))", 7.9 / (0.004 * 0.72 * 0.73) / 0.96)),
        ("A20", GEN,  ("t", "Exchange rate")),
        ("J20", TWO,  ("f", 'GOOGLEFINANCE("CURRENCY:GBPUSD")', 1.27)),
        ("A21", GEN,  ("t", "Adjusted cost per outcome, GBP")),
        ("J21", INT,  ("f", "J18/J20", 7.9 / (0.004 * 0.72 * 0.73) / 0.96 / 1.27)),
    ],
    "Model": [
        ("A1",  GEN, ("t", "Adjustments")),
        ("A18", GEN, ("t", "Staff time not costed above")),
        ("H18", TWO, ("n", -0.04)),
        ("A19", GEN, ("t", "Monitoring")),
        ("H19", TWO, ("n", -0.05)),
        ("A20", GEN, ("t", "Overheads")),
        ("H20", TWO, ("n", -0.03)),
        ("H22", TWO, ("f", "SUM(H18:H20)", -0.12)),
        ("A38", GEN, ("t", "Wider benefits")),
        ("J38", TWO, ("n", 0.05)),
        ("A39", GEN, ("t", "Displacement")),
        ("J39", TWO, ("n", 0.03)),
        ("J40", TWO, ("f", "SUM(J38:J39)", 0.08)),
    ],
    "Cost inputs": [
        ("A1", GEN, ("t", "Inputs")),
        ("A4", GEN, ("t", "Cost per person reached")),
        ("H4", TWO, ("n", 6.4)),
        ("J4", TWO, ("n", 7.9)),
    ],
}


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def rownum(addr):
    return int("".join(ch for ch in addr if ch.isdigit()))


def sheet_xml(cells):
    rows = {}
    for addr, style, body in cells:
        rows.setdefault(rownum(addr), []).append((addr, style, body))
    out = []
    for r in sorted(rows):
        cs = []
        for addr, style, body in rows[r]:
            s = f' s="{style}"' if style else ""
            if body[0] == "t":
                cs.append(f'<c r="{addr}"{s} t="inlineStr"><is><t>{esc(body[1])}</t></is></c>')
            elif body[0] == "n":
                cs.append(f'<c r="{addr}"{s}><v>{body[1]!r}</v></c>')
            else:
                cs.append(f'<c r="{addr}"{s}><f>{esc(body[1])}</f><v>{body[2]!r}</v></c>')
        out.append(f'<row r="{r}">' + "".join(cs) + "</row>")
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            "<sheetData>" + "".join(out) + "</sheetData></worksheet>")


names = list(SHEETS)
parts = "".join(
    f'<Override PartName="/xl/worksheets/sheet{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
    for i in range(len(names)))
sheet_tags = "".join(
    f'<sheet name="{esc(n)}" sheetId="{i+1}" r:id="rId{i+1}"/>' for i, n in enumerate(names))
rel_tags = "".join(
    f'<Relationship Id="rId{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i+1}.xml"/>'
    for i in range(len(names)))

CONTENT_TYPES = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
{parts}</Types>'''

ROOT_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>'''

WORKBOOK = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
<sheets>{sheet_tags}</sheets></workbook>'''

WORKBOOK_RELS = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
{rel_tags}<Relationship Id="rIdS" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>'''

# Number formats, so the explorer shows each value the way the sheet itself
# would: thousands for the big ones, two or four decimals for the rest.
STYLES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
<numFmts count="2"><numFmt numFmtId="164" formatCode="#,##0"/><numFmt numFmtId="165" formatCode="0.0000"/></numFmts>
<fonts count="1"><font><sz val="11"/><name val="Calibri"/></font></fonts>
<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>
<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>
<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
<cellXfs count="4">
<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
<xf numFmtId="164" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/>
<xf numFmtId="165" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/>
<xf numFmtId="2" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/>
</cellXfs>
<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>
</styleSheet>'''

OUT.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", CONTENT_TYPES)
    z.writestr("_rels/.rels", ROOT_RELS)
    z.writestr("xl/workbook.xml", WORKBOOK)
    z.writestr("xl/_rels/workbook.xml.rels", WORKBOOK_RELS)
    z.writestr("xl/styles.xml", STYLES)
    for i, name in enumerate(names):
        z.writestr(f"xl/worksheets/sheet{i+1}.xml", sheet_xml(SHEETS[name]))

cells = sum(len(v) for v in SHEETS.values())
formulas = sum(1 for v in SHEETS.values() for c in v if c[2][0] == "f")
print(f"wrote {OUT.relative_to(OUT.parent.parent.parent)} "
      f"— {len(names)} sheets, {cells} cells, {formulas} formulas, {OUT.stat().st_size} bytes")

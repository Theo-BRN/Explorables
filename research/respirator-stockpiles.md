# Respirator stockpiles — research and references

Working notes behind `drafts/respirator-stockpiles/`. Gathered 10–14 Dec 2026.

Three kinds of number appear below and they are kept apart deliberately:

- **Published** — taken from a source, cited inline.
- **Derived** — arithmetic I did on published numbers. Reproducible, but nobody else has stated it.
- **Placeholder** — chosen to sit mid-range in a published span. Defensible, not sourced.

---

## 1. The five tiers

From [The Four Pillars](https://defensesindepth.bio/the-four-pillars-a-hypothesis-for-countering-catastrophic-biological-risk/)
(Defenses in Depth), which is the only source found that spans all five on protection *and* cost.
PPE is their first pillar of four (PPE, biohardening, detection, medical countermeasures).

| Tier | Kind | Protection factor | Unit cost | Daily cost |
|---|---|---|---|---|
| 1 | Surgical mask | <10 | $0.05–0.10 | $0.05–0.10 |
| 2 | Disposable N95 / FFP2–3 | 10–100 | $0.50–1.00 | $0.25–0.50 |
| 3 | Elastomeric half-mask | 100–1000+ | $20–80 | $0.10–0.50 |
| 4 | PAPR | ~10,000 | $600–2,500 | $5.00–15.00 |
| 5 | Supplied air / hazmat | ~1,000,000 | $2,000–10,000 | $50–100 |

Tier 3 is called the "sweet spot" between protection and cost. Their victory condition: *most of
the world's critical workers have access to an elastomeric respirator (rated fit factor >100)
within 24 hours*. Also theirs: 12–45 million US workers is enough to prevent infrastructure
collapse; 40 million elastomerics would cost less than a B-2 bomber; the US already holds roughly
2 million elastomeric masks in workplaces.

### The protection numbers have a catch

Those are **measured fit factors**, not OSHA **assigned protection factors**. The two disagree in a
way that matters, from [OSHA 1910.134](https://www.osha.gov/sites/default/files/publications/3352-APF-RESPIRATORS.pdf):

| Respirator | OSHA APF |
|---|---|
| Filtering facepiece or half mask (incl. N95) | 10 |
| Elastomeric **half** mask | **10** — same as an N95 |
| Full facepiece air-purifying | 50 |
| PAPR, loose-fitting hood or helmet | 25, or up to 1,000 on manufacturer evidence |
| PAPR, tight-fitting full facepiece | 1,000 |
| Supplied air, pressure demand, full facepiece | 10,000 |
| Surgical mask | not a respirator — no APF |

So regulation rates an elastomeric half-mask **the same as an N95**. The elastomeric advantage in
the literature is fit *reliability* and reuse, not a higher assigned rating. The page uses the
Defenses in Depth fit factors; anything published should say which it is using and why.

Also relevant to the icon: healthcare PAPRs are commonly **loose-fitting hoods**, not full
facepieces, precisely because they need no fit test and work with facial hair.

---

## 2. Shelf life — published per component, not per item

This is the most useful structural finding, and it is explicit in
[Elastomeric Half Mask Respirators](https://stacks.cdc.gov/view/cdc/124822/cdc_124822_DS1.pdf) (CDC):

> A facepiece may remain usable for 10 years, while its particulate filter may last only five …
> components of the NIOSH-approved EHMR configuration may have differing designated shelf life dates.

A stockpile therefore dies with its shortest-lived part, and the tiers differ in how many parts
they have. That is what the two bar columns on the draft page are built on.

| Part | Shelf life | Source |
|---|---|---|
| Surgical mask | 5 years | NIOSH stockpile guidance |
| Disposable respirator | 5 years labelled (some 3) | NIOSH |
| — same, **tested** | **8–11 and 15 years still met standard** | [NIOSH](https://www.cdc.gov/niosh/bulletin/2025/stockpile-shelf-life.html) |
| Elastomeric facepiece | 10 years | CDC |
| Elastomeric filter cartridge | 5 years | CDC |
| PAPR cartridge | 5 years max | [MAXAIR bulletin](https://maxair-systems.com/wp-content/uploads/2025/07/TB-Shelf-Life-0412040-Rev-D.pdf) |
| PAPR lithium battery | ~4 years | MAXAIR — *a manufacturer's estimate, not research* |
| PAPR blower unit | **nothing found** | — |
| SCBA composite cylinder | **15 years, condemned regardless of condition**; 5-year hydrostatic test interval | [PHMSA / US Navy](https://www.phmsa.dot.gov/sites/phmsa.dot.gov/files/docs/technical-resources/55976/navy-self-contained-breathing-apparatus-scba-composite-cylinder-life-extension-research-project.pdf) |

Two things worth carrying forward:

- **The labelled shelf life of a disposable is a labelling decision, not a measurement.** NIOSH has
  repeatedly found stockpiled N95s passing at 15 years. Whether you honour 5 or 15 changes the
  annual cost of a disposable stockpile by a factor of three.
- **The most sophisticated kit expires fastest.** A PAPR's limiting part is a lithium battery at
  about four years — shorter than anything else on the list, including the disposables.

Related: unopened P100 cartridges from the US Strategic National Stockpile, **six years past shelf
life**, matched N95 filtration efficiency
([Cambridge ICHE](https://www.cambridge.org/core/journals/infection-control-and-hospital-epidemiology/article/filtration-evaluation-of-expired-elastomeric-p100-filter-cartridges-after-months-of-realworld-use-during-the-coronavirus-disease-2019-covid19-pandemic/3086542A135863408D555A6CB6FCAD11)).

---

## 3. Working life — the weakest numbers on the page

**This is the input the whole cost comparison hangs on, and it is the least settled.**

For particulate-only use there is **no time-based change schedule at all** for P100 filters. 3M's
instruction is to replace when damaged, soiled, wetted, or when breathing resistance rises. The
only time rule is for oily aerosols: 40 hours of use or 30 days, whichever comes first.

Reported practice ranges from **every 30 days to annually** — a 12× spread. CDC's EHMR paper uses
**about six months of use**, which is what the page adopts.

| Part | Working life | Confidence |
|---|---|---|
| Surgical mask | 1 shift | good |
| Disposable respirator | 1 shift nominal; ~2 with extended use | fair — the Four Pillars daily cost implies ~2 |
| Elastomeric facepiece | years, with cleaning | good |
| Filter cartridge | ~6 months | **weak — 30 days to a year in practice** |
| PAPR cartridge | ~6 months | weak, as above |
| SCBA cylinder | ~1 hour per fill, then refilled | good |

**Ask Sofya for a real figure on worker-days per filter cartridge.** Nothing else moves the answer
as much, and the Norwegian procurement documents may carry one.

---

## 4. Stockpile economics

From the [National Academies](https://www.ncbi.nlm.nih.gov/books/NBK540080/) review and the
[comparative cost study](https://www.cambridge.org/core/journals/disaster-medicine-and-public-health-preparedness/article/abs/comparative-cost-of-stockpiling-various-types-of-respiratory-protective-devices-to-protect-the-health-care-workforce-during-an-influenza-pandemic/F558D0383BF50726907DE56FA3D9C1DB):

| | Annual cost per million population |
|---|---|
| Reusable elastomeric | **$75,000–125,000** |
| Disposable N95 | **$500,000–1,000,000** |

About **8×**. A second framing puts it at ~10×: an elastomeric at ~$20 plus a $10 filter against a
$3 N95, where one elastomeric covers thousands of shifts across a whole pandemic.

**Warehouse volume is where the case is strongest and least disputed** — though the two figures
disagree by about 3×:

- National Academies: an elastomeric supply is **~1.5%** of the volume of the equivalent disposable
  supply (≈67×).
- CDC EHMR paper: **~200× less**.

Worth resolving before either number is published.

The reviews land on a **mix** of disposable and reusable, not pure reusable — fit testing, cleaning
throughput and user acceptance all bite. See also
[FAS on resilience caches](https://fas.org/publication/resilience-caches-reusable-respirators/) and
[this N95-vs-elastomeric framework](https://pmc.ncbi.nlm.nih.gov/articles/PMC10245236/).

---

## 5. Norway

From [A review of Norway's PPE stockpile](https://sofyalebedeva.substack.com/p/a-review-of-norways-ppe-stockpile),
Sofya Lebedeva. Source for the draft page's starting values.

| | Held | Target |
|---|---|---|
| Respirators (almost all FFP3) | 2,990,745 in date | 2,000,000 — **exceeded** |
| Surgical masks (Type IIR) | 4,930,306 in date (Oct 2025), ~28m after purchase | 28,000,000 — **about met** |

42% held regionally, the rest in central warehouses.

- Targets are **six months' consumption, modelled on COVID-19 at R = 1.1**.
- The Directorate of Health recommended **2–6× that**, requiring **12,296,126 respirators**.
- Stockpile holds **no reusable half or full masks** despite the recommendation, and **no PAPRs**
  (excluded on advice about local maintenance requirements).
- Covers healthcare, police, Civil Defence and fire. **Not** food, water, power or transport.

### Derived, not published

- 12,296,126 ÷ 182 days ≈ **67,600 respirators a day**, which implies **~68,000 on-site workers**
  at one respirator per worker per day. This is where the page's Norway workforce figure came from.
- 2,990,745 ÷ 67,600 ≈ **44 days** of holding. **Use with care** — it divides a stock procured
  against the COVID target by a flow defined by the severe scenario, so it is rhetorically strong
  and arithmetically mixed. Not a clean figure.
- **Norway's holding is close to a 50/50 split by spend**, which is where the draft page's
  `Single-use only` preset gets its `[1, 1, 0, 0]` weights. Priced at the page's own unit costs
  (§6), 2,990,745 respirators × $0.75 = **$2,243,059** against 28,000,000 surgical masks × $0.08 =
  **$2,240,000** — a ratio of 1.0014 : 1. Nobody has published this; it is arithmetic on two
  published holdings.
  - **It does not survive the other surgical-mask figure.** Against the 4,930,306 *in date* at
    Oct 2025 rather than the ~28m held after purchase, the same sum gives $2,243,059 against
    $394,424 — an **85/15** split, not 50/50. The preset takes the ~28m figure.
  - **The coincidence is partly an artefact of my own unit costs.** $0.75 and $0.08 are mid-range
    placeholders from §6, not Norwegian procurement prices. Real prices would move it.
  - This is why the preset is **not** labelled "Norway" on the page: a 50/50 button would be
    asserting a precision that rests on a figure choice and two placeholder prices.
- **Open question for Sofya:** is the Norwegian target stated as a *bridging period* (how long
  until new supply arrives) or as *total pandemic consumption*? The two imply very different models
  and the page assumes the former.

---

## 6. Calibration of the draft page's defaults

Mid-range placeholders, checked back against the published daily costs. All five land inside the
Four Pillars ranges:

| Kind | Implied $/worker-day | Published |
|---|---|---|
| Surgical mask | $0.08 | 0.05–0.10 |
| Disposable respirator | $0.38 | 0.25–0.50 |
| Elastomeric half-mask | $0.33 | 0.10–0.50 |
| Powered respirator | $7.17 | 5–15 |
| Supplied air | $93 | 50–100 |

**Two calibration errors caught this way, both worth remembering:**

1. A first pass assuming **30-day filter life** put elastomerics at $672k per million population per
   year against the literature's $75–125k — 5–9× too expensive, stacking the deck against the
   reusable case. Moving to ~90 days fixed it.
2. Assuming **one disposable per day** gave $1.13m per million against a published $500k–1m. The
   Four Pillars daily cost implies roughly **one respirator per two days** with extended use.

**Derived crossover:** on these defaults, a disposable stockpile costs more per worker than an
elastomeric one beyond a bridging period of about **160 days**. Below that, disposables are
genuinely the cheaper buy. That conditionality is more interesting than a flat "reusables win", and
it is sensitive to the filter figure in §3.

---

## 7. Representation findings

Things learned by drawing it rather than by reading.

- **A linear protection dial collapses above tier 2.** As share of a worker-day protected:
  80%, 98%, 99.7%, 99.99%, 99.9999% — sectors of 288°, 353°, 359°, and two full circles. Tiers 3–5
  are the same picture. Kept linear deliberately, because the diminishing return is itself the
  finding and because the circle has to stay a literal share of a day. The log information probably
  wants a separate element.
- **Protected worker-days counts a surgical-mask day as equal to a PAPR day.** Any headline using
  that unit needs the lowest fit factor held stated alongside it, or it quietly recommends surgical
  masks as the best buy.
- **Store life and working life cannot share a scale** — 1 hour to 15 years. An earlier draft used a
  shared 0–15 year scale for store (so rows compare vertically) and a per-kind scale for working
  life (so a consumable tiles across its durable part), each bar labelled with its own figure.
  **Both columns were cut**: five kinds × up to three parts × two scales was more table than
  finding. Shelf life is now a collapsed caveat, and §2 is where the detail lives.
- **Budget presets have to partition on one axis or they overlap.** A first set offered both
  `Norway` `[1,1,0,0]` and `All disposable` `[0,1,0,0]`, which are the same position at two
  purities — an all-disposable buy *is* a single-use buy. Naming the first honestly (`Single-use
  only`) made the collision obvious. The set now splits single-use against reusable and then takes
  each reusable kind alone, so no two buttons describe the same thing.
- **`All powered` is there to be argued with, not recommended.** No source proposes it. It is the
  only preset that puts the whole budget behind `99.99% of a day`, so it is where the dial collapse
  above and the worker-day problem below become visible at the same time.

---

## 8. The model behind the results half

**This section is here to be checked.** The right-hand figure turns a budget into days of
protection, and the chain is short enough to follow line by line. Anyone reviewing the page should
start here, and the page is better for every error found in it.

### The chain

1. **Budget to kits.** `kits = floor(spend / kit price)`, per kind. A kit price is the sum of its
   parts (§1, §6).
2. **What a kit is.** One durable part plus `ratio` of the consumable that wears out inside it
   — a facepiece and ten filter pairs, a blower and ten cartridges. The ratio sets both the kit
   price and how long it lasts, and it is editable in the page's advanced panel. Single-use kinds
   have a ratio of one, so a kit is just the thing itself.
3. **Kits to worker-days.** Two different rules, and the split is where the argument lives:
   - **Single-use kinds** (surgical, disposable) become a *pool* of worker-days,
     `kits × days per kit`, handed out a worker-day at a time until gone.
   - **Reusable kinds** (elastomeric, powered) are *assigned*: one kit is opened for one worker and
     held for `days per kit` consecutive days. **Only one person can wear a half-mask at a time**,
     so these cannot be shared out day by day.
4. **Worker-days to people.** Day by day, the best-protecting kit still in stock goes to the most
   exposed workers first. Workers are ranked, so rank 0 always gets the best thing available.

### The ratio, and the mistake it replaced

**Fixed 17 Dec 2026.** An earlier version consumed a reusable kit whole every time its filters
expired — re-buying the facepiece with every filter change, when the published figures say the
facepiece outlasts its filters by years (§2). It charged for the reuse the kind exists to provide.

| at $10m and 68,000 workers | kit | days of full cover |
|---|---|---|
| Old: whole kit re-bought every 130 shifts | $50 | **382** |
| Now: one facepiece and ten filter pairs | $140 | **1,300** |

The fix is the ratio. A kit is one facepiece plus `ratio` filter pairs; `ratio` sets the price
(`$40 + ratio × $10`) and the working life (`ratio × 130 shifts`). The default of 10 is five years
of shifts against six months — **derived, not published**, and the reason it is editable rather than
baked in.

**Why the ratio is the softest number in the chain.** It compounds two uncertainties, and the worse
of the two is the one nobody would guess:

| | figure | state |
|---|---|---|
| filter, in use | ~6 months | **varied** — 30 days to a year, a 12× spread (§3) |
| facepiece, in use | "years, with cleaning" | **absent** — no number in any source found |

So the numerator of `facepiece life ÷ filter life` does not exist. At 10 pairs the kit is $140; at
60 (a 30-day filter against a 5-year facepiece) it is $640. **Ask Sofya for the facepiece figure
too** — it is now as load-bearing as the filter one, and §3 only asks for the filter.

**More filters is not simply better.** Past about 10 at these defaults, extra filters buy depth for
fewer people rather than more time, because the budget runs out of facepieces before it runs out of
filters:

| ratio | kit | duration | workers covered |
|---|---|---|---|
| 5 | $90 | 3.6 years | 100% |
| 10 | $140 | 7.1 years | 100% |
| 20 | $240 | 7.1 years | **61%** |
| 40 | $440 | 10 years+ | **33%** |

The duration figure alone hides this; the protection view shows it. Any quotation of a duration
needs the coverage beside it.

**Powered respirators behave differently and the ratio barely matters.** Blowers for 68,000 workers
would cost $81.6m, far past any plausible budget, so the kind is capped by blowers at roughly 6,000
workers whatever the cartridge count.

### Other assumptions worth scrutinising

- **Ranked workers.** "Most exposed first" is an ordering, not a roster. Nobody is assigned a role;
  rank 0 is simply whoever gets the best available kit. Real allocation is by job, not by rank.
- **No fit testing, cleaning throughput or user acceptance.** §4's reviews say all three bite, and
  all three are absent here.
- **Days are working days.** `use` is in worker-days, so a 130-day filter is ~6 months of shifts,
  not 130 calendar days. The time axis is drawn in calendar months. These are not the same unit
  and the page currently conflates them.
- **No resupply.** The stockpile is all there is; nothing is manufactured during the period.
- **Filter working life is the weakest input on the page** (§3) — 30 days to a year in practice, a
  12× spread, and every duration scales with it.

---

## 9. Open questions

1. **Worker-days per filter cartridge.** The most sensitive input on the page; 30 days to a year.
2. **PAPR blower shelf life.** Nothing found at all.
3. **Warehouse volume: 1.5% or 200×?** Two sources, 3× apart.
4. **Fit factor or assigned protection factor?** They disagree most at tier 3, which is the tier the
   whole argument rests on.
5. **Is Norway's target a bridge or a total?** Decides whether the page's model matches theirs.
6. **PAPR battery cost.** Not sourced; currently folded into the blower unit.
7. ~~**The reusable-kit mismatch in §8.**~~ Fixed 17 Dec 2026 by the kit ratio. What remains is
   that the ratio's default rests on an unpublished facepiece working life — see §8.
8. **Worker-days against calendar days.** §8 — the model counts shifts, the axis draws months.

---

## Sources

- [The Four Pillars](https://defensesindepth.bio/the-four-pillars-a-hypothesis-for-countering-catastrophic-biological-risk/) — Defenses in Depth. Tiers, fit factors, unit and daily costs.
- [A review of Norway's PPE stockpile](https://sofyalebedeva.substack.com/p/a-review-of-norways-ppe-stockpile) — Sofya Lebedeva.
- [Healthcare worker estimate](https://sofyaleb.github.io/respirator-cost/) — Sofya Lebedeva, the companion page.
- [Reusable Elastomeric Respirators in Health Care](https://www.ncbi.nlm.nih.gov/books/NBK540080/) — National Academies, 2019.
- [Elastomeric Half Mask Respirators](https://stacks.cdc.gov/view/cdc/124822/cdc_124822_DS1.pdf) — CDC. Component shelf lives, six-month filter use, 200× storage.
- [Understanding Respirator Shelf Life](https://www.cdc.gov/niosh/bulletin/2025/stockpile-shelf-life.html) — NIOSH. Labelled vs tested shelf life.
- [Comparative Cost of Stockpiling Various Types of Respiratory Protective Devices](https://www.cambridge.org/core/journals/disaster-medicine-and-public-health-preparedness/article/abs/comparative-cost-of-stockpiling-various-types-of-respiratory-protective-devices-to-protect-the-health-care-workforce-during-an-influenza-pandemic/F558D0383BF50726907DE56FA3D9C1DB) — Disaster Medicine and Public Health Preparedness.
- [Filtration evaluation of expired elastomeric P-100 filter cartridges](https://www.cambridge.org/core/journals/infection-control-and-hospital-epidemiology/article/filtration-evaluation-of-expired-elastomeric-p100-filter-cartridges-after-months-of-realworld-use-during-the-coronavirus-disease-2019-covid19-pandemic/3086542A135863408D555A6CB6FCAD11) — Infection Control & Hospital Epidemiology.
- [A framework for comparing N95 and elastomeric facepiece respirators](https://pmc.ncbi.nlm.nih.gov/articles/PMC10245236/) — PMC.
- [Resilience Caches of Reusable Respirators](https://fas.org/publication/resilience-caches-reusable-respirators/) — FAS.
- [Assigned Protection Factors for the Revised Respiratory Protection Standard](https://www.osha.gov/sites/default/files/publications/3352-APF-RESPIRATORS.pdf) — OSHA 1910.134.
- [MAXAIR Systems shelf-life technical bulletin](https://maxair-systems.com/wp-content/uploads/2025/07/TB-Shelf-Life-0412040-Rev-D.pdf) — PAPR cartridge and battery shelf life.
- [Navy SCBA composite cylinder life extension research project](https://www.phmsa.dot.gov/sites/phmsa.dot.gov/files/docs/technical-resources/55976/navy-self-contained-breathing-apparatus-scba-composite-cylinder-life-extension-research-project.pdf) — PHMSA.
- [3M P100 cartridge user instructions](https://multimedia.3m.com/mws/media/525967O/3m-combination-cartridge-filter-p100-user-instructions.pdf) — change-out schedule, or the absence of one.

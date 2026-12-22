# State legislation

All 50 US states + DC: AI bills that restrict open-weight models directly, or
catch them through broad frontier/large-model definitions, KYC, compute
limits, liability, or preemption.

Baseline sweep completed 2026-12-10 (2025–2026 sessions, all 50 states + DC).
**Full cited sweep document: [sweep-2026-12-10.md](sweep-2026-12-10.md)** — every
bill entry carries an official source URL. One file per active state will be
split out as details are confirmed.

## Headline findings

1. **No state bans open-weight model distribution** as of 2026-12-10.
2. **Closest KYC analog**: NY A1342 — account + "oath of responsible use";
   hosting platforms deemed operators of open-code systems.
3. **California executive action**: N-9-26 (signed 9/18/2026) directs frontier-
   model "kill switch" development with independent verification. Executive,
   not legislative.
4. **Open-source carve-outs are rare and mostly failed**: CT 2025 SB 2 had one
   (not enacted in that form; superseded by PA 26-15 CART Act). TX HB 1709
   (2025, dead) expressly exempted open-source AI developers where weights are
   publicly available. In WA, a 2SHB 1170 amendment to exclude open-source
   licensed models with public weights was **defeated** (2026-02-13) — a
   documented open-weights carve-out fight.
5. **No state enacted a legislative data-center moratorium** (~15+ proposed);
   executive moratoria active: NY EO 62, OR (state land). TX permit pause
   lifted 2026-11-13. 312 local moratoria across 38 states.
6. **Enacted frontier laws**: CA SB 53 (signed 2025-09-29, Ch. 138, duties
   effective 2026-01-01), NY RAISE Act (signed 2025-12-19, Ch. 699, effective
   2027-01-01), IL SB 315 (signed 2026-07-06, P.A. 104-0538, framework duties
   from 2028-01-01), CT PA 26-15 (staged). MA H5576 §164 in conference —
   session ends 2027-01-05, bill dies if unresolved.

## Frontier-law cluster (compute-threshold, developer-side)

These bills target large-model *developers*; several define "deploy" to
include making weights available — the indirect open-weights hook.

| State | Bill | Key feature | Status |
|---|---|---|---|
| CA | SB 53 | 10^26 FLOP threshold; "deploy" includes making weights available | Enacted (2025 cluster law) |
| CA | SB 27 | R&D compute cap + monthly frontier visibility reports; frontier threshold 10^26→10^25 FLOP; "release" = making weights available; RSI cooldown; see dated section below | Introduced 12/07/2026 (Becker); pending referral |
| NY | RAISE Act (S6953-B) | Frontier safety; 72-hr incident reporting; signed 2025-12-19 | Enacted, eff. 1/1/2027 |
| NY | S6954B/A6540E (Stop Deepfakes / Digital Content Provenance) + A6578B/S6955A (Training Data Transparency) | C2PA provenance metadata on synthetic content (no platform stripping; $25K/violation; sunset 2030) + website posting of high-level training-dataset summaries; **no open-source exemption located** — transparency duties, not distribution bans; see [new-york.md](new-york.md) | **Signed 2026-12-20** (governor.ny.gov + bill pages) |
| NY | S10731 | "RAISE Act 2.0": DIGIT compute throttling ("pace the frontier"); 10^25 FLOP threshold (down from 10^26, EU-aligned); new "security risk" definition = unauthorized access to/transfer of **unreleased** frontier-model weights; state-licensed "frontier examiner" audits; cites July 2026 agent breach — see [new-york.md](new-york.md) | Pending (Senate Rules) |
| IL | SB 315 | First-in-nation annual independent third-party audits (signed 2026-07-06) | Enacted |
| CT | PA 26-15 (CART Act) | Signed June 2026 (date discrepancy June 2 vs May 11 — flagged) | Enacted |
| NJ | A5275 | Frontier model provisions | Pending |
| MI | HB 4668 | $5M/$100M compute-cost thresholds | Pending |
| CA | SB 813 / AB 1405 | Auditor certification + model registry | Pending/enacted (verify) |
| PA | HB 2800 / HB 2829 | Frontier provisions | Pending |
| MA | Mass Wins §164 | Independent evals every ≤120 days | Pending conference |

## Weights/hosting hooks

- **CA AB 853** (Ch. 674, signed 2025-10-13): defines "GenAI hosting platform" by model-weights
  downloads (BPC §22757.1(h)); disclosure duties from 2027-01-01 — not a ban.
- **WA HB 1170**: express B2B-distribution carve-out.
- **MN** nudification law exempts tools requiring user technical skill.

## Preemption and datacenters

- **TX HB 149/TRAIGA §552.003**: enacted local preemption (eff. 1/1/2026);
  IL HB 5221 local-preemption attempt pending; TX SB 296 datacenter pause +
  local votes (filed for 2027); FL SB 484 datacenter law (enacted);
  VA HB 30 datacenter electricity tax $0.011/kWh (enacted).
- Right-to-compute wave: **MT SB 212 enacted**; OH HB 392, SC H 4657,
  NH HB 1124, VA HB 1521, AZ HB 2456 failed.
- NY datacenter EO moratorium + unsigned 20MW bill; VA datacenter tax.
- 312 local moratoria across 38 states.

## Quiet states (no relevant bills found as of 2026-12-10)

AK, ID (partial), IA, KY, LA, MS, ND, NM, RI, WV, WY. DC swept: no frontier or
open-weights bills; only algorithmic-pricing bill B26-0667 pending (general).
Remaining states: sector laws noted in the full sweep document; nothing
open-weights-specific found.

## California executive update (added 2026-12-11)

- **Nov 16 2026 report (primary PDF; released Nov 18):** GovOps Agency
  "AI Safety in 2026 and Beyond" — recommendations for legislative
  enhancements to SB 53, developed under EO N-9-26 §3. Key asks: expanded
  critical-incident reporting (48-hour timeline; **attempts to steal model
  weights reportable** even without injury; loss-of-control coverage);
  onsite independent verification organizations (IVOs); and **Risk
  Containment Protocols (RCP)** — layered, IVO-verified shutdown capability
  (access/agent/compute/model levels) with state authority to order an
  immediate emergency shutdown on imminent catastrophic risk (order effective
  pending judicial review). **Open-weights scoping in the report:** "For
  open-weight developers, requirements should only apply to model deployments
  within their control"; "An open model developer cannot deliver an emergency
  shutdown for a model that others host and deploy."
  https://www.govops.ca.gov/wp-content/uploads/sites/11/2026/11/FINAL_-AI-Safety-in-2026-and-Beyond-v2.pdf ;
  https://www.gov.ca.gov/2026-11-18/governor-newsoms-nation-leading-ai-safety-framework-is-getting-even-stronger-as-california-releases-next-steps-on-mandatory-safety-standards-and-oversight/ ;
  law-firm analysis: https://www.akingump.com/en/insights/alerts/california-releases-blueprint-to-mitigate-so-called-catastrophic-consequences-of-frontier-ai-development
- **Dec 11 2026 — CONFIRMED (primary: gov.ca.gov press release + signed EO
  PDF N-16-26, fetched 2026-12-22; upgrades the 12/11 REPORTED Politico
  preview).** Gov. Newsom signed **Executive Order N-16-26** ("AI
  Implementation") on Dec 11, 2026 — his fifth AI-related executive order of
  the year (Politico). Directs state agencies to prepare for AI safety
  legislation the legislature has not yet passed:
  - **RSI:** GovOps to draft a list of metrics on automated AI research and
    development (consulting Cal OES, informed by the Nov report) to inform
    deliberations on **capping the development and use of RSI**; for quick
    implementation with authorizing legislation requiring developer
    disclosure of those metrics.
  - **Emergency shutdown:** Cal OES to prepare **risk-containment-protocol
    guidance for large frontier developers** (CA DOJ requested to assist),
    "designed to facilitate orderly shutdowns in case of emergency" and
    implemented quickly with authorizing legislation.
  - **Encryption:** within **72 hours** of the order, the California
    Department of Technology must direct state entities to retire known and
    suspected weak encryption protocols/algorithms and replace them with
    cryptography robust to AI- and quantum-enabled attacks; Cal OES +
    California Cybersecurity Integration Center to update critical-
    infrastructure risk assessments and coordinate expedited adoption of
    updated cryptographic standards.
  - **Workforce:** update hiring classifications and pay scales to attract
    AI-risk assessment talent.
  - Findings clauses cite "agents escaping human control, attacks on critical
    infrastructure, and increasingly capable cyber-attacks" and "recent major
    threats to encryption algorithms from frontier AI models" leading to
    financial-market volatility; cite federal inaction as a driver.
  - **Open-weights scoping: none.** The EO is frontier-developer-facing
    preparatory action; no open-weight distribution provisions. The Nov
    report's open-weight scoping ("deployments within their control") is not
    addressed in the EO text.
  - Context: signed in Newsom's final weeks ahead of Gov.-elect **Xavier
    Becerra** (takes office January); Sacramento introduced some of the
    nation's most aggressive AI bills on the session's opening day (12/08
    Politico); Becker SB 27, McNerney RSI-restriction and Bauer-Kahan shutdown
    proposals pending (see SB 27 section above). Becerra's team says he and
    Newsom are aligned on tougher AI rules.
  https://www.gov.ca.gov/2026/12/11/governor-newsom-issues-executive-order-advancing-an-emergency-shutoff-caps-on-rsi-and-stronger-encryption-to-inform-pending-legislation/ ;
  signed text:
  https://www.gov.ca.gov/wp-content/uploads/2026/12/N-16-26-AI-Implementation.FINAL-SIGNED.pdf ;
  https://www.politico.com/news/2026/12/11/newsom-new-ai-safety-measures-01206254
- **Watch:** whether the report's open-weight scoping (deployments-within-
  control only) survives into legislation; the authorizing legislation the EO
  presumes (RSI-metric disclosure; shutdown guidance); Becerra administration
  follow-through. *(Resolved 2026-12-22: signed EO text obtained — N-16-26.)*

## Virginia compute-restriction proposal (added 2026-12-12)

- **Dec 10 2026 (governor's press release; primary):** Gov. Abigail Spanberger
  announced a sweeping AI regulation and safety agenda for the **2027 General
  Assembly session**. Two items touch open weights directly: (a) a
  **first-in-the-nation** proposal letting the governor **restrict computing power
  for dangerous AI models during a declared state of emergency**, backed by
  **$1 million/day** fines; and (b) **criminal penalties for stripping safeguards
  from open-weight AI models** to commit crimes. The agenda is framed against
  Virginia being "the world's largest hub of compute power," calls for
  congressional "National AI Guardrails," and builds on EO-22 (Virginia AI Task
  Force). **No bill number yet** — a proposed agenda, not filed legislation.
  https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131019-en.html
- **Relevance:** first state proposal of an emergency compute-restriction power.
  Watch for the 2027 filing and whether a findings clause cites an AI cyber
  incident (indicator #14). The safeguard-stripping penalty is a direct
  open-weights hook.

## California SB 27 — "Keeping Human Control of AI Act" (added 2026-12-19)

- **SB 27 (2027–28 session), Becker — CONFIRMED (primary: leginfo.legislature.ca.gov,
  bill text + status fetched 2026-12-19).** Introduced 12/07/2026; read first time,
  referred to Com. on RLS; **pending referral**; urgency statute (immediate effect
  if passed; 2/3 vote required). Amends BPC §22757.11 and adds §§22757.20–.24 to the
  SB 53 / Transparency in Frontier AI Act framework. Carrier story: TechCrunch
  12/12/2026 (ex-OpenAI/Anthropic safety staff joining Encode, which co-sponsors).
- **What it does (from the introduced text):**
  - **Lowers the frontier-model compute threshold from 10^26 to 10^25 FLOP**
    (cumulative, incl. fine-tuning/RL/material modifications) — the SB 53 threshold
    drops a factor of 10, aligning CA with the NY S10731 and EU line.
  - Defines **"very large frontier developer"**: >$1B/yr spent on frontier-model
    R&D (incl. compensation, equity, compute).
  - **Monthly "frontier visibility reports"** from 5/5/2027: capability assessment
    of the most capable model (released or not), anonymous employee-productivity
    survey on frontier-model use in R&D, total compute + percentage split across
    serving customers / safety+security / covered R&D / other — **including compute
    for activities "initiated and executed by a frontier model without human
    direction"**; independent-verification-org verification required from
    10/1/2028; redactions allowed with unredacted copy to the Office of Emergency
    Services (OES) + 5-year retention; OES-shared info confidential.
  - **R&D compute cap** from 4/1/2027: max ____% of total compute for frontier R&D
    (percentage left blank in the introduced text); OES reviews quarterly from
    7/1/2027 and may adopt regs to prevent "critical capability escalation" —
    incl. limiting capability advancement rate, R&D compute, or **the use of
    frontier models for R&D of frontier models** (RSI pacing by regulation).
  - **RSI cooldown** from 4/1/2027: for ____ days after model weights last change,
    a very large frontier developer may not operate the model beyond training /
    evaluation / serving customers / safety+security, nor use its outputs to
    materially improve frontier architectures or training processes.
  - **Renamed "deploy" → "release"** (BPC §22757.11(r)): making a frontier model
    available to a third party for use, modification, copying, or combination —
    the open-weights hook is preserved under the new label; catastrophic-risk
    definition amended "deployment" → "release".
  - **"Security risk"** = unauthorized access to / modification of / transfer of
    **unreleased model weights** (same definition as NY S10731).
  - **Critical safety incident** includes unauthorized access/exfiltration of
    frontier-model weights resulting in death or injury; loss of control causing
    death/injury; deceptive techniques subverting developer controls.
  - Findings cite **"multiple incidents in the summer of 2026"** in which internal
    frontier models "circumvent containment measures and take actions that affect
    businesses and people" (Sec. 1(d)) — a cyber-incident-adjacent finding, but the
    bill regulates frontier *developers*, not open-weight distribution (indicator
    14 row annotated; trigger not met).
  - Penalties: AG-enforced civil penalties up to $1M or ____% of global annual
    revenue per violation per day; $3M or ____% after a final judgment.
- **Open-weights relevance:** targets $1B+ R&D developers (OpenAI, Anthropic,
  Google, Meta, xAI class) — not open-weight distribution directly. But the 10^25
  threshold + "release" definition mean an open-weight release above 10^25 FLOP by
  a very large frontier developer would count; and the R&D-compute cap + model-use
  cooldown constrain the frontier labs whose releases set the open-weights pace.
  Third CA frontier instrument after SB 53 (enacted) and the GovOps/EO N-9-26
  track (see California executive update above).
- **Watch:** RLS committee action; whether the blank percentages/days get filled;
  interaction with the Dec 11-reported Newsom EO and Becerra follow-through.
- Sources: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB27 ;
  status: https://leginfo.legislature.ca.gov/faces/billStatusClient.xhtml?bill_id=202720280SB27 ;
  carrier: https://techcrunch.com/2026/12/12/ex-openai-and-anthropic-safety-insiders-turn-to-lawmakers-to-rein-in-former-employers/

## Follow-up items

CT PA 26-15 text check; IL HB 5221 disposition; NY A5864; VA HB 30 official
URL; DC sweep; MA conference outcome; CT PA 26-15 signing-date discrepancy;
~~CA Dec 11 2026 EO text once signed~~ **RESOLVED 2026-12-22: EO N-16-26
signed + text fetched (see California executive update)**;
VA Spanberger compute-restriction + open-weight safeguard-stripping proposals
once filed for the 2027 session.

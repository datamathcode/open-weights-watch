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
| NY | RAISE Act (S6953-B) | Frontier safety; 72-hr incident reporting; signed 2025-12-19 | Enacted, eff. 1/1/2027 |
| NY | S10731 | State compute throttling | Pending |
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

## Follow-up items

CT PA 26-15 text check; IL HB 5221 disposition; NY A5864; VA HB 30 official
URL; DC sweep; MA conference outcome; CT PA 26-15 signing-date discrepancy.

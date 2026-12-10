# State legislation

All 50 US states + DC: AI bills that restrict open-weight models directly, or
catch them through broad frontier/large-model definitions, KYC, compute
limits, liability, or preemption.

Baseline sweep completed 2026-12-10 (2025–2026 sessions). One file per active
state will be added as the deep-verification pass confirms details.

## Headline findings

1. **No state bans open-weight model distribution** as of 2026-12-10.
2. **Closest KYC analog**: NY A1342 — account + "oath of responsible use";
   hosting platforms deemed operators of open-code systems.
3. **California executive action**: N-9-26 (signed 9/18/2026) directs frontier-
   model "kill switch" development with independent verification. Executive,
   not legislative.
4. **Only explicit open-source carve-out found**: CT 2025 SB 2 (free/open-
   source license + public weights exemption) — not enacted in that form;
   superseded by PA 26-15 (CART Act, signed June 2026).

## Frontier-law cluster (compute-threshold, developer-side)

These bills target large-model *developers*; several define "deploy" to
include making weights available — the indirect open-weights hook.

| State | Bill | Key feature | Status |
|---|---|---|---|
| CA | SB 53 | 10^26 FLOP threshold; "deploy" includes making weights available | Enacted (2025 cluster law) |
| NY | RAISE Act | Frontier safety; effective 1/1/2027 | Enacted |
| NY | S10731 | State compute throttling | Pending |
| IL | SB 315 | Mandatory third-party audits | Pending/enacted (verify) |
| CT | PA 26-15 (CART Act) | Signed June 2026 (date discrepancy June 2 vs May 11 — flagged) | Enacted |
| NJ | A5275 | Frontier model provisions | Pending |
| MI | HB 4668 | $5M/$100M compute-cost thresholds | Pending |
| PA | HB 2800 / HB 2829 | Frontier provisions | Pending |
| MA | Mass Wins §164 | Independent evals every ≤120 days | Pending conference |

## Weights/hosting hooks

- **CA AB 853**: defines "GenAI hosting platform" by model-weights downloads.
- **WA HB 1170**: express B2B-distribution carve-out.
- **MN** nudification law exempts tools requiring user technical skill.

## Preemption and datacenters

- **TX HB 149 §552.003**: enacted local preemption.
- Right-to-compute wave: **MT SB 212 enacted**; OH HB 392, SC H 4657,
  NH HB 1124, VA HB 1521, AZ HB 2456 failed.
- NY datacenter EO moratorium + unsigned 20MW bill; VA datacenter tax.
- 312 local moratoria across 38 states.

## Quiet states (no relevant bills found as of 2026-12-10)

AK, ID (partial), LA, ND, NM, WV. DC: not swept yet. Remaining states: sector
laws noted in the source sweep; nothing open-weights-specific found.

## Follow-up items

CT PA 26-15 text check; IL HB 5221 disposition; NY A5864; VA HB 30 official
URL; DC sweep; MA conference outcome; CT PA 26-15 signing-date discrepancy.

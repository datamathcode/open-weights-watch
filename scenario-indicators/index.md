# Scenario indicators — "US bans open weights"

A fixed scoreboard for one question: **if the United States bans open-weight models,
do China and the rest of the world copy the ban or protect open weights?**

Each indicator is chosen because it discriminates between the three scenarios below.
Movement on an indicator updates the scenario reading. Absence of movement is also
evidence, so every sweep records a dated status even when nothing changed.

## Scenario frame

| ID | Scenario | Reading as of 2026-12-12 |
|---|---|---|
| **A** | Conditional openness — no statutory ban; platform KYC, procurement bans, Entity List, testing for market access | Most likely, ~50-60% |
| **B** | Hard US ban on Chinese open weights, enforced at platforms and clouds | ~25-35% |
| **C** | Harmonised US-EU-allied 10^25 gate on open release | Under 10% |

A and B are not exclusive in practice; a ban can arrive one instrument at a time.

## The six indicators

| # | Indicator | Trigger to record | Primary source | Status 2026-12-12 | Pushes toward |
|---|---|---|---|---|---|
| 1 | **TRACE Act markup** | Hearing, committee vote, or floor action on H.R.11301, or a Senate companion | congress.gov bill page; House Energy & Commerce calendar | Introduced 2026-12-09, referred to E&C. No markup. | B |
| 2 | **Entity List additions** naming Moonshot, Z.ai/Zhipu, Alibaba, ByteDance or DeepSeek | BIS rule adding any of them | federalregister.gov; bis.gov press releases | Not triggered. Pressure instead via DHS DeepSeek exclusion, CISA advisory AA26-251A, House Select Committee report (2026-11-20). | B |
| 3 | **EU Article 51 investigation** against a Chinese open-weight model | AI Office opens a systemic-risk evaluation; any Commission decision or statement naming a model | digital-strategy.ec.europa.eu; AI Office publications | Not triggered. GPAI enforcement live since 2026-08-02. | C |
| 4 | **China's release gate becomes real** | A named lab delays or withholds a release citing red-line analysis; MOFCOM refuses or conditions a filing | lab blogs; MOFCOM announcements; Announcement No. 48 of 2026 | Triggered in form, not yet in effect: draft catalogue (comments closed 2026-11-15), interim registration in force, DeepSeek three-tier policy 2026-12-03, Qwen4-Max weights closed. | A/C |
| 5 | **Frontier open release from a US lab** | Meta, Nvidia, Reflection, OpenAI or Google releases an open model at or near the frontier | company blogs; huggingface.co | Not triggered. Meta Muse, Nemotron, oss and Gemma are all sub-frontier. | A (de-escalation) |
| 6 | **HBM and compute flow to China** | Licence approvals, enforcement actions, domestic HBM milestones, or shipment estimates that change China's training capacity | federalregister.gov; Epoch AI; Reuters/Bloomberg | Active: ~1.5M Ascend units forecast 2026 at under 4% of Nvidia's compute; Blackwell fingerprints reported in six Chinese models (2026-11-12). | A/C |

## Reading the board

- **1 and 2 moving together** is the clearest signal for Scenario B. Both are cheap for
  the executive branch and hard to reverse.
- **3 moving** would be the first real 10^25 test anywhere, and would pull the EU toward
  Scenario C.
- **4 moving** is the mirror-image confirmation: China's gate is real, and open weights
  become a licensed privilege on both sides.
- **5 moving** is the strongest de-escalator. A credible US frontier open release splits
  the domestic coalition that wants a ban.
- **6 moving fast** lowers China's need for open weights as a distribution strategy, which
  makes indicator 4 more likely to fire.

## This list will need to increase

**Standing note.** Six indicators is a starting set, not a complete one. The policy space
is moving faster than the list, and several plausible triggers are already visible but not
yet worth a permanent row. Expect the list to grow to ten or more within a quarter.

Candidate additions, to be promoted when they produce a first data point:

1. **State preemption** — a federal statute overriding state AI model laws, or a state
   passing its own weight restriction. Splits the "federal only" assumption.
2. **Platform KYC in practice** — Hugging Face or GitHub actually requiring identity for
   a download, as opposed to announcing a policy.
3. **Compute-rental enforcement** — the first action under the BIS remote-access IFR
   (91 FR, effective 2026-11-19) against a cloud renting to a Chinese lab.
4. **Sovereign adoption** — India, UAE, Singapore or Brazil standardising a national
   programme on a Chinese base model.
5. **Multilateral text** — any UN Global Dialogue output that names open weights or
   release conditions.
6. **China's final catalogue** — the text that replaces the October draft, and whether
   the ≥10^26 FLOP / ≥2T parameter / top-10 triggers survive.

**Maintenance rule.** Each sweep must ask whether a new indicator is warranted. Add one
only with a primary source, a stated trigger, and a note in `alerts-log.md`. Never drop an
indicator silently; mark it `RETIRED` with a reason.

## Sweep log

| Date | Moved | Note |
|---|---|---|
| 2026-12-12 | none | Baseline set. See [sweeps/2026-12-12.md](sweeps/2026-12-12.md) |

## Origin

Compiled 2026-12-12 from the scenario analysis in
`/opt/data/research/open-weights-ban-2026/reports/open-weights-after-a-us-ban.md`.
Weekly sweep procedure: [prompt.md](prompt.md).

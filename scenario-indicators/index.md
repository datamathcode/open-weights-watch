# Scenario indicators — "US bans open weights"

A fixed scoreboard for one question: **if the United States bans open-weight models,
do China and the rest of the world copy the ban or protect open weights — and what does
the ban do to the United States itself?**

Twelve indicators, in two sets of six. The foreign set tracks whether the ban spreads.
The domestic set tracks whether it works, what it costs, and whether it survives court.

Movement on an indicator updates the scenario reading. Absence of movement is also
evidence, so every sweep records a dated status even when nothing changed.

## Scenario frame

| ID | Scenario | Reading as of 2026-12-12 |
|---|---|---|
| **A** | Conditional openness — no statutory ban; platform KYC, procurement bans, Entity List, testing for market access | Most likely, ~50-60% |
| **B** | Hard US ban on Chinese open weights, enforced at platforms and clouds | ~25-35% |
| **C** | Harmonised US-EU-allied 10^25 gate on open release | Under 10% |

A and B are not exclusive in practice; a ban can arrive one instrument at a time.
There are also two distinct bans hiding in the phrase "ban open weights" — a
Chinese-origin ban (**Ban A**) and a ban on all open weights above a compute threshold
(**Ban B**). They differ structurally, not in degree. See
[domestic-impact.md](domestic-impact.md).

## Foreign policy indicators (1-6)

| # | Indicator | Trigger to record | Primary source | Status (2026-12-12) | Pushes toward |
|---|---|---|---|---|---|
| 1 | **TRACE Act markup** | Hearing, committee vote, or floor action on H.R.11301, or a Senate companion | congress.gov bill page; House Energy & Commerce calendar | Introduced 2026-12-09, referred to E&C. No markup. | B |
| 2 | **Entity List additions** naming Moonshot, Z.ai/Zhipu, Alibaba, ByteDance or DeepSeek | BIS rule adding any of them | federalregister.gov; bis.gov press releases | Not triggered. Pressure instead via DHS DeepSeek exclusion, CISA advisory AA26-251A, House Select Committee report (2026-11-20). | B |
| 3 | **EU Article 51 investigation** against a Chinese open-weight model | AI Office opens a systemic-risk evaluation; any Commission decision or statement naming a model | digital-strategy.ec.europa.eu; AI Office publications | Not triggered. GPAI enforcement live since 2026-08-02. | C |
| 4 | **China's release gate becomes real** | A named lab delays or withholds a release citing red-line analysis; MOFCOM refuses or conditions a filing | lab blogs; MOFCOM announcements; Announcement No. 48 of 2026 | Triggered in form, not yet in effect: draft catalogue (comments closed 2026-11-15), interim registration in force, DeepSeek three-tier policy 2026-12-03, Qwen4-Max weights closed. | A/C |
| 5 | **Frontier open release from a US lab** | Meta, Nvidia, Reflection, OpenAI or Google releases an open model at or near the frontier | company blogs; huggingface.co | Not triggered. Meta Muse, Nemotron, oss and Gemma are all sub-frontier. | A (de-escalation) |
| 6 | **HBM and compute flow to China** | Licence approvals, enforcement actions, domestic HBM milestones, or shipment estimates that change China's training capacity | federalregister.gov; Epoch AI; Reuters/Bloomberg | Active: ~1.5M Ascend units forecast 2026 at under 4% of Nvidia's compute; Blackwell fingerprints reported in six Chinese models (2026-11-12), **independently verified by the Institute for Progress and Bojie Li (IEEE Spectrum 12/11/2026)**; still no US government determination. | A/C |

## Domestic indicators (7-12)

Added 2026-12-12, from [domestic-impact.md](domestic-impact.md). These test the ban at
home: cost, damage, legal durability, and enforcement. Several are **proxies** — they
measure something adjacent to the thing that matters, because no direct series exists.
Treat a proxy reading as directional only.

| # | Indicator | Trigger to record | Primary source | Status (2026-12-12) | Pushes toward |
|---|---|---|---|---|---|
| 7 | **Enterprise inference billing** | The first earnings cycle after a rule shows per-unit inference cost moving; or a large firm discloses a model migration | SEC 8-K/10-Q; earnings-call transcripts | Not measurable yet — no rule in force. Baseline blind spot: 71% of enterprises track total AI spend, only 44% track per-unit inference cost (Deloitte 2026). | A (cost shock becomes visible) |
| 8 | **Startup closures or re-platforming** | A Cursor-class company discloses migrating off a banned base model; or a cluster of startup failures attributed to model cost | company announcements; SEC filings; layoff trackers | Baseline: Anysphere's Composer 2 built on Kimi K2.5. No re-platforming disclosed. | Against B |
| 9 | **University export-compliance postings** | New export-control or research-security roles at US universities, particularly tied to AI or deemed export | university job boards; research-security office notices | No baseline count taken. Proxy for the deemed-export burden on campuses. | B |
| 10 | **Download geography** | US-origin open-weight downloads fall while global totals hold, or OpenRouter US routing shifts away from open models | Hugging Face *State of Open Models* (biannual); OpenRouter US in-region routing data | Baseline: 60% of US token requests went to open-weight models (Aug 2026). No public US-origin download series exists — proxy only. | A (enforcement leakage) |
| 11 | **Court challenges** | A First Amendment or APA suit filed over publishing or downloading weights; any injunction | CourtListener/PACER dockets; EFF and ACLU litigation pages | Not triggered — no rule to challenge. | A (ban blocked or delayed) |
| 12 | **Grey-market pricing** | Evidence of a private market in weights: non-US hosts advertising banned models, price spreads, or DOJ enforcement actions | DOJ press releases; indictments; hosting-market observation | No weights grey market observed. Adjacent: the Blackwell chip fingerprint report (2026-11-12) documents a *chip* grey market, not a weights one. | A (enforcement failing) |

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
- **7 and 8 moving together** show the domestic cost landing where the analysis predicts:
  on the price-sensitive middle.
- **9 moving** is the quietest and most damaging signal for research.
- **11 moving** is the main path by which the ban never takes effect. A First Amendment
  challenge to publishing weights has a serious legal basis, not a frivolous one.
- **12 moving** means the ban is failing on its own terms.

## This list will need to increase

**Standing note.** Twelve is still a starting set. The policy space moves faster than the
list, and the domestic side in particular will generate new measurable series as firms
disclose. Expect the list to grow again within a quarter.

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
7. **Air-gapped deployment loss** — a hospital, bank or defence contractor disclosing that
   a rule removed its on-prem option.
8. **Consumer price of AI** — a tracked subscription or API price index, as the test of
   whether a ban reaches households.

**Maintenance rule.** Each sweep must ask whether a new indicator is warranted. Add one
only with a primary source, a stated trigger, and a note in `alerts-log.md`. Never drop an
indicator silently; mark it `RETIRED` with a reason. Mark a proxy as a proxy.

## Sweep log

| Date | Moved | Note |
|---|---|---|
| 2026-12-12 | none | Baseline: foreign set 1-6 set; domestic set 7-12 added the same day. See [sweeps/2026-12-12.md](sweeps/2026-12-12.md) |

## Documents

- [domestic-impact.md](domestic-impact.md) — what the ban does to US businesses, startups,
  researchers and citizens, and why Ban A and Ban B differ structurally.
- [prompt.md](prompt.md) — weekly sweep procedure.

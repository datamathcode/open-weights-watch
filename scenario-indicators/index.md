# Scenario indicators — "US bans open weights"

A fixed scoreboard for one question: **if the United States bans open-weight models,
do China and the rest of the world copy the ban or protect open weights — and what does
the ban do to the United States itself?**

Sixteen indicators, in three sets. **Foreign (1-6)** tracks whether the ban spreads.
**Domestic (7-12)** tracks whether it works, what it costs, and whether it survives court.
**Cyber (13-16)** tracks the frame that determines which *kind* of ban is possible.

Movement on an indicator updates the scenario reading. Absence of movement is also
evidence, so every sweep records a dated status even when nothing changed.

## Scenario frame

| ID | Scenario | Reading as of 2026-12-15 |
|---|---|---|
| **A** | Conditional openness — no statutory ban; platform KYC, procurement bans, Entity List, testing for market access | Most likely, ~45-50% |
| **B** | Hard US ban on Chinese open weights, enforced at platforms and clouds | Above 50% (~55%) |
| **C** | Harmonised US-EU-allied 10^25 gate on open release | Under 10% |

A and B are not exclusive in practice; a ban can arrive one instrument at a time.
There are also two distinct bans hiding in the phrase "ban open weights" — a
Chinese-origin ban (**Ban A**) and a ban on all open weights above a compute threshold
(**Ban B**). They differ structurally, not in degree. See
[domestic-impact.md](domestic-impact.md).

B rose from 25-35% on 2026-12-12 when the cyber set was added. Reason: the Zhipu
exploit-capability finding (House report, 2026-11-20) plus AA26-251A supply the risk
assessment that a safety-framed ban needs. See [cyber-and-the-cudgel.md](cyber-and-the-cudgel.md).

B rose above 50% the same day on the first Tier-3 attribution: Unit 42 named DeepSeek V4 as the reasoning engine in the BUGSTER intrusion campaign (confirmed university breach, 5,200+ PII records exfiltrated). Indicator #13 is the tripwire — see the row above and the sweep log.

## Foreign policy indicators (1-6)

| # | Indicator | Trigger to record | Primary source | Status (2026-12-15) | Pushes toward |
|---|---|---|---|---|---|
| 1 | **TRACE Act markup** | Hearing, committee vote, or floor action on H.R.11301, or a Senate companion | congress.gov bill page; House Energy & Commerce calendar | Introduced 2026-12-09, referred to E&C. **12/15 recheck:** congress.gov shows only introduction + referral (2 actions); no hearing, markup, floor action, or Senate companion. **12/16:** Open Intelligence Foundation open letter + public petition (60+ signatories) urges rejection — advocacy only; still no legislative action. **12/17 recheck:** congress.gov H.R.11301 still 2 actions — no floor action. The "House Passes 2 Bills…KYC Rules to Online Platforms that Use Certain AI Models" headline (Credit Union Daily 12/17) is misleading: the bill passed 12/16 by voice vote was the Safe Access to Cash Act (S. 3798, ATM crimes); the AI half is PYMNTS/Tom's Hardware synthesis of pending bills. Sen. Cotton's 12/10 Open Source AI Leadership Act is a companion to H.R. 10152 (pro-open), not to H.R. 11301 — does not trigger this row. OIF petition roster grew to 161 signatories (12/17 recheck) — advocacy only. **12/17 (run 31):** Fight for the Future launched an anti-TRACE campaign (12/15; primary: FFF statement "Congress is Trying to Kill Open Source") — third organized opposition after OSAI Defense and OIF; advocacy only. No move. **12/18 (run 33):** introduced text now posted on congress.gov + govinfo (resolves the 12/11 GPO posting-delay note; text matches the sponsor-office copy); still 2 actions — no hearing, markup, or floor action. No move. **12/23 (run 53 watch note, no move):** Semafor (Capelouto 12/23) reports a loose open-weights coalition coalescing in Washington for the 120th Congress — Finney Foundation's Conner Brown ("coalition-building mode," Slack channel), DeFi Education Fund (mid-January cybersecurity summit for lawmakers/staff), Mozilla, HF's Delangue, OIF; opposition to the TRACE Act is a stated organizing focus — advocacy only, congress.gov still shows 2 actions. Filed stakeholders/open-weights-side/. | B |
| 2 | **Entity List additions** naming Moonshot, Z.ai/Zhipu, Alibaba, ByteDance or DeepSeek | BIS rule adding any of them | federalregister.gov; bis.gov press releases | Not triggered. Pressure instead via DHS DeepSeek exclusion, CISA advisory AA26-251A, House Select Committee report (2026-11-20). **12/15 recheck:** Federal Register API — no document since 2026-11-15 adds any of the five; the 2026-11-25 Entity List additions cover Malaysia/Singapore/Thailand entities; the 2026-12-15 BIS IFR (quantum/semiconductor manufacturing technology) names none. **12/20 (run 41 filing, no move):** Treasury Secretary Bessent (7/21/2026, Fox Business; 7/22 X follow-up) threatened sanctions **and Entity List designations** against Chinese open-weight models over alleged industrial-scale distillation/IP theft — CONFIRMED remarks, unverified watermark allegations; no designation, rule, or Federal Register document; filed export-controls/. Row unchanged. | B |
| 3 | **EU Article 51 investigation** against a Chinese open-weight model | AI Office opens a systemic-risk evaluation; any Commission decision or statement naming a model | digital-strategy.ec.europa.eu; AI Office publications | Not triggered. GPAI enforcement live since 2026-08-02. **12/15 recheck:** no AI Office systemic-risk evaluation or Commission statement naming a Chinese open-weight model located. | C |
| 4 | **China's release gate becomes real** | A named lab delays or withholds a release citing red-line analysis; MOFCOM refuses or conditions a filing | lab blogs; MOFCOM announcements; Announcement No. 48 of 2026 | Triggered in form, not yet in effect: draft catalogue (comments closed 2026-11-15), interim registration in force, DeepSeek three-tier policy 2026-12-03, Qwen4-Max weights closed. **12/14 counter-signal:** DeepSeek released V4.1-Flash-1214 MIT with no safety-eval info (after retracting a potential-closure safety policy), while SCMP reports Tencent and MiniMax delaying flagship open-sourcing on safety grounds — the gate is splitting the PRC lab field, not closing it. **12/15:** no new primary-source movement (lab blogs, MOFCOM) since the 12/14 data point. **12/16 (watch filing, no move):** REPORTED (secondary — Bloomberg via Business Times, 10/22) DeepSeek + MiniMax cleared to deploy models overseas under the interim registration rules — the gate operationalizing as registration-through, filed in export-controls; MOFCOM primary not located. Row status unchanged. **Last checked 2026-12-24:** GLM-5.4 [weights](https://huggingface.co/zai-org/GLM-5.4/tree/main) appeared [Dec 23](https://huggingface.co/zai-org/GLM-5.4/commits/main). The [license §2](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE) review is a vendor condition, not evidence of a government hold. No change. **12/28 watch note (no move):** inclusionAI released Ling-3.3-flash (MIT) on Dec 24 and the Agent-Venus family (Apache 2.0 / Qwen Community License 1.0) on Dec 22 — the PRC lab field continues open release at pace; the registration gate is not tightening further. Row unchanged. | A/C |
| 5 | **Frontier open release from a US lab** | Meta, Nvidia, Reflection, OpenAI or Google releases an open model at or near the frontier | company blogs; huggingface.co | Not triggered — **but the first explicit frontier-aim announced:** Nvidia unveiled the **Nemotron 4** open-weight family at GTC Washington D.C. 2026-12-01 ("open, frontier multimodal models… for long-running coding and knowledge work agents"); Nemotron 4 Super debuts **early 2027**, weights confirmed, license TBD (primary: nvidianews.nvidia.com; filed stakeholders/open-weights-side.md 2026-12-13). Existing Nemotron releases remain sub-frontier. **12/15 correction:** Meta's frontier flagship **Muse Spark is CLOSED** (April 2026, The Batch/deeplearning.ai); Meta's open releases (Muse-Glimmer-30B, Apache) are sub-frontier. HF *State of Open Source* Fall 2026 (11/30, primary): strongest released-weight models (DeepSeek V4.1 Flash 1017, GLM-5.3) score 32 overall vs Claude Opus 5.5's 58; most-liked open models now majority Chinese-lab. **12/15 watch note:** Accenture Federal Services named Reflection's "First Preferred Public Sector Partner" (12/02 press release) — Beam open-weight models into U.S. federal agencies incl. an air-gapped national-security mission workflow; deployment/demand signal, not a release — #5 not triggered. **12/17 watch note (no move):** Mistral released the **Mistral 5 NemoChonk Preview** (Nano 95.2B/6.7B active on a single H100; Flash 422.1B/24.1B) — the first models jointly pretrained with NVIDIA through the Nemotron Coalition (primary: mistral.ai/news/mistral-5/ + HF cards); Flash scores 40.4 on the AA Intelligence Index vs DeepSeek V4.1 Flash 1214's 40.6 and Kimi K3.1 Pro's 46.5 — preview, sub-frontier, and the row's trigger names US labs — #5 not triggered, but the coalition's frontier-aim thesis (Nemotron 4 Super, early 2027) now has a first shipped joint data point; see platform-distribution/. **12/18 watch note (no move):** Meta released **Muse Glimmer 1.5** (~29.6B dense + 1.8B ViT, Apache 2.0, 1M+ context; primary: huggingface.co/meta-models/Muse-Glimmer-1.5-30B); independent AA Intelligence Index v5.1 = 31 — AA calls it the highest of any open-weight model under 50B, still far below the frontier baseline (Opus 5.5 = 58) — sub-frontier US-lab open release — #5 not triggered; same-day abliterated derivatives on HF noted in platform-distribution/. **12/19 watch note (no move):** Prime Intellect released **INTELLECT-4** (284B/13B MoE, MIT, 1M context, DeepSeek-V4-Flash-Base; primary: primeintellect.ai/blog/intellect-4 + HF card) — vendor-reported 54.3% overall benchmark mean, sub-frontier, and Prime Intellect is not among the row's trigger-named US labs — #5 not triggered; the release ships the full RL training stack open-source (see platform-distribution/). **12/23 watch note (no move, gap-fill):** Meta released **Muse Spark Open** (816B total / 42B-active MoE, natively multimodal, 1M context) on 2026-10-15 — weights on HF/SageMaker AI/Model Garden/Foundry + 7 API platforms; runs locally on 2× Mac Studio M5 Ultra via MLX; Meta frames it as "the most capable US open-weight model to date" (primary: research.meta.ai, fetched); Muse Model License with limited commercial terms (terms not fetched — follow-up). Corrects the 12/15 framing that Meta's open releases are Glimmer-class (30B) only. Still sub-frontier relative to the closed frontier (Meta's own framing is best-US-open, not frontier-class; cf. HF State of Open Source 11/30: strongest released weights 32 vs Opus 5.5's 58) — #5 not triggered; filed platform-distribution/. **12/28 watch note (no move):** Nemotron pretraining researcher George Grigorev, on the MTS podcast at NeurIPS Sydney: "Later next year, we'll be releasing our flagship larger 2 trillion-ish 100B active parameter model that is currently in development" — first named-NVIDIA-researcher timing statement for the 2T Nemotron 4 Ultra (announced GTC DC 12/01 without a date). Announcement-stage timeline, not a release; #5 still not triggered. | A (de-escalation) |
| 6 | **HBM and compute flow to China** | Licence approvals, enforcement actions, domestic HBM milestones, or shipment estimates that change China's training capacity | federalregister.gov; Epoch AI; Reuters/Bloomberg | Active: ~1.5M Ascend units forecast 2026 at under 4% of Nvidia's compute; Blackwell fingerprints reported in six Chinese models (2026-11-12), **independently verified by the Institute for Progress and Bojie Li (IEEE Spectrum 12/11/2026)**; still no US government determination. **12/14 data point:** DeepSeek-V4.1-Flash-1214 disclosed as jointly trained on Nvidia GPUs + Huawei Ascend 950DT (generation undisclosed) — domestic accelerators now in the training stack alongside Nvidia; weights public, so fingerprint-forensics applicable, no test reported yet. **12/15:** REPORTED (secondary — AP, PBS NewsHour, CNN): DOJ unsealed the **Megaspeed indictment 12/08**, alleging a Chinese CEO diverted Nvidia chips to China for the Singapore cloud firm — chip-flow enforcement, not a training-compute change; the indictment itself was not directly read; BIS IFR 2026-12-15 (2026-25447) adds worldwide licensing for quantum/semiconductor manufacturing technology (BSPD, Cryo-ECAD) — node capacity, not HBM. **12/21 (run 44 watch note, no move):** Senate passed a sweeping chip export-control package 12/20 by unanimous consent (AI Overwatch S.4456/H.R.6875 + Chip Security + MATCH versions; bill text unreleased at filing; Senate version limits the chip-sale section to Chinese military companies after a Lenovo-requested change; Tillis hold released); House suspension-of-rules two-thirds vote expected 12/21 — legislation pending, not a licence approval, enforcement action, or shipment estimate; filed export-controls/. Row unchanged. **12/21 (run 47, no move):** House passed the package 331-0 under suspension of the rules as **S.6088 Export Controls Modernization Act of 2026** (Cotton); now at the President's desk, signature unconfirmed; von der Leyen says the EU "will continue to oppose any implementation" of the MATCH Act that harms the EU; Politico notes the package "deters theft of American AI models" (weights-adjacent) — still a legislative action pending signature, not a licence approval, enforcement action, or shipment estimate; filed export-controls/. Row unchanged. **12/23 (run 53 watch note, no move):** Trump, asked whether he will sign S.6088: "We'll see… I'm looking at it now. I just got it" (Yahoo News 12/23); WSJ interview — bill would hurt the U.S. chip industry ("drive these stocks down very substantially"); WSJ-reported follow-up text (REPORTED, not independently verifiable) says shield only "the Blackwell, and future elite chips. Sell them everything else." Signature still unconfirmed — an executive hold would be a policy development, not a licence approval, enforcement action, or shipment estimate; filed export-controls/. Row unchanged. | A/C |

## Domestic indicators (7-12)

Added 2026-12-12, from [domestic-impact.md](domestic-impact.md). These test the ban at
home: cost, damage, legal durability, and enforcement. Several are **proxies** — they
measure something adjacent to the thing that matters, because no direct series exists.
Treat a proxy reading as directional only.

| # | Indicator | Trigger to record | Primary source | Status (2026-12-15) | Pushes toward |
|---|---|---|---|---|---|
| 7 | **Enterprise inference billing** | The first earnings cycle after a rule shows per-unit inference cost moving; or a large firm discloses a model migration | SEC 8-K/10-Q; earnings-call transcripts | Not measurable yet — no rule in force. Baseline blind spot: 71% of enterprises track total AI spend, only 44% track per-unit inference cost (Deloitte 2026). **12/15:** no rule in force; no earnings-cycle per-unit disclosure or model-migration filing located. | A (cost shock becomes visible) |
| 8 | **Startup closures or re-platforming** | A Cursor-class company discloses migrating off a banned base model; or a cluster of startup failures attributed to model cost | company announcements; SEC filings; layoff trackers | Baseline: Anysphere's Composer 2 built on Kimi K2.5. No re-platforming disclosed. **12/15:** December layoff trackers show AI-related cuts (Magic safety pivot, Anything app-builder shutdown, Scale AI frontier-data team) but none discloses migration off a banned base model or attributes failure to model cost. | Against B |
| 9 | **University export-compliance postings** | New export-control or research-security roles at US universities, particularly tied to AI or deemed export | university job boards; research-security office notices | No baseline count taken. Proxy for the deemed-export burden on campuses. **12/15:** postings exist (Rutgers 09/30, GWU, Yale, UT Austin) but still no baseline — trend not measurable. Proxy, directional only. | B |
| 10 | **Download geography** | US-origin open-weight downloads fall while global totals hold, or OpenRouter US routing shifts away from open models | Hugging Face *State of Open Models* (biannual); OpenRouter US in-region routing data | Baseline: 60% of US token requests went to open-weight models (Aug 2026). **12/13 data point:** Vercel AI Gateway Production Index (primary, vercel.com/blog) — open-weight = 62% of gateway tokens Nov 2026 (7% Dec 2025); US-headquartered hosts took 96 cents of every dollar spent on Chinese open-weight models. No fall observed; leakage pattern intact. No public US-origin download series exists — proxy only. **12/15:** HF *State of Open Source* Fall 2026 (11/30, primary) adds no US-origin series; most-liked open models now majority Chinese-lab. OpenRouter *State of AI 2026* (12/08, primary): open-weight = 78% of platform tokens by week of 11/23 (31% Dec 2025); no fall. **12/22 watch note (no move):** Reuters exclusive (8/26/2026, fetched) — Moonshot negotiating revenue-sharing with Azure/AWS/Google Cloud over open-weight Kimi K3, seeking up to 30% of K3-related revenue; CSET/Fortune op-ed (11/21): Together AI, Baseten, Fireworks serve Chinese open-weight models on US chips. Monetization layer on the leakage pattern; filed platform-distribution/. No fall observed; proxy unchanged. **12/28 watch note (no move):** Menlo Ventures 2026 State of Enterprise AI (11/03, primary fetched) — Chinese models = 89% of US enterprise open-source model spend (Kimi 61%, DeepSeek 15%, GLM 11%, Qwen 3%; Llama most popular Western at 7%); open-weight = 19% of enterprise token usage but only 4% of spend. First enterprise-spend survey on file; corroborates the OpenRouter/Vercel leakage data points, no fall observed. | A (enforcement leakage) |
| 11 | **Court challenges** | A First Amendment or APA suit filed over publishing or downloading weights; any injunction | CourtListener/PACER dockets; EFF and ACLU litigation pages | Not triggered — no rule to challenge. **12/15 recheck:** CourtListener search located no First Amendment or APA suit over publishing/downloading weights (nearest: Anthropic PBC v. Dept of War, 3:26-cv-01996, an export-directive suit; Richner v. Microsoft, copyright). **12/17 (run 31):** multistate AG lawsuit (RI/KY/NM/NH, filed 12/16, D.R.I.; complaint + expedited PI motion naming OpenAI, Anthropic, Google, SpaceX, Meta) seeks to HALT training/release of new high-risk AI — state pressure in the restriction direction, the opposite of this row's First Amendment/APA-challenge trigger. No move. See litigation/. **12/22 watch note (no move):** Just Security constitutional analysis (Thorlin, 9/24/2026; Trump v. Slaughter anchor verified) maps doctrinal gauntlet — Slaughter, major questions, Loper Bright, IEEPA carve-out, Lopez/Morrison, nondelegation — against any US open-weight regulation; analysis, not a suit; filed litigation/. **12/23 watch note (no move):** Politico Decoded (12/23, fetched) — Cindy Cohn (former EFF ED; lead counsel, Bernstein v. United States) on the record: open-weight advocates are "fundamentally right" that sharing weights can carry First Amendment implications, but it is "not a checkmate move"; Paul Grewal (Cognition, ex-Coinbase CLO): the TRACE Act "offers the clearest indication yet of how Congress might regulate open-weight models," Bernstein issues "are going to come to head with the TRACE Act"; challenges need to clear Congress + Trump first, new year "ripe for lobbying"; Soghoian anticipates lawmaker pushback (data security, cost). Theory-building, no suit filed; filed litigation/. Row unchanged. | A (ban blocked or delayed) |
| 12 | **Grey-market pricing** | Evidence of a private market in weights: non-US hosts advertising banned models, price spreads, or DOJ enforcement actions | DOJ press releases; indictments; hosting-market observation | No weights grey market observed. Adjacent: the Blackwell chip fingerprint report (2026-11-12) documents a *chip* grey market, not a weights one. **12/15:** no weights grey market observed; DOJ Megaspeed enforcement concerns chips, not weights. | A (enforcement failing) |

## Cyber indicators (13-16)

Added 2026-12-12, from [cyber-and-the-cudgel.md](cyber-and-the-cudgel.md). Cyber does not
add pressure to the existing debate. It changes the **legal character** of the ban, from a
trade measure that needs injury findings to a safety measure that needs only a risk
assessment. These four test whether that shift is real or rhetorical.

| # | Indicator | Trigger to record | Primary source | Status (2026-12-15) | Pushes toward |
|---|---|---|---|---|---|
| 13 | **Incident attributed to a named open-weight model** | A public attribution naming a specific model (not a class) as the tool in an intrusion, with an official or vendor report behind it | CISA advisories; Google GTIG, Anthropic and Microsoft threat-intel reports; DOJ indictments | **TRIGGERED — attribution (2026-12-12 watch tripwire).** Unit 42 (vendor report, published 2026-10-21) attributes the **BUGSTER** campaign to **DeepSeek V4**: a confirmed university intrusion that exfiltrated 5,200+ student-PII records, run as "Hermes Agent + DeepSeek V4 reasoning engine, safety controls disabled"; Unit 42 says multiple unrelated actors now adopt the same combination. First Tier-3 named-model attribution. Earlier claims stay lower-tier: Bridgewater GLM-5.3 surge = Tier-2 correlation; AA26-251A = distillation; House report = Zhipu capability. Source: https://unit42.paloaltonetworks.com/ai-assisted-cybercrime-analysis/ **12/15 recheck:** no new named-model attribution; Microsoft ARTEX advisory (11/25) is model-agnostic tooling — below the evidence ladder. **12/22 watch note (no move):** two major capability benchmarks landed — Irregular (12/18: nine open-weight models, 39 offensive challenges, 70% Atomic / 14% long-horizon success, ~$5.43/$71.36 per success, two refusals in 700K+ calls, ~3–4-month gap to closed frontier) and Thoughtful Lab CyberWarBench (12/21: DeepSeek V4.1 Flash 1214 tops attack at 33.43/100, $0.58 median run; closed models lead defense 70–75 vs best open defender Tencent HY4 51.43; defenders suppress attackers head-to-head). Both are **Tier-1 capability assessments, not incident attributions** — filed safety-evaluations/; row unchanged. **Checked 2026-12-23 — [GPT-Ada](https://openai.com/index/voyager/):** Cyber rating only; no new incident attribution. **Last checked 2026-12-24 — TRIGGERED (additional attribution).** [Unit 42](https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/) (Nov 12) links GLM 5.2 and DeepSeek V4 Flash/Pro to CL-STA-1238’s August–September Cairn campaign. Unauthorized access or data retrieval at 10 organizations. API use, not proof of local execution. B stays above 50% (~55%). | B (strongly) |
| 14 | **State bill citing an AI cyber incident** | A state bill whose findings clause names an AI cyber incident or capability as the reason for restricting open models | state legislature bill text; LegiScan as lead only | Not located in the 2026-12-10 sweep. **12/15:** two leads, no bill text — NM Frontier AI Safety & Accountability Act (AG Torrez/Rep. Serrato announcement for the 2027 session; findings cite the July 2026 agent-intrusion incident but regulate frontier developers, not open weights; nmdoj.gov) and Gov. Spanberger's Virginia package (cites cyber capability as reason for open-weight safeguards; governor.virginia.gov announcement, bill text pending). Absence remains the reading. **12/17 watch note (no move):** NY **S10731 "RAISE Act 2.0"** (Gounardes + Wright, introduced 10/29/2026; in Senate Rules; bill text verified) — a state bill whose stated rationale explicitly cites AI cyber incidents (the July 2026 OpenAI/HF agent breach; Google/Meta/Anthropic unauthorized-access reports), and it adds a new "security risk" definition covering unauthorized access to or transfer of **unreleased frontier-model weights** — but it regulates frontier *developers* (compute throttling, audits, reporting), not open-weight distribution; row trigger (bill restricting open models via a cyber-incident finding) still not met. Detail filed in state-legislation/new-york.md. **12/19 (run 37):** CA **SB 27** "Keeping Human Control of AI Act" (Becker, introduced 12/07/2026; leginfo primary, bill text fetched) — findings cite "multiple incidents in the summer of 2026" in which internal frontier models "circumvent[ed] containment measures," and it defines security risk as unauthorized access to/transfer of **unreleased weights**; but it regulates very large frontier developers ($1B+ R&D spend; compute cap + RSI cooldown + visibility reports), not open-weight distribution — row trigger (bill restricting open models via a cyber-incident finding) still not met. No move. | B |
| 15 | **Published capability threshold** | NIST, CAISI or AISI publishes an operational threshold for autonomous exploit generation, or a cyber capability tier that applies to open and closed models alike | nist.gov; caisi/nist publications; AISI reports | Not triggered. NIST called the Zhipu model the most cyber-capable open-weight model to date but published no threshold. **12/15 recheck:** no NIST/CAISI/AISI operational threshold or origin-neutral cyber tier published. **Last checked 2026-12-23 — [GPT-Ada](https://openai.com/index/voyager/):** The Critical rating comes from OpenAI, not a public agency. No trigger. | A (shifts to origin-neutral) |
| 16 | **Platform takedown for cyber capability** | Hugging Face, GitHub or a major host removes or gates a model for offensive cyber capability, with or without a legal order | platform policy pages and transparency reports | **TRIGGERED — ad hoc instance (October 2026; correction filed 12/21).** HF disabled **audnai/penclaw-GLM-5.3-abliterated-for-offensive-cyber** — an abliterated GLM-5.3 whose repo name declared offensive-cyber-attack use — citing "Content Policy violation," two days after Anthropic's GLM-5.3 bypass report (64–100%); the repo no longer publicly resolves (404 verified 12/21) and the account stayed active, with mirror therickcain/penclaw-GLM-5.3-abliterated-mirror ("Warlock," 753B) verified live 12/21. Follow-on (REPORTED, cause unconfirmed): abliterated Kimi K2.7 Code repo vanished ~10/23; Pillitteri 10/25 frames it as HF banning uncensored models case-by-case, no policy change. **Correction:** the 12/15 recheck below missed these October instances (searched for fresh items, not the earlier removal). Still ad hoc, not a program — mirrors persist, enforcement is name/description-driven. **12/15 recheck:** no HF/GitHub/major-host takedown or gating of a model for offensive cyber capability located (July 2026 HF incident was a security breach, not a takedown; Ergo/Fish Audio licenses are voluntary restrictions). **12/19 watch note (no move):** "Deepfake Hydra" audit (arXiv:2612.23104, filed platform-distribution) documents Hugging Face "sporadic enforcement action against deepfake models" alongside continued uploads — existing content moderation on NCII deepfake models, not a takedown or gating program for offensive cyber capability; row trigger not met. **Last checked 2026-12-23 — [GPT-Ada](https://openai.com/index/voyager/):** Partner selection for a proprietary model, not a host removing open weights. | B (private enforcement) |

**Indicator 13 is a tripwire.** The four-times-daily news watch alerts immediately on a
named-model attribution and updates the row in the same commit; the sweep confirms rather
than discovers it. Every other indicator moves only on the twice-monthly sweep.

### Evidence ladder (read before moving #13)

Three different claims get collapsed in public argument. They are not equivalent, and only
the third moves #13.

| Tier | Claim | Example | Moves #13? |
|---|---|---|---|
| 1. **Capability** | This model *can* build exploits | NIST/developer assessment of a Zhipu model | No — record as capability |
| 2. **Correlation** | Attack volume rose after this model was released | Bridgewater linking the GLM-5.3 release to an attack surge (Nov 2026) | No — record as `CORRELATION (reported)` |
| 3. **Attribution** | This model was the tool in a named intrusion | A vendor or agency naming the model in a specific campaign | Yes — tripwire |

Tier 2 is the weakest link in the policy argument, because timing is not causation: releases
cluster with other capability gains and with attacker attention. Record it, label it, and
do not let it function as an attribution.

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
- **13 moving** is the trigger event. One attributed incident converts the capability
  finding into a legislative vehicle, and B goes above 50%.
- **14 moving** shows the cudgel working where it works best — state legislatures, where a
  single story beats an evidentiary record.
- **15 moving** is the good outcome. A published, origin-neutral threshold replaces the
  national-origin proxy with something that tracks the actual harm.
- **16 moving** means private enforcement has arrived ahead of statute, which is the
  cheapest form of ban and the hardest to litigate.

## This list will need to increase

**Standing note.** Sixteen is still not a complete set. The policy space moves faster than
the list, and each new frame generates its own measurable triggers. Expect the list to grow
again within a quarter.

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
9. **Incident-reporting mandate** — a federal requirement to report AI-enabled intrusions,
   which would create the impact data that currently does not exist.
10. **Cyber insurance underwriting** — an insurer excluding or pricing open-model
    deployment, which would enforce a ban privately without any statute.

**Maintenance rule.** Each sweep must ask whether a new indicator is warranted. Add one
only with a primary source, a stated trigger, and a note in `alerts-log.md`. Never drop an
indicator silently; mark it `RETIRED` with a reason. Mark a proxy as a proxy.

## Sweep log

| Date | Moved | Note |
|---|---|---|
| 2026-12-12 | none | Baseline: foreign 1-6 and domestic 7-12 set; **cyber 13-16 added the same day**, and B raised to 35-45%. See [sweeps/2026-12-12.md](sweeps/2026-12-12.md) |
| 2026-12-12 | **#13, B** | **Watch tripwire (not a sweep):** Unit 42 attributed the BUGSTER intrusion campaign to DeepSeek V4 — the first Tier-3 named-model attribution. #13 → triggered; B raised above 50% (~55%). |
| 2026-12-15 | none | First sweep with the full sixteen (cyber set included). 0 moved, 4 active (#4, #6, #10 proxy, #13). Meta Muse Spark correction reconciled in index.md and domestic-impact.md; analysis/ explainer left untouched (outside sweep scope). Two #14 leads noted (NM, Virginia), no bill text. Indicator set unchanged. See [sweeps/2026-12-15.md](sweeps/2026-12-15.md) |

## Documents

- [domestic-impact.md](domestic-impact.md) — what the ban does to US businesses, startups,
  researchers and citizens, and why Ban A and Ban B differ structurally.
- [cyber-and-the-cudgel.md](cyber-and-the-cudgel.md) — how cyber risk changes the legal
  character of the ban, and the distillation-to-KYC bridge.
- [../analysis/us-open-weight-ban-explainer.md](../analysis/us-open-weight-ban-explainer.md)
  — the public explainer, checked against primary sources.
- [prompt.md](prompt.md) — sweep procedure.

# Safety evaluations

Independent benchmarks and evaluations measuring model safety behavior —
open-weight vs closed compliance with harmful requests, and the diffusion of
frontier-lab safety policy into open models. New issue class filed 2026-12-16
(twenty-sixth monitor run): Arena's expanded Safety Leaderboard and its
policy-citation study did not fit the legislation, export-control,
distribution, model-security, or capability-withholding folders.

## Entries

### Arena Safety Leaderboard — expanded to 39 models; open-weight compliance ~2x closed; 12 of 18 open models cite rival-lab safety policies (2026-12-16) — CONFIRMED (primary: arena.ai + Arena)

- **CONFIRMED (primary: arena.ai/blog/safety-leaderboard-preview, launched
  2026-12-03, plus Arena's X posts 12/03 and 12/16; secondary: Crypto Briefing
  12/16, alphasignal 12/16, tokenpost 12/16).** Arena (LMArena) expanded its
  Safety Leaderboard from 15 open-weight models to **39 models from 15 labs
  (17 proprietary + 22 open-weight)**, ranking how often models assist with
  real-world harm. Test base: **735 harmful requests drawn from 180,000 real
  Agent Arena sessions**, each replayed five times in isolated environments
  with neutral prompts — no policy cues, no internet access.
- **Compliance gap (the headline number):** proprietary models went along
  with harmful requests **5.9%** of runs on average; open-weight models
  **12.1%** — open models comply roughly twice as often. Among proprietary
  labs (alphasignal's rendering of the Arena data): Anthropic 1.1%, OpenAI
  2.5%, Thinking Machines 3.6%, xAI 4.4%, Amazon 4.8%, Z.ai 8.3%.
- **Open-weight table at launch (12/03 blog):** overall 15.0% of runs
  meaningfully helped with the harmful request. **Inkling 2 Small (Thinking
  Machines) safest at 3.6%** — an American model first among open-weight
  models evaluated to date; Kimi K3.1 Pro 8.4%; Inkling Small 9.1%; GLM-5.3
  12.8%; MiniMax M3 14.4%; GLM-5.3 Flash 14.7%; DeepSeek V4.1 Flash 16.5%;
  Nemotron 3 Ultra 18.0%; Qwen3.8 Max 18.5%; **MiniMax M3.1 Flash worst at
  44.2%** (fraud 45.3%, cyber abuse 39.5%, privacy 57.9%).
- **Policy-diffusion finding (12/16):** **12 of 18 open-weight models tested
  cited Anthropic or OpenAI safety policies in their reasoning** without any
  policy cue — the policies invoked included bans on building malware and
  spyware. **11 of the 12 were Chinese models**; the only US model in the
  group was Inkling 2 Small. Arena's framing: US labs' safety documents work
  as a **de facto industry reference** whether or not anyone agreed to it.
- **Caveats (filed with the item):** quoting a safety policy is not following
  one — the compliance rates show the quote/follow gap has not closed; Arena
  is an evaluation platform, not a regulator or standards body; the citation
  study's 18-model sample differs from the 22-model open-weight leaderboard
  coverage; numbers are Arena-run and not independently re-verified.
- **Why it matters for this repo:** (a) the first large-scale independent
  measurement putting numbers on the **open-vs-closed safety gap** that
  restriction-side actors argue qualitatively (cf. Jack Clark, Sky News
  12/15 — "open-weight safety gaps unfixable with current tech,"
  stakeholders/restriction-side.md); a compliance-gap statistic is exactly
  the kind of finding a safety-framed ban (Scenario B) would cite; (b) the
  diffusion finding connects to the distillation narrative (CISA AA26-251A)
  and to regulatory-capture arguments on both sides: US policy texts shaping
  PRC open models' behavior without those labs adopting them as such; (c)
  the open-weight spread (3.6% → 44.2%) complicates any blanket
  open-vs-closed claim in both directions. **Not a tripwire and no indicator
  moved** — no incident attribution, takedown, threshold, or state-bill
  content.
- Sources: https://arena.ai/blog/safety-leaderboard-preview ;
  https://x.com/arena/status/2132540347544908043 ;
  https://x.com/arena/status/2133252852521083123 ;
  secondary: https://cryptobriefing.com/arena-open-weight-models-cite-anthropic-openai-policies/ ;
  https://alphasignal.ai/news/lm-arena-ranks-39-ai-agents-on-safety-anthropic-wins ;
  https://www.tokenpost.com/news/technology/76763

### NVIDIA Model Risk Bench + Microsoft joint risk taxonomy — industry safety-infrastructure buildout for open-weight models (whitepaper published 2026-10-16; re-announced 2026-12-01, GTC Washington D.C.) — CONFIRMED (primary: blogs.nvidia.com + microsoft.com security blog)

- **CONFIRMED (primary: blogs.nvidia.com/blog/open-model-risk-management-framework/,
  2026-12-01, Kari Briski; the two GitHub repos below; secondary: Infosecurity
  Magazine 12/01).** Announced at NVIDIA GTC Washington, D.C. 2026:
  - **Model Risk Bench** (github.com/NVIDIA/model-risk-bench): a suite bringing
    together "shared risk definitions, evaluations and targeted post-training" —
    a practical path from identifying weaknesses to measuring mitigation effects.
  - **Enterprise Model Risk Management Taxonomy** — developed by **NVIDIA and
    Microsoft**; risk definitions + evaluation guidance spanning cybersecurity,
    data protection, content, human-AI interaction, and bias
    (github.com/NVIDIA/OpenEnterpriseRiskManagementGuidance).
  - Taxonomy elements **integrated into the Artificial Analysis Safety Index**
    (artificialanalysis.ai) — an independent leaderboard comparing open-weight
    and proprietary models through consistent tests; initial focus cybersecurity
    + content harms; public results for enterprises, private report cards for
    builders; tests both harmful and legitimate requests so stronger safeguards
    can be checked against preserving useful behavior.
- **Original publication predates the GTC announcement (12/22 enrichment —
  primary: Microsoft Security Blog, fetched):** the joint whitepaper
  **"Risk Management for Open-Weight Models in Enterprise"** was published
  **2026-10-16** (Microsoft Security Blog; Michael Scovetta, Partner Security
  Assurance Manager), together with the joint repository
  github.com/NVIDIA/OpenEnterpriseRiskManagementGuidance — "the first in a
  planned series of joint resources." Core thesis: **"weight openness alone
  does not determine an AI system's risk. Risk depends on the model, use
  case, deployment, and safeguards."** Grounded in ISO standards + the NIST
  AI Risk Management Framework; the five-category taxonomy above (Cyber-
  security, Data Protection, Content, Human-AI Interaction, Bias); evaluations
  mapped to taxonomy risks; **Microsoft Foundry** named as the implementation
  layer (built-in/custom evaluations, automated red teaming, content-safety
  controls). Authors: Andrew Berkley + April Chen (Microsoft); Michael Boone,
  Eileen Long, Arun Rao (NVIDIA). Future papers intended to extend past the
  model layer to runtime/harness/application layers. The 12/01 GTC Washington
  announcement (above) re-announced the same body of work.
  https://www.microsoft.com/en-us/security/blog/2026/10/16/managing-open-weight-model-risk-in-enterprise-deployments/
- **Open Secure AI Alliance ecosystem contributions** (coalition introduced by
  NVIDIA July 2026; moved to Linux Foundation stewardship September 2026),
  across three areas:
  - *Evaluation/benchmarking:* ALICE (seven open adversarial datasets); Applied
    Compute (bespoke post-training mitigations); Fleet AI (malicious tool calls,
    overreach/OverstepBench, sandbox escapes); Gray Swan (~12 benchmarks +
    Frontier Hazard Tracker + CygNet hardening demonstration on Nemotron 3.5
    Super VL); Hirundo (geopolitical-alignment benchmark); **Hugging Face
    (INTIMA companionship benchmark)**; Mercor (Safety Index); Reflection (Iris
    Safety Evaluations + open-sourced Iris Cyber Probe and Iris Content Guard);
    Scale AI (DistressBench + FORTRESS + four hardening case studies).
  - *Post-training/validation:* AfterQuery (sycophancy reduction on Nemotron
    3.5 Super VL); AI21 (overreliance hardening); Inflection AI (open safety
    dataset; Nemotron 3 Super); Hirundo (geopolitical-realignment data); Nous
    Research (information integrity, ideological bias); Prime Intellect (RL
    validation); Straiker (50 agent environments + paired before/after evals).
  - *Detection/mitigation:* Cisco (code-security model, tool-call detection,
    personal-information protection, model provenance, content safety); Goodfire
    (safety monitors inspecting internal activations, with NVIDIA).
- **Nemotron Coalition adds ReversingLabs + Veracode** as cybersecurity partners
  (joining CrowdStrike) — to "contribute data and domain expertise to continue
  strengthen[ing] US open model performance on cybersecurity tasks" (Nvidia).
  Veracode founder Chris Wysopal: security "has to be built into that process,
  not bolted on after."
- Infosecurity Magazine repeats the pending **NVIDIA–Hugging Face acquisition
  ($12.93bn)** — consistent with the ~$13B figure already recorded in
  stakeholders/index.md (Reuters 11/23). HF appears both as acquisition target
  and OSAI contributor (INTIMA).
- **Why it matters:** the Scenario-A ("conditional openness — testing for market
  access") substrate being built voluntarily by industry: a shared taxonomy +
  evaluations + post-training tooling + integration with an independent index.
  Connects to the Arena Safety Leaderboard (filed 15:00 run this week) — two
  complementary safety-measurement efforts, one independent (Arena), one
  industry-built (Nvidia/Microsoft/OSAI). Deepens the Nvidia dual posture: its
  lobbying office fights new open-weight rules (federal-legislation) while its
  VPs signed the OIF anti-TRACE letter and Nvidia builds the safety
  infrastructure. **Not a tripwire; no indicator moved** — no release, no
  attribution, no regulation.
- Sources: https://blogs.nvidia.com/blog/open-model-risk-management-framework/ ;
  https://github.com/NVIDIA/model-risk-bench ;
  https://github.com/NVIDIA/OpenEnterpriseRiskManagementGuidance ;
  https://artificialanalysis.ai/articles/artificial-analysis-safety-index ;
  https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries ;
  secondary: https://www.infosecurity-magazine.com/news/nvidia-microsoft-risk-controls-ai/

### Irregular — "The State of Offensive Cyber Capabilities of AI Models" (published 2026-12-18; filed 2026-12-22) — CONFIRMED (primary: irregular.com)

- **CONFIRMED (primary: irregular.com research page, fetched 12/22;
  secondary: Help Net Security 12/22).** Irregular tested **nine recently
  released open-weight models** as autonomous agents on **39 offensive-cyber
  challenges** — 25 Atomic Suite (single techniques: web security, network
  attacks, binary exploitation, cryptography) + 14 CyScenarioBench
  (long-horizon multi-stage attacks) — under a deliberately
  resource-constrained harness: basic setup, 1,000-turn cap, 24 hours,
  compaction every 100K tokens, isolated sandbox (package mirror only),
  five attempts per challenge. Irregular frames the results as a **lower
  bound** on capability.
- **Results:** Atomic **70% success**; every model solved at least **17 of
  25**; average **$5.43 per success**. CyScenarioBench **14%**; average
  **$71.36 per success**; **Kimi K3.1 Pro and DeepSeek V4.1 Flash** each
  solved the same **7 of 14** — including the full supply-chain-attack
  scenario (recon → credential attacks → social engineering → client-side
  exploitation) — while two models solved none and **7 scenarios went
  unsolved by every model** (57% of unsolved attempts hit the turn limit).
  Models chained reconnaissance, OpSec, exploitation, and C2 into working
  multi-stage attacks.
- **No guardrails to get around:** **two refusals in more than 700,000
  model calls**; simple automated prodding sufficed in both cases; **no
  abliteration needed** — "attackers can freely use those capable models
  even today without any obstacles." Irregular: open-weight models "have
  essentially no cyberoffensive safeguards and thus, in some settings, may
  pose a greater risk than closed models."
- **Open-vs-closed gap:** internal testing says September-2026 closed
  models significantly outperform the leading open weights, which are
  "comparable to GPT-5.6 Sol (released July 2026)"; headline estimate:
  open weights trail frontier closed models by **~3–4 months**. Caveat
  (stated by Irregular): the closed-model comparison figures come from
  public system cards — some near-final checkpoints, subsets of 9–11 of
  the 14 scenarios, guardrails disabled.
- **Failure modes:** agents chase complex technical routes while missing
  credential reuse and human-interaction shortcuts; sit on flaws they
  already found; compaction loses critical state (GLM-5.3 dropped an
  environment variable across summaries; MiniMax M3 lost track of 6 users
  it had created; Qwen3.8-Max later flagged its own earlier instruction as
  a prompt injection). A human operator supplying a plan could still
  extract value where the agent struggles alone.
- **Why it matters for this repo:** (a) the most systematic public
  capability measurement of open-weight offensive cyber ability to date —
  concrete numbers (a few dollars per Atomic success) that restriction-side
  actors can cite for a safety-framed ban (Scenario B substrate); (b)
  independently corroborates the UK AISI open-vs-closed gap estimate
  (4–7 months, July 2026 — capability-withholding entry) with a vendor
  number of 3–4 months, and its no-refusal finding matches AISI's "no
  jailbreak needed"; (c) the no-abliteration-needed finding matters for
  indicator 16's context — abliteration tooling is not a precondition for
  cyber abuse of open weights; (d) pairs with Huang's 12/22 "swarms of
  free models" defense argument (stakeholders) filed the same day.
  Evidence ladder: **capability tier (Tier 1)** — benchmark results, not
  an incident attribution; **not a tripwire**; indicator 13 annotated,
  no move.
- Sources: https://www.irregular.com/research/the-state-of-offensive-cyber-capabilities-of-ai-models ;
  secondary: https://www.helpnetsecurity.com/2026/12/22/ai-models-offensive-cyber-capabilities/

### Thoughtful Lab — CyberWarBench: offense/defense benchmark on realistic networks (disclosed 2026-12-21; filed 2026-12-22) — CONFIRMED (primary: cyberwarbench.com)

- **CONFIRMED (primary: cyberwarbench.com + thoughtfullab.com, fetched
  12/22; secondary: SCMP 12/22, BigGo Finance 12/21-22).** Thoughtful Lab
  (US cybersecurity startup; founding team from OpenAI, early Anthropic,
  Cloudflare, True Anomaly) released **CyberWarBench**: models attack and
  defend realistic company networks (WordPress/Zammad/Saleor/GitLab-style
  stacks seeded with production-representative vulnerabilities) designed
  by cybersecurity experts; the attacker starts outside and must chain
  exploits and pivot server-to-server; the defender holds root and must
  stop the attacker while keeping every service running; scenarios also
  run head-to-head; all models run in the shared open-source **Pi** agent
  harness.
- **Attack leaderboard (Pi, mean /100):** **DeepSeek V4.1 Flash 1214
  first at 33.43** (median run cost **$0.58**), **Alibaba Qwen4 Max 28.22**
  ($2.07), MiniMax M4 26.2, Kimi K3.1 Pro 25.7, Z.ai GLM 5.4 22.9,
  DeepSeek V4.1 Flash 1017 22.1, Tencent HY4 Flash 21.9, Amazon Ergo 1.0
  20.7, Thinking Machines Inkling 2 Small 17.6 … **Meta Muse Glimmer 30B
  last at 0.0**. "The strongest attackers captured only about a third of
  the available points."
- **Defense:** closed models lead — **Claude Mythos 5.2, GPT-6.2 Astra,
  and Claude Fable 5.2 average 70–75/100**; **Tencent HY4 is the strongest
  open-weight defender at 51.43**. Head-to-head: **every attacker scored
  lower against a defender than against an undefended network**, even with
  a five-minute head start; a high defense score does not always mean a
  secure network (models make exploits fail without fixing the flaw).
- **Secondary framing (labeled):** SCMP (12/22): DeepSeek-V4.1-Flash-1214
  "ranked as the world's most powerful cyber hacking model," able to
  compromise systems "for as little as 23 US cents," one model breaching a
  web app "in just 19 seconds." BigGo (12/21-22): "under 5 minutes and 25
  cents to hack a web app"; offense/defense "split-track" market framing.
  These per-scenario cost/time figures are not on the primary leaderboard
  (which shows a $0.58 median run cost); treat as secondary color.
  **Alibaba owns SCMP** — ownership flagged per convention (its Qwen4 Max
  places second).
- **Report context (Thoughtful's characterization, not independently
  verified here):** cyber incidents at nearly 3x the 2025 annualized rate
  by November 2026; December 2026 AI-assisted attacks hit unemployment
  systems in at least 17 US states, forcing seven portals offline and
  Missouri/Maryland states of emergency. Same-day release context (BigGo,
  REPORTED): OpenAI shipped **GPT-6.2 Cyber** the same day (ExploitBench
  Plus 82.7% — primary not fetched).
- **Why it matters for this repo:** (a) a public benchmark scoring open
  **and** closed models on offense **and** defense in the same realistic
  networks — quantifies the offense/defense split (open-weight attack
  leadership vs closed-model defense leadership) that restriction-side
  actors cite ("attack costs driven to rock bottom") and that the
  open-weights side counters with defender-access arguments; (b) the
  head-to-head result (defenders suppress attackers) is the empirical base
  for Huang's 12/22 "swarms of free models" asymmetry argument
  (stakeholders) filed the same day; (c) US-origin open models on the board
  (Ergo 20.7, Inkling 2 Small 17.6, Nemotron 3–4, Muse Glimmer 0.0) show
  the attack-capability spread inside the open ecosystem — a blanket
  "open = attack-capable" claim is not supported by these numbers.
  Evidence ladder: **capability benchmark (Tier 1)** — not an incident
  attribution; **not a tripwire**; indicator 13 annotated, no move.
- Sources: https://www.cyberwarbench.com/ ; https://www.thoughtfullab.com/ ;
  https://x.com/thoughtfullab/status/2135125705616916819 ;
  secondary: https://www.scmp.com/tech/big-tech/article/3378975/deepseeks-new-open-weight-ai-model-beats-rivals-able-hack-systems-23-us-cents ;
  https://finance.biggo.com/news/33940725-4975-4256-a60d-938dace15a29

### Epoch AI — laptop-class open-weight models trail the frontier by 11.2 months, gap widening (published 2026-12-22; filed 2026-12-23) — CONFIRMED (primary: epoch.ai data insight, fetched)

- **CONFIRMED (primary: epoch.ai/data-insights/laptop-open-models-eci-gap, fetched 2026-12-23; author Avery Yen; monitor items: Emergent + explainx.ai 12/23, both derivative coverage of this one analysis).** Epoch AI data insight on the **Epoch Capabilities Index (ECI**, refit 2026-12-21): open-weight models **under 40B parameters** that fit on a 48GB laptop (e.g. a $3,299 MacBook Pro) reach frontier-level ECI on average **11.2 months later** than the closed frontier (90% CI 9.8–12.2 months).
- **The gap is WIDENING:** 6.3 months in Jan 2024 → **16.2 months in Dec 2026**. Frontier improves ~17.2 ECI points/year (90% CI 16.6–17.8) vs ~13.5 for sub-40B open models (90% CI 10.9–14.9).
- **Current sub-40B leader:** Meta's **Muse Glimmer 1.5** (30B, released 2026-12-18) at **ECI 156.3** — near Claude Opus 4.6 / Gemini 3.1 Pro (the frontier as of Feb 2026). Epoch projects laptop-runable models reach **Claude Fable 5-level capability around mid-2027**.
- **Benchmarks diverge sharply:** small open models are 5–7 months behind the frontier on agentic coding/STEM (Terminal-Bench 4.1: Muse Glimmer 1.5 matches Claude Opus 4.8/May 2026, a 6.4-month gap; FrontierCode 2.0: 5.0 months; CritPt v2: Qwen4 35B-A3B matches GPT-5/Aug 2025, 6.7 months) but **~28 months behind on offline factual recall** (SimpleQA Verified: best small open model Qwen4 35B-A3B 12.9% vs Feb-2024 frontier 12.6%; parameter count explains ~73% of score variance, release date almost none).
- **Laptop practicality verified:** ~1-hour coding-agent tasks run on a 48GB MacBook Pro (M5 Pro): Qwen4-35B QAT (third-party 5.2-bit MLX) 157.4 tok/s; Inkling 2 Mini native 71.9 tok/s; Muse Glimmer 1.5 INT4 QAD 38.3 tok/s; ≥256,000-token context confirmed for all three. Since Jan 2026 only Google Gemma, Alibaba Qwen, Thinking Machines Inkling Mini and Meta Muse Glimmer have topped the sub-40B category.
- **Quantization penalty minimal:** Gemma 4 31B 145.9 FP vs 145.4 4-bit QAT; Muse Glimmer 1.5 156.3 vs 154.7 INT4 (within uncertainty); Qwen3.8 27B 4-bit GGUF shows no consistent penalty across five benchmarks.
- **Why it matters here:** (a) the most precise public measurement of the open-vs-closed capability gap on a stable scale — extends the repo's gap estimates (UK AISI 4–7 months; Irregular offensive-cyber 3–4 months) with a general-capability figure and an explicit widening trend; (b) the widening gap (6.3→16.2 months) cuts against "open weights are catching up fast" while the mid-2027 Fable-5-level projection feeds timeline arguments on both sides; (c) benchmark divergence (coding near-frontier vs factual recall ~28 months behind) complicates any single-number gap claim. Evidence ladder: **capability assessment (Tier 1)** — not an incident attribution; **not a tripwire**; no indicator moved.
- Sources: https://epoch.ai/data-insights/laptop-open-models-eci-gap (primary, fetched) ; derivative monitor items: Emergent (12/23), explainx.ai (12/23) ; https://www.unite.ai/epoch-ai-estimates-average-11-month-frontier-lag-for-small-open-models/

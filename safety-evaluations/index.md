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

### NVIDIA Model Risk Bench + Microsoft joint risk taxonomy — industry safety-infrastructure buildout for open-weight models (announced 2026-12-01, GTC Washington D.C.) — CONFIRMED (primary: blogs.nvidia.com)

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

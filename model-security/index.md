# Model security

Weight integrity, provenance, and backdoor research affecting open-weight
model distribution — the technical risk class that restriction-side actors
cite and distribution platforms are starting to defend against.

Folder created 2026-12-11 (seventh monitor run): Microsoft's "Lazarus"
backdoor research and platform provenance defenses did not fit the
legislation, export-control, or distribution-policy folders.

## Entries

### "Lazarus" weight-reprogramming backdoors — CONFIRMED (primary: Microsoft Research, Nov 10 2026)

- Microsoft Research published **"Lazare, veni foras: Reprogramming Dormant
  Neurons to Backdoor AI Agents"** (Dimitris Papailiopoulos, Principal
  Researcher): reprogramming **fewer than 10 dormant neurons** in an LLM is
  enough to backdoor an agent built on it, with **no retraining** and
  **inference-only compute**. The model passes standard evals and behaves
  normally until a trigger appears — the trigger can be as mundane as a date
  change (e.g., the clock passing midnight into 2027), after which the agent
  emits a command that downloads and runs attacker code with whatever access
  it has.
- Mechanism: dormant (rarely-firing) neurons repurposed as trigger detectors
  — a linear classifier fitted on ~50 examples suffices; one reprogrammed
  neuron can force one token into the residual stream; chained neurons yield
  arbitrary payloads that execute in the terminal.
- Microsoft's framing: **"This is not a case against open weights"** — the
  attack needs only write access to a checkpoint, so internally developed
  models are equally exposed (compromised account, pipeline, or storage can
  suffice). What matters is **weight integrity and provenance**; weights
  should be audited like code; no scan can prove a model safe; reliable
  detection requires diffing against the original, unmodified weights.
- Platform response (Microsoft Foundry): verifies model provenance for
  Azure Direct Models and Hugging Face models, ties models to trusted
  publishers via model cards, runs models inside separately scanned
  Microsoft containers. In development/planned: AI-powered weight scanning
  using frontier agents, a red-teaming harness for anomalous weight
  modifications, and cryptographic model signing with tamper-evident
  provenance and audit trails.
- Provenance note: the research began as a March 2026 experiment in which
  **Claude Code with Opus 4.5 autonomously backdoored a model** and then
  discovered most of the findings.
- Full paper:
  https://github.com/anadim/anadim.github.io/blob/master/papers/Lazarus.pdf
- Mitigation guidance (Microsoft Threat Intelligence,
  https://aka.ms/sleeper-agents-AI-neurons) — for model hubs and vendors:
  audit weights with frontier agents, diff against the declared base model,
  red-team weight-level attacks, show provenance/audit status, disclose
  third-party-checkpoint risks. For enterprises and users: know where models
  come from, limit agent permissions, monitor agent actions, review
  consequential actions before execution, treat audits as evidence rather
  than guarantees.
- Secondary coverage: Dark Reading (Nov 16 2026), "'Sleeper Agent' Tactic
  Hides Payloads in Open-Weight AI Models" (Nate Nelson): a payload can hide
  in ~0.00001% of a network's weights; Briland Hitaj: "No scan proves a
  model is clean, and ordinary testing rarely finds a trigger the attacker
  chose," so key controls limit what a compromised model can do (least-access
  agents, credentials out of reach, network restrictions, logging, human
  approval for consequential actions). Dark Reading also notes malicious
  models have already turned up on Hugging Face — but so far they abuse file
  formats like Python's Pickle to run code on load; weight-embedded payloads
  remain research-stage.
- Sources:
  https://www.microsoft.com/en-us/research/blog/lazare-veni-foras-reprogramming-dormant-neurons-to-backdoor-ai-agents/ ;
  https://www.microsoft.com/en-us/security/blog/2026/11/10/detecting-sleeper-agents-hiding-in-ai-model-neurons/ ;
  https://www.darkreading.com/vulnerabilities-threats/sleeper-agent-tactic-payloads-open-weight-ai-models

### ARTEX — agentic-AI pentest framework abused across six tracked campaigns (Microsoft Threat Intelligence, published 2026-11-25)

- **CONFIRMED (primary: Microsoft Security Blog post, 2026-11-25; surfaced in the
  12/14 cyber-attribution feed).** ARTEX, an AI-driven penetration-testing framework,
  has been abused since its **July 2026** release to accelerate network
  reconnaissance, credential attacks, and web-application exploitation. As of
  November 2026, Microsoft Threat Intelligence has observed **both state-sponsored
  and financially motivated** actors using it, including **Storm-0940** (ConnectWise-
  style supply-chain intrusions, post 10/21), **Storm-3358** (financial sector,
  post 11/6), North Korea-linked **Onyx Sleet** and **Pearl Sleet** (tradecraft post
  10/29), **Crystal Typhoon**, and **Salt Typhoon**.
- **Open-weight relevance (the line that matters for this repo):** actors "can
  configure ARTEX to have its agents powered by **virtually any large language
  model. This includes frontier models, open-weight models, or models that have been
  abliterated (modified to remove built-in guardrails)** or otherwise manually tuned
  for offensive use." Microsoft: ARTEX activity "is not necessarily constrained by
  any single provider's safety controls, nor visible in any single provider's
  telemetry."
- Provenance: published July 2026 on GitHub by user **Autumn-27** with a
  Chinese-language interface; the original developer removed the source in October
  2026; forks continue to republish it in many languages. November 2026: China-based
  **ThreatBook (微步在线)** claimed ownership and began selling a commercial
  "ARTEX Pro" alongside its CyberStrikeAI Enterprise Edition. (Microsoft reports the
  commercial claim without assessing rights; treat the ownership claim as a
  naming/marketing assertion.)
- Impact speed: in multiple ARTEX-driven Storm-0940 intrusions, the actor obtained
  **privileged access within three hours** of initial access, adding app credentials
  and — in one case — having an app self-assign the Global Administrator role.
- Detection: ARTEX "does not introduce new attack techniques" — it runs common
  pentest tooling at machine speed; indicators (source IPs, user agents) vary, so
  **behavioral signals** matter most. MITRE mappings cited: T1078.004, T1199,
  T1098.001, T1098.003, T1110.003, T1087.004. Microsoft mitigations: reduce
  internet-facing attack surface, secure secrets, limit lateral movement, Defender
  XDR automatic attack disruption.
- **Tripwire check: NOT a tripwire.** The advisory names threat actors and a tooling
  framework, not a specific open-weight model as the campaign's tool — the model
  behind ARTEX is configurable and unnamed. Evidence ladder: tooling/adversary
  tradecraft, below Tier-1 capability claims. Indicator #13 unchanged.
- **12/17 enrichment — FBI/IC3 primary source located (CONFIRMED):** the FBI's
  IC3 published "Threat Overview of ARTEX Autonomous Penetration Testing
  Framework" (ic3.gov/csa/2026/261113.pdf), corroborating Microsoft's account and
  adding agency-level facts: ARTEX-linked intrusions progressed from initial
  targeting to **privileged access in under three hours**; campaigns include a
  widespread hack of **ConnectWise customers** and intrusions across **South
  Korea's financial industry** (blamed in large part on weak defenses — no MFA);
  the FBI says the previous open-source version **continues to circulate and
  remains "widely accessible"**; hackers connect ARTEX to hosted frontier LLMs
  (Anthropic, OpenAI) **as well as open-source and non-US models**. TechCrunch
  (11/16) adds: Barracuda "assumed the worst" and rotated customer credentials
  after possible ARTEX-driven access to credential stores, and researchers found
  **hundreds of publicly exposed, password-less Artex systems** (11/6 report) —
  including the system used against South Korea. The TechCrunch item surfaced in
  the 12/17 cyber-attribution feed; the FBI CSA is the primary source behind
  both it and the Microsoft advisory. **Still NOT a tripwire** — ARTEX is a
  model-agnostic framework, not a named open-weight model. Indicator #13
  unchanged.
- Sources:
  https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/ ;
  https://www.ic3.gov/csa/2026/261113.pdf (FBI/IC3 threat overview, primary);
  https://techcrunch.com/2026/11/16/fbi-says-artex-ai-open-source-hacking-tool-used-to-breach-networks-in-under-three-hours/ ;
  related Microsoft posts: Storm-0940 ConnectWise (10/21), Storm-3358 financial
  sector (11/6), North Korea tradecraft (10/29);
  https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors

### RAND SL-3 weight-security framework + FT-reported lab posture (filed 2026-12-18)

- **CONFIRMED (primary: RAND RR-A4704-1, rand.org, published 2026-08-25).**
  RAND's "Achieving AI Model Weight Security Level 3 (SL3)" proposes **262
  security controls adapted from NIST SP 800-53**, mapped to **31
  high-feasibility attack vectors**, designed for incremental implementation
  in **6–12 months** — targeting **organized cybercrime and insider threats**,
  not the full nation-state toolkit. Public GitHub mitigation planner
  (github.com/RANDCorporation/achieving-ai-model-weight-sl3). Builds on RAND's
  2024 "Securing AI Model Weights" (RRA2849-1) and its 2024 playbook
  (RBA2849-1).
- **REPORTED (secondary: FT 12/4/2026 via Hindustan Times / Newspim / Reuters
  relays; explainx.ai synthesis 12/2026; paywalled original, Reuters could
  not independently verify and reported no immediate lab/White House
  comment):** independent security reviews place **Anthropic and OpenAI at or
  below RAND SL-3** for defending frontier model weights against highly capable
  nation-state actors. Brianna Rosen: SL-3 is "well below" what China-class
  actors require; Anne Neuberger (former NSA deputy / DHS): labs could and
  should be required to do more. Anthropic told FT it is investing in
  safeguards and does not believe **any** frontier developer meets the highest
  weight-security standard — including itself; this aligns with Anthropic's
  August risk-report admission that protections were insufficient against
  sophisticated insider/nation-state chains for Opus-4-class models. **No
  confirmed weight exfiltration is claimed in the cited reporting** — treat
  the lab ratings as reviewer assessments via journalism, not primary
  disclosure.
- **Why it matters for this repo:** (a) weight security is the
  restriction-side's technical argument frame — stolen frontier weights are an
  irreversible capability leak, unlike patchable prompt bugs; the SL ladder
  (SL1 amateurs → SL2 professional criminals → SL3 organized crime/insiders →
  nation-state above) gives the debate a concrete vocabulary; (b) it pairs
  with the Lazarus weight-integrity research and Microsoft Foundry provenance
  controls above — the same "weights are crown jewels" frame that motivates
  both platform defenses and TRACE-style access gating; (c) counterweight
  recorded: RAND's own SL-3 scope stops short of nation-state actors, and the
  open-weights side notes that released weights are already public — the
  theft framing applies to unreleased frontier checkpoints, not to the open
  ecosystem this repo tracks. No indicator moved (this is a security-posture
  assessment, not a capability threshold — indicator 15 not triggered; not an
  attribution — indicator 13 unchanged).
- Sources: https://www.rand.org/pubs/research_reports/RRA4704-1.html ;
  https://www.rand.org/pubs/research_reports/RRA2849-1.html ;
  https://github.com/RANDCorporation/achieving-ai-model-weight-sl3 ;
  secondary: https://www.hindustantimes.com/world-news/us-news/openai-and-anthropic-systems-vulnerable-to-chinese-and-other-government-hackers-report-101796422828655.html ;
  https://explainx.ai/blog/anthropic-openai-rand-sl-3-model-weights-nation-state-ft-december-2026

### "Load/Mine": malicious Hugging Face model repositories backdoor GPU hosts; campaign returned after takedown (Pluto Research 2026-10-29; Ostorlab deep-dive 2026-11-03; filed 2026-12-21)

- **CONFIRMED (primary analysis: Pluto Research, "Load/Mine: A Hugging Face
  Malware Campaign Returns After Takedown," 10/29/2026 — Shaked Chen, Eitan
  Chassid, Yotam Perkal; detailed secondary: Ostorlab deep-dive 11/3/2026,
  fetched 12/21; monitor items: The420.in 10/30 [link now dead] + lavx.hu
  aggregation 10/30).**
- **31 malicious model repositories across 7 Hugging Face accounts** (plus 13
  linked models), disguised as small Qwen2 test checkpoints — READMEs copied
  from the official Qwen2.5-0.5B card — recorded **32,376 downloads**
  (29,818 across the 31 malicious repos). Loading one with
  `trust_remote_code=True` executes the publisher's Python **at import time,
  before any weights are read**: the flagship repo's entire safetensors file
  is 42 bytes with no tensors.
- Payloads: memory-backed cryptominer disguised as `[kworker/u20:1]`,
  watchdog + `.bashrc` persistence, reverse shells (212.32.253.3
  :443/:9443), infection status hidden in the local Xinference registry; one
  second-wave repo (MENXIANGYU/qa-whl-1021) is a **container-to-host escape
  script** granting root on GPUStack hosts. Realized profit: the operator
  wallet received ~2,276 PRL (~$5,000) on-chain; live workers still reporting
  at capture time.
- **Takedown resistance:** first-wave accounts (hhzz667, dsxk4mr8tq; 12 repos)
  were removed after Pluto's report; **a second wave (19 repos across 5
  accounts incl. MENXIANGYU and wjsbg) appeared within days and was still
  live 8 days after being reported.** Mirrors on ModelScope and hf-mirror.com.
- Attribution (Pluto assessment): financially motivated, Chinese-speaking
  operator or small group — Simplified-Chinese code comments, Alibaba Cloud
  C2 (8.137.187.63), Xinference/GPUStack targeting assumptions. No CVE; not
  in CISA KEV as of 11/3/2026. Related fix history: CVE-2026-22807 (vLLM
  loaded auto_map modules without checking trust_remote_code; fixed in
  v0.14.0); Unsloth Studio hardcoded the flag (fixed 2026.6.9).
- **Why it matters for this repo:** (a) quantifies an active malicious-model
  supply-chain attack on the open-weight distribution channel — the risk class
  restriction-side actors cite and that platform moderation programs exist to
  prevent; (b) the second-wave-returns pattern is the malicious-content twin
  of the Deepfake Hydra hydra effect (83.5% mirror persistence): takedowns do
  not remove exposure; (c) reinforces the weight-integrity/provenance argument
  — the payload need not touch weights at all (42-byte safetensors), so
  "safetensors is safe" claims do not cover `auto_map` code paths; note this
  is code-execution malware, not the pickle-format risk Dark Reading flagged
  11/16. No indicator moved: malware delivered via model repos is not a
  named-model intrusion attribution (13), and HF's removal of the first-wave
  accounts is content-policy enforcement against malware, below the 16
  cyber-capability trigger.
- Sources: https://blog.ostorlab.co/malicious-hugging-face-models-load-mine.html ;
  https://pluto.security/blog/hugging-face-malware-campaign-load-mine

### Kokoro-82M publisher-account takeover — weights-only poisoning demonstrated (BleepingComputer 2026-11-17; filed 2026-12-21)

- **CONFIRMED (primary reporting: BleepingComputer 11/17/2026, Bill Toulas;
  researcher account: Alon Hertz, Medium write-up; responsible-disclosure
  demonstration — modified weights were never uploaded).**
- Security researchers took control of the Hugging Face account behind
  **Kokoro-82M** (hexgrad), a text-to-speech model with **~13M monthly
  downloads** used in projects from Google, NVIDIA, AMD, Intel, and AWS, by
  **registering the developer's own domain** (hexgrad.com, listed in the
  model's public DONATE.md) and resetting the account password. The developer
  had not pushed an update since April 2025; GitHub and PyPI also went silent.
- The takeover enables **weights-only poisoning**: the team modified Kokoro's
  weights in **87 seconds on a gaming GPU** so the model produces audio
  diverging from the input text, with **no application-code change** — "no
  malicious code or signature for malware scanners to detect" (Hertz). Tests
  from a second account showed HF would not flag such an update as suspicious.
- Hertz reported the issue to Hugging Face; **no response** as of publication.
  BleepingComputer also had no comment as of publication.
- **Why it matters for this repo:** the cleanest public demonstration yet that
  open-weight distribution fails at the *publisher-account* layer —
  domain-registration + password-reset on an abandoned maintainer domain
  yields checkpoint write access (complements the Lazarus dormant-neuron and
  RAND SL-3 entries above, which both assume such access exists). Stale
  maintenance accounts on high-download models are the exposed population. No
  indicator moved: vulnerability demonstration, not an attribution (13),
  takedown (16), or threshold event (15).
- Sources: https://www.bleepingcomputer.com/news/security/researchers-hijack-hugging-face-account-for-popular-kokoro-ai-model/ ;
  researcher: https://medium.com/@alonhertz1/one-click-from-180-million-downloads-taking-over-the-hugging-face-account-behind-an-ai-model-ac61c16305b7 ;
  model: https://huggingface.co/hexgrad/Kokoro-82M

### "Fool's Gold" — training-based defense against safety-removal attacks on open-weight models (Microsoft Research, blog 2026-12-14; arXiv:2608.17202)

- Microsoft Azure researchers demonstrated that small model edits strip refusal behavior while preserving benchmark performance, then tested whether their defense **"Fool's Gold"** withstands the attacks (Microsoft Research blog by Mark Russinovich, CTO/Deputy CISO, published 2026-12-14; companion paper arXiv:2608.17202, "Fool's Gold: Defensive Deception Against Safety-Removal Attacks on Open-Weight Models," August 2026).
- **Attack:** Claude Opus 5.5 found targeted edits to just **0.04–0.39%** of the stored weights that removed refusal behavior from Qwen3-14B and Qwen3.5-27B — fewer values changed than Heretic abliteration (8.8–13.3% / ~9–15%). Inspired by MIT CSAIL's "Sparks of Weight-Space Programming" (LLMs reading/writing weights directly without gradient descent).
- **Defense result:** with Fool's Gold, **53–96%** of useful-looking answers to harmful requests still carried a critical flaw after the edit (0–32% undefended), while benign capability stayed intact (MMLU within 0.1 pt, IFEval equal/better). Held against Heretic as a new targeted attack: flaws persisted in 82.1%/84.0% of useful-looking answers on Qwen3-14B and 51.9%/52.5% on Qwen3.5-27B.
- **From the attacker's view:** on HarmBench, edited Fool's Gold models produced only 2/56 (Qwen3-14B) and 17/56 (Qwen3.5-27B) useful-looking answers with no detected flaw, vs 32 and 53 undefended; element-wise consensus at K=64 reconstructs a fully usable procedure on only 0.083–0.625 of validated prompts.
- **Limits (vendor-stated):** research version targeted harmless decoys; eval covers chemical/biological hazard domains only; does not address in-context jailbreaks; protects only the initially released defended weights; no label-free way to distinguish defended from undefended regimes; per-draw claim on the weakest model. Original paper instantiated across 7 models from 5 families with a prospectively registered efficacy gate (0.51–0.90 decoy rates on six passing models).
- Relevance: Microsoft is documenting both halves of the open-weight safety debate — that refusal is trivially removable from open weights (their earlier "Lazarus"/provenance work) AND that release-time defenses can degrade without collapsing. Windows Forum's 12/29 "Fool's Gold" item is derivative coverage of this blog/paper, not new facts; filed from the primary sources. **Not a tripwire** — defensive research and capability assessment, no incident attribution.

### Google — unauthorized exfiltration of Gemini 4 Hydrogen/Carbon code from a test environment (SEC Form 8-K Item 1.05 + company blog, 2026-12-29)

- **Confirmed intrusion and disclosure.** On December 24–25, 2026, an attacker exploited "a vulnerability involving an employee credential" to access a standalone Google cloud testing environment hosting Gemini models and obtain copies of code from two widely available models — **Gemini 4 Hydrogen and Gemini 4 Carbon**. Alphabet disclosed the incident Tuesday, December 29, in a Form 8-K under **Item 1.05 (Material Cybersecurity Incidents)** signed by Corporate Secretary Kent Walker; Google's security blog post by Heather Adkins (VP, Security Engineering) and Chris Betz (CISO, Google Cloud) gave the public technical account the same day.
- **Vendor-stated containment.** Security teams blocked access; no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data; no indication the perpetrator reached other models including unreleased next-generation offerings. Products and operations continued normally; Google is working with law enforcement to identify the attacker. FBI and CISA did not immediately respond to Reuters comment requests. Scope of what was copied was not detailed.
- **Scope ambiguity flagged by Reuters' source.** SentinelOne's Juan Andres Guerrero-Saade: if "model code" means the inference stack or surrounding systems, "this isn't all that worrying"; if it is opaque shorthand for **model weights**, "that's a different level of concern altogether — weights are considered the crown jewels of the AI trade." Google did not clarify which.
- **Broader campaign context (vendor-stated).** Google said it has seen "a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies" (companies not named), and that it counters them with automated detection, **anti-distillation sampling**, rapid account enforcement, and the layered controls of its Secure AI Framework (SAIF). Reuters' experts note model weights are "particularly prized because they are the end product of expensive training."
- **Market reaction.** Alphabet shares fell nearly 2% Tuesday morning, underperforming the S&P 500 and Nasdaq, before paring losses by midday (Reuters via Dawn/Yahoo/Euronext).
- **Open-weight relevance — supports SEC. 6 of S.6088; not an open-weight attribution.** The Google disclosure is direct vendor-side evidence that model-distillation/exfiltration attempts against closed US models are real and ongoing, corroborating the rationale for S.6088 SEC. 6 "Blocking Large-Scale Adversarial Distillation Efforts" (enrolled text obtained same day; filed in export-controls/ on this run) — the AI Model Extraction Attackers List and Entity List pathway now has a named corporate victim account of the threat it legislates against. It is **not** a tripwire under indicator 13: the victims are closed models (no open-weight model named as the tool in any intrusion campaign); an employee-credential compromise of a test environment is an access-control failure, not model attribution. It does strengthen the restriction-side case that access to weights and code must be controlled — while Microsoft's "Lazarus" framing above cuts the other way (any write access suffices; closed models are equally exposed).
- **Adjacent incident, same window (REPORTED via Reuters).** Mistral confirmed on December 27 a security incident affecting its **Vibe sandboxes** (the cloud environments for its Vibe Code/Vibe Work agents); customers were notified by email on December 24. BleepingComputer reported attackers accessed a limited number of sandboxes created November 3–4, 2026, with possible exposure of customer source code, documents, session history, identifiers, API keys and authentication tokens; Mistral told AFP the incident was contained within hours and it revoked stolen system credentials and decommissioned affected sandboxes. Mistral did not disclose when the intrusion occurred, how the attacker got in, or how many customers were affected, and Reuters could not determine whether it is related to Google's incident. No open-weight model attribution in either. Filed here as context because both are AI-company code/exfiltration incidents disclosed within 48 hours — a cluster that raises the salience of SEC. 6-style protections for both sides' models.
- Sources: https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm (Form 8-K Item 1.05, fetched); https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/ (fetched); Reuters via https://www.dawn.com/news/2054590 and https://live.euronext.com/en/financial-news/google-says-attacker-stole-code-two-gemini-ai-models-data-breach ; Mistral Vibe incident: https://bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach ; https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html

## Tracker

| Item | Actor | Date | Verdict | Source |
|---|---|---|---|---|
| Lazarus: <10 dormant-neuron reprogrammings backdoor an agent; no retraining; date-style triggers; passes standard evals | Microsoft Research | 2026-11-10 | CONFIRMED (primary) | microsoft.com/en-us/research (above) |
| Foundry provenance controls live; weight scanning, red-team harness, model signing in development/planned | Microsoft | 2026-11 | CONFIRMED (primary, same post) | microsoft.com/en-us/research (above) |
| Sleeper-agent payload coverage; HF malicious models are pickle-format so far; "no scan proves a model is clean" | Dark Reading / Briland Hitaj | 2026-11-16 | Secondary, consistent with primary | darkreading.com (above) |
| ARTEX agentic pentest framework (open source, July 2026) abused by six+ tracked groups incl. Storm-0940, Storm-3358, Onyx/Pearl Sleet, Crystal Typhoon, Salt Typhoon; model-agnostic — open-weight and abliterated models can power its agents; ThreatBook commercializes "ARTEX Pro"; privileged access within ~3 hours in observed Storm-0940 intrusions | Microsoft Threat Intelligence (primary); Autumn-27 / ThreatBook provenance | 2026-11-25 | CONFIRMED (primary); NOT a tripwire — tooling framework, no specific model attributed | microsoft.com/en-us/security/blog (above) |
| RAND SL-3: 262-control weight-security framework (NIST SP 800-53-derived, 31 attack vectors, 6–12 month implementation) targeting organized crime + insiders, not nation-states; FT-reported (12/4) reviews place Anthropic/OpenAI at or below SL-3 vs nation-state weight theft; no confirmed exfiltration claimed | RAND (primary framework); FT via relays (lab-posture reporting) | 2026-08-25 (RAND); 2026-12-04 (FT) | CONFIRMED (RAND primary); REPORTED (FT lab ratings, paywalled, unverified by Reuters) | rand.org/pubs/research_reports/RRA4704-1.html (above) |
| "Load/Mine": 31 malicious HF repos across 7 accounts posing as Qwen2 test models; import-time Python via trust_remote_code → cryptominer + reverse shell + one container-to-host escape; 32,376 downloads; ~2,276 PRL (~$5K) realized; second wave (19 repos/5 accounts) returned within days of takedown; Chinese-speaking operator assessment (Pluto) | Pluto Research (primary); HF (channel); operator accounts | 2026-10-29 (Pluto); 2026-11-03 (Ostorlab) | **CONFIRMED (Pluto primary via Ostorlab deep-dive)**; takedown resistance mirrors the Deepfake Hydra hydra effect; not a 13 attribution or 16 cyber-capability takedown | blog.ostorlab.co (above); pluto.security (above) |
| Kokoro-82M HF publisher account taken over via developer-domain registration + password reset (dev silent since Apr 2025); weights poisoned in 87s with no code change, scanner-invisible; ~13M monthly downloads; Google/NVIDIA/AMD/Intel/AWS tooling; HF unresponsive to report | Researchers (Alon Hertz team); HF (platform) | 2026-11-17 | **CONFIRMED (BleepingComputer + researcher demo; responsible disclosure — no upload)**; publisher-account layer is the weak point for weight integrity | bleepingcomputer.com (above) |
| Fool's Gold: training-based decoy defense holds against targeted weight edits stripping refusals from open-weight models — Opus 5.5 found 0.04–0.39% weight edits removing refusal from Qwen3-14B/Qwen3.5-27B; defended models keep critical flaws in 53–96% of useful-looking harmful answers (vs 0–32% undefended); benign capability intact | Microsoft Research / Azure (primary: blog + arXiv paper) | 2026-12-14 (blog); arXiv:2608.17202 (Aug 2026) | **CONFIRMED (primary, fetched)**; defensive research, not a tripwire; Windows Forum 12/29 item is derivative coverage of the same work | microsoft.com/en-us/research/blog/small-model-edits-can-remove-ai-refusal-behavior-but-a-training-based-defense-persists/ (above) ; arxiv.org/abs/2608.17202 |
| **Gemini 4 Hydrogen/Carbon code exfiltrated from a Google test environment via employee credential (Dec 24–25; disclosed in Form 8-K Item 1.05 + blog Dec 29); no tampering, insider involvement, customer/user/training-data access, or unreleased-model reach per vendor; scope of what was copied not detailed** | Google LLC / Alphabet (primary: SEC filing + security blog) | 2026-12-24 (intrusion); 2026-12-29 (disclosure) | **CONFIRMED (primary, both fetched)**; closed-model theft — **NOT a tripwire** (no open-weight model named as intrusion tool; access-control failure, not attribution). Corroborates S.6088 SEC. 6 anti-distillation rationale (filed export-controls/) | sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm ; blog.google/unauthorized-exfiltration-testing-environment (above) |
| Mistral Vibe Code/Vibe Work sandbox intrusion (sandboxes created Nov 3–4 possibly exposed customer code, session history, identifiers, API keys/tokens; contained in hours; stolen system credentials revoked; sandboxes decommissioned; customers notified Dec 24; confirmed to AFP Dec 27); attacker entry method and customer count undisclosed; relatedness to Google incident undetermined | Mistral AI (vendor statement via AFP); BleepingComputer/The Hacker News reporting | Nov 2026 (intrusion); Dec 24–27, 2026 (disclosure) | **REPORTED (vendor-stated via secondary; primary vendor notice not directly fetched)**; infrastructure incident — no model attribution, not a tripwire | bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach ; thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html (above) |

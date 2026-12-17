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

## Tracker

| Item | Actor | Date | Verdict | Source |
|---|---|---|---|---|
| Lazarus: <10 dormant-neuron reprogrammings backdoor an agent; no retraining; date-style triggers; passes standard evals | Microsoft Research | 2026-11-10 | CONFIRMED (primary) | microsoft.com/en-us/research (above) |
| Foundry provenance controls live; weight scanning, red-team harness, model signing in development/planned | Microsoft | 2026-11 | CONFIRMED (primary, same post) | microsoft.com/en-us/research (above) |
| Sleeper-agent payload coverage; HF malicious models are pickle-format so far; "no scan proves a model is clean" | Dark Reading / Briland Hitaj | 2026-11-16 | Secondary, consistent with primary | darkreading.com (above) |
| ARTEX agentic pentest framework (open source, July 2026) abused by six+ tracked groups incl. Storm-0940, Storm-3358, Onyx/Pearl Sleet, Crystal Typhoon, Salt Typhoon; model-agnostic — open-weight and abliterated models can power its agents; ThreatBook commercializes "ARTEX Pro"; privileged access within ~3 hours in observed Storm-0940 intrusions | Microsoft Threat Intelligence (primary); Autumn-27 / ThreatBook provenance | 2026-11-25 | CONFIRMED (primary); NOT a tripwire — tooling framework, no specific model attributed | microsoft.com/en-us/security/blog (above) |

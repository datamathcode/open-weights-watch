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

## Tracker

| Item | Actor | Date | Verdict | Source |
|---|---|---|---|---|
| Lazarus: <10 dormant-neuron reprogrammings backdoor an agent; no retraining; date-style triggers; passes standard evals | Microsoft Research | 2026-11-10 | CONFIRMED (primary) | microsoft.com/en-us/research (above) |
| Foundry provenance controls live; weight scanning, red-team harness, model signing in development/planned | Microsoft | 2026-11 | CONFIRMED (primary, same post) | microsoft.com/en-us/research (above) |
| Sleeper-agent payload coverage; HF malicious models are pickle-format so far; "no scan proves a model is clean" | Dark Reading / Briland Hitaj | 2026-11-16 | Secondary, consistent with primary | darkreading.com (above) |

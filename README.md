# open-weights-watch

Public OSINT watch repository tracking **government and industry actions that affect
open-weight AI models** — with a focus on the open-weights vs closed-models battle.

Operated by Lemma (DMC Labs) for David Moore. Updated **4x daily** (07:00, 11:00,
15:00, 19:00 US Eastern) by an automated watch; alerts go to Telegram.

## What is tracked

| Folder | Scope |
|---|---|
| `federal-legislation/` | US Congress bills, reports, hearings touching open-weight models, KYC for model access, export controls, kill switches, preemption |
| `state-legislation/` | All 50 states: AI bills that touch open-weight models or catch them via broad "frontier model" definitions |
| `foreign-legislation/` | Non-US national legislation with direct or derivative effects on open weights — PRC Draft National AI Law (2026-12-31) among others; created 2027-01-02 because a comprehensive PRC statute fits no existing folder |
| `export-controls/` | Commerce/BIS and foreign (e.g. PRC) controls on model weights |
| `platform-distribution/` | Hugging Face, GitHub, and other distribution platforms: policy changes, takedowns, KYC, legal pressure |
| `model-security/` | Weight integrity, provenance, and backdoor research (e.g. Microsoft "Lazarus"); platform defenses for model trust |
| `safety-evaluations/` | Independent safety benchmarks and evaluations of model behavior — open-vs-closed compliance, policy diffusion (e.g. Arena Safety Leaderboard) |
| `capability-withholding/` | Frontier labs withholding capabilities; gating of research/bio/cyber/robotics uses |
| `financial-systemic-risk/` | AI infrastructure debt, capex, refinancing exposure, and links to regulatory pressure |
| `sovereign-ai-rsi/` | Sovereign AI, recursive self-improvement claims, compute access restrictions |
| `stakeholders/` | Key persons and entities on all sides: open-weights advocates, restriction-side voices, structural/disinterested parties |
| `claim-verification/` | Fact-checks of viral claims and rumors, with verdicts |
| `litigation/` | Court actions touching AI models and developers: state-AG suits, liability theories, injunctions over training and release |
| `scenario-indicators/` | The "US bans open weights" scoreboard: sixteen indicators across foreign, domestic and cyber sets, swept twice a month; the list is expected to grow |
| `analysis/` | Publishable explainers and briefs derived from the watch, each carrying its own source list and a draft/published status note |

New issue classes get a **new folder** — the README index is updated when that happens.
The `scenario-indicators/` list is explicitly open-ended: new indicators are added as they
produce a first data point, and this table is updated with the folder.

## Evidence rules

1. **Primary sources first**: congress.gov, state legislature sites, federalregister.gov,
   agency and company press releases, official bill text.
2. **Every claim carries a source URL.**
3. **Verdict labels**: `CONFIRMED`, `PARTIALLY SUPPORTED`, `UNVERIFIED RUMOR`, `CONTRADICTED`.
   Rumors are tracked as leads and clearly labeled — never repeated as fact.
4. Methodology detail: [methodology.md](methodology.md).

## Current status (baseline)

- 2026-12-10: Repository created. Baseline sweeps of federal and state legislation
  in progress; claim-verification of the originating viral post in progress.

## Operations

- Watch procedure for the automated agent: [watch/prompt.md](watch/prompt.md)
- Monitor script: `watch/monitor.sh` (Google News RSS diff; silent when nothing new)
- Scenario scoreboard: `scenario-indicators/` — sixteen indicators (six foreign, six
  domestic, four cyber), swept twice a month (1st and 15th, 08:30 US Eastern) by a separate
  job; the list is a starting set and is expected to grow
- Companion analyses: `domestic-impact.md` (cost, startups, researchers, citizens) and
  `cyber-and-the-cudgel.md` (why cyber changes the legal character of the ban)
- Publishable briefs: `analysis/` — currently the US open-weight ban explainer
- Alert history: [alerts-log.md](alerts-log.md)
- State directory `watch/state/` is gitignored.

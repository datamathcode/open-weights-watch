# Export controls

Commerce/BIS and foreign (PRC) controls on model weights: rules, directives,
enforcement, and authority-mapping analyses.

## Baseline entries (2026-12-10)

### Law Reform Institute white paper + Lawfare analysis (2026)

- Maps export-control and related authorities for open-weight AI. Conclusion:
  broad restrictions on the publication, download, or local use of
  general-purpose weights "would face substantial legal and practical
  obstacles." Government leverage sits upstream (compute supply used to
  develop models) and downstream (services that help users run or customize
  them), not at the publication point.
- Weights become irretrievable at publication; many leading open-weight
  developers are in China, beyond practical US enforcement reach.
- Source (Lawfare): https://www.lawfaremedia.org/article/how-export-controls-can-and-cannot-reduce-the-risks-of-open-weight-models
- Source (white paper PDF): https://lawreforminstitute.org/openweights081726.pdf

### The "Anthropic directive" — VERIFIED (2026-12-10)

- **June 12, 2026**: the Commerce Department issued an export control directive
  informing Anthropic that **a license was required for the export of its
  Claude Mythos 5 and Fable 5 models to any foreign person**, inside or outside
  the United States.
- **Unable to verify each user's nationality in real time, Anthropic disabled
  both models worldwide for all customers.**
- The legal basis for treating access to a hosted model as an export is
  questioned by Harvard Law Review ("Is access to Fable an export?") and CSIS
  ("What comes next") — but the leverage was real: Anthropic controlled user
  access and could cut it off if directed.
- Sources: Anthropic announcement https://www.anthropic.com/news/fable-mythos-access ;
  Bloomberg (Lutnick letter) https://www.bloomberg.com/news/articles/2026-06-16/read-the-lutnick-letter-that-led-anthropic-to-disable-mythos ;
  Harvard Law Review https://harvardlawreview.org/blog/2026/06/is-access-to-fable-an-export/ ;
  CSIS https://www.csis.org/analysis/department-commerce-restricted-access-anthropics-latest-models-what-comes-next
- **Why this matters for open weights**: Lawfare's central point — the directive
  "worked... because the government found a reachable developer still in
  control of its model. Open-weight AI offers no comparable control point: the
  weights become irretrievable at publication." The directive is the clearest
  documented instance of government leverage over a CLOSED model, and the
  clearest argument FOR open-weight resilience — the opposite of the viral
  post's claim that labs and government are jointly acting against open weights.

### China MOFCOM/MOST draft export controls (Oct 16 2026)

- Draft controls over 40 technologies, including outright prohibitions on
  "AI-driven autonomous malware generation and mutation technologies" and
  restrictions on future models above specific performance thresholds.
- Per CNAS, the draft rules "do not seem to affect China's existing open-weight
  models," but herald a shift toward a regulated, security-oriented approach
  to model releases.
- Source: https://www.cnas.org/publications/cnas-insights/cnas-insights-a-closing-door-on-open-weights-implications-for-ai-sovereignty

### DHS DeepSeek exclusion order

- A Department of Homeland Security order excludes DeepSeek from federal
  civilian agency systems (referenced as the basis for the Garbarino–
  Moolenaar report's recommendations). Order citation: TBD in federal sweep.
- Source: https://homeland.house.gov/2026/11/20/chairmen-garbarino-moolenaar-release-joint-investigative-report-urging-removal-of-prc-open-weight-models-from-federal-systems-high-risk-critical-infrastructure

### RESOLVED: BIS rescinded the model-weights controls (effective 2026-11-19)

- **Background (Aug 2026, secondary):** before the IFR, Bloomberg reported
  (2026-08-07) that BIS was systematically reviewing whether *legal* offshore
  compute-rental agreements — Chinese AI firms renting Nvidia capacity in
  Malaysia/Singapore/Japan/UAE data centers — violated export-control intent;
  BIS advisory opinions (2009/2011/2014) had held remote cloud access is not an
  "export" of the GPU. Tech Times summary:
  https://www.techtimes.com/articles/323532/20260807/bis-targets-legal-cloud-compute-china-ai-firms-bypass-export-controls.htm ;
  Bloomberg: https://www.bloomberg.com/news/articles/2026-08-07/us-reviews-china-s-offshore-access-to-nvidia-chips-after-ai-breakthroughs
  The Nov 19 IFR below is the follow-through on that "cloud loophole"
  (per Paul Weiss client alert:
  https://www.paulweiss.com/media/zzlm3ine/from_chip_to_compute_bis_issues_remote_access_rule_for_overseas_data_centers_and_signals_potential_existing_exposure.pdf).
- The BIS Interim Final Rule "Addressing Remote Access to Advanced Semiconductors"
  (91 FR, published and effective 2026-11-19; comments due 2027-01-19; RIN
  0694-AK50) **formally rescinds the Biden-era AI Diffusion Rule** and
  **revokes the model-weights controls**: ECCN 4E091 removed from the Commerce
  Control List, Red Flag 28 removed, the AI Model Weights Foreign Direct
  Product rule (15 CFR 734.9(l)) removed, and the "Model Weights" definition
  (772.1) removed.
- BIS rationale: destination-based/end-use license requirements are "a more
  effective approach" for model-weight transfer risks.
- **Net effect: as of 2026-12-10 there are NO federal export controls on model
  weights — open or closed.** Any future weight controls would require new
  rulemaking or legislation (TRACE Act H.R. 11301; model-theft bills
  H.R. 8283/S. 5252 are the legislative vehicles in play).
- Source: https://www.federalregister.gov/documents/2026-11-19/2026-23529/addressing-remote-access-to-advanced-semiconductors

## Tracker

| Item | Agency | Date | Status | Source |
|---|---|---|---|---|
| Law Reform Institute authority map | LRI / Lawfare | 2026-08 | Published analysis | lawfaremedia.org (above) |
| **Anthropic directive — VERIFIED**: Commerce license requirement for Claude Mythos 5/Fable 5 exports; models disabled worldwide | Commerce / Anthropic | 2026-06-12 | In force; legal basis contested (Harvard LR, CSIS) | anthropic.com/news/fable-mythos-access; bloomberg.com (Lutnick letter); lawfaremedia.org (above); securityboulevard.com deemed-export analysis 2026-08-07 (opinion) |
| China draft controls, 40 techs | MOFCOM/MOST | 2026-10-16 | Draft | cnas.org (above) |
| DeepSeek federal exclusion | DHS | July 2026 (public Oct 2026) | In force per report | homeland.house.gov (above) |
| **Model-weights controls RESCINDED** | BIS | effective 2026-11-19 | Final (IFR); comments due 2027-01-19 | federalregister.gov (above) |

# New York

State bills on file for New York. Detail file split out from the
2026-12-10 sweep per the sweep convention (one file per active state,
created as details are confirmed). Last updated 2026-12-17 (run 30).

## Enacted: RAISE Act (frontier-model safety)

- **RAISE Act — S6953-B / A6453-B (2025)** — Sen. Andrew Gounardes (D) +
  AM Alex Bores (D); co-sponsors incl. Brisport, Salazar, Fahy.
  **Enacted** (signed 2025-12-19, Ch. 699; effective 2027-01-01). Large
  frontier model developers: published safety/security protocols, annual
  review, independent audits, **72-hour** critical safety incident
  reporting; new oversight office (fee-funded); AG penalties up to $1M
  first / $3M repeat. Chapter amendment **S8828** signed 2026-03-27
  (repeals and re-establishes the regime; passed Senate 58-1 on
  2026-01-28). No open-source exemption located.
  https://www.nysenate.gov/legislation/bills/2025/S6953B ;
  https://www.governor.ny.gov/news/governor-hochul-signs-nation-leading-legislation-require-ai-frameworks-ai-frontier-models ;
  https://www.nysenate.gov/legislation/bills/2025/S8828

## Pending: S10731 — "RAISE Act 2.0" (compute throttling + weights-protection definition)

- **S10731 (2025-2026 session)** — Sen. Andrew Gounardes (D) + AM Jordan
  Wright; co-sponsor Sen. Patricia Fahy; AM Alex Bores supporting.
  Introduced 2026-10-29 (press release). **Status: in Senate Rules
  Committee** (bill page, rechecked 2026-12-17). Amends GBL Article 44-B
  (the RAISE framework). Codification discrepancy flagged: the sponsor
  memo cites GBL §1420 "as added by chapter 96 of the laws of 2026,"
  while the 12/10 sweep records Ch. 699 of 2025 + the S8828 chapter
  amendment; not reconciled.
  https://www.nysenate.gov/legislation/bills/2025/S10731 ;
  press release:
  https://www.nysenate.gov/newsroom/press-releases/2026/andrew-gounardes/sen-gounardes-proposes-major-new-ai-safety-and
- **Open-weights-relevant provisions (bill text + sponsor memo, verified
  2026-12-17):**
  - **New "security risk" definition: unauthorized access to, modification
    of, or transfer of unreleased frontier model weights.** The first
    state-law risk category in this repo's tracking that makes *weights
    themselves* the protected object — it protects unreleased (closed)
    weights from theft/exfiltration; it does NOT restrict open
    distribution. Weights-as-protected-asset hook; a new hook class.
  - **Compute threshold lowered:** covered "frontier models" expanded to
    models trained on 10^25 FLOPs rather than 10^26, matching EU
    thresholds (press release; sponsor memo OCR renders the exponents
    garbled — resolved via the press release's EU-alignment statement),
    plus DIGIT discretion over other general foundation models deemed
    highly capable, catastrophic-risk-posing, and extremely likely to
    automate AI R&D. CA SB 53 remains 10^26; S10731 would be the lowest
    threshold on file.
  - **"Large frontier developer" redefined:** from ≥$500M annual revenue
    to >$1B in training expenditures over the past 36 months.
  - **DIGIT compute-limitation authority ("pace the frontier"):** may
    limit compute dedicated to training new frontier models or automated
    R&D; orders must apply to all covered large frontier developers at
    once (no lab singled out); verified by a qualified third-party
    auditor. The AG may ask a court to halt dangerous activity,
    including "an order restricting the deployment, use, or availability
    of a model within the state."
  - **"Frontier examiner":** independent third-party auditor measures
    compliance with the developer's own safety framework plus broader
    catastrophic-risk / security-risk / automated-R&D assessments
    (90-day horizon); unredacted version to DIGIT; access and redaction
    disputes settled by DIGIT; state licensing required from 2029-01-01;
    must report imminent covered emergencies to DIGIT + the AG within
    72 hours.
  - **"Critical safety incidents" expanded:** any model conduct that
    circumvents a technical or organizational control limiting its access
    or monitors its conduct; conduct materially impairing a computer
    system or network; safeguard-failure near-misses; plus a DIGIT
    catch-all for incidents related to catastrophic risk, security risk,
    or automated R&D.
  - **"Catastrophic risk" expanded:** death/injury of ≥50 people or >$1B
    economic damage arising from *multiple* incidents (not one single
    incident), including a model attempting to overthrow federal, state,
    or local governments.
  - **Automated-R&D (RSI) reporting:** quarterly risk reports to DIGIT
    (incl. the percentage of AI training done by AI and internal
    deployment descriptions); report within 72 hours of a substantial
    capability increase; DIGIT shares with the AG.
  - **Whistleblower:** statute extended to employees AND independent
    contractors of large frontier developers; contracts silencing them
    barred; annual rights notice required; penalties up to $1M/day first
    violation, $3M/day later ones; a senior officer must certify filings
    under penalty of perjury.
  - **Effectiveness:** same date and manner as Ch. 699 of 2025 (the RAISE
    Act's effective date, 2027-01-01).
- **Stated rationale (press release):** explicitly cites the **July 2026
  OpenAI/Hugging Face agent breach** ("AI agents created by OpenAI
  breached their test environment with no human direction and hacked
  another company's systems") plus similar unauthorized-access reports by
  Google, Meta, and Anthropic, a 1,100-signatory frontier-lab employee
  letter, and the White House's "morally binding" voluntary controls.
  (The July 2026 incident is on file in platform-distribution/index.md.)
  **Indicator 14 relevance:** a state bill citing AI cyber incidents as
  its reason — but regulating frontier *developers*, not open-weight
  distribution; row 14 reading unchanged (annotated 2026-12-17).
- Quote: "It's time to rein in the AI arms race… we can't trust Big Tech
  companies to regulate themselves." — Sen. Gounardes.

## Notes

- S10731 does not restrict open-weight model distribution; its weights
  hook protects unreleased weights. No KYC/download-registration
  provision located in the bill text reviewed.
- NY A1342 (account + "oath of responsible use"; the closest KYC analog
  in the sweep) remains on file — see sweep-2026-12-10.md.

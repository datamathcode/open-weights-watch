# New York

State bills on file for New York. Detail file split out from the
2026-12-10 sweep per the sweep convention (one file per active state,
created as details are confirmed). Last updated 2026-12-21 (run 47).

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

## Enacted 2026-12-20: two AI transparency bills signed (Digital Content Provenance + Training Data Transparency)

- **S6954B / A6540E — "Stop Deepfakes Act" / Digital Content Provenance
  Act** (Sen. Gounardes D-26; Assembly version A6540E). **Signed by
  Governor 2026-12-20** (governor.ny.gov press release; bill page status
  "Signed By Governor"). Adds GBL Art. 45-C §§1550-1554 (bill-page law
  section; the sponsor memo describes an Art. 45-A numbering — codification
  discrepancy flagged, same pattern as the S10731 note below). Requires
  providers of generative-AI / synthetic-content-creation systems to attach
  **provenance data as C2PA content credentials** on synthetic content they
  make available (origin/creation info, edits/modifications, and any use of
  generative AI in producing the content); social media platforms may not
  strip attached metadata; state agencies must attach where practicable; AG
  rulemaking + injunctive enforcement, civil penalty up to $25,000 per
  violation. Effective 180 days after signing; key provisions sunset
  2030-12-31. **No open-source/open-weight exemption located in the text
  reviewed** — the duty attaches to "providers" of synthetic-content
  creation systems, which on its face reaches open-weight image/video model
  providers; not a distribution restriction.
  https://www.nysenate.gov/legislation/bills/2025/S6954B ;
  https://www.governor.ny.gov/news/ai-safety-governor-hochul-signs-legislation-help-identify-deepfakes-and-increase-transparency
- **A6578B / S6955A — AI Training Data Transparency Act** (AM Bores; Senate
  version S6955A; co-sponsors Cunningham, Kelles, Souffrant Forrest,
  Chandler-Waterman, Torres, Otis, Levenberg, Griffin). **Signed by Governor
  2026-12-20** (same press release; bill page status "Signed By Governor").
  Adds GBL Art. 44-C §§1430-1432 (bill-page law section; the introduced
  text numbers it Art. 44-B §§1420-1423 — same codification discrepancy
  class as S10731). Requires developers of generative-AI models/services
  made publicly available to New Yorkers (paid or free, on/after 2022-01-01
  and for each substantial modification) to **post on their website a
  high-level summary of training datasets**: sources/owners, purpose, data
  point counts (ranges allowed), data types, copyright status, filtering
  efforts, collection window, first-use dates, and synthetic-data usage.
  Exemptions: aircraft-operations models; national-security/military models
  available only to federal entities. **No open-source/open-weight
  exemption located** — "developer" = any person/corporation that designs,
  codes, produces, or substantially modifies a generative model or service
  "for use by members of the public," which on its face reaches open-weight
  publishers; a transparency duty, not a distribution restriction. Effective
  immediately (per bill text §2).
  https://www.nysenate.gov/legislation/bills/2025/A6578B ;
  https://www.governor.ny.gov/news/ai-safety-governor-hochul-signs-legislation-help-identify-deepfakes-and-increase-transparency
- **Open-weights relevance:** both are developer-transparency/provenance
  duties with no located open-source carve-out, so open-weight model
  providers in New York are arguably in scope — but neither restricts
  distribution of weights, and neither cites an AI cyber incident (indicator
  14 trigger not met). First NY enactments in this repo's tracking that are
  **not** frontier-developer-scoped (no compute/revenue threshold located in
  the texts reviewed).
- Carrier coverage (secondary): NYP 12/21/2026 "Hochul signs AI
  restrictions into law, forcing firms to use deepfake disclaimers"
  (nypost.com); Big Country News Connection 12/20-21 (notes Hochul also
  signed a social-media law-enforcement-contact/72-hour-warrant bill and
  vetoed a surveillance-pricing ban — not separately verified here).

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

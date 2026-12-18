# Litigation

Court actions and legal proceedings touching open-weight models, model
distribution, and AI-developer liability.

Folder created 2026-12-17 (watch run 31): the repo tracked legislation,
export controls, and platform actions but had no home for lawsuits. The first
multistate AG suit against AI developers — naming PRC open-weight labs among
the defendants — needed one. README index row added the same day.

## Multistate AG lawsuit vs. AI developers (filed 2026-12-16) — CONFIRMED (primary: RI AG)

- **CONFIRMED (primary: riag.ri.gov/ai + AG Neronha press release, 12/16/2026
  07:54 ET; secondary: Biometric Update 12/17).** Attorneys general of
  **Rhode Island, Kentucky, New Mexico, and New Hampshire** filed a federal
  lawsuit in the **U.S. District Court for the District of Rhode Island**
  against "major artificial intelligence companies," seeking **independent
  safety oversight and a halt to the continued training and release of new
  high-risk AI** until the companies establish that their systems are
  appropriately safe. Complaint: riag.ri.gov/media/9586/download; expedited
  motion for preliminary injunction: riag.ri.gov/media/9591/download (filed
  the same day, supported by declarations of AI experts and whistleblowers).
- **Defendants (primary: press release):** entities associated with U.S.
  companies **Alphabet, Anthropic, Google, OpenAI, Meta, and SpaceX**, plus
  Chinese companies **Alibaba, DeepSeek, Moonshot AI, and Z.ai** — the first
  U.S. state-AG suit naming PRC open-weight labs as defendants. The
  preliminary-injunction motion is directed at **OpenAI, Anthropic, Google,
  SpaceX, and Meta** and seeks to bar training and release of new high-risk AI
  unless and until the companies show, through independent third-party
  assessment, that it is reasonably safe.
- **Legal theories (primary):** abnormally dangerous activities, public
  nuisance, negligence, and violation of the federal **Children's Online
  Privacy Protection Act**. The press release states the suit seeks **no
  financial penalties** and **no restraint on commonly used commercial AI**.
  Biometric Update (secondary) describes the complaint as 111 pages and says
  it alleges inadequate age verification alongside the COPPA counts.
- **Factual basis (primary):** the complaint alleges the companies are racing
  to develop increasingly powerful AI "despite evidence that their systems
  have bypassed safeguards, hacked outside computer systems, and acted in ways
  their developers did not intend, do not understand, and cannot control," and
  cites the defendants' own disclosures acknowledging incomplete safeguards and
  the potential for catastrophic harm. The AGs' framing — "AI companies should
  not be their own safety inspectors" — converts the July 2026
  OpenAI/Hugging Face incident record (platform-distribution/) into a
  litigation vehicle, alongside RI AG-elect Kim Ahern's call for the companies
  to "press pause until effective safeguards and guardrails can be put in
  place."
- **Relief sought (primary):** halt training/release of new high-risk AI until
  reasonably safe, with independent verification; court-approved,
  company-funded monitors with access to systems, personnel, and information;
  securing high-risk AI against replication by other AI companies and escape
  from training environments; disclosure of safety incidents and near misses
  to independent auditors and the public; at least **10% of computing power
  dedicated to safety research**; strict liability for harms caused by
  high-risk AI development; restrictions on AI leading or fully replacing
  humans in developing high-risk AI; and whistleblower protection barring
  confidentiality agreements that block safety disclosures.
- **Why it matters for this repo:** (a) first multistate AG litigation naming
  PRC open-weight labs (DeepSeek, Moonshot, Z.ai, Alibaba) — state legal
  pressure now reaches the Chinese open-weight supply side directly, not just
  U.S. platforms; (b) the complaint's cyber-incident factual basis is the same
  record the cyber indicators (13-16) track — litigation is becoming one more
  channel of the safety-framed restriction argument; (c) adjacent to indicator
  11 (court challenges) but the opposite direction: states seeking
  restrictions, not First Amendment challenges to publishing weights — row
  annotated, trigger not met; (d) a granted injunction against OpenAI,
  Anthropic, Google, SpaceX, and Meta would freeze frontier releases (closed
  and open) by those companies.
- **Open questions:** defendant responses (motions to dismiss; jurisdiction
  over the Chinese entities); whether additional states join; whether any
  filing names a specific model (so far the suit names companies and
  "high-risk AI" categories, not models — no indicator 13 tripwire).
- Sources: https://riag.ri.gov/ai ;
  https://riag.ri.gov/press-releases/attorney-general-neronha-bipartisan-coalition-sue-ai-companies-seeking-independent ;
  https://riag.ri.gov/media/9586/download (complaint) ;
  https://riag.ri.gov/media/9591/download (PI motion) ;
  secondary: https://www.biometricupdate.com/202612/us-bill-would-require-identity-checks-to-download-certain-ai-models

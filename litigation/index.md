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

## Constitutional-feasibility analysis — "The Supreme Court's Open-Weight AI Regulation Gauntlet" (Just Security, 9/24/2026; filed 12/22/2026)

- **Authoritative secondary analysis (Just Security — national-security law
  blog; author **Jack Thorlin**, assistant professor, University of Arkansas
  School of Law, research affiliate, Institute for Law & AI). Disclosure on
  the piece: the author has done contract work for Anthropic supporting the
  training of Claude on analyzing federal law.** Filed here as legal/judicial
  analysis (not a court action); complements the CSET export-controls-limits
  brief and the Law Reform Institute authority map already on file.
- **Anchor verified against primary source: *Trump v. Slaughter*, No. 25-332
  (decided June 29 2026, 6-3, Roberts C.J.)** — held the President must be
  able to remove independent-agency officers at will, overruling
  *Humphrey's Executor* (supremecourt.gov slip opinion fetched via search;
  Dentons client alert + CRS product LSB11448 corroborate the holding and
  the 6-3 party-line split).
- **Thesis:** the current federal AI regulatory paradigm — presidential
  "jawboning" of the few closed frontier labs using export-control leverage
  (the June 2026 Commerce directive to Anthropic over Claude Mythos 5 /
  Fable 5, filed in export-controls/) — does not scale to open weights. Once
  weights are public there are too many replicators, each too small to have a
  credible federal-contract threat point ("The president cannot jawbone
  them all"; e.g. Fireworks AI, which serves China's Kimi K3, likely has no
  DoD contracts to threaten). UK AISI expects open-weight models to reach
  the frontier "in a matter of months."
- **The gauntlet (doctrine map):**
  1. ***Trump v. Slaughter*** eliminates bipartisan independent commissions
     as a regulatory design — presidentially removable commissioners mean no
     nonpartisanship and no continuity across administrations.
  2. **Major questions doctrine** would likely preclude executive regulation
     of open-weight possession/operation under existing authority: a scheme
     reaching open weights must be "broad and intrusive" (it would regulate
     possession and local running, even for research), AI is an increasingly
     vital part of the economy, and there is no clear delegation.
  3. ***Loper Bright v. Raimondo*** (2024, ended *Chevron*): courts construe
     authorizing statutes independently; strained agency readings of broad
     old authorities are less likely to stand.
  4. **National-security deference is a poor fit:** *Learning Resources,
     Inc. v. Trump* (IEEPA) suggests the Court will not read national-security
     statutes broadly for the executive; IEEPA withholds authority over
     "information or informational materials" regardless of format or
     transmission medium (whether machine-generated weights count is
     contestable; DOJ has argued in an adjacent context that the exception
     covers expressive material); an IEEPA-based domestic licensing/possession
     regime would invite statutory and First Amendment litigation.
     ***Youngstown*** (1952): permanent domestic regulation without an
     ongoing armed conflict is a weaker deference case than Truman's steel
     seizure; an EO requiring federal permission to store or use an
     open-weight model "would create domestic law rather than execute it."
  5. **Commerce Clause:** *Lopez* (1995) + *Morrison* (2000) — noneconomic
     conduct cannot be regulated under the Commerce Clause even with broad
     economic consequences; noncommercial local operation of open-weight
     models fits that pattern. *Raich* (2005) supplies arguments to both
     sides, but the author judges *Lopez*/*Morrison* more apt: dangerous
     weights may be given away rather than sold, offline running does not
     necessarily alter interstate supply or demand, and the catastrophic harm
     Congress would target is not itself economic. Congress can regulate
     commercial release, repositories, cloud hosting, cross-border downloads
     and imports — but cannot stop weights already published.
  6. **Nondelegation:** *FCC v. Consumers' Research* (2025) reaffirmed the
     intelligible-principle test; because AI changes so fast, Congress
     probably could not specify future-proof substantive constraints.
- **Congress's narrow path (author):** a detailed statute (who/what is
  regulated, what findings justify intervention, what prophylactic measures
  an agency may impose) + delegation to a presidentially controlled agency +
  frequent updates — theoretically possible, politically unrealistic; and
  still effectively powerless against foreign publication of weights (at most
  commercial-deployment rules + critical-infrastructure resilience).
- **Escape hatches (author, offered without hope):** two conservative
  justices replaced by liberals → return to *Humphrey's Executor* and a
  technocratic commission; or a constitutional amendment overruling
  *Slaughter* or modern commerce-clause doctrine — both unrealistic.
- **Why it matters for this repo:** first filing mapping the constitutional
  feasibility of any US open-weight restriction. Cuts against a hard ban (B)
  and a harmonised gate (C) on domestic-enforcement grounds, and supports the
  reading that pressure will stay on closed-model access points and
  platform/procurement measures (Scenario A). Caveats: published 9/24/2026 —
  before the TRACE Act (12/9), the December chip package and the NY
  transparency enactments — so it describes the pre-TRACE regulatory
  posture; the author's Anthropic disclosure is noted. Indicator 11
  annotated, no move (analysis, not a suit).
- Sources: https://www.justsecurity.org/155792/supreme-court-openweight-ai-regulation-gauntlet/ ;
  https://www.supremecourt.gov/opinions/25pdf/25-332_qn12.pdf (Trump v. Slaughter) ;
  https://www.congress.gov/crs-product/LSB11448 (CRS) ;
  https://www.dentons.com/en/insights/alerts/2026/july/7/trump-v-slaughter

## First Amendment theory-building for open weights — the Bernstein lineage (Politico Decoded, 12/23/2026; filed 12/23/2026) — CONFIRMED as reported (Politico interview, full text fetched)

- **New development in the pre-litigation legal layer (secondary: Politico Decoded newsletter 12/23, fetched in full).** Open-weight advocates are building a First Amendment case around **Bernstein v. United States** — "the landmark 1990s litigation that challenged government restrictions on encryption software and helped establish that source code can be protected by the First Amendment." The **Open Intelligence Foundation public petition** (already filed in this repo, stakeholders/open-weights-side.md) invokes Bernstein.
- **Cindy Cohn** (former EFF executive director; lead counsel in Bernstein) on the record: open-weight advocates are "fundamentally right that sharing open-weight models can have First Amendment implications" — publication of weights as scientific expression — "They're right on the core question. Sometimes people think that answers the ultimate question about whether the rule is OK or not, and I'm not sure that it does." On industry framing: it is "not a checkmate move the way I think sometimes people talk about."
- **Paul Grewal** (head of global affairs at Cognition; former Coinbase CLO): the TRACE Act (Reps. Josh Gottheimer D-N.J. + John Moolenaar R-Mich. — would require open-source platforms like Hugging Face to register users' identities, bank-KYC-style) "offers the clearest indication yet of how Congress might regulate open-weight models while lawmakers are still early in developing ideas for their forthcoming blitz of new AI rules." On Bernstein: the issues "are going to come to head with the TRACE Act. Whether the courts ultimately extend Bernstein in this way remains TBD... But I don't think anybody should be under any illusion that there are not First Amendment issues that are going to have to be explored before this becomes any type of binding law." Challenges cannot launch until new rules get past Congress and President Trump (an open-weight supporter), but the new year will be "ripe for lobbying."
- **Christopher Soghoian** (independent cybersecurity researcher; former longtime adviser to Sen. Ron Wyden D-Ore.): anticipated pushback from some lawmakers against restrictions on open-weight access, including for data security and lower costs.
- **Why it matters here:** the legal-theory layer this repo tracks (indicator 11; OIF petition; FIRE statement 12/11) now has its most prominent source — Bernstein lead counsel herself — on the record endorsing the theory (with caveats), explicitly tied to the TRACE Act as the vehicle. Theory-building, not a suit; no filing, no injunction. Indicator 11 watch note, no move.
- Sources: https://www.politico.com/newsletters/decoded-by-politico/2026-12-23/dream-of-the-90s-alive-for-open-weight-01225531 (fetched) ; https://openintelligence.foundation/protect-open-models/ (already filed)

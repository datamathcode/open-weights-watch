# Claim under verification: "DoD banned DeepSeek models for all primes and subs"

- **Claim:** "The US Department of Defense (DoD) has banned the use of DeepSeek models
  by all primes and subs."
- **Circulation:** 2026-12-14. Traced via the Interconnects newsletter #26 (Nathan
  Lambert, 12/14), which relayed an X post (@JordanNanos, status/2132247776037847446,
  as cited in Interconnects and in the explainx analysis) describing "a ban on DeepSeek
  models in DoD contractors" among "actions expected to filter through the
  administration." An AI-assisted news item published 2026-12-14 02:17 UTC carried the
  stronger "primes and subs … regardless of hosting" formulation and quoted only that
  social post. A claim-vs-verified analysis (explainx.ai, 2026-12-14) reached the same
  trace.
- **Verdict on the claim as a new DoD-wide order: UNVERIFIED RUMOR.** No DoD notice,
  Federal Register document, DFARS clause, named official, or memorandum could be
  located as of 2026-12-14; a direct search for a DoD memorandum returned nothing. The
  "primes and subs, regardless of hosting" formulation has no located statutory or
  order basis.

## Verified underlying substrate (what is real)

### 1. FY2026 NDAA §1532 — contractor prohibition — CONFIRMED (primary)

- **Public Law 119-60** (FY2026 NDAA, S.1071, enacted 2025-12-18) contains a
  prohibition on the use of DeepSeek and related AI: a contractor "may not" use
  covered AI (AI developed by DeepSeek or High-Flyer and their affiliates) "with
  respect to the performance of a contract with the Department" (§1532(a)(3)(A)).
- Effective 2026-01-17 per legal summaries (secondary; the statute itself was enacted
  2025-12-18). Secretary-of-Defense waiver for research, evaluation, training,
  counterterrorism, and counterintelligence use (per legal summaries).
- **Scope note:** the statutory text binds "no contractor" — **subcontractors are not
  named**. Subcontractor reach on covered contracts comes from the FAR clause regime
  (FAR 52.204-30-type, per law-firm summaries — secondary), not from a new DoD order.
- Primary: https://www.congress.gov/bill/119th-congress/senate-bill/1071/text ;
  https://www.congress.gov/119/plaws/publ60/PLAW-119publ60.pdf
- Digital Policy Alert tracking entry ("Prohibition on use of DeepSeek and related
  artificial intelligence", PL 119-60):
  https://digitalpolicyalert.org/change/20660-prohibition-on-use-of-deepseek-and-related-artificial-intelligence-in-national-defense-authorization-act-for-fiscal-year-2026-public-law-119-60sb-1071

### 2. DHS civilian-agency exclusion — CONFIRMED (already filed in this repo)

- The DHS order excludes DeepSeek from federal civilian agency systems (FASCSA basis;
  the Garbarino–Moolenaar report of 2026-11-20 recommends the same for federal systems
  and critical infrastructure). Filed: export-controls/index.md ("DHS DeepSeek
  exclusion order"); federal-legislation tracks the related vendor-specific bill
  H.R. 1121.
- Secondary analysis:
  https://explainx.ai/blog/dhs-orders-deepseek-removed-federal-civilian-agencies-procurement-ban-2026

### 3. Pre-statute military-network blocking — REPORTED (secondary)

- DISA reportedly began blocking DeepSeek on Pentagon networks in January 2025
  (secondary: Bloomberg-relayed policy commentary). No primary DoD document located in
  this verification pass.

### 4. "Separate DoD exclusion order" — UNVERIFIED

- Law-firm commentary references a DoD exclusion order distinct from §1532; the order
  text was not located and dates given conflict. Treat as unverified until a primary
  source appears.

## Analysis

- The viral claim **overstates** the verified substrate: it converts a statute binding
  contractors on DoD contract performance (§1532, in force since 2026-01-17) plus the
  DHS civilian-agency order into "DoD banned DeepSeek for all primes and subs" as if a
  new, broader order existed. No new instrument was located.
- The claim maps onto **tier 3 of the ratchet ladder** in
  scenario-indicators/cyber-and-the-cudgel.md §8 ("contractor flow-down, then
  regulated-sector procurement") — a rumor riding on tiers 1–2 that are already in
  force. If a genuine new DoD order exists, that would be a ratchet step and would
  warrant its own filing; until then it is a rumor, not an action.
- **Conflation flag (for the next sweep):** cyber-and-the-cudgel.md §8 lists "FY26
  NDAA — No DeepSeek on Government Devices Act, enacted." The enacted DoD-contractor
  restriction is NDAA §1532 (PL 119-60). "No DeepSeek on Government Devices Act" is
  H.R. 1121 (Gottheimer), a separate vendor-specific bill tracked in
  federal-legislation/index.md as introduced (2025-02-07) with no enactment recorded.
  The analysis doc was not edited (sweep discipline); flagged here for reconciliation
  at the next sweep.
- The claim travels with the TRACE-Act-style KYC narrative (identity checks for
  downloading Chinese-origin models) in the same news week as the SAFE AI Act and
  H.R. 11301. Rumor velocity matters for the cudgel frame: a viral claim can outrun
  the instrument it describes, and readers will treat it as the instrument.

## Watch next

1. A DoD/DFARS class deviation or implementing clause operationalizing §1532 (none
   located as of 2026-12-14).
2. A Federal Register notice or DoD CIO memorandum naming DeepSeek for primes plus
   subs — that would upgrade the verdict on the claim.
3. Whether Interconnects or the news item ever cite a document (so far they cite only
   a social post).
4. H.R. 1121 vs §1532 conflation reconciliation at the next sweep.

## Sources

- https://www.congress.gov/bill/119th-congress/senate-bill/1071/text (PL 119-60 text)
- https://www.congress.gov/119/plaws/publ60/PLAW-119publ60.pdf
- https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek (Interconnects #26, 2026-12-14)
- https://x.com/JordanNanos/status/2132247776037847446 (relayed post, as characterized in the sources above)
- https://explainx.ai/blog/pentagon-deepseek-ban-primes-subcontractors-section-1532-claimed-vs-verified-december-2026 (claim-vs-verified analysis, 2026-12-14; AI-assisted page, used for claim tracing only)
- https://petronellatech.com/blog/deepseek-and-the-fy2026-ndaa-what-dod-contractors-need-to-know/ (secondary legal summary)
- Secondary legal/policy commentary without stable URLs retrieved this pass: Wiley
  §1532 overview; Mackinder Forum "Washington Moves to Purge Chinese Models" summary.

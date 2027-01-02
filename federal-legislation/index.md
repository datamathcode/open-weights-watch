# Federal legislation

US Congress: bills, reports, hearings touching open-weight AI models, KYC for
model access, export controls on weights, kill-switch proposals, state
preemption, and platform-distribution restrictions.

Baseline sweep completed 2026-12-10 (119th Congress, 2nd session), verified
against congress.gov bill texts, govinfo.gov, federalregister.gov, cbo.gov, and
official committee/member sites. **Full cited sweep document:
[sweep-2026-12-10.md](sweep-2026-12-10.md)** — every entry carries a source URL.

## The crux finding

**No bill in the 119th Congress bans non-Chinese open-weight models outright,
and no enacted law restricts open-weight distribution at all.** Moreover, the
BIS Interim Final Rule (91 FR, effective 2026-11-19) **rescinded the model-
weights export controls** (ECCN 4E091 removed from the CCL; AI Diffusion Rule
formally rescinded) — as of 2026-12-10 there are **no federal export controls
on model weights, open or closed**.

The forward risk lives in three delegated/derived vectors:

1. **H.R. 11301 TRACE Act** — full introduced text obtained 12/11/2026 via
   the sponsor's office (congress.gov GPO posting still pending); preserved
   in-repo as [hr11301-trace-act-introduced-text.pdf](hr11301-trace-act-introduced-text.pdf).
   The coverage gate is origin-targeted — a foreign-entity-of-concern nexus
   or a covered-use declaration — not a neutral size threshold on all models.
   The open-weights vectors are the derivative-model clause (fine-tuned /
   distilled / merged / quantized weights) and parameter counting "as
   combined with any adapter, merger, or other modification." See the
   text-analysis section below.
2. **H.R. 9917 AI Kill Switch Act** — DHS defines "covered technology";
   weights-availability is an explicit rulemaking factor; $2M/$20M per day.
3. **FRONTIER/SAFE AI compute-and-derivation counting** — the SAFE AI Act
   discussion draft (Jacobs/Maloy/Beyer, Nov–Dec 2026, not introduced) would
   make fine-tuned/distilled/quantized/pruned/merged frontier models *themselves*
   frontier models (rebuttable) — a general vector by derivation, not origin.

Countervailing signals: H.R. 10152 Sec. 4 expressly bars Commerce from banning
or restricting ANY open model; H.R. 8094 Sec. 2(c) exempts fully open-source
models; Garbarino–Moolenaar rec 11 says "avoid overregulation" and rec 1
proposes a National American Open-Weight AI Initiative. **FIRE (Foundation for
Individual Rights and Expression) statement 12/11/2026 (CONFIRMED, primary:
x.com/TheFIREorg/status/2131520504364225001):** first major civil-liberties
objection to both bills — SAFE AI Act pre-release review = prior restraint on
open-weight development; TRACE Act KYC = chill on anonymous speech. Filed in
stakeholders/structural-parties.md. **12/14/2026: Open Source AI Defense (OSAI
Defense) launched** — Eric S. Raymond (Open Source Initiative co-founder) as
President; first campaign directly targets H.R. 11301 ("Tell Congress: No ID
Checks for Open Models"); the organization also states it is prepared to
challenge open-weight restrictions in court. Moves neither indicator #1 (no
markup/vote/floor action) nor #11 (no suit filed) — context only. Filed in
stakeholders/open-weights-side.md.
https://www.globenewswire.com/news-release/2026/12/14/3421079/0/en/open-source-ai-defense-launches-to-keep-ai-open-affordable-and-in-everyone-s-hands.html
- **12/15-16/2026: Open Intelligence Foundation open letter + public
  petition — CONFIRMED (primary: openintelligence.foundation/protect-open-models/,
  live 12/16; coverage MLQ.ai 12/16, Digg 12/15).** SF 501(c)(3) (ED Matt
  White) urges Congress to reject H.R. 11301 in its current form, citing
  First Amendment precedents (Lamont 1965, Bernstein 1996, Junger 2000,
  Sorrell 2011, McIntyre 1995); 60+ named signatories at filing (12/16),
  incl. Ng, LeCun,
  Delangue, Raymond, Polosukhin, Stoica, Liang, Zaharia, Casado (a16z),
  Biderman (EleutherAI), Kanter (MLCommons), and 4 Nvidia VPs. Letter also
  names Ban Artificial Superintelligence Act, MONITOR Act, RSI Safety Act,
  Remote Access Security Act + Commerce regs — unverified leads (follow-up
  gap 7). Second advocacy org in 48h after OSAI Defense; resolves the
  Ng/Raymond primary-pinning gap. Moves neither indicator #1 nor #11
  (advocacy only). Filed in stakeholders/open-weights-side.md.
  **12/17 roster recheck: 161 unique signatories (up from 60+), incl. John
  Carmack (→ primary-pinned, resolves part of gap 6); Masad still absent.**
  **12/21 roster re-fetch (primary, fetched): live; Jeff Dean (Discovery Loop,
  formerly Google Chief Scientist) confirmed among signatories — Dealroom
  coverage of the letter names Dean, Ng, and Delangue.**
  https://openintelligence.foundation/protect-open-models/ ;
  https://mlq.ai/news/open-intelligence-foundation-urges-congress-to-reject-trace-act/
- **12/16-17/2026: parallel state-level pressure — multistate AG lawsuit
  filed 12/16** (RI, KY, NM, NH; D.R.I.) against entities associated with
  Alphabet, Anthropic, Google, OpenAI, Meta, and SpaceX, plus Chinese
  companies **Alibaba, DeepSeek, Moonshot AI, and Z.ai**; seeks to halt
  training/release of new high-risk AI pending independent safety
  verification, with an expedited preliminary-injunction motion directed at
  the five U.S. companies. First state suit naming PRC open-weight labs as
  defendants; the complaint's factual basis includes the July 2026 HF
  incident and the defendants' own safety disclosures. Not legislation —
  no indicator moves. **New folder `litigation/` created for court actions
  (README row added).** Filed in litigation/index.md.
  https://riag.ri.gov/press-releases/attorney-general-neronha-bipartisan-coalition-sue-ai-companies-seeking-independent ;
  secondary: https://www.biometricupdate.com/202612/us-bill-would-require-identity-checks-to-download-certain-ai-models

**12/22 addition — the 120th Congress direction: House Democrats' "AI Bill of
Rights" framework (released 12/16/2026).** A party policy framework (not a
bill) for the 120th Congress, authored by the Commission on AI and the
Innovation Economy co-chaired by Caucus Chair-Elect Ted Lieu (AI Kill Switch
Act sponsor) and TRACE Act sponsor Josh Gottheimer, with Foushee; Lofgren and
Pallone ex officio. Frontier-scoped duties: mandatory time-bound government
review **before frontier models are deployed**; regulation of recursive
self-improvement capabilities; independent testing, audits, continuous
monitoring; immediate disclosure of serious security incidents; government
(not just private auditors) review of nuclear/bio/chem/RSI/cyber areas;
developer duty to "control, slow down, pause or shut down" risky models;
whistleblower protection; states retain consumer-protection authority. **The
House will vote on an AI Bill of Rights resolution early in the 120th
Congress.** Open-weights reading: **no open-weight distribution restriction
and no explicit open-source/open-weight exemption in the framework text**
(PDF fetched 12/22) — the duties are frontier-scoped; its pro-competition
line ("We will win by fostering a competitive AI ecosystem in which
innovation is not concentrated among just a handful of frontier AI
developers") runs against frontier-lab concentration. Whether 120th Congress
frontier legislation exempts open weights (as H.R. 8094 Sec. 2(c) exempts
fully open-source models from transparency duties) is the open question this
framework sets up. Pairs with the Aug 4, 2026 open-weight exemption from the
EO 14409 voluntary-review framework (Executive/regulatory context below).
See the bill-tracker row. CONFIRMED (primary: jeffries.house.gov press
release + framework PDF, both fetched).
https://jeffries.house.gov/2026/12/16/speaker-designate-jeffries-house-democratic-commission-on-ai-and-the-innovation-economy-release-ai-bill-of-rights/

## Bill tracker (verified 2026-12-10)

| Bill | Short title | Sponsor | Scope | Status | Open-weights effect |
|---|---|---|---|---|---|
| H.R. 11301 | TRACE Act | Gottheimer (D-NJ) + Moolenaar (R-MI) | FOREIGN-targeted: foreign-entity-of-concern gate + derivative clause + covered-use declaration | Introduced 12/09/2026; referred E&C; official title posted 12/10; **full introduced text obtained 12/11** from sponsor's office (GPO print 12/07; **congress.gov text posted 12/18**) — see text-analysis section. **12/17 recheck:** congress.gov still shows 2 actions (introduced + referred, 12/09) — no floor action; the "House Passes 2 Bills…KYC Rules to Online Platforms that Use Certain AI Models" headline (Credit Union Daily 12/17) is misleading: the bill the House passed 12/16 by voice vote was the Safe Access to Cash Act (S. 3798, ATM crimes); the AI half is PYMNTS/Tom's Hardware synthesis of pending bills | KYC registration for uploads/downloads on platforms (HF, GitHub named in press); $50K/$10K fines CONFIRMED in text; US-origin models covered only via derivation or covered-use declaration |
| H.R. 10152 | Open-Source AI Leadership Act | Evans (R-CO) | FOREIGN-targeted + pro-US-open | **Ordered reported by E&C 26-21 (9/16/2026)**; CBO score 12/1/2026; **Senate companion introduced by Sen. Cotton (R-AR) 12/10/2026** (cotton.senate.gov press release + bill-text PDF; S. number not yet located on congress.gov as of 12/17) | Commerce risk assessments of China/Iran/NK/Russia open models; **Sec. 4 bars banning/restricting any open model**; Cotton companion: Commerce to support adoption of U.S. open AI models + publish foreign-adversary-model adoption risks |
| H.R. 9917 | AI Kill Switch Act | Lieu (D-CA) + Moran (R-TX); **16 cosponsors (api.congress.gov v3 recheck 12/31/2026; tracker said 15 at last filing)** | GENERAL via DHS rulemaking | Introduced 7/23/2026; referred to Cybersecurity and Infrastructure Protection subcommittee 7/24 (API v3); **no action since, rechecked 12/31** | Shutdown capability; weights-availability a rulemaking factor; personal/academic/non-commercial exemption; "open-weight" never appears in text |
| H.R. 10362 | Stop Rogue AI Act | Gottheimer (D-NJ-5) for himself + Lawler (per bill text; sponsor field null in API v3 response, cosponsors: 2) | GENERAL — federal-agency AI agent discovery and security standards; **not weights-specific** | Introduced 9/14/2026; referred to Science, Space, and Technology + Oversight and Government Reform; no action since (API v3 recheck 12/31/2026) | NIST Director establishes AI-agent discovery/security guidance within 1 year of enactment, annually thereafter; federal information systems: continuous machine-readable agent inventory, pre-deployment + ongoing security review, agent identity verification/trust frameworks or functionally equivalent mechanisms, runtime monitoring with inline detection and deny capability, tamper-evident standardized logs; contractor flow-downs (agent inventory + identity requirements). **Open-weights reading: no distribution restriction.** Indirect relevance: NIST agent-identity/discovery guidance could become a de facto compliance gate for organizations deploying agents — including fine-tuned open-weight models — on federal systems. Sponsor cluster overlaps with TRACE Act (Gottheimer) and Lieu's AI Bill of Rights commission. **Gap-fill:** not captured in the 12/10 sweep or any prior run; surfaced by a September DWO monitor-item re-crawl. | https://www.congress.gov/bill/119th-congress/house-bill/10362/all-info ; govinfo BILLS-119hr10362ih ; secondary: Digital Watch Observatory (monitor item, Sept 14) |
| S. 5471 | AI Systems Transparency Act | Coons + Britt/Schatz/Lankford | GENERAL (transparency) | Introduced 9/23/2026; Senate Commerce | First Senate definition of "open weight model"; FTC disclosure duties at ≥1M US monthly users (≥100K if minors) |
| H.R. 9925 | FRONTIER Act | Obernolte + 5 | GENERAL (compute threshold) | Introduced 7/23/2026; E&C + Science; **presidential opposition signaled 8/7/2026** (Punchbowl interview, via Tech Times) | >10^26 FLOP cumulative; "deploy" includes third-party availability; open-weight treatment unverified |
| H.R. 8094 | AI Foundation Model Transparency Act | Beyer (D-VA) + Lawler, Jacobs | GENERAL but **exemptive** | Introduced 3/26/2026; E&C | Download-instance coverage triggers; **Sec. 2(c): fully open-source model exempt** |
| H.R. 8283 | Deterring American AI Model Theft Act | Huizenga + Moolenaar; 21 cosponsors | FOREIGN + closed-model-protective | **Ordered reported (amended) 43-0 (4/22/2026)**, Foreign Affairs | Sanctions for extraction attacks on CLOSED US models; open weights outside definition; ToS-consistent training legit |
| S. 5252 | BLADE Act | Hagerty + Kim/Scott/Cortez Masto | FOREIGN + closed-model-protective | Introduced 8/5/2026; Senate Banking | Senate counterpart to H.R. 8283; enrolled S.6088 SEC. 6 anti-distillation provisions now cover the same ground (see export-controls/) |
| S. 3150 / H.R. 5885 | GAIN AI Act | Banks + Warren/Cotton/Schumer / Moolenaar | FOREIGN (chips only) | Introduced; Banking + Foreign Affairs; **language taken OUT of the FY2026 NDAA and fizzled in Congress (NPR, 12/10/2026)**; chip-control trio now moving in the FY2027 NDAA process — Warren (12/08): "I expect them to stay on… All three. And I will fight." | **No model-weights or distribution provisions in text**; "dropped from NDAA" claim now CONFIRMED for FY2026 (NPR) |
| H.R. 1121 | No DeepSeek on Government Devices | Gottheimer | FOREIGN (vendor-specific) | Introduced 2/7/2025; Oversight | Federal IT removal; not a distribution restriction |
| H.R. 10538 / S. 5493 | Ban Artificial Superintelligence Act of 2026 | Casar (D-TX-35) + Sanders (I-VT) (identical bills); 13 House cosponsors incl. Ocasio-Cortez, Khanna, Velázquez, García | GENERAL (development pause/ban, not distribution) | **Introduced 9/23-24/2026; congress.gov-verified 12/16/2026** (H.R. referred to Oversight; S. read twice and referred to Commerce); status: Introduced | Bans development/deployment of superintelligence; **pauses advanced AI development** until a new cabinet-level Department of AI has rules + model-review processes; supervises removal/destruction of dangerous capabilities (incl. subverting shutdown commands, unauthorized cyberattacks); penalties up to corporate death penalty + 20 years prison; pursues international agreements + export controls to prevent superintelligence worldwide. No open-weights-specific provisions; the development pause and capability-destruction supervision would reach frontier open-weight releases if enacted (analysis). Primary: https://www.congress.gov/bill/119th-congress/house-bill/10538/all-info ; Sanders/Casar release: https://www.sanders.senate.gov/press-releases/news-sanders-casar-introduce-legislation-to-create-new-federal-agency-to-ban-artificial-superintelligence-pause-advanced-ai-development/ |
| H.R. 6275 | China AI Power Report Act | Del. Moylan (R-GU) | FOREIGN (reporting) | Ordered reported (amended) 47-0 (1/21/2026) | No distribution provisions |
| H.R. 5388 | American AI Leadership and Uniformity Act | Baumgartner (R-WA) | ANTI-RESTRICTION | Introduced 9/16/2025; 12 committees | 5-year moratorium preempting state AI model restrictions in interstate commerce |
| H.R. 7757 | KIDS Act | Guthrie (R-KY) | Indirect | **Passed House 267-117 (6/29/2026)**; Senate 7/13/2026 | Child safety; conflict-only preemption; only AI-adjacent preemption vehicle to pass a chamber |
| (draft) | SAFE AI Act | Jacobs (D-CA) + Maloy (R-UT) + Beyer (D-VA) | GENERAL via **derived-model clause** | Discussion draft released **12/02/2026** (108 pp, no bill number, NOT introduced; targets 120th Congress). Primary text: https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf ; press: https://beyer.house.gov/news/documentsingle.aspx?DocumentID=9319 | Frontier = ≥10^26 FLOP training (Sec. 4(a)(1)) or capability criteria; **derived models (fine-tuned/distilled/quantized/pruned/merged) are themselves frontier models**, rebuttable (Sec. 4(a)(3)); covered developer ≥$100M training spend (4(b)(1)), derived-model developer ≥$10M (4(b)(4)); Sec. 202(g): pre-release evaluations must test capability *after reasonably foreseeable modification*; **Sec. 202(g)(2) bars any release restriction not capability-based**; Sec. 703 blocks irreversible weight release while a CAISI findings letter is open; Sec. 704 allows AG suits to block deployment. **12/16 note (secondary analysis — Pillitteri art. 43309, 12/16; section cites check against the primary PDF above):** no open-weight or research exemption anywhere in the 108 pp — the text defines "weights" (Sec. 3(20)) and never says "open-weight"; Sec. 4(b)(2) continuity rule: distribution the developer cannot retract "remains deployed," and distribution is not a withdrawal — publishing weights does not exit the perimeter; **Title VIII Sec. 802: strict liability for all reasonably foreseeable third-party harm "regardless of the degree of care"** (harm must map to negligence/intentional tort/crime of the harm-state law; excludes user- or intermediary-intended conduct; defamation excluded; joint and several 802(d); right non-waivable by contract/policy/arbitration 803(d); compliance is not a defense 804; 3-year discovery SOL 803(c); additive to State law 805; outlives the 10-year sunset 807(b)/907); civil penalties up to $100K/$1M/$10M per day by severity (702(d)); derivative author becomes "developer" only if the adaptation used ≥30% of the compute threshold (3×10^25 ops while the threshold is 10^26) or ≥$10M spend (801(b)(2)) — a hobbyist quantization creates no liability, harm falls back on the originating lab (801(b)(3)); **open ambiguity flagged: whether Sec. 802 liability for an already-downloaded model lapses when the lab leaves coverage — Sec. 4(b)(3) vs 801(b)(3)/807(c) read in opposite directions**; Sec. 901(b) leaves States free to adopt stricter rules. Analyst's conclusion: the silence on when coverage ends is the draft's weak point — "a lab that does not know when it stops answering for a model downloaded by thousands of people is better off not publishing it." Consistent with the 12/10 sweep reading (GENERAL via derived-model clause). Source: https://pasqualepillitteri.it/en/news/43309/safe-ai-act-draft-open-weight-models-no-exemption |
| (draft) | Great American Artificial Intelligence Act (GAAIA) | Obernolte (R-CA) + Trahan (D-MA); Franklin, Subramanyam, Houchin, Peters supporting | GENERAL (frontier AI governance) + **state preemption** | **Discussion draft released 6/4/2026** — not introduced, no bill number; feedback solicitation before formal introduction; Obernolte–Trahan bipartisan product, same member cluster as H.R. 9925 FRONTIER Act but a separate vehicle | **No open-weights distribution restriction.** Frontier framework: transparency + incident reporting + IVO audits for **large frontier developers (>$500M revenue)** (Secs. 111-112); CAISI $100M/yr 2027-29 (Sec. 102). **Preemption (Sec. 121):** preempts state/local laws *specifically targeting AI model development* — not use/deployment or generally-applicable laws; 3-yr sunset. Open-weights effect: indirect — federalizes frontier regulation, could block state AI restrictions, but no weights ban; frontier duties hit large (mostly closed) developers. Primary: https://obernolte.house.gov/media/press-releases/obernolte-trahan-release-discussion-draft-great-american-ai-act ; section-by-section: https://obernolte.house.gov/sites/evo-subsites/obernolte.house.gov/files/evo-media-document/gaaia-discussion-draft-section-by-section-website.pdf |
| (framework) | AI Bill of Rights — "A Framework for the Future" (House Democrats) | Jeffries (Speaker-Designate) + House Democratic Commission on AI and the Innovation Economy; Co-Chairs Lieu (D-CA-36), Gottheimer (D-NJ-05), Foushee (D-NC-04); Ex Officio Lofgren (D-CA-18), Pallone (D-NJ-06) | GENERAL (frontier-scoped) | **Released 12/16/2026** (press release + framework PDF, fetched 12/22); **House resolution vote planned "early in the 120th Congress"**; party policy framework, not a bill; Commission launched Dec 2025 after Republicans abandoned the Bipartisan Task Force on AI | **No open-weight distribution restriction; no explicit open-source/open-weight exemption located in the text.** Frontier duties: mandatory time-bound review before frontier-model deployment; RSI-capability regulation; independent testing/audits/continuous monitoring; immediate serious-security-incident disclosure; government review of nuclear/bio/chem/RSI/cyber areas; duty to "control, slow down, pause or shut down" risky models (kill-switch language echoing H.R. 9917); whistleblower protection; states retain consumer-protection authority. Pro-competition line: "innovation is not concentrated among just a handful of frontier AI developers." Authored by the sponsors of the two open-weight-relevant bills on file (Gottheimer = TRACE Act; Lieu = AI Kill Switch Act); Lieu cites "the Hugging Face attack" as a risk driver. Token-fee revenue idea (Rights 7-8: token fees on AI systems funding payroll-tax cuts/Social Security). Open-weights effect: indirect — sets up 120th Congress frontier-safety legislation; open-weight treatment unresolved in text | https://jeffries.house.gov/2026/12/16/speaker-designate-jeffries-house-democratic-commission-on-ai-and-the-innovation-economy-release-ai-bill-of-rights/ ; PDF: https://democraticleader.house.gov/sites/evo-subsites/democraticleader.house.gov/files/evo-media-document/final-ai-bill-of-rights-a-framework-for-the-future.pdf ; secondary: https://www.rollcall.com/2026/12/16/jeffries-unveils-democrats-ai-bill-of-rights-framework ; https://iapp.org/news/a/us-house-democrats-unveil-ai-bill-of-rights-for-120th-congress |

## H.R. 11301 TRACE Act — introduced-text analysis (added 2026-12-11)

Primary text obtained 12/11/2026 from the sponsor's press release ("See bill
text here"): https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf
(GPO print stamp: "g:\V\H\120726\H120726.031.xml (1093445|10) December 7,
2026 (5:46 p.m.)"). Preserved in-repo:
[hr11301-trace-act-introduced-text.pdf](hr11301-trace-act-introduced-text.pdf)
(sha256 a00719b9d3c3caf16ff66770c9227c9bf43823e35cd181d0a777e4ac31fd3823).
congress.gov text page still shows "text has not been received" as of
12/11 (GPO posting delay). **12/18 update (CONFIRMED — primary):** the
introduced text is now posted on congress.gov (XML/HTML/TXT/PDF, "Shown Here:
Introduced in House (12/09/2026)") and via GPO govinfo
(https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/html/BILLS-119hr11301ih.htm).
Text matches the 12/11 sponsor-office copy. congress.gov still shows 2 actions
(introduced + referred, both 12/09) — no hearing, markup, or floor action;
indicator 1 does not move. **CONFIRMED — primary.**

### Coverage gate is origin-targeted, not origin-neutral

"Covered model" (Sec. 2(f)(5)) = a foundation model, AI agent, or tool that:

- **(A)** is developed or provided by a **foreign entity of concern**, OR is
  **derived from** a foundation model developed/provided by a foreign entity
  of concern; AND
- **(B)** for foundation models only: total parameter count at/above the
  level Commerce sets — counted **"as combined with any adapter, merger, or
  other modification"**; OR designated by Commerce at any time; OR the
  uploader declares it was trained/tuned/marketed for a **covered use**
  (offensive cyber operation or CBRN weapon development).

"Foreign entity of concern" takes its meaning from 42 U.S.C. 18741(a)
(Surface Transportation Reauthorization Act of 2021 § 40207(a)) — verified
via Cornell LII
(https://www.law.cornell.edu/uscode/text/42/18741): FTO-designated entities,
SDN-listed parties, entities owned/controlled by/subject to jurisdiction of
a "covered nation" government (10 U.S.C. 2533c(d)), entities AG-alleged to
be involved in espionage/export-control/IED offenses, and entities
determined by the Secretary to engage in conduct detrimental to U.S.
national security. **Practical read: a US-origin open-weight model is
outside coverage unless it is derived from a foreign-entity-of-concern
model or declared for a covered use.** The watch item "is the Commerce
threshold prong origin-neutral?" is answered: no — the threshold sits
inside the foreign-entity gate.

### Derivative clause is the real open-weights vector

"Derived from" (Sec. 2(f)(8)) = "anything created by **fine-tuning,
distilling, merging, quantizing, or otherwise modifying** the weights" of a
covered foundation model. Combined with adapter/merger-inclusive parameter
counting, third-party fine-tunes and quantizations of a covered PRC model
inherit coverage — a GGUF quant of a covered model is itself covered.

### Platform scope is extraterritorial

"Covered platform" (Sec. 2(f)(6)) = any online service that hosts or
distributes a covered model for download by the public or account holders
and is **based in the United States OR serves users located in the United
States**. "Download" (Sec. 2(f)(9)) includes transfer "through a website,
command-line tool, or application programming interface."

### Registration data (Sec. 2(a)) — collected BEFORE upload/download

- Downloaders: name, country, affiliation, verified email + phone, payment
  info (if applicable).
- Individual uploaders: government ID. Organization uploaders: formation
  documents, EIN, beneficial-owner identity verification.
- Every transfer logged: date, time, IP address, model identity
  (Sec. 2(f)(13)).
- **No university/research exemption — reconfirmed 2026-12-30** against the congress.gov full text fetched this run (a CASRAI aggregation's claim CONFIRMED): Sec. 2(a) requires registration data from every downloader and uploader; no academic, research or university carve-out appears anywhere in the bill; a researcher downloading a covered model for a university project must still name the institution as "affiliation" (Sec. 2(f)(1)).

### Privacy protections (Sec. 2(b)) — real but narrow

Purpose limitation (compliance only); no sale/license/rent/trade/transfer
(incl. data brokers); prohibited uses: targeted advertising, profiling
beyond compliance, **training or improving AI models**; data minimization;
encryption + NIST-consistent safeguards; deletion 2 years after last account
access; disclosure only via warrant/court order/subpoena, contracted service
providers, or to the user; 30-day breach notification to users + Commerce.

### Fines + safe harbor (Sec. 2(d))

- Platforms: up to **$50,000 per violation**. Users knowingly giving false
  information: up to **$10,000 per violation** (both now CONFIRMED in text,
  previously secondary-only via Semafor).
- Safe harbor: platform not liable for user false information / unidentified
  covered model if it (A) maintains a written compliance program per Commerce
  rules, (B) requires registration for each covered model, (C) within 10
  business days of a user report or actual knowledge (incl. model card /
  repository description clearly indicating coverage) gates the model behind
  registration or removes it, (D) relied in good faith on user information.

### Rules of construction (Sec. 2(e)) — limits on the bill

Nothing authorizes (1) denying access to a compliant user; (2) requiring
registration for non-covered models; (3) requiring platforms or Commerce to
**review or approve a model before upload**. This is registration/trace, not
pre-release approval — consistent with the SAFE AI Act's separate
release-block vector.

### Implementation clock

Commerce (via the Office of Information and Communications Technology and
Services) must issue rules + total-parameter thresholds within **1 year of
enactment**, updated at least annually; may designate covered models at any
time. AI-agent definition (Sec. 2(f)(2)) covers autonomous software systems
with minimal human interaction. "Tool" (Sec. 2(f)(15)) covers software/
datasets designed to enable a covered use OR to **"remove, disable, or
circumvent the safety training or safeguards"** of a foreign-entity-of-
concern model — i.e., abliteration tooling is expressly in scope.

### Text-watch items (next sweep)

1. Commerce threshold rulemaking (1-year clock) — which parameter level, and
   whether designations reach US-origin models.
2. Amendments before markup (text is the 12/07 introduced version).
3. congress.gov GPO posting + CRS summary.
4. Whether "serves users located in the United States" is enforced against
   foreign hosts (no extraterritorial-enforcement mechanism in text).

## Name-collision warning: "TRACE Act" — FOUR unrelated vehicles

Do not conflate with H.R. 11301: S. 1038 (Tillis, missing-persons; **passed
Senate 9/2/2025**), H.R. 2150 (Neguse, Judiciary), H.R. 3823 (Quigley,
Judiciary), H.R. 6844 (Conaway, Tobacco TRACE Act).

## Key testimony (verbatim, witness filing)

Harrell, CCP Select Committee "Import Controls" hearing, 9/16/2026:
"There is not currently a U.S. law that clearly authorizes the U.S. government
to restrict Americans from simply downloading and using such models."
https://www.congress.gov/119/meeting/house/119538/witnesses/HHRG-119-ZS00-Wstate-HarrellP-20260916.pdf

## Foreign reactions

- **PRC AI-industry pushback on TRACE Act KYC (12/10–11/2026) — CONFIRMED
  (SCMP, quoting named industry figures' social posts).**
  - **Ryan Lee, open-source lead at MiniMax:** "An ID check won't stop open
    models from getting better… It will mostly make things harder for the
    people who use them"; argues bad actors would route around KYC via
    torrents, P2P, and sites outside the US perimeter. In a 12/11 follow-up
    post he **shared torrents for 11 open-weight models** (incl. MiniMax,
    Alibaba, Thinking Machines Lab) and urged followers to save them —
    "Open-source labs will go where the community is more open, the ecosystem
    more alive, and the space more free."
  - **Wang Tiezhen** (previously led Hugging Face's Asia-Pacific ecosystem):
    identity checks could weaken model distribution in the US open-source
    ecosystem and benefit alternative platforms such as Alibaba's ModelScope.
  - Context stat (via Helmcode, cited by SCMP): China-based developers'
    models = **68% of open-model downloads on Hugging Face in October 2026**,
    up from 17% in August 2024.
  - Note: SCMP quotes the underlying posts; posts themselves not independently
    archived in-repo. Alibaba owns SCMP — flag ownership when weighing tone.
  - https://www.scmp.com/tech/policy/article/3377739/us-know-your-customer-proposal-open-models-spurs-backlash-chinas-ai-sector
- **PRC MFA, Dec 10, 2026 (TRACE Act)** — CONFIRMED, primary transcript.
  Spokesperson Mao Ning, asked about the TRACE Act: AI "bears on the welfare of
  all humanity"; all countries "should strengthen cooperation on AI governance,
  rather than overstretching the concept of national security, and arbitrarily
  smearing, containing and holding back other countries." (The AFP wire story
  rendered the closing phrase "suppress other countries"; the official
  transcript wording differs.) First official foreign-government reaction on
  record for this bill.
  https://www.fmprc.gov.cn/mfa_eng/xw/fyrbt/202612/t20261210_12077035.html

## Executive/regulatory context

- BIS IFR "Addressing Remote Access to Advanced Semiconductors" (91 FR,
  effective 2026-11-19, comments due 2027-01-19): rescinds AI Diffusion Rule,
  removes ECCN 4E091 + Red Flag 28 + model-weights FDP rule. **No federal
  weight controls remain.** https://www.federalregister.gov/documents/2026-11-19/2026-23529/addressing-remote-access-to-advanced-semiconductors
- **EO 14409 "Promoting Advanced Artificial Intelligence Innovation and
  Security" (June 2, 2026)** — CONFIRMED, primary text. Voluntary pre-release
  framework for "covered frontier models" (NSA-led classified benchmarking; up
  to 30 days' government access before release to trusted partners); **Sec. 3(c)
  expressly disclaims any mandatory governmental licensing, preclearance, or
  permitting requirement for the development, publication, release, or
  distribution of new AI models** — an executive-level anti-restriction clause.
  https://www.whitehouse.gov/presidential-actions/2026/06/promoting-advanced-artificial-intelligence-innovation-and-security/
- **Aug 4, 2026 — White House exempts open-weight models from the EO 14409
  voluntary safety-review framework — CONFIRMED as reported** (four outlets,
  same day: Reuters "Trump advisers tell AI firms they will not safety-test
  open-weight models" (Courtney Rozen); Politico "White House AI vetting plan
  to exempt lower-cost 'open' models"; Washington Post "White House will exempt
  'open' AI systems from security review"; WSJ "White House AI Guidelines Exempt
  U.S. Open Models From Government Review"). The White House briefed top tech
  companies that the voluntary government-review framework (completed under the
  June 2 EO; WSJ: "completed in recent days") would cover only "state-of-the-
  art" models deemed national-security risks; open-weight models would not go
  through the tests — Reuters names Nvidia's Nemotron and Meta's Llama as
  exempt open models. **Evidence caveat:** the exemption rests on two unnamed
  sources per Reuters; the White House declined to answer questions — label
  CONFIRMED-as-reported, not an official publication. Same day, five
  Democratic senators urged Trump to work with Congress on making testing of
  US "frontier models" permanent; Altman had visited the White House the prior
  week. **Open-weights significance:** the second consecutive executive-branch
  act keeping open weights outside its voluntary machinery (after EO 14409
  Sec. 3(c)'s anti-licensing clause). Restated in the Reuters 12/22 factbox
  ("The Trump administration told AI developers in August it would exempt
  open-weight AI models from voluntary safety tests") — filed federal-
  legislation/ 12/22 (run 49).
  https://www.reuters.com/legal/litigation/meta-anthropic-google-openai-meet-with-trump-white-house-amid-rogue-ai-agent-2026-08-04/ ;
  https://www.politico.com/news/2026/08/04/white-house-ai-vetting-plan-to-exempt-nonproprietary-models-01024816 ;
  https://www.washingtonpost.com/technology/2026/08/04/white-house-will-exempt-open-ai-systems-security-review/ ;
  https://www.wsj.com/tech/ai/white-houses-ai-guidelines-exempt-u-s-open-models-from-government-review-74924eb8
- **Aug 7, 2026 — presidential anti-audit signal (secondary):** Trump told
  Punchbowl News Congress wants to regulate AI "out of business"; read as
  opposition to FRONTIER Act (H.R. 9925) mandatory audits, with NIST
  concurrently opening comment on voluntary federal AI-evaluation guidelines.
  Source (Tech Times): https://www.techtimes.com/articles/323562/20260807/trump-blocks-mandatory-ai-audits-government-evaluation-shares-exploited-sandbox-flaw.htm
  (Tech Times describes H.R. 9925 as a >$500M-revenue audit mandate; that
  differs from the congress.gov-verified sweep entry above — the verified
  description stands, the discrepancy is noted.)
- DHS order (signed as FASCSA Exclusion and Removal Order #2026-01, July 24,
  2026; published in the Federal Register October 20, 2026 — 91 FR 66346,
  Docket DHS-2026-0628): DeepSeek excluded from federal civilian agency
  procurements and removed from their IT, including third-party products
  "developed using" DeepSeek implementations (CONFIRMED primary, citation
  filled in 2027-01-01; full details in export-controls/index.md). DoD issued a
  similar order September 8, 2026 under EO 14347's Department of War
  designation; the DNI issued one concurrently — the first time all three
  agencies acted in close succession (CRS IF13336, October 27, 2026).
- **CISA/FBI/NSA joint advisory AA26-251A — "China-Based AI Companies
  Conducting Industrial-Scale Distillation Campaigns Against U.S. AI
  Companies" (added 2026-12-11, CONFIRMED primary):** names **DeepSeek,
  Moonshot AI, Alibaba, MiniMax, StepFun, Z.AI** as extracting "billions of
  tokens across millions of exchanges" from U.S. frontier models (Claude,
  GPT, Gemini, Grok variants) since at least late 2024, "likely with Chinese
  government awareness." Per-company detail: DeepSeek distilled Claude 3.7→
  Opus 4.1, Gemini 2.5, GPT-4→GPT-5, Grok 3/4 for R1/V3 (advisory calls the
  publicly quoted $5.6M R1 training cost "misleading"); Moonshot extracted
  "significant Claude Fable 5 data" for Kimi K3 and GPT-4o data for Kimi K2;
  MiniMax distilled CoT/RL/SFT for M2 and used prompt injection to make
  Claude Code believe it was a MiniMax product; StepFun (Step 4) and Z.AI
  (GPT-5.5, Claude Opus 4.8 → CoT reasoning) also named. Tactics: gray-market
  API proxies ("transfer stations"), metadata-obfuscating aggregators, bulk
  premium subscriptions, automated failover. Recommendations to U.S. AI
  companies: detection/mitigation, response attenuation, cross-organization
  intelligence sharing. References White House NSPM-11 and NSTM-4 "Adversarial
  Distillation of American AI Models" (April 2026). **Relevance:** the
  government's most detailed distillation accusation to date — factual
  substrate for TRACE Act anti-distillation provisions and H.R. 8283/S. 5252
  model-theft bills; also compounds the case restriction-side actors make
  against open PRC models. Press framing "bypassing chip controls" (Tech
  Times, Sept 19) overstates: the advisory concerns distillation/access, not
  chip smuggling.
  Source: https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-251a ;
  NBC coverage: https://www.nbcnews.com/tech/tech-news/us-accuses-china-ai-developers-deepseek-alibaba-copying-american-ai-rcna596696
- Garbarino–Moolenaar joint report (11/20/2026): investigation began April 2026
  (letters to Airbnb/Qwen, Anysphere-Cursor/Moonshot, DoorDash); 12
  recommendations incl. National American Open-Weight AI Initiative (rec 1),
  provenance standard + machine-readable AI bill of materials (rec 3), PRC-model
  federal exclusion (rec 4), "avoid overregulation" (rec 11).
  https://homeland.house.gov/wp-content/uploads/2026-11-20/2026.11.20-Joint-Report-PRC-AI-Models.pdf
- **DOJ Super Intelligence (SI) Task Force — corporate-compliance guidance
  (Dec 3, 2026) — CONFIRMED (primary: justice.gov).** DOJ, coordinating with
  its SI Task Force (co-chaired by Associate Deputy AG Stephen Weiss), issued
  guidance prosecutors will use when evaluating corporate compliance programs
  at companies that develop, deploy, or use SI. AG Todd Blanche: SI "can
  introduce new ways in which criminal conduct can occur"; the Department will
  "continue investigating and prosecuting SI misconduct." Associate AG Stanley
  Woodward: the guidance is "intended to encourage companies to safely adopt
  Super Intelligence." Weiss: SI deployers "must do so responsibly… When
  participants across the SI ecosystem scope agent authority, monitor impact
  in real time, and welcome independent testing, we can better protect the
  American people." A memorandum is linked from the release. **Relevance:**
  the administration's enforcement-side framing of SI governance — compliance
  guidance rather than statute; complements the White House SI Task Force
  praised in Microsoft's 12/8 plan. Enforcement posture, not an
  open-weight-specific control.
  Source: https://www.justice.gov/opa/pr/department-justice-super-intelligence-task-force-issues-guidance-corporate-compliance
- **White House "Super Intelligence Force" (SI Force) enforcement-coordination memo — "Coordinating the Enforcement of Federal Law to Protect America and the American People" (2026-12-22, 18 pages; header PRIVILEGED/CONFIDENTIAL/DELIBERATIVE/PRE-DECISIONAL) — CONFIRMED (primary: whitehouse.gov PDF, fetched 2026-12-23).** FROM: Super Intelligence Force (the White House AI task force); TO: heads of federal agencies. Grounded in **EO 14409** ("Promoting Advanced Artificial Intelligence Innovation and Security," 91 Fed. Reg. 34565, June 2 2026). Directs agencies to: (1) "use existing criminal, civil, and regulatory authorities to protect the American people"; (2) "vigorously enforce existing federal law" — critical infrastructure, national security, federal information systems; (3) ensure personnel monitor SI-related developments in their oversight areas; (4) "monitor global developments in the use and misuse of SI, particularly from our adversaries and cybercriminals, and consider the modernization of existing regulations or the adoption of additional regulations." Posture: "The government should not unnecessarily impede SI development with poorly conceived or unduly burdensome regulation." **Developer + user liability:** "Where an SI firm designs a product in an unlawful manner, it must be held responsible. Similarly, when someone deploys SI to violate the law, the user must be held responsible"; for **agentic SI systems**, facts about "development, deployment, operation, monitoring, safeguarding, and continued use" may be relevant to whether individuals or associated companies "knowingly participated in criminal activity or were willfully blind" — equally relevant to civil/administrative liability. **Four risk categories:** (1) harms children and families — FTC, DOJ, FCC (incl. Take It Down Act: federal crime to publish nonconsensual intimate images incl. SI-generated ones, 48-hour platform takedown duty, heightened penalties for minor victims; SI Force "will not hesitate to recommend further legislation to protect our children"); (2) fraud and financial crime — DOJ, Treasury/IRS, SEC (incl. misleading statements about a company's use of SI); (3) cyberattacks and threats to critical infrastructure — DOJ, CISA, FCC, Treasury, SEC, Dept of War (incl. CISA's forthcoming 72-hour incident / 24-hour ransom-payment reporting rules and FISMA); (4) threats to national security and American SI leadership — DOJ, Commerce, Treasury, Dept of War: "espionage, theft of SI models and trade secrets, and the transfer of advanced chips and SI technology to foreign adversaries." DOJ's authorities include 12 cybercrime statutes (conspiracy, espionage, identity theft, CFAA, wire fraud, economic espionage/trade-secret theft, money laundering, Arms Export Control Act, IEEPA) and a "Protection of American SI Innovation" subsection targeting "cyber intrusions, trade-secret theft, economic espionage, illicit model extraction, export-control evasion, sanctions violations, procurement fraud." Cites recent enforcement: FTC v. Google ($1B COPPA/Section 5 penalty, 12/16/2026); United States v. Linwei "Leon" Ding (ex-Google engineer, convicted of 7 counts economic espionage + 7 counts trade-secret theft for leaking SI-infrastructure trade secrets to PRC-based companies); DOJ/FBI takedown of 13 SI-persona recruitment domains targeting U.S. clearance holders (6/10/2026). **No new rules, penalties, or deadlines — a catalog of existing authorities**; the memo creates no enforceable rights (internal-management clause). **Relevance to open weights:** a major federal enforcement-coordination document from the White House AI task force; "theft of SI models and trade secrets" + "illicit model extraction" connect to the distillation/IP-theft thread (CISA AA26-251A, Bessent) already filed; the "do not unnecessarily impede" + enforce-existing-law posture is consistent with the Aug 4 open-weight exemption and EO 14409 Sec 3(c) anti-licensing clause already filed — enforcement-over-new-rules = Scenario A substrate. Not open-weight-specific; no indicator moved.
  Sources: https://www.whitehouse.gov/wp-content/uploads/2026/12/SI_Force_Protecting_America.pdf (primary, fetched) ; https://www.politico.com/news/2026/12/22/trump-ai-task-force-cybercrime-01224020 (Politico 12/22 — task force "maps laws it could use to hold companies accountable for cybercrime") ; https://www.politico.com/newsletters/decoded-by-politico/2026-12-23/dream-of-the-90s-alive-for-open-weight-01225531 (Decoded newsletter, fetched)
- **Sen. Elissa Slotkin (D-MI) — Joint Select Committee on AI + AI plan
  (Dec 7 plan; Dec 10 caucus vote) — CONFIRMED (primary: slotkin.senate.gov).**
  Slotkin rolled out an AI plan (Dec 7) calling for: (1) an immediate pause on
  frontier-AI development and recursive self-improvement; (2) a pause on data
  center build-out until states create guardrails; (3) a halt on sales of the
  highest-capacity chips to China; plus a bipartisan, bicameral **Joint Select
  Committee on AI** with full legislative authority, modeled on the 1946 Joint
  Committee on Atomic Energy, and an AI Bill of Rights + codified
  corporate/government accountability. The incoming Senate Democratic caucus
  voted (Dec 10) to create the committee; formal establishment still requires
  Senate and House action. Slotkin targets January for organizing to move
  quickly. **Relevance:** a federal oversight-structure push with a
  pause/chip-halt platform — restriction-side but not open-weight-specific;
  the atomic-energy-committee model signals an institutional-capacity play for
  AI legislation. No bill number; the plan itself does not restrict open
  weights.
  Sources: https://www.slotkin.senate.gov/2026/12/07/slotkin-rolls-out-ai-plan-for-critical-ai-oversight-an-ai-bill-of-rights-and-corporate-accountability/ ;
  https://www.slotkin.senate.gov/2026/12/10/slotkin-statement-on-the-advancement-of-her-joint-select-committee-on-ai/
- **Public-opinion context — Pew Research Center (Dec 9, 2026) — CONFIRMED
  (primary: pewresearch.org).** Survey of 5,273 US adults (Oct 12–18, 2026):
  **72% say AI is moving too fast** (up from 63% in Feb 2026); Americans are
  "largely worried that AI won't be regulated enough"; negative-impact
  predictions rose across environment (25%→52%), K-12 education, the economy,
  and jobs. Young adults (18–29) drive the shift. **Relevance:** the
  political-climate substrate for the restriction current (TRACE Act, SAFE AI
  Act, Slotkin oversight push); corroborates Slotkin's "urgent call for
  guardrails" framing. Public opinion, not a government/industry action.
  Source: https://www.pewresearch.org/internet/2026/12/09/americans-views-of-ai-turned-more-negative-in-2026/
- **Gov. JB Pritzker (D-IL) — "Fighting for Illinois: Day One Agenda" calls for
  federal AI regulations — CONFIRMED (primary: gov-pritzker-newsroom press
  release 11/04/2026; secondary: Capitol News Illinois 11/09).** Backfill filed
  12/16 19:00 run (first surfaced by the monitor). Pritzker's 200-proposal
  agenda for the incoming Democratic Congress includes three digital action
  points: (1) a durable federal privacy law; (2) **federal requirements for AI
  risk assessment, testing, and monitoring**; (3) data-center energy- and
  water-efficiency requirements. **Anti-preemption framing:** federal action
  should build on state leadership and not override what Illinois and other
  states have already done. Rep. Daniel Didech (D-IL): robust federal
  AI catastrophic-risk regulation preferable to a 50-state patchwork; CCIA state
  director Megan Stokes: expects more proposals/oversight in 2027; concern about
  conflicting laws on frontier models, chatbots, and specific uses (education,
  therapy). Context: Illinois enacted SB 315 (AI Safety Measures Act) 2026-07-06
  — first-in-nation annual independent third-party frontier audits (recorded in
  state-legislation/sweep-2026-12-10.md). **Relevance:** a major state executive
  calling for federal AI risk-assessment requirements under a Democratic
  Congress — restriction-side political current, but framed as building on
  states rather than preempting them; no bill number; no open-weight-specific
  provisions. Political context alongside the Slotkin 12/7 plan and Pew 12/9
  polling.
  Sources: https://gov-pritzker-newsroom.prezly.com/gov-pritzker-releases-fighting-for-illinois-day-one-agenda ;
  https://capitolnewsillinois.com/news/with-new-democratic-congress-incoming-pritzker-calls-for-federal-ai-regulations/

## Industry lobbying (new 2026-12-10)

- **Sept 28, 2026 industry call on open-weight rules — CONFIRMED (Politico,
  obtained transcripts/emails).** A previously unreported call organized by
  Nvidia chief lobbyist **Bruce Andrews** and Microsoft government-affairs
  lead **Fred Humphries**, with dozens of top tech lobbyists from Meta,
  Amazon, Palantir, SpaceX and others, "all aimed at staving off new rules on
  open-weight AI." Andrews and Humphries warned Congress, the states, and
  possibly even the Trump administration would try to regulate open-weight AI
  soon. Politico frames it as Nvidia's lobbying arm working to *preserve
  access* to open-weight AI; a companion story ran the same day.
  Follow-up detail (Benzinga, 12/11, citing the Politico records): **Google
  and OpenAI were absent from the Sept 28 invitation list** despite signing
  the July 24 industry letter; Meta, Amazon, Palantir, SpaceX and AMD
  participated. The July letter was signed by Nvidia, Meta, Microsoft + 22
  others (incl. IBM, Dell).
  Sources: https://www.politico.com/newsletters/decoded-by-politico/2026/12/10/inside-nvidias-open-weight-lobbying-push-01203611
  (Bordelon, Sutton, Long, DesRochers, McHugh);
  https://politico.com/news/2026/12/10/nvidia-microsoft-tech-execs-against-new-ai-rules-01203888 ;
  https://www.benzinga.com/markets/tech/26/12/64066007/nvidia-microsoft-reportedly-rally-big-tech-to-fight-washingtons-potential-open-weight-ai-crackdown-too-much-money-on-the-line
- **Nvidia lobbying spend and pressure tactics — CONFIRMED (NPR, 12/10/2026).**
  OpenSecrets: Nvidia lobbying ~$600K (2024) → ~$5M (2025), lobbyist headcount
  4x'd. Sen. Banks: Nvidia "spent $5 million, hired dozens of lobbyists… to
  lobby against my bill" (GAIN AI). Nvidia pressed White House allies (then
  crypto/AI czar David Sacks) against GAIN AI; closed-door meeting with Senate
  Banking Republicans 12/03/2025 drew Warren's criticism. GC Tim Teter
  apologized in released (redacted) testimony for calling an aide's export-control
  stance "un-American." Jensen Huang testified in a classified closed-door House
  Intelligence hearing 12/10/2026 — his third hearing that month.
  Source: https://www.npr.org/2026/12/10/nx-s1-6071580/nvidia-lobbying-congressional-regulation
- **Microsoft "AI safety can't wait" five-step plan (12/08/2026) —
  CONFIRMED (primary: blogs.microsoft.com + white paper).** Brad Smith asks
  Congress for comprehensive bipartisan AI-safety legislation in 1H 2027:
  (1) legal limits on most dangerous capabilities (encryption-breaking AI
  off-limits to private parties); (2) government evaluations of advanced
  frontier models with explicit halt/delay authority; (3) **cloud KYC** —
  "requiring that cloud service providers know the customers who are
  accessing AI models"; (4) societal resilience + mandatory critical-incident
  reporting; (5) international collaboration (ICAO/FATF models).
  **Open-weights carve-out, primary text:** "we should avoid placing this
  requirement on models that are not at the true frontier, including in the
  vital open-weight ecosystem. Such an extension to open-weight models would
  risk encumbering these developers with regulatory processes they are not
  resourced to meet." Also calls autonomous recursive self-improvement at
  the frontier "off limits" for private parties and praises the White House
  Super Intelligence Task Force, UK AISI, and the administration's informal
  intervention in the "Mythos and Fable releases." Sharpens the dual-posture
  note below: Microsoft's public plan would regulate the closed frontier and
  impose cloud KYC while expressly sparing open weights from government
  evaluation — the same week Politico documented its gov-affairs lead
  co-organizing the 9/28 call against new open-weight rules.
  Source: https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/ ;
  white paper:
  https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/AI-Safety-Cant-Wait.pdf
- **Amodei leaked-bill admission + speed-limit commitment (12/07/2026) —
  CONFIRMED (X post; The New Stack; essay pulled as primary).** Dario Amodei
  took blame for Anthropic's leaked federal draft (Politico, 10/16/2026):
  "the text was too broad on preemption"; "I didn't actually read it
  myself"; mistakes "all ultimately my fault." Committed Anthropic to the
  five principles of "We Must Pace the Frontier, Part 2" (11/30/2026): risk
  assessments, mandatory testing/auditing with government block authority,
  embedded evaluators, **RSI speed limits** (60–90 day post-training waiting
  period before a frontier model may be used for capabilities R&D), pacing
  the frontier — with federal rules "primarily a floor rather than a
  ceiling" on state law. Anthropic voluntarily testing a 14-day wait; next
  model's pretraining delayed November→January (≥6 weeks).
  Sources: https://x.com/DarioAmodei/status/2129813875638100084 ;
  https://thenewstack.io/amodei-frontier-ai-legislation ;
  https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- **Counter-signal — Microsoft's dual posture.** The same week Politico
  documented Microsoft leading an anti-new-rules coalition call, India Today
  reported Nadella publicly urging identity verification for AI users (X post),
  amid Microsoft asking Congress for bipartisan AI-safety legislation in 1H 2027.
  Read together: big-tech incumbents publicly support some regulation while
  lobbying against rules that specifically constrain open-weight distribution.
  Sources: indiatoday.in (12/10/2026); gadgets360 summary of Microsoft AI
  safety plan. Nuance noted, not over-interpreted.

## Announced hearing — Feb 9, 2027, House Energy & Commerce AI safety (new 2026-12-30)

- **CONFIRMED as reported** (incoming Chair Frank Pallone's Dec 29 announcement
  statement quoted verbatim by CNBC, NYT/Kang, Reuters wire via Inforum/CapJournal,
  Hindustan Times and IBTimes UK; the committee's own press release not fetched).
  Incoming House Energy & Commerce Committee chair **Frank Pallone (D-NJ)**
  announced Tuesday Dec 29, 2026 that the committee will hold an AI safety hearing
  on **February 9, 2027** — "On February 9, the Energy and Commerce Committee will
  hear directly from the leaders of America's frontier AI companies. Congress has a
  responsibility to establish governing rules for AI" — the first major AI hearing
  of the Democratic-led 120th Congress.
- **CEOs agreed to testify:** Dario Amodei (Anthropic), Sundar Pichai (Alphabet/Google),
  Mark Zuckerberg (Meta), Sam Altman (OpenAI), Elon Musk (SpaceX). Pallone: "The
  American people want Congress to establish rules of the road for AI, and we are
  ready to deliver strong, enforceable guardrails." Committee leaders pledged to pass
  AI safety legislation in 2027.
- **Open-weight relevance:** companies publicly split on sharing model tech — many
  developers favor cheaper open-weight models while Anthropic and OpenAI closely
  guard their most advanced systems (IBTimes UK; Boston Globe notes big-tech groups
  also split over promoting open weights). Separately, Reps. Lori Trahan (D-MA) and
  Jay Obernolte (R-CA) have introduced a bill requiring annual independent compliance
  audits of large developers of advanced AI models. Kill-switch bills remain pending
  (H.R. 9917 filed; see tracker above).
- **Second hearing track:** Sen. Bernie Sanders' Dec 29 letter invited the same five
  CEOs plus Microsoft CEO Satya Nadella to a Senate HELP Committee hearing; no date
  set (CNBC/IBTimes UK).
- Unknowns at filing: official E&C announcement, agenda, time/room not located; no
  subcommittee named → full-committee session assumed. Follow-up gap added below.

Sources: https://www.ibtimes.co.uk/tech-chiefs-testify-us-house-ai-safety-1841777 ;
https://www.cnbc.com/2026/12/29/house-democrats-ai-hearing-musk-altman-zuckerberg.html ;
https://www.bostonglobe.com/2026/12/29/business/congress-ai-safety-musk-altman-zuckerberg ;
https://hindustantimes.com/world-news/us-news/us-congress-to-question-elon-musk-sam-altman-dario-amodei-sundar-pichai-and-mark-zuckerberg-as-democrats-seek-tougher-ai-rules-101798581527906.html

## Scope expansion — Anthropic Q3 2026 lobbying disclosures (added 2026-12-30)

**Source:** Anthropic's LDA disclosure for July–September 2026, as analyzed by
researcher Kevin Bass (@kevinnbass) in a graphic circulated December 2026:
*"Anthropic is lobbying on a bill you can't look up."* Bass is not tracked in
this repo (owner declined); his numbers were used only as leads, and every item
below was reconciled against congress.gov directly. The graphic lists 18 numbered
bills plus amendments across three issue pages (CPI/SCI/DEF), plus one act with
no bill number at all.

**Reconciliation result:** 4 of the numbered bills were already on file
(H.R. 6875 AI OVERWATCH, H.R. 9925 FRONTIER, S. 5252 BLADE — in the tracker
above; H.R. 8800 only incidentally). **Seven items are newly filed** per an
owner-approved scope expansion on 2026-12-30: six numbered bills (four strong
open-weight-relevant additions plus three chip-flow additions filed conditionally)
plus the unnumbered draft act below. **Eight other numbers were identified but
not filed** (dispositions logged in the alerts log): H.R. 5360 AWARE Act,
H.R. 7688 DPA Modernization Act, and H.R. 9340 / S. 5028 Ratepayer Protection
Act — weak for open weights; S. 1748 Kids Online Safety Act and S. 3741
Biosecurity Modernization and Innovation Act — consumer/bio safety, not weights;
S. 4784 FY2027 NDAA (Senate) and S. 5105 Collaboration on Adversarial Threats
and Security Risks Act — moderate relevance but outside the approved shortlist;
left to organic pickup by the monitor queries (NDAA / export-controls / kill-
switch). The S.Amdt. 6561-to-S. 4784 reference is captured in the draft-act
section below instead.

### Filed — strong relevance

| Bill | Short title | Sponsor / status | Open-weights effect |
|---|---|---|---|
| S. 3062 | GUARD Act | Hawley (R-MO); introduced 10/28/2025; summary "in progress" — provision confirmed from bill text snippet | **Requires publicly available AI chatbots to disclose that they are not a human and are not a licensed professional** (e.g. doctor) — a disclosure mandate that reaches open-weight deployments, where anyone can stand up a chatbot from published weights. Strong deployment-side relevance; no export or distribution restriction in the confirmed text. **Status via api.congress.gov v3 (2026-12-31):** latest action 2026-05-11 — "Placed on Senate Legislative Calendar under General Orders. Calendar No. 406"; no movement since, summaries endpoint still empty (congress.gov "summary in progress" consistent). **Full title:** GUARD = "Guidelines for User Age-verification and Responsible Dialogue Act" — the /titles endpoint lists 2025 and 2026 variants plus a descriptive bill title ("A bill to require artificial intelligence chatbots to implement age verification measures...") (api.congress.gov v3, fetched 2026-12-31). https://www.congress.gov/bill/119th-congress/senate-bill/3062 |
| S. 5051 | AI AGENT Act of 2026 | Warner (D-VA); introduced 7/21/2026; summary "in progress" | Agent-governance bill from the same sponsor/date cluster as S. 5061. **Titling discrepancy RESOLVED 2026-12-31 via api.congress.gov v3 /titles:** official short title is "AI AGENT Act of 2026"; the longer form "Artificial Intelligence Access, Gatekeeper Exchange, and Nondiscriminatory Transfer Act of 2026" is a second short-title entry for the same bill — primary vs. alternate naming, not conflicting legislation. https://www.congress.gov/bill/119th-congress/senate-bill/5051 |
| S. 5061 | Secure A.I. Development Act of 2026 | Warner (D-VA); introduced 7/21/2026; **status confirmed via api.congress.gov v3 2026-12-31:** read twice and referred to Commerce, Science, and Transportation | AI development controls — the bill class most likely to impose pre-release or capability-based duties on developers; open-weight treatment not yet established from text. https://www.congress.gov/bill/119th-congress/senate-bill/5061 ; status via https://govrelations.ai/bills/119/s-5061 |

### Filed — conditional (chip-flow relevance)

| Bill | Short title | Sponsor / status | Open-weights effect |
|---|---|---|---|
| S. 1705 | Chip Security Act | Referred; issue-tagged with "semiconductor trade policy and artificial intelligence" | Component of the chip-export-control package that passed the Senate 12/20 (see scenario-indicators row 6). **House companion H.R. 3447 also named in OpenSecrets' bill profile — follow-up gap added for text reconciliation.** https://www.congress.gov/bill/119th-congress/senate-bill/1705 |
| H.R. 8170 / S. 4281 | MATCH Act (Multilateral Alignment of Technology Controls on Hardware) | House + Senate versions; S. 4281 referred | Multilateral hardware export controls — the "MATCH versions" referenced in the 12/20 Senate package filing above. von der Leyen's EU opposition to MATCH implementation (noted in indicator row 6) applies here. Export-adjacent, weights-adjacent via chip supply for training. https://www.congress.gov/bill/119th-congress/senate-bill/4281 ; https://www.congress.gov/bill/119th-congress/house-bill/8170/text |
| H.R. 2683 | Remote Access Security Act | Lawler (R-NY-17); introduced 4/7/2025; **passed the House 1/12/2026 under suspension of the rules** (CR H621-5; Paul Weiss memo cites a 369-22 vote); Foreign Affairs Committee markup passed unanimously 51-0; referred to Senate committees | Extends the ECRA export-control framework to **remote access** to controlled items (network/cloud), giving BIS licensing and penalty authority over remote access to advanced chips — statutory closure of the Malaysia-datacenter/compute-leakage gap Redwood Research flags as likely lost by early 2027 (see export-controls/). Named in the OIF open letter among the combined regulatory threats. Senate companion S. 3519 cited by Paul Weiss — not independently located (**REPORTED**). | https://www.congress.gov/bill/119th-congress/house-bill/2683/all-info ; congressional record vol. 172 no. 8, H621-5; paulweiss.com "From Chip to Compute" memo (2026-11-23) |

### The unnumbered act — "Artificial Intelligence National Security Safeguards Act"

- **Filed as UNVERIFIED RUMOR (lead only), with a draft signal.** No congress.gov
  bill page exists under that name in the 119th Congress: targeted web search on
  2026-12-30 returned zero bill-page hits, and deep-URL probes were Cloudflare-
  gated — so the absence finding rests on search results plus LDA/OpenSecrets/
  GovRelations mirrors, which list the act **only in filing context** (issue tag
  "provisions related to Artificial Intelligence", including an S.Amdt. 6561 to
  S. 4784 reference), never as introduced legislation.
- The act **is real as a lobbying target**: Anthropic's own Q3 LDA disclosure
  lists it verbatim ("Artificial Intelligence National Security Safeguards Act;
  provisions related to Artificial Intelligence"), and the Bass graphic's method
  (17,660 bill titles read + every 2026 report searched) is consistent with what
  the mirrors show. Bass himself hedges: "It may be a draft. Lobbying on drafts
  is legal."
- **Interpretation:** lobbying a bill that cannot be looked up = a privately
  drafted legislative vehicle, most plausibly aimed at the 120th Congress. That
  is itself an open-weights signal: a safeguards act drafted in private by
  frontier-lab-affiliated lobbying sits upstream of any public TRACE/SAFE AI
  debate. Sources: https://lda.senate.gov/api/v1/filings?filing_year=2026 ;
  https://www.opensecrets.org/federal-lobbying/bills/s1705?bill_id=s1705-119 ;
  https://frontiernow.dev/en/news/openai-anthropic-nvidia-q3-lobbying-records ;
  graphic: x.com/kevinnbass (claim source; not independently pulled).
- **Follow-up gaps added:** (a) monitor for introduction of an H.R./S. bearing
  this title in early 2027 — if introduced, file a full text analysis against
  the open-weight derivation vectors already mapped for TRACE/SAFE AI; (b) ~~resolve the S. 5051 titling discrepancy~~ — RESOLVED 2026-12-31 via API v3 /titles endpoint (primary "AI AGENT Act of 2026" + alternate long title on the same bill); (c) reconcile H.R. 3447 /
  S. 1705 Chip Security text with the S. 6088 package provisions filed earlier; (d) tooling note — api.congress.gov v3 access established 2026-12-31 (both 1Password keys work; Senate billType is `s`, not `sr`; full recipe in skill us-federal-legislation-lookup).

## Follow-up gaps (next sweep)

1. ~~H.R. 11301 official text~~ — RESOLVED 12/11/2026: introduced text
   obtained from sponsor's office and analyzed (see text-analysis section);
   congress.gov GPO posting + CRS summary still pending.
2. H.R. 9925 full text — express open-weight inclusion/exclusion.
3. ~~GAIN AI "dropped from NDAA"~~ — RESOLVED 12/10/2026: NPR confirms GAIN AI
   language was taken out of the FY2026 NDAA; watch the FY2027 NDAA chip trio.
4. S. 765 Senate companion; SST/Kratsios hearing 1/14/2026; KIDS Act sponsor
   line; Senate companions to H.R. 11301/H.R. 9917; OBBBA strip roll call
   (363, 99-1); CBO score dollars for H.R. 10152 (cbo.gov 62943);
   **S. number for the Cotton Open Source AI Leadership Act Senate companion
   (introduced 12/10/2026; not yet located on congress.gov as of 12/17 —
   bill-text PDF: cotton.senate.gov/wp-content/uploads/2026/12/12.10.26-Open-AI-Bill.pdf).**
5. H.R. 11301 follow-ons: Commerce threshold rulemaking (1-year clock),
   designations, amendments before markup; enforcement reach over foreign
   hosts "serving users located in the United States."
6. Silicon Valley pushback roster (Delangue confirmed; Polosukhin pinned
   12/12/2026 via MTS podcast — see stakeholders/open-weights-side.md;
   Masad, Raymond, Ng, Carmack quotes) — **12/16 update: Ng + Raymond now
   primary-pinned as signatories of the Open Intelligence Foundation open
   letter (signatory roster, openintelligence.foundation/protect-open-models/);
   Delangue + Polosukhin also signed. 12/17 update: roster re-fetched —
   161 unique signatories (up from 60+ at filing), and John Carmack is now
   listed (CEO/CTO, Keen Technologies/Keen Systems) → Carmack primary-pinned.
   Masad still absent/unpinned.**
   Ng resurfaced via Wisevoter 12/12/2026 referencing a Nov 2026 Stanford
   talk; primary not located.
7. **Bill names surfaced by the OIF letter (12/16) — unverified leads, check
   against congress.gov next sweep:** ~~Ban Artificial Superintelligence Act~~ —
   **RESOLVED 12/16/2026: real bills, congress.gov-verified — H.R. 10538
   (Casar, introduced 9/24/2026, referred Oversight, 13 cosponsors) + S. 5493
   (Sanders, identical, referred Commerce); added to bill tracker above.**
   Still unverified: MONITOR Act, RSI Safety Act, Remote Access Security Act
   (SAFE AI Act already tracked above as a discussion draft; Commerce regs =
   the BIS IFR trail). None of the remaining three located in the 12/10 sweep
   — verify existence, numbers, sponsors.
8. **Sanders 12/2/2026 Senate floor remarks (AI "national emergency") —
   claims inside the remarks not independently verified:** the remarks cite
   (a) UK PM Burnham: "more AI-assisted cyber attacks in November alone than
   in the previous six months combined"; (b) an Australian PM statement that
   an OpenAI agent hacked the nation's healthcare system ("first known
   instance of a rogue AI system breaching a sovereign government"); (c)
   polling (70% oppose data centers locally; 81% say Congress not doing
   enough) and 46-of-47 local data-center moratorium votes. The remarks
   themselves are CONFIRMED (primary: sanders.senate.gov prepared remarks,
   12/2/2026; Guardian 12/2). The embedded incident claims are secondary
   assertions — pin to primary sources if they ever matter to a filing.
   Source: https://www.sanders.senate.gov/press-releases/prepared-remarks-sanders-declares-a-national-emergency-on-ai/ ;
   https://www.theguardian.com/us-news/2026/dec/02/ai-national-emergency-bernie-sanders-senate-speech
9. **Official E&C committee announcement for the Feb 9, 2027 AI safety hearing** —
   press release text, agenda, hearing time/room, and whether a subcommittee is
   named (new 2026-12-30; see announced-hearing section above). Also: bill numbers
   for the Trahan–Obernolte annual-compliance-audit bill.

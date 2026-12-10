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

1. **H.R. 11301 TRACE Act** — Commerce-set size/capability threshold prong
   (text not yet posted; origin-neutrality is the watch item).
2. **H.R. 9917 AI Kill Switch Act** — DHS defines "covered technology";
   weights-availability is an explicit rulemaking factor; $2M/$20M per day.
3. **FRONTIER/SAFE AI compute-and-derivation counting** — the SAFE AI Act
   discussion draft (Jacobs/Maloy/Beyer, Nov–Dec 2026, not introduced) would
   make fine-tuned/distilled/quantized/pruned/merged frontier models *themselves*
   frontier models (rebuttable) — a general vector by derivation, not origin.

Countervailing signals: H.R. 10152 Sec. 4 expressly bars Commerce from banning
or restricting ANY open model; H.R. 8094 Sec. 2(c) exempts fully open-source
models; Garbarino–Moolenaar rec 11 says "avoid overregulation" and rec 1
proposes a National American Open-Weight AI Initiative.

## Bill tracker (verified 2026-12-10)

| Bill | Short title | Sponsor | Scope | Status | Open-weights effect |
|---|---|---|---|---|---|
| H.R. 11301 | TRACE Act | Gottheimer (D-NJ) + Moolenaar (R-MI) | Mixed: adversarial-origin + Commerce threshold prong | Introduced 12/09/2026; referred E&C; **official title now posted 12/10** ("To require covered platforms to collect and maintain registration information from users who upload or download certain artificial intelligence models, agents, and tools"); **bill text STILL not posted** (congress.gov shows CRS summary pending text) | KYC registration for uploads/downloads on platforms (HF, GitHub named in press); $50K/$10K fines (secondary, pending text) |
| H.R. 10152 | Open-Source AI Leadership Act | Evans (R-CO) | FOREIGN-targeted + pro-US-open | **Ordered reported by E&C 26-21 (9/16/2026)**; CBO score 12/1/2026 | Commerce risk assessments of China/Iran/NK/Russia open models; **Sec. 4 bars banning/restricting any open model** |
| H.R. 9917 | AI Kill Switch Act | Lieu (D-CA) + Moran (R-TX); 15 cosponsors | GENERAL via DHS rulemaking | Introduced 7/23/2026; Homeland subcommittee | Shutdown capability; weights-availability a rulemaking factor; personal/academic/non-commercial exemption; "open-weight" never appears in text |
| S. 5471 | AI Systems Transparency Act | Coons + Britt/Schatz/Lankford | GENERAL (transparency) | Introduced 9/23/2026; Senate Commerce | First Senate definition of "open weight model"; FTC disclosure duties at ≥1M US monthly users (≥100K if minors) |
| H.R. 9925 | FRONTIER Act | Obernolte + 5 | GENERAL (compute threshold) | Introduced 7/23/2026; E&C + Science; **presidential opposition signaled 8/7/2026** (Punchbowl interview, via Tech Times) | >10^26 FLOP cumulative; "deploy" includes third-party availability; open-weight treatment unverified |
| H.R. 8094 | AI Foundation Model Transparency Act | Beyer (D-VA) + Lawler, Jacobs | GENERAL but **exemptive** | Introduced 3/26/2026; E&C | Download-instance coverage triggers; **Sec. 2(c): fully open-source model exempt** |
| H.R. 8283 | Deterring American AI Model Theft Act | Huizenga + Moolenaar; 21 cosponsors | FOREIGN + closed-model-protective | **Ordered reported (amended) 43-0 (4/22/2026)**, Foreign Affairs | Sanctions for extraction attacks on CLOSED US models; open weights outside definition; ToS-consistent training legit |
| S. 5252 | BLADE Act | Hagerty + Kim/Scott/Cortez Masto | FOREIGN + closed-model-protective | Introduced 8/5/2026; Senate Banking | Senate counterpart to H.R. 8283 |
| S. 3150 / H.R. 5885 | GAIN AI Act | Banks + Warren/Cotton/Schumer / Moolenaar | FOREIGN (chips only) | Introduced; Banking + Foreign Affairs; **language taken OUT of the FY2026 NDAA and fizzled in Congress (NPR, 12/10/2026)**; chip-control trio now moving in the FY2027 NDAA process — Warren (12/08): "I expect them to stay on… All three. And I will fight." | **No model-weights or distribution provisions in text**; "dropped from NDAA" claim now CONFIRMED for FY2026 (NPR) |
| H.R. 1121 | No DeepSeek on Government Devices | Gottheimer | FOREIGN (vendor-specific) | Introduced 2/7/2025; Oversight | Federal IT removal; not a distribution restriction |
| H.R. 6275 | China AI Power Report Act | Del. Moylan (R-GU) | FOREIGN (reporting) | Ordered reported (amended) 47-0 (1/21/2026) | No distribution provisions |
| H.R. 5388 | American AI Leadership and Uniformity Act | Baumgartner (R-WA) | ANTI-RESTRICTION | Introduced 9/16/2025; 12 committees | 5-year moratorium preempting state AI model restrictions in interstate commerce |
| H.R. 7757 | KIDS Act | Guthrie (R-KY) | Indirect | **Passed House 267-117 (6/29/2026)**; Senate 7/13/2026 | Child safety; conflict-only preemption; only AI-adjacent preemption vehicle to pass a chamber |
| (draft) | SAFE AI Act | Jacobs (D-CA) + Maloy (R-UT) + Beyer (D-VA) | GENERAL via **derived-model clause** | Discussion draft released **12/02/2026** (108 pp, no bill number, NOT introduced; targets 120th Congress). Primary text: https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf ; press: https://beyer.house.gov/news/documentsingle.aspx?DocumentID=9319 | Frontier = ≥10^26 FLOP training (Sec. 4(a)(1)) or capability criteria; **derived models (fine-tuned/distilled/quantized/pruned/merged) are themselves frontier models**, rebuttable (Sec. 4(a)(3)); covered developer ≥$100M training spend (4(b)(1)), derived-model developer ≥$10M (4(b)(4)); Sec. 202(g): pre-release evaluations must test capability *after reasonably foreseeable modification*; **Sec. 202(g)(2) bars any release restriction not capability-based**; Sec. 703 blocks irreversible weight release while a CAISI findings letter is open; Sec. 704 allows AG suits to block deployment |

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
- **Aug 7, 2026 — presidential anti-audit signal (secondary):** Trump told
  Punchbowl News Congress wants to regulate AI "out of business"; read as
  opposition to FRONTIER Act (H.R. 9925) mandatory audits, with NIST
  concurrently opening comment on voluntary federal AI-evaluation guidelines.
  Source (Tech Times): https://www.techtimes.com/articles/323562/20260807/trump-blocks-mandatory-ai-audits-government-evaluation-shares-exploited-sandbox-flaw.htm
  (Tech Times describes H.R. 9925 as a >$500M-revenue audit mandate; that
  differs from the congress.gov-verified sweep entry above — the verified
  description stands, the discrepancy is noted.)
- DHS order (July 2026, public October 2026): DeepSeek excluded from federal
  civilian agency systems.
- Garbarino–Moolenaar joint report (11/20/2026): investigation began April 2026
  (letters to Airbnb/Qwen, Anysphere-Cursor/Moonshot, DoorDash); 12
  recommendations incl. National American Open-Weight AI Initiative (rec 1),
  provenance standard + machine-readable AI bill of materials (rec 3), PRC-model
  federal exclusion (rec 4), "avoid overregulation" (rec 11).
  https://homeland.house.gov/wp-content/uploads/2026/11/2026.11.20-Joint-Report-PRC-AI-Models.pdf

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
  Sources: https://www.politico.com/newsletters/decoded-by-politico/2026/12/10/inside-nvidias-open-weight-lobbying-push-01203611
  (Bordelon, Sutton, Long, DesRochers, McHugh);
  https://politico.com/news/2026/12/10/nvidia-microsoft-tech-execs-against-new-ai-rules-01203888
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
- **Counter-signal — Microsoft's dual posture.** The same week Politico
  documented Microsoft leading an anti-new-rules coalition call, India Today
  reported Nadella publicly urging identity verification for AI users (X post),
  amid Microsoft asking Congress for bipartisan AI-safety legislation in 1H 2027.
  Read together: big-tech incumbents publicly support some regulation while
  lobbying against rules that specifically constrain open-weight distribution.
  Sources: indiatoday.in (12/10/2026); gadgets360 summary of Microsoft AI
  safety plan. Nuance noted, not over-interpreted.

## Follow-up gaps (next sweep)

1. H.R. 11301 official text (GPO delay; title posted 12/10/2026 but full text
   STILL absent as of 12/10 15:00 ET) — covered-model definition, threshold
   origin-neutrality, fines, US-open-model exemptions.
2. H.R. 9925 full text — express open-weight inclusion/exclusion.
3. ~~GAIN AI "dropped from NDAA"~~ — RESOLVED 12/10/2026: NPR confirms GAIN AI
   language was taken out of the FY2026 NDAA; watch the FY2027 NDAA chip trio.
4. S. 765 Senate companion; SST/Kratsios hearing 1/14/2026; KIDS Act sponsor
   line; Senate companions to H.R. 11301/H.R. 9917; OBBBA strip roll call
   (363, 99-1); CBO score dollars for H.R. 10152 (cbo.gov 62943).

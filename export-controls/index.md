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
- **Framing note (added 2026-12-20):** coverage headlining "23 AI
  technologies" refers to the AI subset of this same 40-technology
  catalogue — not a separate action. RTTNews (10/16/2026, fetched)
  confirms: the proposed revision covers 40 technologies across AI,
  biotechnology and solar power, of which 23 are AI; most AI technologies
  stay freely exportable; API/website/app/SaaS access is excluded; and
  public feedback ran through Nov 15. Secondary coverage gives the sector
  split as 23 AI + 5 biopharma + 12 solar (dataphoenix.info; not separately
  fetched).
  Sources: https://www.rttnews.com/3699880/china-proposes-export-controls-on-23-ai-technologies-amid-u-s-tech-rivalry.aspx ;
  https://dataphoenix.info/news/china-ai-export-control-catalog-consultation-2026
- Per CNAS, the draft rules "do not seem to affect China's existing open-weight
  models," but herald a shift toward a regulated, security-oriented approach
  to model releases.
- **Open-weight mechanics (added 2026-12-10):** model weights/core technology
  become restricted at ≥10^26 FLOPs training compute, ≥2 trillion parameters,
  or a global top-10 ranking (any one trigger). Weights already public via
  open-source release or academic paper are outside the controls;
  open-sourcing a *new* restricted model falls under "automatic licensing" —
  MOFCOM: "immediate clearance upon filing." API/app/web/SaaS access does not
  count as exporting a large model. The comment period on the catalogue
  additions closed 2026-11-15; an interim pre-export registration requirement
  is already in effect (Announcement No. 48 of 2026).
- **First registration clearances under the interim rules (added 2026-12-16,
  REPORTED — secondary):** Bloomberg (10/22/2026, via The Business Times and
  state media): **DeepSeek and MiniMax won approval to deploy their models
  overseas** — reported as completion of the required registration filings
  under China's temporary AI export regulations (the interim
  pre-export-registration regime under Announcement No. 48 of 2026, above).
  The Business Times frames it as part of a wave of homegrown AI technologies
  Beijing will allow abroad. MOFCOM primary announcement not located; the
  approval mechanism (automatic clearance upon filing vs. review) is not
  confirmed at primary source. Verdict: **REPORTED** — consistent with the
  "immediate clearance upon filing" mechanics CNAS/CSA document for
  open-sourcing, but the specific clearances rest on Bloomberg/state-media
  relay. Relevance: indicator 4 (China's release gate) — the gate is
  operationalizing as a registration/filtering regime that PRC labs are
  passing through, not as an outright closure; pairs with the 12/14
  DeepSeek-V4.1-Flash MIT release (weights public, no safety-eval info) as
  counter-signal data that the PRC field is splitting rather than closing.
  Sources: https://www.businesstimes.com.sg/international/deepseek-minimax-win-approval-deploy-models-overseas-state-media-says ;
  https://x.com/business/status/2113503203245338864 ;
  https://www.industryevents.com/news/china-clears-deepseek-minimax-for-overseas-ai-deployment-20261025
- Analyst impact (Alex Colville, ASPI, via SCMP): compliance requirements
  could delay or block Chinese labs' revenue-sharing deals with US
  hyperscalers — deploying a restricted open-weight model on a foreign cloud
  involves exporting the weights.
- Sources: https://www.cnas.org/publications/cnas-insights/cnas-insights-a-closing-door-on-open-weights-implications-for-ai-sovereignty ;
  https://labs.cloudsecurityalliance.org/research/csa-research-note-china-ai-export-controls-announcement-48-2 ;
  https://scmp.com/tech/big-tech/article/3371247/chinas-proposed-ai-tech-export-bans-may-create-short-term-costs-long-term-gains-analysts

### DHS DeepSeek exclusion order — citation filled in (2027-01-01, CONFIRMED primary)

- A Department of Homeland Security order excludes DeepSeek from federal
  civilian agency systems (referenced as the basis for the Garbarino–
  Moolenaar report's recommendations).
- **Full citation (fetched 2027-01-01):** *Notice of Order Regarding Exclusion
  and Removal of DeepSeek Products From Federal Civilian Executive Branch
  Information Technology Systems and Procurements*, published in the Federal
  Register **October 20, 2026** — **91 FR 66346**, Document No. 2026-21447,
  Docket No. DHS-2026-0628 (filed Oct 19, 2026; signed by James H. Percival II,
  DHS General Counsel). The order rests on **FASCSA** authority (Federal
  Acquisition Supply Chain Security Act of 2018, 41 U.S.C. 1321-1328; 41 CFR
  201-1), following a Federal Acquisition Security Council recommendation.
- **Scope:** (1) exclusion of products and services developed by Hangzhou
  DeepSeek Artificial Intelligence Co., Ltd, including affiliated entities
  (48 CFR 2.101), from federal civilian agency procurements; (2) removal of all
  DeepSeek and affiliate products — **and third-party products and services
  "developed using" DeepSeek implementations** — from civilian agency IT. The
  prohibition reaches federal contractors and subcontractors (FAR 52.204-28);
  agencies may petition CISA for exceptions; the order is reviewed within one
  year and annually thereafter.
- **Underlying signed order:** *Exclusion and Removal Order #2026-01*, dated
  **July 24, 2026**, posted on SAM.gov in mid-October 2026 (per CRS IF13336).
- **Concurrent tri-agency action (CRS IF13336, "Removing PRC Artificial
  Intelligence Models from Federal Agencies," October 27, 2026 — CONFIRMED):**
  DoD issued a similar exclusion and removal order on **September 8, 2026**
  (secondary "Department of War" designation under EO 14347; required by NDAA
  FY2026 sec. 1532), and the DNI issued one concurrently with DHS — the first
  time all three agencies acted in close succession, and the first exercise of
  FASCSA exclusion authority by DHS. Rationale stated in the order: PRC legal
  compulsion risk under the 2017 cybersecurity law, PII collection, input/output
  transmission to U.S. adversaries, and insecure application configuration.
- **Comment period expired December 21, 2026**; no DHS disposition located as
  of 2027-01-01 (follow-up item for a federal sweep).
- Context: earlier in the coverage cycle, Commerce, the Navy, DISA and NASA had
  each restricted DeepSeek; New York and Virginia prohibited use on government
  business (aggregator guides only — secondary; not re-filed as state facts).
- Source: https://homeland.house.gov/2026/11/20/chairmen-garbarino-moolenaar-release-joint-investigative-report-urging-removal-of-prc-open-weight-models-from-federal-systems-high-risk-critical-infrastructure
- Primary sources (this filing): https://www.federalregister.gov/documents/2026/10/20/2026-21447/notice-of-order-regarding-exclusion-and-removal-of-deepseek-products-from-federal-civilian-executive ; https://congress.gov/crs-product/IF13336 ; agency implementation example: https://energy.gov/management/pf-2027-01-notice-order-regarding-exclusion-and-removal-deepseek-products-and-services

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

### Checkpoint forensics: Blackwell fingerprints in six Chinese models (Unemployment Labs, 2026-11-12) — CONFIRMED report

- **Will DePue** (ex-OpenAI; Unemployment Labs) published a forensic analysis
  of publicly released model weights: six 2026 models from four Chinese labs —
  DeepSeek-V4-Flash, DeepSeek-V4-Pro, Kimi K3, Kimi K3.1-Pro, MiniMax-M3,
  Ling-3.1-flash — contain numerical patterns matching export-restricted
  Nvidia **Blackwell** GPUs (B200/B300 or GB200/GB300), while the same labs'
  earlier models (DeepSeek-V3, Kimi K2/K2.5, MiniMax-M2.7, Ling-3.0-flash)
  match the older Hopper generation.
- Method: model initialization uses the Philox RNG; the seed + chip layout
  (streaming-multiprocessor count) determines the initial weights. DePue
  searched ~6 trillion seed/layout combinations and reproduced the starting
  values; validated on 24 models whose training hardware was publicly
  disclosed ("in every case, our method agrees").
- **Stated limits (author):** the fingerprint cannot prove where the chips
  were located (possibly rented racks abroad — a loophole the Cloud Security
  Act aims to close) and is not proof of lawbreaking; no US licenses for
  Blackwell export to China have been reported. Rough estimate: thousands of
  chips per model.
- **Why this matters for open weights**: this is technical, weights-based
  evidence that export controls on chips did not stop Chinese frontier
  development — and it is only possible *because* the models are open:
  the analysis required public weights. Independent coverage: Scientific
  American; The Register (11/13/2026); IEEE Spectrum (12/11/2026).
- **Independent verification (added 2026-12-12, IEEE Spectrum 12/11/2026):**
  the Institute for Progress (Tim Fist, president) verified DePue's results
  and published a verification repository; at least one other independent
  researcher (Bojie Li) did likewise. Fist: "an interesting result, a robust
  result… useful to have multiple lines of evidence." Caveats DePue and Fist
  both note: the method cannot prove where chips were located; once public,
  labs could alter initialization to hide the signature; advanced chip
  tracking will need arms-control-style monitoring (trade data, satellite
  imagery). DePue: "The nuclear arms control world has a lot of parables
  here." No US government determination on the report as of 2026-12-12.
- Sources: https://unemploymentlabs.com/checkpoint-forensics ;
  https://www.scientificamerican.com/article/chinese-ai-models-reveal-clues-pointing-to-restricted-blackwell-chips ;
  https://www.theregister.com/ai-and-ml/2026/11/13/chinese-ai-labs-are-training-models-on-nvidias-blackwell-despite-export-controls-says-ex-openai-engineer/5309891 ;
  https://spectrum.ieee.org/ai-model-forensics-chip-origins ;
  https://github.com/Institute-for-Progress/checkpoint-forensics-verification-public ;
  https://github.com/bojieli/checkpoint-forensics ;
  explainer (12/14/2026): https://techround.co.uk/artificial-intelligence/will-depue-says-chinese-ai-models-carry-nvidia-blackwell-fingerprints-how-does-that-work/

### Checkpoint Forensics 2 — six labs, mainland cluster records, disguised B300s (Unemployment Labs, 2026-12-12; updated 2026-12-15) — CONFIRMED report (primary fetched)

- **Will DePue** (Unemployment Labs, ex-OpenAI) published a second forensic
  report: Tencent's **Hy4-flash** and Alibaba's **Qwen4-35B-A3B** carry
  GB200/GB300 fingerprints (152 SMs), bringing the number of identified
  Chinese labs to **six**. Their predecessors (Hy4-preview, Qwen3.8) read as
  Hopper. In Hy4-flash, 119 whole rows of the token-embedding table match bit
  for bit; in Qwen4 the 152-SM layout leads three later weight blocks that
  played no part in choosing it.
- **DeepSeek-V4.1-Flash excluded**: DePue reproduces 2,105,600 values from its
  embedding tables exactly by emulating NVIDIA's random-number arithmetic on a
  CPU — this identifies the arithmetic, not a chip generation, and is excluded
  from every Blackwell count.
- **Alibaba kernel performance logs tie GPU identifiers to regions**: of 90
  distinct GPU identifiers, **48 appear beside worker names containing `wlcb`**
  (Alibaba Cloud's abbreviation for Ulanqab, Inner Mongolia) and **8 beside
  `sh`** (Shanghai); **121 distinct Blackwell GPU identifiers** recovered from
  public records in all. The report's own caveat: "The names point to regions;
  they are not a site inspection." DePue's X post framed the logs as "direct
  evidence of Blackwell GPUs in mainland China" — a stronger framing than the
  report itself; logged here as author framing (REPORTED), with the report's
  caveat governing.
- **Disguised SKUs**: profiler files report both the China-market **L20** PCI
  device ID and a **B300** ID in the same file; all 38 cards in a separate set
  of selection logs are named "NVIDIA L20D," four of them padded with spaces to
  the exact length of "NVIDIA B300 SXM6 AC." Builds on Andrew Gritsevskiy's
  December 9 Promontory Labs investigation, which first unmasked the L20D label.
- **Fleet estimate (author-disclaimed)**: ~**126,000 datacenter Blackwell GPUs**
  accessible to Chinese operators worldwide, assigning **27,000–40,000** to the
  mainland; described in the report as "neither a nationwide census nor a
  strictly confirmed forensic floor." Epoch AI's chip-smuggling model and the
  Center for Technology & Statecraft suggest total Chinese Blackwell arrivals
  and offshore access are substantially larger — on the order of hundreds of
  thousands.
- **Fingerprint evasion observed**: on December 11, **15 of 86 tracked GitHub
  repositories returned HTTP 404** (twelve archives published); Baidu's HALOps
  added then reverted **17,295 lines of Blackwell kernels within 209 minutes**
  (PRs #55/#57); a cuDNN frontend PR (#3423) citing the November report proposes
  an initializer that leaves no SM-count trace.
- **Timeline**: Blackwell logs on an Alibaba Cloud Linux kernel appeared **36
  days after** Microsoft Azure announced its GB300 cluster for OpenAI; a
  128-GPU B300 test followed at day **147**. Records give no location.
- **No public response from Alibaba, Tencent or Nvidia as of the December 12
  report** (Dealroom). Nvidia's position via Jensen Huang's December 10 House
  Intelligence Committee remarks: retain ownership of systems supplied to
  regional clouds for "visibility into where every system is and who is using
  it"; diversion "jeopardizes our national security" (Verge).
- **Why this matters for open weights**: open weights are simultaneously the
  only evidence channel and the evasion target — a lab can strip the
  fingerprint at publication time (PR #3423; the HALOps revert), so the forensic
  signal decays exactly where openness makes models inspectable. The method also
  sets a precedent: compute-access inference from published weights is now
  public, independent, and verifiable by anyone with the weights — a check that
  no license approval can provide.
- Sources: https://unemploymentlabs.com/checkpoint-forensics-2 (primary,
  fetched 2026-12-28);
  https://dealroom.co/news/181351-blackwell-gpu-fingerprints-found-in-six-chinese-ai-labs-models/ ;
  https://promontorylabs.com/blog/chips-1/ ;
  https://www.theverge.com/tech/1054033/jensen-huang-nvidia-house-intelligence-hearing ;
  https://x.com/willdepue/status/2131865785115246998

### DeepSeek-V4.1-Flash-1214 — joint Nvidia + Ascend 950DT training disclosed (2026-12-14) — CONFIRMED (primary: HF model card; hardware claim = lab self-report via SCMP)

- DeepSeek released **DeepSeek-V4.1-Flash-1214** on 2026-12-14: **763B
  parameters, MIT license, 1M-token context** (max_tokens ≥256K), BF16/F32/
  F8_E4M3/I8 tensors on Hugging Face (primary:
  huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214). Upgraded release
  building on DeepSeek-V4.1-Flash and -Flash-1017. Self-reported benchmarks:
  Terminal-Bench 4.1 **61.1** (39.2 at the 1017 checkpoint), Terminal-Bench
  Science 0.1 46.5, SWE-sweep 13.1, OSWorld V2.1 83.3, THU-ResearchMath 65.7 —
  per SCMP it surpassed MiniMax M4 (released 12/03) on all five disclosed
  benchmarks; DeepSeek's own framing: "on par with open-source models several
  times its size, though it still trails leading proprietary models." Off-peak
  pricing unchanged at US$0.15/$0.60 per 1M input/output tokens.
- **Training hardware (SCMP, citing DeepSeek's Chinese-language announcement):**
  the model was "jointly trained on Nvidia graphics processing units (GPU) and
  **Ascend 950DT**" chips developed by Huawei. DeepSeek did **not** disclose the
  chip mix, which part of training each chip served, or **which generation of
  Nvidia chips** was used. US export controls prohibit exporting Nvidia's most
  advanced chips to China.
- Context: earlier in Dec 2026 DeepSeek open-sourced its internal inference
  engine optimised for Ascend 950DT chips (SCMP). Announcement landed hours
  before the G20 Miami summit Xi–Trump meeting.
- **Why it matters for this repo:** a PRC open-weight release disclosing mixed
  Nvidia + domestic-Ascend training is a data point for indicator 6 — China's
  training capacity now runs domestic accelerators *alongside* Nvidia
  hardware, not instead of it. The undisclosed Nvidia generation leaves open
  whether export-restricted Blackwell-class chips were in the stack (see the
  checkpoint-forensics entry above); the weights are public, so DePue's
  fingerprint method could in principle be applied to this model — no such
  test has been reported as of 2026-12-14.
- Verdict: CONFIRMED for the release, license, and benchmarks (primary model
  card); the joint Ascend 950DT + Nvidia training claim is a **lab
  self-report** carried by SCMP — no independent verification located.
- Sources: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 ;
  https://www.scmp.com/tech/big-tech/article/3378051/deepseek-reveals-new-ai-model-trained-both-huawei-and-nvidia-chips

### Gray-market chip network: Megaspeed ~$12B (WSJ-reported, Nov 2026) — REPORTED (secondary corroboration)

- **Reported (Wall Street Journal investigation, Nov 2026; not independently
  confirmable — WSJ paywalled):** Singapore-based **Megaspeed** — per Asia
  Times, the company of Alice Huang, whom WSJ reporting ties to Nvidia CEO
  Jensen Huang — arranged **nearly US$12 billion** in Nvidia chip orders for
  Chinese companies over ~15 months, buying complete
  servers through Nvidia partners for data centers in Malaysia/Indonesia and
  routing restricted advanced chips toward mainland China. The Information
  reported a related network moved **~240,000 advanced chips worth ~$7.5B**
  into China. Megaspeed says Huang left in Aug 2025 and that it conducts
  lawful business. US response: new rules Nov 16, 2026 to stop Chinese
  firms receiving advanced chips via Southeast Asia (see BIS remote-access
  IFR above). House Foreign Affairs licensing data (11/19) shows ~900,000
  Nvidia/AMD chips approved for Chinese companies Dec 2025–May 2026 (Reuters).
- **Link to open weights:** this is the supply-side counterpart to the
  Blackwell checkpoint-forensics entry above — DePue noted some smuggled
  chips may have been used to train the fingerprinted Chinese models, and
  that the forensics can only be run because the weights are public.
- **Verdict basis:** REPORTED, not CONFIRMED — single-primary (WSJ) with
  secondary corroboration (Asia Times 11/18; Chosun 11/15; AFP; Reuters
  11/25); no US government determination or charge located as of 2026-12-11.
- Sources: https://asiatimes.com/2026/11/daigou-the-gray-market-that-moves-nvidias-chips-to-china ;
  https://www.chosun.com/english/industry-en/2026/11/15/2CLEQHHYTVEXNNBFYI2KAIDEVA ;
  https://www.reuters.com/world/china/how-china-got-access-nvidias-ai-chips-despite-rules-stop-them-2026-11-25/

### Policy-impact analysis: Rhodium Group "Winter Is Coming" (2026-12-10)

- Rhodium Group (Ciel Qi, Endeavour Tian): Chinese AI models won global
  adoption by being **open, cheap, and good enough** — all three advantages
  now eroding. US rules restricting remote access to advanced compute and
  tighter anti-distillation safeguards threaten performance; price hikes at
  home and price cuts by US frontier labs erode cost advantage; financial and
  regulatory pressure (incl. state-fund/big-tech ownership) is making Chinese
  models less open. Consolidation is a plausible survival path.
- Independent corroboration of filed entries: the June 2026 Anthropic
  Mythos-class suspension ("access to proprietary models can be cut off at
  any time") and the July 2026 Hugging Face incident (guardrails blocked
  forensic-analysis requests; an open-weight model completed the
  investigation) are cited as open-weight resilience examples.
- Filed here as policy-impact analysis, not a government action.
- Source: https://rhg.com/research/winter-is-coming-the-diminishing-edge-of-chinese-ai-models/

### CSET: "Legal Limitations on the Use of Export Controls for AI Models" (2026-12-10) — CONFIRMED (primary)

- **Micah R. Musser, CSET (Georgetown), issue brief, December 2026.** Examines
  whether export controls can restrict distribution of AI model weights and
  outputs, and the legal limits on controlling model assets.
- Central conclusions: (1) Commerce receives "enormous deference" in
  administering export controls — courts are likely to defer to Commerce's
  interpretation of its own authority; (2) courts may intervene only in narrow
  circumstances (a control motivated solely to punish a particular AI company
  or restrict speechlike content); (3) recommends Congress enact a
  comprehensive **prerelease licensing regime** for advanced AI models;
  (4) future controls must carefully distinguish **weights from outputs** —
  current ambiguity significantly undermines effectiveness; (5) export
  controls are NOT an adequate tool for unreleased models — activity-based
  shutdown authority is "difficult to calibrate and likely to incentivize
  greater secrecy."
- Builds on the June 12 2026 Commerce directive to Anthropic (above): if a
  license can be required for foreign-national internal access, a license can
  also be refused — a possible route to blocking operation of internal models.
  Press framing ("Commerce could shut down internal AI models") overstates
  CSET's own conclusion of a legally constrained possibility, not settled
  authority (EconoTimes; TokenPost).
- Companion Lawfare analysis by the same author: "Export Controls Already Give
  the Government AI Shutdown Powers" — ECRA activity-based controls lack a
  foreign-nexus requirement and the regime is broadly insulated from APA
  review; using them against internal models would be unprecedented.
- Sources: https://cset.georgetown.edu/publication/legal-limitations-on-the-use-of-export-controls-for-ai-models ;
  PDF: https://cset.georgetown.edu/wp-content/uploads/CSET-Legal-Limitations-on-the-Use-of-Export-Controls-for-AI-Models.pdf ;
  Lawfare: https://www.lawfaremedia.org/article/export-controls-already-give-the-government-ai-shutdown-powers ;
  TokenPost: https://www.tokenpost.com/news/regulation/72736

### India MeitY: US chip export controls "spare" India (statement 2026-11-25; filed 2026-12-19) — REPORTED (secondary)

- **REPORTED (secondary — ANI wire via Times of India 11/26/2026 + CASRAI
  aggregation; monitor surfaced 12/19; no MeitY primary document located).**
  MeitY (Electronics and IT) Secretary **S. Krishnan**, New Delhi, November 25,
  2026: tightened US export curbs on advanced AI semiconductors will have no
  significant impact on India — verbatim per TOI/ANI: "I do not think there is
  any significant impact on India… The restrictions on the supply of chips to
  data centres do not apply to Indian data centres, and I think India is seen
  as a trusted partner."
- **Context (as reported):** the statement reassured Indian universities,
  labs, and commercial cloud providers over BIS actions (the AI Diffusion
  framework lineage and the November 19, 2026 remote-access IFR — see entries
  above). Krishnan also reported **India Semiconductor Mission 2.0** interest
  from 200+ companies preparing project applications, and sovereign-model
  efforts: **Sarvam AI** building 105B–1T-parameter foundation models under
  the IndiaAI Mission, plus a Stanford-alumni TTS model ("Chariot One").
  IndiaAI Mission compute: 10,000+ subsidized GPUs via public-private
  partnership (CASRAI/IndiaAI).
- **Verdict basis:** REPORTED, not CONFIRMED — a single official's remarks
  relayed by wire (ANI) and aggregators; no MeitY press release or transcript
  located. CASRAI's regulatory table (e.g., "TPP ≥ 4800" thresholds, VEU
  framing) is aggregator analysis not verified against Federal Register text;
  CASRAI also frames the controls around the January 2025 AI Diffusion
  framework, which the repo's own records show was rescinded by the
  2026-11-19 remote-access IFR.
- **Why it matters for this repo:** an allied-nation data point on the
  chip-control geography — India publicly positioned as a "trusted partner"
  outside the restriction perimeter while IndiaAI compute scales. Pairs with
  the repo's India open-weight entries (stakeholders/open-weights-side.md
  Poonen 12/12; analysis explainer "India is the swing case"). **Indicator 6
  (compute flow) considered, NOT triggered** — the row tracks China's
  training capacity; this is a status confirmation for a different
  destination, with no rule or flow change.
- Sources: https://timesofindia.indiatimes.com/india/no-significant-impact-on-india-meity-secretary-on-us-chip-export-curbs/articleshow/136165653.cms ;
  aggregator: https://casrai.org/news/india-meity-secretary-krishnan-us-ai-chip-export-controls-impact-2026

### Treasury sanctions threat over Chinese open-weight model "IP theft" (Bessent, 7/21/2026; filed 12/20/2026)

- **CONFIRMED (remarks; the theft/watermark claims behind them are allegations).**
  Treasury Secretary Scott Bessent said on Fox Business (7/21/2026) that the US
  would examine Chinese open-source models for signs of intellectual-property
  theft: "This administration supports open source models, but what we do not
  support is IP theft. If we see, especially, that overseas models are stealing
  from our great companies, we have the ability to sanction them because of
  this theft." He also claimed "we are finding watermarks of our U.S. large
  language models on many of the Chinese models, and that's unacceptable."
- Follow-up (7/22/2026, Bessent on X; timestamp verified from the post id):
  sanctions **and Entity List designations** are on the table for PRC firms
  whose covert industrial-scale distillation campaigns cross into IP theft.
- Context: Axios reported one day earlier (7/20) that the administration was
  weighing a wholesale restriction on Chinese open-source models, including
  Entity List additions and federal procurement rules; officials disputed the
  broadest version of that report (per TechCrunch).
- **Evidence caveat:** the watermark/distillation claims are the Treasury
  Secretary's assertions; no published technical evidence located, and
  secondary analysis argues watermark signals can be stripped by distillation
  while preserving capability (vibraniumlabs.ai 7/22 — secondary, not verified
  against a primary paper).
- **Why this matters for this repo:** the first explicit Treasury-level threat
  of sanctions/Entity List designation aimed at Chinese open-weight models
  specifically — AA26-251A (9/8) covered closed-model API distillation; this
  extends the enforcement ladder to DHS DeepSeek exclusion → CISA/NSA/FBI
  distillation advisory → Treasury sanctions threat. **Indicator 2 (Entity
  List additions) annotated, NOT triggered** — threat only; no rule,
  designation, or Federal Register document.
- Sources: https://techcrunch.com/2026/07/21/us-threatens-sanctions-against-chinese-ai-models-over-ip-theft/ ;
  https://www.cnbc.com/2026/07/21/bessent-china-ai-sanctions.html (fetched 12/20) ;
  https://www.bloomberg.com/news/articles/2026-07-21/bessent-says-us-will-scrutinize-chinese-ai-models-for-ip-theft (first report; paywalled) ;
  https://x.com/SecScottBessent/status/2080008411790368895 (7/22 follow-up)

### Senate passes sweeping chip export-control package aimed at China (2026-12-20)

- **CONFIRMED (primary: Bloomberg first report 12/20, Wasson/Birnbaum/
  Eastland; congress.gov bill pages; Reuters + Guardian same-day; House
  vote pending at filing time).** The US Senate passed, by unanimous
  consent on Sunday 2026-12-20 after overnight negotiations, a package of
  export-control legislation on advanced AI chips and chipmaking equipment
  aimed at China. The bill language had not yet been released as of
  reporting (Bloomberg).
- **Package contents** (versions of three bills, per a Senate aide via
  Bloomberg):
  - **AI Overwatch Act** — S.4456 (Warren/Shaheen, introduced 4/30/2026)
    and H.R.6875 (Mast R-FL, introduced 12/18/2025): license requirement
    for export/reexport/in-country transfer of covered integrated circuits
    (ECCN 3A090/4A090 + functionally equivalent + certain 5A002.z) to
    countries of concern (PRC incl. HK/Macau); terminates pre-existing
    licenses for covered ICs to entities in countries of concern. The
    Senate-passed version's chip-sale section applies **only to Chinese
    military companies** (Bloomberg/TNS); the change was requested by
    Lenovo, headquartered in China and North Carolina (Bloomberg/TNS).
  - **Chip Security Act** — directs Commerce to require location-tracking
    or inventory-monitoring mechanisms on advanced AI chips sent abroad,
    to prevent diversion to countries of concern (Bloomberg/TNS; Reuters).
  - **MATCH Act** — restricts sales of chipmaking equipment to China
    (ASML, Tokyo Electron) and requires US authorization to service
    restricted tools; per the Guardian, reaches ASML DUV immersion
    machines.
- **Political frame:** Bloomberg ties passage to "the controversy
  surrounding Nvidia Corp. Chief Executive Officer Jensen Huang" — the
  repo's existing Huang thread (Megaspeed indictment unsealed 12/08;
  Alice Huang connection per Asia Times; board letter on Huang's
  reinstatement; House Intel testimony 12/10). Sen. Jim Banks (R-IN):
  "the strongest package of export controls of all time, including my
  Overwatch bill" (X, via Bloomberg/TNS). Sen. Thom Tillis had blocked
  progress; he released his hold after the Lenovo-requested change
  (Bloomberg/TNS). Sen. Elizabeth Warren called passage an important step
  and said more measures are ready (RBC-Ukraine via Bloomberg). Sen. Chuck
  Schumer: House passage "throws up a giant stop sign telling Jensen Huang
  and Nvidia: stop putting your profits over American security" (X, via
  Guardian).
- **House action pending at filing time (2026-12-21 07:00 ET):** the House
  was expected to take up the package the same day (Monday 12/21) under
  "suspension of the rules" — a fast track requiring a **two-thirds vote**
  that bypasses typical legislative slowdowns; Rep. Mast said he would
  bring the three bills to the floor. If passed, the package goes to the
  President's desk (Yahoo/Bloomberg; Reuters; Guardian live blog). The
  vote outcome was not yet available at filing time — the next watch run
  should pick it up.
- **Discrepancy noted:** RBC-Ukraine lists a "Blade Act" (anti-distillation
  of closed US models) among the package's provisions; Bloomberg's account
  lists the Overwatch/Chip Security/MATCH versions only. Blade inclusion
  is **unconfirmed** — do not restate as fact. **(Resolved 12/29: enrolled S.6088
  text contains SEC. 6 "BLOCKING LARGE-SCALE ADVERSARIAL DISTILLATION EFFORTS" —
  Blade inclusion CONFIRMED against enrolled primary text; see section below.)** (The repo separately tracks
  S. 5252 BLADE Act, Hagerty, introduced 8/5/2026 — see
  federal-legislation/index.md.)
- **Background claim (unverified):** RBC-Ukraine mentions an early-December
  claim by hackers of ~650 GB of stolen internal Nvidia data; not
  independently checked, not part of the package.
- **Why this matters for this repo:** this is chip-side, not weights-side —
  but it tightens the compute upstream that PRC open-weight labs depend on
  and extends the enforcement ladder already on file (DHS DeepSeek
  exclusion → CISA AA26-251A → Treasury sanctions/Entity List threat
  7/21-22 → now statutory chip controls with a Congress-assertion of
  licensing authority). McCandlish's same-week Anthropic post (filed
  capability-withholding/) argues chip controls remain important but
  algorithm spread is harder to contain — the two documents are
  complementary evidence that the restriction current is moving upstream
  of weights. **Indicator 6 (HBM and compute flow to China) annotated, no
  move** — legislation pending, not a licence approval or enforcement
  action.
- Sources: https://www.bloomberg.com/news/articles/2026-12-20/chips-export-controls-pass-us-senate-head-to-house-for-votes ;
  https://www.reuters.com/legal/government/us-senate-passes-export-control-legislation-amid-nvidia-concerns-2026-12-20/ ;
  https://www.theguardian.com/us-news/live/2026/dec/21/house-vote-chips-nvidia-huang-schumer-warren-booker-trump-china-ai-security-latest-news-updates ;
  https://www.congress.gov/bill/119th-congress/senate-bill/4456/all-info ;
  https://www.congress.gov/bill/119th-congress/house-bill/6875/all-info ;
  syndicated: https://www.unionleader.com/news/nation-world/chips-export-controls-pass-senate-head-to-house-for-votes-d7693425 ;
  https://finance.yahoo.com/markets/article/senate-passes-chip-export-control-legislation-sends-package-to-house-162220496.html ;
  RBC-Ukraine (secondary): https://newsukraine.rbc.ua/news/us-senate-backs-sweeping-bill-to-restrict-1797835066.html

### House passes the chip export-control package — S.6088 Export Controls Modernization Act (2026-12-21) — CONFIRMED

- **CONFIRMED** (primary: congress.gov S.6088; House Republican Cloakroom
  floor wrap roll call; Mast press release; Politico live coverage). The
  House passed the package **331-0** on Monday 2026-12-21 under suspension
  of the rules (two-thirds required), resolving the pending item flagged in
  the run-44/46 filings. The bill now goes to President Trump's desk; the
  White House did not immediately say whether he will sign (Politico).
- **Vehicle:** S.6088 "Export Controls Modernization Act of 2026" (Sen. Tom
  Cotton R-AR), introduced and passed by the Senate by unanimous consent on
  2026-12-20 (congress.gov). Yahoo/Reuters describe S.6088 as wrapping the
  language of the three acts (AI OVERWATCH, MATCH, Chip Security). The
  run-44 filing referenced the underlying Overwatch versions S.4456/H.R.6875
  per a Senate aide via Bloomberg; the enacted vehicle that wrapped the
  three acts is S.6088.
- **House vote:** 331-0, "On motion to suspend the rules and pass the bill
  Agreed to by the Yeas and Nays: (2/3 required): 331 – 0" (Republican
  Cloakroom floor wrap). Chairman Mast (R-FL) press release: "The bill
  passed the House 331-0."
- **Package contents** (Politico): strengthens congressional oversight of
  AI chip exports; presses allies to match U.S. restrictions on chipmaking
  equipment (MATCH Act); combats chip smuggling; **deters theft of American
  AI models**; and incorporates a measure raising civil penalties for
  export-control violations (Politico links S.4883).
- **EU reaction:** Commission President von der Leyen: "There is still time
  for the EU and the US to engage before the MATCH Act enters into force…
  The EU will continue to oppose any implementation of the bill that would
  harm the EU and its Member States." (Politico) — first allied-government
  opposition to the MATCH Act's foreign-compliance requirement.
- **Political frame:** passage followed the NDAA deadlock; the
  Huang/Megaspeed smuggling scandal (Huang acknowledged an affair with
  Alice Huang, a Megaspeed executive suspected by U.S. intelligence of
  cooperating with China's MSS; Megaspeed accused of smuggling advanced
  Nvidia chips into China — Reuters 12/21 via Politico). Rep. Huizenga
  (R-MI, Chip Security Act author) and Rep. Meeks (D-NY) quoted on the
  hearings pushing the package through.
- **Why this matters for this repo:** still chip-side, not weights-side —
  but the "deter theft of American AI models" provision is weights-adjacent
  (anti-distillation / theft deterrence), and the civil-penalty increase
  strengthens the enforcement ladder already on file (DHS DeepSeek exclusion
  → CISA AA26-251A → Treasury sanctions/Entity List threat → statutory chip
  controls). **Indicator 6 annotated, no move** — passage is a legislative
  action pending signature, not a licence approval, enforcement action, or
  shipment estimate (the row's trigger).
- **Update 2026-12-23 (Trump signing posture) — CONFIRMED as reported:** asked
  whether he will sign S.6088, Trump: "We'll see… I'm looking at it now. I just
  got it" (12/22-23, Yahoo/Reuters). In a WSJ interview he said the bill would
  hurt the U.S. chip industry if it becomes law — it could "drive these stocks
  down very substantially, which isn't good for us because we're making chips."
  WSJ also reported a follow-up text from Trump: "The chip market is crashing!
  We are doing so well with China now, including tariffs and no attack on
  Taiwan. We should only be shielding the Blackwell, and future elite chips.
  Sell them everything else. Be strong, but respectful of China." (text message
  REPORTED via WSJ — not independently verifiable). Signature still unconfirmed
  as of this filing; resolves the run-47 pending item ("White House did not
  immediately say whether he will sign") into an active non-committal posture.
- Sources: https://www.congress.gov/bill/119th-congress/senate-bill/6088/all-actions ;
  https://repcloakroom.house.gov/ (floor wrap, S 6088 roll call) ;
  https://foreignaffairs.house.gov/news/press-releases/chairman-mast-applauds-house-passage-of-the-export-controls-modernization-act-of-2026 ;
  https://www.politico.com/live-updates/2026/12/21/congress/house-passes-chip-export-controls-01223279 ;
  https://finance.yahoo.com/markets/article/house-unanimously-passes-export-control-legislation-after-nvidia-hearings-bill-heads-to-trumps-desk-214905125.html ;
  Trump signing posture: https://www.yahoo.com/news/us/article/congress-passes-ai-chip-export-controls-amid-fallout-from-nvidia-scandal-110940824.html (Yahoo News, Jasmine Andersson, 12/23; WSJ interview cited therein: https://www.wsj.com/politics/policy/trump-expresses-reservations-about-bill-restricting-chip-exports-c634041a)

## Trump refuses to sign or veto S.6088; enrolled text confirms Section 6 anti-distillation provisions (updated 2026-12-29) — CONFIRMED as reported + CONFIRMED primary

Two confirmations from one monitor-surfaced SCMP analysis piece ("US chip bill targets China's open-weight AI models, but can Washington curb their rise?", Chong Ming Lee + Vincent Chow, published Dec 29):

**(a) Signature posture resolved — Trump will neither sign nor veto S.6088.** On Sunday 12/27/2026, Trump posted on Truth Social: "I am not going to sign the Export Controls Modernization Act of 2026 because it is not necessary, and does serious damage to our relationship with China"; he added that he would allow "this misguided Legislation to move forward" (post quoted verbatim by AP via Broadband Breakfast, Euronews, Tom's Hardware). Per AP/Euronews the bill becomes law without his signature on January 1, 2027 — per Euronews the third bill to take effect unsigned during this presidency (after the July housing and farm-disaster-aid bills). This reverses his 12/24 NBC phone interview ("I think it's a bill that can cause lots of problems" but signing indicated) and resolves run 53's open item (non-committal posture: "We'll see… I'm looking at it now. I just got it"). SCMP says "expected to take effect on Saturday"; minor effective-date discrepancy with AP/Euronews (Jan 1) unreconciled — filed as reported. **Open-weights significance:** chip-side plus closed-model protection; no weights-distribution restriction. Indicator row 6 watch note appended, no move (not a licence approval, enforcement action, or shipment estimate).

**(b) Enrolled text confirms SEC. 6 anti-distillation provisions — upgrades the unconfirmed "Blade Act in package" claim.** The RBC-Ukraine provision-listing claim was recorded as **unconfirmed** at run 44/46 (Bloomberg's account listed only Overwatch/MATCH/Chip Security). The enrolled bill text, obtained 2026-12-29 from congress.gov and govinfo, confirms SEC. 6 titled **"BLOCKING LARGE-SCALE ADVERSARIAL DISTILLATION EFFORTS"**:

- **Definitions (SEC. 6(b)):** "closed-source artificial intelligence model" (proprietary weights not willingly shared; ToS/contract-governed access; API or owner-controlled interface only); "person of concern" (foreign person located/headquartered in a country of concern or under its direction, conducting or attempting model extraction attacks against closed US-owned models); "fraudulent account network provider" (knowingly brokering accounts that let persons of concern reach location-restricted closed models; pure location-information services exempted on freedom-of-expression grounds).
- **"Model extraction attack"** = unauthorized industrial-scale extraction of a closed-source model's capabilities to replicate, develop, train, or improve another model — via circumvented technical access controls/identity verification/geographic restrictions, fraudulent credentials, or evaded suspensions. **Academic-research/cybersecurity-testing exclusion** where not conducted by or for persons of concern and posing no material national-security risk.
- **AI Model Extraction Attackers List (SEC. 6(7))**: the Secretary of Commerce shall publish a publicly available list on the Commerce website displaying (I) identified persons of concern determined to have conducted or directed model extraction attacks in the past year, and **(II) AI models derived from such attacks by persons of concern or that benefited from fraudulent account network providers** — confirming SCMP's "as well as models built using such practices" claim. Pre-listing due-process notice + evidence summary; owner confidential information protected absent express permission.
- **Entity List pathway (SEC. 6(c))**: not later than **210 days after enactment**, the Under Secretary for BIS shall determine, by majority vote of the End-User Review Committee, whether each identified person-of-concern/fraudulent-account-network-provider entity should be added to the Entity List — a statutory designation channel from distillation accusations (AA26-251A → Bessent 7/21-22 threats) to formal listing. **Forward-looking indicator-2 lead**; no determination at filing time.
- **Congressional notification:** Commerce/Banking/Foreign Relations/Judiciary + Senate Intelligence, and House Foreign Affairs/Judiciary/PSI/Energy & Commerce.
- Overlapping vehicles remain in the federal-legislation bill tracker: S.5252 BLADE Act (Hagerty, introduced 8/5/2026) and H.R. 8283 (Huizenga + Moolenaar); SEC. 6 covers the same ground inside the enacted package — the federal-legislation/index.md S.5252 row cross-references this section.
- **Same-day corroboration of the distillation-threat premise (filed model-security/, 19:00 ET run):** Google's Dec 29 disclosure that it saw "a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies" — and its response with anti-distillation sampling and account enforcement — is vendor-side evidence that the threat SEC. 6 names is live against closed US models. The Dec 24–25 test-environment breach (employee credential → copies of Gemini 4 Hydrogen/Carbon code, Form 8-K Item 1.05) is its first named corporate victim account on file; not an open-weight attribution and not a tripwire (see model-security/index.md).

**Open-weights reading:** closed-model protective — targets extraction by persons of concern; does not restrict open-weight distribution or downloads. Analyst views quoted in SCMP (labeled, not fact): Omdia chief analyst Su Lian Jye — enforcement concentrates on overseas businesses with US commercial ties, with an "enforcement gap" in Southeast Asia and the Middle East, and no law restricts enterprise adoption of open-source software; Intellisia Institute president Chen Dingding — impact on China's AI industry "moderate to serious," US model lead possibly extending six to nine months into early 2027. SCMP also cites OpenRouter annual-report statistics (Chinese developers = 7 of the top 10 providers by token volume; 83% of open-weight token consumption in the 12 months to November) — consistent with the filed OpenRouter State of AI 2026 figures, corroborative only, no new data point. AWS offering DeepSeek/Moonshot/Alibaba models (linked SCMP piece, already on file in platform-distribution via the Kimi K3 revenue-sharing row).

- Sources: https://www.congress.gov/bill/119th-congress/senate-bill/6088/text (Enrolled Bill, obtained 2026-12-29); https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm ; Trump statement: https://broadbandbreakfast.com/trump-says-he-wont-sign-chips-export-control-bill-but-it-can-become-law-without-him/ (AP, Kim + Weissert); https://www.euronews.com/2026/12/28/trump-says-he-wont-sign-chips-export-control-bill ; https://www.tomshardware.com/tech-industry/artificial-intelligence/donald-trump-says-he-wont-sign-or-veto-new-ai-chip-restrictions-on-china-but-its-set-to-become-law-anyway-bundled-ai-legislation-will-pass-in-2027-with-veto-proof-majority ; SCMP piece: https://www.scmp.com/tech/tech-war/article/3379673/us-chip-bill-targets-chinas-open-weight-ai-models-can-washington-curb-their-rise

### Redwood Research: "Could Chinese IP theft destroy the US AI lead?" (Lucassen & Shlegeris, Dec 30, 2026) — CONFIRMED (primary blog post fetched in full)

- **Thesis.** Even if model weights remain secure, China could erase most of the ~8-month US AI lead by stealing *algorithmic secrets* — code, data pipelines, and research insights — rather than weights. Authors flag the analysis as "quite speculative" and dependent on assumptions about internal IP.
- **Scenarios + splicing.** High severity (full network access to a US developer: codebase, Slack, small datasets) → China catches up in **~4 months** with almost no steady-state lag. Low severity (verbal leaks only) → adds ~3 months of catch-up and leaves a persistent ~1-month lag (authors much less confident; counter-evidence: Meta Superintelligence Labs did not rapidly catch up despite hiring). Splicing IP across multiple US labs is worth **1–3 months** of progress — "plausible but unlikely" to yield a frontier lead.
- **Compute math.** Frontier training runs use <10% of most labs' compute; Chinese developers combined hold ~40% as much compute as the largest US developer → pooled capacity could match a frontier run (both preconditions absent today: no CCP pooling directive, no compute consolidation). Current US lead ~8 months; if the US paused entirely, China would catch up in ~1 year.
- **Malaysia / compute flow.** Four large Johor datacenters (~1.4M H100e equivalent per Epoch estimates) are likely lost to Chinese access by early 2027 under tightened export controls; Huawei Ascend fallback is harder (910C lacks FP8). Cites the BIS remote-access IFR (91 FR 74970, effective Nov 19, 2026; comments due Jan 19, 2027) and **H.R. 2683 Remote Access Security Act** (House-passed Jan 2026 — now tracked in federal-legislation/index.md).
- **Security status.** No US developer claims robustness against nation-state attacks; RAND SL5 takes 6 months to 2 years. Cites July 2026 Hacktron/OpenAI monorepo access, Oct 2026 Cathedral/Anthropic Slack access, and Google's Dec 30 Gemini code-exfiltration announcement ("copies of code from versions of two widely available AI models" — ambiguous; already logged CONFIRMED in model-security/ on the Dec 30 run). Policy implication: IP security is harder than weight security (human + physical, not just software), costly, slows progress, and would require greater lab-government entanglement; "failure to secure IP means US AI developers don't have a robust lead."
- **Correction note.** A previous version claimed ~600k H200s sitting in HK that China could import; retracted after Commerce Secretary Lutnick testified only ~127k were ever sold and Nvidia's 10-Q confirms no China shipments.
- Sources: https://www.redwoodresearch.org/blog/could-chinese-ip-theft-destroy-the (fetched); Substack twin: blog.redwoodresearch.org/p/could-chinese-ip-theft-destroy-the. Monitor item (explainx.ai "Chinese IP Theft vs US AI Lead: Redwood's 4-Month Math") is secondary aggregation; facts above from the primary post.

## Tracker

| Item | Agency | Date | Status | Source |
|---|---|---|---|---|
| Law Reform Institute authority map | LRI / Lawfare | 2026-08 | Published analysis | lawfaremedia.org (above) |
| **Anthropic directive — VERIFIED**: Commerce license requirement for Claude Mythos 5/Fable 5 exports; models disabled worldwide | Commerce / Anthropic | 2026-06-12 | In force; legal basis contested (Harvard LR, CSIS) | anthropic.com/news/fable-mythos-access; bloomberg.com (Lutnick letter); lawfaremedia.org (above); securityboulevard.com deemed-export analysis 2026-08-07 (opinion) |
| China draft controls, 40 techs | MOFCOM/MOST | 2026-10-16 | Draft | cnas.org (above) |
| DeepSeek federal exclusion — FASCSA Order #2026-01 (signed July 24, 2026); FR notice published Oct 20, 2026 | DHS (+ DoD Sep 8, 2026; DNI concurrent) | signed July 2026; published Oct 20, 2026 | **In force — CONFIRMED** (91 FR 66346 / DHS-2026-0628; comments closed Dec 21, 2026, disposition not located) | federalregister.gov/documents/2026/10/20/2026-21447 (above); congress.gov/crs-product/IF13336 |
| **Model-weights controls RESCINDED** | BIS | effective 2026-11-19 | Final (IFR); comments due 2027-01-19 | federalregister.gov (above) |
| Checkpoint forensics: Blackwell fingerprints in 6 Chinese models (DeepSeek V4, Kimi K3/K3.1-Pro, MiniMax-M3, Ling-3.1-flash) | Unemployment Labs (independent; ex-OpenAI researcher) | 2026-11-12 | Published report; **independently verified** by Institute for Progress + Bojie Li (IEEE Spectrum 12/11); no US government determination as of 2026-12-12 | unemploymentlabs.com/checkpoint-forensics; spectrum.ieee.org/ai-model-forensics-chip-origins (above) |
| **Checkpoint Forensics 2**: Blackwell fingerprints in Tencent Hy4-flash + Alibaba Qwen4-35B-A3B → six labs; Ulanqab/Shanghai-tagged GPU identifiers from Alibaba kernel logs (48 of 90); disguised "L20D"→B300 SKUs; ~126k global / 27–40k mainland fleet estimate (author-disclaimed); fingerprint-evasion countermeasures observed | Unemployment Labs / Will DePue (independent nonprofit) | 2026-12-12 (updated 12/15) | Published report; no US government determination located; estimates self-labeled low-confidence | unemploymentlabs.com/checkpoint-forensics-2 (above); dealroom.co (above); promontorylabs.com/blog/chips-1/ |
| DeepSeek-V4.1-Flash-1214 released: 763B, MIT, 1M context; joint Nvidia GPU + Huawei Ascend 950DT training disclosed (chip mix and Nvidia generation undisclosed) | DeepSeek (release primary; hardware claim lab self-report via SCMP) | 2026-12-14 | CONFIRMED release/benchmarks (HF model card); hardware claim self-reported; indicator 6 data point | huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214; scmp.com (above) |
| China draft controls — open-weight mechanics (thresholds; automatic licensing for new open-sourcing; public weights excluded) | MOFCOM/MOST | 2026-10-16 (comments closed 2026-11-15) | Draft; interim registration in effect | CSA research note; SCMP (above) |
| Rhodium Group "Winter Is Coming" — Chinese models' open/cheap/good-enough edge eroding | Rhodium Group (analysis) | 2026-12-10 | Published analysis | rhg.com (above) |
| CSET "Legal Limitations on the Use of Export Controls for AI Models" — Commerce deference; prerelease licensing recommendation; weights-vs-outputs clarity; internal-model controls likely incentivize secrecy | CSET (Georgetown; Micah Musser) | 2026-12-10 | Published issue brief | cset.georgetown.edu (above) |
| Megaspeed ~$12B gray-market chip network (WSJ-reported; Alice Huang connection per Asia Times) | WSJ / reporters | 2026-11 | REPORTED — no government determination located | asiatimes.com; chosun.com; reuters.com (above) |
| CISA/FBI/NSA advisory AA26-251A — industrial-scale distillation by DeepSeek, Moonshot, Alibaba, MiniMax, StepFun, Z.AI | NSA/CISA/FBI (joint) | 2026-09-08 | Published advisory; filed under federal-legislation executive context | cisa.gov (above) |
| India MeitY Secretary S. Krishnan: US chip export curbs "do not apply to Indian data centres"; India "seen as a trusted partner"; ISM 2.0 (200+ companies); Sarvam AI 105B–1T sovereign models under IndiaAI Mission | MeitY (India) — foreign official statement | 2026-11-25 (statement) | **REPORTED** (secondary: ANI via TOI + CASRAI; no MeitY primary located); allied-nation compute-access data point; indicator 6 considered, not triggered (row tracks China) | timesofindia.indiatimes.com; casrai.org (above) |
| Treasury Secretary Bessent: US could sanction Chinese open-weight models over alleged IP theft/distillation; 7/22 X post extends threat to Entity List designations — watermark claims unverified allegations | Treasury (US) — official statement | 2026-07-21 (statement); 2026-07-22 (follow-up) | **CONFIRMED remarks / allegations unverified**; no designation or rule; indicator 2 annotated, not triggered | techcrunch.com; cnbc.com; bloomberg.com; x.com/SecScottBessent (above) |
| **Senate passes sweeping chip export-control package** (AI Overwatch S.4456/H.R.6875 + Chip Security + MATCH versions; unanimous consent; bill text unreleased at filing; Senate version limits the chip-sale section to Chinese military companies after a Lenovo-requested change; Tillis hold released) | US Congress (Senate) | 2026-12-20 (Senate pass); House two-thirds fast-track vote expected 2026-12-21 | **CONFIRMED** (Bloomberg first report; congress.gov); House outcome pending at filing; indicator 6 annotated, no move | bloomberg.com; reuters.com; theguardian.com; congress.gov (above) |
| **House passes the package — S.6088 Export Controls Modernization Act of 2026** (Cotton R-AR; wraps AI OVERWATCH + MATCH + Chip Security language; raises civil penalties for export-control violations; "deters theft of American AI models"; von der Leyen: EU "will continue to oppose any implementation… that would harm the EU") | US Congress (House) | 2026-12-21 (House pass 331-0, suspension of the rules; to President's desk, signature unconfirmed) | **CONFIRMED** (congress.gov S.6088; Cloakroom roll call; Mast release; Politico); resolves the run-44/46 pending item; indicator 6 annotated, no move | congress.gov; repcloakroom.house.gov; foreignaffairs.house.gov; politico.com (above) |
| **Trump refuses to sign or veto S.6088 — becomes law without his signature** ("I am not going to sign… it is not necessary, and does serious damage to our relationship with China"; Jan 1 effective date per AP/Euronews; third unsigned bill of this presidency) + enrolled text confirms **SEC. 6 anti-distillation provisions** (AI Model Extraction Attackers List incl. derived models; Entity List determination within 210 days) | US President / Congress | 2026-12-27 (Truth Social statement); 2026-12-29 (enrolled text obtained) | **CONFIRMED as reported + CONFIRMED primary** (congress.gov/govinfo enrolled bill; AP via Broadband Breakfast; Euronews; Tom's Hardware); resolves run 53's open posture item and the unconfirmed "Blade Act in package" claim; indicator 6 annotated, no move | congress.gov S.6088 enrolled text; broadbandbreakfast.com (AP); euronews.com; tomshardware.com; scmp.com (above) |
| **Redwood Research "Could Chinese IP theft destroy the US AI lead?"** — algorithmic-secrets analysis: full network access to a US lab → ~4-month China catch-up even if weights stay secure; low-severity verbal leaks → +3 months catch-up, persistent ~1-month lag; splicing worth 1–3 months | Redwood Research (Lucassen + Shlegeris) — policy/safety-research analysis | Published 2026-12-30 | **CONFIRMED (primary blog post fetched in full; authors self-label the analysis speculative)**; quantifies the IP-theft concern already referenced in the Bessent row above and indicator 2; no rule, designation, or enforcement action → indicator 2 watch note only, no move | redwoodresearch.org/blog/could-chinese-ip-theft-destroy-the (above) |

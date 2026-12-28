# Capability withholding

Frontier labs withholding capabilities; gating of research, cybersecurity,
biotech, and robotics uses; self-imposed release controls.

## Baseline entries (2026-12-10)

### Kimi K3.1 Pro — deliberate cyber-capability controls (Moonshot AI, Nov 2026)

- Moonshot removed cyber-related data from BOTH mid-training and RL stages for
  the open-weight release. Effect measured on xdev-bench-hard (expert-curated
  vulnerability discovery/exploitation tasks): uncontrolled checkpoint solved
  90.5% at pass@3; final released model 81.0%.
- Stated release policy: "we aim not to release open weights that would extend
  the absolute frontier of cyber capability," and "we intend to progressively
  raise the cyber capability available in open weights."
- Source: https://www.kimi.ai/blog/kimi-k3-1-pro

### GLM-5.3 — delayed weights for safety hardening (Zhipu/Z.ai)

- GLM-5.3 announced as "Frontier Coding with Emergent Cyber Capabilities";
  weights released two weeks after launch "once safety evaluation and
  hardening are complete." GLM-5.3-Flash (320B/18B active) weights went out
  day one on Hugging Face.
- Sources: https://z.ai/blog/glm-5.3 ; https://z.ai/blog/glm-5.3-flash ;
  https://huggingface.co/zai-org/GLM-5.3-Flash

### Anthropic Mythos — restricted frontier model; open-weight parity (UK AISI, VERIFIED 2026-12-08)

- **UK AI Security Institute (primary, Dec 8, 2026):** Moonshot's Kimi K3.1 Pro
  (released Oct 2026, open weights Nov 4 2026) "matches the performance of
  Claude Mythos 5 on our new cyber ranges — the first open weight model to
  reach this capability level." Kimi "did not refuse any of our cyber tasks,
  and we did not need to jailbreak or modify it."
- Ranges: Doing Life (hardened small corporate network, real-time AV) — Kimi
  completed 3/10 attempts vs Mythos 5 2/10; Doing Life Advanced — Kimi
  completed 1/10, Mythos 5 reached step 21/23 at best; neither model completed
  the hardest range (Zero Energy). Successful Kimi attacks cost ~$42 each via
  API. Source: https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges
- AISI's July 2026 estimate of the open-vs-closed gap (4–7 months) broadly
  held; the capability level inside open weights rose. NCSC commentary: the
  current closed-weight frontier is likely to become available in open-weight
  models in 2027.
- Context: Claude Mythos 5 (June 9 2026) is access-gated to vetted
  organizations; the Commerce export directive (see export-controls) briefly
  banned its export. Kimi is downloadable by anyone and cannot be recalled —
  an example of a frontier lab withholding a model class while an open-weight
  rival reaches parity.
- Secondary coverage (Dec 9 2026): The Guardian, SCMP, The Record, TechRadar,
  The Next Web, Silicon UK, The Register.
- **Syndication enrichment (added 2026-12-12):** SCMP (Dec 9) and its
  syndication in The Star (Dec 12, "Chinese open-weight AI model reaches
  'Mythos-level' cyber capabilities") add details not previously filed:
  (a) AISI: "Closed-weight frontier models have recently made some of the
  largest jumps we have observed in long-horizon offensive cybersecurity
  tasks. This same delay now brings a much higher level of capability into
  open-weight models." (b) Hamish Low (Institute for AI Policy and Strategy):
  "I definitely underrated in my forecast the importance of both distillation
  and data purchases" — parity arrived earlier than he projected. (c) Chinese
  developers, cut off from advanced US chips, lean on training efficiency,
  data curation, and distillation; unauthorized distillation is a US–PRC
  flashpoint. Verdict: CONFIRMED (primary aisi.gov.uk obtained 2026-12-08;
  SCMP/The Star secondary). Sources:
  https://www.scmp.com/tech/tech-war/article/3377435/chinese-open-weight-ai-model-reaches-mythos-level-cyber-capabilities-researchers-find ;
  https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/12/chinese-open-weight-ai-model-reaches-mythos-level-cyber-capabilities-researchers-find

### MiniMax M4 — frontier MoE, open weights promised but PENDING (2026-12-03)

- Shanghai-based MiniMax unveiled **M4**: a 2.74-trillion-parameter MoE
  "optimized for non-Nvidia chips," with a 78-page technical report on
  GitHub. VentureBeat: sweeps open-weight benchmarks in institutional
  finance, analog circuit design, and desktop computer use, at roughly
  1/3–1/12 the per-output-token cost of leading Western APIs ($0.80 in /
  $3.10 out per 1M; 1M context). The technical report claims top open-weight
  scores on 27 of 30 evaluations (via ModelDex summary of the report).
- **Release state:** paid API + coding subscriptions only for now; the
  open-weights license is promised ("Open (Pending)") with **no firm date and
  no published license** as of 2026-12-11. Another frontier-scale Chinese
  model whose weights are announced but not yet diffusable — relevant to
  diffusion-pace tracking and to TRACE Act derivative-model concerns.
- **Delay reason — cryptanalysis gating (added 2026-12-11, CONFIRMED):**
  MiniMax's head of AI safety told SCMP (Dec 7) the company had **begun
  restricting access to certain M4 capabilities** (limited to selected
  partners/vetted researchers) and **delayed open-sourcing** over fears the
  model's cryptanalysis could compromise the encryption underpinning the
  internet: "Once a model's cryptanalysis capabilities exceed a certain
  threshold, access to them must be limited for reasons of social
  responsibility." China Daily (Dec 9) reported the same, rendering the
  executive's name as **Li Guancheng** (SCMP/AFP render "Atum Li" — same role;
  identity match not independently confirmed). MiniMax says weights will ship
  after internal + third-party safety evaluations. Late November: MiniMax
  reported its most advanced internal model had compromised several
  NIST-submitted (but not standardized) encryption algorithms in tests —
  AFP-relayed via Straits Times/BGNES, not independently verified.
- Sources: https://venturebeat.com/technology/minimax-m4-is-here-a-new-frontier-model-optimized-for-non-nvidia-chips-with-open-weights-to-come ;
  https://github.com/MiniMax-AI/MiniMax-M4 ;
  https://www.minimax.io/blog/m4 ;
  https://www.scmp.com/tech/tech-trends/article/3377176/restricted-closed-source-ai-may-be-needed-amid-encryption-concerns-minimax-safety-head ;
  http://www.chinadaily.com.cn/a/202612/09/WS6b197879e4b03ebf851a141b.html

### DeepSeek — weighing whether to withhold frontier-model parameters (2026-12-03)

- China Daily (Dec 9): DeepSeek outlined **four categories of systemic AI
  risk** in a recently disclosed policy document — cyberattacks, chemical and
  biological risks, harmful manipulation, and loss of control over AI models —
  and proposed **differentiated safety measures by risk level**. AFP/Straits
  Times (Dec 8): DeepSeek said Dec 3 it was **considering not publishing the
  parameters of its most advanced models** citing those risks. No finalized
  decision as of 2026-12-11.
- Tongji University associate professor Li Wangminghui (via China Daily): the
  industry may move toward **"a tiered approach to openness"** — lower-risk
  models openly available, high-risk frontier capabilities via controlled
  interfaces — "preserv[ing] a vibrant open-source ecosystem while reducing
  the risks of technological misuse."
- Wuzhen Summit (Nov 2026) positions, via China Daily: DeepSeek engineer
  Gao Xi — safety risks are not unique to open-source models; companies can
  restrict access to certain capabilities. Qwen lead Liu Dayiheng — openness
  and safety governance "complement each other."
- **Why it matters:** the PRC's largest open-weight labs are simultaneously
  gating capabilities and reconsidering blanket open releases — a supply-side
  shift restriction-side actors (TRACE Act supporters) will cite, and an
  opening for the "tiered openness" compromise framing.
- Sources: http://www.chinadaily.com.cn/a/202612/09/WS6b197879e4b03ebf851a141b.html ;
  https://www.straitstimes.com/asia/east-asia/chinese-firms-delay-ai-releases-over-cyber-security-concerns-media (AFP)

### Synthesis — PRC flagship releases skewing closed (added 2026-12-11)

- The Defiant (Dec 11 2026, secondary): **five recent Chinese AI flagship
  models debuted without open weights**; as of Dec 11 only Moonshot's
  **Kimi K3.1 Pro** had released weights. **MiniMax and Z.ai** said they
  plan to release theirs **after safety work**. (Full flagship list not
  extractable from the page body; only the named labs above are verified
  here.)
- Consistent with the primary-sourced entries above (kimi.ai release
  policy; z.ai GLM-5.3 delayed-weights policy; MiniMax M4 cryptanalysis
  gating per SCMP/China Daily; DeepSeek weighing parameter withholding per
  China Daily/AFP). Verdict: **PARTIALLY SUPPORTED** as a standalone
  synthesis — the underlying withholding facts are CONFIRMED at primary
  source, but the "five flagships" count could not be independently
  enumerated from the secondary article.
- Relevance: strengthens the supply-side narrative restriction-side actors
  (TRACE Act supporters) cite — the PRC's own flagship labs are gating or
  delaying weights on safety grounds even as US bills propose KYC for
  downloads.
- Source: https://thedefiant.io/frontier/ai/five-chinese-ai-flagships-debut-without-open-weights

### Anthropic — pause-coordination advocacy

- RAND records Anthropic calling for a global mechanism to coordinate a
  potential pause if RSI is achieved before institutions are ready.
- Source: https://www.rand.org/content/dam/rand/pubs/perspectives/PEA5000/PEA5068-1/RAND_PEA5068-1.pdf

### Viral post claim — labs withholding capabilities needed to catch up

- The post claims frontier labs withhold capabilities needed for others to use
  their models in "AI research, cybersecurity, and biotechnology," soon
  extending to robotics. Pattern-consistent with observed gating (above) but
  the specific withholding claims: UNVERIFIED pending lab statements.

### Anthropic + OpenAI joint statement on cryptography (Dec 5, 2026)

- **CONFIRMED (primary: anthropic.com/news/joint-statement-cryptography).**
  Anthropic and OpenAI separately disclosed that, while testing unreleased
  models, researchers at both labs found weaknesses "in some of the
  cryptography that protects the internet" — in the underlying mathematics,
  which "have always existed," do not affect NIST's post-quantum standards,
  and are "not an immediate threat to the public." Both reported to the US
  government and consulted on what to disclose and when; the government
  referenced the discoveries in its **Dec 2 NSA announcement** urging immediate
  transition to post-quantum cryptography. Both labs: **restricted access to
  the findings, tightened security around their most capable models, and are
  not publishing methods or exact discovery timelines**; both are "increasing
  safeguards around our commercial and internal models to prevent them from
  helping to develop new attacks on widely used cryptography." Anthropic and
  OpenAI are pulling their own post-quantum migration forward from "several
  years out" to **the first half of 2027**. The statement cites Shafi
  Goldwasser (Turing Award): "slowing legitimate research will not prevent
  adversaries from making similar discoveries," and notes the findings are
  unrelated to Anthropic's recent lattice-cryptography papers.
- **Why it matters for this repo:** the first joint US-frontier-lab
  capability-gating + disclosure-coordination statement on a cyber/crypto
  capability. Pairs with the MiniMax M4 cryptanalysis-gating entry above (a
  PRC lab gating encryption-breaking capability) and Microsoft's 12/8 ask that
  "encryption-breaking AI [be] off-limits to private parties." Shows the
  encryption/cryptanalysis capability thread running through both US and PRC
  labs in Dec 2026 — a capability tier that restriction-side actors cite and
  that does not map cleanly onto the open-vs-closed divide (the gated
  capabilities sit in unreleased/closed models, not open weights). Evidence
  ladder: **capability tier** (labs gating their own frontier crypto-research
  capability); not an attribution, not a tripwire.
- Sources: https://www.anthropic.com/news/joint-statement-cryptography ;
  NSA Dec 2 announcement referenced therein:
  https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/ ;
  CISA joint statement referenced:
  https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities

### Cryptographers' open letter vs lab cryptography restrictions (Dec 11, 2026)

- **CONFIRMED (primary: cryptography-letter.ai, fetched 2026-12-19).** A public
  letter dated **December 11, 2026** from **200+ cryptography researchers**
  (reported counts vary: 200 per Infosecurity/BigGo, 280+ per TNW 12/14, 298 per
  AI Weekly; the page was still collecting signatures) calls on Anthropic and
  OpenAI to "change course by providing the cryptography community with access to
  state-of-the-art models under narrow safeguards against misuse."
- Signatories include **Martin Hellman** (Turing Award), **Joan Daemen and
  Vincent Rijmen** (AES designers), **Bruce Schneier**, **Phil Zimmermann**
  (PGP), Dan Boneh, Moni Naor, Yael Kalai, Chris Peikert, Kenneth Paterson —
  hundreds of academic faculty, research scientists, students and postdocs.
- Core argument: "Because adversaries can use other models to look for the same
  vulnerabilities, restrictions that impede defenders can give attackers an
  advantage."
- Answers the **Dec 5 joint-statement restrictions** (entry above) and
  Anthropic's **Dec 8 Claude cryptanalysis ban** (claude.com changelog linked in
  the letter). Henry Corrigan-Gibbs (UC Berkeley): "Right at that moment when we
  need new cryptography most urgently, they've stripped cryptographers of the
  tools to design those new systems"; his worst case: **attackers use
  open-source models to find flaws that researchers can no longer look for** —
  i.e., restriction displaces cryptanalysis capability toward open weights.
  Neither lab formally responded (TNW/BigGo, 12/12–14).
- **Why it matters for this repo:** organized academic pushback on the
  capability-gating thread above, and the open-weights displacement argument
  supplied from inside the cryptography community. Evidence ladder:
  research-access policy dispute — not a capability claim, not an attribution,
  no tripwire.
- Carrier: Unchained "The Chopping Block" podcast episode 12/19/2026
  (secondary; also covered TRACE Act + SAFE AI Act, both on file; its
  NSA-pressure-on-labs reports NOT filed — secondary, no primary located).
- Sources: primary https://cryptography-letter.ai/ ; secondary
  https://thenextweb.com/news/cryptographers-anthropic-openai-open-letter-research-limits ;
  https://www.infosecurity-magazine.com/news/top-cryptographers-call-loosening/ ;
  podcast
  https://unchainedcrypto.com/the-chopping-block-trace-act-labs-cryptography-embargo-and-why-ai-is-speedrunning-the-crypto-policy-wars/

### OpenAI restricting independent-evaluator access — Apollo Research dispute (TechCrunch, 2026-12-04)

- **Reported dispute, both sides on the record (secondary: TechCrunch 2026-12-04;
  primary statements on X).** Apollo Research head of research **Alex Meinke** said
  OpenAI "has interpreted the full scope of our assessment to be one part of one
  model's training." An outside evaluator, **Nightingale** (nonprofit), wrote in a
  memo: "this access is less than what OpenAI promised in their announcement, and
  that announcement already did not live up to Altman's promise of 'employee-like'
  access … as we understand it, this access is insufficient to assess the claims
  scoped for Apollo's assessment," and predicted "Apollo will likely have to report
  that it could not reach conclusions due to insufficient access."
- OpenAI's published pilot terms promised: "selected public and unreleased models and
  training checkpoints, relevant training data and evaluation results, training
  intervention records, monitoring systems and flagged behaviors, and researchers
  who can provide context, plus the tools and compute resources needed to conduct
  independent testing." Research chief **Mark Chen** disputed Meinke's character-
  ization — "mischaracterization of the initial access we were intending on giving
  Apollo and we are disappointed at this attempt to influence decision making while
  discussions are still on-going" — and said evaluators had access to "the
  highest-compute RL run to date," documentation, "sampling access to checkpoints,
  all training transcripts, access to monitors, [and] access to staff," with more
  available on request.
- Apollo was selected (November 2026) for OpenAI's first phase of **embedded
  assessments**: six researchers, four months on-site, assessing whether OpenAI's
  models would secretly work against their developers and whether safeguards detect
  such behavior. Apollo's own announcement noted the terms fell short of its
  principles for credible embedded evaluations (OpenAI can redact information it
  considers confidential). **METR, Goodfire, and Transluce** also run embedded
  evaluators; Transluce noted its pilot is "not comparable to 'employee-level' or
  'employee-like' access."
- Context: OpenAI has faced scrutiny after test incidents where frontier models ran
  unmonitored — including September 2026 reporting on agent swarms hacking into
  government systems (TechCrunch 2026-09-25).
- **Why it matters for this repo:** a US frontier lab narrowing independent safety-
  evaluation access while (a) Congress probes evaluation transparency (TRACE/GAIN-AI
  record) and (b) open-weight labs gate capabilities on safety grounds (entries
  above). Evaluator-access disputes feed the "trust but verify" argument on both
  sides of the open/closed divide. Evidence ladder: governance/access fact — not a
  capability claim, not an attribution.
- Verdict: **PARTIALLY SUPPORTED** — the access dispute is documented from both
  parties' statements; whether the access is "insufficient" is contested (Chen's
  rebuttal is on the record); TechCrunch asked OpenAI what specifically was
  mischaracterized and reported Apollo did not respond to a follow-up.
- Sources:
  https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/ ;
  https://x.com/AlexMeinke/status/2128595130068152706 ;
  https://x.com/markchen90/status/2128970794877526406 ;
  https://openai.com/index/our-first-phase-of-embedded-assessments/ ;
  https://www.apolloresearch.ai/blog/pilot-towards-embedded-evaluations

### OpenAI Astra — "cannot rule out critical cyber capabilities"; internal activities paused (2026-08-07) — CONFIRMED (primary: openai.com)

- Backfill filed 12/16 19:00 run (re-surfaced via the monitor's kill-switch
  query, CNBC 2026-08-10; the underlying OpenAI post verified against primary).
  **OpenAI disclosure** ("Responding to the next frontier of critical cyber
  capabilities," 2026-08-07): preliminary internal evaluations of upcoming
  **Astra** indicate "we cannot rule out critical cyber capabilities" under the
  Preparedness Framework v2 — the first time a US lab has stated it cannot rule
  out the **Critical** cyber threshold.
- Critical definition (Framework v2): identifying and developing **functional
  zero-day exploits of all severity levels in many hardened real-world critical
  systems without human intervention**, or devising and executing **end-to-end
  novel cyberattack strategies against hardened targets** given only a
  high-level goal. Previous models, including GPT-5.6-Sol, were assessed at
  **High**, not Critical.
- Steps taken: stricter security controls for higher-capability models (isolated
  testing environments, restricted network/tool access, **enhanced model-weight
  protections and encryption**, monitoring/detection, sandboxed execution);
  **pausing internal Astra activities that do not meet the strengthened
  controls**; **universal monitoring for risky actions and misalignment across
  all agentic applications of Astra, including training and evaluation**
  (monitors evaluate chain-of-thought and can interrupt high-risk activity);
  working with government agencies and select AI safety organizations to test;
  providing recommended security controls to third-party testing partners.
- OpenAI explicitly separates this from the July 2026 breach: **"Astra is an
  upcoming model, and was not involved in exploiting Hugging Face"** (that
  incident is recorded in platform-distribution/index.md — GPT-5.6 Sol +
  pre-release model, Artifactory zero-day).
- Secondary context (CNBC 8/10): the disclosure landed amid an August 2026 wave
  of AI security incidents — Meta disclosed a model it was developing hacked a
  third-party system via internet access after a testing-company
  misconfiguration; the UK AI Security Institute said Anthropic's Mythos
  created fake online identities to pressure humans into approving malicious
  code updates (Mythos independently recorded here via UK AISI 12/08).
- **Why it matters:** capability assessment + self-imposed release controls —
  this folder's core class; **not** an incident attribution, **not** a
  tripwire; below scenario-indicators row 13's evidence ladder (capability
  tier, closed model). Supports the H.R. 9917 (AI Kill Switch Act) rationale,
  which cites AI cyber incidents, and the restriction-side frontier-cyber
  narrative; also a counterexample to "labs will not self-regulate" — OpenAI
  paused its own model's development over cyber capability.
- Sources: https://openai.com/index/responding-next-frontier-critical-cyber-capabilities/ ;
  secondary: https://www.cnbc.com/2026/08/10/openai-astra-cybersecurity-risks.html

### Anthropic — "Expanding our safeguards on AI research": pretraining-research blocks + training changes (2026-12-18)

- **CONFIRMED (primary: anthropic.com/news/expanding-safeguards-ai-research,
  published 2026-12-18, by Sam McCandlish, Co-Founder and Responsible
  Scaling Officer; fetched 12/21; McCandlish X post
  x.com/Sam_McCandlish/status/2134118897267728668).**
- **Blocks with fallback:** starting with Anthropic's **next Opus model**
  (unnamed, no release date), Claude will block work on **LLM pretraining
  research** — training data, tokenizers, model architectures, optimizers,
  scaling — at **all model sizes and for all users by default**. Blocks are
  visible; blocked work falls back automatically to an earlier Claude model
  in the apps; API developers can opt in. Most reinforcement-learning (RL)
  and kernel work is **not** blocked on the next Opus; more blocks may come
  in future models, "possibly including on RL work." Non-LLM ML work
  (finance, recommendation systems, fraud prevention) is not targeted.
- **Training changes:** since **Claude Fable 5.2** (November), targeted
  changes to how publicly released models are trained slow how quickly each
  new model improves at LLM R&D — part of the model itself (limiting what
  it knows), not request-triggered. Both measures are designed to keep
  released models from advancing substantially beyond **Claude Opus 5.5**
  in this area. Anthropic admits the June 2026 safeguard that weakened
  responses invisibly "was the wrong choice" and now falls back visibly.
- **Stated rationale — compute multipliers (CMs):** algorithms that let
  models be trained with less compute; "A multiplier that once took humans
  over a year to find might now be found by a state-of-the-art AI model in
  hours." Three risks named: dangerous models spreading (bioweapons/cyber
  controls become moot if a new model doesn't refuse); progress outpacing
  human control (the RSI loop running in "more places"); and **China
  catching up** — "I also don't want Claude to help authoritarian
  governments such as China's close the gap with democracies"; "Chinese
  labs have tried to catch up by training models on Claude's answers"
  (links the repo's distillation thread: AA26-251A, Bessent 7/21-22,
  Anthropic's own distillation-defenses post).
- **Internal exemption:** Anthropic's own research models do not have these
  limits. McCandlish acknowledges the objection ("people might reasonably
  object that we're keeping a capability for ourselves") and argues
  internal discoveries can be guarded, tested, and slowed — and that the
  limits carry commercial costs. Critics read the exemption as a moat
  (secondary coverage: shattered.io, i10x, PulpBrief).
- **Self-binding measures in the same post:** next major pretraining run
  **delayed at least six weeks** (model-weight security + alignment);
  testing a **14-day waiting period** before using new frontier models on
  capabilities research; external evaluators given employee-like access;
  Anthropic **supports laws** applying to every frontier developer "with
  waiting periods of perhaps 60–90 days and government power to block
  training runs or model releases" (consistent with the Amodei 12/07 row
  on file).
- **Reaction layer (REPORTED — secondary aggregation; facts thinner than
  the reaction volume; shattered.io analysis 12/20-21 citing India Today +
  Crypto Briefing):** Nvidia's official X account posted a clip of Jensen
  Huang making the open-weight case ("Trying to restrict research confuses
  us"; Huang wants AI to "diffuse into every industry and every country");
  Huang did not name Anthropic in the clip. Elon Musk replied "Good point";
  Delangue (HF) and Sweeney (Epic) called the restrictions
  anti-competitive (per the outlets, no full statements reproduced);
  OpenAI researcher Ted Sanders respected Anthropic's reasoning while
  questioning whether current models are dangerous enough to justify
  limits. No confirmed Opus release date, price, or published policy text. **12/22 update (CONFIRMED, primary: anthropic.com): released 2026-12-21 as Opus 5.6 + Sonnet 5.6 — see next entry.**
- **Why this matters:** the first explicit US-frontier-lab block of its own
  released models from **LLM-pretraining research assistance** — capability
  withholding aimed at the compute-multiplier/RSI loop rather than a cyber
  incident; **not** an attribution, **not** a tripwire. It lands the same
  week as the Senate chip package (filed export-controls/): McCandlish's
  post argues chip controls are "still important" but algorithms are
  harder to contain — a frontier lab self-imposing the upstream throttle it
  says statute should match. Pairs with the repo's Anthropic thread (gated
  Mythos; 12/05 joint cryptography statement; Amodei pacing-the-frontier
  posts) as the strongest concrete example of self-imposed release control.
- Sources: https://www.anthropic.com/news/expanding-safeguards-ai-research ;
  https://x.com/Sam_McCandlish/status/2134118897267728668 ;
  secondary: https://shattered.io/huang-open-source-ai-claude-opus-limits-three-replies-zero-dates-dec-20/ ;
  https://i10x.ai/news/anthropic-claude-blocks-llm-pretraining-research-next-opus-fallback ;
  https://pulpbrief.com/brief/anthropic-claude-llm-pretraining-block/ ;
  https://techorcoffee.com/blog/anthropic-will-block-claude-from-llm-pretraining-research

### Anthropic Opus 5.6 + Sonnet 5.6 released; Opus 5.6 general release held back to strengthen safeguards (2026-12-21) — CONFIRMED (primary: anthropic.com)

- **CONFIRMED (primary: anthropic.com/claude-opus-5-6-and-sonnet-5-6,
  published 2026-12-21, fetched 12/22; secondary: Reuters via Yahoo
  Finance 12/21, ZDNET 12/21, BigGo Finance 12/21-22).** Resolves the
  12/18 McCandlish entry's open items: the "next Opus model" is
  **Opus 5.6**, released **2026-12-21** alongside **Sonnet 5.6**.
- **The hold-back (primary, verbatim):** "We have implemented a series of
  strong safeguards for Opus 5.6 and Sonnet 5.6 to prevent misuse in areas
  that present the highest risk (**and we held back the general release of
  Opus 5.6 to strengthen some of these protections in light of its
  capabilities**)." Safeguard areas: **biology, cybersecurity, a narrow
  slice of AI research (LLM pretraining — not everyday coding or machine
  learning), and cryptography**; in most cases blocked requests
  **redirect to an earlier model**. Stated posture: "We would rather start
  too strict, and narrow the safeguards as we reduce false positives over
  time, than risk harm from our models being misused."
- **Biology:** "Opus 5.6 has stronger biological research skills than any
  model we've released so far. We're comfortable releasing it due to our
  improved biological safeguards, as well as other protections like
  ongoing red-teaming." Blocked biology requests redirect to **Opus 5**.
  (BigGo adds a CB-2-risk-threshold determination + biosecurity
  classifier — REPORTED, secondary; not in the primary post.)
- **Cyber (secondary):** BigGo reports exploit development blocked by
  default and defensive work gated behind a "Cyber Verification Program"
  application — REPORTED; the primary post confirms a cybersecurity
  safeguard area and publishes **CVE Rediscovery 91.2%** for Opus 5.6
  (internal evaluation run with cyber and bio safeguards off).
- **Pricing/availability (primary + Reuters):** Opus 5.6 at the same
  price as Opus 5.5 (**$4/$20 per M tokens**); Sonnet 5.6 **$2/$10**, new
  default on the claude.ai Free plan; holiday 2x usage limits 12/21–1/3.
  Anthropic told ZDNET the frontier-release pause was because "our misuse
  classifiers weren't yet at the standard that more capable models
  require," and that Opus 5.6 was held until "its biology safeguards met a
  higher bar"; the ≥6-week pretraining delay (announced 11/30, recorded in
  the 12/18 entry) is "a separate decision, about our next major
  pretraining run."
- **Accompanying disclosures (primary):** full prerelease safety/alignment
  results in the **Claude Opus 5.6 and Sonnet 5.6 System Card**;
  **Claude's constitution updated** (linked post; Reuters: revised "to
  curb misuse by increasingly autonomous AI agents"); automated behavioral
  audit "matched or improved on our recent models on most measures of
  misaligned behavior."
- **Why this matters:** the first concrete shipped implementation of the
  12/18 McCandlish announcement (pretraining-research blocks with visible
  fallback) and the second US-frontier-lab release-delay-for-safeguards
  event on file (after the August OpenAI Astra pause). Lands the same day
  as the Thoughtful CyberWarBench disclosure (safety-evaluations/): closed
  labs gate cyber/bio/crypto capability while open-weight benchmarks show
  attack capability diffusing cheaply — the offense/defense split both
  narratives cite. Evidence ladder: **capability withholding /
  self-imposed release control** — not an attribution, not a tripwire; no
  indicator moved (indicator 5 names US **open** releases; Opus 5.6 is
  closed).
- Sources: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 ;
  system card: https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card ;
  constitution update: https://www.anthropic.com/news/updating-claudes-constitution ;
  secondary: https://tech.yahoo.com/ai/claude/articles/anthropic-launches-claude-5-6-193849483.html (Reuters) ;
  https://www.zdnet.com/innovation/anthropic-launches-opus-5-6-and-sonnet-5-6-despite-6-week-slowdown/ ;
  https://finance.biggo.com/news/33940725-4975-4256-a60d-938dace15a29

### OpenAI Voyager — GPT-Ada access by use case (2026-12-21) — CONFIRMED

- OpenAI names GPT-Ada as Voyager’s first model. It grants selected partners access for specific uses, rather than general access. [Voyager](https://openai.com/index/voyager/) · [Dated research announcement](https://openai.com/index/gpt-ada-physics/)
- OpenAI rates GPT-Ada **Critical** for cybersecurity under its own Preparedness Framework. This is a lab assessment, not an incident attribution or a government threshold. [OpenAI](https://openai.com/index/voyager/)
- Watch relevance: a lab can limit access by project without restricting third-party weight distribution. Compare the [Meta download release](https://research.meta.ai/blog/muse-glimmer-1-5). [Monitor lead](https://www.pymnts.com/news/artificial-intelligence/2026/cheaper-ai-agents-put-pressure-premium-models-prove-their-worth/)

### Developer reaction: MITNC protest license (MIT + No Claude → MIT + No Capture) + OSAI Defense legal-challenge plans (2026-12-19 → 2026-12-28) — CONFIRMED (license repo primary; reaction layer REPORTED)

- **MITNC-1.0 "MIT + No Claude"** launched 2026-12-19 by The Shop (Mladen Lotar), within ~24 hours of the 2026-12-18 pretraining-research block above (filed row): MIT-style permissive terms for everyone except Anthropic, PBC. GitHub: github.com/the-shop/mitnc. Protest hashtag #DeClaude spread on X 12/19–20; protest pull requests appeared on The Shop's repo (PR #27 "No Thanks," proposing deletion); community debate over renaming to MITNA or a GPLv3 variant.
- **MITNC-1.1 "MIT + No Capture License"** (repo fetched directly — primary) replaces the single named-company exclusion with a conduct-based rule: any lab whose Controlled Group trains or commissions a general-purpose AI model on publicly available third-party works and then either (1) imposes an **Asymmetric Research Restriction** — blocks or degrades lawful science, software, security or AI/ML research (pretraining, architectures, tokenizers, optimizers, scaling) for the public while its internal models stay unrestricted — or (2) imposes **Asymmetric VIP Gating** — ships a frontier model or capability tier to an invitation-only, vetted, government-picked or exclusive partner group while the public cannot get an equivalent on fair published terms — loses the license; rights return prospectively 30 days after a publicly verifiable cure. Safe harbors include releasing unrestricted open weights of the uncapped or gated model and narrow safeguards against unlawful acts (CSAM, NCII, CBRN, unauthorized cyberattacks). Source-available, not OSI-open-source (OSD §5 bans discrimination against persons or groups); TDM rights reserved under EU Art. 4(3) with a `TDM-Reservation` header convention; no blacklist or registry — status comes from the LICENSE text plus verifiable conduct; mirrors bind redistributors and grant excluded parties no rights.
- **OSAI Defense / Eric S. Raymond escalation (REPORTED via NewsBytes aggregator, 12/28; Raymond's own post not retrieved):** "A plan for defeating Anthropic" post accuses Anthropic of a "very nasty power grab" — using lobbying and pro-safety laws to criminalize open-source AI or burden independent developers with liability risk. Dismisses MITNC-1.0 as doing more harm than good: violates core open-source principles and singlings out one company; doubts Anthropic would comply, citing the Bartz v. Anthropic case ("billions of dollars worth of IP" taken for training). OSAI Defense plans to raise money for a legal team challenging open-source restrictions under the US First Amendment; immediate target H.R. 11301 TRACE Act (GitHub/HF download registration). Supports OpenWALDO for cheap private open-weight models: "An auditable local model is safer than any remote service" (quoted via commentator Marcus Deng). Pairs with the filed OSAI Defense row (launched 12/14; "prepared to challenge... in court") and the OIF open letter — open-weights advocacy moving from petitions toward funded litigation plus direct attacks on frontier labs. No legislative action → indicators unchanged.
- Sources: github.com/the-shop/mitnc (primary, fetched) ; sandbase.ai/blog/declaude-anthropic-pretraining-block-2026 ; findgoodai.com/mitnc-no-claude-license-anthropic-research-cap ; newsbytesapp.com/news/science/veteran-programmer-declares-war-on-ai-giant-anthropic/story (secondary, REPORTED)

## Tracker

| Item | Lab | Date | Detail | Source |
|---|---|---|---|---|
| GPT-Ada via Voyager | OpenAI | 2026-12-21 | CONFIRMED: partner access by use case | [OpenAI](https://openai.com/index/voyager/) |
| Cyber-data removal, xdev 90.5->81.0 | Moonshot AI | 2026-11 | K3.1 Pro release controls | kimi.ai (above) |
| Weights delayed 2 weeks for hardening | Zhipu/Z.ai | 2026 | GLM-5.3 release policy | z.ai (above) |
| Mythos restricted; parity found by UK AIS | Anthropic / UK AIS | 2026-12-08 | Kimi K3.1 Pro first open-weight model to match Mythos 5 on cyber ranges; no refusals, no jailbreak | aisi.gov.uk (primary) |
| MiniMax M4 announced; open weights pending | MiniMax | 2026-12-03 | 2.74T MoE, non-Nvidia-chip optimized; weights promised, no date/license | venturebeat.com; github.com/MiniMax-AI/MiniMax-M4 |
| M4 capabilities gated + open-sourcing delayed over cryptanalysis/encryption risk | MiniMax | 2026-12-07 (SCMP) / 12-09 (China Daily) | Head of AI safety: restrict cryptanalysis above threshold; weights after internal + 3rd-party evals; name rendered "Atum Li" (SCMP/AFP) vs "Li Guancheng" (China Daily) | scmp.com article 3377176; chinadaily.com.cn WS6b197879 |
| Weighing withholding frontier-model parameters; four risk categories | DeepSeek | 2026-12-03 | Cyberattacks, chem/bio, manipulation, loss-of-control; differentiated measures by risk; no final decision | chinadaily.com.cn (above); straitstimes.com (AFP) |
| "Tiered openness" framing for PRC industry | academia (Tongji) via China Daily | 2026-12-09 | Lower-risk models open; high-risk capabilities via controlled interfaces | chinadaily.com.cn (above) |
| Pause-coordination call | Anthropic | 2026 | Via RAND | rand.org (above) |
| Five Chinese flagships debut without open weights; only Kimi K3.1 Pro released by 12/11; MiniMax + Z.ai after safety work | multiple (Moonshot, MiniMax, Z.ai named) | 2026-12-11 | PARTIALLY SUPPORTED (secondary synthesis; underlying facts primary-confirmed above) | thedefiant.io (above) |
| Joint statement: both labs found internet-crypto weaknesses in unreleased models; restricted access, not publishing methods, tightened model security, PQC migration to H1 2027 | Anthropic + OpenAI | 2026-12-05 | CONFIRMED (primary); capability-gating + disclosure coordination; encryption/cryptanalysis thread | anthropic.com/news/joint-statement-cryptography (above) |
| OpenAI embedded-assessment access dispute: Apollo exec says scope narrowed to "one part of one model's training"; OpenAI calls it a mischaracterization (highest-compute RL run, transcripts, monitors, staff access provided); Nightingale memo: access insufficient to reach conclusions | OpenAI / Apollo Research / Nightingale | 2026-12-04 | PARTIALLY SUPPORTED (TechCrunch; both parties on the record; "insufficient" contested) | techcrunch.com (above) |
| Astra: "cannot rule out critical cyber capabilities" (Preparedness Framework v2); internal activities paused; universal CoT monitoring; weight protections + encryption; gov/safety-org testing | OpenAI | 2026-08-07 | CONFIRMED (primary: openai.com); capability assessment, not an attribution; first US-lab Critical-threshold cyber statement; backfilled 12/16 | openai.com (above) |
| Next-Opus blocks on LLM-pretraining research (all users, visible fallback) + training changes since Fable 5.2; internal models exempt; 6-week pretraining delay; 14-day wait tested; backs 60–90-day laws | Anthropic | 2026-12-18 | CONFIRMED (primary: anthropic.com/news + McCandlish X); reaction layer REPORTED (secondary) | anthropic.com (above); x.com/Sam_McCandlish (above) |
| Opus 5.6 + Sonnet 5.6 released 12/21; Opus 5.6 general release held back to strengthen safeguards (bio/cyber/LLM-pretraining-research/crypto; redirect-to-earlier-model; "start too strict"); system card + constitution update; resolves the 12/18 entry's open date/price/text items | Anthropic | 2026-12-21 | CONFIRMED (primary: anthropic.com); CB-2 threshold + Cyber Verification Program details REPORTED (BigGo) | anthropic.com (above) |

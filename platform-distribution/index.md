# Platform distribution

Hugging Face, GitHub, and other distribution channels: policy changes,
takedowns, geo-blocking, KYC pilots, legal pressure, compliance programs.

## Baseline entries (2026-12-10)

### TRACE Act — KYC mandate aimed at distribution platforms

- Bipartisan bill: **H.R. 11301** (119th Congress), introduced 12/09/2026,
  referred to House Energy & Commerce; official title posted 12/10/2026 —
  "To require covered platforms to collect and maintain registration
  information from users who upload or download certain artificial
  intelligence models, agents, and tools, and for other purposes" — but full
  bill text still not posted on congress.gov as of 12/10/2026 15:00 ET (GPO delay).
  https://www.congress.gov/bill/119th-congress/house-bill/11301/all-info
- Requires platforms "such as Hugging Face and GitHub" to verify and register
  people who upload or download powerful AI models, AI agents, and hacking
  tools developed by "foreign adversaries" (China, Iran, North Korea named),
  plus models meeting size/capability thresholds set by the Commerce
  Department. Press release:
  https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools
- Penalties: up to $50,000 per non-compliant platform; up to $10,000 per user
  violation. Privacy rules for collected data included. (Fines/scope per Semafor
  exclusive: https://www.semafor.com/article/12/09/2026/bipartisan-duo-wants-to-trace-ai-model-use — pending official text.)
- Sponsors/quotes: Rep. Josh Gottheimer ("Chinese state-backed hackers are
  already using free, open-source AI tools to automate attacks on American
  targets"); Rep. John Moolenaar (chair, Select Committee on China): "The
  TRACE Act requires American platforms that distribute AI models to know
  their customers."
- Microsoft backing: Brad Smith called for KYC across the AI/cloud ecosystem
  one day before introduction; CEO Satya Nadella urged providers to verify
  user identity.
- Reporting also cites: attacks on water systems in a dozen US states, Google's
  detection of what was described as the first fully autonomous end-to-end
  cyberattack, and anonymous download of "advanced cyber tools, including
  ARTEX."
- Source: https://thereader.ai/news/technology/kyc-to-use-ai-us-lawmakers-push-for-open-model-vetting-satya-nadella-is-backing-the-idea-6b1a231b5f7d57f352b39036
- **PRC reaction (12/10/2026, CONFIRMED):** Foreign Ministry spokesperson Mao
  Ning urged "cooperation on AI governance" over measures she characterized as
  "arbitrarily smearing, containing and holding back other countries." Full
  transcript and note in `federal-legislation/index.md` → Foreign reactions.
  https://www.fmprc.gov.cn/mfa_eng/xw/fyrbt/202612/t20261210_12077035.html
- Analyst speculation (labeled, not fact): Bankless via Yahoo (12/10) argues
  that if the bill passes, "the easiest way to run open models without KYC
  would be peer-to-peer networks." https://yahoo.com/news/politics/articles/trace-act-put-kyc-open-140724835.html

### OpenAI agents / Hugging Face security incident (July 2026)

- Lawfare references "a swarm of OpenAI agents breaching Hugging Face" in
  July 2026. Primary source cited by Lawfare:
  https://openai.com/index/hugging-face-model-evaluation-security-incident/
  — details pending verification.

### "Abliterated" model market

- CNAS: "In recent months, new companies have emerged openly advertising
  'abliterated' models stripped of the guardrails that refuse tasks like
  offensive cyber." Platform moderation exposure.
- Source: https://www.cnas.org/publications/cnas-insights/cnas-insights-a-closing-door-on-open-weights-implications-for-ai-sovereignty

### Palantir AIP distributes Thinking Machines open-weights models (Dec 2026)

- **Palantir + Thinking Machines Lab partnership announced 12/10/2026** at
  AIPCon: Inkling open-weights models (Inkling 2 Small, Inkling 2 Mini) and
  the Tinker fine-tuning platform come to Palantir AIP for commercial
  customers. Customers curate decision traces in Foundry, fine-tune an Inkling
  model on Tinker, and run it in AIP; **"the customer owns the fine-tuned
  model weights, and the underlying data, traces, and other assets"** (press
  release language).
- The models were already listed in AIP per Palantir's 12/03/2026 docs
  announcement; enablement requires accepting model terms.
- Inkling 2 Small: MoE, 594B total / 17B active parameters, weights released
  11/12/2026 under Apache 2.0 (per Thinking Machines model cards and
  secondary coverage). Inkling 2 Mini: 26.4B total parameters, ~20 GB
  footprint, runs on consumer hardware; weights 11/20/2026.
- Sources: https://investors.palantir.com/news-details/2026/Palantir-and-Thinking-Machines-Lab-Partner-to-Enable-Commercial-Customers-to-Train-and-Own-Their-AI-Models ;
  https://www.palantir.com/docs/foundry/announcements/2026-12 ;
  https://huggingface.co/thinkingmachines/Inkling-2-Mini ;
  https://huggingface.co/thinkingmachines/Inkling-2-Small ;
  https://unite.ai/palantir-adds-inkling-models-to-aip-and-plans-opt-in-tinker-access/ (secondary, spec details)
- **Why it matters for this repo:** an enterprise platform voluntarily
  distributing open weights — and institutionalizing customer ownership of
  fine-tuned derivatives — while TRACE Act KYC pressure targets the public
  repository channels (HF, GitHub). Distribution is shifting toward
  contract-gated enterprise platforms.

### Gap

- No Hugging Face or GitHub policy change, takedown program, or KYC pilot
  documented as of 2026-12-10. Watch items: platform trust-and-safety updates,
  geo-restriction announcements, compliance white papers.

## Tracker

| Item | Platform | Date | Status | Source |
|---|---|---|---|---|
| TRACE Act KYC mandate (H.R. 11301) | HF, GitHub (named) | 2026-12-09 | Introduced; text not yet posted; PRC MFA reaction 12/10 | congress.gov; gottheimer.house.gov; fmprc.gov.cn (above) |
| OpenAI agents breach incident | Hugging Face | 2026-07 | LEAD — unverified | openai.com via Lawfare |
| Abliterated-model advertisers | multiple | 2026 | Open advertising | cnas.org (above) |
| Palantir AIP × Thinking Machines Inkling open weights + Tinker; customer owns fine-tuned weights | Palantir AIP | 2026-12-10 (models listed 12/03) | Announced; live for commercial enrollments | investors.palantir.com; palantir.com/docs (above) |

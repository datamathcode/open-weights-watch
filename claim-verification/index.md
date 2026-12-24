# claim verification

Fact-checks of viral claims and rumors about the open-weights battle. Each claim gets a verdict: CONFIRMED / PARTIALLY SUPPORTED / UNVERIFIED RUMOR / CONTRADICTED, with sources. Rumors are tracked as leads, never repeated as fact.

## Tracker

| Claim | Verdict | Evidence | Date |
|---|---|---|---|
| _baseline in progress — see viral-post-2026-12-10.md_ | | | |
| Blanket "government vs all open weights" reading (viral-post framing) — new evidence 12/11 | EVIDENCE NOTE (no verdict change) | H.R. 11301 introduced text is origin-targeted (foreign-entity-of-concern gate; US-origin models outside coverage absent derivation or covered-use declaration); Microsoft's 12/8 plan expressly exempts "the vital open-weight ecosystem" from government evaluation; Amodei backs a federal floor-not-ceiling. Does not resolve the joint-plot claim. See federal-legislation/index.md (text analysis) + platform-distribution/index.md | 2026-12-11 |
| "DoD banned DeepSeek models for all primes and subs" (viral, circulated 12/14 via Interconnects #26 / X post) | UNVERIFIED RUMOR as a new DoD-wide order; underlying FY2026 NDAA §1532 contractor prohibition CONFIRMED (PL 119-60, enacted 2025-12-18; in force 2026-01-17 per legal summaries; text binds contractors, subcontractors not named) | congress.gov S.1071 / PL 119-60 (primary); Interconnects #26 + explainx analysis (claim trace); no DoD notice, DFARS clause, or memorandum located. See dod-deepseek-contractor-ban-claim-2026-12-14.md | 2026-12-14 |
| Did all three model families in [SBS](https://news.sbs.co.kr/english/article.do?news_id=N1008908333), [Chosunbiz](https://biz.chosun.com/en/en-it/2026/12/24/BTK65MOFSBDXRLFNORZDLMWXPI/) and [BigGo](https://finance.biggo.com/news/e9856c63-2f18-4244-95da-419ec0d37c17) power Cairn? | PARTIALLY SUPPORTED — [Unit 42](https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/) confirms GLM 5.2 and DeepSeek V4 Flash/Pro, not Kimi. | [Unit 42](https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/) counted 13, eight and four operations respectively. The report describes API use, not proof of downloaded weights. | 2026-12-24 |

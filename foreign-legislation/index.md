# Foreign legislation

Legislation outside the United States with direct or derivative effects on
open-weight AI models — currently PRC national law. US coverage lives in
`federal-legislation/` and `state-legislation/`; this folder was created
2027-01-02 because a comprehensive PRC statute fits no existing folder
(it is neither US legislation nor, strictly, an export-control instrument —
though Article 70 overlaps with `export-controls/`).

## PRC Draft Artificial Intelligence Law (中华人民共和国人工智能法（草案）) — published 2026-12-31

**Status:** DRAFT, open for public comment through **2027-01-29**.
Verdict: **CONFIRMED** — primary sources fetched this run: the official draft
PDF (Chinese text, hosted by NPC Observer) plus NPC Observer's 2026-12-31
announcement. The State Council explanation was delivered to lawmakers by
Minister of Justice He Rong; NPC Observer's English translation is AI-assisted
and secondary — article text below comes from the official PDF.

- **What it is.** China's first comprehensive national AI statute: **81 articles
  in six chapters** (general provisions; development; governance; international
  cooperation; legal liability; supplementary). Published by the NPC Standing
  Committee on Dec 31, 2026. Comments via the NPC draft-law platform (npc.gov.cn)
  or post to the NPCSC Legislative Affairs Commission; deadline Jan 29, 2027.
  The effective date is left blank (Article 81). Full text:
  https://npcobserver.com/wp-content/uploads/2026/12/Artificial-Intelligence-Law-Draft.pdf ;
  HTML (Chinese): zh.wikisource.org/wiki/中华人民共和国人工智能法（草案）;
  AI-assisted full translation of all 81 articles: chinafactcheck.substack.com.

- **Extraterritorial reach (Article 3).** Applies to AI development, provision
  and use inside China; also applies to organizations and individuals **abroad
  providing AI to users inside China**; conduct abroad that harms Chinese
  national security, the social public interest, or the lawful rights of
  domestic parties is covered as well. Foreign API resellers and agent platforms
  serving China are within scope as drafted (secondary analysis).

- **Open-source provisions — the open-weights-relevant core.**
  - Article 18: promotes coordinated development of **open and closed source**
    AI ("开闭源协同") alongside industry-academia and regional coordination.
  - **Article 74 (liability shield):** a developer that provides models or
    components **free to unspecified parties under an open license, having
    publicly explained their functions and safety risks**, may be exempt from
    tort liability for harm caused by others' use of those models/components —
    except where the developer acted intentionally or with gross negligence.
    The exemption does not lift Article 52 safety obligations, and whether it
    extends to foreign claimants is unresolved (The Decoder). **First PRC
    statutory protection of open-model developers on file** — a legislative
    counter-signal against DeepSeek's Dec 3 openness retreat and the US
    restriction pressure.

- **Safety regime.** Article 52 requires strict measures against four extreme
  risks: loss of control including autonomous escape and manipulation of humans;
  proliferation of controlled items in bio/chem/rad/nuclear domains; **conducting
  or assisting highly autonomous cyberattacks**; other severe risks to national
  security, the public interest or human welfare. Article 53: provider self-
  assessment before external provision or major updates. Critical AI (Articles
  55–57): CAC + NDRC jointly designate general-purpose and sector-specific
  critical AI by importance, autonomy and harm; obligations include safety
  testing, impact-assessment reporting, human oversight/monitoring mechanisms,
  and 30-day advance public notice before service termination.

- **Emergency powers (Article 63).** For major AI security incidents under State
  Council-approved emergency plans: interrupt system operations, suspend specific
  functions, or restrict user access. Penalties (Articles 75–76): fines up to
  **10 million yuan (~US$1.5M)** in especially serious cases, plus orders to
  delete data, suspend business, close websites or apps, **shut down or destroy
  AI systems**, or revoke licenses.

- **Retaliation authority (Article 71).** If any country, region or international
  organization adopts discriminatory prohibitive, restrictive or similar measures
  against Chinese AI that violate international law and basic norms of
  international relations and harm China's sovereignty, security or development
  interests — or the lawful rights of its citizens and organizations — authorities
  may block, impose countermeasures, or restrict in return. **No country is
  named** (The Decoder). Article 70 separately provides for export controls and
  technology import/export management on AI technology, products and services
  relevant to national security and international obligations — China building
  its own control regime alongside.

- **Copyright/data.** Article 25: training/testing data must be lawfully obtained;
  use of copyrighted works defers to copyright law — no explicit text-and-data-
  mining exception. Article 26: rights in AI-generated output belong to the user
  absent other determination by law or contract.

- **Agents.** Article 27: an agent's expression of intent is generally treated as
  the user's own absent sufficient contrary evidence. Article 47: high-autonomy
  agents need clear authorization-scope prompts and risk disclosure, with
  prohibited illegal operations; providers of physically autonomous agents carry
  additional duties in public spaces (order/public-safety management), home
  environments (personal safety/dignity) and production environments (safety
  production, monitoring, risk disposal, liability tracing). Article 48:
  vulnerability/incident discovery, remediation and reporting. Article 51 bans
  illegal intrusion into or interference with AI systems and technical support
  for such acts.

- **Timing context.** Published one day before the S. 6088 chip-export package was
  slated to take effect absent presidential signature (S. 6088 already filed in
  `federal-legislation/`; Jan 1 effect date per secondary reporting — getaibook).
  Article 71's retaliation authority reads as a legislative response to exactly
  that pressure; the draft names no country and singles out no existing US
  restriction (The Decoder, on the official text).

### Indicator relevance

Row 4 (China release gate): watch note appended — the statute codifies future
safety/critical-AI duties and emergency powers but adds **no filing conditions
and no release gates**; legislative posture, not a gate → no move. Row 13:
checked — The Decoder cites attackers using "two Deepseek models" against
financial institutions over five days (~$30 of AI spend), referencing an
Microsoft holiday-season investigation the outlet itself already covered;
class-level secondary reporting, no specific model named as the tool of a newly
attributed campaign → below the evidence ladder, **no tripwire**. Scenario
reading unchanged: A ~45-50%, B >50% (~55%), C <10%.

### Sources

- Official draft PDF (Chinese): https://npcobserver.com/wp-content/uploads/2026/12/Artificial-Intelligence-Law-Draft.pdf (fetched in full 2027-01-02)
- NPC Observer announcement + State Council explanation translation: https://npcobserver.com/2026/12/31/china-ai-law-draft-npc/
- HTML draft (Chinese): zh.wikisource.org/wiki/中华人民共和国人工智能法（草案）
- The Decoder (article-level analysis; open-source exemption framing; no country named in Article 71): https://the-decoder.com/chinas-proposed-ai-law-would-protect-open-source-developers-from-liability/
- Secondary context: cryptobriefing.com, getaibook.com, wayintoai.com (same-day summaries); China Fact Check AI-assisted translation.

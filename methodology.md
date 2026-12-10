# Methodology

This repository follows open-source intelligence (OSINT) tradecraft applied to
legislative and regulatory tracking. The reference methodology is Bellingcat's
public guidance on open-source research (bellingcat.com/resources; the Bellingcat
Toolkit), adapted here to policy monitoring:

1. **Define the question.** What action affects open-weight AI models — a bill,
   a rule, a platform policy, a corporate decision?
2. **Collect from primary sources.** Official bill text and status (congress.gov),
   legislature bill pages, Federal Register, agency press releases, company
   announcements. Aggregators (LegiScan, OpenStates, Google News) are leads,
   not evidence.
3. **Verify independently.** A claim is `CONFIRMED` only with a primary source.
   Secondary reporting corroborates but does not confirm.
4. **Label uncertainty.** `UNVERIFIED RUMOR` items are kept as leads with the
   rumor's origin noted, and are never restated as fact in alerts or analyses.
5. **Track actors, not just events.** Every material item updates
   `stakeholders/` if it reveals a new key person or entity or shifts a known
   position.
6. **Watch for new issue classes.** When an issue does not fit an existing
   folder, create a kebab-case folder, add it to the README index, and note
   why it is distinct.

## Source hierarchy

| Tier | Sources | Weight |
|---|---|---|
| Primary | congress.gov, house.gov, senate.gov, state legislature bill pages, federalregister.gov, gov.cn / MOFCOM announcements, Hugging Face / GitHub official blogs, company press rooms | Evidence |
| Authoritative secondary | Lawfare, CNAS, CSET, Brolan Prize-type policy analyses, major wire services | Context; corroborates |
| Aggregators | LegiScan, OpenStates, Google News | Leads only |
| Social | X/Twitter, Reddit, forums | Rumor; track origin, label, never confirm |

## Automated watch

`watch/monitor.sh` fetches Google News RSS for seven fixed queries (open-weights,
TRACE Act, export controls, kill switch, state bills, platform restrictions, KYC)
four times daily and diffs against `watch/state/seen.json`. New items wake the
watch agent, which verifies against primary sources, updates the folders, and
sends a Telegram digest. Quiet ticks send nothing.

## Claim verdict vocabulary

- **CONFIRMED** — primary source documents the claim as stated.
- **PARTIALLY SUPPORTED** — real underlying activity, but the claim overstates,
  misattributes, or misscopes it.
- **UNVERIFIED RUMOR** — no primary source found; kept as a lead.
- **CONTRADICTED** — primary sources show the opposite or a different picture.

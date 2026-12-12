# Cyber risk and the open-weights cudgel

**Companion analysis, 12 December 2026.** How the 2026 rise in AI-enhanced cyber attacks,
and the political use of that risk, changes the open-weights question.

---

## Summary

Cyber is not one more argument alongside price and industrial policy. It changes the **legal
character** of a ban. Trade measures need injury findings and invite the charge of
protectionism. Safety measures need a risk assessment and receive deference. Cyber supplies
the risk assessment.

That means the ban is no longer only an economic question. It is a national-security
question, and it is being argued in that register now.

**This document revises the forecast in the companion analysis.** Scenario B rises from
25-35% to **35-45%**, and A falls to 45-50%. The reason is not rhetoric. It is one capability
finding and one advisory.

---

## 1. Three frames, three different legal instruments

| Frame | What it argues | Legal character | Who it persuades |
|---|---|---|---|
| **Economic** | Open weights are cheaper; a ban is a tax on intelligence | Trade / competition | Startups, economists, small business |
| **Industrial** | Chinese labs are subsidised; the price floor is strategic | Trade remedy | Domestic labs, some unions |
| **Cyber** | Open weights can be stripped into attack tools | National security | The executive branch, both parties, states |

The first two are contestable on the merits. The third is not contestable in the same way,
because the harm it describes is concrete and the remedy is familiar.

## 2. What the record actually shows

Two official documents carry the frame.

**AA26-251A** (CISA, NSA, FBI; 8 September 2026) reports that six China-based labs —
DeepSeek, Moonshot AI, Alibaba, MiniMax, StepFun and Z.AI — ran industrial-scale knowledge
distillation against US frontier models since at least late 2024. Billions of tokens across
millions of exchanges, fraudulent accounts, "transfer station" proxies, and automated
failover. It states the campaigns proceeded "likely with Chinese government awareness" and
calls distillation "the core — not merely a supplement" of their development strategy.

**"Beijing's AI Playbook"** (House Homeland Security and Select Committee on China;
20 November 2026) adds the capability finding. A Zhipu open-weight model can autonomously
build end-to-end cyber exploits at a level NIST and an American frontier developer compared
to **Mythos Preview** — the model Washington itself restricted in June 2026. NIST called it
the most cyber-capable open-weight model released to date. Because the weights are public,
safeguards can be stripped for a few thousand dollars of compute.

The report also puts the dependency in numbers: Chinese models accounted for **41% of
downloads** on the leading open-model repository over the preceding year, and its case
studies are Airbnb, Anysphere and DoorDash.

**This is the strongest restrictionist evidence in the record.** It is a capability claim,
not a narrative claim, and it deserves to be treated as one.

## 3. It also breaks a claim made in the companion analysis

The domestic analysis argued that a ban's mechanism is market access, not capability: it
removes models from lawful users, not from the world. That holds for fraud, spam and
disinformation, where the marginal attacker is not enabled by a download.

It **fails** for autonomous exploit generation. There, the artefact is the capability. A
stripped model that writes working exploits is a weapon in the hands of whoever has a GPU.
The concession should be stated plainly rather than argued around.

## 4. But the evidence has a hole exactly where it counts

CSET's analysis of 23 November 2026 is the necessary counterweight. The technical indicators
are genuinely bad: vulnerability discovery is up sharply since Mythos was announced in
April, attack speed is up, patching is slower, and agents are themselves a new attack
surface.

**The impact data is not bad.**

- Significant or newsworthy attacks are lower than in previous years.
- Healthcare breach counts are stable; people affected fell in 2025 and again in 2026.
- Average breach cost is stable or falling.
- Ransomware volume is up, but payouts are down.
- Growth in one incident dataset comes from broader inclusion criteria.
- Several major "Black October" outages were patching failures, not attacks.

The gap matters because of **attribution asymmetry**. You can prove a model was used in an
attack. You cannot prove a release policy caused the harm. The policy is therefore
preventive rather than remedial. That is legitimate for security policy — but it argues for
an instrument that tracks capability, not one that tracks national origin.

## 5. The mechanism: how a closed-model problem becomes an open-weight ban

This is the part that is easy to miss. **Distillation is not an open-weights problem.**

AA26-251A names Claude, GPT, Gemini and Grok — all closed, all reached through APIs. The
advisory is about identity, account behaviour and access control on hosted services.

That reframing does the legislative work. If querying an API is "model extraction" and
therefore theft, then four things become reasonable: identity verification, provenance
records, platform liability, and an entities-of-concern list. H.R.8283 (Huizenga/Moolenaar,
15 April 2026) and its Senate companion S.5252 are built on exactly that bridge.

Once that machinery exists, it points at the one channel that is still anonymous:
open-weight distribution. **TRACE Act KYC is the join.** The cyber and IP frame builds the
apparatus; the apparatus lands on open weights because that is where the unverified
downloads are.

## 6. Domestically, the real escalation is from distribution to possession

This is a larger risk than the price effect described in the domestic analysis.

Once a model is characterised as an exploit tool, the legal analogy shifts from **published
code** — treated as protected expression since *Bernstein v. US Department of Justice*
(9th Cir. 1999) — to **a lockpick**, which is not protected.

That is the path from "do not distribute" to "do not possess." It reaches red-team
researchers, hobbyists with a workstation, and journalists testing tools. It is also the
path to indicator 11: a First Amendment challenge is the most likely way this ban never
takes effect, and the cyber framing is what a court would have to weigh against it.

## 7. The defense community is the coalition that can stop it

Microsoft and Nvidia's position is blunt: in a world where attackers use advanced AI,
defenders need models of comparable capability to detect, simulate and respond.

Practice supports it. In July 2026 hosted frontier models refused the forensic work on the
Hugging Face incident, and the company completed the investigation with an open-weight
model. The November chip-fingerprint analysis was possible only because weights were public.

Note the irony in the House report's own benchmark: the capability being compared against is
**Mythos Preview**, a restricted American model. Ban the open equivalent and defenders
cannot test against a capability that is already public. That splits the security community
into offense-focused and defense-focused camps, and the defense camp is the most credible
opposition lobby available.

## 8. The ratchet is at state level

Federal bills stall. State bills pass. The template is already visible:

1. **FY26 NDAA** — No DeepSeek on Government Devices Act, enacted.
2. **China FIREWALL Act** — extends from devices to procurement of any software that relies
   on those models.
3. **Next notch** — contractor flow-down, then regulated-sector procurement.

Each step is small, popular and hard to reverse. A ban is more likely to arrive this way
than as a single statute.

## 9. The foreign read-across cuts against the ban's story

The June 2026 Fable 5 directive showed Washington restricting **its own closed model** on
cyber grounds, for all users, because nationality could not be screened. "Only open weights
are dangerous" is therefore already contradicted by US practice.

Beijing gets the mirror argument for free, and every other government learns that the US
will gate its own products too. That pushes toward the "everyone gates" equilibrium —
indicator 4 — not toward a US-only regime.

## 10. The version of this policy that would fit the risk

An origin-neutral **capability threshold test for autonomous exploit generation**, run by
NIST and the AI Safety Institute, applied to open and closed models alike.

That tracks the harm the advisory actually describes. A ban on Chinese open weights does
not, because the same capability ships from a US lab the moment it exists — and the US lab
will be exempt.

---

## What to watch

Indicators 13-16 in [index.md](index.md) carry this analysis: an attributed incident, a
state bill citing one, a published capability threshold, and a platform takedown for cyber
capability.

## Sources

Accessed 12 December 2026.

- CISA/NSA/FBI, AA26-251A, "China-Based Artificial Intelligence Companies Conducting Industrial-Scale Distillation Campaigns Against U.S. AI Companies," 8 Sep 2026 — https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-251a
- House Homeland Security & Select Committee on China, "Beijing's AI Playbook: A Joint Investigative Report," 20 Nov 2026 — https://homeland.house.gov/wp-content/uploads/2026/11/2026.11.20-Joint-Report-PRC-AI-Models.pdf
- Industrial Cyber, summary of the joint report, 23 Nov 2026 — https://industrialcyber.co/ai/house-report-flags-chinese-ai-models-embedded-in-us-businesses-cites-cybersecurity-and-national-security-risks/
- Andrew Lohn (CSET), "Judge the Cyber Apocalypse by the Data, Not the Headlines," 23 Nov 2026 — https://cset.georgetown.edu/article/judge-the-cyber-apocalypse-by-the-data-not-the-headlines/
- CrowdStrike, 2026 Global Threat Report — https://www.crowdstrike.com/en-us/global-threat-report/
- Microsoft, Digital Defense Report 2026 — https://www.microsoft.com/en-us/corporate-responsibility/topics/cybersecurity/reports/microsoft-digital-defense-report/
- Google Threat Intelligence Group, "Agentic Threat Activity Crosses a Significant Threshold" — https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold
- UK NCSC, "Artificial intelligence and cyber intrusion," 3 Nov 2026 — https://www.ncsc.gov.uk/report/artificial-intelligence-and-cyber-intrusion
- H.R.8283, Deterring American AI Model Theft Act of 2026 — https://www.congress.gov/bill/119th-congress/house-bill/8283/text
- Gottheimer release on the American AI Security Act and China FIREWALL Act — https://gottheimer.house.gov/posts/release-gottheimer-announces-new-bipartisan-legislation-on-ai-safety-to-protect-jersey-families-national-security
- Microsoft/Nvidia, "Open Weights and American AI Leadership" — https://www.microsoft.com/en-us/corporate-responsibility/topics/open-weight/
- Anthropic, threat intelligence report, September 2026 — https://www.anthropic.com/threat-intelligence-report-september-2026
- GAO, "AI and Cybersecurity," November 2026 — https://www.gao.gov/assets/gao-27-108458.pdf

**Note.** The three-frame model, the distillation-to-KYC bridge, the possession argument, and
the probability revision are my analysis. Capability findings, advisory language and threat
statistics come from the sources above.

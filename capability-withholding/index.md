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
- Sources: https://venturebeat.com/technology/minimax-m4-is-here-a-new-frontier-model-optimized-for-non-nvidia-chips-with-open-weights-to-come ;
  https://github.com/MiniMax-AI/MiniMax-M4 ;
  https://www.minimax.io/blog/m4

### Anthropic — pause-coordination advocacy

- RAND records Anthropic calling for a global mechanism to coordinate a
  potential pause if RSI is achieved before institutions are ready.
- Source: https://www.rand.org/content/dam/rand/pubs/perspectives/PEA5000/PEA5068-1/RAND_PEA5068-1.pdf

### Viral post claim — labs withholding capabilities needed to catch up

- The post claims frontier labs withhold capabilities needed for others to use
  their models in "AI research, cybersecurity, and biotechnology," soon
  extending to robotics. Pattern-consistent with observed gating (above) but
  the specific withholding claims: UNVERIFIED pending lab statements.

## Tracker

| Item | Lab | Date | Detail | Source |
|---|---|---|---|---|
| Cyber-data removal, xdev 90.5->81.0 | Moonshot AI | 2026-11 | K3.1 Pro release controls | kimi.ai (above) |
| Weights delayed 2 weeks for hardening | Zhipu/Z.ai | 2026 | GLM-5.3 release policy | z.ai (above) |
| Mythos restricted; parity found by UK AIS | Anthropic / UK AIS | 2026-12-08 | Kimi K3.1 Pro first open-weight model to match Mythos 5 on cyber ranges; no refusals, no jailbreak | aisi.gov.uk (primary) |
| MiniMax M4 announced; open weights pending | MiniMax | 2026-12-03 | 2.74T MoE, non-Nvidia-chip optimized; weights promised, no date/license | venturebeat.com; github.com/MiniMax-AI/MiniMax-M4 |
| Pause-coordination call | Anthropic | 2026 | Via RAND | rand.org (above) |

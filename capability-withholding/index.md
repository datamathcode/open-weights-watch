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

### Anthropic Mythos — restricted frontier model; parity findings

- December 2026 UK AI Security Institute tests: a Chinese open-weight model
  matches Anthropic's restricted Mythos model on cyber tasks (The Register,
  The Guardian, SCMP, Gizmodo, Dec 9 2026). Mythos itself remains
  capability-gated — an example of a frontier lab withholding a model class.
- Coverage: search "UK AI Security Institute Mythos open-weight" for the
  Dec 9 2026 articles.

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
| Mythos restricted; parity found by UK AIS | Anthropic / UK AIS | 2026-12-09 | Open-weight match on cyber tasks | The Register/Guardian/SCMP |
| Pause-coordination call | Anthropic | 2026 | Via RAND | rand.org (above) |

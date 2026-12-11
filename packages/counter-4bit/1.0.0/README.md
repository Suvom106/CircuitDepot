# 4-bit counter

Counts beats while en is 1, wrapping 15 → 0. Four latches hold the count; the outputs show the current value. The stateful seed: it cannot be eval'd in one call — it advances with step, one beat at a time, the same shape as an SLA or cooldown counter.

- Version: 1.0.0
- License: CC0-1.0
- Verification level: L2
- Gates: 16

Built by @Zexo_hype

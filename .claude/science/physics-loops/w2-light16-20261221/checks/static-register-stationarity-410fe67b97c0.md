---
statement: static-register-stationarity
commit: 410fe67b97c07906b071e2ac972e5b5eb9279cd8
content: 983983f37f420cdc3d05e23ec7c5c3c4a8f26bbe1c1b38da1574222ae0f4d9bd
text:
  - 0e2be4ab2ca7d947b6fee0faa9f78b745e828bd56665b6dfb5652139fdf889fa .claude/science/physics-loops/w2-light16-20261221/parts/w2-static.md
reads:
  - 1bc731f02c2c294f9a843d8d90a7af652841af5970706ab6d973e52d292b9c08 - .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#0. Conventions and model S16
  - d420ab6a8e5c05629de26b6bc1665ef816e25a8b52ce782d3967106c99733b67 - .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#1. Interpolation (Craig S2C, restated with our constants)
  - eb47d243c283d62b974b0a361ae0c24d77a5f1f1e78d799642092046bcce9cde fixed-field-gap .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#2. Theorem A: the gap at fixed field
verdict: right
failure: none
path: exact sandwich derivatives, weighted two by two comparison, two projected output bounds, independent energy-bin argument for the sea, tight sequences for the level count
checker: openai/gpt-6.3-astra/max 01a2a011-c2d9-79a1-b792-b9bddb32dbad
author: anthropic/claude-opus-5-6/high local_chiral-lattice-paper-review
answers: static-register-stationarity-107a4d2517e1.md
steer: no-advance
---

## Finding

Theorem G is right as written. Reading cautions on section 6: the superposition discussion applies to version (a) only; the speed is in fine-lattice units; the remark on finite registers with a continuous group holds under the hypotheses of Proposition H, since extra symmetries that act trivially on the registers are possible.

## Not run

This record was transcribed by the author session from the checker's report, which is stored unchanged in `checks/reports/w2-static-410fe67b97.md`. The verdict is the checker's. The text says that an earlier version was found wrong and names the faults, so the reading was not blind to that. The eigenvalue test at random registers was read, not rerun.

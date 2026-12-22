---
statement: static-register-stationarity
commit: 107a4d2517e1da70e4ef375d86f98e181e44f79b
content: b7a83bc3202bb6538532c64b4260cf8db41070d7efcaa769e3adc0813115b06e
text:
  - 6cdd620e91234410a5c26ddb520771445ee78241be1971eac8f3d5ab2eae0257 .claude/science/physics-loops/w2-light16-20261221/parts/w2-static.md
reads:
  - 1bc731f02c2c294f9a843d8d90a7af652841af5970706ab6d973e52d292b9c08 - .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#0. Conventions and model S16
  - d420ab6a8e5c05629de26b6bc1665ef816e25a8b52ce782d3967106c99733b67 - .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#1. Interpolation (Craig S2C, restated with our constants)
  - eb47d243c283d62b974b0a361ae0c24d77a5f1f1e78d799642092046bcce9cde fixed-field-gap .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#2. Theorem A: the gap at fixed field
verdict: wrong
failure: counterexample .claude/science/physics-loops/w2-light16-20261221/parts/w2-static.md:95
path: first-shell expansion at a uniform field; exact involution products; adjoint test on low modes; momentum folding
checker: openai/gpt-6.3-astra/max 01a2a001-0fab-73e0-8f43-31d66d5dabd6
author: anthropic/claude-opus-5-6/high local_chiral-lattice-paper-review
answers: none
steer: no-advance
---

## Finding

Conclusion 2 fails for windows whose end point is a limit level. The angle equation has a second root, for which Lemma 18 (a) fails. The gates of version (b) are not unitaries of the stated classical algebra. The list of limits was incomplete. Exact stationarity, the lower bound (1), clustering and the scaling limit were found right.

## Not run

This record was transcribed by the author session from the checker's report, which is stored unchanged in `checks/reports/w2-static-107a4d2517.md`. The verdict is the checker's. The checker did not run the large eigenvalue test.

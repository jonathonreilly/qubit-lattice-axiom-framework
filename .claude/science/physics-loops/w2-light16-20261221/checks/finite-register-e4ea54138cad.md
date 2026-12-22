---
statement: finite-register
commit: e4ea54138cad847414e593f783b090e6654a98c1
content: 0dd4ec8f599503ac1903a653fe777cd2afe612b1fb663ebb37ad9b61c29c0841
text:
  - f28dde3bc94e0860eeaa4991c03602a3dff46a9d48e4296cddf7d220fbe396f4 .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#5. Stability with a product vacuum
  - 693bc7e1a9c6c1053a150353a23475e885ff87592b30574b93ab5785069d803e .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#6. Theorem C: finite registers
reads:
  - 1bc731f02c2c294f9a843d8d90a7af652841af5970706ab6d973e52d292b9c08 - .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#0. Conventions and model S16
  - 26a4b3dfcb6b8fd88ebea636d5d72614f5c99973f53c71723515c2c0021e5dc9 fluctuating-field .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#3. Vacuum phases
  - c4a1ddaa8c902f7f2802cb57180db5e7222f2a446437e4d05413098412d93bf5 fluctuating-field .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#4. Theorem B: the fluctuating field
  - f40ca5ce4a6e14c77a74e1c591ee968b0245ca8fcc75ded794f1841f718fb679 quasi-local-evolution-polynomial .claude/science/physics-loops/w2-light16-20261221/parts/w2-finite-range.md#1. Polynomial form of quasi-local evolution
verdict: right
failure: none
path: projection on excited sets, finitely many patch problems, compactness of the Spin orbit
checker: openai/gpt-6.3-astra/max 01a29bda-7d99-7e00-9878-aa018c1b8acb
author: anthropic/claude-opus-5-6/high local_chiral-lattice-paper-review
answers: finite-register-f4119edaf476.md
steer: advance finite-range
---

## Finding

Lemmas 5 to 7 and Theorem C are right. Lemma 6 needs the lower bound A >= cN; a spectral gap alone would not do, and the report gives an example.

## Not run

This record was transcribed by the author session from the checker's report, which is stored unchanged in `checks/reports/w2h-finite-range-e4ea54138cad.md`. The verdict is the checker's. The same checker session had read the previous version (commit c3d5281d23) in full, found these statements right, and flagged two side remarks which were then corrected; those reports are stored too. The texts carry a history paragraph that names earlier checks, so the reading was not blind to them.

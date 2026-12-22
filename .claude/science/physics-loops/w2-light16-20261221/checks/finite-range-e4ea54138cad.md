---
statement: finite-range
commit: e4ea54138cad847414e593f783b090e6654a98c1
content: caa4d66f480e03536cdcde75b8126fc43dbbf42dfd9a5d31266af1c4c952ab41
text:
  - 643224276d58f96274d2010c40c7c9719136fdd5bb2b990c8ea458b9e41a450e .claude/science/physics-loops/w2-light16-20261221/parts/w2-finite-range.md
reads:
  - f28dde3bc94e0860eeaa4991c03602a3dff46a9d48e4296cddf7d220fbe396f4 finite-register .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#5. Stability with a product vacuum
  - 693bc7e1a9c6c1053a150353a23475e885ff87592b30574b93ab5785069d803e finite-register .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#6. Theorem C: finite registers
  - 26a4b3dfcb6b8fd88ebea636d5d72614f5c99973f53c71723515c2c0021e5dc9 fluctuating-field .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#3. Vacuum phases
  - c4a1ddaa8c902f7f2802cb57180db5e7222f2a446437e4d05413098412d93bf5 fluctuating-field .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#4. Theorem B: the fluctuating field
  - f40ca5ce4a6e14c77a74e1c591ee968b0245ca8fcc75ded794f1841f718fb679 quasi-local-evolution-polynomial .claude/science/physics-loops/w2-light16-20261221/parts/w2-finite-range.md#1. Polynomial form of quasi-local evolution
verdict: right
failure: none
path: explicit filter identity, own power count for the induction, relative form bounds
checker: openai/gpt-6.3-astra/max 01a29bda-7d99-7e00-9878-aa018c1b8acb
author: anthropic/claude-opus-5-6/high local_chiral-lattice-paper-review
answers: finite-range-d20017cb34e3.md
steer: advance nn-gates
---

## Finding

Theorem D, all three conclusions, is right as written. The comparison generator is small at a fixed finite order only, as the text now says.

## Not run

This record was transcribed by the author session from the checker's report, which is stored unchanged in `checks/reports/w2h-finite-range-e4ea54138cad.md`. The verdict is the checker's. The same checker session had read the previous version (commit c3d5281d23) in full, found these statements right, and flagged two side remarks which were then corrected; those reports are stored too. The texts carry a history paragraph that names earlier checks, so the reading was not blind to them.

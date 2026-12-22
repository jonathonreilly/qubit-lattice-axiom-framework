---
statement: tick-asymptotic
commit: e4ea54138cad847414e593f783b090e6654a98c1
content: 8b7e0ac2a0a4e6cb271c6c092962db9bb71fcb77ef94c6fa73b0dd254b5dd547
text:
  - 53752ab7939c8038910b951c90f5593cc8df51060541955bd58f8a57755bb595 .claude/science/physics-loops/w2-light16-20261221/parts/w2-tick.md
reads:
  - a5fb23a1efaf51a12341f651c5d391479fb74fad84fbef3c7af2ce36203dbadc nn-gates .claude/science/physics-loops/w2-light16-20261221/parts/w2-nn.md
  - 643224276d58f96274d2010c40c7c9719136fdd5bb2b990c8ea458b9e41a450e finite-range .claude/science/physics-loops/w2-light16-20261221/parts/w2-finite-range.md
  - f28dde3bc94e0860eeaa4991c03602a3dff46a9d48e4296cddf7d220fbe396f4 finite-register .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#5. Stability with a product vacuum
  - 693bc7e1a9c6c1053a150353a23475e885ff87592b30574b93ab5785069d803e finite-register .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#6. Theorem C: finite registers
  - f40ca5ce4a6e14c77a74e1c591ee968b0245ca8fcc75ded794f1841f718fb679 quasi-local-evolution-polynomial .claude/science/physics-loops/w2-light16-20261221/parts/w2-finite-range.md#1. Polynomial form of quasi-local evolution
verdict: wrong
failure: step .claude/science/physics-loops/w2-light16-20261221/parts/w2-tick.md:95
path: squared-step derivative of the normalized zero column; error power at fixed truncation order
checker: openai/gpt-6.3-astra/max 01a29c21-2372-7242-8a91-757f76a4ba39
author: anthropic/claude-opus-5-6/high local_chiral-lattice-paper-review
answers: none
steer: no-advance
---

## Finding

The residue depends on the step size, so the literal import of the constants of Theorem E is false. The proof of conclusion 3 chooses the truncation order after the exponent, which changes the state. A factor of the step size is missing in line 38. Lemmas 14 to 16, the induction and conclusions 1 (with varying residue) and 2 were found right.

## Not run

This record was transcribed by the author session from the checker's report, which is stored unchanged in `checks/reports/w2-tick-e4ea54138cad.md`. The verdict is the checker's.

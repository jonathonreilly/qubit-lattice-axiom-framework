---
statement: nn-gates
commit: e4ea54138cad847414e593f783b090e6654a98c1
content: bd214ab02e1d7a6788b71f22a005e19dd1f790691b53d4869535603b100bdeae
text:
  - a5fb23a1efaf51a12341f651c5d391479fb74fad84fbef3c7af2ce36203dbadc .claude/science/physics-loops/w2-light16-20261221/parts/w2-nn.md
reads:
  - 643224276d58f96274d2010c40c7c9719136fdd5bb2b990c8ea458b9e41a450e finite-range .claude/science/physics-loops/w2-light16-20261221/parts/w2-finite-range.md
  - f28dde3bc94e0860eeaa4991c03602a3dff46a9d48e4296cddf7d220fbe396f4 finite-register .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#5. Stability with a product vacuum
  - 693bc7e1a9c6c1053a150353a23475e885ff87592b30574b93ab5785069d803e finite-register .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#6. Theorem C: finite registers
  - f40ca5ce4a6e14c77a74e1c591ee968b0245ca8fcc75ded794f1841f718fb679 quasi-local-evolution-polynomial .claude/science/physics-loops/w2-light16-20261221/parts/w2-finite-range.md#1. Polynomial form of quasi-local evolution
verdict: right
failure: none
path: exact null column, compression by sectors, creation-kernel semigroup, dependency table for the constants
checker: openai/gpt-6.3-astra/max 01a29c21-236e-7483-a14a-44ed5bfd825b
author: anthropic/claude-opus-5-6/high local_chiral-lattice-paper-review
answers: nn-gates-889382a486b1.md
steer: advance tick-asymptotic
---

## Finding

Theorem E with its three conclusions and the Corollary on gates is right as written. One remark is flagged: in line 109 the test "once N^2 >= 1/2" omits the approximation error of the kinetic symbol. The stated order of choices supplies the bound, so Claim 1 is not affected.

## Not run

This record was transcribed by the author session from the checker's report, which is stored unchanged in `checks/reports/w2-nn-e4ea54138cad.md`. The verdict is the checker's. The checker took Theorems A to D and Lemmas 1 to 8 as premises. The text carries a history paragraph that names earlier checks.

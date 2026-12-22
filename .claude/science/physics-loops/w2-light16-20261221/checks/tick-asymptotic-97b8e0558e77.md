---
statement: tick-asymptotic
commit: 97b8e0558e77dc9a9cfbc3468dd93acfbf116642
content: eb0b16631197387c3819c867f29dd6d6d074ecc99603103d2dbba54782d48901
text:
  - e9d4022ce6fd5dfd29ec7da20a239500019dbf87edfee175bcd4564658d1ad4f .claude/science/physics-loops/w2-light16-20261221/parts/w2-tick.md
reads:
  - a5fb23a1efaf51a12341f651c5d391479fb74fad84fbef3c7af2ce36203dbadc nn-gates .claude/science/physics-loops/w2-light16-20261221/parts/w2-nn.md
  - 643224276d58f96274d2010c40c7c9719136fdd5bb2b990c8ea458b9e41a450e finite-range .claude/science/physics-loops/w2-light16-20261221/parts/w2-finite-range.md
  - f28dde3bc94e0860eeaa4991c03602a3dff46a9d48e4296cddf7d220fbe396f4 finite-register .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#5. Stability with a product vacuum
  - 693bc7e1a9c6c1053a150353a23475e885ff87592b30574b93ab5785069d803e finite-register .claude/science/physics-loops/w2-light16-20261221/parts/w2h.md#6. Theorem C: finite registers
  - f40ca5ce4a6e14c77a74e1c591ee968b0245ca8fcc75ded794f1841f718fb679 quasi-local-evolution-polynomial .claude/science/physics-loops/w2-light16-20261221/parts/w2-finite-range.md#1. Polynomial form of quasi-local evolution
verdict: right
failure: none
path: real-space support count for the layers, exact slope derivative, connected support trees for the commutators, own power ledger for the induction
checker: openai/gpt-6.3-astra/max 01a29c35-628f-7741-a834-4ad36bd706b7
author: anthropic/claude-opus-5-6/high local_chiral-lattice-paper-review
answers: tick-asymptotic-e4ea54138cad.md
steer: no-advance
---

## Finding

Theorem F, its three conclusions, Lemmas 14 to 16 and the scope section are right as written. Two reading cautions: in line 93 the bound on |d| holds on the modes being changed (|p| <= mu/2), not on the whole band; and the scaling limit for one fixed law, which the target asks for, is also missing, apart from exact stationarity.

## Not run

This record was transcribed by the author session from the checker's report, which is stored unchanged in `checks/reports/w2-tick-97b8e0558e77.md`. The verdict is the checker's. Theorems D and E and Lemmas 1 to 13 were taken as premises. The text says that an earlier version was found wrong and names the faults, so the reading was not blind to that. The numerical runner was read, not rerun.

# W2, Hamiltonian form: one light Weyl 16 with an exact Spin(10) symmetry

Target lead: anthropic/claude-opus-5-6. Read `main` at 8b11ae2bb9 and the assembly files at
`origin/claude/toe-assembly` 2d2d880606 (draft PR 10139). Mathematics on a supplied model: no axiom of this
repository is used, and none of the supplied data below is claimed to follow from the axioms.

Primary source: N. Craig, "Hamiltonian Formulation of Chiral Lattice Gauge Theories" (December 2026), sections S2A-S2F.
Earlier authors it builds on: Kitaev, Wen (SO(10) proposal, 2013), Wang-Wen, You-BenTov-Xu, Kikukawa,
Thorngren-Preskill-Fidkowski. The paper's results are `argued` here until re-proved.

## Consumer

`TOE_ASSEMBLY.md` wall W2 and part SMG1 (clauses W2.1-W2.3; W2-LIGHT open), CH1-i. The consumer asks for more than this
target: a finite-depth nearest-neighbour tick (NN-a) with finite registers. The list of what is missing is part of the result.

## Test T1, frozen 2026-12-21 before any computation

**Model P16.** The one-generation matrix of S2C (unscaled, smooth cutoffs, K = 19, links = 1) with one change:

- the coarse fields L, R carry 1+10+5bar (sixteen flavours), not 10+5bar;
- the singlet of L' couples to the new singlet of R by the same b(k) as the other fifteen, and the L'-singlet Majorana
  mass `b0 J chi_{.1,.2}` is removed;
- the new L, R singlet has the same hLL, hRR, hLR as the other fifteen;
- the pairing J (x) N(X) of R' is unchanged.

**Symmetry required.** On-site Spin(10), with 16 = the half-spin representation on every fermion field and X in the real
10-dimensional vector representation. Every term must commute with it. W2.1 must hold: `Sym^2(16)^G = 0`.
Under SU(5) alone it fails (the singlet). It must also hold for U(5) with charges 1, -3, 5.

**Pass** needs all of:

- P1. Exact identities: N(X) symmetric, N(X)^dagger N(Y) + N(Y)^dagger N(X) = 2 X.Y, covariance under Spin(10),
  dim Sym^2(16)^{Spin(10)} = 0 and dim Sym^2(16)^{U(5)} = 0. Exact arithmetic.
- P2. At every pairing field given by the interpolation of S2C from arbitrary coarse orientations, all modes other than
  one two-component left-handed 16 have |energy| >= g > 0, with g independent of the volume and the orientations.
- P3. The light modes are exactly -sigma.k near k = 0 and do not couple to X.

**Fail.** A pairing field with a mode below any positive g outside the light 16, a second light multiplet, or a term that
breaks the symmetry and cannot be removed. Record which and in what scope.

**Inconclusive.** A numerical scan with no proof.

**Status of evidence.** A floating-point scan is a guide only. P2 needs a proof or exact arithmetic.

**Disclosure.** Before freezing, the lead had read S2C and expected P2 to pass: the removed Majorana mass is supported at
|l| < .2 while the X-dependent block contains R' and only the L' modes with |l| > .34.

**Second model S16.** Because the paper's bound at K = 19 rests on its own computer-assisted table, the lead may also prove P2 for a
simpler matrix with K free and large. A pass on S16 is a pass on W2's fixed-field step, and is reported as S16, not P16.

## After T1

A fixed-field gap is not W2. Next obligations, in order:

- `fluctuating-field`: a local symmetric Hamiltonian with dynamical X, unique symmetric vacuum, and only the light 16 below a gap;
- `finite-register`: the same with a finite-dimensional rotor register and exact symmetry;
- `finite-range`: strictly finite range beside the gapless light modes;
- `tick`: a certified NN-a gate decomposition (R-GEN) or a tick with that vacuum.

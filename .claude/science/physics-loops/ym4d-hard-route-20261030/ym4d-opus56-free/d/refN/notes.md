# Referee N, notes on Appendix B of attack.md (Theorem 8, Corollary 8.1)

Status log (append only, newest last).

## Pass 1: Theorem R versus the Lean text (all read by me, not compiled)
- RG/Patch.lean, Block.lean, History.lean, PathActions.lean, Masks.lean, Activities.lean, ActivityBounds.lean,
  Lattice/Support.lean, Scale.lean, Site.lean, Subdivision.lean, Wilson/Law.lean, Gauge/MatrixGroup.lean, Curvature.lean,
  Org/Input.lean, Price/Intent|Length|Waits.lean, PCalc/Band.lean, Finish.lean, Divisors.lean: read.
- price = chord^2/2, chord = quaternion |1-u| for SU(2); bare beta = exp(-beta sum price): normalisation OK.
- noise = exp(-beta_{m+1} * penalty * price(V Q^-1)): c_p = penalty OK; beta used is A.beta N p (m+1) OK.
- usesMin / frameMass uniform / selected; usesBest / predictorMass uniform / best: regular case OK.
- covariance of masses and predictions checked by hand (regular case needs uniqueness = field `branches` of BlockControl). OK
- inChannels = average over Signed (384) of principal(pull s 0 U); additive = regular terms, minus sign in exponent. OK
- EBound: dirBound |A_e| <= tau (1+dist)^power, so single link derivatives cost tau^-1, tau^-2. OK
- loopCap = 2 H^{theta(J)} with theta(J) <= 1/J <= 1/4. OK
- Selected: represents only for m<=N; starts: v=0 and eval=bare at m=N; reaches: beta N p 0 = bar. OK
- sameFactor: block m = factor(J(m+1)). params m = stage(J m). OK
- himalayasV quantifiers: ... exists V (Delays) forall V' >= V forall D:Bar V' forall W exists Z >= W forall W' >= Z forall a, Paid W' a -> AsDivisors -> ...
  so betaEntry and scaleEntry(J,B) may be enlarged before B. (K1), (K2) OK.
- minLength: traced himalayasV -> ballyUV -> franchise -> revolving -> tabled -> served -> honoured (minLength := P.minLength), and
  sponsored -> y_stead -> y_tour -> glide -> served/tabled, w_bound: all are record updates of readyHere/window only. So Z.minLength = W.minLength. OK

## Numerical tests so far (programs in work/refN/src)
- swap_test.c: exact enumeration of the claim (B.4) (two copies, marks good-in-both, swap) on random chains, with pins: 3000+ laws, LHS <= RHS always, max LHS/RHS 0.98. Claim (B.4) OK.
- b5_test.c: Lemma B.5 on scalar chains with hard walls: decay rate always far better than lemma's rate. No violation (bound is very weak, as it should).
- filling.c: Lemma B.7 in d=4 with random gauge, instanton + waves on the boundary, full construction (skeleton gauge with missing point p, interpolation, collar): constants bounded: see runs.

## Pass 2 and 3: proofs, line by line (all re-derived by hand)
No failing step found. Verified: (B.1), (B.2); Lemma B.1 (cone, divisor a, 16 choices, chessboard with independence given U_N);
tree gauge; B.2; B.3; B.4 (errors, coercivity); B.5 (constants 20, 4, r_2); B.6 (truncation, T_*, erasing, a_C lower bound,
product formula, h_i); B.7 (missing point, interpolation, collar); B.8 (4 eps', swap (B.4), CC/SL, influence, chains);
B.9 (a)-(f), exactness of (B.5), (S1) (S2) (C) (G1) (G2) with K=16, K_0=2.
Second reading of source: History.lean (beta^(N) = beta N p N = beta_N, not said in Theorem R but used at 1373),
Activities (E anchored, K by membership: as transcribed), Masks, PathActions, Intent, Length, Divisors (Lemma B.0 ok), rueseV statement.

## Points for the report (none is a real gap)
1. 1527 half-shift of cells versus (S1) in 5.2; literal (S1) fails for the tree-gauge variable h in cells x+[0,1)^4.
   Exact repair: precompose with the fine translation by (d-1)/(2d) (1,1,1,1), radius +1.
2. 1517 e_A may be 0/0 where a(t_x|U~)=0; add absolute continuity sentence.
3. 1527 spanning tree must contain the outer neighbours x+mu.
4. 1324/1373 beta^(N) = beta_N is used, not stated.
5. 1458 erased clusters may leave new bad points (eta < . < tau), not flags; a_C only sees flags.
6. 1355 minLength is input (ii), property of the proof, not of the statement. Traced, confirmed.
7. 1347/1349/1504 same letter C_0: least period 4(M'+1) > 4 C_0 L^{C_0}. Use C_0+1.
8. 1487 "distance >= 1" vacuous, should be >= 2. 1403 prefactor ka^C b^{3/2}. 1407/1413 units.

## Tests added
- coer_test.c: linearised coercivity of Lemma B.4 (d=2,3,4; l=3..9; several coarse sizes and patch radii).
  q(d psi) = psi(x')-psi(x) to 1e-13; least eigenvalue * l^d = 1.4-1.9 for d=3,4 (d=2: * l^2 = 0.9-1.5), independent of coarse volume.
- params.py: all early/late parameter inequalities, with ka^60, factor e^60, P_2=400, g=0.05: hold for log L >= 801, tested up to 3000.
  (With smaller constants log L >= 200 is what 1361 itself needs.)

## Verdict (fixed): no failing step found, given Theorem R and Z.minLength = 0.

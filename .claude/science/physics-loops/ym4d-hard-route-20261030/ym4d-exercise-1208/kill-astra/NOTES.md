Provenance: Claude Opus 5.5 (claude-opus-5-5), effort as configured by the runner (high reasoning); read ~/ym4d-lead/clone at ce1183ac1288df41f34997ee57734c8ed0b19133; FINISH row 2356 cross-provider kill pass of row 2355 (author gpt-6.2-astra max). Not an audit.

(Work in progress; verdicts follow as they are established.)

## Sources read (checkpoint)

- Lane files read whole: astra/SUMMARY.md, astra/EXERCISE.md (all 409 lines), astra/APPROACH_REGISTRY.md, BRIEF.md, scripts/FreeControls.lean + .log, scripts/WilsonWindow.lean + .log, scripts/replay_window.sh; EXERCISE_SKILL.md step 6 (lines 419-508); FINISH.md lines 69-70 and line 356.
- SA outline: ~/ym4d-lead/sa/YM4_sketch_500.tex, SHA-256 d7f77d4d... (matches the run's hash), lines 1451-1660 read.
- SA formal release on the Mini: git HEAD 3932084a9b82fc79466b4a2faad9ec032b637445, clean tree. Cited files copied read-only to my scratch folder sa-src/.

## Test 1. Tetrahedral free values 0 and 2/3 (recomputed by a different method)

Method (mine, GUIDE grade, exact rationals): scripts in my scratch folder, wick_bruteforce.py, outputs wick_bruteforce_n5.out and wick_bruteforce_n6.out. No cycle formula, no quaternion, no Lambda^2 R. The curvature covariance is built from the Hessian of G (SA outline 1470-1476 and 1499-1503), K = (1/2)(-d H + d H + d H - d H). Moments of Wick-ordered quadratics are computed by enumerating every Wick matching of the 2n field slots with no pairing inside one vertex, and contracting each matching along its graph. Cumulants come from the set-partition Moebius formula.

Output (verbatim, exact):
- K K^T = I/r^8 at a generic point: True (the SA proposition at 1490-1496).
- Regular tetrahedron in the x1x2x3 three-plane: curvature kappa4 = 0, J = 0; signed squares kappa4 = 27/8388608, kappa2 = 9/4096 for both pairs, J = 2/3.
- Same tetrahedron placed in a three-plane containing the time axis, and after a generic rational similarity (rotation times scale) plus shift: J = 0 and J = 2/3 again.
- A generic non-concyclic quadruple: J_F = -185696/40429125, J_s = 142/5445, not equal.

Verdict on the point values 0 and 2/3: HOLDS. The run's written derivation (trace 2(4p^2-N)/N^3 via unit quaternions, EXERCISE.md line 284) also checks by hand: for the cycle with edge vectors a=(0,2,2), b=(2,-2,0), c=(0,2,-2), d=(-2,-2,0), p = 16 - 0 + 16 = 32, N = 4096, p^2 = N/4, so the 3D rotation has angle 2pi/3 and trace 0. Scalar side: 3 cycles x 18 x d^-16 = 54 d^-16 over 81 d^-16 = 2/3.

## Test 2. Agreement on collinear and concyclic configurations

Written proof re-derived (PROVED by me, short): the connected n-point function of a Gaussian Wick-quadratic is a sum over n-cycles (SA outline 1580-1583, my matching enumeration confirms it). Odd cycles: the curvature trace vanishes by the Hodge anticommutation J Lambda^2 R = det(R) Lambda^2 R J (outline 1527-1536), and sum sigma_j^n = 0 for the scalars. Even cycles: a product of 2k plane reflections whose normals lie in one 2-plane is the rotation by 2 times the alternating sum of the normal angles; for chords of one circle, normal angle (theta_i+theta_j)/2 + pi/2, each theta_i enters twice with opposite signs, so the product is the identity; it is the identity off the plane; on a line all reflections coincide. Hence trace 6 per colour, coefficient 3 x 6 = 18 = sum sigma_j^(2k). Two-point functions are both 9|z|^-8. All connected functions agree at distinct points of one line or circle, hence all separated moments agree.

Exact check (GUIDE): moments for n = 2..6 at six rational points on a line, on a circle in a coordinate plane, and on a circle in a generic 2-plane: all equal (wick_bruteforce_n6.out).

Verdict: HOLDS, in the scope the run states: exact pointwise positions, distinct points, one line or one circle, any order. It does not extend to finite-width bumps near a line (the run says so, EXERCISE.md line 278 and line 360).

Smeared tetrahedron margin (D, EXERCISE.md lines 288-293): re-derived. Unit-edge-vector change <= 4 eta; reflection change <= 16 eta; Lambda^2 change <= 32 eta; four orthogonal factors telescope to <= 128 eta; |trace| <= 6 x operator norm, so trace change <= 768 eta. Then |J_F| <= (9 x 768/81) eta b = 0.0910 < 1/8 and J_s >= (2/3)/b = 0.6253 > 1/2 with eta = 1/1000, b = (1.002/0.998)^16. HOLDS.

## Test 3. Wilson short-distance corollary (4) (checkpoint: source lines read)

Every SA release line the run cites for (4) was opened at 3932084a9b82 and says what the run says (line numbers match): FourPointFunctionDefs 23-31 (IsLevelWindow, CumulantLawsOnTorus: one coefficient al and one x for q = 1 and q = 3, additive error C(x^(-1/100)+e)) and 104-112 (final predicate on collinear quadruples only); LawsWithNoDatum 7-19; ConnectedFunctionsOfTheExpansion 10-26 (gaussianCumulantLimit = (3/2) sum over sigma(0)=0 of torus integrals of the cycle trace; IsSeparatedTestTuple: sup norm 1, Lipschitz <= 1/(theta n), supports n-separated, all points within 10n; no collinearity); ResponseInTheExpansion/KernelOfTheCurvature 15-19 (Lambda^2 of the reflection over pi^2 |z|^4); FromHeatSumOnALatticeProof 165-166 (fourPoint_cumulant_laws_bare : cumulantLawsAlongFlow); ConditionInTheLimits 14-37 (collinear only); StoppedSecondMoment 27-34; ScoredTowerSelection 15-40; FixedReferenceLevelBound 13-18 (NoEscapingLevel) and 79-87; ReferenceRoots 9-22; RunAboveTheFloor 22-44 (RunTable has descent and |al k - 1| <= 1/4; runDomain), 108-112 (step <= 2B), 148-153, 176-199; RunningCouplingSlope 10-12 (HasLinearDescent); EffectiveDensityOfAStep 14 (clusterRange = ceil(x^(1/100))); Continuum/SchwingerFunctions 13-14, 24-27; GeneratingFunctions...Torus 25-26; Formulation/FixedObservableContinuum 18-52, 71-152 (private extraction), 157-166; lane Stage0.lean 298-329 (FixedObservableWitnesses is the release body; S is the limit of the raw torus Ursell functions, no field renormalization); SepTupleOfCard = C^1 compact, pairwise disjoint supports (TestSpaces/PointsAndSeparatedTuples 60-62). stepParameters y has y1 := y and B := T.B (ParametersOfARenormalizationStep 71-90), so runDomain gives the hypotheses of HasLinearDescent at j = K.

# Referee J: independent check of (1490), (1576) line 2, and (2157)/(2158)

File refereed: `record/ym4d-method-transfer-astra63/transfer.md`, called T below. Numbers after "line" are line numbers of T.
All files of this referee are in `work/referee/` and begin with `refJ`. Nothing else was created or changed.

Hypotheses taken as given (not checked here): Wightman axioms with one vacuum per phase; a local, symmetric, conserved
stress tensor generating the Poincare group; (1254) line 22048; (813), (814) lines 15095, 15107; (1249) line 21991;
commutativity of the A(g).

## (a) Verdicts

| Item | Verdict | Coefficient | How it is used in T |
|---|---|---|---|
| (A) (1490), line 26176: [A(f),[L,A(g)]] = 2A(grad f . grad g) | **HOLDS** | 2 is exact, no extra term | as an **equality** (see below) |
| (B) (1576), line 27367, second line: <Psi_Z, A'(g) Psi_Z> <= C Z^{-c_1}, c_1 > 0 | **HOLDS with a stated correction (display only)** | c_1 = gamma - 2 eps > 0 | any strict power is enough |
| (C) (2157), line 37943: C(g) = -4 L_z P h z, and (2158), line 37952 | **HOLDS**, one harmless misprint in (2166), line 38114 | **-4 exactly, sign included** | the mass-gap chain needs only \|coefficient\| >= 2 with this sign; (2170) line 2 and its descendants need exactly 4 |

"Holds" means: every step from the given hypotheses to the display was read, the exponents and constants were recomputed,
and no step was found that does not follow. Section (e) lists the imported statements I did not re-derive.

**Stated correction in (B).** The display (1551), line 27044, says only o(1). The proof under it (lines 27048-27052) gives a
power: with a central plateau of v-width a = Z^{-eps} and the cut K <= B = Z^{eps}, the middle bound (1549) costs
Z^{-gamma} a^{-1} (1 + sqrt(B/a)) <= C Z^{-gamma+2 eps}. The proof of (1576), line 27369, uses "(1551) with its strict power".
So (1551) should be displayed as C Z^{-gamma+2 eps}. With o(1) alone, line 2 of (1576) would NOT follow.

**Misprint in (C).** Line 38114, coordinate d_1' in (2166): the first term is printed as -m/t. It must be -m/h_l, which is
about -2m/t. A random-momentum test gives a deviation of 1.22 for the printed form and 6e-11 for the corrected one. Both
terms are inside the stated error O(Z^{-1/2+C delta}), so the leading expressions, (2167), (2168) and (2157) are unaffected.

### Equality or inequality

**(A).** T uses the equality in (1506), line 26418, and through it in (1598), line 27674; (1896), line 32925; (1945), line 33851 and hence (2171);
it also fixes B = mu I in (1332), line 23376. (1891), line 32868 (omega({0}) is the projection 1_{lambda=0}) needs the lower half ">=".
Only the upper half (left side <= 2A(...)) is needed in (1560), line 27157; (1581), line 27425; line 27480; lines 47524-47563; (1334), (1368), (1511),
and also in the step (2186) of the mass-gap chain (see "What the chain really needs" below).

**(B).** Only the existence of some strict power is used: line 27414 (to (1577)), lines 27471 and 27484, lines 37771 and 37801
(to (2149), (2148)). An o(1) would not be enough for (2149). The proof of (2157) does not use (B); (2154) and
line 1 of (2170) do, through (2148).

**(C).** Suppose C(g) = -kappa L_z P h z. Then the calculation of (1945) (lines 33843-33857) gives, in the normalisation of (2171),

    D(h) = 18 Re<h,G(g)> - (3/2) ||M lambda h z||^2 + (3/2 - 3 kappa/4) ||P h z||^2 .

kappa = 4 gives -3/2, as displayed in (2171), line 38253. The bracket is <= 0 exactly when kappa >= 2.
* Only kappa >= 2 is needed in (2184), line 38489; (2186), line 38512 (line 38514 says that both negative terms are used "only for
  their signs"); (2216), lines 38932-38943 ("dropping the two subtractions"); (2397), line 42725.
* The exact 4 is used in line 2 of (2170), line 38244, and through it in (2172), line 38263; (2193), line 38628; the rescaled limits
  at lines 38757-38783; (2359), line 42048. Line 43343 re-uses only the exchange proof.

**What the chain really needs (my remark, not in T).** Pair (2158) with h and use only the upper half "<=" of (1490). Then
Re<S h z, lambda^2 h z> = ||M lambda h z||^2 - c with 0 <= c <= ||h z||^2, and at once

    D(h) <= 18 Re<h,G(g)> - (3/2) ||M lambda h z||^2 ,

without using that P is a projection, and without the lower half of (1490). This is all that (2186), (2216) and (2397) take from (2171).
So there are two ways to the needed sign: (i) any kappa >= 2, "<=" in (1490), and P = 1_{lambda=0} from (1891); or (ii) (2158) with its exact 4 and only "<=" in (1490).
If P h z = 0 the coefficient does not matter at all.
The algebra was checked with exact fractions (refJ_threshold.py, refJ_threshold.out).

## (b) First failing steps

**None found** in (A), (B) or (C). The two corrections above are repairs of displays, not of arguments.

What was read step by step, with the points where I expected a failure and why there is none:

**(A)** lines 22886-23470, 26166-26430, and the imports (967)-(979), (1158)-(1160), (1240)-(1247), (1254)-(1274).
1. Localisation of the double commutator on separated supports: (1301), (1302), price Z^{1/2} S^{-3/2}; (1308), (1309); the algebra of (1313);
   edge prices S_0^{-1/2} and Lambda^{1/2} S_0^{-1}; (1314). Recomputed, correct.
2. The matrix of the local term: (1319)-(1321) with prices (Lambda/Z) S^{-1/2}, (Lambda/Z)^{3/2} S^{-1}, (Lambda/Z)^2 S^{-1}; (1320) at fixed S
   costs Z * Z^{1/2} Z^{1/2} (S/Z)^2 * o(1); (1325) 2 * 24 = 48; (1326) is a finiteness statement by positivity. Correct.
3. Factor and sign in (1328); prices Z/R, (Z/R)^{3/2}, Z/R in (1331); (1332)-(1334). Correct.
4. (1491)-(1494): D = W^{1/4} gives W^{-1/8}, the commutator difference costs W^{-3/4}. Correct.
5. (1497)-(1499), lines 26283-26296: the commutator with e^{-iq.y} f and e^{iq.y} g is o(|q|^2), so jets of order >= 2 are absent.
   This is where a possible extra term with more derivatives is killed. It is a statement at a marginal power: O(|q|^2) would not do.
6. Possible extra divergence-free matrix b_ij (the well known ambiguity): excluded because the charge with the affine test y_j is the
   null rotation, whose commutator with A(g) is known exactly. This fixes b_ij pointwise, not only its divergence.
   Cross-check by operator content: an identically conserved addition (d_mu d_nu - eta box)O integrates to zero over s; an addition
   d^rho d^sigma Y_{mu rho nu sigma} with the symmetries of the Weyl tensor needs dim Y >= 3 by unitarity in a conformal ultraviolet theory, so its dimension is >= 5, against (1254).
   (1500)-(1504), Killing field y_j d_s + 2 v d_{y_j}, sign and edge prices recomputed. Correct.
7. (1505), line 26379, and the return to (1490), line 26383. Two independent normalisations agree: g = 1 (translations) and f = y_j (null rotation). Correct.

**(B)** lines 22030-22470, 26975-27198, 27268-27400.
1. (1269), (1270): balanced L' <= M^{-1+delta}; near pairs cost M^{(-1+delta+4 eta)/2} * r^2 M^{2 eta} * r^{-8}; for far pairs
   F = M^{eta/2} D/d^2 >> M^delta when delta < eta/8, final r^{-6} M^{-4 eta + eps}. Uses only (1254)/(1255), the C E^4 shell weight and locality.
2. (1549), lines 27018-27024: normalisation Z^{-3/2} for T_ij, i.e. r^{-3} = Z^{3/2}. Correct.
3. (1551), lines 27044-27052: the vacuum norm D^{-1}(1 + sqrt(B/D)); K > B by graph tails; L > Z^delta rapidly small. Correct, strict power.
4. (1576), lines 27362-27369. Correct.

**(C)** lines 37766-38365, with (1588)-(1610), (1648), (1649), (1837)-(1840), (1888)-(1897), (1943)-(1947).
1. The contact does not depend on the choice of the plateau theta, by (1893) itself: both sides except C(g) are free of theta. Correct.
2. (2159): Q(w) = int d(x)dx/(x+w), int d dx/x = -6 int |q|^2 F^ = 24. (2160): Q(w-i0) = i int_{v>0} dv e^{-iwv} int d(x)e^{-ixv}dx, so the
   representative supported in v >= 0 is Q_+, and Q_+ - Q_- = 2 pi i d(-w). Correct.
3. (2162): at large positive s of the detector (v = 0) the points commute if v_Y >= 0, so Q_+ goes with the positive end, multiplier
   +W(RK)/(iK) in T's convention U(x) = exp(-itH + ix.P); the other end has the opposite sign. Exchanging them would reverse the sign of (2157). Correct.
4. (2163): k^2 T_nn/beta^2 + Theta/3 = -T(N,N) + Theta/3 = -(2/3) * (circle mean of T(l,l)); one-particle normalisation
   <p|T_ll(0)|p'> = 2 h_l^2/(2 pi)^3; hence -4/(3 (2 pi)^3). Correct (also tested numerically).
5. (2168): 2 pi a from the jump, the half line and a^2 of the vacuum leg; a h_l^2 -> bD/4; du/2u -> dx/2x. Total
   2 pi * (-4)/(3 (2 pi)^3) * (1/4) * (1/2) = -1/(6 (2 pi)^2) = -0.0042217160. Correct.
6. (2167): averaged column (3 d_z'^2 - 1)/2 = 1 - 6 s r^2/D^2, times D: r^2 - 5s + 6 s^2/D. Correct.
7. The polynomial part r^2 - 5s and the whole scalar and null part drop because f and G have disjoint supports. Correct.
8. J_0(t|y|) -> 1_{y=0} by dominated convergence; int d dx/x = 24 gives -24/6 = **-4**, and 6 s^2 int g^(r)/(s+r^2) d^2r = h_g. Correct.
9. (1893): (1649), (1895) and the exchange (1604)-(1610) re-derived; tested in three different settings, see (d).

## (c) Own derivations

### (c.A) The factor 2, three ways

*One particle.* K = k, L = (m^2 + p^2)/k, A(g) = k g(y) with y conjugate to p. Then [A(f),[L,A(g)]] = k [f,[p^2,g]] = 2k grad f . grad g.
This is additive over particles, hence holds in Fock space. For spin, the transverse flux T_ni contains in addition eps_ij d_j g times the helicity;
this commutes with f(y) and drops out.

*Null rotation (any theory).* For g = a.y the unitary e^{iA(g)} is a null rotation, under which L -> L + 2 a.P + |a|^2 K exactly. The second-order term is
(1/2)[A,[L,A]] = |a|^2 K. This is (1490) with f = g = a.y and it fixes the coefficient 2 with no freedom.

*Light-front canonical Yang-Mills with fermions (formal, all orders in the coupling; ultraviolet and zero-mode questions ignored).* e^{iA(g)} shifts s -> s + g(y).
Then d_i -> d_i + (d_i g) d_s, F_12 -> F_12 + d_1 g d_s A_2 - d_2 g d_s A_1, Pi = d_s^{-1}(D_i d_s A_i) -> Pi + d_i g d_s A_i. By Lagrange's identity
(a x b)^2 + (a.b)^2 = |a|^2 |b|^2 the second-order term is |grad g|^2 sum_i (d_s A_i)^2 = |grad g|^2 T_nn. For fermions (sigma.grad g)^2 = |grad g|^2.
So e^{iA} L e^{-iA} = L + (linear) + A(|grad g|^2) with no extra operator.

### (c.C) The coefficient -4

*First: T's route recomputed independently* (items 2-8 above), including both sign choices.

*Second: sum rules in a complete finite tower. Locality enters only as crossing symmetry of the on-shell couplings; no light-ray manipulation and no limit Z -> infinity is used.*
Let T = sum_i c_i phi_i + (bilinear part), phi_i massive spin-2 particles of mass^2 s_i, i = 1..N, and let o be a massive spin-2 output of mass^2 s_o.
On the null plane, with x = |q|^2,

    <o|T_nn(q)|j> = sum_B [ sum_i c_i g^B_ij/(s_i + x) + D^B_j(x) ] * (structure B),

where B runs over ALL 11 on-shell cubic structures A^i B^j C^k a^{2-j-k} b^{2-i-k} c^{2-i-j} and D^B_j is polynomial. Impose
(i) crossing (g^B_ij is symmetric, up to the known signs of the structures, under exchange of the legs i and j; this is locality of [T,T]), (ii) conservation (decoupling at k^2 = 0),
(iii) all helicity entries of the reading bounded as q -> infinity (this is |omega(g)| <= sup|g|).
In this model z = (c_j/s_j)|zz>, h z = 6 c_j s_j G_j with G_j = int g^(q)/(s_j+q^2) d^2q. For finitely many masses the filter h_eps of (1892) tends to 24 on each of them,
so C(g)_o = 24 sum_j c_j omega(g)_{oz,jz}. Partial fractions turn (2157) into the sum rule

    sum_j c_j R_ij = - s_i P_oi      for every i,

R_ij = residue at x = -s_i of the zz,zz entry (o,j) divided by c_i, P = its limit at q -> infinity. Solving (i)-(iii) in exact rational arithmetic, this sum rule holds on the WHOLE
solution space, with P != 0 on almost all of it. In general it holds only after summing over j; it is not a term-by-term identity, so it is a real check of the
"unitarity sum plus crossing" mechanism and not of a kinematic factor. For the couplings built from field strengths it holds pair by pair:
N(-s_i; s_o, s_j) = -(kappa/4) s_i lim N^T/q^2 with kappa = 4.

*Third: finite Z.* The proof really gives a formula at finite Z, before the limit:
L_z omega(g) s Q(s/Z) z = -(1/6) int (dx/x) d(x) L_z omega(J_0(sqrt(Zx)|y|)) h_g z. This was compared with a direct evaluation of the left side in a free theory (d.C2). The factor
-1/6 is confirmed, and int d dx/x = 24 then gives -4.

*Fourth: the same method for a conserved current,* where a theory with unit charge and P != 0 exists; see (d.C5).

## (d) Tests with numbers

### (d.A) refJ_A.py, refJ_A.out
Random momenta, exact spinor and polarisation sums; "reading" = T_nn between one-particle states divided by 2K, which must be K times the unit matrix.

| Theory | max \|T_nn/2K - K 1\| | defect of (1505) | defect of (1490) |
|---|---|---|---|
| scalar, m = 0.7 | 1.1e-15 | 5.6e-15 | 2.4e-14 |
| Dirac, m = 0.7 | 1.3e-15 | 9.1e-15 | 2.5e-14 |
| Maxwell | 2.0e-15 | 1.4e-14 | 2.0e-14 |
| Proca, m = 0.7 | 9.1e-15 | 1.5e-14 | 1.3e-13 |

*Negative control.* T + c box T has the same charges but violates (1490): left side -0.255114, right side -0.250536. So (1490) does not follow from the charges alone;
the ultraviolet hypothesis (1254) is essential, and it enters exactly at (1491) and (1498).
*Not uniform in N.* The planar (N = infinity) bulk reading F_f = (2/pi) int f z^4/(z^2+|y-X|^2)^3 violates the equality on one-particle states (|grad F|^2 = 0.970 against 1.610).
The deficit has a fixed sign: the missing part is the positive contribution of intermediate states that become heavy or decouple as N -> infinity. For T this matters only if a constant in the
approach to (1490) is claimed uniform in N. The inequality "<=" survives the limit.

*Literature.* Cordova-Shao, arXiv:1810.05706, (3.16)-(3.24): ansatz [N_A,E] = i delta L_A + i d_B delta L_AB; Ward identity L_A = -d_A E; d_A E = d_B L_AB; L_AB = delta_AB E + L^_AB with d_B L^_AB = 0; L^ is dropped by their
"closure" assumption (the operator is the integral of a local operator). Result: [N_A(x1),E(x2)] = -i delta d_A E + i d_A delta E. Smearing gives [N_A(f),E(g)] = i E(f d_A g), which is exactly (1505), and with conservation (1490), with factor 2 and
no contact term. T does not need the closure assumption: it replaces it by the null-rotation charge, and the twist gap by (1498). Casini-Teste-Torroba, arXiv:1703.10656, agrees (algebra of null-plane modular Hamiltonians). Besken-de Boer-Mathys,
arXiv:2012.15724, and Belin-Hofman-Mathys-Walters, arXiv:2011.13862, find failures only for light-ray operators with extra weights in s or with light scalars; in the double commutator (1490) such scalars enter as int ds d_s(...) = 0. The free scalar, which has phi^2 with
Delta = 2, obeys (1490) exactly.

### (d.B) refJ_B.c, refJ_B_c.out (and refJ_B.py)
Two-particle states of the free massless theories, direct integration, Z = 10^3 ... 10^9, local exponent c_1:

| Preparation | value at Z = 10^9 | local exponents |
|---|---|---|
| trace type | 3.863e-9 | 0.960, 0.993, 0.9992, 0.9999, 1.0000, 1.0000 |
| Maxwell T_ij | 2.898e-8 | 0.929, 0.989, 0.9987, 0.9999, 1.0000, 1.0000 |
| Dirac type | 1.202e-15 | 1.80, 1.95, 1.992, 1.999, 2.000, 2.000 |
| scalar T_12 | 3.909e-21 | 2.41, 2.68, 2.80, 2.86, 2.90, 2.92 (to 3, up to logarithms) |

So the exponent is strictly positive in all free theories, c_1 >= 1. Mechanism: a particle can be outside at fixed distance only if it carries a momentum fraction x ~ 1/Z; then c_1 = 1 + beta where |amplitude|^2 ~ x^beta.
*Interacting conformal theory in the ultraviolet.* The left side is a one-detector quantity in a state created by T, so it is fixed by <TTT>, which in d = 4 is a combination of the scalar, Dirac and Maxwell structures. Hence again c_1 >= 1. The one-point energy
distribution has no small-angle singularity. Singularities of the two-point energy correlator at small angle concern only line 3 of (1576), the bound on ||A'(g) Psi_Z||, where my power count (an estimate, not a proof) gives Z^2 * Z^{-3-gamma/2} -> 0.
So line 2 holds in a CFT also when the energy-energy correlator is singular at small angle.

### (d.C)
**C1. Free massive improved scalar, all of (1893)/(2158) with d_z != 0** (refJ_C1.out). Two-particle states, unit charge, continuum, P = 0, so C(g) = 0.
Here z = 2(1/2-x)^2 - 1/6 + 2 mu^2/(3s) and d_z = (2 mu^2/3) X K_0(mu rho)/(2 pi). At 10 pairs (mu, s_o) both sides agree to relative 4e-11 or better, mostly 1e-15; for example (0.5, 1.6): 4.7421164605e-3 = 4.7421164605e-3;
(1.0, 12): 1.3549862875e-2 = 1.3549862875e-2. Leaving out d_z would give a defect of 21% to 141%. A least-squares fit that does not assume the coefficients returns
4.000000, 1 (normalisation), 1.000000, -1.333333 on the left and 24.000000, 24.000000, 48.000000 on the right, as in (2158).

**C2. The contact formula at finite Z in the free conformal scalar** (refJ_C2.out). Ratio direct/formula(-1/6) for Z = 10^2, 10^3, 10^4, 10^5:
s_o = 0.25: 0.98961, 1.00112, 1.00009, 0.99996; s_o = 1: 0.96107, 1.00465, 1.00053, 1.00000; s_o = 4: 0.87626, 1.01890, 1.00229, 1.00018.
Leading asymptotics: Z * direct -> -1.636 at Z = 10^5 against -(1/27) int h_g ds = -1.64039. A wrong sign or a factor 2 would be seen at once.

**C3. Finite-dimensional models with P != 0** (exact rational arithmetic; refJ_toy*.py, refJ_tower*.py).
* Field-strength couplings, single pairs (refJ_toy2.out), C(g) against -4 P h z: G1 (8/5,2,9/5): 114/5 = 114/5; G2 (8/3,3,9): 318 = 318; G2t (2,1/2,4/5): 656/75 = 656/75; G3 (4/3,8,1/2): 17/2 = 17/2; G4 (4/5,5,2/5): -248/15 = -248/15.
  Bounded combinations: 28, -112/3, 704/9, 128, 0, -176/9 on both sides. kappa = 4 in every case, and the complete trace identity (1893) holds exactly in all six bounded cases.
* All 11 structures (refJ_tower.out, refJ_tower2.out): the solution space of (i)-(iii) has dimension 1, 8, 26, 55 for N = 1, 2, 3, 4; P != 0 on 0, 8, 26, 55 basis vectors; (2157) violated by **0**; the only value of kappa that occurs is 4.
  The pairwise version of the identity is violated by 0, 14, 38 basis vectors for N = 2, 3, 4, so the sum over intermediate states is really needed. Same result with conservation imposed exactly in d = 4, and with o inside the tower (s_1 = s_o).
* Negative controls (N = 3): without crossing on the diagonal (2157) is violated by 6 of 31 basis vectors; with only the zz,zz entry bounded by 79 of 87; without conservation by 43 of 43. So the model can detect a wrong coefficient.
* refJ_tower3.out: the exchange identity behind (1893) holds pair by pair for every coupling (38, 90, 164 non-trivial instances, 0 violated). Centring, (1895), (1893), (2158), (2157): 0 violated in every variant.
  If one also requires that helicity-flip entries vanish at infinity (true for a measure omega, since P is rotation invariant), then (2148), the mixed contact (2173) and (1521) also hold with 0 violations; without that requirement (2148) and (2173) fail, as they should.

**C4. Kinematics of the crossed frame at random momenta** (refJ_C3.out): frame N, E: 9e-13; algebra of (2163): 1.4e-12; (2164): 7e-10; h_l: 1e-13; outgoing coordinates of (2166): 9e-14; incoming, as printed: 1.22, corrected: 6e-11; (2167): 6e-15.

**C5. Spin-one analogue, with unit charge AND P != 0 in one model** (refJ_spin1.py, refJ_spin1.out). For a conserved current J^a_mu I repeated the whole argument of CCCXXIV.
Differences: the symbol is J_n/beta = +J(N)/t = (1/t) * (circle mean of J(l)); the vacuum leg gives a instead of a^2; the one-particle normalisation is 2 h_l/(2 pi)^3; the averaged
incoming coordinate is d_z' = 1 - 2s/D. Result, with z^b = J^b_n Omega/K:

    lim L_z omega^a(g) Q(s/Z) z^b = - Q(0) L_z P^b [ s int g^(q)/(s+q^2) d^2q ] z^a .

* *Custodial SU(2) Higgs model at leading order* (a unitary gauge theory; J^a = c W^a in unitary gauge, all W masses equal, Yang-Mills vertex). Exact evaluation of the reading:
  F_LL(x) = 1/2 + s/(2(s+x)) and F_TT(x) = s/(s+x), x = |q|^2. So the charge is F_LL(0) = 1, P = F_LL(infinity) = 1/2, and the pole coefficient is +s/2 = +P s.
  The formula predicts exactly +P s (the two flavour indices are exchanged, which gives one more sign). With the opposite sign, or a factor 2, the charge would not be 1.
* *Complete spin-one towers* (all 4 cubic structures, exact fractions, N = 1..4, both flavour symmetries, o inside or outside the tower): the formula is violated by 0 basis vectors in all 16 cases;
  2, 3, 4, 5 basis vectors have unit charge and P != 0 at the same time. Negative controls (N = 3): without crossing 6 of 19 violate it, with only the zz,zz entry bounded 8 of 31, without conservation 20 of 21.

So the mechanism "commute through two representatives, large-t limit picks the atom P" gives the right sign and factor also when charge and atom are both present.

*Limits of these models.* A finite spin-two tower has zero total charge (F(0) = 0) and no positivity. For spin two, unit charge and continuum are covered by C1 and C2, where P = 0. Since (2157) is linear in the reading omega for fixed columns, adding a tower solution
with P != 0 to a solution with unit charge keeps it true. I have no single unitary quantum field theory with P h z != 0 for the stress tensor itself (Lagrangian theories with spins <= 1 have P h z = 0); C5 supplies such a theory for a current.

## (e) What I could not check

1. The hypotheses listed at the top, in particular (1254) and (1249). Everything here is conditional on them. (A) is false without a statement of the strength of (1254) (negative control in d.A).
2. The proofs of (863)-(865), (941), (942), (954), and (1228), line 21646; (1882)-(1887), lines 32640-32780, read only in part. ((1347), line 23616, was re-derived: weight K^4/(2K), M(a) <= C a^2.)
3. (1582)-(1586), lines 27460-27506, were read only where (1490) and (1576) are used.
4. Everything after (2171), except how it uses the three results. I did not check the mass-gap criterion itself.
5. The October input files (`O/...`) and the Lean files. By T's own words the Lean files check only scalar arithmetic, not the analytic steps.
6. No unitary quantum field theory with P h z != 0 for the stress tensor is known to me. For spin two the case P != 0 was tested in the crossing-symmetric towers of (d.C3); the method was tested in a unitary theory only for a current (d.C5).

## (f) The weakest steps

**(A)**
1. (1498), line 26289: needs little-oh at a marginal power. It rests on (1326), (1491) and on (1308), (1492) uniformly in the modulation q. All of it rests on (1254) and on (1269), (1270).
2. (1502)-(1504), lines 26345-26363: replacement of the affine test y_j (an exact symmetry) by compactly supported charges; edge terms must vanish.
3. The equality is not uniform in N. If a later argument takes N -> infinity first, only the inequality survives.

**(B)**
1. The middle bound (1549), line 27024, imported from (1269), line 22364. It is a twist-gap type statement derived from (1254) and locality. The value of gamma is not explicit.
2. The display (1551) hides the strict power that (1576) needs (correction above).

**(C)**
1. (2162), line 38022: an identity between pairings with errors beyond all powers of Z, proved by trimming Schwartz tails on growing shells. The assignment Q_+ <-> positive end decides the sign. Checked by hand and by C2.
2. (2163), line 38069: null directions that depend on both momenta, used under the integral as an operator pairing. Checked by hand and by C4 and C2.
3. (2168), line 38152: uniform removal of the cutoffs at small incoming mass and small D. It works because the bounded coordinates in (2166) have no 1/D singularity and because no derivative in the incoming mass is taken.
4. (1604)-(1610), lines 27778-27903, behind (1893): the exchange fixes the entries only up to polynomials, which are removed by the hole of g at zero and by (1895).
5. The limit t -> infinity (line 38180) is a dominated-convergence step (bounded probability readings, integrable weight |d(x)|dx/x). For spin two I could not test it with unit charge and P != 0 in one model; for spin one it was tested (d.C5).

## Files

Run with `python3 -I <file>` in `work/referee/`; the saved output has the same name with `.out`.
* (A): `refJ_A.py`. (B): `refJ_B.c` (binary `refJ_B_bin`, output `refJ_B_c.out`), `refJ_B.py`.
* (C): `refJ_C1.py` (massive free scalar, (1893)/(2158)), `refJ_C2.py` (finite-Z contact), `refJ_C3.py` (kinematics), `refJ_toy.py`, `refJ_toy2.py`, `refJ_toy3.py` (field-strength towers),
  `refJ_tower.py N dmax`, `refJ_tower2.py`, `refJ_tower3.py` (complete towers), `refJ_spin1.py` (spin one), `refJ_threshold.py` (threshold on the coefficient).
* Literature sources (read only): `refJ_lit_1810.05706/`, `refJ_lit_1703.10656/`, `refJ_lit_2011.13862/`, `refJ_lit_2012.15724/`.

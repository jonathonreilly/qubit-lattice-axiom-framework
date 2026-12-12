# FINISH row 2234: signed last-unit pressure at finite sewing (Opus lane)

Status: started 2026-12-05. Notes are added as the work proceeds.

Sources read in full (record clone ~/ym4d-lead/clone at 33f1229d73a4, read-only):
library/cmte-collars-astra62.md (row 2199), library/cmte-twobox-astra62.md (row 2211),
library/cmte-negpos-astra62.md (row 2213), library/cmte-contraction-opus.md (row 2206),
library/cmte-pressure-opus.md (row 2214). Line numbers below refer to those files at that revision.

Plan: (1) derive the q=2 allowances; (2) derive the SU(2) Haar integration-by-parts
(Schwinger-Dyson) identity for a marked loop, with repeated passages, under the sewn and the
reached laws; (3) subtract the two periodic identities for the exterior square of (21) and find
the first term that reads the periods; (4) independent contraction of (21); (5) finite u,v;
(6) pressure ledger; (7) tests; (8) Lean and numerical guides.

## Answer in brief

No. The Haar integration-by-parts (Schwinger-Dyson, SD) identity for the marked exterior square
is exact at every coupling and every sewing strength. Subtracting the two periodic identities
gives a relation among two-volume differences of the **same kind**: no term reads the periods
before about N/4 deformation steps, and every step multiplies by s/3 per term. At the late
couplings s in [b-1,b] the subtracted identity is therefore an identity priced by unknown
two-box differences, the case the brief excludes. The decisive term after an exact rearrangement
is the period difference of a connected loop-plaquette covariance (equation (S4)). Following the
square-pair group of (21) to full sewing, its weight becomes exponentially small in w^3 (given the
cited chessboard bound), so the first cyclic response is cheap at full strength, but it is not
where the signed last-unit cost lives. The remainder, all multi-cycle configurations, is unpriced.

## 1. Allowances at q = 2 (PROVED, constants kernel-checked in section 8)

Use the collars geometry (collars lines 11-20) unchanged: even N >= 32, w = floor(N/8),
k_i = 2iw+1, M_i = 24(k_i-1)k_i^2. The geometry uses only the short torus, so q = 2 changes
only the pressure factor:

    H = 6(2N)^4 = 96 N^4,   Phi_2(N,b) = H * int_0^b delta_s(1,1) ds   (collars (3) and line 38).

Phi_2 >= 0 always (p = F/vol is nonincreasing in each period; pressure-opus lines 43-46).
Target Phi_2 <= 1/100 (contraction-opus section 6). Trial split:

| Piece | Allowance |
|---|---|
| Earlier integral H int_0^{b-1} delta ds | 7/800 (exactly 1/100 - D_J) |
| Last unit D_J = H int_J delta_s(1,1) ds, J = [b-1,b] | A = 1/800 |
| Weak sewing strips D_S, collars (10)-(11) | A/4 = 1/3200 |
| Occupation tail D_T, collars (12)-(13) | A/4 = 1/3200 |
| Negative star D_-, collars (15)-(18) | A/4 = 1/3200 |
| Remainder D_<(X_rem), collars (19) | A/4 = 1/3200 (exact remaining allowance A - D_- - D_S - D_T) |

**Strips.** Put eta = A/(96H) = 1/(7372800 N^4) and e_i = min(1, (1/(6b))(eta/(2M_i 7^3))^{1/4}).
Then a_i(e_i) <= eta for s in J (collars (8)), and |D_S| <= 8H(2 eta + eta^2) = A/6 + (A/12) eta
<= A/4, since eta <= 1. **Tail.** Put eps = A/(128H) = 1/(9830400 N^4) and
m = ceil((2b + log((M_1+M_2)/eps))/log 2). Then P(T) <= eps and |D_T| <= 32 H eps = A/4
(collars (12)-(13), same proof). **Star.** The single-star cost obeys |D_-| <= H I_1(b), and
log(H I_1(b_j))/(K_j log L) -> 4 - 2h*11/(3 pi^2) < 0 for h = 23/4. This limit does not depend
on q (H ~ N^4 ~ L^{4K_j} at fixed n_0), so D_- = o(1) on the fixed physical sides (collars lines
180, its Lean `star_margin`). Uniform late form of (18) at q = 2: with H_32 = 6*64^4 and
A' = log(3200 H_32) = 26.50 (float, guide), every b >= 1 + (A'+4)/(2h) works for every even
N >= 32. Exactly: (27/10)^27 >= 3200 H_32 and e >= 65/24 >= 27/10 give A' <= 27, and
2h(15/4 - 1) = 253/8 >= 31, so **b >= 15/4 suffices** for H I_{r_max}(b) <= 1/3200.
**Full-observable ceiling (23) at q = 2.** It needs 96 N^4 E(b) <= 1/800. Since E(b) >= 1/b for
b >= 2 (C > 1), this forces N^4 <= b/76800, so N < 32 for all b < 8*10^10. It certifies nothing
on the collar geometry at any realistic b. PROVED (elementary).

Proved pieces together: |D_- + D_S + D_T| <= 3/3200 once b >= 15/4 (star by (18)) on every even
N >= 32. The exact remaining allowance for D_<(X_rem) is 1/800 - D_- - D_S - D_T >= 1/3200.

## 2. The SU(2) integration-by-parts identity (PROVED; numerical guide in section 8)

**Setting.** Any finite set of links with product Haar probability and weight exp(sum_f s_f p_f),
s_f >= 0 per face (this covers the homogeneous torus, the sewn torus with s_f in {s, su, sv}, the
isolated exterior E_V with the faces of C_2 removed, and the isolated inner laws). For a closed
walk C write p(C) = Re tr(U_C)/2; p(W^{-1}) = p(W) in SU(2).

**Lemma S1 (single passage).** Let link l occur exactly once in C, and write U_C = U A with U = U_l
(cyclically). For each face f containing l write p_f = tr(U V_f)/2 (reorient f if needed). Let
C^(f) be C with l replaced by the three-link staple of f, i.e. U_{C^(f)} = A V_f^{-1}. Then

    3 <p(C)> = sum_{f ∋ l} s_f [ <p(C^(f))> - <p(C) p_f> ].                         (S1)

Proof. Left-invariant fields L_a, X_a = i sigma_a/2. Haar invariance gives
int L_a(L_a F e^S) dU = 0, so <sum_a L_a L_a F> = -<sum_a L_a F L_a S>. For F = tr(UA)/2,
sum_a L_a L_a F = (sum_a X_a^2) acting = -(3/4) F (Casimir, kernel-checked). Fierz (kernel-
checked) gives sum_a tr(X_a M) tr(X_a M') = -(1/4)(2 tr(MM') - tr M tr M'). The SU(2) identity
tr M tr M' = tr(MM') + tr(MM'^{-1}) (Cayley-Hamilton: M' + M'^{-1} = (tr M') 1) turns the bracket
into tr(MM') - tr(MM'^{-1}). With M = UA, M' = UV_f, tr(MM'^{-1}) = tr(A V_f^{-1}) and
tr(MM') = tr(UAUV_f) = 4 p(C) p_f - 2 p(C^(f)). Collecting: (3/4)<p(C)> = (1/4) sum_f s_f
<p(C^(f)) - p(C) p_f>. QED. Check: for C = f alone and one face, (S1) reads 3E t = s E(1-t^2)
for the density e^{st} sqrt(1-t^2), which is integration by parts of (1-t^2)^{3/2}.

**Lemma S2 (repeated passages).** If C = U A U B (two passages, same direction):

    2<p(C)> + <p(A B^{-1})> = (1/4) sum_f s_f sum_{o=1,2} [ <p(C^(f)_o)> - <p(C) p_f> ],   (S2)

with C^(f)_1 = A U B V_f^{-1} and C^(f)_2 = B U A V_f^{-1} (one passage deformed). If
C = U A U^{-1} B (a return in the opposite direction), sum_a L_a L_a p(C) = -2p(C) + 2p(A)p(B):
the retraced loop splits into the two sub-loops. For a backtrack (A = 1) both sides vanish.
Proof: the same computation, using sum_a tr(X_a P X_a Q) = -(1/4)(2 trP trQ - tr(PQ)) from
Fierz, then the trace identity. The three Laplacian formulas and (S1)-(S2) were also checked
numerically (section 8, guide).

**Lemma S3 (reached law).** For an exterior loop C and an exterior link l under the reached law
lambda_V of collars (4), the identity is (S1) for the full sewn torus law at (u,v): the faces of
C_2 at l enter with coupling s v, and their deformed loops C^(f) pass through an inner link of
D_2. Proof: lambda_V is the exterior marginal of the sewn torus law (collars (4)-(5), Fubini), and
L_a log Z(xi) = s v sum_{f in C_2, f ∋ l} E_xi[L_a p_f]; the conditional mean commutes with the
xi-measurable factor L_a p(C). So at finite sewing the exterior identity does not close on
exterior loops: the "tilt by the entire inner partition function" appears exactly as these sv-terms.
At v = 0 they vanish and (S1) holds inside E_V with the faces of C_2 absent.

## 3. Subtracting the two periodic identities for the exterior square

**Reduction of the square (PROVED).** For a decorated square c in L_2 with edges e_i and chosen
outward normals n_i, T_c = prod_i r(v_i,n_i) t_i r(v_{i+1},n_i)^{-1}. If n_i = n_{i+1} the two
radial links at v_{i+1} cancel. All 12 links of T_c are otherwise distinct (two outer tangential
links coincide only if v_i - v_{j+1} = n_j - n_i for opposite edges, impossible since the left
side is a unit tangential vector). In E_V the radial link r(v,n) at a boundary vertex v has
exactly |N(v)| - 1 faces, all in planes of two outward normals at v; here N(v) is the set of
outward normals at v. Indeed a face in plane (n,e) with v+e or v-e in Q_2 contains an inner edge
and lies in C_2. Consequences: (i) on facet vertices (|N(v)| = 1) radial links are free Haar links
of E_V; (ii) flat squares reduce to the translated square, p(T_c) = p(S_c) (collars line 239);
(iii) at a corner (n_i != n_{i+1}) the face f_c = (v, v+n_{i+1}, v+n_i+n_{i+1}, v+n_i) is exterior,
and (S1) at r(v,n_{i+1}) through f_c deforms T_c into the loop T_c^cut that cuts the corner and
avoids the hole vertex v: the incoming radial link and the new staple's radial link backtrack.

**Subtracted identity (PROVED).** Write Delta g = E_N g - E_{2N} g for the isolated holed tori.
For any exterior loop C and link l of C passed once,

    3 Delta p(C) = s sum_{f ∋ l, f not in C_2} [ Delta p(C^(f)) - Delta (p(C) p_f) ].     (S3)

Using Delta(<a><b>) = Delta a <b>_N + <a>_{2N} Delta b, this rearranges exactly to

    (3 + s sum_f <p_f>_N) Delta p(C)
        = s sum_f [ Delta p(C^(f)) - <p(C)>_{2N} Delta p_f - Delta Cov_E(p(C), p_f) ].   (S4)

At a corner vertex with |N(v)| = 2 the sum has the single face f_c, and (S4) reads
Delta p(T_c) = [s/(3 + s<p_{f_c}>_N)] [Delta p(T_c^cut) - <p(T_c)>_{2N} Delta p_{f_c}
- Delta Cov_E(p(T_c), p_{f_c})]. For a translated flat square at radius 2w+1, each link has 5
exterior faces (its inward face lies in C_2).

**Substituted coefficient (PROVED).** Inserting (S3) for T_c into (21):

    [u^4 v^4] delta_s^O = (s^9/12288) sum_{a,c} Cov_I(O,p(U_a)) Cov_A(p(T_a),p(U_c))
                          * sum_{f ∋ l_c} [ Delta p(T_c^(f)) - Delta(p(T_c) p_f) ],

with l_c any once-passed link of T_c. This is exact, but every factor on the right is again an
unknown period difference.

**When does a term read the periods? (PROVED.)** Every term produced by (S1)-(S2) adds at most
one plaquette adjacent to the current support or removes links. So after k iterations every loop
in every product lies within sup-distance 2w+1+k of the origin in the centred chart. A term can
differ geometrically between the two tori only if it uses a wrap link of the N-torus, which needs
a vertex at sup-distance N/2 - 1. Hence the first k iterations, for k <= N/2 - 2w - 2 (>= N/4 - 2),
produce only objects embedded identically in both holed tori. No term "reads the periods" before
depth N/4 - 2. Its coefficient at that depth is a product of at least N/4 - 2 factors s_f/3 (or
1/2, 1/4 from (S2)), with up to 2*5 terms per step.

**Why this makes no progress at the calibrated coupling (PROVED structure, ARGUED size).**
(a) Each Delta of an identically embedded object is in general nonzero: the two torus laws differ
globally. So (S3) is a homogeneous linear relation among unknown differences. The only
inhomogeneity is the period-reading terms at depth >= N/4 - 2. (b) The l^1 mass of the
coefficients per step is 2 n_f s/3 >= 1 once s >= 3/(2 n_f) (n_f <= 6 exterior faces), so the
Neumann series converges only at strong coupling. This matches the cited strong-coupling theory
of loop equations (Chatterjee, Commun. Math. Phys. 366 (2019) 203-268, arXiv:1502.07719,
large-N SO(N); finite-N master loop equation for SU(N) in Shen-Smith-Zhu arXiv:2202.00880;
bibliographic data confirmed by web search, contents not re-read here). On J,
s >= b-1 -> infinity. (c) In the rearranged form (S4) the self-weights
w_f = s/(3 + s sum_g <p_g>_N) satisfy sum_f w_f >= n_f s/(3 + n_f s) -> 1. The loop-difference terms
carry l^1 weight sum_f w_f (1 + <p(C)>_{2N}), about 2 at weak coupling. (S4) is a lattice
averaging (Laplace-type) relation with no mass term. The only nonlinear, possibly decay-producing
term is Delta Cov_E(p(C), p_f), the two-volume difference of a connected loop-plaquette
covariance: an identity priced by the unknown two-box covariance itself. (d) Locality
(PROVED): the identities (S1)-(S2) at links of a region R with loops in R hold for every
probability measure whose conditional law on R given the outside is Wilson, in particular for the
conditional laws at any two fixed exterior pins. A bound derived from them and |p| <= 1 alone is
therefore also a bound on the worst-pin oscillation of the observable. That oscillation is the
quantity row 2199 (line 9, citing gap-exit-check lines 322-351) separates from the two periodic
averages. ARGUED size: for O(1) non-flat pins at distance ~w the classical minimiser has
curvature ~w^-2 at the centre, so the oscillation of p_x is ~w^-4. In pressure units that is
H w^-4 = 96*8^4 ~ 3.9*10^5, against 1/3200.

## 4. Independent contraction of (21) at the closed cuts (PROVED; MC guide)

Route by characters instead of matrix units. For face i of a square on cut j, with gauge g_i at
the inner boundary vertices, p_i = tr(g_i U_i g_{i+1}^{-1} T_i^{-1})/2. Use
int tr(A g^{-1}) tr(g B) dg = tr(AB)/2 three times (vertices 2,3,4), then
int tr(g P g^{-1} Q) dg = tr P tr Q/2 at vertex 1:

    int prod_{i=1}^4 p_i dg = 2^-4 * 2^-3 * 2^-1 * tr(U_1U_2U_3U_4) tr((T_1T_2T_3T_4)^{-1})
                            = 2^-6 p(U_square) p(T_square).

The u^4 Taylor coefficient of the normalised, isolated-centred cut factor is s^4 times the sum
over the 4! orderings divided by 4!, so s^4 2^-6 per decorated square and s^8/4096 for two cuts.
This agrees with (21). A Monte Carlo over four Haar rotations (10^7 samples, guide) gives
0.007741 +- 0.000022 against the predicted 0.007736. The SD route of section 3 reproduces the
same prefactor and multiplies it by s/3 times differences of the same type. The two
derivations agree, and the SD form adds no estimate.

## 5. Following the square-pair group to full sewing

**Taylor route cannot reach u = 1 (PROVED for a toy, ARGUED in general).** For M independent
Haar faces in a cut with X = p_1, m(u) = I_2(su)/I_1(su). I_1(iy) = i J_1(y), and J_1(3) > 0 >
J_1(4) (alternating series with decreasing terms; partial sums kernel-checked). So I_1 has a
zero at z_0 = i y_0, y_0 in (3,4). There I_2(z_0) = -J_2(y_0) = J_0(y_0), which is nonzero, since
J_0(y_0) = J_1(y_0) = 0 would force J_1'(y_0) = 0, a double zero of a solution of a second-order
linear ODE at y_0 != 0. So m has a pole at |u| = y_0/s < 4/s: for s >= 4 the Taylor series at the
closed cut diverges at u = 1, whatever M is. (Float guide: the radius is j_{1,1}/s = 3.8317/s.)
A single Taylor coefficient, or any finite truncation, does not follow to full sewing at late s.
The integral form collars (3) and the positive mark expansion collars (6) do.

**The group in the mark expansion (PROVED).** Call Sq_i the event that the occupied graph on cut
i has cyclomatic number exactly one. Its cycle is then a unit square (girth four; collars line
212). A graph with cyclomatic number >= 2 on this grid needs >= 7 edges, so every configuration
with cyclomatic number >= 2 contributes at order >= 7 in that cut's multiplier. With the forest
erasures of collars (7), the [u^4 v^4] coefficient comes entirely from Sq_1 and Sq_2. Define the
group contribution Gr(u,v) as the part of collars (5),(7) with every cycle indicator restricted
to Sq_1, Sq_2. Every term of it carries 1_{Sq_2} and |G| <= 4. At u = v = 1 the reached law
integrated over xi is the marked torus law, so

    |Gr(1,1)| <= 4 [ P_N(Sq_2) + P_{2N}(Sq_2) ].                                           (G1)

**Weight of the group at full sewing (PROVED, conditional on the CITED chessboard bound
negpos lines 158-160 (11), second clause, which its author proved by hand and which has no
recorded independent check).** Boundary graph of cut i: k = k_i, E_i = 4(k-1)(k^3-(k-2)^3)
edges, V_i = k^4-(k-2)^4 vertices, and E_i - V_i = 16(k-1)^3 and E_i <= 25(k-1)^3 for k >= 4
(polynomial identities; finite replay kernel-checked). Cyclomatic number <= 1 forces at most V_i
occupied edges, so at least 16(k-1)^3 edges are unoccupied. Pick one crossing face per edge (the
faces are distinct). The event is in a union over at most 2^{E_i} sets S of 16(k-1)^3 faces, all
with zero marks. At most six faces share a carrier cell, so
P(S empty) <= d_0(s)^{|S|/6}, with d_0(s) = v_0^{-4} exp[-s(1/2-6 eps)] from negpos (11). Hence,
in either torus at full sewing,

    P(Sq_i) <= (2^25 d_0(s)^{8/3})^{(k_i-1)^3} <= 2^{-(5/3)(2iw)^3}  when d_0(s) <= 2^-10.  (G2)

Along the witnesses s >= b-1 -> infinity, so d_0 <= 2^-10 eventually. Then
H int_J |Gr(1,1)| ds <= 8*96 N^4 2^{-(40/3) w^3} = o(1).

**Reading.** At closed cuts the group is everything (the first allowed coefficient is the
square pair). At full sewing it carries weight <= 2^{-(40/3)w^3}, and its price is negligible.
The signed full-strength response lives in configurations with cyclomatic number >= 16(k-1)^3 on
each cut. This is the low-spin, correlated-cycle remainder the brief names. Its normalisation
is the untruncated torus law. No estimate of it is obtained here. Between the corners
(0 < u,v < 1) the sewn law is not a torus law, so (G2) does not apply there. Only collars (8)-(9),
which saturate at late s, are available.

## 6. Pressure ledger at q = 2 (units of Phi_2; allowance in the last column)

| Item | Bound obtained | Allowance | Status |
|---|---|---|---|
| Single coefficient [u^4 v^4], as a price: H sup_J |coef| | <= 96N^4 * 944784 w^6 b^8 (|Cov| <= 1, |Delta E| <= 2, |L_i| <= 81 P_i). The SD substitution gives no better bound. | none meaningful (not a summand at (1,1); section 5 toy) | PROVED bound, useless size |
| Same group of terms at full sewing, Gr(1,1) integrated on J | <= 768 N^4 2^{-(40/3)w^3} | part of D_< | PROVED given cited chessboard |
| Scale gain repeatable under the reached law | none found. (S3)-(S4) give a Laplace-type relation with weights summing to about 1 and an unpriced connected term. | - | negative (structure PROVED, size ARGUED) |
| Strips + tail + star | <= 3/3200 for b >= 15/4, every even N >= 32 | 3/3200 | PROVED |
| Remainder D_<(X_rem), full last unit | only the norm bound 2H = 192 N^4 | 1/3200 | OPEN |
| Full last unit D_J | not bounded below 192 N^4; (23) certifies nothing for N >= 32 at b < 8*10^10 | 1/800 | OPEN |
| Earlier integral H int_0^{b-1} | initial interval collars (24): o(1); the rest unpriced | 7/800 - signed initial debit | OPEN |

No collar beyond D_2 was used, so no new boundary law was needed. Lemma S3 records the reached
law's identity if D_3 is added: the faces of C_3 enter at s z, as in collars (22).

## 7. Tests of the SD mechanism

- **Two-stiffness coexistence weight (W, rows 1953/1958).** For any class weight W per face,
  the same proof gives 3<p(C)> = sum_f <w'(p_f)[p(C^(f)) - p(C)p_f]> with w' = (log W)'. For
  Wilson w' = s is constant, so the identities close linearly on loop products. For W, w' varies
  by the factor R >= 2^512 across the crossover (negpos line 240: (log W)'' >= y^2/16 there), so the
  system does not close on loops. Any implication that uses closure with a constant coefficient
  therefore excludes W. PROVED (one-line computation). This escape costs nothing but buys nothing:
- **Massless compact U(1).** The U(1) Wilson action gives the same closed form,
  <W(C)> = (beta/2) sum_f [<W(C f^-1)> - <W(C f)>], with the same Laplace-type structure. So
  closure plus (S4) cannot imply a gap without a further non-Abelian input. The candidate is the
  connected term Delta Cov(p(C), p_f), which is absent in the U(1) trace algebra (no -p(C)p_f
  split). ARGUED.
- **Spectator.** A decoupled factor leaves all Wilson identities and every Delta unchanged. The
  identity Phi_2 = H int Delta holds for the pure Wilson Z used here, so the implication from
  Delta to Phi_2 is exact. PROVED.
- **Circularity.** (S3) iterated is a relation among unknown period differences; see
  section 3 (a)-(d).

## 8. Verification

**Lean (CHECKED by the author, Mac mini kernel).** File
`cmteg-signedpressure-opus/R2234.lean` (copy at "/Volumes/SANDISK SSD/lean-replay/r2234"),
SHA-256 dd65cf51d1f2b5ea84602a069825c3e400c27aa91d7b60056672c5d058b0c96b; Lean 4.36.0, commit
611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, `lean -j1 -M 4000`, Init only, plain `decide`, no
sorry, no native_decide. The run started at 65% free memory and exited 0. Log SHA-256
4af120e35e237f009fb934f19c046d35474681a7af3b90bb1ac40f975f143d23. A first version failed with
a recursion-depth error in `cut_graph_replay`. Its range was cut to 4 <= k < 100 with
maxRecDepth 20000. A negative control (`Neg.lean`: the reversed J_1(4) inequality and the reversed
star bound) was rejected by `decide` ("proved that the proposition ... is false", exit 1).
Verbatim `#print axioms` output:

```
'R2234.fierz' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2234.casimir' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2234.q2_constants' does not depend on any axioms
'R2234.contraction_constants' does not depend on any axioms
'R2234.star_threshold' does not depend on any axioms
'R2234.t4_exact' does not depend on any axioms
'R2234.J1_at_4_neg' does not depend on any axioms
'R2234.t3_exact' does not depend on any axioms
'R2234.J1_at_3_pos' does not depend on any axioms
'R2234.cut_graph_replay' does not depend on any axioms
'R2234.chess_count' does not depend on any axioms
```

The two Pauli checks use Int equality on pairs, which brings in the three standard axioms. The
analytic steps (integration by parts, trace identity, character contraction, alternating-series
tails, Bessel zero argument, cyclomatic counting) are hand proofs, not formalised.

**Numerics (guide only, never a proof step).** `cmteg-signedpressure-opus/sdcheck.py` ->
`sdcheck.out`; nice, one BLAS thread. Haar quadrature on S^3 (48x32x64 nodes): (S1) and (S2)
agree to 10 digits for three random six-face staple sets with unequal couplings. Finite-difference
Laplacians agree with -3/4 p, -2p(C) - p(AB^-1) and -2p(C) + 2p(A)p(B) to 1e-7. Fierz and the
trace identity hold exactly. The contraction MC is in section 4, and the Taylor radius of I_2/I_1
is 3.8317. No independent reviewer has checked this note. The literature pointers in section 3(b)
were confirmed bibliographically by web search only.

RESULT: PROVED: the q=2 allowances (last unit 1/800; strips, tail and star together at most
3/3200 for b >= 15/4 on every even N >= 32; ceiling (23) empty); the exact SU(2) Haar
integration-by-parts identities (S1)-(S2) for marked loops with repeated passages, and their form
(S3) under the reached law with crossing faces at sv; the corner-cut reduction for the exterior
squares; the rearrangement (S4); the fact that no subtracted term reads the periods before depth
N/4-2; an independent character contraction confirming the prefactor s^8/4096 in (21); a toy
showing that the closed-cut Taylor series diverges at u = 1 for s >= 4; and, conditional on the
cited chessboard bound negpos (11), weight at most 2^{-(40/3)w^3} for the square-pair group at full
sewing. FAILED: the subtracted SD identity does not control the signed sum at s in [b-1,b]. It is
a homogeneous relation among unknown two-volume differences with step weight s/3 and no mass
term, and its only nonlinear term is the period difference of a connected loop-plaquette
covariance. No repeatable scale gain was found. First unproved step: a non-circular signed bound
on the multi-cycle low-spin remainder D_<(X_rem) <= 1/3200 at full sewing on the late fixed
physical sides, equivalently on Delta Cov_E(p(T_c), p_f) summed as in (S4). The earlier
integral beyond collars (24) is also unpriced.

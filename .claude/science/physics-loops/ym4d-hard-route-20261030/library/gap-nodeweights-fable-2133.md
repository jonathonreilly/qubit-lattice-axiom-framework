# FINISH row 2133: exact node weights on the selected-link walk bound (route R2)

Author: Claude Fable 5.2, one session, proof worker. No cross-check by another model. Research-stage text. Nothing here grants status.

Labels: PROVED (hand proof in this note plus an exact integer and rational computation; one author, unchecked), CITED (on file, with row), ARGUED (inference short of proof), GUESSED, GUIDE (floats or short series; proves nothing).

Files: `ym4d-nodeweights-fable/<name>`. Decisive arithmetic: `cert.py` (run with `python3 -I`; integers and `fractions` only). The integer counts come from `bridges.c` (C, 64-bit unsigned integers, no floats) and are checked against the definitions by `brute.py` (Python, a different neighbour routine) and by an exact identity inside `cert.py`. No Lean was written (Section 8).

## 0. Verdict (updated in place)

Status: FINISHED.

- **F1 fails in the flat exterior. PROVED.** In the flat exterior every self-avoiding polygon of the graph G contributes exactly 4 r_1^m, and no node is visited twice, so the exact node weight never acts on these terms. The polygon growth rate of G is at least 4.4522 (certified, Theorem A). The kill value is 1/r(1) = 4.1633. So r(1) times the exact-weight rate is at least 1.0693 at beta = 1.
- **Kill range. PROVED.** For every beta >= 0.931 the flat-exterior rooted sum of these exact terms is unbounded on the family of even rectangular tori with periods >= 6 (Theorem A, with r_1 increasing in beta CITED from row 2130).
- **Largest beta at which the route passes.** It lies in [0.8222, 0.931). The lower end is the relaxed value 5 r_1 = 1 (CITED, rows 2120 and 2128). GUIDE: the self-avoiding walk rate of G is near 4.89, which puts the true ceiling near beta = 0.84. Exact node weights therefore buy about 0.02 in beta over the relaxed node price 1.
- **Constant-flux exterior at t = pi/6. GUIDE only.** The signed sum over self-avoiding walks in the sector that carries row 2130's eigenvalue has ratio 4.265 at length 14, falling slowly. Row 2130's relaxed value is 4.3018. The kill value is 4.1633. So this exterior fails as well on the guide (r(1) times 4.265 = 1.024), by a thin margin, with no proof.
- **Why (plain words).** The growth 5 is not carried by walks that revisit nodes when the exterior is fixed. In four dimensions a walk that never revisits a node loses about 2 percent of the growth rate (4.89 against 5). The exact compact weight only acts at revisited nodes, so it cannot lower the flat-exterior rate below the polygon rate (PROVED: at least 4.4522; the 2 percent figure is a GUIDE).
- F2 was not run (kill rule of the brief).
- Kill kind: **K3** for route R2 in any use that is uniform in the exterior at beta = 1. Binding exterior: flat (t = 0). The yardstick does not move.

## 1. Sources and credits

- CITED. Rows 2116 and 2118 (Codex gpt-6.2-astra), checks 2117 and 2119 (Claude Opus): the graph G, the form chi_k(g_v A_p g_w^(-1) B_p) of a plaquette character once the unselected links are fixed, and the walk bound with node price 1. The four-colouring is by Carbon (agy, row 2016) and Neon (agy, row 2105).
- CITED. Row 2127 (Claude Fable), Lemma W: exact node weights for fundamental strands; the flat exterior is the maximum for labels in {0, 1}. Unchecked by another model. I use only its simplest case (every node of degree two), and I re-derive that case in Section 3.
- CITED. Row 2128 (Claude Fable), route R2 and Lemma L; check 2129 (Codex). Row 2120 (Codex): the relaxed-node series has rate 5.
- CITED. Row 2130 (Codex), check 2132 (Claude Opus): the constant-flux exterior, its phases in the diagonal quaternion plane, the eigenvalue 2 + 4 cos t, and the fact that r_1 increases with beta (its derivative is a variance).
- Ethan Sussman and Levent Alpoge (with Claude and Codex) give the one-bond Bessel spectrum and the abstract Kotecky-Preiss theorem. Balaban's RG papers are not used at this fixed coupling.
- Named from memory as known mathematics, and not used as inputs: bridges and irreducible bridges of self-avoiding walks (Hammersley and Welsh; Kesten), and the equality of the polygon and walk growth rates on Z^d (Hammersley). The proof below is self-contained for G and does not quote them.

## 2. Criteria

Fixed by the brief before any computing (quoted in substance): F1 fails if, in the flat exterior or in the constant-flux exterior at t = pi/6, r(1) times the growth rate of the closed-walk sum with exact node weights is >= 1. If F1 fails: stop, name the binding exterior and the largest passing beta.

Disclosure. I fixed the operational form of the test after a float guide (`rho_guide.py` on counts to length 12) had shown that it was within reach. The form is:

- **T1 (exact, decisive).** Find a rational x0 and a positive rational vector v with Lambda_N(x0) v >= v entry by entry, where Lambda_N(x) is the matrix of generating polynomials of irreducible bridges of length <= N between the 32 node types of G. Then (Theorem A) the polygon rate is >= 1/x0. F1 fails at beta if the certified lower bracket of r_1(beta) is above x0.
- **Normalisations that must pass first (exact).** S^3 second moment 1/4; tenth moment 21/512; cycle integral 4/2^m; cube 4 r_1^6; r_1(1) from the continued fraction; the graph G must reproduce row 2128's closed non-backtracking word counts 4, 168, 1428, 29440.
- Direction (rule 12 (h)): T1 is a lower bound for a sum of positive exact terms, so a pass of T1 is a proof that the sum diverges. A failure of T1 at some length N would have proved nothing.

## 3. Statements and proofs

### 3.1 Setting

G is the graph of row 2116 for the colour pair {0, 1}. Its nodes are the positive links (z, i) of Z^4 (or of an even torus) whose colour i xor (xor over j of (z_j mod 2) J(i xor j)) is 0 or 1. Each plaquette holds exactly two selected links and is one edge of G. G has degree 6. The colour depends on z mod 2 only, so translations by (2Z)^4 are automorphisms, and there are 32 node types (z mod 2, i).

Root: x0 = ((0,0,0,0), 0), the positive axis-0 link at the origin. Its colour is 0.

Flat exterior: every unselected link is the identity. A polygon of G is a cycle with distinct nodes. For a polygon P of length m, the colouring "k = 1 on the m plaquettes of P, k = 0 elsewhere" has, in the flat exterior, the conditional contribution

 b_1^m times Int prod over the cycle of chi_1(g_v g_w^(-1)) = (2 r_1)^m times 4/2^m = 4 r_1^m. (1)

Proof of (1). By row 2116 the plaquette character is chi_1(g_v A g_w^(-1) B) with A = B = 1 here. On S^3 it is 2<x_v, x_w>. Each node of the cycle occurs in exactly two factors. The second-moment tensor of S^3 is delta/4 (isotropy and |x| = 1; this is the moment 1/4). So Int <a, x><x, b> dx = <a, b>/4. Doing m - 1 of the integrals leaves 2^m 4^(-(m-1)) Int <x, x> = 4/2^m. This is also the degree-two case of row 2127's Lemma W (node factor 1/2, one loop of trace 4). For m = 6 it is the cube value 4 r_1^6 (rows 1886, 2116). QED

Two different edges of a cycle are different pairs of nodes, and a plaquette fixes its pair of selected links. So the m plaquettes of P are distinct, and different polygons are different colourings.

**Consequence used below.** Let W(k) be any numbers with W(k) >= |I_U(k)| for every exterior U (a per-colouring bound that is uniform in the exterior). Then the rooted sum of prod b_k times W(k) over colourings through the root link is at least the sum of 4 r_1^|P| over polygons P of G through the root. The walk bound of rows 2116/2118 with exact node weights is of this kind, and on a polygon colouring the exact weight is the value (1) itself: no node is visited twice, so the factor 2^n/(n+1)! is 1.

### 3.2 Bridges

Height: h(z, i) = 2 z_0 + [i = 0] (the doubled midpoint coordinate along axis 0).

A **bridge** is a self-avoiding walk w_0, ..., w_n in G on Z^4, n >= 1, with h(w_0) < h(w_i) <= h(w_n) for 1 <= i <= n. A **cut index** is j with 0 < j < n, h(w_i) <= h(w_j) for i <= j, and h(w_i) > h(w_j) for i > j. A bridge with no cut index is **irreducible**.

**Lemma B1 (concatenation). PROVED.** If alpha is a bridge that ends at e and beta is a bridge that starts at e, then alpha followed by beta is a bridge. Proof: every node of beta after e has height > h(e), and every node of alpha has height <= h(e). So the walk is self-avoiding, its start is strictly lowest and its end is highest. QED

**Lemma B2 (unique decomposition). PROVED.** Every bridge is, in exactly one way, a concatenation of irreducible bridges. Proof. Cut a bridge at all its cut indices j_1 < ... < j_k. Each piece is a bridge (strict start because later nodes are above the cut node; highest end because earlier nodes are not above the next cut node). A cut index j of a piece would be a cut index of the whole walk: nodes before the piece are <= its start < h(w_j), and nodes after the piece are > its end >= h(w_j). So the pieces are irreducible. Conversely, in a concatenation of irreducible bridges each joint is a cut index (Lemma B1's proof), and a cut index of the whole walk inside a piece is a cut index of that piece, so there is none. QED

The number of bridges and of irreducible bridges of each length from a node depends only on its type, because a translation by (2Z)^4 changes h by a constant. Write lambda_n(a, b) for the number of irreducible bridges of length n from a fixed node of type a to nodes of type b, and Lambda_N(x) for the 32 by 32 matrix with entries sum over n <= N of lambda_n(a, b) x^n.

### 3.3 Theorem A

**Theorem A. PROVED (given the exact certificate T1).** Let x0 > 0 be rational and let v be a vector with positive entries such that Lambda_N(x0) v >= v entry by entry, and let the type graph of Lambda_N be strongly connected. Let beta satisfy r_1(beta) > x0. Then for every K there is an even rectangular torus with all periods >= 8 on which

 sum over polygons P of G through the root link of 4 r_1(beta)^|P| >= K.

Hence, by Section 3.1, no per-colouring bound that is uniform in the exterior has a rooted sum that is bounded on the family of even rectangular tori with periods >= 6. The growth rate of the exact-weight closed-walk sum in the flat exterior is at least 1/x0.

Proof. Put A = Lambda_N(x0), r = r_1(beta), a0 = the type of the root.

(i) Let beta_n be the number of bridges of length n from the root that end at a node of type a0. By Lemmas B1 and B2, different sequences of irreducible bridges give different bridges. So sum over n of beta_n x0^n >= sum over k of (A^k)_(a0 a0).

(ii) A v >= v gives A^k v >= v for all k, so sum over b of (A^k)_(a0 b) v_b >= v_(a0). By strong connectivity, for each type b there is j_b <= 31 with (A^(j_b))_(b a0) > 0. Put c = min over b of (A^(j_b))_(b a0)/v_b > 0. Then sum over j <= 31 of (A^(k+j))_(a0 a0) >= c v_(a0) for every k. So the series in (i) diverges, and beta_n r^n/(n+1)^4 is unbounded, because r > x0.

(iii) A bridge counted by beta_n ends at the link ((l, d), 0) with l even, l >= 2, and d in (2Z)^3, |d_k| <= n. There are at most (n+1)^4 such classes (l, d). So one class holds c_n >= beta_n/(n+1)^4 bridges. The map rho that sends z_k to -z_k for k = 1, 2, 3 is an automorphism of G (a reflection about a site hyperplane keeps every colour: a link of axis i != k keeps its base parity, and for i = k the colour does not depend on z_k). It fixes the root and the height. So the class (l, -d) also holds c_n bridges.

(iv) Take bridges w1, w3 of class (l, d) and w2, w4 of class (l, -d). Translate each by an even vector so that it starts where the one before ends. By Lemma B1 the result is a bridge Omega of length 4n from the root to the root translated by (4l, 0, 0, 0). There are c_n^4 such walks.

(v) Take the torus with periods (4l, M, M, M), M = 8n. All periods are even and >= 8. Project Omega. Two of its nodes with the same image differ by a period vector. One step moves each site coordinate by at most 1, so the three transverse coordinates differ by less than M, and the difference is (4l a, 0, 0, 0) with the same axis, so the heights differ by 8 l a. All nodes after the start have heights in (h_0, h_0 + 8l]. So the only coincidence is start = end. The image is a polygon of length 4n through the root. A polygon through the root has at most two such lifts (one for each direction). So there are at least c_n^4/2 polygons of length 4n through the root on this torus, and their sum is at least 2 (c_n r^n)^4 >= 2 (beta_n r^n/(n+1)^4)^4, which is unbounded in n by (ii). QED

Remarks. (a) The polygons of this proof wind once around the short period. They are honest supports on tori of the yardstick family, and their flat-exterior value is (1). Their Haar-integrated activity is zero (odd centre parity); only a bound that is uniform in the exterior must pay for them. (b) ARGUED, not proved here: contractible polygons have the same rate (Hammersley's unfolding argument on Z^d; I did not carry it out for G). The kill does not need it. (c) Theorem A gives no information about a cubic family L^4 with all periods equal.

## 4. Exact results

Run: `cc -O2 -o bridges bridges.c; ./bridges 16 0 0 63 > out_N16_h0.txt; python3 -I cert.py out_N16_h0.txt`.

**Normalisations. PASS (exact).** `graph.py`: closed non-backtracking words at a node of G on Z^4 are 4, 168, 1428, 29440 at lengths 4 to 10, equal to row 2128's table. `cert.py` C0: moments 1/4 and 21/512; cycle integral 4/2^m; cube identity; r_1(1) in (0.240193, 0.240194) from R_i = beta/(2i + 2 + beta R_(i+1)), 0 < R_14 < beta/30. `cert.py` C1: degree 6, unit steps, translations, the three reflections.

**Counts.** `brute.py` lists every self-avoiding walk to length 9 from all 32 types and applies the definitions of Section 3.2 literally; it agrees with `bridges.c` on all 1056 lines. `cert.py` C2 checks, for all 32 types and all n up to N, that the number of bridges counted directly equals the number built from irreducible bridges (the matrix identity B = (1 - Lambda)^(-1), exact integers). This tests Lemma B2 and the cut-index code together. C3: the type graph is strongly connected.

**T1. PASS (exact rationals).** x0 is the smallest j/100000 for which `cert.py` finds v (nine decimal digits) with Lambda_M(x0) v >= v.

| irreducible bridges up to length M | x0 | certified polygon rate >= 1/x0 | r_1(1) > x0 | F1 fails for every beta >= |
|---|---:|---:|---|---:|
| 8 | 0.24144 | 4.1418 | no | 1.006 |
| 10 | 0.23472 | 4.2604 | yes | 0.976 |
| 12 | 0.23029 | 4.3424 | yes | 0.956 |
| 14 | 0.22708 | 4.4037 | yes | 0.942 |
| 16 | 0.22461 | 4.4522 | yes | 0.931 |

At beta = 1: r_1(1) > 0.240193 > x0, so Theorem A applies. r(1) times the certified rate is at least 1.0693. The beta column uses a certified r_1 bracket at the listed beta and the monotonicity of r_1 (CITED, row 2130).

**Result against the criterion: F1 FAILS in the flat exterior at beta = 1.** PROVED.

## 5. Guides (prove nothing)

- **Rate of G.** Self-avoiding walks from the root (`bridges_flux.c`, phase ignored): 6, 30, 150, 746, 3714, 18322, 90538, 445994, 2198602, 10812746, 53207938, 261442474, 1285104178, 6310077394 at lengths 1 to 14 (summed from `flux_N14_t0.txt`). The two-step ratio sqrt(c_n/c_(n-2)) is 4.9279, 4.9238, 4.9194, 4.9172, 4.9145, 4.9128 at n = 9 to 14. GUIDE: the rate is near 4.89. Then 4.89 r_1(beta) = 1 near beta = 0.842.
- **Constant-flux exterior, t = pi/6.** In the diagonal quaternion plane (row 2130) the transport along an edge of G is a phase: 0 on the two parallel edges and +t, -t, +t, -t on the four adjacent edges. `flux_tau.py` builds these phases from the plaquette flux and checks: antisymmetry; the six node factors; every four-cycle has phase 4t or -4t (row 2130: class angle 4t); the 24 cube hexagon words at a node have phase 0 (row 2128: trace 4 for every exterior). The signed sum over self-avoiding walks of length n, c_n(t), has two-step ratio 4.2801, 4.2761, 4.2724, 4.2708, 4.2687, 4.2672 at n = 9 to 14 (`flux_guide.py`). Without self-avoidance the sum is exactly (2 + 4 cos t)^n, and the non-backtracking rate is 4.3018 (row 2130). GUIDE: self-avoidance lowers the flux rate by about 1 percent, to about 4.25, and r(1) times 4.25 is about 1.02. Limits: one sector only (the other sector, with the other sign between the two words, was not computed); walks, not polygons; short series; signed terms, so no certificate of the kind of T1 exists.
- At t = pi/12 the same ratio is 4.753 at n = 14.

## 6. Reading

1. Route R2 said: "the growth 5 is carried by walks that revisit nodes". For a fixed exterior this is false. PROVED: the polygons alone have rate >= 4.4522, and GUIDE: about 4.89. The reason is dimension four: a non-backtracking walk on G seldom meets its own past, so the self-avoiding rate is within 2 percent of 5.
2. So the exact compact weight 2^n/(n+1)! of row 2127's Lemma W cannot lower a per-exterior rate below 1/r(1) = 4.163 at beta = 1. The largest coupling at which the exact-weight sum can converge in the flat exterior is below 0.931 (PROVED) and near 0.84 (GUIDE), against 0.8222 with node price 1.
3. This also closes the repair named at the end of row 2128's work item W2 ("R2's exact node weights inside the small-field region") for a region where the exterior is conditioned on: the flat exterior binds by Lemma W (CITED, for labels in {0, 1}), and the rough constant-flux exterior fails too on the guide.
4. The restriction to fundamental labels on polygons is justified for a kill: these colourings exist, their flat value is exact and positive, and a uniform bound must dominate each of them. The adjoint-label problem of row 2127 (flat is not the maximum) does not enter a lower bound.

**What is not decided here.** The Haar-averaged form of R2 (centre parity first, then exact weights; row 2128's W_m) is not a per-exterior statement and F1 does not test it. There the polygons that survive are those whose plaquettes form a closed surface, and Lemma L's flat-box words need many passes through each node, which the exact weights do suppress. I make no claim about its rate. Any proof for it must bound a weighted count of closed surfaces, and it cannot pass through a bound that holds for each fixed exterior, by Theorem A.

## 7. Kill record

- Route: R2 of row 2128, exact node weights, in any use that is uniform in the complementary links.
- Kind: K3 (the proof style fails; the target stays open).
- Binding exterior: flat (t = 0). PROVED at every beta >= 0.931, in particular at beta = 1 with r(1) times rate >= 1.0693.
- Largest beta where the flat exterior passes: in [0.8222, 0.931); GUIDE 0.84.
- F2: not run.
- A repair would need a different style (rule 13 (g)): it must not bound colourings one exterior at a time.

## 8. Method and non-claims

- I read rows 2127 (full), 2128 (sections 2 to 7 and 8.1 to 8.5), 2116 (to the end of its three-step return calculation), 2130 (its constant-flux section and normalisations), and the kill-kinds paragraph. I did not read rows 2118, 2129, 2132 beyond the brief's summary.
- No Lean. The decisive object is one entrywise inequality between a 32 by 32 rational matrix and a vector, built from about 1000 integer sequences that a C program counts. A Lean replay of the inequality is possible (Init only, `decide` on integers after clearing denominators) but it would not check the counts, which are the real content. A check should rerun `bridges.c` (N = 14 takes two minutes; N = 16 about twenty-five minutes on four cores) or `brute.py` at a larger length, and should read Lemmas B1, B2 and steps (iii) to (v).
- `bridges.c` uses 64-bit unsigned counters; the largest count at N = 16 is below 10^12.
- Monte Carlo was not used. The floats of Section 5 are guides.
- This row proves no gap statement.

RESULT: killed (K3) at beta = 1 (and at every beta >= 0.931) for bare 4D SU(2) Wilson on even rectangular tori with periods >= 6: route R2 (exact node weights, uniform in the exterior) fails criterion F1 in the flat exterior, PROVED by a certified polygon rate of G >= 4.4522 against the kill value 4.1633; the constant-flux exterior at pi/6 fails on a guide only (about 4.25); the largest passing beta is in [0.8222, 0.931), guide 0.84.

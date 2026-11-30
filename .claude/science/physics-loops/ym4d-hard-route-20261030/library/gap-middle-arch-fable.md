lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T15:46Z

# gap-middle-arch-fable (FINISH row 1924): middle-band architectures against TWIN and the finite-probe matching

Started 2026-11-30T03:46Z (date -u), pinned at commit c4b427098. Written section by section; the last section says where the work stopped.

Labels: PROVED (argument written here in full), CITED (file and line), ARGUED (argument with a named gap), GUESSED.

## 0. Status log

- 2026-11-30T03:46Z: file opened; reading the brief sources.
- Read to the end: `library/gap-band-ledger-opus.md`, `library/ladders/SU2.md`, `library/ladders/README.md`, `library/gap-middle-fable.md` (Theorem TWIN), `library/gap-middle-number-astra62.md` (row 1921); the verdict tables and Step 7 of the two checks (rows 1917, 1923); FINISH rows 1900-1924.

## 1. The question and the constraints, in my words

The target of the lane is clustering (or a seed) for the 4D SU(2) Wilson weight along the calibrated couplings (check 1909). The middle is bare coupling between the strong edge (0.52021 height, 0.4838 wide, effective-action ball 0.44) and the existential weak floor (above 2^2800).

Proved constraints that a middle architecture must respect (all CITED, checked by the other provider):

- (O1) Theorem TWIN (`library/gap-middle-fable.md` L68-L72; check `library/gap-middle-fable-check-astra62.md` L165). The weights exp(J phi_q), q >= 10^280, are one-well, reflection positive, positive-character SU(2) weights in four dimensions with a first-order transition at J_t.
- (O2) Finite-probe matching (`library/gap-middle-number-astra62.md` section 5, L190-L196; check `library/gap-middle-number-astra62-check-opus.md` L294). At any fixed beta > 0 there are coexisting weights W_q in the same class that equal the Wilson weight on any prescribed finite list of L^2 one-face probes and of off-identity derivatives. They converge to Wilson in Haar L^p, p < 2.
- (O3) Size separation only (check 1923, Step 7, L245-L276): the proved Wilson numbers at beta = 2 (mean plaquette at least 0.1886 from ORD-S, at most 8123/9999 from ISO-SD) exclude a TWIN-sized jump, not a small jump.
- (O4) The consumer needs the statement along beta_K -> infinity (check 1909), and the only effective-action strong endpoint is the ball of row 1912 at 0.44 (check 1916).
- (O5) Weak side: no explicit repeatable step (FLOOR ladder; CURV-L guide kappa 47.8 above its kill line 43, row 1913).

What (O2) leaves unmatched (CITED: `library/gap-middle-number-astra62.md` L431-L437): the curvature at the identity, the peak value, the ratios of off-identity values to the peak, the cap number (18), and many-plaquette laws.

## 2. Repo search

Method: `grep -l -i` over `library/*.md`, `grep -c -i` on `library/open-core.md` and on `FINISH.md`, then the lines of the close matches. Scope: this checkout only (main and the PR branches were not searched in this row; rows 1915 and 1921 searched them for the TWIN statements).

| Term | library files | open-core | FINISH lines | Reading |
|---|---|---|---|---|
| "free box", "free boundar" | 44, 85 | 0 | 4, 6 | area law and carry rows; none compares free and periodic boxes for a spiked weight |
| "frozen sector" | 3 | 0 | 0 | other meanings (topological freezing; momentum sectors) |
| "fresh family" | 1 | 0 | 0 | `sfol-draft.md`, another object |
| "top corner", "lexicographically max" | 0 | 0 | 0 | no match |
| "seed is continuous" | 1 | 0 | 0 | `gap-middle-number-astra62.md` L220: continuity in the one parameter t of B e^(t phi_q); not in the weight |
| "continuous in the weight" | 0 | 0 | 0 | no match |
| "hereditary" | 127 | 0 | 25 | the hereditary forms of row 1867 (family F12) and many other uses; no obstruction for them |
| "density ratio", "bounded density" | 93, 30 | 0 | 2, 1 | single-link density bounds; no class statement |

On file and used below (CITED, not re-derived): the inventory of twelve tool families F1 to F12 with their first failing steps (`library/gap-band-mid-fable.md` L106-L125, row 1867, author only); Theorem TR and (VIR-band) (same file L145-L161; `library/gap-mid-max.md`); Theorem O and Remark OS (`library/gap-verified-compute-sizing-fable.md` L184-L186); the scale chain (row 1751); the unmatched data of row 1921 (L431-L437); the single-link comparison (14) of row 1921 (L252-L260).

Not found on file, and proved below: Lemma FREE (section 3.1), Theorem FB (3.2), Proposition CLOSURE (section 4), Corollaries DEPTH and LF (section 5). Each is small. Each uses rows 1915 and 1921 as CITED inputs.

## 3. A sharper obstruction: free-boundary data cannot see the second phase

Notation as in row 1921: nu is Haar probability on SU(2), x = (1/2) tr U, y = (1 + x)/2, phi_q = y^q, f = e^(s phi_q) - 1 >= 0, Q = (3/4) log(q log q). A face is a plaquette of Z^4. For a finite set Lambda of faces, its links are the links of its faces, dU is product Haar on them, and for a non-negative weight w and a bounded F of the links

    Z_Lambda(w; F) = integral of F prod_{p in Lambda} w(U_p) dU,     Z_Lambda(w) = Z_Lambda(w; 1).

This is the law with free boundary: no face outside Lambda, no pinned link.

### 3.1 Lemma FREE

**Lemma FREE (PROVED here; author only).** Let S be a finite non-empty set of faces of Z^4. Then there are m >= (abs(S) + 1)/2 faces p_1, ..., p_m of S and links l_i in p_i with l_i not in p_j for j < i.

So S contains a family that satisfies the hypothesis of Lemma FRESH (`library/gap-middle-fable.md` L110) and has more than half of the faces of S. On a torus the statement is false for S = all faces (9 free coordinates and 6 faces per site give exactly one half, Lemma HALF, same file L125).

Proof. Write (mu nu)@x for the face with vertices x, x + e_mu, x + e_nu, x + e_mu + e_nu. Its bottom corner is x and its top corner is x + e_mu + e_nu. For a site z and a direction mu let lambda_mu(z) be the link from z - e_mu to z.

(a) The link lambda_mu(z) lies in exactly six faces: for each nu != mu the face (mu nu)@(z - e_mu - e_nu), with top corner z, and the face (mu nu)@(z - e_mu), with top corner z + e_nu.

(b) Fix l(x) = x_1 + 2 x_2 + 3 x_3 + 4 x_4. For a site z let G_z be the graph on the vertex set {1, 2, 3, 4} whose edges are the pairs {mu, nu} such that the face with top corner z that spans mu and nu is in S. Each face of S is an edge of exactly one G_z. If G_z has e >= 1 edges, v non-isolated vertices and c components on them, then v - c >= e/2, with equality only for the complete graph K_4. (Cases: v = 2 gives 1 > 1/2; v = 3 gives 2 > 3/2 >= e/2; v = 4 and c = 2 gives 2 > 1; v = 4 and c = 1 gives 3 >= e/2 because e <= 6, with equality only at e = 6.)

(c) In each non-empty G_z choose a spanning forest and list its v - c edges so that each edge has an end, its new vertex, that is on no earlier edge of the list (grow each tree from one edge). Accept the faces of these forests. For an accepted face {mu, nu} at z with new vertex mu, its marked link is lambda_mu(z). List all accepted faces by increasing l(z), and inside one z in the forest order.

(d) The list satisfies Lemma FRESH. Take an accepted face p at z with marked link lambda_mu(z). By (a) a face that contains this link has top corner z or z + e_nu. A face with top corner z + e_nu comes later in the list, because l(z + e_nu) > l(z). An earlier face with top corner z is an edge of G_z that does not contain the vertex mu, so it does not contain lambda_mu(z).

(e) So the list has m_+ = sum over z of (v_z - c_z) >= abs(S)/2 faces, with equality only if every non-empty G_z is K_4. The reflection x -> -x maps faces to faces and top corners to bottom corners. So the same construction with bottom corners (graphs G'_z of the faces of S with bottom corner z, marked links that leave z, decreasing l) gives a list of m_- >= abs(S)/2 faces, with equality only if every non-empty G'_z is K_4.

(f) Suppose both are equalities. Let w be a vertex of a face of S with l(w) minimal. A face p of S that contains w has no vertex w - e_alpha, so w is the bottom corner of p. So G'_w is not empty, hence it is K_4, and (12)@w is in S. Its top corner is z = w + e_1 + e_2. So G_z is not empty, hence it is K_4, and the face with top corner z that spans 3 and 4 is in S. It has the vertex z - e_3 - e_4, and l(z - e_3 - e_4) = l(w) + 1 + 2 - 3 - 4 < l(w). This contradicts the choice of w. So max(m_+, m_-) > abs(S)/2, and it is an integer. QED

Check by hand: S = the 24 faces of one unit hypercube. The top corners are the 11 vertices with at least two coordinates 1: one K_4 (3 accepted), four triangles (2 each), six single edges (1 each). m_+ = 17 = 32 links - 15 tree links, the largest possible value, and 17 > 12.

Remark (the dimension). In Z^d the same count gives v - c >= e/2 only for d <= 4 (K_5 has 4 < 5). Four is the dimension where the plaquette constraints have density exactly one half (Lemma HALF). Only d = 4 is claimed.

**Corollary FREE-f (PROVED).** For bounded measurable g >= 0 on SU(2), central, and every finite non-empty set S of faces of Z^4:

    integral of prod_{p in S} g(U_p) dU <= norm(g)_1^m norm(g)_sup^(abs(S) - m)   for some integer m >= (abs(S) + 1)/2.

Proof. Bound g(U_p) by the sup norm for the faces outside the list of Lemma FREE. Then integrate the marked links in the reverse order of the list. When l_m is integrated, the only remaining factor that contains it is g(U_(p_m)), and U_(p_m) is Haar distributed in that variable. QED

### 3.2 Theorem FB

Put delta(q, s) = sqrt(20) (q s)^(-3/4) and tau(q, s) = delta e^s = sqrt(20) e^s (q s)^(-3/4).

**Theorem FB (free-box blindness; PROVED here given (7) of row 1921; author only).** Let q >= 1 be an integer and s > 0 with delta(q, s) <= 1. Let B be a measurable central function with 0 < a <= B <= b, and W = B e^(s phi_q). Let Lambda be a finite set of n faces of Z^4 and F a bounded measurable function of its links. Then

    abs( Z_Lambda(W; F) - Z_Lambda(B; F) ) <= norm(F)_sup b^n delta [ (1 + tau)^n - 1 ].

Consequently the free-boundary laws mu_Lambda^W and mu_Lambda^B satisfy, for abs(F) <= 1,

    abs( mu_Lambda^W(F) - mu_Lambda^B(F) ) <= 2 (b/a)^n delta [ (1 + tau)^n - 1 ].

In the coexistence window of row 1921, abs(s - Q) <= K with log q >= 4 K: delta <= 8 (q log q)^(-3/4) and tau <= 8 e^K. So for a fixed Lambda the difference tends to zero like (q log q)^(-3/4) as q grows, although tau does not tend to zero.

Proof. prod_{p in Lambda} W(U_p) = prod B(U_p) times the sum over subsets S of Lambda of prod_{p in S} f(U_p). The term S = empty is the integrand of Z_Lambda(B; F). For a non-empty S, Corollary FREE-f with g = f, norm(f)_sup <= e^s, and norm(f)_1 = H_q(s) <= 20 e^s (q s)^(-3/2) = delta^2 e^s ((7) of row 1921, `library/gap-middle-number-astra62.md` L87-L101, valid for every s > 0) give

    integral of prod_{p in S} f(U_p) dU <= (delta^2)^m e^(s abs(S)) <= delta (delta e^s)^(abs(S)) = delta tau^(abs(S)),

because delta <= 1 and m >= (abs(S) + 1)/2. The sum over non-empty S is delta ((1 + tau)^n - 1). The factor b^n bounds prod B. For the laws: Z_Lambda(W) >= Z_Lambda(B) >= a^n, and abs(A'/Z' - A/Z) <= abs(A' - A)/Z' + (abs(A)/Z) abs(Z' - Z)/Z'. In the window, s >= Q - K >= (1/2) log q, so q s >= (1/2) q log q and delta <= sqrt(20) 2^(3/4) (q log q)^(-3/4); and e^s <= e^K (q log q)^(3/4). QED

**The contrast with periodic boxes (CITED).** On the torus of side L the fully ordered sector alone weighs at least exp(L^4 (6 s - (9/2) log(q s) - C_0)) ((5) of row 1921, L66-L73), that is (tau^6/(8000 e^(C_0)))^(L^4). At the transition of W this rate equals the rate of the other sector. So every periodic box sees the second phase with a weight of the same exponential order, and no free box of a fixed size sees it. The reason is the surplus of Lemma FREE: a free cluster of ordered faces pays the factor delta once more than its volume term. A wrapped cluster does not.

**Corollary FB-1 (PROVED given Theorem FB and section 5 of row 1921).** Fix beta > 0, finitely many finite sets of faces Lambda_1, ..., Lambda_k of Z^4, and eps > 0. For every large integer q the coexisting weight W_q of row 1921 section 5 (one-well, positive characters, reflection positive; any prescribed finite list of one-face probes of the Wilson weight u_beta matched exactly) has free-boundary laws within eps in total variation of the Wilson free-boundary laws on every Lambda_i.

Proof. W_q = B e^(s_q phi_q) with abs(s_q - Q) <= K, e^(-beta)/2 <= B <= e^beta + 1 and B -> u_beta uniformly (row 1921 L201, L216). Theorem FB bounds the distance of mu^W and mu^B. The distance of mu^B and mu^(u_beta) on a fixed Lambda is at most 2 n (b/a)^n norm(B - u_beta)_sup / a by a telescoping sum over the faces. QED

**What Corollary FB-1 excludes (PROVED as a statement about arguments).** Let (C) be any criterion of this form: "for every positive analytic one-well central weight w with positive character coefficients: if the free-boundary laws of w on Lambda_1, ..., Lambda_k lie in an open set O (total variation), and finitely many one-face probes of w have prescribed values, then w has a strict seed at some size (or: the pressure of w is differentiable in the plaquette source; or: w has one translation-invariant Gibbs state)". If (C) is a true statement, then the Wilson data at beta are not in O, for every beta > 0. So no such criterion certifies the Wilson weight at any coupling, weak, middle or strong.

This is consistent with the proved strong-coupling results. They read the weight through a Haar L^2 norm or through a supremum over exteriors, not through free-box laws (row 1921 section 7; the Dobrushin and block criteria of the ledger).

**Limits (what Theorem FB does not say).**
- The bound is not uniform in the box: it needs n log(1 + tau) small against (3/4) log q. A criterion that reads free boxes of all sizes at once is not covered.
- It does not cover exact (margin-free) tests of free-box laws. Row 1921 matches linear one-face data exactly; free-box laws are nonlinear in the weight and I did not match them exactly.
- It does not cover boxes with pinned or periodic boundary. With all boundary links pinned to 1 the ordered sector is favoured, not suppressed.
- The second phase of W_q is a frozen phase at field size q^(-1/2). Theorem FB says nothing about a second phase at field size of order one.

Status: section 3 written 2026-11-30 (time stamp at the head of the next status line).
- 2026-11-30T04:00Z: sections 2 and 3 written (repo search; Lemma FREE; Theorem FB; Corollary FB-1).

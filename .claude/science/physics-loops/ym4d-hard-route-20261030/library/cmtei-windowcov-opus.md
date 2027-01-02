# Row 2269: stiffness step (S) for the SU(2) Wilson slab on an order-one interval (Opus)

Status: COMPLETE for this round (2026-12-06). One lane, no second reader. The last line is the RESULT line.

Lane: Claude Opus 5.5, laptop subagent, 2026-12-06. FINISH row 2269. No other model has read this note.
Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line).
LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030. Sources read in full or in the
cited ranges: library/cmteh-windowstep-astra62.md (row 2253, all 268 lines), library/cmteg-shortstep-fable.md
(row 2235, L1-226), library/cmteh-wallfloor-astra62.md (row 2248, L195-300), ym4d-cmteg-shortstep/slab.c.

## 0. GUIDE criteria (written before any code of this row was compiled or run)

A Monte Carlo number is a guide. It bounds nothing and is never a proof step.

Common conventions. SU(2) Wilson slab of the brief. Heat bath plus over-relaxation, one pass each per sweep.
Two independent seeds per point, 50 batch means per chain. Central value = mean of the two chain means. Error =
max(pooled batch standard error, half the difference of the chain means). This error can miss slow modes.

Estimator (exact identity, PROVED in §1 below). For a pin z at level m and a lower wall that is flat, put
I_a = sum_{x: x_1 = a} Im P_x in R^3, with P_x = U_0(0,x+e_1) U_1(1,x)^{-1} U_0(0,x)^{-1}. Then for every pair
of distinct seams a != b,  q_{m,z} = -(beta^2/3) E[I_a . I_b].  The guide averages over all ordered pairs:
  qhat = -(beta^2/3) E[ |sum_a I_a|^2 - sum_a |I_a|^2 ] / (n(n-1)).
For a homogeneous slab (flat far wall) the same estimator is also taken on the upper wall and in all three
spatial directions, and H = (d/n) q.

G-M (test of (M) itself; the row-2253 GUIDE did not sample it). By (6) of row 2253, the quantity inside (M)
equals q^{(1)}_{m,z} - q^{(lambda_0)}_{m,z}, with lambda_0 about 7.2e-13 for the explicit choice m = 9 of row
2253 §3. The guide replaces lambda_0 by 0 (stated, not justified as a bound).
- Thickness m in {2, 9}. m = 9 is the record's (M). m = 2 is the most sensitive thin cell (and (2) at m = 2 with
  s' = 2 would already give (S)).
- beta in {1.0, 1.1} (the two ends of I_*). n in {4, 6, 8}.
- Pins: F flat (z = 1); H i.i.d. Haar links (fixed pin seed); Z fully frustrated Z_2 pin
  (z_1 = 1, z_2 = (-1)^{x_1}, z_3 = (-1)^{x_1+x_2}; every pin plaquette equals -1; n even); C an equilibrium cut,
  the level-m slice of one thermalized homogeneous slab of height 2m at the same (beta, n); T a flat far wall with
  holonomy -1 around direction 1 (direction-1 far links exp(pi i/n), axis i).
- lambda = 1 at every point. lambda = 0 at n = 8 for every (beta, m, pin). lambda in {0.25, 0.5, 0.75} for pins
  F and Z at m = 2, n = 6, both beta (shape of the integrand of (M)).
- Sweeps: m = 2: 2,000 discarded, 40,000 measured. m = 9: 1,000 discarded, 10,000 measured.
- Reading rule, fixed now. For each (beta, m, pin) at lambda = 1: GROWTH if qhat(8) - qhat(6) > 3 err and
  qhat(6) - qhat(4) > 3 err (a falsifier signal against (M) at that point); BOUNDED-COMPATIBLE if
  qhat(8) <= max(qhat(4), qhat(6)) + 3 err; UNRESOLVED otherwise. The (M) proxy at n = 8 is
  Mhat = qhat^{(1)} - qhat^{(0)}; its sign is read at three errors. A null growth signal does not prove (M).

G-S (the step (S) on the brief's interval, homogeneous slab). beta in {1.0, 1.05, 1.1}; pairs (d, 2d) in
{(1,2), (2,4)}; n in {8, 12, 16}. 2,000 discarded and 20,000 measured sweeps. Rule of row 2253, fixed now:
window [0.05, 3] by the three-error interval of H(d); R = H(d) - 0.05 min(H(d),1) - H(2d); favourable if
R > 3 err, adverse if R < -3 err, else unresolved. Errors of the two heights combined in quadrature.

G-P (where does the thin cell order?). Homogeneous height-2 slab, beta in {1.2, 1.4, 1.6, 1.8}, n in {8, 12, 16},
same sweeps as G-S. Reading rule: ORDERED-COMPATIBLE at beta if H(2,n) exceeds 3 err at all three n and
H(2,16) >= H(2,8) - 3 err; DISORDERED-COMPATIBLE if |H(2,16)| < 3 err. This locates, as a guide only, the
coupling above which (2) at m = 2 cannot hold (q_2 = nH(2,n)/2 then grows with n).

Not sampled, with reason: the no-window failure of (S) predicted in §3 lives at H of order n u^{3n}
(u = I_2/I_1 about 0.24 at beta = 1); at n >= 8 this is below 1e-15 and no sampler resolves it.

Validation and timing runs before the primary grid (not part of any test): pslab reproduced the record values
H(1,4;2.0) = 1.3805 +- 0.0020 (row 2235 F0: 1.380) and H(2,8;1.8) = 0.509 +- 0.006 (row 2253: 0.5127 +- 0.0089).
One timing chain at (m, n, beta) = (9, 8, 1.0), flat pin, 1,000 sweeps, gave qhat = -0.031 +- 0.020; it is not used.
Declared after the timing runs and before any primary result was read: follow-up G-M2 adds n = 12 at
m in {2, 9}, beta in {1.0, 1.1}, pins F, H, Z, C, T, lambda = 1, 2,000 discarded and 40,000 measured sweeps,
same reading rule with n = 8 -> 12 in place of 6 -> 8 for the last step. It is reported separately.

G-U (control T1, declared before the U(1) sampler was written). Compact U(1) Wilson slab, flat walls, weight
exp(beta sum_p cos theta_p), Metropolis (4 hits, step adjusted once during thermalization). beta in {1.1, 1.5, 2.0},
d in {1, 2, 4}, n in {8, 12}; 2,000 discarded and 20,000 measured sweeps; two seeds. Estimator: the U(1) form of the
mixed seam formula on both walls and three directions, H = (d/n) q, q = -beta^2 E[(sum_a S_a)^2 - sum_a S_a^2]/(n(n-1)),
S_a = sum_{x_s=a} sin theta_{P_x}. Reading rule: "no decrement" at (beta, d -> 2d, n) if R < 3 err with the G-S
definition of R; "decrement" if R > 3 err. T1 expects no decrement on the (2,4) pairs at beta = 1.5 and 2.0.

## 1. The guide estimator is an exact identity at every pin and every lambda (PROVED)

Setting: the slab of thickness m >= 1 of row 2253 §1 (CITED, windowstep L78, L88-94), lower wall flat except for
seam phases, far pin z arbitrary, time-space plaquettes at coupling beta and interior spatial plaquettes at
coupling lambda*beta, 0 <= lambda <= 1. Put seam phases e^{alpha X} on the lower-wall direction-1 links at x_1 = a
and e^{gamma X} at x_1 = b, a != b. Let F(alpha, gamma) be the integral and J_a = d/d alpha of the log weight at 0.

Claim. q_{m,z} = -(beta^2/3) E_{z,lambda}[I_a . I_b] for every a != b, with I_a = sum_{x_1 = a} Im P_x and
P_x = U_0(0,x+e_1) U_1(1,x)^{-1} U_0(0,x)^{-1}.

Proof. (i) The substitution U_0(0,x) -> h(x_1) U_0(0,x) with h = e^{gamma X} for x_1 in (a, b] (cyclic interval) and
h = 1 otherwise is a Haar translation of layer-0 temporal links only. As in Theorem 1 of row 2235 (CITED,
shortstep L61-66) it moves the phase at b to a, giving F(alpha, gamma) = F(alpha + gamma, 0). The far pin is not
touched, for every m >= 1, because no layer-0 temporal link lies in a pin plaquette other than through its own
time-space plaquettes, and those carry the pin link unchanged. Hence d_alpha d_gamma log F = d_phi^2 log F(phi,0)
= -q_{m,z}. (ii) No plaquette contains both seams (distinct x_1), so d_alpha d_gamma log F = Cov(J_a, J_b).
(iii) The full plaquette at a seam site is Re(e^{alpha X} P_x); for a unit imaginary X and a quaternion p,
Re(X p) = -X . Im p. So J_a(X) = -beta X . I_a. (iv) The constant gauge rotation U_0(0,x) -> c U_0(0,x) for all x
is a Haar translation; it maps the flat lower wall to itself and the seam phase e^{alpha X} to e^{alpha cXc^{-1}};
it touches no other link. So E[J_a(X)] = E[J_a(cXc^{-1})] for every rotation; a linear function of X invariant
under SO(3) vanishes. Likewise E[J_a(X)J_b(X)] is a quadratic form in X invariant under SO(3), hence equal to
kappa|X|^2. Averaging X over the three axes gives E[J_a J_b] = (beta^2/3) E[I_a . I_b]. Combine (i)-(iv). QED

Averaging over all ordered pairs a != b gives the estimator qhat of §0 exactly (in expectation). For the
homogeneous slab, reflection t -> d - t and the cubic symmetry give the same value on the upper wall and in each
spatial direction; H = (d/n) q (CITED, windowstep L80). The validation values in §0 match the record's contact
estimator.

## 2. A weaker sufficient condition than (M), and the chain of implications (PROVED)

Let I be a coupling interval, m >= 2 an integer, and consider homogeneous slabs only.

(W_m) For every eps > 0 there is A'(eps) such that H(D, n; beta) <= eps for all beta in I, all integers D >= m and
all n >= max(3, A'(eps) D).

Lemma R. Assume (W_m). Then for every 0 < eps_0 < h_1, (S) holds on I with s' = m, c = 1/2,
A = m A'(eps_0/2), for every d >= 1 and every n >= A d with eps_0 <= H(d,n;beta) <= h_1.
Proof. D = md >= m and n >= A d = A'(eps_0/2) D, so H(md,n) <= eps_0/2 <= H(d,n)/2. Also
H - min(H,1)/2 >= H/2 for every H >= 0. QED

Lemma R2. On I: (M) with the m, lambda_0 of row 2253 §3 implies (2) at that m; (2) implies
(2h): sup_{beta in I, n >= 3, D >= m} q_D(n,beta) <= B; and (2h) implies (W_m) with A'(eps) = B/eps.
Proof. The first implication is (4) and (6) of row 2253 (CITED, windowstep L118-124, L175-191: q^{(1)} =
q^{(lambda_0)} - integral, and q^{(lambda_0)} <= C n^4 2^{-(n-1)} is bounded in n). The second is the sewing
identity q_D = E_P q_{m,z} with the physical cut law P at level m (CITED, windowstep L94; shortstep L51, L195),
which needs only the zero first derivative at each pin (step (iv) of §1). The third: H(D,n) = (D/n) q_D <= B D/n
<= eps when n >= (B/eps) D. QED

So (W_m) is implied by (M) and by (2h), and it alone gives (S) on every window with a positive lower edge. It
needs no pin other than the physical slab, no uniform bound on q_D (only q_D = o(n/D)), and no lambda path.
Lemma R2's converse directions are not proved; I know no proof that (W_m) implies (M).

What Lemma R does not give: a window with eps_0 = 0. §3 explains why no route can give it at order-one beta.

## 3. The window edge eps_0 > 0 is needed at order-one coupling too (ARGUED, not proved)

Row 2235 Corollary 6 proves that (S) with no lower window fails as beta -> 0 at each fixed n (CITED, shortstep
L142-148). Here is why the same failure is expected at every beta in [1, 1.1], on every aspect.

Height transfer. With the half slice weights, the height kernel S is a positive compact operator commuting with
the lower-wall rotation; f_D(phi) = sum_k e^{ik phi} c_k(D) with c_k(D) = <delta, Pi_k S^D delta> >= 0
(regularized at D >= 2 by S delta), and q_D = sum_k k^2 c_k(D) / sum_k c_k(D) (PROVED in substance in
windowstep L227, L248; shortstep L72-82). As D grows, q_D -> q_infty > 0 (PROVED, windowstep L248). The
argument for failure needs a rate that is uniform in n: in a confining slab the neutral sector has a height gap
m_G (glueball) independent of n, and charged states that propagate from wall to wall cost an energy of order
sigma n per unit height. Then q_D = q_infty (1 + O(e^{-m_G D})) + O(n^2 e^{-sigma n D}), while q_infty is carried
by the wall-bound adjoint (row 2235 Lemma D, row 2248's 16 d n u^{3n}). Hence H(s'D)/H(D) = s' q_{s'D}/q_D -> s'
for D >= D_*(beta), with D_* independent of n, and (S) with eps_0 = 0 fails for every c in (0,1), every s' >= 2 and
every aspect. The stiffness at those points is of order D n u_eff^{3n}, far below any usable window edge. The
uniform rate is not proved: it is itself a clustering statement at beta in [1, 1.1].

Consequence for the deliverable: no proof of (S) on an order-one interval can cover arbitrarily small H. The
statement to prove is the windowed one, for which Lemma R reduces everything to (W_m).

## 4. What a proof of (W_m) on [1, 11/10] needs, and why the tools on file stop short (ARGUED, with numbers PROVED)

(W_m) asks q_D(n, beta) = o(n/D) uniformly for D >= m, beta in [1, 1.1]. q_D is the variance of the wall charge
(shortstep L72-75). Writing q_D = -E[J_a J_b] with seams at x_1-distance floor(n/2) (§1), a bound uniform in n
follows from exponential clustering in the x_1 direction of the local seam currents, uniformly in D and n:
if |Cov(f_x, g_y)| <= C ||f|| ||g|| e^{-kappa dist_1(x,y)} for observables of the layer-0 plaquettes, then
q_D <= C beta^2 n^4 e^{-kappa floor(n/2)} (PROVED from §1: n^2 x n^2 pairs, each current term bounded by beta).
That clustering is the lattice mass-gap property of the Wilson slab at beta in [1, 1.1]. The record has it only
below the KP edge 0.816009490 (rows 2186/2187, CITED via library/cmteh-nexito-astra62.md L187), on even tori.

The three estimates on file and their size at the brief's couplings (numbers computed with scipy Bessel functions,
guide-grade; the inequalities they enter are elementary):
- Weak-plaquette marks (windowstep §3): mark probability bound 1 - e^{-2 beta} = 0.8647 at beta = 1, 0.8892 at 1.1.
  The path sum needs 6[a_o + 4(m-1) b^{1/4}] < 1, i.e. b_lambda < (24(m-1))^{-4}; the Wilson value is 0.86.
- Character expansion: sum_{j>0} d_j^2 c_j = e^beta/b_0 - 1 = 1.405 at beta = 1, 1.592 at 1.1 (1.083 at 0.816).
  The fundamental coefficient u = I_2/I_1 is 0.2402 at 1, 0.2621 at 1.1.
- Column contraction (7) of row 2253: 1 - e^{-2 beta} per step controls transmission through the height only.
  It gives no decay along x_1, which is where q lives (the wall-bound adjoint of §3 never leaves levels 0-1).
None of these yields x_1-clustering at beta >= 1. I found no other route. The thickness m does not help: the
wall-bound adjoint that carries q_infty lives at the lower wall at every m.

## 5. Tests T1-T3

**T1. Four-dimensional compact U(1).** (S) must fail at weak coupling. The chain of §2 is
(M) => (2) => (2h) => (W_m) => (S). The step that is false for U(1), PROVED: the sewing step (2) => (2h). For
U(1) the constant lower-wall rotation is an abelian phase and does not reverse the seam current, so step (iv) of
§1 fails: E_z[J_a] need not vanish at a rough pin. Sewing then reads, for the homogeneous child,
q_D = E_P q_{m,z} + E_P[(d_phi log F_{m,z}(0))^2] (differentiate F_D = int F_{m,z} w(dz) twice; F_D'(0) = 0 by
charge conjugation of the homogeneous slab). The added nonnegative term is the variance of the pinned mean
current, which no pin-wise bound on q_{m,z} controls. This is the step named in row 2253 C1 (CITED, windowstep
L254). The hypothesis that must then fail is (W_m) itself: in the Coulomb phase H(D, n) stays of order the
renormalized coupling for all D, so q_D grows like n/D (ARGUED; Coulomb phase at large beta RECALLED from Guth
1980 and Frohlich-Spencer 1982, not checked). Since no proof of (W_m) is given here, there is no proof step that
could wrongly pass for U(1). Guide G-U below tests the no-decrement prediction directly.

**T2. Strong coupling, beta <= 0.816.** ARGUED from the record's checked KP input (rows 2186/2187, CITED via
nexito L187), which is stated on even tori and would need a slab-with-pin version: exponential x_1-clustering
gives q_{m,z} <= C n^4 e^{-kappa n/2} uniformly in pins (§4), so (M), (2), (2h) and (W_m) hold for every m >= 2.
The height-one slab is the 3D O(4) model, disordered for beta below about 0.936 (RECALLED critical coupling, not
checked), so on wide boxes every H(d, n) -> 0 and, for A large, the window [eps_0, h_1] contains no wide box:
the windowed (S) holds vacuously there. The unwindowed (S) fails for d >= 4 on every aspect (row 2235
Corollary 6, PROVED as beta -> 0 at fixed n; uniform on [0, 0.816] ARGUED as in §3). So strong coupling gives a
true but empty step. It does not reach [1, 1.1].

**T3. The tall-slab floor (8) of row 2253.** It does not enter any window I use. PROVED: (8) gives
H(h, n) >= (h/n) (8/p_beta(1)^3) (e^{-24 beta} r_beta^3)^n, with r_beta = I_2/I_1. At beta = 1: p(1) = 2.405,
8/p(1)^3 = 0.575, e^{-24} r^3 = 5.23e-13; at beta = 1.1 the base is 6.17e-14. With h <= n, n >= 3 the bound is
at most 0.575 (5.23e-13)^3 < 1e-37 on [1, 1.1] (the base decreases in beta there: e^{-24 beta} falls faster than
r_beta^3 rises). So for every eps_0 >= 1e-37 the proved floor bound never places a wide box in the window. The true
floor (§3; ARGUED size 16 D n u^{3n} from the leading strong-coupling term, u about 0.24-0.26) would be below 1e-6
once n >= 8; it matters only for the
unwindowed statement of §3. In Lemma R the floor plays no role because (W_m) is an upper bound.

## 6. GUIDE results (guide only; nothing below bounds anything)

### 6.1 G-M: the quantity inside (M), measured directly (184 chains, all finished)

#### gm.jsonl: qhat_{m,z}(n) at lambda = 1, Mhat = qhat(1) - qhat(0) at n = 8
| beta | m | pin | qhat(n=4) | qhat(n=6) | qhat(n=8) | Mhat(n=8) | reading |
|---|---|---|---|---|---|---|---|
| 1.00 | 2 | F | +0.0039 +- 0.0015 | -0.0008 +- 0.0026 | -0.0015 +- 0.0030 | -0.0033 +- 0.0037 (unres) | bounded-compatible |
| 1.00 | 2 | H | -0.0047 +- 0.0029 | +0.0032 +- 0.0138 | +0.0011 +- 0.0063 | -0.0004 +- 0.0078 (unres) | bounded-compatible |
| 1.00 | 2 | Z | -0.0048 +- 0.0041 | +0.0016 +- 0.0051 | -0.0022 +- 0.0086 | -0.0042 +- 0.0103 (unres) | bounded-compatible |
| 1.00 | 2 | C | +0.0040 +- 0.0033 | +0.0070 +- 0.0051 | +0.0025 +- 0.0174 | +0.0047 +- 0.0185 (unres) | bounded-compatible |
| 1.00 | 2 | T | -0.0014 +- 0.0062 | +0.0019 +- 0.0066 | -0.0032 +- 0.0069 | +0.0042 +- 0.0093 (unres) | bounded-compatible |
| 1.00 | 9 | F | -0.0068 +- 0.0047 | -0.0018 +- 0.0040 | -0.0073 +- 0.0055 | -0.0062 +- 0.0071 (unres) | bounded-compatible |
| 1.00 | 9 | H | -0.0008 +- 0.0071 | +0.0146 +- 0.0241 | -0.0069 +- 0.0145 | +0.0045 +- 0.0189 (unres) | bounded-compatible |
| 1.00 | 9 | Z | -0.0074 +- 0.0073 | +0.0120 +- 0.0105 | +0.0338 +- 0.0121 | +0.0355 +- 0.0169 (unres) | bounded-compatible |
| 1.00 | 9 | C | +0.0058 +- 0.0069 | -0.0050 +- 0.0126 | -0.0137 +- 0.0169 | -0.0153 +- 0.0218 (unres) | bounded-compatible |
| 1.00 | 9 | T | +0.0204 +- 0.0064 | +0.0142 +- 0.0093 | +0.0021 +- 0.0116 | +0.0185 +- 0.0196 (unres) | bounded-compatible |
| 1.10 | 2 | F | +0.0039 +- 0.0024 | -0.0008 +- 0.0022 | -0.0011 +- 0.0049 | -0.0001 +- 0.0057 (unres) | bounded-compatible |
| 1.10 | 2 | H | +0.0010 +- 0.0066 | +0.0035 +- 0.0058 | +0.0115 +- 0.0070 | +0.0138 +- 0.0104 (unres) | bounded-compatible |
| 1.10 | 2 | Z | -0.0039 +- 0.0044 | -0.0039 +- 0.0107 | +0.0019 +- 0.0151 | +0.0029 +- 0.0169 (unres) | bounded-compatible |
| 1.10 | 2 | C | +0.0017 +- 0.0039 | +0.0055 +- 0.0098 | -0.0020 +- 0.0080 | -0.0032 +- 0.0113 (unres) | bounded-compatible |
| 1.10 | 2 | T | -0.0116 +- 0.0036 | +0.0014 +- 0.0111 | +0.0153 +- 0.0080 | +0.0097 +- 0.0106 (unres) | bounded-compatible |
| 1.10 | 9 | F | -0.0062 +- 0.0034 | -0.0054 +- 0.0046 | +0.0096 +- 0.0060 | +0.0173 +- 0.0102 (unres) | bounded-compatible |
| 1.10 | 9 | H | -0.0122 +- 0.0096 | -0.0034 +- 0.0116 | +0.0003 +- 0.0141 | +0.0047 +- 0.0215 (unres) | bounded-compatible |
| 1.10 | 9 | Z | -0.0126 +- 0.0086 | -0.0021 +- 0.0115 | +0.0062 +- 0.0169 | +0.0084 +- 0.0212 (unres) | bounded-compatible |
| 1.10 | 9 | C | -0.0034 +- 0.0124 | -0.0147 +- 0.0128 | -0.0130 +- 0.0173 | -0.0078 +- 0.0232 (unres) | bounded-compatible |
| 1.10 | 9 | T | +0.0050 +- 0.0086 | -0.0205 +- 0.0120 | +0.0041 +- 0.0159 | +0.0045 +- 0.0253 (unres) | bounded-compatible |

#### lambda shape at m = 2, n = 6: qhat^(lambda)
| beta | pin | lam=0 (n=6 not run) | 0.25 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|---|---|
| 1.00 | F | - | +0.0002 +- 0.0019 | +0.0008 +- 0.0018 | -0.0029 +- 0.0020 | -0.0008 +- 0.0026 |
| 1.00 | Z | - | +0.0069 +- 0.0040 | -0.0020 +- 0.0048 | +0.0062 +- 0.0102 | +0.0016 +- 0.0051 |
| 1.10 | F | - | -0.0019 +- 0.0024 | -0.0006 +- 0.0023 | +0.0029 +- 0.0023 | -0.0008 +- 0.0022 |
| 1.10 | Z | - | -0.0088 +- 0.0053 | -0.0092 +- 0.0076 | +0.0026 +- 0.0067 | -0.0039 +- 0.0107 |


### 6.2 G-S and G-P (54 + 24 chains, all finished)

#### G-S: homogeneous step on [1, 1.1]
| beta | n | d | H(d) | H(2d) | R | window | reading |
|---|---|---|---|---|---|---|---|
| 1.00 | 8 | 1 | +0.2051 +- 0.0006 | -0.0002 +- 0.0021 | +0.1950 +- 0.0022 | in | favourable |
| 1.00 | 12 | 1 | +0.1796 +- 0.0007 | +0.0002 +- 0.0010 | +0.1704 +- 0.0012 | in | favourable |
| 1.00 | 16 | 1 | +0.1685 +- 0.0012 | +0.0011 +- 0.0010 | +0.1590 +- 0.0015 | in | favourable |
| 1.00 | 8 | 2 | -0.0002 +- 0.0021 | -0.0012 +- 0.0019 | +0.0011 +- 0.0028 | outside | - |
| 1.00 | 12 | 2 | +0.0002 +- 0.0010 | -0.0001 +- 0.0018 | +0.0003 +- 0.0020 | outside | - |
| 1.00 | 16 | 2 | +0.0011 +- 0.0010 | -0.0001 +- 0.0018 | +0.0012 +- 0.0021 | outside | - |
| 1.05 | 8 | 1 | +0.2749 +- 0.0005 | -0.0010 +- 0.0010 | +0.2621 +- 0.0012 | in | favourable |
| 1.05 | 12 | 1 | +0.2534 +- 0.0005 | -0.0018 +- 0.0011 | +0.2425 +- 0.0012 | in | favourable |
| 1.05 | 16 | 1 | +0.2440 +- 0.0005 | +0.0010 +- 0.0009 | +0.2308 +- 0.0011 | in | favourable |
| 1.05 | 8 | 2 | -0.0010 +- 0.0010 | -0.0042 +- 0.0021 | +0.0033 +- 0.0024 | outside | - |
| 1.05 | 12 | 2 | -0.0018 +- 0.0011 | +0.0009 +- 0.0025 | -0.0026 +- 0.0027 | outside | - |
| 1.05 | 16 | 2 | +0.0010 +- 0.0009 | +0.0020 +- 0.0019 | -0.0011 +- 0.0021 | outside | - |
| 1.10 | 8 | 1 | +0.3405 +- 0.0005 | -0.0001 +- 0.0012 | +0.3236 +- 0.0013 | in | favourable |
| 1.10 | 12 | 1 | +0.3212 +- 0.0005 | -0.0012 +- 0.0011 | +0.3064 +- 0.0012 | in | favourable |
| 1.10 | 16 | 1 | +0.3131 +- 0.0010 | -0.0009 +- 0.0011 | +0.2983 +- 0.0015 | in | favourable |
| 1.10 | 8 | 2 | -0.0001 +- 0.0012 | -0.0006 +- 0.0022 | +0.0005 +- 0.0025 | outside | - |
| 1.10 | 12 | 2 | -0.0012 +- 0.0011 | +0.0007 +- 0.0021 | -0.0019 +- 0.0023 | outside | - |
| 1.10 | 16 | 2 | -0.0009 +- 0.0011 | -0.0008 +- 0.0038 | +0.0000 +- 0.0039 | outside | - |

#### G-P: H(2,n) on the homogeneous height-2 slab
| beta | H(2,8) | H(2,12) | H(2,16) | reading |
|---|---|---|---|---|
| 1.2 | -0.0002 +- 0.0014 | -0.0007 +- 0.0013 | +0.0014 +- 0.0012 | DISORDERED-compatible |
| 1.4 | +0.0014 +- 0.0024 | +0.0037 +- 0.0019 | -0.0024 +- 0.0018 | DISORDERED-compatible |
| 1.6 | +0.0807 +- 0.0029 | +0.0204 +- 0.0024 | +0.0096 +- 0.0026 | unresolved |
| 1.8 | +0.5094 +- 0.0032 | +0.4771 +- 0.0038 | +0.4529 +- 0.0031 | unresolved |

### 6.3 G-M2 follow-up, n = 12 (40 chains, all finished; declared before the primary results were read)

#### G-M2 follow-up: qhat(12) against the primary qhat(4), qhat(6), qhat(8)
| beta | m | pin | qhat(8) | qhat(12) | reading |
|---|---|---|---|---|---|
| 1.00 | 2 | F | -0.0015 +- 0.0030 | +0.0035 +- 0.0042 | bounded-compatible |
| 1.00 | 2 | H | +0.0011 +- 0.0063 | +0.0026 +- 0.0121 | bounded-compatible |
| 1.00 | 2 | Z | -0.0022 +- 0.0086 | +0.0076 +- 0.0079 | bounded-compatible |
| 1.00 | 2 | C | +0.0025 +- 0.0174 | -0.0012 +- 0.0088 | bounded-compatible |
| 1.00 | 2 | T | -0.0032 +- 0.0069 | +0.0222 +- 0.0136 | bounded-compatible |
| 1.00 | 9 | F | -0.0073 +- 0.0055 | +0.0046 +- 0.0040 | bounded-compatible |
| 1.00 | 9 | H | -0.0069 +- 0.0145 | +0.0009 +- 0.0091 | bounded-compatible |
| 1.00 | 9 | Z | +0.0338 +- 0.0121 | -0.0065 +- 0.0092 | bounded-compatible |
| 1.00 | 9 | C | -0.0137 +- 0.0169 | -0.0047 +- 0.0089 | bounded-compatible |
| 1.00 | 9 | T | +0.0021 +- 0.0116 | -0.0032 +- 0.0093 | bounded-compatible |
| 1.10 | 2 | F | -0.0011 +- 0.0049 | -0.0066 +- 0.0044 | bounded-compatible |
| 1.10 | 2 | H | +0.0115 +- 0.0070 | -0.0139 +- 0.0113 | bounded-compatible |
| 1.10 | 2 | Z | +0.0019 +- 0.0151 | -0.0274 +- 0.0118 | bounded-compatible |
| 1.10 | 2 | C | -0.0020 +- 0.0080 | +0.0150 +- 0.0155 | bounded-compatible |
| 1.10 | 2 | T | +0.0153 +- 0.0080 | -0.0074 +- 0.0114 | bounded-compatible |
| 1.10 | 9 | F | +0.0096 +- 0.0060 | -0.0024 +- 0.0044 | bounded-compatible |
| 1.10 | 9 | H | +0.0003 +- 0.0141 | +0.0008 +- 0.0107 | bounded-compatible |
| 1.10 | 9 | Z | +0.0062 +- 0.0169 | -0.0001 +- 0.0123 | bounded-compatible |
| 1.10 | 9 | C | -0.0130 +- 0.0173 | +0.0129 +- 0.0110 | bounded-compatible |
| 1.10 | 9 | T | +0.0041 +- 0.0159 | +0.0077 +- 0.0117 | bounded-compatible |


### 6.4 G-U, compact U(1) (36 chains, all finished)

#### G-U: compact U(1), H(d,n)
| beta | n | d -> 2d | H(d) | H(2d) | R | reading |
|---|---|---|---|---|---|---|
| 1.1 | 8 | 1 -> 2 | +0.9121 +- 0.0032 | +0.8295 +- 0.0059 | +0.0370 +- 0.0067 | decrement |
| 1.1 | 12 | 1 -> 2 | +0.9067 +- 0.0021 | +0.8250 +- 0.0093 | +0.0363 +- 0.0095 | decrement |
| 1.1 | 8 | 2 -> 4 | +0.8295 +- 0.0059 | +0.7649 +- 0.0291 | +0.0231 +- 0.0297 | no decrement |
| 1.1 | 12 | 2 -> 4 | +0.8250 +- 0.0093 | +0.7635 +- 0.0168 | +0.0203 +- 0.0192 | no decrement |
| 1.5 | 8 | 1 -> 2 | +1.3159 +- 0.0041 | +1.2514 +- 0.0081 | +0.0145 +- 0.0091 | no decrement |
| 1.5 | 12 | 1 -> 2 | +1.3256 +- 0.0039 | +1.2451 +- 0.0107 | +0.0305 +- 0.0114 | no decrement |
| 1.5 | 8 | 2 -> 4 | +1.2514 +- 0.0081 | +1.2311 +- 0.0268 | -0.0297 +- 0.0280 | no decrement |
| 1.5 | 12 | 2 -> 4 | +1.2451 +- 0.0107 | +1.2473 +- 0.0340 | -0.0522 +- 0.0357 | no decrement |
| 2.0 | 8 | 1 -> 2 | +1.8149 +- 0.0048 | +1.7533 +- 0.0138 | +0.0116 +- 0.0146 | no decrement |
| 2.0 | 12 | 1 -> 2 | +1.8248 +- 0.0050 | +1.7705 +- 0.0106 | +0.0044 +- 0.0117 | no decrement |
| 2.0 | 8 | 2 -> 4 | +1.7533 +- 0.0138 | +1.7379 +- 0.0970 | -0.0346 +- 0.0980 | no decrement |
| 2.0 | 12 | 2 -> 4 | +1.7705 +- 0.0106 | +1.7188 +- 0.0541 | +0.0017 +- 0.0551 | no decrement |

### 6.5 Readings under the fixed rules (CHECKED by the author against analyze.py output only)

- G-M, (M) itself: all 20 (beta, m, pin) sequences at lambda = 1 are bounded-compatible; none shows GROWTH. All
  values are small. Two n = 4 values exceed three errors (+0.0204 +- 0.0064, pin T, beta = 1, m = 9;
  -0.0116 +- 0.0036, pin T, beta = 1.1, m = 2); neither persists at n = 6, 8, 12. The largest |qhat| is 0.0338 +- 0.0121 (beta = 1, m = 9, pin Z, n = 8, 2.8 errors), and it
  falls to -0.0065 +- 0.0092 at n = 12. Every Mhat at n = 8 is unresolved in sign at three errors. The lambda
  shape at m = 2, n = 6 is flat at noise level for pins F and Z. So the guide finds no pin, among flat, Haar,
  fully frustrated, equilibrium-cut and holonomy -1, for which the curvature inside (M) is visibly nonzero or
  growing, at either end of [1, 1.1], at thickness 9 or 2. G-M2 (n = 12) agrees: 20 of 20 bounded-compatible.
- G-S: on [1, 1.1] only height 1 is in the window. All 9 in-window pairs (d = 1 -> 2) are favourable, with
  R from 0.159 to 0.324. H(1, n) is 0.17-0.34 and falls slowly with n; H(2, n) and H(4, n) are zero within
  0.0042 at all 18 points, so all 9 parents at d = 2 are outside the window. On [1, 1.1] the windowed (S) is
  thus, in the guide, the statement "the height-1 O(4) parent is ordered and every thicker slab is disordered",
  which is (W_m) at m = 2.
- G-P: the height-2 slab reads DISORDERED-compatible at beta = 1.2 and 1.4. At 1.6 H(2, n) = 0.081, 0.020, 0.010
  for n = 8, 12, 16 (unresolved by the rule; falling with n). At 1.8 H(2, n) = 0.509, 0.477, 0.453 (unresolved by
  the rule, because H(2,16) is below H(2,8) by more than three errors; large and slowly falling). Reading, guide
  only: the height-2 slab orders between beta = 1.6 and 1.8. Above that coupling (2), (2h) and (W_2) are false
  (q_2 = n H(2,n)/2 grows), so any fixed-thickness route needs m to grow with beta. On [1, 1.1] there is a margin.
- G-U (T1 control): see the table. Compact U(1) at beta = 1.1, 1.5, 2.0 has H(2, n) and H(4, n) of order one and
  stable in n; on every (2, 4) pair the reading is "no decrement". At beta = 1.1 the (1, 2) pairs show a small
  decrement (R = 0.037 +- 0.007), which is a height-one effect and does not persist at (2, 4). So in U(1) (W_m)
  fails at every m tested, on the same interval [1, 1.1] where SU(2) reads H = 0 at heights 2 and 4. The guide
  thus confirms that any proof of (W_m) on [1, 1.1] must use the non-Abelian structure at that very coupling.

Raw data: gm.jsonl, gm2.jsonl, gs.jsonl, gp.jsonl, gu.jsonl in the scratch folder cmtei-windowcov-opus/, with
pslab.c, uslab.c, run_guide.py, run_u1.sh, analyze.py. Each chain ran under nice with one thread; peak memory
was not recorded (largest lattice 9 x 12^3 sites, about 57,000 links, under 10 MB by allocation size).

## 7. First unproved step, exactly

Neither a proof nor a counterexample of (S) on an order-one interval is given. With Lemmas R and R2, the first
unproved step can be stated in a form weaker than (M):

(W_2) on I_* = [1, 11/10]: for every eps > 0 there is A'(eps) such that H(D, n; beta) <= eps for every
beta in I_*, every integer D >= 2 and every n >= max(3, A'(eps) D), for the homogeneous SU(2) Wilson slab.

(W_2) gives (S) on I_* with s' = 2, c = 1/2, on every window [eps_0, h_1] with eps_0 > 0 (Lemma R). (W_m) with a
larger m gives it with s' = m. (M) implies (W_9) (Lemma R2). The guide reads H(2, n) = H(4, n) = 0 within 0.0042
throughout [1, 1.1] and finds the height-2 slab ordering only between 1.6 and 1.8, so (W_2) is not contradicted and
has a margin. A proof needs an upper bound on the wall-charge variance q_D = o(n/D), uniform in D. The only route
I found is exponential x_1-clustering of the slab (§4), which is the lattice mass-gap property at beta in
[1, 1.1], beyond the record's KP edge 0.816. The U(1) control shows that this input must be non-Abelian at the
same couplings (§5 T1, §6 G-U).

Kill rule (FINISH rule 13 (c)). This round proves no lemma at a named coupling in [1, 11/10] or in another named
order-one interval. §1 and §2 are coupling-free identities and implications. The line ends under the rule as
written in the brief. The committee may decide whether the restatement (W_2) changes that.

## 8. Verification record

- No finite computation is a proof step in this note, so the Lean 4.36.0 kernel checked nothing for this row.
  No Lean job was started on the Mini, and there is no #print axioms output.
- Proofs in §1 and §2 and the bound of §4 (clustering implies q_D <= C beta^2 n^4 e^{-kappa floor(n/2)}) are
  written by the author. No other model has checked them.
- Numerical constants in §4 and T3 (u, e^beta/b_0, 1 - e^{-2 beta}, the floor base of (8)) were computed with
  scipy Bessel functions in double precision. They are used only for illustration. No inequality in a proof rests
  on them.
- Every guide number is a Monte Carlo estimate. Totals: 184 (G-M) + 40 (G-M2) + 54 (G-S) + 24 (G-P) + 36 (G-U)
  chains, all finished. The sampler reproduced two values on record before the grid (§0). The guide is a
  falsifier only. It proves no inequality.
- Not done: a slab-with-pin version of the KP input at beta <= 0.816 (T2 is ARGUED); any upper bound on H at
  beta >= 1; any exact or certified computation of a counterexample.

RESULT: PROVED the exact two-seam identity q_{m,z} = -(beta^2/3) E[I_a . I_b] at every pin and every lambda, and
the reduction that (S) holds on every window [eps_0, h_1] with eps_0 > 0 once the homogeneous slabs of height at
least m have vanishing stiffness on wide boxes ((W_m)). (W_m) is implied by (M) and needs no adversarial pins.
FAILED to prove (S), (M), (13) or (W_m) at any coupling in [1, 11/10]. FAILED to find a counterexample. The
unwindowed (S) is ARGUED false at every confining order-one coupling (wall-bound adjoint floor), but not proved.
GUIDE (not proofs): (M) bounded-compatible on all 20 (beta, m, pin) sequences under both the primary and the n = 12 rule, with no growth for flat, Haar,
frustrated, equilibrium-cut and holonomy -1 pins at m = 2, 9 and n = 4 to 12. All 9 in-window (S) pairs on
[1, 1.1] are favourable, and only height 1 enters the window there. The height-2 slab orders between beta = 1.6
and 1.8. U(1) shows no decrement at heights 2 to 4 for beta = 1.1 to 2. T1: the SU(2)-only step is the zero mean
pinned seam current used in sewing. T2: at beta <= 0.816 (M) holds and the windowed (S) is vacuous on wide boxes
(ARGUED from the record's KP). T3: floor (8) is below 1e-37 on [1, 1.1] and never enters the window. The first
unproved step is (W_2) on [1, 11/10]: H(D, n; beta) -> 0 as n/D -> infinity, uniformly in D >= 2, for the SU(2)
Wilson slab. No lemma at a named order-one coupling was proved, so under rule 13 (c) the line ends.

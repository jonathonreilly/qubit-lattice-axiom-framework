# Attack notes (Claude, session of 2026-12-22)

Status words: PROVED = complete argument in this file (or a cited, checked result). ARGUED = reasoned, not a proof.
GUIDE = numbers for orientation only. GUESS = no argument.

## 0. Bottom line (kept current)

**The mass gap on R^4 is NOT proved here, and the crux is not moved.** Nothing below shows that any defect is small at order-one
coupling at a fixed physical size, and I found no route to that.

What the file does contain. "Left as mine" means that neither I nor the referees found it earlier in the record, in the _astra-thread
notes or on the web. That is a text search, not a guarantee.

*How to read it.* The main new result is Theorem S, section 12; it uses section 8 (8.2 to 8.4 and the arguments of 8.6 (c) and 8.7) and the inputs listed in 12.2. Section 10 uses section 2, and one remark in section 9 uses the argument of Lemma W3; otherwise sections 2 to 4, 8 and 9 are independent of each other. None of sections 2 to 10 uses the public constructions. Sections 7 to 7c say what failed.

| Where | Result | Status | Who had it before | Left as mine |
|---|---|---|---|---|
| 12 | Theorem S. SU(n) on R^2 x T^2 with a 't Hooft twist through a thin torus of small **fixed physical** size: a gap above the lowest state of every sector of electric flux, and a string tension bounded below, both with constants **uniform in the cutoff** along the lattices of the matched family | PROVED GIVEN the November 2026 construction and the statements of row 2453 listed in 12.2 (the parts it uses most directly were read by me and by one fresh referee each; no failing step found; not checked in Lean) | the gap without flux along the long circle, uniform in the cutoff: row 2453; a tension at fixed lattice size: Misumi; spreading a vortex over a wide tube, with bounds that depend on the cutoff: twist37.md, vortex44.md in _astra-thread; from flux energy to an area law: Tomboulis and Yaffe, Kanazawa; the statement as a target, and a sketch of the step from a vortex weight and a uniform gap to a tension: row 669, Lemma 5; the physical picture: Tanizaki and Unsal | the lower bound on the tension (a vortex weight that does not depend on the cutoff); the gap in the sectors with flux |
| 8 | Theorem W. SU(2) (also SU(N)) Wilson theory on (Z/n)^2 x Z^2 with a 't Hooft twist in the thin plane has, for beta >= beta_0(n), a gap uniform in the two long directions (on states without flux along the long circle; with it for long circles), an area law and a unique limit | PROVED | in substance T. Misumi, arXiv:2612.00849 (1 Dec 2026); the version at fixed small physical size (no flux along the long circle) is in row 2453, see 12; the plan is in row 737 | a short self-contained proof without an expansion, for every finite base side, in both flux sectors |
| 2-4 | Theorems N and D. The doubling step for the electrically neutral trace, with constant 1/300; all 63 twist ratios are then within O(defect) of 1, or all are O(defect) | PROVED | criterion and dichotomy: row 737. The better trace Theta of 2.9, with its contraction (1/100, factor 70) and the neutral gap from one box: rows 731/732 (there W_kappa), 2281 section 6.2, 2432 Theorem 3 (c). Two-sided bounds on all twist ratios on another box shape: row 1161 | the contraction for the neutral traces N_j themselves; bounds on all 63 ratios in terms of Phi_ev(D) alone |
| 9, 10 | Theorem E, Proposition 10. Other one-box starting conditions | PROVED | for large boxes better ones are on file (row 2463, critic141.md) | Theorem E from u >= 2 on; the form of Proposition 10 with the traces N_j |
| 7c | Every trace that is positive in all four time directions contains the untwisted box, with its zero modes, at maximal weight | PROVED (five lines) | row 731, Proposition CL (the three traces symmetric in the axes); critic141.md, section 5 (planes through one axis) | the statement without assuming axis symmetry |
| 8.9 | With unequal thin sides pure SU(2) itself loses the gap of Theorem W. With equal thin sides the gap in units of the side is not monotone | ARGUED (one loop, Monte Carlo); the second statement GUIDE | the mechanism (tachyonic instability of the twisted vacuum), and for SU(N) with equal sides the condition N ~ 1/g | the shape condition for unequal sides, and its use as a test sharper than U(1) |
| 11 | Hand checks of unchecked results on file: Theorem 36 of row 2463; critic141.md sections 1, 2; row 2453, the chain that leads to (2396), (2406) and to sections 713-724 | - | - | they hold, or no failing step was found; for row 2453 a fresh referee found the same on sections 609-659 and another on 713-724; one bound in critic142.md is not proved by its text |

**The reduction after these checks.** Let F be log Z or log Theta (2.9; Theta needs no assumption on the electric fluxes). Any one of these, at one box, gives a gap
(for Theta: on electrically neutral states) at that coupling, of order 1/(size of the box), on every cube of integer side at least a fixed multiple of the box: the largest side of the box itself for (E0) to (E2)
(row 2245 section 1; critic141), a larger fixed multiple for (E3) and (E4) (96u for (E4)). For Theta, (E0) is row 2281 section 6.2 and row 2432, Theorem 3 (c). The last column is the largest side needed
for SU(2) in units of 1/sqrt(sigma), by a dilute-gas GUIDE with remembered masses.

| | Condition | Valid for | Source | Side |
|---|---|---|---|---|
| (E0) | 16 F(D^4) - F((2D)^4) <= 1/100 | D >= 3 | the brief, row 2080 | 6.6 |
| (E1) | 2F(D,(2D)^3) - F((2D)^4) <= 1/100 | D >= 3 | row 2431 | 4.5 |
| (E2) | excited sum of time M on the cube (2M)^3 at most 1/50 | M >= 64 | critic141.md section 2 | 4.0 |
| (E3) | 2F(T,(2T)^3) - F((2T)^4) <= 1/18 | T above a numerical constant | row 2463, Theorem 36 | 3.8 |
| (E4) | (3/2)F(2u,(3u)^3) - F((3u)^4) <= 1/120 (for large u: 1/85, Theorem 36) | u >= 2 | section 9 | 3.5 |

So the target can be weakened by a factor of about two in box size. That is a gain in constants only. All these conditions fail at weak coupling, and they have to: free fields with twisted
periodicities satisfy every structural fact used, at every scale (section 7).

Sections 7 to 7c list the approaches to the crux that failed, with reasons. Section 14 says what is weak or unchecked. Section 13 is the referee history. Referees 1 to 4 and 6 each found a missed credit or an overstatement in the version they were given; those are corrected, one of them (Lemma 5 of row 669) only on the second request. Referee 5 checked the part of row 2453 on which section 12 rests, and found no step that fails. Referee 6 read the whole file and found no step that fails.

## 1. What I read

BRIEF.txt; record/library/cmtev-skeleton-r1.md; gap-obstruction-inventory.md; next-plan-2564 and its log rows 2556-2569; the head of the _astra-thread README; the rows cited below. For
sections 8 to 12 also ym4d-fresh-attack-astra63/build.md (row 2453; the sections listed in section 11, item 5), ym4d-method-transfer-1214-astra63/transfer.md (Theorem 36), and
_astra-thread/research/mass-gap/ym4d-20261215/followup/critic141.md, critic142.md, orientation141.md. These three notes are called critic141, critic142, orientation141 below.

## 2. Theorem N: the doubling step holds for the neutral trace alone

STATUS: PROVED (hand proof below; constants certified with exact fractions in work/constants.py; twist algebra tested
exactly on random data in work/algebra.py). Referee history in section 13. A better trace is in 2.9.

### 2.1 Setting

- Torus with integer sides x = (x_1, x_2, x_3, x_4), all x_i >= 3. SU(2) Wilson weight, one fixed beta >= 0.
- Twist: e = (e_ab) in F_2^6, one bit per coordinate plane {a,b}. Z^e(x) is the partition function in which U_p is
  replaced by -U_p for the plaquettes p in the planes {a,b} with e_ab = 1 that sit at (x_a, x_b) = (0,0) (all values of
  the other two coordinates). Z^0 = Z. Every Z^e(x) is the integral of a positive function, so Z^e(x) > 0.
- E_j = the 8 twists supported on the three planes containing axis j. **Neutral trace along j:**
  N_j(x) = (1/8) sum over e in E_j of Z^e(x).
- **M(x) = max over j of log N_j(x).** This maximum over the four axes is the device that makes the step work.
- D_i x = x with side i doubled; 2x = all sides doubled.
- a_i(x) = 2M(x) - M(D_i x),  A(x) = 16 M(x) - M(2x).
- On a cube all four N_j agree by symmetry. Write N(D) for the common value; then A = Phi_ev(D) = 16 log N(D) - log N(2D).

*Frame i.* Take axis i as time. The slice is the 3-torus x^i formed by the other three sides. Write a twist as (k,B):
k_a = e_ia (electric part) and B_a = e_bc where {a,b,c} are the three axes other than i (magnetic part). Let T_B be the
Wilson transfer operator on gauge-invariant functions on the slice, with the magnetic twist B in its spatial weight, and
let C_a flip the sign of all direction-a links at x_a = 0. For chi in F_2^3 put P_chi = (1/8) sum_k (-1)^{k.chi} C^k and

  Z^(i)_{chi,B}(x) = Tr(P_chi T_B^{x_i}) = (1/8) sum_k (-1)^{k.chi} Z^{(k,B)}(x).      (1)

*Inputs* (standard; on file and checked: gap-transfer.md, rows 671, 698, 699; twisted version (TM-tw), check row 732).
- (T1) T_B is positive and trace class, because every character coefficient of exp(beta tr U / 2) is nonnegative.
- (T2) The C_a are commuting unitary involutions and commute with T_B.
- (T3) Z^{(k,B)}(x) = Tr(C^k T_B^{x_i}).
- (T4) T_0 has a strictly positive continuous kernel, so its largest eigenvalue lambda_0(x^i) is simple and its
  eigenvector is fixed by every C_a.

By (T1), (T2), Z^(i)_{chi,B}(x) = sum over the eigenvalues mu of T_B on the range of P_chi of mu^{x_i} >= 0.
Also N_i = Z^(i)_{0,0}.

### 2.2 Lemma 1 (domination; row 1161, inequality (3))

Z^(i)_{chi,B}(x) <= Z^(i)_{0,B}(x) <= Z^(i)_{0,0}(x) for all chi, B.

*Proof.* The first inequality is (1) with all Z^{(k,B)} > 0. For the second, let the spatial axes be j, l, n. Then
Z^(i)_{0,B} = (1/8) sum over the bits e_ij, e_il, e_in of Z^e, with e_ln = B_j, e_jn = B_l, e_jl = B_n fixed. Change to
frame j. There e_ij is an electric bit, e_jn and e_jl are electric bits with fixed values, and the remaining three bits
are magnetic. For fixed magnetic bits B', the average over e_ij gives
Tr(Pi C T_{B'}^{x_j}) with Pi = (1 + C_i)/2 a projection commuting with T_{B'} and C a product of the involutions C_l, C_n
prescribed by e_jl, e_jn. Since Pi T_{B'}^{x_j} >= 0 and C is unitary, this is at most Tr(Pi T_{B'}^{x_j}), the same
expression with e_jn = e_jl = 0. So setting B_l = B_n = 0 does not lower Z^(i)_{0,B}. Repeating in frame l removes e_ln. QED

### 2.3 Lemma 2 (crossing; Proposition X16 of row 731)

For j != i let X_ij be the 16 pairs (chi,B) with chi_j = 0 and B_j = 0. Then
N_j(x) = (1/4) sum over (chi,B) in X_ij of Z^(i)_{chi,B}(x).

*Proof.* N_j averages over e_ij, e_jl, e_jn with the other three bits zero. In frame i, e_ij is electric and its average
is the projection onto chi_j = 0. The bits e_jl = B_n and e_jn = B_l are magnetic, and B_j = e_ln = 0. So
N_j = (1/4) sum over B_l, B_n of sum over chi with chi_j = 0 of Z^(i)_{chi,B}. QED

### 2.4 Lemma 3 (weights)

Fix i, write t = x_i and lambda_0 = lambda_0(x^i). Every eigenvalue mu of every T_B on the slice x^i satisfies
mu <= lambda_0. So the weights q = (mu/lambda_0)^t lie in [0,1], and for r = 1, 2, 4

- N_i(x with x_i = rt) / lambda_0^{rt} = sum of q^r over the sector (0,0), where one weight (the vacuum) equals 1;
- N_j(x with x_i = rt) / lambda_0^{rt} = (1/4) sum of q^r over the sixteen sectors of X_ij, for j != i.

*Proof.* If mu belongs to the sector (chi,B), then for every integer s >= 3, mu^s <= Z^(i)_{chi,B} <= Z^(i)_{0,0} at time
s, which is at most lambda_0^{s-3} times its value at time 3. Take s-th roots and let s -> infinity. The two formulas are
(1) and Lemma 2; the weights do not depend on r because the slice is the same. QED

### 2.5 Lemma 4 (cap)

If q_1 >= q_2 >= ... lie in [0,1] and sum q_n <= 4 + s with 0 <= s <= 1, then sum q_n^2 <= 4 + s^2.

*Proof.* Let q* = (1,1,1,1,s,0,0,...). Every partial sum satisfies Q_m <= Q*_m: for m <= 4 because q_n <= 1, for m >= 5
because the total is at most 4 + s. For a nonincreasing nonnegative sequence p, Abel summation gives
sum p_n (q*_n - q_n) = sum (p_m - p_{m+1})(Q*_m - Q_m) >= 0. With p = q and then p = q*:
sum q_n^2 <= sum q_n q*_n <= sum (q*_n)^2 = 4 + s^2. QED

### 2.6 Proposition 5 (one axis)

For every box x and axis i: a_i(x) >= 0, and a_i(x) <= 1/36 implies a_i(D_i x) <= 2.16 a_i(x)^2.

*Proof.* Put E_r = exp(M(x with x_i = rt)) / lambda_0^{rt} for r = 1, 2, 4. This is the maximum over j of the four
quantities in Lemma 3. Hence:

(a) E_r >= 1, from j = i.
(b) E_2 <= E_1, since q^2 <= q for every weight.
(c) Write E_1 = 1 + d, d >= 0, and z = a_i(x) = 2 log E_1 - log E_2. By (b), z >= log E_1 >= 0, so d <= e^z - 1.
(d) If 4d <= 1 then E_2 <= 1 + 4d^2. For j = i the weights other than the vacuum sum to at most d, so their squares sum
    to at most d^2. For j != i the sixteen sectors have sum q <= 4 + 4d, and Lemma 4 with s = 4d gives sum q^2 <= 4 + 16d^2.

Let z <= 1/36. By (c), d <= e^{1/36} - 1 < 0.02817, so (d) applies and
z >= 2 log(1+d) - log(1+4d^2) >= (2d - d^2) - 4d^2 = d(2 - 5d).
Hence d <= z/(2 - 5 x 0.02817) < 0.01495, and then 2 - 5d >= 1.9252, so

  d <= z / 1.9252.                                                                      (2)

Finally a_i(D_i x) = 2 log E_2 - log E_4 <= 2 log E_2 <= 8 d^2 <= (8/1.9252^2) z^2 < 2.16 z^2. QED

*Why the coefficient 1/4 does no harm.* It allows sum q^2 up to 4 + 16 d^2 instead of 1 + d^2. That costs a factor 4 in
the constant. It does not destroy the squaring, because the maximum over axes keeps E_r >= 1, and domination keeps every
weight at most 1.

### 2.7 Theorem N

**For every beta >= 0 and every box x with integer sides >= 3: A(x) >= 0, and A(x) <= 1/300 implies
A(2x) <= 270 A(x)^2 <= 0.9 A(x). On cubes: Phi_ev(D) <= 1/300 implies Phi_ev(2D) <= 270 Phi_ev(D)^2.**

*Proof* (scheme of row 2080, with M in place of log Z). For any order (i1,i2,i3,i4) of the axes, telescoping gives
A(x) = 8 a_{i1}(x) + 4 a_{i2}(D_{i1}x) + 2 a_{i3}(D_{i1}D_{i2}x) + a_{i4}(D_{i1}D_{i2}D_{i3}x).               (3)
All terms are >= 0. Taking i last, and writing y for any box: a_i(D_j D_l D_n y) <= A(y). By Proposition 5, with c = 2.16,

  A(y) <= 1/36  implies  a_i(2y) <= c A(y)^2.                                              (4)

Also A(D_i y) = 2A(y) - 16 a_i(y) + a_i(2y), directly from the definitions. So if A(y) <= 1/36,
1 + c A(D_i y) <= (1 + c A(y))^2.

Let s = A(x) <= 1/300, x_0 = x and x_k = D_k x_{k-1} for k = 1, 2, 3. By induction A(x_k) <= ((1+cs)^{2^k} - 1)/c. With
cs <= 0.0072 the four bounds are at most 0.00334, 0.00670, 0.01348, 0.02735, all below 1/36, so the induction runs and (4)
applies at every x_k. By (3) at 2x, and since D_1...D_k(2x) = 2x_k,

  A(2x) = 8a_1(2x_0) + 4a_2(2x_1) + 2a_3(2x_2) + a_4(2x_3) <= c [8A(x_0)^2 + 4A(x_1)^2 + 2A(x_2)^2 + A(x_3)^2].

Write A(x_k) <= 2^k r_k s, where r_k = ((1+cs)^{2^k} - 1)/(2^k cs) increases with s. At cs = 0.0072 the r_k are 1, 1.0036,
1.01086, 1.02557, and the right side is at most 2.16 (8 + 16 r_1^2 + 32 r_2^2 + 64 r_3^2) s^2 < 268.2 s^2. QED

*Other groups.* The same proof works for any compact group with the Wilson weight and a finite central subgroup of order
a in place of {1,-1}: the coefficient 1/4 becomes 1/a^2, the cap becomes a^2 and the constants change. For a = 1 this is
the original statement for Z. For a = 3 the scheme contracts from about 1/603 (work/constants.py).

### 2.8 Numerical checks (they test the algebra and the inequalities; they prove nothing about SU(2))

- work/algebra.py: Lemma 2, formula (7) and the identities of section 4 hold exactly on random rational data for all axis
  labellings.
- work/ising_doubling.c: the 2D Ising analogue (0-form Z_2, two axes, cap 2), exact torus partition functions, 120
  couplings, sides 3-14 and their doubles and quadruples. Formula against enumeration: 1e-12. The one-axis ratio
  a_i(D_i x)/a_i(x)^2 stays at or below 0.50 (proved bound 1.05), and A(2x)/A(x)^2 at or below 0.33 (proved bound 6.6), in both
  the disordered and the ordered phase. In the ordered phase the full defect stays near 3 log 2 = 2.08 while the neutral
  defect is below 1/75. (A first run showed a ratio 5.1. That was rounding noise at a_i ~ 1e-7. Recomputed with 60 digits,
  work/ising_hp.py, it is 0.4985. The two quoted maxima are printed when the program is called with the noise cutoff 1e-5.)
- work/z2gauge3d.c: 3D Z_2 lattice gauge theory on 3x3x4, six couplings on both sides of the transition: spectra of the twisted
  transfer operators positive, all 8 twisted partition functions agree between frames to 4e-14, no sector exceeds the
  neutral one.

### 2.9 A better symmetric trace (not mine: W_kappa of row 731, later critic141, section 1; checked by hand)

For e in F_2^6 let Pf(e) = e_12 e_34 + e_13 e_24 + e_14 e_23 mod 2, and

  Theta(x) = (1/8) sum over e of (-1)^{Pf(e)} Z^e(x).                                          (1a)

*Facts.* (i) Every permutation of the axes permutes the three terms of Pf, so Theta is a symmetric function of the sides. (ii) In frame i, Pf(e) = k.B. So by (1)
Theta(x) = sum over B of Tr(P_B T_B^{x_i}), the sum of the eight sectors chi = B: **a genuine trace in all four frames, with coefficient 1.** (iii) By 2.4 all its eigenvalues are at
most lambda_0(x^i), and the vacuum (sector chi = B = 0) is one of them. (iv) N_i <= Theta, because N_i is the sector chi = B = 0.

The proofs of the original doubling step (row 2080), of Theorem OF (row 2431), of Theorem 36 (row 2463) and of section 9 use only these properties of F = log Z: symmetry in the sides, integer
multiplicities, weights in [0,1], and top weight 1. So they hold for F = log Theta with the same constants; for instance 16 log Theta(D) - log Theta(2D) =: Phi_Theta(D) <= 1/100 implies
Phi_Theta(2D) <= 70 Phi_Theta(D)^2. By (iv) the excited sum of Theta bounds the neutral excited sum, so the conclusion is a neutral gap, as in section 3, without Lemmas 2 and 4.

All of this is on file. Theta is W_kappa, the "kappa" or "Pfaffian" trace of the record: rows 731/732 (gap-flux-exercise.md, C5, 8.3, 8.4: Lemma W there is (i) to (iii), Theorem S-w carries a bound on the excited sum from one
box to all larger ones), rows 737 and 1161, row 2281 section 6.2 (the contraction just stated, with the same constants), row 2432 Theorem 3 (c) (the gap from one box), and Lean (Stage0 kappaWeight; Stage3 rectangularTorusData; I
did not compile it). In the continuum: Aharony, Seiberg, Tachikawa, arXiv:1305.0318 (cited by referee 3; I did not open it). I took it for critic141's until referee 3 found the older source.

*Compared with Theorem N.* Theta does the same job with better constants. In a dilute gas with weight w per wrapped plane (GUIDE) Theta = 1 + 6w and Z = 1 + 6w, against 1 + 3w for each N_j, so
for a confining theory the box is the same as for Z. What Theorem N and Theorem D still add is the statement about the 63 twist ratios.


## 3. What Theorem N gives

### 3.1 Uniform neutral gap (PROVED)

Suppose s_0 = Phi_ev(D) <= 1/300 and put m = (1/D) log(1/(270 s_0)) >= 0.105/D. For every k >= 0 the transfer operator on
the spatial cube (2^{k+1}D)^3, restricted to neutral states, has first excited eigenvalue at most e^{-m} lambda_0, and the
neutral excited sum at time 2^k D is at most (270 s_0)^{2^k}/519.

*Proof.* Theorem N gives s_k = Phi_ev(2^k D) <= (270 s_0)^{2^k}/270. Put L = 2^k D and take the time axis last in (3):
the loss at the box (L; (2L)^3) is at most s_k <= 1/300. By (2), E_1 = 1 + d with d <= s_k/1.9252, and d bounds the neutral
excited sum at time L, hence also (lambda_1/lambda_0)^L. So log(lambda_0/lambda_1) >= (1/L)[2^k log(1/(270 s_0)) + log 519]
>= m. QED

### 3.2 Gap in infinite volume (PROVED, given Theorem EV-L of row 731, checked in row 732)

EV-L(d) needs boxes L_i -> infinity and times n_i <= L_i/2 with neutral excited sum -> 0 and neutral gap >= m. Take
L_i = 2^{i+1}D and n_i = 2^i D and use 3.1. Conclusion: every limit point of the periodic states on L_i^4, at this fixed
beta, satisfies |<FH> - <F><H>| <= |F| |H| e^{-md} for bounded local gauge-invariant functions F, H of contractible loops
separated by a distance d along any axis.

### 3.3 Continuum reading (PROVED as an implication; corrected after the referee)

Along cutoffs a_n -> 0 with beta_n -> infinity, suppose Phi_ev(l/a_n; beta_n) <= 1/300 at one fixed physical side l. The
sup-norm bound of 3.2 is useless for renormalised fields, whose sup norms diverge. Use the gap itself. By 3.2 the transfer
operator of each limit state has no spectrum in (e^{-m_n}, 1) on the space generated by local functions of contractible loops,
m_n >= 0.105 a_n / l. By reflection positivity the connected function G_F(t) = <theta F . F>(t) - |<F>|^2 is then a sum of
e^{-tE}, E >= 0.105/l in physical units, with nonnegative weights. Hence, for physical times t, t_0 >= 0,

  G_F(t + t_0) <= e^{-0.105 t / l} G_F(t_0).

Only correlation functions at the fixed distance t_0 enter, so this passes to every limit in which G_F(t_0) (with its own
renormalisation factor) stays bounded. **The hypothesis is exactly what nobody can prove.**

### 3.4 It follows from the old condition (PROVED)

Z(D) = sum over chi of Z_{chi,0} >= N(D), so Phi_ev(D) <= Phi(D) + log(Z(2D)/N(2D)). Let S(t) be the full excited sum
(charged states included) on (2D)^3. The last-axis loss of the full trace is at most f = Phi(D), so its purity is at least e^{-f} >= 1 - f,
hence the vacuum carries probability at least 1 - f and S(D) <= f/(1-f). Then S(2D) <= S(D)^2, and

  Phi_ev(D) <= Phi(D) + Phi(D)^2/(1 - Phi(D))^2.

If Phi(D) <= 1/100, three steps of the old doubling law give Phi(8D) <= 8.3e-4, so Phi_ev(8D) <= 8.4e-4 < 1/300.


## 4. Theorem D: all fluxes light or all fluxes heavy, decided by one number

STATUS: PROVED (hand proof below; the finite classification and all identities checked in work/algebra.py).
The dichotomy itself is 't Hooft's (1979) and is on file as row 737, R4-R6 and row 1161, (22), with the persistence of the case.
What is added here is the direct derivation from Phi_ev and the O(Phi_ev) bounds on all 63 ratios. "(C)" is only a label: the
bounds give a flux energy of order 1/D, not one that grows with the side. No area law is proved.

**Theorem D.** Let s = Phi_ev(D) <= 1/300. Exactly one of the following holds.

- **(C)** |Z^e(D)/N(D) - 1| <= 3s for the 62 nonzero twists other than the one with all six bits on, and <= 20s for that one;
  also Z(D)/N(D) - 1 <= 3.3 s.
- **(Dc)** Z^e(D)/N(D) <= 2.7 s for all 63 twists e != 0, and Z(D)/N(D) >= 7.9.

So for any one plane {a,b} the ratio R = Z^{ab}(D)/Z(D) is above 0.97 in case (C) and below 0.002 in case (Dc). The same case
holds at every cube 2^k D, k >= 0, with s replaced by Phi_ev(2^k D).

**Corollary.** Phi_ev(D) <= 1/300 and R > 1/2 for one plane at the same D imply Phi(32D) <= 1/100, the original condition.

*Notation for the proof.* rho^(i)_{chi,B}(y) = Z^(i)_{chi,B}(y)/lambda_0(y^i)^{y_i}, a sum of weights q in [0,1]. Let
1 + d_i(y) = e^{M(y)}/lambda_0(y^i)^{y_i}; by (2), d_i(y) <= a_i(y)/1.9252 when a_i(y) <= 1/36. By Lemma 1 every
rho^(i)_{chi,B}(y) <= rho^(i)_{0,0}(y) <= 1 + d_i(y).

*Path boxes.* These are the boxes D_1...D_r(2^k D, ..., 2^k D) with r = 0,1,2,3 and k >= 0. By the proof of Theorem N,
A(y) <= 1/36 at each of them.

### 4.1 Step 1: near-integrality

Let y be a path box and i != j. By (3) with i first and j second, a_i(y) <= A(y)/8 and a_j(D_i y) <= A(y)/4. The weights
q of the sixteen sectors X_ij at time y_i satisfy

- sum q = 4N_j(y)/lambda_0(y^i)^{y_i} <= 4(1 + d_i(y));
- sum q^2 = 4N_j(D_i y)/lambda_0(y^i)^{2y_i} >= 4/(1 + d_j(D_i y)), because N_j(D_i y) >= lambda_0((D_i y)^j)^{y_j}
  = e^{M(D_i y)}/(1 + d_j(D_i y)) and e^{M(D_i y)} >= N_i(D_i y) >= lambda_0(y^i)^{2y_i}.

So h := sum q(1-q) <= 4(d_i(y) + d_j(D_i y)) <= 4 (3/8) A(y)/1.9252 < 0.78 A(y) <= 0.0217. Hence sum min(q,1-q) <= h/(1-2h) =: th,
with th <= 0.82 A(y) <= 0.0228 in general and th <= 0.79 s at the cube y = (D,D,D,D).

Similarly sum q >= 4/(1 + d_j(y)). So the number of weights above 1/2 differs from 4 by less than 1: it is 4. A sector
cannot contain two of them, since its total is at most 1 + d_i(y). So **exactly four sectors of X_ij are "heavy"**
(rho within th of a weight-one level) and the other twelve are "light", with all deviations adding up to at most th. Let
H_ij(y) be the set of heavy sectors. It contains (0,0).

### 4.2 Step 2: the heavy set is a product of subgroups

Let {i,j,l,n} = {1,2,3,4}. Write elements of X_ij as (chi_l,chi_n,B_l,B_n) in F_2^4 and of X_ji as (s_l,s_n,t_l,t_n).
Expanding both sides in twists (work/algebra.py checks the labels) gives

  Z^(j)_{s,t} = (1/4) sum over (chi,B) in X_ij of (-1)^{s_l B_n + s_n B_l + t_n chi_l + t_l chi_n} Z^(i)_{chi,B}.      (5)

Divide by e^{M(y)}. The left side is within 0.03 of 0 or 1, and the right side is within 0.03 of a multiple of 1/4, so
the integers agree: for every v = (s,t), the sum of (-1)^{<v,h>} over h in H_ij is 0 or 4, and it is 4 exactly when v is
in H_ji. Let V be the set of v with value 4, that is, the annihilator of H_ij. Fourier inversion gives
1_{H_ij} = (1/4) sum over v in V of (-1)^{<v,.>} = (|V|/4) 1_{annihilator of V}. So |V| = 4 and
**H_ij is a subgroup of order 4, and H_ji is its annihilator.**

By Lemma 1, (chi,B) heavy implies (0,B) heavy, hence also (chi,0). So H_ij = K x L with K, L subgroups of F_2^2 (electric
and magnetic) and |K||L| = 4. Call y of type C if K = {0} for all i,j (heavy sectors: all (0,B)), and of type Dc if
L = {0} for all i,j (heavy sectors: all (chi,0)).

### 4.3 Step 3: a cube has type C or type Dc

On a cube everything is invariant under permutations of the axes, so K and L are invariant under l <-> n and do not
depend on i,j. The options are ({0}, all), (all, {0}) and (<e_l+e_n>, <e_l+e_n>). Exclude the last. In frame n the twists
{ij,il,in} and {ij,il} have the same magnetic part and differ by the electric bit e_in, so Z^{ij,il,in} <= Z^{ij,il} by
|Tr(C T^t)| <= Tr T^t. In frame i this says

  Z_{e_n,0} - Z_{e_n+e_j,0} - Z_{e_n+e_l,0} + Z_{(1,1,1),0} >= 0   (frame i).                (6)

In the third option Z_{e_n,0} is light and the two middle terms are heavy, so rho_{(1,1,1),0} >= 2 - 3 th > 1 + d_i, against
Lemma 1.

### 4.4 Step 4: the type does not change along the path

Let y be a path box of type C or Dc with y' = D_l y the next path box (or the next cube). Both obey Steps 1 and 2.

*Frame l.* The slice y^l is unchanged and the weights are squared, so heavy sectors stay heavy ((1-th)^2 > 1/2) and light
ones stay light. H_lj(y') = H_lj(y) for all j.

*Frame j != l, pair (j,l).* H_jl(y') is the annihilator of H_lj(y'). The annihilator of "all magnetic" is "all magnetic"
and that of "all electric" is "all electric". So H_jl(y') has the right type.

*Frame j != l, pair (j,i) with i != l.* Let n be the fourth axis. The remaining sectors have components along l and n.
From the previous line we know (e_n,0) and (0,e_n) in frame j. For a charge chi = e_l + s_n e_n in frame j, expanding in
twists gives

  Z^(j)_{chi,0} = (1/4) sum over B with B_j = 0 and over chi' with chi'_j = 1 of (-1)^{s_n B_i} Z^(l)_{chi',B}.      (7)

- Type C. At y, (e_l,0) is light in frame j, so by (7) with s_n = 0 (all signs +) the weights of those 16 sectors in
  frame l sum to at most 4(1.01) th < 0.1. At y' they are squared, so they sum to at most 0.01, and (7) makes both (e_l,0) and
  (e_l+e_n,0) light at y'. Also (e_n,0) is light. So K = {0} and L is everything: type C.
- Type Dc. In frame l the sectors (e_j,0), (e_j+e_i,0), (e_j+e_n,0) are heavy at y. At y' each still has weight at least
  (1-th)^2, so (7) with s_n = 0 gives rho^(j)_{e_l,0}(y') >= (3/4)(1-th)^2/1.01 > 0.7, so it is heavy. Also (e_n,0) is heavy. So K is
  everything: type Dc.

Four such steps lead from the cube 2^k D to the cube 2^{k+1}D, so all these cubes have the same type.

### 4.5 Step 5: the numbers at the cube

Frame i, side D, d = d_i <= (s/8)/1.9252 < 0.065 s, th <= 0.79 s. By symmetry write e*, f*, t* for rho_{chi,0} with one, two, three
nonzero components of chi. On a cube rho_{0,0} = 1 + d exactly, since N_i = e^M.

*Single plane.* Expressing (Z^0 + Z^{ij})/2 in frames i and l gives
Z^{ij}/lambda_0^D = sum over all chi of rho_{chi, B=e_n} = rho_{0,0} + e* - f* - t*.                    (8)

*Type C.* In X_ij the deviations add up to at most th, so 2e* + f* + (1 - rho_{0,e_n})^+ <= th. From (8), t* <= rho_{0,0} + e* -
rho_{0,e_n} <= d + th. So Z/N - 1 <= 3e* + 3f* + t* <= 4 th + d <= 3.3 s.
The two-plane average (Z^0+Z^{ij}+Z^{il}+Z^{ij,il})/4 equals rho_{0,0} + e* in frame i, and (1/4) sum over B in span(e_j,e_l)
and all chi of rho_{chi,B} in frame n. Hence the charged weights with these four B add up to at most
4 rho_{0,0} + 4e* - [rho_{0,0} + rho_{0,e_j} + rho_{0,e_l} + rho_{0,e_j+e_l}] <= 3d + 2 th <= 1.8 s. So Z^{(k,B)}/lambda_0^D is within 2.6 s of 1 for every k and
every B != (1,1,1). Every twist other than the one with all six bits on has this form in some frame. For that one, let
z_k = Z^{(k,(1,1,1))}/lambda_0^D. Positivity of the eight sector sums sum_k (-1)^{k.chi} z_k, for one odd and one nonzero even chi,
gives |z_{(1,1,1)} - 1| <= 7 x 2.6 s = 18.2 s. Dividing by 1 + d gives the stated bounds.

*Type Dc.* By (6), t* >= 2f* - e* >= 1 - 2 th - d. By (8), Z^{ij}/lambda_0^D <= (1+d) + (1+d) - (1-th) - (1 - 2 th - d) = 3d + 3 th <= 2.6 s. Any e != 0
contains some plane {a,b}; deleting first the planes through one of the other two axes and then those through the
other one does not lower Z^e (Tr(C T^t) <= Tr T^t in that frame) and leaves only {a,b}. So Z^e <= Z^{ab}. Finally
Z/N = (rho_{0,0} + 3e* + 3f* + t*)/(1+d) >= 7.9.

*Corollary.* In case (C), Phi(L) = 16 log Z(L) - log Z(2L) <= Phi_ev(L) + 16 x 3.3 Phi_ev(L) <= 54 Phi_ev(L), using
Z(2L) >= N(2L). With L = 32D, Phi_ev(L) <= 0.9^32/270 < 1.3e-4, so Phi(32D) < 0.0071. QED


## 5. The three tests

### 5.1 U(1)

Theorem N and Theorem D use only the transfer operator and a finite central subgroup, so they hold for compact U(1) too
(with {1,-1} inside U(1)). They do not claim a gap. **The step that fails for weakly coupled U(1) is the hypothesis**:
if Phi_ev(D) <= 1/300 held at some D, 3.2 would give exponential clustering, against the massless photon of the
Coulomb phase (Guth; Froehlich-Spencer). GUIDE: for free photons Phi_ev tends to at least about 15 x 1.70 = 25 on cubes.

### 5.2 Fixed physical size

The constants 1/300, 270 and 0.105 do not depend on beta, on D or on the cutoff.

### 5.3 Restatement or weaker input? (corrected after the referee)

- *Against row 737's even seed (ES): a restatement with better constants.* On a cube write N(a) = lambda_1^a (1+eps) and
  N(2a) = lambda_2^{2a} (1+eps'), lambda_1, lambda_2 the vacuum eigenvalues on a^3 and (2a)^3. Then exactly
  Phi_ev(a) = 2 delta + 16 log(1+eps) - log(1+eps') with delta = a (8 log lambda_1 - log lambda_2), and for Phi_ev(a) <= 1/36
  max(delta, 15.4 eps) <= Phi_ev(a) <= 2 delta + 16 eps. So (ES) implies Phi_ev(a) <= 1.8e-6 at the same a, and Phi_ev <= 1/300 at D
  implies (ES) at 128 D by Theorem N.
- *Against Phi <= 1/100, over all models covered: strictly weaker* (on file for (ES): row 2281 T4, row 737 4.8). Phi <= 1/100
  implies Phi_ev <= 1/300 at eight times the side (3.4). The converse fails: take Z_2 gauge theory with plaquette coupling b. As
  b -> infinity at side 3 only flat configurations survive, there Z = 8N and N(3)^16 = N(6), so Phi_ev(3) -> 0 and
  Phi(3) -> 15 log 8 = 31.2. By continuity Phi_ev(3) <= 1/300 at some large finite b, where (T1)-(T4) hold. The single-plane ratio is
  near 0 there, so Theorem D puts every cube 3 x 2^k in case (Dc), and Phi(3 x 2^k) >= 16 log 7.9 - log 8.1 > 30 for all k.
- *For SU(2) itself, or any confining theory: no gain in size* (GUIDE). A flux tube wrapping a plane contributes to N_j with full
  weight when the plane does not contain j, so to three planes of the six. With w the weight of one wrapped plane and g the
  glueball term, a dilute gas gives Phi = 16(6w+g) and Phi_ev = 16(3w+g), so Phi <= 2 Phi_ev at leading order. With remembered SU(2)
  masses Phi_ev = 1/300 at D sqrt(sigma) = 3.39 and Phi = 1/100 at 3.30. (My first version left the tubes out of N and had the
  order reversed.)
- *Against Theorem OF of row 2431: worse in size* (GUIDE). Its one-fold condition 2 log Z(D,2D,2D,2D) - log Z(2D) <= 1/100 is reached at
  D sqrt(sigma) of about 2.25. The table in section 0 has the smaller boxes known now.

### 5.4 A stronger version of the U(1) test (NOT new: on file as row 1004, Lemma GG)

Add to SU(2) lattice gauge theory a unit vector field phi_x in R^3 with weight exp(kappa sum phi_x . Ad(U) phi_y). For every
kappa >= 0 the model has SU(2) gauge invariance, a positive transfer operator, the same Z_2 centre symmetry and twists, and
positive twisted partition functions, so sections 2-4 hold for it. At kappa = infinity it is compact U(1) with the Wilson
weight. So the structural facts used in this file, together with non-abelian gauge invariance, cannot give the hypothesis at a
size bounded uniformly in kappa. (That it fails at every size for one large finite kappa is a belief, not a theorem.)
A proof of the hypothesis must use, quantitatively, that no other field is present. I looked for a way to do that and
found none.

*The extra field can be hidden in link variables* (elementary; no hit for it in a text search of the record). Give every site of Z^4 one
extra loop link W_x, coupled by the plaquettes tr(W_x U_mu(x) W_{x+mu}^{-1} U_mu(x)^{-1}), and one extra face attached along the loop
twice, with the central sign -1, that is an on-site weight exp(-kappa' tr W_x^2). For kappa' -> infinity W_x^2 = -1, so W_x = i phi_x . sigma with a unit
vector phi_x, and the mixed plaquettes become the coupling phi_x . Ad(U) phi_{x+mu} above. So "only SU(2) link variables, only
plaquette terms, reflection positivity, centre symmetry" cannot give the hypothesis at a size bounded uniformly in kappa and kappa' either. (Corrected after referee 2: that the
model has a Coulomb phase at some finite kappa, kappa' is a belief, so I do not say that these facts "allow a Coulomb phase".) A proof has to use that the links and
plaquettes are exactly those of Z^4 with one coupling, or an equivalent quantitative fact.

### 5.5 A test for arguments that start from the thin torus

See 8.9: with the same group, action and twist, the gap of Theorem W is lost when one thin side is much longer than the other. An argument that enlarges the thin torus must fail there, and one
should be able to say at which step.


## 6. Prior work, and what this corrects on file (rewritten twice, after each referee)

*For sections 2 to 4.*
- **Row 737** (gap-means-max.md section 4; checked by row 744): the closest result. Neutral-only criterion (ES) at one size a >= 3,
  neutral gap >= 0.65/a on all cubes of side >= 2a, choice between the flux patterns. Its proof already uses the argument of
  Theorem D, Steps 1 and 2: the vacuum of the doubled box bounds sum q^2 from below, so four weights are near one and form a
  self-dual group of order four. I missed this row in the first pass.
- **critic141, orientation141, critic142** (21 December, "independent verification open"): a one-box criterion for the trace Theta of 2.9 (the trace itself is row 731), and a
  neutral criterion that does not ask which flux pattern holds. I missed these notes until the third pass.
- Row 2431, Theorem OF (checked by row 2434): the one-fold entrance for the full partition function.
- Row 1161: domination, the flux alternatives, the persistence of the case (22), and a characterisation of the seed by neutral traces
  at aspect two on two spatial sizes (26). Row 731 (checked by row 732): crossing X16, Theorem EV-L, Lemma W and Theorem S-w: Theta = W_kappa, and a gap on
  every cube of side at least 2N from an excited sum below 1/5041 at (N;(2N)^3). Row 2281, section 6.2 (checked by row 2297): Phi_kappa(2x) <= 70 Phi_kappa(x)^2 for Phi_kappa <= 1/100. Row 2432, Theorem 3 (c): the neutral gap from one box.
  Rows 671, 698, 699, 732: transfer operator with twists. Rows 1592 and 2080: the four-axis contraction scheme, after Grover
  arXiv:2611.07400. The dichotomy: 't Hooft 1979.

*For section 8:* see the credits at its head. Also row 669 (gap-skeleton-max.md, the plan with the twisted thin torus, after Tanizaki and Unsal, arXiv:2201.06166; its Facts 1-3 are Steps 1 and 2 of
Lemma W3), row 678 (gap-ac-lat.md; Lemma G shows why no soft argument can let the thin side grow), rows 679/695 (gauge chart), rows 842/856 (Theorem BAD, the U(1) check), rows 862/880 (Theorem A).

*For sections 9 and 10:* row 2463, Theorem 36 (transfer.md of ym4d-method-transfer-1214-astra63); rows 705/707 (Theorem SH); row 2431; Grover's identity; critic141 section 2.

*Corrections to sentences on file.*
- Row 2206 (cmte-contraction-opus.md): "Item (1) does NOT apply to the neutral-projected Z_+ ... the single-axis step fails." True for
  one fixed frame. With the maximum over the four axes the step holds, with 2.16 in place of 0.55. (With Theta in place of the neutral trace it holds with 0.55.)
- Row 1592, section 2: "The missing upper bound of one is a question about the crossed weights." It is not needed for this step.
- Row 2281, section 9: only the sentence that the contraction cannot run on the neutral trace is superseded. The form with neutral
  thermal sums alone, and (EV-STEP), are different statements, and Theorem N does not touch them. Its check, row 2297, had
  already noted that the coefficient 1/4 does not prove impossibility.
- critic142, first bound in (1), D - 1 <= 4r + 24r^2: the last step ("splitting at h = c") is right for h >= c only. For h < c the text gives (10/3)h + (14/3)c, so 14/3 in place of 4. The second
  bound, which is the one used later, is not affected.


## 7. Directions that failed or were shelved, with reasons

None of these is a result. Numbers are GUIDE values from my own estimates.

**Attempts at the dynamics (the actual crux)**
- *Porting the 2026 proofs for the 2D O(n) models.* They lower a twist stiffness scale by scale at every coupling, using a
  continuous non-abelian global symmetry. For gauge fields a slowly varying shift of the links costs O(1)|a|^2 per
  plaquette from ultraviolet fluctuations, a mass-type term that only the response part cancels. So the first bound of
  the 2D argument (stiffness at most its classical value) is missing. Row 1011 has the related verdict.
- *Pinned flat faces* (constant gauge rotations of a pinned face are an exact global SU(2)). The cost of rotating a pinned
  3D face against another is of order L^2 in lattice units by the same mass-type term, so no logarithm is gained.
- *Half-instanton weight in the twisted box as a running coupling* (Z with twist e.m odd over Z with twist m alone runs like
  (L Lambda)^{11/3}). An inequality "it grows by a fixed factor under doubling whenever it is small" would do the job, but no
  exact manipulation I found distinguishes pure gauge from gauge plus adjoint matter, where the sign of the growth flips.
- *Pressure criterion:* a^4 (p(a) - p(infinity)) small at one temperature implies a gap. Natural, uses no torus sectors, but I found no
  proof: convexity only gives a bound growing like the cube of the distance, and Lorentz boosts do not close the argument.
- *Noisy blocking:* gives a Hessian bound uniform in scale, but only because the noise hides the field.
- *Certifying the crossover numerically:* "the gap is semi-decidable given effective ultraviolet control" is a restatement.

**Attempts at a weaker entrance**
- *Toron-free recursion in a magnetically twisted box:* doubling a twisted side removes the twist, tripling gives signed
  sums, and domination brings back the untwisted box.
- *Zero-momentum projection:* not closed under crossing, because shifted tori change shape.
- *Sheared period lattices.* On the torus {D v : all v_i of equal parity} one neutral ensemble serves all four axes, but the
  traces carry a half translation and become signed sums. Also free twisted gluons are a scale-invariant example with an
  excited sum of about 0.04-0.06 at aspect 1, so no threshold valid for the whole class can be met at weak coupling.
- *Flux-resolved entrance* (flux weight only O(1) small): gains a constant factor in the box size only.
- *Durhuus-Froehlich layers:* the background-uniform form is refuted on file only at very large coupling (rows 1139/1140, about
  4.0e3; window couplings stay open). For smooth backgrounds the layer model orders at weak coupling, so typical backgrounds would have to be used.
- *Positive-definiteness of Z as a function of boundary links:* false for non-abelian groups.

### 7a. From the first pass

- Soft arguments only (reflection positivity + symmetry + convexity): gapless models satisfy all of them.
- Monotonicity of the gap in beta: false for SU(N>=5) near the bulk transition, so no group-blind proof exists.
- |d Phi/d beta| <= C Phi: equivalent to "no critical point".
- Energy-condition / trace-anomaly bounds, dimensional transmutation: do not exclude a Coulomb phase.
- Matter or Higgs fields: change the ultraviolet theory.
- Twisted thin torus R^2 x T^2: gapped at weak coupling, but doubling a twisted direction gives
  Tr((C T^l)^2) = Tr T^{2l}, so no inequality carries it to large volume (on file as Lemma TW (b) of row 1004).
- Data on ONE cube L^4 only: I found nothing that controls Z(2L,2L,L,L). (Two cubes L and 2L do suffice: that is Phi, or Theorem N.)
- 2D stiffness iteration with link rotations: fails, the exact link symmetries are central (row 1011).
- Adding a tiny irrelevant disorder that makes a lossy gap provable: if it makes the gap at box M it changes Phi(M)
  by O(1), so the comparison of cutoffs fails.
- "One lossy bound at one reference cutoff plus comparison of cutoffs": already on file as Theorem T, conditional on
  the open cutoff comparison (UV-RATE).

### 7b. From the second pass

- *Growing the thin side in Theorem W.* The doubling cannot be used in a twisted direction (signed traces, 7a). Lemma G of row 678 is the general reason: free
  fields with the twisted periodicities satisfy everything used in 8.2, 8.3 at every thin size n, with s(3n;6n) about constant, and their gap pi/n goes to zero. So a
  step from n to 2n or 3n must use the interaction, with the right sign of the beta function. I found no inequality that does.
- *Porting the 2D stiffness flow, or the loop-soup form of it, to gauge fields* (second attempt). The expansion of (1/2) tr U_p in the phases of the two complex
  entries of each link has two negative terms out of eight, and no change of signs removes them, so the ferromagnetic inequalities used in 2D are missing. A covariant
  twist direction (any adjoint field built from the links) has covariant gradient of order g in lattice units, so its direct cost is again of order one per
  plaquette, as in section 7.
- *Flux-resolved entrance for the full trace.* Averaging over all 64 twists is symmetric in all axes, but it mixes eight nearly degenerate magnetic sectors, and the
  factor this costs in the contraction cancels the gain. One clean fact came out (PROVED): let Z^(S) = (1/64) sum_e (-1)^{S.e} Z^e for a set S of coordinate planes.
  Then |Z^(S)| <= Z^({P}) for every plane P in S. Proof: in frame a, Z^(S) is (1/8) sum_B +- Tr(P_chi T_B^t) with chi given by the planes of S that contain a, so it is at
  most the same sum without signs, which is Z^ of those planes. Do this for the two axes of P. QED So the six single-plane classes dominate all 63.
- *Pressure at one temperature.* Smallness of the infinite-volume pressure at one temperature does not exclude light states that occur only in larger boxes.
- *Variational form.* log Z(D) - f D^4 = sum_k 16^{-k-1} Phi(2^k D), f the free energy per site, so it would be enough to have log Z(D) - f D^4 <= 1/1600 at one D (then Phi(D) <= 1/100; the
  weaker bound 1/1500 gives this at some 2^k D only). Since f is a supremum over trial states, this asks only for one good trial state in infinite volume. But the state must be accurate
  to 1/1600 per physical box, with all short-distance structure right, and I have no candidate. It is a restatement.
- *Finite-size criteria for the heat-bath dynamics* need all boundary values, where rough pins fail (row 1139). *Tomboulis-type interpolation* carries no information on
  finite-size terms. *Loop-equation bounds* have errors of order 1e-3 where at least 1e-6 per site is needed.

### 7c. From the third pass

- **No symmetric trace avoids the zero modes (PROVED).** At weak coupling the untwisted box is dominated by its constant modes, which is why every condition in section 0 fails there. One would like a
  combination of the 64 twisted partition functions that leaves the untwisted box out. *Claim: let F = sum_e f(e) Z^e be such that in each of the four frames all sector coefficients are nonnegative. Then
  |f(e)| <= f(0) for every e.* Proof: in frame i the coefficient of Tr(P_chi T_B^{x_i}) is sum_k (-1)^{k.chi} f(k,B). If these are nonnegative for all chi, then f(.,B) is a nonnegative combination of
  characters of F_2^3, so |f(k,B)| <= f(0,B): deleting the planes through axis i does not lower |f|. Delete the planes through axes 1, 2, 3 in turn. QED (Confirmed by linear programming over all 64 weights,
  work/pass4/lp_traces.py.) So a doubling scheme that runs in all four directions
  on one such combination contains the untwisted box, at maximal weight. (critic141, section 5, has the bound for twists on the planes through one axis, and shows that Theta is the only choice under stronger conditions.
  Row 731, Proposition CL: the only admissible combinations symmetric in the axes are Z, the sum over all 64 twists, and Theta.)
- *Unequal thin sides:* 8.9.
- *Trial fields for the flux energy.* To spread a unit of flux over a large plane one shifts the links by a slowly varying field a, of size up to 1/L in a box of side L. Since a does not commute with
  the fluctuating links, the direct cost is of order |a|^2 per plaquette, a mass-type term, and of order L^2 in total; only the response of the field cancels it (compare section 7, first item). Patching
  with gauge transformations costs order one per plaquette of the interface. So trial fields gave no useful upper bound on a flux energy.
- *Monotone quantities* (pressure, or the a-function, which decreases from the ultraviolet to the infrared) do not exclude a Coulomb phase: one free photon is allowed. That Phi_ev decreases under doubling is a statement
  about the sign of the trace anomaly, and reflection positivity alone cannot give it: for free fields Phi_ev tends to a constant.
- *Area law from fluxes at all scales.* A bound on the flux ratio at every scale together with a neutral gap uniform in the scale gives an area law, but it needs information at every scale.
- *From strong coupling upwards.* The proved range is beta <= 0.816. GUIDE: the condition Phi <= 1/100 at D = 3 holds in truth up to about beta = 1.2. I found no rigorous method of the needed accuracy
  (the tori 3^4 and 6^4 have 486 and 7776 plaquettes, so log Z is needed to about 1e-6 per plaquette), and a slightly larger beta does not reach the continuum.
- *A box without zero modes, at the price of a small torus.* This is Corollary W4. It works in the two directions outside the twist, and by the first item it cannot be made to work in all four.
- *Making beta_0(n) explicit in Theorem W* by a quantitative Laplace method would give a large power of n, while a fixed physical size needs beta of order log n. The gap between the two is the
  ultraviolet problem, which the public constructions solve by other means.


## 8. Theorem W: a weak-coupling mass gap with two infinite directions

STATUS: PROVED (hand proof below, self-contained except for the standard Laplace expansion at a nondegenerate critical manifold and the theorems of
Mercer and Jentzsch). **Not new in substance**, see the credits. Checks: work/pass2/thinW_check.py (Hessian of the real SU(2) action), thinW_gauss.py (mode sums), work/pass3/lemmaZ_check.py, and the
referee's own scripts (work/ref2). This is the third form of the section; what each referee saw is recorded in section 13.

**What it is.** SU(2) Wilson theory on (Z/n)^2 x Z^2 with a 't Hooft twist in the thin plane has, for beta >= beta_0(n), a mass gap close to the
tree-level gluon mass (about pi/n), uniformly in the two long directions, an area law for loops in the long plane, and a unique infinite-volume limit of its tori. (Precisely: the gap is uniform within each of the two
sectors of electric flux along the long circle. On all gauge-invariant states it holds for long circles only, because the lowest state with flux lies close to the vacuum on short ones.)

**Who had it before.**
- *T. Misumi, arXiv:2612.00849v1 (1 December 2026)*, "Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on R^2 x T^2 with 't Hooft flux". Same action, same twist, a fixed
  number N >= 2 of sites in the thin directions, small bare coupling. Theorem 1 there: an infinite-volume vacuum, clustering at a rate that does not depend on the base volume, and
  |<W>| <= tanh(beta N^2)^A. Theorem 2: the gap tends to the tree value as the coupling goes to 0, and the gap of the electrically neutral states to twice that value. The method is a convergent
  expansion. (I read the abstract and the statements through a fetch tool, which returned only the first part of the paper. I did not check its proofs. The record lists the paper:
  library/prior/arxiv-scan-2026-12-02-luna.md.)
- *Row 2453, ym4d-fresh-attack-astra63/build.md sections 653-664* (labelled PROVED there; sections 653-659 read by me and by referee 5, no failing step found, see section 11): the trace G_+ below for SU(n), the content of Lemma W3, and Theorem 1130, a gap for every long
  side with no upper limit, uniformly in the refinement. Its (2406) is the version **at one fixed small physical size** of the thin torus, built on the public constructions. In the direction that matters
  (test 2) this is more than Theorem W. Its thin side grows at least like a power of log beta, so fixed n with beta -> infinity is not literally a case of it. See section 11.
- *The plan of the proof:* row 737 (gap-means-max.md, Route 2 and Remark R8 (iii)) and row 1195: a symmetric trace over the twisted fibre gives a finite criterion in the two long directions, to be
  verified at one base size at weak coupling. Row 862 (check: row 880) proved the gap for even base sides up to a finite M_1(n, beta) by a different method, with an explicit beta_0(n), and left the
  larger sides open.
- *Lemmas:* W1 is Corollary S2 of row 697, W2 is Lemma E' of row 699. Row 1004, Lemma TW (c): this doubling runs in the two directions outside the twist. The bound (a) is in Misumi's Theorem 1 and, as
  an unchecked remark, in row 676, T3(b).

**What remains as mine:** a short self-contained proof without an expansion in defects, for every finite base side M >= 3 with one transfer operator (referee 2 calls this a fair claim); and, newer than that
review, the same in both flux sectors, the linear flux energy (c), the limit (d) along arbitrary tori and the SU(N) version.

**What it is not.** It is not a gap on R^4, and it is not at a fixed physical size: n is fixed in lattice units while beta grows, so the thin side shrinks to zero in physical
units (8.8). An expert would expect the result, because every mode is massive at tree level. The area law in the long plane is a soft two-dimensional fact (Lemma Z holds at every beta, also for U(1));
it says nothing special about SU(2).

### 8.1 Statement

Lattice: (Z/n)^2 x (Z/x) x (Z/y), n >= 2, x, y >= 3; axes 1, 2 are the *fibre*, axes 3, 4 the *base*. Weight exp(-beta S) with
S(U) = sum_p (1 - (1/2) sigma_p tr U_p); sigma_p = -1 on the (1,2)-plaquettes at (x_1,x_2) = (0,0), and +1 on all others. Haar probability on the links. <.>_{x,y} is the
expectation.

T_M is the transfer operator in direction 3 on L^2 of the gauge-invariant functions on the slice (Z/n)^2 x (Z/M). C flips the sign of all direction-4 links at x_4 = 0; it commutes
with T_M. H_+ and H_- are the spaces C = +1 and C = -1 (no electric flux, or one unit of it, along direction 4), and mu_+(M), mu_-(M) the largest eigenvalues of T_M on them. Put

  omega_n = 2 arcsinh( sin(pi/(2n)) ),   2.63/n <= omega_n < pi/n   (the lightest gluon at tree level),       t = tanh(beta n^2) < 1.

**Theorem W.** Let n >= 2.

(a) *(every beta > 0)* For all M >= 3: mu_-(M) <= t^M mu_+(M). For a rectangular Wilson loop W (half the trace) of area A in the base, at one fibre point, |<W>_{x,y}| <= t^A + t^{xy-A}.

For every eps in (0,1) there is beta_0(n, eps) such that for beta >= beta_0(n, eps):

(b) for **every integer M >= 3** and either sign, mu_+-(M) is a simple eigenvalue of T_M on H_+-, and the rest of the spectrum on H_+- lies in [0, e^{-(1-eps) omega_n} mu_+-(M)].
    With (a): the gap of T_M on all gauge-invariant functions is at least min{ (1-eps) omega_n, M log(1/t) };
(c) there are sigma >= log(1/t) and M_0(n, eps) with |log(mu_+(M)/mu_-(M)) - sigma M| <= (1/4) e^{-(1-eps) omega_n (M-1)} for M >= M_0: the flux energy is linear in the
    length, up to exponentially small terms;
(d) for every bounded gauge-invariant function F of finitely many links the limit <F> of <F>_{x,y} exists as x, y -> infinity in any manner. The limit state is invariant under
    translations of the base and under the exchange of axes 3 and 4, reflection positive in directions 3 and 4, satisfies |<W>| <= t^A, and
        |<FH> - <F><H>| <= |F| |H| e^{-(1-eps) omega_n d}      (|.| the sup norm)
    if the supports of F and H are separated by d steps in direction 3 or in direction 4. The transfer operator reconstructed from it has the simple eigenvalue 1 and no other
    spectrum above e^{-(1-eps) omega_n}.

### 8.2 The two-axis system

Let Z^{12}(x,y) be the partition function above, and Z^{12,34}(x,y) the one with, in addition, sigma_p = -1 on the (3,4)-plaquettes at
(x_3,x_4) = (0,0). Both are symmetric in (x,y): exchange axes 3 and 4 and use tr U^{-1} = tr U.

*Transfer operator.* On functions of the slice links, T_y = M_V P K M_V, where M_V multiplies by exp(-(beta/2) V), V the part of S in the slice (with its signs); K = product over the
slice links of convolution with k(u) = exp(-beta(1 - (1/2) tr u)); P averages over gauge transformations of the slice (these are the direction-3 links). M_V and K commute with P.
K > 0 because all character coefficients of k are positive. So T_y = (M_V P K^{1/2})(K^{1/2} P M_V) >= 0. Its kernel is continuous and strictly positive on a compact space, so T_y is
trace class (Mercer) and its largest eigenvalue is simple with a strictly positive eigenfunction (Jentzsch). C commutes with M_V (each slice plaquette contains 0 or 2 flipped links),
with K and with P, and the vacuum is C-even because it is positive. So mu_+(y) is the norm of T_y, and mu_-(y) < mu_+(y). Multiplying out,

  Z^{12}(x,y) = Tr T_y^x,   Z^{12,34}(x,y) = Tr(C T_y^x),

since C at one time changes the sign of the (3,4)-plaquettes at x_4 = 0 of one time step. For either sign put

  G_+-(x,y) = (Z^{12} +- Z^{12,34})/2 = Tr(T_y^x on H_+-) = sum_i mu_i(y)^x,   mu_0(y) >= mu_1(y) >= ... > 0   (mu_i = mu_i^+-, mu_0 = mu_+-).

**Both are symmetric in (x,y). This is the whole point: the projection on C = +-1 in frame 3 is the same twist average as the projection on its counterpart in frame 4.**
Fix one sign and drop it from the notation: f = log G, e(y) = log mu_0(y),

  s(x;y) = sum_{i >= 1} (mu_i(y)/mu_0(y))^x,   g(x;y) = log(1 + s(x;y)),   so f(x,y) = x e(y) + g(x;y).

Facts, for all integers x, y >= 3 and either sign:

(F1) s(x;y) does not increase with x, and s(2x;y) <= s(x;y)^2.
(F2) a(x;y) := 2f(x,y) - f(2x,y) = 2g(x;y) - g(2x;y), so g(x;y) <= a(x;y) <= 2 g(x;y).
(F3) a(x;2y) = 2a(x;y) + a(y;2x) - 2a(y;x). (Write out the eight terms and use f(x,y) = f(y,x).)
(F4) 0 >= e(y) >= -C(n,beta) y. For +: G_+ >= (1/2) Z^{12} >= (1/2) e^{-12 beta n^2 xy}. For -: let P_0 be half the trace of the ordered product of the direction-4 links along one line that
     winds once, and psi = e^{(beta/2) V} P_0. Then psi is gauge invariant and C-odd, <psi, T_y psi> = <P_0, K P_0> = c_{1/2}^y c_0^{3n^2 y - y} |P_0|^2 with c_j > 0 the eigenvalue of
     convolution by k on spin j, and |psi|^2 <= e^{6 beta n^2 y} |P_0|^2.

### 8.3 Lemma Z (area law at every coupling)

**Lemma Z.** For every beta > 0 and x, y >= 3: G_-(x,y) <= t^{xy} G_+(x,y), t = tanh(beta n^2). For W as in (a), |<W>_{x,y}| <= t^A + t^{xy-A}.

*Proof.* For a base point b let J_b(U) = beta sum over the n^2 fibre points z of (1/2) tr U_{34}(z,b); |J_b| <= beta n^2. Let gamma be a field of signs on the links of the base, and
multiply U_3(z,b), U_4(z,b) by gamma_3(b), gamma_4(b) for all z. This preserves Haar measure and changes no plaquette outside the (3,4) planes, because each of those contains two or no links
with the same sign. The plaquette U_{34}(z,b) gets the factor gamma(db), the product of the four signs around b. Averaging over gamma,
  Z^{12} = int dU w(U) avg_gamma prod_b (cosh J_b + gamma(db) sinh J_b) = int dU w(U) [ prod_b cosh J_b + prod_b sinh J_b ],   w > 0 the remaining weight:
the average of prod_{b in B} gamma(db) is 1 if every base link borders an even number of plaquettes of B, that is for B empty or B everything, and 0 otherwise. In Z^{12,34} one J_b changes
sign. So G_+ = int w prod cosh J_b and G_- = int w prod sinh J_b, and |sinh J| <= t cosh J for |J| <= beta n^2.
With the loop inserted, W gets the factor gamma(boundary), and only B = interior or B = exterior survive, so |<W> Z^{12}| <= (t^A + t^{xy-A}) G_+ <= (t^A + t^{xy-A}) Z^{12}, using G_- >= 0. QED

Proof of (a): mu_-(M) = lim_{x -> infinity} G_-(x,M)^{1/x} <= t^M lim G_+(x,M)^{1/x} = t^M mu_+(M). QED

(For large beta, log(1/t) is about 2 e^{-2 beta n^2}, far below the true tension, whose exponent should be beta times the least action of one vortex. Referee 2 found the same bound for mu_- by averaging
over sign fields on one time slice; it holds for all M >= 1, n >= 1. Prior occurrences: see the credits above.)

### 8.4 Lemma W1 (doubling) and Lemma W2 (all base sizes)

Both hold for either sign.

**Lemma W1** (Corollary S2 of row 697; in one space dimension this is the purity bootstrap of OpenAI's "The periodic spin-one Haldane gap" (2026), Grover arXiv:2611.07400 and Lu arXiv:2611.11049).
Let D >= 3 and s_0 = s(D;2D) <= 1/40. Put D_k = 2^k D and s_k = s(D_k;2D_k). Then 18 s_k <= (18 s_0)^{2^k}.

*Proof.* By (F3) with x = D, y = 2D, dropping -2a(2D;D) <= 0: a(D;4D) <= 2a(D;2D) + a(2D;2D). By (F2), (F1):
a(D;2D) <= 2 log(1+s_0) and a(2D;2D) <= 2 log(1 + s(2D;2D)) <= 2 s_0^2. By (F2) again
1 + s(D;4D) <= e^{a(D;4D)} <= (1+s_0)^4 e^{2 s_0^2}. The function ((1+s)^4 e^{2s^2} - 1)/s has a power series with nonnegative
coefficients; at s = 1/40 it is below 4.21. So s(D;4D) <= 4.21 s_0 and s_1 = s(2D;4D) <= s(D;4D)^2 <= 18 s_0^2 <= 0.45 s_0.
In particular s_1 <= 1/40, and the step repeats. QED

**Lemma W2** (Lemma E' of row 699 in the present setting). Under the same hypothesis, for every integer M >= 2D: mu_1(M)/mu_0(M) <= (18 s_0)^{1/D}. If 2D_k <= M < 4D_k, then
s(D_k;M) <= 4.2 s_k.

*Proof.* For fixed X the function y -> f(X,y) = log sum_i mu_i(X)^y is convex, so
e(y) = lim_{X -> infinity} f(X,y)/X is convex on the integers y >= 3. From f(x,y) >= y e(x) we get e(y) = lim f(x,y)/x >= y limsup e(x)/x, so
l := lim e(x)/x exists and equals inf e(y)/y; it is finite by (F4). Put kappa(y) = e(y) - l y >= 0. It is convex and kappa(y)/y -> 0, so it does not increase. For x < y,
  l xy + x kappa(y) + g(x;y) = f(x,y) = f(y,x) >= l xy + y kappa(x),  so  g(x;y) >= y kappa(x) - x kappa(y) >= (y - x) kappa(y).      (W.1)
Let u = D_k, y = 2D_k, M >= y. Since M/y >= 1, sum_i mu_i(u)^M <= (sum_i mu_i(u)^y)^{M/y}, that is f(u,M) <= (M/y) f(u,y). With e(M) >= l M,
  g(u;M) = f(u,M) - u e(M) <= (M/y)[u e(y) + g(u;y)] - u l M = (M/y)[u kappa(y) + g(u;y)] <= (M/y) 2 g(u;y),
by (W.1) with x = u = y/2. For M < 4D_k this is at most 4 g(D_k;2D_k), so s(D_k;M) <= (1+s_k)^4 - 1 <= 4.2 s_k. Finally
(mu_1(M)/mu_0(M))^{D_k} <= s(D_k;M) <= 4.2 s_k <= (18 s_0)^{2^k}. QED

So **one number at one box, s(D;2D) <= 1/40, gives a gap at least (1/D) log(1/(18 s_0)) for every base side M >= 2D.**

### 8.5 Lemma W3 (one finite box at weak coupling)

For colours c = 1, 2, 3 let (alpha_1, alpha_2) = (0,1), (1,0), (1,1). Let omega run over the 3 n^2 y numbers defined by
  4 sinh^2(omega/2) = 4 sin^2(p_1/2) + 4 sin^2(p_2/2) + 4 sin^2(p_4/2),
  p_1 = pi(2k_1 + alpha_1)/n, p_2 = pi(2k_2 + alpha_2)/n, p_4 = 2 pi k_4/y.
In every colour p_1 or p_2 is an odd multiple of pi/n, so **every omega >= omega_n**, with equality for some.

**Lemma W3.** Fix n >= 2 and x, y >= 3. As beta -> infinity, for either sign and with a function c(beta) that does not depend on x, y or the sign,
  log G_+-(x,y) = c(beta) n^2 xy + x E(y) + g_oo(x;y) + o(1),   E(y) = - sum omega,   g_oo(x;y) = -2 sum log(1 - e^{-x omega}).
Consequently s(x;y) -> s_oo(x;y) := exp(g_oo(x;y)) - 1 for either sign.

*Proof.* Let L be the lattice, |L| = n^2 xy.

*Step 1 (minima).* S >= 0. If S(U) = 0, all sigma_p U_p = 1. Then parallel transport around closed loops at a base point depends only on the
homotopy class, up to signs fixed by the twist. The four holonomies satisfy P_1 P_2 = -P_2 P_1, and all other pairs commute. The first
relation gives tr P_1 = tr P_2 = 0 and P_1 = i u.sigma, P_2 = i w.sigma with orthogonal unit vectors u, w; after a rotation P_1 = i sigma_1,
P_2 = i sigma_2. P_3 and P_4 commute with both, so they are +-1. Transport along a spanning tree fixes the rest. So the zero set is the union of
**four gauge orbits**, of V_{ab}: U_1 = i sigma_1 on the direction-1 links at x_1 = 0, U_2 = i sigma_2 on the direction-2 links at x_2 = 0,
U_3 = a on the direction-3 links at x_3 = 0, U_4 = b on the direction-4 links at x_4 = 0, a, b = +-1, all other links 1.
The stabiliser of V_{ab} in the gauge group is {1,-1}.

*Step 2 (Hessian).* Put U_l = V_l e^{X_l}, |X|^2 = -2 tr X^2, so (1/2) tr e^X = cos(|X|/2). Then S = (1/8) |D_1 X|^2 + O(|X|^3), D_1 the curl with the
transports Ad(V_l). These are diagonal: Ad(i sigma_1) = diag(1,-1,-1), Ad(i sigma_2) = diag(-1,1,-1), Ad(+-1) = 1. So the colour components
decouple into three real lattice fields with the periodicities of the momenta p above (p_3 = 2 pi k_3/x). The gauge directions are D_0 lambda.
In momentum space (D_0 lambda)_mu = d_mu lambda and (D_1 X)_{mu nu} = d_mu X_nu - d_nu X_mu with d_mu = e^{i p_mu} - 1, so
  D_1^* D_1 + D_0 D_0^* = Delta (x) 1_4,   D_0^* D_0 = Delta,   Delta(p) = sum_mu 4 sin^2(p_mu/2) >= 4 sin^2(pi/(2n)) > 0.
Hence the kernel of D_1 is exactly the range of D_0: **the four orbits are nondegenerate critical manifolds.** On the orthogonal complement of the
gauge directions det(D_1^* D_1) = det(Delta)^4 / det(Delta) = det(Delta)^3.

*Step 3 (Laplace).* The transverse dimension is 12|L| - 3|L| = 9|L| and the transverse Hessian of S is (1/4) D_1^* D_1. The map h -> h.V_{ab} from the
gauge group to the orbit is two-to-one with constant Jacobian det(Delta)^{1/2}. With v = vol(SU(2)) in this metric,
  Z^{12} = (1+o(1)) . 4 . (1/2) . v^{-4|L|} v^{|L|} det(Delta)^{1/2} (2 pi/beta)^{9|L|/2} 4^{9|L|/2} det(Delta)^{-3/2} = (1+o(1)) 2 e^{c(beta)|L|} det(Delta)^{-1}.
The product over p_3 is prod_{p_3} (4 sinh^2(omega/2) + 4 sin^2(p_3/2)) = (2 sinh(x omega/2))^2, so
  -log det(Delta) = -2 sum log(2 sinh(x omega/2)) = x E(y) + g_oo(x;y).

*Step 4 (second twist).* If S^{12,34}(U) = 0, then P_3 P_4 = -P_4 P_3, but P_3, P_4 = +-1 as in Step 1. So S^{12,34} has a positive minimum m, and
Z^{12,34} <= e^{-beta m} = o(Z^{12}). With G_+- = (Z^{12} +- Z^{12,34})/2 the factor 2 cancels and the first claim follows.

*Step 5 (from G to s).* Fix the sign and y, and let delta = e(y) - c(beta) n^2 y - E(y). By the first claim x delta + g(x;y) -> g_oo(x;y) for every x >= 3. Since g >= 0,
limsup delta <= g_oo(x;y)/x for every x, so limsup delta <= 0. Since g(x;y) <= a(x;y) -> 2g_oo(x;y) - g_oo(2x;y) <= 2 g_oo(x;y), also
liminf delta >= -g_oo(x;y)/x for every x, so liminf delta >= 0. So delta -> 0 and g(x;y) -> g_oo(x;y). QED

### 8.6 Proof of (b) and (c)

(b) Every omega is at least omega_n, so g_oo(D;2D) <= 12 n^2 D e^{-D omega_n}/(1 - e^{-D omega_n}), and (1/D) log(1/(18 s_oo(D;2D))) has a liminf at least
omega_n as D -> infinity. Choose D = D(n,eps) with s_oo(D;2D) < 1/40 and (1/D) log(1/(18 s_oo(D;2D))) > (1-eps) omega_n. By Lemma W3 the same two inequalities
hold for s(D;2D), for both signs, when beta is large, and Lemma W2 gives (b) for all M >= 2D. For each of the finitely many M with 3 <= M < 2D, choose x with
s_oo(x;M)^{1/x} < e^{-(1-eps) omega_n}; then mu_1(M)/mu_0(M) <= s(x;M)^{1/x} has the same bound for large beta. For the last sentence of (b) use mu_- <= t^M mu_+.
(The value is sharp at fixed M: s(x;M) -> s_oo(x;M) for all x forces mu_1(M)/mu_0(M) -> e^{-omega_n}.)

(c) Let M_0 = 2D, 2D_k <= M < 4D_k. By (W.1) with x = M-1, y = M, and by Lemma W2, for either sign
  0 <= kappa(M) <= g(M-1;M) <= s(M-1;M) <= (mu_1(M)/mu_0(M))^{M-1-D_k} s(D_k;M) <= e^{-(1-eps) omega_n (M-1-D_k)} . 4.2 s_k,   18 s_k <= (18 s_0)^{D_k/D} <= e^{-(1-eps) omega_n D_k},
so kappa(M) <= (4.2/18) e^{-(1-eps) omega_n (M-1)}. With sigma = l_+ - l_-, log(mu_+(M)/mu_-(M)) = sigma M + kappa_+(M) - kappa_-(M), which gives the estimate. Dividing (a) by M and letting
M -> infinity gives sigma >= log(1/t). QED

### 8.7 Proof of (d)

Normalise mu_+(M) = 1, T = T_M, Omega the vacuum. Let a be the extent of F in directions 3 and 4 (the number of steps its support covers).

*Opening the trace.* <F>_{x,M} = Tr(F^ T^{x-a})/Tr T^x, where F^ is the operator whose kernel is the integral of F against the kernels of the a time steps it covers. (Take a >= 1.)
Kernels are positive, so |F^(U,U')| <= |F| T^a(U,U') and ||F^|| <= |F|. For 2D_k <= M < 4D_k and q >= D_k write T^q = |Omega><Omega| + R. All eigenvalues are at most 1, so
  ||R||_1 <= s_+(D_k;M) + G_-(D_k,M) <= 4.2 s_k + 1.2 t^{2 D_k^2} =: rho_k
by Lemma W2 and Lemma Z (G_- <= t^{D_k M} G_+ = t^{D_k M}(1 + s_+(D_k;M))). The sum of the rho_k converges. With omega_M(F) = <Omega, F^ Omega>, for x >= D_k + a,
  |<F>_{x,M} - omega_M(F)| <= 2 |F| rho_k.                                                                                   (1)

*The limit.* Let tau be the exchange of axes 3 and 4; <F>_{x,M} = <tau F>_{M,x}. So if 2D_j <= x < 4D_j and M >= D_j + a, then also
  |<F>_{x,M} - omega_x(tau F)| <= 2 |F| rho_j.                                                                               (2)
Let D_k >= a. At the base (6D_k, 3D_k) both apply (j = k+1), and at (6D_k, 6D_k) both apply (with k+1), so
  |omega_{3D_k}(F) - omega_{6D_k}(tau F)| <= 2|F|(rho_k + rho_{k+1}),   |omega_{6D_k}(tau F) - omega_{6D_k}(F)| <= 4|F| rho_{k+1}.
So omega_{3D_k}(F) is a Cauchy sequence. Call its limit <F>; then also omega_{3D_k}(tau F) -> <F>. For M in [2D_k, 4D_k), (1) and (2) at the base (3D_k, M) give
|omega_M(F) - omega_{3D_k}(tau F)| <= 4|F| rho_k, so omega_M(F) -> <F>, and the same for tau F. Finally let x, M -> infinity. If x >= M/2 + a, (1) applies. If not, then M > 2x - 2a >= x/2 + a
once x >= 2a, and (2) applies. So <F>_{x,M} -> <F>. Translation invariance, the exchange symmetry, reflection positivity (along even sides) and the bound on Wilson loops hold on the tori and pass to the
limit.

*Clustering.* By the exchange symmetry let the separation be in direction 3. Let F use times t_1..t_1+a and H times t_1+a+d..t_1+a+d+b. On the base (M,M), with q = M - a - b - d >= D_k,
  <FH>_{M,M} = Tr(F^ T^d H^ T^q)/Tr T^M = <Omega, F^ T^d H^ Omega> + O(|F||H| rho_k).
For large M the supports do not wind around direction 4, so F and H are unchanged when all direction-4 links at one suitable value of x_4 are flipped. This flip is C up to a gauge transformation, so
F^, H^ commute with C and H^ Omega is in H_+, where ||T^d - |Omega><Omega||| <= e^{-(1-eps) omega_n d} by (b). So |<FH>_{M,M} - <F>_{M,M} <H>_{M,M}| <= |F||H| e^{-(1-eps) omega_n d} + O(|F||H| rho_k). Let
M -> infinity. For F on the half-space x_3 >= 0 the vector [F] of the reconstruction satisfies 0 <= <[F], (T^d - |Omega><Omega|)[F]> <= |F|^2 e^{-(1-eps) omega_n d} for all d, so its spectral measure
has no mass in (e^{-(1-eps) omega_n}, 1), and at 1 only the vacuum; such vectors are dense. QED

### 8.8 Tests, scope, and what remains

- **U(1) (test 1).** 8.2, 8.3, 8.4 and the deductions in 8.6, 8.7 hold for U(1) with the subgroup {1,-1}, also the area law (the theory is two-dimensional at large distance). **The step that fails is 8.5,
  Steps 1 and 2.** U(1) has no pair with P_1 P_2 = -P_2 P_1, every link field is neutral, and constant fields along the four axes cost no action and are not gauge directions. The curl has rank
  3|L| - 3 there (four constant modes, minus the constant gauge transformation, which acts trivially), so Z contains beta^{-(3|L|-3)/2} (up to the factor from the constant background flux, which is
  extensive and cancels), a(D;2D) grows like (3/2) log beta and s(D;2D) -> infinity: the hypothesis of Lemma W1 fails at every fixed box for large beta. (The rank is proved; the rest of this sentence is argued.)
- **Fixed physical size (test 2): not met.** beta_0(n, eps) is not explicit here (compactness), and nothing is said about n growing with beta. As the cutoff is removed at
  fixed n the thin side n a(beta) goes to zero. So Theorem W does not touch the crux.
- **New input or restatement (test 3).** It is a proved gap in infinite volume at weak coupling, not an equivalence, but it was known in substance. Measured against row 862 alone it settles (A1-all), (B-all)
  and the lower bound on the tension (7.3 and 7.4 of gap-pe-max.md), for M >= 3 even or odd, with the rate (1-eps) omega_n in place of 1/(12.4 n) (half of it if distance is measured in
  the l^1 sense). It treats the Wilson action only, not the perturbed actions of node T2 / theorem S1 (rows 669, 842). Row 862's beta_0(n) is explicit (order n^54 log n); mine is not.
- **Why row 862's window theorem could not simply be continued.** A gap on every base side does not give the starting box: G(x,y) = q^x + q^y (q >= 2 an
  integer) satisfies everything in 8.2, has gap log q for every y, and s(D;2D) = q^D. The starting box has to be computed; Lemma W3 does that.
- **GUIDE (Monte Carlo on the real model, work/pass3/thin_mc.c; n = 2, tree value omega_2 = 1.317).** The mass seen by loops that wind around the fibre is 1.293(1), 1.295(2), 1.294(3) for M = 6, 12, 24 at beta = 8,
  and 1.217(2), 1.255(2), 1.306(2), 1.312(2) for beta = 3, 4, 16, 32 at M = 12.

**SU(N).** Theorem W holds for SU(N) with the twist z = exp(2 pi i k/N), gcd(k,N) = 1, in the (1,2) plane, omega_{N,n} = 2 arcsinh(sin(pi/(N n))) in place of omega_n, and t = 1 - e^{-2 beta n^2}. Changes:
S = sum_p (1 - (1/N) Re(sigma_p tr U_p)). C multiplies the direction-4 links at x_4 = 0 by e^{2 pi i/N}; in (F4) take for P_0 the trace in a representation with central character chi; Z^j(x,y) = Tr(C^j T_y^x) > 0 is the partition function with the extra twist e^{2 pi i j/N} in the (3,4) plane.
Exchange of axes 3, 4 gives Z^j(x,y) = Z^{-j}(y,x); complex conjugation of all links with the exchange of axes 1, 2 keeps the (1,2) twist and gives Z^j(x,y) = Z^{-j}(x,y). So every sector trace
G_chi = (1/N) sum_j chi(j)^* Z^j, chi a character of Z_N, is symmetric in (x,y), and 8.4 applies to each. *Lemma Z:* average over Z_N fields on the base links. With w_b(zeta) the weight of the stack at b
multiplied by zeta, G_chi = int w prod_b w^_b(chi), w^_b the Fourier coefficients on Z_N, and |w^_b(chi)| <= w^_b(1) - min w_b <= (1 - e^{-2 beta n^2}) w^_b(1) for chi != 1. For the loop the exterior may carry any of the N
characters, so on a torus |<W>_{x,y}| <= t^A + t^{xy-A} + (N-2) t^{xy}; the limit bound t^A is unchanged. Parts (b) and (c) hold for each chi != 1 with its own tension sigma_chi, and in 8.7 the bound becomes
rho_k = 4.2 s_k + 1.2 (N-1) t^{2 D_k^2}. (These three remarks are corrections by referee 3.) *Lemma W3:* P_1 P_2 = z P_2 P_1
has one solution up to conjugation (clock and shift) and it is irreducible, so P_3, P_4 are central: N^2 orbits, stabiliser Z_N. The adjoint action of (P_1, P_2) splits the complexified Lie algebra into the
N^2 - 1 characters (a,b) != (0,0) of Z_N^2, so p_1 = 2 pi(k_1 + a/N)/n, p_2 = 2 pi(k_2 + b/N)/n, one of which has distance at least 2 pi/(N n) from 2 pi Z. Z^0 = (1+o(1)) N e^{c(beta)|L|} det(Delta)^{-1}, the
Z^j with j != 0 are exponentially smaller, and the factor N cancels in G_chi. For other simple groups no twist leaves only isolated flat connections in the thin plane (Borel, Friedman, Morgan; recalled, not looked
up), so the proof does not apply to them.

**Corollary W4 (what the continuum version needs; PROVED as an implication).** Take cutoffs with thin side s = n_j a_j fixed, beta_j -> infinity, and suppose that for one integer K and all j
the number s_+(K n_j; 2K n_j) at beta_j is at most 1/40. (It is enough that 2 log G_+(Kn_j, 2Kn_j) - log G_+(2Kn_j, 2Kn_j) <= log(41/40): four partition functions of small tori.) Then for every base side
M >= 2K n_j the gap on H_+ is at least log(40/18)/(K s) = 0.79/(K s) in physical units. In infinite volume, at each fixed cutoff, the limit state of (d) exists and local gauge-invariant functions cluster at
that rate. The constants do not depend on the cutoff.
*Proof.* Lemma W2, and 8.7, which uses only Lemma W2 for the sign + and Lemma Z. QED
In the Gaussian limit s_oo(3n;6n) is .0098 for n = 2 and decreases to .00168 for large n (mode sums, GUIDE), so K = 3 leaves a factor 2.5 to 14.9. The missing input is a
statement about **one small box, without zero modes, at the small coupling g(s)**. Row 669's plan asked in addition for a gap theorem for all
effective actions with uniform control of an infinite base. That part is not needed: the hypothesis is a combination of partition functions, which block-spin steps preserve, while the doubling runs on the
original lattice, where the transfer operators are exact.
I have not derived the one-box input. Row 2453 claims it, from the public constructions: (2396), and (2406) at fixed small physical size. Referee 5 and I read its proof and found no failing step (section 11).
Even with it the result is R^2 x T^2 with a small torus. W4 says nothing uniform about the tension; section 12 does, given that input and a vortex weight. Letting s grow through the scale where g(s) is of order one is again the crux ((AC') of row 669).

### 8.9 Unequal thin sides: where SU(2) itself loses this gap (ARGUED: one loop and Monte Carlo)

Let the fibre have sides n_1 >= n_2. The proof of Theorem W works for every pair: in each colour p_1 is an odd multiple of pi/n_1 or p_2 one of pi/n_2, so all modes are massive, with
omega = 2 arcsinh(sin(pi/(2n_1))) at the bottom. So the gap holds for beta >= beta_0(n_1,n_2,eps). But beta_0 must grow with the ratio n_1/n_2.

*One loop.* Let the holonomy around direction 2 be exp(i theta sigma_3) up to conjugation, 0 <= theta <= pi. A slowly varying theta costs (beta/(2 n_2)) (d theta)^2 per site (x_1,x_3,x_4). The two charged gluons
have momentum (2 pi k + 2 theta)/n_2 in direction 2 and produce, per site (x_1,x_3,x_4), the potential
  V(theta) = 2 sum_{k < n_2} int d^3p/(2 pi)^3 log( 4 sin^2(p_1/2) + 4 sin^2(p_3/2) + 4 sin^2(p_4/2) + 4 sin^2((pi k + theta)/n_2) ),
lowest at theta = 0 and pi (the two deconfined phases of the short direction) and highest at theta = pi/2. The twist demands theta(x_1 + n_1) = pi - theta(x_1). The vacuum of Theorem W is theta = pi/2, and
theta - pi/2 is antiperiodic in x_1, so its lowest mass m is given by
  4 sinh^2(m/2) = 4 sin^2(pi/(2 n_1)) - |V''(pi/2)| n_2/beta.
This is negative for n_1 > pi (beta/(n_2 |V''|))^{1/2}, which is 2.40 beta^{1/2} for n_2 = 1 and 3.64 beta^{1/2} for n_2 = 2 (work/pass3/wide_oneloop.py); for large n_2, where V'' = -(4/3)/n_2^3, it reads
  n_1/n_2 > (3 pi^2 beta/4)^{1/2} = 2.72 beta^{1/2}.
Beyond that point the field sits near theta = 0 and theta = pi, and the twist forces a domain wall across direction 1. The position of the wall is a field on the infinite (3,4)-plane. Either it is massless, or the
wall locks to the lattice and translations in direction 1 are broken. In both cases there is no unique vacuum with a gap. (Next to the line there is a narrow strip in which the position of the wall is still disordered and
a small gap survives; the transition is of Kosterlitz-Thouless type. Added by referee 3.)

*Monte Carlo* (work/pass3/wide_mc.c; base 24 x 12; referee 3 checked beta = 4, n_2 = 1, n_1 = 4 and 6, and the square fibre n = 4 at beta = 2.2 to 2.7 with an independent code, work/ref3/r3_mc.c). Q is half the trace of the loop around direction 2, m_2 = <|average of e^{i pi x_1/n_1} Q|^2>, which vanishes in a large base for the vacuum of
Theorem W and stays positive when the wall is locked (for a massless wall it falls like a very small power of the base size); "mass" is the effective mass of the lowest mode of Q at distance 1.

| beta, n_2 | n_1 = 3 | 4 | 5 | 6 | 7 | 8 | 10 | one loop: unstable from |
|---|---|---|---|---|---|---|---|---|
| 8, 1: mass (one loop) | .851(12) (.86) | .592(11) (.60) | .378(11) (.41) | .192(10) (.23) | .0151(1) | .0097(1) | .0066(1) | n_1 = 7 |
| 8, 1: m_2 | .0002 | .0003 | .0006 | .0019 | .159 | .249 | .303 | |
| 4, 1: mass (one loop) | .704(14) (.74) | .287(9) (.39) | .0171(2) | .0130(2) | - | .0097(1) | .0076(1) | n_1 = 5 |
| 4, 1: m_2 | .0005 | .0026 | .230 | .270 | - | .298 | .312 | |
| 4, 2: mass (one loop) | - | .584(12) (.62) | - | .198(10) (.28) | .045(1) (.11) | .0256(4) | .0165(2) | n_1 = 8 |
| 4, 2: m_2 | - | .0011 | - | .0066 | .079 | .150 | .202 | |

The small masses on the right are finite-size values: at beta = 4, n_1 = 6, n_2 = 1 the mass is .0130, .0065, .0046 for a base of length 48 and width 6, 24, 48 (one further run, width 12, was stuck in a state where the
wall winds around the base, and is not used), while at n_1 = 4 it stays at .28 to .29 for all four widths. The three small values agree within about 10 percent, without a free parameter, with (K T W)^{-1/2}, the value for a free
massless wall on a base T x W, K = sigma_w n_1^2/pi^2 with sigma_w = 6.57 the one-loop wall tension (referee 3, work/ref3/r3_wall.py).

*Consequences.*
1. (ARGUED) beta_0(n_1,n_2) grows at least like (n_1/n_2)^2/7.4 (large n_2). The same formula would make square fibres unstable only for beta < .37 (n = 2) or beta < .14 (large n); it is derived for n_1 much larger than n_2, so
   for square fibres this is an estimate, and the Monte Carlo below shows no instability.
2. (ARGUED) No lemma of the form "if the twisted thin torus (n_1,n_2) has a gap, or passes a one-box test, then so does (2n_1,n_2)" can hold at weak coupling with constants that ignore n_1/n_2. Iterated, it would reach the
   region without a gap.
3. For arguments that grow the thin torus this is a sharper test than U(1): group, action and twist are the same, only the shape differs. The region with a gap in the plane of the two thin sides is bounded
   by curves of slope about 5.4/g(n_2) (beta = 4/g^2), and a proof has to stay between them.

*Square fibres (GUIDE, same code, base 24 x 12, work/pass4/square4.txt, square_strong.txt).* The mass m of the lowest state seen by the loop around a thin direction, times n:

| n = 4 | tree | beta = 8 | 4 | 3 | 2.7 | 2.5 | 2.4 | 2.3 | 2.2 |
|---|---|---|---|---|---|---|---|---|---|
| n m | 2.99 | 2.94(3) | 2.88(5) | 2.87(6) | 2.82(7) | 2.50(6) | 2.47(4) | 2.99(6) | 3.89(8) |

For n = 3: 2.89 (tree), 2.47(4), 2.33(3), 2.35(4), 2.71(5) at beta = 2.5, 2.4, 2.3, 2.2. So along square fibres there is no sign that the gap closes on the way to a thick torus, but **the gap in units of the thin side is not monotone**: at
fixed n it first falls by about a fifth as beta decreases, and only then rises. At fixed beta = 2.7, on bases 4n x 2n, referee 3 finds n m = 2.66(2), 2.63(2), 2.50(2) for n = 4, 6, 8, while the tree values rise (2.99, 3.07, 3.10). So these
numbers contradict any inequality that carries a lower bound on n m(n) from n to 2n without loss (GUIDE, for the state seen by the loop, at one beta).

*Who had it before.* The mechanism is known. A short direction deconfines (Borgs and Seiler, CMP 91 (1983) 329). The loss of the twisted vacuum when the one-loop self-energy of the lowest mode exceeds its tree mass is its "tachyonic
instability" (Guralnik, Helling, Landsteiner, Lopez, hep-th/0204037); on R^2 x T^2 with equal sides and a small flux it sets in at N of order 1/g, with N in the role of n_1/n_2 (Hayashi, Tanizaki, Unsal, arXiv:2505.07467, section 3.1;
Guvendik, arXiv:2411.12838; these references are from referee 3, I did not read them). Hayashi and Tanizaki (arXiv:2405.12402) add a centre-stabilising term when one circle is much longer than the
other. Two papers on this geometry (that one and Guvendik, Schaefer, Unsal, arXiv:2405.13696, the second read only in part, both through a fetch agent) have no statement about unequal circles without such a term, and I found none in the record.
For square tori, Monte Carlo results on the string tension against the torus size are in Bergner, Gonzalez-Arroyo, Soler, arXiv:2505.10396 (abstract only). *Row 2453* allows only a fixed finite set of side ratios, with beta large
depending on the set, so it does not conflict.


## 9. Theorem E: a smaller test box for the original criterion

STATUS: PROVED (constants certified with exact fractions in work/pass2/certE.py; tested on solvable 4D models in work/pass2/modelsE.py).
It concerns the full partition function of the untwisted torus. **It is a gain in constants, not in kind:** the brief allows the box to be as large as
one likes, so it does not move the crux.

*Prior work.* **Row 2463, Theorem 36 (transfer.md L4699-4801, 14 December) had a stronger result for large boxes.** It takes any rational ratio r > 1, time T and space rT. In the units used below its threshold is l <= .0594 = 1/16.8 at
r = 2 (stated there as 1/18) and l <= .01179 = 1/84.8 at r = 3/2, against 1/120 here, for T above a constant that depends only on r and the margin. I missed it; referee 2 found it. I have since re-derived it by
hand and it holds (section 11). *What stays with Theorem E:* it is explicit for every u >= 2, and the proof is different (Grover's identity with unequal ratios in the two directions).
Earlier: rows 705/707 (gap-seed-shape.md, Theorem SH) treat boxes of any shape with thresholds on the excited sum of 1/1650 at ratio 2, 1/100 at 3 and about 1/12600 at 3/2 (guide value); row 2431
(Theorem OF) has 1/200 at ratio 2.

Notation: F = log Z(sides), sides integers >= 3; s(t;y) = Tr T_y^t / lambda_0(y)^t - 1 on a spatial box y = (y_1,y_2,y_3);
l_3(D) = 2F(D,2D,2D,2D) - F(2D,2D,2D,2D).

**Theorem E.** Let u >= 2 be an integer and
  l(u) = (3/2) log Z(2u,3u,3u,3u) - log Z(3u,3u,3u,3u).
If l(u) <= 1/120, then l_3(48u) <= 0.0052, so Theorem OF gives Phi(96u) <= 68 l_3(48u)^2 < 0.002, and everything that follows from
Phi <= 1/100 follows. It is enough that s(2u;(3u)^3) <= 1/180.

*Proof.* Let t < L, kappa = L/t. The loss l(t->L;y) = kappa F(t,y) - F(L,y) equals kappa log(1+s(t;y)) - log(1+s(L;y)): the vacuum terms cancel.
- (E1) The weights (lambda_i/lambda_0)^t lie in [0,1], so s(L;y) <= s(t;y), and s(L;y) <= s(t;y)^kappa because sum w^kappa <= (sum w)^kappa.
- (E2) If l(t->L;y) < (kappa-1) log 2, then s(t;y) <= sigma(l), where sigma is the inverse of h(s) = kappa log(1+s) - log(1+s^kappa) on [0,1]. Indeed
  l >= (kappa-1) log(1+s) by (E1), which excludes s >= 1. For s < 1, l >= h(s), and h increases on [0,1]:
  h' = kappa (1 - s^{kappa-1})/((1+s)(1+s^kappa)).
- (E3) For two axes i, j, sides x_i: t -> L (ratio kappa) and x_j: c -> c' (ratio rho), other sides fixed,
  l_i(x_j = c') = rho l_i(x_j = c) + l_j(x_i = L) - kappa l_j(x_i = t),  where l_j is the loss of c -> c'. (Write out both sides.) The last loss is >= 0.

Take t = 2u, L = 3u, kappa = 3/2, rho = 2. Let y_k be the spatial box with k sides 6u and 3-k sides 3u, b_0 = l(u) and
b_{k+1} = 2 b_k + 2 log(1 + sigma(b_k)^{3/2}). **Claim: l(t->L;y_k) <= b_k for k = 0,1,2,3** as long as b_k < (1/2) log 2. In (E3) double one spatial side 3u.
The loss l_j(x_i = L) has time 3u, and its slice has the side L = 3u in direction i, k sides 6u and 2-k sides 3u: that is y_k again, up to a permutation. So it is at
most 2 log(1+s(3u;y_k)) <= 2 log(1+s(2u;y_k)^{3/2}) <= 2 log(1+sigma(b_k)^{3/2}).
Hence s(2u;(6u)^3) <= sigma(b_3), so s(4u;(6u)^3) <= sigma(b_3)^2 and
  l(2u) <= (3/2) log(1 + sigma(b_3)^2),   l_3(3u) <= 2 log(1+s(3u;(6u)^3)) <= 2 log(1+sigma(b_3)^{3/2}).
Iterating from l(u) <= 1/120, the exact-fraction bounds (rounded up) are l(2u) <= .00804, l(4u) <= .00726, l(8u) <= .00554, l(16u) <= .00276, and at the last scale
l_3(48u) <= .0052. All bounds are monotone in the starting value. Finally l(u) <= (3/2) log(1+s(2u;(3u)^3)) <= 1/120 if s <= 1/180. QED

*It is strictly weaker, at the same largest box, than the condition of Theorem OF.* Let u = 2v and D = 3v, so both use boxes of side at most 6v.
Let l_3(3v) <= 1/100 and s = s(3v;(6v)^3). Since the excited sum at time 6v is at most s, l_3(3v) >= log(1+s), so s <= .01005. Then 2s - 2s^2 <= 2 log(1+s) - log(1+s^2) <= 1/100 gives s <= .00506, hence s(4v;(6v)^3) <= s^{4/3} <= .00088 and l(2v) <= .0014.
Conversely, for SU(2) at fixed v there is a beta with l(2v) = 1/120 exactly: l is continuous in beta, it is 0 at beta = 0, and it exceeds 1/120 at large beta (next
paragraph). There s(3v;(6v)^3) >= s(4v;(6v)^3) >= 1/180 (since l <= (3/2) log(1+s)), so l_3(3v) >= 2 log(1+1/180) - log(1+1/180^2) > .011 (or l_3(3v) >= log 2 if s > 1), and the
condition l_3 <= 1/100 fails.
*Large beta.* Let k be a nonzero twist in the planes through the time axis. As in Lemma W3, its zero-action configurations are finitely many nondegenerate gauge orbits, so
Z^k <= C beta^{-9|L|/2}, while Z^0 >= c beta^{-(9|L|-3)/2} from the four-parameter family of commuting holonomies. So Z^k/Z^0 -> 0 for all seven k, the eight charge sectors
get equal weights in the limit, liminf s >= 7, and l >= (1/2) log(1+s) >= 1.03 in the limit.

*How much it gains (GUIDE).* In a dilute gas of the lightest glueball and flux tubes with remembered SU(2) masses (work/pass2/thresholds.py), the largest side needed is 3.54/sqrt(sigma), against 4.51 for Theorem OF
and 6.6 for Phi(D) <= 1/100. Theorem 36 needs 3.82 at r = 2, 3.51 at 5/3, 3.45 at 3/2 and 3.47 at 1.4. So all of these are within a few percent of each other.

*U(1).* (E1)-(E3) hold for U(1). The step that fails is the hypothesis l(u) <= 1/120, which would give a gap.

*For Theta.* The proof uses only symmetry, weights in [0,1] and top weight 1, so Theorem E holds with log Theta (2.9) in place of log Z, with a neutral gap as the conclusion.


## 10. The neutral criterion needs only the last fold (a corollary of section 2)

STATUS: PROVED. This is the neutral form of row 2431; same idea, with M(x) of section 2 in place of log Z. **For M >= 64 better statements are on file** (21 December, unchecked there; I checked the ones named in section
11): critic141 section 2 asks for an excited sum of at most 1/50 for Theta on the same box; critic142 and orientation141 compare the averages over eight twists on the same two boxes and allow r <= 1/122 (my
combination of the second bound of critic142 (1) with the first row of critic141's table; printed there: 1/358 for M >= 64, 1/108 for M >= 1024), while the hypothesis below implies r <= 1/299. By 2.9, Theorem OF applied to
log Theta is also a last-fold criterion with a neutral conclusion for every D >= 3, with the better constant 1/100. What stays with Proposition 10 is the condition on the traces N_j themselves, and one page.

**Proposition 10.** For a box p let p_i be p with the three sides other than i doubled. If a_i(p_i) <= l <= 1/300 for all four i, then A(2p) <= 270 l^2. On a cube p = D^4 the
hypothesis is the single number 2M(D,2D,2D,2D) - log N(2D) <= 1/300.

*Proof.* Write D_S for doubling the sides in S. From the definitions, a_i(D_j q) = 2a_i(q) + a_j(D_i q) - 2a_j(q) <= 2a_i(q) + a_j(D_i q) for i != j. Put b_0 = l,
b_{k+1} = 2b_k + c b_k^2, c = 2.16, that is 1 + c b_{k+1} = (1 + c b_k)^2. With l <= 1/300 these are the numbers of section 2.7, and b_3 <= .02735 < 1/36.
*Claim P_k: a_i(D_S p_i) <= b_k for every i and every S with |S| = k and i not in S.* P_0 is the hypothesis. Let P_k hold, and let S = R + {j} with |R| = k, i not in S,
j not in R. Then a_i(D_R D_j p_i) <= 2 a_i(D_R p_i) + a_j(D_i D_R p_i). Since D_i p_i = 2p = D_j p_j, the last term is a_j(D_j D_R p_j) <= c a_j(D_R p_j)^2 <= c b_k^2, by
Proposition 5 and P_k for (j,R). So P_{k+1} holds.
Now use (3) at the box 2p. Its terms are a_i(D_S 2p) with i not in S and |S| = 0,1,2,3, and D_S 2p = D_i D_S p_i, so by Proposition 5 each is at most c b_{|S|}^2:
A(2p) <= c [8b_0^2 + 4b_1^2 + 2b_2^2 + b_3^2] < 270 l^2, the sum already estimated in 2.7. QED

Theorem N follows, since a_i(p_i) <= A(p). By the GUIDE of 5.3 there is no gain in size over Theorem OF for a confining theory.


## 11. Checks of unchecked results on file

These are results of others that bear on sections 8 to 10. "Holds" means that I went through the argument by hand and found no step that fails. It is one pass by one reader, except where a referee is named.

1. **Row 2463, Theorem 36 (transfer.md L4699-4801). Holds.** Checked: d_r increasing and D >= d_r(S), which uses that every weight has multiplicity at least 1, so w_i <= S; the enlargement (309), (310) by convexity and by the
   monotonicity of the log integral per site; the comparison (311) of the two logarithmic derivatives; (312); the limit of the bound for (D^+ - D)/(h g_1), which is negative exactly under (307); the
   discretisation T_j = q floor(2^{j/N} T/q). Referee 2 re-derived (309)-(312) independently. Since only symmetry, multiplicities at least 1 and weights in [0,1] are used, it holds for log Theta as well. (It would
   not apply directly to the traces N_j of section 2, which carry the factor 1/4.)
2. **critic141, section 1. Holds:** the identity (2) there, Theta = sum_B Tr(P_B T_B^t) in every frame, and the domination ||T_B|| <= lambda_0. (This is Lemma W of row 731, already checked by row 732.)
3. **critic141, section 2, first row of the table. Holds:** excited sum u(M;(2M)^3) <= 1/50 with M >= 64 gives every eigenvalue but the vacuum at most e^{-.055/M} on every integer cube of side at least 2M. Checked: inequality (5), the constants
   C = 1.25, K = 3.795, gamma = .055. (Referee 2 recomputed the constants of all three rows.) Section 3 there (limits) was not checked.
4. **critic142 and orientation141.** Referee 2 re-derived the second bound of critic142 (1), min(O,D) - 1 <= (7/3)r + 12r^2: holds. The first bound, D - 1 <= 4r + 24r^2, is not proved by its text (section 6); it is not needed for the criterion.
5. **Row 2453 (ym4d-fresh-attack-astra63/build.md), the gap on R^2 x T^2 at fixed small physical size, (2406). No failing step found.** The last step, from the one-box input (2396) to Theorem 1130, holds: it is Lemmas W1 and W2 with a gradual lengthening in place of the doubling.
   For the input itself I read, line by line, sections 61-67 (one-step decoupling, imports from the November release), 74-80 and 127-130 (locality, transfer between boxes), 609-630 (the weak box), 631-664 (likelihood of the whole refinement, twisted boxes, the gap) and 713-724 (local estimates on boxes of polynomial
   size). By hand I checked, among others: the affinity bound (2293), Lemma 1085, the powers of the volume and of the coupling in (2353)-(2361), the kernel in (2370), the label count in (2320), the convexity bounds (541) and Theorem 212, the folding identity (2597). The idea is that the log likelihood of the whole
   refinement against an explicit coarse law is a sum of local terms, that it is almost constant on one reference cube, and that this passes to other boxes, twisted ones included, by local comparison.
   *The choice of the family* (sections 74-76, 182-183, 613, 637, 638): I read Lemmas 198-204, 410-414, 1072, 1103, 1104. For the part that decides how small the box may be I also opened the Lean files they cite: WilsonThermometerWeakMatrixClock, -Panels, -Run, -Dates, -School L23-58,
   WilsonMatrixTicketLengthsLender, -Fares, Price/Intent, Price/Length, Pane/Divisors, and the lemmas that build the waits. They say what the text says: every sufficiently large starting value is allowed, the period list is 4(M+k+1), the minimal length can be kept at 0, any calendar that satisfies `Paid` and
   `AsDivisors` can be fed in, and the extra claim of the lender is separate from the prediction, so that it can be dropped for the auxiliary families.
   *The cited one-step bounds.* For (524), (525), (532), Lemma 323 and Lemma 413 I opened the Lean statements they cite and compared them with the text. They agree: the error b^{-25/8} in (524) is `exponent 6` in ForecastRate; the weight in (525) is `spread` with rate (log b)^{-4}
   (`candles`), degrees up to e + 2; the factors 1/16, 1/16 and C b^{-1/10} in (532) are 8 `glint` and 8 `fn` with `glint` = 1/128, `fn` = v credit b^{-11/10}/(H/sqrt b)^2, and the quantities used exist on a part of a history; the extra request of Lemma 323 follows from the clause `pays` of `Paid`; and
   the formal coefficients in Lemma 413 depend only on the blocks and stages between the level and the top (`flying`, `physical`). The witness with all these properties at once comes from H7JointVisionWeakBookElection.original, which accepts any further predicate with `AllPrices`. Row 2469 had already checked Lemmas 198, 323, 410 and (524) to (542) in the same way, and row 2458, part B, sections 68 to 72.
   *Not followed:* the Lean proofs below those statements, and the public construction itself. I compared statements and definitions with the text by reading, and ran no Lean check. No step was recomputed by machine.
   *Independent check of sections 609 to 659.* Referee 5, a fresh reader who was not shown my reading, went through these sections and the earlier lemmas they use and re-derived the main estimates (work/ref5/report.md). It found no step that fails: given the statements quoted from the Lean release, Theorem 1112,
   Lemmas 1128 and 1129, Theorem 1130 and Lemmas 1072, 1103, 1104 hold. Two findings. Eight lemmas (1072, 1075, 1083, 1086, 1087, 1094, 1103, 1126) use more of the Lean construction than the statements quoted in the note say; it went to the cited files or proofs and found each use justified, by reading.
   And the gap needs the untwisted asymptotics only up to a power of B, so the sharp zero-mode integral of sections 640 to 645 is not needed for it. It tested the leading coefficient of (2393) on an actual integral, SU(2) on one site with the twist: 1.016(2) times the prediction at beta = 80, the deviation falling like
   1/beta. (I reran this script: 1.0155(19).) Sections 713 to 724 were read in full by referee 4, with the same outcome.
   *Still missing:* a Lean replay of the edits behind Lemmas 198, 410, 1072 and 1103, and a check of the public construction itself.
6. **Row 2453, sections 665-672 (return to R^4), read only.** Theorem 1147 there is conditional: it needs the neutral gap in the flux sector to stay positive as the magnetic sides grow. That is the crux again.


## 12. A string tension bounded below uniformly in the cutoff, on small thin tori (Theorem S)

**Status: PROVED GIVEN inputs that are not mine:** the November 2026 construction in the form in which row 2453 uses it, and the statements of row 2453 listed in 12.2. Everything else is proved below, and referee 4 found no step of weight that fails (section 13).
*Checks of the inputs, all by reading, none in Lean.* The one-step bounds and the choice of the family in Lemmas 198, 323, 410 and (524) to (542): row 2469. Sections 68 to 72: row 2458, part B. The parts on which this section rests most directly: sections 609 to 659 by me and by referee 5,
sections 713 to 724 by me and by referee 4, both fresh readers. No failing step was found (section 11, item 5, says what was not followed). Numerical checks of the geometry in Steps 4 and 5: work/pass5/check_vortex.py (SU(2)), check_vortex_su3.py (SU(3)), and independent ones by referee 4, work/ref4.

**What it says.** Take SU(n) on R^2 x T^2 with a 't Hooft twist through T^2, where T^2 has a small *fixed physical* size, and let the lattice spacing go to zero along the lattices and couplings of the matched family of row 2453. Then two things hold with the same constants for all these lattices.
In every sector of electric flux along the long circle there is a gap of order 1/size above the lowest state. And such a flux costs an energy per unit length that is bounded below by a positive constant: the string tension of this compactified theory stays away from zero along these lattices.

**What was known.**
- Row 2453, Theorem 1130 and (2406): the gap in the sector without flux along the long circle, uniformly in the cutoff. Its section 659 says that it "does not bound the energy of a state carrying nonzero electric flux along the long circle".
- Misumi (arXiv:2612.00849, III.3) says of his lower bound on the tension, which is (a) of Theorem W, that it "vanishes along the continuum scaling at fixed L", and he names the continuum at fixed L as the next step.
- **Rows 669 and 676** (record/library/gap-skeleton-max.md, L289 and nodes N3, N4; gap-skeleton-final.md, T3 (a), T4): the statement itself is a target there, "a mass gap and an area law, at weak coupling, with two infinite directions, uniformly in the cutoff". Lemma 5 of row 669 (L297) also has, as a
  sketch, the step used in (S.2) below: a vortex weight bounded for all long sides, and a gap uniform in the long side, give a tension sigma >= c F_0/L_0^2 with L_0 = C m^{-1} log(1/F_0). The vortex bound used there is the bare one, which depends on the cutoff. I had missed this; referee 6 found it (referee 2 had already asked for it).
- Row 862 lists a lower bound for the tension as open, and row 2437 names a lower bound for a twist ratio at fixed physical size as unproved. Tanizaki and Unsal (arXiv:2201.06166) have the physical picture: centre vortices of finite action, a dilute gas, an area law.
- The device of Step 5, spreading a centre vortex over a wide tube to bound a twist ratio from below, has predecessors in the separate thread (_astra-thread/research/mass-gap/ym4d-20261215/followup): twist37.md, and vortex44.md with Z^{tw}/Z >= c exp(-C D),
  D = (beta n^2/H^2) log(2H), H = min(n, sqrt(beta)), for SU(2) on n^4 sites; vortexcheck44.md, a reading by the same model family, finds no further failing step and improves D to beta + n^2 log(2 min(n, sqrt(beta))).
  The idea that a twist costs less when its flux spreads over the plane across the vortex is in Kovacs and Tomboulis (hep-lat/0002004), without a bound. Row 1533 has a box-uniform bound of this kind for U(1). For SU(2) these bounds are at the bare coupling and n counts bare sites, so they are not uniform in the cutoff. I had missed them; referee 4 found them.
- That an area law follows from the energy of electric flux is a theorem of Tomboulis and Yaffe for SU(2) (Commun. Math. Phys. 100 (1985) 313) and of Kanazawa for SU(N) (arXiv:0808.3442, Theorem 2). See 12.5.
- So the lower bound in (c) was a known target. Neither I nor referees 4 and 6 found an earlier proof of it, or of a vortex weight uniform in the cutoff, in build.md, record/library, FINISH.md, _astra-thread, Misumi's paper or on the web (searches, not a guarantee).

**What is new here:** Proposition T: the weight of one centre vortex, relative to no vortex, is at least e^{-K} with K independent of the cutoff and of the long sides. With it the lower bound in (c) is proved (given the inputs). Parts (a), (b) and the upper bound in (c) are short
consequences of row 2453 and section 8.

**What it is not.** It is not R^4. The torus is small, so the theory is weakly coupled at that size, and nothing is said about letting the size grow. The crux is not touched.

### 12.1 Statement

G = SU(n), n >= 2, d = n^2 - 1, z a primitive n-th root of unity, Z = {w : w^n = 1} the centre. C and c are positive constants that may depend on n and on the choices fixed in row 2453, never on B, on the refinement N or on the long sides.

*Boxes.* Axes 0, 1, 2, 3; sides t, 2S, 2S, L. Z^w(t,L) is the Wilson partition function with the twist z in the (1,2) plane and the twist w in Z in the (0,3) plane (Z_D(z,w) in row 2453, (2384)). For a character chi of Z

  G_chi(t,L) = (1/n) sum_w chi(w)^{-1} Z^w(t,L) = Tr(T_L^t on H_chi),

T_L the transfer operator in direction 0 for the slice (2S,2S,L) with twist z, and H_chi the subspace where the central cut perpendicular to axis 3 acts as chi (the electric flux along axis 3; Lemma 1123). lambda_chi(L) is the largest eigenvalue of T_L
on H_chi, E_chi(L) = log(lambda_1(L)/lambda_chi(L)) the flux energy, chi = 1 the trivial character.

*Lattices.* The matched family of row 2453, sections 637-638: at refinement N there are d_N lattice steps per physical unit. For a stage v and a level h with U_v/2 <= log d_h <= 2v U_v let B = b_h be the coupling parameter at level h (an inverse coupling; it goes to infinity
with v), s a multiple of 64 of polylogarithmic size in B, and S = s d_N/d_h. So 2S lattice steps are the physical length a_v = 2s/d_h, which stays fixed when N grows, and a_v -> 0 as v -> infinity. "For large B" means: above a threshold that may depend on the
stage v; U_v is chosen after all thresholds of its stage (Lemma 1104), so this holds for all large v.
*Which sizes.* s runs through the multiples of 64 between two powers of 2 + log B ((2326); take the second exponent larger by at least 1), and consecutive d_h in the range differ by the fixed block length of the stage, which is smaller than 2 + log B. So for each large v the sizes a_v fill the whole window (1/2 + o(1)) U_v <= log(1/a) <= (2v - o(1)) U_v,
up to a relative rounding error of at most 64/s. Between the windows of v and v + 1 there may be gaps: row 2453 chooses U_{v+1} after thresholds that are not bounded in terms of U_v.

**Theorem S.** Let 0 < mu < pi/n. There are an integer R_0 = R_0(n,mu) and functions 0 < sigma_*(B) <= eps(B) with eps(B) -> 0, such that for large B, for all refinements N with d_N >= d_h B, and all bare couplings supplied by the family:

(a) for **every** character chi and every integer L >= 2R_0 S, lambda_chi(L) is a simple eigenvalue of T_L on H_chi, and the rest of the spectrum there lies in [0, e^{-mu/S} lambda_chi(L)];
(b) there is sigma_chi >= 0 with S |E_chi(L) - sigma_chi L| <= (1/4) e^{-mu (L-S)/S} for all integers L >= 2R_0 S;
(c) for chi not 1: **sigma_*(B) <= S^2 sigma_chi <= eps(B)**, and one can take sigma_*(B) = exp(-B^{1+o(1)});
(d) for every bounded gauge-invariant F of finitely many links the limit of <F> on the boxes (t,L), with twist z only, exists as t, L -> infinity in any manner; it has the properties listed in 8.1 (d), with the rate mu/S. For the loop W around an R x T rectangle in a (0,3) plane,
    (1/n) times the trace, 0 <= <W> <= e^{-sigma R T}, sigma = sigma_chi for the character w -> w.

In physical units: gap at least 2 mu/a_v within each sector, tension between 4 sigma_*(B)/a_v^2 and 4 eps(B)/a_v^2, for all refinements at once. (a) to (c) are statements about the spectrum and keep a meaning in a continuum limit. (Remark, not proved here: <W> itself is expected
to go to 0 with the lattice spacing, because of the self-energy of the line. So the bound on <W> says little in that limit.)

*What is left when the cutoff goes to zero (a two-line consequence).* Fix the stage, h and s, so a_v and B are fixed, and let N grow. For every integer r >= 2R_0 the length L = rS is the fixed physical length r a_v/2, and by (b), (c) the numbers S E_chi(rS) <= eps(B) r + 1/4 and S^2 sigma_chi <= eps(B)
are bounded. So along a subsequence of N they all converge, and the limits e_chi(r), s_chi satisfy |e_chi(r) - s_chi r| <= (1/4) e^{-mu (r-1)} with **s_chi >= sigma_*(B) > 0**: linear flux energies with a positive slope survive. (That these numbers belong to a continuum theory is not claimed; none is constructed here.)

### 12.2 Inputs from row 2453

(Line numbers refer to record/ym4d-fresh-attack-astra63/build.md.)

(I1) *One box at level h* ((2366) L36815, (2393) L37287, Lemma 1129 L37324). For k_0, k_3 in a fixed finite list of multiples of 64, as B -> infinity, uniformly in N and in the supplied couplings,

  Z^1(k_0 S, k_3 S) = (1 + o(1)) n exp(c_B k_0 k_3 + Phi(k_0,k_3)),   max over w not 1 of Z^w(k_0 S, k_3 S) = o(Z^1(k_0 S, k_3 S)),

  c_B independent of k_0 and k_3, |Phi| <= C log log B, and 2 Phi(R,2R) - Phi(2R,2R) <= C R e^{-pi R/n} + o(1). The box (64S,2S,2S,64S) without any twist has Z <= B^C Z^1(64S,64S).

(I2) *Two starting levels on one lattice* (Lemma 1104, L36469). Let ell be the block length of stage v and i the least integer with ell^i >= B^{1/4}. For large B the level h' = h + i also lies in the range (2343). So the *same* bare lattice with the *same* bare coupling can be described by the
  auxiliary family that starts at h, which gives (I1), and by the one that starts at h', with parameter B' = b_{h'} = B(1+o(1)). The same s serves as side of the reference cube for both. Units of level h' ("sites" below) are d_N/d_{h'} bare steps. So

  X = the periodic cube of side s sites, untwisted;      S = s ell^i sites;      **m := 2S = 2 s ell^i sites is the thin side,  between 2 s B^{1/4} and 2 s ell B^{1/4}.**

  *This is the most exposed input.* (I1) and (I3) are used for two auxiliary families on the lattices of one matched family, with the same bare couplings. That such families exist (Lemmas 198, 323, 410, 1072, 1103, 1104) is shown by edits, described in prose, inside existential proofs of the Lean release.
  Row 2469 checked those of Lemmas 198, 323 and 410 by reading and found them correct; Lemmas 1072, 1103 and 1104 were read, with the Lean files they cite, by me and by referee 5, who found no failing step. Nobody has compiled the edits: the replay of row 2471 stopped while the *unmodified* release was still being built (26,012 of 37,657 files), before any edit was tried.

(I3) *The local estimates of sections 713-724 (L39944-40450), for the family that starts at h'.* U is the field at level h' (a field on the sites just defined), J_loc the local Gaussian law (2581), F_loc the local action F_D^o of section 714 in the extension of section 721, c_loc the constant c^o of (2576),
  LL = 2 + log B', beta in [B'/2, 2B'] the inverse coupling at level h'. A torus D has sides between s and s B^2 sites, multiples of s (C_0 = 2 in (2573)); v_D is its number of sites. The statements are quoted where they are used.

### 12.3 The gap in every flux sector: (a), (b) and the upper bound in (c)

*Structure.* Reflecting axis 0 reverses the orientation of the (0,3) plane and not that of the (1,2) plane, so Z^w(t,L) = Z^{w^{-1}}(t,L). Exchanging axes 0 and 3 does the same, so Z^w(t,L) = Z^{w^{-1}}(L,t). Hence G_chi is real and G_chi(t,L) = G_chi(L,t), for every chi.
T_L is a positive trace class operator, and H_chi contains the vectors psi of (F4), with P_0 the trace in a representation whose centre acts as chi. So the facts (F1) to (F4) of 8.2, and with them Lemmas W1 and W2 and inequality (W.1), hold for every G_chi. Write g_chi(t;L) = log(G_chi(t,L)/lambda_chi(L)^t),
s_chi = e^{g_chi} - 1, e_chi = log lambda_chi, l_chi = lim e_chi(L)/L, kappa_chi(L) = e_chi(L) - l_chi L >= 0.

*Starting box.* By (I1) all the twists w not 1 together are o(Z^1), and the factor n cancels 1/n. So for every chi: G_chi(k_0 S,k_3 S) = (1+o(1)) exp(c_B k_0 k_3 + Phi(k_0,k_3)). With (F2),
  g_chi(RS;2RS) <= 2 log G_chi(RS,2RS) - log G_chi(2RS,2RS) = 2 Phi(R,2R) - Phi(2R,2R) + o(1) <= C R e^{-pi R/n} + o(1).                     (S.1)
Choose R_0, a multiple of 64, so large that s_0 := exp(2 C R_0 e^{-pi R_0/n}) - 1 satisfies 18 s_0 <= e^{-mu R_0} and s_0 <= 1/40; this is possible because mu < pi/n. For large B then s_chi(D;2D) <= s_0 with D = R_0 S, for every chi.

*(a)* is Lemma W2: for L >= 2D the ratio of the second to the first eigenvalue on H_chi is at most (18 s_0)^{1/D} <= e^{-mu/S}.

*(b)* Let 2D_k <= L < 4D_k, D_k = 2^k D. By (W.1) with x = L - S, y = L, and by Lemma W2 as in 8.6 (c),
  0 <= S kappa_chi(L) <= g_chi(L-S;L) <= s_chi(L-S;L) <= (18 s_0)^{(L-S-D_k)/D} . (4.2/18)(18 s_0)^{D_k/D} <= (1/4) e^{-mu(L-S)/S}.
(The factor S on the left is what makes (b) uniform in the cutoff: S E_chi is the energy in units of the size of the torus.) With sigma_chi := l_1 - l_chi, E_chi(L) = sigma_chi L + kappa_1(L) - kappa_chi(L), which is (b). Since lambda_1(L) is the norm of T_L, E_chi >= 0 and sigma_chi >= 0.

*(c), upper bound.* Let L = 2RS with R a multiple of 64. By (W.1) with x = L/2, y = L: L kappa_chi(L) <= 2 g_chi(L/2;L), and g_chi(L;L) <= g_chi(L/2;L). So
  log(G_1/G_chi)(L,L) = L (sigma_chi L + kappa_1(L) - kappa_chi(L)) + g_1(L;L) - g_chi(L;L) >= sigma_chi L^2 - 3 g_chi(RS;2RS).
The left side is o(1) by (I1). With (S.1): 4R^2 S^2 sigma_chi <= 3 C R e^{-pi R/n} + o(1), uniformly in N, for every fixed R. Letting B -> infinity and then R -> infinity gives S^2 sigma_chi <= eps(B) -> 0.

### 12.4 The lower bound in (c), from the weight of one vortex

**Proposition T** (proof in 12.6). There is K(B) = B^{1+o(1)} such that for large B, for all N and all supplied bare couplings as in Theorem S, for every w in Z and every multiple Lambda of 64S with Lambda <= S B^{3/2}:

  Z^w(Lambda,Lambda) >= e^{-K(B)} Z^1(Lambda,Lambda).

*Proof of the lower bound in (c).* Let chi be not 1, of order n', and w_0 with chi(w_0) = e^{2 pi i/n'}. Since the Z^w are positive and G_chi is real,
G_1 - G_chi = (1/n) sum_w (1 - Re chi(w)) Z^w >= c_n Z^{w_0} >= c_n e^{-K} Z^1 >= c_n e^{-K} G_1 at (Lambda,Lambda), c_n = (1 - cos(2 pi/n))/n, because G_1 is an average of Z^w <= Z^1 (Lemma 1123). So
  c_n e^{-K} <= log(G_1/G_chi)(Lambda,Lambda) <= Lambda (sigma_chi Lambda + kappa_1(Lambda)) + g_1(Lambda;Lambda) <= Lambda^2 sigma_chi + 3 g_1(Lambda/2;Lambda),                     (S.2)
dropping -kappa_chi and -g_chi and using (W.1) as before. Take Lambda = 2^{j+1} D. By Lemma W1, g_1(2^j D;2^{j+1} D) <= (18 s_0)^{2^j}/18 <= e^{-mu R_0 2^j}/18. Let j >= 0 be the least integer with e^{-mu R_0 2^j}/6 <= (c_n/2) e^{-K}. Then 2^j <= C(K+1), Lambda <= C(K+1)S <= S B^{3/2} for large B, and (S.2) gives
  Lambda^2 sigma_chi >= (c_n/2) e^{-K},   so   S^2 sigma_chi >= c e^{-K}/(K+1)^2 =: sigma_*(B) = exp(-B^{1+o(1)}).   QED

The point of (S.2), which is the step sketched in Lemma 5 of row 669: the correction 3 g_1 to the linear law decreases like exp(-c Lambda/S), while a vortex costs a fixed amount e^{-K}, however long the box is. So a box of side about K S is enough, and only the *existence* of a bound K that does not depend on N matters.

### 12.5 Proof of (d)

*Limit and clustering.* The proof in 8.7 uses only this: for q >= D_k = 2^k D, 2D_k <= M < 4D_k and T_M normalised to lambda_1(M) = 1, the operator T_M^q - |Omega><Omega| has trace norm at most rho_k, and the sum of the rho_k is finite. Here the sector chi = 1 contributes s_1(D_k;M) <= 4.2 (18 s_0)^{2^k}/18, and a sector chi not 1
contributes e^{-D_k E_chi(M)} (1 + s_chi(D_k;M)) <= C(mu) e^{-2 D_k^2 sigma_chi}: here E_chi(M) >= sigma_chi M - kappa_chi(M), and D_k kappa_chi(M) <= (D_k/4S) e^{-mu(2D_k-S)/S} is bounded, by the proof of (b). So rho_k is bounded in terms of D_k/S, mu and sigma_*(B) only: the approach to the infinite-volume limit is uniform in the cutoff.

*Area law.* That the energy of electric flux bounds Wilson loops is known: Tomboulis and Yaffe for SU(2) (Commun. Math. Phys. 100 (1985) 313); Kanazawa for SU(N) (arXiv:0808.3442, Theorem 2): |<W>| <= <F_m>^{RT/(tL)} + (1 - <F_0>)^{RT/(tL)} on a box with sides t, L in the plane of the loop, F_m the
weight of the flux m. (I read Kanazawa's statement, not the paper of Tomboulis and Yaffe.) With (a) and (b) that gives an area law too. Here is a direct proof with one exponential and constant 1. Let W be the loop around the rectangle with sides R along axis 3 and T along axis 0, at one point of the thin torus. Let a, b be the ends of the side along axis 3, Y(U) the ordered product of the links from a to b, H_ch the space of matrix-valued functions psi of the slice with
psi(g.U) = g(a) psi(U) g(b)^{-1}, and T_ch the transfer operator on H_ch (the formula of 8.2, with P the projection on such functions); T_ch >= 0. (Y phi)(U) = Y(U) phi(U) maps the invariant functions to H_ch, and (Y^* psi)(U) = tr(Y(U)^* psi(U)). Integrating over the links of the box (t,L),
  <W>_{t,L} = f(T)/f(0),   f(T') = (1/n) Tr(T_L^{t-T'} Y^* T_ch^{T'} Y)   (0 <= T' <= t),   f(0) = Z^1(t,L) because Y^*Y = n.
In eigenvectors of T_L and T_ch, f(T') is a sum of terms c lambda^{t-T'} nu^{T'} with c >= 0. So f >= 0, and log f is convex: f(T) <= f(0)^{1-T/t} f(t)^{T/t}. Since YY^* <= n,
  f(t) <= Tr T_ch^t = Z^1(t,L) <tr P_a conj(tr P_b)>_{t,L},   P_a, P_b the products of the axis-0 links over the closed lines through a and b.
Now read axis 3 as time. Multiplication by tr P_a maps the sector 1 (for the cut perpendicular to axis 0) to the sector of the character chi_1(w) = w or its inverse, so as L -> infinity the last expectation tends to at most n^2 e^{-R E_{chi_1}(t)}. So
  lim_{L -> infinity} <W>_{t,L} <= (n^2 e^{-R E_{chi_1}(t)})^{T/t},   and t -> infinity gives <W> <= e^{-sigma R T} by (b). QED

(The same argument gives Theorem W (a) for rectangles in infinite volume with the true tension sigma of 8.1 (c) in place of log(1/t), and without a perimeter factor.)

### 12.6 Proof of Proposition T

**Idea.** Row 2453 describes the field U at level h' by a local action F_loc and one constant c_loc per site, with total errors that go to 0 on all boxes of size polynomial in B. At level h' the thin torus has m >= B^{1/4} sites per side, and this is what makes room: a vortex can be spread over a tube of radius rho of order B^{1/4}
(up to logarithms), so smoothly that its plaquettes are far below the fluctuations of U, which are of order B^{-1/2}. All local tests are then passed as before, and the change can be paid for link by link. The number of changed links is about rho^2 m^2, whatever the cutoff and the long sides are.

**Conventions.** D(z,w) is the box with sides Lambda', m, m, Lambda' (in sites) and the two twists; Lambda' = (Lambda/S) s ell^i is a multiple of 32m and at most s B^2. Z^w = Z^w(Lambda,Lambda). For a function phi from sites to the centre write (phi.U)(x,y) = phi(x) U(x,y) phi(y)^{-1}; on finer levels phi is taken constant on
the blocks over one site. A field on D(z,w) is a field U^ on the links of Z^4 with U^(e + l_j e_j) = (phi_j.U^)(e) for central phi_j that encode the twists ((2384); l_j the sides); other phi_j with the same twists give the fields phi.U^. *Reading on lifts:* a function of a patch that does not change under U -> phi.U has a value at every place of D(z,w).
On the quotient torus one can put the twist w on the plaquettes over one point p of the (0,3) plane: then a patch that does not meet p x T^2 is read directly, and near p x T^2 one first multiplies by a central cut that ends at p.

**Step 1. Lemma T1 (transfer to the reference cube).** Let t, L be multiples of 64S and h a function with values in [0,1] of the history (bare links and forward seeds) over a box of side at most s/8 sites, read on a lift. Then for the box (t,2S,2S,L) with twist z only
  E h <= B^C (E_X h)^{1/2^19}.

*Proof.* Integrate over the forward seeds; then h depends on bare links only. The law of a lifted patch is invariant under site gauge transformations, so the choice of the lift is irrelevant. Let b = 64S and b' = b/8 (bare steps).
(i) *Long directions.* The twist z does not see reflections of the axes 0 and 3, so both can be used as time with a positive transfer operator. Cut axis 0 into k = t/b' slabs, with the box inside one. If H is the operator of that slab with h inserted, Hoelder's inequality for the Schatten norms gives
  E h = Tr(H T^{t-b'})/Tr T^t <= ||H||_k ||T^{b'}||_k^{k-1}/Tr T^t,   so   E h <= (E[k alternately reflected copies of h around axis 0])^{1/k}.
Do the same along axis 3 with the whole column of copies, k' = L/b'. So E h <= (Z[all]/Z^1(t,L))^{1/(kk')}, where Z[all] carries kk' copies. Now k, k' >= 8, and ||.||_k decreases in k; use this once in each direction:
  Z[all]^{1/(kk')} <= (Z^1(b,b) with 64 copies)^{1/64} <= (Z^1(b,b) E_{b,b} h)^{1/64}.
With e = log lambda_1 and l_1 = inf e(L)/L we have Z^1(t,L) >= e^{t e(L)} >= e^{l_1 tL}. Hence E h <= (A E_{b,b} h)^{1/64} with log A = log Z^1(b,b) - b^2 l_1. Since e is convex and e(M) - l_1 M does not increase, b l_1 >= e(2b) - e(b). Also b e(2b) >= log Z^1(2b,2b) - log Z^1(b,2b)
(the logarithm of a trace of powers is convex in the power, with slope at most e(2b)), b e(b) <= log Z^1(b,b), and log Z^1(b,2b) <= 2 log Z^1(b,b). So
  log A <= 4 log Z^1(b,b) - log Z^1(2b,2b) = 3 log n + 4 Phi(64,64) - Phi(128,128) + o(1) <= C log B,   by (I1).
(ii) *The twist.* In the box (b,2S,2S,b) use axis 1 as time: the twist z is a unitary central cut V in the trace of an untwisted positive transfer operator Q. If H' is the operator of a slab of width S that contains the support of h, then
  |Tr(V Q^S H')| <= ||Q^S||_2 ||H'||_2 <= Z^{untw} (E^{untw} h)^{1/2},
because ||H'||_2^2 = Z^{untw} E^{untw}[h times its reflection]. By (I1), Z^{untw} <= B^C Z^1(b,b), so E_{b,b} h <= B^C (E^{untw} h)^{1/2}.
(iii) *The thin directions.* The untwisted box (b,2S,2S,b) has all sides at least that of X, so Lemma 1208, (2574), applies in the family that starts at h': E^{untw} h <= B^C (E_X h)^{1/8^4}. QED

**Step 2. Lemma T2 (a sampler that respects the centre).** The reverse draws of Lemmas 1094 and 1209 can be realised by Borel functions Sig(readings, seed) with the same conditional densities and with Sig(phi.readings, seed) = phi.Sig(readings, seed) for all central site functions phi that are constant on the blocks over one site.
*Proof.* Consider one draw: a cell, its readings (the coarser field in a box around the cell and the variables drawn before), and the finer variables to be drawn. By the proof of Lemma 1126 the base measure and the conditional densities are invariant when phi acts on readings and drawn variables together. The coarser field is read on all links of a box, which is
connected and contains the cell. If phi does not change these link variables, then phi is constant on the box, and a constant phi acts trivially on all links and tags. So the finite group of restrictions of such phi to the box, modulo constants, acts freely on the readings, and what an element does to the drawn variables is determined by what it does to the readings.
A finite group that acts freely by Borel maps on a standard Borel space has a Borel set R of representatives. Take the old sampler on R and extend it by Sig(phi.r, seed) = phi.Sig(r, seed). It has the right conditional law everywhere because the densities are invariant. QED
*Consequence.* With this sampler the reverse statistic S_D^o(V,e) of section 714 (field V, seeds e, periodic) is defined on every D(z,w): draw on the cover; the result satisfies the twisted periodicity by itself. It is a sum over the sites of D of functions of patches of radius LL^K that do not change under V -> phi.V. The functions are the same for all boxes and twists.
The identity (2330) holds, since tags, densities and actions are read on lifts (Lemma 1126).

**Step 3. Lemma T3 (two one-sided comparisons).** Let Pass(z,w) be the set of fields on D(z,w) that pass the tests (2611):
  (E1) sqrt(beta) chord(U_f) <= LL^{K_4} for every plaquette f;     (E2) |R_x(U)| <= 1 for every site x.
Here R_x(U) = L_x A^j z^x: z^x = sqrt(beta) times the logarithms of the links in the tree gauge of a box Q_x of side LL^{K_c} around x, A one linear symmetric sweep, j = LL^{K_3} (rounded up), L_x the linear tree coordinates of a smaller box. For large B, every w in Z and one and the same constant c_loc:
  (i) if Good is a set of fields on D(z,1) of probability at least 3/4 for the actual law of the field U, then Z^1 <= 2 e^{c_loc v_D} int_{Good} e^{-F_loc} dU;
  (ii) Z^w >= (1/2) e^{c_loc v_D} int_{Pass(z,w)} e^{-F_loc} dU.

*Proof.* For untwisted boxes these are (2601), and Lemma 1220 with the second part of the proof of Theorem 1223. I go through the steps and say where the box enters. Everything local (action, rows, plaquettes, tags, densities, the law J_loc with its independent Haar gauges, smoothing, the tests) is invariant under U -> phi.U and is read on lifts.

For (i), on D(z,1):
1. *Lemma 1209, (2575)*: the actual history is close in total variation to the reverse draws from the actual law of U. The proof bounds, cell by cell, the mean distance between two conditional laws. The first is a function of the readings and of an annulus of the history around the cell, the same function in every box by the factorisation in Lemma 208, hence also on lifts.
   So the distance is a test as in Lemma T1, small on X, and T1 replaces (2574). The number of cells is as before.
2. *(2579)*: S_D^o = log Z^1 + F_loc + log rho_D up to e^{-LL^{H_0}}, rho_D the density of the law of U: this is (2575) and the exact formula for the likelihood ratio.
3. *(2583), first half; (2589); (2590)*: the law of U on patches of polylogarithmic size is dominated by J_loc in the sense of (2582). On X it is proved there, and T1 carries it to D(z,1). Smoothing and the exchange of the fluctuations use only this. *(2587)* concerns one patch.
4. *(2598), for every w*: let F be a field on D(z,w) with chords as in (2593). For fixed random inputs omega = (h, zeta, e), periodic with period s, put A_D(F;omega) = S_D^o(Theta(F;omega),e) as in (2592). Theta(phi.F;omega) = phi.Theta(F;omega), because (2588) uses F only through Ad. So by T2 A_D is a sum over sites of functions that do not change under F -> phi.F.
   Average over all translations and axis reflections of F (reflections may turn D(z,w) into D(z^{-1},w) or D(z,w^{-1})); the result is (2596), T_D(F;omega) = sum over x in D of t_omega(F at x), with one function t_omega for all boxes, invariant under reflections and under F -> phi.F.
   *The folding identity (2597) holds for twisted D.* Fold the lift: F^{b,p} is the pullback of the lift F^ under the folding map from the untwisted torus with sides 2p_j to the box b + prod [0,p_j] in Z^4. In the proof, x -> t_omega(F^ at x) has the periods of D because of the invariance, and so has the contribution of the neighbourhood of a turning point; so the sums over b in D
   are the same as in the untwisted case. F^{b,p} is an ordinary periodic field on an untwisted box with sides 2s or 4s, and its plaquettes are trivial or conjugate to plaquettes of F^. So Lemmas 1215 and 1216 apply to it as they stand: it can be contracted to the trivial field, and T_{D_p}(F^{b,p};omega) is c_loc v_{D_p} up to e^{-LL^{a_*-1}}. Hence
   T_D(F;omega) = c_loc v_D up to e^{-LL^{a_*-2}}, with probability at least 1 - e^{-LL^{a_*-2}}, for every smooth background in every twist sector.
5. *(2599)*: for U with the actual law of D(z,1), log rho_D(U) + F_loc(U) + log Z^1 = c_loc v_D up to a small error, with high probability. The proof combines 2, 3 and 4. It uses that a reflected field has the actual law of the reflected box, that rho_D and F_loc correspond, and that the twists z and z^{-1} have the same partition function. *(2601)* follows by integrating the
   upper bound for rho_D over the part of Good where (2599) holds. This is (i).

For (ii), on D(z,w), nothing is known about the actual law, and nothing is needed:
6. *(2605)*: int dU e^{-F_loc(U)} E_e exp S_D^o(U,e) = Z^w is an exact identity (T2).
7. *The sampler of section 723*: start from the measure e^{-F_loc} dU restricted to Pass(z,w), of mass I, and apply j symmetric sweeps of exact one-link conditional draws. The conditional law of a link is read on a lift. The sweeps preserve e^{-F_loc} dU, so the resulting measure mu is at most e^{-F_loc} dU and has mass I.
   Lemma 1221 concerns linear updates on a cone that lifts injectively, and Lemma 1222 concerns one cone. So the argument in the proof of Theorem 1223 applies on lifts: by (E1) the logarithms on Q_x are polylogarithmic, by (E2) the mean of the final linear reading has norm at most 1, its covariance is that of J_loc up to o(1), and mu/I is dominated by J_loc on patches, (2602).
8. *Lemma 1220*: by 7, items 3 and 4 apply to a field with law mu/I ((2589) gives the smooth background, (2590) the comparison, item 4 the value c_loc v_D). With 6 and Jensen's inequality for the average over translations and reflections, Z^w >= e^{c_loc v_D} I (1 - e^{-LL^H}). This is (ii). QED

*Order of the constants.* First C_0 = 2 and the accuracies; then the radii; then K_3 and K_c; then K_5 and K_4 > K_5 (used in Step 5); then the exponent M and the number of smoothing steps in Step 5; the exponent P in s >= LL^P last. This is the order in sections 720 and 724, with M added.

**Step 4. Lemma T4 (a path from 1 to w along a thin torus).** Let F be an SU(n) link field on (Z/m)^2 with twist z (or none), all plaquettes at distance at most eta from 1 on lifts, and let rho >= 1 be an integer with rho^2 eta <= 1 and rho <= m. For w in Z there are w_tau(x) in SU(n), tau in [0,1], x in (Z/m)^2, with
  w_0(x) = 1,   w_1(x) = w,   dist(w_tau(x), w_tau'(x)) <= C_n |tau - tau'|,   dist(w_tau(x), F_{xy} w_tau(y) F_{xy}^{-1}) <= C_n/rho   for all links xy.
C_n depends on n only.

*Proof.* w_tau transforms by conjugation, so central factors do not matter and it is a function on the torus. Let w = e^{2 pi i k/n}, 0 < k < n (for w = 1 take w_tau = 1). It is enough to find projectors P(x) of rank one on C^n with
  |P(x) - F_{xy} P(y) F_{xy}^{-1}| <= C_n/rho   for all links xy.                     (P)
Then w_tau(x) = e^{2 pi i k tau/n} (1 + (e^{-2 pi i k tau} - 1) P(x)) has all the properties: its eigenvalues are e^{2 pi i k tau/n}, n - 1 times, and e^{2 pi i k tau/n - 2 pi i k tau}, with product 1; w_0 = 1, w_1 = w; its derivative in tau is at most 4 pi n; and its covariant differences are at most twice
those of P. (So the vortex is a full rotation in the direction P of colour space.)
Cut both circles into arcs with lengths in [rho,2rho]; this gives cells with vertices, edges and faces.
*Vertices:* P(v) is arbitrary.
*Edges:* let v = x_0, ..., x_q = v' be the points of an edge and p_i the transport (ordered product of links) from v to x_i. Choose a path c: [0,1] -> CP^{n-1} from P(v) to p_q P(v') p_q^{-1} with speed at most C_n and put P(x_i) = p_i^{-1} c(i/q) p_i. The covariant differences are at most C_n/q <= C_n/rho.
*Faces:* let v be a corner of a cell with sides q_1, q_2, and let T_x be the transport from v to x, first along axis 1, then along axis 2. In this gauge every link of the cell is within 2 rho eta <= 2/rho of 1 (it closes a loop around at most 2 rho plaquettes). So T_x P(x) T_x^{-1}, x on the boundary of the cell, changes by at most C_n/rho
from one point to the next. Interpolate along geodesics: this is a closed curve in CP^{n-1}, a function of the boundary points theta of the unit square, with Lipschitz constant at most L_n. (If rho is so small that neighbours are not joined by a unique geodesic, then C_n/rho exceeds the diameter for a suitable C_n, and any choice will do.)
*Filling the curve:* call its points P(theta). There are a unit vector a and a number delta_n > 0, which depends on n only, with |P(theta) a| >= delta_n for all theta. Indeed, cover the curve by at most C_n/eps balls of radius eps; for one projector P' the unit vectors a with |P'a| <= 2 eps form a set of measure at most C_n eps^2, because one complex
coordinate has to be small; so all of them together have measure at most C_n eps, which is below 1 for some eps = delta_n. Now map the point (1-s) (centre) + s theta of the square to the projector on the vector (1-s) a + s P(theta)a/|P(theta)a|. The scalar product of this vector with a is at least (1-s) + s delta_n >= delta_n, so its length is too, and the map is
Lipschitz with a constant that depends on n only, and extends the curve.
Define T_x P(x) T_x^{-1} in the cell as the value of this map at the scaled position of x. Along a link of the cell the covariant difference is at most C_n/rho plus twice the distance 2/rho of that link from 1. QED

**Step 5. Lemma T5 (inserting a vortex into a typical field).** Let F = B_nu(U) be the smoothed field of section 717 (nu = LL^{K_nu} steps), eta = LL^{-M} beta^{-1/2}, and rho the integer part of eta^{-1/2}, so rho^2 eta <= 1 <= 4 rho^2 eta, and rho is LL^{M/2} beta^{1/4} up to a factor 2. For large B, LL^{K_c+2} <= rho/100 and rho <= m.
Let Typ be the set of fields U on D(z,1) with, for all plaquettes f, links e and sites x,
  (A1) sqrt(beta) chord(U_f) <= LL^{K_5};   (A2) |R_x(U)| <= 1/4;   (A3) dist(F_f,1) <= eta;   (A4) |q_e| <= LL^{K_5} beta^{-1/2}, where U_e = exp(q_e) F_e.
Then Typ has probability at least 3/4 for the actual law. Fix p in the dual lattice of the (0,3) plane, let r(x) be the distance of the (0,3) part of x from p, and let Core be the set of links with an end point in r < .9 rho; |Core| <= 32 rho^2 m^2. For every U in Typ there is a field V on D(z,w) such that
  (1) V = U outside Core;
  (2) every field V' on D(z,w) with V' = V outside Core and dist(V'_e,V_e) <= B^{-10} on Core passes the tests: V' is in Pass(z,w);
  (3) F_loc(V') <= F_loc(U) + K_1, with K_1 = C rho^2 m^2 LL^{2K_4}.

*Probability of Typ.* All conditions concern patches of polylogarithmic size, so by (2583) it is enough to bound the failure probabilities under J_loc by exp(-LL^H), and to sum over at most B^C patches. (A1) is (2583) on one plaquette, (A3) is (2589). (A2) is the estimate (2613) with 1/4 in place of 1, which only changes K_3. For (A4): in the frame of (2581) sqrt(beta) q_e is ((1 - T^nu)Y)_e up to
B^{-1/2} LL^C. T^nu fixes the longitudinal part of the Gaussian field Y and has its values in [0,1] on the transverse part, so ((1 - T^nu)Y)_e has bounded variance.

*The gauge function.* Work in the tube r <= 3 rho. By (A3) and Lemma T4 applied to F on the thin torus over a corner y_0 of the plaquette p, we have w_tau there. Extend it by transport: w_tau(x) = P_x w_tau(x_0) P_x^{-1}, x_0 the point over y_0 with the same thin coordinates, P_x the F-transport from x to x_0 along axis 0 and then axis 3. Two such transports from
neighbouring points differ by a loop around at most 8 rho plaquettes, that is by at most 8 rho eta <= 8/rho. So w_tau has covariant differences at most C_n/rho in the tube.
Let 2 pi ang(x) in [0,2 pi) be the polar angle of the (0,3) part of x around p, g(x) = w_{ang(x)}(x), and let c_e = w^{-1} on the links in direction 3 that cross the ray ang = 0 upwards (from ang near 1 to ang near 0), c_e = 1 on the other links in positive directions. For links e = (x,y) with rho/4 <= r <= 3 rho define b_e by
  exp(b_e) F_e = g(x) c_e F_e g(y)^{-1}.
Then |b_e| <= C_n/rho. For a link that does not cross the ray this is the bound for the covariant difference, plus C_n |ang(x) - ang(y)| <= C_n/rho. For a crossing link g(x) is within C_n/rho of w and g(y) within C_n/rho of 1, and w c_e = 1.

*The smooth field with a vortex.* Let chi = chi(r) be 0 for r <= rho/3, 1 for r >= rho/2, with |chi'| <= C/rho, and F^v_e = exp(chi(x) b_e) F_e in the tube (F^v = F for r <= rho/3; x the starting point of e). **All plaquettes of F^v are within C_n eta of 1.** For chi = 0 this is (A3). For chi = 1, F^v is a gauge transform of cF, whose plaquettes in r >= rho/4 are those of F, because a plaquette away
from p has no crossing link or two with opposite orientation. In general the product of the four factors gives, with Ad the F-transport to the base point,
  log(F^v_f F_f^{-1}) = sum over the four links of +- chi(x_i) Ad(b_{e_i}) + O(rho^{-2}) = chi(x) (d_F b)_f + O(rho^{-2}),
where chi was replaced by its value at one corner at the cost |chi'| |b| = O(rho^{-2}). The case chi = 1 gives |(d_F b)_f| <= C(eta + rho^{-2}). Since rho^{-2} <= 4 eta the claim follows.

*The fluctuations.* Let psi = 0 for r <= .6 rho and 1 for r >= .9 rho, with gradient at most C/rho, and in the tube
  U^v_e = exp(psi(x) g(x) q_e g(x)^{-1}) F^v_e   (= F^v_e for r <= .6 rho).
For r >= rho/2, where chi = 1:  **U^v_e = g(x) c_e [exp(psi(x) q_e) F_e] g(y)^{-1}.**                     (V.1)
For r >= .9 rho the bracket is U_e. Now define V: V_e = U_e if no end point of e has r < .9 rho; for the other links V_e = a(x) c_e^{-1} U^v_e a(y)^{-1}, with a = g^{-1} at points with r >= .9 rho and a = 1 at the others. By (V.1) this second formula also gives U_e if both ends have r >= .9 rho. So **in the tube V is a gauge transform of c^{-1} U^v, and outside r < .9 rho it is U.** This is (1).
In D(z,w), with the twist w placed over p, a patch in the tube is read after multiplication by a central cut ending at p, for which we take c. So every quantity that is invariant under gauge transformations and under central site functions has for V, on patches in the tube, the value that it has for U^v, and on patches that do not meet r < .9 rho the value that it has for U.

*(2), the tests.* Let Q be one of the boxes Q_x, or a plaquette. If Q does not meet r < .9 rho, V = U there and (A1), (A2) apply. Otherwise Q lies in the tube, and since its size is at most rho/100 it lies in r < .6 rho or in rho/2 < r < 3 rho.
 - Q in r < .6 rho: U^v = F^v there. In the tree gauge the links of Q are within LL^{2K_c} C eta of 1. The scaled logarithms are at most C LL^{2K_c - M}, and R_x, which is linear with norm at most LL^{C}, is at most LL^{2K_c + C - M} <= 1/2 for M large. The chords are at most C eta.
 - Q in rho/2 < r < 3 rho: by (V.1) the field is, up to a gauge transformation and a central site function, exp(psi q) F. (c is a flat central field on Q, and Q is simply connected and does not contain p.) Take the tree gauge of F on Q. There F_e = exp(f_e) with |f_e| <= LL^{2K_c} eta, so
     sqrt(beta) log U_e = sqrt(beta) q_e + O(LL^{2K_c - M}) + O(B^{-1/2} LL^C),
     sqrt(beta) log(exp(psi q_e) F_e) = psi_0 sqrt(beta) q_e + O(LL^{2K_c - M}) + O(B^{-1/4} LL^C),
   with psi_0 the value of psi at one point of Q. The logarithms in the tree gauge of the field itself, which enter R_x, differ from these by a lattice gradient up to O(B^{-1/2} LL^C), and R_x vanishes on gradients (the sweeps fix them and the tree coordinates kill them; section 724). So R_x(V) = psi_0 R_x(U) + O(LL^{2K_c + C - M}) + O(B^{-1/4} LL^C), and |R_x(V)| <= 1/4 + 1/4.
   The chords are at most 4 LL^{K_5} beta^{-1/2} + C eta <= (1/2) LL^{K_4} beta^{-1/2}.
So V passes all tests with a factor 1/2 to spare, and changes of the links by B^{-10} change the scaled quantities by at most B^{-9} LL^C. This is (2).

*(3), the action.* F_loc is a sum of terms of patches of radius LL^K, one group per site; the terms of patches that do not meet Core are the same for V' and U. There are at most C rho^2 m^2 others. By section 721, F_loc consists of non-negative terms (the squared chords and the squared rows) and of terms whose absolute values add up to at most B^{-1/2+o(1)} per site, for *every* field, (2604).
So these groups contribute at least -B^{-1/2+o(1)} each for U. For V', whose chords are at most LL^{K_4} beta^{-1/2}, they contribute at most C LL^{2K_4} each. QED

**Step 6. The count.** Let U_out be the links outside Core and U_in those in Core, dU = dU_out dU_in (Haar probability). For given U_out let J(U_out) = int dU_in 1_{Typ}(U) e^{-F_loc(U)}. If J(U_out) > 0 there is U_in with U in Typ and e^{-F_loc(U)} >= J(U_out), because dU_in is a probability measure. Take V from Lemma T5 for this U. The fields V' = (U_out, V'_in) with
dist(V'_e,V_e) <= B^{-10} on Core lie in Pass(z,w) and have F_loc(V') <= F_loc(U) + K_1, and the V'_in fill a set of measure at least (c B^{-10})^{d|Core|}. So for every U_out
  int dV_in 1_{Pass(z,w)}(U_out,V_in) e^{-F_loc(U_out,V_in)} >= (c B^{-10})^{d|Core|} e^{-K_1} J(U_out).
Integrate over U_out and use Lemma T3, (ii) for D(z,w) and (i) for D(z,1) with Good = Typ:
  Z^w >= (1/2) e^{c_loc v_D} int_{Pass(z,w)} e^{-F_loc} >= (1/2) (c B^{-10})^{d|Core|} e^{-K_1} e^{c_loc v_D} int_{Typ} e^{-F_loc} >= (1/4) (c B^{-10})^{d|Core|} e^{-K_1} Z^1.
So Proposition T holds with K = log 4 + 32 d rho^2 m^2 log(C B^{10}) + C rho^2 m^2 LL^{2K_4} <= rho^2 m^2 LL^C. Here rho^2 <= C LL^M B^{1/2} and m^2 <= 4 s^2 ell^2 B^{1/2}, so K <= ell^2 B LL^C = B^{1+o(1)} (ell is fixed at stage v, and B is large depending on v). QED

### 12.7 Tests, failed tries, and what is weak

- **U(1) (test 1).** The step that fails is (I1). For U(1) the photon components along the thin torus that are constant there are neutral and cost no action, so the flat fields are not isolated (Lemma 1124 needs that the twist leaves only the centre) and there is no mass of order 1/S: on R^2 x T^2 the
  photon has massless components, and (a) is false. The tension alone does *not* separate SU(n) from U(1): with two small compact directions both are two-dimensional at large distance, and two-dimensional U(1) has a linear potential too (S^2 sigma of order 1/B). What is non-abelian in Theorem S is (a).
  (Semiclassically the tension of SU(n) is also much smaller, e^{-cB}. Theorem S does not prove that: its upper bound eps(B) has no rate.)
- **Fixed physical size (test 2): met, for small tori.** At fixed a_v the bounds in (a) to (c) are the same for all late refinements.
- **New input or restatement (test 3).** The lower bound on sigma is a new estimate and not equivalent to a gap. It concerns R^2 x T^2 at weak coupling. It is not an input for the crux on R^4, and I do not see how to make it one: as a_v grows to the scale where B is of order one, all of (I1) to (I3) stop.
- **Size of the bound.** Semiclassically S^2 sigma is about e^{-cB}, cB the action of a vortex of the size of the torus. The bound here is exp(-B^{1+o(1)}). It loses powers of log B because the vortex is spread over a tube of radius rho below m and because every changed link pays log B.
- **GUIDE (geometry of Steps 4 and 5).** All scripts take one smooth twisted field in the continuum, sample it at several rho, build the vortex and look at rho^2 times the largest plaquette distance of F^v, which has to stay bounded.
  *Referee 4* (own construction, work/ref4/r4_vortex.py and r4_vortex_small.py): SU(2), m = 2 rho, rho = 16, 32, 64: 25, 29, 30; SU(3), m = 2 rho, rho = 16, 32, 48: 19, 21, 21; and with rho^2 eta < 1 as in the lemma, m = 3 rho: SU(2), rho = 12, 24, 48: 11.8, 12.7, 12.9; SU(3), rho = 12, 24, 36: 14.7, 15.0, 15.0.
  *Mine*, with rougher fields (rho^2 eta about 20, outside the hypothesis rho^2 eta <= 1): SU(3), w = e^{2 pi i/3}, m = rho = 6, 8, 12, 16 (check_vortex_su3.py, with the projectors of Lemma T4): 66, 87, 99, 100; for w = e^{4 pi i/3} and another field, rho = 8, 12, 16: 73, 88, 89.
  SU(2), w = -1, m = 2 rho, rho = 6, 9, 12, 18, 24 (check_vortex.py, with an earlier form of the lemma that contracts a sphere in SU(2)): 115, 151, 215, 249, 282, still rising, so this last series alone shows nothing.
  In all of them V = F outside r < .9 rho to machine precision, the plaquettes of V over p are near w, and near 1 after the twist is taken into account. Referee 4 also tested the folding identity (2597) with a twist in two dimensions: exact to rounding.

*What I tried before this worked* (each of these fails at the same place: a vortex costs e^{-cB}, while the local errors at level h are only e^{-polylog B}):
 - changing the block noise of the first refinement step so that it carries the vortex: costs of order B s^2 per unit of time, more than the decay rate of the conditional law;
 - a reflection-positivity square root of a vortex pair: gives the norm of the inserted operator, not its overlap with the ground state;
 - a smooth insertion directly at level h: the cross terms with the fluctuations are not small, because at level h the torus has only polylog(B) sites and a vortex there has plaquettes of order 1/polylog(B), far above B^{-1/2};
 - a dichotomy in the long side: the volume grows faster than the errors allow.
 What removes the obstruction is a second, finer starting level on the same lattice (I2): there a vortex can be so smooth that all local tests are passed *exactly as before*, and its cost is paid by comparing measures link by link, not by the local errors.

*What is weak.*
 1. The inputs (12.2). They are long and recent. The parts on which Theorem S rests most directly (sections 609 to 659 and 713 to 724 of row 2453) were each read by me and by one fresh referee, not by an expert; if a statement there is wrong, Theorem S may fall with it. The most exposed point is the choice of the auxiliary families,
    which rests on edits of Lean proofs that nobody has compiled. The construction below them is checked in Lean according to its README; I ran no such check.
 2. For one family, only the sizes in the windows of 12.1 are covered. They go to 0. Between them there may be gaps, because an auxiliary family that starts at h needs the stage of h to last for an uncontrolled number of further steps. If the family may depend on the size, every small size should be reached:
    in the proof of Lemma 1104, with v fixed and large, U_v can be any sufficiently large number (ARGUED, not written out).
 3. No continuum limit on R^2 x T^2 is constructed here, and none is identified with a limit in the November release. The statements are uniform bounds along the lattices.
 4. sigma_*(B) is far from sharp, see above.
 5. No threshold on B is explicit. The proof needs high powers of log B to be below B^{1/4}, and (2396) needs a power of 1/log B to be below e^{-64 pi/n}. So B is astronomically large, and the sizes a_v, though they stay fixed when the cutoff is removed, are far below any scale of physical interest.


## 13. Referee log

- **Referee 1** (fresh subagent, given this file and the sources, not my reasoning). Report: work/ref1/report.md. It refereed the first
  version, kept in work/ref1/author_copies/.
  - *Mathematics:* Lemmas 1-4, Proposition 5, Theorem N, 3.1, 3.2 (given EV-L), 3.4, Theorem D and its corollary, 5.1, 5.2 HOLD.
    No counterexample in exactly solvable 4D models, real 4D Z_2 gauge theory on small boxes, or adversarial spectra. The constant
    2.16 is sharp to 0.6 percent for abstract spectra.
  - *First step that did not follow:* 3.3, the passage to the continuum limit with sup norms. Repaired.
  - *Claims about novelty: WRONG in the first version.* Row 737 was missing, test 3 was answered against the wrong baseline, and the
    guide thresholds were in the wrong order. I checked these points against the sources and by hand; the referee is right.
- **Referee 2** (fresh subagent, for the second version of sections 5.4, 7b, 8, 9, 10). Report: work/ref2/report.md.
  - *Mathematics:* no step fails in the proofs of Theorem W, Theorem E, Proposition 10 and Corollary W4. Own Hessian and minimisation runs, 700 random models and 10697 area-law families for Lemmas W1 and W2,
    interval arithmetic for Theorem E, and a Monte Carlo test of Lemma W3 on the real theory (n = 2): the prefactor 2 comes out as 2.02(3) on the base (2,2) and 2.00(4) on (3,3).
  - *First step that did not follow:* the last sentence of 5.4 ("does not exclude a Coulomb phase either"); in sections 8 to 10, the exponent in the U(1) paragraph (3/2 log beta, not 2 log beta). Neither carries weight. Corrected, with ten smaller points.
  - *Claims about novelty: WRONG again.* Misumi's paper, row 2453, row 2463 and the notes of 21 December were missing. I checked these against the sources; the referee is right. Sections 0, 6, 8, 9, 10 are rewritten.
- **Referee 3** (fresh subagent, for 2.9, 7c, the new parts of section 8, 8.9, sections 0 and 11). Report: work/ref3/report.md.
  - *Mathematics:* (F4) in both sectors, Lemma Z, 8.4 to 8.7, Corollary W4, 2.9, 7c hold. It re-derived the one-loop formula of 8.9 and confirmed the entries it tested of the Monte Carlo table with its own code (the mass at beta = 4, n_2 = 1,
    n_1 = 4 and 6; the square fibre n = 4 at beta = 2.2 to 2.7).
  - *First steps that did not follow:* "on all larger cubes" for (E3), (E4) in section 0; a conclusion in 7c slightly too wide; for SU(N), N >= 3, a missing term in the finite-volume loop bound of 8.8; and the inference from the printed
    table to "not monotone" in 8.9. None carries weight. All corrected.
  - *Credits: WRONG a third time.* Theta (2.9) has been on file since row 731, with its contraction in row 2281 and its one-box criterion in row 2432; and the mechanism of 8.9 is known in the literature. I checked rows 731, 2281 and 2432 at the source; the
    referee is right.

- **Referee 4** (fresh subagent, for section 12). Report: work/ref4/report.md.
  - *Mathematics:* Theorem S follows from the inputs (I1) to (I3); no step of weight fails. It read sections 713 to 724 of row 2453 in full, and found no failing step there or in their extension to twisted boxes (Lemma T3), which it went through statement by statement. It was given an earlier
    version with a longer proof of Lemma T4; it saw the present proof (projectors) as well and found that it holds. Own numerical tests: Lemmas T4 and T5 for SU(2) and SU(3), the folding identity (2597) with a twist, and the two trace inequalities (log A in Step 1, the area law) in small exact models.
  - *First step that did not follow:* in 12.5 the text bounded D_k kappa_1(M) where D_k kappa_chi(M) is needed. One symbol; corrected.
  - *Claims and credits:* WRONG or missing in the version it was given, and corrected: the remark that Theorem S shows an exponentially small tension (it does not); no mention of twist37.md, vortex44.md and row 1533, nor of Tomboulis and Yaffe, and Kanazawa; partial checks of row 2453 by rows 2458 and 2469 not
    mentioned; title and summary spoke of the removal of the cutoff, where the theorem speaks of the lattices of one matched family; the size windows were said to be separated by gaps, which does not follow. I checked twist37.md, vortex44.md, rows 1533, 2437, 2458, 2469, 2471 and Kanazawa's Theorem 2 at the source.
  - *Not checked by it:* the inputs from the bottom up; most of sections 614 to 628, 639 to 644, 647 to 652 and 662 to 664 of row 2453; any Lean.

- **Referee 5** (fresh subagent, not for my text but for the inputs of section 12: row 2453, sections 609 to 659, with the earlier lemmas they use). It was told not to read this file. Report: work/ref5/report.md, scripts in work/ref5/scripts.
  - *Result:* no step that fails. Theorem 1112, Lemmas 1128, 1129, Theorem 1130 and Lemmas 1072, 1103, 1104 hold, given the statements quoted from the Lean release. Eight lemmas use more of the Lean construction than those statements say; it followed the cited files and found each use justified, by reading.
  - *Not checked by it:* the Lean theorems themselves, Lemmas 174 to 180 in full (behind (504) and (506)), Lemmas 1077 and 1119 to 1122 (not used here), everything after section 659; no Lean run.

- **Referee 6** (fresh subagent, for the whole file, told to form its verdicts before opening the earlier reports). Report: work/ref6/report.md; the version it was given: work/ref6/attack_as_given.md.
  - *Mathematics:* no step that fails, in any statement marked PROVED or PROVED GIVEN. It re-derived the estimates that carry weight, tested Lemmas W1 and W2 on 796 random models and the twist algebra with exact fractions, and built its own vortex for SU(2) and SU(3). It did not check the inputs of section 12.
  - *Credits and wording: WRONG in five places, corrected.* The tension bound of Theorem S is a target in rows 669 and 676, and the step (S.2) is a sketch in Lemma 5 of row 669; vortex44.md has a check on file; row 1161 has bounds on all twist ratios; Kovacs and Tomboulis have the idea of spreading the flux; section 0
    called sections 2 to 10 independent, which section 10 is not. Also delta was undefined in 5.3, and one symbol had two meanings in 12.6. I checked rows 669, 676, 1161 and vortexcheck44.md at the source.

## 14. What is weak, and what was not checked

1. **The gap itself.** Nothing here bounds Phi, or any of (E0) to (E4), at a size where the coupling is of order one, and I have no method for that region. Sections 7 to 7c list what I tried.
2. **Theorem S (section 12)** rests on the November release, which I did not check, and on edits inside its Lean proofs that nobody has compiled (12.2). Its thresholds are not explicit, one family covers only the sizes in the windows of 12.1, and no continuum limit is constructed (12.7).
   3. **Theorem W (section 8)** is complete, but n fixed and beta -> infinity is not a fixed physical size, and beta_0(n) is not explicit. I did not check the proofs in Misumi's paper.
4. **Not proofs:** 8.9 (one loop and short Monte Carlo runs), the column "Side" in section 0 and the numbers in 5.3 and 9 (dilute gas with remembered masses), and everything marked GUIDE or ARGUED.
5. **No Lean.** The proofs in sections 2 to 4, 7c, 8, 9, 10 and 12 were checked by hand and by the referees, some constants with exact fractions. None of them was put into Lean.
6. **The referees** were subagents of the same kind as me, not human experts. They found no failing step of weight in the main theorems, but they found wrong or missing credits in every version of this file, the last one included. So "left as mine" means "not found by a text search", no more.
7. **Not read:** the spin-chain papers quoted in 8.4 (credits taken from the record), the paper of Tomboulis and Yaffe, the references that 8.9 takes from referee 3, section 3 of critic141, most of the 56,000 lines of row 2453 outside the chain of section 11, and most of _astra-thread.

**What I would do next.** (i) Finish the Lean replay of row 2471 and extend it to Lemmas 1072 and 1103 of row 2453: Theorem S and the gap (2406) both rest on these edits. (ii) Have an expert read sections 609 to 659 and 713 to 724 of row 2453. (iii) For the crux I can
only offer two tests for a new argument. If it grows the thin torus, it must break down for unequal thin sides (5.5, 8.9). If it uses only positivity and symmetry, it cannot work, because free twisted gluons have both (section 7).

# FINISH row 2249: signed cap interference against the full Wilson exterior (Opus lane)

Status: done 2026-12-05. Author: Claude Opus 5.5, laptop subagent. **Nobody has checked this note.**
Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line).
Floating-point numbers are guides and are never proof steps.

Record read only, at `~/ym4d-lead/clone` HEAD `2640b0f08e98`; `L` = `.claude/science/physics-loops/ym4d-hard-route-20261030`.
Read in full: `L/library/cmteg-checkjunction-astra62.md` (row 2229), `L/library/cmte-junction-fable.md` (row 2205),
`L/library/cmte-singlet-opus.md` (row 2209), `L/library/cmteg-signedpressure-opus.md` (row 2234).
Read in part: `L/library/cmte-contraction-opus.md` lines 40-100 (row 2206); `L/library/cmte-collars-astra62.md` line 178;
`L/library/gap-rg-ring-sign-astra62.md` lines 26-50 (row 1425) and `L/FINISH.md` line 1520 (row 1432);
the committee report `~/ym4d-lead/committee/codex-H/report.md`, opening and item 2.
Scratch folder `cmteh-signedext-opus/` (next to this file): `column.py`, `blocks.py`, `crossover.py`, `cert32.py`,
`genlean.py`, `layers.py`, `R2249.lean`, `Neg2249.lean`, and their `.out` files.

## 0. Answer in brief

No, in every form I could make exact. The obstruction has three parts.

1. **No sign survives a diagonal (PROVED).** The two cap terms are the character expansion of one positive
   integral. With the vector singlet u, the full cap sum is ⟨u, f(P) u⟩ = E_f|p|² / E_Haar|p|² = 1 - r_1 > 0.
   With any set of other spatial faces switched on, the cap-summed diagonal is ∫|w|²∏f ≥ 0. The "interference"
   is the smallness of a positive Rayleigh quotient of a trial vector. It is not a cancellation between
   histories that stays signed after summation (section 2).
2. **Φ₂ sees a group only through positive diagonals, or through a signed expansion that does not exist at β_K
   (PROVED / ARGUED).** Exactly, Φ₂(D) ≥ 8 log(1 + R_D), where R_D = Σ_{n≥1}(λ_n/λ_0)^D is the full excited trace on the
   spatial torus. Any orthonormal family of vacuum-orthogonal states, for example the momentum projections of
   the translated pair, enters R_D as a sum of positive reflection diagonals. A saving can only lower a lower
   bound. The signed route (a cluster form of Φ₂) needs activities below one per slice. At β_K the scalar tube
   alone has weight r⁴(1+3r_1) → 4 per slice relative to the empty history, so that route is unavailable (ARGUED; section 3).
3. **The family is not its own channel at the target coupling (PROVED at β = 32, Lean; guide elsewhere).** In the
   factorized-cap control (row 2205's two capped columns), the histories that leave u through the caps'
   off-diagonal spins carry more weight than the family's entire absolute value. In the L = 1 block,
   (Tr D_1^N)² ≥ μ_0^{2N} > (3/2)^{2N}(r⁴(1+r_1))^{2N} at β = 32. That beats the whole saving
   (r⁴(1+r_1))^{2N} - (r⁴(1-r_1))^{2N} for every N, and the ratio grows at least like (9/4)^N. The crossover is at
   β ≈ 18.6 (float). At strong coupling (β = 2) the family *is* its channel to 0.5%, and the saving survives
   there. That channel is then below the single scalar column by a factor < 0.0418 per slice, which is PROVED
   from row 2229's enclosures (section 4).

The first surrounding layer (a frozen-ring Gaussian, ARGUED as leading order at weak coupling) gives a vector-singlet
channel with lowest frequency 1.129 (top two-quantum rate 0.105). Each further layer changes it by an O(1) fraction:
1.003, 0.850, 0.710, 0.608, 0.532, 0.472 for layers 1 to 6. It tends to the massless lattice dispersion. The
one-step rate converges (0.0128 → 0.0149). Only the D-step rate matters for R_D, and it does not converge
(section 5). **The size achieved is negligible on the target pressures** (section 6). First unproved step: an
upper bound R_D < 1/799 for the full Wilson transfer at β_K, which is the entrance itself. Cap interference does
not touch it.

## 1. Setting, the group, overlaps and normalization

Wilson weight per face f = e^{β Re tr U/2}/c_0, Haar mean one, f = Σ_j d_j r_j χ_j, r = r_{1/2} = I_2/I_1, r_1 = I_3/I_1
(row 2205 line 19). Periodic tori, time transfer. Z(D⁴) = Tr T^D with T = M^{1/2} K_E M^{1/2} on gauge-invariant
states of the spatial torus Λ_D (all center sectors). CITED: positive rectangular trace (I1),
`cmte-contraction-opus.md` lines 75-80. Calibration: β_K/(K log L) → 11/(3π²) (CITED `cmte-collars-astra62.md`
line 178). With D = r₀ L^K this gives **D/β_K → ∞**, and β_K grows only like (11/(3π²)) log(D/r₀).

**The pair.** At a vertex v, take spatial plaquettes P, Q that share v and no link. Example: P = {+e1,+e2} at 0 and
Q = {-e1,+e3} at 0. Counting PROVED: 12 plaquettes contain v. A given one avoids every signed direction of
another in exactly 5 cases. That gives **n_sh = 30 unordered pairs per vertex**, each with 8 distinct links. The
normalized vector singlet is u_x = 4 p⃗·q⃗/√3 (E_Haar (p⃗·q⃗)² = 3/16). It is linear in each of its 8 links, so
K_E u_x = r⁸ u_x (row 2229 lines 138; row 2205 Lemma 1).

**Group G_x (PROVED disjoint).** In the electric-basis expansion of Tr[(K_E M)^N], G_x is the set of histories
with basis vector u_x (spin 0 on every other link) on every slice, spin 0 on every spatial face except P_x(t),
Q_x(t), and arbitrary cap spins j_P(t), j_Q(t). Only j ∈ {0, 1} contribute (row 2229 line 138). Sum over the
group: z_s(G_x) = (r⁸(1-r_1)²)^N signed and z_a(G_x) = (r⁸(1+r_1)²)^N absolute. Distinct placements x ≠ y have
distinct link-spin labels. So u_x, u_y are distinct members of one orthonormal spin-network basis: choose at
each 4-valent vertex an intertwiner basis containing the vector-vector coupling. Hence G_x ∩ G_y = ∅, and no
overlap correction arises inside the family. In log Z, overlaps with other polymers enter as Mayer terms. Those
exist only where a cluster expansion converges (section 3.3).

**Two vacuum normalizations.** These must not be mixed. (a) The *empty history* (all spins zero, weight 1).
This is the natural normalization of the trace expansion and of a cluster form of log Z. (b) The *top
eigenvalue* λ_0 of the actual transfer (or of the control's transfer). This is the normalization of R_D and of
every connected correlator. At strong coupling the two agree to O(r⁴) per slice (column λ_0 = 1.027 at β = 2).
At weak coupling they differ by a factor that grows with β per column per slice (column λ_0 = 17.3 at β = 32,
~β^{3/2}; section 4).

## 2. Lemma A: the cap pair is a positive Rayleigh quotient (PROVED)

**Lemma A.** For every slice state w and every finite set S of spatial faces,

  Σ_{(j_p)_{p∈S}} ⟨w, ∏_{p∈S} d_{j_p} r_{j_p} χ_{j_p}(U_p) w⟩ = ⟨w, ∏_{p∈S} f(U_p) w⟩ = ∫ |w|² ∏_{p∈S} f dHaar ≥ 0,

with absolute convergence (|χ_j| ≤ d_j and Σ_j d_j² r_j = f(1) < ∞). For w = u_x and S = {P}:

  ⟨u, f(P) u⟩ = E_Haar[f(P)|p⃗|²] / E_Haar|p⃗|² = 1 - r_1.

*Proof.* The first part follows from the character series and Fubini. For the second: P and Q share no link,
so their holonomies are independent Haar variables. E_Q(p⃗·q⃗)² = |p⃗|² E|q⃗|²/3 = |p⃗|²/4. Further,
χ_1 = 4p_0² - 1 and ∫fχ_1 = 3r_1, so E_f p_0² = (1+3r_1)/4 and E_f|p⃗|² = 3(1-r_1)/4. Divide by E|p⃗|² = 3/4. ∎

The brief's two terms, +1 (spin 0) and -r_1 (spin 1), are therefore the character expansion of a positive integral.
It is small because |p⃗|² is small where f is large. As β → ∞, 1 - r_1 = 4/β + O(β^{-2}) and
(1-r_1)/(1+r_1) = 2/β + O(β^{-2}). This uses I_ν/I_1 = 1 - (ν²-1)/(2β) + O(β^{-2}) (CITED, standard asymptotics).
With the whole spatial slice switched on, ⟨u, M u⟩/⟨1, M 1⟩ = E_slice|u|²/E_Haar|u|², under the 3D Wilson law of
the slice. It is still positive and still small at weak coupling (ARGUED: O(β^{-2}), since |p⃗|², |q⃗|² = O(1/β)
there). The spatial exterior therefore preserves the *smallness of a one-slice Rayleigh quotient*. It cannot
create a sign. Section 4 shows that the one-slice Rayleigh quotient is not the channel rate over N slices.

## 3. How a group can enter Φ₂

### 3.1 Positive route (PROVED, given (I1))

**Lemma B.** For integer D ≥ 3, Φ₂(D) ≥ 8 A_t ≥ 8 log(1 + R_D). Here A_t = 2F(D⁴) - F(2D,D,D,D),
R_D = Σ_{n≥1}(λ_n/λ_0)^D, and the λ_n are the eigenvalues of T on Λ_D, with multiplicity and in decreasing order.

*Proof.* Telescope 16F(D,D,D,D) - F(2D,2D,2D,2D) as 8[2F(DDDD) - F(2D DDD)] + 4[2F(2D DDD) - F(2D 2D DD)]
+ 2[2F(2D 2D DD) - F(2D 2D 2D D)] + [2F(2D 2D 2D D) - F((2D)⁴)]. By (I1) each bracket is log[(Σw)²/Σw²] ≥ 0 for
positive weights w along one axis. In the first bracket w_n = λ_n^D on Λ_D and Σw_n² ≤ w_0 Σw_n, so the bracket
is ≥ log(Σw/w_0) = log(1+R_D). ∎

The committee report (item 2) contains the same inequality, written as e^{-A} = Σp_i² ≤ p_0. It is re-derived
here. **Consequence.** Φ₂(D) ≤ 1/100 forces R_D ≤ e^{1/800} - 1 < 1/799, using e^x - 1 ≤ x/(1-x).

**Lemma C (families enter as positive diagonals).** Take any orthonormal v_1, ..., v_m ⊥ Ω (Ω the top
eigenvector). Then R_D ≥ Σ_k ⟨v_k,(T/λ_0)^D v_k⟩ ≥ Σ_k ⟨v_k,(T/λ_0) v_k⟩^D. *Proof.* R_D = Tr[(T/λ_0)^D(1-P_Ω)]
dominates any partial diagonal sum of the positive operator. The second inequality is Jensen for the spectral
measure of each unit v_k, since x ↦ x^D is convex. ∎

**The translated pair.** Lattice translations are automorphisms of the torus that preserve faces and Haar
measure, so they commute with T (PROVED). The top eigenvector Ω has a strictly positive kernel, so it is simple
and translation invariant. Momentum projections of the 30 D³ pair sources, for example
v_k ∝ Σ_x e^{ik·x}(O_x - ⟨Ω,O_xΩ⟩)Ω with O = p⃗·q⃗, are therefore mutually orthogonal for distinct k and
orthogonal to Ω. Hence

  Φ₂(D) ≥ 8 log(1 + Σ_k G_k(D)/G_k(0)),

where, for the unnormalized vector ṽ_k, G_k(t) = ⟨ṽ_k, (T/λ_0)^t ṽ_k⟩ is the connected momentum-k correlator of O on the infinite cylinder
Λ_D × Z. **This is the exact identity by which the group enters Φ₂ as a normalized connected quantity.** It is a
positive reflection diagonal, so there is a sum over D³ momenta with no sign. I used only translations, which
commute with T. No singlet projection was moved through T, and none can be (row 2229 §1 correction: the
conjugation split does not reduce the actual transfer).

**What a saving can do here.** Every channel adds to R_D with a + sign. The cap interference can only make one
trial Rayleigh quotient smaller, which lowers a *lower* bound. An *upper* bound on R_D needs a reducing
decomposition. The vector singlet has none in the actual transfer. It also needs control of every competing
channel, including the scalar ones, where rows 2205 and 2209 PROVED that the channel weights are nonnegative
(G1 and G2).

### 3.2 Signed interpolation (exact, CITED form)

Φ₂ = 96D⁴ ∫_0^β Δ_s ds with Δ_s = ⟨p⟩_{D,s} - ⟨p⟩_{2D,s} (row 2234 §1, lines 33-35). Through the cap face P the
group enters ⟨p_P⟩ = Tr[T^L p_P]/Tr T^L. That is a signed connected difference between the two tori. Row 2234 §3
PROVED that the exact Haar identities for this difference are a homogeneous relation among unknown two-volume
differences, with no mass term, at s ∈ [b-1, b]. The cap pair adds nothing new there. It is one more
two-volume difference of the same kind.

### 3.3 Signed cluster form, and its coefficient on two tori (ARGUED where it converges)

Suppose log Z has an absolutely convergent cluster expansion in the empty-history normalization. Then a cluster
of extent < D in every direction has equal weight on both tori, and it cancels exactly in 16F(D⁴) - F((2D)⁴)
(row 2209 §6, ARGUED there by the same bookkeeping). The group enters only through its time-wrapping members.
At first Mayer order its contribution is

  16 · 30 D³ · z^D  (the D-torus)  -  30 (2D)³ · z^{2D}  (the 2D-torus),  with z_s = r⁸(1-r_1)² or z_a = r⁸(1+r_1)².

The coefficient it would have to pay on the small physical torus is 480 D³. On the large torus the term is
quadratically smaller. **Comparison with a competing positive family (PROVED, elementary).** The scalar single-face
tube (χ_{1/2}(P) on every slice, cap summed) has per-slice weight r⁴(1+3r_1) and no interference (row 2209 G1).
Its count is 3D³. Since (1+r_1)² ≤ 1+3r_1,

  Σ_x |z|(G_x) ≤ 10 r^{4N} · (scalar tube family),  for every coupling and every N.

So the *entire* absolute weight of the pair family, and hence its whole saving, is at most a fraction 10 r^{4N}
of an interference-free positive family in the same expansion. At the target N = D, r^{4D} = e^{-6D/β_K(1+o(1))} → 0,
because D/β_K → ∞. **Availability:** at β_K the scalar tube weight per slice relative to the empty history is
r⁴(1+3r_1) → 4 (3.01 at β = 32). The activities exceed one, so no convergent cluster form of this kind exists (ARGUED) at
the target. This route is closed at β_K independently of any sign.

## 4. Factorized-cap control: the two capped columns of rows 2205 and 2229

**Setting (CITED, PROVED there).** Only the two caps and the time-like faces over the 8 links are weighted. The
remaining faces are at coupling 0. Then T = ⊕_L D_L ⊗ D_L on simultaneous-conjugation invariants, with
D = M_f^{1/2} C⁴ M_f^{1/2} (row 2205 lines 85-87; row 2229 line 42). u lies in the L = 1 block. The nonzero spectrum
of D_1 is that of C² F^v C² in the normalized vector basis (m = 2j ≥ 1), with F^v_mn = Σ_k (k+1) a_k N(m,n,k)
(c_m+c_n-c_k)/(2√(c_m c_n)), c_m = m(m+2), a_k = I_{k+1}/I_1 (row 2229 lines 81-87 and 150-158). The family G_x
is the e_1⊗e_1 path: (D_1)_11 = r⁴(1-r_1) =: s per column per slice. Its absolute version is a := r⁴(1+r_1).

**C1 (PROVED).** Within the column, the group sits inside a reducing block. Tr_{L=1} T^N = (Tr D_1^N)². In the
e-basis this is the sum over all radial-mode paths, and the family is the single path m_t ≡ 1. Since D_1 ≥ 0 is
trace class, (Tr D_1^N)² ≥ μ_0^{2N}, where μ_0 is the top eigenvalue of D_1. *The competing exterior contribution*
is the block minus the family: all histories in which a cap spin ≥ 1 moves the 8 links off spin 1/2 at some
slice. It is ≥ μ_0^{2N} - s^{2N}.

**C2 (PROVED at β = 32; Lean receipt in section 8).** At β = 32 the 6-mode trial
y = (-836, -1000, -971, -808, -589, -382) (w_m = √c_m y_m) has a Rayleigh quotient of C²F^vC² above (3/2) r⁴(1+r_1).
Hence μ_0 > (3/2)a. *Proof.* The Rayleigh quotient of a finitely supported vector uses only finitely many exact
entries, so there is no truncation error. Multiplied by I_1(32)⁵ the test is a homogeneous quintic in
I_1, ..., I_13 with integer coefficients. Enclose H·I_ν(32) in [L_ν, L_ν+T_ν] with H = 60!·74!. L_ν is the partial
sum up to s = 60. The tail is ≤ 2t_61 because t_{s+1}/t_s = 256/((s+1)(s+ν+1)) < 1/2 for s ≥ 61, and
2Ht_61 = 2·16^{122+ν}(74!/(61+ν)!)/61 ≤ T_ν. Bound positive monomials below and negative monomials above.
The kernel checks the resulting integer inequality, the partial sums and the tail integers. ∎
**Consequence.** For every N ≥ 1, the competing contribution satisfies μ_0^{2N} - s^{2N} > a^{2N} - s^{2N}, which
is the entire saving, and μ_0^{2N} ≥ (9/4)^N a^{2N}. The family is a fraction ≤ (s/μ_0)^{2N} of its own block.
The Lean control `pair_below_abs` confirms that the 1-mode trial (the signed pair) lies below a. The certificate
therefore distinguishes the family from the block.

**C3 (PROVED at β = 2 from row 2229).** Row 2229 encloses 225048 < 10⁷λ_1 < 225052 and 306462 < 10⁷μ_0 < 306466
(lines 168-173). Also λ_0 ≥ (C²F^sC²)_00 = 1. The vector pair channel per slice relative to one scalar column is
therefore (μ_0/λ_0)²/(λ_1/λ_0) = μ_0²/(λ_0 λ_1) < 0.0306466²/0.0225048 < 0.0418. Here the saving survives inside
the family: μ_0/s = 1.0052 (float). It acts on a channel that is (0.0418)^N below an interference-free
competitor. The transverse counts are 30D³ against 3D³.

**C4 (guide, float; `column.out`, `crossover.out`).** Truncations at two sizes agree to 1e-9. The value at β = 2
reproduces row 2205's μ_0 = 0.0306464 and λ_1/λ_0 = 0.0219119.

| β | λ_0 | λ_1/λ_0 | μ_0/λ_0 | s/λ_0 (signed pair) | a/λ_0 (absolute) | μ_0/a | μ_0/s | per-slice saving ((1-r_1)/(1+r_1))² |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.027 | 0.02191 | 0.02984 | 0.02968 | 0.03885 | 0.768 | 1.005 | 0.584 |
| 8 | 2.714 | 0.03341 | 0.1427 | 0.0680 | 0.264 | 0.541 | 2.10 | 0.066 |
| 16 | 6.583 | 0.03119 | 0.1582 | 0.0234 | 0.183 | 0.865 | 6.76 | 0.016 |
| 32 | 17.31 | 0.03027 | 0.1651 | 0.00569 | 0.0898 | 1.838 | 29.0 | 0.0040 |
| 128 | 131.3 | 0.02964 | 0.1700 | 2.2e-4 | 0.0143 | 11.9 | 757 | 2.4e-4 |
| 512 | 1036 | 0.02949 | 0.1712 | 7.4e-6 | 1.9e-3 | 90.1 | 2.3e4 | 1.5e-5 |

The crossover μ_0 = a is at β ≈ 18.59. **ARGUED (harmonic limit).** Near the identity, D ≈ e^{-V/2}e^{-K}e^{-V/2}
with V = β|x|²/2 and K = (2/β)|p|² on R³. That is a discrete-time oscillator with cosh ω = 1 + 2 = 3. So
μ_0/λ_0 → 3 - 2√2 = 0.1716 (one quantum, L = 1) and λ_1/λ_0 → (3-2√2)² = 0.0294 (first radial excitation). Both
are coupling-independent. The table approaches both limits. The trial ratio s/λ_0 ~ (4/β)/λ_0 → 0 like β^{-5/2}.

**What the control shows.** The signed saving is exact and exponential in N *within the family*, at rate
((1-r_1)/(1+r_1))² per slice. At strong coupling the family is its channel, but the channel is subleading. At
weak coupling the family is a vanishing part of its channel: the vector-singlet rate is O(1), and it is carried
by higher link spins that the cap sum never sees. "Summing the exterior" here means only the caps' off-diagonal
histories on the same 8 links, which is the 0th layer. That alone already removes the saving for β > 18.6.

## 5. First surrounding layer, and the next (ARGUED; harmonic guide `layers.py`, `layers.out`)

**What changes with the real slice (PROVED combinatorially).** Each link of P or Q lies in 3 further spatial faces.
At the shared vertex, three faces contain one link of P and one of Q: {+2,+3}, {-1,+2} and {+1,+3} at 0, in the
example of section 1. Multiplication by their characters changes the 4-valent intertwiner at the vertex. So
the factorization T = ⊕ D_L ⊗ D_L fails at the first layer. This is the concrete form of row 2229's correction.
The L = 1 block is no longer reducing, and u mixes with the scalar product channel χ(P)χ(Q).

**Frozen-ring conditional law (ARGUED: abelianized Gaussian, leading order at weak coupling).** Freeze every
link outside the unfrozen set at the identity, at all times; the temporal links are frozen too. The conditional
law of the unfrozen links is then Gaussian, with potential (β/2) Σ_p (curl_p x)² over the spatial faces that meet
an unfrozen link, and one-link heat steps γ = 1/β. Each mode has cosh ω_i = 1 + κ_i/2, where κ_i is an eigenvalue
of the face-incidence form. This is independent of β. p⃗·q⃗ excites two quanta. Layer n = links sharing a face
with layer n-1. Layer 0 = the 8 links, which is the frozen ring of the brief.

| unfrozen layers | links | lowest ω coupled to p (= to q) | top two-quantum rate e^{-(ω_P+ω_Q)} | overlap-weighted one-step rate |
|---|---|---|---|---|
| 0 (ring frozen) | 8 | 1.1289 | 0.1046 | 0.01281 |
| 0-1 (first layer integrated) | 52 | 1.0028 | 0.1346 | 0.01464 |
| 0-2 | 156 | 0.8503 | 0.1826 | 0.01487 |
| 0-3 | 344 | 0.7098 | 0.2418 | 0.01492 |
| 0-6 | 1652 | 0.4717 | 0.3893 | 0.01494 |

Check: one cap alone, with K = vvᵀ and v = (1,1,1,1), gives κ = 4 and cosh ω = 3, which matches section 4.
**Conditional law after the first layer:** the vector-singlet channel has an O(1) mass in lattice units,
ω_P + ω_Q ≈ 2.0, given the frozen second ring. **First uncontrolled term at the next layer:** the coupling of the first ring to the second ring (the change of the normal modes when the second ring is unfrozen),
which lowers the lowest channel frequency from 1.003 to
0.850, an O(1) relative change, and every further layer lowers it again (0.710, 0.608, 0.532, 0.472). In the full
Gaussian torus the frequency reaches the lattice photon scale ~2π/D (ARGUED). The *one-step* quantity converges
by layer 2, because it is local. The *D-step* rate that enters R_D is set by the lowest modes, which are global.
So no finite-layer law controls it. In the actual non-abelian exterior the constant modes are compact
(torons) and the scale-1/D spectrum is perturbative (GUESSED; I did not consult the small-volume literature in this run). For a Gaussian massless field Φ₂ tends to a nonzero constant as D → ∞ (ARGUED: scale invariance
leaves 15 × const after the bulk cancels). The value 1/100 therefore needs nonperturbative suppression at the
physical scale r₀. A lattice-scale factor 2/β per cap cannot supply it.

**CITED companion.** Row 1425 froze a four-dimensional ring around the same h·k object, T = (h·k)² - W/3, for
β ∈ [2, 513/256]. Its verdict is "Reject this ring as a decrement of the frozen four-dimensional magnitude"
(`gap-rg-ring-sign-astra62.md` line 39). The traceless moment was negative, and the magnitude grew by 109-484
×10⁻⁹. Row 1432 kernel-checked its arithmetic. The Haar identification is still open (`FINISH.md` line 1520).
The ring's gain therefore failed in that control as well. I did not re-derive it.

## 6. Saving against the counts, the growth with N, and the target

| quantity | value | status |
|---|---|---|
| saving inside the family, per slice | ((1-r_1)/(1+r_1))² = 0.584 (β = 2), 0.0040 (β = 32), ~4/β² | PROVED (exact) |
| growth with N inside the family | exponential: ratio^N | PROVED |
| transverse count it must pay | 480 D³ on the D-torus (16 × 30 D³); subexponential, so the saving beats it *within the family* | PROVED count |
| competing positive family, same expansion | pair family (absolute) ≤ 10 r^{4N} × scalar tube family, at every β | PROVED |
| competing contribution in its own column block | ≥ μ_0^{2N} - s^{2N} > whole saving, ≥ (9/4)^N a^{2N} at β = 32 | PROVED (Lean arithmetic) |
| channel vs scalar column at β = 2 | < 0.0418 per slice | PROVED from row 2229 |
| first layer → next layer | lowest channel ω 1.003 → 0.850 (→ 0 with more layers) | ARGUED, float guide |
| entry into Φ₂ | Φ₂ ≥ 8 log(1 + Σ_k G_k(D)/G_k(0)); positive diagonal | PROVED |
| target requirement | R_D < 1/799 for the whole excited trace | PROVED (necessary) |

**Size on the target pressures: negligible (stated explicitly).** In the only normalization where a group sum is a
term of Φ₂ (section 3.3, where it exists), the pair family's absolute weight is ≤ 10 r^{4D} of an
interference-free family. At D = r₀/a this is e^{-6D/β_K(1+o(1))} → 0 faster than any power of the coefficient
480 D³. In the normalization of R_D, the family is a vanishing part of its own channel at β_K (section 4). Its
saving reduces only lower bounds (Lemma C). In no form does the saving reduce a quantity that bounds Φ₂ from above.

**What would have to change.** A useful signed effect would need a *reducing* decomposition of the actual
transfer in which a vector-singlet sector carries a positive fraction of R_D, and in which interference survives
the sector's own off-diagonal histories. Section 4 refutes the second condition in the factorized control for
β > 18.6, and section 5 refutes the first for the real slice. A remaining possibility is a signed effect between
*unequal* boundary states, or in the subtracted difference of section 3.2. This is not excluded here (row 2229
lines 144-146). Its bookkeeping is the open two-volume difference of row 2234.

## 7. Controls

- **Spectator factor.** A decoupled product leaves G_x, Lemma A and every column number unchanged. It also leaves
  Lemma B unchanged, since T factorizes and R_D grows. So no implication from the cap saving to Φ₂ can hold
  without the full trace. PROVED (trivial).
- **U(1).** It has no vector singlet and no -1/3 cap entry (row 2205 line 104). Its family has ratio 1, and Lemma B
  holds with the same proof. The cap mechanism cannot be what separates SU(2) from U(1). PROVED (structure).
- **Twins (rows 1948 and 1953(b), via row 2229 §3).** The family's weights are functions of r and r_1. The fixed
  cross-section column prices converge under the twin weights (row 2229 lines 73-87). A test built from
  this family alone is open and passed by a twin. Row 2229 §3 already proved this logic, and I did not redo it.

## 8. Verification

**Lean (CHECKED by the author, Mac mini kernel).** File `cmteh-signedext-opus/R2249.lean`, copy at
"/Volumes/SANDISK SSD/lean-replay/r2249". SHA-256 `0cdd39e35363716a461fda50cdae9f18d5625a5f4b07f7c8645475001905d5c6`.
Lean 4.36.0, commit 611c117bfaf7, `~/.elan/bin/lean -j1 -M 4000`, Init only, plain `decide`, no sorry, no
native_decide. 67% memory free before each run; exit 0; 0.99 s; 430 MB peak. Output SHA-256 `6d011581a40f65873b382b554fb797bfb21c726dfa0300e9ce708f0e714481e2`.
Verbatim:

```
'R2249.div_exact' does not depend on any axioms
'R2249.L1_ok' does not depend on any axioms
  ... (L2_ok to L13_ok, T1_ok to T13_ok: each "does not depend on any axioms")
'R2249.rayleigh6_above_abs' does not depend on any axioms
'R2249.pair_below_abs' does not depend on any axioms
'R2249.rayleigh6_above_three_halves_abs' does not depend on any axioms
```

(The full 30-line output is in `cmteh-signedext-opus/R2249.replay.txt`.) Earlier versions used `List.getD` and
a Nat-literal `match` table, and two theorems then depended on `[propext]`. Replacing those with plain
recursive lookups removed it. **Negative control** `Neg2249.lean` contained the reversed main inequality and a
corrupted partial sum (L5 + 1). Both were rejected: "Tactic `decide` proved that the proposition ... is false",
exit 1. The kernel checks the integer arithmetic only. The Bessel series, the tail ratio, the Rayleigh principle,
the column reduction (CITED rows 2205 and 2229) and the matrix formula (row 2229 item 3) are hand steps. The
float μ_0 at β = 2 reproduces row 2229's independent enclosure, which is a cross-check of the matrix formula
along a different data path.

`genlean.py` produced the first version of the Lean file. The lookup tables, the sign test and the margin
theorem were then patched in place, so the SHA-256 above is the authority, not a re-run of `genlean.py`.

**Numerics (guide only).** `column.py` (two truncations agree), `blocks.py`, `crossover.py`, `cert32.py`
(Python exact integers, the same inequalities), `layers.py` (harmonic layers). All runs used nice and one BLAS
thread. The harmonic sections are approximations and are labelled ARGUED. No independent reviewer has checked
this note.

RESULT: PROVED: (A) the signed cap pair is the character expansion of a positive Rayleigh quotient,
⟨u,f(P)u⟩ = E_f|p|²/E|p|² = 1-r_1, and every cap-summed diagonal with any exterior faces is ∫|w|²∏f ≥ 0; (B)
Φ₂(D) ≥ 8 log(1+R_D), so Φ₂ ≤ 1/100 forces R_D < 1/799, and translated pair families enter only as positive
diagonals, Φ₂ ≥ 8 log(1+Σ_k G_k(D)/G_k(0)), with translations the only projections moved through T; (C) in the
cluster form the pair family's whole absolute weight is ≤ 10 r^{4N} of an interference-free scalar family at
every coupling, with coefficient 480 D³ on the small torus, and the form does not exist at β_K (activities → 4);
(D) in the factorized-cap control at β = 32, μ_0 > (3/2) r⁴(1+r_1) (Lean, 30 theorems, no axioms, negative
control rejected), so the caps' off-diagonal histories exceed the entire saving for every N and outgrow it like
(9/4)^N; at β = 2 the vector channel is < 0.0418 per slice of one scalar column (from row 2229's enclosures).
ARGUED (float guides): crossover at β ≈ 18.6; harmonic limits μ_0/λ_0 → 3-2√2 and signed-pair ratio → 0 like
β^{-5/2}; frozen-ring channel frequency 1.13, then 1.00 with the first layer, with an O(1) change at each further
layer toward the massless dispersion. FAILED: no relative saving survives summation of the exterior in any
quantity that bounds Φ₂ from above. The size achieved is negligible on the target pressures. First unproved
step: an upper bound R_D < 1/799 on the full excited trace of the Wilson transfer at β_K and D = r₀/a, which is
the entrance itself and which cap interference does not reach.

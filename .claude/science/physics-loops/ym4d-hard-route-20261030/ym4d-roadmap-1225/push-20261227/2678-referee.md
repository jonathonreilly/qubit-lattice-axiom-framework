# Referee report on `work/attack-before-referee.md`, sections 1 to 5

Scope: the frozen copy only (attack.md has changed since; I did not touch it). I re-derived every proof in sections 2 to 5 by hand and ran small checks where a sign, a constant or a sentence could be decided (scripts `r1` to `r8` in this directory, each below 130 MB and one minute). Results that the text marks CITED were not checked, see the last section.

## Verdicts

| item | verdict |
|---|---|
| Theorem 3, its remarks, Corollary 3 | correct. Positivity holds only in planes between sites; it fails in planes through sites |
| Theorem 3′ | theorem and proof correct. The conclusion drawn after it is wrong as written |
| Theorem 1, Corollary 1, Theorem 1′ | correct. The sentence after Theorem 1 ("factor of about 2") is wrong as written; repair below |
| Theorem 2, continuum and lattice | correct. The sentence after (6) on entangled pins is false; repair below |
| Proposition 4 | correct, with reserve (0.021 instead of 0.01) |
| Table | each of the five properties is indeed indispensable, but four rows need a more careful wording |
| Corollary 2 | claims more than the table gives |

**First step that does not follow as written:** section 2, the sentence directly after the proof of Theorem 1: "So the smallest S3 number that commuting readings of a closed slice can have is, *up to a factor of about 2*, a function of the thermal sum and of the first level". (b) and (c) as proved leave a factor 4.5. It is harmless and can be repaired. The first failure that carries weight is the closing inference of Theorem 3′ ("has to use it exactly, or up to errors that fall exponentially"), and after it Corollary 2. (The announcement in section 1, "in four of the five cases it is a world with a photon", is also not covered by the table, but it is a summary and not a step.)

## 1. Theorem 3: correct

- *Covariance and sign.* E[F(f)F(g)] = e²⟨δf,(−Δ)^{-1}δg⟩, so for F_12 the kernel is −(∂_1²+∂_2²)(1/(4π²x²)). Moving k derivatives from each b gives (−1)^k∂_3^{2k}. On the axis the three transverse second derivatives of a harmonic function that is symmetric around the axis agree, so ∂_1²+∂_2² = −(2/3)∂_3², and the covariance is e²(−1)^k(2/3)(2k+3)!/(4π²n^{4+2k}). Confirmed from the momentum side with a real compactly supported b to 9 digits for k = 0..3 (`r2_cov.py`).
- *(9).* d/ds E_s[ab] = Σ_{α∈A,β∈B}G_{αβ}E_s[∂_αa ∂_βb], and |∂_α log a| ≤ ε/(1−ε) ≤ 3ε/2. The constant is C = (9/4)·12²·C_k (12 readings per cell).
- *Sums.* Slices: n³·n^{3−4−2k} = n^{2−2k}. Boxes: R⁴·R^{−2k}. The images on a torus converge, and spatially constant modes are not seen at all, because every reading of F_{0i} contains a space derivative.
- *Positivity.* E[A·ΘĀ] = E[a·Θā] is right. The one-particle form is ∫(|J|²−|J_0|²)/(2|k|) with |J_0| = |k̂·J| by current conservation, so ≥ 0, if Θ is the pull-back of the 2-form (time components change sign). Checked with all 12 readings per cell, directions 0 and 2, k = 1, 2, 3 (`r2_rp.py`).
- *Hilbert space.* A ↦ E[A|F] is isometric for the two reflected scalar products and commutes with the shift. So the space of Y is an invariant subspace of the Fock space; one vacuum and finite thermal sums follow.
- *Lower bound.* Mehler's formula, odd j only, a_1 ≠ 0: correct.
- **Planes through sites.** For c_0 = 0 and h^i = (∂_2^kb)dx_0∧dx_1 the reflection x_0 → −x_0 gives ΘY = −Y, so E[YΘY] = −1. Without the sign in Θ the site c = e_0 gives a negative number (covariance −1.14e² for k = 3). So the Y of Theorem 3 is *not* reflection positive in planes through sites, with either convention.
- *Remark 2* is correct, for both kinds of planes: given the hidden fields on the plane the two sides are independent, and the reading on the plane contributes a positive weight. With weights ε2^{−pj} in place of ε8^{−j}: K(n,n) ≤ Cε²n^{4−2p}, correlations ≥ cε²|x|^{−2−2p}.
- *Corollary 3* is correct for planes between sites. For both kinds of planes use the field of Remark 2 with p ≥ 4; the additional K is Cε²r⁴τ^{2−2p}a^{2p−6} → 0.

## 2. Theorem 3′: correct; the conclusion is not

*Proof.* The forest formula with G∘X^F(w) positive semidefinite, ζ({α}) = 1, |φ^{(d)}| ≤ 1.56ε·d! (tan 1 = 1.5574), Σ_TΠd_i! = (n−2)!·binom(3n−3, n−2), the bound (12.5ε)^n g^{n−1}, the criterion of Kotecký–Preiss with a(S) = |S|, and the step to (10) (Π(1+|e|) ≥ 1+|c−c′| along a path in the union of the trees) are all right. Independent test of the forest formula with four correlated Gaussians, 38 forests: agreement to 12 digits (`r4_forest.py`).

**What does not follow:** "So an argument that uses completeness has to use it exactly, or up to errors that fall exponentially with the size."

(i) *Relative errors are allowed.* Let κ be the supremum of the log cross ratio of past and future given the middle slice. Then P(a,d) = e^{±κ}Q(a,d) with Q the Markov composition, hence

    K_{2n} ≤ 4κ + 4 artanh(tanh²(K_n/4)).

If κ ≤ θK_{2n} with θ < 1/4, the doubling law holds with a worse constant, and a small K at one size gives the gap. (4000 random laws, no violation: `r8_misc.py`.) In the world of Theorem 3′ this fails completely: to leading order in ε the log cross ratios with and without conditioning on the slab are *equal*, quotients 0.99 to 1.01 at ε = 0.1 (`r4b_cond.py`). The readings of the slab explain nothing. "Almost complete" is true only in the sense that there is almost nothing to explain.

(ii) *For absolute errors* the theorem excludes power laws only. The stronger statement can be had: independent lattice fields of masses m_j = 2^{−j}, P(Y_x = ±1|φ) = ½(1±Σ_jε_j tanh φ_x^{(j)}), ε_j ≤ ε2^{−j}/g_j with 1 ≤ g_j = Σ_xG_{m_j}(x)e^{|x|^α} < ∞, α < 1, ε small. Mixed derivatives in two species vanish, so every tree has one species, |x|^α is subadditive, and the same proof gives (10) with e^{−|c−c′|^α}. There is no gap, because all masses 2^{−j} occur.

*Repair:* "… has to control the loss relative to K_{2n} itself (a fraction below 1/4 is enough), or by an exponentially small absolute error. Absolute errors e^{−n^α}, α < 1, are not enough."

## 3. Theorem 1, Corollary 1, Theorem 1′: correct

- *(a), (b).* The partitions, (3), the lower bound 1−κ_1^t and the upper bound 1+2δ are right (400 random spectra, own code, `r1_thm1.py`). Cosmetic: for dim 𝓗 < ∞ there is no unitary onto L²([0,1)); X is then the set of atoms of the last partition.
- *(c)* is right, but the first bound loses a factor 2. **Sharper converse: K_t ≥ 2 log(1+δ(t)).** Integrate p(x,y)p(x′,y′) ≤ e^K p(x,y′)p(x′,y) over x, y ∈ A and x′, y′ ∈ B: P(A,A)P(B,B) ≤ e^K P(A,B)². With a_A = P(A,A)/μ(A)² this is √(a_Aa_B) ≤ e^{K/2}P(A,B)/(μ(A)μ(B)). Multiply by μ(B) and sum over B: √a_A·Σ_Bμ(B)√a_B ≤ e^{K/2}. So Σ_AP(A,A)/μ(A) = Σ_Aμ(A)a_A ≤ max√a·Σμ√a ≤ e^{K/2}. Refine the partition: 1+δ ≤ e^{K/2}.
- *"Up to a factor of about 2".* The quotient of (b) and (c) as written has the supremum 4.5 (κ_1 → 0, δ = 4κ_1); for the photon on a cube at large t it is about 4.2. With the sharper converse the supremum is 2.5. *Repair:* put 2 log(1+δ) into (c) and write "up to a factor 5/2".
- *Corollary 1.* The photon has every property on the list. Flux energies, 2π/r, min(e²/2, 2π²/e²)/r ≤ π/r, ω ≥ 0.48|k| are right. Exchange symmetry of Z with Casimir energy and both flux sums: 4.27461 for the time along each of the four sides (`r5_box.py`, own code). The conclusion for closed slices follows.
- *Theorem 1′* is right: u = Σ(−1)^js^{2j}Δ^ju_0/(2j)!, equivalence of Sym^n with the even harmonics, Poisson kernel for S^m ⊂ R^{m+1}, bounds on k_q, (5).
- *"L is lost, and only L"* is too strong. On states with n×m ≠ 0 the translations act by phases and not by point maps, as the text itself says in brackets. So the *readings* are not translation covariant; in Theorem 1 the space symmetries do not act by point maps in general. H holds for the theory and for the numbers Z and K. (Without magnetic sectors, m = 0, all isometries act by point maps, but then the exchange symmetry of Z is lost.)

## 4. Theorem 2: correct

- ⟨u,Jv⟩ = 0 on 𝒦_+, trace property, density, T_i = ½(1+q_i)id+½(1−q_i)β_i, T_i−(1−q_i)T_i⁰ = q_i id, (1+q_i)T_i⁰−T_i = q_iβ_i, products, limit: right. Mode count: 4 real modes in 𝒦_+ per k, right. (8) with the Poisson kernel t/(π²(t²+x²)²): right.
- *Lattice.* I derived the transfer matrix from the action: on the link (t,t+1) the canonical fields are (P_+ψ_t, P_−ψ_{t+1}), which are strictly local in space, and the one-particle matrix is positive with the stated cosh ε, n_0 even and n_i odd. Γ_0 = α_1α_2α_3(iβ)⊗ε₂ has all stated properties. min ε(k)/|k| = 0.35, so there are no doublers and the bounds are uniform. Explicit matrices on 4³: deviations below 10^{−13} (`r3_fermion.py`).
- **False:** "(6) … bounds the four numbers τ(yP_t(x)) in a cross ratio, for all positive x, x′, y, y′ in 𝒞⊗M_n, also for entangled ones." Take P_t = τ(·)1, so K = 0, 𝒞 = M_2, n = 2, x = y the rank one operator of e_0⊗e_0+ηe_1⊗e_1, x′ = y′ that of ηe_0⊗e_0+e_1⊗e_1. The cross ratio is ((1+η⁴)/(2η²))² → ∞. *Repair:* the number lies between e^{−K} and e^K times tr[τ(y)τ(x)], τ acting on 𝒞 only. So the cross ratio is bounded for pins in 𝒞, and for entangled pins after division by the values for P_t = τ(·)1. Nothing later uses more.
- *Caveat for the table.* 𝒞(A) is generated by odd fields, so the algebras of disjoint cells anticommute. The even algebras of disjoint cells commute, but together they do not generate the even algebra of the slice (parity of one cell). So L and M hold together only in the graded sense, or for overlapping cells. (6) also needs a vacuum that is a trace; Theorem 2 has this for one half of the field components.

## 5. Proposition 4: correct

- (i) Shift, (log v)″ ≥ −β, Jensen: right, r³(r−1) plaquettes ≤ r⁴.
- (ii) Regrouping: tested exactly on a small slab with pins of flux 0, 1, 2 at three couplings; D_β does not depend on the pins (`r6b_regroup.py`, 10 digits). "Fix the gauge" has to include one temporal link in the last layer (constant gauge transformations of one end), otherwise D_β is infinite; trivial. Σ_{012}2πj = −2πn for each x_3, 12E+6r³f² ≥ (2π)²nr, E ≥ (π²/3)(nr−6n²/r) ≥ 3nr: right (explicit slabs r = 3, 4, 5: smallest E found is 10 to 12 times nr, `r7_energy.py`). Positive Fourier coefficients give W(x,0) ≤ W(0,0) at β/2. Zero pins: H² of the slab relative to its ends is Z³, constant fields give (2π)²(w_i+s_i)², the rest ≥ (2π)²Σj²/24, the sum over w is ≤ 2 for each i.
- (iii) and the numbers: certified K ≥ 0.021βr² on the whole range (worst case r = 53, n = 1; `r6_prop4.py`).
- **What it does not show.** At a *fixed* β it gives sup_rK(r,r) ≥ 0.01βe^{β/3} and not ∞. So "what fails is S" for compact U(1) (section 8, test 1) is ARGUED, not proved, beyond r = e^{β/6}. Driver, CMP 110 (1987) 479, proves convergence to a renormalised free field at fixed large β, but only for the current d*F, whose free correlations vanish at a distance, so Theorem H of row 2615 cannot be applied to it. A possible way (ARGUED): for readings X, Y on the two sides E e^{λ(X+Y)}·E e^{−λ(X+Y)} ≤ e^K E e^{λ(X−Y)}·E e^{−λ(X−Y)}. In Villain's model a smeared F is a Gaussian part plus an independent monopole part. If the exponential moments of the second are small against the first for each fixed λ and large R, as an expansion of Fröhlich–Spencer type should give, then K(R) → ∞ at fixed β.

## 6. Table and Corollary 2

| row | is the world in possession of the other four, as defined in section 1? |
|---|---|
| L | C, S_∞, M: yes. H: for the theory and the numbers Z, K; not for the readings (translations, see 3) |
| C | S_∞ yes. L and M in the graded sense, with M restated for algebras (𝒞Ω dense, P_sP_t = P_{s+t}). H cited, planes between sites |
| M | L, C, S_∞: yes. H for planes between sites (Theorem 3); for both kinds of planes cite Remark 2, whose field also has S_∞ |
| S | yes. The non-compact lattice Maxwell field alone settles the row: L, C, M, H, no gap, K = ∞. Neither Proposition 4 nor Guth, Fröhlich–Spencer is needed |
| H | (i) does not have M as defined: a slab of one physical cell is needed. (ii) has the other four (cited) and is not a photon |

So the core of the table stands: none of the five can be left out. Corrections:
1. Section 1: "in three of the five cases a world with a photon" (L, M, S), or say that (i) of row H has M only for slabs.
2. Define H with the planes midway between sites, and cite Remark 2 in row M for the other planes.
3. S_∞ and K_∞ = sup_rK(r,r) need r ≥ r_0. At a fixed number of lattice steps K grows with β, so for SU(2) the supremum over all sizes is infinite in the limit β → ∞, and "K_∞ is finite in the wanted world" is wrong as written. Row 2615 has the restriction in (K-all). The worlds of the table satisfy the stronger form, so the no-go is not affected.

**Corollary 2** claims more than follows:
- Its first sentence is right: inputs that all hold in one row cannot give a gap.
- "So an argument … has to use, at the same place, readings that are local, commute, are complete, …" follows only for arguments whose inputs are among the five. An input special to Wilson's action, the group or short distances may fail in every row without being one of the five. Section 10 concedes this; the corollary should say it.
- "with positivity in all lattice planes" does not follow. Both worlds of row H also lack invariance under one lattice step. What follows is that a part of H is needed that fails in both worlds; invariance under one lattice step is already such a part. To single out positivity one needs a world with all symmetries, L, C, M, S and no positivity; none is given.
- Items 1 and 2: follow (with their own words "as the only input", "is all that is known").
- Item 3: follows only for arguments that do not use that the observables are bosonic, nor that the commuting algebras of disjoint cells are complete together. "Electric and magnetic field together" is not an instance of Theorem 2, because the vacuum is not a trace there.
- Item 4: follows if the loss is controlled only in absolute terms. It does not follow for coarse readings whose loss is a small fraction of K itself (section 2 above). The sentence on tensor renormalization is an analogy (ARGUED).
- Item 5: follows given the record, with M for slabs.

*Text that does follow:* "If every input of an argument holds in one of the worlds of the table, the argument does not give a gap. So an argument whose inputs are among L, C, M, S_∞, H must use all five (of H a part that fails in both worlds of row H, such as invariance under one lattice step), hence at least three slices, and in addition something that fails for the critical Ising model in d = 2. Inputs special to Wilson's theory are not covered."

## 7. Not checked

(K-unif) and Theorem H in row 2615 beyond reading the statements; Theorem 6 of 2668; the statements on the critical Ising model (Duminil-Copin, Hongler, Nolin); Osterwalder–Schrader and Osterwalder–Seiler; Guth and Fröhlich–Spencer; the paragraph "More closed pieces" (ARGUED); sections 6 to 11 except where they are used above. Of Driver's paper I read the abstract and the introduction.

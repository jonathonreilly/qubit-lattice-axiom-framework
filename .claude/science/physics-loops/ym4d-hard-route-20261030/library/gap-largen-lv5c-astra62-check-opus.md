# Check of row 1761 (gap-largen-lv5c-astra62.md)

FINISH row 1767. Checker: Opus 5.5 (Claude). Target: row 1761, written by
gpt-6.2-astra max (author only, hand arguments). Context: row 1746
(gap-largen-lv5-fable.md) sections 4.5, 4.6, 7.3.

Labels: PROVED, CITED, ARGUED, GUESSED, UNVERIFIED.

## Plan

1. Read row 1761 in full, and row 1746 sections 4.5, 4.6, 7.3.
2. Item 1: bridge on the affine Weyl alcove.
3. Item 2: incompatibility (4) and its effect on Lemma MC / MC'.
4. Item 3: fixed total time and time reversal.
5. Item 4: four-bond weak-coupling test.
6. Item 5: Wilson window at block side two, weights (13), nu_(V,p).
7. Item 6: overclaims.
8. Exact checks in scratch, outside the clone, as a guide only.
9. RESULT line.

## Log

- Step 1 done. Branch `claude/ym4d-hard-route` at `7e79a610d` after the pull. I read row 1761 in full (213 lines). I read row 1746 §3.1, §4.5, §4.6, §7 and §8 in full. I read Lemma P of `upper-chain-by-hand.md` §2 and Lemma RED of `gap-cont-wellsearch-fable.md` §2 (row 1753), because row 1761 relies on them.
- Step 8 done before the items. The script `/private/tmp/claude-501/lv5c-check-1767/check.py` uses exact rationals (`fractions`, `python3 -I`). Sympy is not installed on this machine, so I did not use it. Output is in `check.out` in the same folder. Every check printed True. These checks are guides. They prove nothing by themselves. The checks are:
  (a) the Weyl denominator identity, which makes h an alternating sum of the exponentials e^{i(σρ)·z}, for N=2,...,5 at random rational points on the circle, and |ρ|²=N(N²−1)/12;
  (b) on the four-bond ray, for m=2,3 with π replaced by a free rational (the identities are polynomial in it): d(z)d(z′)=d(x)²d(y)²∏(cross), the exponent is −N(|x|²+|y|²)/(2v) plus a constant, and Σz′=Σz;
  (c) v=3T/16 on the ray, and every entry of the table in the Wilson section, at λ=1, 3/2, 2 and a=1/10, 1, 10;
  (e) the constants in (9), (10) and (11), and the bounds 8e^{−5N}≤e^{−3N} and E_Q W>1/2, with rational bounds for π and e;
  (f) the spectral diameters 5π/8 and 13π/8 on E, and 13π/8+π/4<2π;
  (g) the algebra of (4).

## Item 1. The bridge on the affine Weyl alcove — HOLDS

- Alcove and lift. A={z∈H: z_1<…<z_N<z_1+2π} is the fundamental alcove of SU(N). Its affine Weyl group is S_N ⋉ 2π{k∈ℤ^N: Σk=0}. The closed alcove therefore meets each conjugacy class in exactly one point (CITED, standard). The cut-and-sort rule in the row is a correct proof of this. The point b=(−π,…,−π,π,…,π) is the vertex for −I. It is the only trace-zero lift of width at most 2π. Its walls are z_{i+1}=z_i for i≠m, and z_N−z_1=2π. That is N−1 walls, so b is a vertex. PROVED (checked by hand).
- Radial generator. Weyl integration gives the density h² (CITED, standard). The diagonal metric is N times the Euclidean metric, so the radial generator is (2Nh²)^{-1}div_H(h²∇_H). The Weyl denominator with ρ_j=j−(N+1)/2 gives Δ_H h=−|ρ|²h. I checked both facts by exact evaluation for N≤5. The h-transform then gives the radial density e^{s|ρ|²/(2N)}h(y)p_s^A(x,y)/h(x). I checked this transform by hand: L(u/h)=h^{-1}(2N)^{-1}(Δ_H+|ρ|²)u. In the bridge ratio the h factors and the exponentials cancel. So (1) is correct. PROVED.
- Image formula (2). The Gaussian g_s has the correct normalisation for Δ_H/(2N) on the (N−1)-dimensional space H. The sign of an affine Weyl element is sgn(σ), because a translation by a coroot is a product of two reflections. Formula (2) is therefore the standard alternating image sum (CITED as standard; I did not look up a source). The statement that (1) contains every winding image is correct.
- Limit at the vertices. q_s is continuous and positive. The limit of the ratio gives h(z)²K_t(D_z)K_{T−t}(−D_z^{-1})/K_T(−I). This is the law of row 1746 in radial coordinates. Row 1746's law is also correct as the law of one bond of the ring, because the heat kernels are class functions and −1 is central. The remark that the separate Dirichlet kernels vanish at the vertices is correct. It is the reason that the row takes the limit of the ratio. PROVED.

## Item 2. Incompatibility (4) — HOLDS; its scope is the heat-kernel twin

- Inequality (3). For interior points, p_s^A/g_s is the probability that the Euclidean bridge survives in A. The dyadic-skeleton argument makes this probability jointly midpoint log-concave in the endpoints, by Lemma PL. A is convex, and the limit passes to the Dirichlet survival probability. This is the known Brascamp–Lieb log-concavity of the Dirichlet heat kernel of a convex set (CITED), proved here from Lemma PL. The density f_{x,y} is the Gaussian exp(−N|z−z̄|²/(2v)) times two such factors, with 1/v=1/t+1/(T−t). Thus (mid) of Lemma P holds with c=N/v. I checked that the Gaussian gives exactly (c/8)|u−v|². Lemma P gives Var F≤(v/N)E|∇_H F|². The group metric is N times the Euclidean metric, so the Poincaré constant on class functions is at least 1/v. The passage to the vertices is valid, because the densities converge uniformly. PROVED.
- Inequality (4). |K−S|≤n_G/2 is correct: |1_J−g|≤1/2 on G and the difference is 0 off G. The gradient is 1/(2δ) on each angle in G, and projection onto H does not increase the norm. So Var S≤(v/(4δ²))E[n_G/N]≤(v/(4δ²))p. Minkowski's inequality in L² and n_G≤N·1{n_G>0} give √Var K≤(√v/(2δ)+N/2)√p. I checked the squared form exactly. The quantifiers are correct: T, t and δ are fixed, N→∞, and p≤e^{−κN}. Then Var K≤(N+√v/δ)²e^{−κN}/4→0. This excludes any variance floor that does not depend on N. The remark on weak convergence is also correct: if the closed collars G lie in the open gaps of a deterministic limit, then E[n_G/N]→0, so Var S→0. That is exactly the variance that (MC) uses. PROVED.
- Does it defeat Lemma MC of row 1746? Yes, for the heat-kernel ring of §7.3. The checker can make the result stronger, directly from (3). Take any smooth g, put S=Σg(θ_k) and F=S/N. The right side of (MC) divided by Var F is jE[Σg′(θ_k)²]/(N Var S). By (3) this is at least j/v. So no choice of g can make the (MC) bound decay with N in any heat-kernel twin. The pair in §7.3(b) is just one case of this. PROVED (checker; a two-line consequence of (3)).
- Lemma MC′. Row 1761 does not treat MC′. MC′ needs odd N and a law invariant under conjugation. In SU(N) with N odd, −1 is not an element, and a nonreal central twist is not invariant under conjugation. So MC′ has no SU(N) twin of this ring. The same cap still holds for any test function of one loop holonomy. For a class function F of U_ℓ, where ℓ uses j links once, |∇_full F|²=j|∇F(U_ℓ)|²_group. So every such test, MC′ included, gives at best γ≤j·γ_m, where γ_m is the class-function Poincaré constant of the law of U_ℓ. ARGUED (checker). A U(N) version of (3) would make MC′ fail in the same way at odd N. I did not check the U(N) alcove version of (1) and (2), so this is UNVERIFIED.
- Limit of scope. (3) uses the Gaussian-times-log-concave structure of the heat kernel. The Wilson weight e^{bNΣcos z_j} is not log-concave once some |z_j|>π/2. So (4) says nothing about the Wilson ring (13) or about μ_V. The row says so.

## Item 3. Fixed total time and time reversal — HOLDS

- R↦−R^{-1} preserves Haar measure. It maps K_t(R)K_{T−t}(−R^{-1}) to K_t(−R^{-1})K_{T−t}(R). That is the law at time T−t. On the circle the map is θ↦π−θ, an isometry. So the number of arcs is preserved. If the limits exist, the set of two-arc times is symmetric about T/2. An interval (0,τ_2) with 0<τ_2<T is not symmetric. PROVED.
- Context, which the row also gives. The argument refutes the literal text of §7.3(a) ("two arcs iff τ<τ_2(T)" at fixed T). Row 1746's own line criterion (2C), read at fixed T, already gives an upper interval in τ, not a lower one. Its one-sided form τ<π²/(n(n−1)) is a statement on the equal-bond ray T=nτ. The time-reversal argument does not touch that ray. Row 1761 states this ("Along an equal-bond ring T=4t the parameters vary together") and uses (4) on the ray instead. That is correct.

## Item 4. The weak-coupling test on the four-bond ray — HOLDS

- Comparison (5). The eigenvalues of Hermitian BM have Jacobian d(z)², and d is harmonic. The radial density is d(z)p_s^B(x,z)/d(x) (CITED, standard: the Dyson h-transform). The ratio p^A/p^B is the probability that the chamber bridge survives in A, i.e. keeps spectral diameter below 2π. When x→0, d(x)/h(x)→1, and the two radial formulas give (5) with 0≤w_s≤1. The conditional law of the matrix endpoint basis carries an HCIZ weight, not a Haar weight. The row writes "mixed over the endpoint eigenbasis" and does not claim a Haar weight. The bound (11) is uniform in the basis, so this causes no error. PROVED.
- Two-matrix reference (6)–(7). The lift z′ of −D_z lies in A, and h(z′)=h(z), because the chord lengths do not change. The h factors cancel exactly when (5) is put in twice. I checked exactly, for m=2,3: d(z)d(z′)=d(x)²d(y)²∏(d_0+y_j−x_i)(2π−d_0−y_j+x_i), and the linear terms of the exponent vanish at t=T/4 with centres ±π/4. These centres are the drift points ±πt/T. The domain −d_0I<D<(2π−d_0)I is convex. It is exactly the order condition plus width below 2π. So the exact law is Q reweighted by W/E_Q W. PROVED.
- Enclosure (8)–(11). ∇²V≥(N/v)I is correct: −log det is convex. The mode and the mean are scalar pairs (uI,−uI), by the two separate unitary invariances and trace zero. The gradient at 0 is m(4/(3π))(I,−I) when d_0=π/2, so |u_*|≤2v/(3π). Integration by parts gives E(P−P_*)·∇V=2m²−1, and the boundary terms vanish. Hence |ū|≤2v/(3π)+√(v/2)<π/128. Linear tilts keep the curvature bound, so the tail at distance h is 2e^{−Nh²/(2v)}. The 1/4-net has at most 9^{2k} points, and it gives ‖M‖≤2max|w*Mw|. (10) needs π²/(8192v)≥log 9+5. The left side is at least 8, and 8>log 9+5 because e³>9. (11): the scalar bridge u*B_r u has variance rate 1/N. Reflection gives e^{−2Nh²/s}. With h=π/16 the exponent is Nπ²/(128s)≥512N. On E the diameters are at most 5π/8 and 13π/8, and the noise adds less than π/4. So W≥1−4e^{−6N}, E_Q W>1/2, and Pr(E^c)≤8e^{−5N}. Then Var K≤m²·8e^{−5N}=2N²e^{−5N}, using EK=m (inversion symmetry). I checked every constant exactly with rational bounds for π and e. PROVED.
- Two arcs (12). The added scalar C~N(0,v/N²) is correct: Tr(X²+Y²) splits off Nc². The energy (12) has the correct coefficients: N/(2v)=m/v, divided by m². The lower and upper bounds for the normaliser follow the standard Ben Arous–Guionnet scheme (CITED as a method; written out here in compressed form). Uniqueness is correct. In one dimension, quantile interpolation makes −log|x−x′| and −log C_0(y−x) convex, because both factors of C_0 are linear and positive on B_1². The x² term makes the functional strictly convex. The proof of one interval is correct: U″≥2/v because −log C_0 is convex, so Φ is strictly convex in any gap, and this contradicts the Euler–Lagrange inequality. The density is bounded, by the loop equation G²−U′G+R=0 with analytic coefficients. I checked the loop equation by hand. The proof that the density has no interior zero is correct. A double zero would make Im G change sign. A zero of order 2k≥4 gives G′=U″/2>0, but also G′=−∫(x_0−u)^{−2}dμ<0. "Variance tending to zero" follows from Var K≤2N²e^{−5N}. PROVED. The large-deviation step is a compressed hand argument. I checked its structure, not every estimate.
- Scope. This is a proof only for 0<T≤π²/2^16, i.e. λ≤π²/2^17≈7.5·10^{−5} in the hard match. That is far below the window. The row says this.
- Float evidence on file (guide only; it proves nothing). In row 1746 §4.6 the Wilson Monte Carlo printed filling variance 0.000–0.004 at λ≤0.8, N=48. This agrees with a locked filling number. It does not agree with the "variance of order one" that §4.5 ARGUED.

## Item 5. The Wilson window at block side two — HOLDS

- Times. The Wilson weight e^{(2N/λ)Re Tr} matches τ=λ/2 at quadratic order. A kernel bond of strength a matches 1/a. Hard ring: T=2λ, v=3λ/8, 1/v=8/(3λ)≥4/3 on [1,2]. Soft ring: T=2λ+4/a and v as printed, so 1/v>2/λ≥1. a=0: the extra bond is a Haar bond, and T→∞ gives 1/t=2/λ. The convergence argument (positive minimum of K_1, then geometric convergence to Haar) is correct. I checked the table exactly at λ=1, 3/2, 2 and a=1/10, 1, 10. PROVED.
- "Neither match admits the pair anywhere in the window." This is true for the heat-kernel twins, because (4) holds at every t, T and a. In fact it holds at every λ, not only in [1,2]. It does not cover the Wilson ring. The row states that a Wilson threshold needs an estimate for (13).
- Weights (13). The hard ring has four bonds q_b with b=2/λ and product −1. The density of one bond is q_b(R)(q_b^{*3})(−R^{-1})/(q_b^{*4})(−I). The order of convolution does not matter for class functions. The soft ring matches Lemma RED of row 1753: a ring of eight, with couplings b and a alternating. So η=q_a^{*4}. Row 1753 gives Lemma RED for SU(2) quaternions, and row 1746 §4.5 says the reduction does not read the group. I did not recheck Lemma RED for SU(N). PROVED for the hard ring (checked); the soft ring rests on Lemma RED (CITED).
- First 4D step ν_{V,p}. This is the push-forward of μ_V of row 1746 §3.1 under U↦U_p. It is a correct definition. It is also the right object: the inputs of (MC), Var F and the gap fraction, depend only on this marginal. By the cap in item 2, any one-loop test gives at best γ(V)≤j·γ_m(ν_{V,p}). So a 4D refutation by this route needs the class-function Poincaré constant of ν_{V,p} itself to be small. The row's pointer to the GUESSED τ≈λ/4 of row 1746 §4.6(iii) is accurate.

## Item 6. Does the row claim more than it proves? — HOLDS AFTER CORRECTION (wording only)

- The mathematics is scoped correctly in the body. The heading of the window section says "PROVED for the heat-kernel twin". Wilson (13) and μ_V are left open. The 4D marginal is stated as a task, not a result. "All estimates are hand arguments. Independent review is pending." is accurate.
- Correction 1. The ladder-update sentence "On the four-bond ray, (8) and (12) exhibit two occupied arcs …" leaves out the range 0<T≤π²/2^16 (λ≤π²/2^17). It must state that range.
- Correction 2. The Result paragraph's "More generally, (4) excludes a positive variance floor whenever …" must say "for the exact heat-kernel bridge". (4) rests on (3), which is not known for Wilson weights.
- Correction 3. "Neither match admits … anywhere in the window" is true. Its subject must read "neither heat-kernel match", so that nobody reads it as a statement about the Wilson ring at the same λ.
- What the row refutes, exactly: §7.3(b) for the heat-kernel law, and the literal fixed-T form of §7.3(a). It does not refute the ARGUED failure of the sup form for μ_V with Wilson weights in row 1746. It does remove the twin evidence for that failure.
- Process note. The row has no compute check and no Lean check in the repository. The checks in this file are scratch guides outside the repository. Under the owner's rule of 11-13, the row needs a repository compute or Lean check before it can land as a proof note.
- UNVERIFIED: the repo-search bullets and the Sussman–Alpoge outline and CA-I line citations. I did not open them; they are outside the task.

Checker: Opus 5.5 (Claude). One reading by one checker. It is not an independent derivation for the large-deviation step.

RESULT: 1 HOLDS; 2 HOLDS (inequality (4) and its quantifiers correct; defeats MC on the heat-kernel ring, and (3) caps every one-loop test at j/v; MC′ not treated and not applicable in SU(N); no reach to Wilson or μ_V); 3 HOLDS (against the literal fixed-T wording of 7.3(a); the equal-bond ray is left to (4)); 4 HOLDS (constants checked exactly as a guide; valid only for T≤π²/2^16; large-deviation step compressed but sound); 5 HOLDS (heat-kernel twins only; (13) correct; ν_{V,p} is the right object); 6 HOLDS AFTER CORRECTION (state the T range in the ladder update, scope "more generally" and "anywhere in the window" to the heat-kernel twin).

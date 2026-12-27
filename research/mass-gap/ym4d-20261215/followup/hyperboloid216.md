# BE216. One open patch of moving momenta detects the rest threshold

27 December 2026 UTC. Working implication for the scalar completion of [AX216 (2)](axis216.md), on the hypotheses of [DG216](diagonal216.md) and [LC216](locality216.md). In particular use $H\ge|\mathbf P|_2$, the common invariant domain, spacelike commutation and cyclicity of the smeared products on **this** completion. Import the analytic continuation theorem specified below. The Wilson estimates for this implication remain open.

## 1. Shells of the full generated spectrum

Write $U(x)=\exp i(tH-\mathbf x\cdot\mathbf P)$ and $p^2=p_0^2-|\mathbf p|_2^2$. Let $A$ be any polynomial in compactly smeared fields, with formal adjoint $A^\dagger$ on the common domain. Such $A\Omega$ span densely by AX216 §3 and Schwartz approximation by compactly supported tests, using continuity of products there. Let $\mu_A$ be the finite joint spectral measure of $A\Omega$. In
$$
 C_A(x)=\langle\Omega,[A^\dagger,U(x)AU(-x)]\Omega\rangle
       =\int e^{ip\cdot x}d\mu_A(p)-\int e^{-ip\cdot x}d\mu_{A^\dagger}(p),          \tag{1}
$$
the two terms separate on $p_0>0$. The first contributes exactly $\mu_A$ there in the Fourier convention inverting $e^{ip\cdot x}$. Translation covariance and LC216 show $C_A(x)=0$ for $|\mathbf x|_2>|t|+R$ with finite $R$ depending on the union of the test supports. All factors in one word then commute through the other. The finite measures make $C_A$ bounded and continuous.

Use a smooth $0\le\chi\le1$ equal to one for $t\ge1$ and zero for $t\le-1$. The Fourier transforms of $\chi C_A$ and $-(1-\chi)C_A$, with exponential $e^{-ik\cdot x}$, are holomorphic in the backward and forward momentum tubes respectively. Indeed their supports lie in translates of the closed future and past space-time cones. On compact subsets of each tube the exponential supplies integrable decay including every differentiated factor. Their distributional boundary values differ by the transform of (1), by dominated convergence against Schwartz tests. Thus they agree on the open spacelike momentum region and on any additional open region of vanishing difference.

**Primary input.** Use the distributional edge-of-the-wedge theorem and Property C of [Jacques Bros and Henri Epstein, hep-th/0204118v1, 15 April 2002](https://arxiv.org/pdf/hep-th/0204118), pp. 8 and 13–18, specifically the first assertion on p. 13 for dimension at least three. The older [hep-th/0107240](https://arxiv.org/abs/hep-th/0107240) has separate pagination. Equality of boundary values glues the two tubes across those real open sets. Property C extends this common function across every real momentum whose squared Minkowski length occurs in those sets. The proof uses logarithms of light-cone coordinates on pp. 14–15, the tube theorem and a second convexification in squared mass and rapidity on pp. 15–16. The plane sections on pp. 17–18 recover the missing null ray by moving the initial null point within the open set. These analytic results are inputs. There is no need to assume a transformation law of $A$ under boosts or a pointwise product at a single space-time position.

Consequently a missing open neighborhood of **any** positive-energy point for $\mu_A$ removes that entire future shell from its support, including the nonzero light cone if the point is null. Indeed the continued function has zero boundary jump there, and only the first measure in (1) is present. By density the same shell assertion holds for the joint spectrum away from zero. More explicitly a common spectral hole gives the continuation for every $A$, and the same open set of squared lengths is then excluded for every such vector. This cannot bound the multiplicity at the origin.

There is also a consequence before using Property C. For any smooth $f$ of compact support in $(0,\infty)$, the spatial transform of $\int f(p_0)\,d\mu_A(p_0,\mathbf p)$ equals the time integral of (1) against the inverse Fourier test for $f$. The negative-frequency measure drops out. The resulting function has spatial $k$th absolute moment at most
$$
 C_k(\|A\Omega\|^2+\|A^\dagger\Omega\|^2)
             \int |\widehat f(t)|(|t|+R)^{3+k}\,dt ,
$$
by the enlarged support cone. Hence the spatial measure has a smooth density, supported in $|\mathbf p|\le\sup\operatorname{supp} f$. By exhaustion with nonnegative tests and cyclicity the entire strictly positive energy subspace has absolutely continuous spatial spectrum. This also rules out a lone positive-energy rest sector, with no statement about the origin.

## 2. A single patch

Take a bounded open ball $W$ of spatial momenta away from all three coordinate planes and put $a=\inf_W|\mathbf p|_2>0$. For any $b>a$, exclusion of the open set
$$
                  \mathbf p\in W,\qquad 0<p_0<b                   \tag{2}
$$
is equivalent to exclusion of **all** energies in $(0,\sqrt{b^2-a^2})$. For each $0\le M<\sqrt{b^2-a^2}$ a point of $W$ sufficiently close to its inner radius has $\sqrt{M^2+|\mathbf p|^2}<b$. This excludes the shell of mass $M$ by §1. Conversely any spectral point in (2) lies on a shell of such mass by the cone, and that shell includes a strictly positive energy below the threshold, also when $M=0$. No conclusion at the threshold is required.

For instance choose a nonnegative smooth weight $w$ supported on $\overline W$ and positive exactly on $W$. For a total list of ordered word vectors $v$, test
$$
 \liminf_{T\to\infty} -T^{-1}\log
       \langle v,w(\mathbf P)e^{-TH}v\rangle\ \ge b .              \tag{3}
$$
Use $-\log0=+\infty$. The spectral theorem and positivity make (3) equivalent to (2), since any positive weighted mass below $b$ charges some closed interval below $b$. The pairing uses only the ordinary translated Grams integrated against the inverse Fourier kernel of $w$, which is integrable. The cone alone gives just $a$ here. A strict excess is the missing dynamical information. If the simple vacuum of AX216 is available, the exclusion is on its entire orthogonal complement.

## 3. Counting characters instead of eigenvectors

Use the actual stationary Wilson cylinders of AX216, spatial side $s$, $L=s/m$, and full physical cutoff generator $H_{s,m}=-m\log P_s$ on finite energies. A character has principal physical momentum $2\pi m k/s$ using centered integer representatives, with the sign fixed by the translation convention. Let $N_{s,m}$ count the characters in $W$ whose sector contains **at least one** eigenvalue below $b$. Multiplicity within each such sector costs nothing. It suffices that
$$
                 \liminf_{s\to\infty} N_{s,m}/s^3=0                 \tag{4}
$$
on the selected sides at each sufficiently large matched cutoff.

Indeed for every fixed bounded local future word $F$ at fixed $m$, [MP29 (2)](packing29.md) with all three differences of step one bounds the squared norm of its reflected vector at each such character by
$$
 \frac{\|F\|_\infty^2}{s^3}
         \prod_{i=1}^3\frac{8(w_i+1)}{|1-e^{2\pi i k_i/s}|^2}
                        \le C_{m,F,W}/s^3 ,
$$
where $w_i$ are spatial widths enlarged to at least one. The differences act by their characters and the denominators stay positive at fixed sufficiently large $m$. Sum over the counted characters. Pass first to the selected spatial limit and then to the matched limit on continuous compact spectral cutoffs inside (2). For clarity, in the first limit approximate any such cutoff uniformly by polynomials in $e^{-H_{s,m}/m}$ and the three spatial characters and their conjugates, extending by zero at infinite energy and across the momentum seams. The corresponding pairings converge by local cylinder convergence. Thus the liminf in (4) suffices. In refinement use the tightness and spectral convergence of AX216 §2 for each fixed ordered word. Density proves (2). The raw constants need no uniform bound in this order. In particular the zero on the right of (4) must be attained by the spatial liminf **at each fixed sufficiently large cutoff** for this argument. Counting every character in a bounded ball already costs $O(m^{-3})$ as a fraction of all characters. Vanishing of the iterated fraction alone admits a full gapless patch.

Alternatively with $B\sim C_*m\log L$ it suffices to bound the **restricted** heat
$$
    \operatorname{Tr}\big(\mathbf1_W(\mathbf P_{s,m})P_s^B\big)
                    \le L^{\kappa+o(1)},\qquad \kappa<3-C_* b .
$$
Each counted character contributes at least $e^{-Bb/m}$. This uses the single-vector comparison MP29, with a different test from the full logarithmic heat of [GA30](activation30.md). The threshold $\kappa$ can be negative. No cutoff estimate follows outside the patch.

**Decision.** Test (4) on a fixed nonzero momentum ball with $b-a>0$, or (3) at all product lengths, on the same calibration as the line power bound. An isolated character or the bare kinetic rate is insufficient for this argument. A massless shell gives exactly the kinetic infimum and defeats every strict excess. A static summand and states outside the generated completion require separate tests. No Wilson bound, priority or independent verification is claimed. [Finite checks](hyperboloid216.py) exercise the shell geometry, spectral separation and multiplicity issue.

# EA137. Two packets at a nonisolated Wilson mass

21 December 2026 UTC. Working derivation, no independent check or empirical input. Use [SS136 §§1–3](match136.md) on its stated volume-first four-dimensional isotropic pure Wilson SU(2) phases, probability Haar and plaquette exponent $\beta$ times half trace. Keep the common refinement, row Markov representation, reflection and cone inputs there, [MA63](match63.md) simplicity and clustering, [MC55 (1)](mass55.md) spectral type and [DP135 §5](matching135.md) local continuation. In finite transfer notation include both magnetic halves, integrated time links and true Perron normalization. All packet limits are **after** continuum refinement.

## 1. Statement and two-copy test

Let $F$ be a centered bounded buffered mark with the raw translation modulus of DP135 §1, for instance the smoothed [MP112 (1)](match112.md) witness on its inputs. Let $\nu$ be its reflected positive-energy joint law and $\rho$ its image under $\sigma=E^2-|p|^2$. Suppose for some $a\ge0$
$$
 \rho\{a^2\}>0,\qquad
 \int_{0<|\sigma-a^2|<1}
  (1+|\log|\sigma-a^2||)^q\,d\rho(\sigma)<\infty
                  \quad\text{for some }q>1.                         \tag{1}
$$
Then the reducing Lebesgue component of countably infinite multiplicity of SS136 exists throughout
$$
                         E>\sqrt{4a^2+|p|^2}.                         \tag{2}
$$
It lies in DP135 (8), with that section's single bounded product conclusion too. There is **no isolation, positive lower mass or whole-space gap hypothesis**. Neither part of (1) has been shown on the MP112 trajectory. In particular (1) at zero would rule out a positive gap on this completion.

One sufficient test uses two independent copies of the *same* reflected law. Define
$$
     Q_n=\iint \exp[-4^n(\sigma-\sigma')^2]\,d\rho(\sigma)d\rho(\sigma').
$$
If $Q_\infty>0$ and $\sum_{n\ge0}(1+n)^q(Q_n-Q_{n+1})<\infty$, then every atom satisfies (1) at its square root, and there is at least one. Indeed $Q_\infty=\sum_s\rho\{s\}^2$ by dominated convergence. On $2^{-n-1}<|\sigma-\sigma'|\le2^{-n}$ the difference kernel is bounded below by a positive constant. Fix either copy at an atom. Summing the annuli proves the assertion. This test can be stronger than (1).

These are limits of ordinary translated Euclidean returns. To see this, first insert continuous energy cutoffs equal to one through $L$, zero above $L+1$, on both sides. On the cone periodize spatial momenta with period $4(L+2)$ using a continuous cutoff outside the active cube. In $x=e^{-E}$ set the kernel to zero near zero. Approximate uniformly by polynomials in $x,x'$ and trigonometric polynomials in the two momenta, for instance by successive Bernstein and Fejér means. Each monomial uses a product of $\langle [F],e^{-jH+iyP}[F]\rangle$, $j\ge0$, with its own spatial offset. Remove approximation error, then send $L$ to infinity at **fixed** $n$. No uniform accuracy in $n$ is inferred.

## 2. Exchange with moving spectators

Use SS136 (2) with fixed smears $f$ of compact smooth frequency support. Fix any $0<\alpha<1$. We can take $|f(u+iv)|\le C_b e^{-c_b |u|^\alpha}$ for $|v|\le b$, retaining an exact frequency plateau one on any prescribed compact subinterval of $(0,\infty)$ and support in a slightly larger such interval. Indeed convolve the indicator of a slightly enlarged interval with the law of the sum of independent uniforms on $[-c j^{-1/\alpha},c j^{-1/\alpha}]$, $j\ge1$, for small $c$. The total displacement is bounded by the sum of the radii. In the inverse transform each sine ratio costs at most the exponential of its radius times $|v|$, with an additional factor at most $1/2$ when the radius times $|u|$ exceeds two. There are at least $c'|u|^\alpha$ such factors for large $|u|$. Inversion gives smoothness. Conjugate tests obey the same bounds.

In a vacuum word of up to six such fixed smeared insertions, independently real-time translated through $s_i$, interchange two adjacent ones at spatial distance $R$. Write $S=1+\max_{i,j}|s_i-s_j|$. There exist $C,c,\gamma>0$, uniform in positions and times, so the absolute change is at most
$$
             C e^{-cR^\alpha}
   \quad\text{if}\quad R\ge C\log(2+S),
       \quad |s_{\rm pair,1}-s_{\rm pair,2}|\le\gamma R.             \tag{3}
$$
In the second condition only the two interchanged times occur. All insertions are on the finite-energy domains of SS136 §1.

Here are the needed changes in [SS136 §2, especially (5)](match136.md). Its spatial gap has $d\ge c_0R$ for large $R$, with $c_0$ fixed for at most six marks. Subtract the time of the first interchanged mark by invariance and use $f_i(t-s_i)$ with the new offsets. In the first time integral keep $|u|\le d/32$. The omitted part costs $C e^{-c d^\alpha}$ by the fixed energy caps on the other smears. At fixed $u$ the unsmeared first mark is interpreted between caps reached from both vacuum ends through the other factors. The first norms of the translated tests do not change. On the exterior intervals the compensator (5) has each required fixed derivative norm bounded by $C(1+d+S)^K$ on the full rectangle. The new factors are phases linear in the exterior energies, with coefficients bounded by $S$. The support and zero-order bound stay fixed.

Take Bernstein degree $J=\lceil e^{\kappa d}\rceil$ with $0<\kappa<\pi/(16b)$, $b=2h+1$ as in SS136. By increasing $C$ in (3), the side error $C(1+d+S)^K J^{-1/2}$ is $O(e^{-\kappa d/4})$. The raw bound is $C_0 3^{(n-2)J}$ for $n$ slots. The harmonic majorant for its **logarithm** on the inner rectangle costs $O((1+J)e^{-\pi d/(16b)})=o(1)$. Thus the inner rectangle remains bounded. Choose $\gamma$ so the second pair offset has absolute value at most $d/32$. On the horizontal pieces at heights $\pm d/4$, and on the discarded tails of the two vertical integrals, the displaced second test now costs $O(e^{-c'd^\alpha})$ after integration. Restore the middle energy by the same strict delay on the sides and compact transfer support on the shifted contour as in SS136. Integrating the first test proves (3). Applying the exchange to the two ket slots in the squared norm gives the corresponding vector commutator estimate on $\Omega$, with a possibly smaller $c$.

## 3. Two estimates on spectator vectors

Put $w(k)=\sqrt{a^2+|k|^2}$. Work on small momentum patches, excluding $k=0$ when $a=0$. Use a test $g\in C_c^\infty$ there. Write $B$ for the smear of the repositioned $F$ with the plateau of §2 covering the range of $w$ on the patch. Shrink the patch so the transfer support is in $[b_1,b_2]$ with $0<b_1<b_2<2b_1$. With $b_0$ the original early face and slab half-width $h$, set
$$
 C_s(g)=\int \check g_s(x) B(s,x)\,d^3x,\qquad
 g_s(k)=e^{isw(k)-(b_0+h)w(k)}g(k).
$$
Here $B(s,x)$ uses SS136's real-time and spatial signs and $g_s(k)=\int e^{ix\cdot k}\check g_s(x)\,d^3x$. The vacuum vector is the multiplier
$$
      g(k)\widehat f(E) e^{(b_0+h)(E-w(k))} e^{-is(E-w(k))}           \tag{4}
$$
on $[F]$. The adjoint of every such insertion annihilates $\Omega$. Use $D_u$ for another such packet, with test $j$ and its own narrow positive transfer interval. All packet weights have uniformly bounded second norms by Plancherel and supremum norms by the momentum first norm.

Write $D_\lambda=\int D_u\,d\lambda(u)$ for any complex measure of variation at most two on a compact time window of diameter $\le L$, $L\ge1$. Put $\Psi=D_\lambda\Omega$, of bounded norm by (4), and $p_*=3/(2\alpha)$. We first need
$$
                     \|D_\lambda^*D_\lambda\Omega\|
                       \le C\log^{p_*}(2+L).                         \tag{5a}
$$
The estimate is uniform in the **location** of the window and requires no velocity separation.

**Six insertions.** Fix $u$ in the window and put $\Phi=D_u^*\Psi$. The common narrow positive transfer interval of the $D$ packets gives $D_u^*\Phi=0$ since two lowerings exceed one raising. Hence
$$
 \|\Phi\|^2\le\|\Psi\|\,\|D_u\Phi\|,\qquad
 \|D_u\Phi\|^2=\langle\Phi,[D_u^*,D_u]\Phi\rangle .
$$
Split the central pair of spatial integrals at distance $R=A\log^{1/\alpha}(2+L)$. Below $R$ use the cap bounds on $\Phi$ for both orders and Cauchy on the packet weights at fixed displacement. This costs $C R^3\|\Phi\|^2$. Above $R$ expand both copies of $\Phi$. At each placement the six-slot difference is at most $C e^{-cR^\alpha}$ by (3), since the central times agree. The following detail prevents an unwanted cost in the common late time.

Let $d_*=\max_i\min_{j\ne i}|x_i-x_j|$ for the six positions. If $d_*>C_0(1+L)$, in **each** order move an isolated slot to the end where it kills the vacuum, left for a raising slot, right for a lowering slot. Every exchange satisfies (3), so there is also a bound $C e^{-c d_*^\alpha}$ on this difference. On $d_*\le U$, $U\ge1$, the integral of the six absolute wave weights is at most $C U^{15}$. Indeed join positions within $U$. Every component has at least two vertices. Fix a spanning tree per component, with finitely many choices. At fixed tree displacements integrate the root translation using two second norms and supremum norms for the other vertices. At most five displacements have volume cost $C U^3$ each. Thus for $d_*\le C_0(1+L)$ use the first bound alone. On successive doubled shells outside take the geometric mean of the two bounds. The total far contribution is at most $C(1+L)^{15}e^{-c'R^\alpha}$, bounded for sufficiently large $A$. All remaining time measures have bounded variation. Consequently $\|\Phi\|^4\le C(R^3\|\Phi\|^2+1)$. Taking the bound on $\|\Phi\|$ and integrating in $u$ proves (5a).

**Separated spectator.** Suppose the two patch velocities are strictly separated in the first coordinate, say $\sup k_1/w(k)<\inf l_1/w(l)$. Let $T$ be large and take $s$ and the support of $\lambda$ together in a common interval of diameter $\le L$ inside $[T-\epsilon T,T+\epsilon T]$, $1\le L\le 2\epsilon T$, with sufficiently small fixed $\epsilon>0$ depending on the patches. Put $\ell(L)=1+\log\log(2+L)$. For each $N$,
$$
 \|C_s\Psi\|\le C_N \ell(L)^{p_*}\,\|\Psi\|
                        + C_N \log^{-N}(2+L).                        \tag{5}
$$
This bound concerns a specified spectator family. An operator norm version of SS136 (7a) on entire energy caps is not assumed.

In the squared norm split the two $C$ positions at $r=|x-x'|=R_0$, $R_0=A_N\ell(L)^{1/\alpha}$. Below $R_0$ keep $\Psi$ intact and use the cap bounds and Cauchy as before at cost $C R_0^3\|\Psi\|^2$.

Above $R_0$, expand both $D$ integrals. Retain the usual velocity neighborhoods of $x/s$ and $y/u$. Off them repeated integration by parts gives $O_M(T^{-M})$ first-norm tails for every $M$. Full first norms are $O(T^3)$. On retained positions all cross distances exceed $c_1 T$. Make $\epsilon$ small enough that (3) applies to every cross exchange. In the order $D^* C^* C D$ move the final $D$ past both central slots and restore the omitted tails at cost $O_M(T^{-M})$ after all integrations, by the fixed caps and (3). This works with the restriction $r>R_0$ intact. Cross commutators of two whole packets on the vacuum have the same rapid bound, by the vector version of (3).

Now the $D$ pair can be integrated **before** estimating the central pair. Its contribution at fixed central positions, apart from the two wave weights, is
$$
  \langle D_\lambda^*D_\lambda\Omega,
                [B(s,x)^*,B(s,x')]\Omega\rangle ,
$$
since $B(s,x)^*\Omega=0$. The vector commutator needs (3) only at equal times without spectators. Cauchy at fixed displacement and (5a) give a total far cost bounded by
$$
          C\log^{p_*}(2+L)e^{-c' R_0^\alpha}+O_M(T^{-M}).
$$
Increase $A_N$ and take square roots for (5). The estimate holds with the roles reversed and after averaging the outer packet in $s$ with variation at most one under the common window restriction. Splitting the central pair only once in the original four-point function would pay a power of $\log(2+L)$ in front of $\|\Psi\|$.

## 4. Two uses of time averaging

Take a smooth probability density $h_1$ supported in $[-1,1]$. Put $C(T,L)=\int h_1(u) C_{T+Lu}\,du$, and likewise for $D$. Write
$$
                  Z(T,L)= C(T,L)D(T,L)\Omega .
$$
We compare two pairs of parameters with widths comparable to $L\ge1$, centers differing by at most $C L$, all times in the common window of §3. Constants here may depend on the fixed comparability and center bounds. All widths use the same $h_1$. For $z=E-w(k)$ the averaged phase in (4) is $e^{-iTz}\widehat h_1(Lz)$. Its change between the pairs is bounded by
$$
           C_M\min\{L|z|,(L|z|)^{-M}\},                              \tag{6}
$$
defined as zero at zero. This uses the first moment and the rapid decay of the transform. On the support of (4), $|z|$ is comparable to $|\sigma-a^2|$ by division by $E+w(k)$, bounded above and away from zero. Let $b_n^2=\rho\{2^{-n-1}<|\sigma-a^2|\le2^{-n}\}$ for $n\ge0$. At $2^m\le L<2^{m+1}$ either vacuum packet difference has norm at most
$$
         C d_m,\qquad d_m=2^{-m}\|[F]\|+
                        \sum_{n\ge0} 2^{-|n-m|} b_n .
$$
Use (6) on the annuli, the zero on the atom, and decay on the remaining region. With $p_*=3/(2\alpha)$,
$$
          \sum_{m\ge0}\log^{p_*}(2+m)d_m<\infty .                        \tag{7}
$$
Indeed the convolution preserves this weight up to a constant, and Cauchy uses $\sum(1+n)^q b_n^2<\infty$ and $\sum (1+n)^{-q}\log^{2p_*}(2+n)<\infty$. For the convolution, $\log(2+m)\le\log(2+n)+\log(2+|m-n|)$ suffices. The weighted annular sum $\sum\log^{p_*}(2+n)b_n<\infty$ alone suffices.

Telescope the two factors of $Z$, commuting the changed factor to the right when needed. Apply (5) with a constant multiple of $L$ bounding the time differences (capped at the common window diameter). Thus the change of $Z$ is bounded by
$$
            C\big(\log^{p_*}(2+m) d_m + (1+m)^{-2}\big).                      \tag{8}
$$
The time-difference upper bound can always be taken at least a fixed multiple of $L$ here.

**Moving center.** Fix $0<\delta<\epsilon/4$. Compare $Z(T,\delta T)$ and $Z(T',\delta T')$ for $1\le T'/T\le1+\delta$. Step geometrically by $1+\delta$ and allow a partial last step. There are boundedly many steps per dyadic width, so (7)–(8) give a norm limit as $T\to\infty$. Comparing two fixed permitted fractions at the same center shows independence of the fraction. Finite lists of tests may thus use a common smaller fraction.

**Fixed center.** For large $T$ start at any fixed width $L_0\ge1$ and double it up to $\delta T$, again with a possible partial step. By (8)
$$
   \lim_{L_0\to\infty}\limsup_{T\to\infty}
                \|Z(T,\delta T)-Z(T,L_0)\|=0.                         \tag{9}
$$
The logarithm in (5) must stay bounded for fixed width as the center diverges. This second telescope avoids assuming a quantitative cluster bound for real-time smears of growing width.

At fixed $L_0$ take inner products of two such products with a common strict velocity divider. The error from replacing the four-point function by the two separate pairings tends to zero exactly as in SS136 (7). For precision, remove the common time $T$ in each integrand. The offsets are bounded by $L_0$ and merely translate fixed tests. At fixed displacements SS136 §3's polynomial approximation of the three interval multiplier and axial clustering give convergence uniformly over retained positions, for each choice of offsets. The larger displacement gives an integrable majorant in the six displacement variables by moving its adjoint to the right across its partner and any intervening opposite-patch slots by (3), using trivial bounds on a fixed ball. This applies to the separate pairings too. The Cauchy bounds on packet weights are uniform in offsets. Dominated convergence now applies also to the four offset integrals.

The two separate inner products have their common phases $e^{-iTz}$ cancel by (4). Send $L_0$ to infinity. Dominated convergence selects just the atom in each, with plateau and exponential factors one. Equation (9) proves that the limiting products have exactly the tensor inner product of the tests in the shell momentum law. Distinct plateau choices agree on overlaps by the same calculation. Spatial translations intertwine by construction. Applying $e^{-ivH}$ shifts both centers by $v$ and multiplies the tests by $e^{-ivw}$, leaving widths unchanged. Equation (8) handles this fixed center shift. Thus for each rational divider $c$ the map extends isometrically on the domain $k_1/w(k)<c<l_1/w(l)$ with summed energies and momenta, as in SS136 (8).

## 5. Image and tests

The momentum law on this shell is equivalent to Lebesgue by MC55 (1). At fixed total $p$ vary $k=p/2-re_1$, $l=p/2+re_1$ with $r>0$. For $a>0$ the derivative of summed energy in $r$ is strictly positive. At $a=0$ the same holds when $p$ has a nonzero transverse component. For axial $p$ take $r>|p_1|/2$, giving energy $2r$. Thus every point of (2) has a preimage with both velocities defined and strictly ordered in the first component. The countable charts with two-dimensional fibers of SS136 §5 give (2). Membership in the local span there is unchanged. Each retained integrand has its left mark earlier in the Euclidean product approximation, with spatial separation exceeding $2W$. The two independent real times only add smooth phases on the compact interval energy supports, so use SS136 (3) at **fixed times** before integrating. DP135's separate analyticity yields the single-product assertion.

* For spectral controls take an atom of weight one at $\sigma=1$ and atoms of weights $j^{-5/2}$ at $1+2^{-j}$, $j\ge1$. This satisfies (1) for $1<q<3/2$ and fails every positive-power upper on punctured neighborhoods by the individual weights. Even the sum over $m$ of the square roots of the punctured tail masses through radius $2^{-m}$ diverges. Each such term dominates $c m^{-3/4}$ by summing from $m$ through $2m$. The two-copy sum also converges. For a distance $d$ in annulus $m$, its difference kernel at scale $n$ is at most $C4^{-|m-n|}$ by $1-e^{-x}\le x$ at small arguments and exponential decay at large ones. For $j<k$ the distance is at least $2^{-j-1}$ and the total measure is finite. Replacing the weights by $j^{-2}$ keeps the atom and defeats (1) there. These examples test the condition only.
* As in SS136 §6 take a bounded sine of a compactly smeared massive free scalar with nonzero shell component. The other odd sectors have masses at least $3a$, so (1) holds. Tensor with an independent massless scalar, leaving the mark in the first factor. Every two-copy test and every translated return of this mark is unchanged, even after arbitrary waits. On the full product the second sector permits spectral support at arbitrarily low positive energies. For a normalized hidden vector of uniform energy law on $(0,1)$ the return after waiting $u$ for a further fixed $v>0$ is $I(2u+v)/I(2u)\to1$, $I(t)=(1-e^{-t})/t$, $I(0)=1$. Such a vector exists in the free massless one-particle representation by radial reweighting. In the massive control every centered ratio is at most $e^{-av}$ for all $u\ge0$. This distinguishes the two full theories at arbitrary delay while the chosen mark cannot. Neither example establishes Wilson dynamics.
* A sharp atom is still required. For the nonatomic uniform squared-mass law on $[1,2]$ the four-minus-eight return is positive for any nonzero finite joint measure there, whereas $Q_\infty=0$. This scalar comparison does not prescribe the calibrated threshold. No exclusion of rare raw directions, physical identification, interaction, completeness or gap follows. Next test a nonvanishing $Q_\infty$ on the calibrated law and control the near-diagonal remainder separately. A positive finite-resolution value cannot replace this limit.

## 6. Comparisons and proof risks

Compared the branch index and active part, PH70 §1, MA63, MC55, MS116, MP112, WT134, DP135 and SS136. Default-branch and open PR searches for embedded mass shell, Herbst scattering, vanishing mass shell, nonisolated Haag Ruelle and Buchholz scattering found no pertinent match among the inspected results. One PR concerned vacuum cosmology.

* Andrzej Herdegen, [§§5.3–5.4, (40)–(43)](https://arxiv.org/pdf/1210.1731#page=17), integrates the norm of background spectral weight against logarithmic scale and bounds the differentiated average by splitting the mass difference at an inverse square root. Maximilian Duell, [Lemma 20 and (36)–(37)](https://arxiv.org/pdf/1603.07512#page=20), compares nearby times and sums geometrically with a quantitative local approximation assumption. Here the difference in (6) cancels the atom before summing and (5) pays a logarithmic cost. We do not assert a weaker condition than every prior scattering theorem.
* Wojciech Dybalski, [Lemma 3.1 and Proposition 3.2](https://arxiv.org/pdf/hep-th/0412226#page=9), uses local double cones and a quantitative cluster bound to control a growing time window. Paweł Duch and Andrzej Herdegen, [introduction, pp. 2–3](https://arxiv.org/pdf/1410.7665#page=2), distinguish the local massless argument from a spectral assumption. SS136 supplies no exact real-time locality. We keep (1) also at zero.
* Sven Bachmann, Zhiqian Du, Martin Fraas and Tom Wessel, [Lemma 3 proof, p. 6](https://arxiv.org/pdf/2508.15913#page=6), split near-time propagation and far-time Gaussian tails using a spin-system locality bound. A Gaussian would leak across zero transfer in (5). Here a summable sequence of frequency radii supplies exact plateaus and stretched exponential tails. The harmonic estimate permits the exponentially large polynomial degree.
* [Finite diagnostics](match137.py) exercise the scalar annuli, six-slot component bound, geometric differences, cutoff cost, massless kinematics and hidden delay. They give no evidence about the Wilson values. In a separate review test especially the fixed-$u$ cap in (3), the six-slot displacement integral and regrouping in the second split, and the order of the limits in (9).

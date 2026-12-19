# Repo search

FINISH row 1768. Checkout `bc8dd4788`. Research text. Labels describe hand arguments and source use. The row grants no scientific status.

- **CITED.** The lead’s 8 November search found a filling of lattice currents on PR 10114. Its `CODEX_REVIEW_C2.md`, line 140, concerns spatial winding. The GEOH-O6 row on PR 10141 concerns a lift of spatial supports. I checked both passages. A search for the frustrated ring, gap-collar crossings, filling-number variance, the affine Weyl alcove, and one-loop filling in Markdown and TeX outside this lane gave no match on main or PRs 10114, 10133, 10134, 10141 and 10144. The target-specific prior file was absent. The open registry gave no second owner. [Lead digest, §4](prior/repo-search-2026-11-08.md)
- **CITED.** Row 1746, §§3.1 and 4, supplies the full block law, the ring maximisers and the filling test MC. Row 1761 gives the exact Wilson density in its Eq. (13). Its inequality (4) uses a killed Gaussian bridge. Row 1767, items 2 and 5, checks that restriction. [Row 1746](gap-largen-lv5-fable.md) · [Row 1761](gap-largen-lv5c-astra62.md) · [Check 1767](gap-largen-lv5c-astra62-check-opus.md)
- **CITED.** Row 1764, Theorem 3, uses a smoothed sum of the principal eigenangles of a fine plaquette. Its upper gap bound assumes a small probability of an eigenvalue near the branch cut. Its unconditional stiff-kernel estimate concerns the product along a coarse link. The Wilson ring in row 1761, Eq. (13), and the collar probability for a fine plaquette at fixed frustrated background remain to be estimated. [Row 1764, §§4.1–4.3](gap-largen-fgtyp-neon.md)
- **CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, write the finite-bond Wilson conditional for SU(2). CA-I gives the unitary-group and path conventions. I checked outline index chunk 02, its neighbouring rows, the obligations index and the CA-I 4.12 index. Their bond formula identifies which plaquettes enter a conditional density. The cited passages give no large-rank filling estimate. [Outline, lines 2094–2110](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2094-L2110) · [CA-I, lines 42724–42766](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L42724-L42766)

**Findings in the Wilson ring.** For $0\le a\le1/13$ and every $1\le\lambda\le2$, a fixed collar at $+1$ contains a positive expected fraction of the eigenangles at large rank. This excludes rare crossings for the upper-half filling. At the Haar endpoint the incompatibility holds for every pair of cuts. The hard ring and larger soft stiffness remain open for narrow collars.

**Findings in four dimensions.** At $\lambda=1$, an active side-two centre-frustrated background has a transverse fine plaquette whose spectrum enters the radius-$1/4$ collar of $-1$ with probability at most $e^{-N/2}/4$ on sufficiently large cubic tori at each even rank. On the frustrated coarse face itself, (18) gives the same bound for a fine tile when the block side grows with rank. Both estimates include the hard kernel. A one-plaquette determinant-winding test then has exponentially small Rayleigh quotient. The ordinary upper-half filling with two dry cuts on the frustrated face is still open.

## Plan

1. Fix the conventions for the Wilson hard and soft laws, the gap collar, the filling variance, and their U(1) twins.
2. Derive or test the proposed incompatibility for the Wilson laws on the full coupling interval.
3. Trace the conditional four-dimensional block law to its fine-plaquette marginal. Determine exactly which estimates it gives for a one-loop filling test and its Rayleigh quotient.
4. Check the proof against the source hypotheses and record the LANGEVIN ladder update in this file.

## Which variance the question uses

Let $N$ be even, $b=2/\lambda\in[1,2]$, and let $\tau=\operatorname{Tr}/N$. Angles are taken modulo $2\pi$. Write $m(d\theta)=d\theta/(2\pi)$ for normalised angular measure. For an arc $J$, let $K$ count the eigenangles in $J$. Put disjoint collars of angular radius $\delta$ about both ends. Row 1746 takes $J=(0,\pi)$. Its proposed obstruction needs a lower bound on $\operatorname{Var}K$ and an upper bound $e^{-\kappa N}$ on the probability that either collar contains an eigenangle. The integer $\sum_j\operatorname{Arg}(e^{i\theta_j})/(2\pi)$ in row 1764 is a different observable. A small common rotation can change that integer while preserving $K$.

**PROVED — the remaining matrix in a conditional law.** In the soft ring, keep the tested fine bond and one kernel bond. Fix all other bonds. Solve the product constraint for the kernel bond. Haar invariance and cyclicity of the real trace give the following conditional density for the tested bond $R$, where the other bonds determine a unitary $D$.
$$
 dP_C(R)=Z_C^{-1}\exp\{N\operatorname{Re}\operatorname{Tr}(CR)\}\,dR,
 \qquad C=bI+B,\qquad B=aD.                                      \tag{1}
$$
The order of the two retained factors does not matter. If the solved factor is $A R^{-1} A'$, its real trace equals $\operatorname{Re}\operatorname{Tr}((A'A)^*R)$. The central minus sign is included in $D$. For the hard ring use a second fine bond, which gives $B=bD$.

In four dimensions take a fine edge $e$ of $p$ off every straight coarse line. For $L=2$ every fine plaquette has such an edge. Indeed, two opposite parallel edges of $p$ differ by one transverse lattice unit, so at most one lies on a coarse line. Use a torus on which the four edges of $p$ are distinct and each edge belongs to six distinct faces, as in row 1764. Fix the other fine edges. Change the free Haar coordinate from $U_e$ to $R=U_p$. Inversion and fixed left and right factors preserve Haar measure. Exactly five other plaquettes contain $e$. Orient their real traces so that they are linear in $R$. Now (1) holds with $B=b\sum_{j=1}^5 D_j$ for five unitary matrices $D_j$. The hard fibre has a free Haar factor at $e$. The soft kernel also does not depend on $e$. Averaging this conditional law uses the full exterior distribution under $\mu_V$, including at a centre-frustrated $V$. This is the finite-bond conditional of the cited outline with the present action and rank. Row 1764, §4.3, already identifies the factor of five.

**U(1) twin.** Equation (1) reads $Z^{-1}\exp(\operatorname{Re}(Ce^{i\theta}))\,d\theta/(2\pi)$. Every fixed arc $I$ has conditional probability at least $e^{-2|C|}|I|/(2\pi)$. In particular the ring and the full block both charge each fixed collar at bare order-one coupling. There is one angle and no rank limit.

## A soft Wilson range at every fixed collar width

**PROVED.** For the law in row 1761, Eq. (13), let $0\le a<1/8$, and set
$$
 L_a=\frac{a}{1-8a},\qquad d_a=\frac{1-a^2}{2}-2L_a.
$$
If $d_a>0$, each fixed neighbourhood $I_\delta=\{|\theta|<\delta\}$ of $+1$ has a positive lower bound on its expected eigenvalue fraction as $N\to\infty$. The bound is uniform in $1\le\lambda\le2$. For example it holds for every $0\le a\le1/13$. Thus the two collars at $+1,-1$ in row 1746 cannot be exponentially empty in this range. This conclusion uses the Wilson density at its given coupling.

Here is a bound for (1) uniform in every matrix $\|B\|_{\rm op}\le a$. Write $D_\theta=\operatorname{diag}(e^{i\theta_j})$ and define the orbital integral and its scores by
$$
 I_B(\theta)=\int_{SU(N)}e^{N\operatorname{Re}\operatorname{Tr}(BQD_\theta Q^*)}\,dQ,
 \qquad s_j=N^{-1}\partial_j\log I_B .
$$
Define this function on the full angle torus before restricting the determinant. Each $|s_j|\le a$. Moreover,
$$
 |s_i-s_j|\le L_a\,\operatorname{dist}_{\mathbb T}(\theta_i,\theta_j).       \tag{2}
$$
To prove it, use the Hilbert–Schmidt metric on $Q$. Its Ricci curvature is $N/2$ times the metric. Indeed the Ricci form for a bi-invariant metric is $\frac14\sum_\alpha\|[X,E_\alpha]\|_2^2$. Diagonalising $X$ gives the sum $2\sum_{i<j}(x_i-x_j)^2=2N\|X\|_2^2$ for trace zero. Here $\|\cdot\|_2$ is the unnormalised Hilbert–Schmidt norm. Along $Qe^{tX}$, the second derivative of the log weight has magnitude at most $4Na\|X\|_2^2$. Expand $[X,[X,D_\theta]]$ and bound its trace norm by $4\|X\|_2^2$. The tilted orbital law therefore has a variance bound with coefficient $1/[N(1/2-4a)]$. The integrated Bochner identity for $L=\Delta+\nabla\ell\cdot\nabla$, with log weight $\ell$, gives
$$
 \int (Lu)^2=\int\{\|\nabla^2u\|_2^2+
       (\mathrm{Ric}-\nabla^2\ell)(\nabla u,\nabla u)\}.
$$
All integrals use the tilted law. Differentiating $|\nabla u|^2/2$, commuting one pair of covariant derivatives, and integrating $L|\nabla u|^2$ gives the identity. Apply it to a first nonconstant eigenfunction of $-L$ on the compact connected group to obtain the stated variance bound.

For a real angle velocity $w$, the first derivative of $\ell$ in that direction has $Q$-gradient norm at most $2Na|w|$. This follows by expanding $[X,iD_\theta\operatorname{diag}w]$ and using the trace Cauchy–Schwarz inequality. Its second angle derivative has magnitude at most $Na|w|^2$. The Hessian of $\log I_B$ is the expected second derivative plus the variance of the first. Its operator norm divided by $N$ is at most
$$
 a+\frac{4a^2}{1/2-4a}=L_a.
$$
Permutation symmetry exchanges $s_i,s_j$ when the angles are exchanged. A path on the torus that swaps them has length $\sqrt2\,\operatorname{dist}_{\mathbb T}(\theta_i,\theta_j)$. The two exchanged gradient entries give (2). In particular one can choose $c\in[-a,a]$ with $|s_j-c|\le L_a\,\operatorname{dist}_{\mathbb T}(\theta_j,0)$ for all $j$. The intervals given by these inequalities meet by (2) and the triangle inequality. Clipping a common value to $[-a,a]$ preserves them.

Write a bar for an average over the $N$ angles. Put $f_j=-b\sin\theta_j+s_j$. The mean score obeys a finite-rank bound.
$$
 E|\bar f|\le \frac{2\pi^2(b+a)+\log2+1}{4N},\qquad N\ge4.              \tag{3}
$$
In fact $\bar f$ is the conditional mean of $-\operatorname{Im}\tau(CR)$ given the angles. Multiply $R$ by one of $e^{\pm2\pi i/N}I$. On each sign event $\pm\operatorname{Im}\tau(CR)\ge t$, one of these Haar-preserving maps gains at least $4Nt-2\pi^2(b+a)$ in log weight. Here $\sin(2\pi/N)\ge4/N$. The tail is at most the minimum of one and $2e^{2\pi^2(b+a)-4Nt}$. Integration gives (3).

Choose a smooth cut-off $0\le\chi\le1$ which vanishes near zero and equals one off $I_\delta$, where $0<\delta<\pi$. Put $h(x)=\chi(x)\cot(x/2)$, extended by zero, $M_0=\|h\|_\infty$, $M_1=\|h'\|_\infty$, and $D_h(x,y)=(h(x)-h(y))\cot((x-y)/2)$. Its diagonal value is $2h'(x)$. The Weyl Jacobian is $\prod_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^2$. Integrate its log derivative against the tangent vector $h_i-\bar h$ on the determinant-one torus. Pair the $ij$ terms and add back the diagonal. This gives the exact identity
$$
 0=E\left[\frac1{2N^2}\sum_{ij}D_h(\theta_i,\theta_j)
       -\frac{\overline{h'}}{N^2}+\overline{hf}-\bar h\,\bar f\right].   \tag{4}
$$
The divergence on the trace-zero plane is $(1-1/N)\sum h'_i$. The squared Jacobian vanishes at collisions, so the integration introduces no wall term.

Off $I_\delta$ in both variables, $D_h(x,y)=-1-h(x)h(y)$, including the diagonal by continuity. Everywhere $|D_h|\le2M_1$. At most $2N n_{I_\delta}$ ordered pairs are exceptional. Also $-b h(x)\sin x=-b\chi(x)(1+\cos x)\le0$, and $|h(x)|\operatorname{dist}_{\mathbb T}(x,0)\le2$. Thus $\overline{hf}\le c\bar h+2L_a$. Inserting this bound in (4) and using $c\bar h-\bar h^2/2\le a^2/2$ gives
$$
 (2M_1+1+M_0^2)\,E\frac{n_{I_\delta}}{N}
 \ \ge\ d_a-\frac{M_1}{N^2}
      -\frac{M_0[2\pi^2(b+a)+\log2+1]}{4N}.                          \tag{5}
$$
The probability of an occupied collar is at least the expected fraction. Estimate (5) survives any mixture over $B$ in the stated norm ball. In particular it applies directly to the soft ring. The constant applies to this specified cut.

**U(1) twin.** The conjugation orbit is a point. The scalar score has Lipschitz constant at most $a$. The angle integration by parts reads $E(h'+hf)=0$. There is no pair sum and no trace-zero projection. The scalar density bound after (1) gives positive collar mass even beyond the small-$a$ range.

## All arc fillings at the Haar end of the soft kernel

**PROVED.** At $a=0$, for every $1\le b\le2$, the qualitative incompatibility holds for *every* fixed pair of cuts in row 1761, Eq. (13). In fact, if its two collars have occupancy probability $p_N\le e^{-\kappa N}$, there are $c>0$ and $N_0$ such that
$$
                  \operatorname{Var}K\le N^2 e^{-cN}p_N
                  \quad (N\ge N_0).                                    \tag{6}
$$
All constants in (6) may depend on the cuts, their width and the fixed $b$. In this case a Haar kernel bond makes the marginal exactly $q_b$.

**CITED.** The one-plaquette Gross–Witten density, in the convention $q_b=e^{bN\operatorname{Re}\operatorname{Tr}R}/Z$, is identified by row 1722, Theorem U1. Below we need the cost of one eigenvalue outside its support. An empirical measure alone does not give that cost. [Row 1722, §2.1](gap-largen-ps7-fable.md)

First take $U(N)$. Write $x=\sin(\theta/2)$ for $-\pi\le\theta\le\pi$, and $r=b^{-1/2}$. The candidate law $\sigma_b$ in $x$ has density $2b\sqrt{r^2-x^2}/\pi$ on $[-r,r]$. Define its potential
$$
 H_b(\theta)=b\cos\theta+2\int\log|e^{i\theta}-e^{i\phi}|\,d\sigma_b(\phi).
$$
Here and below $d\sigma_b(\phi)$ means the corresponding angular law. Averaging the logarithm at $\phi,-\phi$ uses
$|e^{i\theta}-e^{i\phi}|\,|e^{i\theta}-e^{-i\phi}|=4|x^2-y^2|$ with $y=\sin(\phi/2)$. Thus $H_b=b(1-2x^2)+2\log2+2\int\log|x-y|\,d\sigma_b(y)$. The Cauchy transform of the displayed semicircle is $2b(z-\sqrt{z^2-r^2})$, with the root asymptotic to $z$. Indeed its jump across the interval gives the stated density, and its value tends to zero at infinity. Taking the real boundary value in the derivative of the log potential gives a constant $\ell_b$ on the support and
$$
 H_b(\theta)=\ell_b-D_b(\theta),\qquad
 D_b(\theta)=4b\int_{r}^{\max(r,|\sin(\theta/2)|)}\sqrt{u^2-r^2}\,du.   \tag{7}
$$
Equivalently one may first integrate the analytic Cauchy transform off the interval and then take its continuous real boundary value. This avoids differentiating at an edge.

The empirical measure of the $U(N)$ law concentrates at $\sigma_b$. Each closed set of measures away from $\sigma_b$ costs at least $cN^2$ in the exponent for large $N$. To see this, maximise
$$
 b\int\cos\theta\,d\sigma+\iint\log|e^{i\theta}-e^{i\phi}|\,d\sigma d\sigma .
$$
The linear variation at $\sigma_b$ is nonpositive by (7). The quadratic term on a zero-mass signed difference is $-\sum_{k\ge1}|\widehat{\sigma-\sigma_b}(k)|^2/k$. Expand $\log|1-t e^{i\theta}|$, then let $t\uparrow1$. For $t\ge1/2$, $|1-t e^{i\theta}|^2\ge t|1-e^{i\theta}|^2$, which justifies the limit at finite log energy. The bounded density of $\sigma_b$ controls the mixed term. A measure whose log integral is minus infinity cannot maximise this functional. This proves uniqueness. Upper semicontinuity and compactness give a strict loss on the stated closed set. In the Weyl density, cap the logarithm below at $-M$, add the $N$ diagonal terms, and divide the log weight by $N^2$. The correction is $M/N$. Compactness followed by $M\uparrow\infty$ gives the requisite upper bound. For the matching normaliser lower bound, integrate against $N$ independent draws from $\sigma_b$ and apply Jensen after dividing by their density. The off-diagonal sum has $N(N-1)$ terms and the sampling entropy costs $O(N)$. The ordering constant for eigenangles cancels in probabilities.

Let $A$ be a closed arc of positive length. For hitting its interior and its closure the exponential rate, on scale $N$, is $-\min_A D_b$. We give the one-particle argument. Condition on the other $N-1$ labelled angles. The unnormalised density of the free angle is
$$
 w(\theta)=\exp\{Nb\cos\theta+2\sum_{j=2}^N\log|e^{i\theta}-e^{i\theta_j}|\}.
$$
For any fixed $\epsilon>0$, on a sufficiently small weak neighbourhood of $\sigma_b$ for the other angles,
$\sup_{\theta\in A}N^{-1}\log w(\theta)\le\max_A H_b+\epsilon$ for large $N$. Cap the log below as above. Its translates are an equicontinuous family at fixed cap. Removal of the cap in the integral against $\sigma_b$ is uniform in $\theta$ by the bounded density and integrability of the circle logarithm. The same upper bound on the whole circle is $\ell_b+\epsilon$.

For a lower integral bound choose a fixed interior subarc $L$. Jensen for normalised length on $L$ gives $N^{-1}\log\int_L w\,dm\ge \int_L H_b\,dm/m(L)-\epsilon$ in that neighbourhood for large $N$. The log kernel averaged on $L$ is continuous and bounded as a function of its other angle, by translation continuity in $L^1$. Choose $L$ first inside the support to lower-bound the denominator, then near a maximiser on $A$ to lower-bound the numerator. The probability that the other angles leave the required neighbourhood is $O(e^{-cN^2})$, since removal of one atom changes any bounded empirical average by $O(1/N)$. The probability for one label is a lower bound for a hit. A union over $N$ labels gives an upper bound. Sending $\epsilon$ to zero proves the rate.

The determinant condition preserves this rate. Let $Z(\alpha)$ be the integral of the weight of $e^{i\alpha/N}R$ over Haar $R\in SU(N)$. It is $2\pi$-periodic and $(\log Z)''\ge-b$. Indeed the second derivative of the log integrand is at least $-b$, and the variance term is positive. Integration from a maximum gives $\max Z/\min Z\le e^{b\pi^2/2}$. Haar $U(N)$ is obtained by also taking $\alpha$ uniform on $[0,2\pi]$, by determinant disintegration and translation invariance.

For fixed $\alpha$, write the same configuration with either of the two neighbouring central lifts in the other determinant fibre. Each lift rotates all eigenangles by at most $2\pi/N$. For any two bracketing phases $u,v$ separated by $2\pi$, the log weight $l(t)$ satisfies $l''\ge-b$. Thus $l(t)\le\max(l(u),l(v))+b\pi^2/2$ between them, by convexity of $l(t)+bt^2/2$. Integrate this estimate, bound a maximum of weights by their sum, and use Haar invariance under the centre. In either direction the hit probability on one fibre is at most $2e^{b\pi^2}$ times the hit probability on the other fibre for the arc enlarged by $2\pi/N$. This applies before averaging over $\alpha$. Shrink or enlarge the arc by a fixed positive width, pass to large $N$, then let that width decrease. Continuity of (7) gives the same rate for $SU(N)$.

For $b=1$ every fixed collar has rate zero. For $b>1$ an exponentially rare pair of collars lies strictly inside the complement of the single occupied arc. The support is then wholly on one side of the two cuts. Let $A$ be the closed arc on the empty side. The count differs from its value $0$ or $N$ only if $A$ is hit. The minimum of $D_b$ on $A$ occurs at a cut closest to the support. Its collar extends towards the support, where (7) is strictly smaller. Thus $\min_A D_b>\min_{\overline G}D_b$, with $G$ the union of the collars. The hit rates just proved and $\operatorname{Var}K\le N^2\Pr(A\text{ hit})$ give (6).

**U(1) twin.** At $a=0$ the density is $e^{b\cos\theta}/\int e^{b\cos\phi}dm(\phi)$ relative to $m$. Its one-particle potential is $b\cos\theta$ and the pair logarithm disappears. Both collars have positive mass at every fixed $b$. Varying a scalar inverse temperature would change the question.

## Fixed-width stability for other cuts

**PROVED.** For each fixed $\delta>0$ for which two disjoint radius-$\delta$ collars fit, there is an $a_\delta>0$ with the following property. Take $b\in[1,2]$ and $0\le a\le a_\delta$. For any two such cuts in row 1761, Eq. (13), either a collar is occupied with probability tending to one, or $\operatorname{Var}K\le N^2 e^{-c_\delta N}$ for large $N$. The choice of $a_\delta,c_\delta>0$ can be made uniform in $b$ and the two cut positions. Estimate (5) gives a width-independent range for the specific cut at $+1$.

Here is the stability argument. Write $S_b=\operatorname{supp}\sigma_b$. Work first on $U(N)$ in (1). Its density relative to $q_b$ is at most $e^{2aN^2}$. Fix a weak metric on probability measures, for example the bounded Lipschitz metric. For each fixed neighbourhood radius $u>0$, the cost per $N^2$ to leave the $u$-ball about $\sigma_b$ under $q_b$ has a positive lower bound on $b\in[1,2]$. Otherwise take a convergent subsequence of couplings. The log weight divided by $N^2$ changes by at most the coupling difference. The measures $\sigma_b$ vary continuously by their formula, and the strict variational loss proved above applies at the limiting coupling. Thus the same ball still has complement of probability $e^{-c(u)N^2}$ under every $\|B\|_{\rm op}\le a$ once $a$ is sufficiently small.

If a cut has distance at most $\delta/2$ from $S_b$, the collar of radius $3\delta/4$ about it contains positive $\sigma_b$-mass. For a uniform bound, integrate the tent function $(3\delta/4-\operatorname{dist}(\theta,\mathrm{cut}))_+$ and take its minimum on the compact set of these pairs of $b$ and cut. Its integral is continuous and strictly positive there. Choose $u$ small enough that the integral stays positive throughout the $u$-ball. The smaller collar is then hit except on an event of probability $e^{-cN^2}$.

Otherwise the support is all on one side. The other arc $A$ is at distance at least $\delta/2$ from $S_b$. Let $d$ be the minimum of $D_b(\theta)$ on all $(b,\theta)$ at distance at least $\delta/4$ from $S_b$, omitting this case if the set is empty. This minimum is positive by (7) and compactness. On the $u$-ball for the remaining angles the one-particle argument above bounds the probability of a hit by one label in the $\delta/4$ enlargement of $A$ by $e^{-Nd/2}$ for $q_b$, after decreasing $u$. This choice is uniform. The angular densities $\sigma_b$ are uniformly bounded, the capped log kernels form a compact family, and a single fixed interval about zero lies inside every $S_b$ for the normaliser lower bound.

For (1) condition also on the labelled eigenvectors. The extra $B$-weight for the free angle lies between $e^{-aN}$ and $e^{aN}$, up to an angle-independent factor. The conditional hit bound increases by at most $e^{2aN}$. Removing one angle from the full empirical law changes its weak distance by $O(1/N)$. First fix the neighbourhoods just described, then take $a_\delta<d/8$ where the dry-side case occurs, and take it small enough to preserve their bulk costs. A union bound now controls an outlier by $N e^{-Nd/4}+e^{-cN^2}$. The determinant-fibre comparison above uses only the bound on the second phase derivative. It applies with $b+a$ in place of $b$, both to hits and to misses using the $2\pi/N$ angular margin. This transfers both alternatives to $SU(N)$. Both estimates are uniform in $B$, so the ring mixture preserves them. The alternatives depend on the fixed cuts and $b$, not on the random exterior.

**U(1) twin.** The scalar conditional density charges each collar uniformly over $|B|\le a$ for every fixed width. It always has the occupied-collar alternative in the sense of positive probability. The speed-$N^2$ concentration and the probability tending to one refer to many eigenangles.

For fixed $b>1$, choose a closed neighbourhood of $-1$ strictly outside $S_b$. The same single-angle upper bound gives exponential suppression there for all sufficiently small positive $a$ depending on that neighbourhood. The centre-shift proof below then gives an exponentially small quotient for a smoothed sum of principal angles in this Wilson ring. One compensates the centre shift of the tested bond by the inverse centre shift of the solved kernel bond. The density ratios for the positive and negative moves have geometric mean at least $e^{-2\pi^2(b+a)}$. Thus a rank-uniform class-function Poincaré inequality of the kind used for the heat bridge already fails in this soft Wilson range. The ordinary arc conclusions above still hold with their stated cuts. For $U(1)$ the scalar derivative survives, as in the four-dimensional test below.

## Two hard-ring estimates

**PROVED — a hard-ring width bound.** Even without the small-$a$ hypothesis, (4) with $h(\theta)=\sin(2\theta)$ gives an unconditional restriction. For a conditional source of norm at most $K_0$, set $r_N=E\,\overline{\cos^2\theta}$. Then
$$
 1-2/N^2\le 3r_N+2K_0\sqrt{r_N}.                                      \tag{8}
$$
Indeed $D_h(x,y)=2\cos(x+y)+\cos(2x)+\cos(2y)$. Its contribution in (4) is at most $3\overline{\cos^2\theta}-1$. The absolute score covariance is at most $2K_0\sqrt{\overline{\cos^2\theta}}$, since $|f_j|\le K_0$ and $h^2\le4\cos^2\theta$. Jensen gives (8). In both Wilson rings one may take $K_0=2b$, at every stiffness, by retaining two fine bonds. In four dimensions $K_0=6b$ works on every background. Off the two radius-$\delta$ collars at $0,\pi$, $\cos^2\theta\le\cos^2\delta$. Thus their large-rank occupancy probability is bounded away from zero if
$$
       \cos\delta<(\sqrt{K_0^2+3}-K_0)/3,\qquad 0<\delta<\pi/2 .
$$
This excludes sufficiently wide collars throughout the hard window. It leaves narrow fixed collars open. The scalar twin has the stronger direct length bound after (1).

### A hard-ring estimate at scalar midpoints

**PROVED.** In the hard ring, let $D$ denote the unitary in $C=b(I+D)$ from (1). For each $\delta>0$ there are $\eta_\delta,c_\delta>0$, uniform in $1\le b\le2$, such that
$$
 \Pr(n_{I_\delta}=0)\ \le\
 \Pr\!\left(\inf_{\phi}\tau|D-e^{i\phi}I|>\eta_\delta\right)+e^{-c_\delta N^2}
$$
for all sufficiently large ranks. In fact the conditional miss probability on the complementary midpoint event is at most $e^{-c_\delta N^2}$.

To prove the conditional estimate, let $-\pi\le\phi\le\pi$, $\alpha=\phi/2$. The scalar source is $b(1+e^{i\phi})=s e^{i\alpha}$, with $s=2b\cos\alpha$. On $U(N)$ this rotates the one-plaquette law by $-\alpha$. For $s\ge1$ the limiting support has half-width $2\arcsin(1/\sqrt{s})$. The point $+1$ lies strictly inside, since
$$
 s\sin^2(\alpha/2)=b\cos\alpha(1-\cos\alpha)\le b/4\le1/2.
$$
For $0\le s\le1$ the equilibrium density relative to $m$ is $1+s\cos\theta$ before rotation. Row 1722, Theorem U1, gives this density. Substitution of its sole nonconstant cosine coefficient into the log energy gives the same result. These measures match at $s=1$. Every fixed neighbourhood of $+1$ therefore has positive mass uniformly in the compact set of $b,\phi$. The weak concentration proof following (7) now gives a uniform $e^{-cN^2}$ cost to miss the collar of half the specified width. Replacing the scalar midpoint by $D$ changes the log weight by at most $bN^2\tau|D-e^{i\phi}I|$ everywhere. Choose $\eta_\delta$ smaller than the bulk cost divided by $8$. The determinant-fibre comparison transfers the upper bound to $SU(N)$ on $I_\delta$. This calculation uses $D$ before the tested bond is sampled. It gives no lower bound for the probability of the midpoint event itself.

**U(1) twin.** Each midpoint is a scalar and the rotation identity is exact for its one angle. Its density is bounded below on every fixed collar. The many-angle concentration rate has no scalar counterpart.

## A four-dimensional upper tail from reflection positivity

**PROVED — source comparison.** Omit the Wilson factor of $p$ and call the resulting positive measure on $R=U_p$ $\omega$. It need not be normalised. Suppose
$$
 T_{jk}=\int R^{\otimes j}\otimes\overline R^{\otimes k}\,d\omega(R)
                        \quad\text{is positive semidefinite for every }j,k. \tag{9}
$$
It suffices that the conjugacy average of $\omega$ has this property for spectral tests. For any complex matrix $A$ with $\|A\|_{\rm op}\le b$,
$$
 \left|\int e^{N\operatorname{Re}\operatorname{Tr}(AR)}\,d\omega\right|
          \le \int e^{Nb\operatorname{Re}\operatorname{Tr}R}\,d\omega .     \tag{10}
$$
Use $\omega$ after conjugacy averaging if that is the measure in (9). To see (10), expand the two exponentials from the real part into powers $j,k$. The integral of the tensor term is
$\operatorname{Tr}[(A^{\otimes j}\otimes\overline A^{\otimes k})T_{jk}]$. Positivity bounds its modulus by $b^{j+k}\operatorname{Tr}T_{jk}$. The latter are the terms for $bI$, with the same nonnegative factorial coefficients. Absolute convergence holds at each finite $N$.

Take $A=b(I-2ww^*)$ for a fixed unit vector $w$. Restoring the Wilson factor on $p$, (10) gives $E e^{-2bN\operatorname{Re}(w^*Rw)}\le1$. In the conjugacy-averaged version this is an estimate for a uniform independent $w$ after integration. Let $B_\delta$ be the event of an eigenangle within $\delta$ of $\pi$. On that event a uniform $w$ puts squared overlap at least $1-s^2$ on a chosen such eigenvector with probability $s^{2N-2}$, $0<s<1$. Normalising independent complex Gaussians gives this probability by integrating one exponential variable against the sum of the other $N-1$. On that cap, $-\operatorname{Re}(w^*Rw)\ge(1-s^2)\cos\delta-s^2$. Thus
$$
 \Pr(B_\delta)\le s^2\exp\{-2N[b((1-s^2)\cos\delta-s^2)-\log(1/s)]\}.    \tag{11}
$$
The cap estimate is row 1764, Lemma TAIL. Here (10) supplies its exponential moment *after all exterior fine links are integrated*. The usual loss of five staple norms is absent.

For example take $\lambda=1$, so $b=2$, $s^2=1/8$, and $\delta=1/4$. Then the bracket is at least $2[(7/8)(31/32)-1/8]-\frac12\log8>1/4$ by $\cos(1/4)\ge31/32$ and $\log8<9/4$. Hence $\Pr(B_{1/4})\le e^{-N/2}/8$. More generally (11) has a strictly positive rate for some fixed $\delta>0$ whenever $b-\frac12-\frac12\log(4b)>0$. This is an upper bound on a *single* dry collar.

**U(1) twin.** Condition (9) says the Fourier coefficients of the deleted-face law are nonnegative. The same power series proves (10) for $|A|\le b$. The sphere has one complex coordinate. The cap probability is one and the exponential moment has parameter $2b$, independent of rank. Thus the group calculation has a finite scalar version but produces no rank limit for $U(1)$.

### A centre-frustrated background on the side-two block lattice

**PROVED.** Take $L=2$, even rank and cubic fine side $D$ divisible by four. At coarse vertices $x\in(2\mathbb Z)^4$, set
$$
 V_4(x)=(-I)^{x_3/2},\qquad V_1=V_2=V_3=I.
$$
Every coarse $34$ plaquette has holonomy $-I$. Take the fine $12$ plaquette $p$ based at zero. It lies in the same four-dimensional cell as such a face and is transverse to it. For any fixed soft stiffness, or on the hard fibre,
$$
 \limsup_{\substack{D\to\infty\\4\mid D}} E_{\mu_{V,D}} O(U_p)\le1,
 \qquad
 O(R)=\int_{\|w\|=1}\exp[-2bN\operatorname{Re}(w^*Rw)]\,dw .             \tag{12}
$$
This limit is taken at each fixed even $N$. Consequently at $b=2$, all sufficiently large cubic sides $D\ge D_0(N,a)$ divisible by four satisfy
$$
                 \nu_{V,p}(B_{1/4})\le \tfrac14 e^{-N/2}.                \tag{13}
$$
The threshold on $D$ matters. A coordinate swap on a cubic torus has a nonseparating fixed diagonal. The double cover below supplies two separating mirrors.

Use the diagonal split torus with periods $D(e_1+e_2),D(e_1-e_2),De_3,De_4$. This is a double cover of the fine cube torus. Mark every $12$ plaquette based at $4\mathbb Z^4$. A marked plaquette with base height $k=x_1-x_2$ is bisected by the reflection
$(x_1,x_2)\mapsto(x_2+k,x_1-k)$. It preserves $V$ and the marked set. The two fixed planes have heights $k,k+D$. All coarse links lie in closed halves. A coarse edge changes height by at most two between even heights, and both planes have even height. Boundary coarse terms give positive weights. The other coarse terms are paired by reflection.

For $0\le t\le1/2$ multiply every marked Wilson factor $w_0(R)=e^{Nb\operatorname{Re}\operatorname{Tr}R}$ by $1+t(O(R)-1)$. The resulting central crossing kernel at $R=G H^*$ has a positive Gram expansion. In tensor degree $(j,k')$, the matrix multiplying the feature $\pi(G)\pi(H)^*$, $\pi(R)=R^{\otimes j}\otimes\bar R^{\otimes k'}$, is
$$
 (1-t)I+t\int (I-2ww^*)^{\otimes j}\otimes\overline{(I-2ww^*)}^{\otimes k'}\,dw .
$$
The integrand is a Hermitian contraction, so this matrix is positive semidefinite. Unmarked Wilson factors have the same expansion with the identity matrix. Reflection reverses the two paths of each crossing plaquette, so these are Gram kernels on the two halves. This uses the split-torus construction of Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, at the rank and block geometry specified here. [Outline, lines 2773–2809 and 2810–2833](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2773-L2833)

Delete one marked factor. For any irreducible unitary representation $\pi$, insert $\chi_\pi(R)$ across the same mirror. It is a Gram kernel since $\operatorname{Tr}(\pi(G)\pi(H)^*)$ is a matrix inner product. Every other factor either lies on the boundary, comes with an identical reflected half, or has the positive expansion above. Conditional on boundary links, integration over the halves gives a sum of squared norms. Absolute convergence of the finite products justifies integration. Thus $\int\chi_\pi\,d\omega_t\ge0$ for the deleted-face measure. Global conjugation fixes the central background, so $\omega_t$ is central. On each irreducible summand its matrix integral is the corresponding character integral divided by the dimension, times the identity. This proves (9). In particular $\int w_0(O-1)\,d\omega_t\le0$ by (10). The derivative of the deformed partition function is a sum of exactly these integrals, one for each mark. Hence $Z_{\rm split}(t)\le Z_{\rm split}(0)$.

For the hard law, first prove this inequality at finite $a$. The straight coarse paths use disjoint sets of edges. Replace the last Haar coordinate on each path by its product. Haar invariance gives independent Haar reference coordinates in these variables. The normalised soft weight of each product tends to a point mass at $V_c$ because the trace action has a strict loss outside each neighbourhood of its unique maximum. Integration of the other continuous factors gives the claimed finite-volume hard inequality.

To transfer it to cubes, label the two sheets by two $D^4$ boxes. Regluing at coordinate seams recovers two separate cube tori. The number of factors that can change is at most $C D^3$ because each changed factor has bounded range and touches a seam. At fixed $N,b,a$ the soft log weights are uniformly bounded for $0\le t\le1/2$. In the hard case eliminate each last path edge first. Its formula uses the other edge on the same coarse path and $V_c$, so the remaining independent variables still have product Haar law and the plaquette factors have bounded range. The background agrees under translation by $D$. In both cases, comparison of the positive integrands gives
$$
 |\log Z_{\rm split}(t)-2\log Z_{\rm cube}(t)|\le C_{N,b,a}D^3.           \tag{14}
$$
There are $(D/4)^4$ marks on a cube and translations by four act transitively on them. Apply Jensen to the cube partition ratio at zero tilt. Equations (14) and the split inequality give
$$
 E_{\mu_{V,D}}\log(1+t(O(U_p)-1))\le C'_{N,b,a}/D .
$$
For $x=O-1\ge-1$, $\log(1+tx)\ge tx-2t^2x^2$ in this range. Also $O\le e^{2bN}$. Take $D\to\infty$ and then $t\downarrow0$ at fixed $N$. This proves (12). For sufficiently large cubes the moment is at most two. The cap proof of (11) therefore gives (13). More generally it gives an exponential bound whenever the bracket in (11) is positive.

**U(1) twin.** Use the same signs for $V$. The $34$ flux is exactly $-1$, and reflection still fixes the background. The crossing coefficient multiplier becomes $(1-t)+t(-1)^{j+k'}\ge0$. The same double cover and pressure argument yield $E e^{-2b\cos\theta_p}\le1$ in the stated limit. The absence of a rank parameter prevents an exponential-in-rank tail.

### A one-plaquette test with exponentially small quotient

**PROVED.** At the background, plaquette, coupling and volumes in (13), one smooth two-transition test of the form $F=\operatorname{Tr}g(U_p)$ gives a quotient at most $C e^{-N/2}$ for all sufficiently large even ranks. Here the small cost comes from the trace-zero tangent space and *one* empty collar. It does not require the ordinary upper-half count to fluctuate between two occupied arcs.

Take $g'$ equal to a constant $u>0$ off $B_{1/8}$, now denoting the angle interval at $\pi$. Taper the positive derivative smoothly to zero inside that interval. Give it one disjoint negative part there. Normalise the positive and negative integrals in angular length to $1,-1$, leaving two open flat intervals between their supports. The periodic primitive has two plateaus of height difference one. Its rising transition spans the populated part of the circle. This is an admissible $g$ in row 1746, Lemma MC. On a configuration missing the short collar, its trace is a constant plus $u$ times the sum of the principal angles. In the metric $-N\operatorname{Tr}$ its squared group gradient is $\tau(g'(R)^2)-\tau(g'(R))^2$, by projection onto traceless tangent matrices. It vanishes when every derivative equals $u$. The unprojected upper bound printed in MC would lose this cancellation. On the complement its full fine-field squared gradient is at most $4\|g'\|_\infty^2$, from the four distinct links of $p$. Restriction to the hard fibre only decreases that norm.

For the variance use the centre shift of row 1764, §2, on a free edge of $p$, oriented to send $U_p$ to $e^{2\pi i/N}U_p$ up to conjugation. Both shifts preserve the coarse terms and the reference measure. The geometric mean of their two density ratios is at least $e^{-12\pi^2 b}$ because six Wilson faces change and $N^2(1-\cos(2\pi/N))\le2\pi^2$. If $2\pi/N<1/8$ and the initial angles miss $B_{1/4}$, the two shifted values of $F$ are $F\pm d$, where $d=2\pi u$. Set $q=\Pr(|F-EF|\ge d/2)$. Both shifts of a good configuration in the central band $|F-EF|<d/2$ leave that band. Integrating their density ratios and using the arithmetic–geometric mean gives $q\ge e^{-12\pi^2 b}(\Pr(B_{1/4}^c)-q)$. Consequently
$$
 \operatorname{Var}F\ge\frac{d^2\Pr(B_{1/4}^c)}{4(1+e^{12\pi^2 b})},
 \qquad E|\nabla F|^2\le4\|g'\|_\infty^2\Pr(B_{1/8}).
$$
Equation (13) proves the assertion, including for the hard fibre. The construction reuses row 1764's winding mechanism. The new input is the collar probability at an active background. [Row 1764, Lemma WIND-GEN and Theorem 3](gap-largen-fgtyp-neon.md)

**U(1) twin.** On the populated angular interval the scalar derivative is $u$. Its full squared gradient includes $u^2$ along the free edge. The trace-zero projection which cancels this term for $SU(N)$ is absent. A scalar phase can move continuously through the same interval.

### Fixed cubic volumes

**PROVED.** With $a=0$, (9) and hence (11) hold on every even cubic fine torus of side at least four, at any $p$. This includes a tile of the frustrated coarse face, because the kernel at $a=0$ ignores $V$. Bisect $p$ by a coordinate link mirror. The opposite mirror is also a link mirror on an even torus. Split every crossing edge into a product $g_+(g_-)^*$ of two independent Haar half-edges. This gives the original Haar law on the products. Every crossing Wilson face is a Gram kernel between its two half paths, after a cyclic change of basepoint. Inserting an irreducible character on the deleted face gives the square argument used above. The fine-field winding test therefore gives the stated exponential quotient on each such fixed cube.

There is also a fixed-volume example with an *active* kernel at block side three. Take fine side 12, use $V_4(x)=(-I)^{x_3/3}$ on coarse vertices, and use the identity on the other coarse links. Take a fine $12$ plaquette with its direction-1 edge from $x_1=1$ to 2 in the cell based at zero. It is transverse to the frustrated $34$ face. Reflection about $x_1=3/2$ has its second mirror at $15/2$. The coarse lattice and $V$ are invariant. Every coarse path that crosses a mirror is in direction 1, has $V_1=I$, and splits into two reflected half paths. Its soft kernel is another positive Gram kernel. The remaining coarse factors pair across the mirror. The preceding finite-cube proof gives (11) and the exponential one-loop quotient for all soft stiffnesses. The fixed-volume hard limit follows by the same product-coordinate argument. Equations (12)–(13) give the side-two example with its volume quantifier.

**U(1) twin.** Both link mirrors and all the half-link integrals work for phases. The scalar tail and the scalar test energy have the same bounds stated after (11) and (13).

## A bound on the four-dimensional plaquette marginal

**PROVED.** Write $\rho_{V,p}(I)=E_{\mu_V}\tau(1_I(U_p))$ for the mean spectral measure of the matrix marginal $\nu_{V,p}$. For $N\ge3$, every Borel set $I$ of the circle satisfies
$$
 \rho_{V,p}(I)\ \ge\ \tfrac13 e^{-36bN}\,m(I),
 \qquad m(d\theta)=d\theta/(2\pi).                                     \tag{15}
$$
This holds on the full fine torus at every $V$, including centre-frustrated $V$, with a soft or hard kernel. It has no volume or stiffness loss. The same proof gives $\frac13 e^{-12bN}m(I)$ for the hard Wilson ring. For the soft ring it gives $\frac13 e^{-6(b+\min(a,b))N}m(I)$ because one may solve for either a kernel bond or another fine bond.

The elementary fact behind (15) concerns a change on three colour directions. Fix any unitary $R$, a three-dimensional complex subspace with projection $P$, and an independent Haar $S\in SU(3)$ acting on that subspace. Set $R_S=(S\oplus I)R$. Then, as measures,
$$
 \int\operatorname{Tr}\big(P\,1_I(R_S)\big)\,dS \ \ge\ m(I).             \tag{16}
$$
This bound is uniform even when $R$ has a multiple eigenvalue. To prove it, decompose $R=(R_{ij})$ on $P\oplus P^\perp$. For $|z|<1$ set
$$
 B(z)=zR_{11}+z^2R_{12}(I-zR_{22})^{-1}R_{21}.
$$
If $y=z(I-zR_{22})^{-1}R_{21}x$, then $zR(x,y)=(B(z)x,y)$. Taking norms gives $\|B(z)\|_{\rm op}\le|z|$. Block elimination gives
$$
 P(I-zR_S)^{-1}|_P=(I-SB(z))^{-1}.
$$
For any complex $3\times3$ matrix $T$, the holomorphic polynomial $\int\operatorname{Tr}((ST)^j)dS$, $j>0$, vanishes unless $j=3$, when it equals $\det T$. Left multiplication of $T$ by $SU(3)$ preserves the polynomial by Haar invariance. For each traceless skew-Hermitian $X$, continue the invariance along $e^{zX}$ in complex $z$. Polar decomposition then extends it to $SL(3,\mathbb C)$. For invertible $T$, write $T$ as a cube root of its determinant times a determinant-one matrix. It remains to find $\int\operatorname{Tr} S^j\,dS$. In the squared Weyl determinant, exponents at each angle are differences of two permutations of $0,1,2$. Adding $j$ to the first exponent leaves a torus integral only when all three exponents equal $j/3$. The other two differences must be $j/3$ and the first difference $-2j/3$. This forces $j=3$. The exponent lists then differ by the cycle $0\mapsto1\mapsto2\mapsto0$, with positive sign. Two of the six terms survive per chosen angle. Summing three angles with the Weyl factor $1/6$ gives one. Continuity handles singular $T$.

It follows that the averaged compressed trace of $2(I-zR_S)^{-1}-I$ is $3+2\det B(z)$. Its real part is at least one. This real part is the Poisson integral of the averaged spectral measure in (16), with a possible reflection of the angular variable. Let $|z|\uparrow1$ against each nonnegative continuous circle function. The Poisson kernels approximate the identity. This proves (16), and the measure inequality extends to Borel sets.

Apply (16) in the conditional measure (1). Multiplication by $S\oplus I$ preserves Haar measure. It changes the log weight by at most $6N\|C\|_{\rm op}$, since the trace norm of $(S-I)\oplus0$ is at most six. For a fixed subspace, change variables for each $S$, then average (16). This gives $E_{P_C}\operatorname{Tr}(P\,1_I(R))\ge e^{-6N\|C\|_{\rm op}}m(I)$. Average also over the subspace with its invariant law. Its mean projection is $3I_N/N$. Thus $E_{P_C}\tau(1_I(R))\ge e^{-6N\|C\|_{\rm op}}m(I)/3$. In four dimensions (1) gives $\|C\|_{\rm op}\le6b$, so integration over the remaining edges proves (15).

**U(1) twin.** On one colour use a uniform phase $s\in U(1)$. For every fixed $R$, $\int 1_I(sR)\,ds=m(I)$. Changing this phase costs at most $2|C|$ in the scalar Wilson log weight. This recovers the bound after (1). The determinant-one constraint at rank $N$ is the reason for the three-colour integral in (16).

## What a filling test can cost on the full torus

**PROVED.** There is also a bound for the Rayleigh quotient itself. It uses the *three smallest* singular values of the conditional matrix $C$ in (1). Write their sum as $s_3(C)$. Take a smooth real filling function $g$ with two plateaus of height difference one. It rises monotonically across one transition arc and falls monotonically across a disjoint transition arc. This includes smooth versions of row 1761's interpolation for any two cuts. For $N>12$ and $F=\operatorname{Tr}g(U_p)$ with positive variance,
$$
 \frac{E_{\mu_V}|\nabla F|^2}{\operatorname{Var}_{\mu_V}F}
 \ \ge\ \frac{1/2-6/N}{\pi^2 N^3}\,
             E_{\mu_V}\exp[-2N s_3(C)].                                \tag{17}
$$
Here $C$ is read from the other edges, before the free edge is sampled. Formula (17) is uniform in the cut locations and transition widths. It also holds for the conditional single-matrix Rayleigh quotient in group metric $-N\operatorname{Tr}$, with its corresponding mixture over exteriors when a free Haar coordinate gives the matrix.

For the proof, choose $P$ on three right singular directions of $C$ with the smallest singular values. This choice uses only the fixed exterior. A measurable choice at ties follows by projecting the coordinate vectors into each eigenspace and applying Gram–Schmidt in order. The weight change under $R\mapsto R_S$ is at most $2Ns_3(C)$, since $\|CP\|_*=s_3(C)$ and $\|S-I\|_{\rm op}\le2$. The same comparison already gives the additional marginal bound $E_{P_C}\tau(1_I(R))\ge m(I)e^{-2Ns_3(C)}/N$ from (16).

Put $h=g'$ and $T(R)=\tau(h(R)^2)-\tau(h(R))^2$. This is the squared gradient along $e$ of the unnormalised trace. Indeed differentiation pairs $h(R)$ with a traceless Hermitian matrix, and the metric contributes $1/N$ to the squared dual norm. Multiplication, inversion and conjugation on the link are isometries. On the hard fibre the unconstrained edge is still a full tangent factor. The total gradient is therefore at least this large in squared norm.

For each initial $R$, select a transition arc $I$ that contains at most half its eigenangles. Multiplication by $S\oplus I_{P^\perp}$ changes the count on any arc by at most six. To check this, choose a Cayley pole outside the arc and off both spectra. The two Hermitian Cayley transforms differ by rank at most three, from the resolvent identity. Each of the two endpoint half-line counts changes by at most three, by the min-max principle on the kernel of their difference. Endpoints follow by a one-sided limit. Thus at least the fraction $1/2-6/N$ of the new angles lies outside the selected arc. On those angles $h$ has opposite sign to its sign in $I$, or is zero. The identity $T=(2N^2)^{-1}\sum_{ij}(h_i-h_j)^2$ now gives
$$
 T(R_S)\ \ge\ (1/2-6/N)\,\operatorname{Tr}\big(P\,1_I(R_S)h(R_S)^2\big)/N.
$$
Use (16) with the nonnegative function $1_I h^2$, keeping this initial $R$ fixed. Cauchy–Schwarz gives $\int_I h^2\,dm\ge1/(4\pi^2)$, since $|\int_I h\,d\theta|=1$ and the arc length is at most $2\pi$. The log-weight comparison gives $E_{P_C}T(R)\ge e^{-2Ns_3(C)}E_{P_C}\int T(R_S)dS$. Finally $\operatorname{Var}F\le N^2/4$ because $F$ has range of length at most $N$. This proves (17).

For the four-dimensional law $s_3(C)\le18b$. Thus a two-transition filling test cannot give a quotient smaller than the right side of (17) with $e^{-36bN}$ in place of the expectation. There is a sharper consequence. If for every fixed $\eta>0$ the event $s_3(C)\le\eta$ has probability $e^{-o(N)}$ or larger, (17) precludes a quotient $O(e^{-\kappa N})$ for **every** $\kappa>0$. Insert $e^{-2N\eta}\Pr(s_3(C)\le\eta)$, take the exponential rate and then send $\eta$ to zero. In the hard ring the same condition reads as a statement about the three singular values nearest zero of $b(I+D)$. This condition concerns the exterior before resampling. A large norm on the other colour directions is compatible with this condition.

**U(1) twin.** Along a free edge the scalar energy is $E|g'|^2$. Equation (1) bounds it below by $e^{-2|C|}\int|g'|^2dm$. The variance is at most $1/4$. With fixed coupling this gives a positive lower bound for every such filling quotient on the full scalar block, uniformly in the exterior. There are no three colour directions or subtracted trace in this case.

## A plaquette on the frustrated coarse face

**PROVED — why a uniform exterior argument stops in four dimensions.** On a side-two block take $p$ on the frustrated coarse face itself. Relabel its plane as $12$, and let $p$ be the corner fine face based at zero. Orient its free edge along direction 1 at $e_2$. In each of the five other faces at this edge, the opposite parallel link occurs in its own staple alone. The opposite link of the other planar face can be chosen freely, even on a coarse line, by adjusting its second half to keep its prescribed product. That second half lies outside the star. The four opposite transverse links are off coarse lines. On a fine torus of side at least eight all these links are distinct. Fix the other star variables first, including the return path of $p$. The five choices now realise arbitrary $D_1,\ldots,D_5$ in (1) at the same fixed $V$. All remaining coarse products can be set on their disjoint lines.

For $4\mid N$ choose $D_1=-I$ and $D_2,\ldots,D_5=iI$. Also consider the conjugate choice. The two conditional laws are rotations of $q_{4b}$ by $-i$ and $+i$. The outlier proof of (7) applies to every coefficient at least one. At coefficient $4b$ its support has half-width $2\arcsin(1/\sqrt{4b})\le\pi/3$. With any fixed collar width less than $\pi/6$, both real-axis collars are exponentially empty under each law. With exponentially high probability the upper filling is zero in one law and $N$ in the other. Their *chosen* equal mixture has order-$N^2$ filling variance. Another allowed choice gives $C=0$ (take three of the five $D_j=-I$ and two $+I$). Then (16) with Haar measure gives positive mass in both collars. These are conditional laws at explicit exterior fields. An arbitrary mixture of them cannot stand in for the exterior probabilities under $\mu_V$. For $U(1)$ the same staple choices give two rotated scalar von Mises laws or Haar measure. Their fixed-width tails are positive at fixed $b$.

### A plaquette on the frustrated face at large block side

**PROVED.** Let the coarse torus have four sites in each direction. Let the block side be an integer $L\ge2$ and the fine side be $4L$. At coarse vertices set $V_2(x)=(-I)^{x_1/L}$ and $V_1=V_3=V_4=I$. Each coarse $12$ face has flux $-I$. Take $b=2$. On **each specified coarse $12$ face**, some fine tile $p$ satisfies
$$
             \nu_{V,p}(B_{1/4})\le \tfrac14 e^{-N/2}.
$$
This holds for every even $N$ if $L^2\ge128H_N e^{4bN}$, where $H_N=6(2bN^2+2bN+\log2)$. It is uniform in the soft stiffness and includes the hard law. The tile may depend on $N,L$ and the kernel. In fact the same bound holds for the *mean* over the $L^2$ fine tiles of a prescribed face. At a tile that meets the bound the winding test gives the exponential Rayleigh upper bound above. This puts the tested tile on the frustrated face itself at the price of a block side that grows with rank.

Mark all fine $12$ plaquettes at $x_3,x_4=0\bmod L$. These tile the coarse $12$ faces. First use the pure Wilson law, with no coarse kernel. Multiply every marked action weight by $1+t(O-1)$, $0<t\le1/2$, as in the proof of (12). A coordinate link mirror through any mark preserves the whole mark set. Its opposite plane is also a link mirror. Splitting the crossing links into two independent Haar half-links gives the positive crossing kernels from the tensor expansion above. Deleting one marked weight and inserting a character on its plaquette therefore gives (9), including in the presence of every other tilted weight. Differentiation of the partition function at each $t$ gives $Z_{\rm pure}(t)\le Z_{\rm pure}(0)$ on this finite cube.

Write $Y_c$ for the fine link product on a straight coarse path. Use the disjoint path coordinates from the proof of (14). In the pure reference measure these coordinates are independent Haar. In the soft reference measure each has its normalised kernel density around $V_c$. In the hard reference measure it equals $V_c$. Changing one $Y_c$ with the other coordinates fixed changes just the last fine link of its path. It affects at most six fine plaquette factors. The range of the log Wilson weight of a face has length $2bN^2$. The marked multiplier is between $1/2$ and $e^{2bN}$. Hence replacing all $n_c=4\cdot4^4$ product coordinates changes the log fine integrand by at most $H_N n_c$, uniformly in their values. Couple either reference to the pure reference with the other Haar coordinates identical. Comparing the numerator and denominator separately gives
$$
        Z_V(t)/Z_V(0)\le e^{2H_N n_c} Z_{\rm pure}(t)/Z_{\rm pure}(0)
                       \le e^{2H_N n_c}.
$$
There are $4^4 L^2$ marks. Coarse translations preserve the law of their spectra at each given fine offset. In direction 1 a translation through $L$ flips every $V_2$. The coarse gauge transformation $g_x=(-I)^{x_2/L}$ restores them and leaves $V_1,V_3,V_4$ fixed. It is periodic and extends to fine vertices. The other coarse translations preserve $V$ directly. Write an overbar for the mean over the offsets on one prescribed coarse face. Jensen applied to the partition ratio gives $\overline{E\log(1+t(O-1))}\le8H_N/L^2$. Using $\log(1+y)\ge y-2y^2$ for $y\ge-1/2$ now yields
$$
        \overline{E O}\ \le\ 1+\frac{8H_N}{t L^2}+2t e^{4bN}.          \tag{18}
$$
Take $t=e^{-4bN}/8$. The stated lower bound on $L$ makes the right side at most $7/4$. Apply the cap estimate (11) with this mean moment in place of one. At $b=2$ it gives the asserted mean bound. At least one tile attains it. Each tile has an edge off all coarse lines, so the centre-shift variance proof applies to that same tile.

**PROVED — a fixed side with rank-dependent soft stiffness.** Fix a cube with an even number of coarse sites per direction, at least two. Let $n_c$ be the number of coarse links. For $b=2$, any $V$ and $0<a\le1/(8\sqrt{n_cN})$, every fine tile satisfies $\nu_{V,p}(B_{1/4})\le e^{-N/4}/8$. This includes each tile of a frustrated side-two face. The winding test gives an exponentially small quotient there. Here the soft stiffness tends to zero with rank.

To see this, condition the pure law on any gauge-invariant event $A$ of positive probability. Divide the coarse links into eight matchings by direction and parity of their base coordinate in that direction. The links within each matching have disjoint endpoints. Independent gauge rotations at their base vertices act as separate left translations on their transporters $Y_c$. Thus within each matching the $Y_c$ have product Haar law, also after conditioning on $A$. For Haar $U\in SU(N)$ put $M(h)=E e^{h\operatorname{Re}\operatorname{Tr}U}$. For $|h|\le N/4$, the log weight has Hessian norm at most $|h|$ in the Hilbert–Schmidt metric. This follows by differentiating $Ue^{tX}$ twice and using $\|X^2\|_*=\|X\|_2^2$. The Ricci and Bochner calculation preceding (2) bounds the variance of $\operatorname{Re}\operatorname{Tr}U$ under this tilt by four, since its squared gradient is at most $N$. Hence $(\log M)''\le4$. Its value and slope at zero are zero for $\log M$, so $\log M(h)\le2h^2$.

Put $T_c=\operatorname{Re}\operatorname{Tr}(V_c^*Y_c)$. Hölder across the eight matchings gives $E_{\rm pure}[\exp(aN\sum_c T_c)\mid A]\le M(8aN)^{n_c/8}\le\exp(16n_c a^2 N^2)$. The allowed $a$ has $8aN\le N/4$, since $n_cN\ge16$. The unconditional normaliser is at least one by Jensen and the zero Haar mean of each $T_c$. Take $A=B_{1/4}$ for the chosen tile, use the fixed-cube pure estimate (11), and insert $16n_c a^2 N^2\le N/4$. This proves the bound.

**U(1) twin.** The coarse signs, the gauge transformation, the independent product coordinates and the pure link mirrors all work for phases. Equation (18) holds with $O=e^{-2b\cos\theta}$ and with $N$ replaced by one in its constants. The matching argument still gives independent uniform phases. Their moment satisfies $M(h)=\sum_{k\ge0}(h^2/4)^k/(k!)^2\le e^{h^2/4}$ by integrating the exponential series. At fixed $b$ the conditional phase density after (1) gives positive mass to a fixed collar on every tile. The scalar gradient of the winding test is nonzero on its rising transition.

## Limits of the ring and face estimates

**PROVED — a sign obstruction in the Wilson ring.** In fact the ring fails (9) in the fundamental representation. Let $u_s=E_{q_s}\operatorname{Re}\tau(R)$. Conjugation and inversion give $E_{q_s}R=u_sI$. At $s=0$ this mean vanishes by Haar invariance. Differentiation gives $u_s'=N^2\operatorname{Var}_{q_s}(\operatorname{Re}\tau R)>0$ because the density is strictly positive and the trace varies. In the hard ring with the tested weight deleted, $R$ is minus the inverse of a product of three independent $q_b$ matrices. Thus its mean is $-u_b^3 I$. In the soft ring four independent $q_a$ factors enter that product as well. The mean is $-u_b^3u_a^4 I$, strictly negative for every $a>0$. This rules out (9) itself for both interacting ring laws. It does not decide the filling variance. For $U(1)$ the first Fourier coefficient of the deleted-bond law is the same negative product of scalar means.

**ARGUED — remaining estimates.** The heat-bridge proof needs a log-concave Gaussian factor in ordered angles. For the hard ring the Wilson log factor $bN\sum\cos\theta_j$ has both curvature signs, and this argument supplies no variance bound for its convolution. The orbital curvature used in (2) also loses its positive lower bound when the retained second bond has strength $b\ge1$. A different possible input is the law of the midpoint $D$ in $b(I+D)$. Three directions near $-1$ there with subexponential probability would suffice by (17) to exclude an exponentially small filling quotient. Neither the twist nor (8) gives that probability. For the plaquette *on* the frustrated face, diagonal reflection through its coarse square interchanges the two coarse paths with common endpoints. Identical prescribed paths under that reflection would give coarse holonomy $I$. The proof of (12) uses the transverse orientation explicitly. Estimate (18) instead uses many tiles on the frustrated face and loses its force at fixed $L$. Even for the transverse orientation, (9) alone cannot settle $b=1$. Haar deleted-face measure satisfies (9), while (7) gives rate zero in every fixed collar for $q_1$. The unrestricted exterior in (1) and the examples above explain why simply discarding the other five staples also fails.

## Ladder update

**LANGEVIN, LV5f.** These are author hand proofs. An integer enumeration checked the double-cover mirrors and coarse paths at sides $4,8,12,16$ as a guide. There has been no independent check or Lean verification. The coarse probability of backgrounds with a small quotient and the gap on the calibrated trajectory remain open. This row grants no scientific status.

- **PROVED, Wilson ring.** At $a=0$ rare fixed collars force the ordinary filling variance to vanish for every pair of cuts. There is a positive interval of soft stiffness for every fixed collar width. For the upper-half filling, (5) excludes rare crossings for $0\le a\le1/13$ throughout $1\le\lambda\le2$. The narrow-collar hard case and the general positive soft stiffness remain open.
- **PROVED, four dimensions.** At $\lambda=1$ an active side-two centre-frustrated background admits a transverse one-plaquette test with $\gamma(V)\le C e^{-N/2}$ on sufficiently large cubes at each even rank. A side-three example holds on a fixed cube. On each specified frustrated face, (18) gives a tile with the same quotient when $L$ grows at the stated rate, uniformly through the hard limit. At fixed side two the directly frustrated tiles are also controlled when the soft stiffness is $O(N^{-1/2})$ with the displayed coefficient. All these tests detect determinant winding. The ordinary two-dry-collar filling on the frustrated face at fixed side two and fixed positive stiffness is open.
- **U(1).** The scalar free edge has positive density in each fixed collar. The scalar gradient retains its constant component. Neither the ring obstructions nor the four-dimensional winding quotient yields an exponential-in-rank effect for one phase.

RESULT: PARTIAL. The Wilson filling incompatibility holds in the soft ranges above. The general soft ring and the hard ring remain open. At lambda one, an actual centre-frustrated four-dimensional law has an exponentially small one-plaquette winding quotient, with the plaquette and volume conditions given above.

# QC41. A quadratic curl estimate and the local spectrum below the previous chart range

17 December 2026 UTC. Lead41, limits41 and curlcheck41, OpenAI GPT-6.3 Astra at max. Working argument, no independent or formal verification. Conditional on [TB41](tree41.md), [AF41](averagedframe41.md), [AF41+](frameplus41.md), [AF41R](frameradius41.md), the path comparison of [CR41 §4](cr41.md), the stated parts of [SH40](shield40.md), [OA40](annulus40.md) and their inputs. The conclusions about limits additionally use [RL40](relative40.md), [LC40](local40.md), [LV40](localized40.md) and their hypotheses. No empirical constraints, pressure estimate, assumption on matching to interacting Yang–Mills, or assumption of a gap or vacuum simplicity.

Use their ordinary four-dimensional isotropic Wilson SU(2) law, product probability Haar, action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$ with half trace, spacing $1/m$. For each fixed $\delta>0$ let
$$
          m^{40/37+\delta}\le \lambda=\sqrt{\beta}\le m^9 .           \tag{1}
$$
Use even tori whose minimum period divided by $m$ tends to infinity, or the Perron cylinder taking infinite time first at each fixed spatial cutoff, again requiring the spatial periods in physical units to diverge. Under these inputs:

* SH40 (2), RL40 (2) and the local identification of LC40 with the generator path restriction in §5 below hold in (1). In every compatible countable reflected system of bounded localized gauge-invariant words as specified there, only the constants are invariant under time. Adjoining the specified curl generators gives the full common-color invariant Maxwell image.
* For every centered buffered localized word of **positive limiting reflected norm** in that system the conclusions of LV40 hold. Every open positive-energy interval has nonzero weight, and at every diverging physical wait on the stationary cutoff sequence the ratio of returns for a fixed positive physical increment tends to one. Thus this window is adverse even for a single surviving such signal, however small its low-energy weight.

We show the modifications to the earlier arguments. The argument tests the correction to the long tail against itself, keeping a deterministic convolution intact in its residual. Using CR40 alone instead of CR41 gives the weaker lower power $12/11+\delta$ throughout.

## 1. The two spatial scales

Use the open dyadic chart of side $M\asymp Dm$ with fixed large $D$, so (1) implies $M^{40/37+\delta/2}\le\lambda\le M^{10}$ eventually. It suffices to handle $\lambda\le M^{7/5}$ by OA40. Use AF41R with its cutoffs and SH40's convention on negligible events throughout. Write $\lesssim$ for loss of a fixed power of $\log M$, $C$ for an ordinary constant. With $K=(d^*G_2,dG_0)$ the open Hodge kernel and $K_s$ its sharp distance truncation, take
$$
 s\asymp M^{12/25},\quad u\asymp\sqrt{\lambda},\quad
 Z=K_s(Y,\eta),\quad B_1=A-Z,\qquad Q=dA-Y .
$$
Take a sufficiently small prefactor for the centered singleton radius $u$, with $u^2\le\lambda$. All the following $L^p$ norms are in the true law with independent projected normals, using the chart on its event of success. In identities with adjoints use the smooth interior cutoff of SH40 §2 and charge its exceptional set at the end. The chart variables and the required derivatives there have polynomial bounds or polynomial moments. The simultaneous good event of AF41 is used for bounds only.

AF41 gives $\|A\|_\infty\lesssim1$ outside a negligible event, hence $\|Q\|_\infty\lesssim1/\lambda$ there by the elementary face expansion. We also have
$$
                \|Z\|_\infty+\|B_1\|_\infty\lesssim1                \tag{2}
$$
on this event. Indeed $Z=K_s(dA,d^*A)-K_s(Q,0)$. Move each incidence in the first term onto the kernel. Interior differences cost a logarithm by $k_4$ and the truncation jump has bounded row sum by $s^3 k_3(s)$. At a box face any unmatched terms cost at most logs by summing $k_3$ over a three-dimensional layer. The last term costs $\lesssim s/\lambda$. We use $k_i(z)=(1+|z|)^{-i}$. In particular the supremum bound does not cost $s$.

By AF41R (1), $K(Y,\eta)$ has bounded second norm per edge and the tail beyond $s$ costs $C/s$ there. The missing term in $B_1$ is $K(Q,0)$. Using just (2) would cost $M/\lambda$ per edge. This is larger than $1/s$ at the lower end of (1).

## 2. One integration with a variable support

For $1\le r\le CM$ let $w_i$ be supported in a ball of radius $r$ with $|w_i|\le r^{-2}$. Let $i,j$ denote neighboring link indices with a fixed relative translation and orientation. For $X=A$ or $Z$, set
$$
      P_X=\sum_i w_i Z_i\times X_j .
$$
All weights are deterministic. Put $b=\sup_i\|(B_1)_i\|_2$, taking the supremum **after** the probability norm. For $r\ge s$ we claim a decomposition
$$
    P_X=D_X+E_X,\qquad
    \|D_X\|_2\lesssim su,\qquad
    \|E_X\|_1\lesssim (r^2(1+sb)+Ms)/\lambda .                              \tag{3}
$$
Here $D_X$ consists of divergences. These can be estimated in **second norm** even though some of the product errors are estimated only in first norm.

Expand $Z_i$ by its kernel. In its $Y$ part use the centered singleton formula from SH40 §4c at radius $u$. In its normal part use Gaussian divergence with the projected source. The very same divergence estimate there gives $\lesssim su$ for the raw sum and $\lesssim s$ for the Gaussian sum. For precision, the row second norms of the scaled raw derivatives of $A,Z$ are polylogarithmic by SH40 (8), the square sum of $k_3$ for direct faces, and $O_{\log}(s/\lambda)$ for frame changes. Normal derivative rows obey the corresponding unscaled bounds. The raw rotation rows cost $O_{\log}(\sqrt M/\lambda)$ after scaling. With (2) and $\|w\|_{\ell^2}\le C$, Young's inequality twice with the two absolute kernel sums $O(s),O(u)$ gives the claim from SH40 (3). No constants depend on where the ball is centered.

For the singleton residual and derivative of the rotation we need a better estimate than summing absolute values before convolution. Write $R_x e_\alpha=\operatorname{Ad}_{G_x(P_x^x)^{-1}}e_\alpha$ with $P^x$ the singleton tree. With $X=A$ or $Z$ form the list
$$
                      W_x=\sum_i w_i(K_s)_{ix}X_j .
$$
For $X=B_1$ its $L^2(\ell^2)$ norm is bounded by $Cs\|wB_1\|_{L^2(\ell^2)}\le Csb$ by $\|w\|_{\ell^2}\le C$, using the corresponding shifted indices. For $X=Z$, insert its own kernel. At fixed $x$ the resulting deterministic weights on $(Y_z,\eta_z)$ have absolute value at most $Cr^{-2}k_2(z-x)$ by $k_3*k_3$, and vanish beyond $Cs$. AF41R (1) gives a second norm at most $Cr^{-2}$ per dyadic shell, since $Cs\ll M^{.85}$. The projected normals have the same bound by kernel squares. Only $O(r^4)$ indices $x$ occur since $r\ge s$. Thus $\|W\|_{L^2(\ell^2)}\lesssim 1+sb$ for $X=A$ or $Z$.

In the singleton residual and derivative on $R_x e_\alpha$ the factor $W_x$ is common to all terms at $x$ after summing in $i$. The kernels are scalar in color. Cauchy now costs $\lesssim r^2(1+sb)(u^{-2}+\lambda^{-1})$ by the $O(r^4)$ sites. Use the CT34 §6 second moment at $u$ and SH40 (8) for the bounded directional derivative.

For the derivative on $X=A$ the aligned scalar term vanishes by the cross product. AF41 (2) bounds the remaining cost by
$$
 \lesssim\frac{r^2+rs+Ms}{\lambda}+\frac{r^2s}{\lambda^2} .
$$
Here $Ms/\lambda$ keeps the anchoring cost at small $r$. Indeed $k_3 k_1$ sums to logs, and the sums of $k_i(q-x)$ over a translated radius-$r$ ball cost $Cr^{4-i}$ for $i=1,2$. One may first translate by $x-i$ and then sum in that displacement. For $r=M$ the extra root term is absorbed. The same proof applies to the normal derivative without the raw scaling.

For $X=Z$, differentiate $Y_z$ under its kernel. The direct face term in $\lambda^{-1}D_\alpha^x Y_z$ is $(dh_x)(z) R_x e_\alpha$ up to $\lesssim k_2(z-x)/\lambda$. Indeed the insertions have size $k_3(z-x)$ and the centered comparison at the varied tail costs at most $C_{\log}(1+|z-x|)/\lambda$ by AF41 (1), including the elementary face transports. The leading term again vanishes. The frame derivative costs at most
$$
          C_{\log}\lambda^{-1}\left(k_2(z-x)+k_2(q-x)\right)
$$
by SH40 (8)–(9) with AF41 (2), since $k_1(t)/\lambda+\lambda^{-2}\le C k_2(t)$ on this box. The normal derivative has the same frame bound and the direct normal part of $Z$ is scalar in color. Now $k_3*k_3\le C k_2$, and its convolution with $k_2$ in the finite box costs at most logs. The root term uses both kernel sums and the translated ball bound. Thus the total here costs $\lesssim(r^2+s^2)/\lambda$, covered by (3) since $s\le r$. This proves (3).

## 3. Testing the long tail

Set $P_{ij}=Z_i\times A_j+A_i\times Z_j-Z_i\times Z_j$. Then $A_i\times A_j=P_{ij}+(B_1)_i\times(B_1)_j$. For each edge let $J$ be the application of $K$ to one of these $P_{ij}/\lambda$ lists, with signs, and regard each scalar component separately. We claim $\|J\|_2\le C/s$ uniformly at that edge.

Directly $\|J\|_\infty\lesssim M/\lambda$ on the good event. Up to distance $s$ use (2), costing $\lesssim s/\lambda$ in second norm. On dyadic shells of radius $r\ge s$ apply (3) with factor $C/(r\lambda)$ since the weights of $K$ cost $Cr^{-3}$. Summing gives $J=D+E$ with
$$
    \|D\|_2\lesssim s/\lambda+u/\lambda,\qquad
    \|E\|_1\lesssim M(1+sb)/\lambda^2 .
$$
The two terms from (3) give $r(1+sb)/\lambda^2$ and $Ms/(r\lambda^2)$ per shell. Pair this decomposition against $J$ itself, using (2) on the good event and negligible tails off it. Thus
$$
   \|J\|_2\lesssim s/\lambda+u/\lambda+M\sqrt{1+sb}/\lambda^{3/2}.                                  \tag{4}
$$
This will be $o(1/s)$ once $sb$ is bounded. The argument controls the cross term without taking a second moment of the signed residual.

By (2) the remaining $B_1$ pair after $K$ costs at most $O_{\log}(M/\lambda)b$ in second norm at any edge by the absolute row sum. The cubic Taylor remainder costs $O_{\log}(M/\lambda^2)$ per edge. The identity $B_1=(K-K_s)(Y,\eta)+K(Q,0)$, with (4) and AF41R (2), now gives
$$
  sb\le C+o(1)\sqrt{1+sb}+o(1)sb .
$$
Indeed $s^2/\lambda$, $su/\lambda$ and $s M/\lambda^{3/2}$ all have power slack even at $\lambda=M^{40/37}$. Absorb the last two errors, obtaining
$$
 b\le C/s,\qquad \|B_1\|_{L^2(\ell^2)}\le CM^2/s,\qquad \|A\|_{L^2(\ell^2)}\le CM^2.  \tag{5}
$$
For the last inequality use also the bounded second norms of $Z$ from AF41R.

## 4. The averaged curl

Apply (3) with $r=M$ and $b\le C/s$ from (5). Restoring the common division, the $B_1$ pair and the Taylor remainder gives
$$
  \mathbb E|\langle w,Q\rangle|
       \lesssim \frac{su}{\lambda}+\frac{M^2}{\lambda^2}
                              +\frac{M^2}{s^2\lambda}=o(1).         \tag{6}
$$
This is SH40 (16). For every deterministic $|f|\le M^{-3}$, $|K^*f|\le CM^{-2}$, so AF41R at full size in **first norm**, the Gaussian second moment and (6) give $\mathbb E|\langle f,A\rangle|\le C$. With (5) these are exactly SH40 (13). They have absolute constants for the terms surviving the cutoff limit.

## 5. The invariant space and the last signal

Apply OA40 §§1,5 with the chart parameters of AF41R. In SH40 (18) the far determinant contribution costs $CM^2/\lambda^2+o(1)$ in expectation, the other local terms use $\epsilon=M^{-.07}$. Thirty nested contractions still make $M^2(C\epsilon)^{30}=o(1)$. The central translation step costs $C/D+o_D(1)$ in mean total variation, without conditioning on a favorable exterior. In RL40 §1 take maximum threshold $M^{.002}$ for the reference so that its chart norm is at most $CM^{1.002}$. All remaining comparisons are as there. For LC40 §2 use (6) at fixed $D$ for the curl, and AF41R (1) in **first norm** to replace the frame by the deterministic tree. This replacement precedes removal of the independent divergence. There is one further restriction in LC40 §2. Use only the prescribed **generator paths** of SF40 (one common trunk for each of finitely many families followed by coordinatewise monotone paths, bounded terminal changes, logarithmically many runs). This includes translated and reflected dyadic trees, with orientations and base vertices corrected as there. Replace OA40 (5) in that paragraph by the first-norm path comparison of CR41 §4, and charge unit displacements of smooth weights by SF40 (10) at the new powers with $O_D(m^{-3})$ weights. This is enough for joint limits with bounded words, and those generators still give the dense curl lists. No unrestricted extension of the path-change inequality is claimed. The original bounded gauge-invariant words subject to LC40's support and compatibility conditions need no path restriction. The finite compression, localization and common-color projection of LC40 §§3–6 and the positive-band argument of LV40 require no new coupling powers. Take the cutoff limit at fixed physical tests and enlargement before sending the enlargement to infinity, or use the stated slow diagonalization. These steps give the claimed conditional scope.

For clarity, the return of a surviving word in that limit has a positive inverse-power leading term by LV40. Its ratio over fixed physical increment $t>0$ tends to one with increasing wait. In the stationary normalization $R=T/\lambda_{\rm top}$, with $\lambda_{\rm top}$ the actual transfer top, the same ratio at cutoff is nondecreasing with waiting steps by Cauchy on the spectral measure. Compare any diverging physical wait to each fixed wait first, with converging physical increments. This proves the stated failure of uniform loss. A massive substitute with positive lower energy $\mu$ would instead bound the ratio by $e^{-t\mu}$ on its complement. An extra invariant sign violates the whole-record comparison if present locally. The nonlocal winding extension of [CE37](coexist37.md) lies outside this statement. No absence of a positive edge at other tunings follows. In particular (1) is still above the possible first unsmoothed crossing. The full problem also needs a nontrivial interacting identification and the requested group generality.

[Exact powers and controls](curl41.py), [log](CURL41.txt). The remaining bottleneck here is the full-volume first norm and path comparison on the original tree. Test a sharper second-moment perimeter bound in CR41 at large seams, or bypass the original tree by comparing the chart volume directly to the time-odd rows. The limiting power-law conclusion requires verification of the local Wilson estimates and LC40–LV40, including localization before reflection. Nothing in the finite tests checks those limits.

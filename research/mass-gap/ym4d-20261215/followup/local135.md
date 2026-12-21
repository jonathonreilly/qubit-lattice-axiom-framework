# LC135. Finite local moments for the clipped Wilson returns

21 December 2026 UTC. Working argument on [GS135](signed135.md), [CP110 §§2–3](period110.md) and [ST134](stopped134.md). Same isotropic four-dimensional pure Wilson SU(2), half trace, Haar probability, both spatial halves, temporal integrations and full gauge projection with the actual Perron top. We remove pointwise return densities and small denominators at **every triangular link** while retaining the clipping. No empirical premise, heat upper or independent verification.

## 1. A common midpoint

Use GS135's ordinary circle of length $n$ with $s$ even, $N=3s^3$, $\beta\ge2$, $\log\beta\le C_0 ns^3$. Read the spatial links at time zero in CP110's order. Keep the exact earlier links $z$ and fix the stride and $b,L$ of GS135 at this prefix. Let $U$ be the current link, $t=2b+j+k$ with $j,k$ independent uniform on $\{0,\ldots,L^2-1\}$. Run the stationary conditional chain of GS135 for $t$ full sweeps. At the midpoint of the $2t$ half sweeps retain the entire parity state, and include $t$ in the retained variable $D$. Let $a_D(u)$ be the Haar density of $U$ at either end given $D,z$ and $h=E_D a_D$.

Conditional on $D,z$ the two end links $U,U'$ are independent with this same density. Reverse the first half using the two parity kernels' adjointness under their exact conditional marginals. At the last even update on each side, restore both neighboring bridges. Given all other links of that draw the current density is proportional to $\exp(A\cdot u)$, $|A|\le6\beta$, on unit quaternions. Hence $a_D,h$ are mixtures with the true normalizers. GS135's $W$ equals $\operatorname{Var}_D(a_D(u))/h(u)^2$. Duplicating one end would replace the squared conditional mean by a conditional second moment.

Choose $\ell\ge1$. At a triangular link take $S$ to be the cap where the cost of the known closing plaquette is at most $\ell$, or the whole group if $\beta\le100\ell$. Rotate or invert the link so that this plaquette is the quaternion itself. Write $v=|S|$ and $\nu=1_S\,du/v$. Take a real orthonormal basis $p$ in $L^2(\nu)$ of polynomial restrictions through degree $\lceil C\ell\rceil$ in the four coordinates. On a proper cap use only the three imaginary coordinates. The dimension is $O(\ell^3)$ by the sphere relation. With $Y=1_S(U)p(U)$ and the same read $Y'$ at the other end, put
$$
 m_z=E[Y\mid z],\qquad C_z=E[YY'^{\,T}\mid z]-m_zm_z^T.
$$
The matrix is positive semidefinite by midpoint conditioning. Subtracting means by sampling needs a separate independent copy at that same $z$. Use GS135's constant $c_*$ and set
$$
 B_i^\circ(z)=\int_S \mathcal L\left((p^Tm_z)_+,\sqrt{c_*p^TC_zp}\right)d\nu,\qquad
 \mathcal L(x,y)=\min(x,y^2/x),\quad\mathcal L(0,y)=0.                \tag{1}
$$
There is no pointwise density input in (1). Use the **whole** matrix and the same basis at every possible midpoint and lag. For sufficiently large absolute degree constant $C$,
$$
 |B_i(z)-B_i^\circ(z)|\le \Pr(U\notin S\mid z)+C'e^{-2\ell},
 \qquad
 \sum_{\rm triangular} E|B_i-B_i^\circ|\lesssim_{C_0} N e^{-\ell/2}. \tag{2}
$$
The last estimate uses precisely CP110 (2) after averaging the true prefixes. There is no uniform tail assertion conditional on them. The errors remain summable inside the outer clipping since it is 1-Lipschitz.

## 2. Why the degree suffices

For every six-face mixture $a$ the distance of $va$ to this polynomial space is at most $e^{-2\ell}$ in $L^2(\nu)$. For the whole group expand $e^{A\cdot u}$. The normalizer is at least one by Jensen, $|A|\le600\ell$, and the remainder past degree $k$ is at most $e^{600\ell}(600e\ell/(k+1))^{k+1}$.

For a proper cap use $u=(\sqrt{1-|y|^2},y)$, $|y|\le r\le\sqrt{2\ell/\beta}$. Replace $y$ by $\zeta y$ with $|\zeta|\le2$, using $1-\zeta^2|y|^2$ inside the root. The branch at one is analytic, $\|\Im u\|\le C r$, and $\|\Re u\|^2=1+\|\Im u\|^2$ by the bilinear sphere equation. Hence $\Re(A\cdot u)\le |A|+C\ell$. By ST134 §3 the normalizer is at least $c(1+\beta)^{-3/2}e^{|A|}$. The cap volume is at most $C(\ell/\beta)^{3/2}$. Thus $v$ times the normalized complex density has modulus at most $C\ell^{3/2}e^{C\ell}$. Taylor truncation in $\zeta$ at degree $k$ costs at most this bound times $2^{-k}$ at one by Cauchy. The coefficients are homogeneous polynomials in $y$. Choose $k=\lceil C'\ell\rceil$ and average over mixtures.

On $S$ the exact arguments of (1) are $x=vh$ and $y=\sqrt{c_*}\operatorname{sd}_D(va_D)$. Projection in $L^2(\nu)$ sends $vh$ to $p^Tm_z$ and $va_D$ to $p^TE[Y\mid D,z]$. Standard deviation is 1-Lipschitz in second norm by orthogonal centering. Fubini and Cauchy bound the two integrated argument errors by $e^{-2\ell}$ and $\sqrt{c_*}e^{-2\ell}$, including the positive part. Finally $\mathcal L$ is 1-Lipschitz in $x\ge0$ and 2-Lipschitz in $y\ge0$ by the two branches, including at zero. This proves (2) without any lower density bound or inversion in a conditional polynomial norm.

## 3. The same dimension for the actual signed test

This also works **without** the resampling comparison, including if that chain freezes. At each actual $(X,z)$ in ST134, take $m_{X,z}=E[Y\mid X,z]$ under the ordinary law. In its triangular discrimination use
$$
 v_i^\circ=\int_S\frac{(x-y)^2}{2(x+y)}d\nu,\quad
 x=(p^Tm_{X,z})_+,\quad y=(p^Tm_z)_+,                              \tag{3}
$$
setting zero at $x=y=0$. Here $X$ denotes the antipodal spatial row and $Y$ only the finite polynomial vector defined above. The forecast given $X,z$ is again a normalized six-face mixture. On $S$, the error from the exact integrand is at most $3e^{-2\ell}$ in first norm by §2 and the two derivative bounds $3/2$ in ST134. The omitted integral is at most half the sum of the two tail probabilities. **After averaging over $X$ given $z$** this is at most $\Pr(U\notin S\mid z)$ by the tower property. Hence
$$
       \sum_{\rm triangular} E |v_i-v_i^\circ|
                        \lesssim_{C_0} N e^{-\ell/2}.                \tag{4}
$$
There is no claim about arbitrary fixed remote pins on the omitted region.

Tree links need no terms, by the remaining gauge at each new vertex. For the three wrap seeds one may retain ST134's original test. Alternatively use the following separate bound, uniform even when $s/\beta$ is small. At each of these links and its original exact past, refine into the largest-coordinate chart and successive binary splits of [RM135 §3](methods135.md) until every cell has diameter $\le\epsilon/[100(1+\beta)]$. Retain $O(\log((1+\beta)/\epsilon))$ bits per seed. The mean of the full-link $v_i$ given $z$ is at most $I(X;U\mid z)$ by the affinity comparison in [SR134 (2)](signed134.md). Use the chain rule. The residual divergence is at most $12\beta$ times cell diameter since the oscillation of the log likelihood has that bound even after restricting and normalizing. For each binary split, given the partial cell, let $g$ be its standardized indicator. The conditional information is at most the mean chi-square, equal to $\|Q_Xg\|^2$ in this conditional law. A deterministic split contributes zero. By GS135 (2)–(3) the other terms are at most
$$
 (1-e^{-1})^{-2} E_t \langle g,K_{\rm cell}^t g\rangle .            \tag{5}
$$
Here the parity sweep also retains that current cell. This autocorrelation equals the difference between the probabilities of ending in child one starting respectively in child one and child zero, with equilibrium starts given the indicated child. The two transition probabilities suffice without dividing by a small empirical mass. This is an upper for the original three terms in mean. Keep the raw seed values for all later prefixes.

## 4. Costs, controls and decision

Uniformly over $z$ and each midpoint, the scaled density $va_D$ is at most $C\ell^{3/2}$ by the real bounds in §2. Thus $E[\|Y\|^2\mid D,z]\lesssim\ell^{9/2}$ by orthonormality. The same holds for the single draws in (3). Conditional independence now gives $E\|YY'^{\,T}\|_F^2\lesssim\ell^9$, with Frobenius norm. This calculation allows all entries to use the **same** two ends.

For $R_0$ independent runs at fixed prefix the sample mean vector has root mean square error $O(\ell^{9/4}/\sqrt{R_0})$. To estimate $C_z$ subtract the outer product from two independent marginal copies on each run. Symmetrize and project the empirical matrix to the positive cone in Frobenius norm. The error there is $O(\ell^{9/2}/\sqrt{R_0})$ in root mean square by variance addition and the nearest-point inequality. For any symmetric error $E$,
$$
 \int \sqrt{|p^TEp|}\,d\nu\le\sqrt{\operatorname{Tr}|E|}
              \le O(\ell^{3/4})\sqrt{\|E\|_F}
$$
by spectral domination and Cauchy. Therefore the integrated mean absolute error of (1) from estimation is $O(\ell^3 R_0^{-1/4})$, and that of (3) is $O(\ell^{9/4}R_0^{-1/2})$. These are ideal conditional draws and exact finite integrals. Each Gibbs run costs up to order $(n/a)^3$ conditional row draws at stride $a$ as in GS135. A full conditional Wilson draw can still have exponential rejection cost. No efficiency or certified numerical evaluation follows.

For example let $\epsilon=m^{-1}$ and $\ell=12\log(2N/\epsilon)$ at $n=M\sim Am$, $s=2M$, $m\to\infty$. Then (2) and (4) cost $o(\epsilon)$, using only $O(\log^3 m)$ modes per triangular link, even if $\beta$ grows polynomially. If using estimated versions, $R_0\gg\ell^{12}(N/\epsilon)^4$ suffices for (1), and $R_0\gg\ell^{9/2}(N/\epsilon)^2$ for (3), per prefix. There is no need to estimate moments for the analytic implication.

**Next test.** At the phase calibration show that
$$
 E\left[1\wedge\sum_{\rm triangular} v_i^\circ\right]
       +\sum_{\rm seeds}E v_i\ \le\ 1/600                           \tag{6}
$$
eventually at one sufficiently large fixed $A$. One may instead replace the first term by $2E[1\wedge\sum_{\rm triangular}B_i^\circ]$ by the same stopping argument as GS135 restricted to these links, allowing the $o(1)$ error. In either version one may bound the seeds by (5) summed with their actual prefix probabilities and the residual. Equation (4), subadditivity of clipping and the margin then give ST134 (3). The seed and phase passage there use HD54 and DL133 at **each cutoff** before taking a common fixed-time refinement. All centered directions then obey a norm loss after arbitrary waits on those inputs. Nothing here proves (6). GS135's massless gas and collapsing bit defeat the uncompressed bound, and its massive scalar passes the resampling test at sufficiently large fixed $A$. The cap approximation is specific to Wilson. Any independent extra bit must still be read and charged separately. Even if (6) fails, absent local visibility that need not imply failure on a matched phase. The gapped projective-plane example keeps (3) preferable to relying solely on resampling.

## 5. Source and replication record

Continued [the November and December readings](reading-alpoge.md) and [LP132](lifts132.md). In Levent Alpöge's [original outline](https://alpo.ge/remark.pdf), p. 1, p. 3 footnote 4 and p. 4 items 8–10, 12, 14–16, a chain of order $\sqrt X$ is intended to supply multiplicity. Norm, level and divisibility estimates, a common Bessel period and extra averaging are separate ingredients. In the [November source mirror][nov], Formalism/ThetaLiftIndependence/Statement.lean 10–45 keeps the intermediate weights in composition and a product of denominators. Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 uses a tower and three rung assumptions, iterating through the last even level. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 multiplies the two factors before summing, with separate decay conditions for each passage.

Here the two halves of one parity chain use the same midpoint and the actual conditional weights. The power $t$ in the autocorrelation costs only $O(\sqrt t)$ available propagation distance at the top scale by GS135's polynomial, while actual sampling still costs $t$ sweeps. The common polynomial basis works simultaneously for all $D$ because the normalized six-face bounds hold after every last update. No spectral multiplicity or divisibility statement is imported. Replacing the independent continuations by one path copied twice costs the full local noise, as the finite control below shows.

Separately consulted the December Alpöge–Anonymous–Claude [release inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros check](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), target table and build. In the [December mirror][dec], M40988.lean 12–36 defines the clipped integral and separate cutoff statement. M71675.lean 30–48 keeps the weighted estimate alongside a rational approximation. M98999.lean 46–109 uses nonnegative shares for a large-prime tail separately from a displacement. Here the omitted region is charged under the actual Wilson law separately from a Lipschitz estimate of the retained, displaced arguments. Neither source supplies the smallness in (6). Selected source passages only, no archive byte comparison or Lean replay. The distinct OpenAI tensor applications are in [CT135 §6](tensor135.md).

Default-branch code and open-PR searches for Gibbs resampling, Wilson conditional heat, Wilson diagonal analytic and sparse Bernoulli gave no relevant result used here. The code index marked its results incomplete. Compare [Malloy, Tang and Nowak](https://nowak.ece.wisc.edu/searchpops.pdf) on adaptive population search and [Cai and Wu](https://www.stat.yale.edu/~yw562/reprints/detection-TIT.pdf) on sparse mixtures. CR135 and AD135 derive their overlap and sequential estimates directly for the specified access. [Finite diagnostic](local135.py) compares full and compressed moments, cross terms, a duplicated end and the two clipping branches.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

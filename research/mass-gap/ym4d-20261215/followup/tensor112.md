# TS112. The normalized thermal diagonal, with all earlier observations retained

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working arguments, independent review open. Continue [EO111](euclid111.md), [RP111](period111.md), [AP75](alternate75.md), [L25](lift25.md) and [SEAM50](seam50.md). No empirical input, arithmetic theorem or framework assumption. We estimate all the eigenvalues at one physical period by sampling the *ordinary* diagonal. We also obtain a separate uniform relative estimate of purity, even at very small values. Both prices count exact draws of the specified modified Gibbs ensembles. No efficient microscopic generator is presumed.

## 1. Which thermal law

Use probability Haar, ordinary isotropic Wilson SU(2) in four dimensions, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta\ge2$, even spatial side $n\ge8$, $V=n^3$, $N=3V$ and even $B\ge4$. Let $T$ include both magnetic half weights and all temporal integrations. Put $R=T/\|T\|$, $A=T^B$, $K=T^{B/2}$,
$$
 \pi(dx)=A(x,x)\,dx/\operatorname{Tr} A,\qquad
 \phi_x=K(x,\cdot)/\sqrt{A(x,x)},\qquad
 h(x,y)=\langle\phi_x,\phi_y\rangle
       =A(x,y)/\sqrt{A(x,x)A(y,y)} .
$$
The overlap is positive and at most one. The mean of $|\phi_x\rangle\langle\phi_x|$ under $\pi$ is $\rho=A/\operatorname{Tr} A$, with ordered eigenvalues $\lambda_i=r_i^B/\operatorname{Tr}R^B$, $r_0=1$. In particular, with $X,Y$ independent under $\pi$,
$$
 P_B=\operatorname{Tr}\rho^2=E h(X,Y)^2,\qquad
 G_B=\log\operatorname{Tr}R^B=-\log\lambda_0 .                     \tag{1}
$$
With a shared observation $v$, use two fresh draws from $\pi(\cdot\mid v)$ instead. This gives precisely $\operatorname{Tr}\rho_v^2$ of RP111, with $\rho_v=E[|\phi_X\rangle\langle\phi_X|\mid v]$. Averaging such purities over the ordinary $v$ adds $E\|\rho_v-\rho\|_{HS}^2$ to (1). Reusing the actual row in both positions always gives one. These are different experiments, even for observations of an exactly identifiable nuisance variable.

For any single prescribed simultaneous output $u$ of EO111 (1) at accuracy $\epsilon$, use the scalar $t$ with density proportional to $A(X_u(t),X_u(t))$ relative to $dt$. This is the true conditional *short* circle. Then $\rho_u=A_u/\operatorname{Tr}A_u$ on the original space in EO111 notation, its purity has log error at most $4\epsilon$ and $\|\rho_u-\rho\|\le e^{2\epsilon}-1$ by the absolute kernel comparison there. This conditional sampling does not require estimating a two-dimensional histogram or a density at coincident continuous inputs.

## 2. An endpoint estimate for the actual paired bridges

Write $H(x)$ for the sum of $1-\operatorname{Re} x_e$ in unit quaternion notation after a deterministic choice of endpoint vertex gauge with $H(x)\le H_{\min}(x)+CV/\beta$. A finite mesh of radius $c/\beta$ per vertex and a first minimizing index suffice by the Lipschitz bound. The reference row and any restrictions are sampled before this choice. Each endpoint gauge is absorbed into its adjacent temporal links by Haar invariance. Denote the resulting representatives by $x',y'$.

First fix both anchors $x,y$. Take two $B$-step slabs from $x$ to $x$ and $y$ to $y$. On their last temporal layers only, write $r_e,s_e$ for the preceding spatial links transported by the actual final temporal links so that the temporal exponents, up to constants, are $\beta(r\cdot x'+s\cdot y')$. Keep all magnetic terms fixed. Change the two final sources linearly to $(1-t)x'+ty'$ and $(1-t)y'+tx'$. Intermediate sources need not be unit quaternions. This is a modified positive Gibbs law. Its log partition $F$ has
$$
 D=\beta(r-s)\cdot(y'-x'),\quad |D|\le W=4\beta N,\quad
 F'=E_tD,\quad F''=\operatorname{Var}_tD,\qquad
 F(1)-F(0)=2\log h(x,y).                                         \tag{2}
$$
Magnetic endpoint factors cancel in the product. For the second experiment integrate both anchors with the original Haar references *inside* the partition. The log difference becomes $\log P_B$ by gluing the two circles into one. The anchors now move with the tilt. At prescribed EO111 output replace both reference measures by independent uniform scalars mapped by $X_u$. The difference is then the log purity of $\rho_u$.

Put $J_* = F'(1)-F'(0)$. In the size range of SEAM50 (5), $\log\beta=O(BV)$, the two experiments satisfy
$$
 \begin{split}
 E_{\text{anchors}} J_* &\le C(V+\beta n)
         &&\text{for fixed-pair experiments and any coupling of $\pi$ with itself},\\
 J_* &\le C(V+\beta n)
         &&\text{for the integrated experiment}.                  \tag{3}
 \end{split}
$$
Both continue to hold at each fixed EO111 output for the corresponding conditional marginal. In particular one can generate a random observation $v$ by its true law, then two independently redrawn conditional anchors. There is no assertion of a uniform $O(V)$ cost at each rare $v$.

Here is the proof. For an ordinary slab with endpoints $x,y$ let $G$ be $\beta$ times the sum of the $N$ last temporal plaquette costs with the coupling stripped off. In either endpoint experiment, at $i=0,1$,
$$
 |D|\le C[G_1+G_2+\beta H(x)+\beta H(y)]
$$
using the true last-layer costs at that endpoint. Expand $r-s$ through its two assigned sources and use $2ab\le a^2+b^2$ and $|x'-y'|^2\le4(H(x)+H(y))$ for the whole rows.

For a fixed seam on an ordinary circle of length $B$ or $2B$, $E e^{G/6}\le e^{CV}$ by the replication proof of [RP111 (5)](period111.md). For each temporal orientation separately halve its marked plaquette couplings. Replicate in all four axes by the positive transfer Hölder argument, giving at most $(Z(\beta/2)/Z(\beta))^{V/(BV)}$ on period $B$, with the analogous denominator exponent at $2B$. Apply the tree integral bound there and ordinary Hölder across the three orientations. Thus $E G\le CV$. SEAM50 (5) gives $E\beta H\le C(V+\beta n)$ on both circles. This proves the integrated assertion, and the $t=0$ part of the fixed-pair assertion. By (2) and convexity, $-2\log h\le-F'(0)$ for each fixed pair.

The crossed bridges at $t=1$ for fixed anchors require an extra argument. Denote normalized slab expectations by $E_{xy}$. With $a=1/12$, $L(y)=\log E_{yy} e^{2aG}$,
$$
 E_{xy}e^{aG}\ \le\ h(x,y)^{-1} e^{L(y)/2}.                       \tag{4}
$$
Cut at $B/2$. Apply Cauchy to the unmodified first half and the modified second half as functions of their common row. The squared norm of the latter is at most $A(y,y)E_{yy}e^{2aG}$ by conditional Jensen on each half and time reflection. The former has squared norm $A(x,x)$. Divide by $A(x,y)$. Hence $aE_{xy}G\le-\log h+L(y)/2$, with $E_\pi L\le CV$ by Jensen. Apply this in both directions to finish (3). In particular the cross estimate has no factor $1/h$ after taking the logarithm.

For a fixed EO111 output the independent-digit coupling there transfers all the required endpoint bounds. Transform a sampled anchor to its tree representative with the adjacent temporal links transformed at the same time. The sum of link discrepancies across the coupled representatives is at most $C\epsilon/\beta$. The change of $\beta H_{\min}$ and of each incident $G$ is $O(\epsilon)$ by the Lipschitz bound, also for the minimum over gauges. The unnormalized full path weights on this common reference change by factors $e^{O(\epsilon)}$, even on a circle with two designated rows by using independent digit couplings before weighting. This transfers the moment estimate on $G$ as well as the first moment of $\beta H_{\min}$. No closeness of minimizing gauges is needed.

## 3. A bulk lower bound on the variance

On the [RL111 §1](refine111.md) calibration $n=m^{12}$ with dyadic $m$, $\frac14\log m<\beta\le m^{25/4}$, $S=n/m$ and $B/m\sim C_*\log S$, (3) has right hand side $CV$. Indeed $n\gg\sqrt\beta$ and the required length in SEAM50 is $O(1+\beta^{1/32})=o(B)$. For the integrated experiment there is also an absolute $c>0$ such that, for all sufficiently large $m$,
$$
                    F''(t)\ge c V\qquad(0\le t\le1).        \tag{5}
$$
This lower includes every closed interior interval of positive length. It holds also at a fixed EO111 output. The estimate does not give a lower on $-\log P_B$.

First consider the one-link law $e^{a\cdot q}dq$ after normalization, $|a|=k\le6\beta$, $q\in S^3$. Its covariance is at least $c\beta^{-2}I$ and its trace at least $c/\beta$. For $k\ge1$ use polar distance $u$ from $a/k$. The normalizer is comparable to $e^k k^{-3/2}$ by integrating $\sin^2 u\,e^{-k(1-\cos u)}$ with its Gaussian upper and its lower at $u\le 1/\sqrt k$. Two disjoint intervals, say $[1/4,1/2]/\sqrt k$ and $[1,5/4]/\sqrt k$, each have probability bounded below. Thus $\operatorname{Var}(\cos u)\ge c/k^2$ and each perpendicular variance is $E\sin^2 u/3\ge c/k$. For $k\le1$ use comparison with Haar.

Now distinguish the fixed-pair log partition $F_{xy}$ from the integrated $F$. The density of the moving anchors with respect to the two independent thermal rows is
$$
 \exp\{F_{xy}(t)-F_{xy}(0)-F(t)+F(0)\}\le e^{CV}.
$$
Indeed the first difference is nonpositive by convexity and (2), and $F(t)-F(0)\ge tF'(0)\ge-CV$ by §2. This bound holds even at $t=1$ without a heat premise.

Use $p=V/4$ edge-disjoint $(1,2)$ squares at even starts in their two directions. For a square let $\theta$ denote the angle in $[0,\pi]$ of its product from the identity. Under the ordinary law the density of $\theta$ given everything except one of its links is at most $C\sqrt\beta$. Indeed the product is a rotated or reflected one-link variable as above. If its field has length $k\ge1$ and polar angle $u_0$, integration over the angular two-sphere gives the upper density
$$
 C k^{3/2}\sin^2\theta\,
 \frac{\exp[-k(1-\cos(\theta-u_0))]}{1+k\sin\theta\sin u_0}.
$$
Here the angular average uses $\sinh z/z\le C e^z/(1+z)$. For $\sin\theta\le2\sin u_0$ use the denominator. Otherwise $|\theta-u_0|\ge\sin\theta/2$ and the Gaussian upper suffices. Bounded fields are immediate.

Under independent ordinary anchors, the probability that at least half the angle pairs differ by at most $\delta/\sqrt\beta$ is bounded by $2^p(C\delta)^{p/2}$ for small fixed $\delta$. Select the squares and integrate the conditional probability bound successively, using one link of the first row per square. No independence of neighboring squares is needed. At a fixed simultaneous output use the digit coupling from §2, enlarging $\delta$ to $2\delta$ for large $\beta$ and paying $e^{O(\epsilon)}$. Indeed angles change by at most the sum of four geodesic discrepancies, $O(\epsilon/\beta)$. Choose $\delta$ so small that this bound times $e^{CV}$ tends to zero. Angle differences are gauge invariant and bounded by $C$ times the sum of link chord differences around the square in any two gauges. Consequently with probability tending uniformly to one, at least $p/2$ distinct edges have $|d_e|\ge c\delta/\sqrt\beta$, $d_e=y'_e-x'_e$.

**Energy at the nearer seam.** Let $i\in\{0,1\}$ be a nearest endpoint to $t$. For any event $E$, Hölder on the common path measure gives
$$
 P_t(E)\le e^{(1-t)F(0)+tF(1)-F(t)}
             P_0(E)^{1-t}P_1(E)^t
        \le e^{CV} P_i(E)^{1/2}.
$$
Use $F(1)\le F(0)$ and the same derivative estimate as above. Write $z_e$ for the source of the first arc at $i$ ($x'_e$ or $y'_e$) and $G^{(i)}=\beta\sum_e|r_e-z_e|^2/2$. By §2, $P_i(G^{(i)}>u)\le e^{CV-u/6}$. Integrate the resulting tail, capped by one, to obtain $E_t G^{(i)}\le CV$. In particular only $O(V/\beta)$ edges in expectation have $|r_e-z_e|>1/8$. These comparisons use the moving joint anchor and bridge law.

**Resample the preceding spatial row.** Fix all variables except a color of spatial links just before the final temporal crossing in the first arc. Color the links so none in a color share a spatial plaquette. A bounded number of colors suffices by bounded degree. Given the complement the transported variables $r_e$ of that color are independent with one-link laws of the form above. Each sees four spatial faces and two temporal faces with sources of length at most one. The anchors, their gauges, both adjacent sets of temporal links, and the entire second arc are held fixed. The variable part of $D$ is $\beta\sum_e r_e\cdot d_e$ on that color.

If $|d_e|\ge1$, the radial lower bound alone gives $\beta^2\operatorname{Var}(r_e\cdot d_e\mid{\rm complement})\ge c$. For $c\delta/\sqrt\beta\le|d_e|\le1$, a bounded field $k\le K_0$ gives the same conclusion with a constant depending on $\delta,K_0$. If $k>K_0$ and the field direction $a/k$ is within $1/4$ of $z_e$, use $|z_e\cdot d_e|=|d_e|^2/2$ to see that $|(a/k)\cdot d_e|\le 3|d_e|/4$. The perpendicular variance bound gives at least $c\beta|d_e|^2\ge c'\delta^2$ after multiplication by $\beta^2$. For the remaining fields $k>K_0$ whose direction is farther than $1/4$ from $z_e$, the conditional probability of $|r_e-z_e|>1/8$ is at least $1/2$, by the one-link concentration proved by the polar integral above, taking $K_0$ sufficiently large. Thus in expectation there are at most $O(V/\beta)$ such exceptional edges. No event involving the actual resampled $r_e$ was imposed in its conditional variance.

For each color the sum of expected conditional variances is a lower bound on the full variance of $D$ (with the $\beta^2$ factor). Average over colors. The count $p/2$ from the angle comparison loses only $o(V)$ in expectation since $\beta\to\infty$. This proves (5).

For the unconditioned law the residual estimate is exactly
$$
 -\log P_B=-F'(0)-\int_0^1(1-t)F''(t)\,dt.                         \tag{6}
$$
Both terms being subtracted have magnitude at least $cV=c m^{36}$ by (5) and $P_B\le1$. Even over $[1/4,3/4]$ the integral has this order as a lower bound. Thus simply dropping the bulk or charging a fixed absolute fraction of it without cancellation cannot reach the threshold $\log2+O(S^{-4/5})$. Since (3) bounds the whole integral by $CV$, a positive fraction of the total curvature remains on every fixed interior interval of positive length.

## 4. Relative estimates without a lower purity assumption

For either experiment write $p_*=e^{F(1)-F(0)}$. We give a nonnegative read $U$ with
$$
 EU=p_*,\qquad EU^4\le C p_*^4,\qquad
 E[\text{paired draws}]\le C(V+\beta^2+J_*+\log(2+\beta N)).       \tag{7}
$$
For fixed anchors the statement is conditional throughout, including at very small $h$. For either experiment the averaged cost on the calibration is $O(V)$ by (3). The integrated experiment has a relative bound for $P_B$ itself. Averaging the fixed-pair estimate over fresh independent anchors gives $EU^2\le C E h^4\le C P_B$, which alone only controls absolute errors when $P_B$ is tiny.

Estimate $J_*$ by the difference $\widehat J$ of two independent averages of $D$ at 1 and 0, using $\lceil\beta^2\rceil$ pilot draws at each. Uniformly over fixed anchors or in the integrated experiment,
$$
 E\exp\{q|\widehat J-J_*|/V\}\le 2e^{Cq^2}\quad(q\ge0).
$$
For a centered bounded variable with support of length $2W$, the log moment generating function has second derivative at most $W^2$ under any exponential tilt, hence is at most $W^2 q^2/2$ at argument $q$. Apply this to the independent averages and both signs. Let $J=\lceil V+(\widehat J)_+\rceil$. Make steps of length $1/J$ from zero until distance $3/J$ from one. Thereafter take one quarter of the remaining distance per step until that distance is $\le1/W$, then take the final remaining step. This needs $O(J+\log(2+W))$ steps.

At each left endpoint $t_i$ generate a fresh independent draw of the tilted law and write $D_i$ for its score. For step $\delta_i$ form
$$
 U=\prod_i e^{\delta_i D_i}.
$$
Given the pilot, conditional means telescope. The log of the relative fourth moment is exactly
$$
 \sum_i\big[F(t_i+4\delta_i)-F(t_i)
                    -4(F(t_i+\delta_i)-F(t_i))\big].
$$
Each summand is at most $4\delta_i(F'(t_i+4\delta_i)-F'(t_i))$. The uniform steps cost at most $16J_*/J$ by overlap at most four. The geometric steps before the last cost at most $12J_*/J$ by total length. Only the last can extrapolate beyond 1, at cost at most 8 by $|F'|\le W$ also there. No draw beyond 1 is required. Now $J_*/J\le 1+|\widehat J-J_*|/V$. Integrate the pilot bound. The mean count follows from $EJ\le V+J_*+CV+1$. This proves (7).

A separate unbiased read of the log uses $J$ equal cells with one independent uniform $t$ in each and an independent conditional $D$ there. Average the $J$ scores. Its variance given the pilot is at most $J_*/J+(J_*/J)^2$. The first term integrates $F''$, the second sums the squared oscillations of the monotone $F'$ over cells divided by $J^2$. Again the unconditional variance is bounded. In particular the integrated read gives an unbiased estimate of (6) after negating it.

For any fixed number $k$ of anchors in a cycle one can send each right source to the next anchor. The integrated ratio is $\operatorname{Tr}\rho^k$. Now $|D|\le2k\beta N$, and the endpoints are $k$ ordinary $B$ circles and one $kB$ circle. The same argument with $V$ replaced in the mesh and pilot normalization by $kV$ gives constant relative fourth moment with $O(kV+\beta^2+\log(2+k\beta N))$ expected draws of the entire $k$-arc system on the calibration. The endpoint moment inputs hold uniformly as $k$ grows under the same period conditions. Each such draw contains $k$ arcs. For $b$ independent repetitions of a *separate* read of relative second moment $1+c$, multiplying costs $(1+c)^b$ in relative second moment. Averaging $l$ independent reads per factor first gives $(1+c/l)^b$ at $bl$ reads. Sharing anchor or pilot randomness between experiments generally invalidates that calculation.

## 5. All eigenvalues from the diagonal

Fix $M\ge2$ fresh ordinary anchors, or fresh anchors given one EO111 output. Let $\widetilde\lambda_i$ denote the spectrum in that experiment (indexed from zero in decreasing order). At constant success probability at least $3/4$ one can estimate simultaneously
$$
              \sup_i|\widehat\lambda_i-\widetilde\lambda_i|
                    \le C\log(2M)/\sqrt M                           \tag{8}
$$
in $O(V M^2)$ expected paired draws on the calibration plus the $M$ anchors. Under EO111 add $e^{2\epsilon}-1$ against the original $\lambda_i$. No resolution of the scalar parameter is used in this count.

First construct a real unbiased read of $h$ using (7) at fixed anchors. Take an independent base $U_0$, and an independent integer $l\ge0$ of probabilities $p_l=(1-2^{-3/2})2^{-3l/2}$. Use two fresh means $A_l,B_l$ of $2^l$ copies of $U$ each. Return
$$
 Z=\sqrt{U_0}+
 \big(\sqrt{(A_l+B_l)/2}-(\sqrt{A_l}+\sqrt{B_l})/2\big)/p_l .
$$
In fact $Z\ge0$ by concavity. The mean telescopes to $h$ by mean-square convergence of the underlying averages and $|\sqrt a-\sqrt b|^2\le|a-b|$. Also $E Z^2\le C h^2$. Indeed after division of the averages by $h^2$ each centered fourth moment is $O(2^{-2l})$ by expanding the fourth power and (7). Use $|\sqrt s-1-(s-1)/2|=(\sqrt s-1)^2/2\le(s-1)^2/2$ to cancel the linear term. The sum for the second moment of the correction is bounded by $Ch^2\sum_l 2^{-2l}/p_l$. The mean number of copies is finite because $\sum_l 2^l p_l<\infty$. This does not require a lower on the overlap uniform in the lattice.

Form the symmetric $M$ by $M$ matrix with diagonal one and entries $\min(Z_{ij},\sqrt M)$ for $i<j$, using independent randomness given the anchors. Divide by $M$, order the eigenvalues, replace negatives by zero and pad by zeros. To prove (8) first use exact overlaps. The Gram eigenvalues equal the nonzero eigenvalues, with multiplicity, of the empirical mean of the rank-one projectors in §1. The expected squared Hilbert–Schmidt difference from its mean is $(1-\operatorname{Tr}\rho^2)/M$ in the ordinary experiment, and likewise conditionally. This bounds the operator error in probability.

The clipping bias per entry before division is at most $C/\sqrt M$ by the second moment, hence the divided bias has operator norm at most $C/\sqrt M$. For the undivided centered noise $E$, condition on the anchors. Its upper triangular entries are independent of mean zero, variance at most $C$ and absolute value at most $2\sqrt M$. In the trace of $E^{2q}$ only closed walks traversing every unordered edge at least twice contribute. With $k$ edges the walk uses at most $k+1$ vertices. Each pattern of first appearances has at most $M^{k+1}$ assignments and absolute expected weight at most $C^k(2\sqrt M)^{2q-2k}$. There are at most $(2q)^{2q}$ patterns overall, by recording the successive vertex numbers. Thus $E_{\rm prob}\operatorname{Tr}E^{2q}\le M^{q+1}(C q)^{2q}$. Take $q=\lceil\log(2M)\rceil$ and use Markov. Together with the first bound, increasing absolute constants gives (8) by the variational principle. The noisy matrix need not be positive semidefinite. Unit trace before clipping the spectrum does not guarantee small trace error afterwards.

**Physical checks.** At one period, if the total error in (8) is $e$ and $\widehat\lambda_0>e$, then $r_1^B\le(\widehat\lambda_1+e)/(\widehat\lambda_0-e)$. This tests all normalized survivors at that cutoff, including those with small initial amplitude. An actual upper $S^{-\alpha+o(1)}$ on this ratio for some $\alpha>0$ would give $\limsup r_1^j\le e^{-\alpha D/C_*}$ for $j/m\to D>0$. Only absolute eigenvalue errors have been priced. For the sharper purity question use (7) directly. At accuracy $S^{-4/5}$ and constant confidence it needs $O(VS^{8/5})$ independent paired draws in expectation on the calibration by Chebyshev, even for relative accuracy in the integrated experiment. Higher confidence follows by independent repetitions. Each tilted full pair can be proposed in ideal arithmetic by the two Haar slabs with their indicated anchors and the exponential Wilson weight, replacing the two closing temporal exponents by convex combinations. Acceptance is at least $e^{-24\beta BV}$ as each face cost before multiplication by $\beta$ is at most two. The EO111 version proposes its two scalars on the corresponding reference. The gauge search may also be expensive. These are counts in draws, with an exponential upper on proposal cost and no lower on computational complexity. Finite confidence is not a proof of an asymptotic estimate.

For an independent sign of physical energy $S^{-2}$ write $v=e^{-B/(m S^2)}$. Its normalized eigenvalues are $1/(1+v),v/(1+v)$ and its purity is $(1+v^2)/(1+v)^2\to1/2$. The ratio tends to one. For $b$ independent factors purity takes its $b$th power, log heat multiplies by $b$, the second ratio remains $v$. A shared sign as the observed prefix makes conditional purity one. Conversely at least $c(Sm/B)^3$ modes of the massless free Bose control without the zero oscillator have energy at most $m/B$. Each contributes at least $-\log(1-e^{-1})$ to $G_B$, violating even the growing allowance of [GA30.5](activation30.md). Since $G_B\le-\log P_B\le2G_B$, (6) at $O(S^{\delta+o(1)})$, $0\le\delta<1$, would already suffice for the positive-band test of GA30 under its matching and reconstruction inputs. The sharper [RL111](refine111.md) argument against an invisible slow sign needs the moving calibration and its other hypotheses. Neither signed upper is proved.

## 6. Source checks and decision

I continued [the OpenAI record](reading-openai.md), reading original LaTeX directly from openai/math at d8a83e95f2784780115951f4e26343f0de305676. These are targeted readings. No reconstruction, mirror, formal replay or validation of number-theoretic conclusions was used. The checks below distinguish arithmetic proof steps from the Wilson arguments proved here.

* [Euclidean geometry, intro.tex 12–118](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L12-L118) charges one shared alphabet by its mean width and distinguishes three independent edge bits from a single common bit. [width.tex 211–299](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L211-L299) places all pruned errors on common exposed ports before counting the selectors and installed slots. In (8) the shared anchors are kept fixed for the noise estimate, and all unordered entries are counted.
* [Arithmetic tensor geometry 432–520](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L520) finds an identity block with small squared error before using divisibility of a surviving minor. No analogous divisibility is available in (8). [Lines 2373–2447](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2447) use common alphabet permutations, independent signs with the last leg fixed by their product, and $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ independent samples on $b$ copies at cosine $\gamma$. The correlation theorem assumes a modular spectral flat. Its simultaneous corollary charges the separate widths before taking products and separating a convex hull. Equation (7) prices a different replication directly.
* [Adelic comparison 368–459](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L368-L459) bounds expected local gaps by global height. [Lines 3520–3640](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L3520-L3640) treat extra taps first at fixed scale, then use a common hub switch, joint convexity and both endpoint comparisons to interpolate at finite distance. Here the integrated and fixed-pair convexities have distinct uses in (5). No global height input survives a change to real Gibbs weights.
* [Simultaneous comparison 683–780](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L683-L780) extracts compatible laws along common fields. [Lines 3894–4030](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3894-L4030) require vanishing increment in every extension before attaching and removing a reading. The fixed-list argument requires a total estimate for growing lists. Our conditioning estimate is averaged as in (3). The pilot bound is uniform even on rare anchors, with their actual cost retained.
* [Dedekind application 3677–3745](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3677-L3745) uses common scores in sector comparison. [Lines 5813–6056](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L6056) keep a near-optimal sector when shifting intercepts, count placements of signal uses by a binomial bound, and identify the derivative from opposite shifts after passing to the limit. The arithmetic gain needs tagged certificates. Here (2) differentiates finite partitions only. The count in (5) is paid before changing the law, uniformly over the interpolation.

For the sampling steps compare Mark Huber, [Approximation algorithms for the normalizing constant of Gibbs distributions](https://projecteuclid.org/journals/annals-of-applied-probability/volume-25/issue-2/Approximation-algorithms-for-the-normalizing-constant-of-Gibbs-distributions/10.1214/14-AAP1015.pdf), §§1–3, Algorithm 2.2 and (3.1). His paired product uses two midpoint estimates. Our one-sided product controls the final extrapolation explicitly. José Blanchet and Peter Glynn, [Unbiased Monte Carlo for Optimization and Functions of Expectations via Multilevel Randomization](https://web.stanford.edu/~glynn/papers/2015/BlanchetG15.pdf), (4)–(9), give the two half-means and the geometric law used in §5. We check the relative variance directly since the square root is singular at zero. Targeted searches on the SU(2) Wilson replica seam and Gibbs ratio estimation supplied no physical purity bound used here.

**Decision.** Keep the signed cancellation in (6). Test a comparison of the two conditional endpoint responses with the same full posterior, first for an interior subinterval where the moving gauge costs have canceled. The unsigned interior term provably exceeds the target even on the moving calibration. The construction, simple vacuum and physical edge remain open. [Finite controls](tensor112.py) and [output](TENSOR112.txt).


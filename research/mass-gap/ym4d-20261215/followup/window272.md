# CW272. Enlarging the excluded precision strips on the ordinary Wilson circle

29 December 2026 UTC. Working estimate on the full [DC271](critic271.md) experiment using [FP272](fold272.md), [PC272](critique272.md) and the earlier heat input specified below. [Exact finite controls](window272.py). Same-family derivations. No observational or phase premise.

## 1. A bound after conditioning, at the prescribed coupling

Use isotropic pure four-dimensional Wilson SU(2), probability Haar, $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per positive square. Take $8\mid M$, $s=2M$, $V=s^3$, $d=M/2$, $\beta\ge2$. Write $R=T/\|T\|$ for the ordinary transfer including both spatial halves and temporal links, $Z_j=\operatorname{Tr}R^j$. There is no restriction on row sets. On opposite temporal crossings of the period-$M$ circle carry each second spatial row into the frame of its first. For their quaternion sums $A,B$, use independent standard Gaussian noises in $D_t=\sqrt t A+N$, $E_u=\sqrt u B+N'$. Keep all components and the entire sum over pairs of links in
$$
 J(a)=\tfrac12\int_a^\beta\int_a^\beta
   E\|\operatorname{Cov}(A,B\mid D_t,E_u)\|_{\rm HS}^2\,dt\,du ,
 \qquad W=\log(Z_d Z_{d-1}/Z_M).
$$
In particular $J(0)=I(D_\beta;E_\beta)\ge\log Z_M$ by the actual normalized dual transfer, not by a postulated Markov dynamics in precision. Suppose for $|z|\le\eta\le1/2$, $\eta>0$, the isotropic thermodynamic pressure satisfies
$$
 [p(\beta(1-z))-p(\beta)]/6\le c z+ L z^2 +\epsilon |z|,\qquad
 L\ge1,\quad\epsilon\ge0,\quad K=L+(4+|c|)/\eta .
$$
For an absolute $a_0>0$, $0\le a\le a_0$,
$$
 \boxed{\displaystyle
 0\le J(0)-J(a)\le C V\left\{
 a^4+\frac{a^2}{\beta^2}\left[
 K\left(\frac{W}{V}+\frac{a^2}{\beta^2}+\frac{\beta}{M}\right)
       +\epsilon^2\right]\right\}.}                                 \tag{1}
$$
In particular on [UV235 §1](outside235.md) at $M/m\to A_0\in(0,\infty)$, on [SH170i (1) and §4](heat170i.md) and [UT34H (10)](tensor34-high.md) with their inputs,
$$
                 J(0)-J(\beta^2/\sqrt V)=o(1).                       \tag{2}
$$
The lower endpoint was $\sqrt{\beta/V}$ in DC271. The gain is a power of the coupling, still logarithmic in the inverse mesh. A separate improvement in §3 is for most nearby couplings only.

**Proof.** The two discarded strips cost at most twice $I(D_a;E_\beta)$ by the mixed derivative and symmetry. Let $Y$ retain the entire opposite display $E_\beta$ and all $3V$ first radii $|D_{a,e}|$. For each edge of the first crossing put $m_e=E[H_e\mid Y]-c$ with $H_e$ the temporal face cost. The conditional Fourier estimate and radius chain of PC272 (3)–(3a) give
$$
 |m_e|\le 4+|c|,\quad I((H_e)_e;Y)\le W+CVa^2/\beta^2,\quad
 I(D_a;E_\beta)\le CVa^4+C(a/\beta)^2\sum_e E m_e^2 .
$$
The middle estimate is on **one** joint record for the entire crossing. Take each of its three orientations separately in FP272 (6), $N=V$, $s_0=M$. The same information upper works by data processing. Summing proves (1). In particular there is no factor $V$ multiplying $W$ in the bound for the sum of squared means.

Use SH170i at $d$ and $d-1$ (or round $d-1$ down to $d-2$ by positivity) to obtain $W/V\le C\log(1+\beta)s^{-p_*}$ where $p_*>0.215$. By FP272 §2 take $K=O(1)$ and $\epsilon=C\log^C(2\beta)\beta^{-21/20}$. At $a=\beta^2/\sqrt V$, the angular price is $O(\beta^8/V)$, and the payment for the pressure error is $O(\log^{2C}(2\beta)\beta^{-1/10})$. Every other price is a polynomial in $\beta$ times a negative power of $s$. This proves (2).

## 2. A version without the second mean coefficient

On [OB271 (5)](outer271.md) alone for the pressure input, with $k=\lfloor\beta^{1/200}\rfloor$, $J_b=\log(2\beta)$, one can use
$$
                   a=\beta\sqrt{k/V},\qquad J(0)-J(a)=o(1)           \tag{3}
$$
on the same heat and scale inputs. Indeed the raw box proof applies for fixed $\beta$ sufficiently large and sides tending to infinity. Its only use of large side in that estimate is the cell boundary count and the even-period reflections. At cell side $k^2$, subtract (5) at $\lambda=1$ from its value at $\lambda=1-z$ and pass to the limit. The coefficient of $-\log(1-z)$ is $b=3(3k^2+1)(k^2-1)^3/(2k^8)$ and the error is $O(J_b/k^2)$ for $|z|\le1/4$. Choose $c=b/6$. For $|z|\ge\sqrt{J_b}/k$ absorb the error into $Cz^2$. For smaller $|z|$ interpolate by convexity to zero separately for both signs, obtaining $\epsilon=C\sqrt{J_b}/k$. Thus $K=O(1)$ and the pressure-error payment is $O(J_b/k)$. The other terms vanish as before.

## 3. What holds outside a small exceptional set

Fix $q\ge0$. For any interval of additive width $B_0^{-q}$ in $[B_0,2B_0]$ as $B_0\to\infty$, all but a relative $O(1/B_0)$ of its couplings obey
$$
                        J(0)-J(s^{-7/5})=o(1) .                    \tag{4}
$$
Here use SH170i and $\beta\asymp\log s$, uniformly at fixed comparison constants, with no UT34H. This does **not** justify altering the prescribed tuning.

In fact $p$ is convex and $12$-Lipschitz by the range of the six squares per site. Its second derivative measure $\mu$ has total mass at most 12 on the positive half-line. Outside a set of length $O(H^{-1})$ we have $\mu([\beta-r,\beta+r])\le2Hr$ for all $0<r\le\beta/2$. To verify it, for each failure enlarge its interval slightly to an open interval still violating the bound on mass per length. Cover a compact subset of failures by finitely many such intervals. Select disjoint intervals greedily by decreasing length. Their triple dilates cover the set, so its length is at most $36/H$. The failure set is measurable by one-sided approximation of radii (or the upper semicontinuity of closed interval mass on compact ranges of radii). This proves the claim. At a good center $p$ is differentiable and its tangent error over displacement $\pm r$ is at most $2Hr^2$ by integration. Choose $H=B_0^{q+1}$. Thus one may take $\eta=1/2$, $c=-\beta p'(\beta)/6$, $\epsilon=0$, $K=O(B_0^{q+3})$. In (1), $Va^2=s^{1/5}$ while $W/V=O(\log(1+\beta)s^{-p_*})$. The strict margin $p_*-1/5>0$ proves (4). In particular even if every prescribed coupling lies in the exceptional sets, (2) keeps its stated scope.

## 4. Why replication does not by itself finish the test

The two displays in (1) are on one circle. For $k$ independent complete systems, information and log heat add and the relative error in (1) per system is unchanged. Reusing a single opposite display with separate posterior replicas is different. For independent copies given one fair hidden sign $S$, let each observed sign be $S$ times independent noise of mean $\delta$. The common class can be decoded by a majority with failure probability at most $1/(k\delta^2)$ by Chebyshev, although each individual correlation is $\delta$. Refreshing the hidden sign independently for the two sides instead makes their information zero. The common posterior cost in PC272 (1) cannot be dropped.

For the retained integral one can bound the **outer** sampling price if exact conditional predictions can be drawn. In the four-posterior-copy experiment of DC271 §5 use $D=\beta-a$, $n=3V$. The centered difference pairing has second moment at most $64n^3D^3$. Thus $\lceil64n^3 D^3/(\delta^2\zeta)\rceil$ independent outer trials suffice for absolute error $\delta$ and failure at most $\zeta$, using four conditional draws at each trial. Reusing a posterior draw in both difference pairs biases the read. No sampler or uniform convergence theorem follows.

**Discrimination.** If $\limsup J(a)<\log(10/9)$ at (2) or (3) for some fixed positive physical aspect on the required trajectory, [OR263 (1)](orbit263.md) on its stated inputs gives a factor $\exp(-ch/M)$ in norm on every cutoff complement for every larger cube and every further $h\ge0$. This applies to any renormalized surviving vector after any wait. In particular a positive fraction is lost in $\lfloor Tm\rfloor$ further steps for fixed $T>0$, uniformly eventually. The spatial limit at each cutoff and translated Gram limits as the mesh vanishes still require a common total interacting construction to transfer this to the specified theory.

The six nonzero unit modes of the massless control in [CR266 §1](crit266.md) give $\liminf\log Z_M\ge-6\log(1-e^{-\pi})>\log(10/9)$. An extra two-state ratio $e^{-1/m^2}$ contributes $\log2+o(1)$ regardless of stationary rarity. Thus the **joint** sufficient test of vanishing strip cost and the strict retained upper fails for either complete comparison. A fixed number of massive bits with ratios $e^{-b/m}$, $b>0$, have full dual information bounded by $2\sum\log(1+e^{-bM/(2m)})$, arbitrarily small at large fixed aspect. This comparison uses the complete positive half kernels, without assigning SU(2) orbit bounds to a different model. More sharply, the two restricted Wilson tubes of PC272 (5) fail the retained upper itself at both (2) and (4) whenever their respective discarded strips vanish. At $a=\beta^2/\sqrt V$ the unrestricted pressure estimate cannot be presumed for those tubes. A static difference in the temporal action could be seen already by the radii there.

**Decision.** Do not extrapolate (4) to a chosen $\beta$. On the actual sequence, attack $J(\beta^2/\sqrt V)$, including the moving window up to $m^{-1/2}$ as well as the rest. A uniform upper on each fixed compact window separately is insufficient. Keeping the sum over all conditional link pairs and the same normalized circle is essential. The required remaining upper, interacting total match, unselected uniqueness, physical edge and group generality remain open.

# RC55. Removing rare paths without hiding slow states

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead55. Same-family working argument. [Prior work](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round55.md), [LT54](lift54.md), [PB55](pinned55.md), [ST55](staple55.md). No empirical premise, independent check or formal verification.

## 1. A gapped obstruction at every bounded physical stride

Here is a family for which **both** sufficient tests in PB55 fail badly, despite good full heat. This is a control outside gauge theory. For integer $L\to\infty$ use step $a=1/L$. The hidden coordinates are a label, rare with probability $\epsilon=e^{-L^3}$ and common otherwise, and an independent uniform point of a cycle of length $4L$. Denote their joint law by $\pi$ and use the reversible semigroup
$$
 P_t=e^{-Lt}(I_{\rm label}\otimes H_{t/L})+(1-e^{-Lt})\Pi_\pi .
$$
Here $H$ is the continuous-time walk with total jump rate one, either direction equally likely. A reset at rate $L$ replaces both coordinates by a fresh sample from $\pi$. Adjoin an independent visible fair bit of energy one. The true excited energies on the hidden factor are at least $L$, since the complete refresh is projection on constants and commutes with the walk. All entries at positive times are strictly positive. The full heat including the vacuum is between $1+e^{-t}$ and $(1+e^{-t})(1+(8L-1)e^{-Lt})$.

Fix $D>0$ and let $1/L\le\tau=aj\le D$. In a four-arc bridge prescribe hidden endpoints $b=(\mathrm{rare},0)$ and $d=(\mathrm{rare},2L)$. A no-reset trip with exactly $2L$ jumps, all clockwise or all counterclockwise, has probability from $b$
$$
             p_*=2e^{-4L\tau-2v}v^{2L}/(2L)!,\qquad v=2\tau/L .
$$
The reset contribution at $d$ is at most $\epsilon/(4L)=o(p_*)$ uniformly, since $-\log p_*=O_D(L\log L)$. Without a reset the two jump counts are independent Poisson of mean $v$. To reach $d$ they must be $((2k+1)2L+r,r)$ in one order, $k,r\ge0$. The ratio of the probability of **all** such paths without a reset to $p_*$ is at most $e^{v^2}/(1-v^{4L})=1+o(1)$ by dropping the factor $(2L)!/((2k+1)2L+r)!$.

Conditional on a minimal trip the direction is fair and jump times are ordered uniform draws. At both the first and second stride the counts are strictly between $0$ and $2L$ except with probability at most $2(3/4)^{2L}$. Indeed it suffices to have a jump before the first and another after the second. Read the sign of the open half-cycle, zero on the two poles. Its conditional mean vanishes by reflection. At these two rows the two signs agree with the direction with probability $1-o(1)$. Since their variances are at most one, the squared angle of [OF55](outside55.md) goes to **one**, uniformly in $\tau$.

In the reciprocal averages of OF55 and PB55 take both exterior arguments $u,v_{\rm ext}$ of the two-arc redraw equal to $d$ in the hidden factor. Its middle returns $d$ with probability $1-o(1)$, by comparing the no-reset no-jump path of weight $e^{-2L\tau-2\tau/L}$ with the reset return of at most $\epsilon/(4L)$ and the vanishing conditional chance of any jump without reset. For either allowance $B=5/4,3/4$, even at $q=1/2$ the reciprocal average has liminf at least $1/(B-1/2)>1/B$. Smaller admissible $q$ only increases it. Independent visible readings do not alter these lower bounds. Thus a uniformly gapped heat can fail the proposed local tests through increasingly improbable pinned histories.

## 2. A thermal price, with an arbitrary arc deletion

Return to pure isotropic four-dimensional Wilson SU(2), probability Haar and half trace, $\beta>0$. Use $j,m,M=2mj,n=2M,N=3n^3$ exactly as in [PB55 §1](pinned55.md). Use the ordinary **periodic time $M$** law, with no momentum, flat or other sector restriction. The test below may remove an arbitrary measurable gauge-invariant set of spatial rows at the $2m$ stride times, retaining $G$ of positive Haar measure. In each $j$-arc keep a weight $W\in[\xi,1]$, $0<\xi\le1$, independent of other arcs given the whole Wilson history in the sense that it is the same function of that arc alone, including its endpoints. Require time reversal and gauge invariance. For example give weight $\xi$ to paths violating a rule within that arc, one otherwise. Put
$$
 \begin{split}
 Q(x,y)&=T^j(x,y),\
 B(x,y)&=Q(x,y)\,E[W\mid x,y],\
 \delta&=1-E_M\left[\prod_{i=0}^{2m-1}\mathbf1_G(X_i)W_i\right] .
 \end{split}
$$
A row is retained at its actual value. The conditional integration is over all temporal links and intermediate rows with the true Wilson weight. If estimating $\delta$ by a union bound one needs no independence of different times. One may use independent extra coins conditional on the paths to implement the product of weights. Reusing a coin is not the same operation.

On $G$ use raw arc $B$ and the restricted Haar reference. For the four-arc bridge require the bound $c\le r<1/\sqrt2$ of PB55, with the following **one-sided endpoint extensions**. At one end the first factor may be
$$
                    B(x,z)^{1-s}B(x',z)^s,\qquad x,x'\in G,\quad 0\le s\le1,       \tag{1}
$$
in place of $B(x,z)$, or the reversed version at the other end. This is the same angle test on the three free rows with their modified joint weight. The rest of the factors are unaltered. A change at both ends of a four-arc bridge is unnecessary. Scaling a factor by an endpoint constant is immaterial.

With $h=\operatorname{arcosh}(1/(\sqrt2 r))$, $C=2\beta N+\log(1/\xi)$, this implies on the **unmodified** transfer
$$
 \boxed{\displaystyle
  \operatorname{Tr}(T/\|T\|)^M-1
    \le \frac{\exp\{ C\,\operatorname{sech}((2m-2)h)\}}{1-\delta}-1 .
 }                                                                         \tag{2}
$$
As usual $r=0$ can use every positive upper. The right side allows any available upper on $\delta<1$. The point of using the thermal law is to charge states whose stationary weight is tiny but whose return is large.

**Proof.** Write $D=\mathbf1_G B\mathbf1_G$ as an integral operator. It is bounded, symmetric and Hilbert–Schmidt. Even without positive semidefiniteness, $\|D\|\le\|Q\|$ by bounding absolute matrix elements with $Q$ and absolute test functions. By direct integration
$$
             \operatorname{Tr}D^{2m}=(1-\delta)\operatorname{Tr}T^M .
$$
In $K=D^{2m}$ on $G$ vary the initial and terminal raw factors by (1) independently, holding the unmodified interior fixed. The resulting path between boundary fields has all the four-arc tests needed in [PB55 §§2–3](pinned55.md), because a block of four arcs touches at most one end. The pinned chain has positive bounded density above and below against product restricted Haar at fixed regulator. Thus the first and last free rows have maximal correlation at most $\operatorname{sech}((2m-2)h)$.

The first logarithmic derivative of a boundary factor is $A(z)=\log B(x',z)-\log B(x,z)$, and analogously $A'$ at the other end. Remove the spatial half-weight difference, constant in $z$. The rest has magnitude at most $C$. Indeed the ratio of the two unmodified raw integrands after this removal is bounded between $e^{-2\beta N}$ and $e^{2\beta N}$ by the first temporal crossing alone. The conditional weights add at most $\log(1/\xi)$ in either direction. Thus the logarithmic derivative is bounded after the subtraction, even for a discontinuous rule. The second derivative of the log path integral in that parameter equals $\operatorname{Var}A$. Integrating in that parameter costs at most $2C$, the range of the first derivative. The mixed derivative is $\operatorname{Cov}(A,A')$. Integrating over both parameters and using the correlation bound and Cauchy gives rectangle cost at most $2C\operatorname{sech}((2m-2)h)$. As in PB55 §4, use symmetry, then $\sqrt{K(x,x)}$ as a Rayleigh test and the bound on $\|D\|$. This proves (2) with no replacement of the vacuum. Diagonal trace identities follow by splitting the path in half and squaring in Hilbert–Schmidt norm, without a continuity assertion for arbitrary measurable weights.

For example, with a common margin, $aj\le D_0$, $m/\log(2+\beta j)\to\infty$, $\log C=o(m)$ and $\delta\le e^{-2\lambda m+o(m)}$ for $\lambda>0$, the right side is at most $e^{-2m\min(h,\lambda)+o(m)}$. The fixed-$\beta$ enlargement of [HD54](hard54.md), law comparison of [PE55](period55.md) and [PB55 §5](pinned55.md) then give a rate at least $\min(h,\lambda)/D_0$ on the entire orthogonal complement in any common matched scaling limit there. The order is the full spatial limit at each regulator and then matched cutoff removal. The same fixed physical loss applies after any wait, by applying the contraction on the full space to the waited vector. This uses the hypotheses of those three arguments, including matching and totality for the limiting statement. It would exclude another invariant on that law. Neither the angle margin nor nontrivial Yang–Mills matching is established.

## 3. An explicit Wilson deletion large enough to remove clusters

Use $V=Mn^3$, $\beta\ge2$, $H_p=1-\operatorname{Re}U_p$ with half trace, and set
$$
 c_V=62+6\log\beta/V,\qquad b=\beta\eta/12-c_V/6-2\log20 .
$$
Join distinct plaquettes sharing a link. On the full thermal torus, for $b>0$, $k\ge1$,
$$
 \Pr_M\big\{\exists\text{ connected }A,\ |A|\ge k,\ 
                  \sum_{p\in A}H_p\ge\eta|A|\big\}
 \le \frac{6V e^{-b k}}{1-e^{-b}} .                                       \tag{3}
$$
This makes **no** independence assumption on plaquettes or on neighboring bad links.

Here are constants for the proof. With all action constants included, gauge a spanning tree and constrain all $3V+1$ remaining links to geodesic radius $1/\sqrt\beta$ about identity. Their individual probability is at least $\beta^{-3/2}/12$ by $\sin t\ge2t/\pi$ up to $\pi/2$. Every plaquette then has $H_p\le8/\beta$. Thus
$$
 Z(\beta)\ge e^{-48V}(\beta^{-3/2}/12)^{3V+1}.
$$
For the upper bound use the triangular construction of [H17, “A triangular set of Haar coordinates”](heat17.md). Its $3V-3$ independent plaquettes under the reference product Haar follow by eliminating transverse links successively up the nonwrap layers, then temporal wrap links down a base tree, and recursing on the base. Dropping the rest gives
$$
 Z(\beta/2)\le(3\beta^{-3/2})^{3V-3}
$$
since the $H$ density is $2\sqrt{2H-H^2}/\pi$ and its Laplace integral at $\beta/2$ is at most $4\beta^{-3/2}/\sqrt\pi$. Hence $\log (Z(\beta/2)/Z(\beta))\le c_V V$.

Apply [EN55 §1](entropy55.md)'s layer trace Hölder successively along all four axes, now of lengths $M,n,n,n$. For one orientation and any specified set $S$, positive transfer factors give $E_M e^{(\beta/2)\sum_{p\in S}H_p}\le e^{c_V |S|}$. Indeed the fraction of resulting full patterns is $|S|/V$ and reducing one orientation everywhere costs at most the full ratio above. Hölder across six orientations therefore gives $E_M e^{(\beta/12)\sum_{p\in A}H_p}\le e^{c_V|A|/6}$. A connected set of size $s$ can be encoded by a rooted traversal of a spanning tree of length $2(s-1)$, with at most 20 choices per step and $6V$ roots. Its visited vertices recover the set. Exponential Markov and a geometric sum give (3).

In each arc take $W=\xi$ on seeing such a set wholly in the arc, otherwise one. One may also delete a row if it contains such a spatial set. The event of **any** penalty or deletion is contained in (3), even with end faces shared. Thus with
$$
 k=\left\lceil(2\lambda m+\log(6V/(1-e^{-b})))/b\right\rceil,\qquad
 \xi=e^{-m},
$$
the thermal price is at most $e^{-2\lambda m}$. In the scaling above for fixed $\eta>0$, $\beta\to\infty$, one has $k=O(1+m/\beta)$. This does not assert hard exclusion on the penalized arcs. The price stays the same for **any smaller positive** $\xi$, subject to the explicit change of $C$ in (2).

In particular suppose an arc contains all six incident plaquettes of each of $s$ links, with the links connected by sharing plaquettes. If every normalized staple sum there (sum of six unit quaternions without $\beta$) has norm at most $q<6$, then the union of those plaquettes is connected. At each link its six actions sum to at least $6-q$. Every plaquette is counted at most four times and the union has size between $3s/2$ and $6s$. Its mean action is at least $(6-q)/24$. Thus the rule with this $\eta$ penalizes every such cluster with $3s/2\ge k$. Isolated stars, seam-straddling clusters, smooth fields with slow coherent directions and possible low-action topological histories still require control. In particular [ST55 §5](staple55.md)'s barrier for the worst influence of each individual link does not disappear by proving (3).

**Hard deletion in the interior.** One may instead forbid the exceptional connected sets entirely in the strict interior of each arc, testing only faces containing no spatial link on its two end rows. Then $W$ is an indicator independent of the endpoint variables as a function on the raw integration coordinates. A neighborhood of the all-identity interior passes. The retained integral therefore has a positive lower bound at each fixed regulator, uniformly in the endpoints. The ratio in the derivative proof of (2) now uses the **same** restricted integration domain on both sides. One can use $C=2\beta N$ with this hard deletion. It can be combined with the soft rule at the ends, in which case use the original $C$. If only interior cuts are made, the geodesic argument of PB55 §4 also works with $C=(\pi^2/3-1/2)\beta N/2$ provided the test with an arbitrary unrestricted exterior endpoint on one side is used. The differentiation only sees the unmodified boundary crossings. This last version can keep a hard restriction $G$ on all free stride rows and on the trace rows. It does not require the geodesics themselves to stay in $G$.

## 4. Two opposing tests of the price

* For §1 take $j=m=L$, $\tau=1$, and retain the common label only. From the diagonal of $P_{2m}$ the probability at a given **thermal** row of a rare label is at most $\epsilon+4L e^{-2mL}$, since the trace is at least one. Thus $\delta\le2m(\epsilon+4L e^{-2mL})$. The hidden arc entries on the retained states lie between a constant $a_*=(1-e^{-L})(1-\epsilon)/(4L)$ and $a_*+e^{-L}$. Consequently the conditional middle density given its neighbors, relative to uniform, lies between $(1+\rho)^{-2}$ and $(1+\rho)^2$ with $\rho=e^{-L}/a_*$. Its marginal satisfies the same bounds, also under (1). By Cauchy the centered conditional expectation norm is at most $(1+\rho)^4-1=o(1)$ using the density relative to that marginal.
* For the independent visible bit write $x=e^{-1}$, $J=\operatorname{arctanh}x$. Conditional on the midpoint sign $u$ the mean first sign is $\tanh(Ju+v)$ for its external field $v$. Its slope on $u=\pm1$ is at most $x$ by the hyperbolic addition law, and equals $x/(1+x^2)$ at $v=\pm J$. The returned midpoint prediction is $x/(1+x^2)$ times the neighbor sum. Thus even with the tilt on one side the squared angle is at most $x^2(2+x^2)/(1+x^2)^2<1/2$. The product refresh has the larger of the two squared angles by independence and tensorization on the centered complement. For this finite control the proof of (2) uses $C=2J+\log(1+\rho)$ by entry ratios. Hence the modified criterion passes where the original uniform and reciprocal conditions fail. With $p$ independent copies both $C$ and the upper for $\delta$ cost at most a factor $p$, and the trace itself is raised to the power $p$. Shared conditioned samples cannot justify these product formulas.
* In the opposite direction let a hidden, rare **bit** alone refresh at rate $u_L>0$ with equilibrium rare mass $\epsilon$. If $mu_L\to0$ and $\tau=1$, deleting the rare label has stationary cost $\epsilon$ per row, yet its thermal cost is at least the probability of deletion at one row,
$$
         \frac{\epsilon+(1-\epsilon)e^{-2mu_L}}{1+e^{-2mu_L}}\to1/2.
$$
More generally for $u_L\to0$ this is at least $\tfrac12 e^{-2mu_L}$, preventing any fixed exponential in $m$. The limit of the one-row formula at zero rate is also $1/2$ even though strict positivity then fails. Any scheme obeying (2) with subexponential prefactor and a fixed angle margin must fail some input for a collapsing energy, since the true trace includes that level regardless of overlap.

[Reproduction](rare55.py) · [output](RARE55.txt). The computations include the antipodal bridge weight, a nontrivial deleted kernel, the boundary tilts, the normalization error from charging stationary mass alone and the Wilson action constants. The estimates in §3 are on the real periodic Wilson measure. They leave open the operator norm of the middle prediction under (1), including for smooth coherent fields, weak individual stars and directions missed by any packet.

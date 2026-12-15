# Two Perron comparisons for rectangular moments and the neutral seed

OpenAI Codex martingale worker, 15 December 2026. Working argument for pure isotropic Wilson $SU(2)$ in four dimensions. We use the hypothesis being tested to compare *each orientation separately* with a reversible chain. This bypasses the need to prove a uniform Markov inequality for periodic bridges.

## Result and dependence

For every sufficiently large $n$ at any coupling passing (J9.1) of [joint9](joint9.md),
$$
                       \beta\le C n^3 (\log n)^{11/2}.                \tag{P13.1}
$$
We use [local9](local9.md), the Wilson packet and moving frame of [ward10](ward10.md) and [signed11](signed11.md), the planar sum argument in [stokes11](stokes11.md) and the Ward expansion of [chain12](chain12.md) with the derivative refinements of [mixed12](mixed12.md). Unlike the unconditional packet estimates, the new estimates use the passing seed throughout. The comparison can require very large periods at fixed $n,\beta$. They do not give a lower bound on the passing coupling.

## A reversible estimate

Let $Z_i$ be a stationary reversible Markov chain with conditional expectation operator $P$, and $f$ a bounded Euclidean vector. For $p\ge2$ write $d=\|f(Z_1)-f(Z_0)\|_p$. Then
$$
              \|f(Z_b)-f(Z_0)\|_p\le (2\sqrt{(p-1)b}+1)d.            \tag{P13.2}
$$
Here are details of the forward and reverse martingale argument. Put $f_i=f(Z_i)$, $g_i=(Pf)(Z_i)$. The differences $f_i-g_{i-1}$ in forward order and $f_{i-1}-g_i$ in reverse order are martingale differences by the two Markov properties. Each has norm at most $2d$ by conditional Jensen, since $\|f_i-g_i\|_p\le d$. The forward sum minus the backward sum is $f_b+g_b-f_0-g_0$. Add $(f_b-g_b)-(f_0-g_0)$ to recover twice the desired difference.

For a past-measurable partial sum $S$ and next martingale difference $D$, the function $h(t)=(\sigma+\mathbb E|S+tD|^p)^{2/p}$ for $\sigma>0$ has $h'(0)=0$ and $h''(t)\le 2(p-1)\|D\|_p^2$. Indeed the outer power has nonpositive second derivative, the inner second derivative is at most $p(p-1)\mathbb E[|S+tD|^{p-2}|D|^2]$, and Hölder cancels the remaining power. For $p=2$ take the zeroth power as one. Integrate to $1$ and let $\sigma\downarrow0$. Iteration gives squared norm at most $(p-1)$ times the sum of squared difference norms, which proves (P13.2).

## Temporal gauge on an interval

Take the stationary infinite-time Perron process on a finite spatial torus of side $L$, with any one of the axes as time. For a slab of $b$ steps the boundary weights are the same normalized Perron vector $\Omega$ on both ends. Let $K_0(U,U')$ denote the ordinary unprojected symmetric transfer kernel, with both halves of the spatial weight, the temporal product comparing spatial link matrices at adjacent slices, and division by the top eigenvalue of the ordinary gauge-projected transfer. The gauge projection is averaging the vertex gauge action on the second slice. Since $\Omega$ is gauge invariant, $K_0\Omega=\Omega$. The kernel
$$
                  P(U,dU')=K_0(U,U')\Omega(U')dU'/\Omega(U)
$$
is Markov and reversible for $\Omega^2 dU$. The positive continuous $\Omega$ has no zeros at fixed finite volume.

To obtain this chain in the slab, condition on all temporal links and perform the successive slice gauge changes by the temporal transports from the initial slice, starting with identity. Each change preserves spatial Haar measure. All temporal links become identity and the boundary weights are unchanged. The resulting conditional spatial density is the product of $K_0$ with the two end vectors, independent of the chosen temporal links. It is exactly the joint law of the stationary chain just described. There is no closing link on this interval. In this gauge, for $f$ the ordered spatial path along $a$ straight links, its endpoint chord length is $|1-W(a,b)|$ for the rectangular holonomy. This use of an open path inside the chain does not require gauge invariance of $f$. Only the chord norm is transferred between laws.

## Return to the actual periodic integral

Fix a passing $n,\beta$ with $\lambda=\sqrt\beta\ge2$, an integer maximum length $M$ and a real maximum moment order $p_*\ge4$. Take sufficiently large even $L$ at these fixed parameters. In the periodic law $\mathbb P$ we claim
$$
         \|1-W(a,b)\|_{p,\mathbb P}
                  \le C p^{3/2}\sqrt{ab}/\lambda
      \quad (1\le a,b\le M,\quad 2\le p\le p_*).                    \tag{P13.3}
$$
All orientations and translates are allowed. By (L9.1) for the single mark $2^{-p}|1-W(a,b)|^p$ the difference of its expectations between the periodic law and the indicated Perron law is at most $\tau=C\sqrt{(M+n)/L}$. The rectangle includes its link endpoints, is contractible and fits in the spatial reflection halves after translation for $L\ge 32(M+n)$, with width at most $M$. Joint9 and local9 apply in each direction by the isotropic cube symmetry. Choose $L$ also at least $\log\beta$ and so large that $2\tau^{1/p_*}\le\lambda^{-1}$. Thus each compared $L^p$ norm differs by at most $\lambda^{-1}$ since $|x^{1/p}-y^{1/p}|\le |x-y|^{1/p}$ for nonnegative $x,y$.

First consider the width-one rectangle with long side $a$ as time. Compare its single-step reading from (S11.2) with the Perron one, use (P13.2) and transfer back, obtaining $\|1-W(a,1)\|_{p,\mathbb P}\le Cp\sqrt a/\lambda$. Next take $b$ as time and repeat from this estimate. This proves (P13.3). We have neither taken simultaneous temporal gauges on the torus nor compared the open path values themselves. The cost of the change of orientation has been paid in moments of bounded gauge-invariant marks. All estimates below are under the original periodic Wilson normalization.

## A logarithmic number of Ward steps

Put $J=\log(2m)$ for dyadic $m$, $N=\lceil J\rceil$, and take
$$
 R\asymp m^{3/2}J^{-3/4}\ \text{dyadic},\qquad
 B\asymp N R\ \text{dyadic},\qquad
 \lambda\ge C_0 m^{3/2}J^{11/4}.                                    \tag{P13.4}
$$
Use $B$ for the outer grid side, a large enough dyadic multiple of $R$ to accommodate all $N$ steps with margins as in chain12. Use the offset of (T12.2) in [third12](third12.md), keeping the prescription for seam avoidance up to spacing $B/4$ (reduce the multiple of $4m$ modulo $B/4$ and subtract from $-B/2-2m$). The dyadic divisibility there holds since $B=o(m^2)$. The coarsest seams are subsets of the grid of spacing $B/4$. Use (P13.3) with $M$ a sufficiently large constant times $B$ and $p_*=8N$. Take $L$ large enough for these choices. The radius $R$ is used for the initial Green cutoff and every singleton cutoff. All constants below are absolute once the profiles and geometric margins are fixed.

For the edge closure $V$ of smallest common side $s$ the sorting argument of (W10.7) now gives
$$
                        \|1-V\|_p\le C p^{3/2}s/\lambda.
$$
Indeed its segments have sum of square roots at most $C\sqrt s$ and a pair crosses at most once. This includes the analogous discrepancy loops on squares of stokes11 at side $s$. Use $a_x,s_x$ of chain12, with the fixed local enlargement. In particular $\|a_x\|_p\le Cp^{3/2}s_x/\lambda$. For every singleton residual $q_y$ of (C12.4) we obtain
$$
                  \|\langle q_y,F\rangle\|_2
                          \le CJ(1/R+1/\lambda).                    \tag{P13.5}
$$
In the aligned-square recursion each product term times $\lambda$ now costs $Cs^2/\lambda$ in $L^2$ by the fourth moments of both factors. The areas add across generations, giving $C(s+Js^2/\lambda)$ for a square sum including its boundary. At dyadic size $s\le R$ only $O(R^4/s^2)$ aligned squares are needed **for that center**, with coefficients at most $CsR^{-5}$ by the mean differences in stokes11. Sum $C(1/R+Js/(R\lambda))$ over sizes. This estimate is uniform in the choice of center. We pair in expectation before summing the deterministic weights, so no norm of a supremum is needed.

Use the notation $K,w$ of chain12 and $W_0(x)=m^2/(m+|x|)^3$. The log accounting on this grid is
$$
 \sum w s\le C m^3J,\qquad
 \sup K*s\le C B J,\qquad
 \sum_y W_0(y)s_y K(y-u)\le CJ m^2/(m+|u|)^2.                     \tag{P13.6}
$$
In fact a ball at $u$ of radius $d\ge1$ has sum of $s_y$ at most $C(d^4 J+d^3(m+|u|))$ by the seam count in third12. This gives the first two bounds by shells. For the last use (M12.5), where shells up to $D/2$, $D=m+|u|$, give at most $CDJ$ for $K*s$ there, and $\sum_{|y|\le 2D}W_0(y)s_y\le Cm^2 D J$. The farther shells decay geometrically. Summing the last bound over a monotone path costs $CmJ$.

No random cutoff is used. Repeat the finite expansion of chain12 with $k=12$, $\chi=1$. Keep explicit the weight at depth $j$,
$$
                  C^j w(x_1)\prod_{i=2}^j K(x_i-x_{i-1}),
$$
on $j$ transport factors bounded by $C a_{x_i}$ and one scaled field at $x_j$. Each continuation uses the same singleton kernels with bounds independent of $R$, a fixed neighborhood of its new field, and a fixed number of orientation, color and local word choices. Each bounded offset costs a constant at that step by centering the next singleton at its actual field site. No derivative is continued. Thus multiplicity and kernel constants are covered by $C^j$ and at most $j$ choices of differentiated coefficient at stopping.

In expectations use Hölder at order four on at most two retained transport factors and $8N$ on every eliminated one, leaving room for one further $L^4$ multiplier, or one $L^2$ multiplier if retaining only one factor. Each eliminated site costs at most
$$
                          \alpha=C_1 J^{5/2}B/\lambda
$$
with $C_1$ large enough for all fixed per-step factors. For an interior site use $K(x-v)K(v-y)\le 8 K(x-y)(K(x-v)+K(v-y))$ and (P13.6). A terminal site costs the same by direct summation. A prefix site weighted by $W_0$ can be removed preserving $W_0$ at the next site, using the split in mixed12 with $s_v$ instead of $a_v$ and row bound $CBJ$. In detail, for $|v|\ge|y|/2$ or $|y|<m$, use $W_0(v)\le 8W_0(y)$. Otherwise $W_0(v)K(y-v)\le C K(v)W_0(y)$. In all three eliminations the moment loss is $C J^{3/2}/\lambda$ times $s_v$. Take $C_0$ large enough that $\alpha\le e^{-4}$ in (P13.4).

## Stopped terms and derivative audit

The outer costs before the chain are at most
$$
 C\left[m^2(m/R)^{12}+m^3/\lambda^2 + mJ/\lambda
            +(m^2/\lambda)(J/m+Jm/\lambda)\right].
$$
These are the initial packet, cube real, local derivative and frame errors of third12. For the frame one can use the aligned-square argument of (P13.5) at scale $m$ with the deterministic aligned-cell oscillations from third12. All four vanish. At depth $j\ge1$ the mass retaining just the first factor is bounded by $C(m^3J/\lambda)\alpha^{j-1}$. Summed over $1\le j<N$, the residual and cube costs are therefore at most
$$
 C\frac{m^3J}{\lambda}\left[J(1/R+1/\lambda)+R/\lambda^2\right].
$$
Use (P13.5) and the bounded sixth moments of scaled faces for the cubic real remainder in $L^2$. The additional kernel in that remainder sums to $CR$ by its support. The unexpanded field at $N$ has bounded second norm and costs $C(m^3J/\lambda)\alpha^{N-1}=o(1)$.

At each singleton derivative the $1/\lambda$ prefactor is included as follows.

* For the packet local insertion in $D_{b_y}F/\lambda$ use $db_y$ plus $CK(z-y)a_z$ as in third12. The former has $\ell^1$ norm $CJ$, the latter can be summed over $z$ at cost $C\alpha$ by the same terminal estimate. With packet supremum $C/m^2$ the summed cost is $C(mJ/\lambda)(J+\alpha)$. For the packet frame term remove the prefix leaving $W_0(y)s_y/\lambda$ at the last site and the factor $\alpha^{j-1}$. Use (P13.6) along the packet path and the packet $\ell^1$ norm $Cm^2$. This costs $C m^3 J/\lambda^2$ summed over depths.
* The last coefficient derivative has the same-color cancellation of (W11.7), so after summing it contributes at most $C m^3 J/\lambda^2$. The other coefficient derivatives have only the path bound $C H_v(y)$ of chain12. Collapse the intermediate sites retaining the first, differentiated and last sites, counting the first once if differentiated. The two sums of (C12.5) are at most $Cm^3 J^2$ and $Cm^3 B J^4$, respectively. For the first, on the distance shell $d$ the path sum costs $C M_v(d)/d$ and $\sum_v w(v)M_v(d)\le C m^3 dJ$ by the inflated seam count there. For the second use the reserve in mixed12. Uniformly in $x$, $\sum_v K(x-v)M_v(d)\le C B d J^2$ by summing shell sizes $u\ge d$ using the bound $C(u^4 d J + u^3 d B)$ for the inflated seams, and the crude $CB$ for $M_v(d)$ at shorter distances. Sum over $d$ and use $\sum w s\le Cm^3J$. With the two endpoint moments at order four in the second case, the total costs are $C m^3 J^2/\lambda^2$ and $C m^3 B J^4/\lambda^3$. Indeed $\sum_{j\ge2}\alpha^{j-2}$ and $\sum_{j\ge3}j\alpha^{j-3}$ are bounded. No derivative of a random restriction occurs.

At (P13.4) all these costs vanish except $C m^3J^2/(\lambda R)\le C'/C_0$. Thus the characteristic approximation error is at most $C'/C_0+o(1)$ by the integrating factor as in chain12. The covariance margin after the two independent color averages on one Wilson sample is strictly positive for the fixed profiles by ward10. Choose $C_0$ sufficiently large before choosing $m$. This gives covariance at least $D>0$ at a free gap at least $m$. Taking the first dyadic $m\ge A n$ with $e^{-A}<D/2$, the periodic upper bound from (L9.1) and (L9.2) contradicts this for arbitrarily large even $L$ at fixed passing parameters. This proves (P13.1).

## Tests and limitations

The [finite checks](mart13.py) test the forward and reverse decomposition, an irreversible counterexample and the scale balance. A projection onto neutral states is used only through local9, never to assert independence of two neighboring pieces of the same path. The two changes of viewpoint use the same normalized periodic law with errors paid separately. Independent replication of $h$ samples multiplies the characteristic comparison error by at most $h$ by telescoping. Repetition on the same sample instead changes the frequency. On the Gaussian massless control of ward10 the signal is present without a transport error, so a positive signal at this short distance does not force a physical mass. The argument does not prove a passing seed at any matched physical scale, a nontrivial limiting local field, vacuum uniqueness in the intended theory or a spectral edge for it. A useful next target is a signed improvement on the non-terminal $m^3/\lambda^2$ errors, where the two-factor cancellation would have to go beyond an absolute derivative estimate.

## Search and source continuation

The search covered branch notes, open repository PRs on Wilson martingales (none found), weak-coupling Wilson perimeter estimates and [Naor, Peres, Schramm and Sheffield on Markov type](https://arxiv.org/abs/math/0410422). The needed elementary martingale inequality is proved above. No claim about the periodic law being a stationary interval chain enters.

Reused [the OpenAI record](reading-openai.md), revisiting the pinned Euclidean intro 12–118, Arithmetic 432–520 and 6991–7084, Adelic 368–459, Simultaneous 683–780 and Dedekind 444–512, 2170–2220, 5813–5876 on 15 December. The common-label and abelian code formulas give logarithmic cut prices. The arithmetic rank argument separates a surviving minor from norm loss by divisibility. The adelic comparisons charge finite losses against infinite norms with compatible restrictions. Keeping a difference digit fixed in the Dedekind example preserves a choice that fixing both operands loses. In the present test the common object across directions is the bounded chord law on the cube. Each comparison keeps the same link labels and normalization. Taking moments of order $p$ amplifies the comparison error to $2\tau^{1/p}$, so changing the order of volume and replication would need a new bound. There is no integral height here.

Separately [Alpöge's outline](https://alpo.ge/remark.pdf), p. 4 items 8–10, 12, 14–16, motivates retaining the common period while charging repeated lifts and averaging. We explicitly count insertion choices and the changing cost of Hölder above. In the distinct December Alpöge–Anonymous–Claude project we used [the saved unofficial mirror](reading-alpoge.md), revisiting M40988, M29208, M71675, M62381, M98999, M13249 and the reduction via M18855, M48857 and M64602. We followed M64602 w510574 to M42408 w409637 (one common limiting constant and weighted integrability for **every** exponent below the input exponent, with the last estimate separating two exponential tails) and M85263 w458222 (the weighted transform and the algebra restoring the prime series minus its pole on real part greater than one). The first still takes w238839 and share and prime-set hypotheses. The second requires weights and mean in the unit interval. This was a partial inspection with no archive comparison or independent verification of the arithmetic inputs. The Wilson estimates use neither an arithmetic continuation theorem nor a lifting hypothesis.

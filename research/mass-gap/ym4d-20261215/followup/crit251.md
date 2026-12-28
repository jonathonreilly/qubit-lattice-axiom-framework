# CW251. A binary test on short blocks of Wilson directions detects the entire slowest level

28 December 2026 UTC. Use the exact setting of [GH250 §§1–3](gauge250.md), including the unprojected crossing, both spatial half weights and (3) with its spatial prior $\alpha$. On polynomial sides at logarithmic running we can test the full edge by two **positive** constrained partition functions for the same directions and finite-range interaction used there. This needs no upper on the physical heat, no separation of the first levels and no minimum overlap or vacuum probability. The needed estimate on the constrained integrals is open.

## 1. The test

Take even $b\ge4R+4$, $R\ge1$, with $C N\beta\theta^{R-1}\le\log 2$ for a sufficiently large absolute $C$. Partition each $S^3$ of directions by the same finite Borel grid with chord diameter at most $h$ where $2(2R+1)NK\beta h\le\log 2$. A maximal $h/2$-separated net with nearest assignments and fixed ties gives at most $C h^{-3}$ symbols, by disjoint small balls. Test any reversal-invariant set $A$ of the binned direction blocks $U_{-R:R}$, including all spatial links. Its complement uses the same grid.

On a circle of length $kb$ with $k\ge 4$ even, mark centers $0,b,\ldots,(k-1)b$. Let $D_k(A)$ be the probability under the normalized direction integral $A_{kb,R}$ of GH250 that **all** marked blocks lie in $A$. Only the test is binned. Keep the continuous directions, true submeasure $\alpha$ and all $L_{ij,R}$ also across the block boundaries. Define
$$
 H_k=\max_A\min\{D_k(A),D_k(A^c)\}^{1/k}.
$$
This uses a single circle per probability, with a common choice at every mark. It is not a product of probabilities from independent circles.

Let $r$ be the second eigenvalue in Perron units of the **capped unprojected** transfer obtained by replacing $e^{-W}$ by the middle density of GH250 (3). Put $d=b/2-R$, $\eta=C bN\beta\theta^R$, and $B=\log\operatorname{Tr} M^{2b}$ where $M$ is the stationary Markov conjugate of that transfer. With an absolute $C$,
$$
 e^{-\eta-B/k}\big[r^b-C(R+1)(1-r)r^{2d}\big]
 \ \le H_k\le\
 e^{\eta+B/k}\left(\frac{1+r^{2d}}2\right)^{1-2/k}.                 \tag{1}
$$
One may always use $B\le C(\beta N+\varepsilon)$ by the bounded action and (3). Indeed the capped kernel lies between $e^{-4\beta N-\varepsilon}$ and one, so use the constant trial for the Perron root and the squared kernel integral for the trace at two. No assumption on the Gibbs state at a growing physical time is made.

## 2. A multiplicative comparison at the middle

Use the capped stationary chain $X_j$. Attach directions at each time, independently given all rows, by the posterior in GH250 (3) with the actual middle density as denominator. Given the directions throughout $[-R,R]$ and the two exterior rows at $\pm(R+1)$, the rows inside have exactly the independent link chains of GH250 §3, including couplings to the exterior. Both Perron factors cancel. Denote the middle row by $X_0$ and the observed binned block by $U$.

Uniformly over the exterior rows and the continuous directions giving the specified $U$, the conditional densities of $X_0$ differ by factors at most four. To verify the exterior cost for a single link, fix its central value $x$ and change one exterior end along the chord. The derivative of the log of the **normalized** density at $x$ is $\beta$ times the displacement dotted with the difference between the adjacent-site mean conditional on $x$ and the unconditional one. Compare across two central values by the conditional-update argument of GH250 §3 on the intervening $R$ sites. The changed central boundary has effect at most two at its nearest site, and the far endpoint is $R-1$ steps away. Summing the powers of the influence matrix gives at most $2\theta^{R-1}/(1-\theta)$ in norm, testing every unit linear functional. This covers ends in the unit ball. Integrate both changes and sum the log cost over links. The first size condition gives a factor two. At fixed ends the change of direction within the bins changes the full log weight by at most $(2R+1)NK\beta h$, hence normalized densities by another factor two, including after marginalization.

Consequently for any real stationary second-norm unit $u$,
$$
 E\operatorname{Var}(u(X_0)\mid U)
 \le 4 E|u(X_0)-u(X_{-R-1})|^2
 \le 8(R+1)\langle u,(I-M)u\rangle .                              \tag{2}
$$
Indeed the conditional law of $X_0$ given $U$ is a mixture of the compared laws. Bound its variance by the squared error at the number $u(X_{-R-1})$ for each exterior, then compare densities and integrate. The last step uses $1-x^{R+1}\le(R+1)(1-x)$ on $[0,1]$. This is relative even for units supported on very rare sets.

## 3. Two signs without a spectral isolation assumption

For a marked event $A$ use the symmetric operator on stationary rows
$$
 \langle f,W_A g\rangle=E[1_A(U) f(X_{-b/2})g(X_{b/2})].
$$
Its kernel is nonnegative and bounded by that of $M^b$. Symmetry follows from reversibility and reversal invariance. Positive semidefiniteness of $W_A$ is **not** required. For $Jf=f(X_{-R})$ in the path space, the Markov property on the two exterior intervals, $2|xy|\le x^2+y^2$ and reflection give
$$
 \|W_A\|\le\|1_A J M^d\|^2\le r^{2d}+(1-r^{2d})\Pr(A).
$$
Indeed $M^{2d}\le r^{2d} I+(1-r^{2d})|1\rangle\langle1|$ and $J$ is isometric. Apply the same bound to the complement, giving the smaller norm at most $(1+r^{2d})/2$.

For $r>0$ take a real centered second eigenfunction and normalize its positive and negative parts **separately** to nonnegative units $u_+,u_-$. For every integer $j\ge0$, $M^j u_\pm\ge r^j u_\pm$ pointwise by positivity and the eigenfunction equation, as in [NT238 §3](nodal238.md). In particular both Dirichlet costs in (2) are at most $1-r$. Predict each unit by $a_\pm=E[u_\pm(X_0)\mid U]$ and take $A=\{a_+\ge a_-\}$, using reversal-invariant versions. Write $A_+=A$, $A_-=A^c$. Since the actual parts are disjoint, on the wrong decision for a sign its squared value is bounded by twice the sum of the two squared prediction errors. Thus
$$
 E[1_{A_\pm^c} u_\pm(X_0)^2]\le C(R+1)(1-r).
$$
The bound persists at times $\pm R$ by the same displacement estimate as in (2) and the squared triangle inequality. With $u=u_\pm$ and $E_*=A_\pm$, condition on the two exterior intervals again to get
$$
 \|W_{E_*}\|\ge r^{2d} E[1_{E_*} u(X_{-R})u(X_R)]
 \ge r^{2d}\big[r^{2R}-C(R+1)(1-r)\big].
$$
The last loss bounds the discarded product by half the sum of the discarded squares. No choice among degenerate second eigenfunctions matters. At $r=0$ the lower in (1) is trivial.

## 4. Close every restricted trajectory with its actual normalization

For the exact capped circle the event probability equals
$\operatorname{Tr} W_A^k/\operatorname{Tr} M^{kb}$, by multiplying the marked kernels, with the Perron ratios telescoping on closure. No marks touch a joined endpoint. If $w=\|W_A\|$, then
$$
 w^k\le\operatorname{Tr}W_A^k\le w^{k-2}e^B,\qquad
 1\le\operatorname{Tr} M^{kb}\le e^B.
$$
Use even $k$ and $\operatorname{Tr}W_A^2\le\operatorname{Tr} M^{2b}$ by kernel domination. GH250 §3 compares the exact capped circle to $A_{kb,R}$ **pointwise on all directions** with log cost $CkbN\beta\theta^R$. Apply this separately with and without the restrictions. After taking roots this costs $\eta$ with an enlarged constant. Null restrictions have zero mass on both sides. This proves (1).

## 5. Order of limits, controls and decision

At $\beta\asymp\log m$, $s/m\to\infty$, $s\le m^{b_0}$, choose even $b\sim m$, $K$ fixed large and $R=\lceil C'\log m\rceil$ so $b\varepsilon+\eta=o(1)$. Take even $k$ with $k/V\to\infty$. Indeed [CL216 (1)](close216.md), GH250 (1) and comparison of the capped kernel give
$
 B\le C V+\tfrac92\log\beta+C V e^{-2cb/\beta}+2b\varepsilon
$
for $2b\ge\beta$. The unnormalized capped trace only decreases while the capped Perron root is at least $e^{-\varepsilon}$ times the true one by a positive Rayleigh trial. This needs no bound of the order in GA30.5. The capped and true unprojected kernels differ by pointwise factors in $[e^{-\varepsilon},1]$. Absolute-value domination in the bilinear form bounds their operator difference by $(1-e^{-\varepsilon})$ times the true norm. Both Perron normalizations together cost at most $2(e^\varepsilon-1)$ in operator norm. GH250 §1 bounds all unprojected noninvariant gauge types by $e^{-c/\beta}$, before the cap. Thus for $q$ the second level in Perron units on the **true gauge-invariant space**, both $r^b$ and $r^{2d}$ equal $q^b+o(1)$, by $\sup_{0\le x\le1} x^{2d}(1-x)\le1/(2d+1)$. In particular
$$
                         q^b-o(1)\le H_k\le (1+q^b)/2+o(1).       \tag{3}
$$
No fixed-$K$ spatial-first conclusion is claimed.

A uniform $H_k\le1-c$ would give the same fixed fractional loss up to $o(1)$ on every centered state after **any** wait, measured relative to its remaining squared norm in the Rayleigh quotient. Nonzero denominators only. With a common total unselected match at fixed physical times, including the constant and centered Gram functions, this passes by density to a simple vacuum and physical lower edge at least $-\log(1-c)$. Such a match is not proved. In particular the converse for a chosen subalgebra can fail when finite-side levels disappear in that limit. No inference from small absolute correlations to ratios at vanishing overlaps was used.

In a two-state comparison with stationary masses $p,1-p$, transition $r I+(1-r)\Pi_{\rm const}$ and exact central labels, the two single-label restricted rates are $p+(1-p)r^b$ and $1-p+p r^b$. Thus the upper in (3) is sharp at $p=1/2$ and the lower is approached at $p\downarrow0$. A static bit gives one and a bit with $r=e^{-1/m^2}$ tends to one even when its overlap vanishes. Tensoring independent bits with $r_j=\exp[-2\pi|j|/(mL)]$ for $0<|j|_\infty\le L=s/m$ forces the best rate to one by the lightest bit. Adding one to every physical energy instead keeps the rate at most $(1+e^{-1})/2+o(1)$ by the general upper. These are controls with different dynamics. The cyclic moment bound requires $k$ large enough to absorb its own trace in each comparison.

Compare [TP25 §§1–3](tensor25.md), [TE27 §4](tensor27.md), [BN215](bins215.md), [NT238 §3](nodal238.md) and [AR250 §5](all250.md). The new step links the two nodal parts to **binned directions of the spatial prior** in a single restricted cycle. For the partition idea see Laurent Miclo, [On hyperboundedness and spectrum of Markov operators](https://perso.math.univ-toulouse.fr/miclo/files/2012/04/hyperboundedness.pdf#page=11), §4 (12), pp. 10–11, and Matthias Hofmann, James B. Kennedy and Hugo Tavares, [Spectral minimal partitions of unbounded domains](https://arxiv.org/pdf/2510.00811#page=32), Example 6.10. Their two-domain test uses a local Dirichlet form. The exact continuum nodal equality does not transfer to a nonlocal crossing, as the fair bit demonstrates. The factor in (3) comes from the rank-one constant term. The proof used no external partition theorem. Targeted main searches for “Wilson nodal”, “Wilson killed transfer” and “Wilson disjoint supports” and the open PR search for “Wilson nodal” found no matching statement. The saved [tensor](reading-openai.md) and [Alpöge](reading-alpoge.md) readings distinguish common labels and repeated terms at one period. The same event and a single physical circle per probability are essential here. No arithmetic estimate enters.

For a fixed split with both probabilities at least $p_0>0$, $\lceil 2/(\zeta p_0 \xi^2)\rceil$ independent whole circles give relative error $\xi$ for both probabilities except with probability at most $\zeta$, by indicator variances and a union bound. This presumes exact samples. It gives no uniform guarantee for a split selected from the same data without paying for selection. At an exponential threshold $p_0=e^{-c k}$ this sufficient cost is exponential too.

**Next.** Prove that for every allowed split one of the two probabilities is at most $e^{-c k}$ for fixed $c>0$, retaining the whole conditional interaction on the shared directions. A grid alphabet per block of size at most $(C/h)^{3N(2R+1)}$ still leaves exponentially many subsets in that alphabet. No efficient search or sampling bound follows. This test retains the seven gauge-invariant winding sectors. The absolute heat, true pressure loss, unselected vacuum uniqueness and nonzero interacting total match remain open. Same-model exploratory argument and [finite controls](crit251.py).

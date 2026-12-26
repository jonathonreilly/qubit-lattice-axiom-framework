## Repo search

FINISH row 2080. Research at `4a8327d8e360`. The row-specific prior digest is absent. The named owner search in `library/open-registry.md`, `library/open-core.md`, `library/l17c.md` and `FINISH.md` found no second owner for this step.

- The five refs were `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Searches included “cubic seed”, “periodic pressure defect”, “CubicSeedAlong”, “neutral-charged relation”, “independent planes”, “Schrodinger functional”, “replica exchange”, “protected edges”, “dual pocket”, mixed-face percolation, and pin/quantile transport. The narrow planar and pin-quantile searches found no supplier. In the soft route at `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/`, `checks/review_mixed_cap_chart_source_first_findings.md` 156–157 counts a local vertex seed. `MASS_GAP_LOCAL_BLOCK_ASTRA.md` §2 lower-bounds one loop correlation after one time step. Neither estimates periodic pressure. The November 8 digest, §13, treats assignment of vacuum terms after healing a region. [Lead's search](prior/repo-search-2026-11-08.md)
- On main, `research/mass-gap/library/gap-crux-restate.md`, row 697, Theorems D and S, bounds the thermal sum by the factor-two defect, then squares a small thermal sum. Corollary D2(ii) **assumes** quadratic stepping for the raw defect. `research/mass-gap/library/gap-phys-seed.md`, Q2′, names this step. Q6 gives the fixed-wall Schrödinger functional of Lüscher, Narayanan, Weisz and Wolff. Row 1592 propagates four staggered purities and accepts the raw defect at most $\log(450/449)$. Row 1941 accepts $d_q=\Phi_q/q^4\le\log(1+c/5041)/16$ with $0<c<1$ and gives CUB at a larger frozen side. Its §5 minimizes a one-sided cost for the six-staple length. These are the predecessors of (1), (2) and (9). [Row 697](gap-crux-restate.md) · [Row 720](gap-phys-seed.md) · [Row 1592](gap-purity-bootstrap-compare-astra62.md) · [Row 1941](gap-crux-solve-astra62.md)
- Rows 1099, 1118 and 1131 use exchange of two replicas on disconnected sets. The anisotropic variant in `library/gap-band-cut-covariance-astra62.md` §2 pays separately for marked spatial and temporal factors on an open time strip. Rows 1145 and 2072 give Haar convolution on strips and planes. Row 2072, (12), compares periodic mixed-plaquette means. Its (13) pays a mixed coupling of order $[(1+b)\log(2+b)]^{-2}$ for paired coupling $b$. The new estimate below integrates entire connected sets of planar faces before doing the replica exchange. Its interval has a fixed positive width as $b$ grows. [Replica method](gap-band-cut-covariance-astra62.md) · [Convolution](gap-solve2-astra62.md) · [Row 2072](gap-exit-astra62.md) · [Check 2076](gap-exit-check-astra62.md)

### Cited inputs

- **CITED.** Rows 2032/2034 extract a periodic coefficient at fixed cube, then take the cube size to infinity. Rows 2035, 2049 and 2054 prove successively that a finite source-grid estimate (P) gives an action-sublevel bound (A), then an integrated susceptibility estimate (S), then the two-sided single-box increment (6). Check 2057 identifies the losses. The grid controls more tests than the cumulative law needs. Absolute cumulative control gives endpoint control absent from the integrated norm. The absolute curvature norm controls more than its signed integral. In (6) only opposite one-sided estimates at the two sizes are needed. The matching of $u_t=4/x_t$ to the release stays open. [2032](gap-step1-cub-astra62.md) · [2034](gap-step1-cub-check-opus.md) · [2035](gap-cub6-astra62.md) · [2049](gap-suscept-astra62.md) · [2054](gap-actionA-astra62.md) · [2057](gap-weakchain-check-opus.md)
- **CITED.** Row 2071, (1)–(2), subtracts a conditional score variance from the conditional mean of the finer negative log Hessian. Different volumes have different conditional laws. Subtracting two such identities loses the sign of the variance saving. Rows 1912/1916 give a fixed-coupling polymer ball of radius $1/64$ at $11/25$. Rows 2016/2017 reach $123/250$ on the wider square family and $1/2$ on the stated family with planar periods at least 14. These results have no calibrated isotropic entrance. [2071](gap-p4-iter-astra62.md) · [1912](gap-irx-dobrushin-astra62.md) · [1916](gap-irx-dobrushin-astra62-check-opus.md) · [2016](gap-crux-carbon3.md) · [2017](gap-crux-carbon3-check-a-astra62.md)
- **CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, give the positive Wilson character coefficients in GL3 and the periodic trace in GL8. The outline says “any mass-gap estimate remain separate” in its list of scope limits. CA-I 405–421, 452–480 fixes the cubes and Haar convention. Lines 2704–2711 exclude a gap from the asserted conclusions. CA-III 108223–108249 takes clustering or a gap as input. Tadeusz Bałaban's UV theorem, as quoted at CA-I 4210–4233, assumes all effective couplings lie in its small interval. Source revision for these ranges is `31a47c543775`. [Outline GL3 and GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2205-L2336) · [Outline scope](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L32486-L32490) · [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [Bałaban quotations, §3](lit-balaban.md)

## Screen before the band estimate

Fix $L>1$, $q\ge256$, and $\delta=(q-1)/162$ in advance. Use $L=17$, $q=L^2=289$ for the exact screen. For smaller bare side $D$ and $F=\log Z$, use $d_q(D)=F(D^4)-q^{-4}F((qD)^4)=\Phi_q(D)/q^4$. All four integrals in a spatial step have the same couplings. Test a decrease of at least $\min\{\delta/2,c(q^4-1)x\log L/2\}$ when $\Phi(D)>\delta$, with $c=11/(8\pi^2)$. The weak read is per unit canonical $x=g^2$. On a compact coupling window bounded away from zero this asks for a positive gain. A constant gain down to $x=0$ would have no such one-loop support.

**CITED, weak screen.** In the extraction order of row 2032, the interaction part of the step per unit $x$ tends to $-c(q^4-1)\log L$. The requested half coefficient lies on the allowed side. Row 2034 checked the subtraction given row 1827's single-trace formula. Row 2057 checked the quadratic size cancellation. Parts of the based-slice derivation remain unchecked. This is a sign and coefficient test only. The fixed-box Gaussian lattice step and inverse logarithms have their own orders. There is no remainder bound along the calibrated sequence.

**PROVED, exact model screen.** Take two complementary families of independent $\mathbb Z_2$ gauge planes. Use $t=\tanh b=1/2$ and $D=4$. Write a plaquette weight as $\cosh(b)(1+tU_p)$. Summing a link sign kills each subset that uses the link once. In a connected periodic plane each adjacent pair of face indicators must agree. Only the empty and the full plane remain. The volume constants cancel, so at side $s$ the exact answer is
$$
 \Phi_0(s)=2s^2\{q^4\log(1+t^{s^2})-q^2\log(1+t^{q^2s^2})\}.
$$
For $u=t^{s^2}$ this lies between $2s^2(q^4-q^2)u/(1+u)$ and $2s^2 q^4u$, by integrating $1/(1+z)$. At $D$ the lower bound exceeds $2\delta$. Indeed $q^4-q^2>q^4/2$ and $1+2^{16}<2^{17}$, so the lower bound exceeds $q^4/2^{13}>q$. At $LD=68$ the upper bound is less than $\delta/2$. Indeed $68<2^7$, $q<2^9$, and $68^2>64$, so it is below $2^{1+14+36-64}<1/2<\delta/2$. The step thus passes with room at an input above threshold. Taking $t$ to one at fixed sides instead gives a defect proportional to $s^2\log2$, with increasing step. The screen supports a restricted step. These are lower and upper bounds for the exact model values. They give no upper bound over Wilson measures. [Exact screen](../ym4d-phi-engine/screen.py)

## The two couplings

Give the ordinary SU(2) plaquettes in two complementary coordinate planes coupling $b$. Give the other four orientations coupling $v$. Write $X_p=\operatorname{Re}\operatorname{Tr}(U_p)/2$ for the SU(2) plaquette variable. The weights are $e^{bX_p}$ and $e^{vX_p}$ with Haar probability on links. The usual action constants cancel from $\Phi_q$. On the isotropic line $v=b$, (1) and (1a) propagate a sublevel of the full pressure defect. On $0\le v\le2^{-30}$, (3) puts the actual Wilson measure into this sublevel at every sufficiently large calibrated cutoff. The interval between these results is the unproved part of (9).

## A direct step for isotropic Wilson on a specified sublevel

**Second screen, before using a transfer bound.** Fix $q=256$ and test a spatial doubling on the same cutoff. Set $d_q(D)=\Phi_q(D)/q^4$. Test $d_q(2D)\le1120d_q(D)^2$ under $d_q(D)\le1/1600$. In the binary plane screen at $D=4$, $2^{-13}<d_q(4)\le1/2048$, whereas $d_q(8)\le2^{-57}$. The lower bound follows from $2D^2(1-q^{-2})/(2^{16}+1)>2^{-13}$. The upper bounds use the preceding screen formula. At $q=289$ the same input bounds hold. Also $d_q(68)\le2\cdot68^2 2^{-68^2}<2^{-49}<(7/15)d_q(4)$. Thus the exact model passes both proposed steps from above CUB. On this cube $384/(2^{16}+1)\le\Phi_2(4)\le1/128$. The lower bound exceeds $\log(450/449)\le1/449$, the full-defect gate in rows 1592/1594. This separates the gates at one named cube. For a doubling the log term in row 2032's single-trace coefficient has increment $-c\log2$. At fixed cube, as $g\to0$, the defect grows as $(q^4-1)[(3/2)\log\beta+\log\log\beta]+O(1)$, by row 2032. The quadratic premise eventually fails in that limit. The weak sign permits the direction of the step. It supplies no bound on its quadratic constant.

**PROVED.** On every ordinary isotropic Wilson torus at finite $\beta\ge0$, for integer $D\ge3$ and every integer $q\ge2$,
$$
 d_q(D)\le 1/1600\quad\Longrightarrow\quad
 d_q(2D)\le 1200\, d_q(D)^2\le(3/4)d_q(D).                    \tag{1}
$$
For $q=2^h$ the coefficient is $1120$ and the linear factor is $7/10$. At zero coupling Haar normalization gives $Z=1$ on every box. The defect includes all neutral and charged states. The constants are independent of coupling, side and cutoff. The proof sharpens the staggered purity argument of Tarun Grover and its Wilson port in rows 1592/1594. The gain comes from keeping the four separate logarithmic costs during a cycle. [Row 1592, §§1–2](gap-purity-bootstrap-compare-astra62.md) · [Check 1594, steps 3–5](gap-purity-bootstrap-compare-astra62-check-opus.md)

Let $x$ denote four integer periods, each at least three. Write $F(x)=\log Z(x)$, $D_i x$ for doubling period $i$, and $2x$ for doubling all four. Put
$$
 a_i(x)=2F(x)-F(D_i x), \qquad A(x)=16F(x)-F(2x).
$$
At fixed transverse periods the Wilson partition function is the counting trace of powers of one positive transfer operator. This rectangular statement is the input from rows 1930/1932. With $p_j=\lambda_j^{x_i}/\sum_k\lambda_k^{x_i}$, including multiplicities, $e^{-a_i}=\sum_jp_j^2=P$. The weights at the doubled period are $p_j^2/P$. In particular $a_i\ge0$. [Rectangular trace](../lean/gapchain/GapChain/Assembly.lean) · [Row 1930, §2.1](gap-term-repair-fable.md)

**PROVED, group scope of the spatial step.** The same counting trace holds for a compact simple group with Wilson weight $\exp[\beta\,\operatorname{Re}\operatorname{Tr}\rho(g)/\dim\rho]$ for a fixed finite-dimensional faithful unitary representation $\rho$. Row 2072 proves that the single-link convolution $C$ is positive and trace class. Its character series has nonnegative coefficients and their dimension-weighted sum is the weight at the identity. On a slice let $C_E$ be the finite tensor product over spatial edges, $P$ the Haar vertex-gauge projection and $V$ multiplication by the positive spatial weight. Both $V$ and $C_E$ commute with $P$ by gauge invariance and centrality. Thus $V^{1/2}PC_EP V^{1/2}$ is positive and trace class. Expanding its cyclic trace at integer period $t\ge3$ integrates the $t$ slice fields and each Haar vertex variable between neighbours. These vertex variables are precisely the temporal links. The cyclic product counts each spatial and temporal plaquette once. This is the GL8 argument on a rectangle in the chosen direction, so (1), (1a) and (2) have the same constants for every such group. Only SU(2) has the cited continuum consumer here. [Row 2072, compact-group convolution](gap-exit-astra62.md) · [GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2315-L2335)

If the loss before this single-axis doubling is $z=-\log P\le1/12$, the loss after it is at most $(11/20)z^2$. Indeed, with $P'$ the new purity,
$$
 1-P'=\frac{2\sum_{j<k}(p_jp_k)^2}{P^2}
 \le \frac{(1-P)^2}{2P^2}=\tfrac12(e^z-1)^2.
$$
All terms are nonnegative, so finite truncations of the sums give the same inequality in the limit. For $0\le t<2$, $e^t-1\le t/(1-t/2)$ since $n!\ge2^{n-1}$ for $n\ge1$. At $z\le1/12$ this gives $1-P'\le(288/529)z^2\le2/529$. Integrating $1/(1-t)$ gives $-\log P'\le(288/527)z^2\le(11/20)z^2$.

Expanding $A(x)$ by doubling directions in any order gives the four successive $a_i$ with weights $8,4,2,1$. Take direction $i$ last. Its loss is at most $A(x)$ immediately before that last doubling. With $c_0=11/20$, the single-axis estimate gives $a_i(2x)\le c_0A(x)^2$ if $A(x)\le1/12$. Also, identically,
$$
 A(D_i x)=2A(x)-16a_i(x)+a_i(2x).
$$
Let $x_k$ have its first $k$ directions doubled, $0\le k\le3$, and $s=A(x)\le1/100$. Inductively
$$
 0\le A(x_k)\le\frac{(1+c_0s)^{2^k}-1}{c_0}
 \le\frac{2^k s}{1-c_0 2^k s/2}
 \le (41/40)2^k s\le 41/500<1/12 .
$$
For the induction, the identity gives $1+c_0A(D_i y)\le(1+c_0A(y))^2$ within the stated range. Apply $\log(1+t)\le t$ and the exponential bound above. The reciprocal denominator is at most $500/489<41/40$. Applying the four weighted estimates at $2x_k$ proves
$$
 A(2x)\le c_0(41/40)^2s^2\sum_{k=0}^{3}2^{3-k}4^k
       = \frac{66\cdot41^2}{40^2}s^2 <70s^2\quad(s>0).          \tag{2}
$$
At $s=0$ both sides vanish. The sublevel is invariant since $70/100=7/10$. Equation (2) is row 697's raw factor-two step with explicit $K=70$, $\varepsilon_0=1/100$ and minimum side three. Row 1592 already implies a raw quadratic estimate on its smaller gate. There, each initial purity defect is at most $e=1-e^{-s}\le1/450$. The four new defects are at most $225e^2$. Hence the new log product costs at most $15[-\log(1-225e^2)]\le3375s^2/(1-1/900)$. The gain in (2) comes from keeping the four unequal costs.

For a cube put $s_k=A(2^k x)$. Telescoping gives exactly $d_{2^h}(D)=\sum_{k=0}^{h-1}16^{-k-1}s_k$. For this $q$, if $d_q(D)\le1/1600$, then $s_0\le16d_q(D)\le1/100$. By (2), $s_{k+1}\le70s_0s_k$ for all $k$. Multiply by the same weights and sum to obtain the dyadic coefficient $1120=16\cdot70$.

**PROVED, one release step.** For every integer $q\ge2$, every integer side $T\ge8D$, and in particular $T=LD$ for the admitted odd $L\ge13$, at one coupling,
$$
 d_q(D)\le1/1600
 \quad\Longrightarrow\quad d_q(T)\le (7/15)d_q(D).              \tag{1a}
$$
Thus the raw defect drops by at least $8\delta/15$ whenever $\delta<\Phi_q(D)\le q^4/1600$. This permits $D=2L^{m+K}$ and $q=L^i\ge256$ throughout.

For arbitrary $q$, write $p(x)=F(x)/\prod_i x_i$ and abbreviate $p(T,T,T,T)$ to $p(T)$. Normalizing the eigenvalue powers to sum to one shows that $p$ decreases on increasing any period. Indeed raising each normalized weight to a power at least one decreases its sum. This is row 1941, (1). Thus $s_0\le16d_q(D)$ for all $q\ge2$. By (2),
$$
 s_{k+a}\le s_k,\qquad s_k\le s_0(70s_0)^{2^k-1}.
$$
For $N=2^kD$ and $U\ge N$ enclose $U$ by a dyadic upper side. The finite telescope and $\sum_{a\ge0}16^{-a-1}=1/15$ give $N^4[p(N)-p(U)]\le s_k/15$. Taking $N=2D$, $U=2qD$ proves (1) since $70\cdot16^2/15<1200$.

For (1a) choose $k$ with $N=2^kD\le T<2N$. Set $r'=T/N$ and $u=r'-1$. At fixed transverse periods the log trace is convex in the integer period. This follows by Hölder on the positive powers with weights $1-u,u$ at $N,2N$. After division by volume the upper-side weight for $p$ is $2u/r'$ and the lower weight is its complement. Apply this inequality to each coordinate of $T^4$. Every corner pressure is at most $p(N)$ and the weight of the all-upper corner $p(2N)$ is $(2u/r')^4$. Subtract $p(qT)$ and apply the preceding telescope at $N$ and $2N$, using $qT\ge2N$. It follows that
$$
 d_q(T)\le\frac{[(r')^4-16u^4]s_k+u^4s_{k+1}}{15}
 \le\frac{(1+u)^4-15u^4}{15}s_k\le s_k/3 .
$$
For the last step, convexity of the fourth power with weights $10/17,7/17$ gives $(1+u)^4\le(17/10)^3+(17/7)^3u^4\le5+15u^4$. Now $T\ge8D$ gives $k\ge3$, and $(7/10)^7\le7/80$ by $(7/10)^2<1/2$. Therefore $s_k/3\le(16/3)(7/80)d_q(D)=(7/15)d_q(D)$. If $s_0=0$, the same telescope gives zero throughout. The argument gives (1) and (1a) with any output ratio $Q\ge2$ in place of $q$ on their left. The starting ratio only bounds $s_0$. The telescope at $T$ allows any larger test side $QT$.

**PROVED, frozen side.** Take $q=256$, $\delta=(q-1)/162$, and the fixed SU(2) release witnesses. If $d_q(rL^{K_j})\le1/1600$ frequently at one fixed positive even $r$, then $n_0=64r$ works at every one of those indices. In fact (1) gives $1120d_q(2^JD)\le(7/10)^{2^J}$. At $J=6$ the right side is below $2^{-32}$ because $(7/10)^2<1/2$. Thus the raw defect at the frozen side is below $1/1120<1<\delta$. Even a starting pair with ratio two suffices for output $256$. It gives $s_0\le1/100$, so $s_6\le(7/10)^{64}/70$ and $\Phi_{256}(64D)\le256^4s_6/15<1/1050$. This use of two different ratios was allowed in row 1941. The Lean definition permits this physical side when $L$ is odd. The margin $\delta$ is half the CUB tolerance. For an entrance at $r=2L^m$ and $q=L^i\ge256$, iterating (1a) instead keeps both account sizes. Choose $k$ in advance so that $(7/15)^k q^4/1600\le\delta$. Then $n_0=2L^{m+k}$ suffices on the same indices. [C12](gap-crux-skeleton-combined.md) · [CubicSeedAlong and Theorem CUB](../ym4d-term/GapChain/CubicSeed.lean)

**ARGUED, strength.** At the same pair, (1) accepts larger defects than CUB, as the plane screen shows. Existential entrance to (1) on some frozen side is still R2. A CUB seed at $q=256$ already has $d_q\le(q-1)/(81q^4)<1/1600$. For another $q\ge256$ row 1941, (1), gives the reduction to $256$. Conversely the preceding iteration supplies CUB. The new result here is the finite-pressure inequality and its domain. The order-one entrance has to use dynamics.

In the skeleton's notation, (1a) supplies an M3-B iteration if the last weak cube is actually reached with $D_0\le q^4/1600$. C13 leaves that starting value open. The gain $8\delta/15$ is a net gain in the full defect. M5-P's comparison with $(2/3)g_1$ prices a different observable and ultraviolet carry. C15 requires subtracting the per-step error there. This spatial step uses one cutoff and one Wilson action, including at order-one coupling. Applying it at a different blocked action would require a counting trace there or a controlled comparison. M3-C1 with C14 would only compare oriented coupling increments between adjacent cutoffs. [C12–C15, M3 and M5](gap-crux-skeleton-combined.md)

## A fixed mixed-coupling interval from the Wilson action

**PROVED.** Fix $v_*=2^{-30}$ and integers $D\ge64$, $q\ge2$. Put $m=\lfloor D/4\rfloor$, $h=\lfloor m/4\rfloor$ and $M_m=2(2m+1)^4$. Write $z_a=\exp[-a/(1+b)]$. If $b\ge0$, $z_h\le1/16$ and $0\le v\le v_*$, then the full untwisted cube defect satisfies
$$
 \boxed{\quad
 \frac{|\Phi_{b,v}(D;q)|}{q^4}
 \le 2D^2\frac{z_{D^2}}{1-z_{D^2}}
       +8vD^4\left(2^{29-\lceil m/2\rceil}+32M_m z_h\right).
 \quad}                                                         \tag{3}
$$
In particular the bound tends to zero uniformly on this entire $v$ interval if $b=o(D/\log D)$. The mixed action is the real Wilson action in all four mixed orientations. No stiffness or perturbative expansion is used.

### The local comparison, including dense configurations

Take the box of vertices $[-m,m]^4$. Fix all links in its boundary hyperfaces. Given two choices $\xi,\xi'$ of these pins, use two independent conditional Wilson measures. Let $P$ be a central mixed plaquette based at zero and $X,X'$ its two real normalized traces. The following construction is exact for **every** finite $b,v\ge0$.

1. For a mixed face $p$ let $W_p=\exp[v(X_p+X'_p)]$. Split this factor as $e^{-2v}+(W_p-e^{-2v})$. Mark $p$ if the second term is used. Given the fields the marks are independent, with probabilities at most $p_v=1-e^{-4v}\le4v$. Therefore any $k$ prescribed distinct mixed faces are all marked with probability at most $p_v^k$, also after averaging the fields. Call the set of marks $S$. Faces wholly on the boundary may be omitted as constants. Protect the pinned links, the four links of $P$ and every link of a marked face. The protected links remain integration variables except at the pins. The constant on every unmarked mixed face is important for the next step.

2. In each paired plane join two elementary faces across a shared, unprotected link. A plane whose two transverse coordinates are interior is a square with perimeter pinning. If a transverse coordinate lies on the boundary, that whole plane is fixed. Every unprotected link of an interior plane belongs to precisely two faces there. For each connected set $C$ of faces in this dual graph write $a=|C|$. Normalize each single-copy paired weight $w_b(g)=e^{b\,\mathrm{Re\,tr}(g)}/\int e^{b\,\mathrm{Re\,tr}(u)}\,du$. This fixed scalar does not affect conditional means.

   At fixed protected links the integral over $C$ in one replica is a positive function $k_C$ of its incident protected links. Choose a spanning tree in the dual graph of $C$. Eliminate a leaf by integrating its shared link with the neighbouring face word. Orient all faces consistently. The shared link occurs once in each word with opposite orientation. Cyclically move it to the end or start, using centrality. Haar convolution then joins the two words and adds the convolution exponents. Repeat until one word remains. Remaining unprotected links occur only within $C$. Integrate those links too. Consequently $k_C$ is an average of $w_b^{*a}$ at group words, including when $C$ has holes or an internal protected edge. No disk assumption enters this integration. The two-copy factor is $H_C=k_C(U)k_C(U')$ with the respective pins included in its arguments.

   Let $\ell=0,1,\ldots$ be twice the spin. GL3 and row 1145 (1) give $r_0=1$ and $0\le r_\ell=I_{\ell+1}(b)/I_1(b)\le e^{-\ell/(1+b)}$ for $b>0$. At $b=0$ all nonconstant multipliers vanish. To see the bound, the adjacent ratio $R_k=I_{k+1}/I_k$ solves $R_k'=1-(2k+1)R_k/b-R_k^2$ by the Bessel series. Its positive nullcline $e^{-\operatorname{arsinh}((k+1/2)/b)}$ increases and starts above $R_k\sim b/[2(k+1)]$. At a first contact the derivative of the difference would be negative. Since $\operatorname{arsinh}x\ge x/(1+x)$ and $k\ge1$, multiplication gives the bound on $r_\ell$. The character of dimension $\ell+1$ has modulus at most $\ell+1$ as a trace of a unitary. Thus if $a\ge h$ and $z_h\le1/16$,
   $$
    \|w_b^{*a}-1\|_\infty
       \le\sum_{\ell\ge1}(\ell+1)^2 z_h^\ell
       \le\frac{4z_h}{1-4z_h}\le8z_h=:\epsilon .                 \tag{4}
   $$
   The middle bound uses $\ell+1\le2^\ell$. The positive series converges uniformly in this range. [GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2231) · [Row 1145, §1](gap-solve2-astra62.md)

3. For a remaining factor $H$ use its minimum $H_{\min}$ over all independent exchanges of its incident protected link pairs, including formal exchanges of pin values. The actual pin values stay fixed in the measure. These factors are $H_C$ and the marked $W_p-e^{-2v}$. All are invariant under exchange of **all** their arguments. Write $H=H_{\min}+(H-H_{\min})$. In the second term join the incident protected links by one hyperedge. Conditional on the links, choose that term with probability $1-H_{\min}/H$ independently for the factors with $H>0$. A zero factor has zero weight for these links; set its probability to zero there. A constant factor creates no connection. For a planar $C$ of at least $h$ faces, (4) gives probability at most
   $$
     1-\frac{(1-\epsilon)^2}{(1+\epsilon)^2}\le4\epsilon.
   $$
   This holds at every choice of the other variables and both pins. There are at most $M_m$ such sets since there are at most $M_m$ paired faces.

4. Join the four links of $P$ for the purpose of the test only. Let $B$ be the event that their component in this hypergraph meets a pinned link. Conditional on both sets of marks, exchange the pairs of variables in this component if it misses the pins. Product Haar is invariant. Each selected factor then sees either all its arguments exchanged or none. Each minimum is invariant under *any* partial exchange. The conditional density is therefore unchanged. This swaps $X,X'$ on $B^c$. Writing $f_i(v,\xi)$ for the conditional mean of the central mixed trace in orientation $i$, we have, without a small-coupling condition,
   $$
       f_i(v,\xi)-f_i(v,\xi')=\mathbb E_{\xi,\xi'}[(X-X'){\bf1}_B].
                                                                    \tag{5}
   $$
   The two-plane integration is what permits a large paired coupling in (5). The exchange itself uses the method of Redner, Machta and Chayes, and its gauge applications credited to Adhikari and Cao in the earlier rows. [Earlier exchange proof](gap-band-cut-covariance-astra62.md)

### Bounding the connection

Retain the first marks $S$ and force the test face $P$ into their geometric set. Join mixed faces that meet at a vertex. Enclose each resulting component in its smallest closed coordinate box in four dimensions. Link two of these boxes when they intersect. Call the boxes reachable from the box of $P$ the selected boxes. This is an upper bound on connectivity used only in this proof.

**Planar geometry.** Suppose all selected boxes stay in $\{\|x\|_\infty<m/2\}$ and no paired component with at least $h$ faces has an open hyperedge. Then $B$ is false. Swapping links of all mixed faces in the selected boxes' components cannot reach a pin through a mixed factor. For a paired factor of fewer than $h$ faces incident to such a link, every vertex of its face set lies strictly inside the pinned boundary. Indeed a face path of length at most $h-1$ from an incident face reaches all its faces. Each step adds at most one in maximum distance, with at most two further units for endpoints. Here $m/2+h+2<m$ for $m\ge16$.

For precision, the outer boundary of a finite edge-connected set of square faces is connected by vertices and contains its extrema in both planar coordinates. Use the planar graph of all edges of those faces. It is connected. The unbounded face of a connected finite plane graph has one boundary walk, with vertices or edges possibly repeated. To see this for a grid graph, start with a spanning tree. Its outside walk traverses each edge both ways, by successive addition of leaves. Each further embedded edge splits the face containing its interior along the two boundary arcs between its ends. Each resulting face still has one walk. Outermost edges in a given coordinate belong to the outside walk. This proves the two assertions for a set with arbitrary holes. Every edge of this outside walk is protected, since an unprotected edge would join one more face to the same dual component. A face in the component occupies its inner side, and a face outside the component occupies its outer side. The pinned boundary is too far away to supply such an edge.

Each outside edge thus belongs to $P$ or some face in $S$. Consecutive edges on the walk meet at a vertex, so all their mixed faces belong to one vertex-connected component. Its coordinate box contains the entire paired face set, by the extremum property. Each protected link incident to the set belongs to a mixed face whose box intersects that outside box, including the link we started from. Hence every such link is in a selected mixed component. Internal protected slits do not change this argument. No small paired hyperedge meeting the swapped set can take it outside. No large open one was allowed. This proves the geometric claim.

**Counting.** A component of $k$ vertex-connected unit faces has box diameter at most $k$ in maximum norm. Add its faces in connected order to see this. The graph of mixed faces meeting at a vertex has degree at most $4(16-1)=60$. At a vertex there are at most four incident faces for each of four orientations. There are at most $256^{k-1}$ connected $k$-face sets through a specified root. Use one ordered depth-first traversal of a spanning tree per set. Its descent and return flags have at most $4^{k-1}$ choices. The neighbour chosen on each descent has at most 60 choices. The code reconstructs the set.

If the selected boxes reach distance $m/2$, choose a simple sequence of intersecting component boxes from the box of $P$. Their disjoint face sets have sizes $k_1,\ldots,k_t$ and total $s\ge\lceil m/2\rceil$, since the first box contains zero and diameters add along a chain. Root the first set at $P$. For two successive sets a root of the latter has its base vertex within $k_i+k_{i+1}$ of the former root. This costs at most $4(2u+1)^4\le512^u$ choices for $u=k_i+k_{i+1}\ge1$. Indeed $2u+1\le3^u$ and $4\cdot3^4\le512$. Thus all later root choices cost at most $512^{2s}$. The internal sets cost at most $256^s$. There are at most $2^s$ ordered compositions of $s$ by the choice of cuts between units. This gives at most $2^{27s}$ possible lists. Count only lists of disjoint sets when assigning probabilities. Their $s-1$ faces other than $P$ must all be marked.

If $v\le2^{-30}$, then $2^{27}p_v\le1/2$. Summing $2^{27s}p_v^{s-1}$ from $\lceil m/2\rceil$ bounds the probability of reaching that distance by $2^{29-\lceil m/2\rceil}$. The other failure event, any open large paired factor, has probability at most $4M_m\epsilon$. Therefore (5) gives at all pins
$$
 |f_i(v,\xi)-f_i(v,\xi')|
 \le2\left(2^{29-\lceil m/2\rceil}+32M_m z_h\right).             \tag{6}
$$

### Paying the actual periodic pressure

At $v=0$ each of the two families consists of $D^2$ independent gauge planes. The one-plane normalized torus sum is $\sum_{\ell\ge0}r_\ell^{D^2}$ by row 2072, §1 of its six-orientation proof. In that calculation the circle holonomy characters form the class basis, and each time step acts by $r_\ell^D$. Thus $0\le\Phi_{b,0}/q^4\le2D^2 z_{D^2}/(1-z_{D^2})$. For the lower bound the plane log is nonnegative and decreases with side. For the upper bound use $\log(1+x)\le x$ and drop the larger torus log.

Embed the box of vertices about the central plaquette in each periodic cube of side $D$ or $qD$. The box fits since $2m+1<D$, including when four does not divide $D$. Every plaquette meeting a free link lies inside it. A free link is interior in its three transverse coordinates. Conditioning on the complement gives exactly the specified box law at the induced pins. The two periodic means are averages of the same $f_i$ over two pin laws. Their absolute difference is bounded by (6).

Finally apply row 2072, (12), at fixed $b$. In normalized units it reads
$$
 d_q(D;b,v)-d_q(D;b,0)
   =D^4\int_0^v\sum_{i\ {\rm mixed}}
     \big[\langle X_i\rangle_{D,u}-\langle X_i\rangle_{qD,u}\big]\,du .
                                                                    \tag{7}
$$
This follows by differentiation of the bounded finite integral and counting $D^4$ translates per orientation. Constants per face cancel. Integrating (6) in (7) gives (3). In the stated limit $h/[(1+b)\log D]\to\infty$, so any fixed power of $D$ times $z_h$ tends to zero. This also pays the first term. At $D=rL^{K_j}$ for a fixed positive even $r$, the release has $b_j=\beta_j=O(\log D)$ by its witness definition. Thus (3) pays $[0,v_*]$ at every sufficiently late index, without any change of physical side. Row 2072 paid an interval tending to zero there. If $\Phi_{b,v}(D)>\delta$ and the upper bound (3) at $2D$ is at most $\delta/(2q^4)$, the defect step is at most $-\delta/2$. At large cutoff the anisotropic input side can already pass the seed. The action at the isotropic target still has $v=b_j$. [Release calibration](../lean/gapchain/GapChain/Stage0.lean) · [Prior mixed interval and identity](gap-exit-astra62.md)

**PROVED, compact groups.** There is also a proof of the fixed mixed interval that uses only normalized Haar measure. Take the real normalized trace of a unitary representation of a compact group in each face action. In each paired plane $e^{-2b}\le w_b\le e^{2b}$. For $b>0$, write $w_b=e^{-2b}+(1-e^{-2b})u$ with $u$ a probability density. Convolution by the constant part kills a mean-zero function. Convolution by $u$ is a sup-norm contraction by integration. Hence
$$
 \|w_b^{*a}-1\|_\infty\le e^{2b}(1-e^{-2b})^{a-1}
 \le e^{2b-(a-1)e^{-2b}}.
$$
At $b=0$ the norm is zero. Use this bound as $\epsilon$ for $a=h$ in (5)–(6), once it is at most $1/2$. On the paired *torus* itself, integrate along a dual spanning tree of all $D^2$ faces with the remaining links fixed. The normalized single-plane partition function is within $\|w_b^{*D^2}-1\|_\infty$ of one. This tree argument allows the remaining cycle links and does not identify their word with the identity. If the norm is at most $1/2$, the absolute log per plane is at most twice the norm. Counting planes at both sizes therefore bounds $|d_q(D;b,0)|$ by $4D^2(1+q^{-2})e^{2b-(D^2-1)e^{-2b}}$. For fixed $0<\zeta<1/2$ and $b\le(1/2-\zeta)\log D$, all errors are a polynomial in $D$ times a decaying exponential in $D^{2\zeta}$. The same conclusion as (3) follows on that range. This gives a second bound for the SU(2) plane input, since $11/(3\pi^2)<1/2$ by $\pi>3$. The area estimate in (4) has the wider $b$ range for SU(2). The group argument supplies no continuum witnesses for other groups. Row 2072 already used Haar minorization for one strip at fixed $b$. [Row 2072, compact-group strip estimate](gap-exit-astra62.md)

## The remaining isotropic interpolation

Use the actual two torus laws at each intermediate coupling. Draw the induced pins from the two volumes independently and then use the conditional construction in (5). This recovers the correct marginal for each central trace. Write $\mathcal F$ for both pin arrays and both sets of marks, and define the nonnegative number
$$
 R_i(D;b,v)=
 \mathbb E\!\left[{\bf1}_B
       \big(\mathbb E[X-X'\mid\mathcal F]\big)_+\right],\qquad
 p_i=\mathbb P(B).
$$
Here $X$ is on $D^4$ and $X'$ on $(qD)^4$. These read the component containing a local observable after exact planar integration. The averages include both the geometry and the remaining links. At any $v>0$ the signed integrand for orientation $i$ in (7) is at most $R_i$. One can lose information by dropping its sign even at fixed pins.

**PROVED, cost at nonzero coupling.** On these even periodic SU(2) cubes the following bounds hold all the way to the isotropic endpoint:
$$
 R_i\le \min\left\{2p_i,\ \frac{2}{v},\
                   \frac{2p_i}{v}\log\frac4{p_i}\right\}.        \tag{8}
$$
Use zero for the last expression at $p_i=0$. Indeed $(X-X')_+\le1-X'$ and $|X-X'|\le2$. Row 1949's Gaussian domination on a rectangular torus with couplings constant per orientation gives $\mathbb E e^{v(1-X')/2}\le4$ and $v\mathbb E(1-X')\le2$. Both use the original marginal on the larger torus. There is no such assertion for a pinned sample. Apply conditional Jensen on $B$ to the exponential moment, using $\mathbb E[e^{v(1-X')/2}\mid B]\le4/p_i$. This proves (8), including the positive part taken after conditioning on $\mathcal F$. The rows on normalized wall curvature give no sign to this four-volume difference. [Gaussian domination, GD1–GD2](gap-wpar-fable.md) · [Check of the anisotropic domain](gap-wpar-fable-check-astra62.md)

**PROVED, retaining the two pin laws.** A smaller cost measures the difference of the two distributions of the conditional local mean. For orientation $i$, let $H_{n,i}(y)=\Pr_{n,b,v}\{f_i(v,\xi)>y\}$ for the pins on this same box, with $n=D$ or $qD$. Put
$$
  T_i(D;b,v)=\int_{-1}^{1}[H_{D,i}(y)-H_{qD,i}(y)]_+\,dy .
$$
The signed integrand of (7) is at most $T_i$, and $T_i\le R_i$. For the first inequality integrate the tail difference, using $-1\le f_i\le1$. For the second, under any coupling of the pins, $[H_D-H_{qD}]_+$ is bounded by the probability that only the smaller-volume value exceeds $y$. With independent pins, integration and conditional Jensen in (5) bound this probability integral by $R_i$. In fact $T_i$ is the minimum of the expected positive part of the difference of the two scalar means. Row 1941, (9)–(10), proves the scalar formula by using one uniform quantile in both distributions. Its statistic was the length of six staples about one link. Here it is a plaquette mean conditioned on the entire pinned box, after the planar integration. [Row 1941, §5](gap-crux-solve-astra62.md)

For any comparison ratio $q\ge2$ and even $D$ as in (3), put
$$
 v_{\rm end}(D,b)=b\,\exp[-1/(51200D^4)].
$$
By (7)–(8), the *normalized* defect can increase by at most $1/6400$ over $[v_{\rm end},b]$. Indeed the four terms have total upper bound $8/v$. At the paired end (3) gives $|d_q(D;b,v_*)|\le1/6400$ for all sufficiently late witness indices. The first estimate uses the genuine near-isotropic law at those indices.

**GUESSED, missing lemma.** Fix admitted $L,M,g_0$ and six witnesses $(K,V,\nu,S,X_2,X_4)$ satisfying the SU(2) fixed-observable release. There are a positive even integer $r$ and one integer $q\ge2$, both fixed before testing indices, such that for every $j_0$ there is a $j\ge j_0$ with the following property. Put $D=rL^{K_j}$, $b=\operatorname{betaAt}(L,M,K_j,g_0)$ and use the untwisted tori $D^4,(qD)^4$. With $T_i$ defined by their conditional-mean distributions above, require
$$
    D^4 \int_{v_*}^{v_{\rm end}(D,b)}
       \sum_{i\ {\rm mixed}} T_i(D;b,v)\,dv\le1/3200 .            \tag{9}
$$
Only the late indices with $v_{\rm end}>v_*$ matter. The quantifiers refer to the chosen witnesses even if other sequences have better finite-volume bounds. The choices $q=2$ and $q=256$ each suffice. If both tori must be account cubes, one can seek this same bound at $r=2L^m$ and $q=L^i\ge256$. No comparison between the tail costs at distinct ratios is assumed.

**PROVED, consequence.** At those indices the three upper bounds sum to $1/1600$. The transfer estimate then gives the frozen $n_0=64r$ at output ratio $256$ and the margin $\delta=255/162$. Inserting the resulting frequently true inequality into Theorem CUB gives ExpClusters, then the stated mass gap and unique vacuum for the selected SU(2) hierarchy. This implication uses (9).

**ARGUED, where the estimate stops.** The trace proof controls (1) on its stated sublevel. In the planar proof the sum of marked paths used $2^{27}(1-e^{-4v})<1$. This estimate stops well before $v=b_j$. Given $X_p,X'_p$, splitting the same tilt into $k$ parts gives probability $(e^{-(v/k)(2+X_p+X'_p)})^k=e^{-v(2+X_p+X'_p)}$ that all increments are unmarked. The alternative (8) keeps the actual connection probability and the trace deficit. Its $2/v$ bound alone costs up to $8D^4\log(v_{\rm end}/v_*)$ in (9). These estimates leave the differences between the two conditional-mean laws undetermined. Substituting (7) with its signed integral as the missing input would restate the endpoint bound.

**PROVED, comparison of the two costs.** Row 2076 separates worst-pin oscillation from a periodic seed in independent binary gauge planes. Its single active mixed orientation also distinguishes the two estimates $R_i$ and $T_i$ above. Use $A=(2m)^2$ faces in the planar disk and $D=4m$. Put $t=\tanh v$ and choose the upper endpoint $b$ by $t_b^A=1/m$. All unused links have Haar law. The normalized periodic defect there is at most $D^2 t_b^{D^2}=16/m^2$. There are $D^2$ planes at the smaller side.

To compute the annealed pin probabilities, the face signs in a torus plane have the independent tilted sign law conditioned on their product being $+1$. Indeed reversing a link flips the signs of two neighbouring faces. A dual spanning tree realizes every even set of flips, with equal Haar preimage counts. The same tree argument in the disk conditions its internal signs on the perimeter sign. Thus on a torus of planar area $T$ the probability of perimeter sign $s=\pm1$ is
$$
 \frac{(1+s t^A)(1+s t^{T-A})}{2(1+t^T)} .
$$
For $m\ge4$, $T\ge D^2=4A$, and $v\le b$, each sign has probability at least $1/8$. This follows from $t^A\le1/m$ and $(3/4)^2/4>1/8$. Opposite ordered signs $(+,-)$ thus occur with probability at least $1/64$. Their conditional central means $(t+s t^{A-1})/(1+s t^A)$ differ by $2t^{A-1}(1-t^2)/(1-t^{2A})$. Jensen over the marks at fixed pins bounds $R_i$ below by $1/64$ of this difference. The exact exchange identity gives zero conditional signed mean off $B$.

The integral of this difference from zero to $b$ is $A^{-1}\log[(1+1/m)/(1-1/m)]\ge2/(Am)$. This follows by $dt=(1-t^2)\,dv$. Removing $[0,v_*]$ costs at most $4\,2^{-A}/A$ since $\tanh v_*<1/2$. Removing the terminal interval costs at most $2b/(51200D^4)$. Here $b=O(\log m)$, since $1-t_b=1-e^{-(\log m)/A}\ge(\log m)/(2A)$ for large $m$. After multiplying by $D^4/64$ the retained lower bound grows at least linearly in $m$ up to an $O(\log m)$ loss.

In this same model (9) with $T_i$ is paid on *the whole interval*. At fixed $t$, the probability of $s=+1$ increases with $w=t^{T-A}$ since $(1+w)/(1+t^A w)$ increases. The smaller torus has the larger $w$. The two possible conditional means are the same at both sizes, in increasing order with $s$. Thus $H_{D,i}\ge H_{qD,i}$ at every threshold. Equation (7) now gives $D^4\int_0^b T_i\,dv=d_q(D;b)\le16/m^2$ for the varying orientation. This proves a strict improvement on using independent pins in this comparison model. In the Wilson problem (9) asks for local tail control at the fixed box size. The signed pressure identity alone gives only the integral over thresholds. For example, scalar laws with equal means can have different tails, as seen by taking equal masses at $-1,1$ against unit mass at zero. A converse on the calibrated Wilson family is unknown.

## Verification

**PROVED** marks a deduction by hand from the named finite-volume inputs. It carries no audit status. The bounds use normalized counting traces, Haar integration, character convolution and elementary inequalities. The one-loop result is **CITED** in its extraction order. The coefficient alone supplies no cutoff-uniform weak estimate.

The exact binary screen compared bounds on both periodic pressures. A separate face-sign enumeration checked both perimeter probabilities and the one-sided cost. On an eight-face annulus with group $S_3$, direct transfer multiplication agreed with Haar convolution up to the common normalization at all 36 ordered seam pairs. An enumeration also checked the connected outer boundary on all 218 connected subsets of a $3$ by $3$ square, including five with holes. These tests are diagnostics. The proofs for arbitrary groups, shapes and sizes are in the text. [Pressure and pin checks](../ym4d-phi-engine/screen.py) · [Geometry checks](../ym4d-phi-engine/geometry_screen.py) · [Replay output](../ym4d-phi-engine/replay.txt)

The optional Lean source contains the natural-number weighting lemma and cleared-denominator checks for the constants. Its intended trusted base is Lean 4.36.0 and `Init`, with kernel reduction by `decide` and an axiom report for each declaration. The laptop had no `lean` executable on its path or in the checkout. The replay completed both Python checks, then exited with code 1 before the kernel step. No new checked Lean theorem is claimed. No calculation in the proof depends on either Python program or the optional Lean file. [Lean source](../ym4d-phi-engine/PhiBounds.lean) · [Replay command](../ym4d-phi-engine/replay.sh)

## Summary

- **PROVED.** For a compact simple group with the stated Wilson action, at any finite $\beta\ge0$ and every integer $q\ge2$, $d_q(D)\le1/1600$ gives $d_q(2D)\le1200d_q(D)^2$ and $d_q(LD)\le(7/15)d_q(D)$ for every admitted release factor $L$. At $q=256$, six spatial doublings put the raw defect below $1/1120$. Frequent entrance at fixed even $r$, even if tested using the input ratio two, gives CUB at $64r$ with output ratio $256$.
- **PROVED.** With two paired couplings $b_j$ and four mixed couplings $0\le v\le2^{-30}$, (3) drives the full SU(2) defect to zero uniformly on a fixed physical side as the calibrated cutoff grows. A Haar bound extends the interval to compact groups under the stated logarithmic growth condition on $b$. The tilted binary plane example pays (9) even where using independent pins would cost an unbounded amount.
- **GUESSED.** On the actual path to $v=b_j$, (9) requires an integrated bound on the one-sided differences between the two distributions of a conditional plaquette mean. It is open on the fixed SU(2) witnesses. The isotropic band crossing and the existence and mass-gap claim for all compact simple groups remain open.

RESULT: Row 2080, partial. The full cubic defect contracts in one release step on an explicit sublevel. A fixed anisotropic interval reaches that sublevel. Calibrated isotropic entrance still requires (9) or another dynamical estimate.

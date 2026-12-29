# JM262. Absolute two-point sums for signed Wilson records of growing rank

29 December 2026 UTC. Working argument from [JS261 §§1–2](surface261.md), [RR260 §2](row260.md), [MT200 §§1–3](match200.md) and [RA252 §4](rare252.md). Same family, [finite controls](match262.py), independent verification open.

Use the unselected isotropic pure SU(2) Wilson law with probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face. The transfer has both spatial half weights, integrated time links and its own Perron divisor. Take stationary time at finite even spatial side, then a local spatial limit at fixed cutoff, with the signed coordinate symmetries, reflection positivities and cone of MT200 in this same law. Assume $M/m\to A\in(0,\infty)$ and $C_m=\log\operatorname{Tr}R_{2M}^{M}=O(1)$ with one coupling across comparison sizes.

## 1. Result

Use JS261's $r_m\to\infty$ real gauge-invariant readings orthonormal in raw second norm in a joint box of widths $w_j/m\to b_j<\infty$ for $0\le j\le3$. Let $\widehat\mu$ be any limiting average reflected energy and momentum measure at finite energies, with near face at time zero, $E=-m\log R$ and physical spatial momenta $p$. The energy marginal $\mu$ can also assign missing mass to infinity. Then
$$
 \boxed{\displaystyle
   \int E^{-4}\,d\mu\ \le\ \frac{32e}{\pi^3}\,b_0 b_1 b_2 b_3 .}       \tag{1}
$$
The integrand is infinite at zero and zero at infinity. No sign condition, disjointness of the readings or mass floor is needed. In particular the low-energy mass is $o(q^4)$ as $q\downarrow0$ for each such limit. This strengthens the weak fourth power of JS261 for signed families. Even the full (1) permits positive finite-energy mass at fixed positive thickness.

## 2. One angular overlap suffices

Put $z=(f_i)_i/\sqrt r$, $F=|z|$, $v=z/F$ with zero at $F=0$. Set $d=2(\max_j w_j+M+2)$ and $D=d/(2M)$. Use each normal axis and both time orientations of the mark. For each such choice take the side-$d$ slab law $\nu$ of JS261 §2 with thickness $w$ in this normal. Its ends carry $h(x)=\sqrt{R_d^{2M}(x,x)}$ and it is divided by $\langle h,R_d^w h\rangle\le\operatorname{Tr} R_d^{2M}$. Project off the span of the eigenspaces above $r^{-1/2}$ of all eight matrices $\int vv^t\,d\nu$. With $P$ this common remaining projection and $s=Pv$,
$$
 E_{\rm law}|z-Pz|^2\le8/\sqrt r,\qquad
 \left\|\int ss^t\,d\nu\right\|\le r^{-1/2}.
$$
Indeed each matrix has trace at most one and $E_{\rm law}zz^t=I/r$ in either orientation. An extra reversal of the normal gives the same reference by reversal of the symmetric slab with identical endpoint weights.

In the side-$S$ slab, $S\ge d$ even, replace JS261's square operator insertion by the **column** $s^{\otimes2}$ from the scalar to the auxiliary tensor space. Write $B$ for this rectangular marked transfer. Its norm is at most one by domination by the unmarked transfer. The padded column $T=(R_S^M\otimes I) B R_S^M$ satisfies
$$
 \|T\|\le
 \exp\{8C_m D^3(w+2M)/M+C_mD^3\}\,r^{-1/32}.                       \tag{2}
$$
Indeed $\operatorname{Tr}(T^*T)^n$ has $2n$ alternating records with gaps $2M$. Its scalar insertion, indexing each contracted pair consecutively, is
$$
                 L=\prod_{j=1}^n(s_{2j-1}\cdot s_{2j})^2 .
$$
Apply RR260 (3) to this single nonnegative cylinder of length $2n(w+2M)$. As in JS261 (3), after $2n$th roots and $n\to\infty$ at fixed $S$ the normalized unmarked trace costs one and the pressure costs at most the first term of the exponent in (2). On the shortened torus $L^8\le L$. Dominate the gaps by $h(x)h(y)$ and use the trace denominator at least one. The cost is at most $(\operatorname{Tr} R_d^{2M})^{2n}$ before roots, with $\log\operatorname{Tr}R_d^{2M}\le8C_m D^3$. In the remaining independent slab integrals each pair contributes $\operatorname{Tr}[(\int ss^t\,d\nu)^2]\le r^{-1/2}$. The eighth root and the $2n$th root give (2). There is no independent-sampling assumption about the original cylinder. Interpolating the two padding powers on the unit strip as in JS261 raises the bound to $u/M$ for paddings at least $0<u<M$.

Thus for any fixed three marks $i,j,k$ ordered with strictly positive physical gaps along one axis, in either direction,
$$
                E_{\rm law} F_i F_k(s_i\cdot s_j)^2=o(1).              \tag{3}
$$
Use $F_i s_i^{\otimes2}$ at one end and the **scalar** $F_k$ at the other. Their conditional forecasts have norm at most their raw norms by Jensen. The stationary Markov property and Perron conjugation give exactly the padded column pairing or its adjoint. Rotate on the limiting law first, using RA252 §2 to approximate by stationary cylinders at each fixed cutoff. Local density convergence and the positive lower bound there justify truncation of unbounded ends. The third mark requires no directional agreement.

## 3. Count neighbors before taking absolute values

Choose $h_j>b_j$ and $0<\delta<h_0$. On two copies of a fixed finite rectangular grid of $N$ sites take time-reflected marks ending at $k h_0$ and forward marks starting at $l h_0+\delta$, with spatial strides $h_1,h_2,h_3$. Round strides and offsets to lattice steps converging to these physical lengths. Use only cross pairs with $l\ge k$. Unused cross pairs can overlap.

For $0<\eta<1$ retain vertices with $F_i\ge\eta F_*$ where $F_*=\max F_i$, and join retained candidate pairs with $|s_i\cdot s_j|>\eta$. On the event of an ordered triple of retained vertices with its middle joined to one end, (3) gives $E F_*^2$ restricted to that event $o(1)$, by summing the finitely many bounds at cost $\eta^{-4}$. Else each vertex has neighbors at **one** time level at most, since two distinct neighbor times on the same side give such a triple. In each spatial coordinate the neighbors have at most two values. Two distinct values strictly on the same side put a joined neighbor in the middle, while values on opposite sides put the vertex itself in the middle. A tie with the vertex is allowed. Thus degree is at most eight.

Sum $F_iF_j$ on these edges using $2F_iF_j\le F_i^2+F_j^2$. The expectation is at most $8N$. Omitted pairs cost at most $N^2\eta E F_*^2\le2N^3\eta$ and the exceptional set costs $o(1)$ at fixed grid and threshold. Restoring $z$ from $Pz$ costs $o(1)$ by raw Cauchy. First take the cutoff limit, then $\eta\downarrow0$. This bounds the sum of **expectations of absolute dot products** by $8N$ in limsup.

Define $C(t,x)=\int e^{-tE+i\sum_j h_j x_jp_j}d\widehat\mu$ for $t>0$, $x\in\mathbb Z^3$, summing spatial coordinates. Positive lags damp escaping energies, with the MT200 cone giving momentum tightness on each bounded energy band. Thus the signed pairings converge to these transforms with $t=(l-k)h_0+\delta$. Divide by $N$ and exhaust the grids, so the multiplicity of each fixed displacement divided by $N$ tends to one. For every offset on the same joint limit,
$$
 \sum_{a\ge0,\ x\in\mathbb Z^3}|C(a h_0+\delta,x)|\le8,\qquad
 \int_0^\infty\sum_x|C(t,x)|\,dt\le8h_0 .                           \tag{4}
$$
The second assertion integrates the first over $\delta$. No uniform convergence of the cutoff sums is used.

As in RA252 §4, for almost every $t$ the sum over $x$ dominates the density relative to probability Haar of the image of $e^{-tE}d\widehat\mu$ under $p\mapsto(h_jp_j\bmod 2\pi)_j$, by absolute Fourier inversion. At $E\le1/t$ its support there lies in arcs of joint Haar fraction at most $\prod_{j=1}^3 (h_j/(\pi t))$ by $|p_j|\le E$. Thus the sum is at least $\pi^3 t^3\mu([0,1/t])/(e h_1 h_2 h_3)$. Integrate using $\int_0^{1/E}t^3dt=1/(4E^4)$ and decrease all strides to $b_j$. This proves (1).

## 4. Remaining test and comparisons

The column also localizes an obstruction. If a separated pair has appreciable $E F_iF_j|s_i\cdot s_j|$, then for every raw nonnegative unit $H$ beyond $j$ with a positive physical gap, its part on $F_j\le L H$ vanishes for fixed $L$. Indeed (3) holds with $H$ in place of $F_k$ for local ends, and Cauchy against $E F_i H\le1$ suffices. A survivor must evade every such one-sided majorant. Test the Wilson conditional law on this remaining part. A directed rare exit in [PB210b §4](bands210b.md) evades a majorant on the outgoing endpoint, but has growing heat. The Walsh example of JS261 permits many small overlaps with no two-edge ordered path. It violates the stronger one-edge triple rule used here. [RA252 §6](rare252.md)'s dyadic energies with fifth-power weights illustrate why (1) alone gives no positive edge. A single slow bit escapes the growing-rank test.

The bounded heat on [UV235](outside235.md), total interacting identification, unselected vacuum uniqueness and physical gap remain open. No empirical inputs. Default-branch code and open-PR searches on Wilson thick boxes, conditional exits and Schatten nuclearity yielded no matching argument. Compared Marek Biskup, [Theorem 5.8 and (5.42)](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=50), for the neighboring-block reflection step, here applied through RR260 to one cylinder. The common projection and threshold order can be compared with [the separate source readings](sources258.md), OpenAI simultaneous comparison lines 960–1048 and the Alpöge–Anonymous–Claude mirror M56340 lines 147–165. No arithmetic theorem enters the bound.

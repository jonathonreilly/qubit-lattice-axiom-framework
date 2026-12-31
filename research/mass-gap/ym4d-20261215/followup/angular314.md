# AK314. Two separated rank ranges would have to carry one angular fourth moment

31 December 2026 UTC. Working implication with [rational controls](angular314.py) on [SH170i](heat170i.md), [SC170i §1](signed170i.md), [MT169i §3](moment169i.md), [US169i §§1–2](unequal169i.md) and [RW180i](window180i.md). We attack the power of the normalized ordinary Wilson log heat. Same-family analysis, no independent verification or continuum result.

Use the isotropic four-dimensional pure SU(2) Wilson integral, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, both spatial half actions and integrated temporal links. Use the axial frame only. At the **fixed** coupling $0<\beta<\infty$ take the two spectator periods at least four fixed or take their limit first, as in SC170i. Let $B$ be their product. Suppose $\Gamma_1>0$ in SH170i. Write $a=1-p$, $c=2/a$, $q=(1+c)/(2(2^a-1))$, $W=\Gamma_1 m^a$ and $u$ the optimizer of SH170i (5). In [AT168i §1](angular168i.md) take the positive angular kernel $C$ of side $m$ with its own bulk divided out. Let $T_j=\operatorname{Tr} C^j$ for real $j\ge1$. This is a different spectrum from either the one-side Gram in MP180i or the full Wilson time transfer.

At arbitrary corner pins respecting AT, along even $m$, for each fixed $0<d\le 1$,
$$
\liminf \frac1{dBW}\log\frac{T_{4-d}T_{4+d}}{T_4^2}\ \ge\ \frac{s_H-s_L}{4} > .148,
\quad s_L=(c-1)u^a,\quad s_H=3(1+c)/4-q/2.                    \tag{1}
$$
Here and below spectator-first statements mean corresponding sequential bounds. The last strict comparison follows from $s_H>1.4341$ (RW) and $s_L<.842$ by the brackets of SH (5). For example $c-1<1.549$, $u<.459$, $a>.784$ and $1.549(.459)^{.784}<.842$ already give $>.148$ by raising to power 125. For the other bound use $2^a>1.72292$ from the positive series for $2\operatorname{arctanh}(1/3)=\log 2$ and the exponential, and $c>2/.784871$. The runner includes those rational comparisons.

**Small ranks.** Put $r=\lfloor um\rfloor$, $U=m A_1(2r)$, $P=P_1(m,r)$, $Q=Q_1(m)$, $H=m A_1(m+r)$. SC gives $P-U=s_L W+o(W)$, $12H=2Q+P+5U+o(W)$. For fixed $0<\eta<s_H$ set $s=P-U+\eta W$. Measure log costs per $B$. In the single-copy split of US §2 start at $s$, with the fourth-moment square bound of MT. Each successive normalized singular band at exponents $t=s+k/B$ through $t+1/B$ costs in the cylinder pairing at most
$$
 Q/6+(t+1/B)/12+(P-t)/2+O_\beta(1)
 =H-5(\eta W+k/B)/12+o(W)+O_\beta(1).
$$
Sum square roots by the positive quadratic form before taking any absolute values of sections, as in US. The bands are exponentially negligible on the scale $BW$.

For the remaining rank $\le e^{Bs}$ head, let $L$ be the supremum over pins of $B^{-1}\log\|C_{\le s}\|_4$, retaining the first $\lfloor e^{Bs}\rfloor$ angular eigenvalues. In [ES168i (2)](split168i.md) replace $Q/2+O_\beta(1)$ by $L$. Indeed the positive column Gram has rank at most this cutoff, and the fourth norm of the compression is bounded by that of the head by min-max. The trace and fourth norm interpolation of PS167i (4) therefore gives $H\le L/3+s/12+U/2+o(W)$ using the periodic rectangle estimate on the narrow side. Thus $L\ge Q/2-\eta W/4-o(W)$. By power means on the head, at suitable pins
$$
 B^{-1}\log T_{4+d}\ge (4+d)L-ds/4-o(W)\ge (4+d)Q/2-[d s_L+(4+2d)\eta]W/4-o(W).
$$

**Larger ranks.** In RW180i (4) the head through $v=(s_H-\eta)W$ loses a fixed multiple of $W$ in the doubled square. This head exclusion uses no previous-frame upper and needs no ordering of the two frame coefficients. Indeed take $t=(s_H-\eta/2)W$ there. The two losses are $\eta W/2$ and $\eta W/8$ by substitution. SC gives saturation $Q_1(2m)=Q+P_1(2m,m)/2+o(W)$. Hence for some pins the tail of the first insertion has $B^{-1}\log\|C_{>v}\|_4\ge Q/2-o(W)$ by RW (2) with the full second insertion. Its largest eigenvalue is at most $e^{B(Q/2-v/4+O_\beta(1))}$ by AT. Therefore $B^{-1}\log T_{4-d}\ge (4-d)Q/2+dv/4-o(W)$.

**Keep the same pins.** In the axial frame $C=DD^*$ for the scaled triangle from [AT168i §1](angular168i.md), mapping one leg and the diagonal data to the other leg. Altering the three corner spectator arrays multiplies this triangle by a positive function on each leg and a scalar. Indeed mixed faces incident on these arrays use a leg edge. At either acute pin only one such edge belongs to this triangle, at the right angle both do, and all eligible mixed faces lie on their respective leg. Pure spectator faces at the pins give scalars. The diagonal active Gaussian features contain no spectator links. Thus the two multipliers, scalar and inverses have norms at most $e^{O(B\beta)}$. By min-max all ordered singular values of $D$ and hence all ordered eigenvalues of $C$ change by factors between $e^{-O(B\beta)}$ and $e^{O(B\beta)}$. This argument does not assert pointwise order on signed truncations. At $d=1$ one can instead compare only complete positive integer moments by bounded incidence after the joins. In particular one can impose both rank conclusions on the same axial spectrum. Combining both bounds at common pins with $B^{-1}\log T_4\le2Q+O_\beta(1)$ and letting $\eta$ decrease proves (1).

**Check and limitation.** Take two blocks, each of $N_i=\lceil e^{BWs_i}\rceil$ copies of $N_i^{-1/4}$ for $i=L,H$. Their fourth contributions are both one, and $T_{4-d}T_{4+d}/T_4^2=(2+(N_H/N_L)^{d/4}+(N_L/N_H)^{d/4})/4$ meets the rate exactly. A flat list gives ratio one. General positivity permits both. Differentiability at order four of a limiting $B^{-1}m^{-a}\log T_j$ on a neighborhood of four, even along an even subsequence, forces the axial coefficient to vanish and hence the diagonal one by SC. No such differentiability has been obtained. Even little-oh at this power need not rule out the free Bose heat proportional to inverse period cubed per volume or a hidden collapsing two-state sector of bounded log heat. This does not yield the .79 physical test in SD311, GA30.5, uniform loss after arbitrary waits, interacting matching or a simple limiting vacuum.

**Source comparison.** Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood, Tristan Romanov, Ikailo John Sessford and Sanjeevan Singha Roy, [Lemma 25 and Theorem 7](https://www.preprints.org/manuscript/202611.1282/v1), cancel the leading transfer power then iterate the squared excited heat with a volume charge, using Lemma 22 and Proposition 26 for the iteration and assuming (B*) on all tori of sides in $[2T_0,48T_0)$. That hypothesis is separate from (1). No external theorem is imported. Default branch and open PR queries for Wilson angular moment entropy and Wilson transfer Schatten fourth spectral rank returned no matching estimate. Working references on this branch are listed above.

For the physical check take a two-state conditional reset with arbitrary stationary rare probability in $(0,1)$ and ratio $e^{-g/m_0}$, where $m_0$ denotes inverse spacing. At $M/m_0\to A>0$ its purity tends to $(1+e^{-2Ag})/(1+e^{-Ag})^2$ and passes SD311 for $Ag$ sufficiently large. Sending $g$ to zero instead gives one half independently of the rare probability and of any prior wait in the normalized centered state. Each contributes at most $\log 2$ to log heat. In contrast the zero-mode-deleted massless Bose gas has log heat of order at least $(L/\log L)^3$ at the GA30.5 period by retaining the nonzero momenta of energy at most $1/(C_*\log L)$. The argument above has no uniform control as the coupling runs or the side and spectator limits move together.

## Why taking arbitrarily many copies does not settle the estimate

Write $w_i=\lambda_i^4/T_4$ for the normalized fourth powers of the eigenvalues of the same fixed-pin $C$ and $H_\alpha=(1-\alpha)^{-1}\log\sum w_i^\alpha$. At $\alpha=1$ use Shannon entropy. These quantities are finite for $\alpha\ge3/4$ by the third trace. For each fixed $z=d/4\in(0,1/4]$ the separate bounds above imply
$$
 \limsup\frac{H_{1+z}}{BW}\le s_L,\qquad
 \liminf\frac{H_{1-z}}{BW}\ge s_H.
$$
Indeed the logarithm in (1) equals $z(H_{1-z}-H_{1+z})$, and each individual bound uses only the upper on $T_4$ and its corresponding lower on $T_{4\pm d}$. At least one of the deficits from Shannon entropy is thus at least $(s_H-s_L-o(1))BW/2$. All three entropies multiply by $k$ on $k$ independent copies.

More directly, for any fixed sufficiently small $\delta>0$ the head through log rank $(s_L+\delta)BW$ and the tail beyond $(s_H-\delta)BW$ must **each** have fourth-power probability $\exp[-o(BW)]$ or larger. For the head use $\eta<\delta/2$ in the small-rank proof, then let $\eta$ tend to zero with the retained cutoff still fixed at $s_L+\delta$. The tail follows by the large-rank proof. In both estimates the log loss from changing pins is at most $O(B\beta)$ and the single-copy band sum and geometric pin allowances cost $O_\beta(B)$. They vanish only after division by $BW$ at fixed coupling and growing side.

The $k$-fold head with threshold $k(s_L+\delta)BW$ contains at least the probability of the product of the individual heads, by maximal mass of the first ranks. For the tail take the ceiling of $\exp[(s_H-\delta)BW]$ in each copy, allowed by first using $\delta/2$. Every index tuple beyond all these ceilings has at least the product of the ceilings many tuples preceding it. Order ties with the latter first, which preserves the total ordered tail weight. Thus both product estimates cost at most $k\,o(BW)$ in negative log probability. The corresponding log loss in fourth norm is one quarter as large. A pin change on all copies alone can cost $O(kB\beta)$.

At each fixed box the independent sums of $-\log w_i$ concentrate at $k H_1$ by the weak law, and the log rank divided by $k$ has the same limit in probability. Indeed the rank of a word is at most its reciprocal probability. Conversely the probability of rank below $e^{k(H_1-2\epsilon)}$ among words of probability at most $e^{-k(H_1-\epsilon)}$ is at most $e^{-k\epsilon}$. This concentration concerns probability tending to one. The previous estimates allow both far events to have probabilities tending to zero.

For the two-block control let $D=\log(N_H/N_L)>0$. Then $H_1=\log 2+\frac12\log(N_L N_H)$ and
$$
 H_{1-z}-H_1=H_1-H_{1+z}=z^{-1}\log\cosh(zD/2).
$$
At fixed $z>0$ each equals $(s_H-s_L)BW/2+O_z(1)$ at large $BW$. At $k$ copies all-low words of rank through $N_L^k$ have total probability $2^{-k}$. Above rank $\lfloor e^{k(s_H-\delta)BW}\rfloor$ the all-high words alone give at least $2^{-k}(1-e^{-k\delta BW})$. The log fourth-norm deficits of these two portions are thus at most $k\log 2/4+o(k)$ as $k\to\infty$ at fixed box. This divided by $kBW$ tends to zero as the box grows. In particular neither a single typical log rank nor analyticity at every finite box contradicts (1). A uniform large-deviation rate proportional to $BW$ for ranks outside one sufficiently narrow interval would be different. Neither that rate nor absence of the entropy split is proved for Wilson.

## A variance estimate to try next

At a fixed box define $F(t)=\log\sum_i w_i^t$ and $\mu_t(i)=w_i^t e^{-F(t)}$ on the positive weights. On a neighborhood of $[3/4,5/4]$ the trace-class assumption on $C$ allows two derivatives, by bounding both log powers with a slightly smaller positive power and using $\sum w_i^{1/4}<\infty$. Then
$$
 F''(t)=\operatorname{Var}_{\mu_t}(\log w_i),\qquad
 z(H_{1-z}-H_{1+z})=\int_{-z}^z(z-|u|)F''(1+u)\,du.
$$
For every fixed $0<z\le1/4$, a positive coefficient therefore forces
$$
 \liminf\frac{\sup_{|u|\le z}\operatorname{Var}_{\mu_{1+u}}(\log w_i)}{BW}
 \ge\frac{s_H-s_L}{z}.
$$
This time $F''$ concerns the tilted fourth-power weights of a single corner kernel. For any fixed neighborhood a uniform upper $O(Bm^a)$ there would force $\Gamma_1=0$ by letting $z$ tend to zero **after** the size limits. The two-block example has variance $D^2/4$ at $t=1$. For $k$ copies the variance multiplies by $k$, so this example still violates a uniform bound of order $kBm^a$. A bound only at $t=1$ cannot justify the integral upper.

Indeed keep the same two sizes but give the high block total fourth-power probability $D^{-2}$ for $D>2$, distributing both masses uniformly. Take eigenvalues equal to the fourth roots of those probabilities. The variance at $t=1$ is $D^{-2}(1-D^{-2})(D+\log(D^2-1))^2=O(1)$, yet the two Rényi entropies at $1\pm z$ retain their respective leading orders because $\log D=o(BW)$. The two tilted block masses coincide at $t=D/(D+\log(D^2-1))\to1$, where the variance is $(D+\log(D^2-1))^2/4$. This locates the failure even with strictly positive weights at each finite size.

**Decision.** A fourth-moment split would now have to pay for both ends of the angular spectrum at the same pins. Seek the indicated variance bound on a full neighborhood of order four. Concentration on independent powers alone is insufficient. Even vanishing of this particular heat coefficient would leave the positive-scale Wilson estimate open, so keep [GR314](gram314.md) and SD311 as the decisive tests.

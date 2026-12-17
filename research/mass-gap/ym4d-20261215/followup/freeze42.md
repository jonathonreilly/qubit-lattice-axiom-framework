# BF42. A binary test makes the moving band strictly smaller

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead42, bitcheck42 and bitaxis42. Same-family working argument. Builds on [PL42](plane42.md), [TR42](tensor42.md), [AX42](critic42.md), [ET41](et41.md). The inputs are the actual Wilson estimates there. No independence across rows or bits, assumed decay of correlations, or arithmetic theorem.

## 1. Result

Take isotropic four-dimensional pure SU(2) Wilson, probability Haar, half trace and action $\beta\sum_p(1-\operatorname{Re}U_p)$, $\beta>0$. Infinite time first at even spatial side $n$, then $a\downarrow0$, $L=na\to\infty$. Use $H=-a^{-1}\log R$ at the physical Perron normalization and $Z_j=\operatorname{Tr}R^j$. Suppose
$$
 2au\sim C_*\log L,\qquad A_L=1+\log Z_{2u}=o(L),\qquad
 A_L\le L^{\delta+o(1)},\qquad 0\le\delta\le1,\quad C_*>0 .
$$
For any real bounded gauge-invariant word $|F|\le1$ of bounded physical extent as in PL42, let $g$ be its prediction on the initial cut, $\nu_g$ its cutoff spectral measure and
$$
 E\in(0,(3-\delta)/C_*),\qquad Y=1_{[0,E]}(H)g(X_0),\qquad T=L/A_L .
$$
The following strengthens tightness in PL42 (10) to convergence to zero in the same energy units.
$$
 \boxed{\quad \nu_g([\epsilon/T,E])\longrightarrow0
                     \quad\text{for every fixed }\epsilon>0 .\quad} \tag{1}
$$
For any one of the four axes, the stationary path satisfies
$$
             \|Y-U_\ell Y\|_2=o(1)\qquad\text{if }a|\ell|=O(T).      \tag{2}
$$
Uniformity here and below means every such sequence of displacements. This includes the endpoint $\delta=1$ under the stated little-oh, even when $au/T\to\infty$. The scalar multiplicity example in PL42 §5 could keep a nonvanishing projection at $4/T$. The argument excludes such a projection of the tested words on the Wilson inputs. It gives no absolute exclusion of cutoff eigenvalues of vanishing overlap.

## 2. A row of alternating orientations

Fix an axis. Consider a deterministic genuine bit $B\in\{-1,1\}$ with all endpoints inside axial radius $r-1$ about zero in steps. Let $B^+=B$, $B^-=\theta_0 B$ under site reflection in this axis. For step $s>2r$, take $N=2m+1$ equally spaced translates alternating orientations, with total extent at most $n/3$. Other endpoints may extend tangentially. Write
$$
 q(s)=\tfrac12\big[\Pr(B^+\ne U_s B^-)+\Pr(B^-\ne U_s B^+)\big],
 \qquad h_s=H_{\rm Sh}(\mathrm{row})/(N-1)
$$
using Shannon entropy in nats. For the mean over all $N-1$ transitions, let $p$ denote the probability, given that target's preceding bits, of a flip from its predecessor. Average over prefixes as well. Thus $\mathbb E p=q(s)$ and $\mathbb E h_2(p)\le h_s$ for binary entropy $h_2$.

The conditional mean has mean squared error $4\mathbb E[p(1-p)]$. Reflect each target through the plane $r$ steps forward from its predecessor. All predecessors lie in the other half. Site RP bounds the squared norm of the prediction by the target's reflected correlation as in AX42 (1), now with no coin. Both orientations occur equally often as targets. Hence, writing $q=q(s)$,
$$
 \tfrac12 q(2s-2r)\ \le\ \mathbb E[p(1-p)]
 \ \le\ q(1-e^{-h_s/q}),\qquad q(2s-2r)\le h_s .                  \tag{3}
$$
Indeed $h_2(p)\ge2p(1-p)$ and $h_2(p)\ge-p\log p$. Jensen under the probability weighted by $p/q$ gives $\mathbb E p^2\ge q e^{-h_s/q}$, using zero by continuity for $q=0$. This is the gain from a true bit. Private signs with permanent noise would not transmit this conclusion.

Here is the consequence for any physical scale $S\le L$ tending to infinity. Suppose $ar=o(S)$, both orientations are stable under bounded-step shifts in probability, and whenever $as/S\to\eta$, $0<\eta<1/128$, the rows above with $m=\lfloor n/(16s)\rfloor$ obey
$$
                        \limsup h_s\le K\eta                         \tag{4}
$$
for a common finite $K>0$. Then $q(s)\to0$ for every such spacing. In fact starting with $s_0=s$, choose $s_j$ nearest $(s_{j-1}+2r)/2$. Along any further diagonal subsequence take all the limits of $q(s_j)$, and put $\eta_j=2^{-j}\eta$, $\rho_j=\lim q(s_j)/\eta_j$. Rounding changes a flip probability by $o(1)$ at each fixed step. By (3) at $j+1$ and $j$,
$$
                 \rho_j\le K/2,\qquad
                 \rho_{j-1}\le\rho_j(1-e^{-K/\rho_j}) .
$$
If $\rho_0>0$ then every $\rho_j\ge\rho_0$ and the factor is at most $1-e^{-K/\rho_0}<1$, impossible. Two steps give same-orientation stability. Divide any displacement tending to a fixed positive multiple of $S$ into a fixed even number of equal such smaller steps up to bounded rounding. Differences of two such displacements handle ratios tending to zero. Taking subsequences proves same-orientation stability for every displacement $O(S)$.

## 3. Paying (4) with a transverse reflection

By PL42 §2 take $G=J^{-1}\sum_{j=1}^J U_0^{2hj}F$ with $\|G-Y\|_2=o(1)$, $J\to\infty$ sufficiently slowly and $ah$ bounded above and away from zero. Thus $G$ has bounded spatial widths and time diameter $o(T)$, and $|G|\le1$. From PL42 (6), (9) it is stable in mean square under **every** physical displacement $o(T)$ along any axis. Pass to a subsequence on which the one-site distribution of $G$ converges. For each continuity threshold $c$, use $B=2\,1_{\{G>c\}}-1$. This inherits the shift stability in probability by first allowing a fixed threshold margin and then taking it to zero. Reflections preserve it. Use $S=T$ in §2, with $r$ chosen to contain the word and its reflection and $ar=o(T)$.

For any chosen row direction there are two other **spatial** axes $x,y$. Put $M\asymp L/\log L$ copies of the row along $x$ with gaps at least $2u$ between supporting slabs, including the closing gap. Reflect the whole grid in $y$ across an empty gap $2u$, leaving at least $2u$ in the other cyclic gap. All bits, including time-reflected ones, fit after a common translation in a time slab of width at most $n/2$. Denote the original grid by $\sigma$ and its reflection by $\tau$. TR42 (2) on $x$ and separately on $y$ yields
$$
 M H_{\rm Sh}(\mathrm{row})\le H_{\rm Sh}(\sigma)+M\log Z_{2u},
           \qquad I(\sigma;\tau)\le2\log Z_{2u}.                     \tag{5}
$$
The bits use degenerate binary channels. Both estimates are on unconditioned records.

Use the same public order on the two grids and put $W_i=\sigma_i-\mathbb E[\sigma_i\mid\sigma_{<i}]$. This is a raw function of the original grid, $|W_i|\le2$. Its reflection is the analogous innovation of $\tau$. For a function $W$ supported in $y$-radius $h$ about zero, write
$$
 C_W(d)=\mathbb E[(\theta_0 U_{h+1+d/2}W) U_{h+1+d/2}W]
$$
in direction $y$, with even $0\le d\le2u$. Use these placements in (5), enlarging $h$ at the outset if necessary. For $P=MN$,
$$
        0\le P^{-1}\sum_i C_{W_i}(2u)\le\sqrt{2I(\sigma;\tau)/P}
                                      \lesssim_\eta \sqrt{\log L/L}. \tag{6}
$$
As in AX42 §2, condition each innovation of $\sigma$ on its prefix and all of $\tau$. The sum of squared norms of the conditional means is at most $2I$ by binary Pinsker and the chain rule. The reflected innovations have squared norms at most one. Use Cauchy. Nonnegativity is site RP.

The functions $C_W$ are log convex on even steps. Indeed the correlation at a displacement $j=h+1+d/2$ from the plane is also the reflected pairing at displacements $j-1,j+1$ by translation. Site RP gives the log convex inequality, including zeros. All the displacements used are well inside the half. By Hölder the average $\overline C$ is log convex too. For even $b$ with $ab\to B_0>0$ fixed,
$$
              \overline C(b)\le 4^{1-b/(2u)}\overline C(2u)^{b/(2u)},
      \qquad \limsup\overline C(b)\le4e^{-B_0/(2C_*)}.             \tag{7}
$$
Pair each $W_i$ with its own **unreflected bit** translated toward negative $y$ by $2h+2+b$, so that $W_i$ itself is on the positive side. This changes $\mathbb E W_i\sigma_i=\mathbb E W_i^2$ by $o(1)$ uniformly, since the shift is physically bounded. Reflection Cauchy through the middle bounds the absolute pairing by $\sqrt{C_{W_i}(b)}$, with the opposite bit costing at most one. Average, use (7), then take $B_0\to\infty$. This proves $P^{-1}\sum_i\mathbb E W_i^2=o(1)$. Binary conditional entropy tends uniformly to zero with conditional variance, so the chain gives $H_{\rm Sh}(\sigma)=o(P)$.

Since $N-1\asymp A_L/\eta$, (5) now gives (4). The argument did **not** take the partners across $2u$ to be equal. That shortcut would need control of shifts of order $\log L$, possibly much larger than $T$.

Apply §2 and then approximate the identity on $[-1,1]$ by step functions with continuity thresholds to obtain (2) for $G$ and hence for $Y$. Every subsequence permits the extraction above. At time lag $\ell=\lceil T/a\rceil$,
$$
          \|Y-U_\ell Y\|_2^2
             =2\int_{[0,E]}(1-e^{-a\ell t})\,d\nu_g(t),
$$
which proves (1).

## 4. A two-scale price and a conditional uniqueness test

One can use even later heats than in PL42 §4. Take $2u\le 2v\le n/2$, and write
$$
 D=1+\log Z_{2v},\qquad M\asymp L/(av),\qquad
 P_*=D+A_L L^\xi/M^2 .
$$
Use any **fixed** $\xi>0$, or use $\xi=0$ if $au=O(T)$, in particular if $\delta<1$. Whenever $P_*\lesssim A_L$, (1)–(2) hold at scale
$$
                              S=L/P_* .                              \tag{8}
$$

To prove this, keep $B$ and the original short comparison gap $2u$ of §3. Now take $M$ groups with gaps at least $2v$ on **each of two** spatial axes transverse to the row. These fit with absolute constants, using one group if necessary. There are $M^2$ rows with $N-1\asymp P_*/\eta$. For a time row use the remaining spatial axis for comparison. For a spatial row use time for comparison. By TR42 (3) in its relative entropy form,
$$
 M^2 H_{\rm Sh}(\mathrm{row})
       \le H_{\rm Sh}(\sigma)+(M+M^2)\log Z_{2v}.                   \tag{9}
$$
First split on one group index and then separately on the other within each unconditioned group. The original grid fits in a time slab of width at most $n/2$. No actual conditioning of the field is used to change axes.

For $\xi>0$ reflect the grid as in §3 at gap $2u$. For the time comparison, mutual information across the gap is at most $\log Z_{2u}$ by the squared density bound on the stationary endpoints (using monotonicity for a larger gap). Site RP and the interpolation apply also in time. The grid radius in the comparison axis is $O(h)$ if spatial and $O(Jh)=o(T/a)$ if temporal. Thus the unreflected testing translation of two radii plus $b+2$ has vanishing cost by PL42 even in the latter case. In (6) the average now costs at most
$O_\eta(\sqrt{A_L/(M^2P_*)})=O_\eta(L^{-\xi/2})$.
This still gives $H_{\rm Sh}(\sigma)=o(M^2N)$, since $B_0$ in (7) can be arbitrarily large. Apply (9), then §2.

For $\xi=0$, $au=O(T)$, compare to an **unreflected translate** of the entire grid at the same empty gap $2u$. By (2) at the already established scale $T$ and threshold continuity, corresponding bits disagree with probability $o(1)$ uniformly. The translated grid has mutual information at most $2A_L$ with the first, by TR42 (2) or the endpoint bound in time. Bounding conditional entropy by the sum of binary disagreement entropies gives
$H_{\rm Sh}(\sigma)\le2A_L+o(M^2N)$.
The term $2A_L/M^2$ is included up to a constant in the price. This proves (8). The case $\xi=0$ needs no independence between grid errors.

In particular if $au=O(T)$ and $Z_{2v}=O(1)$ at some $av=O(L/\sqrt{A_L})$, the concentration reaches scale $L$. The version with $\xi>0$ uses $av=O(L^{1-\xi/2}/\sqrt{A_L})$ instead. At this scale,
$$
                     \limsup Z_{n/2}<2                               \tag{10}
$$
suffices to eliminate the entire low band of the **centered** words. Choose $\epsilon>0$ so small that the limsup is below $1+e^{-\epsilon/2}$. The simple cutoff top already contributes one, so eventually there is no positive energy below $\epsilon/L$. Use (1) at scale comparable to $L$ for the rest. On a total matched centered family this would give uniqueness and the physical lower edge $(3-\delta)/C_*$ on the vacuum complement, by the positive-time spectral approximation in TR42. If one extra static direction is detected at these scales, (10) must fail. A centered word missing that direction cannot eliminate it. None of these heat upper bounds or the required interacting construction is supplied here.

## 5. Controls, origin and next obligation

A two-state stationary Markov chain with bit correlation $e^{-|t|/T}$ has $q(\eta T)\sim\eta/2$ at small $\eta$. Its entropy rate per observation is $h_2(q)\sim(\eta/2)\log(1/\eta)$, violating (4) despite a conditional variance of order $\eta$. The flip probability is already visible to a single persistence predictor, so retaining the entropy is essential. The static bit has $q=0$ and bounded total entropy. A rank-one vacuum plus a level $o(1/L)$ can have $Z_{n/2}\to2$. The strict test (10) is intentional. A massless nonzero oscillator gas already fails the original short heat by [LF42 §3](lift42.md). For the large-$\beta$ Wilson comparisons the survival of the stated massless law similarly contradicts the short heat via TR42. A unit mass oscillator gas at physical time $10\log L$ passes the scalar tests by LF42. None of the surrogate controls is used as a Wilson implication.

The initial attempt copied a row across a gap of order $\log L$ for all $\delta$, which the earlier small-shift estimates do not justify. Using the whole grid, its **own** prefixes and the same public placements on both sides repairs that step. A fresh full replica adds another full information budget. The rows on one path are not independent samples. No efficient way of sampling rare prefixes is claimed. The separate source paths are in [TR42](tensor42.md#sources-and-next-test), [LF42](lift42.md#4-readings-and-tests) and [AX42](critic42.md). The copy cost here is (5) or (9), with a true bit and a common threshold taking the place of the diluted sign. See [diagnostic](freeze42.py) and [output](FREEZE42.txt) for exact oriented row laws and scalar controls. The last diagnostic has $D$ independent binary coordinates at energy $D/L$ with $D=\sqrt L$. Its scalar heats pass the test, but a coordinate overlapping those levels cannot satisfy the Wilson estimates used here. Default-branch, open PR and literature searches for binary entropy and reflection-positive prediction gave no directly used proof. No priority claim. Next try to prove the short heat and a bounded later heat in the aspect range of (8), or find a Wilson mechanism forcing (10) to fail.

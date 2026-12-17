# SX45. Detecting a hidden return by disclosing one witness per occupied level

17 December 2026 UTC. Lead45 with tkcheck45 and sixcheck45, OpenAI GPT-6.3 Astra max. Same-family working argument. Use [TK45 §§1–2](tensor45.md), [TC45](tkcheck45.md), [SC43](tscheck43.md), [TS43](tensor43.md), [TR42](tensor42.md) and [VH45 §2](visible45.md). None supplies the short upper bound at the proposed crossing.

## 1. The signal and the limits

Take pure isotropic Wilson SU(2) with probability Haar and half trace on the even spatial side $n$, infinite time first at every cutoff. Keep the actual stationary physical transfer $R$ at its ordinary Perron normalization, spacing $a\downarrow0$, $H=-a^{-1}\log R$ on its positive spectrum, $L=na\to\infty$, $Z_j=\operatorname{Tr}R^j$. As in SC43 suppose
$$
 2au\sim C_*\log L,\quad C_*>0,\quad
 A=1+\log Z_{2u}=o(L),\quad T=L/A,\quad
 m=\lfloor T^{1/4}/(\log T)^{3/2}\rfloor .
$$
Here $m$ counts time steps of a coarse row. It does **not** denote the inverse spacing. The short assumption could use the flat-neutral heat $Z^0_{2u}$ up to $\log 8$ by [J9](joint9.md).

For any real gauge-invariant $|F|\le1$ supported on $[0,h]\times[-h,h]^3$ with $ah$ bounded above and away from zero, write $g$ for its prediction at the initial slice, $\nu_g$ its physical spectral measure. For every fixed $0<e<1/C_*$,
$$
 \boxed{\quad\int_{[0,e]}\min(Tx,1)\,d\nu_g(x)
    \ \lesssim\ \frac{\log m}{m}\asymp T^{-1/4}(\log T)^{5/2}.\quad}       \tag{1}
$$
There is no assumption on later heat beyond monotonicity. This reaches the first term of SC43 (2) without the second. In particular for $A\le L^{1/5-\epsilon}$ with fixed positive slack, **all** the surviving weight below $e$ returns at $n/2$, with an absolute $o(1)$ error. The interpretation for the extra vacuum and the strictly positive band is in §4.

The new step is to place the rows across pairs of spatial blocks. An occupied projected level needs just one witness. The squared density bound on the time half pays for a tail estimate on the number of such witnesses. A sparse fixed list of block pairs suffices even when $A$ is much larger than any power of $m$.

## 2. A fixed list and a code at each threshold

Use the actual $x$ spatial average $\mathcal B$, the $J=\lfloor T^{3/4}\rfloor$ time averages making up $G$, and the bit $B=2{\bf1}_{G>z}-1$ of SC43 §§2–3. Average the public threshold $z$ uniformly on $[-1,1]$ **after** the fixed-threshold estimates. Choose $s$ divisible by four with $as\sim T/(128m)$. In units of $s$ let $V_p$ be the row of $m+1$ bits at spatial site $p$ at times $0,\ldots,m$. For each of the first two spatial axes the integrated probability of disagreement of neighboring **whole rows** is $O(1/m)$ by TK45 (2). This estimate uses both orders in the prefix reflection. It needs the copy cost in SC43 (5), including its small-buffer case for very large boxes.

Set
$$
 \ell=\lceil K\log m\rceil,\quad r=\lfloor m/\ell\rfloor,\quad
 b=\lfloor A\rfloor,\quad N=\lceil4bm^2\rceil ,
$$
where $K$ is a sufficiently large absolute constant chosen last. There is a list of $N$ pairs $(i_1,i_2)$ of block indices in $\{0,\ldots,b-1\}^2$, with repetitions allowed, such that for every $f_1,f_2$ on this index set with values in $[0,1]$,
$$
 \frac1N\sum_{\rm list} f_1(i_1)f_2(i_2)
 \ \le\ \prod_{j=1}^2\left(\frac1b\sum_i f_j(i)\right)+\frac1m.          \tag{2}
$$
Indeed draw the pairs independently and uniformly for this existence proof. For any fixed rectangle of subsets the upper-tail probability is at most $e^{-2N/m^2}$. The log moment of a centered Bernoulli variable has value and derivative zero at zero and second derivative at most $1/4$ under any tilt, which gives the bound by optimization. Union over at most $2^{2b}$ rectangles. Integrate the resulting indicator inequalities over both heights to get (2). Fix such a list before seeing the field or threshold. One can also average the argument over independently drawn lists with the same bound up to a smaller error by increasing $N$ by a logarithmic factor. Existence alone suffices.

In each listed block take every start $x=(x_1,x_2)\in\{0,\ldots,r-1\}^2$. The group consists of the $\ell$ rows at
$$
 p_j=(8m i_1+\ell x_1+j,\ 8m i_2+\ell x_2+j,\ 0),\qquad 0\le j<\ell .
$$
Require equality of all these rows and all their neighbors in the directions $\pm e_1,\pm e_2$. This fails with integrated probability $O(\ell/m)$ by the whole-row estimate, taking two steps between consecutive rows. A start is successful if equality holds and its row changes. Give it the first change index $0\le k<m$ and the sign just before the change. At a given field and threshold, for each $d=\sigma e_j$, $\sigma\in\{-1,1\}$, in block index $i_j$ it has coarse label
$$
                       t+\sigma x_j,\qquad t=\lfloor k/\ell\rfloor .
$$
Collect the distinct labels for that direction and index **over all partners in the list**. Let $X_{d,i}$ be the count there and $X=\sum_{d,i}X_{d,i}$.

For each label keep just one witness, taking the first in deterministic order. Encode the set of tokens consisting of the direction, list slot, both start coordinates, $k$ and the sign. These data recover the block index and label of the token. For a code of size $v>0$ the number of possibilities is at most
$$
 \binom{8N r^2m}{v}\le (C b m^5/v)^v\le \exp(Cb+C v\log m).              \tag{3}
$$
In the last step use $v\log(b/v)\le b/\mathrm e$. Addressing an arbitrary list slot independently for each token **without** the set count would introduce an uncontrolled $\log b$. The empty set is one code.

For a fixed code take the direction with most tokens. It has at least $v/4$. Within that direction, each recorded witness supplies $\ell$ distinct fine levels $k+d\cdot p_j$ in an interval within $2\ell$ of its coarse label times $\ell$ plus the signed block offset. The intervals have multiplicity at most five within an index. Different indices have disjoint intervals. Thus at least $\ell v/20$ distinct levels occur. Their span in lattice units is at most $(8b+3)ms<n/2$ eventually, and all anchor levels are even. The temporal record fits in a time half. These inequalities hold also for negative signs and for arbitrary growth of $b$.

Under the **ordinary** four-torus probability $Q$, the probability of this code is at most
$$
                    (Z_{n/2}^2/Z_n)\exp(-c\ell v).                       \tag{4}
$$
Indeed the proof of TK45 (4) uses a maximal subset of levels separated by a sufficiently large fixed integer $D$ and a single diagonal. For each selected level the witness specifies a signed half difference of the bit and its translate by $s(e_0+d)$ equal to one. The neighbor requirement fixes that second bit. The product of one plus these differences is nonnegative everywhere and $2^{\#\text{selected}}$ on the code. The slabs have width $O(s)$, separations at least $Ds/2$ in diagonal steps and the closing translation is retained. TS43's one-diagonal displacement bound with radii $Ds/8$ costs $C/D$ per selected factor in the subset expansion. Choose $D$ large before $K$. Positions, signs and the greedily retained subset for a particular code are fixed **before** evaluating its probability. Any other constraints used to choose that code only shrink the event.

Write $P$ for the stationary cylinder probability. The half-period square bound [TR42 (1)](tensor42.md) gives $P(\text{code})^2\le Z_n Q(\text{code})$. The torus denominator cancels. Since $\log Z_{n/2}\le A$, choosing $K$ large in (3) yields
$$
 P(X=v)\le\exp(C_1 A-c_1\ell v)\quad(v\ge1),\qquad
                   \mathbb E_P X^2\le C (A/\ell)^2 .                    \tag{5}
$$
For the moment, stop first at $2C_1 A/(c_1\ell)$ and sum $v^2e^{-c_1\ell v/2}$ above it, at most $C/\ell^2$ for $\ell\ge1$. This includes $A/\ell<1$. The square bound is crucial. A relative entropy estimate on the code by itself need not control the second moment.

## 3. The two axes multiply

In axis $j$ and block $i$, a successful start's coordinate $x_j$ is half the difference of two labels in the opposite directions. Therefore the fraction $f_j(i)$ of possible coordinates is bounded by
$$
 \min(1,X_{e_j,i}X_{-e_j,i}/r)
       \le \frac{X_{e_j,i}+X_{-e_j,i}}{2\sqrt r}.
$$
These fractions can depend on the entire field and on the fixed list. Even so, the fraction of successful starts over the list, counting repetitions, is bounded by (2) and hence by $X^2/(4b^2 r)+1/m$. By (5) its average is $O(1/(\ell^2r)+1/m)=O(1/m)$. At every start the endpoint mismatch implies success or a failed neighbor test. Translation invariance and threshold integration give
$$
 \overline{P(B\ne U_0^{ms}B)}
       \le O(\ell/m)+O(1/m),\qquad
 \mathbb E|G-U_0^{ms}G|^2\lesssim (\log m)/m .
$$
For the last step use the threshold identity and $|G|\le1$.

Apply SC43 §3 to the two endpoint predictions. On $[0,1/J]$ the time-average multiplier in the initial prediction of $G$ is bounded below. The quadratic form of $1-R^{ms-(2J+1)h}$ on this prediction is bounded by the squared displacement, by positivity and the contraction bound on the final prediction. Here $ams\sim T/128$ and $a(2J+1)h=o(T)$. This controls the weighted integral on that band for $\mathcal B g$. With $p=\lceil\log T\rceil$, SC43 (6) bounds the costs of replacing $\mathcal B g$ by $g$ **on the low band** and of restoring $[1/J,e]$ by $O(T^{-1/4}p^2(1+\log p)^2)=O((\log m)/m)$. This proves (1).

## 4. Long waits and the zero sector

For any fixed $0<e_0<1/C_*$ and $e>e_0$ one can append
$$
 \nu_g([e_0,e])\ \lesssim\ \frac{\log^2 T}{T}+4^{-p}
   +\frac{A}{L^3}\exp(2aue)\log^2 T\log^2 L .                        \tag{6}
$$
Use SC43 §4 with $b_0=\lceil C_1/(ae_0)\rceil$ instead of $\lceil C_1J/a\rceil$. Its diagonal interpolation is invertible on this band since $C_0e^{-C_1}<1/2$. The longitudinal pitch is of order $p^2$ in physical units, count $m'\asymp L/p^2$, total count $N'\asymp L^3/(p^2\log^2 L)$. The row sign divergence per site and transverse split cost together are $O(A/m'+4^{-p})$ as there. Use VH45 (5)–(6) **on ordinary slices** for these private signs. The prefix predictor costs the divergence per site and the remaining prediction costs $C e^{2aue}A/N'$ on this band. Invert the bounded multiplier and square the triangle inequality. This gives (6) and recovers vanishing on every closed positive band below $(3-\delta)/C_*$ for $A\le L^{\delta+o(1)}$, $\delta<1$. The new issue in (1) is the approach to zero.

For centered neutral $g$, fixed $0<e<1/C_*$ and arbitrary wait $w\ge0$, the low-band part of the change of the return over $n/2$ steps satisfies
$$
 0\le \int_{[0,e]} e^{-wx}(1-e^{-Lx/2})\,d\nu_g(x)
 \le C A(\log m)/m .                                                 \tag{7}
$$
If $A\le L^{1/5-\epsilon}$ then the right side tends to zero, since it costs $O(A^{5/4} L^{-1/4}(\log T)^{5/2})$. Taking $w=0$ and bounding the omitted high-band return exponentially identifies $\langle g,R^{n/2}g\rangle=\nu_g([0,e])+o(1)$. If mass $\ge c>0$ persists there, the Rayleigh bound on the projected component gives a neutral excitation with $n/2$ return $1-o(1)$, hence $\liminf Z^0_{n/2}\ge2$ on that subsequence using finite-cutoff simplicity.

Thus a vanishing undifferenced centered return on a **total** matched bounded family, or $\limsup Z^0_{n/2}<2$, suffices under this short bound to exclude an extra invariant on its limiting span. Use positive-time Gram convergence as in TR42 to pass compact continuous spectral tests including zero, then density. Under this matching and vanishing, (6) gives an edge at least $(3-\delta)/C_*$ on that complement. For every nonzero vector there, the limiting return at any wait over a fixed extra physical interval $s_0>0$ loses at least the fraction $1-e^{-s_0(3-\delta)/C_*}$. This is a **conditional** conclusion about the limiting complement. Include any additional surviving sectors in the hypotheses. Relative errors for disappearing cutoff norms do not follow from (7).

## 5. Why the placements and costs matter

The proof uses $N$ public pairs and $O(Nr^2\ell m)$ bit evaluations on one Wilson field. Exact independent fields and thresholds repeated $k$ times multiply the log heat budget by $k$ and reduce the variance of a single Bernoulli estimate by $1/k$. Direct rejection for a specified code of mass $p_0$ costs $1/p_0$ fresh trials on average. Conditioning in (4) makes no sampler available.

Repeating the diagonal pairs $(i,i)$ gives mass $1/2$ instead of $1/4$ to the product of two identical half-subsets. The counting damage can grow as a power. Take $r$ the product of the pairwise coprime $6j+1,6j+7,6j+13,6j+19$ and use $m=\ell r$ for this coarse example. In an active block assign every $(x,y)$ its unique $0\le t<r$ congruent to $-x,x,-y,y$ modulo the four respective factors. All four label ranges have size $O(r^{3/4})$ by divisibility. Activate a fraction of order $1/(\ell r^{3/4})$ of the diagonal blocks, with $b$ sufficiently large. The total label count is $O(b/\ell)$ but the success fraction in this table exceeds $1/r$ by an unbounded factor for $\ell\asymp\log r$. This attacks coarse counting with diagonal placement alone. It is not a Wilson field.

A related six-direction count confirms why further gains from diagonal blocks alone are limited. See Riley Thornton, [Cubes and their centers](https://arxiv.org/pdf/1502.02187), Lemma 2.4 and Theorem 2.7, pp. 6–7, on the discrete cube-center problem following Keleti, Nagy and Shmerkin. Here is a direct entropy version including radius zero. If a set $S$ of triples has $x_j\pm t(x)\in B$ for all three coordinates, then $|B|^{18}\ge |S|^5$. Indeed choose three independent sign diagonals as basis and $U$ uniform on $S$. Some projection $\pi$ dropping a basis coordinate has entropy at least $2H(U)/3$ by the chain rule. The endpoints $U\pm t(U)d$ along that diagonal lie in $B^3$, share $\pi U$ and determine $U$ together. The sum of their entropies is at least $H(U)+H(\pi U)$ by the shared information, at most $6\log|B|$. For TC45 §2, include negatives of the heavy labels in $B$, so $|B|\le4X_i$ in that note's notation. The heavy fraction is at most $\min(1,(4X_i)^{18/5}/r^3)\le4X_i/r^{5/6}$. With its light-label estimate, six neighbors, $\ell=\lfloor m^{1/7}\rfloor$ and $q=\lfloor r^{5/6}\rfloor$, this gives $O(m^{-6/7})$ by the same absorption. The paired placements in §§2–3 bypass that power even with only two axes.

The massless free Bose control of GA30, zero oscillator omitted, has order $(L/\log L)^3$ modes with bounded thermal exponent and fails the premise. A positive mass with $C_*\mu>6$ passes by the momentum sum. An independent hidden bit of energy $L^{-2}$ passes the short bound, leaves every original word unchanged, adds almost one to a long neutral trace if the original trace tends to one, and returns almost completely on its own centered vector. A static bit gives an extra kernel and zero left side in (1). A squared weight $L^{-8}$ on the first bit against unit weight at energy one can still dominate after $16\log L$. Thus an absolute bound, even uniform in the wait, supplies no relative loss before exclusion of surviving zero mass. These are controls on inference, without a claimed Wilson realization.

[Finite checks](six45.py) test the code count, placement discrepancy, collapsed sampling, integer labels and absolute-versus-relative wait. Same-family adversarial checks by tkcheck45 and sixcheck45, prior search in the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md) and the source paths of TK45 and TC45. No empirical assumption or independent standing. Next attack $A$ and the undifferenced return on the **same** trajectory. Within this argument the $1/4$ power is set by the entropy cost of the whole threshold row in SC43 (5), before witness selection.

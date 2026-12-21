# A finite gapped chain with visible rare events and vanishing bridge escape

Working comparison for [BR128 (1)](bridge128.md). On the assumptions of that argument the escape estimate is sufficient. The example below tests necessity under reversible positive transfer and a local Gibbs rule alone. It is a one-dimensional chain. It has no Wilson identification or four-dimensional reflection assumptions.

## Two transfers with exactly the same label process

Fix a bounded sequence $g_m\ge0$ converging to $g\ge0$, and any integers $q=q_m\ge2$. For large $m$ set
$$
 d=m^4q,\quad N=2d^{12},\quad k=q\lfloor g_m m^3/2\rfloor,\quad
 \epsilon=m^{-3}.
$$
A row is a vertex $v\in\{1,\dots,N\}$ and a label $x\in\mathbb Z/q$, uniform and independent. Use $d$ involutions $(v,x)\mapsto(\sigma_i v,\rho_i x)$, where each $\sigma_i$ is a perfect matching, the first $k$ label maps repeat $x\mapsto h-x$ equally for each $h\in\mathbb Z/q$, and the rest fix the label. Let $B$ average these involutions, $U$ average the full row, and use time step
$$
                T=(1-2\epsilon)B^2+\epsilon I+\epsilon U .
$$
It is symmetric positive definite, stochastic, and every entry is positive. Use the two-sided stationary law with spacing $1/m$. Its conditional rule is the nearest-neighbor Gibbs rule with edge weight $T$. On labels alone its exact transition is $D=\lambda I+(1-\lambda)U_x$ with $U_x$ uniform and
$$
 \lambda=(1-2\epsilon)(1-k/d)^2+\epsilon,\qquad -m\log\lambda\to g .
$$
In fact a single $B$-step projected to labels has refresh probability $k/d$, independently of the initial vertex. The comparison chain keeps just the labels and uses $D$.

We choose the matchings so that

1. $\|B\|\le 1/2$ on the orthogonal complement $V$ of the functions of $x$.
2. Except for a fraction $\le d^{-2}$ of starting vertices, all reduced index words of lengths zero to four have different endpoints. Reduced means no two consecutive indices coincide.

For existence take independent uniform perfect matchings. The space $V$ is invariant under every involution. On it the mean of each is the corresponding label permutation times $-1/(N-1)$, by the uniform distribution of the partner of any vertex. For the independent centered restrictions $Z_i$, each of norm at most two, expand
$$
 E\operatorname{Tr}_V(d^{-1}\textstyle\sum_i Z_i)^{32}
 \le Nq\,2^{32}d^{-32}\sum_{j=1}^{16}d^j j^{32}=O(d^{-3}).
$$
Indeed an index occurring exactly once gives zero after conditioning on the others, and all remaining words have at most sixteen different indices. The trace bounds the 32nd power of the norm of the centered average, so the first property holds with probability tending to one. From one root expose the matching partners breadth first to depth four, omitting the immediate reverse. Until collision each requested match is new, with partner uniform among unmatched vertices other than the source in that matching. There are $O(d^4)$ queries, each risking collision with at most $O(d^4)$ vertices out of $N-O(d^4)$. The expected bad fraction is $O(d^8/N)=O(d^{-4})$. Markov's inequality gives the second property simultaneously. No expander result is needed.

On $V$, $\|T\|\le 1/3$ for large $m$. Thus if $g>0$ the whole centered transfer has physical edge tending to $g$. A future reading projects onto its conditional mean on row zero for the site-reflected norm, by conditional independence of past and future. The same spectral bound therefore holds on the full fixed-window completion. Buffered centered normalized label indicators attain it. If $g=0$ these indicators instead give an additional zero mode. This last case tests a collapsing level, without vacuum simplicity.

For every row event $A$ of mass $p>0$ and $r=2\lceil mh/2\rceil$ with fixed $h>0$, the visibility is
$$
 r_h(A)=p+\lambda^r\|E(1_A-p\mid x)\|_2^2/p+O(3^{-r}).
$$
The error is uniform in the mass, by the bound on $V$. For a label event the identity is exact without the error and its value is $p+(1-p)\lambda^r$ in **both** chains. One label has $p=1/q$, so the mass can be arbitrarily small while the visibility tends to $e^{-gh}$ if $q\to\infty$. For instance $q=m^{40}$ puts it below $S^{-2}$ at $S=m^{11}$. The finite row heat at integer period $L\sim C m\log S$ then satisfies
$$
 \operatorname{Tr} T^L \le 1+(q-1)\lambda^L+Nq\,3^{-L}
$$
and hence has logarithm $O(\log m)$. This is only a row heat control.

## What the bridge retains

Let $P$ redraw row zero given its two neighbors, and let $\Pi$ retain row zero and exterior pins at distance $m+1$ and beyond, refreshing the rest. Set $K=\Pi P\Pi$. For any indicator $f$ of a label event,
$$
 \langle f,(I-K)f\rangle=\|(I-P)f\|^2 .
$$
Over the two time steps between the neighbors, except with probability at most
$$
                     b_m=4\epsilon+3/d+d^{-2},
$$
both steps use $B^2$, the four independent indices have no adjacent repetition, and the first vertex is good. The endpoint vertices then give the unique reduced four-letter word and the first label gives the middle label after its first two letters. Use this predictor if the first vertex is good and the endpoint has such a word. Otherwise copy the first label.

The failure set in this calculation is determined by vertices, step types and indices, with the fresh vertex of a uniform reset drawn separately from its label. Conditional on these data the middle label is uniform, as is the prediction, a permutation of the first label. The predictor and truth agree off the failure set. The mean squared error for testing membership is at most $2p b_m$, including at arbitrarily small $p$. Orthogonal projection can only improve it. On $[0,1]$, $1-z^n\le n(1-z)$, hence
$$
  1-\langle f,K^n f\rangle/p\le 2n b_m=o(1),\qquad n=\lceil am\rceil .
$$
The argument works with refreshed gates and even with all distant pins removed. It also holds for an event on one endpoint of an interval when the middle surface has two endpoints, since the two neighboring rows used by the predictor are still retained by $P$.

## Removing the vertices changes the answer

In the label-only chain use the same central row, two neighbors and distant pins. Given the current label $i$ and either outer pin $z$, the corresponding neighbor $j$ has law
$$
                  D(i,j)D^m(j,z)/D^{m+1}(i,z).
$$
The two neighbors are conditionally independent. The probability $j=i$ is at least $\lambda m/(m+1)$, using $(1-\lambda^m)/(1-\lambda^{m+1})\ge m/(m+1)$ if $z\ne i$. When both neighbors equal $i$, the bridge returns $i$ with probability $D(i,i)^2/D^2(i,i)\ge\lambda^2$. Thus every step holds its current label with probability at least $s_m=\lambda^4(m/(m+1))^2$.

If $g>0$, take any label event of mass $0<p\le1/2$. Start in it and require both pins to be outside it. This has conditional probability at least $[(1-p)(1-\lambda^{m+1})]^2$, bounded below by a positive constant. For either such pin the probability that its neighbor equals that pin is at least $(1-\lambda)\lambda^m$, by the formula above and $D^{m+1}(i,z)\le1/q$ for $z\ne i$. Require the left neighbor to equal its pin and the right to be $i$. The bridge then picks the left label with probability $D(z,z)/(1+\lambda)\ge\lambda/(1+\lambda)$. Thus at any step from the initial label the chance of exiting is at least $c_g/m$. Prescribe the first and only change at one of the $n$ possible steps and hold that new outside label afterwards. These disjoint events have combined probability at least $n(c_g/m)s_m^{n-1}$ given the two outside pins, again bounded below at fixed $a>0$. When $g=0$, copying a single neighbor instead gives squared error $2p(1-p)(1-\lambda)$ and $n$-step escape tending to zero.

The visible labels have identical physical laws in the two models. At $g>0$ the extra fast coordinates preserve the true edge but allow the two gates to determine the middle label with error $o(p/m)$. A slow artificial bridge can therefore coexist with a physical gap. Neither model addresses the Wilson lower itself.

[Exact diagnostics](critic129.py) enumerate the truncated tree and both refresh rules at small sizes. They do not test the asymptotic existence argument.

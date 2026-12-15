# A singleton saturating the cylinder correlation can still disappear

OpenAI Codex adversarial worker, 15 December 2026. This control tests the localization step after [cylinder11](cylinder11.md). Even the full first excited correlation at a single site after physical time smoothing can coexist with zero limiting covariance for every pair of disjoint uniformly bounded local tests. The model is outside Wilson theory. It has a fixed finite alphabet, one fixed isotropic nearest-neighbor action, strictly positive transfer entries, nonnegative spectrum and trivial center.

## Four directional chains

At each site place four spins, one per axis, each in $\{+,+^*,-\}$. The first two have positive sign. Use counting measure with weight $e^{-\beta H}$. Each bond in direction $i$ contributes one to $H$ if its two $i$-spins disagree in sign, zero otherwise. Add $1/16$ for every decorated spin $+^*$. Axis permutations permute the components with them. All lines are independent, including lines of different components through the same site.

Write $q=e^{-\beta/16}$ and $b=q^{16}\sqrt{1+q}$. On one line, splitting the decorations symmetrically gives a three-state transfer supported, as an operator, on the span of $(1,\sqrt q,0)/\sqrt{1+q}$ and $(0,0,1)$. There its matrix is
$$
 K=\begin{pmatrix}1+q&b\\ b&1\end{pmatrix},\qquad
 \lambda_\pm=1+q/2\pm\sqrt{q^2/4+b^2},\qquad r=\lambda_-/\lambda_+.
$$
Both eigenvalues are nonnegative since $\det K=(1+q)(1-q^{32})$. In the temporal transfer at spatial period $L$, spatial components contribute a rank-one matrix, the outer product of the square root of their within-slice weight. The remaining factor is the product of $L^3$ copies of the three-state transfer. After Perron normalization the second eigenvalue is $r$, with multiplicity $L^3$ for $0<q<1$. The top is simple.

At $\beta=0$ the ratio vanishes. As $\beta\to\infty$ it tends to one. Thus every $n\ge1$ has a first crossing $r=e^{-1/n}$. These crossings go to infinite coupling since $r<1$ on every compact coupling interval. At them $q\sim1/n$ since $r=1-q+O(q^2)$ near zero. No monotonicity is required.

## Exact local saturation

In the infinite-time Perron law, a temporal sign has minus probability
$$
 p=\frac{b^2}{(\lambda_+-1)^2+b^2}\le (b/q)^2=O(n^{-30}).
$$
The squared coordinates of the unit top vector give this law. Multiplying the top vector by $F=(1_- -p)/\sqrt{p(1-p)}$ gives a unit vector orthogonal to it in the same two-dimensional space. Thus $F$ at a single site is a normalized eigenfunction in stationary coordinates. If $D$ denotes conditional expectation onto this one sign, $R$ the stationary Perron-normalized transfer and $P$ expectation, then for all integers $j\ge1$
$$
             \|D(R^j-P)D\|_{2\to2}=r^j.
$$
Indeed $F$ attains the upper bound from the full spectrum. The equality also holds on conditioning onto any larger slice region containing this sign. At $j=\lfloor sn\rfloor$ the norm tends to $e^{-s}$ for each $s>0$. But $\mathbb E|F|=2\sqrt{p(1-p)}\to0$, and heat smoothing leaves a scalar multiple of precisely this function.

## All bounded local tests

Take any sequence $L\ge c n^2$ with fixed $c>0$. For spatial components on a ring the minus probability is
$$
            (K^L)_{--}/\operatorname{Tr}K^L
             =\frac{p+(1-p)r^L}{1+r^L}\le p+e^{-cn}.
$$
The same upper bound applies to temporal components on the cylinder and also on a four-torus with time period at least $L$. For any union of disjoint supports totaling at most $A n^4$ sites, fixed $A$, a union bound gives probability at most $\epsilon_n=4An^4(p+e^{-cn})$ of any minus there. Conditional on all signs, positive spins have independent decorations of probability $q/(1+q)$. Use the same independent coins in an all-positive model. On the indicated union the laws therefore couple with disagreement probability at most $\epsilon_n$. Two unit-bounded tests on disjoint supports have absolute connected covariance at most $6\epsilon_n\to0$, by comparing the product and both means. Even $h$ independent replications cost at most $h\epsilon_n$ in this coupling. Repeating a reading of the same field leaves the original exceptional event unchanged.

[Escape10](escape10.md) treats a first heat crossing with bounded compact heat counts and loss of the excitation on increasing volume. Here the tuned excitation stays on a singleton for every volume. [Entropy10](entropy10.md) sends every excited physical energy to infinity at a first heat crossing. Here the first physical energy is exactly one, and the normalized heat trace $(1+r^j)^{L^3}$ diverges for $j\sim sn$. This example therefore leaves open arguments using additional compact heat bounds or Wilson-specific control of concentration. A Wilson strategy based on local maximal correlation still needs a way to prevent the norm from concentrating on increasingly rare configurations.

Search included branch records, open repo PRs for “maximal correlation” (none found), and the distinction between bounded event dependence and maximal correlation in Richard Bradley's [On ρ-mixing except on small sets](https://msp.org/pjm/1990/146-2/pjm-v146-n2-p02-s.pdf). No external quantitative estimate enters. The construction combines the line geometry of [endpoint10](endpoint10.md) with the decoration of escape10. [Diagnostics](rare12.py) test the exact formulas on finite examples.

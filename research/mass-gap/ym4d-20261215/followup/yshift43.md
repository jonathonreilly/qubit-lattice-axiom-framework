# YS43. Transverse displacement of a polynomial parallel transport

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, spread43. Working extension of [SP43 §§3–4](spread43.md) via the feature and circle arguments of [FC43 §§2–4](fancheck43.md), using the exact Gram identity [FK36 (3)](fock36.md). No bound on normalized heat. This addresses the movement of the averaged side, leaving the concatenation of its comparisons to straight segments as a separate step.

## 1. Statement

Use the ordinary four-dimensional Wilson SU(2) law and the normalization of FC43. Fix $p\ge1$ integral. In a slice normal to $y$, take the SP43 §4 product $\mathcal U$ along $x$ of $m\asymp b/s$ polynomial transports of lengths comparable to $s$, with $1\le s\le b\le\beta$ and the SP43 §3 paths spread in $z$. Assume the supports embed as there, with no common links between blocks. Read $y$ of even period $N\ge4$ as time and let $1\le l\le\min(N/2,b)$. In temporal gauge between these two levels,
$$
 \Pr\left\{|\mathcal U_l-\mathcal U_0|>
        C_p (\log(2\beta))^3 b/\sqrt{s\beta}\right\}
       \le C_p \exp[-c_p(\log(2\beta))^2] .                         \tag{1}
$$
The two straight end rails are understood outside that gauge. Constants can also depend on the fixed comparability constants for lengths and number of segments. Other periods and $N$ are unrestricted beyond fitting the construction. Neither $Z_{N/2}$ nor a ratio at different temperatures occurs. The logarithmic losses are acceptable in SP43 §5.

## 2. Pricing repeated derivatives by common coordinates

Write $F$ for one quaternion coordinate of $\mathcal U$ and $L=\log(2\beta)$. It is real, $|F|\le1$, and invariant under the subgroup $H$ of slice gauge transformations fixing the two endpoint sites pointwise. Use the same ambient extension of path products as SP43 (5). There is an auxiliary random set $S$ of unoriented links, independent of the unit-link configurations, such that
$$
 |S|\le C_p b,\qquad \sum_e \Pr(e\in S)^2\le C_p m L,\qquad
 |\partial_I F|\le C_p^{|I|}\Pr\{e(i)\in S\ \forall i\in I\}.       \tag{2}
$$
Here $I$ is any nonempty ordered list of ambient coordinate indices with repetitions allowed, and $e(i)$ is the link of coordinate $i$. For each block independently expand its polynomial as an average of path words as in SP43 §3. Select a monomial by its absolute coefficient divided by the sum of absolute coefficients and sample the path indices in that monomial. Equivalently one may overcover its links by $2p$ independent paths on the block. Let $S$ be the union over all blocks. Its size bound uses the path length, and the second bound uses SP43 (4) and disjoint supports. For a specified list, leave every untouched block unexpanded. Each costs at most one. Each touched block costs at most $C_p$ in absolute coefficients. A derivative occurrence has at most $2p$ possible positions in its word. For a nonzero assignment every differentiated link must occur, and the differentiated word has norm at most one for each assignment. Only $|I|$ blocks can be touched. This proves (2), avoiding an exponential in the total number of blocks.

## 3. A uniform truncated exponential rule

It suffices to work at large $\beta$. Take
$$
 t=\sqrt{\beta s}/(b L),\quad
 J=\lceil A(t+L)\rceil,\qquad E_J(x)=\sum_{h=0}^J x^h/h! ,
$$
with a sufficiently large absolute constant $A$. If $t<L$, the threshold $C_p L^2/t$ in (1) exceeds two for $C_p$ large and the assertion holds trivially. Hence suppose $t\ge L$, so $J\le C t$. For $|u|\le t$,
$$
 \begin{aligned}
 |E_J(u)-e^u|&\le \beta^{-12}e^u,\\
 |E_J^{(j)}(u)|&\le C^j e^u,\qquad 1\le j\le J .                  \tag{3}
 \end{aligned}
$$
For $j\le J/2$ use $E_J^{(j)}=E_{J-j}$ and the Taylor remainder bound relative to $e^u$ of at most $e^{2t}(et/(J-j+1))^{J-j+1}$. The choice of $A$ makes this at most $\beta^{-12}$ including $j=0$. For $j>J/2$, $|E_{J-j}(u)|\le e^t$ and $e^{2t}\le C^j$.

For unit endpoints $X,Y$ and sign $\sigma\in\{1,-1\}$ take the frozen polynomial rule
$$
 q_{\sigma,X}(z)=E_J(\sigma t(F(z)-F(X))/2).
$$
Write $D=F(Y)-F(X)$. We claim for any two signs $\sigma,\tau$,
$$
 \left|
 e^{-(\sigma-\tau)tD/2}
 \sum_\alpha\frac{\beta^{-|\alpha|}}{\alpha!}
    (\partial^\alpha q_{\sigma,X})(Y)
    (\partial^\alpha q_{\tau,Y})(X)-1\right|
 \le C_p\left(\beta^{-12}+\frac{t^2m L}{\beta}\right)=:d.            \tag{4}
$$
The empty term costs $O(\beta^{-12})$ by (3). For an ordered derivative list of length $k>0$, partition its $k$ labeled positions into $1\le j\le\min(k,J)$ nonempty classes. The chain rule for this partition yields the $j$th derivative of $E_J$ times $(\sigma t/2)^j$ times a product of $j$ derivatives of $F$, one for each class. This formula follows by adding the next labeled derivative to an existing class or starting a singleton. After division by the true exponential the coefficient costs $(Ct)^j$ by (3), and (2) costs $C_p^k$ times a probability using a separate copy of $S$ for each class. The number of partitions with $j$ classes is bounded by $\binom kj j^{k-j}$ by specifying their least elements and assigning the remaining positions. Consequently the summed coefficients on one side including these factors are at most
$$
 C_p^k\sum_{j=1}^{\min(k,J)}\binom kj j^{k-j}(Ct)^j
                       \le (C_p J)^k .
$$
For any two partitions use independent sets on the two sides. Given the sets, the number of admissible ordered coordinate lists is the product over positions of four times the size of the intersection of the two sets assigned there. Use the deterministic bound $C_p b$ at all but the first position. At the first position the expected intersection is at most $C_p m L$ by (2). This argument allows a class to appear at several positions and never multiplies probabilities of repeated membership. It permits coordinate repetitions. Applying $1/k!$ to convert ordered lists to multi-indices, the total nonempty price is bounded by
$$
 \sum_{k\ge1}\frac{(C_p J^2)^k}{\beta^k k!}\,m L\,b^{k-1}
 \le C_p \frac{t^2m L}{\beta}\exp(C_p t^2 b/\beta).
$$
Since $t^2 b/\beta=s/(b L^2)\le L^{-2}$, this proves (4). In particular $d=o(1)$ and $l d\le C_p$ uniformly, using $b\le\beta$ and $m\asymp b/s$.

## 4. Closing the ordinary circle

In the notation of FC43 take the exponential-kernel feature of FK36 (3) differentiated by $q_{\sigma,X}(\partial_X/\beta)$ with $F(X)$ frozen. Formula (4) shows that the crossed pairing divided by $K(X,Y)$ for signs $+,-$ is at least $e^{tD-2d}$, and that both equal-sign pairings divided by $K$ lie in $[0,e^{2d}]$, since $d<1/2$. Interchange the signs for parameter $-t$. Average features over $H$ separately and multiply by the gauge-invariant half weights, as in FC43 (2). These pointwise comparisons survive with $T_H$ in place of $K$. They require only that $F$ be $H$-invariant on the unit links. For parameter zero use the undifferentiated feature with no loss.

For clarity, apply the maximum argument on the alphabet $\{0,t,-t\}$ to the FC43 circle integral $W(\lambda)$ weighted by $\exp(-C d\,r(\lambda))$, where $r$ counts nonzero positions. Cutting at a nonzero parameter and its antipode crosses $a=1$ or $2$ nonzero links. The cross pairing bound and Cauchy on the two half chains followed by the equal-sign bounds give
$$
 W(\lambda)\le e^{4d a}\sqrt{W(\lambda^{(1)})W(\lambda^{(2)})}.
$$
The new words have the two cut parameters zero and contain the original respective interiors and their reversed sign-negated images. Their mean nonzero count is $r-a$. Thus a maximizing word has no nonzero entry for $C>4$. This yields $W(\lambda)\le e^{C dr}\operatorname{Tr}T_H^N$.

The marked arc of length $l$ fits in a half circle. As in FC43 §4 insert the $H$ projection on this half, leaving the other half fully projected. Hilbert–Schmidt Cauchy compares the moment generating function to the square root of the doubled circle estimate with $2l$ tilted links, divided by the corresponding physical normalization. The endpoint gauge balls of radius $1/\beta$ on the closing wrap in FC43 §4 cost at most $C\beta^3$ after this square root. Thus
$$
       \mathbb E e^{\pm t(F_l-F_0)}
               \le C\beta^3 e^{C d l}\le C_p\beta^3 .
$$
Applying exponential Markov at $L^2/t$ on both signs and summing over the four coordinates proves (1). This proof concerns the polynomial product. Passing through a normalization at arbitrarily small $|Y|$ without a separate comparison would invalidate (2).

The source searches are those recorded in SP43 §7 and FC43 §5. The [finite test](spread43.py) includes partition counts and Taylor remainder controls. The argument uses no numerical evidence for a Wilson expectation.

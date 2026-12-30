# RC282. Reusing one character throughout a physical Wilson period

30 December 2026 UTC. Working proof using [M19.3](map19.md), [CS281 §2](character281.md), the extended prisms of [FP281 §4](four281.md) and the packed lower of [OB281 §§2–4](obstruction281.md). [Exact controls](repeat282.py) and [sources](sources282.md). No empirical input or independent verification.

## 1. A single self-adjoint operator

Use ordinary isotropic pure SU(2) Wilson theory in four dimensions with probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. On the periodic spatial cube of even side $s$ use the gauge invariant transfer $T$ with both spatial half weights and integrated temporal links. Write $R=T/\|T\|$, $Z_M=\operatorname{Tr}R^M$, $V=s^3$. Assume
$$
 \beta\sim c_0\log m,\quad c_0=11/(3\pi^2),\quad
 m\lesssim s\le m^K,\quad M=3n,\quad n\ {\rm even},\quad
 m\lesssim n\le m(\log m)^K
$$
for fixed $K>1$ as $m\to\infty$. This coupling prescription follows [UV235](outside235.md). No uniqueness of a tuning is assumed.

In the spatial edge sign space modulo vertex signs, fix any linear complement $H$ to the three-dimensional flats. Restrict $H$ by
$$
                    d=\lceil V m^{-2.921}\rceil
$$
independent uniform binary linear equations with zero right sides, giving $J$. Given $J$, draw a uniform character $\chi$ of $J$. For the sign involutions $U_z$ set
$$
 P=|J|^{-1}\sum_{z\in J}\chi(z)U_z,\quad
 A=R^{3/2}|J|P R^{3/2},\quad D=P T^3 P,\quad
 Q_n=\|D\|^n/\operatorname{Tr}D^n .
$$
Use zero on vanishing denominator. $A,D$ are positive semidefinite, with proportional nonzero spectra by exchanging a factor and its adjoint. The same $D$ is used for the entire power. It has signed coefficients in orbit coordinates, at most $3+d$ variable sign bits per adjoint row, and a fixed character as external data. No Perron root is needed to define $Q_n$.

For some $c>0$ and all large $m$,
$$
\boxed{\quad
 0\le E\operatorname{Tr} A^n/Z_M-1\le e^{-cd},\qquad
 E\frac{\|A^{n/2}-R^{M/2}\|_2^2}{Z_M}\le e^{-cd},\qquad
 E|Q_n-Z_M^{-1}|^2\le16e^{-cd} .\quad}                              \tag{1}
$$
The subscript 2 denotes Hilbert–Schmidt norm. At $s=2M$ and $M/m\to A_0>0$ this uses $O(m^{.079})$ checks, recycled at each insertion. Unlike FP281's global linear restriction, this is a power of one kernel. The new cost of reusing a character is that distinct words can add coherently.

## 2. The surviving words and their weights

Expand $\operatorname{Tr} A^n$ as a sum of traces of products $R^3 U_{z_i}$ with coefficient $\prod_i\chi(z_i)$. Each unsigned trace is nonnegative by the entrywise nonnegative Wilson kernels. The character average requires exactly $\sum_i z_i=0$. It does **not** require each $z_i=0$. The equation average contributes $2^{-d r}$ where $r$ is the binary rank of the list of $z_i$ in $H$. Since the face coboundary $\delta$ is injective there, $r$ is also the rank of the binary matrix with rows indexed by time and columns by spatial faces, the entries given by $\delta z_i$. Each column has even weight. The empty word gives exactly $Z_M$.

Join spatial faces by the contacts of FP281 §2 enlarged by a fixed spatial radius, say ten steps, and **ignore time in making these contacts**. Use the connected components of the union of the marked spatial supports. In a component let $l$ be the number of marks counting time multiplicity. Every nonempty row slice of the component is a dual even graph, so decomposes into cycles of even lengths at least four as $s$ is even. Every such slice has another nonempty row somewhere in this component by column parity. Thus $l=8$ or $l\ge12$, since two rows must agree if they are the only ones. At eight we have the same elementary dual square twice.

Divide by $Z_M$. For a sufficiently large absolute $C$, bound the trace term by a product of component weights
$$
 w_8=a^2,\quad w_l=t^l\quad(l\ge12),\qquad
 a=\beta^C e^{-5.278\beta},\qquad
 t=\beta^C e^{-(1+\gamma/4)\beta},\qquad \gamma=10(1-\cos(\pi/10)).       \tag{2}
$$
Indeed every mark deletes the spatial face at cost $e^{-\beta}$. Its two-step prism has odd corrected boundary product, both ends intact, and total corrected action at least $\gamma$ in units of $\beta$, with maximum multiplicity four. The spacing three separates all prism boundaries at different seams, including the wrap. For $l=8$ each occurrence is spatially isolated. Use FP281's extension to one adjacent spatial face in each cap, adding at least $1.278$ per occurrence beyond the four deletions. The enlarged contacts ensure disjoint boundary lists between components. Removing these boundedly many faces per mark and folding time first as in CS281 costs at most a fixed polynomial in $\beta$ per mark, absorbed into $C$. No independence of component weights under the path measure is needed.

With $k$ allowed row positions, the number of individual components with $l$ marks is at most
$$
                         V C_1^l k^{l/4}.                            \tag{3}
$$
Choose the spatial support by a rooted tree traversal in the bounded-degree graph, at cost $\le V C_2^l$. For each row use a deterministic edge-disjoint simple cycle decomposition on the dual graph, with a chosen root for each cycle. Order roots by spatial location. Record the number of cycles at each root by a weak composition into at most $2l$ slots, then their lengths by an ordered composition of $l$. Both counts are at most exponential in $l$. For each cycle record the walk by its step directions and the row by one of $k$ labels. These records reconstruct the marks. Repetitions of a spatial cycle at multiple times require no permutation cost. Non-winding and exactness constraints can be dropped in this upper.

## 3. Charging checks by rank

Fix an integer cutoff $B\ge20$ so large that $3K+B[1/4-(1+\gamma/4)c_0]<0$. Components with $l\ge B$ have unrestricted total single-component weight
$$
 V\sum_{l\ge B}(C_1 n^{1/4}t)^l=o(1).
$$
Allowing all their subsets therefore costs $\exp(o(1))$. Let $k$ be the number of different row positions occupied by components with $l<B$. The submatrix of their columns has no more than $B/4$ ones per column, since each nonempty row in one component consumes at least four marks. A spanning set of columns must cover all $k$ rows. Hence $r\ge4k/B$, and also $r\ge1$ on every nonempty word.

Given those $k\ge1$ positions the total single-component weight of the smaller components is at most
$$
 C_3 V\big[k^2a^2+k^3t^{12}\big]
 \le k C_3 V [n a^2+n^2t^{12}]=o(kd).
$$
Here (3) sums geometrically and the two exponents after division by $V$ are $1-10.556c_0<-2.921$ and $2-(12+3\gamma)c_0<-3$. This is why the extra prism cost is kept. The number of position lists is at most $n^k$, also $\exp(o(kd))$. Drop exclusions in the product over components after taking out $2^{-4dk/B}$. Summing over $k\ge1$ gives $O(e^{-c d})$. With $k=0$ any nonempty collection still pays $2^{-d}$. This proves the first estimate in (1).

Expanding the mixed trace gives $E\operatorname{Tr}(A^{n/2}R^{M/2})\ge Z_M$ by the same nonnegative surviving words and the empty term. Subtract twice that trace in the squared distance, proving the second estimate. Normalize both operators by their respective Hilbert–Schmidt norms and use [CS281 §3](character281.md), which costs a factor four for the difference of squared operator norms. This proves the last estimate. A bound on the difference of the traces in expectation alone would not justify the normalization.

## 4. A necessary loss before normalization

At fixed physical aspect, take **any** fixed $J\subset H$ of codimension at most $d'$ in $H$ and average only $\chi$. There are $L\asymp m$ insertion times separated by at least nine lattice steps around the circle and $N\ge c V$ disjoint spatial templates from OB281 §4. Include an edge at a time whenever a binary $N\times L$ array entry is one. Project each column along flats into $H$ and require it to belong to $J$. Take even parity along each of the $N$ rows. The resulting words are distinct by the disjoint changed faces. Extra flats cancel in the trace since their sum is zero and they commute with the transfer and all flips. By the packed Haar changes and Jensen in OB281 the normalized cost of a word with $b$ entries is at least $y^b$, $y=e^{-5.37\beta}$. The templates at all chosen positions fit at once.

On the even array space the column requirements impose at most $d'(L-1)$ further equations. All Fourier sums of $y^b$ on that space are nonnegative. For one row and a character with $j$ negative coordinates the sum is
$$
 \tfrac12[(1+y)^{L-j}(1-y)^j+(1-y)^{L-j}(1+y)^j].
$$
Keep the trivial character in the expansion of the equation indicator. Consequently
$$
 E_\chi\operatorname{Tr} A^n/Z_M
 \ge 2^{-d'(L-1)}
 \left[\tfrac12((1+y)^L+(1-y)^L)\right]^N .                           \tag{4}
$$
As $Ly=o(1)$ the logarithm of the bracket is at least $c L^2 y^2$ from the pair term. A bounded ratio requires $d'\gtrsim V m e^{-10.74\beta}=m^{4-10.74c_0+o(1)}$ with a strictly positive exponent. Thus even the fourth sign bit of FP281 fails for this **repeated** raw trace average. This lower concerns expectations before dividing by each sampled top. It does not exclude rare large contributions, nor prove failure of $Q_n$ with fewer checks.

## 5. The two physical tests

By Markov, except at probability $O(e^{-c'd})$ there is absolute error $O(e^{-c'd})$ in $Q_n$ for some $c'>0$. The same draw works simultaneously for all polynomially many admissible $n$ on one spatial box with common bounds in §1. A lower event of probability $\exp[-o(d)]$ at a specified $n$ therefore suffices. This includes an event of fixed positive mass under any law of the pair $(J,\chi)$ of relative entropy $o(d)$ against the stated law, by binary data processing. Conditional on $J$ one must still charge any selection bias in $J$. Independent exact pairs miss an event of probability $p$ with probability $(1-p)^b$ in $b$ attempts. Reusing a draw in a power is not resampling. Tensoring independent physical copies multiplies their inverse heats and, with separate projections, their $Q_n$ values. No efficient evaluation of a projection is supplied.

* At $s=2M$, $M/m\to A_0$ sufficiently large and fixed, test $Q_n\ge9/10+\xi$ for fixed $\xi>0$. On [OR263 (1)](orbit263.md) this would give contraction by $e^{-ch/M}$ on every full Perron complement at every side $\ge2M$, for all $h\ge0$ after any earlier wait. Take stationary time then the spatial limit at fixed cutoff with Perron subtraction. Passing $h=\lfloor mT\rfloor$ at fixed $T>0$ requires a total translated Gram match including means and the constant. This would exclude a second invariant and give a physical lower edge.
* At $L=s/m\to\infty$ on the polynomial boxes and $M/m\sim C_*\log L$, test $Q_n\ge\exp[-L^{\delta+o(1)}]$, $0\le\delta<1$. Since $d\ge m^{.079}L^3$ the absolute error above is negligible even relative to this target. This transfers [GA30.5](activation30.md#limits-and-discrimination) in both directions up to a vanishing change in the exponent, without requiring a prior bound on the ordinary heat. The GA30 matching, locality and reconstruction conditions remain. This second test alone allows extra vacua.

A tensor factor untouched by all signs divides **every** read by its own $Z_M$. A bit with ratio $e^{-1/m^2}$ or an additional invariant defeats the first test regardless of stationary visibility. A bit at fixed positive physical energy permits it at sufficiently large aspect on a base with slack. The even zero-mode-deleted massless control of OR263 §5 fails the first test and the free massless Bose shell of GA30 fails the second.

**Decision.** Use the autonomous power when a comparison requires the same spectral basis across times. Test a common eigenvector lower for $D$ together with the remaining trace, also via a trial from a shorter power of this same $D$. Do not assume an unnormalized fourth-bit estimate survives reuse. The normalized lower, nontrivial interacting match, unique vacuum and physical edge remain open.

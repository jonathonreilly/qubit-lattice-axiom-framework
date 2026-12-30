# SG286. One unweighted graph for the Wilson interval and two different degree requirements

30 December 2026 UTC. Working argument on [PA283 (1)](pair283.md) and [EX283 §§3–4](exterior283.md). Compare [CG284 §§3–4](clip284.md) for weighted traces and [FW284](winding284.md) for fresh directed layers. [Checks](graph286.py) concern finite identities and controls. Same-family work. No empirical premise.

## 1. Conclusion

Use ordinary four-dimensional pure SU(2), probability Haar, isotropic Wilson cost $\beta(1-\operatorname{Tr} U_p/2)$ per face. Integrate temporal links and keep both spatial half actions. On the periodic spatial cube of side $s$ write
$$
 R=T/\|T\|,\quad Z_t=\operatorname{Tr}R^t,\quad V=s^3,\qquad
 \beta\sim(11/(3\pi^2))\log m,\quad m\to\infty.
$$
Take $M/m\to A_0\in(0,\infty)$ and **any** $s\ge2M$, or $L=s/m\to\infty$ and $M/m\sim C_*\log L$ with $C_*>0$. Use even $M$, $b\mid M/2$, $1\le b\le\beta^u$, $0<u<v<1/44$ and $B$ as in PA283. Write
$$
 k=M/b,\quad W=V/b^3,\quad D=VD_b\asymp W,\quad
 n=\lceil e^{D+\epsilon W}\rceil,\qquad N=\log n
$$
for fixed $\epsilon>0$. Here $\log Z_B=o(W)$ by EX283, $\log k=O(\log N)$, $N/(k\log N)\to\infty$, and $k\to\infty$.

The construction below uses $5n$ independent rows of the short $B$-circle, $O(n^2)$ short score evaluations, finite matrix operations and independent coins. Its output is **one simple bipartite graph** with at most $24n$ total vertices and maximum degree $O(d)$. Let $G$ be its rectangular zero-one matrix. Compare the decreasing lists, padded by zeros, starting at index zero,
$$
 a_i=\sigma_i(G)/\sigma_0(G),\qquad r_i=\lambda_i(R)^b.
$$
On failure, including the empty graph, no assertion is made. For $k^4 N^3\le d$ with $\log d=o(W)$, with probability tending to one,
$$
 \sup_i |a_i^k-r_i^k|=o(1).                                            \tag{1}
$$
In particular $(GG^*/\sigma_0(G)^2)^{k/2}$ captures the full physical spectral list to uniform additive accuracy, even at polynomial degree in $k,N$. Each side and mesh has its own experiment. No simultaneous event over infinitely many sizes is required. Compare [OP285](open285.md) for the signed interval with binary interior and full continuous ends. Here even the ends enter through the graph for the spectral test. There is no claimed identification of the eigenvectors.

For the unfiltered graph heat there is a sharp transition on the logarithmic scale. At any fixed $0<\xi<2$, in the same range of degrees and with probability tending to one,
$$
 \begin{array}{ll}
 \log d\ge(2+\xi)N/k :&
                  \displaystyle\sum_i a_i^k=(1+o(1))Z_M,\\
 \log d\le(2-\xi)N/k :&
                  \displaystyle\log\sum_i a_i^k\ge(\xi/2-o(1))N .
 \end{array}                                                         \tag{2}
$$
The lower holds for any such graph with maximum degree $O(d)$, $O(n)$ vertices and $\Omega(nd)$ edges. This does not lower bound the cost of arbitrary estimators. Neither (1) nor (2) asserts a Wilson heat bound.

## 2. Calibration and cutting

On $L^2(\mu)$, with $p^2=T^B(x,x)/\operatorname{Tr}T^B$, $d\mu=p^2\,dx$ for Haar $dx$, write $K(x,y)=R^b(x,y)/(p(x)p(y))$. This is unitarily equivalent to $R^b$. Evaluate only
$$
                 S(x,y)=T^b(x,y)/\sqrt{T^B(x,x)T^B(y,y)}
$$
which is a common scalar times $K$. Fix $\eta=\epsilon/40$. Use $n$ independent pairs to estimate the mean of $S$ by its sample average. Divide every later $S$ by this one number. In units of $K$ this gives $K/c$ with
$$
                    e^{-\eta W}\le c\le e^{\eta W}                     \tag{3}
$$
outside probability $e^{-\Omega(W)}$. Indeed $\int K\,d\mu^2\le1$ by contraction. The mean restricted to $\log K\le D+\eta W$ is at least $(1-e^{-\Omega(W)})/Z_B$ by EX283 (2) tested on the Perron vector and $p\ge\Omega/\sqrt{Z_B}$. The restricted second moment is at most $e^{D+\eta W}$. Apply Chebyshev there and Markov to the full mean. Neither the true root nor the short partition is needed.

Cap the divided entries at $J=e^{D+3\eta W}$. Use a separate pilot of $n$ independent rows. Keep a row $x$ if its average capped divided score against the pilot is at most $h=e^{3\eta W}$. Use the same pilot on both sides. For analysis multiply back by $c$ and write $C=\min(K,cJ)$. For the analytic kernel $Q$ restrict $C$ at both ends to the pilot pass set intersected with
$$
                            C1\le H=e^{5\eta W}.
$$
This last test is never evaluated. Indeed where $C1>H$, the pilot passes with probability at most $\exp(-e^{c_1W})$ for some $c_1>0$, by the lower scalar Chernoff bound for independent variables in $[0,J]$ with mean $>2h$. The same bound holds for rejection if $C1\le e^{\eta W}$ by the upper tail at $h$. These forms follow by bounding the exponential by its chord on the interval. Integrate over $x$ then apply Markov. With overwhelming probability the omitted set has $\mu$-mass at most $2e^{-2\eta W}$ by $\|C1\|_2\le1$, and none of the final $2n$ rows passes while violating the analytic test. There is no uniform pilot claim at arbitrary rows.

For $j=k/2,k,2k$, on this event,
$$
 0\le Z_{bj}-\operatorname{Tr}Q^j\le e^{-c_2W},\qquad
 \|K^k-Q^k\|_{\rm HS}^2\le Z_{2M}-\operatorname{Tr}Q^{2k}.              \tag{4}
$$
For the trace use the nonnegative path integral. Each lost cap costs at most $e^{-\Omega(W)} Z_B$ by EX283's single cut, since $cJ\ge e^{D+2\eta W}$. Each omitted position costs at most $2Z_B e^{-2\eta W}$ by $R^{bj}(x,x)\le R^B(x,x)$. Sum over the positions. The squared bound uses pointwise domination and $(a-b)^2\le a^2-b^2$ for $a\ge b\ge0$. In particular, for $l_i=\sigma_i(Q)$,
$$
 \sup_i |l_i^k-r_i^k|\le e^{-c_3W},\qquad
 \sum_i l_i^{2\lfloor k/4\rfloor}\le Z_B.                             \tag{5}
$$
Use min–max for even powers, then domination at the displayed shorter even length. No positivity of the spectrum of $Q$ is presumed.

## 3. Two independent grids

On fresh independent grids $X_1,\ldots,X_n$ and $Y_1,\ldots,Y_n$ form $P_{ij}=Q(X_i,Y_j)/n$. In practice the matrix is divided by $c$, immaterial after normalizing its top singular value. With probability $1-e^{-\Omega(W)}$,
$$
                 \sup_i|\sigma_i(P)-l_i|\le e^{-c_4W}.                 \tag{6}
$$
Here are details since a scalar estimate on selected packets would miss the intended use.

For independent copies $f_i$ of a real Hilbert vector with $\|f\|^2\le A$ and $\|\mathbb E f f^*\|\le 2$, the mean norm error $E$ of its uncentered sample second moment satisfies
$$
                     E\le C_0\sqrt{A\log(2n)/n}\sqrt{2+E}.
$$
Compare Mark Rudelson and Roman Vershynin, [Theorem 3.1, Lemma 3.5, Remark 3.6 and (3.3), pp. 8–10](https://arxiv.org/pdf/math/0503442#page=8). To see it directly, symmetrize by subtracting an independent sample, inserting independent signs by exchange and using the triangle inequality. For fixed real symmetric $A_i$ on dimension $q$ the mean signed norm is bounded by
$$
             C_0\sqrt{\log(2q)}\,\|\textstyle\sum A_i^2\|^{1/2}.
$$
Indeed replace signs by standard Gaussians at factor $\sqrt{\pi/2}$ by conditioning on signs and Jensen. With $X=\sum g_i A_i$, Gaussian integration by parts bounds $\mathbb E\operatorname{Tr}X^{2j}$ by $(2j-1)\|\sum A_i^2\|\mathbb E\operatorname{Tr}X^{2j-2}$. In an eigenbasis each differentiated trace term has coefficients $|(A_i)_{ab}|^2\lambda_a^h\lambda_b^{2j-2-h}$, bounded after summation by weighted AM–GM and symmetry, with $j=1$ immediate. Iterate at $j=\lceil\log(2q)\rceil$. Apply this on the span of the $n$ vectors with $A_i=f_i f_i^*$, so $\sum A_i^2\preceq A\sum A_i$. Jensen finishes the covariance bound.

First sample $f_i=Q(X_i,\cdot)$, with covariance $Q^2$ and $A=cJH\le n e^{-30\eta W}$. Markov gives exponentially small norm error except with exponentially small probability. Conditional on this grid use
$$
                   f(y)=n^{-1/2}(Q(X_i,y))_{i=1}^n .
$$
Its covariance is the Gram matrix of the first sample, with the same nonzero eigenvalues as the first sample covariance. Its norm is at most two on the good event. The vector bound now holds with $2A$ off a set of $y$ of doubly exponentially small mass, with high probability over the first grid. In fact for fixed $y$ the empirical mean of $Q(X_i,y)$ exceeds $2H$ with probability at most $\exp(-c_5 n H/(cJ))$ by the same chord bound. Integrate then use Markov. Delete this exceptional set, changing covariance by at most $(cJ)^2$ times its mass. No second-grid point hits it with high probability. Apply the covariance estimate again to get the eigenvalues of $PP^*$, then take square roots. This proves (6), conditional first on calibration and pilot and coupling to the actual algorithm by §2.

## 4. Split before rounding

Let $P_0=P/\sigma_0(P)$ and $F$ be its symmetric dilation (off-diagonal blocks $P_0,P_0^*$, diagonal blocks zero). By (5)–(6), $\sigma_0(P)=1+O(e^{-c_6W})$. Choose any nonnegative unit top eigenvector $z$ of $F$ and set
$$
 w=(I-F/2)^{-1}{\bf1}+\sqrt n\,z,\qquad t_i=\lceil w_i^2\rceil .
$$
Then $w\ge1$, $Fw\le2w$ and $\|w\|\le(2\sqrt2+1)\sqrt n$. In particular $\sum t_i\le 24n$. Replace vertex $i$ by $t_i$ copies. On all pairs of copies use entry $F_{ij}/\sqrt{t_i t_j}$. This is isometric embedding on the subspace constant on each group, zero on its complement. For its rectangular block $A$ both row and column sums are at most $2\sqrt2$ by $\sqrt{t_i}\le\sqrt2\,w_i$. Also
$$
                 2\sum A_{ij}\ge w^*Fw\ge n.
$$
Adding the $z$ term guarantees this even if almost the entire original grid carries negligible weight. Every entry is at most $2cJ/n$, exponentially small.

Independently retain each pair with probability $d A_{ij}$, less than one eventually. This yields $G$. Scalar Chernoff and a union bound give at least $nd/4$ edges and maximum degree at most $6d$ with high probability. In expectation the maximum degree is $O(d)$ by the same exponential tail integrated above $6d$. Conditional on $A$, symmetrize the centered symmetric dilation as in §3. The square sum of the sampled individual edge dilations is the diagonal degree matrix. Thus
$$
          \mathbb E\|G/d-A\|\le C\sqrt{N/d},\qquad
          \sup_i|a_i-l_i|\le C N^{3/2}/\sqrt d+O(e^{-c_6W})=:\delta
                                                                         \tag{7}
$$
for the second inequality outside probability $o(1)$, by Markov, min–max and normalization. The $l_i$ include zeros as needed. Since $k\delta=o(1)$, powering and (5) prove (1).

## 5. The trace price

The lower in (2) follows from $\sigma_0(G)\le 6d$, $\sum\sigma_i(G)^2=\#\text{edges}$ and convexity. Pad to $24n$ entries to get $\sum_i a_i^k\ge 24n(c_7/d)^{k/2}$. The right side is exponentially large below threshold since $k=o(N)$. This lower already counts repeated returns to high-degree vertices.

For the upper let $\tau=\exp(-(1+\xi/4)N/k)$. By (7), $k\delta/\tau=o(1)$. At $l_i\ge\tau$ the $k$th powers have relative error $o(1)$ uniformly. The discarded $l_i^k$ sum to at most $\tau^{k-2\lfloor k/4\rfloor} Z_B=o(1)$ by (5). The corresponding graph sum is at most $24n(\tau+\delta)^k=o(1)$. Now (4) at $j=k$ proves the upper. Reusing one random integer matrix has a cost that the norm error in (1) cannot detect.

## 6. Physical tests and falsifiers

For every wait $w\ge0$ in lattice units and every $f\perp\Omega$,
$$
              \|R^{M+w}f\|\le (a_1^k+o(1))\|R^w f\| .
$$
The error is independent of the wait, the mass of the event supporting $f$ and the norm left after the wait. The graph need not track the vector itself for $w\to\infty$. At $M/m\to A_0$, a fixed strict margin for $a_1^k$ in probability, uniform along every sequence $s\ge2M$, would give a physical bound on the whole cutoff complement. Alternatively a strict graph heat upper below $10/9$ on side $2M$ in the upper regime of (2) suffices by [OR263 (1)](orbit263.md) for every larger side. Stationary time first, then spatial limit at each cutoff, then a total matched limit of means and translated positive-time Gram functions including the constant would give a simple vacuum and positive edge. These matching assumptions remain open.

At $M/m\sim C_*\log L$, test $\log\sum a_i^k\le L^{\delta'+o(1)}$ for some $0\le\delta'<1$ in the upper regime of (2). This transfers to [GA30.5](activation30.md#limits-and-discrimination) with its separate matching and reconstruction hypotheses and its unresolved zero sector. Using the polynomial degree ordinary trace here fails even before any infrared question, by the second line of (2).

The estimates apply also to the products in [CG284 §6](clip284.md) with $\log Z^{\rm aux}_{2b}=o(W)$, the same diagonal proposal rule for the enlarged transfer and unchanged $D,n$. To check the only extra single-cut input in (4), split the large score event at half tolerance. For the auxiliary factor use its squared score integral $Z^{\rm aux}_{2b}$, exponential Markov for one power of the score, and the returning kernel bound $Z^{\rm aux}_B$. The unaffected trace costs $e^{o(W)}$. In (3) the discarded auxiliary mean costs at most $Z^{\rm aux}_{2b}e^{-\eta W/2}$ as well. Use the product of the two restricted means for the lower. In particular:

* A two-state auxiliary factor with ratio $e^{-1/m^2}$ or exactly one forces $a_1^k\to1$ at fixed physical time, for any positive mass of the rare state tending to zero. With ratio $e^{-g/m}$ for fixed $g>0$ it takes the maximum of the original interval edge and $e^{-g A_0}+o(1)$. Such a single bit costs at most $\log 2$ added log heat.
* The zero-deleted massless shell in CG284 §6 has short log heat $o(W)$ and adds at least $c(L/\log L)^3$ to the tested log heat at the logarithmic period. It fails the required bound even when passed through the graph. At fixed physical time on sides $s/m\to\infty$, the single massless frequency $2\pi m/s$ already defeats a fixed margin in (1).

The work remains exponential in the short information $D$. The short samples and evaluations are ideal inputs, with [CG284 §5](clip284.md) addressing their separate cost. No claim of bit complexity is made. The split copies are deterministic and the edge coins are drawn once, not once per period or per traversal. Independent repetitions require fresh calibration, pilot, grids and edge coins.

**Decision.** Retain polynomial degree for the entire slow spectrum. Attack the two top singular values by estimating links between candidate nearly invariant sets after the split, allowing arbitrarily small original row masses. For heat remove the repeated visits before averaging, or use degree above (2). No strict Wilson margin, nontrivial interacting construction, vacuum uniqueness or general-group conclusion has been obtained.

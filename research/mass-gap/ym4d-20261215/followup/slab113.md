# SL113. Rare Wilson readings in a growing product of separated slabs

20 December 2026 UTC. Working argument on [FT112](fourier112.md), [FA112](activate112.md), [AR60](array60.md) and [RL111](refine111.md). No independent or formal verification. The two heat bounds here are **open**. Their implication no longer needs bounded readings, uniform integrability of their squares, a phase input or a swap. The gain on rare events uses an operator on a tensor product of location spaces, with one actual spatial row carried through the product.

## 1. Statement

Use the isotropic pure four-dimensional SU(2) Wilson probability of FT112, probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, dyadic inverse spacing $m$, ordinary periodic side $s=m^{12}$ and $S=s/m$. In every axis $R$ includes temporal gauge integration in that orientation, both half weights and division by the actual top. Write $Z_v=\operatorname{Tr}R^v$, $G_v=\log Z_v$, $E_j=-m\log r_j$ for its ordered levels, $r_0=1$. Assume on one sequence with $B/m\sim C\log S$, $C>0$, $B$ even,
$$
 G_B\le S^{\gamma+o(1)},\qquad \limsup Z_{\lceil mS^a\rceil}<2,
 \qquad a,\gamma,w\ge0,\qquad a+\gamma+w<1.                       \tag{1}
$$
For every centered family $F$ in fixed physical boxes with bounded raw second norm and
$$
                     \log(2+\|F\|_\infty)\le S^{w+o(1)},          \tag{2}
$$
the zero-delay reflected weight of [FT112 (6)](fourier112.md) on **all** inner levels through $E$ tends to zero whenever
$$
                                E<(3-\gamma)/C .                   \tag{3}
$$
Center with the actual periodic mean. A slab may start at the reflection plane. For the continuous-time conclusion take a strictly positive buffer. On the moving crossing of [CQ111 (5)](calibrate111.md), with the finite endpoints of RL111, this gives a nonzero vacuum complement and a simple vacuum. The norm on that complement after every further physical increment $D>0$ is at most $e^{-(3-\gamma)D/C}$ times the norm after any wait. This applies to the joint completion of those buffered tests with the matching in §5.

In particular, take $w=37/44$ on this crossing. Whenever $a+\gamma<7/44$, the conclusion includes **every** buffered local family of bounded raw second norm, with no bound on its sup norm. Under the sharper pin estimate [MP112 §3](match112.md) with its own inputs one may take $w=59/99$, allowing $a+\gamma<40/99$. For bounded readings take $w=0$. The method of [AR60 (2)](array60.md) spends the squared amplitude in an information bound. It would not cover these exponential amplitudes. [FA112](activate112.md) gives $3(1-\gamma)/C$ on bounded readings and has a separate positive-band conclusion without the late trace.

## 2. Two single-slab estimates

Let $\Pi$ project onto the actual positive top. The late bound in (1) implies $E_1\ge cS^{-a}$ with $c>0$. More precisely, at $v_0=\lceil m S^a\rceil$ one has $r_1^{v_0}\le Z_{v_0}-1\le1-c'$ eventually. Hence for $v\ge2v_0$,
$$
      \|R^v-\Pi\|_1=Z_v-1\le C_0\exp[-c_0 v/(m S^a)].            \tag{4}
$$
It is important that (4) has no factor $Z_B$.

It suffices to treat real marks and raw second norm at most one. Take a fixed dyadic stride $l=um$ longer than every support width, in each spatial axis. All the following grids use only intervals of length at most $s/4$ per axis, so distances in grid units have no wrap ambiguity. Write $A$ for the raw Gram matrix of translates of a mark $U$ on a rectangular subgrid. In both cases below
$$
                                 \|A\|\le C_1                      \tag{5}
$$
uniformly in the dimensions of the subgrid.

* First take $U=F$ and pitch $l\lceil S^{a+\epsilon}\rceil$, with $\epsilon>0$ small. For any distinct pair, use the transfer in one separating coordinate. In the spectral sum of FT112 §2, terms with just one non-ground index cost $O(\exp[-cS^\epsilon])$ in total. Indeed compare the non-ground arc to length $l-d$ for a slab of width $d<l$, paying its remaining length by (4)'s bound on $r_1$. The total of the absolute endpoint terms is at most one by the two reflected Cauchy inequalities there, also when the other coordinates differ. Terms with both indices excited are bounded by $\|F\|_\infty^2(Z_{s/2-d}-1)$ using the longer arc. Centering in the one-mark trace gives $|(K_F)_{00}|\le\|F\|_\infty(Z_{s-d}-1)$. Thus every off-diagonal entry is smaller than any inverse power. This proves (5) since the grid size is polynomial.
* Then take $U=\prod_{i=1}^3 (I-\tau_{l e_i})^2 F/4^3$ and pitch $l$. In axis $i$ first take the other two differences, leaving width $d<l$ along $i$. The correlation at distance $kl$ becomes a fourth difference, with weights in the two orientations coming from $r_b^{kl-d}r_j^{s-kl-d}$. For $k\ge4$ and $r_b\le r_j$ the absolute multiplier relative to the endpoint $k=1$ is
$$
           16^{-1} x^{k-3}(1-x)^4\le C(1+k)^{-4},
               \qquad x=(r_b/r_j)^l .
$$
For $r_j<r_b$ use the other endpoint and $s/l-k$ in place of $k$. Zero eigenvalues follow by continuity. The endpoint bounds again use the raw norms alone. For $|k|<4$ use raw Cauchy. Take the geometric mean of these bounds in three coordinates. The absolute row sums are bounded by $C\prod_{i=1}^3\sum_{k\in\mathbb Z}(1+|k|)^{-4/3}$, proving (5). This step needs no heat hypothesis.

## 3. A single row through all the factors

Fix $\gamma<\kappa<1-a-w$, $r$ a power of two comparable to $S^\kappa$, $L=s/r$. Along spatial axis 3 take $r$ adjacent cells of length $L$. In the middle quarter of each take the same grid of translates $U_i$ from §2, $i=1,\ldots,N$, with the whole shifted supports inside, using side $s/4$ in the other directions. The counts in the two cases are
$$
         N\asymp S^{3-\kappa-3(a+\epsilon)}
              \quad\text{or}\quad N\asymp S^{3-\kappa}.            \tag{6}
$$
Take $a+\epsilon<1-\kappa$. The first exponent is positive. For a tuple $I$ let $Y_I$ be the product of one selected mark from each cell, on **one** ordinary periodic configuration.

The raw Gram of $Y_I$ has norm at most $C_2^r$. To see this, use the spatial axis 3 transfer. For the middle half-cell use the normalized slab kernels $K_{ij}$ marked by $U_iU_j$. They obey $\|K_{ij}\|\le \|U\|_\infty^2$ by pointwise domination. The matrix
$$
                  M=[R^{L/8} K_{ij} R^{L/8}]_{ij}
$$
acts on the row space tensored with one location space $\mathbb C^N$. Its distance in operator norm from $\Pi\otimes A$ is at most $e^{-c S^{1-\kappa-a}}$ eventually, decreasing $c>0$ as needed. Indeed replace both paddings by $\Pi$ using (4). The compressed scalar entry differs from $A_{ij}=\operatorname{Tr}(K_{ij}R^{s-L/2})/Z_s$ by $O(\|U\|_\infty^2 (Z_{s-L/2}-1))$. The matrix estimate costs at most $N$ times the entrywise error, absorbed since $w<1-\kappa-a$.

Embed $r$ copies of $M$ on the **same row** and $r$ different location spaces. Between consecutive copies insert $R^{L/4}$, including the closing gap. The partial trace over the row divided by $Z_s$ gives the full raw Gram, entry by entry. This is exactly $L/2+2(L/8)+L/4=L$ steps per cell. Take one closing $R^{L/4}$ in row trace norm and all other factors in operator norm. The resulting bound is $Z_{L/4}(C_1+o(1))^r/Z_s$, as claimed. For this partial trace estimate pair against two unit location vectors and sum in a row eigenbasis. No independence of cells has been assumed.

Write $c_t(U)$ for the periodic reflected return across a time gap $t$, $t/m\to T\ge0$ fixed. The average of $c_t(Y_I)$ over all $N^r$ tuples satisfies
$$
          N^{-r}\sum_I c_t(Y_I)=(1+o(1))\,c_t(U)^r                \tag{7}
$$
on any subsequence with $c_t(U)$ bounded away from zero. In the same middle half-cell take the single mark $N^{-1}\sum_i(\theta U_i)(\tau_t U_i)$. It has expectation $c_t(U)$, bounded sup norm by $\|U\|_\infty^2$, and no extra spatial width. The padded row operator differs from $c_t(U)\Pi$ by $\eta\le e^{-cS^{1-\kappa-a}}$. Telescoping the $r$ factors costs at most $Z_{L/4}\,r\eta(c_t(U)+\eta)^{r-1}$ before normalization. This is a relative $o(1)$ even when $r$ exceeds $S^{1-\kappa-a}$. Replacing that last factor by a fixed larger constant to the $r$-th power would lose this conclusion.

## 4. From the product to the slowest surviving signal

Return to time transfer. Let $d$ be the common time width, and use the vectors of FA112 §2 with entries $(K_{Y_I})_{bj}r_j^{(s-2d)/2}/\sqrt{Z_s}$. Their Gram is the zero-delay reflected one. By reflection Cauchy it is dominated as a quadratic form by the raw Gram of §3. Thus the average $Q$ of their rank-one operators obeys
$$
                  \|Q\|\le(C_2/N)^r,\qquad \operatorname{Tr}Q\le C_2^r .
$$
At a fixed delay $t$, terms with outer index $j\ne0$ cost at most $\|U\|_\infty^{2r}(Z_{s-2d-t}-1)$ by the column bounds. This has vanishing $r$-th root by (2),(4) and $\kappa+w<1-a$. On the ground outer index there are at most $Z_B e^{r E B/m}$ inner levels through energy $r E$. Above that threshold the multiplier is at most $e^{-r E t/m}$. Consequently
$$
 N^{-r}\sum_I c_t(Y_I)
 \le o(1)^r+Z_B e^{r E B/m}(C_2/N)^r+C_2^r e^{-rEt/m}.           \tag{8}
$$
Since $G_B/r=o(1)$, the middle term has vanishing $r$-th root for $CE$ strictly below the exponent of $N$ in (6). Equations (7)–(8) yield $\limsup c_t(U)\le C_2 e^{-ET}$ for every fixed $T$, the zero-return subsequences being harmless. Therefore the zero-delay inner weight through each $E'<E$ vanishes. Indeed positivity bounds it by $e^{E't/m} c_t(U)$ by FT112 (6). First take the cutoff limit and then $T\to\infty$.

The first grid gives some positive edge on **every** such centered local family, also after any axis permutation or reversal. In a spatial orientation apply reflected Cauchy to the original raw stride correlation at distance $kl$, $k\ge2$, as in FA112 §3. Pad to width $l$ and use both orientations. The resulting limiting upper is at most $C_2 e^{-E(k-1)u}$ for a fixed $E>0$ from the first grid. Therefore the squared raw norm of the average of $n$ successive spatial translates has limiting upper $O(1/n)$. The averaging multiplier has modulus at least $1/2$ on stride angles $|q|\le1/n$. Take $m\to\infty$ at fixed $n$ and then let $n$ grow. This discards the three near-zero strips in **raw** norm, hence also in reflected norm. Spatial projections preserve time support.

Off those strips the squared multiplier of the three second differences is bounded below for fixed $n$. Translating the mark conjugates its time kernel by the row translation, so this multiplier acts on the difference of the two row labels in the positive sum FT112 (6). The second grid excludes all weight through any $E'<(3-\kappa)/C$ for that differenced mark. Removing the multiplier and then sending $\kappa$ down to $\gamma$ proves (3). The estimates allow arbitrarily small but fixed nonzero spectral weight of a limiting vector to be tested. They do not give uniform cutoff contraction on discarded vectors.

## 5. Matching, controls and decision

By (4) and [FT112 §5](fourier112.md) the whole inner half-cell agrees in variation with any stationary volume-first Gibbs restriction to $O(e^{-c S^{1-a}})$. The latter law is taken at each coupling before refinement. This suffices for mixed moments of any fixed number of (2) readings. For arbitrary raw second moments, pin a slightly larger fixed physical box still buffered from zero. Its conditional kernel relative to the unpinned interior costs at most $\exp[O(\beta m^3)]$ by counting crossing faces. The resulting conditional representative has the same reflected vector against the past and no larger raw second norm. Comparison on the enclosing cell is relative even on rare events by applying this sup bound to the conditional expectation of a nonnegative function divided by its unpinned mean, as in FT112 §5. At $\beta\le m^{25/4}$ the log cost is $O(m^{37/4})=O(S^{37/44})$. The alternative MP112 log cost is $O(m^{59/9}\log^6(2m))=S^{59/99+o(1)}$.

Use common subsequences for countable families or a common free ultralimit as in FT112 §5. The outer excited terms vanish by (4) even after (2). Retracting by part of the positive buffer bounds the ground-outer spectral mass by the raw norm squared, and restoring the buffer gives exponential damping of high energies. This gives rounding independence and strong continuity as there. The centered vectors are total on the vacuum complement by the definition of this completion. Apply (3) by the spectral theorem. CQ111 motion supplies a nonempty positive part on the specified crossing.

The massless free Bose field without its zero oscillator violates the first bound of (1) by the [GA30 mode cube](activation30.md#limits-and-discrimination). A sign of energy $S^{-2}$ can pass that first bound and fails the second. A massive free gas with mass $>3/C$ passes both at $a>0$ by [MC107 §4](match107x.md). No equality of any control law with Wilson theory is assumed.

**Decision.** Keep two separate ordinary-circle tests. The late one in (1) pays for the actual rare-event projections on a whole growing slab. The early one can allow power growth of log heat even for very large readings. It remains necessary to establish the two estimates on one moving calibration or expose low weight there. The proof supplies neither an interacting continuum identification nor an assertion for other groups.

[Finite checks](slab113.py) and [output](SLAB113.txt) test the shared row contraction, the need to preserve the closing trace and the two grids. A default-branch search for Wilson mass gap unbounded heat transfer returned no hits. The open mass-gap PR search returned conditional and strong-coupling work. A targeted literature search on Wilson spectral pressure and reflection positivity included [arXiv:2611.11534](https://arxiv.org/abs/2611.11534), abstract only. No external heat estimate is imported.

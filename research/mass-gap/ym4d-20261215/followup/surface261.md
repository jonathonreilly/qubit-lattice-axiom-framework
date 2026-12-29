# JS261. Joint Wilson records of large rank on a four-dimensional grid

29 December 2026 UTC. Working deduction using [BN260 (1)](net260.md), [RR260 §2](row260.md), [MT200 §§1–3](match200.md) and [RA252 §§3–4](rare252.md). Use the same unselected isotropic Wilson SU(2) law with probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, stationary time at even spatial side with both spatial halves, temporal link integration and the actual Perron divisor, then the local spatial limit at fixed cutoff. Use MT200's signed coordinate symmetries, reflection positivities and cone on that limit. Assume $M/m\to A\in(0,\infty)$ and $C_m=\log\operatorname{Tr}R_{2M}^M=O(1)$ at the same coupling throughout the volume comparisons. Same-family argument. [Finite checks](surface261.py).

## 1. Joint records

Let $r=r_m\to\infty$ and take arbitrary real gauge-invariant readings $f_1,\ldots,f_r$ orthonormal in raw second norm on the **joint** record of a box of lattice widths $w_j$ counting all endpoints, $w_j/m\to b_j<\infty$ for $0\le j\le3$. This includes records on its whole enclosing surface. Put the near time face at zero and denote the reflected vector by $Vf_i$. With $E=-m\log R$ let $\mu$ be any weak limit on $[0,\infty]$ of the average of their energy measures, including null transfer at infinity. For every $q>0$,
$$
 \mu([0,q])\le 16(1-e^{-2b_0q})
       \prod_{j=1}^3\min\{1,b_j q/\pi\}.                         \tag{1}
$$
In particular **any one vanishing width** gives uniform vanishing of the ordered eigenvalue tail of the local reflected form at every fixed positive physical lag. This covers many layers and arbitrary correlations between them. For all positive widths (1) gives a weak fourth-power bound at small energy. For disjoint nonnegative readings we also obtain a fourth inverse moment. No restriction on event probabilities enters. This sharpens [PB210b (2)](bands210b.md) at small energy using all four axes on the stated symmetry and cone hypotheses.

Write $\lambda_j(a)$ for the decreasing eigenvalues with multiplicity of the local form $V^*R^{\lceil am\rceil}V$ on the raw space at cutoff $m$. A tail bounded away from zero gives orthonormal families of growing rank with reflected returns above that bound by the fixed-cutoff compactness in [MC239 §1](match239.md). The average at positive lag $a$ in physical units tends to $\int e^{-aE}d\mu$, since rounding the lag has uniformly vanishing effect. Thus in general
$$
 \lim_{j\to\infty}\limsup_m\lambda_j(a)
 \le\min\left\{1,(768/\pi^3) b_0b_1b_2b_3\,
                    a^{-4}\right\} \quad (a>0),            \tag{2}
$$
by integrating (1) against $ae^{-aq}\,dq$ and using $1-e^{-x}\le x$. If any width vanishes use (1) directly for every $a>0$. The bound in (2) still allows nonzero tails on every fixed thick box.

## 2. An insertion that detects two overlaps

Write $z=(f_i)_i/\sqrt r$, $F=|z|$, $v=z/F$ with value zero where $F=0$. For each chosen normal axis rotate the infinite law to time, with slab thickness $w$ equal to the corresponding width. Use $d=2(\max_j w_j+M+2)$, $D=d/(2M)$. On the auxiliary spatial cube of side $d$ take the ordinary slab measure of width $w$ with its normalized transfer $R_d$, weighting both ends by $h(x)=\sqrt{R_d^{2M}(x,x)}$. Divide by $\langle h,R_d^w h\rangle\le\operatorname{Tr}R_d^{2M}$ to get a probability $\nu$ on the record. Use the identity slab at $w=0$.

For each of the four normals discard the eigenspaces of $\int vv^t\,d\nu$ above $r^{-1/2}$. More precisely let $P$ project off the span of all discarded spaces. Its codimension is at most $4\sqrt r$ by the traces. With $s=Pv$,
$$
     E_{\rm law}|z-Pz|^2\le4/\sqrt r,\qquad
     \left\|\int ss^t\,d\nu\right\|\le r^{-1/2}.
$$
The first bound uses $E_{\rm law}zz^t=I/r$. Carry out the following argument with this common $P$. The time-reflected grid later has identical raw sum norm by symmetry, so it needs no extra truncation.

On spatial side $S\ge d$ even let $B$ be the slab transfer with insertion $|s^{\otimes2}\rangle\langle s^{\otimes2}|$ on a finite auxiliary Euclidean factor. Unmarked transfers act trivially there. Then $\|B\|\le1$ by pointwise norm domination by $R_S^w$. We claim
$$
 \|R_S^M B R_S^M\|
 \le \exp\{8C_mD^3(w+2M)/M+C_mD^3\}\,r^{-1/16}.                   \tag{3}
$$

Take the trace of the $n$th power of the product of this padded operator with its adjoint. This dominates the $2n$th power of its norm. The scalar path weight relative to the unmarked trace at time length $H=2n(w+2M)$ is
$$
        L=\prod_{i=1}^{2n}(s_i\cdot s_{i+1})^2,\qquad s_{2n+1}=s_1 ,
$$
with the records in alternating time orientations. It is nonnegative even though the individual matrix entries can change sign. Apply RR260 (3) to this **one scalar cylinder** in a transverse cell, at the present $H$. The spatial doubling and subsequent shortening use no factorization in time. After $2n$th roots and $n\to\infty$ at fixed $S$ the stationary trace costs one and the log pressure cost is at most $(w+2M)d^3[p(\infty;d^3)-p_\infty]\le8C_mD^3(w+2M)/M$ by [SG194 §1](sg194.md).

On the shortened torus use $L^8\le L$. Dominate each gap by $h(x)h(y)$ by spectral Cauchy, with trace denominator at least one. This leaves independent $\nu$ records, undoing alternating reversals by kernel symmetry, for a factor at most $(\operatorname{Tr}R_d^{2M})^{2n}$. Their expectation of $L$ is $\operatorname{Tr}Q^{2n}$ for
$$
 Q=\int |s^{\otimes2}\rangle\langle s^{\otimes2}|\,d\nu
   \le \left(\int ss^t\,d\nu\right)\otimes I .
$$
Hence $\|Q\|\le r^{-1/2}$. Taking the eighth root from RR260 and then the trace roots proves (3), since $\log\operatorname{Tr}R_d^{2M}\le 8 C_mD^3$.

For any two paddings at least $u$, $0<u<M$, the bound (3) can be raised to $u/M$. Indeed interpolate $R_S^{M\zeta} B R_S^{M\zeta}$ on the unit strip by testing scalar pairings. Imaginary powers are contractions on the support and the boundary norms are at most one and (3), respectively. Positive extra padding contracts. Thus every fixed positive physical padding gives $o(1)$.

For any three translates $i,j,k$ with a strictly increasing order in one axis and positive physical gaps there, the Markov property in that axis now gives
$$
       E_{\rm law} F_i F_k(s_i\cdot s_j)^2(s_j\cdot s_k)^2=o(1).      \tag{4}
$$
Use the outer readings $F_i s_i^{\otimes2}$ and $F_k s_k^{\otimes2}$ as ends. Their conditional forecasts have norm at most their raw second norms, tending to at most one as $S\to\infty$ at each cutoff. Perron conjugation converts the intervening operator to the padded $B$ without additional normalization. Rotate on the infinite law first, then approximate by stationary cylinders as in RA252 §2. At each cutoff the local densities converge uniformly and are bounded above and below there, so truncating unbounded ends is legitimate. No common spatial rate or finite-cylinder swap symmetry is used.

## 3. Coloring the significant overlaps

Take any fixed finite rectangular grid of $N$ translates with arbitrary complex coefficients $c_i$ of modulus one and strides $d_j/m\to h_j>b_j$. Then
$$
               \limsup_m E_{\rm law}\left|\sum_i c_i z_i\right|^2
                    \le16N .                                      \tag{5}
$$
Replace $z_i$ by $Pz_i=F_i s_i$ at vanishing cost for fixed $N$. For $0<\eta<1$ set $F_*=\max_i F_i$. Retain vertices with $F_i\ge\eta F_*$, joining distinct ones if $|s_i\cdot s_k|>\eta$. If a vertex has neighbors on both strict sides in some coordinate, (4) bounds the expectation of $F_*^2$ on this exceptional set by $o(1)$, summing over finitely many triples and paying $\eta^{-6}$. Its contribution to (5) tends to zero by the bound $N F_*$ on the sum norm.

Else color each vertex with four bits saying whether it has a neighbor strictly above it in the respective coordinates. An edge differs in at least one coordinate and its higher endpoint cannot also have a higher neighbor in that coordinate. Hence there are no edges within one color. The squared norm of each color sum is at most $(1+N\eta)$ times its sum of $F_i^2$ by the off-diagonal bound, unchanged by the phases. Cauchy over the sixteen colors costs a factor sixteen. The omitted sum has norm at most $N\eta F_*$ and $E F_*^2\le N$. Let $\eta\downarrow0$ after the cutoff limit. This proves (5).

## 4. Retaining both temporal orientations

Use $h_0>2b_0$, and let $t_m$ be positive integers with $t_m/m\to\delta=(h_0-2b_0)/2$. At times $l d_0+t_m$ place forward marks starting at those times. At times $k d_0$ place their time reflections ending there. Use $n$ consecutive indices in each list and the same spatial grid of orders $K_1,K_2,K_3$, weighting both grids by $e^{i x\cdot\xi}$ at spatial grid index $x$. By (5) and Cauchy the sesquilinear cross pairing divided by $n\prod K_j$ has limsup at most sixteen. For $l\ge k$ it reads the forward reflected form at lag $(l-k)d_0+t_m$. For $k>l$ it reads the reversed mark's reflected form at lag $(k-l)d_0-t_m-2w_0>0$ eventually. The sum over the spatial grid in each case is nonnegative, by taking the reflected form of the spatial sum with the same phases. Drop the second orientation.

Extract joint finite-energy limits with physical momenta $p_j$ tight on bounded bands, $|p_j|\le E$, by MT200 as in RA252 §4. Denote the joint limit by $\widehat\mu$. For $F_K(y)=|\sum_{v=0}^{K-1}e^{ivy}|^2/K$, the spatial sum gives $\prod_j F_{K_j}(h_jp_j+\xi_j)$. The temporal weight of lag index $l-k=r'\ge0$ is $(1-r'/n)_+$. Send $n\to\infty$ after the cutoff limit and use monotone convergence to obtain
$$
       \int\frac{e^{-\delta E}\prod_j F_{K_j}(h_jp_j+\xi_j)}
                          {1-e^{-h_0E}}
                    \,d\widehat\mu\le16 .                          \tag{6}
$$
A zero atom would give infinity already for $K_j=1$. The image of $e^{-\delta E}\,d\widehat\mu/(1-e^{-h_0E})$ by $p\mapsto(h_jp_j\bmod 2\pi)_j$ is bounded by sixteen times probability Haar. Indeed (6) bounds all its Fejér convolutions, which converge weakly to that image. On $E\le q$ the image lies in arcs of Haar fractions $\min(1,h_jq/\pi)$. Thus $\mu([0,q])\le16 e^{\delta q}(1-e^{-h_0 q})\prod_j\min(1,h_jq/\pi)$. Decrease the strides to their indicated lower limits to get (1).

For **nonnegative** orthonormal readings the original $z_i\cdot z_k$ are pointwise nonnegative, including across the two orientations. Set all phases to one. Exhausting the grids in (5) on both sides of Cauchy thus bounds the entire sum of forward returns over lag indices $r'\ge0$ and all spatial shifts by sixteen. In this case one may use different spatial Fejér orders at each lag. In particular for $h_0>2b_0$,
$$
 \int_{[0,1/h_0]} E^{-4}\,d\mu
         \le 256 e(\pi^2/4)^3 h_0 h_1 h_2 h_3 .                      \tag{7}
$$
Use lag $(j-1)h_0+\delta$, $K_i=1+\lfloor j h_0/h_i\rfloor$, and retain $E\le1/(j h_0)$ for $j\ge1$. The multiplier is at least $e^{-1}(4/\pi^2)^3(j h_0)^3/\prod_i h_i$ there. Sum using $\sum_{j\le y} j^3\ge y^4/16$ for $y\ge1$. This argument for (7) would misuse (5) on general signed families, where only the common spatial orders in (6) have been justified.

## 5. Tests and remaining step

Two orthonormal bases on opposite sides of one cut can have all cross overlaps of size $1/\sqrt N$ for $N$ a power of two, by the normalized Walsh matrix. Placing the bases on two separated time levels with distinct ordered spatial locations within each level tests the coloring argument. Their signed sum has squared norm at most $4N$ while the absolute cross sum is $N^{3/2}$. Coordinates may be chosen with all second-level sites strictly above all first-level sites in every axis. Thus a graph with no forbidden triple alone does not justify the absolute sum. A single frozen or slow bit has bounded rank and is untouched by (1). [PB210b §4](bands210b.md)'s directed exits with unbounded multiplicity have growing heat and give no Wilson comparison at bounded heat. In a reset chain of rate $g$ on one common and $r$ rare states with positive weights, use the normalized rare singleton indicators and $w=0$. For the diagonal direction insertion before any projection the vector on rare state $i$ with auxiliary coordinate $e_i^{\otimes2}$ gives a padded Rayleigh quotient at least $e^{-2gM/m}$. The same holds for any retained coordinate when discarding heavy coordinate directions of a diagonal covariance. The heat is $1+r e^{-gM/m}$. The weights of order $2^{-5j}$ at energies $2^{-j}$ in [RA252 §6](rare252.md) show that even fourth inverse integrability is compatible with a zero edge.

**Decision.** For unrestricted joint surfaces attack the surviving two-point overlap with the actual Wilson conditional law. At the [MC239 §1](match239.md) lag of order $K^2$ and box width of order $K$, (2) costs $O(K^{-4})$. A positive tail at every fixed $K$ is still possible. The heat hypothesis on the [UV235](outside235.md) tuning, the total thick-box match, simple vacuum and physical edge remain open.

**Comparison.** Read Marek Biskup, [Reflection positivity and phase transitions in lattice spin models](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=50), Theorem 5.8 (5.34) and proof through (5.46), for neighboring-block reflection positivity on a divisible torus. Compare László Lovász, [orthogonal representations and the theta function](https://lovasz.web.elte.hu/kurzusok/orth-theta-16.pdf#page=4), Theorem 6.1.1 and Theorem 6.1.2, proof around (6.6), for optimizing a Gram sum at fixed trace with vanishing entries. Here an approximate orthogonality graph is extracted from (4) and the estimate uses elementary coloring. Main code and open-PR queries on Wilson enclosing joint surfaces, thick-record compactness, operator chessboard singular values and reflection-positive joint pins gave no corresponding argument in the returned material. No independent verification or priority claim.

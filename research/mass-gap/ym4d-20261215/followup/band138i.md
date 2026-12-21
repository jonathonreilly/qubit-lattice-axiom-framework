# BC138i. Isolating the full first band in the Wilson log trace

21 December 2026 UTC. OpenAI Codex, working proof. [Search, scope and prior results](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round138i.md). In the spirit of [Ricardo S. Schor](https://inspirehep.net/literature/189976) on isolated states and [Gernot Münster, (10)–(24)](https://www-library.desy.de/preparch/desy/postpr/1985/desy85-007.pdf#page=3) on the effective transfer. We need the **log of the complete trace per site**, including states orthogonal to all plaquette probes, with the spatial limit first. We derive the estimates below without assuming a particle expansion of the pressure.

## 1. Claim

Use ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar, weight $\exp(\beta\operatorname{Tr}U_p/2)$ per unoriented face, spatial period $N$ even and at least 12, $V=N^3$. Let $k$ be this weight on the group divided by its integral. Set
$$
 u=\tfrac12\int \operatorname{Tr}(g)k(g)\,dg=\beta/4+O(\beta^3).
$$
Use $u$ as a local analytic coordinate. For $M=\prod_{p\ \mathrm{spatial}}k(U_p)^{1/2}$ and $K$ product convolution by $k$ on the spatial links, put $T=MKM$ on the vertex gauge invariants. Temporal link integrations give the commuting gauge average on the full space. Scalar factors cancel in $R=T/\lambda$, where $\lambda$ is the actual Perron value. See [CN132i §§1–2](count132i.md). There is no flat-sign projection here.

For absolute $C,u_0>0$, $0<u<u_0$, there are Hermitian three by three matrices $H_N(p,u)$ on the spatial momentum grid, with eigenvalues in $[3/4,5/4]$, such that, simultaneously for **all** integers $n\ge4$,
$$
 \left|\frac1V\log\operatorname{Tr}R^n
   -\frac{u^{4n}}V\sum_p\operatorname{tr}H_N(p,u)^n\right|
 \le Cn(Cu^6)^n .                                                   \tag{1}
$$
The matrices extend analytically in $u$ to a common disk about zero. Their translation kernels have uniformly bounded exponentially weighted row sums there and converge on fixed separations as $N\to\infty$. Thus the space-first limit $a_\beta(n)$ satisfies (1) with the sum divided by $V$ replaced by the normalized Brillouin integral of the limiting symbol $H(p,u)$. At each such real $u$, the $3V$ numbers from $u^4 H_N$ are the entire positive excited spectrum above $C' u^6$ for a fixed $C'$, after shrinking $u_0$. This last assertion counts multiplicity. The pressure estimate does not follow just from counting the first $3V$ states.

## 2. Analytic estimates before rescaling time

For the stationary infinite-time cylinder let $C_j$ be the matrix of connected correlations of $F_p=\operatorname{Tr}U_p$ at times $0,j$, over all spatial plaquettes. Here and below a face index is distinguished from a Fourier variable by context. In base-vertex coordinates let $\|A\|_b=\sup_p\sum_q e^{b d(p,q)}|A_{pq}|$ with periodic spatial distance of base vertices. It is submultiplicative. For some $b>0$, on a complex disk independent of $N$,
$$
 \|C_j\|_b\le C e^{-bj},\qquad C_0(0)=I,\qquad
 \left|V^{-1}\log\operatorname{Tr}R^n\right|\le C n .               \tag{2}
$$
The complex log quantity means the continuation from real positive $u$. Here are details ensuring uniformity.

* On a space-time torus expand each face as $1+q$, $q=k-1$, $\|q\|_\infty\le C|u|$. To take covariances include two additional factors $1+s F_p,1+t F_q$ at the chosen positions, even for coincident marks. The mixed log derivative at zero is the covariance. Regard the marks as separate labeled faces. Connect faces that share a link. The degree $D$ stays bounded. Connected subsets of size $l$ containing a given face number at most $(D+1)^{2l}$ by a traversal of a spanning tree. Integrating a connected subset gives an activity bounded by $\epsilon^l$ on sufficiently small fixed disks in the three parameters.
* Disjoint link sets integrate independently. In the resulting hard-core gas the connected log coefficient times the tuple factorial is the alternating sum over connected subgraphs of the incompatibility graph, by expansion of its pair factors and the exponential formula. Its modulus is bounded by the spanning tree count. For a fixed order of edges, connected graphs with a given greedy minimum tree are that tree plus any subset of edges heavier than their tree path. Summing signs gives the bound. Pay an additional $e^{2l}$ per activity. Choose $\epsilon$ so that $\sum_{l\ge1}(D+1)^{2l}(e^3\epsilon)^l\le1/(D+1)$. In the rooted tree sum, the unordered children of a root of size $l$ therefore cost at most $\exp(l)$ by induction on height, using the exponential series for children at each vertex. This bounds the absolute weighted log sum touching a given face by a constant, including repeated occurrences. Radial continuation of the exponential identity gives the log and its branch from zero.
* The terms meeting both marks span the intervening distance. Cauchy on the source disks gives an exponential bound in space and time, since a cluster of total size $l$ spans at most $C l$ lattice steps. Summing in space with smaller $b$ gives (2). For the unmarked log per space-time site one can anchor its first polymer at a face, averaging over that polymer's faces. Terms of bounded total size stabilize on increasing periods, with exponentially small tails. Thus the time limit at fixed $N$ gives an analytic function. On the positive axis it equals $V^{-1}\log\lambda$ by the trace formula, with spatial and mixed faces normalized by the same $k$. Subtract $n$ times this limit from the finite-period log divided by $V$. This proves the last estimate of (2), and the same stabilization gives the spatial limits, including those of $C_j$. At zero, distinct elementary faces are orthogonal by an unpaired Haar link and each trace has second moment one.

For real positive $u$ let $\psi$ be the positive unit top vector. Positivity improving gives simplicity, and positivity as an operator follows from the nonnegative character expansion of $k$. The kernel is Hilbert–Schmidt at fixed $N$, so its higher powers are trace class and the infinite-time limit of each pair is the stationary transfer pairing. Write $G=C_0$, $L$ for the column map with columns $(F_p-\langle\psi,F_p\psi\rangle)\psi$, and $B=L G^{-1/2}$. Then $B$ is an isometry into $\psi^\perp$ and
$$
 W_j=G^{-1/2} C_j G^{-1/2}=B^* R^j B,\qquad W_0=I .
$$
For complex $u$ use the left definition. By (2), Cauchy and the binomial series, $G^{-1/2}$ is uniformly bounded in the same matrix norm after decreasing the disk.

## 3. Uniform bounds from the order of vanishing at fixed volume

Define $D_j$ by the formal inverse
$$
 I+\sum_{j\ge1}D_j z^j=\left(I+\sum_{j\ge1}W_j z^j\right)^{-1}.
$$
For small fixed $|z|$ the right side converges in the weighted norm, uniformly on the disk in (2), so $\|D_j\|_b\le C^j$. At fixed $N$ let $Q=I-|\psi\rangle\langle\psi|-BB^*$. Schur complementation of $I-zR$ on $\psi^\perp$ gives
$$
 D_1=-B^*RB,\qquad D_j=-B^* RQ(QRQ)^{j-2}QRB\quad(j\ge2).             \tag{3}
$$
We will use only orders of vanishing at this stage.

On invariant functions,
$$
 K=|1\rangle\langle1|+u^4\sum_p|F_p\rangle\langle F_p|+O_N(u^6).
$$
Indeed the degree-$l$ edge multiplier is $O(u^l)$, with a factorial tail by expanding the exponential and decomposing tensor powers of the fundamental. A nonempty support has no leaf, and the sum of labels at each vertex is even by the center. The graph is bipartite so the total edge degree is even. At degree four only elementary cycles occur, with the unique invariant contraction on each, and their multiplier is exactly $u^4$. The remainder estimate holds also in trace norm at fixed $N$ by summing the edge multiplicities $(l+1)^2$.

Let $v=M1/\|M1\|$. The perturbation of $|M1\rangle\langle M1|$ applied to $v$ is $O_N(u^5)$, since $\langle MF_p,v\rangle=O_N(u)$. The separation from the remaining spectrum tends to one, so $\psi=v+O_N(u^5)$. In particular $QM1=O_N(u^5)$ and $QMF_p=O_N(u^5)$ because $Q$ kills $\psi$ and every $F_p\psi$. Also $\langle M1,B\rangle=O_N(u^5)$ columnwise. The degree-six and higher term between $Q$ and $B$ gains one more power because $MB$ at zero has only degree four. Hence
$$
 QRQ=O_N(u^6),\qquad QRB=O_N(u^7),\qquad B^*RB=u^4(I+O_N(u)).
$$
In the last estimate subtracting the vacuum is essential. Thus $D_j$ vanishes through degree $6j+1$ for $j\ge2$. Analyticity from (2) and the maximum principle applied to the divided coefficients on a fixed smaller circle now give **volume-independent** bounds
$$
 \|-u^{-4}D_1-I\|_b\le C|u|,\qquad
 \|D_j\|_b\le C^j |u|^{6j+2}\quad(j\ge2).                           \tag{4}
$$
No lower bound on a volume-dependent perturbation radius was used.

## 4. A Hermitian matrix and the unseen levels

On $\Gamma=\{y:|y-1|=1/3\}$ with positive orientation set
$$
 S(y)=yI+u^{-4}D_1+\sum_{j\ge2}u^{-4j}y^{1-j}D_j,\qquad
 Z_i=\frac1{2\pi i}\int_\Gamma y^i S(y)^{-1}\,dy\quad(i=0,1).
$$
By (4) the sum is $O(u^6)$ in weighted norm. Neumann expansion about $(y-1)I$ gives uniform analyticity, $Z_0=I+O(u^6)$ and $Z_1=-u^{-4}D_1+O(u^6)$, by also comparing with the resolvent without the sum. Put
$$
 H_N=Z_0^{-1/2}Z_1 Z_0^{-1/2}=-u^{-4}D_1+O(u^6).                   \tag{5}
$$
All coefficients in (3) are self-adjoint at real positive $u$, so both moments are Hermitian by reflection of the contour. $Z_0$ is positive and $H_N$ has the asserted spectral range for small enough $u$. Translation covariance yields three by three blocks. The spatial limits follow termwise in the convergent series for the inverses, sums and contours, using (2) and (4) to cut off long displacements. For divided coefficients at zero one can take Cauchy integrals first. Exponential tails give the spatial Fourier limit with derivatives of every fixed order. This also justifies Riemann summation at fixed $n$.

At each **fixed** $N$ and sufficiently small positive $u$ depending on $N$, (3) identifies $S(y)^{-1}$ with $B^*(y-R/u^4)^{-1}B$ on the contour, with $R$ restricted to $\psi^\perp$. In the split $B,Q$ that restricted operator divided by $u^4$ tends in norm to the identity on $B$ and zero on $Q$. The spectral projection $\Pi$ inside the circle has rank $3V$ and $Z_0=B^*\Pi B$. The map $\Pi B Z_0^{-1/2}$ is unitary onto this range, and (5) is precisely its compressed rescaled transfer. The rest of the positive centered spectrum lies below $O_N(u^6)$ in unscaled units by min–max on $Q$.

At fixed $n\ge4$ the remaining trace of the $n$th power is $O_{N,n}(u^{6n})$. For example the sum of squares there is $O_N(u^{12})$ by the rank-$1+3V$ approximation of $T$ above and the singular-value tail inequality. Indeed projecting off the range of that approximation leaves a Hilbert–Schmidt error of order $O_N(u^6)$, and the leading singular directions minimize that error. Replacing the trace minus one by its log costs $O_{N,n}(u^{8n})$. Consequently the signed difference in (1) vanishes to order at least $6n$ at zero. Both functions are analytic on a **common** disk by (2) and (5), and their difference is bounded by $C n$ there, shrinking so that $|u|^4\|H_N\|_b<1$. The maximum principle after division by $u^{6n}$ proves (1). In particular it is the *log* for which the extensive disconnected contributions are controlled at a fixed positive radius.

Finally fix $N$ and any $0<u<u_0$. Exponentiate (1) as $n\to\infty$ at this fixed volume. Since the square of the leading term costs at most $O_N((2u^8)^n)$, we obtain
$$
 \operatorname{Tr}R^n-1-\operatorname{Tr}(u^4H_N)^n
                    =O_N\big(n(C'u^6)^n\big).
$$
A discrepancy in multiplicity above $C'u^6$ has a largest discrepant value by compactness. Divide by its $n$th power and use the summable squared spectrum to take the limit. This contradicts the estimate. With $C'u_0^2<3/4$ this proves the spectral assertion throughout the common interval. An additional invisible level could not have been excluded using the plaquette resolvent alone.

This proof gives no control outside the small-$u$ disk. In particular the pressure logarithm's analytic bound in (2) used smallness of the local activities, even though (3) itself is exact at any fixed positive coupling with nonsingular Gram matrix. Independent verification is open.

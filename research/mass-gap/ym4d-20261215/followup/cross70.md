# XC70. A positive return after removing finitely many crossing factors

19 December 2026 UTC. Input a42aaf078. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument. No independent verification.

Fix **any** translation-invariant Wilson Gibbs law $\mu$ for ordinary four-dimensional isotropic SU(2) at $0<\beta<\infty$, with half trace and probability Haar. Choose any coordinate for time. Write $x,y$ for two adjacent spatial rows in a common temporal gauge, moving the second into the frame of the first. For a finite set $S$ of spatial links put
$$
     K_S(x,y)=\prod_{e\in S}\exp[\beta(x_e\cdot y_e-1)] .
$$
The dot uses unit quaternions. For every continuous positive semidefinite kernel $M$ on the finite row coordinates in $S$,
$$
          \boxed{\quad E_\mu[M(x_S,y_S)/K_S(x,y)]\ge0 .\quad}        \tag{1}
$$
In particular the finite marginal with the indicated crossing weights **divided out** is positive as a bilinear pairing of two copies of the finite row. No infinite product is divided out. Ordinary positivity of the marginal would not justify this division.

## 1. Test a modified crossing in a large box

It suffices first to use $M=\sum_i\overline{p_i(x)}p_i(y)$ for polynomials. In the indicated temporal gauge the law is invariant under simultaneous vertex rotations of the rows by DLR. Replace the kernel by its average under these rotations. This is still polynomial and positive, and the resulting ratio is a gauge-invariant local real mark $G$ after taking its real part. In fact taking real parts of a Gram gives a sum of real squares. Symmetry in law of $x,y$ follows from axial bond reflection and gauge invariance as in [CU52 §3](continuum52.md), so the original expectation is real.

There is a finite $C_{M,\beta,S}$ such that, as operators in product Haar,
$$
                          0\le M\le C_{M,\beta,S} K_S .
$$
Indeed the image of the averaged polynomial kernel lies in finitely many product harmonic spaces, and $K_S$ is strictly positive on that finite space by [PH70 §2](phase70.md). It preserves that space and its orthogonal complement. Equivalently take all degrees through the polynomial degree in each link. Thus for sufficiently small $t>0$, $0\le K_S-tM\le K_S$, and $1-tG$ is pointwise positive.

Use the open time cylinder of CU52 in temporal gauge with spatial side and time length $n$. Place translates of $G$ in the interior at fixed pitch with the tested sets disjoint at each crossing. On one crossing the insertion of $\prod (1-tG)$ changes the between-row convolution to the tensor product of $K_S-tM$ on the tiles and unchanged factors elsewhere. This positive operator is dominated by the original, also after restoring the two spatial half weights. Thus its norm is at most the unmarked transfer norm. Multiplying over the successive times costs at most $\exp(C_\beta n^3)$ in normalized expectation, by the end-vector bound of CU52 §3. No commutation between different times is needed.

Use the DLR boundary comparison there on the **original gauge-invariant** product or its exponential. Since $e^{-tG}\le(1-tG)e^{C_Gt^2}$ at small $t$, stationarity and Jensen for $k\asymp n^4$ tiles give
$$
          -tk E_\mu G\le C_\beta n^3+C_Gkt^2.
$$
Send $n$ to infinity first, then $t$ to zero. This proves (1) for polynomial Grams. For any continuous positive semidefinite kernel on this compact space, realize it by the formal inner product of the vectors labeled by points, dividing out null vectors. The vector map is continuous by the kernel formula for squared distance. Project onto the span of a finite net of its compact image, then approximate the finitely many coordinates by polynomials uniformly. The Gram kernels converge uniformly, and $\min K_S>0$ at these fixed parameters. This proves (1).

## 2. Two quantitative consequences

For a single link the temporal plaquette half trace $u=x_e\cdot y_e$ satisfies
$$
 E_\mu e^{t\beta(1-u)}
      \le \frac{\int_{-1}^1 e^{-(1-t)\beta(1-v)}\sqrt{1-v^2}\,dv}
                {\int_{-1}^1 e^{-\beta(1-v)}\sqrt{1-v^2}\,dv}
      \le C (1-t)^{-3/2},\qquad 0\le t<1.                           \tag{2}
$$
To see this let $a_n(z)$ be the harmonic eigenvalues in PH70 §2 and set $I_j(z)=\sum_{k\ge0}(z/2)^{j+2k}/(k!(k+j)!)$, so $a_n(z)=2I_{n+1}(z)/z$. For $j\ge1$ the ratio $r=I_{j+1}/I_j$ is increasing. Differentiation of the series gives $r'=1-r^2-(2j+1)r/z$, with $r'>0$ initially and $r''=(2j+1)r/z^2>0$ at any zero of $r'$. Thus $a_n/a_0$ increases for $n>0$. For $z=(1-t)\beta$ the kernel $K_z$ is dominated by $K_\beta$ times the ratio of their constant eigenvalues. This order is positive also on point lists by continuity and approximation of point masses by Haar densities. Apply (1) to the difference. The constant eigenvalue is comparable to $(1+z)^{-3/2}$ by putting $s=1-v$, upper bounding by $\sqrt{2s}$ and integrating also over $[0,1/(1+z)]$ for the lower. This proves (2). Tensor order yields the product of the exact ratios for different tested links in one crossing, at arbitrary individual $t_e\in[0,1)$. This gives the elementary face moments of H17.3 directly in every such law. Compare [MA53 §3](match53.md) for another single-face proof using replication.

Second, let $\lambda=\sqrt\beta\ge1$ and let $h(x)$ be a continuous array on a finite row set with Euclidean array norm $\le M_0$, enlarging $S$ to include all its reads. Set
$$
 Z_e=\lambda\operatorname{Im}(x_e y_e^{-1}),\quad
 A=h(x)\cdot Z,\quad B=h(y)\cdot Z .
$$
For $p=2j$, $j$ odd,
$$
              \|A\|_p=\|B\|_p\le 4(p^2 M_0+p\|A-B\|_p).             \tag{3}
$$
Use (1) with the kernel obtained by differentiating $K_S$ to order $j$ in each of the two parameters of $\exp(sh(x)/\lambda)x$ and $\exp(th(y)/\lambda)y$. It is positive by identical finite differences on both sides of a Gram, then uniform convergence on the compact range. No derivative acts on the chosen directions. The first log derivatives are $-A,B$ and every derivative of order $k\ge2$ costs at most $M_0^k$ by the quaternion norm and $\lambda^{2-k}\le1$. As in [UT34+ §1](tensor34-plus.md) the all-singleton term is $-A^jB^j$ and at most $p^{2l}$ partitions have $l$ slots in nonsingletons. Writing $y_0=\|A\|_p=\|B\|_p$ gives
$$
 y_0^p\le j\|A-B\|_p y_0^{p-1}+\sum_{l=2}^p p^{2l} M_0^l y_0^{p-l}.
$$
Division when $y_0$ exceeds the asserted bound gives a contradiction. This retains the polynomial dependence on order.

## 3. Odd sums with open color

For clarity we need the second-moment sum in [AN34 §3](scalar34.md) also on these infinite laws. Gauge away the temporal links in the finite observation interval. The real vector
$$
 S(q)=\tfrac12\sum_e q_e(\operatorname{Ad}_{P_e(x)}
                     +\operatorname{Ad}_{P_e(y)})Z_e
$$
with spatial paths from a common root is odd by reversal and transforms at that root. Pair two such vectors by transporting on the time line of the root. For each lag $l\ge1$,
$$
        -E_\mu S_0(q)\cdot S_l(q')=K_l(q,q')
$$
is a symmetric positive semidefinite form in real $q,q'$. Reflect through the common midpoint of the two crossings, at site or bond as appropriate. The contraction in raw variables uses the actual root line, including the middle link for a bond. It is gauge invariant. In temporal gauge its negative for equal arguments is a sum of three ordinary coordinate reflection squares.

Here is the required extension of the axial test. The proof of CU52 §§2–3 treats the coordinates as real continuous functions of the gauged rows. Approximate each half insertion by the local operators there. At a site the combined factor is $\sum_i B_i^*B_i$ and at a bond the central feature factor is $\sum_i A_i^*A_i$, after the uniform kernel approximations there. Both are bounded and positive with a fixed total error made arbitrarily small. On disjoint tiles expand the finite sums independently. The estimate for $1-t\sum_i B_i^*B_i$ or $1-t\sum_i A_i^*A_i$ uses $t$ below the reciprocal of the sum of the norm bounds. The DLR comparison is on the uncorrected invariant contraction, exactly as in the site case of MA53 §3. Hence CU52's Jensen argument gives positivity, including for the bond. Reversal gives symmetry. No separate positivity of an isolated gauge-dependent component in raw variables is required.

Testing $2m$ consecutive copies with equal $q$ gives $\sum_{l=1}^{m-1}K_l\le K_0$, where $K_0(q,q)=E_\mu|S(q)|^2$, since $2(1-l/(2m))\ge1$ for those lags. Cauchy for each $K_l$ gives
$$
          E_\mu\left|\sum_{i=1}^m S_i(q_i)\right|^2
                                \le 3\sum_i K_0(q_i,q_i).           \tag{4}
$$
This works for every finite list with no period assumption.

## 4. Which finite-volume estimates carry over

Equations (2)–(4) allow the following uses of the earlier local estimates **uniformly over all stationary Gibbs laws**, without comparing the probabilities of phase labels.

* In [P34H (H1)–(H8)](period34-high.md) start the unit strip by (2)–(3) as in UT34+ §1. The order can rise to the next admissible one, through fixed multiples of $J^{20}$. The annular row uses (3) with the difference of its prefixes bounded by these strips. All later steps are deterministic Green estimates, integration by parts on a finite set, moment bounds and subdivision. DLR keeps the actual action on all incident plaquettes, so (H6) holds with the same coefficients. The iteration using (H8) therefore has the same constants.
* In [CT34 §6 through (8)](collar34.md) the only extra sum over a temporal interval is (4) with the lower and upper paths. The single-layer estimate uses (3) at $p=2$. The other terms are the local divergence identity and centered kernels. The same proof at a reduced radius uses the same two estimates. In [SR40](surface40.md) this gives both the smaller-scale input and the one-row angular test at the larger scale.
* In [H37 §§1–3 through (11)](heat37.md) use only the local identities and bounds on $U_r,N$, replacing the angular and odd sum by (3)–(4). In CW40 §§1–2, SF40 §§1–4 and PL70 the remaining uses are the same time-odd test, the finite supports of the variations, and estimates just listed. The exact square of a divergence holds by conditioning outside all varied links and including the incident faces. Thus **PL70 (2) and §4, and RT70 (4) for the magnetic sources**, hold uniformly in these laws. For the latter, the proof of [RT70](rate70.md) uses no finite-circle argument until the variance of the masked current.

This transfers the local estimates only. It does not give a trace density for a Gibbs phase or compare it to a finite torus uniformly over growing supports.

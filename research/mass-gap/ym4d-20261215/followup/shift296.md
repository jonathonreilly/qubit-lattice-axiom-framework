# SG296. A bound independent of coupling in the volume exponent

30 December 2026 UTC. Exploratory Wilson argument **given the fixed eighth-moment upper of [PR176i (1)](perimeter176i.md)**, including [JP176i](paths176i.md). [Finite checks](shift296.py). Same-family review only. No empirical premise.

Use [GB296](glue296.md) for the definitions of the isotropic pure SU(2) Wilson transfer, both half weights, temporal gauge projection, Perron divisor $\lambda$, eigenfunction $\Omega$, Markov operator $P$ and row law $\pi$. Probability Haar, $H_p=\beta|1-X_p|^2/2$, $S$ the spatial action, temporal stationary limit at each finite periodic spatial side $s$, $V=s^3$, $N=3V$. Take $\beta\ge2$, $L$ the least power of two at least $\sqrt\beta$, and $s\ge128L$. One can take $s$ even throughout.

There is an **absolute** $C$ such that
$$
            \boxed{\quad 1-\rho_1\ge e^{-C V}.\quad}                 \tag{1}
$$
Here $\rho_1$ is the norm of $P$ on the full invariant complement of the constant. The factor $\beta^{1/6}$ in GB296's exponent has disappeared under the additional rectangle input and side condition. Even this bound has no positive volume limit. There is a new estimate on the field itself. Put $h=\lceil\sqrt{16L}\rceil$. For every unit $v$ in the entire band $P\ge e^{-1/h}$,
$$
 \boxed{\qquad
    \int |v(X)|^2\left(S(X)+\beta\min_g\sum_e |1-X_e^g|^2\right)d\pi(X)
       \le C V,\qquad X_{uw}^g=g_u X_{uw}g_w^{-1}.
       \qquad}                                                       \tag{2}
$$
The minimum runs over all vertex frames on the torus. The square of $v$ can depend on the field without a density cap or prescribed translation character.

## 1. Wide rectangles on this same band

Let $R$ be any coordinate rectangle on a row with sides between one and $16L$ lattice units. Write $a$ for its longer side and $D=|1-U(R)|$ for its holonomy chord. On an ordinary time period $lh$ repeat it every $h$ rows. The two unused directions in PR176i are the remaining spatial axis and the original time. Its thickening uses offsets from zero to one less than the dyadic floor of the square root of the shorter side. Thus the $l$ thickened boxes are vertex-disjoint even across the seam, and all extents satisfy the period margins for sufficiently large $l$. PR176i (1) at $p=8$ gives
$$
  \frac{\operatorname{Tr}[(D^4 P^h D^4)^l]}
       {\operatorname{Tr}(P^{lh})}
       \le [C(a/\beta)^4]^l .
$$
This trace uses the original normalized Wilson measure. The Perron ratios telescope, and $D$ acts by multiplication. Take $l$th roots and $l\to\infty$ at fixed cutoff and side. Positivity and square summability give $\|D^4 P^{h/2}\|^2\le C(a/\beta)^4$. Invert $P^{h/2}$ on the stated band at cost at most $e^{1/2}$. With $\|\cdot\|_p$ now the raw norm against $|v|^2\pi$,
$$
                         \|D\|_8\le C\sqrt{a/\beta}.                 \tag{3}
$$
This also gives $\int S |v|^2d\pi\le C V$ using elementary squares. Sparsifying time would lose a power if the inverse were taken on $P\ge1/2$. The discarded band already has loss at least $1-e^{-1/h}$.

## 2. Average the paths before taking a square

As in GB296 §2 partition each coordinate circle into intervals of $[L,2L)$ vertices. For the resulting boxes $C_i$ use the closed $L$-neighborhood $U_i$ in maximum distance and bumps $\eta_i(x)=(1-\operatorname{dist}_\infty(x,C_i)/L)_+$. Overlap and the number of boxes meeting an edge are bounded absolutely. Work in integer coordinates lifted around one $U_i$. Use a fixed root at its lower corner. Paths may leave $U_i$ by $O(L)$, all in the same embedded lifted chart.

Let $L=2^J$. Draw a uniform $q$ in $\{0,\ldots,L-1\}^3$ and put
$$
       a_j(x)=q+2^j\lfloor (x-q)/2^j\rfloor,\quad 0\le j\le J ,
$$
coordinatewise. Go from the root to $a_J(x)$, then to $a_{J-1}(x)$ and so forth down to $a_0(x)=x$. Join each consecutive pair by signed runs in coordinate order. Denote this transport by $G_q(x)$, and **average as quaternions** $F(x)=E_q G_q(x)$.

A loop with $b$ axis runs and total length $t\le16L$ has chord of eighth norm at most $C b^2\sqrt{t/\beta}$. Indeed sort the runs by coordinate using adjacent swaps without splitting or changing any run. A swap costs precisely the chord of the intervening rectangle, since left and right multiplication preserve distance. After sorting, runs on each coordinate cancel for a closed loop in the lift. More generally if the total length exceeds $16L$ but the *individual runs* are $\le16L$, the same argument uses the maximum run length in place of $t$ provided the resulting rectangles are embedded. Here every swap takes place along runs of length at most $5L$, always shorter than half a period. The whole lifted loop has zero displacement, so cancellation is exact after projection.

For neighbors $x,y=x+e_j$ use **the same shift** in the two paths. The chance that they have distinct ancestors at scale $2^k$ is exactly $2^{-k}$ since only a single residue in the changing coordinate separates them. The partitions are nested. If the first common ancestor occurs at level $k\ge1$, the common prefix cancels in the chord
$|G_q(x) X_{xy}-G_q(y)|$. The remaining loop has $O(k+1)$ runs of length $O(2^k)$. If there is no common ancestor through level $J$, keep the paths through the fixed root, with $O(J+1)$ runs of length at most $5L$. The counts and the cost from (3) are uniform for each shift. Thus
$$
 \|F(x)X_{xy}-F(y)\|_8
   \le \frac C{\sqrt\beta}\left(
       \sum_{k=1}^J 2^{1-k}(k+1)^2 2^{k/2}
                  + L^{-1}(J+1)^2\sqrt L\right)
   \le C/\sqrt\beta .                                               \tag{4}
$$
The order of operations is important. Averaging the *squared* error of one chosen path would give no summable geometric factor in this bound.

Compare each path also to the fixed direct coordinate path $G_*(x)$ from the root. By the same swaps,
$$
 \|F(x)-G_*(x)\|_8\le C(J+1)^2\sqrt{L/\beta},
 \qquad
 (|v|^2\pi)\{|F(x)|<1/2\}\le C(J+1)^{16}(L/\beta)^4\le C/\beta.
$$
The last inequality uses $L<2\sqrt\beta$ and boundedness of $(1+\log\beta)^{16}/\beta$. Normalize $F$ to unit length where $|F|\ge1/2$, using $G_*$ elsewhere. Denote the resulting frame on $U_i$ by $B_i$. Normalization there is Lipschitz with constant four. On either exceptional endpoint use the trivial chord bound two. By (4),
$$
               \int |B_i(x)X_{xy}-B_i(y)|^2 |v|^2d\pi
                         \le C/\beta                                \tag{5}
$$
for every internal edge. No union bound over volume or assumption of independence among path values is used.

## 3. One frame for every edge and the true row minorization

Take independent quaternion coefficients $Z_i$ with four standard real Gaussian components each, independent of the field. At vertex $x$ use
$$
        A_x=\sum_i\eta_i(x) Z_i B_i(x),\qquad g_x=A_x/|A_x|.
$$
Zero coefficients off each patch need no frame, and each edge meeting a positive bump is internal to the patch. Conditional on the field, $A_x$ is an isotropic Gaussian with component variance at least one. It is almost surely nonzero at every vertex. For $D=A_x X_{xy}-A_y$, its component variance is
$$
             \sigma^2=\sum_i |\eta_i(x) B_i(x) X_{xy}-\eta_i(y)B_i(y)|^2 .
$$
In fact right multiplication by a quaternion acts by a scaled orthogonal matrix. The normalized squared chord has conditional expectation bounded by
$$
      4 E_Z |D|^2 |A_x|^{-2}
       \le 4(E_Z |D|^6)^{1/3}(E_Z |A_x|^{-3})^{2/3}\le C\sigma^2 .
$$
This uses integrability of the inverse **third** moment in dimension four. Independence of $D$ and $A_x$ would generally be false. The bumps change by at most $1/L$, so (5) and bounded overlap give $\int \sigma^2 |v|^2d\pi\le C/\beta$. Sum and take the minimum over frames instead of the mean. Compactness gives the minimum and continuity in the field. This proves (2).

Let $E$ require the parenthesis in (2) to be at most $K V$. For one sufficiently large absolute $K$ it has mass at least $99/100$ under every band unit, including the constant. For $X,Y\in E$, choose minimizing gauges separately since the transfer $T$ is invariant in both entries. Restrict the temporal gauges in its integral to within chord $\beta^{-1/2}$ of one at each vertex. The spatial and crossing costs are $O(V)$ by the triangle inequality. Hence
$$
        T(X,Y)\ge e^{-C V}\beta^{-3V/2}.
$$
The terminal normalization now matters at full power. By [GB296 §3](glue296.md), $\lambda\ge(c\beta^{-3/2})^N$ and $\int T(X,Y)dY\le(C\beta^{-3/2})^N$. Also
$$
           \sup_{X,Y}T(X,Y)\le(C\beta^{-3/2})^{V-1}.
$$
Indeed retain just the crossing terms on a vertex spanning tree and integrate the independent leaf gauges in succession. It follows from $\lambda\Omega=T\Omega$, $\|\Omega\|_2=1$ that
$$
        \lambda\Omega(X)^2
        \le\lambda^{-1}\int T(X,Y)^2 dY
        \le e^{C V}\beta^{-3(V-1)/2}.
$$
Thus on $E^2$
$$
             \frac{P(X,dY)}{\pi(dY)}
               =\frac{T(X,Y)}{\lambda\Omega(X)\Omega(Y)}
               \ge e^{-C V}\beta^{-3/2}\ge e^{-C' V}.               \tag{6}
$$
Using just $T\le1$ in the numerator estimate for $\Omega^2$ would leave a growing $\log\beta$ per site. The single remaining power is absorbed since $s\ge128L$. The centered band Dirichlet argument of GB296 §3 on $E^2$ now gives (1) for one step. Off the band $1-e^{-1/h}$ also dominates $e^{-C V}$ on the stated sizes. Orthogonal spectral splitting completes the proof, with no assumption on degeneracies, spatial momenta or overlaps.

## 4. What this changes and why the minorization must change

The one-step result controls every normalized survivor $u=P^w f/\|P^w f\|$ whenever $f$ is centered, the denominator is positive and $w\ge0$ is integral. At any further integer lag $M$,
$$
                 1-\|P^M u\|^2\ge 1-(1-e^{-C V})^{2M}.
$$
In [KS292 §§2–4](slabs292.md) this allows the fixed filter $J=1$ at all these couplings with a sufficiently large absolute $A$. The two open slabs then have widths **two and three**. Indeed the high-space leakage there is $\zeta=4e^{-A(N+\log\beta)/2}$. With $g_*=e^{-CV}$ and $r_A=\lceil e^{A(N+\log\beta)/16}\rceil$, both $12\zeta/g_*^2$ and $8r_A\zeta/g_*$ are below $e^{-2(N+\log\beta)}$ for large enough $A$. The remaining trace tails and lower-space errors are unchanged. This conclusion uses KS292 (3), its true centered input, and its own top normalization. It preserves relative losses at all durations and absolute heat error $\le e^{-(N+\log\beta)}$, including the [GA30.5](activation30.md#limits-and-discrimination) period. Exact slab integrals and exponentially many columns can still be required. No bound on the resulting heat is inferred.

There is a quantitative obstruction to improving (6) by insisting on a product lower on a fixed large set. Take $V$ independent reversible fair signs with a single-site conditional return kernel of density $1+rxy$ against the fair law, $0<r<1$. The nonconstant norm is exactly $r$ for every $V$, by tensor products. Yet if the full transition dominates $\delta\pi(dY)$ on $E^2$ with $\pi(E)\ge p>0$, integrating its square-root density gives
$$
              \sqrt\delta\,p^2\le
                 \left(\frac{\sqrt{1+r}+\sqrt{1-r}}2\right)^V .
$$
For fixed $r$ even this uniformly gapped model pays an exponential volume cost. At $r=e^{-1/m}$ the obstruction persists at a fixed physical interval $M/m\to A_*>0$ by replacing $r$ with $r^M$. Tensoring also with one sign at $r'=1-e^{-V}$ gives a collapsing edge compatible with (1), at every prior wait. The free Bose field of GA30.5 fails its heat upper and still has first mode ratio $e^{-2\pi/s}$ compatible with (1). A literal static bit contradicts the finite bound but a near-static limit does not.

**Decision.** Retire common product minorization as a route to a volume-uniform result. Keep (2) as a restriction on every slow unit. Test joins that keep the microscopic correlations on the two sides, for example by randomizing the matching of only the long-scale parts of the frames in (4). Check first for a return lower on the same gapped signs at fixed physical lag and for failure on $r'$ as $s/m\to\infty$. In the intended order of limits, space first at fixed cutoff and then $\beta\asymp\log m$ with $m$ inverse spacing, (1) still gives zero as a guaranteed physical loss. A nontrivial total interacting match, simple limiting vacuum and strictly positive physical edge on that whole complement are open.

The Python checks exercise finite shifted lattices, noncommuting word interchanges, and the scale, normalization and slow-sign arithmetic. They do not check the estimates analytically. The proof uses the fixed-moment periodic comparison, specifically the inward averaging and common-offset coupling of PR176i §§2–4, and not a uniform estimate with arbitrary pins. The full chain of that input remains to be independently audited. A separate same-family reading checked the band inverse, the ordering of the path average, the inverse third Gaussian moment and the final tree count conditional on that input. See [the source and tensor tests](sources296.md).

# A polynomial restriction on the Wilson neutral threshold

OpenAI Codex lead with the adversarial and local witness workers, 15 December 2026. A weak-field estimate for the **pure**, isotropic four-dimensional Wilson $SU(2)$ model. We use a local Ward identity and the cube identity in one common frame. The long-distance observable is bounded and gauge invariant. This gives a dynamical upper bound on the seed coupling and a nonzero signal on a finer scale. It leaves a large mismatch of scales.

## Statement and order of limits

For some absolute $C$, all sufficiently large $n$, and **any** coupling passing (J9.1) of [joint9](joint9.md) at size $n$,
$$
                            \beta\le C n^6(\log n)^2.                  \tag{W10.1}
$$
In particular this applies to [the first crossings](tube10.md). It uses (J9.2) and does not assert that the crossing diverges. The underlying weak-field assertion needs no seed. Let $m\to\infty$ through powers of two, $\beta\ge C_0 m^6(\log m)^2$ with a sufficiently large absolute $C_0$. In sufficiently large even periodic cubes there exist two real, unit-bounded gauge-invariant observables in boxes of side $O(m)$ separated in time by at least $m$, with connected correlation bounded below by an absolute positive constant. The boxes and observables below are specified before taking the large volume. It suffices to send the torus side $L$ to infinity first at each fixed $m,\beta$. In fact the estimates work for all sufficiently large even $L$ depending on $m,\beta$.

## A moment bound and a common frame

Use coordinates $0,1,2,3$ starting with time. Write $H=\sum_p(1-\operatorname{Re}U_p)$ and $V=L^4$, probability Haar. We need only
$$
                 \mathbb E |1-U_p|^2\le C/\beta                    \tag{W10.2}
$$
for $\beta\ge2$ and sufficiently large $L$ at fixed $\beta$. Indeed (T10.2) of tube10 gives $\log Z(\beta)\ge-(9/2)V\log\beta-CV$. For the reverse bound at $\beta/2$ keep only temporal faces between consecutive layers in a cut-open time interval, dropping all spatial faces and the closing faces. Given temporal links, successively integrating spatial layers from the end costs $c_{\beta/2}^{3L^3(L-1)}$ as an upper bound on $Z(\beta/2)$. Use (T10.1) and convexity to get $\beta\mathbb E H\le2(\log Z(\beta/2)-\log Z(\beta))\le C V+C L^3\log\beta$. Translation and axis symmetry prove (W10.2) once $L\ge\log\beta$. No conditional plaquette estimate is being used.

Take an embedded box of radius $4R$ in lattice units, with $R\gg m$ and $L>20R$. From the origin use paths to site $x$ first in coordinate zero and then in spatial order, with signed steps, and let $G_x$ be their ordered link products. Write
$$
 V_e=G_x U_e G_{x+\hat j}^{-1},\qquad
 F_{ij}(x)=\sqrt\beta\,\operatorname{Im}(G_x U_{ij}(x)G_x^{-1})
$$
for a positive edge $e=(x,j)$ and the oriented plaquette starting at $x$ in directions $i<j$. These are fields in a common color frame. Throughout, $\|V_e-1\|_{L^2}\le CR/\sqrt\beta$ because the appended step moves into coordinate order by at most $CR$ elementary swaps, each costing one conjugated face defect in norm, followed by cancellations. Also $\|F_{ij}\|_{L^2}\le C$.

Use forward cubical coboundary $d$ on ordered forms and counting adjoint $d^*$. Thus on a 1-form $(dh)_{ij}(x)=\nabla_i h_j(x)-\nabla_j h_i(x)$ with forward differences. All estimates below use only interior cells with a margin of at least three. The cube identity gives
$$
                 \mathbb E|(dF)_c|\le CR/\sqrt\beta .             \tag{W10.3}
$$
For detail, compare the two ways to reverse three ordered steps by three adjacent interchanges each. The ratio of a path before and after a swap is the corresponding face transported by the common prefix. The products of these three ratios on each side are equal by telescoping. The six faces occur with the boundary signs after subtraction, up to global sign. Replacing a product by one plus the sum of its deviations costs in expectation at most $C/\beta$ by telescoping and (W10.2). Transporting a face from the next vertex costs at most $2|1-V_e||1-U_p|$ in this frame, of mean at most $CR/\beta$. Take imaginary parts and multiply by $\sqrt\beta$.

## Integration by parts for bounded Fourier probes

Use a compactly supported real three-color 2-form $f$, let $X=\langle f,F\rangle$, and $Y=\exp(isX)$, $0\le s\le1$. The form will be a fixed linear combination of two packets of scale $m$. For a real three-color 1-form $h$ supported in the interior,
$$
 \left|\mathbb E[Y\langle h,d^*F\rangle]
           -is\langle dh,f\rangle\mathbb E Y\right|
 \le {C\over\sqrt\beta}\left(
       R\|h\|_1+R\|h\|_\infty\|f\|_1\right).                     \tag{W10.4}
$$
Constants here and below can depend on fixed packet profiles. Here is the differentiation including the frame dependence. Let $D_h$ be a sum of constant-color derivatives by left multiplication with link-dependent coefficients, changing each $U_e$ infinitesimally by
$G_x^{-1} h_e G_x U_e$ with imaginary quaternion $h_e$. These coefficients depend on the links. The Haar divergence is bounded in absolute value by $C\|h\|_1$, since a path uses a given edge at most once and differentiating its unit product in an orthonormal color direction costs at most one. Haar invariance for constant directions therefore gives
$$
          \sqrt\beta\,\mathbb E[Y D_h H]
              =\beta^{-1/2}\mathbb E[D_hY+Y\operatorname{div}D_h].
$$
In a face derivative of $H$, move the varied generator to the start of the holonomy by the preceding face links (including the inverse edge for a reverse occurrence). Its contribution is the oriented scalar product with the imaginary part of that face. In the common frame the transported generator differs from $\pm h_e$ by at most $2|h_e|\sum |1-V_{e'}|$ over at most four steps. Cauchy–Schwarz with (W10.2) bounds the mean error in $\sqrt\beta D_h H-\langle dh,F\rangle$ by $CR\|h\|_1/\sqrt\beta$.

In $\beta^{-1/2}D_h F$ the insertion in the face itself differs from $(dh)_p$ in mean norm by at most $CR\|h\|_\infty/\sqrt\beta$ per face, by the same transport estimate and the error from replacing the final holonomy by identity. Differentiating the two outer path factors adds a commutator bounded by $CR\|h\|_\infty |1-U_p|$, since the path has length $O(R)$. Multiplication by $f$ and summation proves (W10.4). No derivative bound on a gauge-fixed density was assumed.

## Compactly supported tests of the lattice Maxwell projection

Fix integer $k\ge1$ and a smooth bump $\varphi(x)=a(x_0)b(\mathbf x)$ supported inside the unit box about zero with nonnegative real factors of positive integral. Each packet has just component $12$, times a constant color vector, with scalar coefficient
$$
       m^{k-2}\nabla_3^k[\varphi(x/m)] .
$$
Use one at zero and one translated in time by $8m$, and take their sum for $f$. We have $\|f\|_\infty\le C m^{-2}$, $\|f\|_1\le C m^2$. All lattice inverses in this paragraph are on $\mathbb Z^4$. The componentwise positive Laplacian is $\Delta=dd^*+d^*d$, with symbol $\omega(p)=\sum_j|e^{ip_j}-1|^2$. Put $G=\Delta^{-1}$ as the Fourier multiplier $1/\omega$, $h_0=d^*G f$, $l_0=dG f$. Then $f=dh_0+d^*l_0$, and $P=d d^* G$ is the orthogonal projection onto the closure of exact forms by its symbol.

The Green kernel with any $j$ forward or backward differences is bounded by $C_j(1+|x|)^{-2-j}$. Indeed cut the Fourier symbol smoothly into a piece off zero and dyadic annuli of radii $r\le1$. On each annulus the differentiated kernel symbol has derivatives of order $b$ bounded by $C_{j,b}r^{j-2-b}$ by scaling. Integrate by parts in a largest coordinate to bound that piece by $C_{j,N} r^{j+2}(1+r|x|)^{-N}$. Sum with $N>j+2$. Consequently inside $|x|\le 20m$ both potentials are bounded by $C/m$ by summing the first difference against the packet supremum. Outside, move the $k$ differences to the kernel to bound them by $C m^{k+2}|x|^{-3-k}$ (take $m$ sufficiently large for fixed $k$).

Take $k\ge2$. Multiply both potentials by a scalar smooth cutoff equal to one through radius $R$, zero past $2R$, of first differences $O(1/R)$, giving $h,l$. Thus
$$
 \|h\|_1+\|l\|_1\le Cm^3,\quad \|h\|_\infty\le C/m,\quad
 \|f-dh-d^*l\|_1\le C m^2(m/R)^k,\quad
 \langle dh,f\rangle=\langle Pf,f\rangle .
$$
The third estimate uses cancellation of the common cutoff times $f$ outside the packet support. Only first differences of the cutoff on the annulus remain. Use (W10.2) to bound the pairing of the error against $F$ in mean absolute value. Use (W10.3) for $\langle l,dF\rangle$ and (W10.4) for the rest. Writing $\Psi(s)=\mathbb E e^{isX}$, $v=\langle Pf,f\rangle$, we obtain
$$
 \left|\Psi'(s)+sv\Psi(s)\right|
 \le C\left[m^3 R/\sqrt\beta + m^2(m/R)^k\right].                 \tag{W10.5}
$$
The integrating factor gives the same bound for $|\Psi(1)-e^{-v/2}|$.

## Rectangles and a hierarchy of common paths

For sufficiently large $\beta$ a rectangular loop of sides $a,b<L/2$ satisfies
$$
 W(a,b)=\mathbb E\operatorname{Re}U_{\rm rect}
         \ \ge W(1,1)^{ab}\ge 1-Cab/\beta .                       \tag{W10.6}
$$
Here are details of positivity for **both parities**. With the first side spatial use the raw time transfer $T$ along the second side. Tensor the slice space with the matrix space of the two end colors, with normalized Hilbert–Schmidt inner product. The crossing with static temporal lines at the two endpoints acts by the ungauged positive convolution tensored with identity on colors, composed with the Haar projector for
$$
                   f(U)\mapsto g_x f(g^{-1}\cdot U)g_y^{-1}
$$
where $x,y$ are the spatial endpoints and $(g\cdot U)_{xy}=g_x U_{xy}g_y^{-1}$ for links. The projector commutes with convolution and the two spatial half weights by their gauge invariance. Thus the colored transfer $T_c$ is positive. Let $B$ multiply a scalar function by the ordered spatial path matrix from $x$ to $y$, an isometry. Gluing gives
$$
         W(a,b)=\operatorname{Tr}(T^{L-b} B^* T_c^b B)/\operatorname{Tr}T^L.
$$
Indeed changing variables in the gauge projection gives a crossing kernel comparing $U$ to $g\cdot U'$ and insertion $g_x f(U')g_y^{-1}$. The gauge matrices multiply along the two temporal lines and the matrix inner product closes with the inverse bottom path. In spectral bases the trace is a sum with coefficients $|B_{ij}|^2$ times the indicated powers. It is log convex in integer $b$ by Cauchy–Schwarz, including at zero where the ratio is one. Hence $W(a,b)\ge W(a,1)^b$ when the latter base is positive. First apply this to width one and use axis exchange to ensure positivity at all widths, then (W10.2).

We now **change** the paths defining the fields and the test. Fix $k=3$, $R=m^2$ with $m$ dyadic, $L>64R$ even. Partition a box of lattice sites of side $16R$ by successive bisection in all axes down to singleton sites. Its lower corner in each coordinate is $-4R-2m-4m q$ with independent uniform integers $0\le q<R/m$. The box contains the support of the potentials with ample margin. Each packet lies strictly within a side-$4m$ cell with its center at the packet center, including the shifted faces and their links. From the outer lower corner to each site use a path from the parent lower corner to the child's, always taking coordinates in increasing order within a generation. These paths have length at most $64R$ and use each link at most once. Use one common grid for both packets and all Ward tests.

For neighboring sites, let $s$ be the smallest common cell side. Cancel the common prefix in their paths. The residual loop consists of the two tails and a single step. At each lower generation each tail uses at most four straight segments of length half the parent side. The sum of square roots of all segment lengths is at most $C\sqrt s$. Sort the segments by axis by adjacent interchanges, then concatenate collinear segments and cancel. Each perpendicular exchange changes the product by a conjugated rectangular loop with sides the two lengths. The reordered paths can be drawn in the lattice cover, projecting back to the torus. By (W10.6) the $L^2$ cost of an exchange is at most $C\sqrt{ab/\beta}$. Each original pair crosses at most once. Thus at fixed grid
$$
                       \|1-V_e\|_2\le Cs/\sqrt\beta .
$$
Any fixed neighboring edge crosses a child-cell seam of spacing $s/2$ when its smallest common side is $s$. For $s\le 8m$ such seam edges number at most $C r^4/s$ in a box of radius $r\ge m$, by counting perpendicular coordinate lines. For $s>8m$ they must be on the fixed $4m$ seams, of which there are at most $C r^4/m$ edges. Each has probability at most $C m/s$ to be on the coarser seam since the random shift runs over $R/m$ consecutive multiples of $4m$ and $s\le16R$. Therefore
$$
     \mathbb E_{\rm grid}\sum_{|e|\le r}\|1-V_e\|_2
                 \le C r^4\log(2R)/\sqrt\beta,\qquad r\ge m .      \tag{W10.7}
$$
Here $|e|$ uses the starting point in the patch, with the sum restricted to edges in the outer box. This averages norms after integrating the Wilson field. Squaring before grid averaging could lose the gain.

Repeat the proof of (W10.5) at each grid. In (W10.3) and the action derivative term of (W10.4), the local errors are bounded by $C/\sqrt\beta$ plus $C$ times the sum of $\|1-V_e\|_2$ within a fixed number of steps of the cell. This follows from the same Cauchy–Schwarz products with (W10.2), with no requirement that individual paths are typically near identity. Multiply these local costs by the absolute entries of $l,h$ respectively. In the inner radius $20m$ use their $C/m$ bound. In shells of dyadically increasing radius $r\ge20m$ use $C m^{k+2}r^{-3-k}$ times (W10.7) at twice the radius. The sum costs $C m^3\log(2R)/\sqrt\beta$. In the differentiated packet term the original crude bound still holds since every path length is $O(R)$ and $\|1-V_e\|_2\le CR/\sqrt\beta$. It costs $C R\|h\|_\infty\|f\|_1/\sqrt\beta\le C m^3/\sqrt\beta$. The divergence estimate is unchanged. With $\Psi$ now depending on the grid and $v$ unchanged,
$$
        \mathbb E_{\rm grid}|\Psi(1)-e^{-v/2}|
          \le C\left[m^3\log m/\sqrt\beta+1/m\right].             \tag{W10.8}
$$

## The signal survives independent color averaging

Let $X_1,X_2$ be the vector packets (before contracting their colors). Denote the common diagonal and the cross term of the **scalar** projected quadratic form by $v_m,c_m$. For unit colors $q_1,q_2$ the exponent $v/2$ for their sum is $v_m+c_m q_1\cdot q_2$. The scalar multiplier is
$$
              \frac{|e^{ip_1}-1|^2+|e^{ip_2}-1|^2}{\omega(p)} .
$$
At momenta $p=\xi/m$ it tends almost everywhere to $(\xi_1^2+\xi_2^2)/|\xi|^2$. The unnormalized Fourier transform of the first scalar packet there divided by $m^2$ tends to $(i\xi_3)^k\widehat\varphi(\xi)$ by Riemann sums, with negative exponent in the transform. On $[-\pi m,\pi m]^4$ it is bounded by $C_N(1+|\xi|)^{-N}$ for each fixed $N$, by summation by parts in a largest coordinate (each further lattice difference gains $m^{-1}$ in the scaled bump). Thus $v_m\to v_\infty<\infty$ and $c_m\to c_\infty$ by dominated convergence, including the shift factor. Integrating first in the time frequency gives
$$
 c_\infty=\int_{\mathbb R^3}
 |\widehat b(p)|^2 p_3^{2k}(p_1^2+p_2^2)
 \frac{e^{-8|p|}}{2|p|}
 \left(\int a(t)e^{|p|t}dt\right)
 \left(\int a(t)e^{-|p|t}dt\right)\frac{d^3p}{(2\pi)^3}>0.
$$
This uses the Fourier transform of the one-dimensional exponential kernel, verified by integrating on the two half-lines. The time supports are separated and $\widehat b$ is nonzero near zero.

Use $B_j=\sin(|X_j|)/|X_j|$ with value one at zero. These observables are genuinely local. Paths of each packet share the prefix up to its side-$4m$ cell. The prefix conjugates every term together and drops out of the norm. The remaining subpaths lie inside that cell and are identical for every grid choice. Thus the gauge-invariant observables are independent of the grid, even though their colored representatives need not be. Both marks are gauge invariant by common conjugation at their roots. Each fits in a bounded multiple of $m$ in all directions, with free time gap at least $m$.

Each $B_j$ is the average of $e^{i q\cdot X_j}$ over an independent uniform unit vector in three dimensions. Averaging (W10.8) on the same Wilson field, the covariance differs by at most $3C(m^3\log m/\sqrt\beta+1/m)$ from
$$
                 e^{-v_m}\left(\frac{\sinh c_m}{c_m}-1\right).
$$
Indeed the dot product of two independent such directions is uniform on $[-1,1]$. The displayed limit is strictly positive, say $D$. Fix the profiles once, then take $C_0$ large enough and $m$ large so the actual covariance is at least $D/2$ for $\beta\ge C_0m^6(\log m)^2$. This proves the weak-field assertion. In particular the estimate supplies a bounded positive-time signal at lengths of order $(\beta/(\log\beta)^2)^{1/6}$ in lattice units for large coupling. It says nothing about survival at exponentially larger lengths.

## Contradicting a seed that is too short

Given a seed, (L9.1) and (L9.2) of [local9](local9.md) bound this same periodic covariance in absolute value by $e^{-m/n}+O(\sqrt{(m+n)/L})$. Fix an integer $A$ with $e^{-A}<D/4$, take the first power of two $m\ge An$, and let even $L$ grow at this fixed coupling and these fixed sizes. The two estimates contradict one another for $\beta\ge C_0 (2A)^6 n^6(\log(2An))^2$. There is no exchange of a fixed-volume small-field expansion with the infinite-volume limit. This proves (W10.1).

If along a subsequence of seeds $\beta/[n^6(\log n)^2]\ge b_0>0$, take the largest power of two $m\le c n$ with $0<c<1$ and $C_0 c^6<b_0$ and $L$ even sufficiently large there. The two packets, translated to opposite sides of a time plane with a fixed positive physical buffer, then give a nonzero centered reflected norm in the sense of local9 by Cauchy–Schwarz. This is conditional. For logarithmic coupling even a growing signal at scale $(\beta/(\log\beta)^2)^{1/6}$ can collapse to physical time zero in units $1/n$. A matched witness and identification with the intended theory are still open. The polynomial exponent is a bound from absolute errors, with no optimality assertion.

## Method checks and sources

[Finite diagnostics](ward10.py) check the two noncommuting cube products, discrete form projection, grid counts and a periodic time kernel. The exact massless comparison is with three independent colors of the Gaussian exact-form field with covariance $P$. For this model the joint characteristic identity has zero error, and the same sinc signals survive after a fixed rescaling of the boxes to any length. In contrast a massive multiplier replacing the denominator $\omega$ by $\omega+\mu^2$ for fixed $\mu>0$ vanishes in the scaled packets by the same dominated convergence proof, so this diagnostic does distinguish the two. The Wilson conclusion is confined to the stated regime.

We reused [the OpenAI source record](reading-openai.md) and revisited the original pinned texts. The Euclidean prices theorem (intro.tex 12–118) values a shared alphabet by width times log size. The abelian Gaussian cut formula (Arithmetic tensor geometry 6991–7084) averages over cuts, while the two-error minor proof (432–520) separately counts loss of surviving directions and divisibility. The adelic theorem (368–459) charges weighted local losses against height. The simultaneous argument (683–780) extracts compatible laws under restrictions with the original place weights. In the Dedekind text (444–512, 2170–2220, 5813–5876) the extra digit must retain variation after auxiliary residues are fixed and the mask has its own pressure cost. Here (W10.7) uses a **single compatible family of cuts** fixed through all levels of each grid. An offset constrained to keep the two probes local is still random on coarser levels. Fixing its higher bits as well can concentrate the cost of a large seam. For $h$ repetitions on one grid the expected sum of the path bounds is $h$ times the one-copy cost. Raising one grid's success probability to a power would require independent draws. No adelic height, divisibility or arithmetic tensor price has been assigned to the Wilson measure.

Separately, we revisited [Alpöge's November outline](https://alpo.ge/remark.pdf), especially p. 4 items 8–10, 12, 14–16 on iterating theta lifts, multiplicity, the common period and extra averaging. In the Wilson calculation the two color averages act on the **same** field before any product-law comparison. Independent field samples would remove the cross term. Reusing one color in both factors would give $e^{-v_m-c_m}$ instead of $e^{-v_m}\sinh(c_m)/c_m$, and would not remove the two local frames independently. There is no theta-lift identity assumed here.

For the distinct December Alpöge–Anonymous–Claude release we used the unofficial [mirror and pins recorded earlier](reading-alpoge.md), M40988 w155627/w873176, M29208 w238839 and w536640, M71675 w937835, M62381 w525077, M98999 w979540 and M13249 w442776. We followed through M58923 w085564 this time. That reduction chooses a Galois extension via w723916, then calls w645951 and w188393. It still depends on the preceding weighted prime-set estimate for every stated Galois field and exponent. We have not verified those hypotheses or the mirror against the source archive. No zeta result enters the estimates.

Search on 15 December 2026 covered open repository PRs on Wilson thresholds and Gaussian free fields, the branch seed and moment estimates, and literature on weak-coupling gauge scaling. Related searches surfaced [Sourav Chatterjee's Yang–Mills–Higgs scaling paper](https://arxiv.org/abs/2401.10507) and the [Bhattacharjee, Bhattacharya, Lockwood and Romanov manuscript](https://hexagonmath.org/pdf/2610.00341v6) on a one-cube criterion. We read their abstracts for scope, without importing assertions from either. No claim of priority. Next test the loss in (W10.7) and the subsequent summation against the *signed* Ward errors. The polynomial length is much shorter than the required scale if the coupling grows logarithmically.

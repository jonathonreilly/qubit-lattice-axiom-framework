# CA199. Undifferenced Wilson arrays from at most eight homogeneous spatial sums

26 December 2026 UTC. Working argument on the ordinary stationary cylinder of [BI198](band198.md), with no angular restriction, arbitrary $\beta>0$, probability Haar, both spatial half weights and the actual Perron normalization. Sections 1–3 only need the ordinary positive transfers, reflections, translations and the row Markov property. Section 4 uses BI198 for one local mark at logarithmic running. No interacting match is assumed.

## 1. A finite-cutoff comparison

Use even spatial side $s$, integer resolution $b\ge1$ and a side $b\le L\le s$ in sites. Fix $C$ and take $s/b$ sufficiently large depending only on $C$. Work with all centered physical marks $h$ of finite raw second norm in a common future slab $[0,d]$, spatially within radius $Cb$ of the origin. Take any common finite linear combination $A$ of time shifts, including the identity. Let
$$
 B(A)=\sup\left\|\sum_z \tau_z A h_z\right\|_{\rm raw}^2,
 \qquad \sum_z\|h_z\|_{\rm raw}^2\le1 .
$$
The centers range over any subset of an $L$-cube with pairwise periodic maximum distance at least $b$. The $h_z$ may all differ. This budget includes arbitrary second-norm coefficients and marks of unit raw second norm. For $J\subset\{1,2,3\}$ put
$$
 D_J=\prod_{i\in J}\frac{1}{\sqrt{b L}}\sum_{r=0}^{L-1}\tau_{r e_i},
 \qquad Q(A)=\max_J\ \sup_h\|D_J A h\|_{\rm raw}^2 .
$$
Here $\|h\|_{\rm raw}\le1$, and $h$ need only be tested **even under the spatial reflections in $J$** about the origin. No symmetry is required in the other axes. At $L=s$, $D_J=(s/b)^{|J|/2}1_{\{p_i=0,\ i\in J\}}$ exactly. For $L<s$ these are rectangular averages inside the prescribed region. Then
$$
                 c_C Q(A)\le B(A)\le C_C Q(A).                    \tag{1}
$$
If every individual mark is odd in some common set of axes, retain that restriction throughout and omit the $J$ meeting those axes. In particular, with three spatial odd parities only the single-mark test remains. The result applies to any common spatial-reflection-stable linear subspace of the indicated marks, with all suprema restricted accordingly.

For the lower bound, color each of the $|J|$ coordinate lists into at most $2b$ sets of mutual cyclic distance at least $b$, by greedy coloring. Apply the array estimate separately on the product colors and Cauchy across them. The squared coefficient sum before coloring is $b^{-|J|}$. This also works with any common extra linear map on the output, such as prediction and spectral projection.

### One axial calculation

Take a mark $u$ within a spatial slab of integral half-width $w=\lceil Cb\rceil+1$ about zero, with arbitrary finite transverse and temporal extent. Write $U$ for the axial unit translation. On either fixed parity space the form $K(t)[u,v]=\langle u,U^t v\rangle_{\rm raw}$ is Hermitian. For $2w\le t\le s-2w$ its sign in quadratic form is the reflection parity, and $|K(t)[u,u]|$ decreases up to $s/2$.

Indeed first use bounded marks on an ordinary finite time circle. Read in the spatial direction, with normalized transfer $T$ and real eigenbasis. Slab reversal makes the marked kernel $B$ symmetric or skew under transpose, including for complex marks. Thus the quadratic form is
$$
  \frac{\pm1}{\operatorname{Tr}T^s}
  \sum_{i,j}|B_{ij}|^2\lambda_i^{t-2w}\lambda_j^{s-t-2w}.
$$
The paired terms $ij,ji$ are symmetric and convex in the integer separation, including zero eigenvalues with $0^0=1$. This proves the assertions, with the same normalization for all separations. Take infinite time at fixed spatial cutoff and then truncate away the raw tails, preserving parity. This is the sign mechanism behind [Aguado and Seiler, equations (13)–(16) and §3](https://arxiv.org/pdf/hep-lat/0503015), who compare the contact and noncontact terms of topological susceptibility. Here the sign is only used for disjoint axial slabs. No pointwise sign at arbitrary spatial displacement is required.

Let $D=2w+2$. For grid centers $jD$ in an interval of span at most $\min(L,s/2)$, write $K_+(t)=\pm K(t)$ on the corresponding parity space. Then
$$
 \sum_{1\le lD\le\min(L,s/2)} K_+(lD)[u,u]
 \le C_C\left(\|u\|^2+
             1_{\rm even}\|D_{\{i\}} u\|^2\right) .               \tag{2}
$$
To see this, keep the first summand by Cauchy. Up to $lD\le L/2$, bound each later summand by the mean over the previous $D$ integer offsets ending at $lD$. By monotonicity the remaining terms cost at most the same sum plus a first term. In
$$
 L^{-1}\Big\|\sum_{r=0}^{L-1}U^r u\Big\|^2
   =\|u\|^2+2\sum_{t=1}^{L-1}(1-t/L)\operatorname{Re}K(t)[u,u],
$$
the two contact regions $t<2w$ or $s-t<2w$ cost $O_C(b)\|u\|^2$, and the weights before $L/2$ are at least $1/2$. For odd parity use nonnegativity of the left side. For even parity keep that side. Divide by $D\asymp_C b$ to get (2).

For heterogeneous marks $u_j$ of one parity use
$2|K(t)[u_j,u_k]|\le K_+(t)[u_j,u_j]+K_+(t)[u_k,u_k]$
at disjoint offsets. Therefore the squared norm of their grid sum is bounded by the sum of the right sides of (2) times a constant, including the diagonal. For arbitrary marks split into the two parities first.

### Removing the grid restriction

Induct on the number of free spatial axes. In one axis partition the centers into consecutive cells $[jD,(j+1)D)$, using a shortened final cell if necessary, with the origin at the beginning of the chosen interval of length $L$. Split the grid into at most three arcs of span at most $s/2$. In each cell project centers onto the other axes. Boundedly many colors restore $b$-separation there, since splitting the cell into pieces of length at most $b$ suffices. With no free axis the assertion is the single-mark bound.

For one arc write its sum as $\sum_j U^{jD}F_j$, where
$$
 F_j=\sum_{z\ {\rm in}\ j} U^{a_z}\tau_{z_\perp} A h_z,
 \quad C_j=\sum_{z\ {\rm in}\ j}\tau_{z_\perp} A h_z,
 \quad F_j-C_j=(U-1)G_j,
 \quad G_j=\sum_{r=0}^{D-1} U^r\!
                 \sum_{\substack{z\ {\rm in}\ j\\a_z>r}}\tau_{z_\perp} A h_z .
$$
Here $0\le a_z<D$ is the offset. Put $e_j^2=\sum_{z\ {\rm in}\ j}\|h_z\|^2$. Apply the grid bound to $C_j$, splitting its marks into parity components in this axis. The induction hypothesis on the other axes bounds the squared norm of each component by $C_C Q(A)e_j^2$. For the additional even term use the same induction with the extra map $D_{\{i\}}$ on the even marks. The new homogeneous tests are exactly among those in $Q(A)$. This induction is valid with any previously accumulated $D$-maps, which commute with all operations in the remaining axes and do not enlarge those supports. The same reasoning allows common parity restrictions on the input.

Also $\|F_j\|+\|C_j\|+D^{-1}\|G_j\|\le C_C\sqrt{Q(A)}e_j$. For $F_j$ include $U^{a_z}$ on each input in the induction on the other axes. This only translates the tested norms in the finished axis. More explicitly the inductive single-mark bound is uniform for each input separately, including any of these translations or sublists. For $G_j$ use the triangle inequality over $r$.

For the sum of the remainders use these raw estimates directly at $|j-k|\le 10$. Farther apart $G_j,G_k$ fit in slabs of width $2w+D$ with both gaps $u,v$ at least $c|j-k|D$. One difference on either side gives
$$
 |\langle (U-1)G_j,U^{(k-j)D}(U-1)G_k\rangle|
             \le C(|j-k|D)^{-2}\|G_j\|\|G_k\| .                    \tag{3}
$$
Indeed in the two-gap trace of [round 198 §1](sources198.md) the absolute weight is $\lambda^{u-1}\mu^{v-1}(\lambda-\mu)^2$. On $\lambda\le\mu$ and $\mu>0$ factor out $\mu^{u+v}$ and use $x^{u-1}(1-x)^2\le C u^{-2}x^{\lfloor u/2\rfloor}$ with $x=\lambda/\mu$. Restore powers $\lambda^{\lfloor u/2\rfloor}\mu^{u+v-\lfloor u/2\rfloor}$. Exchange the roles on the other half, with zero pair giving zero. Cauchy over marked entries on each part gives the raw norms by reflected returns on the original circle. Take the same limits as before. Summing (3) uses only $\sum_{l\ge1} l^{-2}<\infty$. Combining the arcs proves (1). The differences here estimate only the displacement error. They never act on the array being tested.

## 2. The zero-frequency tests for a vacuum

Let $M$ be physical inverse spacing, $b/M\to0$, $s/M\to\infty$, $d\asymp b$ a positive integer. Write $P_E=1_{[0,E]}(-M\log R)$, excluding the zero eigenvalue of $R$. Let $B_E,Q_E$ use the two definitions in §1 with $A$ replaced by $P_E H$, where $H$ is prediction at the initial row. Use the full class or a subspace stable also under time reversal $\Theta$ in the common slab. The lower comparison gives $Q_E\le C B_E$. For fixed physical $T>0$ let $N=\lceil MT/d\rceil$ and $A_N=N^{-1}\sum_{j=0}^{N-1}\tau_{jd e_0}$. For fixed $\delta,E>0$ and sufficiently large cutoff,
$$
 B_E\le C_C e^{2ET} Q(A_N)
 \le C'_C e^{2ET}\big[ Q_\delta+
                 (1/N+1/(T\delta))Q(1)\big].                    \tag{4}
$$
Indeed $H A_N=N^{-1}\sum_{j=0}^{N-1}R^{jd}H$ with multiplier at least $e^{-ET}$ on the band. Apply contraction of prediction and (1). For $f=D_J h$ the disjoint raw lag is
$$
 \langle f,\tau_{kd e_0} f\rangle
       =\langle H_{\Theta f},R^{(k-1)d}H_f\rangle,\quad k\ge1.
$$
On the band up to $\delta$ the absolute value costs at most $Q_\delta$, including both orientations. Above it the geometric tail costs at most $Q(1)e^{-(k-1)d\delta/M}$. Sum with the triangular weights of the average, including the raw diagonal at cost $Q(1)/N$.

In particular under the explicit normalization hypothesis $\sup_M Q(1)<\infty$,
$$
 \lim_{E\downarrow0}\limsup_M B_E=0
   \quad\Longleftrightarrow\quad
 \lim_{\delta\downarrow0}\limsup_M Q_\delta=0 .                    \tag{5}
$$
Take $E=1/T$, send the cutoff to infinity first, then $T\to\infty$, then $\delta\downarrow0$. With the same normalization, vanishing for **every fixed** $E$ on the left is equivalent to vanishing for every fixed $\delta$ on the right by $T=1$ and $\delta\to\infty$ last. This second assertion concerns loss of all finite-energy matching. Neither assertion tests a positive edge at one chosen threshold. The hypotheses on $Q(1)$ and $Q_\delta$ have not been obtained for unrestricted scalar marks.

For (5) the corresponding centered returns after any diverging physical waits tend to zero by spectral splitting and (1). On a compatible reflected limit whose centered vectors from such arrays span densely off the constants, the time-invariant space is consequently simple. Totality is essential, including products where needed. At $L=s$ the remaining probes have **exact** zeros in the selected momenta. At $L\asymp M$ the test uses only sums confined to the same physical region. For either choice the cost $Q(1)$ includes the true normalization, even if a proposed word was selected. For example an indicator divided by an event probability $p$ costs at most $p^{-1}$ in squared raw norm after centering, before any coefficient discounts. A selection depending on an entire array need not be local in a single box.

## 3. Genuine zero momentum is possible in the spatially odd class

At one row let $a(x)$ indicate that all twelve spatial plaquettes incident to $x$ have defect $1-\operatorname{Tr}U_p/2$ greater than a sufficiently small fixed positive threshold. For integer $r\ge5$ use
$$
                  h(x)=\prod_{i=1}^3[a(x+r e_i)-a(x-r e_i)].
$$
This mark changes sign under each spatial reflection about $x$. Yet $\sum_x h(x)$ is nonzero in raw and row norm for large enough $s$. Start at identity and choose generic link values on the six incident links at each of $r e_1,r e_2,r e_3$. Every incident plaquette there is then nonidentity, since equality is a finite union of Haar-null conditions. Each other site has at least one plaquette untouched. Choose the threshold below the smallest positive defect on those three stars. This pattern persists on an open set of positive stationary probability by strict positivity of the Wilson kernel. Only the origin contributes to the sum, since the center coordinate in each component must be shared by two of the three selected sites. Thus the following exclusion is not a translation-stencil zero.

## 4. A low-band exclusion

Take $b=\lceil\beta^{1/(2+\epsilon)}\rceil$, $0<\epsilon\le3$, $\beta\to\infty$ with $\beta=O(\log M)$, and the hypotheses of [BI198 §2](band198.md). On the class odd in all three spatial axes,
$$
            B_{E_M}\longrightarrow0
                 \qquad (E_M b/M\to0,\ E_M\ge0).                 \tag{6}
$$
Use $A_n$ with an arbitrary fixed number $n$ of shifts by $d$, taking $d\ge b$ by padding if needed. By (1) only the one-mark test remains. For each fixed $k\ge2$ the limsup of the absolute lag in §2 is at most $C/k$ by BI198, Cauchy with the positive transfer and the two time orientations. Include the first lag trivially. Consequently $\limsup_M Q(A_n)\le C(1+\log n)/n$. The band multiplier tends to one at each fixed $n$. Send $n$ to infinity last. Since $B(1)$ is bounded, centered returns also vanish at every fixed positive physical time.

If the input marks are **also time odd**, no chart input or coupling restriction is needed. Every disjoint lag of the complete array is nonpositive, by the formula of §2 with $\Theta f=-f$. Thus $B(A_n)\le B(1)/n$ and $B_E\le C_C\min(1,dE/M)$ by taking $n=\lceil M/(dE)\rceil$ for $E>0$ and $n\to\infty$ at $E=0$. More generally the same temporal estimate holds with $C_C Q(1)$ replacing $C_C$ for arbitrary spatial parities.

## 5. Falsifiers and next estimate

A single normalized mode of energy $\mu$ contributes its weight below each threshold $E\ge\mu$. For $\mu$ fixed positive it passes the vacuum test and fails the finite-energy exclusion. For a continuum of energies uniform on $(0,1)$ it also passes the vacuum test, while its return $(1-e^{-t})/t$ has no exponential rate. A mode moving to zero with fixed weight fails the vacuum test. A common signal of amplitude $N^{-1/2}$ added at $N$ sites to independent centered unit noises can be invisible at each site and survive fully in the homogeneous normalized sum. Take independent signals on parallel sheets and then difference adjacent sheets. A normalized sum on one sheet can survive while the sum over the whole transverse period cancels. The [finite check](coherent199.py) uses an explicit transverse difference for this failure. These are controls on inferences only.

Next bound the raw and time-averaged norms of the **even**, repeated single-box tests $D_J h$ for nonempty $J$ in (4), or exhibit an actual Wilson family with growth of $Q(1)$ or a nonvanishing low spectral projection. The homogeneous tests allow a maximizing $h$ to change with the cutoff. An averaged susceptibility for a single selected action, as in [SC33](scalar33.md), does not establish the required suprema. A surviving centered homogeneous test refutes the corresponding exclusion directly by coloring. No positive physical edge, total match or full interacting vacuum theorem follows. Same-family working mathematics, no independent or formal verification.

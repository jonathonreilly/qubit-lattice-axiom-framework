# OA62. Cutting a winding Wilson tube across the bends

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-outside62. Exploratory argument using [OA61](outside61.md), with [GA30](activation30.md) as the target at [e4bcd773](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/e4bcd773). No independent verification.

## 1. A signed sum at real coupling

On the ordinary four-dimensional Wilson SU(2) torus use probability Haar, spatial side $n$, time period $B$, weight $\exp(\beta\operatorname{Tr}U_p/2)$ per face. For a set of faces $A$ write $Z_B(A)$ for the integral using just those weights and put
$$
 D(A)=2\log Z_B(A)-\log Z_{2B}(\text{both lifts of }A),\qquad
 d(A)=\sum_{J\subseteq A}(-1)^{|A\setminus J|}D(J).
$$
For all faces $F$ and the actual symmetric transfer $R=T/\|T\|$ with temporal links integrated,
$$
 0\le G_B=\log\operatorname{Tr}R^B\le D(F)=\sum_{A\subseteq F}d(A)
 =2G_B-G_{2B}\le 2G_B.
$$
This uses subset inversion and the positive Wilson transfer of [OA60 §4](outside60.md). All eigenvalues and multiplicities enter. Dividing each face weight by its Haar mean does not change any $D$.

Take a large integer $H$, $\beta\ge H^4$, $n,B\ge 12H$. In the $x,t$ plane let $x_i,t_i$ be increasing integers with increments in $[H-\sqrt H,H+\sqrt H]$, repeated after $N$ steps by adding $(n,pB)$ with $p$ positive and odd. Put $I_i=[x_i,x_{i+1}]$, $J_i=[t_i,t_{i+1}]$. Use the annulus made of the alternating rectangles
$$
 I_i\times J_i,\qquad I_{i+1}\times J_i                             \tag{1}
$$
modulo the periods. Extrude by $[0,H]$ in $y$, at $z=0$, to obtain a solid torus. Take its **boundary** $S$ in true unit plaquettes. Include all translates. The planar band is embedded since in a column only two successive time intervals occur, with adjacent columns shifted by one interval. Its core winds once in $x$ and $p$ times in time.

For each shell choose one set of internal tiled disks $C_S$ as in §3. Then the intervals $[S,S\cup C_S]$ in the face subsets are disjoint and, for fixed $H,N$,
$$
 \boxed{\quad
 \sum_{S}\left|\sum_{S\subseteq A\subseteq S\cup C_S}d(A)\right|
 \ \le\ Bn^3 H^{-(4\sqrt2-1+o(1))N}.
 \quad}                                                         \tag{2}
$$
The little-oh tends to zero uniformly as $H\to\infty$. In contrast on $B=H m$, $m\ge12$ even, $n=pB$, $N=pm$, the same sum with **rectangular** caps is at least
$$
              H^{N/4}(.02)^{2N}.                                  \tag{3}
$$
This applies even to an arbitrary nonuniform rectangular grid chosen separately for each shell under the face-to-face cycle rules below. Omitting a group and taking absolute values of its terms separately does no better. Thus the suggested extension at the end of OA61 fails in this class. Changing the geometry of the internal disks reverses the entropy comparison on exactly these shells.

## 2. Why rectangular subdivisions cannot evade (3)

Here the pieces are embedded axis-parallel rectangular three-boxes formed of unit cubes as in OA61 §§1–2. Each shares two distinct entire faces with its two cyclic neighbors, its remaining four faces are exposed, and there are no contacts except those induced by the gluings. The shell forces the partition (1).

Indeed a box extending in $z$ cannot have four exposed faces in $z=0$. Inside the resulting three-dimensional coordinate torus the filling is unique up to complement. In mod-two chains the difference has no boundary, so membership propagates across all unit squares. The complement is impossible since a box extending beyond the $y$ slab has at most two faces in the slab. In the planar annulus no rectangle in it can have three sides on the boundary. For example a horizontal line strictly inside a course meets components each two columns wide. A rectangle with both vertical sides exposed has to span such a pair. It cannot continue to the next course because the pair shifts there, and at either end just one column of the pair is exposed. This argument is local on the covering plane and also works with $x,t$ interchanged. Thus every box has both $y$ faces exposed and spans the extrusion.

At each convex planar corner the incident rectangle has two adjacent exposed sides and two full shared sides. Its opposite vertex must be a reflex corner. Indeed at least three rectangles meet there and an interior vertex would require four, making a four-cycle in the adjacency graph. Full-face matching excludes a T junction, and the boundary has more than four convex corners, each requiring its own rectangle. The two exposed sides cannot continue past the first changes of boundary direction. In that closed rectangle the only possible opposite reflex vertex is precisely the diagonally opposite vertex of the corresponding cell in (1). Each such cell has one convex corner. This forces the partition.

For (3) take $t_i=iH$, $x_0=0$ and successive pairs of widths $H+l,H-l$ where $0\le l\le\lfloor\sqrt H\rfloor$ independently. These yield at least $H^{N/4}$ different shells. The heights where the band steps along each successive $x$ interval recover the widths, even across a temporal period. They are all valid on nonuniform global grids. The lower per shell follows in §5.

## 3. Disks crossing a bend

Set $P=\lceil(\log H)^2\rceil$, with natural logarithms. First build (1) on the covering plane with both increments $h_0=H-\lfloor\sqrt H\rfloor$. The transversal $x+t=k h_0+u$ for $0<u<h_0$ meets the strip in a segment from $L$ to $L+(h_0,-h_0)$, where
$$
 L=(i h_0,i h_0+u)\quad(k=2i),\qquad
 L=(i h_0+u,(i+1)h_0)\quad(k=2i+1).
$$
Take $u=\lfloor(r+1/2)h_0/P\rfloor$ for $0\le r<P$. Replace a segment by a lattice path with unit steps $E=(1,0)$ and $S'=(0,-1)$. For even $k$ take
$$
               E(S'E)^{h_0-2}S'S'E ,
$$
and for odd $k$ interchange the letters. The net displacement is unchanged. The sum coordinate stays within one of the transversal. In that band the two boundary segments are parallel straight sides, and the first and last steps are normal to them. Hence only the endpoints touch the boundary. Consecutive paths are disjoint, as the sum-coordinate spacings tend uniformly to infinity.

Stretch the two planar axes monotonically, mapping the coarse intervals to the prescribed intervals and each unit interval to a positive integral number of units. This is possible by the choice of $h_0$. Use periodic increments on the cover under shift by $N$ coarse cells. The band and paths descend together since columns have no further identifications. Extrude each path in $y$ to get an internal disk. Take $C_S$ to be these $2NP$ disks. Each disk meets the shell only along its rim. The intervening regions are planar disks times the $y$ interval and thus balls. This replaces a box by a region that can straddle a bend.

Write $a_i$ for each disk area and $d_i$ for the exposed shell area between disks $i,i+1$, both divided by $H^2$. Uniformly,
$$
            a_i=2+O(H^{-1/2}),\qquad d_i=4/P+O(H^{-1/2}).            \tag{4}
$$
Before stretching, the cap has area $2h_0H$. For sum-coordinate separation $\Delta=h_0/P+O(1)$ the two wall strips have total area $2H\Delta$ since the walls increase in both coordinates. Each planar end contributes $h_0\Delta+O(H)$ by the transversal formula in coordinates $(x,x+t)$ and the unit error at either edge. A cut or intervening region touches only a bounded number of coarse intervals. In each, at most $2\sqrt H$ extra units were inserted. This changes each length by $O(\sqrt H)$ and each planar area by $O(H^{3/2})$, by bounding the added rows and columns. For the rectangular partition the corresponding values are $a_i=1+O(H^{-1/2})$, $d_i=4+O(H^{-1/2})$ and there are $2N$ caps.

## 4. The exact group and its transfer

For the new cuts a closed tiled surface in $S\cup C_S$ must use whole caps and whole intervening shell annuli, by even edge incidence away from the rims. At each rim the cap is forced by the parity of the two adjacent annuli. A proper run therefore closes to a sphere, with multiple runs giving disjoint spheres. The only torus shell is $S$. This proves disjointness of the groups even across sizes and constructions after choosing one filling per shell. For the rectangular cuts, which can touch, the same disjointness uses [OA61 §2](outside61.md). In particular this comparison uses two alternative groupings of the exact same expansion.

For either construction,
$$
 \sum_{S\subseteq A\subseteq S\cup C_S}d(A)
       =D(S\cup C_S)=2\log\operatorname{Tr}Q-\log\operatorname{Tr}Q^2,\qquad
 Q=\prod_i A_i,
$$
$$
 (A_i)_{jl}=p_j^{d_{i-1}/2}p_l^{d_i/2}
 \sum_{\substack{b=|j-l|+1\\\mathrm{step}\ 2}}^{j+l-1} b\,p_b^{a_i},
 \qquad p_j=(I_j(\beta)/I_1(\beta))^{H^2},\quad j,l\ge1.              \tag{5}
$$
Here $I_j$ are modified Bessel functions. For clarity, a normalized face has character coefficient $j I_j/I_1$ in dimension $j$. This is the Fourier sine expansion in OA60 §2. Integrating common links of coherently oriented disks forces equal character dimensions and contracts the two matrix indices with factor $1/j$. Each internal vertex supplies one factor $j$. Euler's formula leaves $j$ times the product of normalized multipliers on a disk and just the product on a cylinder with two boundary characters. This argument uses the cell incidence only, including at a concave lattice corner. Thus a cap multiplies by the disk weight in class functions, and each intervening annulus propagates diagonally by $p_j^{d_i}$. Only the boundary conjugacy class remains by gauge invariance. Character multiplication gives the step-two sum after splitting each diagonal factor between its ends. For touching rectangular caps the complementary five-face disk calculation of OA61 §3 gives the same result. Odd winding gives one circuit traversed twice on the double cover. If any shell tile is missing the affected propagation has rank one, so the doubling defect vanishes even with arbitrary other omissions. Subset inversion now proves (5). The calculation never takes absolute values of individual degrees or partially filled caps.

## 5. A uniform estimate for the noncommuting product

Let $(a,d)$ be $(1,4)$ or $(2,4/P)$ respectively. Put
$$
 b_0=1+d/(2a),\qquad \rho=\exp[-2\operatorname{arcosh} b_0].
$$
For the two choices with $K=2N$ or $2NP$ factors, respectively, the required comparison for the defect in (5) is
$$
 \begin{array}{ll}
  D(S\cup C_S)\ \ge\ (.02)^K &\text{for the boxes},\\
  0<D(S\cup C_S)\ \le\ H^{-(4\sqrt2+o(1))N}&\text{for the new disks}.
 \end{array}                                                       \tag{6}
$$
The lower needs the **second** direction of a long product to survive. Estimates on separate singular values can lose that direction.

**Operator approximation at shrinking strip width.** With $h=H/\sqrt\beta\le H^{-1}$ embed $2h^3 A_i$ on normalized interval indicators of mesh $h$ on the positive half-line, extended by zero. For every fixed $C>0$ its Hilbert–Schmidt distance from the operator with kernel
$$
 L(x,y)=\frac{e^{-d(x^2+y^2)/4}}{a}
       \left(e^{-a(x-y)^2/2}-e^{-a(x+y)^2/2}\right)
$$
is $o((\log H)^{-C})$, uniformly even for the new disks.

The dependence on the strip width matters in this rate. At $x=jh$ the recurrence and variance bound of OA61 §4 give
$$
 p_j\le C_1 e^{-c x}\quad\text{and}\quad
 \log p_j=-(x^2-h^2)/2+O\big(x^3/(H\sqrt\beta)\big)
 \quad(j+1\le\beta/2)
$$
with the first bound unrestricted. Indeed the ratio $r_j=I_{j+1}/I_j$ is the mean under the density proportional to $e^{\beta u}(1-u^2)^{j-1/2}$ on $(-1,1)$ by series integration. Integration by parts gives $\beta E(1-u^2)=(2j+1)r_j$. Using variance gives $r_j\le e^{-\operatorname{arsinh}((j+1/2)/\beta)}$. Sum on the last half of the indices for the tail. Substitute this upper at $j+1$ in $r_j=(2(j+1)/\beta+r_{j+1})^{-1}$ for the matching lower through first order, then sum the logarithms.

The embedded kernel has values $2h^2(A_i)_{jl}$. The sum of the integers $b$ in (5) is $jl$. Thus outside the square of side $R_0=(\log H)^5$ both kernels have a bound $C_2(1+x)(1+y)e^{-c_2(x+y)/P}$, since $d_i\ge 1/P$ eventually. Its squared integral there decays faster than every inverse power of $\log H$. Inside this square the logarithmic expansion applies through $2R_0+2$. Replacing the coefficients by their Gaussians and the areas by $a,d$ costs $O(H^{-1/2}(1+R_0)^{C_3})$ pointwise by (4), since the exponential is 1-Lipschitz on the negative half-line. The remaining sum uses mesh $2h$ at the midpoints of $[|x-y|,x+y]$ for $z e^{-az^2/2}$. Its integral gives the indicated difference of exponentials divided by $a$. The quadrature error and the displacement from mesh endpoints to the whole cell cost $O(h(1+R_0)^{C_4})$ by differentiation. These bounds prove the assertion.

After dilation by $\sqrt a$, the operator is $a^{-3/2}$ times the odd part of the full-line kernel $\exp[-b_0(x^2+y^2)/2+xy]$. Put $u=\sqrt{b_0^2-1}$, $v=(b_0+u)^{-1}$. Integrating against $\exp[-u y^2/2+2\sqrt u\,yz-z^2]$ gives $\sqrt{2\pi v}$ times that generating function at $(x,vz)$ by completing the square. The coefficient functions span, since orthogonality to all Gaussian times polynomials annihilates an entire Fourier transform by its Taylor series. The odd spectrum is therefore $\lambda\rho^j$, $j\ge0$, with $\lambda=a^{-3/2}\sqrt{2\pi v}\,v$ bounded above and away from zero, $\rho=v^2$.

**Keeping the sign in the exterior square.** Write $B_i$ for the embedded operators divided by $\lambda$, and $B_*$ for $L/\lambda$. Both families
$$
        B_i,\qquad (\wedge^2 B_i)/\rho
$$
are within $\epsilon=(\log H)^{-5}$ in operator norm of their respective models $B_*,(\wedge^2 B_*)/\rho$ eventually. This follows by expanding the difference of tensor squares since $\rho$ stays bounded below. Both models have a simple unit eigenvalue, and norm $\rho$ on its complement. Their Hilbert–Schmidt norms and those of the approximations are bounded by a power of $\log H$ by the geometric series and the approximation just proved.

For either family denote a factor by $A$ and its model top unit vector by $e$. On the real ball $z\perp e$, $\|z\|\le1/2$, write $A(e+z)=c(z)(e+\Phi(z))$. Then $|c-1|\le2\epsilon$ and
$$
 \|\Phi(z)\|\le\frac{\rho/2+2\epsilon}{1-2\epsilon}\le1/2,\qquad
 \operatorname{Lip}\Phi\le \frac{\rho+2\epsilon}{1-2\epsilon}<1.
$$
For the latter use $\operatorname{Lip}c\le\epsilon$ and the range bound. Here $1-\rho$ is bounded below by a positive multiple of $1/\log H$. A cyclic fixed point of the composite contraction gives a direction at every step and top multiplier $\prod c_i$. Use the moving coordinates $(r,w)\mapsto r(e+z_i)+w$ for $w\perp e$. A factor is upper triangular, with remaining block
$$
       J_iw=\Pi_{e^\perp}A_i' w-z_{\rm next}\langle e,A_i' w\rangle ,
$$
where $A_i'$ denotes the factor in the chosen family, in order of action. Its norm is at most $\rho+2\epsilon$ and its Hilbert–Schmidt norm has the same polynomial bound. Hence the product trace differs from $\prod c_i$ by at most $(\log H)^{C_5}(\rho+2\epsilon)^{K-2}$ using two Hilbert–Schmidt factors. The cyclic changes of coordinates preserve trace.

For the new disks this error is $o((1-2\epsilon)^K)$ uniformly. For boxes use a sharper bound when $K$ is bounded. The two model Hilbert–Schmidt norms are then each less than two, by summing the geometric eigenvalues or their distinct pair products. For large $H$ use $\|J_i\|_{\rm HS}\le4$ and $\rho+2\epsilon<.04$. Since $K\ge 20$, the error is at most $.01(1-2\epsilon)^K$. The same relative error bound holds for the new disks eventually. Thus for $Q'=\prod B_i$ both $\operatorname{Tr}Q'$ and $\rho^{-K}\operatorname{Tr}\wedge^2 Q'$ lie between $.99(1-2\epsilon)^K$ and $1.01(1+2\epsilon)^K$.

Finally,
$$
 D(S\cup C_S)=-\log\left(1-\frac{2\operatorname{Tr}\wedge^2 Q'}{(\operatorname{Tr}Q')^2}\right).
$$
Indeed scalar normalizations cancel and antisymmetrizing the tensor square gives the trace identity by summing in an orthonormal basis. The fraction lies between $\rho^K e^{-10\epsilon K}$ and $3\rho^K e^{10\epsilon K}$ and is below $1/2$ eventually. For the boxes $\rho=(3-\sqrt8)^2>.029$. For the new disks $K\log\rho=-4NP\operatorname{arcosh}(1+1/P)=-(4\sqrt2+o(1))N\log H$. This proves (6) and (3). There are at most $Bn^3(2\lfloor\sqrt H\rfloor+1)^{2N}$ choices in (1), proving (2).

### Moving the leading directions when widths vary by a fixed factor

There is also an upper bound for a larger family without paired bends. Keep $H,n,B,\beta,p$ from §1, put $D_0=n+pB$, and take **any** two monotone lattice paths on the $x,t$ cover using positive steps in both axes, periodic under $(n,pB)$. Require all maximal straight runs to have length at least $H/2$. At each $\ell=x+t$ require the difference of the right and left $x$ coordinates, denoted $w(\ell)$, to be in $[H/2,3H]$. Require the intervening band modulo the one period to embed in the torus. Extrude and translate as before. For fixed $H,p$, choosing one filling per shell, one obtains
$$
   \sum_S\left|\sum_{S\subseteq A\subseteq S\cup C_S}d(A)\right|
      \le Bn^3\exp[-2D_0/H^{7/8}]                                          \tag{7}
$$
for sufficiently large $H$. This allows even the widths and time increments in (1) to range independently in $[H,2H]$ on embedded bands. Indeed at corresponding points of the two walls the differences in $x$ and in reversed $t$ are each between $H$ and $2H$, by interpolation along the corresponding straight runs. Moving the right point along its monotone wall to match the sum coordinate puts the horizontal difference between those two differences.

Here use $P=\lceil H^{1/4}\rceil$, $K=\lceil D_0 P/H\rceil$. Space $K$ transversal levels equally over the period, adjusting by at most 20 to integer levels more than two units away from every corner of both walls. This is possible since each wall has at most one corner within 24 units of the target. Use the same adjustment periodically. At a level $\ell_i$ connect the wall points as in §3 by $w(\ell_i)$ steps each east and south. Start and finish with a step normal to the respective wall. For different required letters just alternate them, and for equal ones use §3's word. The strip and disjointness proofs apply unchanged. Put $v_i=w(\ell_i)/H$. Since $w$ is 1-Lipschitz, consecutive $v_i$ differ by $O(P^{-1})$. With $a_i,d_i$ as in (4),
$$
 a_i=2v_i,\qquad d_{i-1},d_i=\bar d_i+O(P^{-2}),\qquad
 \bar d_i=2(1+v_i)/P .
$$
Indeed the spacing is $H/P+O(H/P^2+1)$, the two walls have that length each, and the two planar areas come from integrating $w$, up to $O(H)$ for digitizing the ends.

Use the local symmetric model $(a_i,\bar d_i)$ at factor $i$. First keep both actual diagonal exponents $d_{i-1},d_i$ and the actual $a_i$ in $L$. The Hilbert–Schmidt error against this intermediate model is $o(P^{-1})$. To see the power explicitly, use $R_0=P(\log H)^2$ so the tail argument above is still superpolynomial. On this square the Bessel exponent errors are at most $C(h^2+R_0^3/H^3)$ and the prefactor times the sum of the integer weights is at most $C R_0^2$. Midpoint integration costs $O(hR_0)$ pointwise since the integrand has bounded derivative. Moving to any point of a mesh cell costs $O(hR_0)$ by the Gaussian formula. Thus the Hilbert–Schmidt error on the square is
$$
 O(R_0^3 h^2+R_0^6/H^3+h R_0^2)=o(P^{-1})
$$
since $h\le H^{-1}$. The replacement costs $O(P^{-1})$ in **operator** norm. The absolute kernel difference is bounded by
$$
 C P^{-2}(x^2+y^2)e^{-c(x^2+y^2)/P}e^{-c(x-y)^2}
 \le C' P^{-1}e^{-c(x-y)^2},
$$
so use the two integral bounds and Cauchy. The model parameters satisfy
$$
 b_i=1+\frac{1+v_i}{2v_iP},\qquad
 -\log\rho_i=2\operatorname{arcosh} b_i\ge (4/\sqrt3+o(1))/\sqrt P.
$$
The normalized top directions of consecutive models, also on the exterior square, are at distance $O(P^{-1})$ with consistent signs. In fact they are the first odd Hermite function, respectively its wedge with the next odd function, at width parameter $a_i\sqrt{b_i^2-1}$. Consecutive parameters have log difference $O(P^{-1})$ by the formula on $1/2\le v_i\le3$. Differentiating the unitary dilation of a fixed polynomial times a Gaussian in log scale gives bounded vector norm.

Divide the factors by their own $\lambda_i$ and the exterior squares by $\rho_i$ after this normalization. For each family use the top vector $e_i$ at the input of the step and $e_{\rm next}$ at the output. One may rotate $e_i$ to $e_{\rm next}$ in their plane by an orthogonal map within $O(P^{-1})$ of identity and postcompose the **model only** by this rotation. Its orthogonal block between the two complements has norm $\rho_i$. Thus the preceding ball calculation applies with $\epsilon=O(P^{-1})$, with the same cyclic coordinates and polynomial Hilbert–Schmidt bounds. The Hilbert–Schmidt norms are polynomial in $P$ and $K/\sqrt P\ge24\sqrt P$, so the trace tails are negligible. The group defect is at most
$$
   6 e^{O(K/P)}\prod_i \rho_i
   \le \exp[-(4/\sqrt3+o(1))D_0/H^{7/8}].
$$
Choose the starting left point modulo periods, the starting transverse width, and the $y,z$ translations in at most $3Bn^3H$ ways. Each wall has two initial direction choices and at most $2D_0/H$ turn positions out of $D_0$ possible. The binomial sum is at most $(eH/2)^{2D_0/H}$ by evaluating the binomial polynomial at $2/H$. Since $D_0/H\ge24$, the logarithm of all these factors apart from $Bn^3$ is $O((D_0/H)\log H)=o(D_0/H^{7/8})$. This proves (7). Estimates (2) and (7) allow different fillings of the same shell. Count a shell only once.

**Summing scales and windings.** Use all the groups in (7) at once, choosing only one per distinct shell. For an absolute $H_*$ sufficiently large, sum over integral $H_*\le H\le\min(n/12,B/12,\beta^{1/4})$ and all odd positive $p$. Since $B\ge12H$, summing $p$ costs at most twice its first term. With $J=n+B$ and $H\le J/24$ the resulting total is bounded by
$$
        2J^5 \exp[-2\cdot24^{7/8} J^{1/8}].                          \tag{8}
$$
This uses the same true period and coupling throughout. The threshold $H_*$ is not effective here.

## 6. What the bound removes from the full test

Let $W$ denote the sum of $d(A)$ on the remaining supports after using (2) or the larger grouping in (8), and $U$ the corresponding displayed upper bound. For actual physical spacing $a_{\rm lat}$ and any $E\ge0$ the whole excited projection satisfies
$$
 \operatorname{rank}\big(\mathbf1_{[0,E]}(-a_{\rm lat}^{-1}\log R)|_{\perp}\big)
 \le e^{a_{\rm lat}BE}\,[e^{W+U}-1].
$$
This follows by counting every excitation in $e^{G_B}-1$. In particular the cut estimate loses no unknown excited-state normalization inside its groups. It gives no upper on $W$.

The error in (8) vanishes faster than any inverse power of $n+B$. At $a_{\rm lat}\to0$, $L=n a_{\rm lat}\to\infty$, $a_{\rm lat}B\sim C_*\log L$ an upper $W\le L^{\delta+o(1)}$, $\delta<1$, with vanishing $U$ would suffice in GA30 with its bounded probe and matching assumptions. Keep the observation time fixed through the limit, then send it to infinity. The zero space and nontrivial total identification remain separate. [AR60](array60.md) instead uses volume-first laws and its own last crossing, spatial return, collar and growth inputs. Neither order of limits can be inferred from the restricted sum.

A reversible refresh bit with any positive masses, including one of mass $e^{-B^2}$, contributes $2\log(1+r^B)-\log(1+r^{2B})$ to the full defect at eigenvalue ratio $r$. It tends to $\log 2$ for $r=e^{-1/B^2}$ and vanishes for $r=e^{-g a_{\rm lat}}$, $g>0$ at diverging physical period. Its normalized return ratio at increment $B$ is $r^B$ after every wait. A bounded defect alone permits the hidden bit. Free massless Bose modes $2\pi|j|/L$, $j\ne0$, give at least order $(L/\log L)^3$ to $G_B$ by counting the modes below inverse physical period. For dispersion $\sqrt{g^2+|k|^2}$ the inequality $\sqrt{g^2+|k|^2}\ge(g+|k|)/\sqrt2$ and three geometric sums give vanishing heat excess at sufficiently large $C_*$. These are comparisons outside Wilson. The estimate (2) on its own cannot distinguish any added independent sector.

**Decision.** Retire the absolute sum after one rectangular cycle filling per shell, even allowing the grid to vary. Retain cuts with tiled, bent disks. Next try two disjoint transverse corridors that rejoin, allowing a branch in the filling. One needs an estimate for the ratio of exterior-square and ordinary traces through the split and join, including every choice of branch and the subtraction for shorter closed subcycles. A single disk propagation cannot be assumed there. This is an analytic subdivision of one partition function with no independent sampling or claimed preparation cost.

## 7. Reading and replay

Read OA60 §§2,4–5, OA61 §§1–4,6–8 and AR60 §§1–3 in the round 60 and 61 material, and GA30 including the order of limits. Compared KT28 §§1–5 before choosing the pressure route. Searches of the supplied target, default-branch code and open PRs for “Wilson nonuniform mesh” and “Wilson exterior power” returned no matching pressure estimate on these grids. No novelty inference.

The outside method is the simultaneous normalization of products on two exterior powers in fractal dimension calculations. Ian D. Morris, [§2 pp. 10–11 and Proposition 3.3 pp. 14–16](https://arxiv.org/pdf/1807.09084#page=10), treats real finite-dimensional matrices mapping a finite multicone into a strictly interior multicone up to signs, with a common transverse vector. His proof compares Hilbert projective distance on inner sections with Euclidean distance and iterates the contraction. Chang Sun and Zhenghe Zhang, [§5 Lemma 13, (42), (45), pp. 21–22](https://arxiv.org/pdf/2501.15940#page=21), use two complex two-by-two matrices with singular ratios at most $\mu^{-1}$ and projective separation above $c\mu^{-1/4}$. Their singular decomposition lower bounds the leading product norm by the aligned matrix entry, then divides the determinant by the squared norm. Neither result is invoked for the infinite matrices here. The ball and quotient calculation in §5 supplies both signs and controls trace tails directly.

Run [outside62.py](outside62.py) with Python 3 for integer geometry, disjointness and counting checks, an exact noncommuting trace identity, and floating comparison controls. These finite diagnostics do not certify asymptotics or the remaining Wilson pressure.

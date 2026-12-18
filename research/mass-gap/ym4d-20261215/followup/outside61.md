# OA61. Summing cap choices on winding Wilson tubes

18 December 2026 UTC. Same-lineage working argument, OpenAI GPT-6.3 Astra max. Input [7bb4d96](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/7bb4d96cd373f38924c84354b012206c55768bab) and [OA60 §5](outside60.md).

## 1. A signed part of the real doubling pressure

Use the ordinary periodic four-dimensional isotropic SU(2) action with side $n$, time period $B$, integers at least eight, probability Haar, and face density
$$
 w(g)=e^{\beta\operatorname{Tr}(g)/2}/(2I_1(\beta)/\beta).
$$
For a set $A$ of plaquettes use $w$ only there, weight one elsewhere. Write
$$
 D(A)=2\log Z_B(A)-\log Z_{2B}(\text{both lifts of }A),\qquad
 d(A)=\sum_{J\subseteq A}(-1)^{|A\setminus J|}D(J).
$$
For all faces $F$, the actual Wilson doubling pressure is $D(F)=\sum_{A\subseteq F}d(A)$ by the binomial identity. With the face variables of OA60 near zero, the same inversion keeps precisely the monomials with nonzero degree on each face of $A$ and zero elsewhere, by setting all omitted variables to zero. Here the inversion is finite at the given real coupling. No Taylor convergence is needed. The per-face normalization cancels. By the ordinary positive transfer of [OA60 §4](outside60.md), with $R=T/\|T\|$,
$$
 0\le \log\operatorname{Tr}R^B\le D(F)\le 2\log\operatorname{Tr}R^B .
$$

Use any translated cubic grid of integral spacing $s$ dividing $n,B$ with $n/s,B/s\ge 8$. Take a cycle of $M$ distinct elementary three-cubes in this grid. Each shares a square with the next, called a cap. Entry and exit caps are distinct. Require that gluing just those caps gives the embedded cubical complex, with all other contacts induced by those identifications. Require a solid torus with its exposed squares as boundary, winding an odd number of times in time on a generator. These conditions include the orientable paired words with straight connectors of OA60. Write $S$ for the exposed shell and $C$ for the caps, each tiled by the true unit plaquettes. Only these two-dimensional faces are used, even at large $s$. Choose one such filling per distinct shell, breaking ties arbitrarily.

For absolute $c,C_0>0$ and all sufficiently large $\beta$ I obtain
$$
 \boxed{\quad
 \sum_S\left|\sum_{S\subseteq A\subseteq S\cup C}d(A)\right|
 \ \le\ C_0 B^2 n^3 e^{-cB/\sqrt\beta} .
 \quad}                                                            \tag{1}
$$
The groups are disjoint. In particular all the bare supports from OA60 are included. By contrast the sum of $|d(S)|$ alone grows exponentially along its sequences at $\beta\ge4$. Section 6 allows a bounded range of unequal spacings and gives a remaining exponential obstruction even to separate absolute summation after allowing arbitrary constant rectangular grids. The estimate leaves other supports in a signed remainder, including additional interior or exterior plaquettes. No upper for that remainder is obtained here.

## 2. Why the groups are disjoint

Every closed tiled surface contained in $S\cup C$ uses whole coarse squares. Internal edges of a tiled square force this by even incidence. Any such mod-two 2-cycle is a sum of cube boundaries since the solid torus retracts onto a circle, so has zero second homology. Equivalently one may compute cellular homology on the coarse complex. Different cube subsets give different sums since each cube has exposed faces.

For a nonempty proper cube subset, break it into maximal cyclic runs. Each run has a closed mod-two boundary, and different runs have disjoint boundary face sets. A connected closed surface with two faces per edge admits no nonempty proper such subcycle, by face adjacency. Thus only one run could give another torus shell. Glue an abstract open chain for this run, before any extra contacts through omitted cubes. Its boundary is a sphere, since successively attaching a ball on a boundary square preserves the ball. The map of its boundary to the claimed shell is bijective on faces. No two distinct edges of that sphere can be identified since four face incidences would then meet. Distinct vertices cannot be identified either, since their disjoint circular links would violate the surface condition. So the image would be a sphere. It follows that the only torus shell in $S\cup C$ is $S$ itself, proving disjointness also across grids.

## 3. Exact elimination, including bends

On a tiled disk with prescribed boundary links and central face factors, Haar integration on internal links gives their convolution evaluated at the boundary word. To see this, expand each factor as $\sum_{i\ge1} i b_i\chi_i$, with $\chi_i$ the character of dimension $i$. Consistent orientations and matrix orthogonality force the same dimension on neighboring faces and give $i^{-1}$ per internal edge. The vertex links give one free index per interior vertex and a boundary trace. Euler's formula leaves the coefficient $i\prod b_i$. Smooth central functions suffice here and finite character tests suffice for kernel identities. All the SU(2) characters are real, so reversing a disk makes no difference.

Apply this first inside each coarse square. Its effective factor is
$W=w^{*s^2}$ if complete, and one if even one fine plaquette is absent. Along a coarse edge the ordered product of the independent fine Haar links is Haar. Distinct coarse edges use disjoint links. There are no volume plaquettes in this integration.

Write $P$ for convolution by $W$ on square-integrable class functions with probability Haar. Propagate a class function from the exit cap back to the entry. Multiplying it by the exit cap weight $V$ (either $W$ or one), the four exposed squares and this exit cap form the **five-face disk** complementary to the entry square. The same calculation gives the step
$$
   P^4 M_V\quad\text{or}\quad P_{\rm const} M_V
$$
according as the four exposed squares are complete or some shell plaquette is missing. Here $M$ with a subscript denotes multiplication and $P_{\rm const}$ averages against Haar. The calculation holds when the caps share an edge. That edge is then held on the entry boundary.

For the cyclic trace cut at two vertex-disjoint caps. They exist because consecutive cap centers differ in time by at most $s$ and the cycle winds, with $B\ge 8s$. The two arcs share only their cut caps by the gluing condition. The integrated kernel of each arc is separately gauge invariant on those two boundaries. Gauging along three edges of a square leaves just its conjugacy class, with the class distribution induced by Haar. Thus its kernel is determined by tests on class functions at the ends. Integrating from one end backwards gives the displayed product, because the remaining part of the arc meets each peeled part only along the current cap. Gluing the two kernels gives $\operatorname{Tr}K$ for the product $K$ around the cycle, charging each cap once. On the double cover the odd winding gives one cycle traversed twice, hence $\operatorname{Tr}K^2$.

If any shell plaquette is missing then $K$ has rank at most one, and $D=0$ since the partition integrals are positive. Consequently $d(A)=0$ for all $A\subseteq S\cup C$ missing any shell plaquette. Inverting the finite expansion now gives
$$
 \sum_{S\subseteq A\subseteq S\cup C}d(A)
 =D(S\cup C)
 =2\log\operatorname{Tr}H^M-\log\operatorname{Tr}H^{2M},
 \qquad H=P^2M_WP^2.                                                \tag{2}
$$
Cyclicity gives the last identity. The matrix of this positive trace-class operator in the character basis is
$$
 H_{ij}=p_i^2p_j^2
   \sum_{\substack{k=|i-j|+1\\\text{step }2}}^{i+j-1} k p_k,
 \qquad p_i=(I_i(\beta)/I_1(\beta))^{s^2},\quad i,j\ge1 .             \tag{3}
$$
Indeed $P\chi_i=p_i\chi_i$ by the sine expansion of the exponential as in OA60 §2. Multiplying the sine quotients for $\chi_i,\chi_j$ gives the indicated range. Smoothness of $W$ gives rapid decay.

Without any caps $d(S)=D(S)$ instead uses $H=P^4$. Thus $d(S)\ge\log(1+p_2^{4M})\ge p_2^{4M}/2$. For $s=1$ the $J_k^2$ paired surfaces of OA60 §5 with $M=2k+18$ and $6(I_2/I_1)^4>1$ suffice for the stated exponential lower. This is a failure even after summing all degrees within each bare support. Equation (2) changes this estimate by summing **across** supports.

## 4. Uniform spectral estimate

Put $X=\operatorname{Tr}H$, $Y=\operatorname{Tr}H^2$, and let $\lambda_1\ge\lambda_2\ge\cdots\ge0$ be its eigenvalues. The estimate needed is
$$
 \frac{X^2}{Y}<1.0775,\qquad
 \sum_{j\ge2}\frac{\lambda_j}{\lambda_1}<0.0775,\qquad
 \frac{\lambda_2}{\lambda_1}<0.039                                   \tag{4}
$$
for all integers $s\ge1$ and all sufficiently large $\beta$. The second follows from $Y\le\lambda_1X$. For the third, adding smaller entries to the list cannot decrease its squared sum divided by the sum of squares. Indeed adding $z\le Y/X$ increases that ratio by direct expansion. At ratio $0.039$ of the leading pair it is already $1.039^2/(1+0.039^2)>1.0775$.

### Passing to the heat matrix

Set $t=s^2/\beta$. For integer $m\ge1$ let $r_m=I_{m+1}(\beta)/I_m(\beta)$. It is the mean of $x$ under density proportional to $e^{\beta x}(1-x^2)^{m-1/2}$ on $(-1,1)$. Expanding the exponential and integrating even powers by the beta integral gives a normalizer proportional to $\beta^{-m}I_m(\beta)$, whose logarithmic derivative gives the mean by the Bessel series. Integration by parts gives $\beta E(1-x^2)=(2m+1)r_m$. Positive variance and the Bessel recurrence therefore give
$$
 r_m<\exp[-\operatorname{arsinh}((m+1/2)/\beta)],\qquad
 r_m=(2(m+1)/\beta+r_{m+1})^{-1}.
$$
Insert the first upper at $m+1$ into the second for a lower. Taylor expansion on $(m+2)/\beta\le1/2$ yields
$\log r_m=-(m+1/2)/\beta+O((m+2)^2/\beta^2)$ with an absolute constant. Consequently
$$
 p_i\le e^{-c_1\min((i^2-1)t,(i-1)s^2)},\qquad
 \log p_i=-(i^2-1)t/2+O(s^2 i^3/\beta^2)
$$
with the expansion for $(i+1)/\beta\le1/2$. For the upper, sum $\operatorname{arsinh}u\ge c_2\min(u,1)$ on the last half of the factors. Also $p_i\le e^{-(i-1)t}$ for sufficiently large $\beta$ since $\operatorname{arsinh}(1.5/\beta)\ge1/\beta$.

Take any sequence $\beta\to\infty$ and pass to a limit of $t$ in $[0,\infty]$. At infinity $H_{11}=1$ and
$$
  X-1\le\sum_{i\ge2} i^2 e^{-4(i-1)t}=O(e^{-4t})\quad (t\ge1).
$$
At a positive finite limit the two traces converge by dominated summation to those of (3) with $p_i=e^{-(i^2-1)t/2}$ at that limit. Call this the heat matrix. Here and below the sum of the $k$ in (3) is $ij$.

At limit zero put $h=\sqrt t$, $x=ih,y=jh$. On every bounded scaled range the expansion for $p_i$ has error $O(1/(\beta h))=o(1)$ for each fixed upper bound on $x$. The step-two sum for $2tH_{ij}$ tends by midpoint integration to
$$
 L(x,y)=e^{-x^2-y^2}\int_{|x-y|}^{x+y}z e^{-z^2/2}\,dz
 =e^{-3(x^2+y^2)/2}(e^{xy}-e^{-xy}).
$$
The bound on $p_i$ gives $2tH_{ij}\le C_1xy e^{-c_3(x+y)}$ for $h\le1$. Thus $h(2t)X$ and $h^2(2t)^2Y$ converge by Riemann summation with integrable tails to
$$
 X_0=\sqrt\pi(1/(2\sqrt2)-1/4),\qquad
 Y_0=\tfrac{\pi}{2}(1/\sqrt8-1/3).
$$
These are the diagonal integral of $L$ and quadrant integral of $L^2$, respectively. In particular $X_0^2/Y_0=3/\sqrt8$. The positive finite heat times below have ratio at most $1.077$. This proves the first bound of (4) by subsequences, with a non-effective threshold in $\beta$.

### Small positive heat times

For $0<t\le.002$, rescale the heat matrix by $2t e^{-5t/2}$ so its entries are $L(x,y)$ with the integral replaced by its midpoint sum, mesh $2h$. Write $L_h$ for those entries. For $f(z)=ze^{-z^2/2}$ one has $f''=(z^2-3)f$. On an interval of center $a$ and radius $h$ the integral minus the midpoint rule equals the integral of $f''(z)(h-|z-a|)^2/2$ by two integrations. Therefore
$$
 (1-t(x+y)^2/2)L\le L_h\le(1+3t/2)L,\qquad
 L_h^2\ge (1-2t(x^2+y^2))L^2.
$$

The mesh-$h$ positive sums for $L(x,x)$, $L(x,y)^2$, and $(x^2+y^2)L(x,y)^2$, multiplied by $h,h^2,h^2$, differ by less than $10^{-12}$ from $X_0,Y_0$ and $\frac{\pi}{2}(3/(8\sqrt8)-1/9)<1.1Y_0$. Here is one error check. The three functions vanish on the coordinate boundaries and are even separately. Expand into full-line or full-plane Gaussians $e^{-z^TAz}$ with $2I\le A\le4I$, possibly multiplied by $|z|^2$. Periodize at mesh $h$ and evaluate the absolutely convergent Fourier series at zero. The scaled sum is the sum of transforms at $\xi\in h^{-1}\mathbb Z^d$. The transform is $\pi^{d/2}(\det A)^{-1/2}e^{-\pi^2\xi^TA^{-1}\xi}$, multiplied in the moment case by $\operatorname{tr}(A^{-1})/2-\pi^2\xi^TA^{-2}\xi$ by differentiation. Each nonzero term is bounded by $e^{-|\xi|^2}$ since $|\xi|^2\ge500$. The tails even before quadrant division are bounded per Gaussian by $8\sum_{j\ge1} j e^{-500j^2}$. Evaluating the zero coefficients gives the displayed integrals. These estimates give
$$
 \frac{X^2}{Y}\le
 \frac{1.003^2(X_0+10^{-12})^2}{(1-.006)(Y_0-10^{-12})}<1.074.
$$

### Other heat times, finite integer certificate

For $t\ge.002$ write $q=e^{-t/2}\le.999001$. The heat entries are polynomials in $q$ with nonnegative integer coefficients. Run [outside61.py](outside61.py) under Python 3 with assertions enabled. It covers $0\le q\le.999001$ in 6,913 closed rational intervals. On each interval take the upper endpoint $u$ for $X$ and lower endpoint for $Y$. Keep indices through $N\le78$ with $4(N^2-1)(1-u)>24$. The omitted diagonal sum is less than $10^{-5}$. Indeed $H_{ii}\le i^2u^{4(i^2-1)}$ and at $i=N+1$ the majorant is at most $79^2 e^{-24}$. The ratio thereafter is at most $\exp(2/N-8N(1-u))\le e^{-46/N}<0.6$. For the lower on $Y$ simply omit the remaining squared entries.

The replay uses $Q=10^{24}$, rounding powers of $q$ outwards at each product. Consecutive exponents $i^2-1$ differ by $2i+1$, so two recursions suffice. At each endpoint it forms parity prefix sums of $k p_k$ using these same rounded powers. Their differences are sums of the rounded terms in the required interval, preserving the one-sided inequality. The entries have denominator $Q^5$, hence $X^2$ and $Y$ have the same denominator. The integer comparisons give $1000 X^2<1077Y$ throughout (largest outward ratio about $1.071199$ rounded up). The replay also verifies the §6 overlap, propagation and continuation constants by rational inequalities after squaring positive quantities. Its printed comparison controls use floating point and do not enter the proof.

### Finishing (1)

By (4) and $X-1\le5e^{-4t}$ for $t\ge2$ from the geometric sum, $\lambda_2/\lambda_1\le.0395 e^{-.005t}$ for all $t$ in the large-$\beta$ regime. Use (4) alone through $t=2$. By positivity the right of (2) lies between zero and
$$
 2\sum_{j\ge2}(\lambda_j/\lambda_1)^M
 \ \le\ .155\, (.0395 e^{-.005t})^{M-1}.
$$
At each $s$ there are at most $24Bn^3\,25^M$ candidates. Choose a starting cube by one lower vertex and one of four triples of axes, then one of its six entry squares. After each entry there are five other exit squares. A square belongs to six three-cubes in dimension four, giving at most five continuations. Dropping closure and embedding tests is safe. Winding gives $M\ge B/s$ by cap-center displacements. Thus with $\delta=-\log(25\cdot.0395)>0$, the geometric sum costs at most a constant times
$$
 Bn^3 \exp[-\delta B/s-.0025 B s/\beta].
$$
Here $M-1\ge M/2$. Arithmetic-geometric mean and at most $B$ scales give (1) with $c=2\sqrt{.0025\delta}$.

## 5. A residual obstruction

Even with all grids in (1), summing the remaining $|d(A)|$ separately fails exponentially at sufficiently high $\beta$. This uses anisotropic **shapes** at the same isotropic coupling.

In the two-word construction of OA60 §5 prepend two prescribed moves to each word, straight in positive $x$ and then straight in positive time. That is, begin with the standard $(x,y,t)$ cube with lower vertex zero, add a translated copy by $e_x$, then a further copy by $e_t$ from there and use this third cube as the initial cube of the old word. The low time face of the second and high time face of the first are exposed at times zero and one, respectively. The first cube has both $y$-normal faces exposed. The incoming straight connector uses the first low time cap. Neither added move changes the ordered frame. As in OA60 choose the common endpoint and frame sign before reflecting the second word, with the two straight connectors of length eight. More explicitly, among the $6^{k-1}$ free continuations forming $k$ cubes from the third, at least a fraction $1/12$ reach upper time at least $k/12$ relative to the third cube’s lower vertex by the expected-increment argument there. Restore the standard triple in one move. Pigeonholing the final vertex and sign leaves at least $6^{k-1}/(24(k+4)^4)$ choices. The same monotone intersection and height recovery arguments apply to both added steps. Pairing freely in the class gives distinct orientable winding boundaries with $M=2(k+3)+16$ cubes at a common period $B_0$ comparable to $k$.

Dilate space by two and time by three, filling the tiled faces. Take $B=3B_0$, $n=8B$. These surfaces fit without extra contacts. Each has at most $24M$ fine faces. None is an eligible equal-grid shell. Indeed one plane separation in $y$ is two and one in time is three, so the common grid spacing must divide both. At unit spacing no cube can have four exposed squares on this surface. Four of six faces contain an opposite pair, whereas the coordinate levels normal to every such pair would have to be multiples of two in space or three in time. Also no eligible shell can be a proper subset of this boundary by mod-two face connectivity. It follows that every displayed support is outside the groups in (1).

For an orientable torus surface of area $A_0$ with connected doubled preimage, the bare partition is $\sum_i (I_i/I_1)^{A_0}$ and the doubled one has exponent $2A_0$. This follows from the same character contraction as for a disk with Euler characteristic now zero. A proper subset leaves weight one after integration, since an edge with just one active neighbor forces the trivial character throughout that face component. Thus $d$ of this surface is at least $(I_2/I_1)^{24M}/2$. The number of surfaces is at least the square of the preceding pigeonhole count. Their total grows exponentially once $6(I_2/I_1)^{24}>1$, which holds uniformly above some finite coupling by the Bessel bounds. The same lower applies to any tuning tending to infinity on those sizes. This gives no sign estimate on the remainder as a whole.

## 6. Unequal caps and the product around the whole cycle

The first obstruction of §5 can itself be summed. Enlarge the eligible fillings to grids with spacing $s$ in all spatial directions and $u$ in time, $s\mid n$, $u\mid B$, $n/s,B/u\ge8$, and
$$
 1\le\gamma=u/s\le5/2,\qquad s^2/\beta\le\epsilon_0 .
$$
For an absolute $\epsilon_0>0$ small enough and $\beta$ sufficiently large, (1) holds for the union of both classes with prefactor $C_0 B^3 n^3$ and possibly smaller $c$. Again choose just one filling per distinct shell. The disjointness argument uses only whole tiled squares (now rectangles), so still applies. This includes the $2,2,2,3$ shapes of §5, and also $2,2,2,5$. The products now need not be self-adjoint and a bound only on each second singular value does not by itself normalize the product.

Use units of $s^2$ for areas. Write $a_i$ for the area of cap $i$ and $d_i$ for the sum of the four exposed areas from cap $i$ to the next. On class functions let $P$ be as in §3. Splitting the convolution of exposed factors symmetrically, the cyclic transfer is the product, in cyclic order, of
$$
 A_i=P^{d_{i-1}/2}M_{w^{*(s^2a_i)}}P^{d_i/2}.                       \tag{5}
$$
Powers may be defined spectrally. The disk proof gives (2) with the traces of the product and of its square. Every entry is positive in the character basis. Take $a=a_i$, $d=d_{i-1}$, $e=d_i$. One has $1\le a\le5/2$, $d,e\ge4$, $d/a,e/a\ge14/5$. Indeed a spatial cube gives four, and a cube involving time has two faces of area one and four of area $\gamma$, so its four exposed areas sum to at least $2+2\gamma$.

Let $h=s/\sqrt\beta$ tend to zero and take any convergent subsequence of the geometric parameters. The step kernel with value $2h^2(A_i)_{jk}$ on mesh cells ending at $x=jh,y=kh$ converges in Hilbert-Schmidt norm on the positive quadrant to
$$
 \frac{e^{-d x^2/4-e y^2/4}}{a}
 \left(e^{-a(x-y)^2/2}-e^{-a(x+y)^2/2}\right).                      \tag{6}
$$
In fact replace $p_j^2,p_k^2$ in (3) by $p_j^{d/2},p_k^{e/2}$ and the summand $l p_l$ by $l p_l^a$. This gives exactly the midpoint proof of §4 with the same integrable square majorant (enlarge $x,y$ by one in the polynomial factor on the cells). The kernel is the matrix $2h^3 A_i$ on normalized cell indicators, extended by zero.

Set $U=d/2+a$, $V=e/2+a$, $b_0=\sqrt{UV}/a\ge12/5$. Independent unitary dilations to coordinates $\sqrt{U/b_0}\,x,\sqrt{V/b_0}\,y$ reduce (6), up to scale, to the odd restriction of the full-line Gaussian kernel with diagonal coefficient $b_0$ in place of three in §8. Its successive singular ratio is $(b_0-\sqrt{b_0^2-1})^2$. Use two cap types, purely spatial $S'$ (area one, $b_0\ge3$) and containing time $T'$ (area $\gamma$). The ratios are strictly below
$$
 \rho_{S'}=.0295,\qquad \rho_{T'}=.0478
$$
respectively. The temporal limiting value at $b_0=12/5$ exceeds $1/25$. This occurs for $\gamma=5/2$ and temporal caps on both neighboring transitions. Counting all continuations at the worst price fails.

The leading left and right singular vectors in the original coordinates are proportional to $x e^{-\alpha x^2/2}$ with $\alpha=U\sqrt{1-b_0^{-2}}$ and $V\sqrt{1-b_0^{-2}}$ respectively. Across a common exposed area sum $d$, the ratio of these width parameters is at most $12/\sqrt{119}$ for equal cap types. For different types $d=1+3\gamma$, so it is at most
$$
 \frac{d/2+\gamma}{d/2+1}\frac{12}{\sqrt{119}}
 \le\frac97\frac{12}{\sqrt{119}}.
$$
Both bounds hold in either order. For width ratio $p$ the unit-vector overlap is $(2\sqrt p/(1+p))^{3/2}$, hence greater than $.998$ for equal types and $.977$ otherwise.

Divide each $A_i$ by its norm and denote the resulting operator by $B_i$, with positive unit leading left and right vectors $l_i,r_i$. These can be chosen positive by taking absolute values in the variational principle and using strict positivity. Uniformly for sufficiently small $\epsilon_0$, the second singular value of $B_i$ is at most $\rho_{\tau_i}$ for type $\tau_i$, $\|B_i\|_{\rm HS}^2\le2$, and $\langle r_i,l_{i+1}\rangle$ is at least the corresponding overlap bound. Otherwise take a failing sequence $h\to0$ and a common convergent subsequence of adjacent parameters and types. The simple separated leading singular vectors converge by norm convergence of the squared operators and the variational principle. The normalized limiting squared Hilbert-Schmidt norm is at most $1/(1-.0478^2)$ by the geometric singular list.

A real vector $l_{i+1}+z$ with $z\perp l_{i+1},\,\|z\|\le.02$ is sent by $B_i$ to a positive multiple of the same form at $i$. Indeed for overlap lower $v=.998$ or $.977$ the component along $l_i$ is at least $v-.02\sqrt{1-v^2}$. Use lower $c_i=.993$ for equal types or $.972$ for different types. The orthogonal part has norm at most $.0478(\sqrt{1-.977^2}+.02)<.02\cdot.972$. Iterating around the circle gives spectral radius at least $\prod_i c_i$ for $Q=B_1\cdots B_M$ by the spectral radius formula. On the exterior square,
$$
 \|\wedge^2 Q\|_1\le4\cdot.0295^{-2}\prod_i\rho_{\tau_i}.
$$
The singular values on the exterior square are pairwise products at distinct indices by singular decomposition. Use two Hilbert-Schmidt factors and operator norm on the rest. We may complexify for the spectral argument.

For an eigenvector of the compact product with eigenvalue $\lambda$ of maximal modulus write the product in upper triangular blocks with that unit vector first and remaining diagonal block $J$. Compression of the exterior square onto wedges with that vector gives $\lambda J$. Thus
$$
 \|J\|_1/|\lambda|\le4\cdot.0295^{-2}\prod_i(\rho_{\tau_i}/c_i^2)=:z_M <1/4
$$
for $M\ge8$ even at each factor $.0478/.972^2$. The positive traces of $Q,Q^2$ differ from $\lambda,\lambda^2$ by at most $z_M|\lambda|,z_M^2|\lambda|^2$. The absolute log doubling difference is therefore at most $4z_M$ by the triangle inequality for moduli and $-\log(1-z)\le z/(1-z)$. Normalizing factors cancel.

Starting at a cap with a known preceding cube, choose the next cube and its exit. From $T'$ the five next cubes each allow three $T'$ and two $S'$ exits. From $S'$ at most two of the five next cubes can involve time, each allowing four $T'$ exits. Give types $S',T'$ auxiliary weights $1,1.93$. Multiply the transition cost $\rho_{\tau_i}/c_i^2$ by the next weight divided by the current one. These ratios telescope on a closed path. Summing over all continuations at one step costs at most
$$
 \max\left\{
 .0295\left(\frac{17}{.993^2}+\frac{8\cdot1.93}{.972^2}\right),
 .0478\left(\frac{10}{1.93\cdot.972^2}+\frac{15}{.993^2}\right)
 \right\}<.992 .
$$
Here $T'$ is the more expensive exit from $S'$. Hence the same count with starting data as in §4 sums a geometric series from $M\ge B/u$. Choose $\epsilon_0\le4/25$ so $u\le\sqrt\beta$. At most $B^2$ scale pairs give the asserted bound.

### Why no fixed rectangular grid family exhausts the obstructions

Even allowing four arbitrary integral grid spacings would leave bare supports of exponentially growing total. Use the OA60 construction with a fixed longer prefix in each word. For each axis $i$ require two consecutive unit intervals along it, with exposed pairs of opposite faces normal to $i$ in both intervals. In a triple containing $i$ choose any other axis $j$ and append straight moves in directions $j,j,i,j,j$. The cube added by the first move and the one added by the fourth move both have entry and exit normal to $j$, giving the required pairs. Do this for $x,y,t$ in the standard triple. Replace $x$ by $z$, do the same for $z$, then restore $x$. The 22 moves preserve the final ordered frame. As in §5 append the $k-1$ free moves and restoration, pigeonhole, reflect and join. The bound there on words per class now has $(k+24)^4$ in place of $(k+4)^4$, and $M=2(k+23)+16$. The fixed-prefix cubes are recovered exactly as before.

Dilate each axis monotonically, making each unit interval length two except the second of its two required intervals in the first word, which has length three. Use this same map for every member of the class. In time one further unused interval may have length three to make the total period even. Take spatial side eight times that period. The supports are still distinct orientable winding tori. Their area is at most $36M$. In each coordinate the required plane separations force any grid spacing to divide both two and three. All four spacings would be one. Yet every pair of distinct original coordinate levels is now separated by at least two, excluding four exposed faces on a unit cube as in §5. No other closed shell can be a proper subset. Thus these supports survive separate absolute summation outside all the displayed groups, with exponential growth once $6(I_2/I_1)^{36}>1$.

## 7. Scope, controls and next test

The upper in (1), also with the §6 prefactor, tends to zero when $\log(Bn)=o(B/\sqrt\beta)$, for example at the logarithmic physical periods of [GA30](activation30.md) whenever this extra scaling holds. To use that route one still needs a signed remainder upper on the same sequence at $aB\sim C_*\log L$, $a\to0$, $L=na\to\infty$. The matched family, order of limits with physical observation time held fixed first, and control of the whole zero-energy space remain separate. In particular (1) cannot be used as an upper on $D(F)$ or on the norm after arbitrary waits.

A two-level positive transfer with ratio $r$ has full defect $2\log(1+r^B)-\log(1+r^{2B})$, regardless of the stationary masses in its reversible bit representation. It decays for fixed $r<1$, or for $r=e^{-ma}$ with $m>0$ and $aB\to\infty$. At $r=e^{-1/B^2}$ it tends to $\log2$ even with a stationary mass $e^{-B^2}$. The bit return ratio for a further $B$ steps is $r^B$ after every wait. An oscillator with levels $j/n$, $j\ge0$, has defect $-\log\tanh(B/(2n))$, nonvanishing at $n=2B$. A decaying bound for the entire defect would distinguish both failures. A bound for only the displayed groups would miss any slow sector within the remainder. The two exponential sums here count distinct supports in one exact expansion. They supply no independent draws. One direct inclusion-exclusion evaluation of $d(A)$ requires up to $2^{|A|}$ pairs of partition integrals. Identity (2) eliminates those calls analytically for the grouped terms. It assigns no sampling precision to a conditioned calculation.

Retain the signed grouping. Discard the separate absolute remainder on the evidence of §§5–6. Try a nonuniform mesh before considering branching. Different spacings can be chosen along different intervals. One now has to price all such choices jointly with the cap transition, and to preserve a single assigned filling per shell. A cap crossing with sites common to two different branches would still need a separate argument.

## 8. Method and reading

The search covered the supplied target and prior notes, default-branch GitHub code and open PRs for “winding tube” and “Wilson Mehler” (no returned hits there), and literature queries on Möbius cluster expansions, two-dimensional lattice disk integration and exact Gaussian spectra in recent kernel learning. The finite difference used here is the usual subset inversion, comparable to Simona Cocco, Giancarlo Croce and Francesco Zamponi, [log partition expansion (5)–(7)](https://arxiv.org/pdf/1906.05805#page=4). No cluster-convergence theorem is imported. The supplied [OpenAI reading](reading-openai.md) distinguishes an unweighted rank from the physical weights. The [Alpöge reading](reading-alpoge.md) distinguishes his theta-lift outline from the December Alpöge–Anonymous–Claude proof project. None of these arithmetic arguments is an estimate on Wilson cap choices.

A more direct outside method comes from Dhruva Karkada, Joseph Turnbull, Yuxi Liu and James B. Simon, [ICLR 2026, Appendix I.1 pp. 44–46](https://proceedings.iclr.cc/paper_files/paper/2026/file/c01bbfc198331bc0cbfb22b313877309-Paper-Conference.pdf#page=44). The exact one-dimensional Gaussian-kernel spectrum there, before the large-width approximation of Theorem 1, has successive ratio $e^{-2\operatorname{arsinh}(\sigma/2)}$ for width $\sigma$ and standard normal input. The proof uses Mehler's formula, a unitary scaling, then coefficient matching. In reading the displayed calculation use the negative sign on $(e^{2\tau}-1)x^2/4$ in the Gaussian-space scaling, as required by the Jacobian and by the transformed kernel on p. 45. The p. 45 equation immediately before $4\sinh^2(t/2)$ requires $e^t+e^{-t}-2$. The final ratio on p. 46 is recovered directly below for the width needed here.

For width two, conjugating by the square root of Gaussian density and rescaling space by two gives, up to a positive factor, the full-line kernel $e^{-3(x^2+y^2)/2+xy}$. Restriction to odd functions gives precisely $L$ on the half-line. Put $b=\sqrt8$, $v=1/(3+b)$. Integrating this kernel against $e^{-b y^2/2+2\sqrt b yz-z^2}$ gives
$$
 \sqrt{2\pi/(3+b)}\,e^{-b x^2/2+2\sqrt b xvz-(vz)^2}
$$
by completing the square. Comparing powers of $z$ diagonalizes on the Hermite functions. They are total since orthogonality to all polynomial multiples of $e^{-b y^2/2}$ makes the entire Fourier transform of that weighted function vanish by its derivatives at zero. Thus the odd-sector ratio is $v^2=(3-\sqrt8)^2\approx0.02944$, small enough even for the 25 choices. Replacing three by any $b_0>1$ and $b$ by $\sqrt{b_0^2-1}$ in the calculation gives the ratio and Gaussian times first-degree polynomial used in §6, with $v=1/(b_0+b)$. This motivated the full trace-ratio test, which also controls tails and nonzero heat times. No learning-curve hypothesis is used.

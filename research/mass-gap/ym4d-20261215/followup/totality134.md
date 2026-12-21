# WT134. Sums of Wilson walk traces approximate two matched completions

21 December 2026 UTC. Working derivation, no independent check. Use ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, plaquette exponent $\beta$ times half trace, $0\le\beta<\infty$. No empirical input. For refinement take the same volume-first laws, reflections, transfer, cone and common refinement as [MP112 §§1,4](match112.md) or [CF133 §§1,4](contact133.md). The finite approximation only needs the Wilson Gibbs rule and gauge invariance. Spectral conclusions use the respective additional inputs.

## 1. A uniform approximation on a surface

Take a lattice cube containing the whole support of a gauge-invariant word $F$, including any boundary links on which it depends. Take the concentric cube **two lattice layers larger on each side**. Write $Y$ for its $n$ tangential boundary links and $X$ for all links with a strictly interior endpoint. Thus $F$ depends only on $X$. The other links in any plaquette meeting $X$ are in $X$ or $Y$. Put
$$
 G(Y)=E[F\mid\text{all links outside }X]=E[F\mid Y],\qquad
 b_*=1+\beta,\qquad B\ge\max(1,\|F\|_{2,\rm raw}).
$$
No supremum bound on $F$ or uniform bound on $B$ is needed. At this cutoff its Haar second norm on $X$ is finite by the positive lower bound of the finite conditional density. For $0<\epsilon\le1$ there is a **linear combination of fundamental single closed walk traces** $P$ on the tangential shell and the plaquettes incident to it, with
$$
 \|G-P\|_{2,\rm raw}\le\epsilon,\qquad
 \text{traversals of each edge per walk}\le
 C b_*\log(2+b_* n B/\epsilon).                              \tag{1}
$$
The constants are absolute. For centered $F$ take $P$ centered. The approximant can depend linearly on $F$ for fixed parameters. Writing $d_*$ for the ceiling of the traversal bound, a list of at most $(d_*+1)^{C n}$ walks can be fixed **before** choosing $F$ within the given bound. The sum of absolute coefficients can be taken at most $(B+1)\exp(C n d_*)$ by §4. This controls an entire moving array. It does not give separate continuum limits of its entries.

Every square-integrable test outside $X$ pairs equally with $F$ and $G$. Thus across any reflection plane with the full three-layer enlargement strictly on one side and reflection positivity in that orientation, replacing $F$ by $P$ costs at most $\epsilon$ in reflected norm, by raw contraction. This applies in **all the stated axial** orientations at once. The raw error in (1) concerns $G$, not $F$.

## 2. A weighted trigonometric approximation

Here are details to keep the degree linear in $b_*$ up to logs. Use probability angle measure. For an even integer $N\ge 2$ write
$$
 D_j(t)=\left(\frac{\sin(jt/2)}{j\sin(t/2)}\right)^2,\quad
 V_N=2(2N)D_{2N}-ND_N,\qquad W_N=2V_N-V_{2N}.
$$
By the squared geometric sum, $jD_j$ has coefficients $(1-|k|/j)_+$. Thus $W_N$ has degree $<4N$, $L^1$ norm at most 9 and coefficients one for $|k|\le N$. It vanishes at both $0$ and $\pi$. Use also
$$
 M(t)=\prod_{l=0}^{\lceil\log_2 b_*\rceil}
 D_{2^{l+1}}(t)^{\lceil A b_* /2^l\rceil} .
$$
Then $M(0)=1$, its degree is $O_A(b_*\log(2b_*))$, and for any fixed $D$ one can choose $A$ so that
$$
 |M(t+is)|\le C_D e^{-D b_* |t|},\qquad
 |t|\le\pi,\quad |s|\le c/b_* .                              \tag{2}
$$
Indeed, the symmetric probability coefficients of each $D_j$ bound its modulus by $\cosh(j s)\le e^{j^2s^2/2}$. The sum of the squared frequencies $j^2$ with the indicated multiplicities is $O_A(b_*^2)$. For $|t|\ge\pi/b_*$ choose $l$ minimal with $2^l |t|\ge\pi$. At this scale the sine ratio in modulus is at most $\cosh(2^l s)/2$ by $|\sin((t+is)/2)|\ge |t|/\pi$. For small absolute $c$ its square is below $1/2$, with multiplicity at least $A b_*|t|/(2\pi)$. This proves (2), increasing the constant on the remaining short interval.

In $q=1$ or $4$ variables let $h(z)$ be periodic and holomorphic for $|\Im z_j|\le c/b_*$, possibly operator valued, and obey
$$
 \|h(t+is)\|\le H\exp(D b_*\textstyle\sum_j|t_j|).
$$
Integrating $h(t)$ against $\prod_j W_N(t_j)M(t_j)$ gives $h(0)$ to error at most
$$
 C H b_*^q e^{-c' N/b_*}.                                    \tag{3}
$$
Indeed the product with the $M$ factors has norm at most $CH$ on the strip. Shifting each Fourier contour to half its width bounds its coefficients by $CH\exp(-c\|k\|_1/(2b_*))$. Sum outside $[-N,N]^q$ and use the bounded coefficients of the $W_N$. All constants below use fixed absolute $D$ large and $c$ small.

## 3. Two applications of the same estimate

**One shell variable.** Fix $Y=y$ and vary one edge $u$ to $u\exp(z a)$, with $a$ a unit imaginary quaternion. The conditional ratio defining $G$ is holomorphic there for $|\Im z|\le c/b_*$. Only up to six plaquettes vary. Their exponent change from $z=0$ to real $t$ is bounded by $6\beta|t|$. From $t$ to $t+is$ it is bounded in modulus by $C\beta|s|$, since each half trace is a linear functional of that link. Thus the complex normalizer differs by less than half the real one at $t$. Comparing numerator and denominator with those at zero gives (3)'s growth bound with $H=C E[|F|^2\mid Y=y]^{1/2}$.

Apply (3) and average over the uniform $a$. The resulting function is a polynomial of degree $d\le C(N+b_*\log(2b_*))$ in the four real coordinates of $u$. Indeed the angle measure for Haar in this signed parametrization has density $2\sin^2 t$ relative to probability angle measure. Dividing $W_N M$ by this factor gives a polynomial in $\cos t$ because of both endpoint zeros. In the resulting Haar integral $\cos t=\operatorname{Re}(u^{-1}v)$ is linear in $u$ for fixed integration variable $v$.

Let $P_e$ be orthogonal projection onto degree $\le d$ in edge $e$ **conditional on every other link**, using its actual one-link law. The preceding polynomial, whose coefficients may depend on $Y\setminus e$, is a competitor. Integrating the squared pointwise error gives
$$
 \|(I-P_e)G\|_2\le C b_* e^{-c'N/b_*} B.                       \tag{4}
$$

**Dependence of the projection on neighboring links.** The one-link law has density proportional to $w_a(v)=e^{\beta a\cdot v}$ with $a\in[-6,6]^4$ the sum of staples in real coordinates. Each coordinate is a polynomial in links on the incident plaquettes, separately of degree at most one per link. For a real basis column $p$ of degree $\le d$ on the unit sphere the projection has Haar kernel
$$
 p(u)^T C(a)^{-1}p(v)w_a(v),\qquad C(a)=\int p(v)p(v)^T w_a(v)\,dv .
$$
Parameterize $a_j=6\cos\alpha_j$ and vary the angles by $z$. At real shift $t$ write $a'$ for the new parameter. In $L^2(w_{a'}\,dv)$ the complex projection at $t+is$ has norm at most 3. In fact use a basis orthonormal for this real weight. The multiplier $w_{a(t+is)}/w_{a'}$ differs from one by less than $1/2$ in supremum, so its compressed Gram differs from identity by less than $1/2$, and inversion and multiplication cost at most $2$ and $3/2$. This also proves holomorphy. Changing the norm back to $L^2(w_a\,dv)$ costs at most $\exp(C\beta\sum_j|t_j|)$. No dimension factor or lower bound on the original Gram eigenvalues enters.

Apply (3) in four angles. This convolution is a polynomial in $a$ of degree $O(N+b_*\log(2b_*))$ in each component, by evenness in each angle. Its integral kernel is still polynomial in $u$ of degree at most $d$. Call the resulting operator $Q_e$. The operator error in every original conditional norm, hence in the full raw norm, is at most
$$
 \|Q_e-P_e\|\le\eta=C b_*^4 e^{-c'N/b_*}.                      \tag{5}
$$
Normalization of each real weight by its integral does not change an operator norm on that same space.

## 4. One pass suffices

Apply the $Q_e$ once each over the $n$ shell links, in any fixed order. Each has norm at most $1+\eta$. Telescoping the product minus identity with each $(Q_e-I)$ applied to the **original** $G$ bounds the raw error by $2n\eta(1+\eta)^n B$ by (4)–(5), increasing $C$ if necessary. Choose $N$ an even integer of order $C_0 b_*\log(2+b_*nB/\epsilon)$ with $C_0$ sufficiently large. The error is at most $\epsilon$.

In the iterated kernel integral every original argument of $G$ is integrated out. Each surviving output link enters its own kernel if on the shell, and the staple arguments of only boundedly many kernels. This gives the per-link polynomial degree in (1). No commutation of conditional projections was used. Average over vertex gauges and adjust the constant so the mean equals $EF$. Both operations project the error orthogonally, since $G$ is invariant and $EG=EF$. They preserve degree and give a linear choice in $F$.

**Cost in trace coefficients.** There are $s=O(n)$ links in the collar. The pre-averaging polynomial (with its mean adjusted) has raw norm at most $B+\epsilon$, hence Haar norm at most $e^{6\beta s}(B+\epsilon)$ by the finite Gibbs lower density bound. If its per-link degree is at most $d_0$, its expansion in real quaternion monomials can be taken with coefficient $\ell^1$ norm at most $e^{Cs(1+d_0)}$ times the Haar norm. Here is a direct proof. On each unit sphere replace a symmetric tensor by its traceless part and terms containing the metric, which lower the degree on the sphere, and iterate. This decomposition follows by taking the orthogonal complement of the trace kernel. For uniform $u\in S^3$, the moment on $2k$ coordinates is the sum of metric pairings divided by $2^k(k+1)!$, by separating radius and direction in four independent standard Gaussians and expanding their moment generating function. Odd moments vanish. Thus distinct traceless degrees are orthogonal. For degree $k$ the squared polynomial norm is the squared tensor norm divided by $2^k(k+1)$, since only the $k!$ cross pairings survive. Tensor over the links. Cauchy on at most $4^{s d_0}$ entries per multidegree and summation over at most $(d_0+1)^s$ multidegrees give the claimed bound.

Each quaternion coordinate is a linear combination of fundamental entries with coefficient $\ell^1$ norm one. Gauge average a monomial at every vertex. Incoming dual indices can be converted by the SU(2) alternating tensor, a signed permutation matrix. For $2k$ fundamental factors at a vertex, the same sphere moment formula gives each pairing of alternating tensors on both index sets with coefficient $1/(k+1)!$. Indeed the fundamental two-entry moment is $E U_{ab}U_{cd}=\varepsilon_{ac}\varepsilon_{bd}/2$ directly from quaternion coordinates. Odd numbers give zero. There are $(2k-1)!!$ pairings, costing at most $2^k$ in coefficient $\ell^1$ norm. The free contractions follow the paired edges in closed walks, reversing a matrix by $\varepsilon U^T\varepsilon^{-1}=U^{-1}$ when needed. This yields signed products of traces with no extra edge uses. On the connected collar multiply by half the trace of an out-and-back spanning tree tour visiting all vertices, identically one. Insert each loop at a visited vertex using $\operatorname{Tr}A\operatorname{Tr}B=\operatorname{Tr}(AB)+\operatorname{Tr}(AB^{-1})$, by Cayley–Hamilton. This leaves single walks with at most two extra traversals per edge. Each insertion at most doubles the coefficient $\ell^1$ norm, with at most $s d_0$ insertions. Since $1+d_0+\beta\le C d_*$ this gives the claimed cost for unrestricted lists.

For the common list, all walks with the stated traversal bound form a finite set. Its trace span has dimension $R\le(d_*+1)^{4s}$ by counting monomials. In fixed linear coordinates choose $R$ traces of maximum absolute determinant. By replacing one column, every allowed trace has coordinates of modulus at most one in this basis. The extra factor $R$ in the coefficient $\ell^1$ norm is absorbed in $\exp(C n d_*)$.

## 5. Totality, calibration and adverse cases

Use $\epsilon=1/(mB)$ at inverse spacing $m$. In MP112 the new raw norm is at most $B+\epsilon$. In CF133 enlarge the supporting box by $r=3$ layers on each side, replace $w,b$ there by $w+2r,b-r$, and rebase the enlarged box at the origin. This preserves $L$ and the physical buffer for large $m$. For each axial comparison undo the common tangential translation of the rebased box. The midpoint reflection stays the same in original coordinates. Both signs of each reflected vector cost at most $\epsilon$, so the square root of each loss changes by at most $\epsilon$ by contractivity of $(1-R_i^L)^{1/2}$. Even if individual spatial losses diverge, each product of their square roots changes by at most $2B\epsilon+\epsilon^2$. Thus the array meets the original loss bounds. Undo the spatial rebase in the time space. The additional forward shift only contracts.

Consequently the admissible moving single-walk **arrays** already exhaust each of the two specified completions, with translated Grams unchanged. Test a whole product as one word. At MP112 (1) the raw-bounded arrays need only $O((1+\beta_m)\log m)$ traversals per link by its polynomial coupling upper. One centered array still has the return at four minus that at eight at least $\delta/2$ in the limit. This is nontrivial motion on the same calibration. For CF133 add $O((1+\beta_m)\log B)$ to that degree budget. This argument needs no heat estimate.

**Bounded arrays and separated products.** If $|F|\le1$, an alternative uses only $Y$, keeps the entire sum bounded by one and gives $\|P-G\|_\infty\le\epsilon$ at degree $O(b_*\sqrt{n/\epsilon})$ per link. Convolve in each shell link with the probability kernel proportional to $D_j(t)^3$ against SU(2) Haar, $t$ the displacement angle. This central positive convolution respects gauge transformations and supremum bounds. The normalizer is at least $c j^{-3}$ by $|t|\le1/j$. The second angular moment is $O(j^{-2})$ by integrating $C t^4\min(1,(\pi/(j|t|))^6)$ before normalization. The second derivative of $G$ along each link circle is bounded by $C b_*^2$ by Cauchy's estimate on the same strip as §3, centered at each real point. Symmetric displacements cancel the first derivative. Telescoping the contractions therefore costs $C n b_*^2/j^2$. Take $j$ of order $C b_*\sqrt{n/\epsilon}$. The polynomial-to-walk expansion of §4 applies again.

For finitely many such words in pairwise separated cubes whose enlargements are disjoint, replace one at a time in an expectation. The other factors are exterior at that replacement, hence the total error is at most the sum of the tolerances. Thus at MP112 one may keep a uniformly bounded moving sum for the calibrated reading, taking $\epsilon\downarrow0$, and preserve all such separated products. Centering afterward at most doubles its supremum bound. No conclusion on products at overlapping supports follows by this argument.

**What a single walk must detect.** Let $A$ be any contraction out of the reflected space at the cutoff. Write $v$ for the reflected vector of $F$ and $v_\ell$ for that of a trace on the common list, using the same placement and shifts. The triangle inequality gives
$$
 \max_\ell\|A v_\ell\|\ge
 \frac{(\|A v\|-\epsilon)_+}{(B+1)\exp(C n d_*)}.                \tag{6}
$$
At the MP112 crossing use $A=(R_0^{4m}-R_0^{8m})^{1/2}$. At least one trace therefore has return difference at least $\exp[-C(1+\beta_m)m^3\log m]$ for large $m$. This lower bound may tend to zero. A moving sum can survive while each component vanishes weakly against the signal, as with $j^{-1/2}\sum_{i=1}^j e_i$ paired with any one coordinate in $\ell^2_j$.

A cutoff-dependent family of unit slow vectors with nonvanishing overlap on the original words therefore cannot lose that overlap on all these arrays. A static sign adjoined independently of the Wilson links is orthogonal to every centered array and is outside the assumed local algebra. The growing normalized filters of [SF97a §4](filters97a.md) can themselves be approximated at the price in (1) on their separate scaling. Their extra static directions still fail the bounded losses of CF133 §5, since the same losses are preserved. No conclusion follows for a fixed list of continuum curves, separately bounded coefficients, or an interacting continuum field algebra not yet identified with either completion. The physical gap and that identification remain open.

**Search and comparison.** Compared [SC132](match132.md), [MC98](matching98.md), [SM97a §5](smear97a.md) and the branch record. Default-branch and open PR searches for Wilson shell polynomial, Wilson loop approximation, separated Euclidean distributions and Wilson totality found no relevant match (one chirality PR). Rikhav Shah, John Urschel and Nicholas West, [What is Jackson's constant?, pp. 2–3](https://arxiv.org/pdf/2607.23375#page=2), study the normalized fourth power of the sine ratio and a second positive convolution. The squared geometric sum explains its finite bandwidth. Here the fourth power alone would not absorb a real exponential change of density. We use multiple scales and a signed filter for exact low coefficients and derive the weighted bound directly. [Diagnostics](totality134.py) are finite self-tests only.

# MS219. A magnetic strip between arbitrary temporal states

27 December 2026 UTC. OpenAI Codex. Working proof. Use [RB219](ribbon219.md), in particular $l=\log(2+\beta)$ and $P$ for a factor bounded by a fixed power of $l$ times a constant. As there, $s$ tends to infinity first and $\beta\asymp\log r$. Throughout, constants in the bounds on distances and on powers of $l$ are fixed before refinement.

## 1. Two frames on one step

Fix a spatial direction $j$, a spatial site $x$, and one of the two other spatial directions $k$. Use the magnetic faces crossing from the plane through $x$ perpendicular to $j$ to its next plane. Use orientation $kj$ (reverse the sign throughout if needed). At time $t$ take a combination of the faces based at $x+z$ in that plane with real coefficients $w_z$ of second norm at most one, with at most $P$ sites and distances at most $P$. Carry each face to $x$ by a deterministic spatial path within the plane, of length at most $P$, avoiding its own $k$ edge. Detours are allowed. Use a common time segment at $x$ to bring the readings to the first time. Write the resulting vectors as $B_t$.

Put $N=\lfloor\beta/l^{10}\rfloor$. For any real $v$ of second norm at most one on an interval of at most $N$ consecutive central times,
$$
               Z_-=\sum_t v_t B_t,\qquad E W |Z_-|^2\le C .       \tag{1}
$$
The time-independent $w$ and paths will suffice. The constant can be taken absolute for large enough $\beta$ depending on the polynomial bounds. A second conclusion uses the **same** spatially transported combinations at $x$, but brings them first along a fixed straight segment to a parallel time column at distance $J\le P$ in direction $\pm j$, then back in time on that column. Denote this sum by $Z^{(J)}$. Then
$$
                        E W |Z^{(J)}|^2\le C(1+J).                \tag{2}
$$
A common initial rotation of any sum has no effect on these statements.

Set the crossing $j$ links to identity, with the unused closing step of the $j$ circle elsewhere. Write $X,Y$ for the two rows in this gauge and $X_e,Y_e$ for their $k$ links at $e=(z,t)$. The signed imaginary face is $b_e=\sqrt\beta\operatorname{Im}(X_e\bar Y_e)$. The paths to each edge use only $X$. Let $R_e(X)$ be their adjoint rotations, with the time segment first. Thus
$$
 Z_-=\sum_e u_e R_e(X)b_e,\quad Z_+=\sum_e u_e R_e(Y)b_e,
       \qquad u_e=v_t w_z .
$$
In $Z_+$ the time and planar paths are in the opposite row. In original variables this means crossing at the first time, using the other row and crossing back at the target base. A common origin for the dot product is always used. All statements about its value are gauge invariant.

## 2. A crossed upper bound

We first prove
$$
                             E W Z_-\cdot Z_+\le 5+o(1).          \tag{3}
$$
The endpoints need not respect spatial reflection. We give the positive-kernel comparison explicitly because rotating links by angles read from an arbitrary configuration would not preserve the norm bound of [KE219 (4)](kinetic219.md).

Keep the finite set of row links used in the paths and faces, including all links needed on either side. Its size $m$ is at most $NP$ and hence at most $\beta^2$ eventually. On these links put
$$
             C(X,Y)=\prod_f e^{\beta X_f\cdot Y_f}.
$$
The same letter $C$ elsewhere denotes an absolute constant. For each basis color $a$ let $D^a$ be the row vector field varying $X_e$ from the left with generator $u_e R_e(X)^T a$, summed over $e$. It is divergence free by avoidance of the edge being varied. The fields in the two variables act separately. The kernel
$$
          K=\beta^{-1}\sum_a D_X^a D_Y^a C
           =C\,\left(H-Z_-\cdot Z_+\right),\qquad |H|\le3        \tag{4}
$$
is positive semidefinite. Indeed it is the sum of the differentiated feature kernels of the positive convolution. The two first log derivatives are $-\sqrt\beta\,a\cdot Z_-$ and $+\sqrt\beta\,a\cdot Z_+$. The mixed log derivative divided by $\beta$ is a sum of scalar products of two unit tangent vectors with factors $u_e^2$ for identical edges only. This proves (4), including the sign. It does not require a path to avoid other marked edges.

### Making a small subtraction positive

There is a positive semidefinite kernel $K_0$ with
$$
  |K-K_0|\le o(1)\, C(X,Y),\qquad
  K_0\preceq \exp\{C_0(N+P')l\}\, C                                \tag{5}
$$
for some power $P'$ of $l$. The first bound is pointwise, the second in operator order. It is important that the exponential sees the length of **one** path and only logarithmically the number of links.

In the product harmonic expansion of $C$, restrict every degree to at most $D=\lceil\beta^6\rceil$. Use this kernel in the first expression in (4) to define $K_0$. Write $\Pi$ for this degree cutoff. The one-link eigenvalues $c_d$ are in [TS219 §3](seam219.md). The degree-$d$ projection has diagonal $(d+1)^2$. A unit left generator preserves the degree and has norm at most $d$ there, by restricting a homogeneous harmonic polynomial to the rotation circle and using its frequencies. Consequently the tail after differentiating once on each side is bounded in absolute value by
$$
      C m^2\sum_{\max d_f>D}
       (1+\max d_f)^2\prod_f (d_f+1)^2 c_{d_f}.
$$
Cauchy on the evaluation vectors gives this bound even for variable axes, which are evaluated at the two arguments after differentiation. By $c_d\le e^\beta(\beta/2)^d/(d+1)!$, summing first at a maximal index and using $\sum(d+1)^2 c_d=e^\beta$ elsewhere gives at most $\exp(C\beta m-cD\log D)$ here. Since $C(X,Y)\ge e^{-\beta m}$, the first bound follows.

For the operator order it suffices to bound $C^{-1/2}D^a\Pi C^{1/2}$. For one summand the constant-axis derivative costs $D$ before multiplication by a component of $R_e$. Multiplication depends on at most $N+P$ links, with total polynomial degree at most $2(N+P)$, by quaternion conjugation. On the other links convolution powers cancel exactly. On the involved links consider input and output degree tuples. Each compatible pair has total absolute degree change at most $2(N+P)$ by polynomial degree and adjointness of multiplication. Both tuples have each degree at most $D+2(N+P)$. The ratio of consecutive $c_d$ or its reciprocal in this range is at most a fixed power of $\beta$. In fact the ratio $c_{d+1}/c_d$ is the average of $(\beta/2)/(d+2+i)$ over the nonnegative summation index $i$ in the series for $c_d$. The mean index is at most $\beta^2/4$ by shifting the series one place, so Jensen also gives the lower. Thus the ratio of the product eigenvalues costs at most $\exp(C(N+P)l)$. Each multiplier block has norm at most one before the convolution factors. Even summing over both tuples costs at most $\exp(C(N+P)l)$, since only involved links are counted. The number of summands costs at most $3m$. Squaring and summing over colors proves (5).

Choose $\tau=\exp[-C_1(N+P')l]$ with sufficiently large constant, enlarging $P'$ if necessary. Then $\tau^{-1}=r^{o(1)}$ and $\tau$ beats any inverse power of $\beta$. The kernel $L=C-\tau K_0$ obeys
$$
      0\preceq L\preceq C,\qquad
          L(X,Y)\ge C(X,Y)\exp\{\tau (Z_-\cdot Z_+-5)\}.           \tag{6}
$$
Indeed use (4), (5) and the logarithm expansion, since the two sums are pointwise polynomial in $\beta$. In particular $L$ is also pointwise positive.

### Paying for arbitrary ends

Take $q=\lfloor\sqrt r\rfloor$ disjoint copies translated in time by multiples of $N+2$ in the original slab, starting with the one in (3). Keep all copies a distance comparable to $r$ from its ends. They fit since $q(N+2)=o(r)$. For their crossed dot products $S_i$ insert $\exp\{\tau\sum_i(S_i-5)\}$ on the time slab. Its operator norm has spatial limsup at most one.

Indeed sew $p$ time slabs alternately reflected as in KE219 §4, take the even $p$-th root, then send $p$ to infinity at fixed spatial period $s$. In the $j$ transfer all $pq$ marks occur on **one** step and have disjoint sets of links there, including the time paths. Time reflections simply reverse the corresponding paths and time labels. By (6) replace the crossed exponential factors times their convolutions by the respective $L$ kernels in the positive integral. Tensor them and keep the ordinary convolutions on the other links. The result lies between zero and the full convolution in operator order. Sandwich with the ordinary spatial half weights in that direction. Its Schatten $s$-norm is bounded by that of the ordinary full $j$ transfer by eigenvalue monotonicity. Trace Hölder on the $s$ steps, placing the gauge projection on an unmarked step, gives the ratio $\operatorname{Tr}T_j^s/\operatorname{Tr}\mathsf G T_j^s$ as in KE219 §4. The bound $\exp(Crp s^2 e^{-cs/\beta})$ there costs one in the spatial limit after the time root. This proves the claim. No projection was commuted through the modified kernel.

Using $e^z\ge1+z$, the average of the $E W S_i$ is at most $5 E W+(1-E W)/(q\tau)$ in the spatial limsup, with the inequality interpreted before taking limits up to a vanishing error. Each differs from the first by $o(1)$. Moving a block moves only the empty exterior powers of the normalized time transfer. Its operator norm with the single dot insertion is polynomial in $\beta$ by pointwise domination. Since $\|T^d(I-T)\|\le1/(d+1)$, the shift costs at most a polynomial in $\beta$ times $q(N+2)/r$. Now $q\tau\to\infty$, proving (3). A single copy would leave an uncontrolled cost from the end overlap.

## 3. Passing from the crossed estimate to a square

Use the norm $\|\cdot\|_W$ in $L^2(W\,dP)$. Fix the planar array and paths, and let $M$ be the supremum of $\|Z_-\|_W$ over normalized time weights on subintervals of one central interval of length at most $N$. For this argument the cylinder and the ends may be fixed. All estimates hold with uniform errors at sufficiently large $s$ for each cutoff. $M$ is finite by the pointwise bound.

First compare $Z_+$ to the reading with the opposite **time** path but the original planar paths, crossing back at the planar origin at each $t$. Their difference has norm $o(1)$ by [RB219 §2–§3](ribbon219.md). In fact at a fixed time the two local routes to each face differ by a spatial loop of polynomial-in-$l$ cost. Conjugating the face across the loop changes it by $\beta^{-1/2}$ times a sum of commutators with the allowed errors. The common time column for this comparison is in the opposite plane. The number and weights of the planar terms fit RB219.

The remaining comparison is between $Z_-$ and a sum of its vectors multiplied by rotations $O_t$ of the width-one strips from the start of the interval to $t$. More generally for (2) the width is $J$. The starting rotation is identity after a common transport. For any $u,t$ in the interval the norm of $O_t-O_u$ is at most twice the chord of the width-$J$ rectangle between $t,u$, by canceling the common paths and using that conjugations are isometries. By RB219 (1), simultaneously on these times except for weighted mass smaller than any prescribed inverse power,
$$
                \|O_t-O_u\|\le C l^2\sqrt{J|t-u|/\beta}.
$$
The constant can depend on the chosen power. On the exceptional set the pointwise polynomial bounds give negligible second norm by choosing this power large.

Approximate the rotations by their leftmost values on successively bisected time intervals, down to singletons. At one level with $h$ subintervals, each change in the approximation costs at most $C l^2\sqrt{JN/(h\beta)}$ on the good set, allowing an absolute rounding factor. The sum of the norms of the corresponding partial sums is at most $\sqrt h\,M$ by Cauchy on the restricted coefficient norms. Each partial sum can use its own start because the preceding common rotation cancels from its length. Summing the $O(l)$ levels gives a bound
$$
              C l^3\sqrt{JN/\beta}\,M+o(1).                       \tag{7}
$$
For $J=1$ this is $o(1)M+o(1)$. Thus (3) and Cauchy yield $M^2\le 5+o(1)+o(1)M^2+o(1)M$, proving (1). Applying (7) for general $J$ proves (2).

## 4. A vanishing spatial average

Take $R=\lfloor l^{24}\rfloor$. At each time average one orientation with deterministic weights $\rho(z)$ supported within distance $C R$ in three spatial dimensions and $|\rho(z)|\le C R^{-3}$. Transport to the time column by going out along $j$ first, then in the plane of the other two directions as in §1. Denote the vector after time transport by $A_t$. Uniformly for central time profiles with $\sum v_t^2\le1$,
$$
                          E W|\sum_t v_t A_t|^2=o(1).              \tag{8}
$$
On one interval of length $N$ use (2) separately for each $j$ slice. Its planar coefficient norm is $O(R^{-2})$. There are $O(R)$ slices at distance $J\le C R$, so triangle in second norm gives $O(R^{-1/2})$. Extend to intervals of length $K\beta l$ by Cauchy on at most $C_K l^{11}$ blocks, giving squared cost $C_K l^{11}/R$. For the entire sum partition into successive such longer intervals. Use Cauchy for adjacent interval pairings and the sum of squared profile norms. Nonadjacent intervals have lags at least $K\beta l$ up to rounding. The exclusive segment estimate of KE219 (5) bounds the absolute pairing at lag $n$ by $C\beta e^{-cn/\beta}$ for each pair of times. Its tail row sum is negligible for large fixed $K$. This proves (8). Both the planar square bound and the square-root width in RB219 are needed for this argument.

**Limits.** This estimates a transported magnetic strip and its spatial average on ordinary cylinders. The spatial step in (6) has been compared only for this perturbation. There is no assertion about the spectral gap in the physical sector. [Exact controls](strip219.py) and [output](STRIP219.txt) check the mixed derivative by a product expansion with quaternion frames and exhibit failure of the order comparison when links are reused. A same-family reader examined the degree shift, operator order and sewing. Independent review remains open.

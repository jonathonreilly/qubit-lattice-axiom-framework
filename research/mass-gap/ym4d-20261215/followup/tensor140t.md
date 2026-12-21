# HG140. The inverse cube of the period for projected Wilson information, up to logarithms

21 December 2026 UTC. Working proof on the finite Wilson inputs below. Same-family exploration, independent review open. No continuum or empirical assumption.

## 1. Result and its limit

Use [WG139 §§1–2](gram139.md)'s isotropic pure four-dimensional Wilson SU(2) and notation. Probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial halves and temporal integrals, physical transfer $R_{\rm tr}$ normalized by its own Perron eigenvalue. On an even spatial rectangular torus of volume $V$ and period $8\mid M$, let $P$ be the antipodal law of rows $X,Y$ with density
$$
 (P_0 R_{\rm tr}^{M/2})(X,Y)^2/Z_0,\qquad
 Z_0=\operatorname{Tr}P_0 R_{\rm tr}^M .
$$
This is the pointwise square after the eight-sign projection on each arc. Use $Q$ and $Z_{\rm ord}$ for the ordinary law and heat with no projection. Let $s$ be the shortest spatial side. Assume the ordinary face tails and two-axis rectangle comparison of [CG137 §§1–3](period137.md) including $\log\beta\le C_0 MV$, and the ordinary boundary score estimate [WG139 (2)](gram139.md) on the bump below. These are local inputs with constants uniform in the sizes under consideration.

For all sufficiently large dyadic $h$, put $L=\log(2h)$. If $65536h\le\min(s,M)$ and $\beta\ge h^7$, then
$$
 \boxed{
 \max(\log Z_0,E_P\textstyle\sum_i v_i)
 \ \le\ I_P(X;Y)\
 \le C\left[V\{h^{-3}L^3+h^4 L^6/\beta\}+\log(2+\beta)\right] .}     \tag{1}
$$
Here $v_i$ are [PF138i](pins138i.md)'s signed forecast costs with all previous raw pins, in any one deterministic order. The same assertion holds for $Q,Z_{\rm ord}$. Thus a small constant times $\min(s,M,(\beta/\log^3(2\beta))^{1/7})$, rounded down dyadically, is available. When the coupling is limiting this costs $O(\beta^{-3/7}\log^{30/7}(2\beta))$ per site plus $O(V^{-1}\log(2+\beta))$. If all four sides are comparable to $M$ and $\beta\gtrsim M^7\log^3(2M)$ the **total** is at most $C(\log^3(2M)+\log(2+\beta))$. This replaces the power loss in the period of WG139. It misses both the small constant and the coupling range in [AP138](application138.md). Its use for growing physical sizes is examined in §8.

Two details change the estimate. The nonlocal positive form controls the transverse part of a velocity at cost $hL$, even on open patches. Gauge components are removed by exact divergence after recording only a bounded number of linear measurements per box. On an overlap the gradient of a partition of unity sees a difference of potentials in aligned frames. Estimating the potentials separately there would lose a power of $h$.

## 2. One chart and overlapping patches

Write $C$ for the usual oriented spatial curl from edges to faces, $D$ for vertex differences, $(D\phi)_{xy}=\phi_y-\phi_x$, on any of the open rectangles below. Operators act componentwise in the three colors. Constants denoted $C_*$ or by $O(\cdot)$ may change. Use the following coordinates on $Y$ only.

Partition each axis into intervals with lengths in $[h,2h)$ as in CG137, and denote the resulting tiles by $B_j$, their number by $k\asymp V/h^3$. In each tile take the tree of [HT67 §2](heat67.md) with integer bisection of each coordinate interval down to singletons. From a parent lower corner reach each child lower corner by changing the coordinates in increasing order. This gives a tree containing all coordinate rays from the lower corner. In fact the child trees already contain those rays inside each child, and the additional crossing into each noninitial child changes its last nonzero child coordinate. This connects the child trees without a cycle, also when some axes are already singletons. Include one straight corner crossing per adjacent tile pair as in CG137. The raw tree and corner links constitute $W$. The connected tree within each tile and the known crossings give the paths for the centers $Y^0$ in WG139. For the other edges put
$$
 q_e=\sqrt\beta\log(Y_e(Y_e^0)^{-1}),
$$
using the angle below $\pi$ off null sets. On $W$ put $q_e=0$.

For each interior edge take $a_e$ to be the dyadic scale $h/2^l$ where its ends separate into children of a cell at depth $l$, with depth zero at the tile. On tile seams take $a_e=h$. These scales depend only on the coordinate in the edge direction. Lengths of the parent intervals are comparable to $a_e$. The bases at any given scale $a$ on that axis are separated by at least $c a$ up to bounded multiplicity. This follows by counting one bisection per interval at depth $l$, including tile ends at scale $h$. Thus a fixed number of neighboring tiles has $O(h^3/a)$ such edges, and $O(h^3/(ab))$ faces of two given directional scales $a,b$. Each opposite pair on a face has the same scale.

For each $j$ let $Q_j$ consist of the tiles within two tile indices of $B_j$ in each direction, as an open rectangle, including every edge and face with all vertices therein. From the root of $B_j$ transport to any tile root by straight coarse paths in coordinate order, then along its tree. Write $O_j(x)$ for the resulting adjoint transport from $x$ back to the root of $B_j$. Extend these paths to the larger patch used below in the same lift. All are functions of $W$. For an edge, $O_j$ acts at its tail, and for a face at its base. In these frames write the actual link as
$$
 U^j_e=\exp(O_j q_e/\sqrt\beta)\,H^j_e .
$$
The center $H^j_e$ is identity inside one tile and is constant along each oriented interface between two tiles. On any tile the relative rotation $O_j(x)O_l(x)^*$ is constant. These identities use actual quaternion products for the transports before taking the adjoint.

For a fixed frame in the indicated patches, under $Q$,
$$
 \|1-U^j_e\|_2+\|1-H^j_e\|_2\le C_*a_e/\sqrt\beta,\quad
 \|q_e\|_2\le C_*a_e,\qquad \|q_e\|_p\le C_*\sqrt p\,a_e^2\quad(p\ge2).
                                                                    \tag{2}
$$
Indeed after common prefix cancellation, the path segment lengths have sum of square roots $O(\sqrt{a_e})$ inside tiles, by dyadic summation. At a seam use $O(\sqrt h)$ since only a bounded number of tiles is involved. Sorting perpendicular segments costs at most $C_*\sqrt{uv/\beta}$ in second norm per exchange of lengths $u,v$ by [W10.6](ward10.md). Each original pair is exchanged at most once. A filling by $O(a_e^2)$ elementary faces gives the last claim by the face tail and Minkowski. The angle is at most $\pi/2$ times the chord. Only the **second** moment rectangular estimate has been used. A fixed-volume high-moment rectangular bound is not imported from a spatial limit.

## 3. Precision on the chart

Take $R=64h$ and use [WG139 §§2–3](gram139.md)'s bump $a_o$ at every translate $o$, normalized in counting second norm, from a smooth function supported on $[-1,1]^3$ and constant positive on $[-1/2,1/2]^3$. For $o\in B_j$ use frame $O_j$ on its support and a collar. The bump equals $\kappa_R\asymp R^{-3/2}$ on $Q_j$. Put $K=K_\infty$ of WG139, convolution with $G(0,x)+G(1,x)$ on the lifted lattice, restricted as needed to finite lists. Write $F_p=\sqrt\beta\operatorname{Im}Y_p$, $F^0_p=\sqrt\beta\operatorname{Im}Y^0_p$. Define
$$
 A_j(q)=O_j F^0+C O_j q,\qquad
 \mathcal E(q)=\frac12\sum_j\sum_{p\subset Q_j} w_p |A_j(q)_p|^2
       +\sum_j\sum_{o\in B_j}
        \langle a_o A_j(q),K a_o A_j(q)\rangle .                       \tag{3}
$$
Here $w_p$ is the reciprocal of the number of these rectangles containing the face, uniformly between a positive constant and one. For the second term the array is extended to the support of the bump. Write $\nabla\mathcal E=b+Bq$, $B=\mathcal D^*\mathcal D$ on free edges, using the linear parts of the two lists with output factors $\sqrt{w_p}$ and $\sqrt2 K^{1/2}a_o$. For a velocity $v$ zero on $W$ put
$$
 E_j=\|C O_j v\|_{Q_j}^2,\qquad E=\langle v,Bv\rangle .
$$
Thus $\sum_j E_j\le C_* E$. If $E=0$, $O_j v$ is a gradient on every rectangle, and vanishes on the connected known graph there. Hence $v=0$. Exactness here follows by summing increments along coordinate paths and interchanging adjacent steps by the square relations.

Replace $A_j(q)$ in the gradient by $O_j F$ and extend the output incidence to **all** links including $W$. Call the resulting vector $G_*$, written in the original tail frames. It has the following properties with $\mathcal S$ the full scaled left Haar score of $Y$ given $X$ under $Q$, $u=\mathcal S+G_*$,
$$
 \max_e\|u_e\|_2\le C_*(L/h^2+hL^{3/2}/\sqrt\beta)=:\rho,\qquad
 \left\|\sum_{x\in Q_j^\circ}|D^*(O_j u)(x)|\right\|_2
       \le C_*h^3 L^{5/2}/\sqrt\beta +O(h^{-12}).                       \tag{4}
$$
The interior $Q_j^\circ$ here requires all incident edges. To verify the first estimate, the summed scalar stencil is exactly $C^*(I+2\omega K)$ with pointwise kernel product and $\omega(x-y)=\sum_o a_o(x)a_o(y)$. Indeed the derivative acts **outside** the bump. By WG139 §3 the sum of absolute row coefficients, before cancellation between placements, is $O(L)$. This follows also by summing $O((1+|x|)^{-3}+R^{-1}(1+|x|)^{-2})$ on its support. Relative to the direct coordinate paths of WG139 (2) the path changes have second norm $O(h/\sqrt\beta)$ by sorting as in (2). Truncate scaled faces at $C_*\sqrt L$ with arbitrarily high polynomial tail saving. WG139 (2) therefore gives the assertion. Only the boundary score computation of WG139 §2 is needed, whose proof uses $1024R\le\min(s,M)$ and $R\le\beta$ for this dyadic $R$. Its later comparison $R\gtrsim h^{3/2}\sqrt L$ between **two** scales is not an assumption in that computation.

For the second estimate, invariance of the conditional row density under vertex gauges gives zero covariant divergence of $\mathcal S$ pointwise. In the $j$ frame, replacing the incoming rotations by identity costs $O(a_e\sqrt L/\sqrt\beta)+O(h^{-20})$ per incident edge in second norm by (2) and the scaled score tail. That tail follows by conditional Jensen on the incident scaled face forces. Each patch contribution to $G_*$ has **ordinary** zero divergence in its own frame, since $D^* C^*=0$ after extending face arrays by zero. Passing to frame $j$ affects the incoming rotation only across tile interfaces. The rotation mismatch for an incoming edge in frames $j,l$ is bounded by a constant times $|1-H^j_e|+|1-H^l_e|$, by canceling transports at the two endpoints. Use (2), truncate the scaled faces as above and sum the absolute stencil coefficients. This costs $O(a_e L^{3/2}/\sqrt\beta)+O(h^{-20})$ per edge. Finally $\sum_{e\subset Q_j}a_e=O(h^3 L)$. There is no claim of zero divergence after restricting the output to free edges.

## 4. Transverse estimate on open rectangles

On $Q_j$ write the orthogonal decomposition
$$
 O_jv=z_j+D\phi_j,\qquad D^*z_j=0,\qquad \sum_{x\in Q_j}\phi_j(x)=0 .
$$
Then
$$
 \sum_j\|z_j\|^2\le C_*hL E,\qquad
 |v_e|\le C_*\sqrt{a_e L}\sqrt{E_j}\qquad(e\subset Q_j).              \tag{5}
$$
For the second estimate the path inside $Q_j$ closes $e$ by known edges. For any component use the mixed-boundary operator $\mathcal L=C^* C+D D^*$ there. In direction $i$ it is the sum of the one-dimensional $D_iD_i^*$ on edges of the interval and the two transverse $D_\nu^*D_\nu$ on vertices. The mixed terms cancel by multiplication. The eigenvectors are products of normalized sines in direction $i$ and cosines in the others, with frequencies $1,\ldots,n_i-1$ and $0,\ldots,n_\nu-1$ respectively on intervals of $n_\nu$ vertices. The eigenvalues add $4\sin^2(\pi k_\nu/(2n_\nu))$. In particular $\mathcal L$ is invertible. A signed straight segment of length $d$ has squared $\mathcal L^{-1/2}$ norm at most $C_* d L$. Indeed each transverse pair of coefficients costs $O(h^{-2})$, the inverse eigenvalue is at most $C_* h^2/(1+|k_\perp|^2)$, and longitudinal Parseval costs $d$. Summation gives the logarithm. The closed path has sum of square roots of segment lengths $O(\sqrt{a_e})$. Its pairing with $O_jv$ equals the pairing with $z_j$, whose squared $\mathcal L^{1/2}$ norm is $E_j$. This proves the pointwise bound. The same segment argument for the path from a tile root to any vertex, on which $v=0$, bounds the oscillation of $\phi_j$ on that tile by $C_*\sqrt{hL}\sqrt{E_j}$.

To prove the first bound, solve $f=C\mathcal L^{-1} z_j$ on the faces of the rectangle. Then $C^*f=z_j$ since $D^*\mathcal L^{-1}z_j=0$, by applying $D^*$ and using zero sum. We have
$$
 \|f\|_2\le C_*h\|z_j\|,\qquad \|\nabla_{\rm int} f\|_2\le C_*\|z_j\| .
$$
Here the derivative uses adjacent face bases of the same orientation within the rectangle. In the product bases, curl sends an edge component to a face with sine factors on the two face axes, cosine on the third and multiplier of modulus at most the square root of the summed eigenvalue. A difference along a cosine axis has squared multiplier the corresponding eigenvalue. The internal differences of the sine factors are bounded by including their two zero endpoint values. Thus the squared derivative is bounded by the sum of the eigenvalue times the squared coefficient of $f$, giving the claim.

Extend $f$ by zero. For any unit axis and integer $1\le d\le h$,
$$
 \|\tau_d f-f\|_2^2\le C_* d h\|z_j\|^2 .
$$
The interior costs $d^2\|\nabla_{\rm int}f\|_2^2$. A single layer costs at most $C_*(h^{-1}\|f\|_2^2+h\|\nabla_{\rm int}f\|_2^2)$ by telescoping from every point on each line and averaging. Pay for $O(d)$ boundary layers. For larger $d$ use $4\|f\|^2$. The Fourier multiplier of $K$ is bounded below by $c/|\xi|$ at nonzero frequencies in the Brillouin cube by integrating $(1+\cos t)/(\widehat\Delta_s(\xi)+4\sin^2(t/2))$ near $t=0$. Since $|\xi_i|\le C_*\sum_{d\ge1}d^{-2}|e^{id\xi_i}-1|^2$ by retaining $d\le1/|\xi_i|$ at small frequency and $d=1$ away from zero, Parseval gives
$$
                 \int |\widehat f|^2/\widehat K
                  \le C_*hL\|z_j\|^2
$$
with probability Fourier measure. For each $o\in B_j$ the plateau and $C^* f=z_j$ give
$$
 \kappa_R\|z_j\|^2=\langle f,a_o C O_j v\rangle
 \le C_*\sqrt{hL}\,\|z_j\|\,
    \langle a_o C O_j v,K a_o C O_j v\rangle^{1/2}.
$$
Square and sum, using $|B_j|\kappa_R^2\gtrsim1$. This proves (5). Ignoring the zero-extension boundary cost in the mixed sine-cosine basis would not justify this estimate.

## 5. Extra readings and cancellation on overlaps

Take as extra readings the means of all the potentials $\phi_j(q)$ on every tile contained in $Q_j$, using $q$ in place of the test $v$ in the linear decomposition of §4. Their span has dimension at most $375k$. Given $W$, take orthonormal rows $A$ spanning these functionals, padding with extra orthonormal rows to $r=375k$ for large $h$. This can be done measurably by ordered Gram–Schmidt followed by coordinate vectors. Below we work on the section with $Aq$ given. Each test velocity $v\in\ker A$ has potential mean zero on **each tile** of each rectangle. In particular
$$
 \|\phi_j\|_\infty\le C_* \sqrt{hL}\sqrt{E_j}
$$
by the last path estimate in §4.

For any full edge array $u$ in the original tail frames and such velocities,
$$
 |\langle v,u\rangle|
 \le C_*\sqrt{E}\sqrt{hL}
      \left(\|u\|+
       \left[\sum_j\left(\sum_{x\in Q_j^\circ}|D^*(O_j u)(x)|\right)^2\right]^{1/2}
      \right).                                                       \tag{6}
$$
Here $v=0$ on known links but $u$ is **not** zeroed there. Use nonnegative vertex weights $\eta_j$ summing to one, supported where the distance in maximum norm to tile $B_j$ is at most $h/2$, with differences $O(1/h)$. For instance normalize the weights $(1-2\,{\rm dist}_\infty(x,B_j)/h)_+$ by their sum, which is between one and a constant. Their supports and one-step collars lie in the interiors. Expand the pairing using weights at the tail $x$ and the decomposition on each $Q_j$. The $z_j$ terms satisfy (6) by (5) and bounded overlap. In the potential terms for $e=(x,y)$ use
$$
 \eta_j(x)(\phi_j(y)-\phi_j(x))
   =D(\eta_j\phi_j)_e+(\eta_j(x)-\eta_j(y))\phi_j(y) .
$$
The first terms sum by parts and are bounded by the second term of (6). On tile seams there are $O(h^2)$ edges per rectangle. Cauchy on those edges, the $O(1/h)$ weight difference and the potential supremum give $C_*\sqrt{hL}\sqrt E\|u\|$.

On an internal edge of tile $B_l$, the rotations $J_{jl}=O_j(x)O_l(x)^*$ are constant over that tile. Subtract $J_{jl}\phi_l(y)$ from $\phi_j(y)$ in the last terms. This changes their sum by zero since all the weights sum to one, including at $y$. The difference of potentials has zero mean on that tile and its gradient there is $J_{jl} z_l-z_j$. The open rectangular Poincaré inequality (from the cosine basis of §4) bounds the second norm of the difference by $C_*h(\|z_l\|_{B_l}+\|z_j\|_{B_l})$. A nonzero weight difference guarantees that $Q_j$ contains the tile. Apply Cauchy, bounded overlap and (5) after the $1/h$ factor. This proves (6). No common orientation between different tiles has been imposed.

By (4) and (6), taking the supremum over velocities in the section at each sample gives
$$
 E_Q\sup_{v\in\ker A,\ E=1}|\langle v,u\rangle|^2
 \le C_*V\left[hL\rho^2+h^4 L^6/\beta+h^{-15}\right].              \tag{7}
$$
Indeed there are $O(V/h^3)$ rectangles. Estimates of a single tested direction followed by a supremum **outside** the expectation would not imply the left side.

## 6. Cost of the chart and of the affine face arrays

Let $\mathcal S_{\rm ch}$ be the Lebesgue score of $q$ given $W,X$ under $Q$ and let $\Delta_e=\mathcal S_{{\rm ch},e}-\mathcal S_e$ on free edges. Then
$$
 \|\Delta_e\|_2\le C_* a_e\sqrt L/\sqrt\beta+O(h^{-18}).
$$
Only the normalizer changes with the conditioning on $W$ before changing chart. The differential error is bounded by $C_*|q_e||\mathcal S_e|/\sqrt\beta$. Use (2) and truncate the score at $C_*\sqrt L$ with the bound $|q_e|\le\pi\sqrt\beta$ for the tail. For the Haar Jacobian the correction is $2|\cot\theta-1/\theta|/\sqrt\beta$ at angle $\theta$. Below $\pi/2$ this is $O(1/\sqrt\beta)$. Above $\pi/2$ the probability is at most $C_*\exp(-c\beta/h^4)$ by (2). For $\pi-\theta<\exp(-c'\beta/h^4)$ integrate using the one-link density upper $C_*(1+\beta)^3\sin^2\theta$ of CG137 §3 with the center fixed by $W$. Elsewhere use this cutoff on the reciprocal sine and the last exponential tail, with $c'$ small. The error is smaller than any fixed negative power of $h$ since $\beta\ge h^7$.

Assign each edge to the box of its tail. By (5) and Cauchy over boxes the expected squared supremum for $\langle v,\Delta\rangle$ at $E=1$ is bounded by
$$
 C_*\sum_j\left(\sum_{e:\,x\in B_j}\sqrt{a_e L}\,\|\Delta_e\|_2\right)^2
 \le C_*V(h^4L^2/\beta+h^{-15}) .                                  \tag{8}
$$
Indeed $\sum_{e:\,x\in B_j}a_e^{3/2}\le C_* h^{7/2}$. This avoids paying a single inverse eigenvalue for the whole chart.

For a face in any one of the frames of (3), put $e_{jp}=A_j(q)_p-O_j F_p$. If its two directional scales in decreasing order are $a\ge b$, then
$$
             \|e_{jp}\|_2\le C_* a b^2\sqrt L/\sqrt\beta+O(h^{-18}) . \tag{9}
$$
For clarity, reversing the face orientation at the same base reverses the imaginary part and the incidence. If $a=b$, expand the four exponentials about their centers. The pointwise scaled remainder after the true linearization is $O((\sum|q_e|)^2/\sqrt\beta)$ by bounded second derivatives on real quaternion arcs with imaginary generators. Replacing all center factors by identity in the derivative costs at most $C_*\sum |1-H^j_e|\sum |q_e|$. The constant term remains $O_j F^0_p$. Truncate one $q$ factor at $C_*a^2\sqrt L$ and use (2) on the others. The same bounds hold in second norm with $O(h^{-18})$ errors by taking the truncation constant large. Indeed (2) gives subgaussian tails at scale $a^2$ and polynomial fourth moments in $h$, and $|1-H^j_e|\le2$.

If $a>b$, call the longer generators $v',w'$ and the shorter ones $r',s'$ after the frame change. The short centers are identity, and the two long centers are equal to some $H$. With $t=\beta^{-1/2}$ the face product in the frame is
$$
 e^{t v'} H e^{t r'} H^{-1} e^{-t w'} e^{-t s'} .
$$
On angles of both long generators at most one, the Lipschitz logarithm gives
$$
 |v'-w'|\le C_*(|r'|+|s'|+\sqrt\beta\,|1-Y_p|) .
$$
This follows by comparing the product with $e^{t v'}e^{-t w'}$ in chord distance. The remainder in $e^{t v'}e^{-t w'}-1-t(v'-w')$ has norm at most $C_*t^2(|v'|+|w'|)|v'-w'|$ by varying $v'$ from $w'$. The terms involving a short insertion beyond first order cost at most $C_*t^2(|r'|+|s'|)\sum|q_e|$. Replacing $H r'H^{-1}$ by $r'$ in the scaled derivative costs at most $2|1-H||r'|$. Truncate the short generators and scaled face chord at $C_* b^2\sqrt L$, use (2) on the other factors and obtain (9). The excluded angles cost $O(h^{-18})$ by (2) and $\beta\ge h^7$, even for a bound $O(\sqrt\beta)$ on the scaled remainder. In particular a single long seam has not been charged twice.

The gradient error from (9) is $\mathcal D^* e'$ with the same output factors as in (3), namely $\sqrt{w_p}$ and $\sqrt2 K^{1/2}a_o$ applied to the errors in the corresponding frames. Hence
$$
 \sup_{E=1}|\langle v,\mathcal D^*e'\rangle|^2\le\|e'\|^2,\qquad
 E_Q\|e'\|^2\le C_* V(h^4 L^4/\beta+h^{-15}).                       \tag{10}
$$
For the second bound split into the $O(L^2)$ scale pairs after applying the square root, paying $O(L^2)$ by Cauchy. On each pair $K$ restricted on both sides has absolute row and column sums $O(L+R/a)$. In a radius $r\ge1$ there are $O(r^2(1+r/a))$ candidate bases by the long-direction planes, and $|K(x)|\le C_*(1+|x|)^{-2}$. Sum dyadically. The expected cost of one pair before the Cauchy factor is thus at most
$$
 C_* V(L+R/a)\,(ab)^{-1}\,[a^2 b^4 L/\beta+O(h^{-36})] .
$$
Here $\sum_o a_o(x)^2=1$, the error bound is uniform in the choice of frame, and the local term has $\sum w_p=1$ over placements of a fixed face. Summing uses $\sum_{b\le a} b^3\le C_*a^3$ over dyadic $b$, then $\sum_{a\le h}(aL+R)a^3\le C_*h^4 L$. This proves (10).

## 7. Conditional entropy and projection

Combine (7), (8), (10). In free coordinates let $\mathcal U$ have orthonormal columns spanning $\ker A$, chosen measurably given $W$. With $B_A=\mathcal U^* B\mathcal U$ positive definite, the resulting bound reads
$$
 E_Q|B_A^{-1/2}\mathcal U^*(\mathcal S_{\rm ch}+b+Bq)|^2
 \le C_*V(h^{-3}L^3+h^4 L^6/\beta).                                  \tag{11}
$$
This is precisely duality on the section with energy $E$. We also have $E_Q|\mathcal S_{\rm ch}|^2\le C_* V$ and $E_Q |q|^2\le C_* Vh$ by (2) and the chart estimate.

These three integrated bounds hold under $P$ with the corresponding score and a factor at most eight. Indeed on the amplitude $\Phi=R_{\rm tr}^{M/2}(X,Y)\sqrt{\mathcal J}$ with the full free chart Jacobian, the unnormalized squared integrand in (11) is the squared norm of
$$
 B_A^{-1/2}\mathcal U^*(2\nabla_q+b+Bq)\Phi .
$$
All coefficients commute with $P_0^X$, and the projected amplitude is positive. Use orthogonal contraction before squaring and $Z_{\rm ord}/Z_0\le8$ as in [NP137](project137.md). The two shorter estimates use $2\nabla_q$ or multiplication by $q$. This step does not compare conditional densities at exceptional pins.

Under either law, given $W,X,Aq$ the section score is $\mathcal U^*\mathcal S_{\rm ch}$. Use orthonormal coordinates and disintegration. The chart square root extends by zero in the first Sobolev space, by the Haar factors vanishing at the boundary and the finite score estimate. Orthogonal coordinate changes preserve that space and almost every slice has the same property by Fubini. The Gaussian on this slice with potential $\mathcal E$ has precision $B_A$ and is independent of $X$ at fixed $W,Aq$. Gaussian log-Sobolev in its rescaled coordinates bounds the conditional divergence by half the expectation in (11). Subtract the nonnegative divergence of the mixture over $X$ to bound $I(q;X\mid W,Aq)$.

The added readings cost only $C_*k L$. In detail, $H(Aq\mid W)\le(r/2)\log(2\pi e_{\rm num} C_* Vh/r)$ by the second moment, where $H$ is differential entropy and $e_{\rm num}=\exp(1)$. The score of $Aq$ given $W,X$ is the conditional expectation of $A\mathcal S_{\rm ch}$ by weak integration by parts, so its integrated squared norm is at most $C_* V$. Consequently
$$
 H(Aq\mid W,X)\ge (r/2)\log(2\pi e_{\rm num}r/(C_*V)).
$$
For example apply Gaussian log-Sobolev with variance $r/(C_* V)$ to the conditional marginal and average. Expansion cancels the second moment and integration of score times position gives $-r$, as in [HT67 §1](heat67.md). This requires no independence between the readings. Their information is thus at most $C_* r\log(2h)$ since $r=375k\asymp V/h^3$.

Finally [PF138i §3](pins138i.md)'s coarse argument applies unchanged to $W$. The internal tree gauges are independent Haar after the root paths are fixed and the measured coarse products are straight disjoint paths between roots. Conditional density is at most $C_*(1+\beta)^{3/2}$ per product by keeping one link free. A coarse tree, three possible unpredicted wraps and successive square closings give $I(W;X)\le C_*[k L+\log(2+\beta)]$ by its square filling estimate. The chain rule proves the upper in (1). As in WG139 §5, affinity with the product of actual marginals is at least $\exp(-I/2)$ by Jensen and at most $1/\sqrt{Z_0}$ by the amplitude operator norm under $P$, with the ordinary counterpart under $Q$. Each triangular discrimination is bounded by its conditional KL divergence. One reorders the full information after summing the original costs, without changing any one posterior in their definition.

## 8. What this changes and what remains

At a fixed aspect with $s,M\asymp m$, $\log\beta=O(\log m)$, the available total at the algebraic scale $\beta\asymp m^6$ is $O(m^{3/7}\log^{30/7}(2m))$. This statement concerns that scale, not a lower bound on the coupling at the actual crossing. The upper $\beta_m\le C_*m^6\log^2(2m)$ in AP138 cannot substitute for a lower bound. For the [GA30.5](activation30.md) volume $s=mL_{\rm phys}$ and $M\sim C_* m\log L_{\rm phys}$ even the period-limited leading allowance $Vh^{-3}L^3$ with $h$ comparable to $M$ is at least of order $(L_{\rm phys}/\log L_{\rm phys})^3$. The estimate permits the zero-deleted massless Bose gas. There are order $(L_{\rm phys}/\log L_{\rm phys})^3$ nonzero momentum vectors with $|2\pi j/L_{\rm phys}| M/m\le1$, each contributing at least $-\log(1-e^{-1})$ to the log trace. In contrast, $\lfloor L_{\rm phys}^3\rfloor$ independent two-level modes of fixed physical energy $E>3/C_*$ have vanishing log heat in that regime, and every centered return contracts in norm by at most $e^{-ET}$ over physical time $T$ after any earlier wait.

A further neutral binary factor of energy $L_{\rm phys}^{-2}$ and any strictly positive stationary probabilities adds $\log(1+\exp[-M/(mL_{\rm phys}^2)])$ to the log heat. Take its normalized transfer to be the stationary square-root projector plus $\exp[-1/(mL_{\rm phys}^2)]$ times its orthogonal complement. All probes ignoring this factor miss it. The normalized centered eigenvector survives any finite earlier wait, with ratio on another fixed physical increment tending to one regardless of the earlier wait. Its contribution to the excess alone tends to one. These spectral controls are separate from the Wilson law. No vacuum test follows from a growing allowance on the logarithm.

The calculation uses deterministic sums of windows on the **same** field and the true conditioned section law. There is no sampling step and no gain from independent replicas. For comparison, a bounded binary read of mean $p$ would cost order $1/p$ independent trials even to see one success with probability bounded away from zero when $p\downarrow0$, since the no-success probability is $(1-p)^N$. For an independent product of $b$ such reads replace $p$ by $p^b$. Regenerating many grid choices on one field does not do this. There is no claim of an efficient method for drawing conditioned Wilson samples.

**Decision.** Retain the overlapping transverse estimate for algebraic scales. Its period power alone cannot separate the Bose control. To reach the physical total, one needs new attenuation on the same projected law beyond the period-scale cells, including their joint information after every previous pin, or a direct small excess on the AP138 boxes. Even eliminating the nonlinear remainder from (11) leaves that problem. A better treatment of the chart, divergence and rectangle moments would enlarge the algebraic range and is a separate step. Physical neutral heat, nontrivial interacting identification, totality and the vacuum on the intended theory remain open.

## 9. Source contact and verification

Continued [the saved OpenAI record](reading-openai.md). Read selected primary arguments in OpenAI's pinned TeX. These contacts suggest accounting tests. No arithmetic, geometric spectrum or zeta assertion is needed here.

* [Euclidean geometry, exact.tex 85–119](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L85-L119) uses common tags on the fields of a split payload and keeps both orderings in the compressed expansion. In (3) one tile frame has to work for both the face and the adjoint incidence. The overlap in (6) uses that same choice.
* [Arithmetic tensor geometry, main.tex 2373–2408](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2408) removes inconsistent labels by correlated diagonal signs and symmetrizes by a shared permutation. The approximation on powers pays a sample count proportional to the inverse squared powered cosine at fixed error. Here the sign average on the amplitude is an exact projection. Grid averaging has no such independent-sample interpretation.
* [Adelic comparison, main.tex 14335–14373](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14335-L14373) extracts approximately independent labels from independent words by binning after a typical-set restriction. The information charge in §7 uses neither independence nor a typical-set deletion. [Simultaneous comparison, main.tex 959–995](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L959-L995) reduces mixed entries by applying alternative bounds on the two copies before taking another limit. In (6) the two potentials are compared before taking absolute values and the mixed contribution is retained at seams.
* [Dedekind zeta application, main.tex 7288–7338](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7288-L7338) keeps the mask baseline common and separates the carry from profile and digit losses. Here the auxiliary means have their own entropy cost. There is no transfer of the arithmetic cancellation to Wilson paths.

Default-branch code and open PR searches used “Wilson tree gauge entropy”, “Wilson information Hodge” and “Wilson normalized heat”. The returned PRs [10124](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10124) and [10126](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10126) concern other targets. Literature searches for Wilson weak-coupling gauge entropy, Hodge estimates, normalized partition functions and the SU(2) thermal trace supplied no bound on the required joint law. For the scalar product-basis comparison see Fan Chung and Shing-Tung Yau as cited in WG139 §6. The mixed boundary and extension estimates are supplied in §4. [Exact finite controls](tensor140t.py) test the geometry, divergence and accounting. They cannot certify any Wilson asymptotic or the analytic inputs.

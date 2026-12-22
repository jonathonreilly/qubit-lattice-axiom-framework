# JM173i. Joint motion past the frozen rotation bound

22 December 2026 UTC. OpenAI Codex. Working proof pending independent verification. Use [CU173i](curl173i.md), [LM152i](motion152i.md), [FM171i §§1–2](moment171i.md) and the frame interpolation in [OP154i §2](optimal154i.md). The positive term $16I_1$ of [ST154i (7)](stiffness154i.md) will occur with its original sign. We allow a simultaneous motion of links in the other three directions which reads the moving field. In particular this is outside the infimum in OP154i.

## 1. Statement and conventions

Take the ordinary Wilson torus of CU, $\epsilon=\beta^{-1/2}$, $K=\lfloor\epsilon^{-1/70}\rfloor$, even periods at least $64J$, and a dyadic length
$$
           \sqrt\beta\le J\le\beta^{1/2+1/3000}.
$$
Use the three root directions and mask $b$ in [LM (10)](motion152i.md), supported in a spatial box of side $8J+1$. Keep **exactly** the original initial-row motion $D_\alpha$ at time zero, of speed at most $\epsilon/J$. For each $1\le r\le J$ there is an extension to $|t|\le r$ with zero variation of the two end rows. Time links can move. The coefficients on each side may use the links of that side through height $J$, and the two sides are reflections. For a dyadic height $r$ a fixed fraction of $J$, they can instead use just the respective slabs through $r$. Constants in this last version may depend on the fixed fraction.

Let $s_+$ be the derivative of the forward **action minus log Haar Jacobian**, including half the spatial action at zero, and reflect to define $s_-$. No row divergence at zero is needed because $D_\alpha$ has zero Haar divergence. We claim
$$
                E|s_+|^2+E|s_-|^2\le C J/r .                       \tag{1}
$$
These are unconditional expectations. Thus for $r=J$ one can keep bounded cost even as $J/\sqrt\beta\to\infty$ in this range. At intermediate spatial rows up to $J$ with $r=J$, in temporal gauge on the original slab the direction-1 velocities divided by $\epsilon/J$ differ from the original tapered LM velocities in second norm by $o(1)$ per link. The other velocities in these units have second norms $O(\epsilon K^2)$. The comparison of velocities is by a **fixed** gauge at the field being varied.

Write right-trivialized velocities as left multipliers $U_e\mapsto\exp(t v_e(U))U_e$ and use the derivative matrix $\partial v$ in the same frames. Work first in units **before** multiplying by $\epsilon/J$. For $\mathcal S$ the full action, the score $\delta v=\mathcal S'[v]-\operatorname{tr}\partial v$ satisfies
$$
 E(\delta v)^2= E\{\mathcal S''[v,v]
      +\operatorname{tr}((\partial v)^2)+\operatorname{tr}(\operatorname{ad}_v\partial v)\}.   \tag{2}
$$
Hold velocities fixed in the second derivative of the action. Indeed pull the tangent map back by the output rotations. It is $I+t\partial v-t^2\operatorname{ad}_v\partial v/2+O(t^3)$ by the differential of the exponential. Here $\operatorname{ad}$ acts separately by commutators on each link. The map is a diffeomorphism for sufficiently small $t$ at each finite cutoff by compactness and degree one. Differentiate the integral of the density change times Jacobian twice. In particular the matrix square in (2) is **not** a sum of absolute squares.

## 2. The field and two finite smoothing operators

Write $z$ for a four-dimensional base, $i$ for its coordinate along direction 1. The three transverse directions include time. Take $h_z=b(z_{\rm spatial})(1-|t|/r)_+$. Take the LM unit-ball frame $u_z=R_z{\bf e}_\alpha$ on each plane of fixed $i$, interpolating separately above and below the common row zero. All three colors will be summed in (2). Frame paths along direction 1 run only on the root line, off the mask.

Here are the needed estimates for these initial frames. The covariant transverse difference is $d_L u(z,j)=\operatorname{Ad}_{L_{z,j}}u_{z+e_j}-u_z$, with $L$ the transverse links. Put $c^0=d_Lu/\epsilon$. Uniformly in the box,
$$
 \|c^0\|_4\le C,\qquad
 \|\operatorname{Ad}_{[z,z+m e_j]}u_{z+m e_j}-u_z\|_2
       \le C\epsilon m^{3/4}.                                      \tag{3}
$$
At a site $u_z$ differs in second norm by $C\epsilon J^{3/4}$ at most from the column obtained by straight coordinate transport from the root. These assertions follow by the coupled corner proof of LM §4, OP (3) and FM (3). To specify the range extension, the straight and detour moment proofs use $\epsilon^2 J=O(1)$ in the derivative sums, and the initial rectangle powers are $3/4$ in second norm and $11/12$ in fourth. The corresponding mesh recurrences are $M(a/2)\le M(a)/2+C\epsilon a^\nu$ for these two powers $\nu<1$. They sum to $C\epsilon a^\nu$ on mesh $a$. To compare endpoints at distance $m$ go up to the next dyadic mesh, compare a bounded number of corner edges and sum the smaller scales on descent. Sorting the paths needs boundedly many rectangle switches per scale. This gives (3) including points within a cell. For the fixed shorter slab use the matched top grid and the last bounded number of spatial halvings of LM §4. All constants then have the stated fraction dependence.

Use $0<\tau<1/16$ fixed. Denote the ordinary forward differences by $d$, their transverse versions by $d_\perp$, with form degrees determined by the argument. Write $\Delta_d$ for the positive scalar lattice Laplacian in $d$ dimensions in the following definition only,
$$
 Q_d=I-\tau\Delta_d,\qquad G_d=\tau\sum_{l=0}^{K-1} Q_d^l,\qquad
 D=T_1-T_1^{-1},\quad T_1 f(z)=f(z+e_1).
$$
Define the following *linear* stencils on the scaled transverse face colors $B=(F_{jl})_{j,l\ne1,\,j<l}$ of CU:
$$
           a_K=G_3 d_\perp^* B,\qquad U_K=D G_4 a_K.                \tag{4}
$$
Every evaluation of a stencil on actual colors transports each input to the output base along a prescribed coordinate path of length $O(K)$, on the same plane where appropriate. One can first compose the scalar stencils. Row sums of absolute coefficients are $O(K),O(K^2)$ respectively. Use the quaternion convention $[x,y]=2x\times y$ and $V_z y=u_z\times y$.

For $r\ge\sqrt\beta$ use the following unscaled velocities. In the bulk the two terms are
$$
 v_{z,1}=h_z u_z^K,\qquad
 u^K=(I-\tau d_L^*d_L)^K u,\qquad
 w_{z,j}=\epsilon h_z V_z (U_K)_{z,j}\quad (j\ne1).                \tag{5}
$$
All unlisted components vanish. Within $10K$ steps of row zero or of either end at $|t|=r$ use $u$ in place of $u^K$ and set $w=0$. Use the reflection of the entire positive-half prescription below zero, including the change of base and the inversion of a reversed temporal link. Outside $|t|<r$ there is no motion. In the spatial directions the mask has room for all stencils in the frame box. For $r<\sqrt\beta$ just use $v=h u$ with $w=0$ throughout. In this case (3) and the signed Hessian [ST (2)](stiffness154i.md) bound the expected full square per affected base by $C(1+1/(\epsilon r))^2$ in unscaled units. Indeed every scaled covariant velocity difference is bounded in second norm by $C(1+1/(\epsilon r))$ and each scaled face has bounded second norm. The two trace terms are zero because $\partial v$ vanishes in its active columns. This already gives (1) after rescaling and splitting as in §6.

## 3. Local accuracy of the smoothed frame

Inside a stencil neighborhood bring colors back to one base by coordinate paths. All unit-step transports there are $I+O_q(\epsilon K^2)$ in this frame for fixed finite $q$, by CU §1. Use a common root rotation column $u_*$ obtained by coordinate transport to the base from the large root. In this frame any of the original columns in the neighborhood equals $u_*+O_2(\epsilon J^{3/4}+\epsilon K^2)$ by (3) and coordinate rectangle switches, including across adjacent planes. In products with one face this costs $O_2((\epsilon J^{3/4}+\epsilon K^2)^{1/2})$ by boundedness of the columns and Hölder. Write $V y=u_*\times y$. In the bulk
$$
               d_Lu^K/\epsilon=-2 V a_K+O_2(K^{-1/8}).              \tag{6}
$$

In detail, $P_L=I-\tau d_L^*d_L$ is a convex sum of transported shifts. Hence
$$
 u^K=u-\epsilon\tau\sum_{l<K} P_L^l d_L^*c^0,\quad
 d_Lu^K/\epsilon=c^0-\tau d_L\sum_{l<K}P_L^l d_L^*c^0 .
$$
In particular $u^K-u=O_4(\epsilon K)$ and the scaled gradients are $O_4(K)$ even across the change of prescription. In the second formula replace covariant shifts by ordinary ones in the common frame. Each product of shifts has length $O(K)$ and error $O_2(\epsilon K^3)$ on $c^0$ by (3), so the total error is $O_2(\epsilon K^4)$. By the form Laplacian identity the resulting expression is
$$
                    Q_3^K c^0+G_3 d_\perp^* d_\perp c^0 .
$$
The ordinary curl in this frame is $-2V B$ up to $O_2(\epsilon K^2+(\epsilon J^{3/4}+\epsilon K^2)^{1/2})$. Indeed telescope around one square with actual transports to get $(\operatorname{Ad}_{U_p}u_z-u_z)/\epsilon=2F_p\times u_z+O_2(\epsilon)$. Changing transports on $c^0$ uses (3). Multiplication by the coefficient norm $O(K)$ still gives $o(K^{-1/8})$.

For the first term, on any transverse line the second norm of a sum of $m\le 2K+1$ consecutive components of $c^0$ along it is at most $C(m^{3/4}+m\epsilon K^2)$ by (3), comparing the common paths directly with the path along the line. Subdivide each such line into intervals of length $\lfloor\sqrt K\rfloor$, extending by zero the walk weights. Summation by parts on each interval costs the maximal prefix **norm bound** times the endpoint weight plus total variation there. The sum of these weights and variations is $O(K^{-1/2})$ since each endpoint is bounded by the interval average plus its variation and CU §3 bounds the first difference of the walk. This proves (6). All estimates use only embedded neighborhoods with the indicated margins.

## 4. Terms in the score square

Put $d_r=1/(\epsilon r)\le1$ for the rest of the calculation. We sum the three root colors and divide by three. The following bulk formulas give expectations per base, summed over directions of the corresponding faces or derivative rows. Terms with two fields at distance one may be assigned to the lower base of the face. Suppress the base index when clear. Write $F=(F_{1j})_{j\ne1}$, and in the formulas set
$$
        c=-2 V a_K,\qquad W=V U_K,\qquad
        A=V D G_4 G_3 d_\perp^*d_\perp
$$
with $A$ acting on transverse link arrays. In the calculations involving $A$, hold the common column fixed. In the mean square (2) sum the following expression times $h^2$ over the bulk. The error is additive, $O(K^{-1/9}+d_r^2)$ after division by $J^3r$ for the whole sum. In particular the full-matrix bounds below are averaged, and we never divide an error by a small mask value.
$$
\begin{array}{ll}
 vv: & E\{|c|^2+2(V c)\cdot F\},\\
 vw: & 2E\{2(V W)\cdot F-c\cdot(T_1-I) W\},\\
 ww: & E|d W|^2+\operatorname{tr}_{0}(A^2).
\end{array}                                                         \tag{7}
$$
Here $W$ has zero first component for $dW$, and $\operatorname{tr}_{0}$ traces the on-site block over links and colors. The right sides can be evaluated on the **free covariance** of CU (1), with any fixed unit column for the averaged result. We give details of the errors and the Jacobian in this assertion.

For $vv$ the action identity ST (2) is exact with scaled covariant difference $\epsilon^{-1}d_L v$. On a transverse bond this difference is
$$
          h c + \epsilon^{-1}(h_{z+e_j}-h_z) u_*+O_2(K^{-1/8})
$$
by (6), the bound on $u^K-u$ and the common-frame estimate. The middle term is orthogonal to $c$ and killed by $V$. Its square costs $O(d_r^2)$. The scalar face coefficient differs from one by $O_2(\epsilon^2)$ and the actual difference has fourth norm $O(K)$. The column in the signed term may be replaced by the common one by Cauchy and the fourth norms. The two Jacobian terms for $v$ alone vanish as before.

For the mixed derivative, hold $v$ fixed. On the face $X_z Y X_{z+e_j}^{-1} L^{-1}$ of ST §2 the first action derivative is exactly $-(d_L v/\epsilon)\cdot F_j$. Differentiating $L$ changes this scaled difference by $2(w_{z,j}/\epsilon)\times\operatorname{Ad}_L v_{z+e_j}$. In $F_j$ the insertions at $Y,L$ give the transported $w$ on plane $i+1$ minus that on plane $i$, divided by $\epsilon$, with error bounded by $C|1-U_p|$ times their scaled lengths. This gives the braces on the second line. The mask derivative parallel to $u_*$ has zero pairing with $(T_1-I)W$. For $ww$ expand each face at fixed velocities. At identity of its holonomy the second action derivative is the square of the signed sum of the four transported scaled velocities. The error is at most $C|1-U_p|$ times the sum of their squares by the product rule on quaternions. This gives $|d W|^2$.

For explicit error bounds, $a_K,U_K$ have fourth norms at most $CK,CK^2$ by coefficient sums. On moving the evaluation one step, path changes cost at most $C\epsilon K^4$ in second norm after transport by CU §1. Replacing $w/\epsilon$ and its neighbors by $h W$ at the respective arguments with one common $h,V$ costs at most
$$
 C\{\epsilon K^4+K^2/r+K^2(\epsilon J^{3/4}+\epsilon K^2)^{1/2}\}
$$
in second norm. Even after multiplying by $K^2$ this is $o(K^{-1/8})$ since $\epsilon\le K^{-70}$ and $J\le\epsilon^{-1-1/1500}$. To pair the error of (6) one needs better than the crude fourth norms. The second norms of $a_K,U_K$ are $O(1),O(\sqrt{\log(2K)})$ respectively by CU (1) and the integrals in §5. The same holds after multiplying by bounded columns. Thus the error of (6) costs $O(K^{-1/9})$ or less. In the retained products summing over $\alpha$ eliminates the common frame pointwise by orthogonality, since the same rotation sends the three basis columns to the three $u_*$. Each product is quadratic in those columns. Now CU (1) applies to the scalar stencils, at cost $O(K^{-1})$, and color isotropy permits a single fixed column. No statistical independence of the frame has been used.

Here is the derivative accounting for (2). Norms of derivative rows below are Euclidean over **all** input links and colors. A frame path has length $O(J)$, with at most $O(\log(2J))$ occurrences of one link by counting the stages. Convex averaging and the chain rule give a deterministic derivative bound $C\sqrt{J\log(2J)}$ per column. The $K$ extra steps in $u^K$ add at most $CK$ by expansion over transported walks. Thus the same bound up to constants holds per row of $\partial v$.

The derivative rows of $w$ consist of the derivative on $B$ and a remainder from differentiating paths and columns. The latter has root mean squared row norm at most
$$
                 C\epsilon K^2(K+\sqrt{J\log(2J)}).
$$
This follows from (4), the preceding path counts and the bounded face moments. In the **active direction-1 columns** it costs only $C\epsilon K^3$, since the original frame $u$ reads none of those links. The derivative on $B$ has no direction-1 columns. Thus the mixed Jacobian trace per base in total, using Hilbert–Schmidt Cauchy over the entire support and dividing by its order $J^3r$, costs at most $C\epsilon K^3\sqrt{J\log(2J)}$. There is no mixed $\operatorname{ad}$ trace since the output directions differ.

For the derivative on $B$ multiply by $\epsilon$ and use the oriented linear incidence at each face with transports to the output. The row error is $O_2(\epsilon K^4)$ by the same path and face comparisons. Its leading row is $h A$ in the common frame, up to the column discrepancy already bounded for $w/\epsilon$. In a trace product both stencils must use the same column and mask. For all reverse entries within $O(K)$ use the same comparisons with the larger mask error $O(K/r)$ before coefficient sums. More explicitly each differentiated face contributes at most a constant times its absolute stencil coefficient, with finitely many incidences. Each forward row and each reverse row has total such weight at most $CK^2$. Thus in the trace the common-frame and mask replacements cost at most $C K^4(\epsilon K^2+\epsilon J^{3/4}+K/r)$ in mean per base. The nonlocal remainder above costs at most its root mean squared row bound times $C K^2$ plus its square by full matrix Cauchy. The $\operatorname{ad}_w$ term costs $O(\epsilon K^4)$ per base. This proves the last term of (7), including the sign of the trace.

Discard in these bulk evaluations the $O(K)$ rows in each time boundary region including stencil margins. There $vv$ costs $O(K^2)$ per base by §3, the other action terms cost at most $C K^4$ by the same fourth norms and exact face formulas. The local derivative trace costs at most $C K^4$ by row weights, with the global derivative remainders already paid. Thus the extra cost divided by $J^3r$ is $O(K^5/r)$. At spatial mask edges use the Lipschitz bound including zero values, with $O(J^3r)$ sites in all. For reverse derivative entries at zero mask, the same $O(K/r)$ comparison applies. No changes of variables are made across the central row by the corrections.

## 5. Cancellation

Use normalized Fourier measure over $(k,q)\in[-\pi,\pi]^4$, $k$ along direction 1. Write
$$
 \omega=\sum_{j\ne1}|e^{iq_j}-1|^2,\quad
 \lambda=\omega+2-2\cos k,\quad
 P_3=I-D_q D_q^*/\omega,\qquad D_q=(e^{iq_j}-1)_{j\ne1}.
$$
Realize the comparison curl as $d$ of a potential with covariance $I/\lambda$ in all link and color coordinates. This gives exactly CU (1) by multiplication. Write $a$ for the projection by $P_3$ of the transverse potential. Thus the projection of $F$ is $(T_1-I)a$ and
$$
 a_K=f_3 a,\quad W=f_4 f_3 V D a/\lambda,\quad
 A=f_4 f_3 V D P_3/\lambda,\qquad
 f_3=1-(1-\tau\omega)^K,\quad f_4=1-(1-\tau\lambda)^K .
$$
Null-frequency choices have zero measure. The second moment of $a$ is finite. For $W$ or $U_K$ bound the integral by $C\int \min(1,K\lambda)^2/\lambda^2$, which is $O(\log(2K))$ in dimension four. In the energy of $W$ a further factor $\lambda$ enters. Throughout (7) one may put $f_3=f_4=1$ **in the resulting integrals** at error $O(K^{-1/2})$. Indeed the products of $W$ against $F$ only read the projected $F$. All resulting integrands are bounded by $C/\lambda$ using $|D(k)|^2=4\sin^2 k\le4\lambda$. For either omitted tail use $e^{-cK\omega}$ and $1/\lambda\le1/\omega$, integrable in three transverse dimensions, at the stated cost. This replacement is not an assertion that the uncut $W$ has finite variance.

With the cutoffs removed write $I_1=\int\cos k/\lambda$. The first line of (7) becomes
$$
          4 E(Va)\cdot(V T_1 a)=16 I_1 .
$$
Indeed $\operatorname{tr}P_3=2$ and $\operatorname{tr}V^*V=2$. Before the outer factor two the mixed line is
$$
 2E\{(V W)\cdot(T_1-I)a+(V a)\cdot(T_1-I) W\}
                =-2E W\cdot V D a=-2L ,
 \qquad L=16\int\frac{\sin^2 k}{\lambda^2}.
$$
These equalities of quadratic integrals use $V^*=-V$ and $T_1^*=T_1^{-1}$. In the last line of (7) the action term is $L$ since $W$ is divergence free as a four-dimensional form. The trace is also $L$ since $VD$ is self-adjoint, commutes with $P_3$, and $P_3$ is a projection. For each $\omega>0$ integrate the derivative of $\sin k/\lambda$ over the circle, giving $2\int\sin^2 k/\lambda^2=I_1$ after integration in $q$. The total is
$$
                      16 I_1-4 L+2 L=0 .                            \tag{8}
$$
Omitting the derivative of the correction in the Jacobian would give a negative answer.

## 6. Return to the two halves

From (2), (7) and (8), the sum of the three unscaled squares is at most
$$
                 C J^3r\,(d_r^2+K^{-1/9}).
$$
Here $K^{-1/9}=O(\epsilon^{1/630})=O(d_r^2)$ by the chosen upper on $J$. Restore the square factor $\epsilon^2/J^2$ to obtain $CJ/r$. Conditional on row zero and the opposite row the two half scores are iid by the reflected construction. Their sum is the full score since only $D_\alpha$ acts at zero and it has zero divergence. Consequently the full second moment dominates the sum of the two second moments. This proves (1) for each direction. The velocity estimates follow from (5) and §3.

Only a derivative at zero has been estimated. A uniform finite-displacement entropy or an acceptance probability does not follow from this calculation. The mass-gap use of (1) is to constrain the possible rate from above.

# RW68. A spatial Wilson reading at one time

19 December 2026 UTC. Input a935a1c74. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent verification open.

Use ordinary isotropic four-dimensional SU(2) Wilson tori with probability Haar and the half trace. Put $\lambda=\sqrt\beta$. Let $m$ be large dyadic, $L=\log(2m)$ and
$$
                   \lambda\ge C_0 m^2 L^2 .                         \tag{1}
$$
All periods are even and at least $C_1 m$. We will choose the absolute constants large. The aim is a reading of one row whose **actual Wilson current** has an accessible test in the full starting row.

## 1. Definition and statement

Choose a smooth nonnegative nonzero bump $b$ strictly supported in $(-1,1)^3$. About the center of a spatial cell of side $4m$, let $f$ have just spatial component $12$ with coefficient $m^{-1} b(x/m)$ in centered coordinates. Set $w=C_s^* f$ for the spatial curl $C_s$, so
$$
 \operatorname{div}_{s}w=0,\qquad
 \|w\|_\infty\le C m^{-2},\quad
 \|w\|_{\ell^2}\le C m^{-1/2},\quad
 \|w\|_{\ell^1}\le C m .
$$
For sites of the cell use the spatial dyadic descents of IN68 from its lower corner, in coordinate order within each generation. Let $G_x$ be the path to $x$, $V_e=G_x X_e G_{x'}^{-1}$ for $e=(x,x')$ a spatial link. Use at each time
$$
 Z_t=\lambda\sum_e w_e\operatorname{Im} V_e,\qquad
        B_t=\Phi(Z_t),\qquad \Phi(z)=\sin(|z|)/|z|,\quad \Phi(0)=1 .
$$
The scalar is continuous, gauge invariant and bounded by one. For any prescribed small error $\eta>0$, and for $a=2,4,6$,
$$
 \left|E B_0 B_{am}
         -e^{-v_\infty}\frac{\sinh c(a)}{c(a)}\right|\le\eta,\qquad
 c(a)=\int_{\mathbb R^3}\frac{p_1^2+p_2^2}{2|p|}|\widehat b(p)|^2
               e^{-a|p|}\frac{d^3p}{(2\pi)^3},\quad v_\infty=c(0).   \tag{2}
$$
Here $C_1,C_0$ and then the lower threshold on $m$ may depend on $b,\eta$. The estimate also holds at any fixed finite list of nonnegative integer $a$. In particular, with constants fixed once,
$$
          E B_0(B_{2m}-2 B_{4m}+B_{6m})\ge c_*>0 .                  \tag{3}
$$
Indeed $c$ is a Laplace transform of positive mass away from zero, and the strictly positive even powers in the series of $\sinh c/c$ have strictly positive second differences. This is a statement about the actual thermal law at all larger sizes.

## 2. Uniform path moments and the spatial curl

Take an outer dyadic radius $R=K m$ for a large fixed dyadic $K$, with all periods at least $4096R$ and $\lambda\ge R^2$. First, for every fixed $q\ge2$ and rectangles with sides $a,b\le64R$,
$$
              \|1-U_{\rm rect}(a,b)\|_q\le C_q\sqrt{ab}/\lambda .    \tag{4}
$$
To see this, repeat [IN68 §2](interior68.md) at the radius $m'=2^{\lfloor(3/4)\log_2 R\rfloor}$ used in its §4. Use its already proved (5) for the neighboring and shell path changes at this smaller radius. Exactly as in §4 there, the grid mean neighbor cost is $C_q\log(2R)/\lambda$ before the stencil sum. The paired shell needs no unpaired remainder. This gives (3) of IN68 with $D_q\le C_q((m')^{-3/2}+m'\log(2R)/\lambda)\le C_q/R$. Both distances to the intervening pin in its martingale argument exceed $128m'$. Apply that argument with $a,b\le64R$, using $R D_q+q R^2/\lambda\le C_q$. The fixed moment orders needed in the smaller calculation are available for large $R$. This proves (4) without a thermodynamic limit.

For edge direction $i$ the smallest common cell side $a_i(x)$ of its endpoints depends only on $x_i$. The number of sites with that side $a$ along the axis is at most $C m/a$. By sorting segments using (4),
$$
              \|1-V_i(x)\|_q\le C_q a_i(x)/\lambda .
$$
In particular a face with edge directions $i,j$ has the same scale on its two $i$ edges and likewise on its $j$ edges. We claim
$$
 \left\| Z_t-\sum_x f_{12}(x)\operatorname{Ad}_{G_x}
                 \lambda\operatorname{Im}U_{12}(t,x)\right\|_q
                           \le C_q m^2 L^2/\lambda .                \tag{5}
$$
For detail let $A,B,C,D$ be the four forward links in the common frame in the order $U=ABC^{-1}D^{-1}$. Write $u=|1-U|$, $i'=|1-A|+|1-C|$, $j'=|1-B|+|1-D|$. Then
$$
 |\operatorname{Im}U-\operatorname{Im}(A+B-C-D)|
                            \le C'(i' j'+u(i'+j')) .
$$
Indeed $AB-DC=(U-1)DC$, and $AB-DC-(A+B-C-D)$ consists of two products of perpendicular defects. This identity avoids any same-direction square. Hölder, H17.3 and the separate counts of the two coordinates give $\sum_x a_1(x)a_2(x)\le C m^3 L^2$. Use the factor $\lambda/m$ and counting adjunction to get (5).

## 3. A fixed grid in the summed error

Work on the $O(R)$ patch about the first packet with one fixed side-$16R$ hierarchy. Align a side-$4m$ spatial cell at both times with the prescribed spatial cell. Use the actual four-dimensional descent paths. Within the spatial row the temporal steps of these paths need not be common to all sites. To have exactly the prescribed reading, on each specified row and within its side-$4m$ spatial cell route through the corresponding side-$4m$ spacetime lower corner, **then go first to that time at the spatial corner**, then follow the prescribed spatial descent. This inserts just a common prefix for the reading. The two rows may lie in the same spacetime cell. Each path is a bounded number of monotone pieces with sum of square roots of straight lengths $O(\sqrt R)$. The exceptional neighboring pairs can be charged at size $O(R)$ on a bounded number of three-dimensional planes. Elsewhere retain the dyadic neighbor size. The patch can be centered to within $4m$ by choosing the outer corner on the aligned sublattice. Take $K$ large enough for all the supports.

Here is the fixed-grid version of [PR68](product68.md) needed below. For neighbor errors in EP68 §2 with stencil weights bounded by $C L/m$ on this patch, the total second norm is at most
$$
                              C_K m^2 L^2/\lambda .                 \tag{6}
$$
Indeed write $s_y$ for the largest local dyadic seam size within a bounded distance of $y$, using $O(R)$ on the exceptional planes and their bounded collars. On every ball of radius $1\le u\le C R$ one has
$$
                     \sum s_y\le C u^3(R+u\log(2R)).
$$
At each scale $a$ count at most $C u^3(1+u/a)$ sites by intersecting the ball with the child seams and sum with weight $a$. In (5) of PR68 the coefficient envelope at $y$ is now at most $C L s_y/(m\lambda)$ by its §4. Its sum is $O_K(m^3L^2/\lambda)$. The contribution of $W_y$ fits (6) since $m \sqrt{\log(2R)}(m')^{-3/2}$ is bounded. Convolution with the kernel $k$ there has supremum at most $C_K L^2/\lambda$, by summing the ball bound times $u^{-3}$ over doubling radii. Its counting second norm is bounded by (6). The contraction of derivatives in PR68 (6) and the divergence of the original link directions cost at most $C_K m^4 L/\lambda^2$ in total by the $O_K(m^3 L)$ stencil sum. The terms with at least three chords cost $C_K m^3 L/\lambda^2$. This proves (6), including the errors of both link and cube incidence. There is no random shift of the reading.

## 4. A source on one time slice

Let $f^{(4)}$ consist of the spatial $f$ at one or both chosen times with arbitrary unit color at each, and write $Y=\langle f^{(4)},F^G\rangle$ with the paths just specified. Take
$$
 g=\chi(\cdot/R)G,\quad h=d_{\rm c}^*(g*f^{(4)}),\quad
 l=d_{\rm c}(g*f^{(4)}),\quad \psi=\mathbf1_0-\Delta g .
$$
Here $G$ without an index is the infinite scalar lattice Green function. Both stencils have supremum $C_K L/m$, by summing $(1+|z|)^{-3}$ over a three-dimensional slice. On the sources $d_{\rm c}h$ equals $P f^{(4)}$ for $P=d_{\rm c}d_{\rm c}^*\Delta^{-1}$ since the cutoff is one on all the differences of points of their supports, with margin.

The identity (4) of IN68 now gives
$$
       Y=\mathcal D a_h+\langle\psi*f^{(4)}, F^G\rangle+E,\qquad
                       \|E\|_2\le C_K m^2 L^2/\lambda,              \tag{7}
$$
where $a_h$ uses the $h$ colors transported to the varied links. We need the shell in (7) with an absolute error small as $K$ grows. Each weight is bounded by $C m^2/R^4$ with two further differences costing $C m^2/R^6$. Use axis 1 as time for the 12-faces. Pair the weights across all times by the $w_t$ formula in IN68 §4. The residual has absolute sum at most $C m^2/R^2$. Changing to the time and row paths of [EP68 §3](endpoint68.md) costs at most $C m^2\log^{3/2}(2R)/\lambda$ by PR68 (3) multiplied by $m^2$, since the shell path comparisons use the general $O(R)$ size, even on a fixed grid. The paired sum has second norm at most $C m^2/R^2$ by the one-row and even-lag estimates in EP68 §3. In applying the even-lag argument across both sides, use a longer constant-weight sum, for instance $32R$ even rows, covering twice the largest lag. All these comparisons fit the periods. Thus the shell costs $C/K^2+C_K m^2 L^2/\lambda$.

With the scaled derivatives of IN68,
$$
            E|\langle a_h,\partial Y\rangle
                          -\langle P f^{(4)},f^{(4)}\rangle|
                                     \le C_K m^2 L/\lambda .
$$
In fact per scaled face the direct insertion gives $d_{\rm c}h$ up to mean error $C R\|h\|_\infty/\lambda$ by W10.6 for the relative transports and H17.3 for the final holonomy. Varying the two path factors costs at most $C R\|h\|_\infty |1-U_p|$ by commutation. Sum against $\|f^{(4)}\|_1\le C m^2$. The absolute value estimate permits multiplication by any phase. In (7) multiply by $\exp(itY)$ and integrate by parts. For $0\le t\le1$ the characteristic function satisfies the scalar Gaussian equation with variance $\langle P f^{(4)},f^{(4)}\rangle$ and error at most $C/K^2+C_K m^2 L^2/\lambda$. The integrating factor gives the same error at one. One may also multiply by a bounded exterior variable of modulus at most one supported outside the patch of radius $40R$, since no varied link meets that exterior. In this case the Gaussian term is multiplied by its mean.

The scalar multiplier of the projection on the spatial component is $(|e^{ip_1}-1|^2+|e^{ip_2}-1|^2)/\sum_{j=0}^3 |e^{ip_j}-1|^2$. The spatial transform of $f$ at $\xi/m$ divided by $m^2$ tends to $\widehat b(\xi)$ and is uniformly rapidly decreasing on the scaled fundamental cube by differencing. After scaling all four frequencies by $m$, the multiplier is bounded by $C|\xi|^2/(|\xi|^2+\xi_0^2)$, with $\xi$ spatial. This is integrable in time frequency with integral $C'|\xi|$. Dominated convergence and the time Fourier integral give exactly $c(a)$ for the scalar cross covariance and $v_\infty$ on the diagonal.

Average over two independent uniform unit colors. Each phase yields the sinc of its packet after this averaging, removing any common prefix, and the dot product is uniform on $[-1,1]$. By (5) and bounded first derivative of $\Phi$ this proves (2), choosing $K$ first, $C_1$ for room, $C_0$ for the errors and then $m$ large. For one reading the exterior version gives
$$
       E|E(B_0\mid\mathcal E)-e^{-v_\infty/2}|\le\eta                \tag{8}
$$
by taking the sign after averaging. The order of choices is important. At fixed $K$ the shell bound alone has an error of order $K^{-2}$.

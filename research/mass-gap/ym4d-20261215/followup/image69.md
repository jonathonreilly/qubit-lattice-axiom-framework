# IM69. A Wilson face above a fixed spatial row

19 December 2026 UTC. Input f2ed10641. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Use the ordinary isotropic four-dimensional SU(2) Wilson torus, probability Haar and action $\lambda^2\mathcal A=\beta\sum_p(1-\operatorname{Re}U_p)$ in half trace. Use the scaled left derivatives $\partial=X_{\rm left}/\lambda$ and their weighted adjoint $\mathcal D$ in the **unconditioned** law as in [PR68](product68.md). Write $F_y=\lambda\operatorname{Im} U_y$ for a positive face with base $y$, including its orientation in the label. All the estimates below are in the actual law. We write $\lesssim$ allowing fixed powers of $J=\log(2\lambda)$.

Take $\lambda$ large and
$$
       \sqrt\lambda\le R\le\lambda^{2/3},\qquad
       T\asymp\sqrt\lambda,\quad D\asymp\lambda^{1/3}
$$
with $T,D$ dyadic. All periods are even and at least a sufficiently large fixed multiple of $R$. Constant enlargements of lifts and path lengths are understood in fixing this margin. Let $X$ be the complete row at time zero and $o$ a vertex on it. Use positive faces at times $a\ge0$ in the forward half-space at distance at most $C D$ from $o$. Distances in estimates may use the maximum norm. Put $h_y=1+|y-o|$.

For **each** such face there is a path $P_y$ from $o$ to its base, within $O(h_y)$ of $o$, of length $O(h_y)$, and a decomposition
$$
 \boxed{\displaystyle
 L_y=\operatorname{Ad}_{P_y} F_y=B_y(X)+\mathcal D a_y+W_y,\qquad
 \|W_y\|_2\lesssim\lambda^{-1},\quad \|B_y\|_q\lesssim1
                      \quad(2\le q\le C_0 J).}                    \tag{1}
$$
Here $C_0$ is any fixed constant. The field $a_y$ is supported on varied links in the forward patch of radius $O(T)$ **excluding all spatial links at zero**. Each block is a scalar kernel bounded by $C K(b-y)$ times an orthogonal transport, $K(z)=(1+|z|)^{-3}$. On a link within $l$ of $o$, the transport path after cancellation lies within $O(h_y+l+1)$ of $o$ and has that length bound. All paths have $O(J)$ straight runs and a bounded number of monotone pieces. For a bottom spatial face use $B_y=L_y$ in any such bottom path, $a_y=W_y=0$. The other paths are specified below. The individual path choice will matter when summing many faces into a short loop.

## 1. Unconditional estimates used inside the proof

The inputs are the elementary face tails [H17.3](heat17.md), the perimeter estimate [SR40 (1)](surface40.md) and the unrestricted centered singleton [CT34 §6 (8)](collar34.md). In particular for a loop of $O(J)$ runs in a box of side $l\le C R$ the scaled chord has norm $\lesssim\sqrt l$ through every needed fixed multiple of order $J$. Sort the runs by axis preserving order within each axis. The interchanges use $O(J^2)$ rectangles, each within that margin. This argument also applies after canceling a common prefix up to conjugation.

For clarity the unrestricted singleton at each $z$ has the form
$$
         F_z=\mathcal D b_z+Q_z,\qquad \|Q_z\|_2\lesssim\lambda^{-1}.
                                                                    \tag{2}
$$
Use the three centered tree insertions of [H37 §2](heat37.md) at radius $T$. Rotate their output back from their common root to $z$. The differentiated rotation contributes at most $C/\lambda$ to the error since the absolute kernel sums on its path are bounded. Thus each block of $b_z$ uses a scalar $k_z(b)$ times a transport from $z$ to the tail of $b$, with
$$
 |k_z(b)|\le C K(b-z)\mathbf1_{\{|b-z|\le CT\}},\qquad
 |d_{\rm c} k_z(c)|\le C(1+|c-z|)^{-4}
$$
for the **ordinary** curl on faces $c$. These are the cut Green bounds in H37. The centered offset ensures that paths from $z$ to insertions within $l$ have length $O(1+l)$ after cancellation. For any fixed $c_0$ the same second-norm bound on $Q_z$ works up to order $2+c_0/J$, by interpolation with a polynomial pointwise bound in $\lambda$ from the finite kernel and compact links. We use this observation throughout for products with logarithmic moments. Nothing in (2) asserts that these variations avoid a pin.

Here are two consequences for scalar entries of $\sum_z w_z A_z F_z$, with $A_z$ a color map, $w_z$ deterministic, taking absolute weights over repetitions. Write $K_T$ for the truncated majorant above. The product rule gives
$$
   A_z Q_z+\mathcal D(A_z b_z)+(\partial A_z):b_z                 \tag{3}
$$
per entry before weighting. For $A_z$ a transport along a path of length $O(R)$ as above, its scaled gradient is bounded by $C\sqrt R/\lambda$ by bounded multiplicity. The last term is bounded by $C/\lambda$ by summability of $K$ on each path. Consequently
$$
 \left\|\sum w_z A_z F_z\right\|_2
                   \lesssim \|w\|_{\ell^2}+\lambda^{-1}\|w\|_{\ell^1}. \tag{4}
$$
To justify the divergence bound here use the exact square [H37 (8)](heat37.md) for $b=\sum w_z A_z b_z$. The counting second norm of its entrywise fourth norms is at most $C\|K_T*|w|\|_{\ell^2}\le C T\|w\|_{\ell^2}$. The scaled gradient has Hilbert–Schmidt second norm bounded by this last majorant times $C\sqrt R/\lambda$. This pays for the reverse gradient product, and Cauchy with the extra $1/\lambda$ pays for the one-link bracket. In the action Hessian replacing the final face by identity costs $\lesssim T^2\|w\|_{\ell^2}^2/\lambda$ by the face fourth moment. The remaining Hessian is the squared transported curl. In each summand rotate all insertions around a face into that summand's inner frame. Its ordinary curl contributes $\lesssim\|w\|_{\ell^2}$ in second norm by the logarithmic first norm of the curl kernel. The mismatch of transports around this face costs $\lesssim\sqrt T/\lambda$ in fourth norm per insertion by SR40. Summing with $K_T$ thus costs $\lesssim T^{3/2}\|w\|_{\ell^2}/\lambda$. These bounds give (4), since $T\asymp\sqrt\lambda$. This is the local deterministic list estimate used also in [CW40 §1](carry40.md).

For a smooth matrix $A_z$ of size $\lesssim b$ at order $C_0 J$ and scaled gradient of second norm $\lesssim b$, the divergence term alone in (3) satisfies the simpler bound
$$
        \left\|\mathcal D\sum_z w_z A_z b_z\right\|_2
                        \lesssim b\|K_T*|w|\|_{\ell^2}.             \tag{5}
$$
Indeed use [PR68 (4)](product68.md) and the gradient bound $C\sqrt T/\lambda$ on the rotation in $b_z$. The residual in (3) costs $\lesssim b\|w\|_{\ell^1}/\lambda$. The contraction must still be counted separately. All of (2)–(5) are estimates in norm only. In particular the divergence in (3) is never dropped under a conditioning in this calculation.

## 2. Images and boundary

Use [SH67 (3)](shell67.md)'s even cut scalar Green function $g$ at $T$, with $\psi=\mathbf1_0-\Delta g$. Translate spatial coordinates to the marked base $y=(a,0)$. Use just the marked component of a two-form $H$:
$$
 \begin{array}{ll}
 H_{0i}(t,x)=g(t-a,x)+g(t+a+1,x) &\text{for an electric face},\\
 H_{ij}(t,x)=g(t-a,x)-g(t+a,x) &\text{for a spatial face at }a>0 .
 \end{array}                                                       \tag{6}
$$
Thus $H_{0i}(-1)=H_{0i}(0)$ or $H_{ij}(0)=0$ respectively. In either case $h=d_{\rm c}^*H$ vanishes on the spatial links at zero. Both $h$ and $l=d_{\rm c}H$ are bounded on the forward side by $C K(\cdot-y)$, and the two image errors in $\Delta H$ have size $O(T^{-4})$.

Choose a side-$64T$ dyadic hierarchy with $y$ at offset $\lfloor64T/3\rfloor$ on every axis. Follow lower corners in coordinate order within each generation, clamping time to zero below the bottom as in [WA67 §2](ward67.md). Use the inverse descent to $o$ followed by the descent to each vertex. This defines $P_y$ and the frame throughout this particular calculation. All bottom paths use only $X$. At each dyadic side $u\ge4$ the marked coordinate is a distance at least $c u$ from the faces of its cell up to an additive unit, by the binary digits of $1/3$. Thus nearby vertices share a prefix down to a cell of side $O(1+\text{distance to }y)$, also after clamping. This proves the stated length bounds. A positive varied link cannot be in the path to its own tail, since the inverse descent uses only $X$ and the other descent is monotone.

Use $F^P$ for all faces in these frames. Sum
$$
 \langle h,d_{\rm c}^*F^P\rangle+\langle l,d_{\rm c}F^P\rangle
$$
over the forward links other than bottom spatial links and over cubes based at nonnegative time. For every electric face at nonnegative time and every spatial face at strictly positive time the coefficient is the full $\Delta H$. Indeed all its contributing cubes are present and the only omitted incident link coefficients are zero. For a bottom spatial face define $b_{\rm bot}$ to be its coefficient in this sum. Only the bottom of a temporal cube can contribute, so it equals $-l_{0ij}(0,x)$ in increasing orientations. This fixes $B_y=-\langle b_{\rm bot}, F^P_{\rm bot}\rangle$. Its norm bound follows from the $O(J)$ absolute sum of $K$ on that three-dimensional plane. The shell from the two $\psi$ terms costs $\lesssim T^{-2}+\lambda^{-1}$ by (4), which permits the actual restrictions of the image supports.

Subtract $\mathcal D a_y$ with scalar field $h$ in the indicated frames on the varied links. The preceding path observation makes the ordinary frame divergence zero. For the link part moving the inserted generator around the face gives the signed counting incidence with an additional rotation by a bounded word of neighboring framed links. For a cube compare the two orders of adjacent swaps reversing three steps, as in [EP68 §2](endpoint68.md). The difference of the two products of the three transported ratios vanishes. Its linear imaginary terms give the signed cube incidence with such rotations. Quadratic imaginary terms give cross products of imaginary faces. A term containing an extra real defect or at least three chords costs $O(\lambda^{-2})$ in second norm after scaling, by H17.3 and $1-\operatorname{Re}U=|1-U|^2/2$. In particular the error left after subtracting the divergence is a sum with these bounds:
* weights $|w_z|\le C K(z-y)$ and bounded multiplicities,
* summands $\lambda^{-1}C_z F_z^P$, with $C_z=\lambda f(V)$, $f$ smooth, $f(I)=0$, in boundedly many framed links $V$ within bounded distance of $z$,
* total additional second norm $\lesssim T/\lambda^2$.

Here the first variation of $f$ is a sum of cross product matrices in the link variations. This follows from $\operatorname{Ad}_{\exp v}=I+2[v]_\times+O(|v|^2)$ and the displayed cube product description. An extra face in a cross product is itself a local word. Extra unit rotations on that product are included in $f$.

## 3. Size of the local sum

In a dyadic shell $1+|z-y|\asymp r$ let $s_z$ be the smallest common dyadic side for a fixed enlargement of the word at $z$, using only vertices in the closed half-space. Then $s_z\le Cr$ and the count at side $s$ is at most $C r^4/s$ by counting sites within bounded distance of a child seam. Enlarging constants covers the first shell. In particular
$$
 \sum |w_z|s_z\lesssim r,\qquad
         \||w|\sqrt{s}\|_{\ell^{4/3}}\lesssim1                    \tag{7}
$$
on each shell. By SR40, $C_z$ costs $\lesssim\sqrt{s_z}$ at logarithmic order. Its scaled gradient has second norm $\lesssim\sqrt{s_z}$ by differentiating the short suffixes after prefix cancellation. A common conjugation has scaled derivative $O(\sqrt T/\lambda)$ multiplying a deviation of size $\lesssim\sqrt{s_z}$. These estimates also hold after multiplying by the path rotation at $z$.

Apply (3) to $C_z F_z^P$ **before** the factor $1/\lambda$. The residual costs $\lesssim r/\lambda$. For the contraction, derivatives of path rotations cost $\lesssim\sqrt{s_z}/\lambda$ by the absolute path sum of $K$, including common-prefix commutators. At a short suffix insertion in $C_z$ compare the generator to the one at $z$ carried by the inner tree of (2). The loop lies in a box of side $O(s_z)$ after cancellation since the inner offset is centered at $z$. The aligned derivative at identity acts on its own color by cross product and vanishes. Replacing the relative transport and undifferentiated local links by identity therefore costs $\lesssim\sqrt{s_z}/\lambda$ per weighted path sum. This includes an inverse step by using the prefix through that step. Thus the whole contraction costs $\lesssim r/\lambda$. Finally (5) with varying sizes bounds the divergence by
$$
              C J^C\|K_T*(|w|\sqrt{s})\|_{\ell^2}\lesssim1
$$
using (7) and Young with both factors in $\ell^{4/3}$. Summing the dyadic shells and reinstating the factor $1/\lambda$ proves (1). No conditional bound uniform over exceptional bottom rows is needed.

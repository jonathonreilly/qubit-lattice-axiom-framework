# MX175i. Two different directions of Wilson motion at the Maxwell cost

23 December 2026 UTC. OpenAI Codex. Working argument using [JM173i (2)–(7)](adapt173i.md), [MS174i §2](mask174i.md), [XR174i §§2–4](range174i.md) and [LT174i §§2–3](late174i.md). Independent reconstruction needed. This estimate concerns scores on the original probability law. It does not use a Gaussian comparison for the law on a physical box.

## 1. Statement

Use any local thermodynamic limit of ordinary isotropic four-dimensional SU(2) Wilson periodic cubes at each fixed coupling, with probability Haar and exponent $\beta$ times the sum of real quaternion parts of positive plaquettes. Write $\epsilon=\beta^{-1/2}$. Take
$$
        m\to\infty,\qquad m\le C\beta^{1/2+\sigma},\qquad 0<\sigma<1/288 .
$$
Lengths are in units of $m$ lattice steps. Fix one unit color at a remote common vertex, two distinct coordinate directions $i,j$ and real smooth compactly supported scalar profiles $h,k$ in four dimensions. A motion in direction $i$ has leading left velocity $\epsilon h(x/m)/m$ times the transported color at the base of link $(x,i)$. The error in units $\epsilon/m$ tends to zero in second norm uniformly in the link. The other links have only such errors. Use coordinate paths from the remote vertex to specify this comparison.

We can realize the **sum** of the two motions, with the second using $j,k$, so that for its action-minus-divergence score $s$,
$$
 \lim E s^2 =
     \int_{\mathbb R^4}|d(h\,dx_i+k\,dx_j)|^2
    =\int \left(\sum_{a\ne i}|\partial_a h|^2+
                \sum_{a\ne j}|\partial_a k|^2-2\partial_j h\,\partial_i k\right). \tag{1}
$$
Here is the precise averaging convention. One may use an independent auxiliary choice of a translated and reflected construction, carrying the vertex with it. First take the cutoff limit along a further subsequence of any given sequence, then the limits of finite averages specified in §4. The response assertion is for each fixed choice before those outer limits. Equivalently one can diagonalize for any fixed finite list of responses. All uses of integration by parts are at fixed auxiliary choice. No improvement of the variance by conditioning on that choice is asserted. There is no requirement to differentiate through its selection.

## 2. Directional scores on a common domain

Pass to a subsequence with $\epsilon m\to0$ or $\epsilon m$ bounded below. On a physical box of arbitrarily large **fixed** size leave room around the profiles for all stencils. Choose a common root outside every coordinate projection of the enlarged support, at distance $O(m)$ in lattice units. Use separate JM frames for each direction. Reach the plane of fixed coordinate $x_i$ on the root line parallel to $i$, then use the dyadic three-dimensional interpolation **on that plane**, with mesh a dyadic comparable to $m$ and a sufficiently large fixed number of coarse cells. Equivalently take one larger dyadic box based at a corner. Coarse corners are reached in coordinate order. The entire transverse grid may be used, with no seam or half weights. In particular no reflection in an internal row is needed. Use $h(x/m)$ instead of the product taper and $\theta=\epsilon/m$. Let $s_i(h)$ be the score of this field. All frame choices are held fixed as $h$ varies.

If $\epsilon m\to0$ use the uncorrected parallel motion. Otherwise take (5) of JM throughout, with $K=\lfloor\epsilon^{-1/18}\rfloor$, no cap. Use the same $h(x/m)$ on every output from base $x$, including the transverse correction. The estimates needed here are
$$
 \begin{split}
       E s_i(h)^2 &\longrightarrow \sum_{a\ne i}\|\partial_a h\|_2^2,\\
       \sup_x E\|\partial v^i_x\|_{\rm HS}^2
                   &\le C\{m\log(2m)+K^4\}.                              \tag{2}
 \end{split}
$$
The second line concerns all the output rows at $x$ **before** $\theta$ and the mask. Use $K=1$ there for the uncorrected case. Derivatives are with respect to all input links. The first line also holds for converging smooth profiles on fixed support with bounded first and second derivatives and convergence in that norm.

Here are the details of the substitution in the single-direction estimates. At each fixed cutoff one can differentiate the finite conditional Wilson density including the Haar Jacobian with all outside links held fixed, since the field is smooth and moves finitely many links. This gives JM (2), and its polarization for two different motions. The uncorrected derivative vanishes on active columns. The scaled parallel gradient is the sum of $h c^0$ bounded in second norm, and the mask difference divided by $\epsilon$ times a transported column of length tending to one in second norm, by JM (3) and the corner comparison. As in MS §2 the signed face term costs $O(1+d_m)$ per base with $d_m=(\epsilon m)^{-1}$. The coefficient of the mask square differs from one by $o(1)$ in first norm. The total factor $\theta^2 O(m^4)=O(d_m^{-2})$ leaves only
$$
             m^{-2}\sum_{x,a\ne i}
                   |h((x+e_a)/m)-h(x/m)|^2 .
$$
This converges to the first line of (2).

For the corrected case use XR (5)–(6) at bulk sites, with $d_m=O(1)$ and $m$ in place of the comparable frame size in all counts. The mask on an incident edge differs by $O(1/m)$, inside a reverse stencil by $O(K/m)$. The coefficient of the mask difference in the parallel gradient may again be kept as the common transported unit column. It is orthogonal to the skew terms in XR §3. Errors from $h$ itself multiply the estimates there by fixed constants, since it enters the remaining quadratic terms as $h^2$ and the block argument accepts bounded weights. All sites are bulk sites, including the collar on which $h$ is zero. The $K^4$ blocks have total covering volume $O(m^4)$. In the determinant the original frame still reads no moving parallel column. For a rectangle exponent $1/2+\rho$ with $72\sigma<1/4-\rho/2$, $0<\rho\le0.01$, LT gives a remaining error per unit volume, before scaling, at most $C K^{-1/4+\rho/2}\sqrt{\log(2K)}$. Multiplying by $O(d_m^{-2})=O(K^{72\sigma})$ gives $o(1)$. Thus the same square remains. These comparisons require only the bounds on the profiles just specified. The one-column estimate of XR is important.

Finally a path of length $O(m)$ with $O(\log(2m))$ visits per link gives derivative row norm $O(\sqrt{m\log(2m)})$ by counting, also after convex averaging. The extra $K$ walk steps add $O(K)$. For the scaled-face stencil in the transverse correction the incidence term costs $O(K^2)$ and differentiating transports or columns costs $O_2(\epsilon K^2(K+\sqrt{m\log(2m)}))$ by JM §4. This proves (2). The response statement follows from the corner estimates, $O_2(\epsilon K)$ walk change and $O_2(\epsilon K^2)$ transverse velocities in these units. Sorting paths of a bounded number of coordinate runs or the dyadic paths of [SP174i](space174i.md) has vanishing cost by the rectangle bound, so the order of coordinate transport in that statement is immaterial.

## 3. Two coordinate differences in the mixed term

Put $B_m(h,k)=E s_i(h)s_j(k)$ and let $X_a$ multiply a profile by its physical coordinate $x_a$. Write
$$
         D_a B(h,k)=B(X_a h,k)-B(h,X_a k).
$$
Thus $D_iD_j$ inserts $(x_i-y_i)(x_j-y_j)/m^2$ at the two **output bases** $x,y$ in lattice units. We claim
$$
                     D_iD_j B_m(h,k)\ \longrightarrow\ \int h k .          \tag{3}
$$
This insertion is made algebraically in the polarized JM (2), before any estimates. Taking absolute values of the unmodified mixed trace would be too expensive.

* A Jacobian trace pairs a derivative at output $x$ with the reverse derivative at $y$. Outside the root line, every input to the first row has $i$ coordinate within $O(K+1)$ of $x_i$. This includes every interpolation path, since it is transverse, and the paths used to evaluate the translated stencils. The root line is disjoint from all moving outputs of the other motion by the choice of vertex. The reverse derivative gives the same restriction on $y_j-x_j$. Thus on every contributing pair the insertion costs $O((K+1)^2/m^2)$. By Hilbert–Schmidt Cauchy and (2) the trace after insertion is bounded by
$$
             C\epsilon^2(K+1)^2\{m\log(2m)+K^4\}=o(1).
$$
The on-link commutator trace has equal output bases, so vanishes. This argument does not require that the derivative rows be local in the other two coordinates.
* The frozen action Hessian couples only bases on a common face. Its size before multiplying velocities is $O(\beta)$ per pair, and the insertion is $O(m^{-2})$. With $\theta^2 O(m^4)$ this leaves bounded total cost. We can therefore discard velocity errors by second-norm Cauchy. Move the two retained columns to the face base. They agree up to $o(1)$ in second norm by the rectangle comparison. The plaquette is $1+O_2(\epsilon)$, so the Hessian divided by $\beta$ gives the product of oriented incidences up to vanishing integrated error. Indeed at identity the quadratic form is the squared length of the signed sum of the transported insertions.
* For a face based at $a$ in order $i,j$, the $i$ bases are $a,a+e_j$ with signs $+,-$, the $j$ bases $a,a+e_i$ with signs $-,+$. Only $x=a+e_j,y=a+e_i$ survives. The sign product and the coordinate product are both negative. With $\beta\theta^2=m^{-2}$ this gives $m^{-4}h((a+e_j)/m)k((a+e_i)/m)$ per face. The reverse face convention gives the same sign. Summation proves (3).

## 4. Recovering the mixed cost

For clarity we describe the order of averaging in (1). Take successively larger fixed boxes, each with its own remote root and both frames. On each extract limits of $B_m$ on a countable dense family of smooth tests including coordinate multiples. By Cauchy and (2) the limits extend by the gradient norm, with
$$
             |B(h,k)|\le \|\nabla h\|_2\|\nabla k\|_2.
$$
Approximation and (2) give convergence on every fixed smooth pair. Extract again as the boxes exhaust space. This gives a whole-space form satisfying (3). No bound uniform in growing lattice boxes was used for the discarded terms.

Average the form on simultaneous translations of both arguments over growing centered physical cubes, taking a further weak limit on tests. Riemann sums at each fixed cube suffice by gradient continuity. This gives a translation-invariant form by the boundary-to-volume ratio. Then average over coordinate reflections, with signs on the two components as for a one-form. Equation (3) is unchanged since constants cancel in the coordinate differences and reflection signs occur twice. These are averages of achievable scores **in law** for the original fixed profiles. For a translate or reflection, push the whole cutoff construction back by the corresponding lattice symmetry, rounding translations in common. Reflected link bases can shift by one lattice step and left velocities on inverted links acquire the inverse transport and minus sign. The one-step discrepancy in comparing their leading columns is $o(1)$ after transport by the path comparison, and the scalar shift costs $O(1/m)$. The component sign in the test cancels the inversion sign. The same motion response therefore holds for each summand. The law is invariant under these symmetries. The individual variances in (2) are unchanged.

Call the averaged form $\bar B$. The candidate $B_0(h,k)=-\int\partial_j h\,\partial_i k$ has the same symmetries and $D_iD_j B_0(h,k)=\int hk$ by the product rule. To see uniqueness, write the translation-invariant difference as a distribution in $z=x-y$ acting on $\int h(y+z)k(y)\,dy$. Indeed the gradient bound gives a distribution kernel by the Schwartz kernel theorem. In $(z,y)$ coordinates simultaneous translation invariance makes its $y$ derivatives zero, hence it is constant in $y$ in the distributional sense. By (3) the distribution in $z$ is killed by $z_i z_j$. It is odd in **each** of $z_i,z_j$. Every smooth compact test can be replaced by its odd-odd part, which is $z_i z_j$ times another smooth compact test by two applications of the fundamental theorem of calculus. The difference is zero. This proves (1). Retaining only translation symmetry would leave undetermined terms on the coordinate hyperplanes.

The mixed variance has been recovered after averaging. No mixed finite-flow expansion, uniform bound on absolute mixed traces without the differences, or independence of the two frames is claimed.

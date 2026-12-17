# MP45. Averaging two Wilson insertions on translated dyadic paths

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, mwcheck45. Same-family self-review of [MW45 §§2–4](matching45.md) with a stronger local bound. Use the [pushed digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md), [sources44](sources44.md) and the stated Wilson inputs at [4af35afc](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4af35afce372449fa52060b378418772b84f62a6), especially [BC43 §2](cross43.md), [WB43 §§3–5](bccheck43.md), [MW44 §1](matching44.md), [TB41 (1)](tree41.md) and [HT42 §1](chartcheck42.md). No independent or formal verification.

## 1. Local claim

In the pure four-dimensional Wilson SU(2) setting of MW45, with half trace, probability Haar and $\lambda=\sqrt\beta$, put $M\asymp\lambda^{5/6-\delta/4}$ dyadic, $0<\delta<1/100$ fixed. Use a single chart of sufficiently large fixed multiple of $M$. Keep each shifted tree, its reverse leg to the corner, all incident face links and the comparison cutoff in the central region. Write $d_0$ for a uniform integer shift in $[0,M)^4$ and $\mathbf A$ for averaging over shifts. Let $R_x$ be the individual adjoint from $p$ back to $p-d_0$ then to $x$ as in MW45 §2 and $K_{px}=\mathbf A R_x$. For deterministic scalar weights on one orientation in the cell, $a=\|w\|_{\ell^2}$, put
$$
 P(B)=\sum_x w_x [K_{px}(B)Y_x(B)-(dB)_x].
$$
On those local inputs, allowing fixed logarithmic powers in $\lesssim$,
$$
 \|P(V)\|_2+\big\|\|DP(V)\|_{E^*}\big\|_2\lesssim a/\lambda,
 \qquad \mathbb E|P(A)|\lesssim 1/\lambda
              \quad (|w_x|\le M^{-2}).                              \tag{1}
$$
The first estimate holds for arbitrary weights. Here $V$ is the symmetric reference, $A$ the true chart field, and $E(u)^2=\|du\|^2+\|d^*u\|^2$ is the counting energy. Outer norms are in probability. This removes $M^{3/2}/\lambda^2$ from the local estimates MW45 (3),(5). The global strip loss survives.

## 2. Two shifts, with a prescribed residue allowed

Use $k_j(z)=(1+|z|_\infty)^{-j}$. The absolute energy inverse is bounded by $Ck_2$ on the open chart. At a parent side $t$ the corner relative to either endpoint is determined by its displaced coordinates modulo $t$, each atom of mass at most $16/t^4$. A given link is on at most $Ct$ possible placements of the bounded list of child runs and requires distance $O(t)$ to the endpoint. Summing gives expected multiplicity bounded by the sum of two $Ck_3$ poles. Energy duality gives MW45 (4), since $k_3*k_3\le Ck_2$ by splitting near the poles and dyadic tails, and the sum of $k_2^2$ through distance $CM$ is logarithmic. In particular the averaged row derivative costs $\lesssim1/\lambda$. The reference mean of $R_x$ is scalar by color symmetry and $\mathbb E\|R_x-I\|_{\rm HS}^2=2\operatorname{Tr}(I-\mathbb E R_x)\lesssim M/\lambda^2$ by WB43 §4. Poincaré thus gives $\|K_{px}(V)-I\|_2\lesssim1/\lambda$.

For two shifts let $D(d_0,d'_0)$ be the maximum of
$$
                       \sum_{z\in\pi,\ z'\in\pi'} k_2(z-z')
$$
over **any** two individual path prefixes, including both legs, on the respective grids. Count link occurrences at their positive bases even on a reverse run. For dyadic $1\le s\le2M$, choose the two shifts independently conditional on the same prescribed residue modulo $s$ having positive mass. Then
$$
                 \mathbf A_{s}\mathbf A'_{s} D \lesssim s .         \tag{2}
$$
Indeed two nonparallel runs cost at most logarithmically by summing the kernel in the two free coordinates. For parallel runs at parent sides $t,t'$ put $h=\min(t,t')/2$. Each transverse coordinate is congruent to the corresponding coordinate of $p-d_0$ or $p-d'_0$ modulo $h$. The cost by longitudinal summation is at most
$$
           C h/(1+\operatorname{dist}_\infty((d_0-d'_0)_\perp,h\mathbb Z^3)).
$$
For $h\le s$ this suffices. For $h>s$ the transverse difference is uniform on the grid of step $s$ modulo $h$ since $h\mid M$. The zero class contributes $h(s/h)^3$. The other shells cost at most $C(s/h)^3\sum_{j=1}^{h/s}h j^2/(js)\le C$. The majorant works for all run placements at these levels. Each path has boundedly many runs per level on either leg, so the maximum is taken **before** shift averaging. For $s=1$ the loss is only logarithmic. Coupling the two shifts identically would permit coincident segments of length proportional to $M$.

## 3. Derivatives on the ordered product

For each occurrence $y$ let $S_y$ be the weighted $R_xY_x$ packet of its descendants, including its common prefix, $L_y$ the same weights on $dV$, and $b_y$ their counting second norm. For the reverse trunk take every leaf. For fixed shift, BC43 (4) gives the square root of the $k_2$ form on $b$ at forward level $s$ bounded by $C_{\log}(\sqrt M+M/s)a$. The reverse trunk costs $C_{\log}\sqrt M a$ by line summation. The cross form on the full lists of any two shifts costs $\lesssim M^2a^2$ by Cauchy in the comparable positive kernel $(1+|z|_2^2)^{-1}$, a positive mixture of Gaussian kernels. Also
$$
        \|S_y\|_2\lesssim b_y,\qquad
        \|S_y-L_y\|_2\lesssim b_y\sqrt M/\lambda.                    \tag{3}
$$
Apply BC43 (5),(6) to the restricted forward leaves. For the second bound the extra trunk multiplies the forward error isometrically and changes $L_y$ by $\lesssim b_y\sqrt M/\lambda$ in second norm by fourth-moment Poincaré on the trunk and linear form. The former uses the row cost $\sqrt M/\lambda$ and its mean estimate from §2. The simultaneous $|S_y|\lesssim b_y$ outside negligible events follows by the logarithmic moments in BC43 (5) and the polynomial number of shifts and occurrences.

**Hessian.** For two path insertions group by their later occurrence $y$ as in BC43 (6), treating the two slot orders separately. The coefficient at any earlier insertion is bounded by $C|S_y|/\lambda^2$ since all subsequent factors still carry the entire descendant packet. The diagonal insertion uses the second link derivative. Square the Hilbert–Schmidt norm in energy coordinates **after averaging**, introducing two independent shifts. The earlier kernel sum is at most $D$, and the later kernel sum after Cauchy in $V$ is $\lesssim M^2a^2$ uniformly by (3). Thus the path Hessian costs $\lesssim Ma/\lambda^2$ in second norm by (2) at $s=1$. The mixed term costs $\lesssim a/\lambda$ since the sum of squared averaged row norms weighted by $|w_x|^2$ is $\lesssim a^2/\lambda^2$ and $\|DY(V)\|_{E\to\ell^2}\le 1+CM\|V\|_\infty/\lambda$ up to constants. The two face derivatives cost $\lesssim a/\lambda$ by the logarithmic $k_2^2$ row sum with bounded shifts. These last steps use the smooth extension of BC43 §2.

**Mean gradient.** For an insertion on the path write its action as $Q_y[u_y]S_y$. Here $Q_y$ is the right logarithmic derivative of its link conjugated by the prefix, including the signed step. The matrix $Q_y^0$ at zero is constant in the field. Each $S_y$ is centered. Subtract $Q_y^0$, then replace $S_y$ by $L_y$. Since $\|Q_y-Q_y^0\|_2\lesssim\sqrt M/\lambda^2$ by the prefix estimate and the link derivative, the error is $\lesssim M b_y/\lambda^3$ per coefficient by (3), totaling $\lesssim M^2 a/\lambda^3$ in the energy dual. The reverse trunk can instead be charged directly at $\sqrt M b_y/\lambda^2$ per occurrence, hence $\lesssim Ma/\lambda^2$.

At forward parent side $s$ first fix $d_0$ modulo $s$. The parent cells with nonzero weights, their children, runs, occurrence labels and descendants then agree across the residual shifts, since all nonzero leaves fit in every top cube. Thus $L_y$ is the **same linear form** for all these shifts, while the prefix in $Q_y$ varies. Each coefficient of $DQ_y$ costs $C/\lambda^2$ per prefix occurrence through $y$. From the energy inverse and (2),
$$
       \big\|D(\mathbf A_s Q_y)\big\|_{E^*}
                     \lesssim \sqrt s/\lambda^2 .
$$
Use energy Poincaré on this conditional shift average and $\mathbb E L_y=0$. The remaining mean coefficient is bounded by $C_{\log}\sqrt s\, b_y/\lambda^2$. Thus its level costs $\lesssim\sqrt s(\sqrt M+M/s)a/\lambda^2\lesssim Ma/\lambda^2$. Average over residues and sum levels. The mean of $(K-I)d$ costs $\lesssim Ma/\lambda^2$ by §2. In $K(DY-d)$ the mean coefficient before weighting is $\lesssim1/\lambda^2$ by the centered linear Taylor term of $DY-d$ and Cauchy with the **averaged** $K-I$. Conversion to energy dual costs $CM$. Poincaré on the gradient and then on the centered packet proves the first part of (1), since $M/\lambda=o(1)$.

## 4. Change of law and the remaining costs

Use one WB43 (6) coupling on the central region and write $B=E(\widetilde W)$ for the cutoff of $W=A-V$, $\|B\|_2\lesssim1$. For each shift let $P_{d_0}^*=\max_\pi\sum_{z\in\pi}|W_z|$ over the same prefixes as §2. Choose a maximizing prefix and a unit vector giving each absolute value per occurrence. Energy duality and (2) give
$$
              \mathbf A P_{d_0}^*\lesssim B
$$
pointwise, by squaring the dual norm of this averaged linear functional. This also transfers the single averaged row bound to $A$. For the packet, the linear Taylor term uses Cauchy and (1) in the reference. The face remainder costs $\lesssim M^{-2}\|\widetilde W\|^2/\lambda\lesssim B^2/\lambda$. The mixed change costs $\lesssim B^2/\lambda$ by the averaged row bound on the difference and the operator bound on $DY(V)$. Telescope the remaining path changes with earlier factors at $A$, later at $V$, subtracting the linear term at $V$. Both the preceding change and the single-link quadratic remainder together cost at most
$$
     C\lambda^{-2}\mathbf A\left[P_{d_0}^*\sum_y |W_y|\,|S_y(V)|\right]
               \lesssim Ma B^2/\lambda^2.
$$
The inner sum is bounded uniformly by $C_{\log} Ma B$ by §3 and energy duality. Polynomial moments cover the negligible exceptions as in WB43. This proves (1) with only second moments of $B$.

For the strip use the actual gauge covariance at both ends of every edge. A single central chart covers the square and bounds the difference of its two raw products in second norm by $\lesssim1/\lambda$. Commuting an added coarse edge through the axial route costs $\lesssim N/\lambda$ with $N=r/M$. A reverse step additionally costs $\|KK^t-I\|_2\lesssim1/\lambda$. Neither cost requires orthogonality of the averaged edge. Use TB41 on the raw cell **before** applying (1), dropping the common reverse trunk from the vector norm in each shift. This yields MW45 (8) at $\lesssim N/\lambda$. The total replacement in MW45 (13) now costs $\lesssim N^4/\lambda$, of power $-3\delta$ at $r=\lambda^{13/12-\delta}$.

The return through $L\asymp\lambda^{11/12}$ still uses [SHL44 (1)](shell44.md) with [WB43 §5](bccheck43.md) at $L$. Its first moment requires a simultaneous high-probability prefix estimate from [AT43 (1)](thin43.md) as extended in [CS43 §3](seed43.md). Choose $k$ with $(13/12)/(2k+2)<\delta/4$ and the failure power larger than all polynomial costs including the rectangle union. All boxes fit since $n/r\to\infty$. Only the second stage uses Cauchy on true $M$-cell packets, including arbitrary intersections and boundary faces at their positive bases. The two costs in MW45 (9) have powers $-21\delta/8,-9\delta/8$. Charging a one-site smooth shift by the separate $M$-cell boundary estimate of DC44 (5) would have power $1/12-11\delta/8>0$. The even-base reflection in SHL44 §3 and the sixteen translates in DF44 avoid that step.

**Tests and scope.** [Exact controls](mwcheck45.py) test the residue constraint, parallel run loss, and ordered differentiation with a repeated reverse link. Default-branch and open-PR searches for “Wilson dyadic prefix” returned no hits. A targeted search on Wilson lattice gauge dyadic translated grids and prefix kernels gave no matching estimate in the results inspected. No external theorem enters. The first remaining bound to improve is the $N/\lambda$ strip cost against the actual weighted packets. The intermediate return and listed-cell multiplier costs in MW45 (9),(15) also remain. This local improvement alone gives no larger crossing exclusion or claim on the gap.

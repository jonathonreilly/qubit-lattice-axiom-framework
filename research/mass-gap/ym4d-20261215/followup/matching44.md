# MW44. A local correction for the Wilson drift

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching44. Exploratory proof attempt on [WB43](bccheck43.md), [BC43](cross43.md), [CS43 §3](seed43.md), [HT42](chartcheck42.md) and their stated inputs. Same family, no independent review. The sensitive steps are the mean derivative in §3, the rooted determinant in §4 and the price of changing the mark in §6. All estimates below concern the ordinary law.

**Claim on these inputs.** In the setting of [MC35 §4](matching35.md), [RH41](rh41.md) take $\lambda=\sqrt\beta\to\infty$ and
$$
                  \lambda^{.9}\le m\le\lambda^{1.005}.                 \tag{1}
$$
Then the third-difference packets have the common Gaussian comparison [D15.5](frames15.md), hence $q_m\to q_*$. Together with HT42 and MC35 this would put *every stationary MC35* crossing at fixed $0<q<q_*$ below $\beta=m^{2/1.005}$ eventually. This is a selected-family result for the isotropic pure four-dimensional SU(2) Wilson law with probability Haar and $\lambda^2\sum_p(1-\operatorname{Re}U_p)$, half trace. Use dyadic $m$, even spatial period $n/m^2\to\infty$, infinite time first, or even finite tori with shortest period divided by $m^2$ diverging. The projected normals are auxiliary and independent before the chart restriction.

## 1. The comparison to prove in one patch

Use dyadic $M\asymp\lambda^{.83}$ and allow fixed multiples throughout. Write $\lesssim$ for fixed polylogarithmic losses. Use the open chart of [SH40 §§2–5](shield40.md) in the regime of WB43, on a large fixed multiple of $M$. Thus $d^*A=\eta$ is the independent projected normal before the negligible restriction, the gauge $G$ is anchored at a corner $q$, and the local energy is $E(A)^2=\|dA\|^2+\|d^*A\|^2$. Unsubscripted vector norms are counting norms. Use $L^p$ for probability. All supports called central below are in the interior comparison cube of WB43, with fixed proportional margins including for enlargements. Use $k_a(z)=(1+|z|)^{-a}$.

Here are the local inputs used repeatedly. In WB43 take $\kappa=5/6-.83$ and, for instance, $\delta=.01$. The side of the open chart is a sufficiently large fixed multiple of the tree cell side. We use the same $M$ in order bounds for these two comparable sizes.

* For the true field $A$ and the symmetric reference $V$ of [RL40 §1](relative40.md), $\|\langle f,A\rangle\|_{L^2}+\|\langle f,V\rangle\|_{L^2}\lesssim 1$ for $|f|\le M^{-3}$ by WB43 (2)–(3). On central supports we can couple so $A=V+W$, extending $W$ by a cutoff with $\|E(W)\|_{L^2}\lesssim1$ by WB43 (6). One extra resampling as in WB43 (7) gives $W=H+e$ centrally, $H$ componentwise harmonic, $\|E(e)\|_{L^2}\lesssim M^{-1/10}$. The cutoff energy bound persists by projection. The amplitude maxima are polylogarithmic off negligible events. All costs on exceptional sets below are polynomial with polynomial fixed moments, and the usual SH40 chart cutoff is understood.
* In the reference use energy Poincaré with constant two, vanishing means of color vectors and the energy inverse $G_1$ bounded by $C k_2$. Thus any centered linear form on the central region has second norm at most a constant times its energy dual norm, also for $A$ by coupling, allowing logs. For vector gradients and Hessians use the dual and Hilbert–Schmidt norms in energy coordinates. We use $\|u\|\le CM E(u)$ and $\|\nabla u\|\le C E(u)$.

Let $h$ be a deterministic central one-form, $|h|\le C/M, |\nabla h|\le C/M^2$. Denote coordinate differentiation holding the anchored gauge $G$ itself and raw exterior links fixed, varying $d^*A=\eta$ along with $A$ as in SH40 (10) by $D$. Here one does not fix the raw tree coordinates. Conditionally on $A$ the change from raw tree coordinates to $G$ is Haar translation. Define $P_3,P_4$ as the cubic and quartic Taylor polynomials of the internal Wilson action in the hemisphere chart, stripping off the factors $\lambda^{-1},\lambda^{-2}$ respectively. In particular $P_3=\sum dA\cdot Q_2(A)$ as in SH40 (12). Set
$$
   D_hP_3(A)=\langle A,C_h A\rangle,\qquad
   y=Y_h A=K C_h A,
$$
with $C_h$ symmetric, $K$ the scalar infinite lattice Laplace inverse cut smoothly at radius $cM$ with a radial cutoff equal to one through $cM/2$. Use this convolution on each component, choosing $c$ fixed small enough for all affected sites to be central. For a bounded smooth multiplier $B$, $|B|\le1$, with polynomial first derivatives on the chart, the local assertion is
$$
 \left|\mathbb E\left[E(A,h)B-D_hB+\lambda^{-1}D_yB\right]\right|
         \lesssim \lambda^{-1}+M/\lambda^2+M^2/\lambda^3.            \tag{2}
$$
Here $E(A,h)$ is the polarized energy. Crucially the derivative along $y$ is retained. The right side includes errors from the true exterior. We prove (2) using two integrations by parts and a test on the independent divergence, without a formal perturbation series.

## 2. Estimates for the linear correction

The finite stencil $C_h$ is a sum of neighboring terms $h\nabla u$ and $(\nabla h)u$ on an input $u$, by moving differences off the second input in the polarized cubic. Shifts in these descriptions are bounded. Thus
$$
  E(Y_h u)\lesssim E(u),\quad
  \|(Y_h)_x\|_{E^*}\lesssim M^{-1},\quad
  \sum_a\|Y_h u_a\|^2\lesssim M^2,                                  \tag{3}
$$
where $u_a$ is any orthonormal energy basis. Indeed $\|C_h u\|\le C E(u)/M$, $\|\nabla K\|_{\ell^1}\le CM$, and moving the difference onto the kernel bounds an individual row by $C(k_3/M+k_2/M^2)$ about its pole. The dual square uses $C k_2$ between two such rows, giving $O_{\log}(M^{-2})$ by dyadic shells ($k_2*k_2\lesssim 1$ on the box and $k_3*k_3\le C k_2$). This proves all three bounds. Also $\operatorname{Tr}Y_h=0$ since contracting two colors in a scalar triple product gives zero.

Write $\Delta K=I-T$. The annular kernel $T$ satisfies $|\nabla^j T|\le C_j M^{-4-j}$ for every fixed $j$, by the SH40 §2 Fourier shell proof applied to further differences and the product rule. Then
$$
              \mathbb E|\langle T A,C_h A\rangle|\lesssim1.        \tag{4}
$$
For details expand $TA$ in a Fourier series on a discrete torus of side comparable with $M$, after multiplying by a smooth cutoff equal to one on the stencil and supported centrally. Each coefficient at centered integer frequency $k$ has second norm $\lesssim_N M^{-1}(1+|k|)^{-N}$ by repeated differences and WB43 (3) on the input weights. Pair its character with $C_h A$ by moving differences onto $h$ and the character. The resulting weights on $A$ are bounded by $C(1+|k|)/M^2$, so the second norm costs $O_{\log}(M(1+|k|))$. Sum by Cauchy with $N>6$.

In the interior density write the action including the Jacobians as
$$
 U=E^2/2+P_3/\lambda+P_4/\lambda^2+P_{\ge5}+J,qquad
 J=J_{\rm Haar}-\log|\det d^*T_A|.
$$
Only derivatives on central supports enter. The other plaquettes in SH40 (10) are untouched. The local Taylor remainder and its first two derivatives are $O_{\log}(\lambda^{-3})$ per face at polylogarithmic amplitudes. Put $L=\lambda^2 J''(0)$, with $J'(0)=0$ by color symmetry. Integration by parts gives $\mathbb E[E(A,h)B-D_hB]=-\mathbb E[(D_hU-E(A,h))B]$. Use the identity $E(A,y)=D_hP_3(A)-\langle TA,C_h A\rangle$ and integrate by parts along $y$, including its zero trace. The left side inside the absolute value in (2) becomes
$$
 -\lambda^{-2}\mathbb E B\big[R_h(A)+\langle L h,A\rangle\big]
       +O_{\log}(\lambda^{-1}+M^2/\lambda^3),\qquad
 R_h(A)=D_hP_4(A)-D_{Y_h A}P_3(A).                               \tag{5}
$$
The bounds justifying the remainder in (5) are given in §§3–4. Cutoffs can be differentiated as in SH40. No derivative of a conditioned boundary density has been discarded.

## 3. The cubic observable leaves a deterministic linear term

First,
$$
 \mathbb E|R_h(A)-\langle b_h,A\rangle|\lesssim M,
             \qquad b_h=\mathbb E DR_h(V).                       \tag{6}
$$
Here and below $DR$ in a counting pairing denotes the coordinate gradient. For a local bilinear stencil with coefficient $a_x$, its squared Hilbert–Schmidt norm in the two energy arguments is at most $C\sum_{x,z}|a_xa_z|k_2(x-z)^2\lesssim\|a\|^2$. Thus for $D_hP_4$ the Hessian costs $O_{\log}(M)$ in second norm in the reference. In the Hessian of $D_{Y_h V}P_3(V)$, a term with $Y_h V$ undifferentiated costs the same by (3). The other terms have the form $P_3'''[V,u,Y_h v]$. For fixed $k$,
$$
      \mathbb E\|P_3'''[V,\cdot,k]\|_{E^*}^2\lesssim\|k\|^2
$$
by linear Poincaré in $V$ and the stencil estimate. Sum over $k=Y_h u_a$ by (3). Two applications of Poincaré give (6) for $V$ as well as a second-norm bound $O_{\log}(M)$ on $DR_h(V)-b_h$ in the dual. The observable is centered by common color symmetry, interpreting each term linearly in the deterministic color of $h$.

Now expand at $V$ in the direction $W$ of §1. The linear cost is $O_{\log}(M)$ by Cauchy. For $D_hP_4$ the quadratic and cubic costs are at most $C_{\log}M^{-1}\|W\|^2$ off negligible events. For $P_3'''[Y_h V,W,W]$ use $\|Y_h V\|_\infty\lesssim M^{-1}$ outside negligible events by (3), reference Poincaré at logarithmic orders as in BC43 §2 and a union bound. For $P_3'''[V,W,Y_h W]$, the factor with one difference in the cubic action can always be put on $W$ or $Y_h W$ by summing by parts in the central region. Thus the bound is $C_{\log} M E(W)^2$ by (3). In $P_3'''[W,W,Y_h W]$ the same bound uses one undifferentiated $W$ in supremum norm. These bounds require only $\mathbb E E(W)^2\lesssim 1$. This proves (6).

To justify the local higher terms in (5), $D_hP_{\ge5}$ costs $O_{\log}(M^2/\lambda^3)$ in first norm. Its centered reference value uses Poincaré with gradient bounded in energy dual by $C_{\log}M\|h\|/\lambda^3$, and the change to $A$ uses the same bound along the segment. Take smooth equivariant extensions outside the hemisphere as in BC43 §2. Similarly write $P= P_4+\lambda^2 P_{\ge5}$. Then $D_{Y_h A}P(A)$ costs $O_{\log}(M^2)$ in first norm. Indeed in the reference
$$
 \mathbb E\|P'(V)\|_{E^*}^2\lesssim M^4
$$
by centering, Poincaré and the local Hessian stencil estimate. The derivative of the centered observable $D_{Y_h V}P(V)$ costs $O_{\log}(M^2)$ in second norm by this estimate and $CM\|Y_h V\|$ up to logs. On changing to $A$ use $P'(V)[Y_h W]$ and the difference of gradients applied to $Y_h A$, bounded by $C_{\log}\|W\|\|Y_h A\|$, using (3).

**Identification of $b_h$.** We claim that for some constant $c_1$, independent of $h,M,\lambda$,
$$
                         \|b_h-c_1 h\|\lesssim 1.                 \tag{7}
$$
All coefficients contributing to $b_h$ are central. We give details to avoid treating a small relative covariance error as a sufficiently small mass. For a central coordinate $j$ let $u=G_1\delta_j$ on the entire open cube. Then $\|u\|\lesssim1$. For every deterministic linear functional $f$ the reference covariance satisfies
$$
  |\mathbb E[V_j f(V)]- f(u)|\lesssim\lambda^{-1}\|f\|_{E^*}.
                                                                    \tag{8}
$$
Indeed integrate by parts in $u$. The derivative of the nonquadratic part in $u$ is centered and has second norm $\lesssim1/\lambda$ by Poincaré. For its gradient the cubic term uses the displayed linear estimate before (6)'s transfer to $A$. The rest costs $C_{\log} M\|u\|/\lambda^2$ by locality and SH40 (11). Negligible reference tails use the global Hessian bound and polynomial moments. This argument uses the full reference, with its free boundary.

In the derivative of $D_hP_4$ this replaces each local covariance by the open inverse at coefficient cost $O_{\log}(1/(M\lambda))$. In the derivative of $D_{Y_h V}P_3$ the term with $Y_h$ acting on the variation has zero mean by color symmetry. In the remaining stencil apply (8) to the neighboring $V_j$ and a row of $Y_h$, using (3) for the same cost. For these internal points replace the open covariance by the infinite one at entrywise cost $O(M^{-2})$ as in [LC40 §2](local40.md) (central fractions suffice). The row bound in §2 has absolute sum $O(1)$, so this replacement costs $O(M^{-2})$ per output entry.

For clarity on the last localization, a row at $x$ of $K C_h$ obtained by summation by parts is a sum of shifted differences of $K$ times $h$ and shifts of $K$ times differences of $h$. In the contraction the other covariance runs from a neighbor of $x$ to the row input $z$. Replacing $h$ throughout that row by its constant component values at $x$ costs at most
$$
       C M^{-2}\sum_{|z-x|\le CM}
               [ k_3(z-x)(1+|z-x|)+k_2(z-x)] k_2(z-x)
            \lesssim M^{-2}.
$$
Removing the kernel cutoff for the constant input costs $O(M^{-2})$ by the tail of $M^{-1} k_3 k_2$. Shifting the output by a bounded number of steps also costs $O_{\log}(M^{-2})$ in this replacement. The resulting map on constant one-forms commutes with translations, coordinate permutations, independent axis reversals with oriented edges, and common color rotations. Indeed $P_3$ and $P_4$ are coefficients of the oriented Wilson action, inversion of a link negates its chart coordinate, the symmetric polarization and the infinite scalar inverse commute with those operations, and the contractions just used are absolutely summable. Hence the map is scalar (axis signs kill different components). The output errors $O_{\log}(M^{-2}+1/(M\lambda))$ on $O(M^4)$ sites prove (7).

## 4. Keeping the rooted determinant

The Haar term is a sum of identical even single-link functions with derivatives of order $j$ costing $O(\lambda^{-j})$ for $j\ge2$ on the chart. For the determinant the following details justify the same orders after the needed summations. Use $S=(d^*T_A)^{-1}d^*$ in [OA40 (3)](annulus40.md), with the subtraction at the anchor. On segments of polylogarithmic amplitude,
$$
                  |S_{xz}|\lesssim k_3(x-z)+k_3(q-z)=:p(x,z).
$$
Indeed in the unanchored Neumann expansion each extra convolution by $k_3$ costs at most $CM$ relative to $k_3$ by splitting at half the endpoint distance and summing the shorter kernel. Each extra $P_A$ contributes $C_{\log}/\lambda$. The rooted correction in OA40 (3) has bounded factors on either side of the row at $q$. Endpoint shifts in $p$ cost a constant.

For the second derivative at zero with first argument at central $x$, the kernel of $L$ consists of a local term and one bounded by $C p(x,z)p(z,x)$ in the second argument. This follows by differentiating the trace as in SH40 (11). The first term replaces its rooted inverse at the diagonal by the infinite one at cost $O(M^{-3})$. The off-diagonal term can be replaced by its infinite translation invariant version at absolute row cost $O(M^{-2})$. Indeed the column from central $x$ costs $C k_3(z-x)$ with error $O(M^{-3})$ even for distant $z$, and the other entry has error $O(M^{-3}+k_3(q-z))$. These are the differentiated open inverse bounds by the images and annuli of SH40 §2, LC40 §2. Sum using $k_3*k_3\le C k_2$ and $|x-q|\ge cM$. The omitted infinite tail costs $O(M^{-2})$ as well. Thus by the amplitude bound the error paired with $h,A$ costs $O_{\log}(M)$ in first norm. The infinite kernel has finite first absolute moment by $k_3^2$. Applying it to $h$ differs from a constant matrix times $h$ by $O(M^{-2})$ per site on the chart. This matrix is scalar by the same symmetries as in (7), since the vertex gauge variation $T_A$, the divergence and the infinite inverse transform covariantly under oriented axis changes. Use WB43 (3) for this last error. Therefore
$$
                   \mathbb E|\langle Lh-c_2h,A\rangle|\lesssim M.  \tag{9}
$$

Here is a bound for the nonlinear remainder without losing a power at the root. The third derivative $J'''[x,z,t]$ is bounded by $C_{\log}/\lambda^3$ times
$$
       p(x,z)p(z,t)p(t,x)+p(x,t)p(t,z)p(z,x)
$$
including adjacent shifts. Repeated sites cover terms where two or three derivatives hit the same local matrix, since $p(x,x)\ge1$. For $x$ central the sum in $z,t$ costs $O_{\log}(1)$, and the part with either site at distance at least $c M$ from $x$ costs $O_{\log}(1/M)$. To verify this, $p(t,x)\le C k_3(t-x)$. Expanding the other two factors, the direct cycle has total bounded by $\sum k_3 k_2$ with tail $O(1/M)$ for either distant site. If only the first factor uses $q$, sum $t$ to obtain $C\sum_z k_3(q-z)k_2(z-x)\le C/M$ by shells. If the second uses $q$, sum the first over $z$ at cost $CM$ and the last two over $t$ at cost $C/M^2$. The reverse cycle has the same bounds. For $z,t$ near $x$ within a sufficiently small fixed fraction of $M$, all factors are bounded by constant times the direct kernels. The summed majorant then has bounded column sums in $x$ as well.

Set $R_J=D_h J-\lambda^{-2}\langle Lh,\cdot\rangle$. The preceding estimates imply $\mathbb E|R_J(A)|\lesssim M^2/\lambda^3$. Indeed truncate the **field** by a deterministic central cutoff equal to one near $h$ and supported in the coupling region. To justify the far estimate use $DR_J(a)[v]=\int_0^1 J'''(s a)[h,a,v] \,ds$, then integrate along the segment to the truncated field. The difference direction has a far leg. Off negligible events the cost in the observable is at most $C_{\log}\|h\|_1/(M\lambda^3)$ by Taylor's formula and the far sum, where $\|h\|_1$ is the absolute counting sum. For the truncated field, $\|DR_J\|\lesssim \|h\|/\lambda^3$ by the near row and column bound (choose the support of $h$ and of the cutoff sufficiently small compared with the chart). Change to the truncated reference by the counting norm of $W$, then use centering and Poincaré. On tails take a smooth common-color invariant cutoff at a sufficiently large polylogarithmic amplitude before extending by zero, with polynomial derivative cost. This proves the estimate.

Finally $\mathbb E|D_{Y_h A}J(A)|\lesssim M^2/\lambda^2$. In the reference use the argument for $P'$ in §3 with SH40 (11). The squared Hilbert–Schmidt cost of $J''$ in energy is $O_{\log}(M^4/\lambda^4)$, since $\operatorname{Tr}(G_1 J''G_1 J'')\le\|J''\|_{2\to2}^2\operatorname{Tr}G_1^2$ by diagonalizing $G_1$ and using $2ab\le a^2+b^2$. On changing to $A$ use the same near argument as for $P'$ and OA40 (2) for the far difference of gradients at cost $C\|Y_h A\|\|A-V\|/(M\lambda^2)$ with the *full* second factor of order $M^2$ in second norm. A central cutoff separates the two regions. This completes the justification of (5).

## 5. Testing the putative mass on an exact gauge direction

By (5)–(9) the only additional term in (2) is
$-(c_1+c_2)\lambda^{-2}\mathbb E[B\langle h,A\rangle]$.
Take a real nonconstant smooth compact bump $\phi(x/M)$ in one color supported centrally, $h=d\phi$, and $B=\exp(i\langle d^*h,d^*A\rangle)$. Before the negligible restriction,
$$
 E(A,h)=\langle\eta,d^*h\rangle,\qquad
 \langle A,h\rangle=\langle\eta,\phi\rangle .
$$
Thus $\mathbb E[E(A,h)B-D_hB]=0$ by Gaussian integration by parts up to negligible error. The mean of $B\langle A,h\rangle$ equals $i\|d\phi\|^2\exp(-\|d^*h\|^2/2)$ up to negligible error, of magnitude comparable with $M^2$. The projection off constants leaves both identities unchanged. By (3) and §1 the linear functional $E(Y_h A,h)$ costs $O_{\log}(1)$ in second norm, so $\mathbb E|D_y B|\lesssim1$. It follows that
$$
  |c_1+c_2|\lesssim \lambda/M^2+1/M+1/\lambda=o(1).
$$
The constants were defined using only infinite lattice kernels and the Taylor coefficients, so the sum vanishes. Equivalently the displayed estimate suffices directly by §1. This proves (2). Dropping the determinant or the second integration by parts would require a new justification of (5) and this cancellation.

## 6. A characteristic test and the moving paths

Use one common corner dyadic tree $T$ containing the whole lift needed below. Put $F_x^T=\lambda\operatorname{Ad}_{T_x}\operatorname{Im}U_x$ on positive faces. For deterministic $|w|\le C m^{-2}$ supported in a fixed multiple of $m$, put $Z=\langle w,F^T\rangle$ and $B_0=e^{it Z}$ for bounded $t$. We compute the exact-form pairing with $B_0$ for a **single** central $h$ as in §1. Use side-$M$ cells in the tree, arranging by fixed multipliers that every such cell meeting the support of $h$, $Y_h$ outputs or adjacent faces lies in the central region for the comparison. Include all these cells, a bounded number, in a list $\mathcal C$. For a listed corner $b$ put $O_b=\operatorname{Ad}_{T_b G_b^{-1}}$, and choose one listed corner $p$ to set $O=O_p$. Write $\tau=M/m$. Denote by $\omega$ an upper bound on each $\|O_b-O\|_{L^2}$.

**Choice of reference frame.** Using a central $p$ lets us compare on internal paths covered by WB43 §4. Its frame depends on the added normals. This derivative is included below. Choose $s\ge M$ the least common ancestor side of the **listed corners only**, using $M$ for one cell. By [CS43 §3](seed43.md) and WB43 §4 on a central connector, for $s$ up to the enlarged lift of §7 we can use
$$
     \omega\lesssim (\sqrt M+s^{.501})/\lambda.                    \tag{10}
$$
Indeed apply AT43 with fixed sufficiently large order and failure exponent to the swapped rectangles. The two tree prefixes cancel before their first shared ancestor is left, and only logarithmically many runs remain. Use $s^{.001}$ to cover the small fixed power of the shorter side. All rectangle lengths here are $O(m^{1.2})=o(\beta)$ and fit by the assumed periods.

Form $Z'$ by replacing each listed cell's readings in $Z$ by $O_b dA$, retaining the actual prefixes, and put $B'=e^{it Z'}$. Then
$$
 \|B'-B_0\|_{L^1}\lesssim\tau^2\sqrt M/\lambda,\qquad
 \|B'-B_0\|_{L^2}\lesssim\tau^2 M/\lambda.                        \tag{11}
$$
The first estimate is WB43 (10) with weights rescaled by $\tau^2$. For the second use BC43 §§2–3 with the WB43 coupling. In the notation there the reference error is $O_{\log}(\sqrt M/\lambda)$ in second norm. In the change of paths multiplying $Y(V)$ telescope in path order with the later factors at $V$. The simultaneous bound on the suffix sum $S_y(V)$ and BC43 (4) cost $C_{\log} M E(W)/\lambda$. In the change of the faces subtract $dW$, using the local derivative error $C_{\log}/\lambda$ times $\|W\|$ and the crude simultaneous rotation error $C_{\log} M/\lambda$ times $\|dW\|$. These prove the second estimate, including arbitrary omissions of sites. No fourth moment on $E(W)$ is needed.

For one real color component of $dh$, use (2) with $B=O_{ij}B'$ and input color $j$, summing in $j$ to match output color $i$. We detail the error before rescaling $h$. On the left replacing $O_b$ by $O$ and the cell readings by chart curls in $\langle dh,F^T\rangle$ costs $O_{\log}(\omega+\sqrt M/\lambda)$ in first norm, by Cauchy on TB41 cell sums **before** the linear substitution, then WB43 (10). The divergence part of $E(A,h)$ against $O_{ij}B_0$ costs $O_{\log}(1/\lambda)$ by integrating $\langle \eta,d^*h\rangle$ by parts in the independent projected normals, with $B_0,T_p$ fixed. The normal derivative of $G_p$ costs $O_{\log}(1/\lambda)$ by [SH40 (8)](shield40.md) and $\|d^*h\|\le C$. The cutoff derivative is negligible. To change $B_0$ to $B'$ against the **whole** polarized energy use §1. The harmonic term vanishes exactly, the reference linear form has polylogarithmic maximum outside negligible events by logarithmic moments, and the remainder costs $O_{\log}(M^{-1/10})$ in second norm. Thus this cost is
$$
        \lesssim\tau^2 (\sqrt M+M^{9/10})/\lambda .                 \tag{12}
$$

For $D_h,D_y$ at fixed vertex parameters, $G_b$ is fixed. The raw links are $G_z^{-1}U(A)_eG_{z'}$ inside the chart. A prefix derivative of its adjoint has second norm $\lesssim1/\lambda$ in either direction. Indeed there are $O(M\log m)$ occurrences meeting the varied region on a given path, each charged $C|h_e|/\lambda$ or $C|y_e|/\lambda$ with $\|y_e\|_{L^2}\lesssim1/M$ by (3). A nonlisted cell's suffix and faces miss the varied links, so only its prefix varies. The unrotated cell sum has second norm $O(\tau^2)$ by TB41, or $O_{\log}(\tau^2)$ for the substituted linear terms by §1. Apply Cauchy to each prefix derivative and sum over $O(\tau^{-4})$ active cells. This costs $O_{\log}(\tau^{-2}/\lambda)$, also covering the derivative of the extra $O_{ij}$. In the listed linear terms $D_y$ on $dA$ costs $O_{\log}(\tau^2)$ before the factor $1/\lambda$ in (2), since $\langle w,dY_h A\rangle$ uses (3) and §1 for each fixed component. The derivative $D_h$ there gives the deterministic $dh$ contracted with $w$ after summing over $j$ and replacing $O_b$ by $O$, at first-norm cost $O(\tau^2\omega)$. The coefficient $|\langle w,dh\rangle|\le C\tau^2$ allows use of (11) once more. Altogether
$$
 \left|\mathbb E[B_0\langle dh,F^T\rangle]
                 -it\langle w,dh\rangle\mathbb E B_0\right|
 \lesssim \omega+\sqrt M/\lambda+
        \tau^2 M^{9/10}/\lambda+\tau^{-2}/\lambda .                  \tag{13}
$$
Linearity gives the bound summed over colors. For central three-forms $l$ of the same size and derivative bounds, $\mathbb E|\langle d^*l,F^T\rangle|\lesssim\omega+\sqrt M/\lambda$ by the same cell comparison and $d^2=0$. Here one includes the full differentiated support. All calculations are on the original marginal. There is no joint sampling requirement on the couplings in different patches.

## 7. The far boundary and the crossing

Use the finite linear combinations of the shifted [D15.5](frames15.md) weights $w=m\nabla_3^3\varphi(\cdot/m)$ including bounded colors. Take $R\asymp m^{1.2}$ and a common dyadic ancestor tree $T$ of side $O(R)$, extending a side-$O(m)$ cell holding the readings by adding ancestors. Use [CS43 §3](seed43.md) to compare the original translated and reflected packet pairs on this **smaller** common cell, with the actual bridge attached. Extending by one common prefix rotates all these readings together exactly, preserving their common-color invariants. No claim is needed on the effect of the larger prefix on an individual component characteristic.

On the infinite lattice write $h=d^*G_2 w$, $l=dG_2 w$ with $G_2$ here the infinite scalar inverse on face components. Then $w=dh+d^*l$ by the Fourier multiplier. Both $h,l$ are bounded by $C m^{-1}(1+|x|/m)^{-6}$ and first differences by this times $C/m$ up to logs. Use the first inverse difference and smooth test bounds near the support and move all three test differences to the kernels far away, as in D15.5. Cut $h,l$ smoothly to radius $R$, one on the inner half, obtaining $h_R,l_R$. The error $w-dh_R-d^*l_R$ is supported on the cutoff shell up to bounded enlargements and bounded by $C m^5/R^7$ by the exact product rule. Paired with $F^T$ its first norm costs at most
$$
         C(R/M)^4 M^2 m^5/R^7 = C(m/M)^2(m/R)^3=o(1)
$$
by TB41 per side-$M$ cell. This is where the vanishing moments enter.

Partition each truncated form with the bounded-overlap hats of BC43 §4 of spacing comparable with $M$. Differentiate **after** multiplying, retaining every hat difference in (13) and in the coexact estimate. On patches at radius $r$ dyadic from $m$ to $O(R)$, including the whole inner ball at the first scale, the scaling factor to apply §6 is at most $C_{\log}\tau (m/r)^6$. All cells required in §6 fit in the central chart by choosing the fixed chart multiplier large enough, and fit inside $T$ by taking an interior margin in the enlarged ancestor. There are $O((r/M)^4)$ patches at that scale. For first common sides $s>M$, the fraction relative to this count with first common side $s$ is at most $C(M/s+M/r)$ since a coordinate seam with spacing $s/2$ must be within distance $O(M)$ of the patch. The second term handles a single large seam across a small ball. Thus summing (10) over sides costs, relative to that count, at most
$$
                 C_{\log}\lambda^{-1}(M^{.501}+(M/m)R^{.501}).
$$
Summing the radii in (13) and the coexact estimate now gives the total error, in addition to the cutoff shell,
$$
  \lesssim\tau^{-3}\lambda^{-1}
        (M^{.501}+\tau R^{.501}+\tau^2 M^{.9}+\tau^{-2})=o(1).       \tag{14}
$$
At $m=\lambda^{1.005}$ the four exponents are $-.05917,-.045794,-.078,-.125$, all strictly negative. Taking the supremum in (1) is valid since all four costs increase with $m$ for fixed $M,\lambda$. The couplings on each patch are only used to prove the inequalities for actual marginals. The order of time passage is allowed by finite-window convergence at each fixed cutoff.

There is a saving available in the last term of (14). Sum the path derivative costs from $Z'$ along each active cell's prefix before summing over cells. On a radius-$r$ shell each straight run meets the varied support of at most $C(1+r/M)$ patches, by its length within the enlarged shell and bounded multiplicity of the patch centers transversely. This includes the $O(M)$ enlargement by the cutoff inverse in $Y_h$. A full prefix uses logarithmically many runs. Thus all these costs together are bounded by
$$
       C_{\log}\tau^{-4}\sum_{r\ge m}^{\rm dyadic}
                   (r/M)\tau(m/r)^6\tau^2/\lambda
               \lesssim \tau^{-2}/\lambda .
$$
The extra $O_{ij}$ derivative still costs $O_{\log}(\tau^{-3}/\lambda)$ globally. Consequently one may replace the final $\tau^{-2}$ **inside the parentheses** in (14) by a constant. The stated range already uses the cruder bound.

Since the support of $w$ is internal, $\langle w,dh_R\rangle=\langle w,dd^*G_2w\rangle$. Thus for $f(t)=\mathbb E e^{it Z}$,
$$
               f'(t)=-t\langle w,dd^*G_2w\rangle f(t)+o(1)
$$
uniformly on compact $t$ intervals. The covariance is bounded by $\|w\|^2$ and converges by the Fourier argument of D15.5 to the exact-form projection covariance, diagonal in color. The equation with $f(0)=1$ gives joint Gaussian convergence on this tree. Integrate the colors and translated shifts as in MC35 §4, using the common-color invariance to remove the extra ancestor prefix. This gives $q_m\to q_*$ in (1), including all four differences. For the **stationary** MC35 crossings, at $m<\lambda^{.9}$ use HT42 through $\lambda=m^9$, and MC35 §4 with $m^2\log^2(2m)=o(\lambda)$ above that power. Thus the stationary crossing exclusion applies to arbitrary subsequences with $\lambda\ge m^{1/1.005}$ without a monotonicity assumption. We only assert the finite-torus comparison in (1).

## Scope, sources and finite control

This argument would extend the gapless **selected** packet comparison. In the limiting Gaussian system the singlet made from two such linear packets has, after centering, a nonzero component arbitrarily near zero positive energy by MC35's Wick density (take the unfiltered quadratic product or apply those same finite differences). For bounded sine products one can also use their second Gaussian chaos. Expansion into the exponentials in MC35 gives a quadratic kernel analytic in the two momenta away from their individual origins, nonzero for sufficiently small fixed frequency by the quadratic-product limit there. Now use $\eta$ for MC35's sine frequency. The mixed coefficient of the two linear variables is nonzero at order $\eta^2$ in the sine frequency, and the squared reflected norm of that quadratic projection divided by $\eta^4$ tends to MC35's positive integral, since each exponential's quadratic term is multiplied by its Gaussian damping factor. The spatial and temporal filters and finite translation average have real-analytic multipliers on nonzero individual momenta, as do the compact bumps after Laplace transformation. The nonnegative density is a sum of squared analytic polarization components locally, equivalently contract with the analytic Maxwell covariance matrices there. It cannot vanish throughout an open low-energy region without vanishing identically on the connected domain $(\mathbb R^3\setminus0)^2$. Thus for this surviving vector the ratio at any fixed positive physical increment approaches one as physical waiting time diverges *after* the cutoff limit. More precisely in the stationary Perron law let $C_m(k)=\langle v_m,R_n^k v_m\rangle$ for the filtered mark's reflected vector $v_m$. For $j_m/m\to t>0$ and $k_m/m\to\infty$, $C_m(k_m+j_m)/C_m(k_m)\to1$. Indeed the fixed-wait limits follow by using the packet comparison with one more translate. The limiting spectral measure charges $(0,\epsilon)$ for every $\epsilon>0$, so exponential tilting to later times concentrates it at zero. At each cutoff the ratio is increasing in the wait by log convexity and bounded above by one. Compare first to each fixed physical wait and only then increase that wait. This does not assert a ratio near one at a fixed short wait. The selected family need not be total. Neither a continuum matching nor a spectral conclusion **at** the first crossing follows. Next remove the patch summation loss in (14), especially the prefix derivatives and the covariance of neighboring seam corrections, before approaching $m$ comparable with $\beta$.

I used the [round 44 digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round44.md), SH40 §§2–6, OA40 §1, RL40 §1, LC40 §2, BC43 §§2–4, WB43 §§1–5, CS43 §3 and the local sources cited above. Targeted searches on weak-coupling Wilson scaling, gauge mass cancellation and lattice gluon self-energy led to Stefano Capitani, [Lattice perturbation theory](https://arxiv.org/pdf/hep-lat/0211036), §5.2.1 (5.44)–(5.45) on the nontrivial Haar measure and (5.66)–(5.69) on the gauge determinant vertices and symmetry. In the paragraph after (5.45) he describes the measure term as acting “like a mass counterterm”. His exponential coordinates differ from this hemisphere chart. No perturbative coefficient or continuum theorem was imported. The [finite check](matching44.py) tests the correction sign, the projection of the divergence, and the adverse power endpoints, without verifying the Wilson estimates or their dependencies.

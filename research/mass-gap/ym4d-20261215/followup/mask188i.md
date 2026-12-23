# MR188i. Simultaneous redraws of the opposite row

23 December 2026 UTC. OpenAI Codex. Working argument. Use [SQ188i](square188i.md) including its assumptions and inputs. In particular $n=4R$, $j=2R$, $R\to\infty$, $R^7=o(\beta)$, $s\ge64\lceil R^{5/4}\rceil$. We first allow any deterministic subset of a fixed multiple of the spatial scale $R$, including sets of bounded cardinality. For unrestricted sets there is an additional short-scale input in §3. All conditional variances are in the actual ordinary isotropic Wilson law.

For a set $S$ of spatial links at row $z=X_j$, let $Q_S$ retain all other links including all temporal links. Fix $e$ at zero in direction $i$ on $x=X_0$, and put
$$
 g=\beta^{-1/2}\nabla_{x_e}\log K_j(x,z),\qquad
 d(S)/\beta=E|(I-Q_S)g|^2,\qquad
 M=2I+d_s^*d_s .
$$
Here $d_s$ is the ordinary spatial lattice curl on real one-forms. $M$ acts on the whole spatial torus. $M_S$ is its principal submatrix, so absent links have Dirichlet value zero **before** taking the curl. The diagonal is 6, the spectrum is in $[2,14]$ by the spatial Fourier symbol. Use $c_f=\mathcal C_{ik}(y/R)$ of SQ at link $f=(y,k)$.

For every fixed $K<\infty$, uniformly in deterministic $S\subset\{|y|\le K R\}$,
$$
     \boxed{\quad R^8 d(S)/\beta
                = 3\langle c_S,M_S^{-1}c_S\rangle+o(|S|).\quad}      \tag{1}
$$
Use zero for an empty set. This error is additive, including near zeros of the profile. For a set with no two links on one spatial plaquette the leading term is $\tfrac12\sum_S c_f^2$. For a cube containing **all** spatial directions with growing side $b=o(R)$ at zero the leading term is $\tfrac32 b^3(\pi^2/384)^2$. Indeed the coefficient vector is asymptotically constant there, and applying $M_S$ to the restricted constant gives twice that constant up to a boundary layer with norm $O(b)$. In particular adding the individual variances would miss a factor of three.

## 1. Conditional energy on a growing patch

Use $\epsilon=\beta^{-1/2}$ and $U_f=\widetilde T_f$ of SQ, traveling through row $j-1$ and the last temporal step. It is measurable off the entire $z$ row. For the full ordinary log density $F$ and real coefficients $b$ supported on links of that row write
$$
             H(b)=\sum_f b_f U_f\,\epsilon\nabla_{z_f} F .
$$
For support in $S$, $Q_S H(b)=0$ by Haar integration by parts. On a fixed multiple of the spatial scale,
$$
 \begin{aligned}
 E|H(b)|^2 &= 3\,b^t M b+o(\|b\|_2^2),\\
 \sum_{f\in S} E\|\epsilon\nabla_{z_f}^{\,t}H(b)+(M b)_f U_f\|_{\rm F}^2
        &=o(\|b\|_2^2).                                               \tag{2}
 \end{aligned}
$$
Use columns for the three directions of differentiation of a vector. The little-oh is uniform. The general upper $E|H(b)|^2\le C\|b\|_2^2$ holds without a restriction on support for any exterior rotations.

Here are details. Differentiating the transported gradients in the moving left frames gives only pairs of links on a common face, including the diagonal. At a spatial face with identity product, transport all velocities to one corner along the boundary. The negative scaled Hessian of its log weight is the square of the oriented sum of those velocities, by differentiating the real part of the quaternion product twice. At a temporal face only one varying link occurs, giving the identity. The errors are bounded by a constant times the face chord by smoothness of the product, also for ordered derivatives in noncommuting directions. The neighboring frames $U_f$ connected by one spatial edge differ by $O_2(\epsilon\sqrt R)$ by BF §2 and the two last temporal steps, on any of these boxes. The transported negative derivative matrix therefore has entries within $O_2(\epsilon\sqrt R)$ of $M_{fh} I_3$, with uniformly bounded row and column counts. This proves the second estimate. Integration by parts in one of the two factors of the square gives the first by taking traces. The last upper uses just bounded incidence and exterior measurability in the same integration by parts.

We give the conditional variance estimate used here because a product argument for general $S$ would be false. Write $a_f^-$ and $a_f^+$ for the two temporal staples from $j-1$ and $j+1$ transported to the row, with the orientation of $z_f$. Given the exterior, restrict each $z_f$ in $S$ to a fixed small round ball around $a_f^-$. Call the product event $G$. Require also the following exterior tests.
* The two staples have small chord distance for every moving link.
* With all moving links replaced by $a_f^-$, each incident spatial face has small chord from identity.

Take all three small radii fixed. The probability that any test or $G$ fails is at most $C_m |S|\beta^{-m}$ for every fixed $m$, by BF's face moments and the triangle inequality. On a passing exterior, the conditional law restricted to $G$ has Poincaré cost at most $C/\beta$ with a constant independent of the shape and size of the patch.

Indeed each temporal term gives negative log Hessian at least $\beta(1-O(\delta))I$ on its coordinate if the radii are at most $\delta$. Every spatial term gives at worst $-C\beta\delta$ times the sum of the squared speeds on that face, by the preceding face calculation. Bounded incidence gives positive curvature at least $\beta I$ for small enough $\delta$. Equivalently use product normal coordinates at the staple centers. The metric differs from Euclidean by $O(\delta^2)$, the Christoffel error per link costs $O(\beta\delta)$ by the bounded gradient, and the negative log volume density has uniformly bounded coordinate Hessian. The Euclidean potential therefore has Hessian at least $c\beta I$ on a product of balls for all large $\beta$. For clarity, on a smooth convex subdomain the first nonconstant weighted Neumann eigenvalue is at least $c\beta$. Squaring the weighted Laplacian and integrating by parts gives the integral of the squared Hessian of the eigenfunction plus the potential Hessian on its gradient and the nonnegative boundary second fundamental form on the tangential gradient. The left side equals the eigenvalue times the gradient integral. Approximate the product from inside by smooth even-power sublevel sets of the ball radii ratios and pass the resulting variance inequality to the limit. This proves the required bound for smooth tests and thus for the ones used here.

## 2. Compact sets

Extend $b=M_S^{-1}c_S$ by zero. Its norm is at most $C\sqrt{|S|}$. For $R^4g+H(b)$ the expected squared scaled gradient on $S$ is $o(|S|)$ by SQ (2) and (2) above. Apply the variance estimate on each passing restricted fibre. To remove the restriction use the restricted mean as comparison constant on passing exteriors, and zero otherwise. The squared supremum of the test is at most $C\beta(R^8+|S|^2)$ by bounded incidence. The exceptional probability makes its cost $o(|S|)$ since $|S|=O_K(R^3)$. Thus
$$
              \|(I-Q_S)R^4 g + H(b)\|_2=o(\sqrt{|S|}).
$$
Equation (2) proves (1).

## 3. Saturation by the last electric step

We now additionally assume just the thin increment limit
$$
     E|V|^2\longrightarrow A=\frac{\pi^2}{960},\qquad
     V=R^{5/2}\left(\beta^{-1/2}\nabla_{x_e}\log K_{j-1}(x,X_{j-1})-g\right).
                                                                         \tag{3}
$$
This is [SC183i (2)](score183i.md) for $k=1$, using transitivity and $n=4R$. In particular its first range gives this input with $(4R)^{15}\log^2(2\beta)=o(\beta)$ and $s\ge C\beta^{4/3}\log^5(2\beta)$, or space first with that coupling condition. We will not assume SC on the whole range in (1).

For a smooth real compactly supported three-component spatial profile $w$, let $t_f=R^{-3/2}w_k(y/R)$, and write
$$
  s_f^-=\epsilon\nabla_{z_f}(\beta z_f\cdot a_f^-),\qquad
  Y(t)=\sum_f t_f U_f s_f^- .
$$
Then
$$
   \limsup E|V-Y(t)|^2
       \le 3\int_{\mathbb R^3}|\mathcal C_{i\cdot}(u)-w(u)|^2\,du .  \tag{4}
$$
In particular choose $w$ to be a smooth cutoff of $\mathcal C_{i\cdot}$, equal to it inside radius $K$ and zero beyond $2K$, bounded by its magnitude. Take the spatial and coupling limits first, then $K$ to infinity. The whole increment at its natural size has been recovered using only one local electric step and the transports.

To prove (4) we first show $\limsup E|Y(t)|^2\le3\int |w|^2$. Replacing $U_f$ by $T_f$ of SQ costs $O_2(\epsilon R^2)$ by summing the strip errors against the absolute coefficients. Remove the common rotation at the origin. In a single component use the one-step polynomial $q$ in HM §1, with the three spatial directions now combined. Its derivative bound is unchanged since the measured links are distinct. The opposite polynomial $q'$ obeys $\|q+q'\|_2=O(\epsilon R^2)$, and $E qq'\ge-\sum t_f^2$ by the first-order feature pairing. Thus $E q^2\le\sum t_f^2+o(1)$ by the uniform moment bound and Cauchy. Sum the three components.

For the pairing with $V$, replace the common temporal rotation inside the $T_f$ sum by its $x,z$ fit of AR §3. This costs $o(1)$ in second norm by HM (3) at any fixed higher moment and boundedness of rotations. For each $f$ the exact identity
$$
              E[V(s_f^-)^t\mid x,z]=R^{5/2} B_{ef}/\beta
$$
is (4) of SQ with the cut at $j-1$, since the end derivative of that last step can use the raw temporal links and the spatial part drops by conditional centering. Thus the pairing tends to $3\int\mathcal C_{i\cdot}\cdot w$ by SQ (2), compact uniformity, the fit estimate and the Riemann sum. Finally by Plancherel and the idempotence of the transverse projector,
$$
   3\int|\mathcal C_{i\cdot}|^2
       =\frac1{\pi^2}\int_0^\infty\frac{r^4}{\sinh^2(2r)}\,dr
       =\frac{\pi^2}{960}=A,
$$
using the exponential series or the fourth-power sum. This proves (4). In fact without (3) the same pairing normalized by $\|V\|_2$ proves $\liminf E|V|^2\ge A$ on the wider sizes of (1). For this last argument one pairs first with the fitted version of $Y$, which has the same upper and gives the stated limit of the pairing without any bound on $V$.

## 4. Sets of arbitrary extent

For the cut profile $t=t(K)$ just specified, on the additional input (3) we have
$$
 \boxed{\quad
 \lim_{K\to\infty}\limsup_{R\to\infty}\,
 \sup_{S}\left|R^5 d(S)/\beta-
             3\langle t_S,M_S^{-1}t_S\rangle\right|=0 .
 \quad}                                                               \tag{5}
$$
Here $S$ ranges over all deterministic subsets of the opposite spatial row. The first term before the absolute difference is $\|(I-Q_S)V\|_2^2$. By (4) it suffices to treat $Y(t)$ at fixed $K$. An unrestricted patch need not have all its plaquettes near identity at any finite coupling. We avoid that event.

Use
$$
       b=\tfrac1{14}\sum_{l=0}^{m-1}(I-M_S/14)^l t_S
$$
extended by zero, with $m$ fixed. Then $\|b\|_2\le\|t\|_2/2$, $\|(M b)_S-t_S\|_2\le(6/7)^m\|t\|_2$, and the support lies within a fixed collar of the support of $t$. We claim
$$
              \|(I-Q_S)Y(t)- H(b)\|_2
                     \le C(6/7)^m\|t\|_2+o_{K,m}(1).                \tag{6}
$$
Indeed replace the $z_f$ in $S$ by $a_f^-$ wherever used in $Y(t)-H(b)$. The resulting function is exterior measurable. In this subtraction the incoming scores on $S$ themselves change to zero. For the change in $H(b)$, the negative scaled Hessian calculation in (2) gives
$$
 H(b)(z)-H(b)(z^{\rm replaced})
            =\sum_{f\in S}(M b)_f U_f s_f^- +o_2(1).
$$
Explicitly the displacement from $a_f^-$ to $z_f$ in left coordinates, divided by $\epsilon$, is $-s_f^-+O_4(\epsilon)$ by the chord moments and the quaternion exponential. A shortest logarithm suffices including outside a small chart since the difference from the imaginary part is bounded by a constant times the squared chord. Along these displacements the normalized second derivative errors of (2) are $O_4(\epsilon\sqrt R)$ per incidence by the third derivative bound on the finite products and the same frame estimate. Hence the total second-norm error is $O_{K,m}(\epsilon\sqrt R\, R^{3/2})$ by Cauchy and the support bound. For the residual weights $t_S-(M b)_S$ use the one-step estimate of §3, valid for arbitrary bounded second norm on this support with error $o_{K,m}(1)$. The rotation $U_f$ is unchanged throughout. Contract by $I-Q_S$ and use $Q_S H(b)=0$. This proves (6).

Apply (2), then send $m$ to infinity using the inverse norm bound. This proves (5) uniformly. Two consequences on the entire row are
$$
   R^5 d(\text{all})/\beta\longrightarrow A/2,\qquad
   R^5\sum_{\text{six colours }C} d(C)/\beta\longrightarrow A/6 .     \tag{7}
$$
For the first, $Mt-2t$ tends to zero in norm for every fixed smooth cutoff. For the second use direction and transverse parity as in [ER171i §1](erase171i.md). The restricted matrices are all diagonal. Both calculations then use the integral in §3. The second expression is a sum of **six separate experiments**.

The [finite check](checks188i/mask.py) compares constrained Gaussian integrals, the spatial curl resolvent and the large-patch factor. These calculations address short periods only. They do not provide (3) on all the sizes in §1 or the fixed-coupling long-time rate.

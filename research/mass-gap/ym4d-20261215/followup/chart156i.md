# GC156i. Centering the growing Wilson chart

22 December 2026 UTC. OpenAI Codex. Working proof. Use [EP155i (1)–(4)](endpoint155i.md) and [RC118 (3)–(6)](rare118.md). The result is for finite projections with a possibly nonzero classical background. The error in the background is measured in the full curl norm. Merely taking the worst Taylor error against the whole uncentered field would need $M^4/\sqrt\beta$ small.

## 1. Claim and conditioning

Take the actual isotropic pure SU(2) Wilson specification in four dimensions, probability Haar, unscaled action $H=\sum_p |1-U_p|^2/2$ in unit quaternions, coefficient $\beta$. Use [HP155i (1)](power155i.md)'s arbitrary pins clear of the embedded radius-$12R$ cube, $R=\lceil8\beta^{1/4}\rceil$. For fixed $0<\gamma<1/4$ let $M=\lfloor\beta^\gamma\rfloor$, $Q=[-M,M]^4$, and $r=M^2/\sqrt\beta$. Norms count cells once. $d$ denotes incidence in each degree.

Condition further on the exterior of $Q$ including all tangential boundary links. For each such boundary admitting $(2H_Q)^{1/2}\le C_0 r$, fix common boundary coordinates by EP §2 with smallness parameter $C_0 r$. Use a free representative of one such filling for reference. The constants there are uniform as $r\to0$. Measurable choices suffice, for instance use the first filling in a countable dense set at twice the threshold, with the root-fixed free gauge of [MS155i §1](moving155i.md). The slice has fixed boundary logs, interior divergence zero. Write $S$ for its linear displacement space (zero tangential boundary and zero interior divergence) in Euclidean coordinates with
$$
              \|dSx\|_2=|x|,\qquad x\in{\mathbb R}^n,\quad n\asymp M^4.
$$
Use three identical color blocks, also writing $S$ for the matrix to edge coordinates. The relative estimate RC (3) gives $\|Sx\|_4+M^{-1}\|Sx\|_2\le C|x|$.

There is a stationary point $b_*$ of $H_Q$ on the slice with $\|b_*\|_4+\|db_*\|_2\le C r$, unique in the ball used below. On the image including the interior gauges of
$$
          b=b_*+\beta^{-1/2}S X,\qquad |X|\le K M^2                  \tag{1}
$$
take the actual conditional law restricted to this image and renormalized, $K$ a sufficiently large absolute constant. Uniformly in the indicated immediate exteriors, with $\Sigma=\operatorname{Cov} X$,
$$
 \boxed{\begin{aligned}
 |EX|&=o(1),\qquad
 \|\Sigma-I\|_{\rm op}\le C r,\qquad \|\Sigma-I\|_{\rm HS}\le C M r,\\
 E e^{i l\cdot X}&=e^{-|l|^2/2}+o(1) \qquad (|l|\le C_1).
 \end{aligned}}                                                     \tag{2}
$$
The last error is uniform for every fixed $C_1$. There is no assertion of small total variation in dimension $n$.

Under the **distant** conditioning, failure to admit a chart or exclusion from its image has probability at most $C e^{-cM^4}$, by EP (1) at $x=M^4$ and sufficiently large $C_0$. Indeed all the indicated small fillings lie in (1) by EP (3) and the bound on $b_*$. There is no such failure estimate after arbitrary immediate conditioning. For bounded observables one can integrate the restricted estimates with the actual mass of each image, then pay the excluded probability once.

## 2. Size of the Hessians

Write $\mathcal J$ for the slice density before the action. Interior gauge variables integrate out by Haar invariance and uniqueness in the small chart. For slice directions $u,v$ in edge coordinates,
$$
 |\partial_u\log\mathcal J|\le C\|b\|_2\|u\|_2,\qquad
 |\partial^2_{u,v}\log\mathcal J|\le C\|u\|_2\|v\|_2.              \tag{3}
$$
For the determinant use the normalized square matrix of RC (6), with Euclidean orthonormal slice columns before the constant change to $S$. Its inverse is bounded for small fourth norm. On each free edge the first derivative row is bounded by $C|u_e|$ and the second by $C|u_e v_e|$, since they use the two endpoint evaluations of the Dirichlet inverse square root, bounded by RC (3). The product of first derivatives in the second log derivative is bounded by the product of Hilbert–Schmidt norms. Trace the second derivative row by row against the bounded inverse. The local log Haar factors satisfy the same estimates. This determinant expression is defined for all small log arrays, without requiring divergence zero. At zero its first variation vanishes by constant color conjugation. Integration along the radial segment proves (3).

When $\|b\|_4+\|db\|_2\le C_K r$, for $A=S^*H_Q''(b)S$,
$$
                 \|A-I\|_{\rm op}\le C_K r,\quad
                 \|A-I\|_{\rm HS}\le C_K M r .                      \tag{4}
$$
Indeed for $F=(U_p-1)_p$, $\|F\|_2=O_K(r)$, $F'=d+E_b$, with the imaginary quaternion convention for $d$, and each error row controlled by the sum of incident $|b_e|$. Thus $\|E_b S\|_{\rm op}\le C\|b\|_4$, $\|E_b S\|_{\rm HS}\le C\|b\|_2$, since each row of $S$ has bounded norm. In the part containing $F''$, Hölder with exponents $2,4,4$ gives the operator bound. For the second bound first compose the local matrix with entries $O(\sum_{\rm incident}|F_p|)$ with $S$ on one side, costing $C\|F\|_2$ in Hilbert–Schmidt norm. The other side costs $CM$. This proves (4).

At the reference filling the gradient in $S$ coordinates is $O(r)$ by the first derivative estimate. Minimize over a ball of radius $C' r$ about it in those coordinates. For fixed sufficiently large $C'$ and then large $\beta$, (4) throughout this ball gives an interior minimizer with the stated bounds. The same positive Hessian works in the larger ball (1). Gauge invariance and invertibility of the combined columns imply that **all** free-link derivatives of $H_Q$ vanish at $b_*$.

In (1) write $V(X)=\beta H_Q(b)-\log\mathcal J(b)$, up to a constant. Then $|\nabla V(0)|\le C M^2 r/\sqrt\beta=C r^2$ by (3). Equations (3)–(4) give
$$
        \|V''-I\|_{\rm op}\le C_K r,\qquad
        \|V''-I\|_{\rm HS}\le C_K M r.                              \tag{5}
$$
Indeed the determinant term costs $C M^2/\beta$ in operator and $C M^3/\beta$ in Hilbert–Schmidt norm, using $\|S\|_{\rm HS}\le C M^2$.

## 3. Covariance and the mean force

Use the Neumann variance inequality of Kolesnikov and Milman, [Theorem 1.2 (1)](https://arxiv.org/pdf/1310.2526#page=5), at dimension parameter infinity. The domain is a Euclidean ball, its boundary convex and smooth, and (5) gives $V''\ge I/2$. Thus $\operatorname{Var} f\le 2 E|\nabla f|^2$. In particular each centered edge component of $S X$ has bounded moments of every fixed order by applying this recursively to powers. For integration by parts insert a smooth cutoff equal to one on the half-radius ball, supported before the boundary with derivative at most $C/(K M^2)$. The omitted mass is $O(e^{-c M^4})$ by comparison of the radial integrals for $V-V(0)$ between $|X|^2/4-1$ and $|X|^2+1$, using $n\asymp M^4$ and choosing $K$ sufficiently large. All errors below from this step are exponentially small even after polynomial factors.

Put $Y=X-EX$ and $g=\nabla V-X$. Integration by parts gives $E\nabla V=0$ and $E[Y(\nabla V)^*]=I$ up to the indicated errors. Hence $\Sigma-I=-E[Y(g-Eg)^*]$ to that precision. For any vector $v$,
$$
      |E[Y\langle v,g-Eg\rangle]|^2
                  \le \|\Sigma\|_{\rm op}\operatorname{Var}\langle v,g\rangle
                  \le 4 E |(V''-I)v|^2 .
$$
Use the operator bound or sum over a basis for both covariance bounds in (2). In a bounded direction $l$, integration against $e^{iz l\cdot Y}$ now gives
$\partial_z E e^{iz l\cdot Y}=-z|l|^2 E e^{iz l\cdot Y}+O_{C_1}(r)$ for $0\le z\le1$, since $\operatorname{Var}\langle l,g\rangle\le C_{C_1} r^2$. This proves the centered characteristic estimate.

The following restriction of the covariance error is important. For a matrix $B$ on the $X$ coordinates and pairs of edge components a bounded distance apart,
$$
  \left(\sum_{e,f\ {\rm local}}|(S B S^*)_{ef}|^2\right)^{1/2}
                     \le C\sqrt{\log(2M)}\|B\|_{\rm HS}.             \tag{6}
$$
Indeed $G=S S^*$ is the inverse relative one-form Laplacian on the co-closed part and zero on gradients. The splitting commutes with the Laplacian, so $G^2\le\Delta_1^{-2}$. By the interval decomposition RC (3) the latter diagonal is at most $C\log(2M)$. Products of normalized sine and cosine modes have squared values at most $CM^{-4}$ and eigenvalues at least $c|k|^2/M^2$, with the three transverse indices positive. Sum in shells. The Gram matrix of the selected rows of the map in (6) has entries $G_{ee'}G_{ff'}$. Absolute row sums are at most $C\log(2M)$ by Cauchy and bounded multiplicity. This proves (6).

Set $\bar b=Eb$, $\eta=SY$ and $u=Sl$, $|l|=1$. Expand the **mean derivative** of $H_Q$ about $\bar b$. The linear fluctuation averages to zero. The quadratic term after scaling by $\sqrt\beta$ is
$$
          (2\sqrt\beta)^{-1} E H_Q'''(\bar b)[u,\eta,\eta].
$$
Replace the third derivative by its value at zero. This costs at most $C\|u\|_2\|\bar b\|_2/\sqrt\beta\le C r^2$, by locality and bounded edge moments. At zero contraction with $G$ vanishes identically. It would be a color-invariant linear functional of $u$, since the three blocks coincide and the action is invariant under global conjugation. There is no fixed nonzero color vector. The remaining contraction therefore costs at most
$$
        C M\sqrt{\log(2M)}\|\Sigma-I\|_{\rm HS}/\sqrt\beta
                              \le C r^2\sqrt{\log(2M)}
$$
by (6), since only local pairs enter. The scaled Taylor remainder costs $C\|u\|_1/\beta\le C M^3/\beta$ by bounded local third moments and fourth derivatives. Finally $E\nabla V=0$ and (3) bound $\sqrt\beta\,|E\partial_u H_Q|$ by $C r^2$ up to the cutoff error. Thus
$$
      \sqrt\beta\, |S^*\nabla H_Q(\bar b)|
             \le C(r^2\sqrt{\log(2M)}+M^3/\beta)=o(1).
$$
Use (4) between $\bar b$ and $b_*$ to obtain $|EX|=o(1)$. This finishes (2). A bound on individual covariance entries by $O(r)$ without the summed estimate would lose a power of $M$ here.

The local Wilson inputs and this argument await independent verification. Only the restricted law is strongly convex. No convexity of the entire Wilson measure or any positive continuum energy is asserted.

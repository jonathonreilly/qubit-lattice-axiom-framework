# HC195. Following the negative Wilson directions without choosing an eigenbasis

26 December 2026 UTC. Working estimate in the supplied pure isotropic four-dimensional Wilson SU(2) theory. Use [HW194 (1)](force194.md)'s conventions on ordinary tori, product unit spheres, probability Haar, $V$ the sum of one minus the plaquette half trace, density proportional to $e^{-\beta V}$. The following conditional estimate also holds for interior links with the same action and arbitrary frozen exterior. No continuum claim.

## 1. A conditional square with a logarithmic price

Let $J$ consist of any nonempty set of links, $n=3|J|$, $D=(\operatorname{Hess} V)_{J,J}$ in fixed invariant frames, $\lambda_1\le\cdots\le\lambda_n$ with multiplicities. Write $E_J$ for the exact conditional law on $J$. For $k=1,2$, every scalar $u$ in the form domain, every $s>0$ and $\beta>0$,
$$
 E_J|\nabla_J u|^2\ \ge E_J\Big[\Big(\beta\sum_{a=1}^k[-\lambda_a]_+
 -\frac{\beta\log N_k}{s}-C(1+s^2)\Big)|u|^2\Big],
 \qquad N_k=\sum_{j=0}^k {n\choose j}.                         \tag{1}
$$
No separation of eigenvalues, regularity of an eigenline or choice of its sign is required. Unlike a net of directions or field cells this charges the **logarithm** of the dimension of an auxiliary exterior algebra. It is valid on independent copies at the same coupling with the indicated total $n$.

**Proof.** On the direct sum of exterior powers through degree $k$ let $B$ act by adding $D$ in each tensor slot, zero in degree zero. It is symmetric and $\min\operatorname{spec}B=-\sum_{a\le k}[-\lambda_a]_+$. The conditional Hodge form is the sum of the squares of the exterior derivative and its weighted adjoint. In a normal frame it is
$$
 E_J\big(|\nabla_J y|^2+\langle y,(\mathcal R+\beta B)y\rangle\big)\ge0,
 \qquad 0\le\mathcal R\le 2k I .
$$
Indeed the unweighted curvature on one-forms is Ricci, $2I$ on each round three-sphere, and on two-forms of that factor it is the same by Hodge duality. On mixed two-forms it adds over the two factors since covariant derivatives in distinct factors commute. The additional adjoint is contraction by $\beta\nabla_J V$. Its anticommutator with exterior differentiation differentiates along that field and inserts its derivative in each slot. The first part contributes to the weighted connection Laplacian. This also proves the formula if $J$ has a boundary.

Form the matrix
$$
        A=e^{-sB/2},\quad M=A/\|A\|_{\rm F},\qquad
        \operatorname{tr}(M^* B M)\le\min\operatorname{spec}B+\log N_k/s .
$$
The inequality follows by writing the entropy of the weights proportional to $e^{-s\lambda}$ in an eigenbasis. Apply the nonnegative form to every column of $uM$ and add. The scalar derivative cross term vanishes since the squared column norms sum to one. Only $\sum_r\|\nabla_r M\|_{\rm F}^2\le C(1+s^2)$ remains to be proved. Here $r$ runs through the link frame directions in $J$ and the connection acts on each output column.

For ordinary coefficient differentiation at a point,
$$
      \sum_r |(\partial_r B)w|^2\le C|w|^2.                       \tag{2}
$$
For $D$ this follows by Cauchy in each row and counting incidences. Each entry and its first derivatives are bounded by the plaquette product rule in invariant frames, each row and column has bounded support and each entry uses a bounded number of links. The bound tensors with the identity and costs at most four times as much for the sum on two slots. The frame connection, acting on a fixed coefficient column, obeys the analogous bound by the product connection and the same two-slot argument.

In an eigenbasis of $B$ at one point, writing $b_i$ for its eigenvalues, the derivative of $A$ multiplies entry $i,j$ of $\partial_r B$ by the divided difference of $f(x)=e^{-sx/2}$, with the derivative at equality. This follows by differentiating the power series. Its squared modulus is at most $s^2(f(b_i)^2+f(b_j)^2)/8$ by integrating $f'$ on the segment, Cauchy and convexity of $f^2$. By symmetry and (2) the summed squared derivative is at most $Cs^2\|A\|_{\rm F}^2$. Normalizing projects off the radial derivative and divides by $\|A\|_{\rm F}$. Adding the frame contribution gives the required estimate. This proves (1), first for smooth inputs and then by density.

## 2. Where one-forms can go

Use the full one-form operator $\mathcal H$ and quadratic form $Q$ of HW194. For one-forms $z$ supported in the **component index** on $J$, use (1) on $|z|$ with $k=2$, the metric norm inequality and nonnegative Ricci. With $\lambda_-=\min(0,\lambda_1)$,
$$
 Q(z)\ge \beta E\big[\langle z,(D-\lambda_- I)z\rangle
                       +[-\lambda_2]_+ |z|^2\big]
       -C[1+(\beta\log(2n))^{2/3}]\|z\|^2 .                     \tag{3}
$$
Take $s=(\beta\log(2n))^{1/3}$. For $z$ supported **off** $J$ the derivative and potential on the complement instead make a nonnegative conditional Hodge form there. Only the derivatives on $J$ remain, so (1) with $k=1$ gives
$$
 Q(z)\ge \beta E\big([ -\lambda_1]_+|z|^2\big)
          -C[1+(\beta\log(2n))^{2/3}]\|z\|^2 .                   \tag{4}
$$
In (4) the expectation is of the full product. The bound holds even when each component reads all links.

For example, split a low form $v$ into $y_l=p_l v$ using [NP194 (3)](patch194.md) at radius $R=\lceil\beta^{1/6}\rceil$, $\beta\ge2$. Any sets $J_l$ containing those component supports with $3|J_l|\le n$ may be used. If $Q(v)\le\rho\|v\|^2$, the sum over $l$ of the nonnegative expectations in (3) is bounded by
$$
        C(\rho/\beta+\beta^{-1/3}\log^{2/3}(2n))\|v\|^2 .          \tag{5}
$$
This improves the power in [round 194 (6)](sources194.md) for polynomial windows. For one fixed $J$ the **first** negative direction thus has a second effect. Once it is below $-t$, a field supported on the other components has to pay at least $\beta t/2$ there by (4) if supported on this event and $\beta t^3\ge C\log^2(2n)$, $0<t\le1$. This is the collar estimate used to isolate the first direction in a transfer test. Neither (3) nor (5) charges a gradient lying precisely along that line. A free massless Gaussian has no such negative line. Excluding these directions alone cannot supply a physical lower bound.

[Finite diagnostics](columns195.py) check the two exterior powers, a crossing, the derivative estimate, the entropy price and the error from using only one exterior degree. No independent or formal verification.

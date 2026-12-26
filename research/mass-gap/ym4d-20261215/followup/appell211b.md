# AP211b. The leading operator on the whole Wilson vacuum complement at strong coupling

26 December 2026 UTC. Working proof on the exact stationary law of [WG211b](ward211b.md). Write $P$ for the physical transition with both spatial halves, temporal Haar integral, Perron divisor and ground-state conjugation. Use the isotropic pure Wilson SU(2) action $\beta(1-\operatorname{Tr}U_p/2)$ with probability Haar. The earlier fourth-power estimate can be sharpened to an operator expansion. This does **not** extrapolate to logarithmic running.

## 1. Statement

For every spatial side $s\ge4$ take the set $\mathcal C$ of unoriented simple length-four cycles, counting each cyclic word and its reverse once. On a cycle $a$ write $p_a$ for the scalar part of the quaternion product with inverses on reversed edges. Let
$$
       Lc=\sum_{a\in\mathcal C} c_a(p_a-E_\pi p_a)
$$
in the stationary row law $\pi=\psi^2 dx$. On the centered space, with absolute constants independent of side as $\beta\downarrow0$,
$$
  \boxed{\displaystyle
    \|P-\beta^4 LL^*/64\|\le C\beta^5,\qquad
    \|L^*L-I/4\|\le C\beta.}                                      \tag{1}
$$
Here $P$ kills the part orthogonal to gauge invariants, as does $L^*$. In particular the first $|\mathcal C|$ excited ratios are $(\beta/4)^4+O(\beta^5)$, and every subsequent ratio is $O(\beta^5)$ by min-max. There are $3s^3$ elementary plaquettes and, only at $s=4$, $3s^2$ additional straight windings. Indeed a closed length-four walk either has zero net integer displacement, giving the simple elementary squares, or uses all four steps along one periodic coordinate. Volume independence in (1) is essential. An error bounded separately on each plaquette would not give the conclusion.

## 2. A uniform degree remainder

Use the stationary **temporal-gauge** pair law of WG211b, with density proportional to $\rho(x)e^{\beta x\cdot y}\rho(y)$ and $\rho=M\psi$. Denote its conditional law of $Y$ given $X=x$ by $\nu_x$. The corresponding transition acting on invariant readings is precisely $P$. We work first with real centered invariant $f$, and extend
$$
        h(x)=\int f(y)\,d\nu_x(y)
$$
to ambient real coordinates by the same normalized tilt, including off the unit spheres.

For $0<\beta\le1/72$, both $\pi$ and $\nu_x$ at every unit row $x$ have Poincaré constants bounded by an absolute $C$ on **all** scalar readings, in the convention $\operatorname{Var}v\le C E|\nabla v|^2$. For $\pi$ use the open-strip curvature proof of WG211b §4. For $\nu_x$ use its one-sided approximation there and in §3, with an additional field $\beta x\cdot Y$ at the boundary. The Hessian loss from this field is at most $\beta I$ on that row, leaving $2-25\beta>0$ in the same integrated Bochner argument. This is a bounded unit tilt. No field of arbitrary size is needed. The finite-strip bounds pass to the respective marginal at fixed size by Perron convergence, including for noninvariant tensor components.

Define the symmetric Appell tensors at a fixed tilt $x$ by the Taylor coefficients
$$
 \frac{e^{t\cdot y}}{\int e^{t\cdot y'}d\nu_x(y')}
       =\sum_{k\ge0}\frac{\langle A_{k,x}(y),t^{\otimes k}\rangle}{k!}
$$
near $t=0$. Then $A_0=1$, higher tensors have mean zero, and $D^k h(x)=\beta^k\int f A_{k,x}\,d\nu_x$. For any symmetric tensor $D$,
$$
 \|\langle D,A_{k,x}\rangle\|_{L^2(\nu_x)}
               \le C^{k/2} k!\|D\|_{\rm HS}.                     \tag{2}
$$
Differentiate only in the variable $y$ at fixed law. The $i$th ambient derivative is $k\langle D_{i,\cdot},A_{k-1,x}\rangle$. The spherical gradient is bounded by the ambient one. Apply Poincaré and sum the induction hypothesis over $i$. This proves (2) from the constant case. By duality and stationarity,
$$
    \|D^k h\|_{L^2(\pi;\mathrm{HS})}\le(\sqrt C\beta)^k k!\|f\|_\pi.
$$
All differentiations are valid for $L^2$ inputs at each finite side by compact support and strictly positive bounded density ratios. Taking $k=1$ and using the row Poincaré inequality already gives $\|P|_{\mathbf1^\perp}\|\le C\beta$.

For any fixed $d$ subtract from $h$ the polynomial $\langle E_\pi D^d h,x^{\otimes d}\rangle/d!$, then the analogous degree $d-1$ polynomial for the remainder, down through its mean. The final remainder has every ambient derivative through order $d$ of mean zero on the row law. Componentwise Poincaré from order zero up to $d+1$ bounds its $L^2$ norm by
$$
                 (C\beta)^{d+1}(d+1)!\|f\|_\pi.                   \tag{3}
$$
The tensor norms here count all ordered slots. Each polynomial is gauge invariant by equivariance of ambient differentiation and invariance of $\pi$.

## 3. Identify the fourth-order tensor

Take $d=4$. Group the subtracted polynomials by edge multiplicities, which gauge transformations preserve. A central minus sign at a vertex forces even incident degree in each nonzero group. If the distinct support edges form a forest, vertex gauges can set all of them to identity, and the restriction is constant. The remaining possibility at degree at most four on this simple triangle-free lattice is exactly one simple four-cycle. On its four distinct links an invariant multilinear term is proportional to $p_a$. Gauge three edges to identity. The remaining real linear functional must be conjugation invariant and therefore proportional to the scalar part. Multilinearity extends the assertion from unit to ambient links, using quaternion conjugation for every inverse.

Let $U_a$ be the symmetric fourth tensor for the resulting ambient polynomial $p_a(x)=\langle U_a,x^{\otimes4}\rangle$. Its squared norm is $64/4!$. In one ordered block exactly $4^3$ quaternion basis products have nonzero scalar part, of modulus one, and symmetrization divides the squared norm by $4!$ over disjoint blocks. Distinct cycles have orthogonal tensors. Thus after centering, (3) gives $h=L b+O_{L^2}(\beta^5\|f\|)$ with
$$
     b_a=\frac{\beta^4}{64} E_{X,Y} f(Y)\,W_{a,X}(Y),\qquad
               W_{a,x}=\langle U_a,A_{4,x}\rangle .              \tag{4}
$$

At each fixed unit $x$, $W_{a,x}-p_a$ is a polynomial on the four links with values and first derivatives bounded by $C\beta$ uniformly. Indeed expansion of the reciprocal series uses moments on nonempty subsets of the distinct links. Each such coordinate product has zero Haar mean, and the joint density on these four links against product Haar lies between $e^{-C\beta}$ and $e^{C\beta}$ by the bounded number of incident interactions on the tilted strip. This property passes to $\nu_x$. The coefficients in the finite expansion obey the asserted bound. No derivative with respect to $x$ is used here.

Each link belongs to boundedly many of the cycles. Consequently the conditional variance under $\nu_x$ of $\sum c_a(W_{a,x}-p_a)$ is at most $C\beta^2\|c\|^2$ by its gradient and Poincaré. Since $E_{\nu_x}W_{a,x}=0$, comparison with $p_a-E_{\nu_x}p_a$ followed by Cauchy in the joint law gives
$$
        b=\frac{\beta^4}{64}\big[L^*f-L^*P^2 f+
                                  O_{\ell^2}(\beta\|f\|)\big].    \tag{5}
$$
For the second term condition on $X$ in both factors and use reversibility on invariant functions. In particular one cannot sum the error in uncentered local means over all cycles.

## 4. The stationary covariance without a volume loss

Use a middle row of a finite open axial strip and then its stationary limit. For $g=\sum c_a p_a$ in that row, $-\Delta g=12g$ by the four distinct linear quaternion factors. With strip density proportional to $e^{-H}$, integration by parts gives
$$
   12\operatorname{Var}(g)= E|\nabla g|^2-
               \operatorname{Cov}(g,\nabla H\cdot\nabla g).
$$
The first term is $3\|c\|^2+O(\beta)\|c\|^2$. Indeed only overlapping pairs have a common derivative, each row of that matrix has bounded support, and each entry differs from its Haar value by $O(\beta)$ by the bounded-support conditional comparison. At Haar, integration by parts and orthogonality give $12/4$ on the diagonal and zero elsewhere. Both $\operatorname{Var}(g)$ and $\operatorname{Var}(\nabla H\cdot\nabla g)$ have direct bounds by the strip Poincaré inequality. The first is at most $C\|c\|^2$, the second at most $C\beta^2\|c\|^2$ since it is a sum of local contributions with bounded overlap and first derivatives bounded by $C\beta |c_a|$ per cycle. The covariance is therefore $O(\beta)\|c\|^2$. This gives the second part of (1). Combine (5), the resulting bounded norm of $L$, and the elementary $O(\beta)$ transfer bound to prove the first. Complexification preserves the operator norm.

**Decision.** The leading action on the entire vacuum complement, including the first hidden levels outside the cycle space, is controlled here only near zero inverse coupling. The leading plaquette power was already present in the strong-coupling physics of [WG211b §5](ward211b.md). No novelty claim. The factorial in (3) and the curvature restriction both prevent carrying this proof to $\beta(m)\asymp\log m$. At that tuning test a scale-dependent replacement for the uniform conditional derivative estimate (2) before using a high-degree cutoff. [Checks](appell211b.py) cover the small tori, normalization and finite series identities. All limits, including the uniform remainder, need independent review.

# PS120. Paying for the seven-link sign by moving both spatial rows

20 December 2026 UTC. Working proof, same model lineage. No independent or formal verification. Uses the isotropic Wilson SU(2) conventions of [GD119](singular119.md) with both spatial halves, probability Haar, all time links and the actual Perron factors. The estimates below are finite and unconditional. They leave the collective lower bound and the physical gap open.

## 1. An averaged estimate on an open set of pins

Let $T$ consist of the seven time links of [SC119 §2](singular119star.md) and $Y$ the twelve spatial links pointing out of the central vertex in the two incident rows. All other variables are called the exterior. Take spatial side at least eight. At fixed exterior and $Y=y$ orient the center $u$ and the six spokes $x_a$ forwards in time. With lower and upper edges $A_a,D_a$ directed outwards, replace $x_a$ by $A_a x_a D_a^{-1}$. The $T$-dependent log density divided by $\beta$ becomes
$$
    \sum_a (u+H_a(y))\cdot x_a .
$$
Here $H_a(y)$ is the sum of the five other unit staples on the spoke, transformed by the same isometry. Their untransformed values are independent of $Y$. Dot products use unit quaternions in $\mathbb R^4$.

Let $\mathcal G$ require, in some common oriented orthonormal quaternion frame, that the six vectors differ by less than $\epsilon$ from
$$
                    B_i a,\qquad a=\pm E_i,\quad 3\le B_i\le5.
$$
Both signs use the same $B_i$. A change of this frame is implemented by the two center vertex gauges, since left and right unit multiplications generate $SO(4)$ (send the first unit to 1 and conjugate the remaining triple). The event includes a fixed open neighborhood of the pins of SC119 §§2–3. No symmetry of the other time links is required.

For some absolute $\epsilon>0$, all $\beta\ge2$ and smooth scalar or Hilbert-valued $U$,
$$
 \boxed{\quad E[1_{\mathcal G}\operatorname{Var}(U\mid T^c)]
   \le \frac C\beta E\sum_{e\in T\cup Y}|\nabla_eU|^2 .\quad}                 \tag{1}
$$
The right side integrates **all** pin values. In particular (1) does not bound the Rayleigh quotient on a pinned star. It allows any exterior fixed in advance, keeping $Y$ random with its actual weight. On a stationary interval use an interior bond or first extend the stationary law by one step at each end, so its two Perron factors are exterior. The star conditional given the original pins is unchanged by extension. On a circle use length at least four and keep any auxiliary reveal off both rows. For the neutral trace of [the handoff](sources119-slow.md), put the center seam outside the window, or first absorb the fixed crossing flip in the upper spatial coordinates. This preserves the metrics and the plaquette incidence count.

## 2. The two small caps

Write $K(y)$ for the sum of the half-traces involving $Y$ outside the six central mixed faces, dropping all constants independent of $y$. Put
$$
 M(y,u)=\sum_a |u+H_a(y)|,\qquad F=K+M,\qquad r=\beta^{-1/2}.
$$
On $\mathcal G$ and within a sufficiently small fixed neighborhood of it, the radii are bounded away from zero. Integrating the six $x_a$ gives density comparable to $\beta^{-9}e^{\beta F(y,u)}$ in $dy\,du$, up to the same overall constant. Indeed each polar integral has angular density proportional to $\sin^2 t\,e^{\beta R\cos t}$ with $R$ in a compact positive interval. Bounding $1-\cos t$ above and below by constant multiples of $t^2$ gives the comparison.

Set $h(y,u)=E[U\mid y,u,\text{exterior}]$. The conditional variance around $h$ costs $C/\beta$ times the spoke energy by SC119 §1. On this neighborhood,
$$
 |\nabla_{y,u}h|^2\le C E[\textstyle\sum_{e\in T\cup Y}|\nabla_e U|^2\mid y,u,\text{exterior}].
                                                                    \tag{2}
$$
Differentiate before rotating the spokes. A derivative of the weight produces a conditional covariance against $\beta$ times a sum of six linear functions with bounded coefficients. Its squared size is bounded by the spoke energy by applying the same product Poincaré bound to both factors. Thus (2) uses the original link derivatives.

At exact pins, $M$ depends on $z=\operatorname{Im} u$ through the sum of the three pairs
$$
      \sqrt{1+B_i^2+2B_i z_i}+\sqrt{1+B_i^2-2B_i z_i}.
$$
As a function on the closed three-ball it is even with uniformly negative definite Hessian. On $S^3$ this gives uniformly negative Hessian near the two poles. In a fixed belt about the equator the second derivative in latitude $s$ with $z=\cos s\,\omega$ is uniformly positive, since at zero it is $-\omega\cdot\partial_z M(\omega)$. Between belt and caps the gradient is bounded away from zero by radial differentiation. These properties persist for small $\epsilon$ by compactness and smoothness. In the caps the critical points $u_\pm(y)=\pm1+O(\epsilon)$ exist uniquely by the invertible Hessians. Write $F_\pm=F(y,u_\pm)$ and let $m_\pm$ average $h$ at $\exp(rp)u_\pm$, with $p$ uniform on the imaginary unit **ball**.

For all sufficiently large $\beta$, at each good $y$, the unnormalized variance satisfies
$$
 \inf_c\int|h-c|^2e^{\beta F}du\le
 C r^2\int|\nabla_u h|^2e^{\beta F}du+
 C r^3 e^{\beta\min(F_+,F_-)} |m_+-m_-|^2.                       \tag{3}
$$
Here and below constants are independent of the exterior. To see the cap estimate use geodesic polar coordinates about its critical point. For radial density $q(t)=\sin^2t\,e^{\beta F(t)}$, along every direction $F'(t)\le-c_0 t$ in the cap. Hence $\int q\le C r^3 e^{\beta F_\pm}$ and, for $r/2\le a\le t$ in the cap,
$$
              q(t)/q(a)\le C e^{-c_1(t-a)^2/r^2}.
$$
The polynomial $(t/a)^2$ is absorbed by half the quadratic decrease. On the inner ball of radius $r$ the density in normal coordinates is comparable to a constant. Ordinary ball Poincaré costs $Cr^2$ about $m_\pm$. This follows also by integrating differences along segments of pairs of points, changing the first endpoint on the first half and the second endpoint on the other. For the outer cap compare to $h(a,\omega)$ averaged over $r/2\le a\le r$. The anchor term costs at most $C$ times the inner squared norm by the radial mass bound. For the difference use the density ratio above inside $\sqrt{q(t)}\int_a^t |\partial_l h|dl$. Convolution by $C e^{-c(t-l)^2/r^2}$ costs $Cr$ in second norm. This proves the cap bound.

For completeness, on a belt with volume weight $p(s)=\cos^2 s\,e^{\beta F}$ one has $\int |g'|^2 p\ge\int (\log p)'' |g|^2 p$ by expanding the square of $g'+g(\log p)'$ for supported $g$. The last coefficient is at least $c\beta$ for large $\beta$. Off the belt and caps, expanding the square with $\nabla g+(\beta/2)g\nabla F$ gives the coefficient $\beta\Delta F/2+\beta^2|\nabla F|^2/4\ge c\beta^2$. Apply these bounds to fixed cutoffs times $h-c$ covering the complement of the caps, using overlaps inside the indicated regions. The cutoff error $Cr^2\int |h-c|^2e^{\beta F}$ is absorbed on the left. Use as $c$ the cap average with larger $F_\pm$ and the two cap mass bounds. This gives (3).

## 3. Lifting the path

At each original $y$ fix gauges making the two sets of outward links identity and the frame as in §1. Keep these gauges fixed along the path. Set $\lambda=1/12$, let $v$ be an imaginary unit and put $d_a=-v\times a$. Rotate **both** outward links at $a$ to $\exp(\lambda\sin\theta\, d_a)$ for $0\le\theta\le\pi$, writing the result as $y_\theta$. Call the paired tangent vector $D(v)$, with entries $d_a$ on each row. Its squared norm is eight.

First take the exact six fields. Use $u_\theta^0=\cos\theta+v\sin\theta$. The original loss in $M$ is at most $2(\sqrt{10}-3)\sin^2\theta$. Indeed each pair's loss is bounded by its value at $z_i=1$ times $z_i^2$, by the square-root expansion with all even nonconstant coefficients negative. Its value there is $2(\sqrt{1+B_i^2}-B_i)$. To lower bound the new $M$, keep the original maximizing spoke
$x_a=(u_\theta^0+B_i a)/|u_\theta^0+B_i a|$ fixed during the rotation. The mixed face is $\operatorname{Re}(A_a x_a D_a^{-1}\bar u)$. Its lower and upper gradients at identity are $\operatorname{Im}(u\bar x_a)$ and $\operatorname{Im}(\bar u x_a)$. Along the paired tangent they add to
$$
     2 B_i\sin\theta\,(1-v_i^2)/|u_\theta^0+B_i a|.
$$
Pairing the inverse radii by convexity and summing gives at least $(24/\sqrt{10})\sin\theta$.

Every moving link touches one central mixed face, four spatial faces and one other time face. Along a rotation the absolute second derivative of a half-trace is at most the square of the sum of its incident speeds by the product rule. Each central or spatial face has at most two moving links, each other time face at most one. Thus the quadratic Taylor loss for all faces is at most $\tfrac12(2+8+1)8\lambda^2\sin^2\theta$. This counts $K$ and leaves its first derivative $\lambda\sin\theta\, dK[D(v)]$ separate. The gain after removing that derivative is at least
$$
       \big[24\lambda/\sqrt{10}-44\lambda^2-2(\sqrt{10}-3)\big]\sin^2\theta
                   > 0.002\sin^2\theta .                            \tag{4}
$$

At perturbed pins choose $v$ in the common nullspace of the two linear forms
$$
                 d_y F(y,u_\pm)[D(v)].
$$
They act on three real coordinates. A measurable choice suffices, for instance projecting the first available coordinate onto the kernel and normalizing. The witnessing frame and lengths can be selected from a countable dense list by the strict inequalities in $\mathcal G$. Take $u_\theta$ to be the unit normalization of
$$
     \cos^2(\theta/2)u_+ + \sin^2(\theta/2)u_- + \sin\theta\,v .
$$
It is $C^2$-close to $u_\theta^0$. The radii throughout are bounded below by $3-\epsilon-1$ because the paired rotations preserve the staple lengths. Along the path one has
$$
 F(y_\theta,u_\theta)\ge \cos^2(\theta/2)F_+ +\sin^2(\theta/2)F_-+
                                    c\sin^2\theta .                  \tag{5}
$$
Indeed, subtract the two weighted endpoint heights from the left. Compare to the same expression for the exact fields with the same $K,y_\theta,v$, removing $\lambda\sin\theta\,dK[D(v)]$ from that reference expression. The difference is $O(\epsilon)$ in $C^2$ because $dK[D(v)]=O(\epsilon)$ by the two null conditions and the exact paired derivative at the poles. Both expressions vanish with first derivative at the two ends. For the perturbed one this uses criticality in $u$ and the null conditions, for the reference it follows from the exact mixed gradients. Taylor from the nearer end bounds the difference by $C\epsilon\sin^2\theta$. Use (4). No smooth choice in the original pins was used.

## 4. Integration with the true weights

Write $d=\min(\theta,\pi-\theta)$ and $\rho=\min(r,d)$. Broaden the path by independent tangent vectors $p_\pm$ uniform on the three-ball and $q_\pm$ uniform on the 36-ball cut to the half with $d_y F(y,u_\pm)[q_\pm]\ge0$ (use the full ball if zero). Use left multiplication to identify tangent coordinates. Interpolate the plus and minus vectors by convex combinations $p_\theta,q_\theta$ constant on the first and last thirds and linear on the middle third. Put
$$
             \tilde u=\exp(rp_\theta)u_\theta,\qquad
             \tilde y=\exp(\rho q_\theta)y_\theta
$$
componentwise. Paths have bounded speed, with endpoint expectations $m_\pm(y)$. By bounded second derivatives the perturbation decreases $F$ by at most $C(rd+r^2)$. On the end thirds this uses the nonnegative pin derivative at the respective endpoint and zero central derivative there. In the middle $d$ is bounded below. Thus with $F_*=\min(F_+,F_-)$, (5) implies
$$
            \beta F(\tilde y,\tilde u)\ge\beta F_*+c' d^2/r^2-C.
$$

At $0<\theta<\pi$, the density of $(\tilde y,\tilde u)$ at fixed original $y$ is bounded by $C\rho^{-36}r^{-3}$ because at least one interpolation coefficient is at least one half, and the small exponential charts have bounded Jacobians in both directions. Its support has $\operatorname{dist}(\tilde y,y)\le C d$. Integrating the original $y$ therefore cancels the $36$ powers up to a polynomial. More precisely, for $J\ge0$,
$$
 \int_{\mathcal G} r^3 e^{\beta F_*} E_{p,q} J(\tilde y,\tilde u)dy
 \le C (1+d/r)^{36} e^{-c'd^2/r^2}
             \int J(y',u') e^{\beta F(y',u')}dy'du' .                 \tag{6}
$$
The last integral may be restricted to the broadened path region, where (2) and the common $\beta^{-9}$ comparison apply. Apply Minkowski to the path integral of the derivative of $h$, taking $J=|\nabla h|^2$ in (6). The integral in $\theta$ of the square root of the coefficient is $O(r)$. Squaring pays the last term of (3) integrated over good $y$ with a cost $Cr^2$ in the actual gradient norm. Restoring the common normalization, adding the conditional spoke cost and integrating the exterior proves (1). For $2\le\beta$ bounded by the fixed threshold, comparison on $T$ with product Haar gives (1) directly.

## 5. Sums and changes of color

For all translates with bounded repetition, the sets $T\cup Y$ overlap a bounded number of times per link. For [GD119 (7)](singular119.md) the total good-star conditional variance is therefore at most $C(1-q)/b^2$ for the actual sums after any wait. For [WW119 (1)](window119.md) the sum over the window and all prefixes with their true weights is at most $CH/b^2$. No supremum of a raw reading occurs.

A change of color can be priced on the original function. Write $\Pi_j$ for any ordered orthogonal conditional projections, including $1-1_{\mathcal G}(1-E[\cdot\mid T^c])$ since the gate is pin measurable. For $U_0=U$, $U_j=\Pi_j U_{j-1}$ put $a=\sum_j\|(1-\Pi_j)U\|^2$ and $l=\|U\|^2-\|U_n\|^2=\sum_j\|U_j-U_{j-1}\|^2$. Then
$$
 \|U-U_n\|^2+l=2\operatorname{Re}\sum_j\langle(1-\Pi_j)U,U_{j-1}-U_j\rangle
                 \le 2\sqrt{al}.
$$
Consequently $\|U-U_n\|^2\le a$ and $l\le4a$, in any order, even with repeats charged in $a$. This does not assert that an earlier erased dependence stays erased. In particular an arbitrary scan of $O(b^2)$ rounds of these gated stars still costs only a constant times $1-q$ or $H$ respectively. A lower on the collective loss of such scans has not been proved. Pins outside the indicated neighborhoods remain untreated by (1). The exponential obstruction with the spatial rows held fixed in SC119 §2 is consistent with (1).

[Finite controls](pins120.py) check the incidence bound, the two paired force signs, the gain margin, perturbed pin paths, and noncommuting projection costs. They do not certify a continuum estimate.

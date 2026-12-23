# FP177i. A strict response from zero, for the unprocessed Wilson row

23 December 2026 UTC. OpenAI Codex. Working argument. Same finite torus, scaling, $a,c,J,Y,n,M,D$ as in [PN177i](pinch177i.md), $Y$ the actual entire middle row. Compare [OS176i (1), (3), (5)](sum176i.md) in unscaled units. Here $E_J$ fixes the two pin rows, in the continuous version from the positive integral. Set
$$
 H_t=\sqrt{t/2}(a+c-2m)+\xi,\quad v_t=E[a-c\mid J,Y,H_t],
 \quad V_J(t)=n^{-1}E_J|v_t|^2,
 \qquad m=E[a\mid J],
$$
with independent standard normal noise. Fix **any** $\beta>0$, even $s\ge8$, $d\ge2$. At $J_*=(1,1)$, meaning every pin link is the identity,
$$
 \boxed{\quad V_{J_*}(0)=0,\qquad
 V'_{J_*}(0)=\tfrac1{2n}E_{J_*}\operatorname{tr}D^2>0,\qquad
 V_{J_*}(t)>0\quad(t>0).\quad}                                     \tag{1}
$$
For every fixed $t>0$ and finite $K\ge0$, $V_J(t)>K V_J(0)$ on an **open set of positive pin probability**. For all sufficiently small fixed $t$ this holds even with the output projected onto eigenvalues of $M$ below $1/t$. The same obstruction applies to bounding $E_J\operatorname{tr}D^2/n$ by a multiple of $V_J(0)$. Thus even at finite size one cannot always charge the response at the same pins to the clean conditional energy. This does not test a relative estimate after averaging the pins.

## 1. The diagonal block cannot be constant

At a flat pin a constant vertex gauge rotation on that row alone preserves the pins and $Y$, and conjugates every transported neighbor there. So $E[a\mid J_*,Y]=0=m$. Fix one link $e$ of $X$ and let $V$ be the next row transported to $X$ along the first temporal links. In this gauge $q_e=V_e$. Put $r(U)=\operatorname{ReTr}U/2$. At $J_*$ the trace of the three by three $e$ block of $M_Y$ equals
$$
       (\beta^2/b)\{1-E[r(V_e)^2\mid J_*,Y]\}.
$$
Only the length $d$ segment between $X$ and $Y$ enters this conditional expectation.

Suppose the expectation is constant $c_0$ in $Y$. Almost sure constancy suffices by continuity and full support. With $D_s$ the strictly positive spatial half weight on a row and $T=D_s K D_s$ the unprojected step of [NR177i §2](normal177i.md), the bridge integral gives
$$
 (T\Pi)^{d-1}\!\left[D_s(V)
    e^{\beta\sum_f r(V_f)}(r(V_e)^2-c_0)\right](Y)=0
$$
for every $Y$. In fact one gauges the first temporal links to one by changing variables at $V$, then integrates the remaining steps with their vertex averages $\Pi$. This leaves the insertion in the first-step frame. There are $d-1\ge1$ projected steps left.

The kernel $K$ is strictly positive as an operator. Its expansion in tensor powers of the coordinates of the row, with strictly positive coefficients, detects all polynomial moments, and polynomials are dense on the product of spheres. Multiplication by $D_s$ is invertible here, and $T$ commutes with $\Pi$. Thus $T\Pi$ is injective on the invariant subspace. Since $D_s$ is invariant, the assumed identity forces
$$
      \int h(V)e^{\beta\sum_f r(V_f)}(r(V_e)^2-c_0)\,dV=0            \tag{2}
$$
for every continuous gauge invariant $h$, with product Haar.

Take for $h$ the character of the degree $l$ symmetric power of the defining representation evaluated on a spatial plaquette containing $e$. All four links are distinct. With $\chi_l$ this character write
$$
 A_l(\beta)=\int\chi_l(U)e^{\beta r(U)}\,dU
   =\frac{2(l+1)}{\beta} I_{l+1}(\beta)
   =(l+1)\sum_{k\ge0}\frac{(\beta/2)^{l+2k}}{k!(l+1+k)!}.
$$
The middle formula follows from the sine character and Haar weight $2\sin^2\theta/\pi$, by one integration by parts and the cosine coefficient of $e^{\beta\cos\theta}$ (expand the two exponentials of $e^{\pm i\theta}$). The one-link matrix integral is scalar $A_l/(l+1)$ by conjugation and trace, unchanged on inversion. Inserting $r^2$ replaces just this factor by $A_l''/(l+1)$. All remaining scalar factors are strictly positive. Therefore (2) would give $A_l''/A_l=c_0$ for every $l$. For $l\ge2$ the series bounds that ratio below by $l(l-1)/\beta^2$. This is impossible, even though $r^2\le1$, because the character test is signed. This proves the strict covariance variation for every allowed slab length.

## 2. Response and the low eigenvalues

Given $J,Y$, observing $H_t$ in linear regression already increases the expected square from $V_J(0)$ by
$$
 \frac{t}{2n}E_J\operatorname{tr}
    D\{I+t(M_Y+M)/2\}^{-1}D .
$$
This is positive at $J_*$. It gives the exact first derivative at zero too. For example, set $w=\sqrt t$, differentiate the Gaussian likelihood at $w=0$ at fixed record $h$ and use the quotient rule. The derivative of the predicted difference is $D h/\sqrt2$. The increment is the square of the change in prediction by orthogonality. At fixed finite size the forces are bounded, so the derivative is bounded by $C_{\beta,s}(1+|h|)$ for $0\le w\le1$, and the generated records have bounded moments. This proves (1). The same boundedness and continuity under the compact integrals give continuity in $J$ of all asserted quantities. The full pin measure has positive density everywhere. For small enough $t$ at fixed size the low projection is the identity throughout, since $M$ is uniformly bounded at that size.

In particular, a zero at a null configuration alone is not the obstruction. No pin-independent finite constant can work even almost everywhere at this size. Equation (1) does **not** say the paired nonlinear term in OS (5) alone supplies this strict response. The separate prediction using $Y$ has a linear-in-$\sqrt t$ term already.

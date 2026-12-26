# CO191. Only a large active divergence can survive the original cost

25 December 2026 UTC. Working argument. Use the tori, derivatives and fields of [SC191](scales191.md), and the packets and original $K$ of [RC190 §§1–2](relative190.md). Put
$$
 D^2=E|\operatorname{div}_e W|^2,\qquad P=\beta+D^2,
$$
where the divergence is only in the output link $e$, using the tangent vector determined there by $W$. Write $d(z)=d_{e+z}$ for the supremum of the frame derivative in the spatially translated active link. For every integer $M\ge1$,
$$
                   K E|Y|^2\le C\left(M P+L^2/M\right).            \tag{1}
$$
In particular for $s,\beta\to\infty$, **all** packets with $D=o(\beta)$ vanish in raw second norm and hence in reflected norm, even if the derivative sums are unbounded with no restriction on their growth. This conclusion uses RC190's original cost, including $\beta L$. Equation (1) itself is a bound on the unnormalized sum.

## Proof

For a deterministic subset of translated outputs with coefficients $c_{t,y}$ write $v_{t,e+y}=c_{t,y}U_y W$ there and put all other components zero. Let $F$ be the corresponding unnormalized sum of signed marks. The second variation in [RC190 (7)](relative190.md), before bounding the derivative matrix in absolute value, gives
$$
 E F^2\le C\beta\sum c_{t,y}^2+
             E\{\operatorname{tr}((\nabla v)^2)+\operatorname{Ric}(v,v)\}.    \tag{2}
$$
Only the actual Wilson action Hessians and the signed Jacobian term occur. For completeness, at zero the paired forward and backward changes of variables have opposite velocities and the same covariant acceleration $\nabla_v v$. In the second log derivative the Hessians on the incident plaquettes cost $C\beta\sum c^2$. The acceleration pairs with the full action gradient, and integration by parts combines it with $v(\operatorname{div}v)$ from the Jacobians to give minus the braces in (2). The modified trace is maximal at zero by [FT189i §2](tilt189i.md) with both signs. This proves (2).

The diagonal blocks of the braces admit a stronger bound. For any single-link component $u$ with other links held as parameters, write $S$ for the log of the full Haar density and $A=\operatorname{div}_e u+u\cdot\nabla_e S$. All the following derivatives are taken on that one sphere. Then
$$
 E\{\operatorname{tr}((\nabla_e u)^2)+\operatorname{Ric}_e(u,u)\}
              = E\{A^2+\operatorname{Hess}_e S(u,u)\}.                  \tag{3}
$$
Indeed $E A^2=-E u(A)$, and
$\operatorname{div}(\nabla_u u)=u(\operatorname{div}u)+\operatorname{tr}((\nabla u)^2)+\operatorname{Ric}(u,u)$.
Integrate that divergence against the same law. The term $\nabla S\cdot\nabla_u u$ cancels. Bounded incidence gives $\|\operatorname{Hess}_e S\|\le C\beta$, and $E|\nabla_e S|^2=-E\Delta_e S\le C\beta$. Thus the diagonal contribution in (2) is at most $C P\sum c^2$, without controlling each single-link derivative by $D$.

Off the diagonal only pairs at the same time contribute. The absolute cost per ordered pair $y,y+z$, $z\ne0$, is bounded by
$$
                   C |c_{t,y} c_{t,y+z}| d(z)d(-z).                    \tag{4}
$$
No frame derivative is needed across two different links.

Forbid up to $M$ nonzero offsets of largest $d(z)$, taking all if fewer than $M$ exist. Join two output sites when their difference or its negative is forbidden. The degree is at most $2M$. In any fixed order, colour sites uniformly among colours still available, using a palette of $4M$. Use the same colours at all times. For two distinct sites the chance of equal colours is zero on a forbidden pair and otherwise at most $1/(2M)$ by conditioning just before the later assignment. Apply Cauchy to the $4M$ sums of marks, then use (2) within each colour and average over colourings. The diagonal price after Cauchy is $C M P$. For each allowed nonzero offset, summing $|c_{t,y} c_{t,y+z}|$ over $t,y$ costs at most one. Thus the averaged price from (4), **including** Cauchy, is at most
$$
       C\sum_{z\text{ allowed},\ z\ne0} d(z)d(-z)\le C L^2/M.
$$
Indeed the first factor there is at most $L/M$. This proves (1). A deterministic division into classes without the collision estimate would lose a factor of $M$ in the last bound.

Take $M=\max(1,\lceil L/\sqrt P\rceil)$, giving $K E|Y|^2\le C(P+L\sqrt P)$. Since $D\le C(1+L)$, this implies
$$
              E|Y|^2\le C\left({1\over1+L}+\beta^{-1/2}+D/\beta\right).
$$
For $L$ tending to infinity this suffices. For bounded $L$ use SC191 (5). Every subsequence has a further subsequence of one of these two types.

## The remaining case is real

A fixed plaquette $P_e$ beginning with the active link suffices for $D\asymp\beta$ even with $K\asymp\beta^2$. Write $p=\operatorname{Re}P_e$, $u=\operatorname{Im}P_e$, $r=|u|$ and $\theta=\arccos p$. Use the source frame $W X_e$. Take a fixed smooth function $0\le\chi\le1$ vanishing on $[0,1]$ and equal to one on $[2,\infty)$. For $k=\lceil\beta\rceil$ set
$$
    (W_1,W_2)=\chi(kr)\,{u\over r}\,(\cos(k\theta),\sin(k\theta)),
$$
extending by zero at both poles. These are smooth covariant multipliers of norm at most one. On their support $|\nabla\theta|=1$ and $\|\operatorname{Hess}\theta\|\le1/r$ on the sphere. First and second derivatives of $u/r$ cost $C/r$ and $C/r^2$. Thus the fixed plaquette formula gives $L\le C k$ and $\sum_l\|\partial_l\operatorname{div}_e W_i\|_\infty\le C k^2$. On $r\ge2/k$,
$$
                  \sum_{i=1}^2|\operatorname{div}_e W_i|^2\ge k^2 .
$$
Indeed the two terms from differentiating the trigonometric pair are orthogonal to that pair, and $\partial_{(u/r) X_e}\theta=1$. Conditional on all other links the law of $X_e$ is a spherical exponential tilt of strength at most $6\beta$. Its maximum Haar density is at most $C\beta^{3/2}$ by integrating in a cap of radius $\beta^{-1/2}$ about the pole. As multiplication by the fixed remaining plaquette product preserves Haar, the conditional chance that $r<2/k$ is at most $C\beta^{3/2}/k^3$. Thus at all large $\beta$ some member has $D\ge c\beta$, implying $L\ge c'\beta$ and $K\asymp\beta^2$. This illustrates the uncovered hypothesis only. It does not provide a nonzero matched return.

The finite [control](colour191.py) checks the collision bound and the diagonal identity on a round sphere. The heat bound, actual matching, vacuum and independent verification are open.

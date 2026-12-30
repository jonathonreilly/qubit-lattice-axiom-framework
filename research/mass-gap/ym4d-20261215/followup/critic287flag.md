# OF287. The cost of removing the good restriction

30 December 2026 UTC. Research test of [CE287](critic287cube.md). [Rational tests](critic287flag.py). Its common good set and overall low-band bound alone do not prove ordinary conditional variance. Here is a precise point at which an upper under a different law is required.

Fix a mask $H$. Draw $X,X'$ independently given the same exterior $B=B_H$ under the stationary row probability $\pi$. Set $b(B)=\Pr(X'\notin G\mid B)$, $L^2=\|(I-Q_H)f\|^2$, $U^2=E\operatorname{Var}(f\mid B)$ and
$$
                W^2= E[\|f(X)\|^2 1_{X'\notin G}].
$$
Then
$$
       |U-W|\le L.                                                     \tag{1}
$$
Indeed put $g=Q_H f=1_G v(B)$. Then $U(g)^2=\int (1-b)b\|v\|^2$ and $W(f)^2$ equals this plus $\int b(B)\|f-g\|^2 d\pi$ by conditional orthogonality. Hence $U(f)\le U(g)+L\le W(f)+L$.

For the other direction write $a=1-b$, and $v,w$ for the conditional good and bad means. Within each fiber with masses $a,b$, denote the conditional variances by $V_g,V_b$. Then
$$
 U_B^2=a V_g+b V_b+ ab\|v-w\|^2,\quad
 W_B^2=ab(V_g+\|v\|^2)+b^2(V_b+\|w\|^2),\quad
 L_B^2=aV_g+b(V_b+\|w\|^2).
$$
Take zero values on absent pieces. For $W_B\le U_B+L_B$ compare $W_B$ directly with $\sqrt{ab}\|v-w\|$ on the mean component alone. The squared cost of the difference of the representing vectors is at most $ab V_g+b^2 V_b+(ab+b^2)\|w\|^2\le L_B^2$. Minkowski gives (1). These identities are valid for Hilbert-valued readings.

Thus on the CE287 band it suffices and is necessary to bound $W$ uniformly. One can shift the weight to row $D$ of the **first** path for any $D=o(m)$ at additive norm cost $\sqrt{2D d(f)}$. With $G_H$ defined from the local action event $L_H$ there, $1_{X'\notin G_H}\le2\Pr_{X'}(L_H^c)$. It would suffice to bound this opposite path failure under a first-side pin. For a single mask one can use $G_H$ alone. [SD157i §2 (3)](solid157i.md) gives this kind of estimate on its placement class. Its unrestricted result already covers a single solid cube and every submask of an allowed covering mask by conditional variance monotonicity. At arbitrary placements [RC155i (1)](replica155i.md) requires enough admissible cut radii and costs $(R/h)^3$ in the exponent. The SD157i iteration (5) uses the strict power slack below four. Neither bound here yields this failure upper for the full (2) of CE287.

There is a direct positive estimate for any unit with a moment bound. For $r>1$, Hölder and $0\le b\le1$ give
$$
 W^2\le\|f\|_{2r}^2\pi(G^c)^{1-1/r}.
$$
Thus (1) gives exponentially small unrestricted variance at the full CE287 mask budget for physical low units with $\log\|f\|_{2r}=o(\beta)$ for some fixed $r>1$. For an initially bounded unit $h$ and a normalized waited input $f=P^j h/\|P^j h\|$ the same sufficient moment condition holds if $\log(\|h\|_\infty/\|P^j h\|)=o(\beta)$. The additional requirement on $d(f)$ in CE287 (3) still applies. A physical wait $j\asymp m$ gives $m d(f)\le C/\|P^j h\|^2$, enough under that same ratio assumption since $\|h\|_\infty\ge1$. This conclusion does not give uniform relative accuracy at arbitrarily small surviving norms.

## A control retaining all temporal mark moments

For $\beta\to\infty$ take $p=e^{-2\beta}$, $b_0=e^{-\beta}$ and four states $x_1,x_2,y,z$ of masses $p/2,p/2,1-p-b_0,b_0$. Let $J$ be conditional expectation on the partition $\{x_1,x_2\},\{y,z\}$ and $J_0$ the constant projection. Take $P=(1-\delta)J+\delta J_0$, $0<\delta<1$, a reversible positive semidefinite chain with strictly positive kernel and true top one. Use exterior fibers $\{x_1,x_2,z\}$ and $\{y\}$, good set all but $z$, and local mark $H=\beta1_z$.

The low band in $\operatorname{ran}J$ has bad-set squared mass at most $b_0/(1-p)$ for every unit. For every $f$ the restricted error squared is at most $2 b_0\|f\|^2/(1-p)+2d(f)$ by first projecting onto the partition. Good rows with equal exteriors have identical endpoint laws at every positive lag. Furthermore for any subset of times in a stationary or periodic path the joint exponential moment of their marks at any fixed $0<\theta<1$ is at most $3$ to the number of marks for large $\beta$. Conditional on the partition trajectory, the sites are independent with the stationary conditional masses in each partition element. This follows also on a circle because the transition density relative to $\pi$ depends only on those elements. The marked one-site means are at most $1+b_0 e^{\theta\beta}/(1-p)$.

Nevertheless, for the centered normalized partition bit $f=(1_{\{x_1,x_2\}}-p)/\sqrt{p(1-p)}$,
$$
          d(f)=\delta,\qquad W^2\ge(1-p)b_0/(p+b_0)\to1,
          \qquad U^2=b_0/((p+b_0)(1-p))\to1.
$$
The first path started in the rare partition stays there with probability at least $(1-\delta)^D$ through $D$ steps. The opposite bad probability conditional on that starting partition at distance $D$ is thus at least $(1-\delta)^D b_0/(p+b_0)$. This tends to one for $D=o(m)$ both at $\delta=1-e^{-g/m}$ and at $\delta=1-e^{-1/m^2}$. The control rules out inferring the missing estimate from stationary temporal mark tails, common endpoint overlap on good rows and the restricted estimate alone. It does not have the Wilson local specification or the four-dimensional filling geometry. The unrestricted full-budget Wilson upper remains open.

# DC120. The derivative of a full Wilson color average

20 December 2026 UTC. Working argument using [the pair estimate](pair120.md). Same model lineage. Independent and formal checks open.

## 1. The weak region

Use round probability Haar on each unit quaternion sphere. At fixed pins let
$$
 d\mu = p\,dx\,dy\propto e^{\beta (x\cdot y+h\cdot x+k\cdot y)}dx\,dy,
 \quad |h|,|k|\le5,\quad \beta\ge2 .
$$
Let $P_y$ denote orthogonal projection onto $y^\perp$, $w=|P_y(x+k)|$, $a=\max(\beta^{-1/2},w)$, $f=U-E_\mu U$. We use the input
$$
 \int_{|h+y|\le\epsilon}(\beta a)^2 |f|^2\,d\mu
 \le C\int |\nabla U|^2\,d\mu=:C\mathcal E .                         \tag{1}
$$
All constants are uniform in the pins. Write $E_x$ for conditional averaging given $y$. We claim
$$
          \int \beta^2 |\operatorname{Cov}_x(U,x)|^2\,d\mu\le C\mathcal E . \tag{2}
$$
It suffices to use scalar smooth $U$ and sum squares for Hilbert targets. Outside $|h+y|\le\epsilon/2$ use the one-sphere gap $\gtrsim\beta$ of [SC119 §1](singular119star.md) on both $U$ and the coordinate functions and conditional Cauchy. Inside, simply bounding the vector $x$ by one in that argument can lose a power of $\beta$.

Let $t=1+\beta|h+y|$, $m=(h+y)/|h+y|$ with an arbitrary unit value at zero. Under $E_x$ the density is bounded by $Ct^{3/2}e^{-c t |x-m|^2}$ by integrating over a cap of radius $t^{-1/2}$ for the denominator. In particular $|E_x x-m|\le C/\sqrt t$. Put $q=1/2$ and choose $c_0>0$ sufficiently small. Define
$$
             L=1+(a\sqrt t)^{-q}e^{-c_0t|x-m|^2}.
$$
Then uniformly at each $y$,
$$
                  E_x\frac{|x-E_x x|^2}{a^2 L}\le C.             \tag{3}
$$
For $a\sqrt t\ge1$ use $E_x|x-m|^2\le C/t$. On $d/2<a\sqrt t\le d$ for dyadic $d\le1$, the integrand times the conditional density is bounded by $C d^{q-2} t^{3/2} e^{-c' t |x-m|^2}$. The latter Gaussian envelope including $t^{3/2}$ has mass at most $C d^2$ on $w\le d/\sqrt t$. In fact project onto a two-plane perpendicular to both $y$ and $m$. The projected point lies in a disk of radius $d/\sqrt t$ about the projection of $-k$. Probability Haar projects uniformly to the unit disk, with uniform angle on each circular fiber, by the parametrization $(z,\sqrt{1-|z|^2} e^{i\theta})$. For $|z|\le1/2$ integration of the exponential over the angle costs at most $C/\sqrt t$ since $m$ lies in the fiber plane and $1-\cos\theta\gtrsim\theta^2$ on $[-\pi,\pi]$. For $|z|>1/2$ use exponential decay in $t$. The density on this plane is therefore at most $Ct$. Sum $C d^q$ to prove (3).

Conditional Cauchy with (3) gives $\beta^2 |\operatorname{Cov}_x(U,x)|^2\le C E_x[(\beta a)^2 L f^2]$. To pay for $L$ choose a smooth cutoff $\zeta$ of $|h+y|$ supported in (1) and one through $\epsilon/2$. Put $F=\zeta f\sqrt p$. By (1), $|\nabla_y\log p|=\beta w$ and the product rule,
$$
          \int (|\nabla_yF|^2+(\beta a)^2 F^2)\,dx\,dy\le C\mathcal E .
                                                                    \tag{4}
$$
Since $|P_x(y+h)|\le(t/\beta)|x-m|$, one has
$$
       L-1\le C (\beta a |P_x(y+h)|)^{-q}.
$$
We allow the right side to be infinite at a zero. Fix $x$ and cover the $y$-sphere by balls with radius $R=\eta/(\beta a)$ at their centers, $\eta>0$ a sufficiently small absolute number. Their doubles may have bounded overlap and $a$ is comparable to its center value there. Indeed $a$ is uniformly Lipschitz and $\beta a^2\ge1$, so the radius function has Lipschitz constant $O(\eta)$. Take a maximal disjoint family of balls of one fifth those radii. Intersection of two such balls gives comparable radii, and packing gives the overlap bound for the doubles.

At the center choose a unit vector $v$ perpendicular to both that center and $x$. On the doubled ball $z=v\cdot(y+h)$ has gradient bounded below and $|P_x(y+h)|\ge |z|$. In tangent-plane coordinates of the center we can take $z$ as one coordinate up to translation, using the orthogonal chart with uniformly bounded metric and density. Thus
$$
    \int_{B_R} (|P_x(y+h)|/R)^{-q} F^2\,dy
        \le C\int_{B_{2R}}(F^2+R^2 |\nabla_y F|^2)\,dy .
$$
For detail multiply by a cutoff on $B_{2R}$ equal to one on $B_R$, of derivative $O(1/R)$, and extend by zero in the chart. On each coordinate line the integral of $(|z|/R)^{-q}$ over length $4R$ is $O(R)$ since $q<1$. Bound the squared supremum on the line by $C/R$ times the integral of the squared function plus $R^2$ times the squared derivative, by the fundamental theorem of calculus and Cauchy. Integrate the other coordinates. Multiply the displayed estimate by $R^{-2}$ and sum the balls, then integrate in $x$. By (4) the extra term costs $C\mathcal E$. This proves (2). The extra weight in (3) matters because the two-plane estimate alone would sum a constant over the dyadic bands.

## 2. Undoing the pins

Take a color $I$ of links sharing no plaquettes as in SC119, on an ordinary Wilson circle or an interval with its two end rows retained. Let $\Pi_i$ be actual conditional averaging over link $i$ and $\Pi_I=\prod_{i\in I}\Pi_i$. Require that each selected link $i$ admits a retained neighbor $j(i)$ sharing one plaquette with it such that the two-link law at fixed remaining pins is the one in §1 up to independent orthogonal changes of coordinates. Thus neither link is on an endpoint with a Perron factor or in a fixed exterior observation. For example take the parallel time link at an adjacent spatial vertex for a time link, and an adjacent parallel spatial link in the same row for a spatial link. Use spatial side at least four. Within a neutral law hold the discrete transports fixed, absorbing the sign in the same rotations. Prefix conditioning away from the pairs leaves the pair specification unchanged.

Then $\mathcal E(\Pi_I U)\le C\mathcal E(U)$ with all actual continuous links included. Selected derivatives vanish. For a retained link derivative the direct term $\Pi_I \partial U$ costs its original second norm or less. Each additional term is an average over $I\setminus\{i\}$ of
$$
                 \beta\operatorname{Cov}_i(U,x_i)\cdot\partial H_i
$$
for a selected plaquette neighbor $i$, where $H_i$ is its six-staple field in the original coordinates. The coefficients of each selected average are independent of the other selected variables. The derivative of $H_i$ is bounded absolutely. Contract the other averages in second norm. At fixed pair pins the norm of the covariance vector is unchanged by the rotation of $x_i$. Apply (2) at those pins and integrate. No derivative of the pin-dependent rotations occurs. There are boundedly many neighbors per link in both directions, including for the chosen partners $j(i)$. Cauchy and summation prove the claim. This also applies after conditioning and summing with the true prefix weights. It gives one complete color average at constant cost, without a contraction estimate after repeated color changes.

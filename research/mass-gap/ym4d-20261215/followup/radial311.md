# RJ311. The optimal uniform Haar part of the Wilson kinetic jump measure

31 December 2026 UTC. Working argument on [JK311 §1](jump311.md). [Exact controls](radial311.py). Same family only.

## 1. A sharper single-link comparison

Use the probability Haar convention, round sphere and single-link jump measure $J=J^{(\beta)}$ of [JK311 (1)–(2)](jump311.md). For $\beta\ge3$, up to absolute constants,
$$
 \boxed{\quad \sup\{d:J(x,dy)\ge d\,dy \text{ off } x\}
                   \asymp \beta^{3/2}e^{-2\beta}.\quad}               \tag{1}
$$
The constants are independent of $x$. This also gives the lower in (1) for the Haar part simultaneously with the small-ball part of JK311, by halving constants. Consequently in JK311 (4)–(6) one can take
$$
                 d_\beta=e^{-2\beta} .                               \tag{2}
$$
In particular (5) costs at most $C e^{2\beta}\delta/k$ for each true centered unit at every previous wait, with nonzero survivor normalized as there. This removes the factor $\beta^{3/2}$ at the same logarithmic running, and gives a vanishing coefficient whenever $k e^{-2\beta}\to\infty$. The upper in (1) concerns uniform Haar domination only. It does not bound the optimal comparison of Dirichlet forms from above.

## 2. A four-dimensional exit law

Use Euclidean Brownian motion $X$ of generator $\Delta_{\mathbb R^4}$, variance two per coordinate per unit time. Stop at the first exit $\tau$ from the ball of radius $b\ge3$. Let
$$
           U_f(z)=E_z[e^{-\tau}f(X_\tau/b)].
$$
The measure on directions starting at $z=r x$ and normalized by $U_1(r x)$ is exactly the tilted law of JK311 §1 when $r=b e^{-\varepsilon}$. Indeed for a degree $l$ spherical harmonic $f$,
$$
 U_f(rx)=\frac{b I_{l+1}(r)}{r I_{l+1}(b)} f(x).
$$
The right side solves $(\Delta_{\mathbb R^4}-1)U=0$ by the Bessel equation and the radial Laplacian $\partial_r^2+3r^{-1}\partial_r-l(l+2)/r^2$. The power series gives smoothness at zero. Stop the bounded discounted martingale to get the formula. Dividing by the degree zero factor gives $a_l(r)/a_l(b)$, the required multipliers. Thus for smooth $f$ supported off $x$,
$$
             J_b(x,f)=\lim_{\varepsilon\downarrow0}
               \frac{U_f(b e^{-\varepsilon} x)}
                    {\varepsilon U_1(b e^{-\varepsilon} x)},
       \qquad J=\int_\beta^\infty J_b\,db/b .                          \tag{3}
$$
Here $U_1(b e^{-\varepsilon} x)\to1$. This uses only the finite second chord moment and the multiplier limit in JK311.

## 3. Upper control by a single projection

Let $D$ be the spherical cap of angular radius $\theta=\beta^{-1/2}$ about $-x$. To exit through $D$ the component along $x$ must hit $-b\cos\theta$ before $b$. The discounted probability of the latter one-dimensional event starting at $r$ is
$$
               \sinh(b-r)/\sinh(b(1+\cos\theta))
$$
by the boundary conditions and the ODE $u''=u$. This bounds $U_f(rx)$ from above for $0\le f\le1_D$. Hence (3), first testing smooth functions supported in the open cap, gives
$$
          J(x,D)\le C\int_\beta^\infty e^{-b(1+\cos\theta)}\,db
                   \le C' e^{-2\beta}
$$
for the open cap, since $1-\cos\theta\le1/(2\beta)$. Its Haar mass is comparable to $\beta^{-3/2}$. This proves the upper in (1).

## 4. A lower uniform in both directions

It suffices to take $b\ge8192$. Write $H=512$, $a=b-H$, and $p_t^D$ for the Lebesgue transition density killed at the boundary of this Euclidean ball, without the extra discount. For $|z|=a$, $a-1\le|y|\le a$ and $b\le t\le b+\sqrt b$ we have
$$
              p_t^D(z,y)\ge c b^{-2}\exp(-b^2/t).                    \tag{4}
$$
To prove this, split at time $L=t/2$ and integrate intermediate points $w$ with $|w|\le\sqrt b$ and $(z+y)\cdot w\ge0$. On each segment from the outer point to $w$, reversing the second bridge, the straight mean at time $s\in[0,L]$ has distance at least $H+(b-H-\sqrt b)s/L\ge H+s/2$ from the boundary. For generator $\Delta$ the Gaussian bridge fluctuations have law $B_s-(s/L)B_L$ with $B$ an unrestricted such motion from zero, by Gaussian conditioning. Simultaneously $|B_s|\le H/2+s/8$ throughout and $|B_L|\le L/8$ with probability bounded below. Indeed for each coordinate and sign use the exponential martingale at parameter $1/16$ for the line $H/4+s/16$, costing at most $e^{-H/64}$ per sign. The second failure costs at most $512/L$ by $E|B_L|^2=8L$. These give a positive absolute survival fraction on both bridges.

The product of the free densities is $(4\pi L)^{-4}$ times
$$
    \exp[-(|z-w|^2+|y-w|^2)/(2t)]\ \ge\ \exp[-(b^2+b)/t].
$$
The region of integration has volume at least a constant times $b^2$. This proves (4), including antipodal endpoints.

For each integer $t$ in that window, require survival to $t$ with $X_t$ in this shell and exit during $(t,t+1]$. These events are disjoint, so their discounted contributions add. From any shell radius, averaged over the starting direction, the exit direction restricted to $\tau\le1$ and weighted by $e^{-\tau}$ is a constant times Haar by rotations. The constant is bounded below by $e^{-1}$ times the probability that an outward Brownian component at time one exceeds $H+1$. It is positive independently of $b$. Thus for $f\ge0$ and $|z|=a$, using the shell volume of order $b^3$,
$$
 U_f(z)\ge c b^3 b^{-2}\!
     \sum_{\substack{t\in\mathbb Z\\ b\le t\le b+\sqrt b}}
                    e^{-t-b^2/t}\int f\,dy
       \ge c' b^{3/2}e^{-2b}\int f\,dy ,                             \tag{5}
$$
where $dy$ denotes probability Haar on directions. In the last step $t+b^2/t=2b+(t-b)^2/t\le2b+1$. A single exit interval would lose the square-root factor.

For $a<r<b$ the discounted probability of hitting radius $a$ before $b$ is at least
$$
                  w(r)=\frac{e^{2(b-r)}-1}{e^{2H}-1}.
$$
Indeed $w(a)=1,w(b)=0$ and $(\partial_r^2+3r^{-1}\partial_r-1)w\ge0$ there. Stop the discounted submartingale. By the strong Markov property, (5) now bounds $U_f(rx)$ from below with the additional factor $w(r)$. In (3), $w(b e^{-\varepsilon})/\varepsilon\to 2b/(e^{2H}-1)$. This proves $J_b\ge c b^{5/2}e^{-2b}dy$ off $x$. Integrate over $[\beta,\beta+1]$ for $\beta\ge8192$. For $3\le\beta<8192$ use the interval $[8192,8193]$, reducing the absolute constant. This proves (1). For (2) the single-link conditional density in JK311 §2 has supremum at most $C\beta^{3/2}$, which exactly cancels the gained power in the lower.

## 5. Scope and comparison

For $k\asymp m$ and $\beta=\tfrac12\log m-\tfrac14\log\log m$, the new coefficient tends to zero while the earlier upper coefficient grows. This tests the estimate alone. It does not assert a Wilson continuum limit at that tuning. A rare majority can still defeat the inference from a small conditional sum as in JK311 §5. The gapped loop and the massless heat control there are unchanged. No full interval lower, nontrivial total identification or simple unselected vacuum follows.

Compare Antti Rasila and Tommi Sottinen, [Theorem 1 (6), proof and Theorem 4, proof](https://osuva.uwasa.fi/server/api/core/bitstreams/00eeacbc-e65d-4e66-a483-46cf7deff6b2/content), for the discounted Brownian exit of a regular domain with bounded continuous data and the rotational argument at the center. Their clock is standard Brownian time, with rate $\mu^2/2$. We used twice the speed and $\mu=1$. Equations (3)–(5) are derived here, including the off-center starting point. Main code and open PR searches for Wilson Bessel jump Euclidean ball Poisson returned no hits. No priority claim.

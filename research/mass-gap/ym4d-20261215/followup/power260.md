# PW260. Three-cut power law for the Wilson interpolation

29 December 2026 UTC. Same-family working calculation. [Finite geometry checks](fluctuation260.py). Use [TP260 (1)–(2)](paired260.md) with the normalized transfer and lifted feature vectors there. Put $V=s^3$, $N=3V$, $b\ge2$, $a=1+b$, $d=1+b\min(z,1-z)$. Constants below are absolute. Uniformly in the periods of [PS259](seam259.md),
$$
\begin{split}
 \tau_0&\ge e^{-CV}d^{-(V+2)},\qquad
 \tau_i\le e^{CV}d^{-(V-1)}r_i^{-2/3},\\
 e^{-CV}d^{-3(V+2)}&\le H_z\le e^{CV}a^{27/2}d^{-3(V-1)}.                 \tag{1}
\end{split}
$$
Consequently $\log H_z=-3V\log d+O(V+\log a)$ and
$$
 |\log(H_z/H_{1-z})|\le CV+\tfrac{27}2\log a+9\log d.                   \tag{2}
$$
The cancellation removes the leading common cost even at $z$ varying with the cutoff. On [UV235](outside235.md) at $s=6h$, $h/m$ approaching a positive constant, the error is $O(V)$. This remains much larger than the order-one signed bound in [SW259 (4)](sweep259.md).

## 1. Gauge averaging in the norm bound

The one-link integral of $\exp[-w(1-x\cdot y)]$ over $y$ is at most $C(1+w)^{-3/2}$ by polar Haar integration. Testing the raw transfer on the normalized indicator of a product of radius $a^{-1/2}$ identity caps yields
$$
 e^{-CV}a^{-3N/2}\le\lambda\le e^{CV}a^{-3N/2}.
$$
Each face costs $O(1)$ on the caps and each Haar mass is at least $c a^{-3/2}$. The positive raw Perron vector is gauge invariant by uniqueness, so the raw and projected roots agree. The upper follows by dropping the magnetic factors and integrating the row kernel.

Name the lower-strength feature $u_x$ and the other $v_x$, interchanging feature spaces if necessary. For unit vectors $p,q$,
$$
 \sup_x\int |\langle p,u_{kx}\rangle|^2\,dk
      \le (C d^{-3/2})^{V-1},\qquad
 \int\!\int|\langle q,v_{kx}\rangle|^2\,dk\,dx
      \le (C a^{-3/2})^N .
$$
Here $k$ is an entire Haar vertex gauge. The synthesis operator from the gauge group has squared norm equal to the norm of its Gram kernel. Its row integral is bounded by retaining just one spatial spanning tree. Integrate leaf gauges first, paying the one-link bound on each edge. Apply the same Gram row-sum bound for the second after Haar invariance, now integrating all spatial links. Use gauge invariance of $gf_i$ to average the product of these two scalar features over the **same** $k$ in the lifted vector. Cauchy in that gauge and then against the unit $f_i$ in $dx$, with $g\le1$, gives
$$
 \|M_i\|_\infty^2\le (\lambda r_i)^{-1}
          (C d^{-3/2})^{V-1}(C a^{-3/2})^N.
$$
Now $\tau_i^3\le\|M_i\|_\infty^4\|M_i\|_2^2$ with Hilbert–Schmidt norm one, proving the first upper.

For the heat, $\operatorname{Tr}R=\lambda^{-1}\int g(x)^2\int C_1(x,kx)\,dk\,dx$ by the squared Hilbert–Schmidt norm of $W\Pi$. The same spanning tree costs $(C a^{-3/2})^{V-1}$. For the spatial density $g^2$ retain $2V-2$ triangular plaquettes as in [H17](heat17.md#a-triangular-set-of-haar-coordinates) in dimension three. Their independent Haar coordinates cost $(C a^{-3/2})^{2V-2}$. Explicitly, keep $V+2$ free links and recover the rest by the order below, exchanging a new independent link for its plaquette at each step. Thus $\operatorname{Tr}R\le e^{CV}a^{9/2}$. Use TP260 (2) and $h-2/3\ge1$ to bound all three positive sums by this trace after removing the displayed feature costs. This proves the upper for $H_z$.

## 2. Three independent transitions before conditioning

Let $\Omega$ be the normalized positive vacuum and use three independent raw pairs with density
$$
 \Omega(x)g(x)C_1(x,y)g(y)\Omega(y)/\lambda .
$$
Denote the temporal action by $J=-\log C_1$ and spatial action by $S=-2\log g$. The moment of $\exp(J/2+(S(x)+S(y))/4)$ under one pair is at most $\lambda(b/2)/\lambda(b)\le e^{CV}$ by the norm bound. Hence $S(x),J\le C_0 V$ with probability at least $1/2$ for a fixed $C_0$. Expanding $\tau_0^3=\operatorname{Tr}(M_0M_0^*)^3$ gives these three pairs with the lower-strength assignments cyclically permuted and the higher-strength ones unchanged. Equivalently one averages the likelihood ratio for just this change under the three independent pairs. Reverse the choice of feature space in the trace when needed.

Quantize the three starts in a fixed maximal $d^{-1/2}$-separated net per link. The count in [JC254 (4)](join254.md) gives at most $e^{CV}d^{3(V+2)/2}$ codes on $S(x)\le C_0V$. To see this directly, retain direction-one nonwrap links and one wrap, the same in direction two on the first plane, and all direction-three links on the initial line. This gives $V+2$ free links. Propagate direction three across the first plane by $23$ squares and recover the direction-two wraps along the third axis. Propagate the two transverse directions across the remaining layers by $12,13$ squares. Recover the direction-one wraps on a transverse spanning tree. Each new link uses three known links in a distinct plaquette. The integer ceiling $j$ of the chord prediction error in net units for the rounded fourth link is at most $5+\sqrt{2d H_p/b}$ for that face action $H_p$. Thus $\sum j^2\le CV$. Packing gives at most $C(1+j)^3$ choices at each step and summing with weights $e^{-j^2}$ costs $e^{CV}$ overall.

Hölder on the good-event code probabilities now gives a triple collision of mass at least $e^{-CV}d^{-3(V+2)}$. Each good pair has $J\le C_0V$. Chord triangle inequalities and the shared code bound the **changed** weak action by $CV$ since $b\min(z,1-z)/d\le1$. This proves the lower for $\tau_0^3$. Keeping the $000$ term gives the lower for $H_z$.

## 3. Consequence for integration

Convexity and (1) imply $|F'(z)|\le C(V+\log a)b/d$. At $\min(z,1-z)\le1/b$ use the score range in PS259. Else take the two secants of length $\min(z,1-z)/2$ on either side. Along them $d$ changes by a factor at most two. On each of $[0,1/b]$ and the dyadic intervals from $1/b$ up to $1/2$ with the last shortened, Cauchy bounds $\int\sqrt{F''}$ by the square root of the product of interval length and slope increase, at most $C\sqrt{V+\log a}$. Reflect to obtain $C\sqrt{V+\log a}\log a$ on the whole interval. This price estimate controls no sign. It uses the actual Wilson vertex symmetry and spatial plaquette bounds, both absent in the counterexample in TP260.


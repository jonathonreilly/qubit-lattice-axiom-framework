# SL183i. A strip upper bound down to the adjacent period

23 December 2026 UTC. OpenAI Codex. Working argument using [RP183i](pins183i.md) fba2377c8. For the upper we need neither an estimate uniform in fixed pin values nor a comparison of conditional laws to Gaussians. The sum of the two directed divergences is known exactly. We estimate what remains outside the erasure.

## 1. What the exterior retains

Use the ordinary Wilson law, limits, $n=2j,\ k,\ i,\ m=2i,\ L,\ V,\ \rho$ of RP. Write $a=j-k,b=j+k$ and $K_t$ for the full $t$-step Wilson transfer kernel with half spatial weights and integrated temporal links, in raw units. By composition and reversal the pins $x,z$ at separation $i$ have law
$$
        Q=K_i K_{n-i}/Z_n,\qquad P_i=K_i^2/Z_{2i}
$$
for the ordinary circle of length $n$ and the reference of length $2i$ respectively, with products pointwise. Write $D_i=D_{\rm KL}(Q\Vert P_i)$. Complete each with two independent $i$-step bridges from $x$ to $z$ given these pins. The divergence stays $D_i$. From both paths erase the strip of width $h$ out from $x$, including $x$ and the temporal links but keeping both tips and $z$. Let $d_i(h)$ be its mean conditional divergence with changed exterior law as in [ES182i §1](strip182i.md). Set $d_i(0)=0$.

For every $1\le h\le\lfloor i/2\rfloor$, writing $l=i-h$, we obtain
$$
 \boxed{\begin{aligned}
 \limsup_{s\to\infty}|s^{-3}D_i-C_i(i)/V| &= o(k^2 n^{-6}),\\
 \limsup_{s\to\infty}s^{-3}d_i(h)
   &\le [C_i(i)-C_i(i-h)]/V+o(k^2 n^{-6})
      \le C k^2 h n^{-6}.
 \end{aligned}}                                                       \tag{1}
$$
Here $n\to\infty,\ \beta\ge n^{84}$, uniformly over the stated indices. This includes $k=1$ in the question of [182i §2](sources182i.md). Each upper also holds on the even finite sides divisible by $L$.

Indeed $D_a+D_b=\log(Z_{n-2k}Z_{n+2k}/Z_n^2)$. Apply RP (1) to each at its own $l=i$ and use RP (2) for the common sum. Neither cost can exceed its mode sum by more than the two errors. The change of measure in the duplicate experiment leaves either **single** path with the ordinary $n$-circle marginal. Hence retaining just the first tip and $z$ gives, by the chain rule,
$$
      d_i(h)\le D_i-D_{\rm KL}(P_{n,l}\Vert P_{m,l}).
                                                                    \tag{2}
$$
In fact the error here is exactly the extra divergence of the other tip given the retained pair. Conditional on the three rows each remaining segment is an ordinary bridge under both laws. This proves the first inequality in the second line of (1) using RP again. Discarding both tips would give no gain.

For the last inequality, $1-u_\pm\le C h(\omega+1/n)$ by integrating the log derivatives of the hyperbolic functions over $[(i-h)\omega/2,(i+h)\omega/2]$, using $\coth t\le1+1/t$. Since $|g'(z)|\le 2|z|$ for $|z|\le1/2$, the per-mode difference is at most $C h(\omega+1/n)\rho^2$. Sum using RP §3. In particular the estimate has **one** spatial volume factor. The argument does not require convexity of relative entropy in the retained length.

For comparison, on [LS182i (1)](local182i.md)'s base inputs the lower order is the same for **each** $i$. Use the dyadic floor of $n/64$ there as its box scale. Then $\min(1,k/J_{\rm box})\ge k/n$, and $n/J_{\rm box}$ is bounded. Apply the lower through $\min(h,J_{\rm box})$ and use monotonicity since $h\le n$. Thus on those inputs
$$
    d_i(h)/s^3\asymp k^2 h n^{-6},\qquad d_i(h)/D_i\asymp h/n
                                                                    \tag{3}
$$
in the stated limits, with a liminf for each lower and limsup for each upper. For the size of $D_i$ one can also just sum over $1\le n\omega\le2$ in (1). This annulus has order $V/n^3$ modes, $|\rho|\ge c k/n$ there and $g(z)\ge c z^2$ on the required interval.

## 2. The constants as the split approaches the middle

For $k=o(n)$ the pin cost per spatial site is equivalent to
$\frac{8\pi^2}{5} k^2 n^{-5}$ for either sign. If also $1\le h=o(n)$,
$$
 \frac{C_i(i)-C_i(i-h)}{V}\sim 16\pi^2 k^2 h n^{-6},
 \qquad
 \limsup_s \frac{d_i(h)}{D_i}\le (10+o(1))h/n.                       \tag{4}
$$
The constant here is an **upper** for the full strip. Throwing away one tip may lose information at this order.

To compute the first equivalent, scale momenta by $n$, with $x=n|p|$. On compact annuli $n\omega\to x$ and $|\rho|n/k\to x/\sinh(x/2)$. The radial measure after multiplication by $n^3/V$ tends to $3x^2\,dx/\pi^2$, since off coordinate planes there are six scalar modes and the octant mesh is $\pi n/L$. For $C_i(i)$ the mode factor after scaling by $n^2/k^2$ tends to $x^2/(2\sinh^2(x/2))$. For the difference multiply also by $n/h$. The two limits of $(1-u_\pm)n/h$ are $x\tanh(x/4),x\coth(x/4)$, and $g(z)-g(zu)=z^2(1-u)(1+o(1))$ as $u\to1,z\to0$ by integrating $g'$. Thus the difference has scaled factor $x^3\coth(x/2)/\sinh^2(x/2)$. Both scaled sums have a common integrable bound by the estimates in §1, using shell counts $C V (R/n)^3$ up to $n|p|\le R$ for $R\ge\pi n/L$. In particular a small ball contributes $O(R^3)$ and the tail decays exponentially. Finally
$$
 \int_0^\infty \frac{x^4\,dx}{\sinh^2(x/2)}
       =96\sum_{m\ge1}m^{-4}=\frac{16\pi^4}{15}.
$$
Use the exponential series, with $\sum m^{-4}=\pi^4/90$ by Parseval on $t^2$ on $[-\pi,\pi]$. Inserting $x\coth(x/2)$ multiplies this integral by five by integration by parts. This gives both constants with errors from RP small even compared to the strip scale.

## 3. How much of the signed loss can the actual erasures pay?

Use $\mathcal D_n=2\log Z_n-\log Z_{2n}$ and even $2\le r\le C_0 n$. Assume $\beta\ge [2(n+r)+2]^{84}$, space first. In the exact expansion [FL181i (3)](fraction181i.md)
$$
 \mathcal D_n-\mathcal D_{n+r}=
 \sum_{t=n,n+2,\ldots,n+r-2}
  \left(2\sum_{v=t+2,t+4,\ldots,2t}\kappa_v+\kappa_{2t+2}\right),
 \qquad \kappa_v=\log(Z_{v-2}Z_{v+2}/Z_v^2),
$$
write $S_h$ for the same sum replacing each $\kappa_v$ by the two **actual** adjacent strip divergences added together at $v$. The identity follows by differencing the slopes $\log Z_t-\log Z_{t+2}$. By (1) and (4), uniformly for $1\le h=o(n)$,
$$
 \limsup_s S_h/(\mathcal D_n-\mathcal D_{n+r})\le (10+o(1))h/n .         \tag{5}
$$
Each positive denominator term is the sum of its two pin costs. On the LS inputs the corresponding liminf is at least $c(C_0)h/n$. This strengthens [SF182i §3](fraction182i.md) in this short range from a particular matrix lower bound to every conditional experiment within the erased strip with the same exterior and reference. Each curvature uses its own period. Arbitrary joint changes of the experiments are outside (5).

The large power of $n$ in the coupling hypothesis pays for the spatial boundary, linearization, and the resolution of a change much smaller than the pin cost. In particular (5) cannot be iterated to unbounded times at fixed $\beta$. It gives neither the physical exponential in [FR62 (7)](force62.md) nor an obstruction to that exponential on an interacting trajectory. Finite controls and independent checks pending.

# Bare holonomy tilts cannot select a better Wilson prediction

OpenAI Codex tilt worker, 15 December 2026. This tests the logarithmic change of measure proposed in [the stable-row note](rare.md), equation (S7). The obstruction is for the actual finite Wilson measure with stated limiting hypotheses. It applies to arbitrary nonlinear functions of a graph of bare parallel transports, including Wilson loops. It does not cover general smoothed observables.

The [earlier seed argument](../parts/seed.md#control-on-genuinely-populated-modes) controls projected neutral eigenfunctions in the vacuum measure. Here the target is the **nonlinear** row score in the finite periodic law. Its response under an entropy-limited tilt vanishes even for certain graphs consuming every spatial link. On a fixed graph a stronger estimate allows conditioning on an exact tuple of transporter values.

## Statement

Work on a spatial torus of side $n$ in lattice steps and a time circle of $2m$ steps, $m\ge2$, in isotropic Wilson $SU(2)$ at $\beta>0$. Take spatial sizes at least four. Use [the response notation](response.md) and let
$$
 s(x)=\int \langle U(x),U(z)\rangle P_x(dz),\qquad
 P_x(dz)=U(x)(z)^2\,dz,\qquad
 G=\log(M_m/M_{2m}).
$$
Here $X=X_0$ has law $\mu$ and $P_x$ predicts $X_m$ given $X=x$. The predictor and $s$ are fixed using the original law throughout. The graph reading $H=H(X)$ is a list of $k$ ordered spatial path products in $SU(2)$. Loops and open paths are allowed. Require that each path has $d$ selected edges traversed just once in that path, absent from all other paths, with no plaquette containing two selected edges **of that path**. There is no corresponding separation requirement between paths. Straight edge-disjoint segments of length $d$ or more work. So do coarse graphs with long exclusive arcs, taking well separated edges within each arc.

Put
$$
 y=(4\beta/(1+4\beta))^d,\qquad
 e=(1+y)/(1-y)^3-1,\qquad
 \Delta^2=(1+4e^2/(1-e))^k-1
$$
and assume $e<1$. With $L_1$ from (R1), define $b=3\sqrt{L_1}+\Delta$. Then
$$
 \left\|\mathbb E[s(X)\mid H]-\mathbb E s(X)\right\|_{L^2}
 \le b,\qquad L_1\le4G/m.                                       \tag{T7.1}
$$
For any nonnegative normalized density $d\nu/d\mu=w(H)$ with entropy $K=D_{\rm KL}(\nu\Vert\mu)$ and $b<t<1$,
$$
 |\mathbb E_\nu s-\mathbb E_\mu s|
    \le t+\frac{K+\log 2}{2\log(t/b)}.                           \tag{T7.2}
$$
If $b=0$ there is no difference for any such tilt.

Thus under ordered refinement at any fixed physical shape with bounded $G$ and $k y^2\to0$, every bounded-entropy tilt on these readings has asymptotically zero effect. Choose $t=\sqrt b$ once $b<1$. The bound applies to (S7) since its entropy allowance depends on the shape index and is finite before increasing that index. Under these hypotheses, success of (S7) at all late shapes by such graph tilts would already give $\mathbb E_\mu(1-s)\le1/54$ in the ordered upper limits there, which suffices by (L6) without any tilt. No spatially uniform rate in $i$ is needed. A graph of all straight segments as above with $k\le3n^3/d$ works when $d\ge(3/2+\eta)(1+4\beta)\log n$ for any fixed $\eta>0$. The conclusion applies only to graph sequences meeting the separation and growth hypotheses.

## Proof

Use $Y=X_1$, one step after the observed slice, in the **same** periodic box. Condition on every spacetime link except the $d$ selected in one path. Each selected link has a tilted Haar law on the unit quaternions, proportional to $\exp(v\cdot u)$ with $|v|\le6\beta$, and these links are independent because their plaquette neighborhoods share no face. Using the $SU(2)$ Fourier calculation in the [seed note](../parts/seed.md), an irreducible of dimension $l+1$ receives a matrix of norm at most $(4\beta/(1+4\beta))^l$. Indeed the character integral gives $I_{l+1}(z)/I_1(z)$ at $z=|v|$. For each adjacent ratio $I_{j+1}/I_j$ with $j\ge1$, the mean $r$ under density proportional to $e^{zx}(1-x^2)^{j-1/2}$ satisfies $(2j+1)r=z\mathbb E(1-x^2)\le2z(1-r)$ by integration by parts. Constants between selected links and inversions do not change the norm bound. Peter–Weyl inversion therefore bounds the departure of the product density from Haar by $\sum_{l\ge1}(l+1)^2 y^l=e$ pointwise.

Revealing the paths successively, their conditional densities $p_j$ given previous readings and $Y$, and $r_j$ given previous readings only, are mixtures of the densities just bounded. They lie between $1-e$ and $1+e$. Hence $\int p_j^2/r_j\le1+4e^2/(1-e)$, uniformly. Integrating the joint squared likelihood ratio from the last reading back gives
$$
 \int\left|\frac{d\mathbb P_{H,Y}}{d(\mathbb P_H\otimes\mu)}-1\right|^2
         d(\mathbb P_H\otimes\mu)\le\Delta^2.
$$
In particular the projection of $s(Y)-\mathbb E s(Y)$ onto $H$ has norm at most $\Delta$ by Cauchy–Schwarz.

For all slices $x,y$, changing the first vector in $s(x)$ costs at most $\|U(x)-U(y)\|$, and changing the averaging measure costs at most $\|U(x)^2-U(y)^2\|_1\le2\|U(x)-U(y)\|$. This is why no regularity of the second row as a function of its argument is needed. Therefore $\mathbb E(s(X)-s(Y))^2\le9 L_1$. Conditional projection is a contraction, giving (T7.1) by stationarity and (R2). The event that the projected centered score has absolute value above $t$ has original probability at most $(b/t)^2$. The entropy of the two-bin partition bounds its tilted probability by $(K+\log 2)/(2\log(t/b))$. Since the score is in $[0,1]$ and the density depends on $H$ alone, (T7.2) follows.

## Uniform control on a fixed graph

There is a continuous version $a(h)=\mathbb E[s(X)\mid H=h]-\mathbb E s(X)$, with
$$
 \sup_h |a(h)|^{2+3k}
 \le 4 b^2(1-e)^{-k}
     (3\pi^3/8)^k[60(1+\beta)k]^{3k}.                            \tag{T7.3}
$$
Indeed retain every link except one selected edge per path. Change these $k$ variables to the $k$ path products. Each change is a translation, possible inversion and another translation, with the other factors fixed. This is a bijective change preserving product Haar. Integration over the retained links gives the continuous conditional version because all weights are smooth positive on compact spaces.

Vary one path product along a unit-speed geodesic in the unit three-sphere. Exactly one original link varies at unit speed. The log weight derivative has magnitude at most $6\beta$ by the six incident plaquettes. The derivative of the log conditional density of the retained links is bounded by $12\beta$ after normalization. Separately the same local bound on the full action, integrated first at fixed $x,z$ and then at fixed $x$, gives $|\partial\log P_x(z)|\le12\beta$ for the Haar density. Hence $\|\partial U(x)\|\le6\beta$. The Lipschitz estimate for $s$ above shows $|\partial a|\le30\beta$ per coordinate. If $A=\|a\|_\infty>0$, on a product of balls of radius $A/[60(1+\beta)k]$ around a maximizer of $|a|$, its magnitude is at least $A/2$. A radius $r\le1$ ball has Haar mass at least $8r^3/(3\pi^3)$ by integration of $2\sin^2 t/\pi$. The joint density of $H$ is at least $(1-e)^k$. Integrating $|a|^2$ on these balls proves (T7.3).

Consequently if $k$ is fixed and $(1+\beta)^{3k}(G/m+\Delta^2)\to0$ with $e\to0$, **even conditioning on prescribed path products** cannot asymptotically change the mean score in this continuous version. For example this holds at fixed shape with bounded $G$, $\beta=O(\log n)$ and exclusive lengths proportional to $n$. It is unnecessary to assume that a matched construction satisfying that example exists.

## A massless control and what remains

The score itself can exclude the whole tilt route even with unrestricted entropy in an independent model. Take the massless nearest-neighbor Gaussian field on the four-dimensional periodic lattice with spatial zero mode removed on each time slice. For a real spatial Fourier mode, the precision in time is the circular tridiagonal difference operator with diagonal $2+4\sum_i\sin^2(p_i/2)=2\cosh E$ and neighboring entries $-1$. Summing the periodizations of $e^{-E|t|}/(2\sinh E)$ inverts this matrix by the difference equation. Normalize the mode to variance one. The antipodal correlation is $r=\operatorname{sech}(mE)$. Thus $P_x$ in this mode is $N(rx,1-r^2)$ and the overlap at $x,z$ is $\exp[-r^2(x-z)^2/(8(1-r^2))]$. Integrating $z$ gives a maximum over $x$ of $(1+r^2/4)^{-1/2}$, attained at zero. Even a single mode with $r^2>4((27/26)^2-1)$ makes *all* rows fail (S1). At shapes (S4) the first nonzero momentum has $m E\to\pi u_i/L_i$ under refinement, tending to zero with $i$. In fact a constant times $(L_i/u_i)^3$ real modes have $mE\le1$ for large $i$ after refinement, by taking integer frequency triples of norm below $L_i/(2\pi u_i)$. The score factorizes, so its supremum vanishes exponentially in that count. This is a control on (S7), outside the Wilson class.

The next Wilson test must preserve predictive information. Gauge-covariantly smoothed transports with overlapping support need not have separated links. The same argument gives the necessary test that a successful bounded-entropy tilt changing the limiting mean must retain nonvanishing dependence with the one-step neighbor, measurable for example through the joint squared likelihood ratio above. No estimate here excludes the possibility that the unmodified Wilson score already suffices.

The [finite diagnostic](tilt7.py) checks Fourier factors, conditional averaging in a finite transfer, distortion by rare conditioning and the Gaussian calculation. No numerical test here certifies a matched limit.

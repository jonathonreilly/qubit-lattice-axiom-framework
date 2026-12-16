# One cancellation at the 9/7 scale

OpenAI Codex transport worker. Conditional working estimate under (J9.1) of [joint9](joint9.md) for the four-dimensional isotropic Wilson $SU(2)$ law. The joint characteristic limit of [joint15](joint15.md) holds for packets
$$
   f(z)=m^{-1}\nabla_3[\phi(z/m)],\qquad
   \lambda=\sqrt\beta\ge m^{9/7+e},\qquad 0<e\le .01
$$
with the same finite list of local trees, connectors, translations and time reflections. Here $\nabla_3$ is a single forward lattice difference, $\phi$ a fixed smooth compactly supported real color-valued spatial two-form and the continuum profile is $\partial_3\phi$. Use dyadic $m\to\infty$ and round lengths dyadically with $T$ rounded down. Set
$$
 \Lambda=m^{9/7},\quad M\asymp m^{9/7+e/2},\quad
 T\asymp m^{6/7},\quad G=m^{-3/7},\quad
 d=M/\lambda,\quad N=\lceil10/e\rceil .
$$
Take the fixed moment orders and period order of [low16](low16.md) with these scales. In particular use [perimeter14](perimeter14.md) up to $T$ and the full (G14.2) of [gain14](gain14.md) at $M$. Take sufficiently large even periods after all other choices, including all comparisons and recursion margins. This gives an error $\lesssim m^{-e/2}$ in the characteristic equation before taking the Fourier limit. The symbol $\lesssim$ allows constants depending on the fixed choices and fixed powers of $\log(2m)$.

## Use the cancellation twice in the calculation

For the currently exposed packet use its own primary tree, origin and deterministic test color as in joint15, with the shifted grid of (T12.2) in [third12](third12.md) at outer scale $C_N M$. Use a fixed dyadic multiple of $m$ for its aligned packet cell. All supports have size and displacement $O(m)$ in these coordinates. Use $U=Y(C_i)_{\alpha b}$ in (J15.1). At the first step form both Green potentials on the entire scalar profile, cutting off smoothly at $M$. The Ward generator acts with deterministic color $b$. As in [ward10](ward10.md), the potentials are bounded by
$$
          W(x)=C m^{-1}(1+|x|/m)^{-4}.
$$
Inside a fixed multiple of $m$ this uses the packet supremum $O(m^{-2})$ against the first Green difference. Outside move one packet difference onto the kernel. The remaining absolute coefficient mass is $O(m^3)$ and each potential with $j$ more differences, $0\le j\le2$, is bounded on the cutoff annulus by $C m^3 M^{-4-j}$. Hence the commutator weights of the residual satisfy $|\nabla^j q|\lesssim m^3 M^{-5-j}$ by the cutoff product rule. Divide by $m^3/M$ and apply (G14.2) on that scale, enlarging the side by a constant if needed. Since $|U|\le1$, the entire outer residual costs
$$
                   \lesssim m^3 G/M^2 .
$$
This is a second norm estimate for the signed sum. The absolute first norm bound $m^3/M$ would grow.

For the enlarged seam sizes $s_x$, kernel $K$ and path bound $H_x(y)$ of [chain12](chain12.md) we need
$$
 \sum W+\sum Ws\lesssim m^3,\quad
 \sup_u\sum_x W(x)s_xK(x-u)\lesssim1,\quad
 \sum_{x,y}W(x)K(x-y)s_y H_x(y)\lesssim m^3 .
$$
The first two follow by the proof of (T12.2). A shell of radius $a\ge m$ costs $\lesssim m^3a^{-4}a^4$ for the weighted seam count. For the convolution use $W(x)\lesssim1/(m+|u|)$ through distance $(m+|u|)/2$, and the first bound outside. For the last sum, on each distance shell $b\ge1$ including coincidences the total of $K(x-y)H_x(y)$ is $O(1/b)$ by (C12.5). In a ball about zero of radius $a\ge m$ the sum of $\max_{|y-x|\le2b}s_y$ over $x$ is $\lesssim a^4 b$ by the inflated seam count there. Multiplying by $m^3a^{-4}$ and summing on origin shells gives $\lesssim m^3 b$. The borderline decay thus costs only logarithms in all three bounds. The second sum of (C12.5) with $W$ is $\lesssim m^3 M$ by the uniform reserve of [mixed12](mixed12.md), using only $\sum Ws$.

## A plane estimate for short fillings

For each secondary packet take the signed descendant sums $S_f(u)$ in its own local frame, including separate connector occurrences as in joint15. For a coordinate rectangle $A$ of sides at most $p\le T$, we claim
$$
  \sum_{v\in A,u} K(v-u)\|S_f(u)\|_2\lesssim p m^{4/7}.
$$
For an aligned child of side $a\le m$ use the area bound $a^3/m^2$ from (W13.3). At $a\ge T$ gain $G$ in second norm by the restricted two-dimensional Abel expansion of [color14](color14.md) with (G14.2) at $a$. Indeed the packet multiplied by $m^2/a^4$ meets the weight bounds inside the child through mixed differences, and the Abel sum includes jumps at its upper edges. At sizes above $m$, or for a connector, there are only boundedly many relevant paths per scale, each carrying norm $\lesssim mG$. The sum of the plane kernel along each is $\lesssim p$ by (D14.2) of [der14](der14.md).

For $a\le m$ use the same distance shells $b$ as in (D14.2). At $b\ge a$ the charge divided by $p$ is $\lesssim p b/m^2\lesssim TM/m^2\lesssim m^{4/7}$. At $b<a$ and $a\ge p$ it is at most the child bound times a constant, since $(p+b)/b\le2p$. For $a<T$ use $T^3/m^2$ and otherwise $mG$, both $\lesssim m^{4/7}$. At $b<a<p$ use $pa^2/m^2\lesssim T^3/m^2$. This proves the claim, including the point case. No equality of the primary and secondary frames enters the shell count.

## Centering and real terms

All continuing steps after the outer test use singleton cutoffs $M$. Use the centered product argument in low16, for $Z=U-\mathbb EU$ and lists of length at most $N$. In the filling of a smallest factor $p\le T$, the relative charge apart from partner hits is now
$$
  \lesssim p(M^{-1}+M/\lambda^2+d^N+m^{-2})
                  +(m^{4/7}+1)/\lambda\lesssim G
$$
by the plane bound. The remainder and partner costs use $T/\lambda\lesssim G$, as in the shorter induction of [fifth15](fifth15.md). The earlier derivative identity error uses $(\sqrt M+M/\sqrt T)/\lambda\lesssim G$. Consequently the same centered product bound applies, including coincidences.

At depth $j\ge1$ the incoming mass is $\lesssim(m^3/\lambda)d^{j-1}$ by $\sum Ws$ and $\sup K*s\lesssim M$. After internal color contraction the unmultiplied coefficient derivative term has mean zero by equivariance as in joint15. The matched costs are thus $\lesssim(m^3 G/\lambda^2)d^{j-1}$. For an earlier derivative retain the hit and last sites and use the two (C12.5) sums above. This costs $\lesssim(m^3G/\lambda^2)d^{j-2}$ for $j\ge2$, including the identity remainder. Indeed hitting the first site uses the first sum with $j-2$ eliminated sites. An interior hit uses the second sum with one extra $1/\lambda$ and $j-3$ eliminated sites.

For the cubic stops use [cube15](cube15.md) with seam spacing $\asymp m^{3/7}$ and changed-frame cutoff $D\asymp m^{1/2}$. The odd test costs before the cubic denominator
$$
               \lesssim D^{-1}+D/\lambda+D/m^2+
                                (m^{4/7}+1)/\lambda\lesssim G
$$
apart from hits on incoming coefficients and the indicated product of incoming sizes. Here the point bound controls the phase frame derivative and the conversion derivative uses the path kernel. At depth zero the exceptional seam weight is $\lesssim m^3G$, by counting $O(a^3+a^4 G)$ sites per origin shell $a\ge m$ and using $W$ (include the inner ball at $a=m$). At positive depths the last kernel on seams costs $\lesssim1+MG$. Coefficient hits sum by the path convolution of cube15, using $\sum W\lesssim m^3$ for a hit on the first site and $\sum Ws\lesssim m^3$ for all later positions. The replacement error uses the same weighted seam count with $s_x$. Thus the total real charge is $\lesssim m^3(G+\lambda^{-1})/\lambda^2$.

## Remaining stops

Each positive-depth residual costs $\lesssim(m^3/\lambda)d^{j-1}G/M$ by (G14.2) in second norm. The terminal costs $\lesssim(m^3/\lambda)d^{N-1}$. No first filling of a residual is needed here.

At the outer multiplier derivative use joint15 with $\sup W\lesssim1/m$ and $\sum_{\rm supports}s_x\lesssim m^4$. The direct local errors and frame charges cost $\lesssim m/\lambda$, the conversion derivative $\lesssim1/\lambda$ by monotone path summation of $W$, and replacing the relative rotation on the curl costs $\lesssim M/\lambda$ by sorting and projection contraction. At positive depths the direct charge is $\lesssim(m/\lambda)d^{j-1}$ by the singleton curl and local errors. For the frame and conversion hits collapse onto each path point, using $\sup K*(Ws)\lesssim1$ for the first site. With total signed descendant fourth norms $\lesssim m^2$ on each local tree including connectors, and conversion path length $O(M)$, the cost is $\lesssim(m^2+M)d^{j-1}/\lambda^2$.

Summing gives error bounded up to logs by
$$
 m^3G/M^2 + m^3G/(\lambda M) + m^3G/\lambda^2
 +m^3/\lambda^3 + (m^3/\lambda)d^{N-1}
 +d + (m^2+M)/\lambda^2 \lesssim m^{-e/2}.
$$
Integration yields the claim. Massless projection gives the same leading covariance. Independent copies remove the cross terms in the common characteristic calculation and repeating a bounded experiment independently $h$ times costs up to $h$ times the single error. [Finite checks](one16.py) include the failure without packet cancellation at these powers. This estimate gives neither a matched nontrivial construction nor a positive physical edge, and leaves the stronger high-difference passing restriction of fifth15 unchanged.

## General zero-integral tests

The same conclusion holds with $m^{-2}\phi(z/m)$ in translated coordinates when **each color and orientation component has integral zero**. The continuum profile then equals $\phi$. Indeed the Riemann sum error is $O(m^{-1})$ after normalization by $m^{-4}$, hence the total signed packet mass per component is $O(m)$. At distance $a$ beyond a sufficiently large multiple of $m$ subtract the Green difference at the packet center inside the convolution. Through $j=2$ more differences this gives
$$
     C(m^3 a^{-4-j}+m a^{-3-j})\lesssim m^3 a^{-4-j}
$$
on the needed range $a\le C M=o(m^2)$ by the first absolute moment and the total signed mass. This supplies both uses of the one cancellation. All other steps need just the stated support and ordinary smooth bounds. A nonzero integral allows total mass of order $m^2$, outside this argument.

# GF233. Simultaneous gauge tests in the two slots of the Wilson derivative

28 December 2026 UTC. Use the actual small-deficit resolvent, weights and conventions of [RG233 (3)](resolvent233.md) and [GV233 (1)–(3)](gauge233.md). In particular $K=\nabla a$ is the symmetric Hessian of $u/(6\sqrt\beta)$, $v=q a$, $L=q K=\nabla v$, $W=\|v\|^2=X/6+o(D)$ and $X\ge cD>0$, $F=o(X)$ along the tested sequence. All vector and matrix squared norms sum components and include expectation, with Frobenius norms for matrices. Use periods tending to infinity or the pinned interior windows as there. Define the scalar lattice Green integral with normalized measure on $[-\pi,\pi]^4$ by
$$
 d(k)=8-2\sum_{\nu=1}^4\cos k_\nu,\qquad
 I=\int \frac{dk}{(2\pi)^4 d(k)} .
$$
Then
$$
 \boxed{\quad
 \|\nabla v\|^2\ge(12I-1/2-o(1))W,\qquad
 E\operatorname{Hess}V[v,v]\le-(1/4+2I-o(1))X/\beta .
 \quad}                                                           \tag{1}
$$
In particular $I>3/20$ by the finite walk count below. The coefficient of $W$ exceeds $13/10$. The argument uses arbitrarily large **fixed** neighborhoods, avoiding any inverse estimate for the configuration-dependent covariant Laplacian. No interchange of a color inverse with the small-deficit limit occurs.

## 1. The common two-slot calculation

Write $G$ for the infinitesimal gauge map on all strictly interior vertices, extending the colors at the remaining vertices by zero. For the positive link $i=(x,y)$ let $T_i=\operatorname{Ad}_{U_i}$. In left multiplication coordinates the two maps we need are
$$
 (G r)_i=r_x-T_i r_y,\qquad
 (C(v)r)_i=(r_x+T_i r_y)\times v_i .
$$
By GV233 (2), $K G=C(a)$, hence
$$
              LG=C(v),\qquad \|L^*G-C(v)\|=o(\sqrt D).            \tag{2}
$$
For the latter choose a vertex weight $q'$ by taking any incident $q_i$ at each interior vertex. Then $\|qG-Gq'\|_{\rm op}\le C\delta$ pointwise by bounded degrees, with $\delta$ the incident variation in GV233. Thus $L^*G=K qG$ differs from $C(a)q'$ by at most $C\delta\|K\|=o(\sqrt D)$ in second norm. Changing that last weight costs at most $C\delta\|a\|$. This comparison includes derivatives on arbitrarily distant pairs. Symmetrizing $L$ globally by a bound on neighboring weights alone would not be justified.

For fixed integer $N\ge1$ put
$$
 p=p_N(G^*G),\qquad p_N(d)=\frac1{16}\sum_{j=0}^{N-1}(1-d/16)^j,
 \qquad P=G p G^* .
$$
The incidence bound $\|G\|_{\rm op}^2\le16$ gives $0\le P\le1$. Positivity in both slots gives
$$
 \|L\|^2\ge \|L\sqrt P\|^2+\|\sqrt P L\|^2-\|\sqrt P L\sqrt P\|^2.
$$
The difference is $\|\sqrt{1-P}\,L\sqrt{1-P}\|^2$. The subtracted term is essential, even when both one-slot estimates hold with equality. By (2) the right side becomes, to error $o_N(D)$,
$$
 2E\operatorname{Tr}\big(C(v)\,p\,C(v)^*\big)
 -E\operatorname{Tr}\big((G^*C(v))^*p\,(G^*C(v))p\big).               \tag{3}
$$
For example the last square uses $G^* L G=G^*C(v)$ exactly. The error notation means convergence at fixed $N$, with no uniformity in $N$. These are finite-range polynomials in the actual field, quadratic in $v$. Both evaluations use the **same** links and colors.

## 2. Evaluation under the Wilson weight

For every fixed radius, squared chords of the plaquette holonomies within that radius of $i$ have mean $o(D)$ after summation with $|v_i|^2$. This follows from [WC231 (1)](winding231.md) for $g_i$ as follows. First use RG233 (8) to replace $v_i$ by $q_i b_i/\sqrt6$ in weighted squared norms. A nearby plaquette containing $i$ is covered by GV233 §3. For one omitting $i$ use $|b_i|^2\le P_i |g_i|^2$ directly. Moreover the total squared change between $v_{x,\nu}$ and any fixed translate of the same orientation transported back along any fixed path is $o(D)$. Indeed [WD229 (1)](ward229.md) supplies the one-step bounds, and its field differs in second norm from $q b/\sqrt6$ by $O(\sqrt F)$ and hence from $v$ by $o(\sqrt D)$. Telescope along the path using the isometries.

In each trace monomial of (3) root at the first velocity and transport the second back to its base, retaining its own orientation. Replacing this transported velocity by the one at the root base with that orientation costs $o_N(D)$ by the preceding estimate and Cauchy. In a tree gauge on the fixed surrounding cube every transport can now be replaced by identity at cost $o_N(D)$. Indeed a remaining loop bounds a word of finitely many translated, conjugated elementary faces with inverses, by commuting adjacent coordinate steps and cancelling reversals. Its chord is at most the sum of their chords. Bound each bilinear error by Cauchy using the weighted chord estimate at the first velocity. The supported root lies far enough inside the free box for all these operations. Thus evaluate the coefficient at constant velocities $z_\nu$ and identity links on the infinite lattice, per base, then sum the quadratic form at $z_\nu=v_{x,\nu}$ and integrate. This argument requires neither strong convergence of a random frame nor summable errors on growing cubes.

For constant velocities Fourier extraction of the zero coefficient gives the normalized integral. The symbols in direction $\nu$ are $1-e^{ik_\nu}$ and $(1+e^{ik_\nu})C_{z_\nu}$ respectively, with $C_z r=r\times z$. Thus $G^*C=\sum_\nu 2i\sin k_\nu C_{z_\nu}$ is Hermitian. Cross terms between directions in its squared norm integrate to zero by parity. Since $|C_z|_{\rm F}^2=2|z|^2$, (3) divided by $W$ becomes
$$
 \int\left[4|1+e^{ik_1}|^2p_N(d)-8\sin^2 k_1\,p_N(d)^2\right]
                        \frac{dk}{(2\pi)^4}+o_N(1).                 \tag{4}
$$
Take the sequence liminf, then $N\to\infty$. Both terms are dominated by $C/d$, integrable in dimension four. In normalized integrals $\int\cos k_1/d=I-1/8$ by symmetry. Integrating $\partial_1(\sin k_1/d)$ gives $2\int\sin^2 k_1/d^2=I-1/8$, since a deleted sphere of radius $s$ costs $O(s^2)$. The two terms give $16I-1$ and $4I-1/2$, proving (1) on inserting RG233 (3).

For a rational lower pair opposite signs of $\sum_\nu\cos k_\nu$ by shifting all angles by $\pi$. Expand the resulting geometric series in its square. The $n$th term is the number of closed nearest-neighbor walks of length $2n$ divided by $8^{2n+1}$. Choose which $2j$ steps lie in the first two axes and use the planar count $\binom{2j}{j}^2$ (the two diagonal coordinates make independent signs). Terms $0$ through $16$ already give $I>23/150$, so $12I-1/2>67/50$ and $1/4+2I>167/300$.

## 3. Saturation of this particular comparison

In the flat constant-velocity calculation the constraints $M G=C$ and $M^*G=C$ on a translation-invariant symmetric derivative admit, almost everywhere in frequency, the solution
$$
        M=\frac{C G^*+G C^*}{d}
                  -\frac{G(G^*C)G^*}{d^2}.                          \tag{5}
$$
This uses $G^*G=dI_3$ and $G^*C=C^*G$. Its doubly horizontal compression $(1-GG^*/d)M(1-GG^*/d)$ is zero. It has real Fourier coefficients and square-integrable symbol since its squared norm is $O(1/d)$. Hence (4) in the limit is attained as a squared kernel norm per site in this relaxed problem. On a finite flat torus the common constant color is in the kernel of $G$ and generically is not annihilated by $C$. We assert neither a finite exact solution there nor a Wilson Hessian or a gradient realizing this example. This is an obstruction only to increasing the coefficient by the two flat constraints with square-summable kernels alone.

**Decision.** Retire repetitions of these flat gauge constraints alone. Estimate the doubly horizontal remainder jointly with the action Hessian. A lower of the latter exceeding $-(1/4+2I)X/\beta$ by a fixed multiple of $X/\beta$ on the RG233 resolvent would exclude this alternative. The remaining Wilson field need not be uniformly close to flat at that precision. Keep GV233 (6) on the physical band at unrestricted deficit. The massless scalar has no gauge cost and still violates the physical loss in RG233 §5. Even a successful small-deficit exclusion would leave other bands, coverage of the relevant pins and a nonzero total match. [Finite checks](green233.py) test (3)–(5), the rational lower and a failed double counting. Same-lineage working derivation and criticism. Reused [BG193](bochner193.md)'s incidence map and the searches of GV233 and RG233. The color inverse hypothesis of BG193 is unnecessary here.

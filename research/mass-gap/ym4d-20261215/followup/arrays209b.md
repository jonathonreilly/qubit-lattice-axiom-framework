# AS209b. A one-block test for every scalar spacetime array at bounded whole variance

26 December 2026 UTC. Working mathematics on the supplied four-dimensional isotropic pure SU(2) Wilson measure, Haar probability, cost $\beta(1-\tfrac12\operatorname{Tr}U_p)$ per face. The physical positive transfer uses integrated temporal links, both spatial halves and its own Perron normalization. No framework or empirical input. Same-lineage derivation and [finite controls](arrays209b.py) only. Independent and formal verification open.

## 1. The test

Use at each cutoff one volume-first jointly translation-ergodic phase with all the axial and swap inputs of [MA63 §§1–2](match63.md), in particular its absolute continuity, reflected spectral representations and the cones of [MA53 (2)](match53.md). See also [MT200 §1](match200.md) for the phase and [the separated estimate (2)](vacuum205b.md) for the fiber formula. These are premises. Work after that volume limit on the **same** law throughout each calculation. No diagonal reflection on an arbitrary finite stationary cylinder is presumed.

Fix an even grid stride $w\ge2$. Use any complex linear subspace $\mathcal D$ of centered gauge-invariant scalar $L^2$ readings on the cube $[0,w]^4$. Scalar means invariant under all signed coordinate permutations about its center, including those moving time. One may take a closed subspace, or its closure. Put
$$
 c_h(n)=\langle h,\tau_{nw e_0} h\rangle_{\rm raw},\qquad
 A_L(h)=\|h\|_{\rm raw}^2+\sum_{n=1}^L n^3 c_h(n),\qquad
 D_L=\sup_{0\ne h\in\mathcal D}\frac{L^4 c_h(L)}{A_L(h)}.                 \tag{1}
$$
Use zero for the empty supremum. By axial reflection $c_h(n)\ge0$ and it decreases for positive integer $n$. In particular $D_L\le C$.

Take any prescribed positive coupling sequence, including $\beta(m)\asymp\log m$, and $w=o(m)$, $L=\lfloor m/w\rfloor$. Fix this calibration independently of (1). The mark space and stride may vary. Use all arrays
$$
 X=\sum_{z\in\{0,\ldots,L-1\}^4}\tau_{wz}h_z,\qquad h_z\in\mathcal D .
$$
Bounds are on the **whole** raw norm of $X$. There is no cost assumed for the separate coefficients, number of different readings or cancellations. Write $[X]$ for the future reflected vector, $R$ for the unit time transfer, $H=-m\log R$ and $T_b X=R^{\lceil bm\rceil}[X]$ for any fixed $b>0$. Then
$$
 \|T_b\|\longrightarrow0\quad\Longleftrightarrow\quad D_L\longrightarrow0 .
                                                                         \tag{2}
$$
In particular a positive limsup of (1) gives a nonzero centered **bounded raw second-norm** match along a subsequence, using just one homogeneous smaller block sum per cutoff. The converse covers the whole array class. For the number of needed directions, define $d_k$ by taking the square root of the quotient in (1), minimizing its supremum off a subspace of dimension $<k$ in the $A_L$ metric. With $s_k$ denoting distance in operator norm to maps of rank $<k$,
$$
 \lim_{k\to\infty}\limsup_m s_k(T_b)=0
 \quad\Longleftrightarrow\quad
 \lim_{k\to\infty}\limsup_m d_k=0 .                                   \tag{3}
$$
The approximating directions here may move with the cutoff. Section 5 gives a version using translations of homogeneous sums. No actual positive limsup or uniform approximation on logarithmic running is assumed or proved. Nonlinear functions of several cells and nonscalar cells are outside this comparison. Compare [CA199 (1)](coherent199.md), [MT200 (1), (6)](match200.md) and [CR201 (1)](critic201.md) for spatial arrays with a separate coefficient budget.

## 2. Raw variance and all the shorter returns

For $h\in\mathcal D$ let $F$ be its raw translation spectral density at stride $w$, relative to probability Haar in four principal angles. In the temporal reflected space let $\nu(d\lambda,dp)$ be the joint spectral measure of $[h]$ for $\lambda=R^w$ and the three stride translations. Write $e=-\log\lambda$, possibly infinite. By MA63 (1), (3)–(4) and axial evenness,
$$
 c_h(n)=\int \lambda^{n-1}\,d\nu,\qquad
 F(q_0,p)=F(\pi,p)+\int
 \frac{2(1-\lambda)(1+\cos q_0)}
 {(1+\lambda)(1-2\lambda\cos q_0+\lambda^2)}\,d\nu_p(\lambda).           \tag{4}
$$
Here $\nu(d\lambda,dp)=\nu_p(d\lambda)dp$ with Haar $dp$ and $0^0=1$. The marginal is dominated by the raw marginal by reflected contraction on tangential translation polynomials. The cone $|\sin(p_j/2)|\le\sinh(e/2)$ excludes $\lambda=1$ by this absolute continuity. Equation (4) subtracts the value at $\pi$ of the fiber formula. That value is nonnegative by continuity there and positivity almost everywhere. All axes have this property. Hence $F$ decreases separately in the absolute angles on almost every fiber. The underlying real-space correlations need not be nonnegative in arbitrary directions.

Let $B(a)$ denote the average of $F$ on the cube of radius $a$ in maximum norm, for $0<a\le1$. For the unweighted sum $S_L h=\sum_{0\le z_i<L}\tau_{wz}h$ we claim, with absolute comparison constants,
$$
        L^{-4}\|S_L h\|_{\rm raw}^2\asymp B(1/L)\asymp A_L(h).            \tag{5}
$$
First the upper by $C A_L$ follows by counting displacements. At maximum distance $n\ge1$ choose an attaining axis. The pairing is $\int\lambda^{n-1}$ times a tangential phase inside the integral in that orientation, so its modulus is at most $c_h(n)$ by scalar symmetry. There are $O(n^3)$ displacements of that size and at most $L^4$ pairs per displacement. The lower by $c B(1/L)$ follows from the product of four Fejér kernels, each at least $cL$ on the central interval.

For the remaining direction,
$$
 B(a/2)-B(a)\ \ge\ c\,a^{-4}\nu(0<e\le a/16).                         \tag{6}
$$
Halve the temporal interval first. The next three halvings can only increase the average. For $\lambda>0$ the difference on that first fiber uses the Poisson kernel $P_e(q)=\sinh e/(\cosh e-\cos q)$ divided by $\lambda$, with constants canceled. Its gain before division by $\lambda$ is
$$
      a^{-1}\int_0^{a/2}\big[P_e(q)-P_e(q+a/2)\big]\,dq .
$$
Every contribution is nonnegative, also the original fiber for $\lambda=0$. For $0<e\le a/16$ and $0\le q\le e$, the first term is at least $2/(3e)$ from $\cosh e-1\le e^2$. The second is at most $4\pi^2 e/a^2$ by $1-\cos x\ge 2x^2/\pi^2$ and $\sinh e\le2e$. Thus the gain is at least $c/a$, **even at arbitrarily small positive energy**. The cone puts all three tangential momenta in the remaining cube since $|p_j|\le\pi\sinh(e/2)\le\pi e$. Taking their average supplies $c/a^3$ and proves (6).

We have $B(1)\ge\|h\|_{\rm raw}^2$ by monotonicity from the full torus. Sum (6) at $a=2^{-j}$ for $0\le j<\lfloor\log_2 L\rfloor$. For each $e$ the sum of $n^3\exp(-(n-1)e)$ through $L$ is at most $C(1+\min(L^4,e^{-4}))$ by geometric summation, including the limiting value at infinity. This bound is at most a fixed constant times
$$
 1+\sum_{0\le j<\lfloor\log_2 L\rfloor}2^{4j}\mathbf1_{\{e\le 2^{-j}/16\}},
$$
using the largest eligible $j$ or the constant if none. Since $\nu$ has mass at most $\|h\|_{\rm raw}^2$, telescoping proves $A_L(h)\le C B(1/L)$. This completes (5). In particular the price for a return of exact order $n^{-4}$ over a growing range can be logarithmic.

## 3. A lower density bound controlling cancellation

For almost every $q$ and every fixed $h$,
$$
 F(q)\ \ge\ c\, A_L(h)\,
          \frac{\prod_{i=0}^3 \cos^2(q_i/2)}{1+L^2 |q|^2}.              \tag{7}
$$
To verify this, compare two independent angles $u,q$, of maximum norms $r,s>0$. Starting from $u$, first change a coordinate $j$ attaining $s$ in $q$. For the integrand of (4) the ratio of new to old is the ratio of cosine squares times
$$
 \frac{(1-\lambda)^2+4\lambda\sin^2(u_j/2)}
      {(1-\lambda)^2+4\lambda\sin^2(q_j/2)} .
$$
The numerator is at least $c\lambda r^2$, since either $|u_j|=r$ or a tangential component of size $r$ triggers the cone, with $(1-\lambda)^2=4\lambda\sinh^2(e/2)$ for $\lambda>0$. The denominator exceeds the numerator by at most $\lambda s^2$. Thus the comparison costs at most $C(1+s^2/r^2)$ apart from the cosine square of $q_j$. At $\lambda=0$ the fraction equals one. Now change every remaining coordinate. The already changed $j$ triggers the cone at $s$, so each further fraction is bounded below by an absolute positive constant. The nonnegative constant term in (4) respects all these lower bounds as well, reducing the absolute constants if necessary. Mixed intermediate points avoid exceptional fibers by Fubini since the two input angles are independent and only finitely many orders occur. Hence
$$
 F(u)\le C(1+s^2/r^2)F(q)\big/\prod_i\cos^2(q_i/2)
$$
for almost every pair. Average $u$ in the cube of radius $1/L$. The average of $r^{-2}$ is $2L^2$ in four dimensions. Equation (5) gives (7).

Restrict now to any finite span of marks. By polarization the raw density is a positive matrix. Use a countable dense list of coefficients in that span so (7) holds simultaneously as a matrix inequality, with the positive form $A_L$ on the right. For an array write
$$
 P(q)=\sum_z e^{i z\cdot q} h_z,\qquad
 W(q)=2^{-4}\prod_i (1+e^{iq_i}).
$$
With the convention that the inner product is linear in its second argument, integrating the density on $P(q)$ gives $\|X\|_{\rm raw}^2$. Therefore
$$
 \int\frac{\|W(q)P(q)\|_{A_L}^2}{1+L^2|q|^2}\,dq
                       \le C\|X\|_{\rm raw}^2 .                         \tag{8}
$$
Here $\|h\|_{A_L}^2=A_L(h)$. The estimate is dimension free. It uses axial evenness of **all** marks in their respective cells. It would not follow by controlling only their diagonal raw variances.

For every fixed $D<\infty$ and all sufficiently large $L$,
$$
 \sup_{\zeta\in\mathbb C^4,\ |\zeta_i|\le D}
           \|P(\zeta/L)\|_{A_L}\ \le\ C_D L^2\|X\|_{\rm raw}.           \tag{9}
$$
In fact $WP$ has frequencies in $[0,L]^4$. Choose a smooth compactly supported $\chi$ on $\mathbb R^4$ equal to one on $[0,1]^4$. Recover $(WP)(\zeta/L)$ by integrating $WP(q)$ against
$$
      K(q)=\sum_{n\in\mathbb Z^4}
                 \chi(n/L)\exp(i n\cdot\zeta/L-i n\cdot q).
$$
Parseval gives $\int|K|^2\le C_D L^4$ and $\int|1-e^{iq_j}|^2 |K|^2\le C_D L^2$, since the first differences of the coefficients cost $C_D/L$ at $O(L^4)$ sites. Thus $\int(1+L^2|q|^2)|K|^2\le C_D L^4$. Apply Cauchy to (8) and divide by $W(\zeta/L)$, uniformly bounded away from zero eventually. This proves (9) with no bound on the original coefficient sum.

## 4. All singular directions on the physical band

Fix $E>0$ and write $P_E=\mathbf1_{[0,E]}(H)$. In this section the two maps, with the **indicated domain norms**, are
$$
 U_E X=P_E[X]\quad(\text{raw}),\qquad
 M_E h=L^2 P_E[h]\quad(A_L).
$$
For the upper estimate expand $P(\zeta/L)=\sum_{\alpha\in\mathbb N^4} \zeta^\alpha P_\alpha X$. By (9) and the Cauchy integral formula,
$$
 \|P_\alpha\|_{{\rm raw}\to A_L}\le C_D L^2 D^{-|\alpha|}.
$$
This also shows that these maps are well defined on the raw quotient, even if an array is given by different descriptions. Extend by continuity. On the transfer band the translations and time steps in the array act by substituting
$$
       \xi=(iLe,Lp_1,Lp_2,Lp_3)
$$
for $\zeta$. Indeed the time multiplier is $\exp(-z_0 e)$ and spatial angles are those of the stride translations. Here $e=wH/m$ in spectral coordinates. Thus $Le\le E$ and $L|p_j|\le\pi E$ eventually by the cone. Take $D_0=1+\pi E$ and $D=2D_0$. The exact operator expansion is
$$
 U_E=\sum_\alpha C_\alpha M_E B_\alpha,\quad
 C_\alpha=(\xi/D_0)^\alpha\ \text{on the band},\quad
 B_\alpha=L^{-2}D_0^{|\alpha|}P_\alpha,\qquad
 \|C_\alpha\|\le1,\quad \|B_\alpha\|\le C_E 2^{-|\alpha|}.             \tag{10}
$$
First use finite arrays and the joint spectral calculus on each coefficient, then the summable bound for extension. The operators $M_E$ are uniformly bounded since $L^4c_h(L)\le C A_L(h)$ and $\lambda^{L-1}\ge e^{-E}$ on the band. Equation (10) uses the same $M_E$ in every term. Taking the largest eigenvalue of a momentum-dependent density before integrating would not supply this argument.

Conversely let $r=\lfloor\gamma_E L\rfloor$ with $0<\gamma_E<1/2$ so small that $\pi E\gamma_E<1/2$. Put $J h=L^{-2} S_r h$. By (5), $\|J\|_{A_L\to{\rm raw}}\le C$. On the band,
$$
 U_E J=G M_E,\qquad
 G=L^{-4}\sum_{0\le z_i<r} \exp(-z_0e+i z_{\rm sp}\cdot p).
                                                                         \tag{11}
$$
The temporal sum is at least $r e^{-E}$ and each spatial geometric sum has real part at least $r/2$ by the choice of $\gamma_E$. Consequently $|G|\ge c_E>0$ eventually. In particular $M_E=G^{-1} U_E J$ with the inverse taken on the band.

Equations (10) and (11) imply, for every $k\ge1$,
$$
       \sum_{j=1}^k s_j(U_E)^2\asymp_E
       \sum_{j=1}^k s_j(M_E)^2 .                                      \tag{12}
$$
Indeed the square root of this sum is the supremum of the Hilbert–Schmidt norm after restriction to at most $k$ orthonormal inputs. This follows by the spectral theorem for the absolute value, or by the ordered projection weights for compact maps. It obeys the triangle inequality and multiplication on either side costs the operator norm of the multiplier, by the rank approximation definition for each $s_j$. At fixed cutoff the needed maps are compact for all large $L$. For example the reflected pairing with a fixed positive empty gap on a finite record has bounded density against product marginals by the bounded Wilson action on its touching plaquettes. Its kernel is Hilbert–Schmidt. On a fixed band one can undo that finite gap by a bounded spectral multiplier. The equivalent $A_L$ norm at that cutoff preserves compactness. This reasoning applies equally to finite-dimensional subspaces and their closures.

For uniform approximation, if $M_E$ is within $\epsilon$ of a rank $k$ map, truncate (10) at total degree $n$ and use the approximation in each retained term. The rank costs at most $k\binom{n+4}4$, and the error is at most
$$
    C_E\big(\epsilon+(1+n)^3 2^{-n}\big).
$$
The reverse bound $s_j(M_E)\le C_E s_j(U_E)$ is immediate from (11). This supplies a tail comparison without subtracting two upper bounds in (12).

## 5. Passing to fixed physical buffers

Define $N h=L^2 R^{w(L-1)/2}[h]$ with domain norm $A_L^{1/2}$. Its squared norm on $h$ is $L^4c_h(L)$, so $s_k(N)=d_k$ by restriction to the complement of a rank $<k$ domain projection, or the singular expansion. At fixed $E>0$ undoing the buffer on $P_E$ costs at most $e^{E/2}$ for $N$ and $e^{(b+1/m)E}$ for $T_b$. Hence
$$
 s_k(M_E)\le e^{E/2}d_k,\qquad
 s_k(U_E)\le e^{(b+1/m)E}s_k(T_b).
$$
Conversely
$$
 s_k(T_b)\le s_k(U_E)+e^{-bE},\qquad
 d_k\le s_k(M_E)+C e^{-E/8}
$$
for sufficiently large $L$. For the latter high-energy tail, keep the power $\lfloor L/2\rfloor-1$ in the squared norm and bound the rest on $H>E$ by $\exp[-(L-\lfloor L/2\rfloor)w E/m]\le e^{-E/4}$. Use $L^4c_h(\lfloor L/2\rfloor)\le C A_L(h)$ by monotonicity. These comparisons and (10)–(11) prove (2) and (3), choosing $E$ fixed and large before any rank cutoff, and then taking the upper limit over meshes. A positive limsup of $D_L$ leaves a positive norm for $M_E$ along a subsequence at some finite $E$. Test a near maximizer in (11), then apply the buffer, which still has a strictly positive lower on that band. This proves the homogeneous assertion of §1.

For a moving finite list, one can first approximate $M_E$ by restricting it to its leading $k$ right singular vectors. By (11), the retained outputs are bounded spectral multipliers of their homogeneous array outputs on this band with constants depending on $E$. If a true buffered approximation is desired use a continuous energy cutoff equal to one on $[0,E]$ and zero from $2E$ onwards, doing the calculation on $[0,2E]$. One may use $G^{-1}$ only where $G$ has the lower bound. At fixed $E$, $G$ converges uniformly on the physical spectral band to the integral of $\exp(-x_0 H+i x_{\rm sp}\cdot p^{\rm phys})$ on $[0,\gamma_{2E}]^4$ with the corresponding choice of $r$. Indeed one-step momenta times $m$ are bounded by $C E$ there by the one-step cone, so stride angles do not wrap for large $L$, and $Lw/m\to1$. The sum is then a Riemann sum. Each multiplier retained in (10), with this cutoff and inverse, has a continuous limit. The approximation by translates is justified in §6.

## 6. Precisely which point readings suffice

Use a common free ultralimit of buffered Grams as in [the separated estimate §2](vacuum205b.md), or a joint extraction for countable lists with their required approximants. Include spatial translates and positive time shifts. The centered closed span of **all** these buffered arrays of uniformly bounded whole raw norm equals the corresponding span of the single-cell point readings
$$
          f_m=L^2 h_m,\qquad A_L(h_m)\le 1,                             \tag{13}
$$
with every fixed positive time buffer. The factors $L^2$ here multiply the marks. Their raw second norms need not stay bounded. The same equality holds with any fixed uniform bound in (13) by scaling.

Indeed, the axial return $C_m(t)$ of (13) at lag $\lfloor mt\rfloor$ is bounded at each $t>0$. Center each cell at the origin for this return. By monotonicity after stride one and by (1), $C_m(t)\le C t^{-4}$ for $2/L\le t\le1$ and it is bounded for $t\ge1$. At the grid times $nw/m$, $C_m=L^4 c_{h_m}(n)$. Consequently
$$
            \int_{2/L}^1 t^3 C_m(t)\,dt\le C                           \tag{14}
$$
by summing on the mesh of stride $w/m$ and using $A_L$. The last partial interval also obeys the estimate. The four axial returns agree. The spectral measures after each fixed positive time buffer have uniformly small high-energy tails by using half that buffer and these bounds. The one-step cone gives the corresponding spatial tightness. Rounding physical translations, including the shift by half a cell, therefore costs $o(1)$ on buffered states.

Average $f_m$ over the first $r=\lfloor\delta L\rfloor$ cells in each coordinate with weight $r^{-4}$, $0<\delta<1$. By (5) the raw norm of this array is at most $C\delta^{-2}$ for all sufficiently large $L$. In reflected norm after the fixed buffer its difference from the original point reading tends to zero as $\delta\downarrow0$ after refinement. On $[0,E]$ the translating multipliers differ from one by at most $C_E\delta$ by the cone, and on the complement use the uniform tail. Thus the point vectors belong to the indicated raw completion.

Conversely multiply (10) on the band $[0,2E]$ by the buffer and a continuous cutoff as in §5, without the inverse $G^{-1}$. The omitted high part costs at most $e^{-bE}$ on raw units. After truncation to finitely many $\alpha$, every term is a spectral multiplier of the point reading $L^2 B_\alpha X$ with bounded $A_L(B_\alpha X)$. Reserve half the buffer on that point vector. On this band $\xi$ converges uniformly to $(iH,p^{\rm phys})$ in the sense of the difference of the coordinate multipliers. The remaining multiplier including the cutoff and the other half buffer is a continuous function of these physical energy and momentum coordinates, taken to vanish above $2E$.

For clarity, on the closed cone $|p^{\rm phys}_j|\le C H$ the continuous functions vanishing at infinity can be approximated uniformly by finite sums of $e^{-sH+i y\cdot p^{\rm phys}}$, $s>0$, $y\in\mathbb R^3$. This self-conjugate algebra separates points and vanishes nowhere, so apply Stone–Weierstrass on the one-point compactification after adjoining constants and then subtract the value at infinity. The cone bound holds at all finite one-step energies by the small-energy inequality and the principal range at large energy. A transfer kernel at zero is killed by the reserved buffer. Integer rounding in each approximant is harmless by the preceding tail argument. Thus finitely many actual translates suffice to any prescribed accuracy, also for the homogeneous construction in §5 with a reserved half buffer. Taking the spectral and degree errors to zero proves the other inclusion. This gives totality **within this linear grid class**, without assuming that the individual point sequences have bounded raw norms.

The constant plus this span has simple time vacuum on the stated phases, by [MA63 (2)](match63.md) on the raw arrays, since support sizes are $O(m)$. For any nonzero matched point in (13) use also [the point test §§2–3](matching206b.md) on its stated hypotheses. For real marks the nonzero case has strictly positive limiting return at one by the spectral representation and the uniform tails. One can always work with the real and imaginary parts in the scalar class, since their costs add. After normalization the dyadic exponent can be taken to be four. The limiting return satisfies $\int_0^1 t^3 C(t)\,dt<\infty$ by (14), first on every compact subinterval by the energy tail and continuity, then by monotone convergence. The polynomial on each squared mass in the point test has degree at most two. Any nonzero quadratic leading term on a positive set of masses would force $\liminf_{t\downarrow0} t^4 C(t)>0$ by rescaling $1\le |tp|\le2$ on each such mass and Fatou, contrary to integrability. Evenness leaves just the constant. Absorb it in a positive measure $\rho$, including any Fourier normalization. Thus
$$
 C(t,x)=\int_{[0,\infty)}\rho(ds)\int_{\mathbb R^3}
           e^{-t\sqrt{s+|p|^2}+i p\cdot x}\frac{d^3p}{2\sqrt{s+|p|^2}},
 \qquad \int\frac{\rho(ds)}{1+s}<\infty.                              \tag{15}
$$
For the integrability assertion the kernel at $x=0$ is $t^{-2}$ times the unit-time kernel at squared mass $t^2 s$. The latter is bounded below uniformly for $t^2s\le1$ by integrating $1\le|p|\le2$. Integrate $t$ up to $(1+s)^{-1/2}$ in (14) after the limit. This establishes the asserted bound. In particular the one-displacement test of [the point test (5)](matching206b.md) applies to every such real generator. There is no uniform positive mass inference in (15).

## 7. An adverse Wilson calibration and a decision

On the **separate** window $m\le\beta^{1/2-\eta}$, $0<\eta<1/40$, add all the hypotheses of [the full local spectrum (1)](matching207.md). Then for every $w=o(m)$ and even the full scalar mark space,
$$
                          D_L\longrightarrow0 .                       \tag{16}
$$
Here is a uniform argument covering moving directions. A centered raw unit in a cube of side $\lfloor 2\delta m\rfloor$ has, after a fixed buffer $b>0$, limsup reflected norm at most $C_b\delta^4$ for small fixed $\delta$. Indeed the cited upper identifies its **squared** norm bound as the square of the first-space Maxwell curl norm at gap $2b$. For the first space rescale the cube to unit side, which preserves the $\dot H^{-1}$ current norm with the usual isometric dilation. At gap $T=b/\delta$ each conserved current of norm one has wave at physical momentum $p$ bounded by $C|p|$ before the exponential gap for $|p|\le1$. Its integral is zero by testing conservation against the coordinate functions on its support. Pair the remaining wave minus one with the current using a smooth cutoff on the unit cube and the gradient norm, as in [the full local spectrum §§4,7](matching207.md). For the large momenta the same test with the half-gap included costs at most $C(1+|p|)e^{-T|p|/4}$ for large $T$, by taking the cutoff supported in time $>-1$. On the small momenta the factor $e^{-T|p|/2}$ multiplies the first estimate. Integrating the squared waves against $d^3p/(2|p|)$ gives $O(T^{-4})$ for the one-color **pairing** norm. Taking the square for the singlet bound and then the square root for the reflected vector gives the claimed $\delta^4$.

A nonzero point from a positive limsup in (1) would be approximated by the averages in §6 of raw norm $O(\delta^{-2})$, all fitting in that cube. Their buffered reflected norms have limsup at most $C_b\delta^2$, a contradiction. This proves (16). It uses fixed $\delta$ first. The full power-window model in the comparison still has nonzero buffered readings, so the grid class cannot be declared total there. The manufactured sharp poles of [the polynomial construction](poles208b.md) cannot satisfy the uniformly bounded cost (13) with nonzero buffered limit on this trajectory. A bound only at each fixed dyadic ratio does not control (14) down to the mesh or the contact term in (1).

**Decision.** At a prescribed logarithmic calibration first test the single generalized quotient (1), allowing growing $w=o(m)$ and measuring the entire shorter sum. A nonzero answer would give a buffered match and the scalar measure (15) on the same phases. A zero answer uniformly over those grids would direct the search to readings joining different cells before the scalar projection or to physical-size cells. Neither alternative decides the whole Wilson problem. Products spanning cells, identification of the interacting continuum, totality there and the common physical exponential on every centered state after arbitrary waits remain separate obligations. A massless scalar is compatible with (15). Adding an unseen slow sector to a test space can leave (1) unchanged.

## 8. A volume-first action exclusion in logarithmic windows

Here is an application **without** the comparison trajectory of §7. Take the centered cube action
$$
 a_\beta=\frac{\beta}{4}\sum_{p\subset[0,1]^4}
 \big[(1-\tfrac12\operatorname{Tr}U_p)-\mathbb E(1-\tfrac12\operatorname{Tr}U_p)\big]
$$
on the 24 unit plaquettes, with stride **one**. All translates, including adjacent cells, are allowed. Take $\mathcal D$ its span. Use the volume-first laws of [CR201 §2](critic201.md) with the stated reflections, cones and pressure comparison there, and the fixed-list Gaussian and moment limits of [LS191 §§1–2](scores191.md) and [UT188i (2)](uniform188i.md) on those same laws. This includes the indicated unselected volume limits of even rectangles under those inputs. A different selection requires the inputs there as well.

For any fixed $0<\epsilon<1/4$, in intervals $[X,X+W]$, $X\to\infty$, $X^{3/4+\epsilon}\le W\le X$, **outside a set of relative Lebesgue measure tending to zero**, the buffered norm on every raw unit linear combination of translates in the physical box tends to zero. Here one may take $m$ depending on $\beta$ in any way with its minimum tending to infinity, in particular $m=\lfloor e^{\beta/c}\rfloor$ for any fixed $c>0$. Equivalently take an integer $m$ fixed within windows about $c\log m$ of those widths. The thinner-window assertion uses [M19.5](match19.md) only for a thermodynamic pressure slope. For $W=X$ the unquantified slope of LS191 §2 suffices. **No pointwise assertion at a specified offset follows.**

Write $p$ for the log partition per lattice site with action $-\beta\sum(1-\tfrac12\operatorname{Tr}U_p)$ in the exponent and put
$$
 K(\beta)=\beta^2\liminf_{j\to\infty}
 j^2\big[p(\beta+1/j)+p(\beta-1/j)-2p(\beta)\big].
$$
For $K$ finite, CR201 (5) gives $\|S_n a_\beta\|_{\rm raw}^2/n^4\le K$ at every $n$. The bound rules out a joint translation atom at zero for the centered action, since this atom would contribute its weight times $n^4$ on the left. For stride one the absolute continuity proof in MA63 §§2–3 now applies directly. The only possible undominated point there is this origin. In particular one uses reflection about the cube center $1/2$ to have $\theta_i a_\beta=\tau_{-e_i}a_\beta$ with $\theta_i$ about zero. The first lag is already a reflected norm, including the shared boundary. No even shift is needed in §§2–5 here, and for a half-integer power of $R$ one can use the positive spectral calculus. Thus these sections hold on this span even without ergodicity of the rest of the law. By (4) the essential supremum of its density $F$ is at most $K$. Indeed every level below that supremum is exceeded almost everywhere on a sufficiently small central cube by separate monotonicity. The product Fejér kernels of the block variance put asymptotically full mass on that cube as $n\to\infty$ at this fixed coupling.

For each fixed radius $a>0$ small, $B(a)$ tends to the corresponding Gaussian average. The Fourier coefficients converge by the fixed-list input and uniform moments, and the limiting measure has a continuous density with value $9/2$ at zero. To recall the normalization, the limiting plaquette energy is half the squared three-color curl, centered. In the sum over all cube translates the weights $1/4$ count each oriented plane at each site once. The integrated covariance by Gaussian pairing is $3/2$ times the sum of squares of all entries of the one-color curl projection kernel per site. By Parseval this is $3/2$ times the average rank three of that projection, giving $9/2$. The same summability proves continuity. Compare [the local covariance calculation](coarse18.md). Weak convergence thus applies on each fixed angular cube. Monotonicity gives for every radius $a_\beta'\to0$
$$
                   B(a_\beta')\ge 9/2-o(1).                            \tag{17}
$$
First compare with a fixed radius and then shrink it. This needs no microscopic convergence rate at a moving frequency. It holds along every sequence of the indicated laws with the fixed-list input, and hence uniformly on any class on which that input holds for all choices. The raw variance of $a_\beta$ also tends to a strictly positive Gaussian variance.

Here are the exceptional-set details. At almost every $\beta$, $K(\beta)$ equals $\beta^2$ times the density of the positive distributional second derivative of $p$. For example the centered difference quotient integrates the triangular kernel of mass one against that measure, and differentiation of measures gives the claim. In particular the following upper bound keeps any singular positive part. By M19.5 on **equal periods** followed by the thermodynamic limit,
$$
         -\beta p'_\pm(\beta)=9/2+O(\beta^{-1/4}\log^C(2\beta)).
$$
At differentiability points the finite-pressure derivatives converge by the two secant bounds for convex functions. Approach the other points from each side through differentiability points to obtain both one-sided estimates. This use of equal periods concerns only the common pressure, which is independent of shape by the finite-range boundary estimate in CR201. Put $Y=X+W$. Integration by parts for a monotone derivative gives
$$
 \int_X^Y K(\beta)\frac{d\beta}{\beta}
 \le Yp'_+(Y)-Xp'_-(X)-p(Y)+p(X)
 \le \frac92\log(Y/X)+O(X^{-1/4}\log^C(2X)).
$$
With just the LS191 slope replace the error by $o(1)$ for $Y=2X$. Combining (17), $K\ge B(a)$ almost everywhere and the width condition, the average of $|K-9/2|$ tends to zero, first with normalized $d\beta/\beta$ and then with normalized Lebesgue measure. Hence $K=9/2+o(1)$ outside sets of vanishing relative measure, for example by a square-root threshold on this average. The lower for $K$ can also be obtained directly by taking fixed $n$ in CR201 (5), passing to the fixed-list limit for $S_n$ and sending $n$ to infinity in the Gaussian Fejér average.

Now fix $E>0$ and use (6) at $a=16 E/m$ for large $m$, with $w=1$. We obtain
$$
 m^4\|P_E[a_\beta]\|^2\le C_E\{K(\beta)-B(16E/m)\}=o(1)               \tag{18}
$$
outside the sets just identified. Since $A_m(a_\beta)$ is bounded below, (10) and then the high-energy tail of §5 prove the asserted uniform exclusion. First let the window escape at fixed $E$, then increase $E$. The estimate handles coefficients of arbitrary size provided the entire sum has raw second norm at most one. The scalar cube and that norm restriction matter.

There is also an exact logarithmic-subsequence consequence. For fixed $c>0$ choose increasing integers $m_j$ independent of the offset so that for almost every fixed $a_0\in\mathbb R$ the exclusion holds along $\beta_j=c\log m_j+a_0$. Indeed the interval means of $|K-9/2|$ on $[X,2X]$ tend to zero. For each $j$ take $X$ sufficiently large that averaging the integral on $[y-j-1,y+j+1]$ over centers $y$ in the middle half gives at most $2^{-j}$ by Fubini. Choose a center at that bound and round $e^{y/c}$ to an integer, with center error less than one. The integrals over offsets $[-j,j]$ are summable. Tonelli gives convergence of $K$ to $9/2$ for almost every fixed offset there and hence on the real line by exhaustion. Use (17)–(18) on that sequence. This does not cover every mesh or any named offset. In particular coupling averaging cannot be used to assert a nonzero interacting match by choosing a convenient scale.

## 9. Failure tests

* Omitting the contact term in (1) loses even a scalar spectral control. Compare $c(0)=1$ and $c(n)=u/(n+1)^2$ for $n\ge1$ at $u=1$ and $u=L^{-4}$. All positive-lag ratios agree. These are positive mixtures of $\lambda^n$ with density $u(-\log\lambda)$ on $(0,1)$ plus mass $1-u$ at zero. The quotient in (1) has order one in the first case and tends to zero in the second. With $c(n)=(n+1)^{-4}$ it has order $1/\log L$ despite a last-scale numerator tending to one. These are scalar moment tests only.
* For the cone, add four independent centered stationary Gaussian fields, one per axis. In the $i$th field put independent variance-one autoregressive chains along every parallel line in direction $i$ with multiplier $1-1/L$. The joint law is ergodic, isotropic under the signed permutations, and axially reflection positive by the positive chain transfers and independence in perpendicular coordinates. The point reading of their sum has $c(0)=4$, $c(n)=(1-1/L)^n$ at $n>0$. The normalized variance of its $L^4$ sum divided by $L^4$ is $4+8\sum_{n=1}^{L-1}(1-n/L)c(n)=O(L)$, whereas $A_L$ has order $L^4$. Its axial positive-lag component has unrestricted transverse angle at small energy. This violates the cone. The example concerns the fiber argument for point readings without the cone, with the first lag represented by the positive weights $\lambda$ times the one-step spectral measure. It is not an example with all the Wilson reflection inputs.
* A centered static bit shared by all cells would give a positive quotient and no positive energy. A finite bound on the pressure curvature in §8 forbids it for that observable, and the phase hypothesis of §1 removes it for the general comparison. The closure in §6 has no authority over a static direction omitted from its observables.

**Sources and verification.** Branch inputs above were read at 9e44f896a63bc6558551a805688f4cd7e57c9383. Searches on main for Wilson susceptibility, Wilson scalar array, reflection positive susceptibility and Wilson Fejer monotonicity returned no code matches. The corresponding open PR searches returned [10131](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10131) on the array query, concerning chirality consolidation. No proof imported from it. In Michael Aizenman and Hugo Duminil-Copin, [Theorem 5.12, proof (5.52)–(5.54), p. 32](https://arxiv.org/pdf/1912.07973#page=32), growth of a truncated susceptibility for nearest-neighbor ferromagnets in the Griffiths–Simon class within the specified correlation length supplies many regular scales via a sliding infrared bound, then annular comparisons give a lower ratio for axial correlations. The use here is the multiscale comparison of accumulated and last-scale contributions. There is no assumed Ising correlation inequality, Wilson susceptibility growth or random-current representation. Equations (4)–(6) replace the needed comparison by a spectral one. The [rational checks](arrays209b.py) concern the finite algebra and controls only. No physical running or continuum limit is verified numerically.

## 10. Shrinking windows and a specified mesh sequence with additional inputs

One can strengthen §8 by combining two uniform finite-torus estimates already present in the record. Add [UT34H (10)](tensor34-high.md) on equal even periods at least $4096\beta^{11/30}$ with its stated inputs, and [M19.1](match19.md) at zero frequency. Then for $0<W\le X$ and $X$ sufficiently large,
$$
 \frac1W\int_X^{X+W}|K(\beta)-9/2|\,d\beta
 \le C\log^C(2X)\left(X^{-1/12}+\frac{X^{-1/20}}{W}\right).           \tag{19}
$$
In particular (18) holds off a set of vanishing relative measure for **any** windows with $W\ge X^{-1/20+\zeta}$ at fixed $\zeta>0$. At any fixed $c>0$, $p_0>20$, the exclusion also holds for Lebesgue almost every fixed $a_0$ on the prescribed dyadic sequence
$$
                 m_j=2^{\lfloor j^{p_0}\rfloor},\qquad
                 \beta_j=c\log m_j+a_0 .
$$
All other conditions in §8 remain in force.

For the lower bound let $p_D$ be the pressure on the equal torus of side $D$. At every frequency zero in M19.1, $\beta^2 p_D''(\beta)\ge9/2-C\beta^{-1/12}\log^C(2\beta)$, uniformly for $D$ large enough on any compact coupling interval at large coupling. Test against smooth nonnegative compactly supported functions and pass $D\to\infty$ by integration by parts, since the convex pressures converge locally uniformly. The positive distributional measure $\beta^2p''$ dominates that same density. Thus $K$ has this lower bound almost everywhere. This argument takes no derivative of a pointwise asymptotic remainder.

For the upper use the same secant passage as in §8 on UT34H (10) to get
$$
 -\beta p'_\pm(\beta)=9/2+d/\beta+
                         O(\beta^{-21/20}\log^C(2\beta)).
$$
In the integrated curvature bound of §8 the smooth $d/\beta$ term contributes $O(W/X^2)$, the error $O(X^{-21/20}\log^C(2X))$. Add twice the bound for the integrated negative part from the preceding paragraph. This estimates the absolute difference in $d\beta/\beta$. Multiplication by $(X+W)/W$ proves (19). On any fixed bounded interval of offsets of positive length, the right side with $X$ of order $j^{p_0}$ is summable in $j$. Apply Tonelli and then (17)–(18). Countably many bounded intervals suffice.

These inputs need no identification of the coefficient $d$. With only [AN34 (1)](scalar34.md) in place of UT34H (10), the same argument uses $1/400$ in place of $1/20$, and $p_0>400$. A narrow positive peak of a convex pressure's curvature can have arbitrarily little area. Thus even (19) cannot by itself justify a conclusion at a prescribed sequence of coupling values. The integral argument is analytic. The finite tests of §9 do not verify the pressure expansion or its uniformity.

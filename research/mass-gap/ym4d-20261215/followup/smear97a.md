# SM97a. One raw covariance test for an unbounded Wilson field

19 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family author argument at target input 2b4985f. For the ordinary isotropic four-dimensional Wilson SU(2) model use probability Haar, exponent β times the sum of plaquette half traces, and the jointly ergodic volume-first laws of [MA63](match63.md). I import the axial transfers, all the [MA53 (2)](match53.md) cone bounds, and MA63 (2), including the assumptions used for their construction. Independent checks remain open.

**Any calibration.** Let the inverse spacing $m\to\infty$ at arbitrary positive couplings. In particular the gapless range of [GX71](gibbs71.md) is not required. A family $F_m$ of gauge-invariant local future cylinders may have arbitrarily large finite raw second norms. Center it by its actual means. Require a fixed physical box and a buffer of at least $u>0$ in physical time. For $z\in\mathbb Z^4$ write $\tau_z$ for translation. Use the raw, unsubtracted two-point distribution of this centered reading

$$
 D_m=m^{-4}\sum_{z\in\mathbb Z^4}
          \langle F_m,\tau_z F_m\rangle_{\rm raw}\,\delta_{z/m}.
$$

There is a fixed real $\psi\in C_c^\infty(\mathbb R^4)$, supported in an arbitrarily small specified neighborhood of zero, such that
$$
                  \sup_m D_m(\psi)<\infty                           \tag{1}
$$
suffices for $[F_m]$ to be represented in the raw-bounded buffered completion of MA63. Ordinary distributional convergence on this neighborhood implies (1). It is enough to impose (1) separately on each generator, **including each required product as a whole**. No bound on the order of an entire collection of distributions is needed.

In particular the enlarged matched system still has simple vacuum. More precisely a single smooth spacetime average $G_m$ of translates of $F_m$ has uniformly bounded raw second norm and a positive buffer. Each of the two limiting vectors lies in the closed span of forward time and spatial translates of the other. Thus they have the same joint spectral support, including the zero-vector case. This concerns matching of translated reflected Grams using an ultralimit or a common subsequence. It does not by itself construct the required fields, supply (1) for a proposed renormalization or imply a positive edge.

## 1. The test, including microscopic frequencies

For the spatial factor take a real nonnegative $b\in C_c^\infty(\mathbb R^3)$ of integral one and use $g=b*\check b$, where $\check b(x)=b(-x)$. We can impose
$$
             \widehat g(P)\ge c e^{-\epsilon |P|_1}                \tag{2}
$$
for any prescribed $\epsilon>0$ and arbitrarily small spatial support. Here Fourier transforms use $e^{-iP\cdot x}$. For completeness, the density of $\sum_{j\ge1}2^{-j}X_j$ with independent density $e^{-x}/(1-e^{-1})$ on $[0,1]$ is smooth and compactly supported. The unscaled transform has modulus between $(1+\xi^2)^{-1/2}$ and $\min(1,C/|\xi|)$. The first $k$ factors give arbitrary power decay on increasing $k$, and $\sum_{j\ge1}\log(1+2^{-2j}\xi^2)\le2|\xi|$ gives the required lower bound after a small dilation and taking a coordinate product.

Choose a nonnegative smooth time bump $a$ of integral one inside $(-u/2,-u/4)$, of arbitrarily short duration. Set $\phi(t,x)=a(t)g(x)$,
$$
 \psi=(1-\Delta)^3(\phi*\check\phi),\qquad
 G_m=m^{-4}\sum_{z\in\mathbb Z^4}\phi(z/m)\tau_z F_m,                \tag{3}
$$
where the Laplacian uses all four coordinates. The support of $\psi$ fits the difference of the supports of $\phi$, so its size can be chosen first. Every term forming $G_m$ still has at least half the original buffer.

Let $\sigma_m$ denote the raw translation spectral measure of $F_m$ with angles $q\in[-\pi,\pi]^4$. For $\xi_k=m(2\pi k-q)$, periodization gives
$$
 \|G_m\|_{\rm raw}^2=\int\Big|\sum_k\widehat\phi(\xi_k)\Big|^2d\sigma_m(q),
 \quad
 D_m(\psi)=\int\sum_k(1+|\xi_k|^2)^3|\widehat\phi(\xi_k)|^2d\sigma_m(q).
$$
Indeed the Fourier coefficient at $z$ of $\sum_k\widehat\phi(m(2\pi k-q))$ is $m^{-4}\phi(z/m)$ by change of variables and Fourier inversion. Smoothness and compact support justify summation. The same argument applies to $\psi$. Since $\sup_{q,m\ge1}\sum_k(1+|\xi_k|^2)^{-3}<\infty$, Cauchy gives
$$
                 \|G_m\|_{\rm raw}^2\le C D_m(\psi).               \tag{4}
$$
The derivative in (3) pays for the cross terms between different copies of the same lattice frequency. Keeping only the principal term in the raw norm formula would give no such proof.

## 2. Inverting the averaging in reflected space

Use physical energy $E=-m\log R$ in spectral notation for the positive normalized transfer $R$, and physical spatial momenta $P_i=m p_i$ with principal angles $p_i$. The exact cone $|\sin(p_i/2)|\le\sinh(E/(2m))$ implies $|P_i|\le4E$ on the entire finite-energy support. For $E\le m$ use $|p_i|\le\pi |\sin(p_i/2)|$ and $\sinh x\le 2x$ through $1/2$. Above $m$ use $|p_i|\le\pi$. The buffer removes any transfer null space.

In this representation $[G_m]=M_m(E,P)[F_m]$, with
$$
 M_m=\left(m^{-1}\sum_j a(j/m)e^{-jE/m}\right)
           \sum_{k\in\mathbb Z^3}\widehat g(2\pi m k-P).            \tag{5}
$$
All time shifts in (3) are backward. To verify this identity, move the original reading back to a common earlier row still in the future before applying only nonnegative powers of $R$. On each finite energy interval divide out the common shift. Both vectors have positive buffer, so exhaustion gives (5) including the domain of its unbounded multiplier.

All terms in the spatial sum are nonnegative. Keeping the principal term is now legitimate for a lower bound. By (2), $|P|_1\le12E$ and the positive Riemann sum in time, for $12\epsilon<u/8$ and all sufficiently fine cutoffs
$$
              M_m(E,P)\ge c\exp(uE/8).                             \tag{6}
$$
On bounded energy sets (5) converges uniformly on the cone to
$M(E,P)=\widehat g(P)\int a(t)e^{-tE}dt$
by rapid decay and ordinary Riemann sums. Thus the inverses converge uniformly on the spectral supports. The exponential estimate controls the region beyond any fixed energy.

Here are two consequences at the cutoff. Write $b_*^2=\sup_m D_m(\psi)$, and take $Wm$ as an upper bound on every width of the enlarged box, increasing $W$ for rounding. For all sufficiently fine cutoffs, by (4), (6), raw contraction and [MA63 (2)](match63.md) applied to $G_m$,
$$
 \|1_{[0,h]}(H_m)[F_m]\|^2\le C b_*^2\min(1,W^2h^2),\qquad
 \|1_{[K,\infty)}(H_m)[F_m]\|^2\le C b_*^2 e^{-uK/4},             \tag{7}
$$
where $H_m=-m\log R$. This controls all small overlaps in absolute norm. A ratio after renormalizing a vanishing late signal is a separate question.

## 3. Matching and support

On the one-point compactification of $\{(E,P):E\ge0, |P_i|\le4E\}$, the function $M^{-1}$ extends continuously by zero at infinity. Finite linear combinations of constants and $e^{-tE+i x\cdot P}$, $t>0$, $x\in\mathbb R^3$, form a conjugation-closed algebra separating all points including infinity. Stone–Weierstrass gives uniform approximation. Rounding $t,x$ to lattice shifts in any fixed such polynomial preserves uniform approximation on the cone, by compact convergence and the positive-time damping of every nonconstant term. By (4)–(6) the resulting finite linear combinations of translates of $G_m$ approximate $[F_m]$ in reflected norm to arbitrarily small cutoff limsup error. Each combination separately has a fixed box, positive buffer and bounded raw norm. It therefore belongs to the MA63 construction.

Conversely multiply $M$ by a continuous energy cutoff equal to one through $K$ and zero above $K+1$. Use the same approximation on $[F_m]$. The omitted high-energy part of $[G_m]$ has norm at most $C b_* e^{-uK/3}$ for all large $m$ by moving $G_m$ back through $u/3$ and using stationarity and raw contraction. Let $K$ increase after the limiting approximation. This gives equality of the two closed translation spans and preservation of the kernel and all spectral gaps within them. The argument also covers fixed finite-order spacetime difference quotients of $F_m$ as elements of the old completion. Their multipliers grow at most polynomially in $E$ by the cone and $|e^{ix}-1|\le |x|$, with at most $e^{O(E/m)}$ for a fixed number of backward steps. Division by (6) again gives a uniformly vanishing tail and compact convergence for the usual scaled differences.

## 4. Scope checks and decision

* If the only desired conclusion is simplicity, even **one** compactly supported smooth smear within the buffer with nonzero integral and bounded raw second norm suffices. Its multiplier converges uniformly near the cone vertex to a continuous function nonzero there. Apply MA63 to that average and divide on a small energy interval. A zero-integral average can lose the zero sector. This simpler test gives no inverse at arbitrary energies.
* In [SF97a](filters97a.md) every added static direction must fail (1), indeed its values tend to infinity by (7) and concentration in shrinking bands. The example has convergent reflected two-point Grams at all finite forward delays. Hence these Grams alone cannot replace (1). Subtracting contact terms before testing $D_m$ also need not bound its **actual** pairing with $\psi$.
* On any nontrivial total construction meeting (1) generator by generator, simplicity follows on these ergodic phases. The same conclusion need not hold on a mixture with a static label. On a chosen physical calibration test (1) on genuinely proposed renormalized observables, then test nonzero norm of their bounded-raw averages and the late spectral rate there. If the raw contact term diverges on $\psi$, this sufficient route for that observable stops. Neither the physical bare running nor density of such fields has been proved.

Searched the active part, branch record and recent matching work for distributional convergence, tempered covariances, unbounded raw normalization, mollification and local smearing. For compactly supported positive-definite kernels compare Armin Iske, [p. 8](https://www.math.uni-hamburg.de/home/iske/papers/lagrangiana1.pdf#page=8), on autocorrelations. The quantitative nonvanishing factor, sampling bound and transfer argument above are given directly. [Exact controls](smear97a.py) target the signs, microscopic frequencies and price of retaining only the principal term in the wrong formula. No independent check or general reconstruction theorem is invoked.

## 5. Removing a local contact term without changing the vector

There is a useful choice before (1). In the same Wilson laws choose any finite link set $A_m$ strictly on the future side, with its plaquette collar inside a common buffered physical box containing the reading. Use
$$
       F'_m=E(F_m\mid \text{all links off }A_m).
$$
The finite Gibbs rule uses just the retained links of the reading and the plaquette collar. Gauge averaging gives an invariant version. Every reflected test on the other side is unchanged in pairing by the tower rule, hence $[F'_m]=[F_m]$ exactly. Apply (1) to this representative if possible. This is a statement about each **whole vector**. A product of representatives need not represent the original product. It also allows the sum of finitely many such changes with different sets inside the same box.

Even the one-link choice can matter on these laws. At a buffered spatial plaquette take its half trace and subtract its conditional mean off one specified spatial edge $e$. Normalize the result to raw second norm one and call it $Y$. The denominator is strictly positive at every finite coupling by the positive single-link density and the nonconstant trace as a function of that link. The reflected vector vanishes. The translated raw covariance of $Y$ vanishes except at zero and possibly the six unit transverse neighbors. Indeed the translating copy must contain $e$, and the only edges of the same orientation in its dependence set are the central edge and the opposite edges of its incident plaquettes. Its raw spectral density relative to probability Haar on the angle torus is therefore
$$
             1+2\sum_{j\perp e}c_j\cos q_j,\qquad
             2\sum_{j\perp e}|c_j|\le1
$$
by nonnegativity, with coefficients allowed to depend on the cutoff. In particular at $q=P/m$ with each component of $P$ in $[a,2a]$ for small fixed $a>0$, this density is at least $c_a/m^2$ for all large $m$. In (3) the principal term of the nonnegative Fourier weight of $\psi$ is bounded below there, by continuity and $\widehat\phi(0)=1$. The angle volume is of order $m^{-4}$. Hence $F_m=m^4Y$ has $D_m(\psi)\ge c m^2$, despite zero reflected vector and zero raw two-point readings at separated physical displacements for all sufficiently fine cutoffs. The indicated one-link conditional projection removes the entire divergence. The same term can be added to a family already meeting (1), by the reverse triangle inequality for this positive quadratic form. This shows why (1) suffices but is not necessary on the original representative. The remaining estimate is a bound on a local representative for an actual proposed generating family.

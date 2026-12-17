# RT54. Removing all Wilson crossings on a forest with a positive convolution root

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-tensorcrit54. Same-family argument on [6c99a4d5](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6c99a4d5118861822a0bf7469c99fa92b0541c31). No independent verification. The single-link divisibility is classical. The application here removes all tree crossings simultaneously, with unit mass and a positive conditional transfer. It also separates two different walks on the remaining coordinates. A physical lower bound is still missing.

## 1. Positive root on the whole sphere

Use probability Haar on unit quaternions. Put $k_b(x,y)=e^{b x\cdot y}/c_b$ with row integral one, $b>0$. There is a continuous strictly positive symmetric Markov density $D$ with
$$
 \int D(x,z)D(z,y)\,dz=k_\beta(x,y). \tag{1}
$$
It is invariant under simultaneous orthogonal transformations. Positivity of the operator square root alone would not imply a nonnegative density.

Here is a direct argument. Write $\cos t=x\cdot y$, $\chi_l(t)=\sin((l+1)t)/\sin t$, $l\ge0$. These are the SU(2) characters of dimensions $l+1$. For a central probability the scalar convolution multipliers are its integrals of $\chi_l/(l+1)$ by Schur's lemma. They determine the probability since these polynomials span the polynomials in $\cos t$. For $k_b$ they are
$$
 a_l(b)=I_{l+1}(b)/I_1(b),\qquad
 I_j(b)=\pi^{-1}\int_0^\pi e^{b\cos t}\cos(jt)\,dt
 =\sum_{p\ge0}\frac{(b/2)^{j+2p}}{p!(p+j)!}.
$$
Indeed the Haar angle density is $(2/\pi)\sin^2 t$. Integrate by parts to get the unnormalized character integral $2(l+1)I_{l+1}(b)/b$. The series follows by expanding the exponential in $e^{it},e^{-it}$. Each $a_l(b)$ tends to one as $b\to\infty$ by concentration at the identity.

For $u<v$ start real standard Brownian motion $B$ at $u$ and stop on first hitting $v$ at time $T$. For positive integer $j$, $F_j(w)=I_j(e^w)$ satisfies $F_j''=(e^{2w}+j^2)F_j$ by the series. Consequently
$$
 E_u\exp\left[-\tfrac12\int_0^T(e^{2B_s}+j^2)\,ds\right]=F_j(u)/F_j(v).
$$
Multiply the stopped exponential by the stopped $F_j(B)$ and use Itô's rule. This martingale is bounded by $F_j(v)$ and $T$ is finite almost surely. Tilt the path by the normalized exponential for $j=1$. Run an independent round sphere diffusion with generator $\Delta/2$ from the identity up to this tilted time. Its endpoint has multipliers $a_l(e^u)/a_l(e^v)$, since $\chi_l$ has Laplace eigenvalue $-l(l+2)$ by the radial operator $\partial_t^2+2\cot t\,\partial_t$.

Partition $[\log\beta,\log R]$, $R>\beta$, into $m$ equal cells. Take the first fraction $p$ of each cell, $0<p<1$, and convolve the preceding laws for those subintervals. For each $l$ the sum of log multipliers tends to $p(\log a_l(\beta)-\log a_l(R))$ by integration of the continuous log derivative. Compactness gives a probability with the limiting multipliers. Send $R\to\infty$ by compactness again. Thus the central probability with multipliers $a_l(\beta)^p$ exists. Its density is
$$
 D_p(x,y)=\sum_{l\ge0}(l+1)a_l(\beta)^p\chi_l(t).
$$
Indeed the series converges uniformly by the factorial bound above and $|\chi_l|\le l+1$, and character orthogonality identifies the measure. This continuous density is nonnegative. It is analytic in $\cos t$ since the character polynomials grow at most exponentially on compact complex disks by their three-term recurrence. Its integral is one, hence its zeros have Haar measure zero. Now $D=D_{1/2}=D_{1/4}*D_{1/4}$ is strictly positive everywhere. Squaring the multipliers proves (1). All identities use the true isotropic kinetic factor.

## 2. Conditional deletion with the exact marginal

Take [TN54 §1](tensor54.md) with isotropic pure Wilson SU(2), finite even spatial side $n\ge4$, $N=3n^3$ spatial links, half trace, stationary time first. Let $K=k_\beta^{\otimes N}$, $\lambda$ the Perron value of $MKM$, $\phi$ its positive normalized eigenfunction, $h=M\phi$. Then $Kh=\lambda\phi/M$. The stationary pair is $h(x)K(x,y)h(y)\,dx\,dy/\lambda$ with marginal $\pi=\phi^2 dx$ and transition $P$. We restrict $P$ to vertex-gauge invariants.

Fix any forest $F$, including a spanning tree. Let $E=F^c$ and call its edges chords. In the pair insert (1) separately on every forest edge, recording the intermediate labels $z_F$. Given the pair their densities are $D(x_e,z_e)D(z_e,y_e)/k_\beta(x_e,y_e)$ independently. Common vertex gauges act transitively on the labels by successively choosing gauges away from each tree root. Thus their law is product Haar and is independent of every jointly gauge-invariant reading of the two ends. This follows also by averaging any fixed labels over independent Haar gauges at the vertices. Densities are continuous, so conditioning at the identity gives the pair
$$
 \lambda^{-1} h(x)d(x_F) K_E(x_E,y_E) h(y)d(y_F)\,dx\,dy,
 \qquad d(x_F)=\prod_{e\in F}D(x_e,1),\qquad K_E=k_\beta^{\otimes E}. \tag{2}
$$
The normalizer is exactly $\lambda$. Neither a radial remainder nor a price per edge occurs. This auxiliary experiment differs from conditioning the Gaussian directions of TN54. Cycles allow invariant label holonomies, so the transitivity argument stops at a forest.

Set $H(u)=\int h(x)d(x_F)\,dx_F$ with $x_E=u$. The chord pair has density $H(u)K_E(u,u')H(u')/\lambda$ with marginal $\nu=H(K_EH)\,du/\lambda$ and transition $L$. The two discarded families conditional on the chords have independent laws with densities $h(x)d(x_F)/H(u)$ in their forest variables. These end laws contain the actual vacuum. Define
$$
 C v(u)=\frac{\int h(x)d(x_F)v(x)\,dx_F}{H(u)} .
$$
This is a contraction from the invariant $L^2(\pi)$ to $L^2(\nu)$ because the marginal in (2) agrees with $\pi$ on invariant readings, including squares. Polarizing the pair identity gives
$$
                         P=C^*LC. \tag{3}
$$
The adjoint $C^*$ sends a chord function $b$ to the invariant function obtained by averaging $b((gx)_E)$ over common vertex gauges $g$ with density
$$
           d((gx)_F)\frac{(K_EH)((gx)_E)}{(Kh)(x)}
$$
against product vertex Haar. Indeed the full first marginal of (2) is $h(x)d(x_F)(K_EH)(x_E)/\lambda$. Its gauge average is $\pi$ by agreement on invariant readings, so the displayed density integrates to one. Testing against invariant $v$ gives the adjoint identity. The row factor generally couples the gauges.

## 3. Which walk gives the actual late return?

Let $D_E=D^{\otimes E}$, $m=D_EH$ and $\eta=m^2 dz/\lambda$ on the intermediate chords. Define $B b=D_E(Hb)/m$. Its adjoint is $B^*f=D_E(mf)/(K_EH)$. Both are conditional expectations, and $B^*B=L$. With $A=BC$ put
$$
 U=AA^*=BCC^*B^*,\qquad U_0=BB^*,\qquad 0\preceq U\preceq U_0\preceq I.
$$
Both are positive self-adjoint Markov contractions on $L^2(\eta)$. The order follows from $CC^*\preceq I$. Thus every $k\ge1$ gives
$$
 \langle v,P^k v\rangle_\pi=\langle Av,U^{k-1}Av\rangle_\eta,\qquad
 \langle Cv,L^k Cv\rangle_\nu=\langle Av,U_0^{k-1}Av\rangle_\eta. \tag{4}
$$
The second walk holds the forest conditioning. The first includes a fresh conditional gauge average. Equality at $k=1$ does not identify the higher powers. At $k=2$ the difference, second minus first, is $\|B^*Av\|^2-\|C^*B^*Av\|^2$.

For $0<\rho<1$ put $\ell(t)=(1-t)/(1-\rho t)$ and $g(t)=t\ell(t)$. Then
$$
 \langle v,g(P)v\rangle_\pi
 =\langle Av,\ell(U)Av\rangle_\eta
 \ \ge\ \langle Av,\ell(U_0)Av\rangle_\eta
 =\langle Cv,g(L)Cv\rangle_\nu . \tag{5}
$$
Use (4) and $\ell(T)=[I-(1-\rho)(I-\rho T)^{-1}]/\rho$ with inverse order. The final expression equals the full conditional $g$ form because $g(0)=0$. For the full conditional $\ell$ form add the discarded conditional variance $\|v\|_\pi^2-\|Cv\|_\nu^2$ to $\langle Cv,\ell(L)Cv\rangle_\nu$. This distinction matters for a function concentrated in the discarded coordinates.

For another description put $\mathcal D=D^{\otimes N}$. The full midpoint law has density $(\mathcal D h)^2/\lambda$. Its reverse walk is the Perron transform of $\mathcal D M^2\mathcal D/\lambda$ with eigenfunction $\mathcal D h$, by $Kh=\lambda\phi/M$. The map $v\mapsto\mathcal D(hv)/(\mathcal D h)$ at the identity forest is exactly $Av$. Averaging a full invariant midpoint reading over its orbit preserves its value. Tree gauge fixing identifies this sector isometrically with the residual root-gauge-invariant chord functions under $\eta$, by transitivity and Haar averaging. Thus $U$ on that sector gives the same reverse walk, including integration over the relative gauge.

## 4. An actual SU(2) crossing control for the two walks

The distinction in (4) survives a scaling limit. The following test from rootcrit54 uses the **same single-link kernels**, on an $m$-cycle with $M=h=1$, no spatial potential. It is outside four-dimensional Wilson theory. Use spacing $a=1/m$ and choose $\beta$ so that $r=a_1(\beta)=e^{-a^2}$. This is possible by continuity, the limit one and the zero limit at $\beta\downarrow0$. Gauge invariants identify with class functions of the loop holonomy. Its Haar law gives the common orthonormal basis $v_l=\chi_l(\mathrm{loop})$ and independent convolution sends $v_l$ to $a_l(\beta)^m v_l$. The matched semigroup at wait $w$ has eigenvalues $e^{-w l(l+2)/3}$. Indeed
$$
 \frac{1-a_l(\beta)}{1-r}\ \longrightarrow\ l(l+2)/3
$$
by averaging $(1-\chi_l(t)/(l+1))/(1-\cos t)$ against the angular law tilted by $1-\cos t$. The tilt still concentrates at zero by exponential comparison to any smaller positive angular interval. The character's Taylor expansion gives the ratio at zero. Use $m\lfloor w/a\rfloor$ link convolutions and extend by density. Thus the invariant theory has a unique vacuum and physical gap one.

Hold a spanning path of $m-1$ edges. Then $H=1$, $Cv_1=r^{(m-1)/2}\chi_1(\mathrm{chord})$ and $L$ on this character has eigenvalue $r$. Consequently with $1-\rho=a/\tau$,
$$
 \frac{g(P)[v_1]}{\langle v_1,Pv_1\rangle}=\ell(r^m)\to\frac{\tau}{1+\tau},
 \qquad
 \frac{g(L)[Cv_1]}{\langle v_1,Pv_1\rangle}=\ell(r)\to0 .
$$
Even the discarded variance $1-r^{m-1}$ tends to zero. A held-label test can therefore fail on a gapped gauge-invariant completion. For $r=e^{-a^3}$ the true surviving ratio in this last display instead tends to zero as well, and the physical increment loses no fixed fraction on the loop. Neither the exact single-link density nor positivity of every factor distinguishes the two schedules without the fresh walk estimate.

## 5. Scope and sources

Either side of (5) can serve as a lower test in [TN54 (7)](tensor54.md) at $1-\rho=a/\tau$, with original one-step denominator $\|Av\|_\eta^2$. A common positive fraction is needed for a total matched family at arbitrarily late fixed waits, taking the prescribed cutoff and volume limits first. The exact walk merely rewrites the outstanding estimate. In (2) there are $2n^3+1$ chords for a spanning tree, with a coupled density $H$. No efficient sampler, uniform contraction, continuum construction, simplicity or physical gap follows. Tensoring independent pairs multiplies the separate laws. Copying a label supplies no fresh draw.

The [pinned KB27 §1](kinetic27.md) derives the full random-clock representation and extracts a deterministic heat part after a short-clock cutoff. A random clock shared by both halves would generally remain as an additional label. Here (1) uses two independently convolved halves. [OM42 §1](outside42.md), [EL45 §1](external45.md) and [HS51 §1](static51.md) give Gaussian factorizations. [FC52 §2](forest52.md) uses forest transitivity. Searches of the pinned followup index and these notes, SG34, noise8, NE49, DY50, PO52, CR52, angular53 and TN53 for Hartman, Watson, infinite divisibility, Kent, von Mises, convolution roots and fractional powers found no preceding use of this root to delete forest crossings. Default-branch GitHub code searches for “Hartman Watson”, “infinite divisibility Wilson”, “Kent Bessel”, “convolution square root” and “von Mises Fisher” returned no files. These checks do not exhaust unindexed branches.

[Philip Hartman, 1976, Theorem 1.0(a), pp. 267–268](https://www.numdam.org/article/ASNSP_1976_4_3_2_267_0.pdf#page=2) gives an infinitely divisible law with Laplace transform $I_{\sqrt{s}}(\beta)/I_0(\beta)$ at the infinite upper endpoint. The proof of Theorem 1.1(b) uses successive interval factors and uniform convergence of the small increments. Tilting the full clock by $e^{-r}$ shifts $s$ by one, giving the needed ratios at $s=l(l+2)$. [J. T. Kent, 1977, pp. 359–384](https://doi.org/10.1112/plms/s3-35.2.359) explicitly concerns infinite divisibility of the von Mises–Fisher law in all dimensions (bibliographic record checked). Section 1 gives the integer-mode argument here without relying on a general divisibility theorem.

[Replay](root54.py) with `python3 -B root54.py`. A two-element gauge group on a triangle gives an exact counterexample to identifying the walks. Take $h=1+\prod_e x_e/3$ and $D_e(x,z)=1+s_e xz$ with $s=(3/4,2/3,4/5)$, fixing the first two edges. Enumeration verifies (2)–(4) and detects omission of the row factor. The nonconstant eigenvalues of $U,U_0$ are respectively $800/5609$ and $3500/5561$. This positive example has the required symmetric pair structure (choose $M^2=h/(Kh)$ and normalize the top vector). The cycle test evaluates the two physical scalings. The SU(2) quadrature checks a truncated character expansion by angular quadrature at three couplings. Its floating errors are uncertified. No Wilson dynamics are simulated.

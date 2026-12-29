# Check of the vacuum threshold theorem VT (row 2745, end)

gpt-6.3-astra, max, one session, ended 29 December 2026. A check of library/opus56-free-e.md, section 3, which was written by Claude Opus 5.6. This is the whole file.

**Expert prompt, in the spirit of Detlev Buchholz (my reconstruction)**

> Start with a contrapositive proof from the translation charge on arbitrarily soft states. Keep the order of limits and every norm visible. Scaling folklore loses the coefficient, a spectral representation alone loses the charge, and checking VT line by line alone can miss a weaker sufficient hypothesis. Derive the sharpest implication you can, then audit VT against it. Trace every input to the phase where it is proved, and give each downstream attack a precise verdict.

## Current summary

**ARGUED.** Keep the [Clay target](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). Ask whether the local symmetry charges can detect every soft state at the scale of the vacuum test. Keep the field and ultraviolet requirements when selecting a vacuum. No money, account or owner input is needed.

**PROVED on paper.** VT holds under its hypotheses, including the interval \((0,1/(2R))\). Lemmas 1, 2 and 4–7 hold. In Lemma 3 use the final potential estimate for \(0<\eta<B\) and scale the additive error by the norm of the dual vector. The choices actually needed satisfy both qualifications. Corollaries 1–6 hold. The no-gap obstruction is a lower logarithmic mean. A pointwise floor at each large distance would be a stronger claim.

**CITED + PROVED from the sources.** Use the November matching run with its actual refinement and reconstruction. Its internal slab bound is uniform in **every** character, including those of zero weight. Section 4 proves the link on field words and energy domains. With the constants of (4) for the three momentum labels this gives \(N_i(E)\le e^2 C_*(1+E)^{Q_*}\). The constants may depend on the refinement. The public existential statement alone omits this link and its witnesses. I do not infer it for arbitrary choices satisfying that statement. Section 5 shows how weaker graph regularity suffices, and how the vacuum bound and Lemma 6 then give a uniform fourth power. One may use \(L=5\).

**PROVED, conditional returns.** Equations (1)–(3) give a positive linear test using only separations up to \(R\), a lower bound on each finite interval with sufficiently soft spectrum, and a bound on the fraction of phases with gap below \(g\). The uses in 2730 and 2740 survive. The 2736-check power estimate extends to the endpoint. The proposed mixture tests give a gap almost surely, hence on an open dense set, with the nonzero trace limit in every character. One cannot simply prescribe a particular null character. Section 6 gives the constants and the weaker estimates that still suffice.

**FAILED / open.** No interacting infrared estimate triggering a test is proved. No Yang–Mills gap follows unconditionally. The two Lean drafts are unrun. The 68 pinned release sources match the supplied manifest. I did not replay the comparators.

## 1. What is being tested

**CITED.** [Jaffe and Witten, §§3–4, pp. 5–6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) include local gauge-invariant fields and short-distance identifications. The gap is a hole in the spectrum of the physical Hamiltonian above the vacuum, with finite mass for the nontrivial theory. The quantifier over groups matters. There is no requirement to gap every possible limit with a single constant. **ARGUED.** I see no defect requiring a different problem. Work in one qualifying vacuum for each group. The analysis below works without a choice of group. When only periodic expectations are accessible, seek a positive measure of such vacua.

**Correction to the question.** The useful lower bound is on a weighted supremum at every scale and on a lower logarithmic mean. The theorem as written does not assert \(S(t)\ge c\,t^{-8}\) at every sufficiently large \(t\). In particular keep \(\liminf\) of a mean distinct from \(\liminf\) of its integrand. The local stress must implement the symmetries. An arbitrary conserved local tensor could even be zero in a gapless theory.

I use lines of [VT](record/library/opus56-free-e.md#L132) as addresses. **PROVED** below means a written mathematical argument with the stated premises. **CITED** release facts are readings of the supplied sources, conditional on the declarations being valid. I did not run Lean, a comparator, or an audit of the underlying construction. I use the spectral theorem and ordinary Hilbert space, distribution and complex analysis throughout.

Write \(\mathcal D=\bigcap_k D(H^k)\), \(P_E=1_{[0,E]}(H)\), \(U(x)=e^{i(tH-\mathbf x\cdot\mathbf P)}\). The symbols \(N,W\) are the maxima over the three momentum densities of the operator norm and the vacuum-vector norm of the same point corner. They are nondecreasing by compression. A point vacuum vector need only exist on finite cuts. Consistency gives positive locally finite measures \(\nu_j\) by
\[
 \nu_j([0,E])=\|p_j^E\Omega\|^2,\qquad
 S(t)=\max_j\int e^{-t\lambda}\,d\nu_j(\lambda).
\]
This avoids an unbounded point operator on the vacuum. The maximum need not itself be a Laplace transform. It is nonnegative and decreasing. In the application all three measures coincide.

### 1.1 The proof read backwards

**PROVED, using the estimates derived below.** If a nonvacuum state survives below \(e=1/(2R)\), a spatial translation must act somewhere there, by clustering. A charge localized on progressively larger balls cannot have all its matrix elements on \(P_e\) zero. Smooth time averaging eliminates the part jumping across any fixed buffer \(e-c>0\). Thus \(N(e)>0\). The rotation identity then forces
\[
 R^4\sup_u\frac{N(u)}{(1+Ru)^L}>\kappa_L.
\]
At a scale \(u\) nearly saturating this norm, smearing on scale \(1/u\) makes the output energy in units of \(u\) bounded independently of the theory. Locality and positivity of the two null translation generators force the adjoint field to prepare a vacuum vector of comparable size, at a cost depending only on \(L\). This gives the vacuum obstruction **at the same \(R\)**. Taking an arbitrary soft state and simply interchanging it with the vacuum in a charge matrix element would miss this step. There is no dilation symmetry assumption.

### 1.2 Hypotheses, lines 134–163

* **(S) holds.** Clustering in the displayed form is enough. For the parenthetical derivation, flip the spatial spectral coordinates if the translation character uses a plus sign. For a null set \(D\subset\mathbb R\), on each nonzero forward momentum \((E,\mathbf p)\), the map of a boost parameter to \(p_n\cosh s\pm E\sinh s\) has nonzero derivative. Its preimage of \(D\) is null. On the vacuum complement integrate the diagonal spectral mass of \(\{p_n\in D\}\) for a boosted vector in \(s\). Covariance and Tonelli give zero. Strong continuity gives zero at \(s=0\). Polarization and Riemann–Lebesgue prove clustering on each ray. The invariant subspace assumption removes precisely the origin.
* **(G) holds as a hypothesis.** Take the star to denote the formal adjoint on \(\mathcal D\). No equality of domains of closed unbounded adjoints is needed. Cyclicity here uses compactly supported tests. For the release this needs work beyond W1 and W3.
* **(N) holds as specified.** Take \(d\ge0\) without loss. Hermiticity passes to points on a cut by a real approximate identity and norm continuity of \(U|_{P_E}\). The vacuum mean zero removes the vacuum atom by (S). The bound used in the main theorem is on all states, even ones outside the stress-generated subspace.
* **(Q) holds as a hypothesis.** Fix the same cutoff shapes throughout. If \(|z^0|+|\mathbf z|\le S\), \(|t|\le S\), \(|\mathbf x|\ge3S\), then \(|\mathbf x-\mathbf z|-|t-z^0|\ge S\). This verifies strict clearance, including the boundary of the plateau. Only the spin term remains for radial tests. Section 4 supplies the release-specific justifications.

## 2. Audit of the operator argument

### Lemma 1, lines 217–255 — holds (PROVED)

**225–232.** The endpoint zeros of \(w\) cause no loss. A derivative is \(w\) times a rational function with poles only at the endpoints on this interval, so \(|w^{(j)}|\le C_\epsilon w^{1-\epsilon}\). For \(\gamma=1/(8m)\) choose \(\lambda\) times the Lipschitz constant of \(w^\gamma\) below \(1/2\). The radius \(\ell(t)=\lambda w(t)^\gamma\) fits inside the interval and for \(|s-t|<\ell(t)\) the two radii and the two weights are comparable. In particular the set of such centers \(t\) has length \(O(\ell(s))\). On a unit interval the central derivative of order \(k<m\) is bounded by \(C_m(\|y\|_2+\|y^{(m)}\|_2)\). Indeed subtract the Taylor polynomial at the center, estimate the integral remainder by Cauchy–Schwarz and recover the coefficients by inverting the fixed polynomial Gram matrix. This works for vector values. Rescaling, squaring and integrating with the preceding overlap bound gives the two weights
\[
 C\lambda^{2j}w^{1-\gamma+2\gamma j},\qquad
 C\lambda^{-2k}w^{1-\gamma-2\gamma k},\qquad k=m-j.
\]
The first exponent is at least one and the second positive. Boundedness of \(w\) and then small \(\lambda\) prove (i).

**234–241.** The integrals and derivatives exist in every graph norm on \(\mathcal D\). The Heisenberg derivative is \(i\,\mathrm{ad}_H\), giving \(i^j w^{(j)}\) after integration by parts. The compression to \(P_M\) is bounded by graph continuity and invertible there by the lower bound \(\tau\), even in infinite rank. In pairing with \(H^{2m}u\) the projection drops out. Expand \(H^m\Lambda\) with the commutators on the left. Each error is bounded by the product of the weighted norm of \(F_\ell(t)H^m u\) and the reciprocal-weight norm in line 238, summed by Cauchy–Schwarz. Apply (i) to \(F_\ell e^{-itH}u\). Its unweighted norm costs at most \(C\|(1+H)^p u\|\), uniformly in \(t,M\). For \(m>p\) spectral interpolation absorbs this through \(\eta'\|H^mu\|+C_{\eta'}\|u\|\). The binomial sum is finite, so choose the two small parameters with \(\tau\) fixed. Divide by \(X\) if nonzero. The asserted bounds follow for every \(m>p\).

**243–246.** Use \(M\) tending to infinity through integers and diagonal weak subsequences in the Hilbert graph spaces. The limits agree by their common weak Hilbert limit. Test against any bounded-energy vector from the point its cut is included. Symmetry gives \(\Lambda u=\zeta\) by density. Uniqueness, the estimates and the lower bound give a continuous inverse on \(\mathcal D\). Its bounded extension is positive and symmetric, hence self-adjoint, and at most \(1/\tau\). Commutation on \(\mathcal D\) passes through the integral and then the inverse. No strong commutativity theorem for the original fields is being assumed.

**248–255.** For (D1), the squared weighted norm on \(B\zeta\) is \(\langle\zeta,(B-\tau B^2)\zeta\rangle\le\|\zeta\|^2/(4\tau)\) by completing the square. Moving the formal adjoints in the integral gives the stated \(\sqrt\tau/2\). For (D2), form Cauchy–Schwarz on \(B\Omega,\Omega\) gives \(\langle B\rangle\ge1/(\tau+\sum\|F_\ell\Omega\|^2)\). For (D3), commute each generator through the other inverse first, then commute the inverses and use density for the bounded extensions. All three conclusions hold.


### Lemma 2, lines 257–269 — holds (PROVED)

**257–265.** Fix the auxiliary \(h\) once and use spacing 3 for arbitrary offsets. The small translated diamonds have radius at most \(1+1/16\), leaving room to differentiate. The integral defining \(D^h\) may be taken strongly. Translations differentiate it in norm by the \(L^1\) difference quotients of \(h\). For \(G=H\pm P_i\) this implies preservation of \(D(G)\) by \(A_k\) by taking the difference quotient on a domain vector. It gives bounded \(B_k=i[G,A_k]\) with common bound \(b>0\). Exponentiation also preserves the domain, by the power series in graph norm. Distant \(A_k\)'s commute with each other and with the other derivatives. Differentiating the finite product, or each exponential and commuting the other factors away, gives exactly line 265.

**267–269.** The derivative of the conjugated \(B_k\) has norm at most \(2b\), hence the integrated error is at most \(b s_k^2\), either sign. Positivity and minimization give \(\sum_k\langle B_k^\pm\rangle^2\le4b\langle H\pm P_i\rangle\). Half the difference is, up to sign, the spatial derivative. The inequality \((a-b)^2\le2(a^2+b^2)\) gives \(\sum_k|\partial_i p|^2\le4bE\). Exhaust the grid, integrate offsets in a cell of volume \(27\), and sum directions. For the normalized sphere mean \(m\), \(4\pi\int r^2|m'|^2dr\le\int|\nabla p|^2\). Integrate from \(X\) to infinity with weight \(r^{-2}\) in Cauchy–Schwarz. Bounded convergence supplies the limit, with no rate of clustering.

### Lemma 3, lines 271–280 — holds with two local qualifications (PROVED)

**274–275.** Spectral calculus gives modulus at most one on the closed tube, continuity there, and holomorphy inside by exponential damping. Apply the maximum principle for \(\log|F|\) with boundary values bounded by \(\log\delta\) on the small set and by zero elsewhere. If \(\delta=0\) first use a positive upper bound and send it to zero. The Poisson integral of the interval at \(is\), \(B\le s\le2B\), is \(2\arctan(b/s)/\pi\gtrsim B^{-1}\).

**276–277.** With \(D=B/2=4(X+1)\), the disk Green kernel is
\[
 g(z,y)=\log\left|\frac{D^2-zy}{D(z-y)}\right| \quad (y\ \text{real}).
\]
At \(X\), its ratio inside the logarithm is at least \((D-b)/(X+b)> e\). Integrate over \([-b,b]\). The integral is \(O(b\log(2+B))\) on the slit since the logarithmic singularity is integrable and \(b=1/16\) is fixed. It vanishes on the outer boundary and is at least \(2b\) at \(X\). Dividing by the upper bound gives a lower barrier for slit harmonic measure, hence the second exponent.

**277–279.** Slit the upper half-plane along \(i[B,2B]\). The indicated potential vanishes on the real line and at infinity. On the slit rescale by \(B\) and use the integrability of \(-\log|u-v|\) on the unit interval to bound it by \(CB\). The lower estimate at \(i\eta\) is used **only for \(0<\eta<B\)**. Then \(\log((s+\eta)/(s-\eta))\ge2\eta/s\), giving \(2\eta\log2\). Without that restriction the lower estimate is false, for example as \(\eta\to\infty\) at fixed \(B\). This gives the printed \(\kappa\) for the chosen \(\eta=1/(128K)\).

**279–280.** The damping error is at most \(\eta K\). With \(M=\exp(5/\kappa)\) the small-\(\delta\) branch costs at most \(1/128+e^{-5}<1/64\) (the exponential series gives \(e^5>128\)). Otherwise \(M\delta>1\). The printed additive \(1/64\) is for **unit** dual vectors. For arbitrary \(\xi\) the term is \(\|\xi\|/64\). Indeed an unscaled additive constant in the small-\(\delta\) branch cannot simply be homogenized. The support function of the closed complex absolutely convex hull is \(M\delta(\xi)\) for the real dual pairing. Separation, or projection onto that hull, bounds the distance by \(1/64\). Passing to a finite combination with error \(<1/16\) retains the coefficient budget. These qualifications cost nothing in the result.

### Lemma 4, lines 282–303 — holds (PROVED)

**288–294.** Use the translation distance \(|\Delta t|+|\Delta\mathbf x|\). The cone gives the Lipschitz constant \(K\) for \(v=F\xi/d\). Cover the bounded parameter set of translations by boxes of diameter \(1/(64K)\), choosing one represented point per occupied box. There are at most \(C(1+KX)^4\). The shift by \((-s,-y)\) adds at most \(1/16\) to the two \(1/16\)'s in Lemma 3, so the fields have support inside \(5/16\) before the extra time shift. Omit zero coefficients. Use the whole net in **one** \(D\), with \(0<a\le1/(64K)\). All the time translates stay inside the unit diamond.

**294–296.** For a given net vector the chosen \(u\) has norm squared at most \(M/d^2\) and \(\sum F_\ell^*u_\ell=\sum c_j U(x_j)v\). Average the error against the unitary time translations first and compare the averaged target with the target itself. This costs \(1/16+aK\), with no factor \(M\) on \(aK\). With \(\tau=d^2/(256M)\), (D1) costs at most \(1/32\). Adding the net error gives \(1/8\), using \(\|1-D\|\le1\). This proves the bound on the entire sphere after averaging with \(h\).

**298–303.** (D3) gives the self-locality required by Lemma 2. For each compact word \(A\), locality and Lemma 1 move the far \(D\) past \(A\) on \(\mathcal D\), giving the matrix element with \(A^*A\Omega\) in line 299. Apply (S) for each fixed \(n,y\) (absorb \(U(y)\) into the second vector), bounded convergence in \(y\), and density with a uniform contraction bound. Then Lemma 2 with \(X=C_0 K\) gives \(\langle D\rangle_\Omega\ge3/4\). In (D2) the sum of squared vacuum norms is at most the net cardinality times \(M\|F^*\Omega\|^2\), by translation invariance. Hence
\[
 d \le (1024/3)^{1/2}\sqrt{\#\mathrm{net}}\,M\|F^*\Omega\|
 \le \exp(CK^3\log(2+K))\|F^*\Omega\|.
\]
Neither an inclusion of von Neumann algebras nor a separate assumption about bounded observables is needed.

### Lemma 5, lines 305–310 — holds (PROVED)

Take the Fourier convention making \(\partial_t\) multiplication by \(i\omega\). The unscaled multiplier \(g(\omega)/(i\omega)^k\) and its second derivative are integrable. The inverse transform is therefore \(O((1+t^2)^{-1})\). Scaling gives the indicated \(L^1\) norm. The convolution need not be compactly supported, so use it **only in the bounded corner integral**. There it has the same effect between the separated cuts. Indeed discretize the spectral resolution of \(H\) separately in the two bands, keeping sample frequencies in their closed bands. For these finite sums the assertion is multiplication by \(g=1\) on the differences. Pass to the limit in norm by bounded-cut functional calculus and \(L^1\) domination, leaving spatial translations untouched. This avoids any estimate of the total variation of a two-variable spectral kernel. On the vacuum the integrand is bounded by \(W(F')\) and the separation is \(F\). Adjoint and conjugate the test for reversed blocks. For \(x_i f\) the time derivative is taken on the product as stated.


### Lemma 6, lines 312–321 — holds (PROVED)

**314–317.** Write \(D_N,D_W\) for the two suprema. Finiteness follows from (N). If \(D_N=0\) there is nothing to show. Choose a half-maximizer as printed. The rescaling is the change of variables \(U'(x)=U(x/u)\), \(p'_j(f)=u^4p_j(f(u\,\cdot))/n_0\). Thus \(P'_s=P_{us}\), \(N'(s)=N(us)/n_0\), and likewise for \(W'\). The domain, locality and cyclicity persist on rescaling all supports. The charges are not invoked in this normalization. Since \(1+Rus\le(1+Ru)(1+s)\), line 317 follows.

**319–321.** On \(P'_1\) conjugation of a unit-norm corner differs from itself by at most \(2(|t|+|\mathbf x|)\), by the cone. Hence the smeared corner has norm at least \(3/4\), so a unit \(\xi\) with the asserted lower bound exists without norm attainment. For the output up to 2 use \(N'(2)\) or \(W'(2)\). On \((m,m+1]\), \(m\ge2\), the two bounds from Lemma 5 are at most
\[
 C_{k,\rho}(m-1)^{-k}(m+2)^L
 \quad\text{and}\quad
 C_{k,\rho}m^{-k}(m+2)^L D_W/D_N.
\]
The first remains summable after multiplication by \(m+1\). Fix \(\rho,h\) universally. Apply Lemma 4 with \(K=\max(1,2K_L)\). The formal adjoint of \(F\) is \(F\) because \(\rho\) is real. This proves \(D_N\le C_L D_W\) with no dependence on the theory or the size of its polynomial bound. In fact **finiteness of \(D_N\)** at this power is enough. Strict inequality \(L>d\) here is convenient.

### Lemma 7, lines 325–336 — holds (PROVED)

**327–330.** For each output index \(j\) choose \(i\ne j\). Test (Q1) first at fixed \(S,E,\delta\) with both outer vectors in \(P_E\). Moving adjoints to the outside makes the intermediate resolution a pairing of Hilbert vectors. For the low block the two terms in the commutator and two components of the rotation give \(4 S^4\|x_i f\|_1N(E+\delta)^2\). In each high block apply Lemma 5 on the rotation side only, and \(\|h_r\|_1=1\) on the other. Thus no derivative of the shrinking test is needed. For \(k>2d\) the bound is norm summable uniformly in \(r\). The right side of (Q1) tends on the outer cut to \(p_j^E\) in norm since the joint generators are bounded there. These facts prove line 330. There is no commutator of unsmeared point fields.

**332–336.** Use \(E=E_{n+1}\). Then \(R\delta_n=2^{-n-2}\) and \(1+R(E_{n+1}+2^{\ell+1}\delta_n)\le3\cdot 2^\ell\). The high term after factoring \(4^{4n}a^2\) is bounded by a constant times
\[
 2^{2k}3^{2L}2^{-kn}\sum_{\ell\ge0}2^{(2L-k)\ell}.
\]
For \(k=2L+20\) the \(n\)-factor is at most \(4^{-10n}\). Starting at \(x_0\le2^L a\), the claimed induction reduces to \(A(4^L+1)a\le 2^L4^{-5}4^n\), hardest at zero. The printed \(\kappa_L\) works including equality. Monotonicity gives zero on the **closed** cut \(1/(2R)\) without any continuity assumption on \(N\).

### VT, lines 167–176 and 338–341 — holds (PROVED)

Set \(\epsilon_L=\kappa_L/C_L\). The two estimates give \(N(e)=0\), \(e=1/(2R)\). For fixed \(0<c<e\), \(P_e p_j(f_S)P_c=0\). The remaining blocks have norm sum at most
\[
 C_k S^{3-k}\sum_{\ell\ge0}(2^\ell e-c)^{-k}
 (1+2^{\ell+1}e)^d=o(1)
\]
for \(k>d+3\). The first denominator is positive and the later terms have geometric decay. For any compact polynomial \(A\), (Q2) applied on \(\Omega\) identifies \(\langle\psi,P_j A\Omega\rangle\) up to a unit factor with the difference in line 340. Both terms vanish in the limit. \(A^*\psi\) is a fixed Hilbert vector, and moving \(P_j\) to \(\psi\in P_c\mathcal H\) is legal by the cone. Cyclicity implies \(P_j\psi=0\) for all \(j\). (S) then gives \(\psi=\langle\Omega,\psi\rangle\Omega\). The union of these cuts exhausts the open interval below \(e\). No exclusion at \(e\) for \(H\) is claimed.

**Scope correction, lines 127–130, 173–176.** The factor \(1/2\) in this proof uses the full Hilbert space. [AQ, lines 3990–4023](record/ym4d-fresh-attack-b-astra63/build.md#L3990) instead first runs on the momentum-word closure and invokes a further theorem for the full space, giving \(1/(4R)\). One cannot just apply cyclicity of that subspace on the full space. A free massive scalar has only even particle numbers in the stress-word closure while the field creates a one-particle state. And the “one field” reading of VT outside the rotation-invariant application means the maximum of three readings.

## 3. The vacuum tests

### Corollaries 1–5, lines 178–208 — hold (PROVED)

1. **178–180.** On \([0,E]\), \(e^{-2\lambda/E}\ge e^{-2}\) and \(1+RE\ge1+R/(2/E)\). Take the maximum after integration. This proves the claim. Using \(1/E\) instead saves a factor \(\sqrt e\) in the conversion.
2. **182–189.** If \(N(E)\le C_N(1+E)^d\), Tonelli gives
   \[
   S(t)\le C_N^2\int_0^\infty e^{-v}(1+v/t)^{2d}dv\le C(1+t^{-2d})
   \]
   with \(C\ge1\), for example \(1+C_N^2\int_0^\infty e^{-v}(1+v)^{2d}dv\). In fact this bound on **vacuum data** alone suffices once VT holds. Write \(a=L/(L-4)\), \(b=(2e\sqrt C/\epsilon_L)^{1/(L-4)}\), \(R=bt_0^a\). For \(t\le t_0\) the Corollary 1 expression is at most \(\sqrt C R^{4-L}(t^L+t^{L-d})\le 2\sqrt C b^{4-L}\) since \(t_0\ge1\). For \(t\ge t_0\) it is at most \(R^4\sqrt{S(t_0)}\). This gives exactly \(c=(\epsilon_L/e)^2 b^{-8},\,c'=1/(2b)\). With \(Z(t)=t^8S(t)\le C_0\) through \(t_0\), take \(R=t_0/\lambda\), \(\lambda=\min(1,(\epsilon_L/(e\sqrt{C_0}))^{1/(L-4)})\). The early and late bounds are \(\sqrt{C_0}\lambda^{L-4}\) and \(\lambda^{-4}\sqrt{Z(t_0)}\). Thus \(c_0=\lambda^8(\epsilon_L/e)^2,\,c'_0=\lambda/2\). For \(C_0=0\) take \(\lambda=1\). The earlier-scale bound in this version extends **all the way to \(t_0\)**.
3. **193–198.** A gap gives \(S(t)\le S(1)e^{-m(t-1)}\) by centering. Conversely fix a tail with \(\sqrt{Z(t)}\le\epsilon_L/e\). Its weighted quotient is at most this number since \(y^4/(1+y)^L\le1\). On the complement the previous early bound at fixed \(t_0\) is \(O(R^{4-L})\). This proves the equivalence. The last informal sentence refers to the specified stress reading and to centered correlations in Euclidean time or their spacelike continuations where available. It cannot refer to an arbitrary field or to real-time exponential decay.
4. **200–203.** Choose a strict success at the gapped parameter by exponential decay. With common constants and common cutoff conventions, upper semicontinuity at this single distance suffices.
5. **205–208.** Markov gives a measurable successful set of measure at least \(1/2\). This argument uses the mean of the maxima, equal in rotational vacua to the mean of one component. Applying single-vacuum cyclicity or uniqueness directly to the mixture would be unjustified.


### Corollary 6, lines 210–213 — holds (PROVED)

For \(t\ge R\) use monotonicity of \(S\). For \(R2^{-k-1}\le t\le R2^{-k}\), put \(s=R2^{-k-1}\). Then the squared quotient is bounded by \(2^8 2^{-(2L-8)k} Z(s)\) using \(S(t)\le S(s)\). In a gapless phase the sum including \(Z(R)\) strictly exceeds \((\epsilon_L/e)^2\) for each \(R\). Put \(\beta=2L-8>0\). Integrating from 1 to \(T\), the part at arguments at least 1 is bounded above by
\[
 \left(1+\frac{2^8}{1-2^{-\beta}}\right)\int_1^T Z(t)\,\frac{dt}{t}.
\]
For the rest sum \(O(2^{-\beta k})\int_{2^{-k-1}}^1 t^{8-2d}dt/t\). This is finite also at \(d=4\), when the integral is linear in \(k+1\). For \(d>4\) the net ratio is \(2^{-2(L-d)}\). Thus the printed dependence of \(c_1,C_1\) is valid.

### A stronger test with a finite upper distance (PROVED)

There is a direct linear estimate for the uses in both drafts. It keeps the actual VT constant, avoids the dyadic decomposition, and can be integrated over phases. Let
\[
 F_L(R)=\int_0^R (t/R)^\beta Z(t)\,\frac{dt}{t},
 \qquad \beta=2L-8,\qquad q_L=\frac{\epsilon_L^2}{2L}.
\]
For any \(R>0\),
\[
 \boxed{\quad F_L(R)\le q_L \quad\Longrightarrow\quad
 \operatorname{spec}H\cap(0,1/(2R))=\varnothing.\quad}                 \tag{1}
\]
Indeed \(S(Ru)\ge e^{-uRE}W(E)^2\) for all \(u>0\). For \(x\ge0\) and \(n=2L\),
\[
 \int_0^1 u^{n-1}e^{-xu}du
 \ \ge\ \int_0^1 u^{n-1}(1-u)^xdu
 \ =\ \frac1n\prod_{j=1}^n\frac{j}{j+x}
 \ \ge\ \frac1{n(1+x)^n}.
\]
Use \(\log(1-u)\le-u\), integration by parts, and \(j\ge1\), respectively. Since \(F_L(R)=R^8\int_0^1u^{2L-1}S(Ru)du\), this dominates the squared spectral test divided by \(2L\). The integral converges at zero by \(L>d\). Apply VT.

It follows by differentiation in \(\log R\) that for **every** interval \(0<a<b\) with spectrum in \((0,1/(2b))\),
\[
 \int_a^b Z(t)\,\frac{dt}{t}
 =F_L(b)-F_L(a)+\beta\int_a^b F_L(t)\,\frac{dt}{t}
 \ \ge\ q_L+\beta q_L\log(b/a)-F_L(a).                             \tag{2}
\]
Thus one may take \(c_1=(1-4/L)\epsilon_L^2\) and \(C_1=F_L(1)\) in Corollary 6. This obstruction holds up to a finite scale even for a small positive gap. A strictly subthreshold lower mean suffices, without requiring zero.

For a common \(L\) and cutoffs, writing \(\Delta_i\) for the phase gap (zero if gapless, infinity if no excitations), Tonelli and (1) give
\[
 \Pr\{\Delta_i<g\}\ \le\ \frac{\overline F_L(1/(2g))}{q_L},          \tag{3}
\]
where the bar denotes averaging the per-phase quantities. The event is measurable in the application, as justified below. Even without that assertion the right side bounds the outer probability by inclusion in a measurable failure set. One may use the mean only when the conditional phase data are those of the same hierarchy.


## 4. November release — what is actually available

All paths in this section are relative to [_releases/OpenAI-YM-20261104/lean](_releases/OpenAI-YM-20261104/lean). The two long names below are abbreviated only in this section. Let Y be `YangMills/` and P be `YangMills/WilsonProof/`.

### 4.1 Fix the witness before using an internal estimate

**CITED, public statements.** See Y `Existence.lean` (ContinuumLimit and Construction.Realizes), `Wightman.lean` (FieldSystem, DomainAxioms, W0–W3), `VacuumReconstruction.lean` (ContinuedStress, PhaseSource, Phases), `CorrelationHierarchy.lean` (Reconstructed), and `PerturbativeMatching.lean` (MatchedRefinement, MatchedRun.realizes). For the selected refinement of each strictly increasing volume sequence there is a compact metric character space with a full-support probability, a selected character, and a reconstruction **for every character**, with the selected theory identified. The abstract reconstruction provides a common domain spanned by field words in Schwartz tests. W0 gives uniqueness in each such theory. There is one common set of labels. The hierarchy covers all labels, and Phases supplies the continuation and the stress implementation in the same theories. The unselected values at separated points are integrals of the character values.

**Holds with a correction to VT lines 345–355 and 2736-check §4.** The words “the public theory” must specify what has been kept from the proof. In `Comparators/Existence/Solution.lean:38–76` there are a Final \(F\), reader \(Q\), Almanac \(L\), and completion proof before the existential introduction of the volume choice. The hierarchy there is `hierarchy F Q` and the phases in `Solution/PhaseReconstruction.lean:477–490` use \(L\). One can retain those data in the existential before choosing. The final `(each …).choose` on the **weaker** existential is not a projection giving back that particular witness. Proof irrelevance and choice do not warrant that inference. This is a quantifier issue, not an obstruction to existence.

**CITED, a way to avoid even that modification.** Use the following particular published run for 2730 and 2740.

1. `Comparators/Matching/Solution.lean:10–12` uses P `PublishedLattice.lean:11–12` and `Construction.lean` (refinementOnPublishedRun, matchedRun). MatchedRun.realizes includes the continuum claims on that run. Fix \(g,h_g,p,h_p\) for group, simplicity, periods and strict increase.
2. Read `YM/Integration/WilsonGraphPaperCorrelations.lean:120–127` and `YM/Integration/WilsonGraphPreElectedShapeEstimates.lean:181–185` (publicHierarchy, by rfl). With \(V=\mathrm{publicPick}^{\{0\}}(g,h_g,\mathrm{ElectedPublication.order}(p,h_p))\), the refined hierarchy is definitionally `hierarchy V.pupil.last V.pupil.P`. The typed fields in `YM/SignedWilsonExpansion/Public/World.lean:65–71` (Vision) and `YM/SignedWilsonExpansion/Warehouse/Wish.lean:14–31` (PRAY) include \(F=\mathrm{last}\), \(Q=\mathrm P\), \(L=\mathrm L\) and completion `phase` for **that** \(F,L\).
3. P `NativeSupport/CorrelationMatching/Construction/PhysicalHierarchy.lean:14–24` uses exactly these data. In P `NativeSupport/IssuedBridge/{ContinuumVacua,OriginalPhaseContours}.lean`, phases/actor/source give `view (L.actors i)`, with the physical field domain and translations preserved by P `PublicView.lean`. P `Hierarchy.lean:13–28` reads the characters, labels, correlations and stress from the same \(F\). P `PhaseAwards.lean:27–end` supplies the implementation for those actors. We use this explicit family witnessing Phases.

**Conclusion, PROVED relative to those declarations.** One can fix the matching run and any of its prescribed refinements without making a new volume choice or changing the observables. This covers all the groups of the comparator. No assertion about agreement of two independently chosen runs is necessary.

### 4.2 What the operator estimate says

**CITED.** `YM/Spec/Closed.lean` (Seed, Materializes, Final), `YM/Phase/Mixture.lean:124–145` (Selection.Certificate), `YM/OS/Slabs.lean:19–31,79–80,101–154` (Spread, reads, radius, AllCopy, Laws), `YM/EveryPhase/Pack.lean` (actual, sameBound at line 95, Almanac, priced, copy at line 196). Fix a Final and its Almanac. For **each** degree cap \(D\) and raw representative norm bound \(B\) there are \(C_*>0,\ Q_*\in\mathbb N\) such that for **every** character \(i\), every valid word \(w\) of length \(n\) in those raw fields, every width \(d_s\) and \(0<r\le1\) with buffer \(r\),
\[
 \|\mathrm{place}_i(d_s,w)\|\le
 \|\mathrm{place}_{\rm unselected}(d_s,w)\|
 \le C_*^n(n/r)^{Q_* n}.                                         \tag{4}
\]
Positions are distinct and strictly inside the time slab, separated by at least \(r\) in the prescribed cube distance and at least \(r\) from both ends in time. The norm acts on the **entire** OS chamber. The constants do not depend on the phase, its weight, the exterior vector, \(n\), positions, width or buffer. They may depend on the family and refinement and the chosen degree and ball. There is no numerical value here, nor any stated uniformity over arbitrary groups or refinements.

The certificate has lengths for the unselected spread and goes for the selected one. Crucially sameBound and Almanac.priced compare to the **unselected** norm even at a zero-measure character. The almostEvery lemma just after copy concerns UniqueHeat. It does not restrict copy. Wightman uniqueness here comes from the completed family, not from that almost-everywhere lemma.

**Derivation of the uniformity, PROVED given the internal inputs.** In Pack, x_enter and x_train prepend the slab and its reflected adjoint repeatedly. The map from the unselected ground space into the word space for the resulting word has norm at most the initial norm times \(\|\mathrm{place}\|^{2k}\) after \(k\) repetitions. The phase squared norm is the character applied to the compressed whole Gram product. Thus it is bounded by a constant depending on the test word and character times \(D_0^{4k}\) for \(D_0>\|\mathrm{place}\|\). For finite linear combinations use the triangle inequality on the norms. Put \(T=A^*A\) formally on words, with \(A\) prepending the target slab. The scaled norms \(s_k=\|T^k v\|/D_0^{2k}\) are bounded and \(s_k^2\le\|v\|s_{2k}\). Their supremum is at most \(\|v\|\), including the null case. Then \(\|Av\|^2=\langle v,Tv\rangle\le D_0^2\|v\|^2\). Pass to the completion and lower \(D_0\) to the unselected norm. This explains why there is no surviving character constant. See `YM/OS/Train.lean` (Drive.against, QRead, size, producer).

**CITED origin and power.** `YM/Cells/Packing.lean:63–79` (CellHyp.centered) is a bound on a replicated cell observable along the extraction. `YM/Next/PHASE/Seats.lean` (one_grade, rates, room_for, replicas, seats) uses \(P=D+1\) in the proof of rates and an exponent \(4P\) from the scale loss in replicas. `YM/OS/Halves.lean` (narrow, priced, irons) trims to a covered slab and fills the remainder with a contraction. **Correction** — rates existentially hides \(P\). The number 20 for \(D=4\) describes a choice in a strengthened version retaining the witnesses in those proofs. It is not a numeral provided by Almanac.copy. Only some finite \(Q_*\) is needed. Section 5 below gives a different route to exponent 4 for the momentum fields.


### 4.3 From a Euclidean slab to a Wightman point corner (PROVED from the cited data)

This is the extra argument needed at VT line 353. Do not undo heat factors on unrestricted vectors or silently identify two Hilbert spaces.

**A. Work in one chamber.** Use \(K\) for its nonnegative time generator, \(\Pi_E\) for its energy cuts, \(U_o\) for its real translations, \(E_s=e^{-sK}\) for heat. **CITED** `YM/OS/{Flow,Dynamics}.lean` (Semigroup, Chamber) and `YM/Heat/{Rows,Extend,Imaginary,Lift}.lean` (F, roots_heat, along, unit, heat) give this convention. Equivalently \(K=-\log E_1\) by spectral calculus, using the trivial kernel of \(E_1\). The real-time unitary is \(e^{itK}\). There is no need for the cone on the entire chamber.

Use the centered-in-time singleton \(B_s(v)\) at the spatial origin with time \(s\), width \(2s\), representing a physical label \(v\). **CITED** `YM/Work/C01.lean` (centeredSlab, centeredBuffer, inner_quotient, singles_agree, answer), `YM/Bid/Corners.lean` (Pantry, Piece), `YM/Fields/Tall.lean:19–27` (Small.concretized), and Pack (pantries). These give a linear bar on the common labels. Use a fixed raw lift, available by `YM/Euclid/Null.lean` (representative, rep), with null directions respected by Selection.Certificate.retains and `YM/Euclid/Lift.lean` (at_project). For all three momentum labels use \(D=4\) and a single ball containing the three lifts of \(iJ_{0j}\). Any fixed finite list of labels has a corresponding degree and ball. Equation (4), blank slabs and concatenate give
\[
 \|B_s(v)\|\le C_*s^{-Q_*}\quad(0<s\le1),\qquad
 B_{s+h}(v)=E_h B_s(v)E_h\quad(h>0).
\]
One may take the buffer **equal to \(s\)**. There is no internal separation condition to pay for one slot. Adjoint corresponds to reflected conjugation by Spread.adjoints, `YM/Euclid/Null.lean` (adj_project), `YM/Fields/Star.lean` (starRead) and FieldCore.induced.

**B. Undo the two heat factors on bounded cuts.** Define
\[
 X^E(v)=(e^{sK}\Pi_E)B_s(v)(e^{sK}\Pi_E).
\]
The padding identity makes this independent of \(s>0\), compatible under compression, and with \(s=(1+E)^{-1}\) gives
\[
 \|X^E(v)\|\le e^2 C_*(1+E)^{Q_*}.                                \tag{5}
\]
Write \(X(f)\) for the smear by \(U_o(x)X^E U_o(-x)\), initially as compatible blocks. Strong operator integration is sufficient. Here are details ensuring it really acts on the smooth domain. Take \(Q_m=1_{[m,m+1)}(K)\) for integers \(m\ge0\). Lemma 5 (using only time and bounded corners) and the \(L^1\) estimate for adjacent bands give for any integer \(k\ge2\)
\[
 \|Q_m X(f) Q_n\|
 \le C_{v,k}(\|f\|_1+\|\partial_t^k f\|_1)
 (1+m+n)^{Q_*}(1+|m-n|)^{-k}.                                    \tag{6}
\]
For the filter proof on a chamber discretize just \(K\) on the cuts. Spatial translations are unitary and commute with its projections. For any target graph order \(a\), multiply by \((1+m)^a/(1+n)^{a+Q_*}\). Use \(1+m+n\le 2(1+n)(1+|m-n|)\). With \(k>a+Q_*+2\) the remaining discrete convolution kernel is summable, so the blocks define a continuous operator from graph order \(a+Q_*\) to \(a\). This works for Schwartz tests and gives joint continuity. It also gives formal adjoints by duality on finite blocks and density. In particular
\[
 \int f(x)U_o(x) B_s(v) U_o(-x)\,dx = E_s X_v(f) E_s               \tag{7}
\]
on the whole chamber, by the cut identities and heat smoothing. This constructs the operator. We still have to identify the field.

**C. Check the identification on actual words.** **CITED** `YM/EveryPhase/Pack.lean` (J, links, actors, cores), `YM/Next/BOUNDARY/Core.lean` (Attachment, traces, projections) and `YM/Fields/Spectrum.lean` (Action.Intervenes) give an isometry \(J\) **into** this chamber, intertwining the vacuum, translations and cuts. For any word of Schwartz-smeared fields on the Wightman vacuum its image is the norm limit of heatCup as \(t\downarrow0\), for any concretized bar on this chamber. No surjectivity is stated or used.

Here is the limit in the notation of (7). In `YM/Fields/Tall.lean` (interval, rip, trainB, shot, profile, logD, heatCup), successive heights are \(t,2t,\ldots,nt\). For \(0<t<1\) the bar radius is \(s=t/8\). The first translation has heat \(t-s\), all subsequent relative translations have heat \(t-2s\). Real translations telescope into conjugations of the individual bars since the vacuum is invariant. Fubini applies at positive \(t\) by the product of bounded bar norms and integrable tests. Thus, denoting the left side of (7) by \(B_s(f)\), the integral is exactly
\[
 E_{t-s} B_s(f_1) E_{t-2s}B_s(f_2)\cdots E_{t-2s}B_s(f_n)\Omega_o
 = E_t X_1(f_1) E_t X_2(f_2)\cdots E_t X_n(f_n)\Omega_o .
\]
For one slot use just the first factor, and for the empty word the vacuum. Heat fixes the vacuum and tends strongly to the identity in each graph norm as a contraction. By (6), moving from right to left in this **fixed** word proves convergence in every graph norm to the bare smeared product. Uniqueness of the Hilbert limit proves
\[
 J\phi_v(f)w=X_v(f)Jw
\]
for each Wightman domain vector \(w\), since prepending one smear is again a word. This argument uses the polynomial estimate before taking any boundary limit. It does not assume an energy bound for Wightman fields in order to identify it.

**D. Pass to \(\mathcal D\).** All word vectors are energy smooth by C and the intertwining of the time group. Their span is graph dense for every power. In detail, for a target \(\psi\in\mathcal D\) approximate \(\psi\) first by \(e^{-\delta H^2}\psi\) and approximate the input at fixed \(\delta>0\) in Hilbert norm by words. The Gaussian smooths into every graph norm. Its time Fourier integral on a word is approximable in any fixed graph norm by finite sums of real translates, themselves in the span. A diagonal sequence works for all orders. Compact tests suffice by (6) and Schwartz approximation in every factor of a fixed word. Thus \(X_v(f)J\mathcal D\) lies in the closed range of \(J\). The pullback acts continuously on \(\mathcal D\), agrees with the original operator on its domain, and products, adjoints and spacelike commutation extend by graph continuity. This proves (G). The compatible corners are exactly
\[
 \boxed{\ \phi_v^E=J^*X^E(v)J\big|_{P_E\mathcal H},\qquad
           N(E)\le e^2 C_*(1+E)^{Q_*}.\ }                         \tag{8}
\]
Indeed the smeared formula follows by compression, the translation intertwiner and B. The point operator between cuts is unique by a delta sequence. This proves the required part of (N) on the **full Wightman space**, for every character of this refinement with the same constants. Enlarging the finite list to the full tensor costs only a possibly larger ball.


### 4.4 Check the signs, the heat reading and both charges (PROVED)

* **Wick sign.** Time is last in Lean. In Y `VacuumReconstruction.lean`, wickAxis and minkowskiStress give \(-\zeta_a\zeta_b J_{ab}\), with \(\zeta_0=-i\) and spatial \(\zeta_j=1\). Thus \(p_j=iJ_{0j}\), Hermitian by PhaseSource.stressAdjoint. Its vacuum mean is zero by spatial rotations and vacuum invariance. This proves the centering in (N). Rotation covariance also makes all three \(\nu_j\) equal. W0, W2 and PhaseSource.translations supply (S) by §1.2 and the translation law for these fields.
* **Heat pairing.** Equation (7) preserves the range of \(J\) since \(E_s\) sends it into \(J\mathcal D\). Approximate the delta at zero there. Strong continuity of translations gives that the bounded \(B_s(v)\) also preserves the range, with pullback given by its cut matrices. For the Hermitian \(v=p_j\), \(\|B_{t/2}(v)\Omega_o\|^2=\int e^{-t\lambda}d\nu_j(\lambda)\). By concatenate, adjoints and `YM/Phase/Mixture.lean` (Chamber.seenOmega), the left side is the Euclidean pair with the two equal physical labels at separation \(t\). Its raw word is the same separated reading by `YM/OPE/Eye/Views.lean` (spectator, spectate_respects), Lift.at_project, and P `NativeSupport/HierarchyBridge.lean:82–97`. Thus
  \[
       S_i(t)=-\langle J_{0j}(te_0)J_{0j}(0)\rangle_i .
  \]
  The two \(i\)'s from the **multilinear** insertion give the minus sign. For any strictly ordered triple the same concatenation, with small equal buffers and blank slabs filling out the intervening gaps, gives the ordered heat product. Spatial offsets follow by Spread.perpendicular. No contact term is being evaluated.
* **Implementation.** Use Y `VacuumReconstruction.lean:65–88`, ContinuedStress.implements. Take the unit-integral real time test \(S^{-1}\alpha(\cdot/S)\) and the spatial test \(\chi(\cdot/S)\), with the open ball of radius \(3S\) and clearance proved in §1.2. For (Q1) take a spatial rotation curve with \(V_{ji}=1,V_{ij}=-1\), zero translation and label \(p_i\). The charge is \(B_{ij}^S\). Differentiating the tensor law gives \(p_j\) with this orientation. Differentiation in grade four is legitimate since the label embedding is injective, with both sides represented in that finite grade. The sum of derivative tests is \(-\operatorname{div}((Vx)h)=0\). For (Q2) take the constant identity curve and a spatial basis translation. The label derivative is zero and the test derivative is \(-\partial_j m\), the derivative of \(m(\cdot-se_j)\). Take a common compact set for a finite product and then \(S\) large enough. Use the Leibniz rule on the word domain, then (6) and graph density. This supplies the derivative on \(\mathcal D\) too. A flip in the spatial spectral coordinate changes the generator sign convention only.

These arguments fill the gap between the Euclidean statement of Almanac.copy and the use of the word “corner” in VT. In particular the unitary intertwiner assumption can be weakened to the actual isometric embedding. There is no step taking an operator norm of an arbitrary Wightman field merely from the size of its two-point function.


## 5. How much of (N) is needed?

### 5.1 A weaker sufficient hypothesis (PROVED)

**In the usual distributional interpretation of (G), a separate polynomial (N) is redundant.** More precisely, assume (S), covariance, and that each compact smear of \(p_j\) acts continuously \(\mathcal D\to\mathcal H\). Assume scalar matrix elements are distributions on a graph-dense core in both slots. For VT keep the remaining locality, domain, cyclicity and charge laws. Center the fields as in (N), or use rotation covariance to obtain zero means. Then the compatible polynomial corners follow. No point evaluation is postulated.

Fix a compact test neighborhood \(K_0\) with interior containing zero. For \(\xi,\eta\in\mathcal D\) approximate both by core sequences in all graph norms. For each fixed test the scalar matrix elements converge by the assumed continuity. Uniform boundedness on the Fréchet test space with support in \(K_0\) makes their limit continuous in the test. For fixed \(\xi\), the map \(f\mapsto p_j(f)\xi\) into Hilbert space now has closed graph by testing limits against a dense set. Thus it is continuous. Separate continuity of the bilinear map on the two Fréchet spaces gives joint continuity. Explicitly the closed sets of \(\xi\) with \(\|p_j(f)\xi\|\le n\max_{|\alpha|\le n}\|\partial^\alpha f\|_\infty\) for every such \(f\) cover \(\mathcal D\). Baire, subtraction and scaling give
\[
 \|p_j(f)\xi\|\le C\,\|(1+H)^b\xi\|\max_{|\alpha|\le m}\|\partial^\alpha f\|_\infty.       \tag{9}
\]

On \(P_E\mathcal H\) let \(T(f)=P_Ep_j(f)P_E\) and let \(M_f\) on bounded operators be averaging conjugation by \(U(x)\) with weight \(f(x)\). Choose a nonnegative smooth probability bump \(\rho\) in \(|t|+|\mathbf x|<1\), and \(h(x)=a^{-4}\rho(x/a)\), \(a=c/(1+E)\), \(c\le1/8\) small enough for \(K_0\). Then \(\|M_h-I\|\le2Ea\le1/4\). In particular the inverse has norm at most \(4/3\). Covariance and convolution give
\[
 M_h T(f)=T(h*f)=M_f T(h).
\]
The equalities hold in operator norm by (9) on a sufficiently large compact for the convolution. All \(M\)'s commute. Hence \(p_j^E=M_h^{-1}T(h)\) satisfies the exact formula of (N), with norm bounded by \(C'(1+E)^{b+4+m}\). A delta sequence gives uniqueness, hence compatibility across different \(E\) even though \(h\) depends on \(E\). Taking a maximum handles the three fields. In fact a joint estimate just for the **compressed** smears with a fixed power of \(1+E\) in (9) works equally well. This distinguishes an actual regularity input from the choice of an unsmeared notation.

### 5.2 The exponent and prefactor can be improved (PROVED)

Suppose only that there is some finite polynomial order in each phase, possibly unknown and different. The public Maxwell limit gives
\[
 S_i(t)\le C_{\rm vac}(1+t^{-8}) \quad(t>0)
\]
uniformly on the character space of the fixed hierarchy. **CITED** Y `ShortDistance.lean` (MixedMomentBound, MaxwellLimit.mixed) with both slots marked, \(n=2,j=0\), at a fixed unit time pair gives a bound for all sufficiently small \(t\) simultaneously. Use monotonicity at one such \(t\) for larger distances. The sign and identification were checked in §4.4. Consequently \(W_i(E)\le C_w(1+E)^4\) uniformly by \(W_i(E)^2\le eS_i(1/E)\).

Run Lemma 6 with any \(L_i>\max(4,d_i)\) at \(R=1/(1+E)\). Since \(1+u\le(1+E)(1+Ru)\),
\[
 N_i(E)\le 2^{L_i} C_{L_i} C_w(1+E)^4.
\]
This **first** use makes the order four in each phase. Run Lemma 6 again, now at \(L=5\), with the same \(R\), obtaining
\[
                  N_i(E)\le 32 C_5 C_w(1+E)^4                     \tag{10}
\]
simultaneously. The intermediate constants have disappeared. In particular every integer \(L\ge5\) is available in this application. This is an analytic improvement on (8), not a new assertion about the stored value of \(Q_*\). It also shows that the common constants required in 2736-check A4 need not be an additional premise if one has individual finite orders, (G) and the common vacuum bound. A first invocation of Lemma 6 with **infinite** \(D_N\) would be circular.

### 5.3 The precise public-only limit

**FAILED as a deduction by the cited public bounds alone.** W1.temper​ed controls a smear on each vector of the word domain. It need not give a finite graph order independent of the word by any argument above. Graph density alone does not extend an unbounded map continuously. PhaseSource.sliceGrowth has the quantifiers \(\forall n,v\ \exists m,K\), with \(v\) the **entire list**. Y `PhysicalOPE/PowerTrees.lean` fixes the tree and spectators before the small-radius threshold. Y `Phases.lean` (ObservablePhases.Law.trains) takes a **large separation** limit at fixed word count. The norm argument in §4.2 uses arbitrarily many repetitions at fixed separation. The matching estimates in Y `PerturbativeMatching/{Correlations,OperatorProducts}.lean` also fix arity. The native condition in `PerturbativeMatching/NativeLattice.lean` gives Family.Makes (`YM/Source/Construction.lean:44–59`), while the copy bound used in Seats additionally takes CellHyp.

For the isolated error of inferring an operator bound from finite moments, multiplication by \(x\) on the polynomial domain of a standard Gaussian has every vacuum moment finite with \(\Omega=1\), yet \(\|x^{n+1}\|/\|x^n\|=\sqrt{2n+1}\) by integration by parts. For \(H=0\) heat changes nothing. This is a counterexample to that inference only, **not** a model of the public axioms. I have no non-implication theorem for the full public package. A derivation from it in isolation is unnecessary for this run. If an implementation discards all internal data, the first missing regularity estimate for this method is (9) on the energy domain or an equivalent bound. Lines 351–353 of VT should cite the link on words, not just density and a slab norm.


## 6. Return to the attacks

### 6.1 The angles in [2730, §§2–3.3](drafts/push/2730.md#L39) — holds (PROVED)

Use the notation of that draft only in this subsection. In particular \(Z\) is the transverse \(X\)-pair, \(B=-G_{01,01}\), and \(W\) is the Ward combination, distinct from the spectral norm \(W(E)\) of VT. The derivative is \(d=-r\partial_r\). Y `StressTensor.lean` (StressWardLaws) supplies tensor rotation, symmetry and divergence in every phase and in the unselected data. The centered phase-wise convention for diagonal entries is important.

**Which reading?** Rotating the bisector to the time axis sends \(X=J_{11}-J_{22}\) to \(\pm2J_{01}\), so \(V=4B=4S\). The other two rotations give \(P=A-2C+D,\ Z=4F\) in the notation of 2730. The mean of \(X\) vanishes separately in every phase. Thus the mixture of the actual \(X\) pairs gives the required mean without an extra vacuum term. The stress two-point measures are positive Gram matrices after the Wick factors. Conservation gives \(A\le3B\) for energy weights, by \(|\mathbf p|\le E\).

**The precise telescope.** At \(re_0\) the transverse derivative \(r\partial_k\) acts on each slot index by \(0\mapsto-k,\ k\mapsto0\) (time), other indices to zero. This follows by differentiating rotation covariance. For \(A,C,B\) the transverse sums from the respective divergence equations give
\[
 dA=3A-3C+6B,\qquad dC=3C-3D+4F-2B,\qquad
 dB=4B+D+2F-C .
\]
For instance in the \(C\) equation \(k=1\) gives \(C-D-2B\), and the other two give \(C-D+2F\) each, by the spatial traceless decomposition \(G_{22,11}=D-2F\). In the \(B\) equation the signed contributions are \(2B+D-C,B+F,B+F\). Each term for \(A\) is \(A-C+2B\). Thus \(C=A+2B-dA/3\), \(10F=3dB+dC-10B\). Substitution gives
\[
 U=P+Z-2V=(d-8)(2B-dA/15),\qquad
 15W=30B-dA=24B-4A+L,\qquad L=A+3C.
\]
This verifies the part of (8) used in (10) directly. The starting amplitude (9) is not needed for the implication.

**Independent positivity check, including null support.** One only needs a single trace contraction. On the punctured forward cone use the positive matrix measure of \(T_{ab}\Omega\), centered and Wick rotated to Minkowski signature. It exists locally by the cut construction, or by Fourier transformation of the translated positive pair. Translation covariance gives the joint spectral measure, tensor covariance gives Lorentz congruence, and conservation gives transversality. For instance smear at both ends, divide by the Fourier factors wherever nonzero and exhaust compact regions. This recovers exactly the cut measures since smearing the vacuum multiplies the point vectors by the translation Fourier transform. Centering and uniqueness remove the origin.

Here are details on little groups so that no pointwise covariance of an arbitrarily chosen density is assumed. Take the ordinary matrix trace as control measure \(\mu\), and the positive density \(M(p)\) of unit matrix trace. For each fixed Lorentz transformation \(g\), covariance and the change of the control measure give \(M(gp)=D(g)M(p)D(g)^*/\operatorname{tr}(D(g)M(p)D(g)^*)\) almost everywhere, with \(D\) the tensor representation. By Fubini for almost every \(p\) this holds for Haar-almost all \(g\). For each stabilizer element \(h\) of this \(p\), choose \(g\) good at both \(g,gh\) using right quasi-invariance of Haar measure. Cancellation shows \(D(h)M(p)D(h)^*\) is proportional to \(M(p)\). The factor is one for compact rotations by bounded powers in both directions, and for unipotent null rotations because congruence then has only eigenvalue one.

Write \(s=p^2,\ q=|\mathbf p|^2\), \(a=\|T_{00}\|_p^2,\ b=\sum_j\|T_{0j}\|_p^2/3,\ \ell=\langle T_{00},\Theta\rangle_p\), \(\theta=\|\Theta\|_p^2\) for \(\Theta=\operatorname{tr}_\eta T\), in the positive Gram density. The Wick signs make the Laplace reading of \(\ell\) precisely \(L\). For \(s>0\) the cross tensor with \(\Theta\) at rest is spatial by conservation, is a scalar multiple of the spatial identity by rotations, and has metric trace \(\theta\). Transforming back gives \(\ell=-q\theta/(3s)\). For \(s=0\) the same cross tensor is transverse and invariant under null rotations. In a transverse basis \(p,e_1,e_2\) these send \(e_j\) to \(e_j+c_jp\). Comparing the coefficients of \(pe_j\) in a fixed symmetric tensor kills all \(e_i e_j\) coefficients, then comparing \(pp\) kills the mixed terms. The trace of the remaining multiple of \(pp\) is zero. Thus \(\theta=0\) and by positivity \(\ell=0\).

For \(sq>0\), \(\ell^2\le a\theta\) gives \(-\ell\le3sa/q\). Conservation gives \((s+q)a\le3qb\). Therefore
\[
 0\le-\ell\le9b-3a,\qquad 0\le a\le3b .
\]
At rest \(a=b=\ell=0\) and on the null cone use the preceding calculation. It follows that
\[
 12b\le 15b-a\le24b-4a+\ell\le24b .
\]
For weights in energy, spatial rotations identify the reading of \(b\) with \(B\). Hence \(V/5\le W\le2V/5\) **as measures**, and \(W\) decreases. This avoids importing the October shell expansion or assuming discreteness of masses. It also prevents a sign error from Wick rotating the second trace slot.


**Tail implication, lines 164–179.** Put \(w(r)=r^8 W(r)\), \(Y[R]=\int_R^{2R}r^8Y(r)d\log r\). Then \(10U=I+3M\), and (10) **of 2730** on late doublings gives
\[
 w(R)-w(2R)=U[R]\ge(\delta/10)V[R].
\]
The weak sign \(M[R]\ge0\) suffices. With \(M[R]\ge-\delta V[R]/6\) replace \(1/10\) by \(1/20\). Bounded cumulative debt in the summed inequality is harmless for finiteness. Telescope using \(w\ge0\). Then \(\int^\infty r^8V(r)d\log r<\infty\). Since \(V\) decreases, \(\int_{r/2}^r t^8V(t)d\log t\ge r^8 V(r)(1-2^{-8})/8\). Hence \(r^8S(r)\to0\) and Corollary 3 gives the full gap. A positive edge for the pair at line 89 also suffices by exponential decay. VT alone here makes no claim to the sharp numerical comparison of that edge with the physical gap.

**Converse in one phase.** By spatial rotations \(P\ge Z/3\) since the spatial traceless part of \(J_{00}-J_{11}\) contributes \(4F/3\). The same derivatives give \(d(B+A/3)=P+Z/2+6B\). In a gapped phase with gap at least \(m\), this is at least \(rm(B+A/3)\ge rm B\) by positivity. Thus \(10P/V\ge(4P+2Z)/V\ge rm-6\) where \(V>0\), which suffices for both strict tail tests. This proof does not need the limiting edge formula. If \(V\) were zero at some positive distance the whole momentum vacuum measure would vanish. Lemma 6 then gives \(N=0\) and (Q2) plus clustering leave only the vacuum, excluded here by the trace test.

**Mixture.** The same telescope works on integrated readings by linearity. Tonelli applied to \(V\ge0\) gives finiteness separately almost everywhere, hence a gap there. Diagonal quantities in \(W\) must be phase centered before averaging. Equivalently use just the zero-mean \(X\) to access \(U,V\) and the average of the primitive \(w\) on the right. There is no transfer of the two individual signs to individual phases.

### 6.2 One-distance use in [2736-check, A4](drafts/push/2736-check.md#L109) — holds, with a stronger conclusion (PROVED)

Corollary 2 is not necessary for the main implication of 2730 or 2740. It enters the quantitative extension in 2736-check. Work with the exact eventual mixture inequality, \(M[R]\ge0\). The estimate \(V\ge5W/2\) and monotonicity of \(W\) give
\[
 V[R]\ge\frac5{16}(1-2^{-8})w(2R),\qquad
 w(2R)\le\frac{w(R)}{1+255\delta/8192}.
\]
Consequently \(\bar S(t)=O(t^{-8-\epsilon})\) with \(\epsilon=\log_2(1+255\delta/8192)\). Between dyadic endpoints use \(V\le5W\) and the left endpoint for \(W\), losing at most a constant. For fixed \(L\), Corollary 2 and Markov at \(t_0\) bound the failure probability by \(O(t_0^{-\epsilon+32/(L-4)})\). With \(g=c't_0^{-L/(L-4)}\) the exponent in \(g\) is \((\epsilon-32/(L-4))(L-4)/L\). Choose \(L\) first and then \(g\) small. This proves the claim for any smaller positive exponent, with a constant allowed to depend on it.

**Endpoint improvement.** Choose one integer \(L\) with \(2L-8>\epsilon\) and \(L>4\) using (10) of this audit. In (1) integrate the early bounded interval with weight \(R^{-\beta}\), then integrate \(O(t^{\beta-\epsilon})\) against \(d\log t\) up to \(R\), also with prefactor \(R^{-\beta}\). Thus \(\overline F_L(R)=O(R^{-\epsilon})\). Equation (3) proves
\[
             \boxed{\Pr\{\Delta_i<g\}=O(g^\epsilon).}              \tag{11}
\]
There is no loss in the exponent. This quantitative conclusion uses the geometric contraction, not just finite integrated debt.

**Measurability.** For fixed \(g\) the event in (11) is open. It is the union, over words \(w\) and smooth functions \(f\) compactly supported in \((0,g)\), of \(\|f(H_i)w_i\|^2>0\). This detects all spectrum there by cyclicity and spectral calculus. Each test is continuous in \(i\) by Phases.characterContinuity in Y `VacuumReconstruction.lean`. Indeed insert the inverse Fourier transform of \(|f|^2\) as a common time translation of the right word against the reversed adjoint left word. This produces a single joint Schwartz test, since the translated test seminorms grow polynomially and the weight decreases rapidly. Adjoint labels are common. The identity with the integrated matrix element follows by continuity of the fixed phase's joint distribution. Arbitrary unions of open sets are open. This also makes the gapless set measurable.

### 6.3 The split in [2740, §§2 and 4](drafts/push/2740.md#L37) — holds (PROVED)

Here \(Z(R)=R^8 S(2R)\) and \(A,B\) are fluxes. To check the input \(A+B=Z\), use the Euclidean rotation in the 12 plane with \(V_{21}=1\) and \(V_{12}=-1\). The window encloses the first insertion only. By Y StressWardLaws.rotation, the outward flux is the pair of two \(J_{02}\)'s, hence **minus** the positive heat reading. Smooth the indicator in a collar disjoint from both endpoints. The limit of minus its derivative is outward normal area measure by integration by parts, and all tested functions are smooth there. With radii scaled by \(R\), the rotation length and area contribute \(R^4\).

For a temporal or radial row with column \(b\), the spatial tensor on the sphere with endpoint indices \(i,j\), modulo terms along \(v_b\), has the form \(a v_i\delta_{bj}+b'v_j\delta_{bi}\). At \(v=e_1\) this follows from invariance under the transverse orthogonal group, then rotate. Contract with \(Vv\) at \(i=1,j=2\). The integral is \(4\pi(a-b')/3\), since the two squared direction cosines have equal integral and sum with the third to \(4\pi\). The difference is precisely the antisymmetrization used in \(D_0,D_1\). The radius factor with the area is \(u^3\). Reversing the flux to get the **positive** \(Z\) gives a minus on the annulus, a plus on the past cap, and minuses on the future cap and both sides as in (1) of 2740. This is valid in a character and directly on the unselected separated table.

Write \([\,\cdot\,]_T\) for the mean over \(1\le R\le T\) with \(d\log R/\log T\). At each \(T\)
\[
 [A-4Z/15]_T+[B-3Z/5]_T=(2/15)[Z]_T.
\]
Choose \(T_k\to\infty\) with the first term at most \(1/k\) and far enough for the second to be at most \(1/k\), by the liminf and limsup respectively. Nonnegativity of the total gives \([Z]_{T_k}\to0\). Two unrelated liminfs would fail even for abstract \(Z=1\), with \(A\) alternating between 0 and 1 on log intervals each dominating the total previous length, and \(B=1-A\).

The exact change of variables is
\[
 [Z]_T=\frac{2^{-8}}{\log T}\int_2^{2T}t^8 S(t)\,d\log t .
\]
Corollary 6 contradicts this vanishing subsequence in every gapless phase where it is asserted. For the mixture use Fatou on the **nonnegative total** along a common minimizing sequence. Indeed with the common \(L\) one gets the quantitative version
\[
 \Pr\{\Delta_i=0\}\le
 \frac{2^8}{\beta q_L}\liminf_{T\to\infty}[\bar Z]_T.             \tag{12}
\]
No Fatou inequality for the signed pieces is needed. With a single gapped phase the claimed converse for its two readings also works. Each fixed scaled triple of separated points admits a projection direction giving distinct ordered times, and compactness of the four integration ranges gives a finite cover and both gaps at least \(cR\), \(c>0\). Center the tensor before rotation. The initial off-diagonal insertions already have mean zero. In the ordered heat product (§4.4) the end vectors are orthogonal to the vacuum. Reserve half of each intervening heat factor for exponential suppression and use (8) on unit bands for the rest, a polynomial times \(e^{-c(j+k)/2}\) for \(R\ge1\). The remaining fixed powers of \(R\) do not prevent decay. A phase integral with no common gap requires separate control for such a converse.


### 6.4 Which vacuum can be used?

**PROVED.** There is a useful upgrade of the phase statement. In this run the gapped characters form an **open** set with a locally uniform gap. In fact for any fixed integer \(L\ge5\) this set is
\[
 \bigcup_{n=1}^{\infty}\{i:F_{L,i}(n)<q_L\}.                       \tag{13}
\]
Here \(Z(t)=t^8S_i(t)\) in \(F_{L,i}\), reverting to §3 notation. Each function is continuous by Reconstructed.characterContinuity for separated pairs and dominated convergence using the uniform bound in §5.2. A strict test gives the stated gap by (1). Conversely in a gapped phase \(F_{L,i}(n)\to0\) by the exponential bound and the integrability at zero. Full support implies that one success already gives a nonempty open set of positive measure with a common lower bound. If almost all phases pass, the set is open dense, and for any prescribed loss of positive probability a **finite** subunion covers the rest, with a common positive gap there. If every phase passes, compactness gives a common gap everywhere.

**FAILED inference.** Almost sure success alone need not reach the preselected point. For the underlying topological argument take \(\Delta_x=x\) on \([0,1]\) with Lebesgue measure and select 0. The low-gap events are open, the gapped set is open with local lower bounds, and the gapless singleton has zero weight. This illustrates the quantifier error only. In particular, no Yang–Mills example of inequivalent gaps is asserted.

**PROVED, nontriviality in the phases reached.** One should check the selected-vacuum qualifier on the trace test too. Write \(\Theta\) for the trace centered with the **selected** one-point value. Apply Y `ShortDistance.lean:43,98–104` (MaxwellLimit.fixedFields.phaseBound), `FieldMeasurements.lean:19–23` and `CorrelationHierarchy.lean:148–197` with two copies of that fixed grade-four field, the compact singleton timePair(1), and \(\delta=1/2\). For all small \(r>0\), uniformly in \(i\),
\[
 r^8\,|\langle\Theta\Theta\rangle_i(r)-\mathrm{traceTwo}(r)|
 \le 2\sqrt r .
\]
Centering again at \(i\) subtracts the square of a bounded constant from its pair by translation invariance, TableLaws.multilinear and unit, and compactness with Reconstructed.characterContinuity at one point. Thus TraceTest.shortDistance and amplitudePositive give, for each character and uniformly,
\[
 \lim_{r\downarrow0}r^8\log^2(1/r)
      \langle\Theta\Theta\rangle_{i,\mathrm{connected}}(r)
      =3\dim(\mathfrak g)/\pi^4>0.                                \tag{14}
\]
In particular the reconstructed vacuum is not the whole space. The centered Hermitian trace produces nonvacuum spectrum, necessarily at some finite energy by the spectral theorem. This excludes a vacuous infinite threshold.

For completeness the finite free profiles in that same definition cannot give (14) in any of these phases. Compare [AS.1](record/ym4d-fresh-attack-b-astra63/build.md#L4050). In one Mode, spherical integration using homogeneity of degree \(\ell\), followed by \(E=\sqrt{m^2+|p|^2}\), gives a constant times
\[
 \int_m^\infty (E^2-m^2)^{(\ell+1)/2} E^j e^{-rE}\,dE .
\]
The part up to any fixed \(B>m\) is analytic at zero. Above \(B\) expand the binomial in \(m^2/E^2\) far enough that the remainder has moments through any requested order \(k\), giving a Taylor expansion through \(k\) with \(o(r^k)\) error by dominated convergence. Each retained power is integral. For \(I_a=\int_B^\infty E^a e^{-rE}dE\) start at \(I_0=e^{-rB}/r\), differentiate for positive powers and integrate using \(I_a'=-I_{a+1}\) for negative powers. This gives only integral powers of \(r\) and nonnegative powers of \(\log r\), with a finite lowest power. Finite products and sums retain such expansions to arbitrary finite order by first compensating for the finite pole orders of the other factors. Through order zero, either a first surviving power \(\le-8\) makes the scaled magnitude diverge, or the scaled limit is zero. This proves the profile exclusion even after recentering.

**CITED, scope of selection.** Y `VacuumReconstruction.lean:139–149` gives the theory, source and continued stress for each character. The fixed-field bounds used here and the phase-indexed tests in Y `PerturbativeMatching/Correlations.lean` and `PerturbativeMatching/OperatorProducts.lean` are read at that same character. The proof of (14) handles a condition stated only for the selected trace. It does not make two different Lean witnesses definitionally equal or amount to a new verification of the entire construction.

### 6.5 What estimates would now suffice? (PROVED)

* In 2730, suppose the telescoped lower bound up to \(2^nR_0\) is \(c\sum_{k<n}V[2^kR_0]-D_n\), \(c>0\). Even \(D_{n_j}=o(n_j)\) on a subsequence suffices. Since the left side is at most \(w(R_0)\), the nonnegative logarithmic mean of \(r^8 V(r)\) tends to zero there. Use \(V=4S\), (2) and Fatou. This proves a gap in the phase tested or almost surely for the averaged inequality. Finiteness of the entire tail integral need not follow from this weaker premise.
* In 2740, a positive measure of gapped phases already follows if
\[
 \liminf_{T\to\infty}\big( [\bar A-4\bar Z/15]_T+
                              [\bar B-3\bar Z/5]_T\big)
       < \tfrac{2}{15}\,2^{-8}\beta q_L .
\]
This is just (12) and the exact sum, with the normalization of §6.3. One phase needs the same inequality without bars. The separately proposed zero upper bounds are much easier to state. Neither estimate has been established for the interacting infrared regime.


## 7. What closes here

**PROVED, scope of the numerical remark after VT.** Corollary 5 gives the stated half-measure conclusion for the crux at lines 359–362 with common constants. **FAILED as a deduction** is treating a tiny sufficient threshold as a lower bound on the earliest distance of success, in the discussion immediately following. Substituting \(S(1)e^{-m(t-1)}\) for \(S(t)\) gives an upper bound on the waiting time in one gapped phase once that majorant passes. Reversing that implication needs a lower estimate. A lowest energy alone does not fix its vacuum overlap. I did not recompute the referee's numerical constants. None enter the verdict.

**CITED and checked for identity.** The [input list](work/sources.sha256) pins the theorem, the earlier AQ file, three drafts, the supplied November manifest and 68 release sources. The [source check](work/pin_sources.py) found [68 of 68 matches](work/source-check.log). This checks file identity only. The review concerns the VT argument and its stated applications. It does not certify the separate lattice estimates, perturbative signs or other approaches in the record.

**Formal status.** [VTRelease.lean](work/VTRelease.lean) is an extraction draft for the slab inequality on the named matching run. [VTScalars.lean](work/VTScalars.lean) contains scalar steps for the recurrence and both reductions. Lean was unavailable. Neither file was run or kernel checked. The analytic bridge, VT and the phase consequences are written proofs under the named inputs. I have no proof from the public comparator signatures in isolation and no countermodel to that whole package. The stronger data of this particular run suffice for the audit. No record or release files were changed.

**ARGUED, decision.** Close this audit. The remaining obstacle for the attacks is a large-distance Yang–Mills estimate. Rechecking the abstract implication would leave that same obstacle. A concrete target for one fixed refinement is \(\overline F_5(R)<q_5\) at some \(R\). By (3) this alone gives a positive fraction with gap at least \(1/(2R)\), and (14) ensures nontriviality there. The two separate signed estimates in 2740 offer a different way to reach existence without resolving that very small threshold numerically.

RESULT: PROVED on paper — VT and Corollaries 1–6 hold with the two local qualifications in Lemma 3. The November matching construction supplies (N) in every character of a fixed refinement via its internal slab bounds. FAILED — the bare existential does not identify those witnesses, and almost-sure success alone does not select a prescribed null phase. The first unproved step for the attacks is the interacting infrared bound that triggers a test. No Yang–Mills gap or new kernel check is claimed.

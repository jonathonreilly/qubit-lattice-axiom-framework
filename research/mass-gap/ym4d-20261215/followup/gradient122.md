# GW122. An exact low-gradient representative for every buffered Wilson vector

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working proof, same-lineage adversarial reading, no independent verification. The uniform upper on the static variance is open.

## 1. Square of the available buffer

Take the ordinary four-dimensional isotropic Wilson SU(2) Gibbs law as in [MB122 §§2–3](match122.md), with Haar probability, weight $\exp[-\beta\sum_p(1-\operatorname{ReTr}U_p/2)]$, translation and reflection symmetry and reflection positivity in the chosen direction. The finite-spatial stationary cylinder is allowed. Its transfer includes both magnetic halves and all time links, with the actual Perron division. Write $[h]$ for the reflected vector of a future gauge-invariant cylinder and
$$
 \mathcal D(h)=E\sum_e|\nabla_e h|^2
$$
for the **raw four-dimensional** link energy on unit quaternion spheres. There is no volume divisor. Use $K$ for the auxiliary redraw of MB122 (5b), distinct from physical translation. If $h$ is in raw second norm, and $t$ successive touching-face enlargements stay in the future disjoint from their reflected image, there exists a representative $h_t$ on that enlargement with
$$
 [h_t]=[h],\quad E h_t=E h,\quad
 \|h_t\|_2\le\|h\|_2,\qquad
 \boxed{\ \mathcal D(h_t)\le C_0(1+\beta)t^{-2}\operatorname{Var}(h)\ }.       \tag{1}
$$
Here $t\ge1$ is an integer and $C_0$ is absolute. A bounded input gives a bounded output at fixed cutoff, with no claim of a uniform supremum. The inverse square improves the inverse first power from simply averaging consecutive redraws.

Indeed $K$ is the composition of conditional expectation onto the auxiliaries with its adjoint. It is a positive self-adjoint Markov contraction in the original law. For a bounded real function $f$,
$$
 |\nabla Kf|^2\le C_0(1+\beta)\big[K(f^2)-(Kf)^2\big].              \tag{2}
$$
Differentiate the expectation of $E[f(U')\mid\mathcal A]$ in the auxiliary law at the original $U$. This integrand has no further dependence on $U$. For any unit tangent direction on the entire product, the derivative of the log auxiliary density is centered with second moment at most $C_0(1+\beta)$. For each Gaussian conditional it pairs the standard innovation with the mean derivative **holding earlier auxiliaries fixed**. Cross terms vanish by conditional centering. With $v$ the tangent and $\kappa=\beta/4$, the squared derivative of the $Q$ mean on one corner is at most $4\kappa\sum_{e\in p}|v_e|^2$. The two-step $R$ mean costs at most $2\kappa|v_u|^2+2|Q|^2|v_v|^2$, with $E[|Q|^2\mid U]\le4+4\kappa$. Sum by bounded incidence. Differentiation uses only finitely many conditional normal densities, with integrable polynomial times Gaussian bounds locally in $U$ by completing squares or iterated differentiation. Cauchy with the centered integrand and conditional Jensen prove (2) in every unit direction before taking the supremum. Summing coordinatewise variance bounds instead would lose dimension.

Integrate (2). The right side becomes $C_0(1+\beta)\langle f,(1-K^2)f\rangle$. Let $U_{t-1}$ denote the Chebyshev polynomial of the second kind and put
$$
 B_t=K U_{t-1}(K)/t,\qquad h_t=B_t h.
$$
On $x=\cos\theta\in[0,1]$ we have $U_{t-1}(x)=\sin(t\theta)/\sin\theta$, absolute value at most $t$, value $t$ at one and $(1-x^2)U_{t-1}(x)^2\le1$. These follow by summing a geometric progression. Apply the integrated inequality to $U_{t-1}(K)(h-Eh)/t$. The spectral theorem gives (1). Each power through $t$ enlarges the support by at most that many layers and preserves the reflected vector by MB122 (5b) at each application. The coefficients sum to one. Truncation in raw second norm gives the general assertion, using reflected contraction and closure of the gradient on the fixed enlarged support. Its marginal density is bounded above and below at fixed cutoff by local action comparison with Haar. Real and imaginary parts suffice.

## 2. A discriminating alternative to both heat estimates

Take spacing $1/m$, a specified sequence of couplings and stationary volume-first laws at each coupling as in §1. Use a common matched refinement of all fixed-window Grams of bounded gauge-invariant local families with positive physical buffers, constants and products, with the positive strongly continuous reflected time semigroup. These are hypotheses. Consider the following **open** estimate on each fixed physical box of side $R$, for every bounded local real gauge-invariant $g$ on it:
$$
 \operatorname{Var}(g)\le A\,\frac{m^2}{1+\beta_m}\mathcal D(g)
                   +\epsilon_m(R)\|g\|_\infty^2,\qquad
 \epsilon_m(R)\to0.                                               \tag{3}
$$
The coefficient $A>0$ must be common to **all** finite $R$. Convergence of the defect needs no rate and need not be uniform in $R$. Only smooth tests are necessary by approximation on the finite product, with gauge averaging. On these hypotheses there is a simple vacuum and the lower spectral edge on the entire centered completion is at least
$$
                 \frac{\log2}{2\sqrt{C_0 A}}.                     \tag{4}
$$
No identification of the time-zero Hilbert space with a whole slice of an arbitrary Gibbs state is required.

Take a bounded centered family $h$, $t=\lceil 2\sqrt{C_0 A}\,m\rceil$, and first fix any integer $k\ge1$. Translate $h$ into the future by $kt$ steps, retaining its original buffer. Starting there, repeat $k$ times the following operation on the current centered $f$. Form $w=B_t f$, then clip it to $[-M,M]$ and center to obtain the next $f$, with fixed $M\ge1$. Its raw variance is at most
$$
               \tfrac14\|f_{\rm previous}\|_2^2+\epsilon_m(R)M^2
$$
by (1), (3) and the gradient contraction of clipping. Centering is after applying (3). Raw second norms never increase. The error in raw first norm between $w$ and its centered clipping is at most $2\|h\|_2^2/M$. At each stage pair against the reflection of the **original translated bounded** $h$. The linear step preserves that pairing exactly, since all intermediate enlargements remain in the future. Each clip costs at most $2\|h\|_\infty\|h\|_2^2/M$. Thus at fixed $k,M$, the final pair is bounded by raw Cauchy, and all tests fit in a fixed $R=R(k,h,A)$ in physical units. Pass to the matched limit and then $M\to\infty$. For the vector $u=[h]$ this gives
$$
 \|e^{-2k\sqrt{C_0 A}H}u\|^2
       \le 2^{-k}\limsup_m\|h\|_2^2 .
$$
In fact pair instead with the reflection of **the final clipped function**, whose supremum is at most $2M$. To gain a second factor without a clipping error, use different clipping thresholds. Run the same $k$ steps on each side, first with threshold $M$, then on the second side with threshold $M^2$. The first side pays the previous error against $h$. The second side pays at most $4k\|h\|_2^2/M$ against the first clipped output. Now raw Cauchy gives the square bound with $4^{-k}$ in place of $2^{-k}$. Each replacement uses reflected equality before clipping. This avoids imposing an exponentially accurate defect on a polynomial with large coefficients.

Send $k\to\infty$ **after** refinement. Any positive spectral weight below (4), including zero, contradicts this bound irrespective of its size. Use bounded real and imaginary parts and density in the centered completion. For every survivor $v=e^{-wH}u\ne0$, $w\ge0$, the norm ratio $\|e^{-\tau H}v\|/\|v\|$ is therefore at most $e^{-\tau(\log2)/(2\sqrt{C_0 A})}$ for every $\tau>0$. Nontriviality and total interacting identification are separate inputs.

There is also an exact **finite cylinder** implication. Suppose (3) has no defect on the stationary cylinder for the time tube of $2t+1$ layers about a slice, with no spatial support restriction. Translate any centered invariant row function $f$ by $t+1$ from the reflection slice. In the stationary Markov realization its reflected norm is $\|R_{\rm phys}^{t+1} f\|_2$ by conditional independence across the reflection slice. By (1) and (3) this is at most $\|f\|_2/2$. Thus every positive nonconstant transfer level has $-m\log r\ge m\log 2/(t+1)$, without any assumption about its overlap. The argument works on the neutral subspace using center-invariant tests and the ordinary cylinder, since the redraw is equivariant under flat center signs. This exact test is stronger than the local defective test in important respects.

## 3. What can already be forced

A bounded moving reading puts a **lower** cost on (3) at the very scale now required. Suppose centered $|h|\le1$ in a fixed physical box has $E[(\theta h)h]\ge c>0$, and permits $t\ge c' m$ enlargements. Clip $B_t h$ at $M=2/c$. Its pairing with $\theta h$ is still at least $c/2$ by the first moment estimate before centering. Its variance is therefore at least $c^2/4$, while (1) bounds its energy by $C_0(1+\beta)/t^2$. Hence any variance coefficient with a vanishing bounded-test defect is at least $c^2t^2/[8C_0(1+\beta)]$ eventually. The same conclusion applies after splitting a positive two-delay difference into its reflected pairs and translating by half the chosen even delay, with fixed rescaling for centering. This identifies the order of the smallest possible coefficient on a moving branch, without postulating motion.

For an independent control use the four-dimensional Gaussian lattice field of precision $(1+\beta_m)(-\Delta+(\mu/m)^2)$, with the positive discrete Laplacian denoted $-\Delta$. For fixed $\mu>0$ the Gaussian variance estimate gives (3) with $A=\mu^{-2}$ by diagonalization and the one-dimensional Hermite expansion (each nonconstant Hermite coefficient in the variance is multiplied by its degree in the gradient energy). For $\mu=0$ in infinite volume take the normalized constant vector $a$ on a cube of side $\lfloor Rm\rfloor$. Then $\sigma^2=\operatorname{Var}\langle a,\phi\rangle\ge c(Rm)^2/(1+\beta_m)$ by integrating the reciprocal symbol on $|p|\le c/(Rm)$, where the squared Fourier sum is at least $c(Rm)^4$. The bounded test $\sin(\langle a,\phi\rangle/\sigma)$ has variance $(1-e^{-2})/2$ and energy at most $\sigma^{-2}$. Send $m$ to infinity first and then $R$ to infinity. No fixed $A$ works. This failure occurs without a zero oscillator. An extra independent static sign would have positive variance and zero derivative if the derivative ignored it. A fixed nonvanishing defect could hide a sufficiently rare such sign.

**Decision.** Test (3) first on the clipped representatives in the two-sided argument. It is enough there, with the one common constant. A loss increasing with the box size cannot be dropped. To disprove it seek a sequence of fixed boxes of increasing physical size with bounded tests of order-one variance and scaled energy tending to zero in that order. To prove it, one concrete remaining estimate is a bound on the variance of the joint conditional mean left after the independent link fluctuations of MB122 are removed. Individual one-link costs alone miss this term. Keep the heat route independent.

[Finite tests](gradient122.py) exercise the polynomial, both amplitude scales and a Gaussian control. Compare David Gosset and Yichen Huang, [Theorem 1, proof (9)–(13)](https://arxiv.org/pdf/1509.06360#page=3), using finite propagation for polynomial insertion and a first-kind filter for a gapped product of projections. Here the second-kind polynomial controls a derivative before any gap estimate, and the link redraw is the actual Wilson auxiliary conditional. Compare [HB120](tensor120.md) for paired slab polynomials. Main and open PR searches for Wilson Poincare Chebyshev and Wilson detectability lemma returned no matching result. No quantum Hamiltonian gap theorem is imported.

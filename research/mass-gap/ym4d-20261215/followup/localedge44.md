# LE44. Every surviving compact reading in the Gaussian comparison has edge zero

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead44. Working implication of [DF44](distribution44.md), [EH44](exterior44.md) and their stated Wilson inputs. The argument in the Gaussian comparison is separate from the input that it describes a lattice limit. See also [S15.1](singlet15.md). No independent or formal verification.

## 1. Quantifiers and normalization

Use the stationary ordinary four-dimensional isotropic pure Wilson SU(2) cylinder, probability Haar, action $\beta\sum_p(1-\operatorname{Re}U_p)$ with half trace and the actual normalized gauge-invariant transfer $R_n$. Take infinite time first at each cutoff. Use spacing $1/r$, $r\to\infty$ dyadic, $r\le(\sqrt\beta)^{37/36-\delta}$, $0<\delta<1/100$, even spatial side $n/r\to\infty$ in physical units.

Take a fixed finite list of smoothly localized curvature distributions of [DF44](distribution44.md) in a fixed bounded **positive-time** region $K$ with a positive buffer. Use actual short prefixes from one root, all paths in a common contractible positive-time box, and tree and position conditions as there. Choose the origins and shifts to converge in physical coordinates. Use a common $H^{-s}$ product space with $s>2$. Apply any complex functions $\Phi_r$ bounded by one with a common Lipschitz constant, invariant under a simultaneous $SO(3)$ rotation of all colors. These may depend on the cutoff. Let $g_r$ be the centered conditional prediction of this reading on the slice at zero. It is flat neutral. Define
$$
 C_r(k)=\langle g_r,R_n^k g_r\rangle,\qquad
 U_r(E)=\|1_{[e^{-E/r},1]}(R_n)g_r\|^2 .
$$

The following conclusions hold on the stated inputs.

1. For this **whole class**, for all sufficiently small $E>0$,
$$
   \limsup_{\rm cutoff}\sup_{\Phi_r} U_r(E)\le C_K E^8.             \tag{1}
$$
No positive lower norm is required here. The power cannot be increased, by EH44.
2. Assume only $\liminf\|g_r\|>0$. Then for **all** integer $k,j$ varying so that $k/r\to\infty$ and $j/r\to t>0$,
$$
                    C_r(k+j)/C_r(k)\longrightarrow1 .              \tag{2}
$$
In every subsequential matched limit of the marks obtained below, the centered spectral weight of $[0,E]$ is asymptotic as $E\downarrow0$ to $a E^\alpha$, with $a>0$ and an even integer $\alpha\ge8$ that may depend on the limit. Consequently the limiting return is asymptotic to $a\alpha!\,T^{-\alpha}$ as $T\to\infty$. The argument needs no nonzero overlap with a prescribed wave.
3. Allowing arbitrary such finite lists and buffers, the closure in the Gaussian reflected norm is the color singlet Fock space of S15.1, with one vacuum and edge zero on the complement. The power assertion is for **compact** readings, including invariant square-integrable Gaussian functionals in a fixed region. It need not hold for all vectors of the completion, which also contains vectors supported away from zero energy.

In particular vanishing spectral weight *at* zero and fixed positive loss after every late wait are different tests even in this generated system. The result leaves open arbitrary rough lattice selectors, growing regions, other surviving sectors, and the positive stationary MC35 calibration.

## 2. The representation including electric components

Use the continuum field of DF44, with independent real colors. For smooth compact two-form tests $f$ write $J_f=d^*f$ and let $\mathcal H_K$ be their completion in $K$ after quotient by zero norm for
$$
   q(f)=\langle f,dd^*\Delta^{-1} f\rangle
       =\int |\widehat J_f(\xi)|^2|\xi|^{-2}\frac{d^4\xi}{(2\pi)^4}.
$$
Use complexification when necessary. Here $\Delta$ is the positive Laplacian. Every component of $J_f$ has zero integral and the four-current has divergence zero, separately in each color. Let $w=|p|>0$ and put
$$
  J_f^\#(p)=\int e^{-wt-ip\cdot x}J_f(t,x)\,dt\,d^3x,\qquad
  A f(p)=(I-\hat p\hat p^t)\mathbf J_f^\#(p)
$$
where bold denotes spatial components and $\hat p=p/|p|$. Use one-particle measure $d^3p/(2w(2\pi)^3)$ on transverse vectors, with a color index. Reflection reverses the time component of the current, including the sign on time faces derived in DF44. The scalar Green kernel across two half-spaces has spatial Fourier transform $e^{-w(t+t')}/(2w)$, by the elementary inverse of $w^2-\partial_t^2$. The polarized reflected form thus pairs the spatial transforms and subtracts the temporal pairing. Since $wJ_{f,0}^\#+i p\cdot\mathbf J_f^\#=0$, this is exactly $\langle Af,Ag\rangle$ for tests $f,g$. Cauchy in the unreflected covariance gives $\|A\|\le1$. Translation forward by $T$ inserts $e^{-Tw}$.

For clarity identify the ordinary Gaussian $L^2$ space in the region with symmetric Fock space over $\mathcal H_K$. On a phase $e^{i\mathcal G(f)}$ for real $f$ use the vector
$$
 e^{-q(f)/2}\bigoplus_{l\ge0}(if)^{\otimes l}/\sqrt{l!}.
$$
The Gaussian identity gives the exact unreflected inner product. These phases span densely, by uniqueness of finite-dimensional Fourier transforms followed by conditioning on increasing finite lists of generators. Their vectors are total by expanding in real coefficients and polarizing as in S15. A functional $F$ thus has tensors $b_l$ with $\sum_l\|b_l\|^2=\mathbb E|F|^2$. On reflected pairing, the identical exponential identity applies $A^{\otimes l}$ to each tensor. Contraction extends this calculation to all of $L^2$. An invariant functional has invariant tensors by equivariance. Centering removes $b_0$, and the vector color representation has no invariant vector, hence $b_1=0$. Its spectral weight is
$$
 U_F(E)=\sum_{l\ge2}\int_{\sum_i|p_i|\le E}|A^{\otimes l}b_l(p_1,\ldots,p_l)|^2
                       \prod_i\frac{d^3p_i}{2|p_i|(2\pi)^3}.         \tag{3}
$$
In particular no extra zero mode occurs here. The magnetic fields alone give the full singlet space as the region varies. For a magnetic test, $A$ is the spatial curl multiplier on the time-Laplace transform, equivalent to S15's transverse projection by a transverse rotation and the change of density by $|p|^2$. Its range spans densely as there, already with third spatial differences. The required smooth tests can be partitioned into unit cells with smooth cutoffs equal to one on the pieces and common positive-time paths, followed by a single color average. The resulting bounded phase averages are Lipschitz on the finite Sobolev product. Polarizing within the mark gives all singlet degrees. No independent rotation is made for each color input.

## 3. Uniform low-frequency cost and an analytic expansion

The needed extra property is compact support in the **unreflected** Gaussian space. For scalar components of $J_f$ and smooth compactly supported complex $h$,
$$
           |\langle J_f,h\rangle|\le q(f)^{1/2}\|\nabla h\|_2       \tag{4}
$$
by Fourier Cauchy, also for the bilinear pairing. Take a smooth cutoff $\chi$ equal to one in a neighborhood of $K$ with bounded support. For a unit direction $\omega\in S^2$ use
$$
          h_z(t,x)=\chi(t,x)(e^{-z(t+i\omega\cdot x)}-1).
$$
Subtracting one is exact by the zero integral. On $|z|\le B$ the gradient norm is bounded by $C_{K,B}|z|$, since $K$ and the chosen cutoff are bounded. The exponential series converges there in the gradient norm, uniformly in direction. It follows that
$$
 B(z,\omega)f=(I-\omega\omega^t)\int h_z\,\mathbf J_f
$$
extends to a bounded evaluation map on $\mathcal H_K$, entire in $z$ in operator norm, continuous in direction, with a zero at $z=0$. At positive real $z$ it represents $Af(z\omega)$. Indeed smooth approximation gives both ordinary one-particle norm convergence and uniform convergence on compact polar sets.

For $0<E\le1$, integration over directions and $0<z<E$ at radial measure proportional to $z\,dz$ gives
$$
                 \|1_{|p|\le E}A\|^2\le C_K E^4 .
$$
In (3) the total-energy condition implies the separate conditions on all factors. Thus the $l$-term costs at most $(C_K E^4)^l\|b_l\|^2$. In particular $U_F(E)\le C'_K E^8\mathbb E|F|^2$ for all small $E$. This estimate uses the usual Hilbert tensor norm with no factorial loss, since the factorial normalization was already included in the exponential vectors.

Now fix any nonzero reflected component $A^{\otimes l}b_l$. For $u_i\ge0$, $\sum_i u_i\le1$, $|\omega_i|=1$, consider
$$
       \left(\bigotimes_{i=1}^l B(z u_i,\omega_i)\right)b_l .
$$
The function is entire in $z$, with a uniform series on compact disks and coefficients continuous in the other parameters. This holds for arbitrary Hilbert tensors since the output slots are finite dimensional and the evaluation operator norms multiply. A first coefficient not identically zero must exist. Otherwise the function vanishes at every positive rescaling of that simplex, giving a zero wave in the one-particle product measure. Denote its degree by $d_l\ge l$. Substituting $p_i=E u_i\omega_i$ in (3) now yields a positive leading coefficient times $E^{2l+2d_l}$. The measure supplies $E^{2l}$, and the integral of the squared leading coefficient against $\prod_i u_i\,du_i\,d\omega_i$ is positive by continuity and density of the interior. Uniform convergence on this compact parameter set justifies the expansion in the integral.

Take the minimum $\alpha$ of those exponents among nonzero waves. Only finitely many degrees can contribute at that order since $2l+2d_l\ge4l$. In fact the entire tail $l\ge L$ is bounded by $(C_K E^4)^L\mathbb E|F|^2$ for small $E$. Choose $4L>\alpha$. There is no cancellation between degrees. This proves $U_F(E)\sim aE^\alpha$ with $a>0$. Integrating the finite measure by parts gives the limiting return $\int_0^\infty T e^{-TE} U_F(E)\,dE\sim a\alpha!\,T^{-\alpha}$ by dominated convergence after rescaling, splitting at a fixed small energy. No uniform lower bound on $a$ over the class was used.

## 4. Actual cutoff assertions

From any sequence of allowed $\Phi_r$ extract a subsequence converging uniformly on compact subsets of the fixed separable Sobolev product. Use a diagonal on a countable dense set, the common Lipschitz bound and finite nets on compact subsets. The limit is bounded and invariant. By DF44 the unreflected mean and the joint reflected expectation at every $k/r\to T\ge0$ converge to the corresponding values of this functional. One can use the fixed Lipschitz bound directly in the Wasserstein comparison, then dominated convergence on the limiting law. For each reflected pair attach any one common external prefix to each list to reach a joint frame. The same rotation acts on every entry of its list and therefore disappears before taking expectations. The original halves, with their actual internal paths, still give the cut vectors by the stationary Markov property. This also handles $T=0$. Subtracting the ordinary means yields $C_r(k)\to C_F(T)$, the centered return in §2.

For fixed $E$ and $T=1/E$, spectral positivity gives $U_r(E)\le e\, C_r(\lfloor Tr\rfloor)$, and the integral bound on $U_F$ gives $C_F(T)\le C_K T^{-8}$ for $T$ large, **uniformly** for the unit marks. Subsequence extraction applied to approximate maximizers proves (1). For sharpness take EH44's radial mark with a smooth cutoff equal to one on its bump and a bounded Lipschitz sinc function of the resulting finite-dimensional pairing. The cells can be given a positive time buffer by translation, multiplying the limiting spectrum by a smooth weight equal to one at zero. The limiting return still has power eight. Hence (3) and §3 force exponent eight. Equivalently the lower order survives liminf in the cutoff in (1) for this mark, using $U_r(E)\ge C_r(2k)-e^{-kE/r}C_r(k)$ at $k=\lfloor B r/E\rfloor$ for large fixed $B$ and then small $E$.

When $\liminf\|g_r\|>0$, every extracted limit has nonzero centered reflected norm. Thus $C_F(S+t)/C_F(S)\to1$ as $S\to\infty$ by §3. Use monotonicity in the waiting index as in EH44 (2), first comparing from below at each fixed $S$ on the subsequence. This proves (2) on every subsequence by extraction. Although $C_r(k)\to0$ for every diverging physical wait by comparison from above at fixed $S$, the fractional loss over a further fixed physical interval tends to zero as well.

**Failure tests.** At fixed positive mass the additional loss is bounded below by $1-e^{-\mu t}$ on the full centered space, so (2) fails for every survivor. In the massless singlet completion, truncating a wave to total energy in $[1,2]$ likewise defeats (2). Such a wave cannot be a nonzero centered compact reading by §3. A separate static label invisible to all these marks does not change any proof here and gives an extra vacuum in the enlarged space. If it is read directly, (1) fails. Neither the marked convergence nor the simple vacuum on this subspace resolves the full Wilson question.

**Scope and checks.** Compared S15, [SF40](suffix40.md) and EH44. A targeted default-branch and open-PR search for Wilson local singlet analytic spectrum returned no matching file and two broad recovery PRs. The [finite diagnostic](localedge44.py) checks reflection, the power bookkeeping and an arbitrarily small lower component. No asymptotic Wilson result is certified by the tests.


# Sharp scalar masses from one Wilson trajectory and a mixed product that fails

26 December 2026 UTC. Working mathematical argument on the stated volume-first Wilson inputs. No empirical or framework premises. Independent review and formal verification open. The example is on a power trajectory only.

## 1. Scope

Use the isotropic pure SU(2) Wilson laws, Haar probability and face weight $\exp(\beta\operatorname{Tr}U_p/2)$, with the actual normalized positive transfer of [the full local spectrum §1](matching207.md) at cef0699351bc9ccac578c2b16a07eabff280e310. Let $m\to\infty$ with $m\le\beta^{1/2-\eta}$ at fixed $0<\eta<1/40$. Assume [LS160i §1](signal160i.md) for the joint fixed bounded invariant readings, including reflected and translated placements. Use the volume-first phase, axial reflection, cone and ergodicity inputs of [the separated estimate §§1–2](vacuum205b.md). Volume and phase selection precede refinement. The exhaustion assertion in [the full local spectrum (2)](matching207.md) is needed only for the comparison with the **whole** bounded raw space below.

Take any envelope $b_m\to\infty$ and any fixed $M\ge0$. There exist centered, real, gauge-invariant, axially even Wilson readings $f_m$ of diameter $o(m)$ in lattice steps with $|f_m|\le b_m$ eventually and
$$
 \mathbb E f_m \tau_{z_m}f_m \longrightarrow D_{M^2}(z)
 \quad (z_m/m\to z\ne0),\qquad
 D_s(T,x)=\int\frac{d^3p}{(2\pi)^3\,2E_s}
           e^{-|T|E_s+ip\cdot x},\quad E_s=\sqrt{s+|p|^2}.       \tag{1}
$$
Use the radial continuation at $T=0$, $x\ne0$. The convergence is locally uniform off contact. The raw second norm tends to infinity. The support shrinks as slowly as needed. There is no prescribed shrink rate.

Every such pole satisfies [the point test (2)](matching206b.md) with $A=2$ after normalization at one, since $D_s(T,0)\le D_0(T,0)=1/(4\pi^2 T^2)$. The enlarged separated completion can simultaneously contain one sharp shell for **every** $M$, all orthogonal to one another and to the bounded raw completion. Yet the construction below has a fixed bounded exterior reading $Y_m$ and fixed $t>0$ for which
$$
  \mathbb E[(\tau_{-l_m e_0}Y_m) f_m (\tau_{l_m e_0}Y_m)]
       \longrightarrow+\infty,\qquad l_m=2\lfloor tm/2\rfloor.     \tag{2}
$$
Thus these poles do not define an extension closed under even these separated products. No interacting construction or positive physical edge is inferred.

## 2. A scalar and its two signs

Work first in the limiting Maxwell experiment of LS. Let $F_I^a$ denote the curl in color $a=1,2,3$ and plane $I=i j$, $i<j$. Write
$$
 O=\frac{4\pi}{\sqrt3}\sum_{a,I} :(F_I^a)^2:,\qquad O_P=P(\Delta)O,
$$
for real polynomials $P$ and the **positive second derivative convention** $\Delta=\sum_i\partial_i^2$. These are prescriptions at distinct points only. Smooth each field before squaring, subtract its mean square and take the smoothing radius to zero in separated correlations. No raw point square is asserted.

Off zero the one-color covariance matrix is
$$
 C(x)=\frac{1}{\pi^2|x|^4}
          \big(I-2xx^\mathsf{T}/|x|^2\big)^{\wedge 2}.
$$
Indeed apply the two curls to $1/(4\pi^2|x|^2)$ times the identity. On the time axis the three spatial pairs have positive sign and the three temporal pairs negative sign. Rotation gives the formula. Every entry is even and harmonic off zero. Each column has squared length $1/(\pi^4|x|^8)$. Wick pairing gives
$$
  \mathbb E O(0)O(x)=\frac{192}{\pi^2|x|^8}
       =\int_0^\infty s^2 D_s(x)\,ds .
$$
For the last identity use the heat integral
$D_s(x)=\int_0^\infty (4\pi u)^{-2}\exp[-|x|^2/(4u)-su]\,du$
from Fourier inversion of $(|k|^2+s)^{-1}$. Integrate in $s$ first. Since $\Delta D_s=sD_s$ off zero,
$$
 \mathbb E O_P(0)O_P(x)=\int_0^\infty s^2 P(s)^2D_s(x)\,ds .         \tag{3}
$$
At fixed orders differentiation is justified by the heat integral on compact sets off contact.

For the mixed test put $a=t e_0$, with any fixed $t>0$. Let $B_\pm$ be the three-color vector $F_{12}$ averaged against the same smooth nonnegative unit-integral radial bump of radius $<t/4$ centered at $\pm a$. Use $Y_\pm=\exp(-|B_\pm|^2/2)$. Write $v$ for the variance of one component and $r=1/(\pi^2(2t)^4)$ for its covariance across the two locations, by the harmonic mean-value identity twice. Near zero the covariances with the central curls are the column $c(a\mp y)=C_{\cdot,12}(a\mp y)$, by the same identity. Define
$$
 d=1+v,\quad Z=\mathbb E Y_-Y_+,\qquad
 B(P)=\frac{1}{192\pi^2}\int_0^\infty s^2D_s(a)P(s)\,ds .
$$
Then
$$
 \mathbb E Y_- O_P(0) Y_+
 =\frac{4\pi}{\sqrt3}\,\frac{6 Z}{d^2-r^2}
           \big[r B(P(-\cdot))-d B(P)\big].                        \tag{4}
$$

For the proof, multiplication by $Y_-Y_+$ changes the variance of a centered Gaussian coordinate $X$ by
$-\operatorname{Cov}(X,B)(I+\operatorname{Cov}(B,B))^{-1}\operatorname{Cov}(B,X)$
under the normalized tilted law, by completing the square with $B=(B_-,B_+)$. Apply this to smoothed central coordinates and remove the smoothing. The inverse on each color is the matrix with diagonal $d$ and off-diagonal $-r$, divided by $d^2-r^2>0$. The two diagonal terms use $P(\Delta_y)|c(a\pm y)|^2$ at zero, each equal to $B(P)$. In the cross term each Laplacian must act once on each factor since both are harmonic, as are all their derivatives. Thus
$$
 [\Delta_y^n(c(a+y)\cdot c(a-y))]_{y=0}
       =(-1)^n [\Delta_y^n|c(a+y)|^2]_{y=0}.
$$
This proves (4), including the sign and the factor of two. The two-point test (3) only uses positive $s$. The fixed mixed test reads negative arguments as well.

## 3. Narrow packets on the positive half-line

Choose $a_j\downarrow0$ positive and intervals $I_j\subset[0,\infty)$ of positive length shrinking to $M^2$, including one-sided intervals for $M=0$. Set
$$
 h_j(s)=\mathbf1_{I_j}(s)\left(\int_{I_j} u^2\,du\right)^{-1/4},
 \qquad d\mu_j=s^2 e^{-a_j\sqrt s}\,ds .
$$
There are real polynomials $Q_j$ with $\|Q_j-h_j\|_{L^4(\mu_j)}\le1/j$. To see this at each fixed $j$, an annihilator in $L^{4/3}(\mu_j)$ times $\mu_j$ lifts equally to $+\sqrt s$ and $-\sqrt s$ as a finite signed measure with zero moments of all orders. Hölder gives an exponential moment of any order $<a_j/4$. The Fourier transform is holomorphic in a strip and vanishes by its Taylor series at zero. Fourier uniqueness and duality give density. No uniform bound on the degree is used.

Take $P_j=Q_j^2$. Then $\|Q_j^4-h_j^4\|_{L^1(\mu_j)}\to0$ by Hölder since $\|h_j\|_4\le1$. For $|x|\ge\epsilon>0$ the functions $e^{a_j\sqrt s}D_s(x)$ are bounded uniformly for all large $j$ by the radial formula and $E_s\ge(\sqrt s+|p|)/2$. Consequently (3) tends to $D_{M^2}(x)$ uniformly on compact subsets off zero. Also
$$
          s^2P_j(s)^2\,ds\ \longrightarrow\ \delta_{M^2}
                   \quad\text{vaguely on }[0,\infty).               \tag{5}
$$
This holds at the endpoint zero because the approximate packets were normalized with $s^2 ds$.

## 4. Why the mixed product must fail for these packets

By Cauchy using (3) at $a$, $B(P_j)$ stays bounded. We claim $B(P_j(-\cdot))\to+\infty$. If bounded along a subsequence, nonnegativity of $P_j$ on **both** real half-lines would imply for some $b>0$
$$
 \int_{\mathbb R} |u^2 P_j(u)| e^{-b\sqrt{|u|}}\,du\le C .           \tag{6}
$$
Indeed $D_s(a)\ge c_t e^{-b\sqrt s}$ for $s\ge0$ by integrating the spatial momentum annulus $1\le |p|\le2$ and choosing $b>t$.

Here is a direct complex estimate. In the upper half-plane use the holomorphic function
$z^2P_j(z)\exp[-B\sqrt{1-iz}]$
with principal square root and $B>\sqrt2 b$. In the lower half-plane use $1+iz$ instead. The real part of the square root is at least $\sqrt{|z|/2}$ in the respective closed half-plane. Apply the Cauchy integral on a semicircle and let its radius tend to infinity **for each polynomial separately**. The arc vanishes. By (6), for $|z|=L>0$ and $\Im z\ne0$,
$$
                   |z^2 P_j(z)|\le C_L/|\Im z| .
$$
On that circle $|z^2-L^2|=2L|\Im z|$. The maximum principle applied to $(z^2-L^2)P_j(z)$ bounds $P_j$ uniformly on $|z|\le L/2$, since the two real endpoints are zeros of the product. This for all $L$ contradicts (5), including $M=0$. Hence (4) diverges to positive infinity. This does not use a perturbation added to spoil a mixed test.

More generally, for any sequence $P_j$ nonnegative on the real line, bounded (3) at $a$ and bounded (4) give (6). Every vague subsequential limit of $s^2P_j(s)^2 ds$ has density $s^2 P(s)^2$ for an entire limit $P$, by local uniform subsequence extraction. A nonzero such limit charges every open positive interval. This statement concerns the polynomial Maxwell construction with its two-sided sign condition. It gives no bound for arbitrary moving Wilson readings.

## 5. From fixed bounded readings to a single Wilson sequence

Fix $t$ and the exterior bump once. Choose $Y_m$ as the LS reading of the exponential in §2, averaged over the axial reflections about its center. Reflected bumps have the same limiting exponential since the only change for this symmetric test is a possible sign of $F_{12}$. Use local LS cubes contained in a box of coordinate half-width $<t/4$. Infeasible readings use the LS convention. All versions are bounded by one.

Take a countable dense set of nonzero separations in four dimensions, including dense positive axial lags in each direction. At stage $j$ require accuracy $1/j$ for (3) with $P_j$ at the first $j$ separations and for (4) with the one fixed exterior pair. For the Maxwell experiment replace $\Delta$ by the sum of central second differences at physical step $h>0$. For this fixed polynomial first choose $h$ small enough for the indicated accuracy by smoothness off zero. The entire stencil has radius at most $h\deg P_j$. Require this to be less than $1/(10j)$ and less than one tenth of each tested separation and $t$. Then use smooth compact radial bumps of sufficiently small positive radius in the central squares, tending to point evaluation in the finitely many covariance formulas off contact. Use local cubes around these bumps with radius small enough for the entire support to be less than $1/j$. Clip the sum of squares at a large fixed height before subtracting its mean. This final error tends to zero for each fixed list by Gaussian moments and Cauchy. Allow an absolute error $1/j$ at each operation. Use the axial reflection average about zero for the positions and tensor orientations, with **equal positive weights** on the reflected scalar readings. This preserves the limiting scalar and gives exact evenness on the mesh.

Implement that very finite list at mesh $1/m$ using LS §1 and its own local frame on each cube. For the stencil use rounded displacements and the fixed continuum coefficients. Center on the actual phase. Every term is a product of bounded invariant continuous functions of the local smears with the prescribed infeasible value, or an expansion using their means. Thus at fixed stage LS supplies every required limit, with no growing coefficient multiplying an unquantified comparison error. If a placement is to be even make its integer shifts in reflected pairs. The exterior positions may use $l_m$ as in (2), since their physical locations tend to $\pm t e_0$.

Choose successive mesh thresholds tending strictly to infinity so that from threshold $j$ onward the fixed stage $j$ Wilson errors at the indicated list are $\le 1/j$, the support half-width is at most $2m/j$, and its deterministic supremum bound including all coefficients and centering is $\le b_m$. Use stage $j$ until the next threshold. Earlier stages may have zero readings for the finitely many missing cutoffs. This proves (2) and (1) on the dense set.

For arbitrary $z\ne0$ choose an axis $i$ with nonzero component and reflect to make it positive. On any patch with that coordinate $\ge\epsilon>0$ write the pair by axial transfer at a shorter fixed positive axial lag $u<\epsilon/2$ in the list. This lag encloses both shrinking supports eventually. Its positive joint measure in physical energy $E$ and the three principal tangential physical momenta $p$ has bounded mass by the already proved axial convergence. Additional separation multiplies by $e^{-E T+ip\cdot x}$ where $T\ge\epsilon/3$ eventually. The one-step cone gives $|p|\le C E$ for finite $E$ by the sine bound for $E\le m$ and the principal range for larger $E$. Infinite energy is killed by the extra lag. Thus derivatives in the physical displacement are bounded uniformly by $C_\epsilon\sup_{E\ge0} E e^{-\epsilon E/3}$. Rounding costs $O_\epsilon(1/m)$. Finite covers and density give the asserted locally uniform convergence. This argument controls the translated pair as a whole, without raw translation regularity.

A fixed nonzero return and [MA63 (2)](match63.md) force $\|f_m\|_{\rm raw}\ge c_M m/w_m$ eventually if $w_m=o(m)$ is an enclosing even width. Translate the reading forward to that width and use the remaining physical delay in MA63. Thus the arbitrarily slow upper is possible precisely with freedom to take the support sufficiently large in lattice units.

Finally reflect through time $-l_m/2$, so that $Y_m$ centered spatially and temporally at zero reflects to the first exterior factor of (2). On the future side take $f_m(\tau_{l_m e_0}Y_m)$. All these supports have a fixed positive physical buffer from the plane. The reflected norm of $Y_m$ is at most one. Reflected Cauchy applied to (2) forces the reflected norm of this product to diverge. Subtracting its mean cannot help, since its mean is bounded by reflected Cauchy at a plane between its two factors and (1).

## 6. Consequences for the comparison of completions

Use a common free ultralimit as in [the separated estimate §2](vacuum205b.md). For each $M$ and fixed buffer $b>0$ the vector made by shifting its reading forward by $b$ is admissible. Indeed choose an enclosing physical stride smaller than $2b$ and apply (1) in every axial orientation at that stride. The centered joint spectral measure in time and spatial translations of this vector is
$$
 e^{-2b E_s}\frac{d^3p}{(2\pi)^3\,2E_s},
       \qquad E_s=\sqrt{s+|p|^2},\qquad s=M^2 ,
$$
by (1) and Fourier and Laplace uniqueness. It has finite nonzero norm and no time-invariant part even for $M=0$. Its spatial translates generate the scalar shell by Fourier uniqueness. Distinct shells are mutually orthogonal. Each construction uses the same laws with ordinary limits for its own translated pairs, so these conclusions hold in a single all-family ultralimit without a simultaneous uncountable subsequence extraction.

The Maxwell singlet space has no nonvacuum sharp mass. In degree $l\ge2$ the product momentum measure gives zero mass to every level of $(\sum |p_i|)^2-|\sum p_i|^2$. Indeed simultaneous radial dilation scales this function quadratically, while its zero set requires parallel momenta up to null sets. Squared wave functions preserve these null sets. There is no singlet in degree one. Consequently every sharp vector above is orthogonal to the entire LS span and, given [the full local spectrum (2)](matching207.md), to the whole bounded raw completion. The constant is orthogonal by centering. The enlarged completion is nonseparable already for $1\le M\le2$. No countable list is total there. On the same interval of masses the separated bounds at any one positive stride are uniform, and the buffered norms have a strictly positive infimum, so no finite-dimensional uniform approximation at those bounds can replace the raw one. The separated vacuum estimate remains compatible with all these examples.

A test of one separated family can therefore return any chosen positive edge, or zero, on this one gapless power calibration. Adding a tower of arbitrarily small positive masses with nonzero summable squared coefficients at a common buffer also gives a vector with zero edge, even if all but one of its coefficients are tiny. A constant static label would violate the centered vacuum estimate. This is an obstruction to inferring physical totality from the separated two-point bounds alone. It supplies neither a sharp particle in the original Maxwell space nor a Wilson field algebra with these products. At logarithmic running the LS comparison used here is unavailable. Test products with already matched bounded exterior probes in addition to the one-reading ratios.

## Sources and checks

The branch inputs are [LS160i §§1,5](signal160i.md), [the separated estimate §§1–2](vacuum205b.md), [the point test §§2–4](matching206b.md), [MA63 §§1–4](match63.md) and [the full local spectrum §§1,6–8](matching207.md). Searches on main for “generalized free field”, “polynomial spectral filter”, “Stieltjes moment” and “mass shell” returned no code hits. The corresponding open PR searches returned consolidation and recovery titles and the Yang–Mills open-gate work, or no results. These search results do not establish novelty.

Michael Dütsch and Karl-Henning Rehren, [§2.1, equations (2.9)–(2.13), pp. 6–7](https://arxiv.org/pdf/math-ph/0209035#page=6), use real mass weights of polynomially bounded squared measure for generalized free fields. Equations (2.10)–(2.11) multiply the two weights, and (2.12) preserves test support for a polynomial. They point out why a sharp mass is absent in the original diffuse Hilbert space and why negative arguments can obstruct unrestricted use of a nonpolynomial derivative. Here the central observable is a Wick square, only the fixed polynomials are differentiated, and the product failure is evaluated on a Wilson sequence. Rodrigo Labouriau, [Theorem 1 and proof, pp. 4–6](https://arxiv.org/pdf/1603.03473#page=4), treats a positive density with a finite bilateral Laplace transform near zero in second norm. We gave the needed fourth-norm density proof after symmetrizing the square root. Compare Christian Berg and Ryszard Szwarc, [Theorem 1.1, p. 3](https://arxiv.org/pdf/1310.0247#page=3), for bounded polynomial evaluation in indeterminate Hamburger problems. The two-sided bound (6) was proved directly. No external moment problem or reconstruction theorem is assumed.

[Exact finite controls](poles208b.py) include the crossed derivatives, tilt, mass endpoint and packet orthogonality. See also [the multiplicity extension](multiplicity208b.md).

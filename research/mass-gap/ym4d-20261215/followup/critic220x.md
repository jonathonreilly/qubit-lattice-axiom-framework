# VC220x. Only the exact spatial average can carry a vacuum label

27 December 2026 UTC. Working argument for the stationary isotropic four-dimensional pure SU(2) Wilson cylinders of [SA219p](skew219p.md). Fix $0<\beta<\infty$, spatial side $s$, $V=s^3$. Take any sequence giving a local weak spatial limit. The constants in this note can depend on the cutoff and on each fixed mark. The proof uses [NZ218 §2](neutral218.md), [SA219p (5)–(6), (12)](skew219p.md) and [WH219p (3)](weak219p.md).

## 1. No peak at a small nonzero momentum

Write $Z_s(W)=V^{-1}\sum_i U_i W$ for the spatial average of a fixed real continuous local gauge-invariant word and $\Pi$ for the common translation-invariant projection in the limiting raw space. Then
$$
          \lim_s \operatorname{Var} Z_s(W)=\|\Pi(W-EW)\|^2 .       \tag{1}
$$
No rate of local convergence, heat bound, cone or phase selection enters.

For an exact spatial one-bond mark $H$ of SA219p (5), normal to axis $a$ and of reflection parity $\sigma=\pm1$ across its bond, write $X_p=V^{-1/2}\sum_i e^{ip\cdot i}U_i H$ for grid momenta with principal angles. The reflected mark belongs to the same class. Apply (6) there to the real and imaginary Fourier coefficients of $H-\sigma U_a H$ and differentiate twice at zero. The difference has mean zero by that inequality, and
$$
             |1-\sigma e^{ip_a}|^2 E|X_p|^2\le C_H .              \tag{2}
$$
For $0<|p|_\infty\le z\le1$ assign $p$ to an axis where the maximum occurs. In the assigned set for $a$, either parity in (2) gives $E|X_p|^2\le C_H/|p|_\infty^2$. Summing there and dividing by $V$ costs $C_H z$, since shell $j=s|p|_\infty/(2\pi)\ge1$ contains $24j^2+2$ points. The dimension three matters.

Replace $W$ in each of the three normals by its own last-bond mark $H_a$ to error $\eta$ as in SA219p (12), first approximating in sup norm if needed. For fixed $N$ the raw squared norm of the $N$-term directional average of $W-H_a$ is at most $\eta^2+C_{H_a,W}/N$ for all sufficiently large sides. The multiplier of this average has modulus $\ge1/2$ for $|p|_\infty\le1/N$. Choose $N$ large after the three approximants. On each assigned set replace $W$ by the two parities of $H_a$, paying at most $O(\eta)$ in norm, and apply (2). Thus the raw spectral masses of centered $W$ obey
$$
 \lim_{z\downarrow0}\limsup_s
  \mu_{s,W}\{0<|p|_\infty\le z\}=0 .                               \tag{3}
$$
Here take $s\to\infty$, then $z\downarrow0$ at fixed approximants and $N$, then $\eta\downarrow0$. This avoids assuming any uniform bound on approximation costs. Fixed spatial Fourier coefficients converge by local convergence. Weak convergence now gives convergence of the exact atom by (3), using continuous cutoffs equal to one at the origin and supported in the cube. That atom is the variance on the left of (1). By the direction-invariance argument of NZ218 §2, spatial invariants in the limiting raw gauge-invariant space are joint invariants. This proves (1).

## 2. A late test independent of early information

For a real time-bond mark $H$ of SA219p (5), put $f_s=E[Z_s(H)\mid Y_0]$ on the initial row $Y_0$, taking the mark across the next bond. Write $\mu$ for the stationary row law. It is translation and gauge invariant, $|f_s|\le\|H\|_\infty$. WH219p (3) at $p=0$, divided by $V$, gives
$$
 E|Z_s(H)-f_s|^2\le C_H/V,\qquad
 E|f_s(Y_b)-f_s(Y_0)|^2\le C_H b/V .                              \tag{4}
$$
Spatial symmetrization is unnecessary in the commutator proof of that estimate. Alternatively take the eight-reflection average there, since every reflection-odd component has zero common projection by NZ218 §3.

Take integers $1\le b_s=o(V)$. For each fixed $H$ and each $0<r<1/2$, let $\kappa_{H,r,s}$ be the infimum of the conditional probabilities of leaving $A$ over $b_s$ bonds, for events $A=\{f_s>t\}$ or $\{f_s<t\}$ with $r\le\mu(A)\le1/2$. Use one for the empty class. A sufficient condition for a simple vacuum on the entire local reflected space is
$$
             \sqrt{b_s/V}=o(\kappa_{H,r,s}) .                      \tag{5}
$$
Indeed integrate the threshold crossing probabilities above and below a median $d_s$ of $f_s$. The two families used on those sides have mass at most $1/2$. The integral of the stationary outward fluxes is $E|f_s(Y_{b_s})-f_s(Y_0)|/2$ by stationarity and the layer formula. Each discarded small set has mass below $r$. Hence
$$
 E|f_s-d_s|\le 2r\|H\|_\infty + C_H \sqrt{b_s/V}/\kappa_{H,r,s}.
$$
Take $s$ large and then $r$ small. Boundedness, (4) and (1) imply $\Pi(H-EH)=0$. This extends to all local words by the **time** version of the directional averaging estimate used in (3). Explicitly, average $W-H$ over $N$ consecutive times, where $H$ is a last-bond approximation in time. Distant pairs cost $\eta^2$ by the relative kernel errors on disjoint intervals and near pairs cost $O_{W,H}(1/N)$. The invariant projection is unchanged by averaging and centering is a contraction. Take $N\to\infty$ then $\eta\downarrow0$. Finally raw time invariants are joint invariants by NZ218 §2 with the time averaging direction as in SA219p §4. Time Cesàro averages of a centered future word thus tend to zero in raw second norm, hence in reflected norm by contraction. Density gives simplicity.

In particular SA219p (3) suffices at **any** $b_s=o(V)$ without the condition $b_s^{2/3}G_s=o(V)$. No early bound is needed for simplicity at fixed cutoff. With SA219p (1) or its row information replacement, its §3 excludes the open positive band below $(3-\delta)/C$ independently. Thus its (4) and the same physical edge $(3-\delta)/C_*$ follow under (5) and the stated total matching and continuity inputs in the volume-first order. Simplicity at each cutoff alone does not imply simplicity after refinement.

## 3. Failure tests and decision

* For independent site resets with physical loss $1-e^{-M}$ over $m$ bonds, $M>0$, Walsh expansion bounds the norm on all centered functions by $e^{-M}$ at that stride. Conditional escape is at least $(1-e^{-M})/2$ on every allowed event. For a free massless Bose cube with its zero oscillator removed, the paired occupations in SA219p §5 still force log neutral heat at least $c(s/(m\log(s/m)))^3$ at the stated early period. Fixed-cutoff vacuum control does not address this failure.
* A spatially constant fair bit with one-step ratio $1-1/V$ obeys (2) at every nonzero frequency and the scale of (4). At $b_s=V$ its conditional escape is bounded below while its local limit is static. A stationary uniform angle with independent symmetric increments $\pm V^{-1/2}$ has one-step squared changes $O(1/V)$ on its cosine. Escape of a half-circle costs exactly $1/(\pi\sqrt V)$. These comparisons test the volume restriction and the scale in the coarea argument. They are not Wilson models.
* A random-phase unit cosine at the first spatial frequency has no exact constant mode and tends locally to a random constant. Its first shell violates (2) by a factor of order $s$. Thus full averages alone, without (3), would not justify (1).

The next estimate can be attempted on thresholds of the single conditional spatial averages in (4). The actual escape lower, the early physical upper, a nontrivial total interacting match and independent verification remain open. [Finite checks](critic220x.py) test shell counting, the threshold identity and the controls.

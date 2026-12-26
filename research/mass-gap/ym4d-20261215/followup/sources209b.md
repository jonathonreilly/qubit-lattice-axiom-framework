# Two transfers to the normalized Wilson law and a decision after the controls

26 December 2026 UTC. Continue [the code test](reading-openai.md), [the two Alpöge routes](reading-alpoge.md) and [GA30](activation30.md#limits-and-discrimination). No empirical constraint or number-theoretic conclusion is assumed. The calculations use fixed finite spatial volume and actual Wilson SU(2) probability, as in [SD209b](schedules209b.md). The two sources supply different tests.

## Positions and simultaneous comparison

Targeted readings of the original [OpenAI source at d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). Locations below refer to build/main.tex unless indicated.

* Euclidean geometry, build/intro.tex 43–118. One common alphabet costs Gaussian width times its log size. Product wires count separately. Geometrically averaging the two cut ranks already gives 3 instead of the required $2\sqrt2$ on a direct sum.
* Arithmetic tensor geometry 2010–2120. In the modular approximation step keep track of the flat, denominator, divisible error and Frobenius error separately. Small error positions are charged by entropy. Adding many probe wires between fixed pairs and then passing to a limit depends on product costs.
* Adelic comparison 383–455. For a nonzero number-field tensor the sum with place weights of the expected local deficits is bounded by a multiple of logarithmic height with parameter $\lambda$. The scalar normalization matters, even on a diagonal wire.
* Simultaneous comparison 920–999. Keep the same summands in the two exterior-degree computations, using integral maps. The upper alternative at opposite mixed corners is used before each interpolation refinement. Take the large dimension limit at each halving.
* Dedekind zeta application 5890–6032. In the sector bounds the binomial expansion fixes total exponent at a common central assignment. An intercept perturbation adds a linear reward for that exponent. Perturbing in both directions identifies the activation at differentiability. There are further finite-place certificate requirements.

The substitute for selecting a common sector is the same nonempty orthogonal support at the two endpoints of [SE209b](seams209b.md), then paying the actual tilted transfer for specified positions. In [PO209b (2)](posterior209b.md) the improvement is to sum over all local nonempty supports in a given exceptional set **before** comparing the two forms. One active centered factor then suffices for the lower estimate. The diagonal-only version fails in the binary example. These arguments use product disintegration at fixed walls. There is no known integral approximation, height estimate or differentiable limiting activation for the Wilson problem supplying the missing loss.

For example, let $M_W$ be a normalized conditional likelihood against a reference given common wall $W$, with both laws sharing its marginal. For $j$ fresh independent conditional copies the second moment of their combined likelihood is exactly
$$
                 E_W[(1+\chi^2_W)^j],\qquad
                 \chi^2_W=E_{\rm ref}[(M_W-1)^2\mid W].
$$
The power goes inside the average. This follows by integrating each copy first and can be infinite with finite one-copy cost. Repeating a strip in a trace as in [WD209b](widths209b.md) is an operator norm argument. A sequence of conditional draws in SD209b preserves probability and charges the sum of squared widths. Neither supplies independent stationary samples. Even with fresh paths no uniform sample accuracy follows from the second moment of a row unit alone, as its squared norm can concentrate on a rare event.

## Multiplicity, shared periods and an actual profile comparison

[Alpöge's original remark](https://alpo.ge/remark.pdf), pp. 1 and 4, items 8–10, 12 and 14–16, sketches increasing multiplicity through iterated theta lifts on definite unitary groups at about square-root depth. Norms and divisibility constrain the gain. A seesaw gives a character-independent period, then an integral structure across characters is needed for extra averaging. In SD209b §§3–4 the common object is a single time average on one normalized path law. Squared projection increments telescope against this common vector. Replacing it by a separately chosen vector at each update would lose the comparison. There is no analogue established here for the divisibility gain.

Separate December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [verification page](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Lean locations read via the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), without archive comparison, reconstruction or replay. M40988 w155627 and w873176 define the fourth-power integrand and its integral. M29208 w909312, w761053, w536640 and w238839 give the setting of nonnegative unramified shares and displaced and exact finite-sum tests. M71675 w354439 imposes approximation, ideal and norm conditions. M56340 w621260 uses a square cutoff. M62381 w525077 rounds the square root upward and needs $0<\delta<1/2$ to absorb logarithms. M98999 w979540 separates the tail beyond $Z\ge(qx)^2$ while retaining the same shares in the displacement comparison. M17011 w518355 bounds a clipped cube difference by three times its argument change. M13249 w528948 and w442776 assemble conditional transitions. These are selected steps only.

Here is an extra test beyond the old slice comparison. Take any fixed mixture $K$ of SD209b projections of width at most $\ell$ and repeat it independently in the choice of update. For $n\ge1$ and $0\le x\le1$, the December profile in the normalization of the saved reading satisfies
$$
 \Phi(y)=\int_0^1\!\int_0^1(1-uvy)_+^3\,du\,dv,\qquad
 {1-x^n\over16}\le1-\Phi(n(1-x))\le{1-x^n\over1-e^{-1}}.
$$
Indeed on $u,v\ge1/2$ the loss is at least $\min(1,y)/4$, while integration of the clipped cubic gives the upper $\min(1,3y/4)$. Use $1-e^{-n(1-x)}\le1-x^n\le\min(1,n(1-x))$. Since $0\le K\le I$, spectral calculus compares the profile loss to the actual averaged return loss with exactly those constants. Thus its quadratic form on $v_0$ is at most
$$
       (1-e^{-1})^{-1}(\sqrt8+C\ell\sqrt n/b)^2\epsilon_b .
$$
No rank, averaged initial-state cutoff or small-overlap exception enters. For the gapped binary parity control a deterministic alternating schedule can also be used to form a positive contraction by following a half schedule by its reverse. Idempotence leaves an alternating list of odd length. A list with length of order $m^2$ has positive limiting loss there. In the slow binary example of SD209b §5 even the upper estimate tends to zero at bounded relative cost. The smoothing has **no amplification** in this test. A conditional massless limit carrying arbitrarily slow centered units likewise defeats every uniform positive lower under the stated comparison.

## Decision

Keep the all-state comparison and seek a lower bound after complete spatial redraws. Test whether the entire common prediction on translated walls can pass between them at bounded squared-width cost without losing a fraction. This step must be uniform at $b=\lceil hm\rceil$ for fixed $h>0$, volume first, then cutoff on an independently specified calibration. [TR209b](trees209b.md) prevents inferring slow physical modes from failure of bounded-range updates alone even in positive reversible systems. The logarithmic-period GA30 test remains useful for positive energies with the stated translation and totality inputs. It does not dispose of a zero sector. Do not invest further in smoothing or multiplicity alone. In parallel [FA209b](faces209b.md) isolates a scalar obstruction to matching. Seek its bound at a specified coupling sequence and test nonlinear observables. The comparisons do not construct the limit or establish a unique vacuum. All new calculations require separate review.

[Reproducible finite controls](sources209b.py) cover the profile and common-wall moments.

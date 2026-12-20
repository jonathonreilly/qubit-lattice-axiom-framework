# Slow Wilson sectors, round 104

20 December 2026 UTC. Ordinary pure isotropic four-dimensional Wilson SU(2), plaquette half trace and probability Haar. Working proofs with same-family readings and finite controls. No empirical, simulation or framework input. No independent or formal verification. Neither the intended massive continuum construction nor the general-group problem is resolved.

## Strongest estimate and the remaining gap

Take infinite time first on a finite periodic spatial side $s$, $V=s^3$, and use the positive symmetric transfer in units of its Perron value. For its entire centered norm $r_1$, [TL104](theta104.md) and [TP104](theta104power.md) give, on the bulk and path estimates stated there, for $b=\beta^{1/3}$ and $\max\{b^{-1/11},(b/s)^8\}$ sufficiently small,
$$
  1-r_1\ \ge\
   \exp\{-CV\max(\beta^{-1/220},(b/s)^{6/5})\}.
$$
TL104 (20) uses opposite transports into the same integral. Averaging removes both initial row entropies and both unmatched mean actions. The power estimate charges curvature variation at a moving cutoff before using the shorter and longer paths. This excludes a loss exponentially small in a fixed positive fraction of $V$ when $\beta\to\infty$, $s/b\to\infty$. It applies after any wait and does not require a lower bound on the overlap. It still allows a level of physical energy $\exp(-\sqrt V)$ on the test trajectory of TP104 §3.

[OW104](tensor104.md), [OF104](flags104.md) and [OS104](offset104.md) instead compare the fixed-duration norm directly to the maximal correlation of two finite records. They keep arbitrary side growth and independent origins. The estimate for marked boxes is in operator norm. No assumption that the exceptional event is rare under each test separately is needed. [RC104](cubature104.md) gives independent positive integration bounds for the full heat and the relative loss, with explicit distinction between data requiring the actual vacuum and a larger finite table. The remaining row count is exponential.

## A relative bound inside the rare cut

Use [OS104 §§2–3](offset104.md) throughout the following argument. Here $a$ in (3) is the number of private readings.

### No fixed link is required even under a rare success

Let $j\ge3L$, $C,p,\phi$ as above and write $g=E[\mathbf1_C\mid X_L]$ as a function of a row. Put $g_i=g(X_i)$. For the stationary row transition $P$, reflection and conditional independence give
$$
 \langle g,P^{j-2L}g\rangle=p(1-\phi),\qquad \|g\|_2^2\le p.
$$
Consequently $E(\mathbf1_C-g_L)^2\le p\phi$, and $E(g_L-g_0)^2\le 2p\phi$ since $0\le P\le I$ and $L\le j-2L$. For any event $W$ of the repeated readings of this strip satisfying $E[|FH|\mathbf1_W]\le\delta$ for every unit exterior pair as in (2), one has
$$
 \boxed{\quad \Pr(W\mid C)\le4\delta+4[1+(1+\sqrt2)^2]\phi .\quad}   \tag{5}
$$
Indeed the part with $g_L,g_0\ge1/2$ costs at most $4E[g_Lg_0\mathbf1_W]\le4p\delta$. On the remaining part of $C$ one squared error from $\mathbf1_C$ is at least $1/4$. Use the two displayed estimates and the triangle inequality. This also works if $C$ uses one of the repeated readings. In particular take $\delta=(6/b+z)^a+a e^{-L}$ in (3). Along a collapsing sequence no prescribed link need occur in every successful reading of the rare cut. This does not dismiss a random location chosen after seeing the records.


A simultaneous version is useful. For any $M$ prescribed links, apply (5) **once** with $W$ the union of their repeated-inclusion events. Its $\delta$ is at most $M[(6/b+z)^a+a e^{-L}]$, while the coefficient of $\phi$ stays fixed. Thus if this product and $a\phi$ tend to zero, given one success, all $a$ same-strip readings succeed with probability tending to one and have no member of this list in their common intersection. This follows by OS104 (4) and a union bound on failed readings. Taking $M$ equal to the number of links requires the displayed growth condition. A redundant common bit is still possible.

**Decision.** Prioritize the two independently placed records over further optimization of the volume exponent. At $aj\to D>0$ (now $a$ is spacing), $a\downarrow0$, $as\to\infty$ in OS104's regime, bound from below the chance of disagreement of any two cuts relative to their smaller mass. First compare the joint law of two different origins conditional on a success, using the same underlying path and the signed change when one whole overlapping region is resampled. A disjoint-coordinate argument alone fails by the redundant bit. A positive lower bound must apply to arbitrarily small mass. Keep TL104 (16) as the competing path estimate. Its two-sign mixed covariance still needs cancellation before an absolute value. For [GA30](activation30.md#limits-and-discrimination) at $aB\sim C_*\log(as)$ even a single invisible level can escape the log allowance. A massless Bose gas fails that allowance.

## Calibration and adverse evidence

* [MC104](match104.md) removes a logarithmic loss in the conditional action variance. It excludes a $t^{-8}$ profile at the tested pressure normalization on the phase inputs. It permits a zero-edge mixture. The pressure-mean input for the frequency of exceptional couplings does not remove them along a chosen sequence.
* [WC104](wick104.md) gives a nonzero ordered scalar limit directly from Wilson at $m=1/a\to\infty$, $m=o(\beta^{1/12})$ on the indicated infinite-volume inputs. The point return $9/(\pi^4t^8)$ forces zero edge in this ordered completion. Its vacuum simplicity says nothing about additional sectors in a larger theory. Retire this calibration for a massive construction. Probe the twice-differentiated term in WC104 (6) using paths starting a distance comparable to $m$ from the marks and moving in time first, so a derivative centered at a different marked time has an extra summable spatial decay. No enlarged interval is asserted.
* [OA104](other104.md) and [AN104](annulus104.md) replace a fixed-window test by a weighted sum and permit the same random mask on either side. AN104 keeps the farther exterior. [RS104](critic104.md) shows exactly how a local positive time transfer can hide a bit from all fixed windows with a growing coupling. This comparison changes the spatial interaction. Continue CP103 only with a bound on the redundancy of farther readings. The entropy-only box approach also faces [FC73](faces73.md).

## Reading and recovery

Continued the slow-sector record through fdd4cfbc9 alongside the [separate spatial work](sources103i.md). Both round 59 notes, scripts and outputs were present at c4445f5e0. The OpenAI primary passages on Euclidean, arithmetic, adelic and simultaneous comparisons and the Dedekind application are located in [OW104 §5](tensor104.md). The distinct November Alpöge outline and lift arguments, common period and multiplicity and the separate December project-zeros modules, with mirror and verification limitations, are located in [TL104 §6](theta104.md). Neither is a Wilson input. Additional primary comparisons are recorded in OA104 and MC104 with the hypotheses that change. The candidate bounds, finite tests and failure cases are in the linked notes. No arithmetic theorem, computation or same-lineage review supplies the physical estimate.

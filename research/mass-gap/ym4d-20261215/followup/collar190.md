# CL190. Slow conditional updates on a random Wilson collar

25 December 2026 UTC. Working supplement to [KB190 §§1,4](critic190.md). No independent verification. Use the same ordinary four-dimensional Wilson tori, box $B$ of $L^4$ vertices, partial gauge invariance and **sum** of heat-bath residuals. Write $g(B\mid\xi)$ for the Rayleigh infimum at one specified exterior $\xi$, so that $g_L$ is its infimum over exteriors. Take $L\ge6$, $\beta\ge1$ and all torus lengths at least $2L+2$.

There is an absolute $C$ such that for the exterior marginal of the ordinary unpinned law,
$$
 \Pr_\xi\{g(B\mid\xi)\le C/\beta\}
        \ \ge\ 1-\exp[-c L e^{-C\beta}].                           \tag{1}
$$
More generally except on a set of probability at most $\exp[-c L e^{-C\beta}]$ there is a centered conditional **subspace** of dimension at least $c L e^{-C\beta}$ with that Rayleigh upper. Constants may change. This is a probability statement at the original coupling, without an assumption on correlations in the exterior. It permits the side to diverge first. It also gives a short proof of the worst-boundary (3) of KB using noncentral pins. KB's construction gives an obstruction with the additional central constraint.

## 1. Cancel the staples of a boundary vertex

Use vertices $0,\ldots,L-1$ in each axis. Choose $v=(i,0,0,0)$ with $1\le i\le L-2$. Five internal links meet it, two along axis 1 and three pointing inward along axes 2, 3, 4. The former each have three outward staples and the latter each have two. Only the plaquettes with a single internal edge enter this count. The other affected faces are fully internal.

Fix outward crossing links at the identity. Each parallel exterior mate then determines exactly one staple independently as in KB §3. Use values $1,\exp(2\pi X/3),\exp(-2\pi X/3)$ for the three mates in each triple and $1,-1$ in each pair, for a fixed unit imaginary quaternion $X$. Either invert individual mates as required by orientation or write the linear term as a dot product in the common positive-edge coordinates. The total field from the exterior on every one of the five edges vanishes. At these pins the conditional measure is invariant under single-vertex gauges at $v$, regardless of the other exterior links. Indeed those gauges preserve all internal face costs, and the external terms involving these five links sum to a constant.

Let $E_v$ require just the indicated mates and crossing links within round distance $1/\beta$ of their prescribed values. For all $\xi\in E_v$, after any gauge rotation at $v$ the log weight changes by at most an absolute constant. Each staple moves by at most $3/\beta$ from its prescribed value by bi-invariance and the triangle inequality. Only twelve exterior faces are involved.

## 2. More than one chosen vertex

Use indices $i$ with stride four, giving $M\ge c L$ vertices. The required exterior lists are disjoint and the stars of internal edges are disjoint. For a fixed exterior keep every successful vertex, their number $m$. On each use as $f_v$ the real part of its internal link in direction 2. Both endpoints are on the boundary. Each reading is therefore allowed under the interior gauge restriction. Center with respect to the true conditional law.

For any real coefficients $b_v$ one has
$$
 \operatorname{Var}_{B\mid\xi}\Big(\sum b_v f_v\Big)
                   \ \ge\ c\sum b_v^2 .                            \tag{2}
$$
Indeed begin with an actual conditional draw, apply independent Haar gauges at the selected vertices, and bias the product Haar law of these rotations by the ratio of the rotated to original Wilson weight, normalized over the rotations for that draw. This update preserves the conditional law. To check it, Haar-average the starting integrand over the same group orbit, using invariance of product link Haar. The normalized orbit average depends only on the orbit, and its denominator cancels the orbit integral of the starting density. The biased rotations are conditionally independent since the internal faces are unchanged and each affected exterior face uses only one selected star. Each rotation density relative to Haar has an absolute positive lower bound, even for large $m$. Under one Haar rotation the link is uniform, with real-part variance $1/4$. Taking the infimum over constants preserves the variance comparison. Conditional variance after the update gives (2).

On the other hand the sum of the squared update residual norms of this linear combination is at most $C\sum b_v^2/\beta$. Each residual sees only its own coordinate. The bound for that coordinate is [KB190 §4](critic190.md), since it has a second internal neighbor on a common face. This proves the claimed subspace estimate on each such exterior.

## 3. Actual probability and limitation

Condition on all other links outside one prescribed list, even allowing all the internal links to be given. Its conditional density relative to product Haar is bounded below by $e^{-C\beta}$ by bounded incidence, and the product of the Haar ball volumes is at least $c\beta^{-C}$ by the round three-sphere volume element. Absorb this factor into $p=e^{-C'\beta}$. Conditioning down to earlier events in the list retains the lower bound $p$. Thus $E e^{-m}\le (1-p(1-e^{-1}))^M$ by revealing in order. Markov's inequality at $m\le Mp/2$ proves (1) and the dimension assertion with an adjusted constant.

The quotient is of order **at most** $1/\beta$, independently of the number of selected sites. In fact for exact cancellations at all selected vertices, independent Haar gauge rotations make their selected links independent and uniform. Their variances add and their update costs add as well. Each cost for the real coordinate is at least $c/\beta$ there. Given the complement its tangent variances for tilt $t\le6\beta$ are $E(1-(u\cdot n)^2)/3\ge c/(1+t)$ where $n$ is the tilt direction, by integrating the scalar density of KB §4 over $1/(4t)\le 1-u\cdot n\le1/(2t)$ for $t\ge1$ and comparing with Haar below one. Average the coordinate's projection on this tangent space. The conditional field transforms under the same left rotation as the link, so its nonzero direction is isotropic on that event. At zero field the variance is $1/4$. Consequently counting or summing these particular directions cannot produce a rate of order $L^{-2}$ when $L\gg\sqrt\beta$. The test threshold at those lengths remains open. These exterior gauges are not a claim about extra vacua, matching or physical transfer energies.

The construction uses only the Wilson boundary geometry and one-link estimate just stated. [Finite control](checks190/collar190.py) checks the exterior incidences, mate uniqueness, exact cancellations and failure after removing one mate. It does not infer (1) from simulated probabilities.

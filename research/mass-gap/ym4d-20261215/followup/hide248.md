# HM248. The price survives hiding the axes and every lift

28 December 2026 UTC. Use the stationary normalized Wilson SU(2) law and either endpoint weight of [AD248 §1](adj248.md), with precisely its parameters, geometry, mesh, sources and hypotheses. The following concerns **marginal** overlap on adjoints. All quaternion signs, Gaussian seeds and auxiliary choices are discarded before the test.

## 1. Statement

Let $Q$ denote that law. Choose an arbitrary joint distribution, independent of the input trajectory, of a nonempty set of slots and all their settings (admissible source locations, rotation signs and interpolation Gaussians, even with a different distribution on these vectors). Use the *same* interpolation vectors within a slab, with the AD248 fixed mesh and reserved routes. Apply the commuting changes once at each chosen slot, and call the resulting law $Q'$. Let $A$ retain all adjoint links of the intermediate $B$-slabs, and $\mathcal H$ denote affinity $\int\sqrt{d\mu\,d\nu}$. For $D=s^2\log(2\beta)$ and $N$ slots,
$$
              \mathcal H(Q_A,Q'_A)
                 \le C\sqrt{N S^2}\exp(-c D).                     \tag{1}
$$
If one slot is always active it suffices to observe **just its slab**, and $N$ may be omitted. With that slot alone and the original randomized settings of AD248 the same affinity is at least $e^{-CD}$. Indeed its full labeled affinity is $E\exp(-\Delta_i/2)\ge\exp(-E\Delta_i/2)$ by Jensen and AD248 §5. Forgetting data increases affinity.

Thus at logarithmic running on polynomial sides this family of randomizations still gives vanishing overlap while the intervening adjoints are visible. This is stronger than testing a single deterministic change with its auxiliary record retained. It does **not** bound overlap from above after deleting the intervening adjoints in [CP247 (7)](attack247.md). Both short adjoint records are pointwise unchanged by design.

## 2. Keep isolated groups of four links

First fix an active slot, its source and rotation sign. Keep the randomness of all other settings. We use faces in this slab strictly away from its ends. As in AD248 §5 take normal links in nonreserved $y$ planes on the dual flow shells $10M\le j<S/2$. Each such edge $e$ is a terminal edge of a normal face in the calculation of [OT44 §2](outside44.md). Use that face as a group, with its four links free. The shell sine sum there gives a list of groups with total $\sum \sin^2\phi_e\ge cD$. All their links are unread by every multiplier of the inverse map. The reserved routes use reserved planes, and the replacement trees read other normal links only inside their protected rectangles. On touched faces all noncentral rotations have angles of absolute value at most $1/100$ for large $\beta$, by the $1/j$ current bound. Central factors cancel facewise there, since every stack is remote. Distinct slots have disjoint rotation neighborhoods.

Color this list with boundedly many colors so no two groups in one color share even a touching face. This is possible by bounded incidence, counting repeated groups separately. Keep a color retaining at least a constant fraction of the sine sum. Call its link set $U$. There are $n_0\le C s^2 S^2$ groups. Every link in one group has a private face, for example its incident square in the forward $y$ direction, containing no other free link. Let $C_0$ be **all remaining slab adjoints**.

For each fixed setting the inverse change is the AD248 formula with opposite angles and the same central seam. Its multipliers on all touching faces are determined by $C_0$ and the settings. They use the output field, since transported directions are invariant under the change. They never use a sign of a retained lift. Use adjoint transports throughout and fix ties in the transverse repair on adjoint data. In particular, conditional on all links off $U$, original and image laws on $U$ have product densities over groups with respect to probability Haar. For the image use the Wilson factors on touching faces computed after the inverse. The global Haar Jacobian is one. No untouched face in that inverse reads a link of $U$, and the two Perron ends, half weights, divisor $\lambda^{m+d}$ and optional endpoint factors are unchanged or exterior.

## 3. Removing signs without counting every sign list

A group is defective when some touching face on the **input** has chord from identity larger than $1/100$. This includes private faces. In either experiment the submass with more than $K=\lceil D/\beta\rceil$ defects is at most $C e^{-cD}$. For each specified $a$ groups choose one violating face in each. These are distinct. The moment [ST227 (2)](tilt227.md) gives cost $e^{-c\beta a}$ including the bounded choices. For optional endpoint weights replicate the marked segment and its reflection as in CP247 (8). The same bound to power $2l$ holds on the normalized trace with $2l$ disjoint copies of the specified failures. Take roots through periods divisible by eight at fixed cutoff, pair with the two absolute endpoint units and divide by $Z_f\ge1/2$. Then sum over $\binom{n_0}a$ choices with $a=K+1$. Since $n_0/K\le C\beta^2$, the entropy is $O(K\log\beta)=o(D)$. The same bound counts all lists of at most $K$ defects. In the asymptotic regime $n_0\ge cD$.

Compare any two remaining submeasures specified by their respective defect lists. Forget all groups in the union of the two lists, keeping $C_0$ fixed. This can only increase affinity. At least $c'D$ of the sine sum survives, since $2K=o(D)$. The remaining groups are good on both sides. In an output good group every touching face has chord less than $1/10$ by the angle bound. The same holds in the original experiment.

Here is the sign bookkeeping at fixed $C_0$. Choose canonical lifts of its observed links. For each free link choose the lift $u_e$ of its adjoint making its **private** face trace positive in this canonical frame, resolving zero arbitrarily. On a good group this represents the observed adjoints injectively. Let $b_e$ be the unit staple of the private face in that frame, so $|u_e-b_e|<1/10$. For every touching face $p$ define $\epsilon_p$ as the sign of the real part of its canonical product with all free links set to their $b_e$. This depends only on $C_0$. It equals the sign of the real part with the chosen $u_e$, since replacing at most four factors changes the chord by at most $4/10$ and the latter absolute real part exceeds $1-(1/10)^2/2$.

For **fixed actual exterior lifts** let $s_e$ be the product of their signs relative to the canonical ones on the other three links of the private face. Positivity there forces the actual free link to be $s_e u_e$. Thus the product of all relative signs on any touching face is $\epsilon_p$, by positivity there too. This product, with free signs $s_e$, is determined by the exterior lifts alone. An incompatible exterior gives zero good submass. Otherwise change free variables by $s_e$ on the **entire Haar domain before restriction**. The original conditional law now has density proportional to
$$
 \exp\big(\beta\sum_{p}\epsilon_p\operatorname{Re}P_p\big),
$$
on the remaining groups with canonical exterior, summing their touching faces. The image law uses the identical signs with $P_p$ replaced by the product after the inverse rotations. Discarded groups integrate independently. Consequently, in the common injective lift of the observations, the good submeasures are dominated by these **unrestricted, individually normalized** densities. No multiplicity $2^{|U|}$ occurs. This step would fail if one normalized again after requiring goodness.

After disintegration against the full exterior marginal on each side, the original dominating conditional density is therefore one fixed product $p_0$ and the image dominating density a mixture of products $p_g$ over settings $g$. The mixture weights can depend on $C_0$. Use the full exterior marginals because the restrictions only reduce submass. These comparisons use no derivative of an indicator.

## 4. Conditional affinity and a common cover for all directions

At fixed $C_0,g$ interpolate the two log densities linearly and take the log integral. Its second derivative is the variance of the log ratio. The mixed derivative proof of OT44 §2 gives
$$
          (\log\int p_0^{1-t} p_g^t)''\ge c\sum_e\sin^2\phi_e\ge c'D.
$$
Indeed each free link has conditional linear field at most $6\beta$ in norm. A pair of different links on the chosen square belongs to no other common face. The two mixed derivatives in OT44, on the terminal pair and on the terminal and neighboring link, control the squared imaginary multiplier on the designated terminal edge. The common factor $\epsilon_p$ multiplies both products by the same sign and leaves their squared derivative norms unchanged. Use the affine variance estimate twice and add over independent groups. The normalization constants disappear under differentiation. Both endpoint values are zero, so the conditional affinity is at most $e^{-cD}$.

Small individual affinities do not suffice for an arbitrary mixture. In this problem all the relevant noncentral multipliers, including neighboring reserved ones, are rotations about normalized **linear** functions of the seed vector at fixed exterior. Indeed [VT44 §3](vortex44.md) uses deterministic corner weights and fixed adjoint transports on that exterior. Reserved axes normalize the parent and then use fixed transports. The protected repair cannot enter the touching faces. Zeros use its prescribed fallback. All ancestors lie within distance $O(S)$ in both normal coordinates, by summing the nested mesh lengths. There are only $O((s/S)^2)$ coarsest vertices in this window, including the transverse directions. Thus at most $d_*= \lceil C s^2/\beta\rceil$ real variables control all such multipliers.

Use $\eta=\beta^{-4}$ and an $\eta$-net of the unit sphere with at most $C\eta^{-2}$ points by disjoint cap area. For every controlling linear three-vector retain the signs, including zero, of its dot products with every net point. This distinguishes zeros and separates any normalized vectors more than $2\eta$ apart, by testing near the unit direction of their difference. There are at most $n_*=\lceil C' s^2\beta^9\rceil$ hyperplanes. Pad the dimensions and count if needed. The number of sign patterns is at most
$$
 \sum_{i=0}^{d_*}2^i\binom{n_*}{i}
 \le (2e n_*/d_*)^{d_*}
 =\exp(O(s^2\beta^{-1}\log\beta)).
$$
For a face with $j$ independent active equations choose them first, then count open regions in dimension $d_*-j$ cut by the remaining hyperplanes. Adding a hyperplane creates at most the number of regions on it, giving the usual partial binomial sum by induction. Sum over $j$ and use the binomial identity. Identically zero forms require no hyperplane.

Within one pattern the normalized densities have log ratio bounded in absolute value by $C\beta\eta s^2 S^2=o(D)$, by telescoping the changed products and allowing the same change in their normalizers. Choose any representative in each nonempty class. The conditional mixture is bounded pointwise by $e^{o(D)}$ times the sum of representative densities. The square root of the sum is at most the sum of square roots. This gives $e^{-cD}$ affinity again with a reduced constant, uniformly in $C_0$. No measurable choice across fibers is required for this bound on a number.

Integrate using Cauchy on the two exterior marginals. Sum over the $\exp(o(D))$ pairs of defect lists by the square-root inequality, paying at most the square root of the tail mass on each side separately. Finally partition the settings by the first active slot in fixed order, its placement and sign. There are $O(NS^2)$ classes, with weights summing to one. For each comparison retain only that slab, then sum the square roots of the weights by Cauchy. This proves (1). No entropy of unused choices was paid.

## 5. Reassessment

For $l$ independent full experiments the affinity in (1) is raised to power $l$. Reusing an entire setting or field in all copies need not give this product. The estimate uses no independent sampling of the conditioned fields. The number of sign patterns prices resolution after conditioning, as distinct from a rank bound for a common label. The loss on hiding the continuous seeds is subleading here because the sample at fixed exterior uses only $O(s^2/\beta)$ controlling coordinates. This is a further test of the common and private data distinction in [RP248 §6](row248.md).

**Decision.** Retire mixtures of these moves as a source of appreciable full intermediate-adjoint overlap at the stated scaling. To reverse the decision one needs a different comparison, for instance integrating out the tested normal groups *before* taking the square root. In CP247 write $\mu_\pm$ for the two sublaws of the short ends with decoded sign $\pm1$. Their affinity is $E\sqrt{p(1-p)}$, so its square is at most $E p(1-p)$ and it is at least $2E p(1-p)$. Seek a lower there after true integration of the intervening trajectory. CP247's independent increments give $E p(1-p)=(1-e^{-2jg(m-16k)/m})/4$ for weight $j$. This discriminates fixed $g>0$ from $g=1/m$ at $k=o(m)$. The present upper does not decide either case on those ends. The neutral loss, physical heat upper [GA30.5](activation30.md#limits-and-discrimination), interacting match, unselected vacuum uniqueness and physical gap remain open.

[Finite diagnostics](hide248.py) cover the private-face relabeling, mixing, sign arrangements and rate discrimination. See AD248 for searches and related comparisons. Same-family argument only.

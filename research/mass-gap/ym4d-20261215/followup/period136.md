# UR136. Losing cancellation by revealing unordered Wilson links

21 December 2026 UTC. Working proof for [LC135](local135.md) and [ST134](stopped134.md). We test a way of producing many exchanges on one common period. The ordinary signed estimate remains open. Even a single remote link with exactly zero predictive value becomes informative when these data are shown. The **upper bound obtained by conditioning on unordered interior links fails maximally** along weak bare coupling, even with a growing number of independent completions, with the true prefixes and with clipping in its original place.

## 1. The attempted comparison and the obstruction

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $H_p=\beta(1-\operatorname{ReTr}U_p/2)$, period $n$ divisible by four, spatial side $s=2n$. Both spatial half weights, time links, gauge projection and the actual Perron normalization of the full transfer are retained. Write $Y,X$ for the spatial rows at $0,n/2$. Let $n,\beta\to\infty$ with $\log\beta\le C_0 ns^3$. Take
$$
                 2\le r=o(\sqrt\beta).
$$
At each tested link $U$ of $Y$ with strict prefix $z$, use the original field as copy 1. Given $z$ add $r-1$ **independent conditional ordinary circles** with exactly that prefix and no remote pins. In copy 1 let $X$ retain its original value. Here and below projections are computed in the joint experiment with $X$ random before disintegration.

Let $B$ give, separately at each link **other than the spatial links of $Y$**, the unordered multiset of the $r$ values. This includes time links touching $Y$ and spatial links of $X$. No copy labels are given. One may replace every value by its cell in a common finite Borel partition of maximum chord diameter $\delta/\sqrt\beta$, and independently erase each entire multiset with probability $\rho$, recording the erasure. We allow $\delta,\rho\to0$ at any speed including exact, unerased readings.

For laws $P,Q$ put $D(P,Q)=\int (p-q)^2/[2(p+q)]$ with densities in a common dominating measure, zero on double zeros. Write $P_{X,B},P_B,P_X,P$ for the conditional laws of $U$ in copy 1 given $z$ and the indicated additional data. Define
$$
 \begin{split}
 w_i(z,X)&=E[D(P_{X,B},P_B)\mid z,X],\\
 \widetilde P_X&=E[P_B\mid z,X],\\
 v_i(z,X)=D(P_X,P)&\le4\{w_i(z,X)+D(\widetilde P_X,P)\}.             \tag{1}
 \end{split}
$$
Indeed joint convexity gives $D(P_X,\widetilde P_X)\le w_i$. Then use the Hellinger triangle and $1-\int\sqrt{pq}\le D\le2(1-\int\sqrt{pq})$. The additional term in (1) accounts for changing the distribution of the observations. The first term alone obeys, for the triangular order below,
$$
          \boxed{\qquad E_{\rm ordinary}
            [1\wedge\textstyle\sum_{\rm triangular}w_i(z,X)]\ \longrightarrow\ 1 .\qquad}       \tag{2}
$$
Only the original history chooses all the $(z,X)$ in (2). In particular, even perfect treatment of the second term in this upper cannot give the $1/600$ test of LC135. This says nothing adverse about the **actual** $v_i$ after integrating the interior. For example, disclosure of $B$ can allow $X$ to identify which local field was used even if the remote signal itself is very small.

### A positive fraction of terminal links

Write spatial directions as $a,b,c$, with coordinates starting at zero. Use [CP110 §2](period110.md)'s tree of nonwrapping $a$ links, nonwrapping $b$ links on $a=0$, and the nonwrapping $c$ line at $a=b=0$. Read the three axial seeds. Complete the base $a=0$ by the two-dimensional triangular order. Propagate all $c$ links by $ac$ faces along nonwrapping $a$, and all $b$ links in even $c$ layers by $ab$ faces along nonwrapping $a$. In odd $c$ layers solve $b$ links at $a>0$ by $bc$ faces from the preceding even layer. Postpone just those with $a$ odd and $1\le a\le s-3$. All transverse links at $a=s-1$ are available, so propagate the $a$ wrap along the base tree before the postponed set.

This leaves $(s/2-1)(s/2)s$ terminal $b$ links. No two are in a common spatial face, since a parallel mate would be one step away in $a$ or $c$. Every one has all four spatial staples fixed by its own prefix, in any order within the set. The proof also works at any single gate with this property, including the last link of the original order.

## 2. Propagating one label at the true coupling

Fix such a gate. Its six staples $S_j$ are oriented to face $U$, so that $H_j=\beta|U-S_j|^2/2$ in unit quaternions. Let $S_0=S_0(z)$ be one known spatial staple, and $S_+,S_-$ the two temporal ones. For copy $j$ let $G_j$ be the recorded value of its $b$ link at the same spatial position in $X_j$, including the common erasure mark if erased. Thus its unordered multiset is in $B$.

Condition on $z,B,G_1$ and draw an independent posterior realization of the entire experiment. Use primes for this second realization. The following holds in the joint law, averaging over the true prefix.
$$
 \Pr\left(\max_{\pm}|S_\pm'-S_\pm|>3\delta/\sqrt\beta\right)=o(1).
                                                                    \tag{3}
$$
Only the staples of copy 1 occur here. The same conclusion holds with $X_1$ given instead, and for exact data even with just the half trace of one spatial plaquette in $X_1$ containing the designated $b$ link.

**Joint high-cost estimate.** For any finite set $J$ of distinct plaquettes in a single orientation, in one ordinary circle,
$$
       E\exp(\tfrac12\textstyle\sum_{p\in J}H_p)\le C_1^{|J|},
                   \qquad C_1=C\exp(6 C_0).                         \tag{4}
$$
Extend CP110 (2) by weakening all of $J$ to half coupling. In the first in-plane direction of length $l$, the changed steps $A_k$ can all differ. Each is positive semidefinite by the crossing argument there, with the unchanged tangential halves. Schatten Hölder bounds $\operatorname{Tr}\prod_k A_k$ by $\prod_k(\operatorname{Tr}A_k^l)^{1/l}$. This repeats each individual slice pattern, counting it with weight $1/l$. Repeat in the other in-plane direction, then the two transverse directions where each slice multiplier $M_k$ gives $A_k=D^{1/2}M_kD^{1/2}$ for the unchanged transfer $D$. Cyclicity gives the desired partition. At the end the fraction of the weights with the orientation fully weakened is $|J|/(ns^3)$. For those partitions the ratio is bounded by $Z_{\rm path}(\beta/2)/Z_{\rm path}(\beta)\le C^{ns^3}\beta^6$ for the unnormalized full partition by the tree estimate in CP110. This proves (4). In particular all specified faces having $H>L$ costs at most $(C_1e^{-L/2})^{|J|}$. We use this on **one** posterior copy after averaging its data, when its law is exactly ordinary. No uniform assertion at imposed prefixes or conditional independence of its faces is needed.

**Mixed faces.** On a $bt$ plaquette away from $Y$, take one value from each original link multiset, counting the underlying labels before rounding. Consider any nonconstant label pattern containing label 1. Among four cyclically consecutive edges at least one label change occurs at a free vertex. Rotating that vertex in one of the two incident copies by independent Haar inserts a single Haar factor in the mixed product. The law given $z$ permits these rotations. Its distance from the identity is at most $C\sqrt{L/\beta}$ with probability at most $C'(L/\beta)^{3/2}$, for $L\ge1$. On vertex-disjoint faces the bound multiplies by using distinct independent rotations, even with the same label choices. Sum over at most $4r^3$ choices per face. The requirement of an incoming edge of label 1 saves a factor $r$. This estimate is under the original law given $z$, **before** observing $B$ or $X$.

Call a face unusable if a multiset on it is erased, if its cost in posterior copy 1 exceeds $L$, or if some such mixed product in the original copies has chord distance at most $\sqrt{2L/\beta}+4\delta/\sqrt\beta$ from identity. On a usable face, if one edge of posterior copy 1 has the cell of original copy 1, all four do. Indeed choose original representatives of the posterior cells, using label 1 on that edge. The product changes by at most $4\delta/\sqrt\beta$ by quaternion isometry, so any change of label would have been excluded.

For $k$ specified faces in a rectangular $bt$ plane one of the four parity classes of face positions contains at least $k/4$ vertex-disjoint faces. On this class at least one of the three reasons for failure must occur at least $k/12$ times if all are unusable. By a subset union bound, (4), independent erasures and the preceding mixed estimate, the probability of this event is at most $3q^k$, where one can take
$$
 q=2\left(\max\{4\rho,\ C_1e^{-L/2},\ C r^3(L/\beta)^{3/2}\}\right)^{1/12}                       \tag{5}
$$
once the maximum is below one and $\delta\le1$. There is no product assumption between the three reasons. Take $L\to\infty$ with $Lr^2/\beta\to0$.

**Two strips.** On the positive-time arc take columns $-d,\ldots,d$ relative to the selected $b$ link, rows of faces from time $1$ up to $n/2-1$. Here $d=\lceil\log n\rceil$. The $b$ link in $X$ belongs to the middle face on the top boundary. The $b$ link in the upper temporal staple belongs to the middle face on the bottom boundary. These two boundary faces communicate by a side-adjacent path of usable faces except with probability
$$
                 O\left(\sum_{k\ge1} k(8q)^k+
                                 n\sum_{k\ge d}(8q)^k\right)=o(1).
                                                                    \tag{6}
$$
To see the separation, split the outer boundary into two arcs at the midpoints of the target outer edges. If either target square is unusable it already meets both arcs. Otherwise color the squares according as they are reachable from the first target through usable side-neighbors or not. If the second target is unreached, take the graph of interior grid edges separating unlike colors. At interior vertices it has even degree by cyclicity. Boundary vertices of odd degree occur precisely where the boundary color changes. Their number on **each** arc is odd since its ends have different colors. By the degree sum in each component, some component meets both arcs. Along a path in it choose for every edge the incident unreached square. It must be unusable because the other square was reached. Consecutive choices touch at least at a corner, giving the required chain. Removing loops from the unusable chain gives distinct squares, at most $8^{k-1}$ paths per start for $k$ squares. When $k<d$ its start along the first arc is within $O(k)$ of a target by the rectangle geometry. Otherwise use $O(n)$ starts. Equation (5) gives (6). The widths fit without wrap for large $n$.

Thus except for (6) and erasure of $G_1$, the upper $b$ link has the original cell in the posterior. For the remaining terminal face touching $Y$, its fourth link $U'$ is **not observed**. Use the known $S_0$ in its place. Unless the closing face or terminal face in posterior copy 1 has cost above $L$, the resulting product lies within $2\sqrt{2L/\beta}$ of identity. Apply the same mixed-face bound to the other three links with the upper edge anchored at label 1. Any change among these three has a transition at one of the two vertices off $Y$. With the rounding included this exception costs at most $C r^2(L/\beta)^{3/2}$ plus $2 C_1e^{-L/2}+3\rho$. No free rotation at a pinned vertex was used. Repeat on the negative-time arc to prove (3).

For exact data, the labeled half trace identifies all four corresponding links in the multisets on its spatial face almost surely. Each other choice uses a link value from a different copy. Conditional on all other free values, its half trace has no atom by the positive Haar density. Take a finite union. This gives the same starting edge for the trace version of (3). The argument for the full $X_1$ uses the labeled starting edge directly.

Consequently it suffices even to disclose the $O(n\log n)$ link multisets of these two strips and terminal faces, adding the designated remote plaquette for the trace version. The same proof works if the remaining off-$Y$ multisets are disclosed too. In the exact case (3) is also an obstruction to **arbitrarily many successive permutations within these multisets**. Only the initial and final conditional marginals and the common observations were used. Independence between the original and posterior fields was unnecessary for this comparison.

## 3. The remaining conditional variation

Here is a lower bound in the true one-link law that shows why assignment of the two staples prevents a small upper via (1). Rotate the link and all its staples by the same right multiplication by $S_0^{-1}$. Thus the known closing staple becomes $1$. With $u$ this rotated link and $u_1$ one imaginary coordinate, use
$$
    F=\max(-1,\min(1,\sqrt\beta\,u_1/T)),\qquad
    \phi=E[F\mid\text{all other links}]
$$
for a fixed large $T$. In this frame the density is proportional to $\exp(\beta D_0\cdot u)$, $D_0$ the sum of the six rotated staples, by the original action. For any fixed $\eta>0$ one can choose $T$ and $c_\eta>0$ such that, uniformly for each terminal link and all large cutoffs,
$$
       \Pr_{z,X}\{\operatorname{Var}(\phi\mid z,X)<c_\eta\}\le\eta .
                                                                    \tag{7}
$$

**Proof.** Let $V$ be the $b$ link in the upper staple, one step off $Y$. It is free even given $X$. First require the costs of all faces touching $U$ or $V$ to be at most a large fixed $K$. By (4) this event has probability at least $1-\eta/2$ for a suitable $K$. Thus except on $\eta$ of $(z,X)$ its conditional probability is at least $1/2$.

Fix all links but $V$, including $U$, at an exterior admitting this event, and take a witnessing value $V_0$. Each rotated staple of $U$ is within $2\sqrt{2K/\beta}$ of $1$ there. Only $S_+$ among these six uses $V$, by an isometry of the unit sphere. Let the rotated $S_+$ range in either of the two chord balls of radius $1/(10\sqrt\beta)$ centered at
$$
             (\sqrt{1-\beta^{-1}},\ \pm\beta^{-1/2},\ 0,\ 0).
$$
Both images for $V$ have conditional probability at least $c_K>0$. In fact $V$ moves at most $C_K/\sqrt\beta$ from $V_0$, all six of its costs remain bounded by a constant depending on $K$, and its conditional normalizing integral in the cost convention is at most $C\beta^{-3/2}$ by retaining a single incident face. Each ball has Haar mass at least $c\beta^{-3/2}$.

In these two balls $D_0/|D_0|$ has first imaginary coordinate $O_K(1/\sqrt\beta)$ and $|D_0|=6+O_K(1/\beta)$. The mean of $u$ points along $D_0$, with length $1-O(1/\beta)$. Indeed integration against $\sqrt{h(2-h)}\,dh$ on $[0,2]$ at parameter $\beta|D_0|$ gives mean $h=O(1/\beta)$, where $h=1-u\cdot D_0/|D_0|$. This also gives $E[\beta u_1^2]\le C_K$. Consequently the two ranges of the conditional mean of $\sqrt\beta\,u_1$ are separated by at least $1/4$ eventually, using the change of at least $1.8/\sqrt\beta$ in the staple component before division by six. Clipping this variable to $[-T,T]$ changes its mean by at most $C_K/T$. Choose $T$ so the two ranges of $\phi$ remain separated by $1/(8T)$. Two independent $V$ draws at this same exterior give a strictly positive lower on the conditional variance of $\phi$. The good exteriors have conditional mass at least $1/2$ on the stated prefixes and pins. Total variance gives (7).

**Projection error.** Let $\phi_j,F_j$ denote these readings in the $j$th copy, and $\bar\phi=r^{-1}\sum_j\phi_j$. By (3),
$$
 \begin{split}
 E[F_1\mid z,B,X_1]&=\phi_1+o_{L^2}(1),\\
 E[F_1\mid z,B,G_1]&=\phi_1+o_{L^2}(1),\\
 E[F_1\mid z,B]&=\bar\phi+o_{L^2}(1).                              \tag{8}
 \end{split}
$$
For the first two lines all the conditioning omits $U$, so project $\phi_1$. Its conditional variance is half the mean squared difference on two independent posterior draws. In the exact case the two means agree on success in (3). For rounded cells, $|D_0|\ge5$ with probability $1-o(1)$ by (4) and the face chords. The two sums differ by at most $6\delta/\sqrt\beta$ on success. Along the segment between them the norm is at least four eventually. The derivative of the conditional mean of $F$ along a unit direction $v$ in $D_0$ is $\beta\operatorname{Cov}(F,u\cdot v)$, bounded by $C\sqrt\beta$ by the same estimate of $E h$. Thus the mean difference is $O(\delta)$ there. Boundedness handles the complement. These estimates are uniform in the gate. For exact data the first line holds also when only the one remote trace is added to $z,B$.

For the last line write the second projection as a common function $f(z,B,G_j)$ in each copy by exchangeability. The average of these $r$ values is measurable from $z,B$ because the multiset of $G_j$ is present. Exchangeability and the tower property identify this average with the last projection. Jensen gives at most the single-copy squared error for approximating $\bar\phi$. No error factor $r$ is needed.

**Conclusion.** Cauchy gives $D(P,Q)\ge(E_P F-E_Q F)^2/4$ for $|F|\le1$. Therefore
$$
 4w_i(z,X)\ \ge\
 E[(\phi_1-\bar\phi)^2\mid z,X]-e_i(z,X)
 \ \ge\ (1-1/r)^2\operatorname{Var}(\phi_1\mid z,X)-e_i(z,X),          \tag{9}
$$
where $e_i\ge0$, $\sup_i E e_i=o(1)$ over the terminal set, by (8), boundedness and conditional independence of the other copies given $z,X$. Thus each terminal $w_i$ is at least $c_\eta/32$ except on $\eta+o(1)$ of the true $(z,X)$. The expected fraction of exceptions in one history is bounded by the same quantity. With probability at least $1-2\eta-o(1)$ at least half the terminal gates meet the lower, so their sum exceeds one eventually. Send $\eta$ to zero. This proves (2) without independence between gate costs. The same lower survives replacing the added full row in $P_{X,B}$ by the single labeled trace for exact data, still averaging over $B$ at the original $(z,X)$.


### A zero signal with maximal clipped cost

Replace the observation $X$ in (1) by $G_1$, also replacing the averaging and change of law there by those given $z,G_1$. A vertex gauge at an endpoint of that single raw link in $X_1$ fixes every link of $Y$ and makes the raw link Haar. Its recorded cell and the independent erasure flag are therefore independent of $Y$. Thus the true $v_i$ for this test is **exactly zero**. Yet (2) still holds for the resulting $w_i(z,G_1)$. Use the second and third lines of (8) and the same proof of (7) with $G_1$ in place of $X$. A common erasure flag is independent of all the fields and does not disrupt conditional independence in (9). Use one ordinary history with independent observation coins for the gates. This control locates the loss at taking the conditional square before averaging over the observed multisets. The obstruction for the full $X$ and for the gauge invariant trace in §3 does not rely on mistaking a gauge label for a physical signal.

## 4. Costs, scope and next estimate

Each gate uses $r-1$ additional full conditional fields at the original prefix. The proof of (8) uses two independent realizations of the entire tuple given the **same** observations. Repeating one realization would give zero posterior variance spuriously. An independent tuple at a different multiset would include the variance of the conditional mean. One ordinary or prefix-pinned field can cost up to $\exp(12\beta ns^3)$ free-Haar rejection trials in mean, by the face range. For exact multisets on $h$ free links even listing all per-link assignments permits $(r!)^h$ choices before using the labeled data. Their weights require integration over all unobserved links. Equal weighting is unjustified. A third or later permutation maintaining the observations and the same posterior marginal cannot remove (3). These costs do not quantify alternative couplings that change the multisets. At the rounded resolution a net and nearest-center cells suffice with $O((1+\sqrt\beta/\delta)^3)$ possible reports per link before erasure, by the Haar volume of disjoint balls.

This obstruction does not apply to [PA122](tensor122.md)'s posterior on permutations of whole antipodes with interiors integrated, [WT126](cycle126.md)'s integrated records or [GS135](signed135.md)'s actual redraws of interior rows. [QS73](slabs73.md) conditions two fields to have the same individual reports on a strip, which differs from revealing an unordered list. The null control already fails as a test of mass. Independently, at $n\sim Am$, one extra binary level with physical energy tending to zero forces the original ST134 cost to have lower limit at least $(1-1/\sqrt2)/6$. The zero-deleted massless scalar at $s=2n$ forces at least $(1-\sqrt{1-e^{-\pi}})/6$ by its first oscillator. Both exceed $1/550$. Gauge rotations at the Wilson edge still give the same raw-link null test if an independent hidden factor is appended. A test of the full transfer must charge the factor separately.

**Next estimate.** Integrate the assignments before taking any norm. For example with $r=2$ write $a(z,B,X)=E[F_1\mid z,B,X]-E[F_1\mid z,B]$ and $b(z,B)=E[F_1\mid z,B]-E[F_1\mid z]$. For two **independent** tuples conditional on the same $(z,X)$ the mean of $(a+b)(a'+b')$ is exactly the squared signed forecast difference. In contrast, giving them the same $B$ sees (9). Test the distinct-multiset product for all the retained LC135 modes, keeping its density weights and clipping, or work directly with the integrated forecasts there. A Wilson upper at the required physical window, interacting matching and independent verification remain open.

## 5. Source checks and finite tests

Continued [the two arithmetic readings](reading-alpoge.md). Levent Alpöge's [outline](https://alpo.ge/remark.pdf), p. 1, p. 3 footnote 4 and p. 4 items 8–10, 12, 14–16, distinguishes the intended multiplicity of the chain from the norm and level costs, the divisibility estimates, a shared Bessel period and additional averaging. In the [November mirror][nov] the following passages were checked directly.

* Under Formalism/ThetaLiftIndependence, Statement.lean 10–45 keeps the intermediate weights and the product of the rung denominators. Its OrbitSum statement in 46–106 and the proof in ThetaOrbitSums/OrbitSum.lean 5–26 first use invariance on each orbit and then the stabilizer cardinality. This distinction matters here. The simultaneous permutation of all copies preserves the law given $z,B$, yielding the empirical average in (8) with **repeated** cells counted as often as they occur. Separate permutations at individual links preserve the data but can change the plaquette energies. The same averaging step is invalid for these separate permutations.
* Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 assumes a tower and three rung conditions and iterates to the last even level. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 multiplies the normalization factors before the summation, using decay hypotheses on both sides of the first lifting and then an exchange of finite sums. For the Wilson problem (3) limits what repeated assignments with a common observation can achieve. Its square-root scale comes from three free choices of labels and the three-dimensional Haar ball in (5), with no imported divisibility estimate.

Separately checked the December Alpöge–Anonymous–Claude [release inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), target table and build. In the [December mirror][dec], M40988.lean 12–36 gives the clipped integral and a separate truncated comparison. M71675.lean 30–48 includes weighted conditions alongside a rational approximation. M98999.lean 46–109 splits a large-prime tail from a change of argument and controls the shares in nonnegative terms. In (3)–(6) the exceptional face costs and the change in the ordered quaternion product due to cell diameters are charged separately. The arithmetic premises do not supply a Wilson assignment bound. Selected source readings only, without archive comparison or Lean replay.

Compare [Gandolfi, abstract and §§1, 3](https://arxiv.org/pdf/1804.04247) on active connections after folding two fields. Here label propagation is proved under the true continuous law by (4)–(6). [Hao Shen, Theorem 1.2](https://arxiv.org/pdf/2611.39042#page=2) allows arbitrary couplings in paired orientations with the others small for the indicated free-boundary trace correlations. That premise fails on the isotropic weak-bare-coupling sequence here.

[Finite checks](period136.py) verify the triangular order for four sides, the planar separation on all masks of two small rectangles, the untruncated two-ball center calculation by quadrature, and an exchangeable finite null example in which the label is independent of the sign before revealing an unordered list. The latter separates the squared conditional mean from the square after averaging, including repeated labels. These checks do not estimate Wilson heat.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

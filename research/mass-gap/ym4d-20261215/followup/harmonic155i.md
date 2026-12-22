# HC155i. Interior curvature decay with missing links on a pinned plane

22 December 2026 UTC. OpenAI Codex. Working proof. Use the free small-curvature gauge and the two linear estimates of [RC118 §§2–3](rare118.md), through the paragraph “Free gauge”. The variations used below have fixed boundary values in the chosen gauge. No change of variables in the integral and no determinant estimate from that paper are needed.

## 1. Deterministic statements

In an integer four-cube $Q_n=[-n,n]^4$ write $e(B)=(\sum_p|1-B_p|^2)^{1/2}=\sqrt{2H_n^B}$ for the Wilson field $B$. For a smaller concentric cube use $e_l(B)$. Prescribe all tangential links on the outer surface. In the disk version also prescribe all links on the central spatial disk except the edges of disjoint closed spatial cubes of a **fixed** side $h$ with disjoint one-step collars inside the disk. An empty family is allowed. Let $A$ be any field on $Q_n$ agreeing with the prescribed **disk** links, with no restriction on its outer surface. Write $\mathcal D$ for $H_n^B$ minus the minimum with the indicated constraints. In the ordinary version there is no disk constraint and terms in $A$ are zero.

For every $\xi>0$ there are $n_0,\epsilon>0$ and $C_{h,\xi}<\infty$ such that if $n\ge n_0$ and $e=e(B)+e(A)\le\epsilon$, for all $1\le l\le n/10$,
$$
 e_l(B)\le \big[C_h(l/n)^2+\xi\big] e(B)
                         + C_{h,\xi}\big(e(A)+\sqrt{\mathcal D}\big).  \tag{1}
$$
Here $C_h$ is **independent of $\xi$**, of the number of holes and of $n$. This separation of constants permits every action exponent below four. For the ordinary version one has the sharper error $C(e(B)^2+\sqrt{\mathcal D})$ in place of $\xi e(B)+C_{h,\xi}\sqrt{\mathcal D}$.

Use real counting inner products, imaginary quaternion cochains and $d$ for forward coboundary in every degree. Write $b$ for principal logs of $B$ in the free gauge, so
$$
 \|b\|_4+\|db\|_2+\|b_{\rm tan}\|_{3,\text{disk}}\le C e(B).
$$
The trace bound follows as on the outside in RC118 (3), by telescoping on the two half boxes, using $\|\nabla b\|_2+n^{-1}\|b\|_2\le C e(B)$. In particular $f=db$ differs from the array of gauged plaquette words minus one by at most $C e(B)^2$ in second norm. This uses the four-letter Taylor estimate and bounded incidence. The gauge is only a coordinate choice. The allowed competitors must keep the transformed pins exactly.

For every log variation $u$ zero on the prescribed links,
$$
 |\langle f,du\rangle|
       \le C\big(e(B)^2+\sqrt{\mathcal D}\big)
                             \big(\|u\|_4+\|du\|_2\big).              \tag{2}
$$
Normalize the last factor to one. The first derivative of the word array at $b$ differs from $du$ by at most $C\|b\|_4\|u\|_4$ in second norm by the product rule. On $b+tu$ for $|t|$ small the second derivative array has second norm at most $C\|u\|_4^2$. The word array minus identity and its first derivative remain bounded in second norm by Taylor and the bound on $du$. Thus the second derivative of $H$ is bounded. Apply the two-sided variation at $|t|=\sqrt{\mathcal D}$ or take $t\to0$ at zero defect. The linear term differs from $\langle f,du\rangle$ by $O(e(B)^2)$, proving (2).

## 2. Linear projections and decay

Let $Q$ project in face space onto the curls of variations vanishing tangentially on the outer boundary and, in the disk case, on the **entire** disk. Every such curl $v$ has a primitive $u$ satisfying these conditions and
$$
                        \|u\|_4+\|du\|_2\le C\|v\|_2.                \tag{3}
$$
Choose a least second-norm primitive on the box, or separately in each closed half box. It is orthogonal to gradients of functions zero on the boundary there. Apply the relative estimate of RC118 (3). The tangential zero values agree at the join. In particular (2) gives $\|Q f\|_2\le C(e(B)^2+\sqrt{\mathcal D})$.

A closed face field $Z$ orthogonal to this range is harmonic componentwise in the interior away from the disk. Indeed $d^*Z=0$ on free edges, and $dd^*+d^*d$ on each interior component is the ordinary positive scalar lattice Laplacian, by cancelling mixed differences. Where the tangential disk faces of $Z$ are zero, this conclusion extends up to that patch from each half by odd reflection of the form. Reflect the two halves separately, making tangential face components odd and mixed ones even, placing a mixed face at time $t+1/2$. Closedness holds on each unit cube by reflection. At disk edges the tangential terms vanish and the two mixed terms in $d^*$ cancel. Vertical edges already have zero codifferential. Only statements at distance at least two from the other boundaries of the patch will be needed.

In a harmonic region of radius $k$, the central component is bounded by $C k^{-2}$ times the local second norm. To verify this, summation by parts against a squared cutoff times a scalar harmonic function gives the interior gradient bound $C k^{-1}\|Z\|_2$. On an edge use
$(v'-v)(\phi'^2 v'-\phi^2 v)=(\phi'v'-\phi v)^2-v'v(\phi'-\phi)^2$.
Apply the same argument to differences, shrinking by fixed fractions, up to order four. Point evaluation on an interval of length comparable with $k$ is its average plus a sum of first differences with coefficients of modulus at most one. Tensor the four identities on an interior box. The term with differences on $j$ axes is bounded by $C k^{j-2}$ times that difference norm by Cauchy. This proves the bound, with bounded $k$ covered by counting. Consequently a harmonic field as above with zero disk trace throughout a central patch of radius $n/3$ satisfies
$$
                \|Z\|_{2,Q_l}\le C(l/n)^2\|Z\|_2,\quad l\le n/10.    \tag{4}
$$
Also on any one-layer neighborhood of an interior disk set with patch margin $k$, the second norm there is at most $C k^{-1/2}\|Z\|_2$. Sum the squared point estimate using radius a small fraction of $k$. Each nearby face is counted at most $C k^3$ times since centers are in a layer. Reflection has multiplicity at most two.

Without a disk take $Z=(1-Q)f$ and apply (4) without reflection. Together with (2)–(3) and the word error this proves the ordinary assertion.

## 3. Extending the first field in the gauge of the second

We need an edge array $c$ on the **volume** such that
$$
 c=b\ \text{on the retained disk links},\quad
 \|dc\|_2\le C_h(e(A)+e^2),\qquad
 \|p\|_2\le C_h e,\quad p=(b-c)|_{\rm disk}.                        \tag{5}
$$
First align $A$ on each hole by gauges at its strictly interior vertices. Match a forest to $B$ attaching all those vertices to the hole boundary with one root per tree. Between boundary vertices use paths on the boundary displaced outward into the collar, with end steps. For adjacent boundary sites on a common face, push that edge out one step. Concatenate along the connected surface for any two sites. These paths have bounded length depending on $h$ and use only retained links. Each remaining missing link therefore closes against a common path through the forest and the collar. Contract this loop inside the enlarged spatial cube by coordinate squares. Its two holonomies differ in chord by at most $C_h$ times the sum of the face chords there in the two fields. Summing squares gives a bound $C_h e^2$ for the total squared link mismatch, since the enlarged cubes are disjoint. This comparison is invariant under common gauge changes on the disk.

Take free gauges of the two fields separately. Let $g$ on the disk take the free $A$ gauge to the aligned $A$ in the free $B$ gauge. Its edge differences have third norm at most $C_h e$ by the two trace bounds and the mismatch just proved, using $\|\cdot\|_3\le\|\cdot\|_2$. We record the uniform extension estimate
$$
                  \|\nabla\widetilde g\|_{4,Q_n}
                            \le C\|\nabla g\|_{3,\text{disk}} .       \tag{6}
$$
At height $j=|t|\ge1$ take the average of $g$ with tent weights $(2-\mathrm{dist}_\infty/j)_+$ on the disk, and normalize to a unit quaternion. Use $g$ at zero. The support is a clipped rectangle with order $j^3$ vertices and total weight of that order. Its mean oscillation is at most $C j$ times the average of the incident edge differences by coordinate paths. This is at most $C\|\nabla g\|_3$, so the tent average has norm above $1/2$ for small $e$ by bounded relative weights. For adjacent averages subtract the mean on a common clipped rectangle of radius $2j+3$. The same size and oscillation bounds apply. Normalized weights differ by at most $C j^{-4}$ on that rectangle by the Lipschitz cutoff and the bound on the change of their sum. For an edge reaching height zero use bounded paths directly.

Writing $b_0$ for the sum of incident absolute differences at each spatial site, extended by zero, each resulting edge difference at height $j$ is thus bounded by
$C\min(M b_0(x),\|b_0\|_3/j)$, with $M$ the maximal centered cube average. Normalization preserves this bound. Sum the fourth powers first in $j$, getting at most $C\|b_0\|_3(M b_0(x))^3$. The maximal third norm is bounded by $C\|b_0\|_3$. Indeed select disjoint witness cubes in decreasing radius for level $\lambda$, whose triples cover the centers. The number of centers is at most $C\lambda^{-1}\sum_{b_0>\lambda/2} b_0$ by truncation. Integrate against $3\lambda^2\,d\lambda$. This proves (6), including the height-zero edges by the third norm.

Use the extended gauge on the free $A$ field and take logs $c$. Their fourth norm is at most $C_h e$ by (6), the free estimate and the triangle inequality for chords. Taylor gives the curl bound in (5) since the exact plaquette chords have norm $e(A)$. All individual logs lie in a common small chart, so chord mismatch on the plane bounds log mismatch up to an absolute factor. This proves (5).

## 4. The cost of the free disk edges

Using reflection immediately on $f-dc$ would miss the tangential curl of $p$. Instead let $k=\lfloor\sqrt n\rfloor$ and choose a radius $t$ in $[0.36n,0.48n]$ so the part of $p$ within $3k$ of this radius has norm at most $C_h\sqrt{k/n}\,e$. This follows by averaging the squares, assigning an edge its maximum endpoint radius. Keep $p$ through radius $t$ and extend by zero everywhere else on the disk and off it, obtaining an edge cochain $p_0$. It is zero on the prescribed links. Put
$$
             Z=f-dc,\qquad W=(1-Q)(Z-dp_0),\qquad V=(1-Q)dp_0 .
$$
Both norms are at most $C_h e$ by bounded incidence. The field $W$ is closed, orthogonal to the projected range, and has zero tangential disk trace through radius $t-2$. In particular it satisfies (4).

Since $W$ is orthogonal to $Q$, $\langle W,V\rangle=\langle W,dp_0\rangle$. The part of $p_0$ at distance less than $2k$ from its outer radius costs $C_h\sqrt{k/n}\,e^2$ in this pairing by the selection of $t$. The remainder has curl within one layer of the plane and far enough inside the zero-trace patch to apply the layer estimate after (4). Thus
$$
               |\langle W,V\rangle|
                      \le C_h(\sqrt{k/n}+k^{-1/2})e^2 .              \tag{7}
$$
On the other hand $V$ is an allowed curl. Use the primitive $p_0$ minus the primitive of $Qdp_0$ from (3). Its fourth norm plus curl norm is at most $C_h e$. Every varied disk edge is unpinned and the variation preserves the outside. By (2) and (5),
$$
 \|V\|_2^2=\langle Z,V\rangle-\langle W,V\rangle
       \le C_h e\big(\sqrt{\mathcal D}+e^2+e(A)+n^{-1/4}e\big).      \tag{8}
$$
Finally $f=dc+W+V+QZ$. Bound $QZ$ by (2)–(3) and (5). Apply (4) to $W$ and the squared-root estimate (8) to $V$. For any $\zeta>0$, $\sqrt{e x}\le\zeta e+x/(4\zeta)$ for nonnegative $x$. Choose $\zeta$ small, then $\epsilon$ small and $n_0$ large. Include the $C e(B)^2$ error of the face words. This proves (1).

Only the ordinary estimate uses unconstrained stationarity throughout the interior. In the disk estimate the extra variation in (8) is essential. Relative coordinates tying the missing edges together would in general prohibit that variation. The constants in this disk proof are for fixed $h$. Independent review requested.

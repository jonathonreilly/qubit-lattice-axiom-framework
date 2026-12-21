# FB137. Two finite Wilson records detect the slowest neutral loss

21 December 2026 UTC. Working consequence of [CG137 §§4–6](period137.md), [GW122 (2)](gradient122.md) and [MB122 (5b)](match122.md). Same-family derivation, independent verification open. A finite record suffices even for unbounded normalized states. In particular the comparison below has **relative** error in a potentially vanishing loss. The upper on the actual record correlation needed for a gap is open.

## 1. The comparison

Take the stationary infinite-time Wilson SU(2) cylinder at even spatial side $s$, $V=s^3$, in four isotropic dimensions, Haar probability, face cost $\beta|1-U_p|^2/2$. Use $P$ for the Markov conjugate of the gauge-projected transfer with both spatial halves, all temporal integrations and the actual Perron normalization. In the real stationary row space let $\lambda$ be the top of $P$ on the centered gauge-invariant sector fixed by the eight spatial flat center flips. Take zero if there is no positive level there.

Use CG137 (8)'s size conditions, with at least three spatial boxes per axis. Set
$$
 t=\lceil h^2\rceil,\qquad d_0=4t+2,\qquad
 b=h\lceil (d_0+2)/h\rceil,\qquad
 L=h\lceil C_1 h\log(2\beta Vh)\rceil,\qquad W=b+L
$$
for a sufficiently large fixed $C_1$. The finite record $B_j$ of §2 uses only times $[j-W,j+W-1]$, including only links with **both endpoints** inside and independent local coins. Use translates of the same grid and disjoint coins on disjoint intervals. It requires $O(VW/h^4)$ coarse quaternions. The expected number of exceptional pins and the entropy of their generating flags are each $O_a(VW\beta^{-a})$ on the choices in CG137 (8). All exceptions remain in the observation.

For integer $u\ge2W$ let $r(u)$ be the supremum of the absolute correlation between centered, unit second-norm **neutral invariant** real functions of $B_0$ and $B_u$, with supremum zero for an empty family. Invariance means that evaluating on the gauge-transformed underlying field, or multiplying by a flat spatial sign throughout time, leaves the reading unchanged. Use the same coins in these invariance tests. Put $q=u-2W+1$, the distance of the nearest spatial rows. Then
$$
 \boxed{\quad
 \frac q u(1-\lambda^u)\ \le\ 1-r(u)\ \le\
           (1+C h\sqrt W/q)(1-\lambda^u) .\quad}                      \tag{1}
$$
Thus at $W=o(u)$ the two losses agree up to a factor tending to one, even if the initial neutral excitation has arbitrarily small overlap against prescribed probes. This compares the supremum over all record functions. Sparse recording alone does not reduce the supremum to a short list of bounded tests.

## 2. Keep the whole finite strip and make the cuts between boxes

Write the strip at $j=0$ as three disjoint lists of vertex layers
$$
 [-W,-b-1],\qquad [-b,b-1],\qquad [b,W-1].
$$
Partition time into consecutive boxes of $h$ vertices starting at $-W$. Use the spatial boxes from CG137 and the four-dimensional tree with time last. Use the construction of CG137 §5 **on this finite strip only**. Record every corner crossing for pairs of boxes within it, including between the three lists, the flags from internal links and faces and the indicated exceptional values in the rooted frames. Use no outside flag, no time link to an outside vertex and no face containing such a link. Each coarse product starts at one box root and ends at an adjacent root in the strip. The strip ends and the two internal cuts are box separators.

In the tree frame every corner product is a single prescribed crossing. For example the time product through the right internal cut starts at time $b-h$ and ends at $b$, using $h-1$ tree links then one crossing. Omitting this product would lose the frame estimate. In this frame it places no restriction on a **free** link a distance $h$ inside the central list. The same applies to every reported link in a rooted frame. Gauge transformations setting the tree to identity are made also on incident external links when the law is considered on the full cylinder. Equivalently integrate the exterior first. Its factors are functions of the two extreme spatial rows, invariant under their vertex rotations by the gauge-invariant Perron vector and spatial half weights. Tree values then integrate to one, including at those two ends.

Let $B=B_0$, let $Z$ be the pair of extreme spatial rows in these frames and let $C$ denote the central list with only temporal edges internal to that list. At fixed $B$ assign all temporal links crossing either inner cut to the corresponding buffer for integration. A mixed plaquette crossing this cut uses two such temporal links and the neighboring spatial layers. Spatial actions on a shared end can be put on either side once. The CG137 flag construction leaves only one-coordinate cap constraints and smooth local factors on remaining variables. In particular it does not leave a moving plaquette cutoff. A rejected face has all its arguments pinned. The reference for a free crossing is fixed by $B$. No observed product depends on any field outside the strip.

At fixed $B,Z$ the interior log-density curvature bound CG137 (9) holds on its product of free balls. In a buffer integration further fix $C$. The same bound holds there since the variations are extended by zero on the rest of the strip. In particular one does not need to prove a new inequality on a truncated seam. The two buffers then integrate separately into kernels depending on the corresponding extreme and central boundary rows. For each kernel the mixed log difference between any two central boundary values and any two extreme boundary values costs at most
$$
                        C_2\beta h^4 V e^{-cL/h^2}.
$$
Indeed use the weighted Neumann covariance inequality as in CG137 (10) on the free buffer coordinates. The two boundary derivatives have gradient norm at most $C\beta\sqrt V$ each, supported within one layer of the respective boundaries, the inverse curvature costs $C h^4/\beta$ and the weight exponent is $c/h^2$. All changes of the boundary values are along line segments in fixed chart balls. Pinned boundary values do not move. If there are no free buffer variables there is no mixed term.

It follows at almost every fixed $B$ that the conditional central laws at two possible $Z$ values have log likelihood ratio bounded by
$$
                     \Delta=C_3\beta h^4 V e^{-cL/h^2}.                \tag{2}
$$
In fact before normalization the oscillation in $C$ of their log ratio costs the sum of the two mixed differences. Normalization centers this interval around zero in the sense that it contains zero. Mixing the denominator over $Z$ gives the same bound relative to the law given $B$ alone. This uses the actual distribution of the exterior at the observed record. No prior law of $Z$ was prescribed.

## 3. Absorbing the entire exterior term

For a square-integrable invariant central mark $g$ subtract $E[g\mid B]$ inside the likelihood difference from (2). Conditional Cauchy gives
$$
 \operatorname{Var}(E[g\mid B,Z]\mid B)
                 \le (e^\Delta-1)^2\operatorname{Var}(g\mid B).
$$
Choose $C_1$ so $(e^\Delta-1)^2\le1/4$. This term is absorbed in total variance. At fixed $B,Z$ the inverse-Hessian argument of [TW123 §4](tube123.md) with CG137 (9) and the original chart differential bound therefore gives
$$
              E\operatorname{Var}(g\mid B)
                       \le C (h^4/\beta)\mathcal D(g),               \tag{3}
$$
where $\mathcal D$ sums squared raw link derivatives over the original field. This holds first for smooth invariant marks and then by approximation in gradient norm. There is no supremum of $g$ in (3), and no residual error proportional to its variance. The central mark can use all links of the central list. Gauge invariance lets it be evaluated on those links in the rooted frame.

The conditional part (2)–(3) also works with arbitrary exterior weights on the two extreme rows and extra exterior pins if the strip specification and coin laws are unchanged. For pins outside the strip integrate up to the extreme rows and condition throughout on those pins, using gauge-invariant end weights. The mixing over $Z$ then uses their updated law. In particular for [NP137 §3](project137.md) take the band inside its central half, both projection seams outside it. Include both labels in the exterior weight before normalizing. The flag counts transfer by the half-law second moment with doubled tail exponents as in CG137 §5. This extension of the conditional estimate does not identify the two-seam circle with the stationary cylinder. We use stationarity for (1) and (4).

Define $J_B f=E[f(X_0)\mid B]$. For the raw function $f(X_0)$ use $g=p(K)f$ from CG137 (14), the positive squared filter of degree $4t$ on the auxiliary Wilson redraw. Its support fits in $C$ by the chosen padding, including endpoints of all temporal links. The proof there gives
$$
 \|f-g\|^2+\frac{t^2}{C(1+\beta)}\mathcal D(g)
        \le 2(\|f\|^2-\|P^{d_0}f\|^2).
$$
Apply (3) and projection contraction, then approximate arbitrary square-integrable invariant row functions as in CG137 §6. This proves, as forms on that row space,
$$
 0\le I-J_B^*J_B\le C(I-P^{2d_0}),\qquad
 0\le P^{2u}-P^u J_B^*J_B P^u\le C(h^2/u)I\quad(u\ge1).              \tag{4}
$$
Thus the approximation to a waited norm in CG137 (15) needs only this finite record, including for [GA30](activation30.md)'s states after arbitrary prior waits. It gains no trace bound by summation.

## 4. Comparing two records without a row oracle

First the record projection of a neutral invariant row function remains a neutral invariant reading. To see equivariance, a vertex gauge change acts on each rooted link by the two rotations at the corresponding box roots, and on an internal link by root conjugation. A flat sign gives a further common central factor on each box seam. In detail the sign is exact within each box and the rectangle formed by two adjacent boxes with only their common seam. Thus internal rooted products are unchanged by it and all rooted crossings of a given seam receive the same sign. Centers transform along with link arguments. Choose the cutoff of AC116 (3) radial in its affine argument. The face residual, its affine term and remainder then transform by a common orthogonal conjugation, since the sign product around each face is one. Hence all flags are unchanged at fixed coins, while reported values transform equivariantly. This proves invariance of the generated sigma field. Conditional projection commutes with the group action, using group averaging for invariant versions if needed.

For two centered invariant neutral readings of the disjoint strips, condition each on its boundary row nearest the other. The pair expectation becomes the pairing of those row functions with $P^q$ between them. This is the stationary Markov property, including the temporal links integrated separately on the intervening steps. The independent coins introduce no shared information. Both endpoint functions are centered neutral contractions, so $r(u)\le\lambda^q$. Since $1-\lambda^q\ge(q/u)(1-\lambda^u)$ this proves the lower on loss. The case $\lambda=0$ is settled.

For $\lambda>0$ choose a real unit eigenfunction $f$ at $\lambda$ by finite-side compactness. Put $f_j=f(X_j)$, $a_j=E[f_j\mid B_j]$, $e_j=f_j-a_j$. By (4),
$$
       E e_j^2=\epsilon\le C h^2(1-\lambda),\qquad E e_j f_j=\epsilon .
$$
Stationarity and the Markov property imply
$$
 |E e_0 f_u|=\lambda^{u-W+1}|E e_0 f_{W-1}|
   \le \lambda^q\{\epsilon+\sqrt{2\epsilon(1-\lambda^{W-1})}\}.
$$
For $|E f_0 e_u|$ reverse the argument using $f_{u-W}$ and the exponent $u-W$. Reversibility suffices, without time-reflection symmetry of the grid. The previous endpoint contraction gives $|E e_0 e_u|\le\epsilon\lambda^q$. Since $\|a_j\|\le1$,
$$
    r(u)\ge E a_0 a_u\ge\lambda^u-C h\sqrt W\,(1-\lambda)\lambda^q.
$$
Here $h^2\le W$. Finally $q(1-\lambda)\lambda^q\le1-\lambda^q\le1-\lambda^u$. This proves (1), without dividing by the norm of a possibly tiny projection.

## 5. Scope and controls

If $u/m\to A>0$, $h^2\log(2\beta V h)=o(m)$ and $\beta\to\infty$, a uniform bound $r(u)\le r_0<1$ gives limiting neutral lower edge at least $-\log(r_0)/A$ for $0<r_0<1$ in the indicated stationary sectors. Conversely a collapsing neutral energy forces record correlation tending to one with the same leading loss. For polynomial sides and couplings one may use CG137's $h$ of order $\min((\beta/\log(2\beta))^{1/8},m^{1/5})$ with small constant. The logarithmic width is not uniform in unbounded volume at fixed cutoff. No passage to another Gibbs phase, continuum construction, finite neutral heat or bound on multiplicity is established.

Adding the same independent fair sign to both records invalidates the upper on correlation whenever $\lambda<1$. An unrecorded independently appended slow sign invalidates (4). A zero-mode-deleted free scalar on a fixed physical side has strictly positive first energy but loses it on growing physical sides. In contrast a positive fixed mass allows a uniform contraction over those sides. These are spectral and observation controls, without an assertion of the Wilson hypotheses for other models. For any fixed pair of readings, one realization of the true two strips with independent local coins estimates their product. Duplicating one strip replaces the correlation by a second moment. The supremum defining $r$ is an operator norm, with no finite-sample guarantee. An independent pair of conditional completions at the same record instead evaluates the squared prediction in (4).

**Next estimate.** Bound the centered neutral correlation of these two actual records including their exceptional data at a physical separation. Equation (1) identifies the precision needed even for rare levels. It supplies no strict contraction on its own. [Finite tests](band137.py) check support, conditional absorption, the correlation loss comparison and an adverse shared observation. The proof uses the Wilson inputs of CG137 and its source search. For the classical maximal correlation comparison see Venkat Anantharam, Amin Gohari, Sudeep Kamath and Chandra Nair, [p. 1, (1)–(2)](https://arxiv.org/pdf/1304.6133#page=1), stated there for finite alphabets. Here we use the supremum and prove the endpoint contraction directly on the invariant second-norm spaces. Additional searches on main and open PRs for Wilson maximal correlation and Wilson finite band found no further input. Code results were marked incomplete. The finite-band PR hit concerned chirality and doublers. No arithmetic or empirical assumption.

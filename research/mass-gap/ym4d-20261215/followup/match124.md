# CF124. One defect flag suffices for the full raw second-norm completion

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, match124. Same-family working proof on isotropic pure four-dimensional Wilson SU(2) with probability Haar. Inputs [AC123 (1) and its collar primitive](match123.md), [PX114i (1)](pins114i.md). No independent verification, empirical premise or framework axiom.

## 1. An operator bound

Use the true ordinary periodic or Gibbs law of AC123, with plaquette cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$. Let $K$ be an integer, $K_0\le K\le\beta^{3/20}$, and put $d=K^2$. Use AC123's rectangular collar of width $d$ around a box $B$ of side lengths at most $n$. **Pad both sides.** Keep the input $X$ in the closed box shrunk from $B$ by $10d$ and the test $Y$ on or beyond the boundary of the outer box enlarged by $10d$. Require room for these boxes without identifications. Let $A$ be the collar adjoint links, including both walls. Two collar faces are neighbors when in a common elementary three-cube of the collar.

Call $p$ defective when $h_p\ge1$. Observe one bit $g$, equal to one if every connected component of defective faces in the collar has fewer than $K$ faces. Observe $A$ only when $g=1$. Define

$$
 QF=1_{\{g=1\}}E(F\mid A,g=1),
 \qquad \rho=\min(1,C(1+n+d)^3d\,e^{-c\beta K}).
$$

Use value zero on null fibers. This is an orthogonal projection. For sufficiently large absolute $K_0,\beta$ and any two readings of the indicated records with raw second norms at most one,

$$
 P(g=0\mid X,Y)\le\rho,\qquad
 \boxed{\quad |E[(F(X)-QF)G(Y)]|\le 3\rho .\quad}                 \tag{1}
$$

Thus one can discard the entire failed record. [AC123b](extension123.md) requested a boundary lift on a rare adjoint event. Here the single flag is computed from the actual lifts. It can be made rare even under an arbitrary squared input. No condition is imposed on the Wilson sampling law.

### Charging sparse paths before any adjoints are revealed

Let $H$ be the union of $\{g=0\}$ and the event that some connected set of $d$ collar faces contains at least $K$ defects. Failure of the flag has a witness consisting of exactly $K$ connected defective faces.

For each possible set of either size and each prescribed $K$ of its faces, the AC123 moment gives probability at most $e^{C_0 K-\beta K/12}$ that those $K$ are defective. The set fits in a cube of radius $r=d+3$ around a vertex of its first face. On prescribing arbitrary tangential pins at radius $2r$, the log probability increases by at most

$$
 C_1\beta+C_2 r^3\beta^{17/80}(\log\beta)^{3/4}.
$$

Indeed use PX114i (1) with second event the whole space, averaging the other pins in the original law. The second term divided by $\beta K$ is $O(K^5\beta^{-63/80}(\log\beta)^{3/4})=o(1)$ uniformly. Choose $K_0$ to absorb the first. The padded cubes miss $X,Y$, so the Gibbs rule gives the same bound after conditioning just on those records. There are at most $C(1+n+d)^3d$ starting faces and $C^d$ choices per start including the subsets, by a depth-first walk of a spanning tree in degree at most 20. Since $d=o(\beta K)$,

$$
                         P(H\mid X,Y)\le\rho .                       \tag{2}
$$

The counting step follows the connected $\alpha$-subset argument of Omar Fawzi, Antoine Grospellier and Anthony Leverrier, [Definition 13 and proof of Theorem 17, pp. 12–14](https://arxiv.org/pdf/1711.08351#page=13). Here $\alpha=1/K$. We use the pin comparison on a whole witness. A product upper for every individual defect under all pins would be a stronger input.

### Exchange of the union components

On the good branch draw $U,V$ independently conditional on $A,g=1$, integrating over $A$ with the good branch's original subprobability. Write $V_e=(-1)^{z_e}U_e$ in the collar. Every face with $Dz=1$ belongs to the **union** of the two defect sets, since the two costs sum to two. Let $\mathcal E$ mean a component of this union joins the two walls.

Off $\mathcal E$ select all union components meeting the inner wall. Restrict $Dz$ to them, obtaining $w$. On each three-cube all nonzero entries of $Dz$ lie in a single union component, so $Dw=0$. It agrees with $Dz$ on the inner wall and vanishes on the outer. By the AC123 primitive choose $b$ deterministically from $(z,w)$ with $Db=w$, equal to $z$ on inner links and zero on outer links. This uses $H^2$ of the collar and $H^1$ of both walls vanishing over $\mathbb F_2$. Exchange the open interiors and multiply both collar fields by $(-1)^b$.

All face values exchange on each selected component, including unchanged equal pairs. They stay on the other components. The union and $z$ stay fixed. Each individual defect component is contained in one union component, so **both flags remain good**. This is why swapping just the disagreement components could not be substituted without another argument. The map is involutive. Given the two exteriors, $A$ and good flags, the Haar interiors and counting references on lifts are preserved by the same permutation as in AC123. The two conditional denominators are fixed and the product of Wilson weights is preserved. In particular no bound on $1/P(g=1\mid A)$ is needed.

On $\mathcal E$ take the first $d$ faces of a simple crossing path. Such a path has at least that length since neighboring face centers move at most one in maximum norm. Each consecutive block of $K$ must contain a defect of $U$, since otherwise $V$ has a connected defective $K$-set. The reverse holds too. Thus $\mathcal E$ implies **both** $H(U)$ and $H(V)$. Against $G(U)$ the good-branch residual reduces by the exchange to the integral of

$$
             1_{\mathcal E}\big(F(U)-F(V)\big)G(U).
$$

Both marginals of the subprobability are the original law restricted to success. The same-copy term costs at most $\rho$ by (2). The cross term costs at most $\rho$ by Cauchy applied to $1_{H(V)}F(V)$ and $1_{H(U)}G(U)$, using (2) separately. The discarded branch costs at most $\rho$ by (2) again. This proves (1), also for arbitrarily rare normalized readings.

## 2. Finite precision for unbounded inputs

Let $N$ be the number of collar links. Partition the adjoint records by a fixed mesh of coordinate diameter at most $a$ in quotient quaternion chord, with at most $(C/a)^{3N}$ cells. On success replace $Q$ by the corresponding conditional projection $Q_a$, still zero on failure. For $\beta Na\le c$,

$$
        \|(Q-Q_a)F\|_2\le C\big(\beta Na+\sqrt{N(1+\beta)^3a}\big).  \tag{3}
$$

Call a cell unsafe if at some record in it some absolute half trace is at most $5a$. Throughout such a cell some absolute half trace is at most $9a$ by telescoping after choosing nearer lifts. The probability of this union conditional on $X$ is at most $CN(1+\beta)^3a$. Indeed given all but a chosen face link its density relative to Haar is at most $C(1+\beta)^3$, by integrating over a cap of radius $(1+\beta)^{-1}$ about a maximizer of the six-face exponent. The scalar Haar coordinate has bounded density. Since unsafe cells are measurable for both projections, contraction bounds their squared error by the integral of $|F|^2$ there.

In each safe cell choose reference lifts and match signs by shortest chord. All individual defect indicators are then constant for each fixed lift pattern. Thus the allowed lift patterns on success coincide. Relative to common counting and Haar references the log weights change by at most $C\beta Na$, including normalization, by summing incident faces. For a Gibbs state take a finite surrounding box first with its exterior distribution and fixed pin normalizer in the common reference. The input is disjoint from the changing links. Hence each conditional law of the remaining data has density within $C\beta Na$ of one relative to its success-cell mixture. Cauchy against that mixture and summation give the first term of (3). This argument does not multiply by a supremum of $F$.

**Invariant finite alphabet.** For invariant $F$ the same estimate holds using cells in the orbit space itself. Take an $a/2$-net in the maximum coordinate distance on the adjoints, of the indicated cardinality by the three-dimensional cap bound. Assign each record to the first net point within $a/2$ of its orbit under vertex gauges. This is a Borel invariant assignment by compactness and continuity. For any two records in the same cell, gauge each to within $a/2$ of that point. Extend the vertex changes by identity outside the collar vertices. The conditional means of $F$ and $|F|^2$ on success are invariant by the Haar disintegration above, including the exterior law left fixed beyond the surrounding box. The near-lift comparison therefore applies between these representatives. Explicitly, the squared difference of the two conditional means is bounded by $C(\beta Na)^2$ times the second record's conditional second moment. Integrate over the two independent records in a success cell. Half that integral is the conditional variance there. Absolute half traces also survive the gauge changes, so the unsafe-cell bound persists. This proves (3) for an invariant alphabet without a continuous average of rounded outputs. No computational cost of assigning an orbit or evaluating a conditional integral is asserted.

## 3. Physical windows and limits

At inverse spacing $m$ and $\beta_m\ge b\log m$ for fixed $b>0$, take $K$ sufficiently large and fixed. Then $n=O(m)$ gives $\rho=o(1)$, even $O(m^{-P})$ for any prescribed $P$ by increasing $K$. The collar and both pads have vanishing physical width. At polynomial coupling choose $a=m^{-D}$ for sufficiently large fixed $D$ in (3), giving $O(m^3\log m)$ bits including the success flag, also for the invariant alphabet. The exact result also works for $\beta_m\ge(\log m)^{9/10}$ with $K=\max(K_0,\lceil C'\log m/\beta_m\rceil)$ and large $C'$, since then $K\le\beta_m^{3/20}$ eventually.

Apply (1) to a whole future word inside its padded box, with $G=\theta(F-QF)$ on the far side of the buffer. It is a raw unit by projection and reflection symmetry. Thus $\|[F]-[QF]\|^2\le3\rho$. The rounded invariant reading has vanishing additional reflected error by (3) and raw contraction. On [MA63 §4](match63.md)'s common refinement this gives totality of these readings on the full raw second-norm buffered completion, preserving the constant and all fixed forward pairings in the limit. In particular $Q1=1_{\{g=1\}}$ tends to one in raw second norm. Use a common extraction including the replacements in a countable system. Simplicity requires MA63's phase and reflection inputs. On the [CQ111](calibrate111.md) diagonal sequence both fixed delays of the moving witness survive the replacement, by (1) on each side of the pairing. This uses that very sequence, with no inference between diagonal and volume-first laws. Neither the heat upper nor interacting identification follows.

A visible separating Markov row gives exact factorization both for a fixed rate and for a product with rates decreasing to zero. A static visible coordinate leaves a degenerate vacuum. A hidden static Bernoulli coordinate at any probability has residual correlation one after normalization, violating (1). Even a rare flag may matter. In [AC123b §4](extension123.md)'s second abstract example take $g=1-H$. On success $A$ determines $X=Y$ and (2) holds with $\rho=s$ for $H$. Dropping $g$ gives error $1-\delta$ for the normalized signal. The example tests the inference alone. Next bound the weighted loss on removing $g$ using the Wilson conditional lift law. The present argument controls $H$ under squared inputs, while $P(H\mid A)$ under those tilts remains a different quantity.

[Finite checks](match124.py) exercise union exchange, sparse paths, a failed swap variant, rounding and hidden coordinates. Main and open PR searches for “adjoint collar”, “union components”, “defect flag” and “sparse crossing” returned no matching estimate. The Wilson swap and local comparison inputs are credited in AC123 and AC123b.

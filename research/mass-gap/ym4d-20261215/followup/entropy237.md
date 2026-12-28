# CE237. Conditioning on rare displacements of a spatial average

28 December 2026 UTC. Working argument using the local estimates of [QR129i §§2–3](rigidity129i.md) and the assignment problem of [SP235 §2](shuffle235.md). The point is to retain a bad event through an entropy estimate. The diameter that enters the repeated local inversion is the time lag, even when the score uses the whole spatial cube.

## 1. Result

Use the ordinary Wilson conventions in [TP237](upper237.md), first on an even four-torus and then in stationary time on the spatial cube of even side $s$. Fix $0<\beta<\infty$. Let $f$ be a spatial 12 plaquette half trace, $u=e_3$, $F=(f-\tau_{2u}f)/2$. The displacement is **two**. For integer $t\ge1$, put
$$
 A(X,Y)=s^{-3}\sum_x F_x(X) F_x(Y),\qquad
 \delta=c_\beta^t,\qquad 0<c_\beta<1 .
$$
Sum spatial translates. The constant $c_\beta$ is chosen in §3. For $X,Y$ stationary rows separated by $t$, and $Y'$ a row independent of $X$ with the same marginal, there is a finite $C_\beta$ such that for $s\ge C_\beta(t+1)$,
$$
 R=s^3\exp[-\exp(C_\beta(t+1))],\qquad
 \Pr(A(X,Y)<\delta/4)+\Pr(|A(X,Y')|>\delta/8)\le C e^{-R}.       \tag{1}
$$
Constants may be enlarged. In particular this is exponentially accurate in the volume for every fixed lag. At $t=o(\log\log s)$, $R=s^{3-o(1)}$. A sufficiently small multiple of $\log\log s$ also works. There is no assumption on phases, translation ergodicity or clustering. Compared with [AT237](tilt237.md), the present proof uses the whole spatial cube, takes fixed coupling, and upgrades the probability exponent by joining a conditioned half to a new copy. The two arguments share the local inversion input.

Consequently for $N$ independent planted pairs and a uniform hidden assignment, thresholding at $3\delta/16$ recovers all labels outside probability $C N^2 e^{-R}$. This costs $N$ independent stationary passages and $O(N^2 s^3)$ local operations on their endpoints. The threshold needs no arc calculation. In particular $N\le e^{R/4}$ gives a vanishing error whenever $R\to\infty$. For the direct versus crossed total variation of [TP237 (6)](upper237.md),
$$
 V_t\ge 1-C e^{-R}.                                               \tag{2}
$$
At $t=2b\ell$ the same lower holds for the norm of the entrywise absolute value of the integrated signed kernel divided by $a^{2\ell}$ in that note. Thus even a volume-dependent number of integrated periods can lose the strict upper. This also gives a heat lower $\log\operatorname{Tr}P^{2t}\ge R-O(1)$ in the stationary transfer notation. Indeed under independent endpoint law the density of the planted pair is the kernel of $P^t$. Apply Cauchy to the event $A>\delta/8$, of independent probability at most $C e^{-R}$ and planted probability at least $1-C e^{-R}$. Use $\operatorname{Tr}P^{2t}\ge1$ when $R$ is bounded.

## 2. Ordinary time reflections after conditioning

Work on the finite torus with an arbitrarily large even time side. Consider an event $E$ invariant under spatial translations, with $p=\Pr(E)>0$. Write $Q$ for the conditional law and $\mu$ for the original one. For a parameter $h$ assume
$$
 -\log p\le s^3 e^{-h},\qquad h\ge \exp(C_\beta(t+1)).              \tag{3}
$$
We show that on a patch of radius $O(t+1)$ at distance $O(t+1)$ from an integer time plane, $Q$ and its reflection in that plane have variation at most $e^{-(t+1)^2 K_\beta}$, for any prescribed finite $K_\beta$, increasing $C_\beta$ accordingly. The fixed multiples in the patch sizes below can be chosen before the constants. Spatial and temporal sides fit the padded patches.

Here are details of the finite-volume adaptation. The entire divergence is $D(Q\Vert\mu)=-\log p$. Take $J\ge c s^3/(t+1)^3$ separated spatial translates of a patch at **one** time location, with disjoint plaquette neighborhoods. Under $\mu$, conditional on the exterior of their union the fillings are independent. By the divergence chain rule, conditioning on that exterior, summing marginal divergences against the product specification, then reducing the conditioning to each patch's own outside plaquette neighbors by convexity, costs at most $-\log p$ in total. Each reduced cost is the same by translation invariance. Thus replacing any such patch by the exact specification changes its inside marginal by at most
$$
 \epsilon_0=C(t+1)^{3/2} e^{-h/2}
$$
in full variation by Pinsker. The same holds for the reflected law. This uses no independence of patches under $Q$.

For clarity, the other estimate needed from QR129i §2 is its finite-torus **tilt bound** just before the entropy inequality. Put $D=C(t+1)^4$ for the enlarged patch count and $l=\lceil h^{1/3}\rceil$. On a single adjacent strip let $H$ be the difference of the two densities after padded resampling, as in QR129i (4)–(5). Use the same function on all translates. For $v=e^{-h/4}$ and either sign the bound reads
$$
 J^{-1}\log E_\mu\exp\left[\pm v\sum_{j=1}^J(H_j-H_j\circ\theta)\right]
 \le e^{C_\beta D}v e^{-2l}+v^2 e^{C_\beta(D+l)\log(2+D+l)} .       \tag{4}
$$
Here $\theta$ reflects through the common time plane. Only the spatial grid is needed. The local Taylor truncation has error $e^{C_\beta D}(C_\beta D)^{l+1}/(l+1)!\le e^{-2l}$, and the local inverse on degrees through $4l$ costs at most $e^{C_\beta(D+l)\log(2+D+l)}$. The skew middle factor in that proof has quadratic norm cost. Separation permits tensoring these factors conditional on the remaining central links. The other layers are unmarked. Schatten Hölder charges each transfer one factor of its norm at the full period, so the ordinary trace divisor cancels. These uses of the local proof require $l$ large compared with $D$ and $v e^{C_\beta D}$ small, both covered by (3). No periodic joining or infinite-law approximation is used.

Apply the entropy inequality directly to (4), dividing by $Jv$ and using the common expectation. The extra term is at most $C(t+1)^3e^{-3h/4}$. Thus $|E_Q(H-H\circ\theta)|\le e^{-l/3}$. This differs from the Haar integral of $H^2$ by at most $2\epsilon_0e^{C_\beta D}$. The strip variation is at most $e^{-l/10}$ by Cauchy and resampling. Apply the one-layer inequality [QR129i (6)](rigidity129i.md) with this new $\epsilon_0$,
$$
 \rho_{j+1}\le2\epsilon_0+e^{C_\beta(D+1)^2}(\rho_j+2\epsilon_0)^{1/16},
$$
where $\rho_0=e^{-l/10}$ and $\epsilon_0$ on the right denotes the resampling cost. The input to that inequality is precisely two local replacements by the ordinary specification and variation on the known strip. Enlarge the initial spatial patch by two collars per step. After at most $C_0(t+1)$ steps the negative log error is at least $16^{-C_0(t+1)}l/10-C'_\beta(D+1)^2$, by iterating the affine lower bound with a cap at the negative log resampling cost. This gives the asserted reflection accuracy.

## 3. Reflect the conditioned half before testing the score

The comparison within $Q$ gives near invariance under even time translations by composing successive site reflections. Invariance alone would not justify reflection positivity. We need the following extra operation for **each** required reflection, across an integer site plane or across a half-integer bond plane.

For a site cut use also the antipodal plane. The ordinary law given the two common spatial rows is a product of two reflected fillings. For a bond cut first put the temporal links at both cuts to identity by gauge rotations on the opposite half, retaining their original independent Haar coordinates separately. This change of variables is triangular in the retained links and preserves all spatial plaquette readings. The two end rows being rotated are distinct. Each crossing factor in spatial link quaternions $x,y$ then has the representation
$$
 e^{\beta(x\cdot y-1)}
 =\int e^{\sqrt\beta x\cdot z-\beta} e^{\sqrt\beta y\cdot z-\beta}\,d\gamma_4(z).
$$
Use a fresh standard Gaussian reference for every crossing and the same conditional extension under $Q$ as under $\mu$. Given all these separating variables (the two mark arrays for bond cuts), the ordinary fillings have the same reflected product property. Drop unused Haar coordinates. All changes preserve or decrease divergence. One can undo the gauge choice with fresh independent Haar links after projection.

Keep the separating law of $Q$ and its conditional filling on the left. Draw the right filling independently as a reflected copy of that conditional law. The resulting law $Q_*$ has divergence at most $2(-\log p)$ from the corresponding ordinary reference. Indeed the separating divergence is paid once and the left conditional divergence twice, by the product rule. It is spatially translation invariant, and its reflected pairings of real marks on the left are a positive Gram by conditional expectation. Return to raw links for applying §2, whose proof applies to any spatially translation-invariant change of density with the indicated entropy budget. The divergence there still satisfies the hypothesis with $h$ reduced by $\log 2$ and constants enlarged at the outset. Spatial plaquette marks on the left still have their exact $Q$ law.

In particular for any two $F$ marks within $O(t+1)$ of the cut their product expectation in $Q_*$ differs from that in $Q$ by at most
$\eta=e^{-K_\beta(t+1)^2}$
for any fixed requested $K_\beta$ after enlarging $C_\beta$. Translate both marks an even distance into the retained half. Each law pays only $O(t+1)$ local site comparisons of §2, with a larger accuracy exponent. No assumption that $Q$ itself is reflected or that the conditioning event splits is made.

**One step.** For the bond cut after time zero, the eight marks $z$ opposite the links in $F$ allow a strictly positive local test. Fix prescribed unit quaternions on these links giving plaquette products $+1,-1$ in the displayed order. Require each Gaussian mark within distance one of $M$ times the corresponding quaternion, calling this event $B$. In the ordinary extended law $\mu(B)\ge d_\beta>0$ uniformly in the volume, since given both rows each Gaussian has identity covariance and mean of norm at most $2\sqrt\beta$. Given these marks and all other raw links except the eight left links, the density on the latter is a bounded-ratio spatial and inward interaction times the product of tilts $\exp(\sqrt\beta x\cdot z)$. The ratio costs at most $e^{C\beta}$ by face counting. For $M=M(\beta)$ sufficiently large, uniformly on $B$, the conditional mean of $F$ is at least $1/2$. Indeed off any fixed cap about the prescribed quaternion the tilt loses a positive multiple of $M\sqrt\beta$ compared to a smaller cap, up to $2\sqrt\beta$, and the Haar cap has positive measure. Choose caps where $F\ge3/4$.

These two conditional estimates survive in the needed averaged form on the retained side. In the extended $Q$ redo the separated-patch divergence argument of §2 first for the eight Gaussian variables, then for the eight left links. For each replacement the variation on the selected variables **and their immediate neighbors** is at most $C e^{-h/2}$, since the reduced divergence keeps the neighbors. The Gaussian conditional is the stated shifted product and the link conditional keeps the marks. Hence $Q(B)\ge d_\beta-Ce^{-h/2}$ and $E_Q[F_0 1_B]\ge Q(B)/2-Ce^{-h/2}\ge d_\beta/4$. This uses only the reference conditional lower bounds, with no assertion about conditional probabilities on exceptional boundaries under $Q$. The pairing in $Q_*$ is a squared conditional mean. Cauchy against $1_B$ gives
$$
 E_{Q_*}F_0F_1\ge d_\beta^2/16.
$$
Choose $c_\beta=d_\beta^2/64$ with $d_\beta\le1$, and $K_\beta$ sufficiently large. Thus $z_1\ge 2c_\beta$ for $z_j=E_Q F_0 F_j$.

**All lags.** Write $F_j$ for the same spatial reading at time $j$. For $1\le j<t$ reflect about $(j+1)/2$ with the marks at $0,1$ on the left, allowing the site plane itself. The off-diagonal entry reads times $0,j$, the diagonals read $0,j+1$ and $1,j$. The last entry differs from $z_{j-1}$ by at most $3\eta$. Indeed use a **separate** joining about $j/2$, which exchanges times $1,j$ with $j-1,0$. Its reflection invariance on these readings and two local comparisons give the shift by one. Cauchy in the first joining therefore yields
$$
 z_j^2\le z_{j-1} z_{j+1}+8\eta .
$$
All readings are bounded by one. Since $0<z_0\le1$ by the first-step lower and Cauchy, induction gives $z_j\ge c_\beta^j$. In detail each successive ratio $z_{j+1}/z_j$ is at least the previous ratio times $1-8\eta/z_j^2$, as long as the earlier terms are positive. Choose $K_\beta$ so $8t\eta/c_\beta^{2t}\le1/2$. The initial ratio is at least $2c_\beta$, and the product of all losses remains at least $1/2$ under the inductive lower.

Now take $E=\{A<\delta/4\}$. If its probability exceeded $e^{-R}$ the preceding conclusion under (3) would contradict spatial translation invariance, which gives $E_Q A=z_t$. This proves the planted bound without comparing a small probability with an additive error on the unconditioned law.

## 4. Independent mismatch

Fix the other row arbitrarily. The sum $s^3 A$ is a sum of differences of a plaquette half trace at the two neighbors of a central plane normal to $u$, with prescribed coefficients of modulus at most $1/2$. Color the centers into a bounded number of classes so that within each class the two-step intervals in the $u$ direction are identical or disjoint in their interiors, and the plaquette supports within any one layer are separated by a collar. For instance use parity along $u$ and a bounded-degree graph coloring of the transverse spatial sites at distance at most four. Each class has at most $s^3$ sites.

Use the tilt proof (4) in the $u$ direction at every selected layer in one class. Now the adjacent mark $H$ is just a bounded scalar times a single plaquette half trace on the outer layer. The same truncation applies to the product of this degree-four polynomial with the crossing exponential by Taylor truncating the latter at $l$ and allowing degree $4l+4$. The kernel replacement and its skew norm bound are uniform over the prescribed coefficients. Different marked intervals may share end rows, since their central links are integrated separately and the resulting positive kernel bounds compose. The full ordinary spatial transfer trace pays once for all intervals. Thus for the class sum $S$, either sign, and $h=\exp(C_\beta(t+1))$,
$$
 \log E e^{\pm v S}\le s^3 v e^{-l/3},\qquad
 v=e^{-h/4},\quad l=\lceil h^{1/3}\rceil .
$$
If there are $k$ colors, violation requires some $|S|>s^3\delta/(8k)$. Increase $C_\beta$ so $e^{-l/3}<\delta/(16k)$ and $v\delta/(16k)\ge e^{-h}$. Exponential Markov and union bound give $2k e^{-R}$. Average over the other independent row. Both strict violations in (1) pass to stationary time by weak convergence at fixed $s$ on sending the original time period to infinity through even integers.

## 5. Scope and verification

The dependence on $\beta$ and the doubled exponential in $t$ matter. At fixed lag (2) defeats pointwise positive majorants even to exponential accuracy. It does not imply slow spectral modes. Independent fair signs of fixed correlation $r$ at that lag have direct and crossed product assignments distinguishable with error exponentially small in the number of signs, by bounded independent score concentration. They can have any fixed positive physical energy. An extra independent reset bit of arbitrarily small stationary mass and energy tending to zero keeps the same discriminator and destroys the uniform gap. An exactly static bit even preserves a second vacuum outside the finite Wilson positivity assumption. The lower on heat at these lags gives no lower at the GA30 logarithmic length. Retain the signed upper of TP237 and the late lower of UC237. No uniform physical gap, vacuum identification or interacting total matching is claimed.

Method comparison with Rahul Jain, [Parallel Repetition for Entangled Games via Conditional Relative Entropy](https://arxiv.org/abs/2610.21410), [§1.4 and Lemma 2.24, pp. 6–7 and 18](https://borowiecki.dev/pdf/2610.21410#page=18). The allocation there retains conditioning records and charges successive differences of divergences against one parent budget. Here the retained records in the local estimate are the immediate plaquette neighbors. A fresh copy conditional on a whole separator pays the parent budget at most twice. The Wilson cells are dependent before conditioning on their exterior. No quantum game estimate is imported. Targeted default-branch and open PR searches for Wilson conditioning relative entropy rigidity, spatial average time shift, adjacent strips conditioning and tilted concentration Gibbs returned no matches. Compared QR129i §§2–3, SP235 §2 and finite-line appendix, UC237 and TP237 on the active branch. Same-family working argument. [Finite checks](entropy237.py) test the joining, the cost of keeping the conditional boundary, the sign obstruction and the propagation error. Local Wilson estimates are analytic inputs, with no independent or formal verification.

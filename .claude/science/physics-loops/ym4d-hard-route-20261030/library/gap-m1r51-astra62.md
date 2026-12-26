# Repo search

Row 2006 is research at `7c44353cb`. The target-specific prior file is absent. The lead's 8 November search covers main and PRs 10114, 10133, 10134 and 10141. Its closest hit is the positive one-step plaquette witness on PR 10114, lines 106–149. I checked that source and the projected transfer trace on main at `8b11ae2bb95e`, lines 111–128. Neither gives a bound on the response to link fields. The digest's noncompact Maxwell and finite-clock Villain laws use different measures. A targeted search of the YM4D Markdown paths on main and the local PR heads, including 10144, found no other supplier. The registry, open-core and L17c had no competing entry under the target names. The lane's Lean tree had no matching response theorem. [Lead search](prior/repo-search-2026-11-08.md) · [PR 10114 witness](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649cff7dffbab664d8976e680e8f287fe9/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md#L106-L149) · [Main transfer trace](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap/library/gap-transfer.md#L111-L128) · [Registry](open-registry.md)

**CITED.** Rows 1992/1993 give the scalar consumer. Section 10 of check 1993 covers simultaneous torus limits with arbitrary aspect ratios. Row 1995 §§3, 6 and 7 gives the nonnegative matrix, its pinned base and its averaged test. Row 2004's check is absent at the pin. Rows 1994/1998 prove the zero-field and free-endpoint bounds. Rows 1999/2000 treat matchings and forests. Rows 2002/2003 treat high-frequency rotation sources. Row 2001 tested the box gap. Row 1996 searched for a uniform response bound. Row 1995's numerical lower test uses linear modes. A three-edge path supplies a different test. [Scalar consumer](gap-ec-fable.md) · [Limit quantifier](gap-ec-fable-check-astra62.md) · [Matrix consumer](gap-bntyp-fable.md) · [Literature search](gap-bn-lit-luna.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the positive one-bond convolution, the transfer trace, and the two-neighbour density. See outline GL3, GL8 and GL13–14, lines 2197–2226, 2313–2336 and 2456–2498 at `31a47c543775`. Lines 588–599 distinguish decay from a positive spectral threshold. CA-I 49495–49514 states the conditions for applying the gauge clauses of Tadeusz Balaban's papers in his large-field expansion. The conditions concern the expansion background. The calculation below works directly with a finite Wilson slice. [Outline index, chunk 02](sa-index/chunk-02.md) · [Obligations](sa-index/obligations.md) · [CA-I 4.14 index](sa-index/ca-4.12-4.19/chunk-06.md)

## A necessary test for a matrix estimate

**PROVED result of this row.** At $\beta=51/50$, an estimate that must cover the forest completions in (2) gives a matrix norm above $51/100$ after the exact neighbour average. Even retaining the full marked plaquette for each test gives (10), still above $1/2$. Route B needs the norm $\alpha<1/2$. Row 1995 reported the equivalent test $4\alpha^2<1$. Equation (8) tests the full field without computing any entry of the Poisson matrix.

On a finite even cubic three-torus of side $n\ge4$, let $E$ contain one orientation of each link. Write $M=(S^3)^E$ with normalized product Haar measure $\sigma$ and the product round metric. The inner law is
\[
 m_\theta(dU)=Z_\theta^{-1}\exp(\langle\theta,U\rangle+\beta S(U))\,\sigma(dU),
 \qquad S(U)=\sum_p\operatorname{Re}U_p .
\]
The sum counts each unoriented plaquette once. In row 1995, $\rho_\theta(e,f)$ is the largest $L^2(m_\theta)$ norm at link $f$ of the gradient of the centred Poisson solution for a unit coordinate of $U_e$. Integration by parts and linkwise Cauchy–Schwarz give row 1995's (I1), for $|c|=1$ and every smooth $g$,
\[
 |\operatorname{Cov}_\theta(c\cdot U_e,g)|
       \le\sum_f\rho_\theta(e,f)(E_\theta|\nabla_f g|^2)^{1/2}.
\]
Row 1995's Lemma F1 already tests $g=c\cdot U_e$. We also use open paths. The inequalities below apply to any nonnegative coefficients satisfying these tests. Route A keeps the signed covariance for an arbitrary linear combination of links. It asks for a common squared scalar response $L<1/(4\beta^2)=625/2601$.

Fix $e$ and write $P$ for a directed path between its endpoints. Let $W_P$ be its ordered link product. Each of the four plaquettes at $e$ gives a path of three other edges. Their middle edges lie at four distinct transverse offsets. Their side edges meet four distinct neighbours at each endpoint. Thus the four paths share no edge when $n\ge4$. Work first at zero field in the full spatial Wilson law. Endpoint gauge invariance gives, for a quaternion $c$ of Euclidean norm one,
\[
 E(c\cdot U_e)^2=1/4,\qquad
 E[(c\cdot U_e)(c\cdot W_P)]=\tfrac14 E\operatorname{Re}(U_eW_P^{-1}).
\]
Both means vanish. Each edge in $P$ contributes $3/4$ to the expected squared gradient of $c\cdot W_P$. For each such edge the product, with other edges fixed, is an isometry of the round sphere. A common left rotation $h$ at the initial vertex replaces the testing vector on both products by $h^{-1}c$. Its Haar second moment is $I/4$.

Suppose $D(e,f)\ge0$ bounds the one-source covariance against the sum of the link energy norms as in row 1995 (I1). Test first with $c\cdot U_e$, then with each $c\cdot W_P$. This gives $D(e,e)\ge1/(2\sqrt3)$ and $\sum_{f\in P}D(e,f)\ge p/(2\sqrt3)$, where $p$ is the Wilson plaquette mean on the cube. Thus every row sum is at least $(1+4p)/(2\sqrt3)$. The constant vector gives the same lower bound on the operator norm, without a symmetry assumption on $D$. This tests any representation of the covariance, including the Poisson gradient in row 1995. It uses all spatial links under the actual law.

## The zero-field obstruction

**PROVED by hand.** At $\beta=51/50$ let $a$ be the first-coordinate mean for normalized $e^{\beta c\cdot v}dv$ on $S^3$, with $|c|=1$. Then $p\ge a>6/25$. Consequently any nonnegative matrix $D$ with property (I1) at zero field satisfies
\[
             \beta\|D\|_{2\to2}>\frac{2499}{2500\sqrt3}>\frac12.       \tag{1}
\]
In particular the scalar bound $11/50$ of rows 1994/1998 cannot be converted to the required matrix bound by choosing another integration-by-parts representative.

**Proof of the plaquette estimate.** Row 1617 (12) gives the increasing electric scores of the bond convolution, using row 843, Lemma 3.1. The following kernel argument suffices at this coupling. Put $t=u\cdot v$ for two unit quaternions. The kernel $(t-a)e^{\beta t}$ has Haar mean zero in either variable. Its Taylor coefficient at order $k\ge1$ is
\[
       \frac{\beta^{k-1}}{(k-1)!}(1-a\beta/k).
\]
These coefficients are positive. Indeed $a=a_4(\beta)<\beta/4$ by the recurrence of row 1994, and $\beta<2$. The kernel $t^k-b_k$, where $b_k=\int (u\cdot v)^k dv$, is positive semidefinite. It is the Gram kernel of $u^{\otimes k}-\int v^{\otimes k}dv$. Rotation invariance makes $b_k$ independent of $u$. Subtract the means of the powers in the Taylor series. The constant disappears, and the series converges uniformly. This proves positivity of the insertion kernel.

Choose one direction of the marked plaquette as the transfer direction on the spatial three-torus. Between successive two-dimensional layers every crossing plaquette supplies $e^{\beta u\cdot v}$ on one bond after gauge transport. These kernels are positive by the same tensor expansion. On the marked bond replace its kernel by $(t-a)e^{\beta t}$. The tensor product is still positive. Gauge averaging over temporal bonds gives the orthogonal projection on invariant functions, by Haar invariance. The product kernel commutes with the projection since the simultaneous endpoint rotations preserve every $u\cdot v$. Multiply on both sides by the positive within-layer half-weight. This gives a positive operator $T_*$ for the marked step and a positive operator $T$ for each ordinary step. The trace with the one insertion is $\operatorname{Tr}(T_*T^{n-1})=Z(p-a)$, by direct multiplication of the layer kernels, as in outline GL8. It equals the nonnegative trace of $T^{(n-1)/2}T_*T^{(n-1)/2}$ by cyclicity. The smooth kernels on the compact finite layer are bounded and Hilbert–Schmidt, so all traces here exist for $n\ge4$. This argument retains the periodic gauge projection.

For the rational lower bound, row 1994 proves $a_d(t)=t/(d+t a_{d+2}(t))$, where $a_d$ is the tilted mean on $S^{d-1}$. Its proof integrates the derivative of the spherical coordinate density. At $t>0$ the reflected positive half gives $a_d(t)>0$ and $a_d'(t)=\operatorname{Var}_t(v_1)>0$. Thus $a_6(1)<1/6$ and $a_4(\beta)>a_4(1)>6/25$. Insert this in the row-sum estimate. For the last sign in (1), $\sqrt3<7/4$ and $2499/1250>7/4$. [Row 1617, (12)](gap-vir-down-astra62.md) · [Row 1994, one-bond constant](gap-bn-astra62.md)

**PROVED scope.** The lower bound (1) applies to every uniform entrywise majorant that includes zero field. More generally, suppose the argument bounds the entries of (7.1) with nonnegative coefficients $D_\theta(e,f)$ valid in (I1), and $D_{s\theta}(e,f)\le D_\theta(e,f)$ for $0\le s\le1$. The entrywise root-mean-square over *every* allowed neighbour law is at least $D_0(e,f)$. Multiply by $\beta$ and test the constant vector. Its norm already exceeds $1/2$. This holds for arbitrary volume-dependent coefficients of arbitrary range, with all fields and links integrated. The actual average in (7.1) need not have this monotonicity. Its base bound (TN-b) has the different threshold $\kappa_+>1$.

## An obstruction after the actual neighbour average

**PROVED by hand.** Fix any even cubic torus of side $n\ge4$. The following class allows field-dependent coefficients, arbitrary ranges, and different forests for different tests. A forest can span the torus, have chords in the ambient lattice, or have arbitrarily large diameter.

For $x,v\in M$ write $\theta=\beta(x+v)$ and let $D(e,f;x,v)\ge0$ be measurable. For an edge $e$ use five paths $P$, namely $e$ and the four three-edge paths above. Assume the following for each $e,P,x,v$. There is a forest $F$ such that for the field $\theta^F=\theta\,1_F$, every element $c$ of a fixed real orthonormal basis of the quaternions satisfies
\[
 \operatorname{Cov}_{\theta^F}(c\cdot U_e,c\cdot W_P)
 \ \le\sum_{f\in P}D(e,f;x,v)
       \big(E_{\theta^F}|\nabla_f(c\cdot W_P)|^2\big)^{1/2}.             \tag{2}
\]
The same forest serves the four components for this one path. It may depend on the whole draw and may differ between the five paths. For example, all eleven links incident to the two endpoints of $e$ form a tree. The endpoints have no common neighbour in the bipartite graph. An estimate that reads those fields and covers every completion must allow the completion by zero. More generally, it suffices that the union of the fields retained for the entries on each test path is acyclic and the bounds hold for all its completions.

For a fixed set of observed links, the same conclusion holds if the coefficients use only the observations and the bounds hold for conditionally almost every completion. Fix $x$ and the observed neighbour links. The remaining neighbour links have a strictly positive conditional density under $m_{-2\beta x}$. Setting $v_f=-x_f$ off the observed set gives the zero completion. All test moments and gradient norms in (2) are continuous in those links by integration on a compact space. A strict failure at the zero completion would persist on an open set of positive conditional probability. This argument applies equally to a fixed observed plaquette in (10).

Take the exact supremum and average from the right side of row 1995 (7.1), using $D$ as the entry estimate. Call the resulting matrix
\[
      A_D(e,f)=\beta\sup_{x,\mu}\bigg(\int D(e,f;x,v)^2\,\mu(dv)\bigg)^{1/2}.
\]
Here $\mu=m_{\beta(y+y')}$ or $m_{\beta y}$ with arbitrary pins. Then
\[
                         \|A_D\|_{2\to2}>51/100.                       \tag{3}
\]
The required upper bound is strictly below $1/2$. The theorem applies to the optimal entries if one takes a supremum over all completions after observing such a forest. It also allows $D$ to depend on the outer law $\mu$ when (2) holds for that choice. The proof needs only $\mu=m_{-2\beta x}$. No monotonicity under field erasure is used.

**Trace of the five tests.** For any field law in (2), write $m_e=EU_e$ and $m_P=EW_P$. Summing the four inequalities over $c$ gives
\[
  2\sqrt3\sum_{f\in P}D(e,f;x,v)
       \ \ge\ E(U_e\cdot W_P)-m_e\cdot m_P.                            \tag{4}
\]
Indeed $\sum_c |\nabla_f(c\cdot W_P)|^2=3$ pointwise since the map on $f$ is an isometry onto $S^3$. Cauchy–Schwarz on the four square roots gives $2\sqrt3$. The claim holds with the covariance on the left of (2) of either sign.

**The forest means.** We use the forest integration from rows 1367, 1994 and 1999, especially (11) of row 1999. At fixed zero-field configuration, average independent Haar gauges at the vertices. In each component retain the root gauge and the transformed tree increments, oriented from parent to child. These variables are independent Haar. Indeed the next child gauge gives a fresh Haar increment for every choice of the previously exposed variables. The field weight factors over increments. Its root-averaged normalizer is constant in the starting configuration. Thus tilting on a forest leaves the mean of every gauge-invariant observable equal to its zero-field value. In (4) the first term is $1$ for $P=e$ and $p$ for a staple.

If the endpoints belong to different components, independent central signs on the components give $m_e=m_P=0$. Otherwise let $\gamma$ be the unique path in $F$ between them, rooted at the initial endpoint. For either open path $Q=e,P$ the product $W_Q W_\gamma^{-1}$ is a loop at that root. Under the gauge change it is conjugated by the independent root gauge. The mean of this conjugation is its real part, since conjugations fix the real axis and have no common nonzero fixed imaginary vector. The transformed $W_\gamma$ is the ordered product of independent tilted increments. Each has a mean of norm $a_4(|\theta_f|)$. It follows that
\[
      m_Q=E_0\operatorname{Re}(W_Q W_\gamma^{-1})\, B_\gamma,\qquad
      |B_\gamma|=\prod_{f\in\gamma} a_4(|\theta_f|).                   \tag{5}
\]
An oppositely oriented edge uses the inverse increment and has the same mean norm. Formula (5) applies to every open product with these endpoints.

Put $a_e=a_4(|\theta_e|)$ and $q=a_4(2\beta)$. If $e\in F$, then $\gamma=e$. The losses $m_e\cdot m_P$ are exactly $a_e^2$ for the direct test and $p a_e^2$ for a staple. If $e\notin F$ and the endpoints are connected in $F$, the unique path has at least three edges. The torus graph is simple and bipartite. Both mean norms in (5) are then at most $q^3$. In all cases (4), summed on the five disjoint edge sets, gives the pointwise bound
\[
  2\sqrt3\sum_f D(e,f;x,v)
         \ \ge\ (1+4p)(1-a_e^2)-5q^6.                                 \tag{6}
\]
The small subtraction allows the forests to change between tests and with the pins. No choice of a measurable forest is needed, since (6) has eliminated it.

**An admissible draw with an exact second moment.** Draw $V\sim m_0$. Given $V$, draw the $X_f$ independently with law proportional to $e^{-2\beta X_f\cdot V_f}dX_f$. Its one-link normalizer is constant by rotation invariance. Thus Bayes' rule gives $V\mid X=x\sim m_{-2\beta x}$. This is an outer law allowed in (7.1), with $y=y'=-x$. Also $E[X_e\cdot V_e]=-q$. With $r_e=\beta|X_e+V_e|$,
\[
 E r_e^2=2\beta^2(1-q),\qquad E a_4(r_e)^2\le \beta^2(1-q)/8.          \tag{7}
\]
The second bound uses $a_4(r)\le r/4$, including $r=0$ by symmetry. The use of random $X$ only tests the supremum over its deterministic values. For each entry $A_D(e,f)\ge\beta(E D^2)^{1/2}\ge\beta E D$ in this joint law.

Here $3/7<q<9/20$. For the lower bound use $a_6(2)<2/6$ and $a_4(2\beta)>a_4(2)$. For the upper bound use $a_8(2)<1/4$, whence $a_6(2)>4/13$. Therefore $q<(51/25)/(4+8/13)<9/20$. Since $\beta^2<21/20$, (7) gives $E a_4(r_e)^2<3/40$. Also $(9/20)^3<1/10$, so $5q^6<1/20$. With $p>6/25$, the mean right side of (6) exceeds
\[
                     (49/25)(37/40)-1/20=1763/1000>7/4>\sqrt3.
\]
Each row sum of $A_D$ thus exceeds $\beta/2$. Test its operator norm on the normalized constant vector to obtain (3). Unbounded matrix entries already violate the desired estimate. The proof uses the full, normalized outer Wilson law and every spatial volume in the stated family. [Forest calculation of row 1999](gap-bnfull-astra62.md) · [Check 2000](gap-bnfull-astra62-check-opus.md)

### Keeping long cycles at full strength

**PROVED.** Replace the forest in (2) by any graph $G$ with at most one cycle in each connected component. Let every such cycle have length at least $\lceil\sqrt n\rceil$. Keep the exact strengths and directions on $G$. Zero the field on its complement. The choice of $G$ may still depend on the pins and the test. Then (3) holds for all sufficiently large even $n$, uniformly over those choices. This includes retaining every link of one coordinate direction, with all $n^2$ winding cycles intact. The gauge description of a component with one cycle is prior work. The estimate below controls the effect of cutting that cycle on the five tests. [Row 1339, cycle observables](gap-solve45-astra62.md) · [Check of the orbit description, S25](gap-seed2-check-opus.md)

At a fixed zero-field background $w$, integrate vertex gauges $g$ as for (5). Normalize the field factor on each edge by its one-link Haar mean. Its kernel in the two endpoint gauges is
\[
 K_{ij}(s,t)=\exp\{\theta_{ij}\cdot(s w_{ij}t^{-1})\}/Z_4(|\theta_{ij}|),
 \qquad Z_4(r)=\int e^{r u_0}\,du .
\]
Its integral in either argument is one. Its values are between $\varepsilon=e^{-4\beta}$ and $\varepsilon^{-1}$, since $|\theta_{ij}|\le2\beta$. Reversing a path replaces a kernel by its transpose. Let $\Pi$ be the constant kernel 1. Each $K$ is $\varepsilon\Pi+(1-\varepsilon)B$ with $B$ nonnegative and integrating to one in either argument. Each $B$ preserves $\Pi$ on both sides. In a product of $m$ kernels, expand the first $m-1$ in this form. Terms with any $\Pi$ sum to $[1-(1-\varepsilon)^{m-1}]\Pi$. The remaining normalized kernel is a product of $B$'s followed by the last $K$. Its values are bounded above by $\varepsilon^{-1}$. Thus the product differs pointwise from 1 by at most $\varepsilon^{-1}(1-\varepsilon)^{m-1}$.

Fix the two endpoints of the test. After a gauge change an open path product depends on $g$ only at those endpoints. In each component with a cycle, mark the attachment to the cycle of each test endpoint in that component. An endpoint on the cycle marks its own site. If there is no mark, choose any cycle vertex. Between consecutive marks choose a longest arc. With one mark the arc goes round the entire cycle. Its length $m$ is at least half the cycle length. Trees attached to the arc interior contain no test endpoint. Integrate their gauges from the leaves inwards. Each integral gives 1. Integrating the interior of the arc now gives precisely the product kernel above, also when its endpoints coincide.

Delete one field edge from each chosen arc to obtain a forest $F$. For the cut law the arc product is exactly $\Pi$. The ratio of the two unnormalized marginal weights on the remaining variables is the product of the uncut arc kernels, up to constants independent of those variables. This comparison retains the old Wilson background $w$. There are at most $n^3$ cycles. Put
\[
 \delta_n=\varepsilon^{-1}(1-\varepsilon)^{\sqrt n/2-1},\qquad
 d_n=\left(\frac{1+\delta_n}{1-\delta_n}\right)^{n^3}-1
 \quad (\delta_n<1/2).
\]
Normalization puts the density ratio between $(1+d_n)^{-1}$ and $1+d_n$. Here $n^3\delta_n\to0$, since $1-\varepsilon\le e^{-\varepsilon}$ and $\log n\le4 n^{1/4}$ by integration. Also $\log((1+\delta)/(1-\delta))\le4\delta$ for $0\le\delta\le1/2$ by bounding the derivative. Thus $d_n\to0$.

Expectations of real tests bounded by one now differ by at most $d_n$. The same bound holds for each vector mean in Euclidean norm, by testing unit directions. In (4) the direct loss increases by at most $2d_n$. Each staple can lose at most $3d_n$, one from its plaquette mean and two from the product of means. The averaged right side of (6) is therefore greater than $1763/1000-14d_n$. This exceeds $\sqrt3$ for all sufficiently large $n$. It gives (3) on an unbounded sequence of allowed cubes, enough to exclude a uniform TN bound for this class.

## A direct test of the full field

**PROVED necessary condition.** Use the joint law $(X,V)$ of (7), without erasing any field. Given the pins, draw two independent inner fields $U,U'$ from $m_{\beta(X+V)}$. Let $H=E[U_e\cdot U'_e]$, $J=E[U_e\cdot W_P(U')]$, and $p_i=E[U_e\cdot W_P(U)]$, for one three-edge staple. The joint law has the cube symmetries, so these three values are common to every oriented edge and corresponding staple. For $D=\rho_\theta$, (4) applies in the actual inner law. Taking expectations gives
\[
  \|A_\rho\|\ \ge\ \frac{\beta}{2\sqrt3}\{1-H+4(p_i-J)\}.             \tag{8}
\]
Here $A_\rho$ is the matrix from the explicit right side of (7.1) after taking square roots. For the full family $A_\rho=\bar a$. Every explicit outer law in (7.1) is a one-step pinned or free kernel. Conversely, conditioning on the following slice gives the mixture in (7.1). In particular $m_{-2\beta x}=Q_1^{-x}(-x,\cdot)$ is an allowed outer law even if one uses only pinned ends. Conditional independence gives $E[U_e\cdot U'_e\mid X,V]=|m_e|^2$ and the corresponding identity for $J$. The constant-vector test proves (8). The statistic needs no approximation to a Poisson solution.

### A necessary overlap in a Wilson slab

**PROVED by hand for the full matrix.** There is also an admissible draw for which the inner plaquette term has a proved lower bound. Take the joint density of $X,U,V$ relative to three product Haar measures proportional to
\[
  \exp\!\big(\beta S(U)+\beta S(V)+\beta\langle X,U\rangle
                                      +\beta\langle U,V\rangle\big).
\]
At fixed $X,V$ the inner law is again $m_{\beta(X+V)}$. Given $U,X$, the outer $V$ has law $m_{\beta U}$. Thus $V\mid X$ is a mixture of allowed outer laws in (7.1). Squaring the entry before integration allows this mixture. This test concerns the explicit matrix $A_\rho$.

Integrating $X$ gives a constant. The remaining pair is the temporal-gauge form of a Wilson slab with two spatial layers and open ends. To restore the rungs, insert independent Haar variables at the spatial vertices. Use them as gauges on the second layer. The product Haar measure and $S(V)$ are invariant, and each $U_e\cdot V_e$ becomes the trace of its mixed plaquette. Read an axis of the marked plaquette as periodic time. The cross section now includes both levels and the rungs between them. The product of crossing bond kernels and the vertex projection have the same form as in the proof of (1). An open transverse boundary only removes edges and their plaquettes from that product. Replacing the marked kernel as before gives $p_i\ge a_4(\beta)>6/25$ for every spatial plaquette of $U$. It also gives $b:=E[U_e\cdot V_e]\ge a_4(\beta)$ for a mixed plaquette, by using the spatial axis of $e$ as time.

Use $H,J$ from (8) in this slab experiment. Its same five tests imply that $\|A_\rho\|<1/2$ requires
\[
                 H+4J>1+4p_i-\sqrt3/\beta>13/50 .                    \tag{9}
\]
For the second sign, $\sqrt3<26/15<(17/10)(51/50)$, so $\sqrt3/\beta<17/10$. The strict difference $49/25-17/10$ equals $13/50$.

**A check on the overlap term.** In this experiment $a=a_4(\beta)$ and $E[X_e\mid U,V]=a U_e$. Let $m_e=E[U_e\mid X,V]$. By conditional expectation and Cauchy–Schwarz applied to $X_e+V_e$,
\[
       H=E|m_e|^2\ge\frac{(a+b)^2}{2(1+ab)}
                    \ge\frac{2a^2}{1+a^2}>\frac{72}{661}.
\]
For $b\in[a,1]$ the derivative of the fraction has the sign of $2+ab-a^2>0$. The final expression increases with $a>6/25$. This controls part of the term in (9). An upper bound on $H+4J$ would be needed to exclude (7.1) this way. The two outer experiments have different joint laws. Their overlap values cannot be exchanged.

## Keeping a complete elementary plaquette

**PROVED.** Give each of the four staple tests at $e$ every field value on its own plaquette. For the direct test, fix any one adjacent plaquette for each $e$ before drawing the pins. Suppose that (2) holds for the completion by zero off the respective plaquette, using its actual fields. One may also keep arbitrary trees attached at a single vertex of that square and disjoint forest components. Then on **every** even cube of side at least four,
\[
             \|A_D\|>\frac{\beta}{2\sqrt3}\,\frac{171}{100}>\frac12.     \tag{10}
\]
In particular, this excludes bounding each of the twelve adjacent entries from the four ordered fields on its common plaquette, and the diagonal from one preassigned plaquette, with bounds valid for every completion. The coefficients can use the four directions as well as the four lengths. The argument also allows the estimator's test completion to erase any subset of these four fields after seeing the pins.

**The law on one square.** Integrate the attached trees from their leaves as in (5). Put $s=U_e$, $w=W_P$, $R=s^{-1}w$ and $t=\operatorname{Re}R=s\cdot w$. With no external field, $s$ is Haar and independent of $R$. A tail gauge acts transitively on $s$ and fixes $R$. A head gauge conjugates $R$, so $ER=p$ and $E[tR]=E[t^2]$ are real quaternions. First tilt only $s$ by its field of length $r_0$. This leaves its independence of $R$ intact. Write $s_0=Es$, $w_0=Ew=p s_0$, $a_0=|s_0|=a_4(r_0)$. Expectations without a subscript in the square proof use this one-field law.

At the two internal vertices of $P$, Haar gauges preserve $s,w$ and send the three path increments to a uniform triple with product $w$. The first two transformed increments are independent Haar and determine the third. Thus the additional density in $w$ is the convolution $K(w)$ of the three normalized one-link tilts, divided by $Z=E K(w)$. Write their lengths in path order as $r_1,r_2,r_3$, $A=\prod_{j=1}^3 a_4(r_j)$. Reversing an increment inverts its field direction.

**Three- and four-link kernels.** Write $k_r(u)=e^{r\operatorname{Re}u}/Z_4(r)$. A normalized tilt in direction $h$ is a translate of $k_r$. The central kernels commute with translations under convolution, so all the directions combine into one unit quaternion. For $m=3,4$ the convolution has constant part 1, first harmonic $4(\prod_j a_4(r_j))h\cdot u$, and a remainder of sup norm at most
\[
           10\left(\prod_j a_4(r_j)\right)\prod_j(r_j/6).                \tag{11}
\]
To check this, use the normalized spin-$k/2$ multiplier $b_k(r)=I_{k+1}(r)/I_1(r)$ of GL3. Thus $b_1=a_4$, $b_2\le a_4 r/6$, and $b_{k+1}/b_k\le r/[2(k+2)]$ by GL4. At $r=0$ the positive-degree coefficients vanish. The spin character has absolute value at most its dimension $k+1$ by unitarity. Its coefficient in the central convolution is $(k+1)\prod_j b_k(r_j)$ by character orthogonality. The first character is $2\operatorname{Re}u$. The tail begins at $k=2$ with absolute majorant $9\prod_j b_2(r_j)$. Successive majorants have ratio at most $2(21/80)^3<1/20$, since $r_j\le2\beta<21/10$ and $k\ge2$. The geometric sum gives (11). This uses Ethan Sussman and Levent Alpoge's GL3–4, with Claude and Codex, outline lines 2197–2239. Row 843, Lemma 3.1, identifies the fundamental multiplier with the tilted mean.

Put $K(w)=1+4A h\cdot w+B(w)$ and $T=10A\prod_{j=1}^3(r_j/6)$. Then $\|B\|_\infty\le T<A/2$ when $A>0$, since $10(7/20)^3<1/2$. The weak bounds include $A=0$. At fixed $R$, the integral of $K(sR)$ over the tilted $s$ is a translated four-link convolution (invert the first kernel). By (11) it differs from 1 by at most $\bigl(4+10(7/20)^4\bigr)(9/20)^4<1/5$. Here $(7/20)^4<1/50$ and $(9/20)^3<1/10$. Thus $Z>4/5$ for every background law of $R$.

**Second moments.** For a one-link tilt at radius $r$, put $a=a_4(r)$. Each transverse second moment is $a/r$, and the longitudinal second moment is $1-3a/r$. These follow by transverse rotation and integration of the derivative of $(1-u^2)^{3/2}e^{ru}$ on $[-1,1]$. The transverse covariance is at most $1/4$. The longitudinal variance equals $a/r+a(a_6(r)-a)$ by the sphere recurrence. Here $a_6\le a_4$. Passing from dimension four to six reweights the folded coordinate $u\in[0,1]$ by the decreasing factor $1-u^2$, while its conditional signed mean $u\tanh(ru)$ increases. Taking two independent folded coordinates proves that their covariance has nonpositive sign. At $r=0$ all four variances equal $1/4$. This also recovers the one-link covariance estimate used in rows 785/790 and 1999.

For $r\le2\beta$, $a/r\ge1/(4+r^2/6)>5/24$. Hence the uncentred second moment matrix of $s$ has norm below $3/8$. Right multiplication by the independent $R$ is an isometry, so the same bound holds for $w$. Denote the centred covariance matrices by $V_s,V_w$. We have $\|V_s\|\le1/4$ and $\|V_w\|<3/8$. Also $0<p<3/4$ and $\operatorname{Var}(t)<3/5$. For these last two bounds use the zero-field Wilson law, which gives the unchanged law of $t$. Condition on all links except $e$. The sum of the four unit staples gives a one-link tilt of radius $r\le4\beta$. Positive longitudinal variance gives $a^2+3a/r\le1$ for $r>0$. With $r<9/2$ this forces $a<3/4$, hence $p<3/4$. Since $r^2<18$, the longitudinal second moment is at most $1-3/(4+r^2/6)<4/7$. The transverse moment is at most $1/4$. These bounds apply in the fixed direction $w$ and give $E t^2<3/5$.

**The centred trace.** Set $Y=(s-s_0)\cdot(w-w_0)$. Before adding $K$, $EY=p(1-a_0^2)$. Write $\Delta s,\Delta w$ for the changes of the two means after adding $K/Z$. The new trace covariance equals
\[
          p(1-a_0^2)+Z^{-1}\operatorname{Cov}(Y,K)-\Delta s\cdot\Delta w .
\]
We have $\operatorname{Cov}(s,w)=pV_s$ and $\operatorname{Cov}(t,w)=s_0\operatorname{Var}(t)$ by the two moments of $R$ above. Consequently
\[
 \operatorname{Cov}(Y,h\cdot w)
   = h^T[\operatorname{Var}(t)I-p^2 V_s-V_w]s_0 .
\]
The norm of the bracket is below $3/5$. Indeed $p^2 V_s+V_w$ is positive with norm below $(3/4)^2/4+3/8<3/5$. The subtraction matters in this estimate. Also $|Y|\le(1+9/20)(1+(3/4)(9/20))<2$, so $|\operatorname{Cov}(Y,B)|\le2T$.

For the changes of mean, testing unit directions and using Cauchy–Schwarz gives
\[
 |\Delta s|\le Z^{-1}(p A+T/2)\le5A/4,\qquad
 |\Delta w|\le Z^{-1}(3A/2+5T/8)<12A/5 \quad(A>0).
\]
The first terms use $pV_s$ and $V_w$. The second terms use their respective single-vector standard deviations, at most $1/2$ for $s$ and $\sqrt{3/8}<5/8$ for $w$. Both changes vanish at $A=0$. Thus the additional loss below $p(1-a_0^2)$ on each staple is at most $3a_0A+(5/2)T+3A^2$. The additional loss below $1-a_0^2$ on the direct test is at most $(5/2)a_0A+(25/16)A^2$, by squaring the changed mean.

**The average.** In draw (7) the physical radii on distinct links are independent with the same law. Conditional on $V$ the $X_f$ are independent, and each $X_f\cdot V_f$ has a distribution independent of $V$. Write $v=3/40$. Equation (7) gives $E a_4(r)^2<v$ and $E r^2<6/5$. Hence $E[a_0 A]\le v^2$, $E A^2\le v^3$ and $ET\le 10(E r^2/24)^3<1/800$. For masks chosen after seeing the pins these upper estimates still use the original four independent radii, since masking only decreases each factor. The losses above add less than $11/500$ per staple and $3/200$ on the direct test. Indeed
\[
   3v^2+5/1600+3v^3<11/500,\qquad (5/2)v^2+(25/16)v^3<3/200 .
\]
The sum of the five expected traces exceeds $(49/25)(37/40)-4(11/500)-3/200=171/100$. Apply (4) and the constant-vector test. Since $\sqrt3/\beta<17/10$, this proves (10). Clearing denominators in the two small loss comparisons gives $1361<1408$ and $15075<15360$. The square estimate uses a nonlinear test and the response to all four field directions. It preserves the entire spatial Wilson action throughout.

## Full-field GUIDE measurements

**GUESSED test protocol, fixed before the run.** Estimate the right side of (8) on cubes of side 4, 6 and 8. Use 24 independent draws of the outer field and pin per size. Use hot and identity starts equally often for the outer heat bath. Start two inner chains separately at the same pins, one hot and one at the identity. Use 96 outer sweeps and 96 inner warm-up sweeps, then 64 inner measurements two sweeps apart. Use full-volume averages over all links and four staples with no mode selection. Compute errors across the 24 outer blocks. Call the result evidence against the full matrix criterion only if the mean minus four block standard errors exceeds $1/2$ at all three sizes and both the hot/cold outer split and the early/late measurement split differ by less than $0.01$ in the matrix statistic at each size. Check the four-staple mean against a direct plaquette product. All sampling and errors in this test are GUIDE only.

**GUESSED from Monte Carlo.** All three sizes met the prespecified criteria. The table estimates the lower test in (8) for the true, uncut field. The unit of the standard error is one independent outer block.

| Cube side | $H$ | $p_i$ | $J$ | Estimated RHS of (8) | Block SE | Mean minus four SE |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 0.06492 | 0.24642 | 0.01657 | 0.54605 | 0.00106 | 0.54179 |
| 6 | 0.06420 | 0.24595 | 0.01609 | 0.54627 | 0.00041 | 0.54464 |
| 8 | 0.06410 | 0.24642 | 0.01592 | 0.54705 | 0.00048 | 0.54514 |

On row 1995's $4\alpha^2$ scale, the three point estimates for the lower test are between 1.19 and 1.20, against its linear-mode GUIDE floor of about 0.37. The largest absolute hot/cold split was 0.00144 or less. The largest early/late split was 0.00162 or less. The direct plaquette product agreed with the four-staple expression in the first measurement of every block. Each cross term used the two separate inner chains. These data suggest (TN-a) itself fails at $51/50$. Finite warm-up, sampling error and the limit over cube sizes remain uncontrolled.

The script uses row 1992's heat bath. Run `bash ym4d-m1r51/run_guide.sh` from the lane folder on the Mac mini. The numeric lock was acquired with 64 percent memory free and released after all 72 blocks. NumPy used one BLAS thread. The complete output is `/tmp/sa-gap-m1r51-astra62.o44O1O/replica-guide.jsonl`, SHA-256 `e8885946a826a69f1cb3fcc03600aa85dbc881118710117b2907fb0f07ac96ee`. The lock record is beside it in `replica-guide.log`. [Replica measurement](../ym4d-m1r51/replica_guide.py) · [Launcher](../ym4d-m1r51/run_guide.sh)

## Verification and summary

**PROVED by hand, author only.** The zero-field norm bound (1) already excludes uniform entrywise majorants. The exact draw (7) excludes the more general forest estimates in (2), even with long winding cycles as specified above. The complete-plaquette estimate (10) also excludes treating each of the four neighbouring plaquettes separately at its full field. These tests concern the integrated Wilson law, allow coefficients of arbitrary range, and hold on arbitrarily large cubes. They do not use a heat-bath gap or a conditional bound on individual gauge orbits.

**ARGUED scope.** With all fields present, (8) is an exact necessary test and (9) is an exact requirement in a second admissible experiment. The measured values of (8) exceed the TN threshold. A proof of that sign on arbitrarily large cubes is open. The scalar estimate (BN′) allows cancellations between links. Row 1993 §10 would give exponential decay for bounded gauge-invariant slice observables in every Gibbs limit of rectangular tori from one uniform scalar estimate. The present results supply neither that estimate nor (TN-b).

All proof comparisons have written arithmetic. Fourteen groups of comparisons also passed the exact rational replay `python3 ym4d-m1r51/check_constants.py`. On the lead machine, add `--lean` for the optional integer replay in Lean 4.36.0. Its intended trusted base is the Lean kernel with Init and ordinary `decide`. The kernel replay is pending. The probability and operator arguments are hand proofs. The GUIDE uses floating point and has no proof weight. [Exact replay](../ym4d-m1r51/check_constants.py) · [Lean statements](../ym4d-m1r51/MatrixBounds.lean)

RESULT: PROVED a matrix norm above $51/100$ for the forest-completion class in (2)–(3), and above $1/2$ even when each staple test keeps all four fields of its plaquette as in (10). The exact two-replica test (8) exceeds $1/2$ at GUIDE level on all three sampled cubes. Unrestricted (BN′), (TN) and infinite-time (M-1r) at $51/50$ remain open.

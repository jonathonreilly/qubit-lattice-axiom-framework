# TH120. Two events on a Wilson circle and the cost of reading their sign

20 December 2026 UTC. Working argument on one model lineage. No independent verification, empirical input or continuum claim. Use [TH119](theta119.md) and [GD119 §1](singular119.md) at revision `7eaf0c723d6e311f60fe29f0e7df283668eb6802`. The unconditional estimates below concern the actual 4D pure isotropic SU(2) Wilson transfer. The required uniform lower remains open.

## 1. A single event repeated through the interval

Take spatial side $s$ dyadic, $s\ge8$, $V=s^3$, probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial halves, all time links and the true Perron normalization. Use $R=B^*B$, $C=BB^*$ of GD119, their common second eigenvalue $r$ and $Z_j=\operatorname{Tr}R^j$. On the genuine path let
$$
 W_i=(X_i+g_iX_{i+1})/2,\qquad z_i=W_i+G_i/(2\sqrt\beta).
$$
Here $g_i$ is the actual temporal transport, $G_i$ fresh independent standard normals in $12V$ dimensions. For any measurable binary decision set $H$ on this space write
$$
 A_H=B^*1_H B,\qquad a_H=\|A_H\|,\qquad h_H(w)=\Pr(w+G/(2\sqrt\beta)\in H).
$$
We have
$$
 r\le\sup_H\min(a_H,a_{H^c})\le (1+r)/2 .                       \tag{1}
$$
The lower holds even restricting to gauge-invariant decisions. Indeed use the two nodal parts of a real second eigenvector of $C$. Each part $u\ge0$ satisfies $Cu\ge r u$ by kernel positivity and they have disjoint supports. Positive-eigenvalue vectors are gauge invariant. Compress $C$ to the support of either part and use $\|1_H C1_H\|=a_H$. Conversely top unit vectors of the two compressions are orthogonal, so the sum of their two expectations is at most $1+r$ by expanding in the eigenbasis. Zero compressions are immediate. Use $r=0$ trivially for the lower.

For even $L\ge 4$, use the ordinary $2L$ circle, or on the neutral transfer insert the center averages at **every** crossing throughout as in [round 119 §1](sources119-slow.md). In that version replace $B$ by $BP_0$, $r$ by $r_*$ and **all** traces and laws by the neutral ones. Include the center in $g_i$. Use decisions invariant under the row gauges and also the center for this version. Define
$$
 E_H=\left\{\sum_{i=0}^{L-1}-\log h_H(W_i)\le 1\right\},\qquad
 T_L=Z_{2L}\sup_H\min(\Pr(E_H),\Pr(E_{H^c})),
$$
using invariant decisions. Then
$$
 \boxed{\quad
 \left(\frac{(r^L-e^{-1})_+}{1-e^{-1}}\right)^2
 \le T_L\le e Z_L\left(\frac{1+r}{2}\right)^L .\quad}            \tag{2}
$$
In particular $T_L\le1/4$ implies $r^L\le (1+e^{-1})/2$. The upper implies this test passes if $L(1-r)\ge2(1+\log(4Z_L))$. The extra log heat on this converse is charged once.

**Proof.** Take any nonnegative unit boundary $f$ on physical rows. On an open $L$-bond path use $f$ at both ends with normalizer $b_f=\langle f,R^L f\rangle$. Denote this law by $Q_f$, and the law of the same segment of the $2L$ circle by $P$. With $K_L$ the true kernel,
$$
 \frac{dQ_f}{dP}=\frac{Z_{2L} f(X_0)f(X_L)}{b_f K_L(X_0,X_L)},\qquad
 E_P(dQ_f/dP)^2=Z_{2L}/b_f^2 .                                   \tag{3}
$$
In fact the joint endpoint density under $P$ is $K_L^2/Z_{2L}$. This exact cancellation applies even to TH119's $f=1_A\sqrt{d\eta_L/dx}/\sqrt{\eta_L(A)}$, with $b_f=Z_L q_1(A)$. A qualifying event there costs $b_f^{-2}\le(64[1+\log(2B_{\rm heat})]^2)^2$ for its heat upper $B_{\rm heat}$. No denominator depending on the stationary probability is needed.

The conditional expectation of the indicator of $L$ consecutive decisions in $H$ is $Y_H=\prod_{i<L}h_H(W_i)$. For invariant $H$, Gaussian completion of the square and integration of each time transport as in GD119 give the marked kernel $A_H$. Thus $E_P Y_H=\operatorname{Tr}(A_H^L R^L)/Z_{2L}\le a_H^L Z_L/Z_{2L}$. Markov gives the upper by (1). For a nonnegative unit top vector $f$ of $A_H$ we have $E_{Q_f}Y_H=a_H^L/b_f$. Hence $b_f Q_f(E_H)\ge (a_H^L-e^{-1})_+/(1-e^{-1})$, using $b_f\le1$. Apply Cauchy with (3) and use both nodal sets of (1), taking the second decision to be the whole complement. This proves (2).

**A geometric sufficient condition.** Let $d^2$ be the sum over the first $L$ bonds of squared ambient midpoint distances, minimizing separately over row gauges on each bond (and the center in its version). Every pair in $E_H\times E_{H^c}$ satisfies
$$
                  \beta d^2\ge L\log(L/4).                       \tag{4}
$$
Indeed at any two optimally aligned means $w,w'$ the Gaussian affinity is $e^{-\beta|w-w'|^2/2}$. Cauchy on the two decision cells bounds it by $\sqrt{1-h_H(w)}+\sqrt{h_H(w')}$. Each sum of the corresponding error probabilities is at most one by $1-u\le-\log u$. Average, use Cauchy and Jensen. Thus it suffices that no two sets of $P$-mass at least $1/(4Z_{2L})$ be so separated. For example if every 1-Lipschitz reading for $d$ has both tails about a median bounded by $2e^{-t^2/(2D)}$, separation squared is at most $8D\log(8Z_{2L})$ by using distance to one set. This concentration hypothesis is stronger than (2)'s test. Only the one tail scale is needed. No comparison from a short circle with a different period is assumed.

## 2. An unconditional restriction on how the decision can read Wilson links

Return first to the ordinary transfer, $\beta\ge2$. For any rank $k$ real linear observation $D$ of the entire noisy row and any binary set $H$ measurable from $Dz$, even without invariance,
$$
 1-\min(a_H,a_{H^c})\ \ge\ c\exp[-C_0 k(\beta/b^2+b^2)] ,
         \qquad 1\le b\le s/8\text{ integral}.                    \tag{5}
$$
One can use $b\asymp\beta^{1/4}$ when it fits. Taking all coordinates gives a finite lower on $1-r$ by (1), far too small for the physical test. At a logarithmic coupling benchmark, even a global decision from $k=o(\sqrt{\log m})$ fixed-in-advance linear observations cannot have both losses of order $1/m$ or smaller. No assumption that the benchmark is the true running is made.

Here is also a support alternative for any decision using only $n$ chosen links. Take a spanning forest in their graph. If each fundamental loop has a filling by $d_e$ plaquettes, counted with multiplicity, replace $k(\beta/b^2+b^2)$ in (5) by
$$
                         n+\sum_{e\text{ off tree}} d_e^2 .       \tag{6}
$$
For $n<s$ each fundamental loop contracts, and sorting the steps by direction then cancelling gives $d_e\le n^2$. On a collection of vertex-disjoint elementary squares (6) is linear in the number of squares.

**One bond with arbitrary large return.** Use a nonnegative physical unit vector $f$, gauge invariant, with $b_1=\langle f,R f\rangle\ge1/2$. Under the one-bond version of $Q_f$, the expected scaled cost of each individual mixed or end spatial square is bounded by an absolute constant. For clarity, reduce that one coupling by half on every time step, including both spatial halves when applicable. By [RC55 §3](rare55.md) the resulting one-step norm in original units is at most $e^{62}$, by taking high even trace powers. More precisely, on a temporal length $N$ repeat exactly those $N$ parallel squares. For a set of one orientation the exponential bound in RC55 before the six-orientation Hölder step is $\exp[(62+6\log\beta/(NV))N]$. The trace Hölder step of [EN55 §1](entropy55.md) repeats the layers one axis at a time, as positive reduced crossings in a face direction and as the square root of the empty transfer on either side of the slice multiplier otherwise. Its argument works on $N,s,s,s$ with arbitrarily large dyadic $N$, since the [independent-plaquette triangular count](heat17.md) uses $3NV-3$ and the spanning-tree cap uses $3NV+1$ on these rectangles as well. Divide by the original trace, then take $N$th roots and let $N\to\infty$ at fixed parameters. On the open step this bounds the expectation of the exponential of one quarter of the scaled plaquette cost by $2e^{62}$, as the other end half is nonnegative. Use Jensen. The same estimate holds under neutral insertion since the ordinary repeated modification commutes with the center and the projection can only lower its norm.

Write $x=X_0$ and $w=W_0$. In particular $E|x_e-w_e|^2\le C/\beta$ at every edge from the mixed square. The auxiliary law under this one-bond experiment has density $(B f)^2/b_1$ by Gaussian completion and gauge invariance of $f$. It is the law of $w+G/(2\sqrt\beta)$ with a fresh independent normal. This statement for a single bond does not require $H$ invariant. The raw law of $w$ is row gauge invariant.

**Random choice of a gauge.** We construct a probability law on gauges of the row with
$$
      E |x'_e-1|^2\le C(b^{-2}+b^2/\beta)                         \tag{7}
$$
at every edge. Use a scalar tent $p(v)=c_b(1-|v|_\infty/b)_+$ on the spatial torus with $\sum p^2=1$. Then $\sum_v |p(v)-p(v+e_j)|^2\le C/b^2$ by support size and $c_b\le C b^{-3/2}$. Conditional on $x$ take independent standard Gaussian quaternions $G_y$ and form
$$
 U_v=\sum_y p(y-v) T_{vy}G_y ,
$$
where $T_{vy}$ is the product on a shortest coordinate path from $v$ to $y$, axes in fixed order. Each $U_v$ is standard normal in four real dimensions. At a neighbor $u=v+e_j$ the two paths to a common seed, including the extra edge from $v$ to $u$, differ by commuting that edge through at most $2b$ squares then cancelling consecutive inverse steps. More precisely, with axes ordered $1,2,3$, for $j=2$ this is one $1\times d$ rectangle with $d=|y_1-v_1|$ in lifted coordinates. For $j=3$ split at the bend into two such rectangles, telescoping their transported chords. For $j=1$ no rectangle is needed. All offsets use a common lift as $b\le s/8$. Each interchange changes the product by a plaquette chord, so the expected squared discrepancy is at most $Cb^2/\beta$ by Cauchy and the one-bond estimate. Expanding the conditional Gaussian square, splitting the coefficient difference from the path difference on the common support and counting the remaining terms by the tent gradient gives
$$
 E|U_v-x_{vu} U_u|^2\le C(b^{-2}+b^2/\beta).
$$

Normalize $q_v=U_v/|U_v|$. For jointly standard Gaussian four-vectors $U,V'$ one has $E|\widehat U-\widehat V'|^2\le C E|U-V'|^2$. Indeed bound the left by $4E(|U-V'|^2/|U|^2)$ and write $V'=MU+Z$ with independent centered Gaussian residual. The two terms after division are $\|I-M\|_{\rm HS}^2/4$ and $E|Z|^2/2$ by spherical symmetry and $E|U|^{-2}=1/2$. Apply conditionally on $x$ and set $x'_{vu}=q_v^{-1}x_{vu}q_u$. This proves (7), including singular joint Gaussians. Rotate $w$ by the same gauge, preserving its edgewise distances to $x$.

**Reading a projection.** Assume both norms in (5) are at least $1/2$, the other case being immediate. Use their two nonnegative top vectors as $f,g$ in the one-bond experiment. These are physical since $B$ contains the gauge projection. Each has $b_1\ge1/2$ since $A_H\preceq R$. Gauge each of two independent means by (7), then apply one common independent set of Haar vertex gauges to both. This restores both original marginals by gauge invariance, including for field-dependent choices of the first gauges. The conditional second moment matrix of the resulting difference is block diagonal in edges. A vertex sign kills every cross term between distinct edges, and left multiplication by a uniform quaternion gives each edge block its squared length times $I_4/4$. Replacing $D$ by orthonormal rows with the same span therefore gives
$$
                  E|D(w-\tilde w)|^2\le C k(b^{-2}+b^2/\beta).
$$
The two projected noisy laws have affinity at least $E e^{-\beta |D(w-\tilde w)|^2/2}$ by conditional Cauchy for mixtures. On the other hand each decision error is at most $1-\min(a_H,a_{H^c})$, since the respective successes equal $a_H/b_1(f), a_{H^c}/b_1(g)$. Apply Cauchy on the cells as in (4), then Jensen, proving (5).

For (6), gauge each tree to identity. The remaining $x'_e$ are conjugate to the corresponding loop holonomies. Each squared chord costs $O(d_e^2/\beta)$ in expectation by the same filling argument. Add $O(n/\beta)$ for the mixed differences and apply the preceding comparison to just those edges. In the neutral case the auxiliary density for an arbitrary noninvariant decision is again $(BP_0 f)^2/b_1$, since the endpoint average can absorb the transported center. The gauge-only common randomization and estimates are unchanged.

A fixed decision applies at every bond. No union bound across decisions or implication for a low-rank projection chosen from the observed field is used. A remaining possibility is a sign encoded jointly in many weak readings of the curvature. This is precisely why (5) alone does not prove (2)'s hypothesis.

## 3. Direct two-event estimate, including both return denominators

For $f,g$ any nonnegative unit gauge-invariant endpoints as in (3), let
$$
 d_{fg}=\langle f,R^L g\rangle/\sqrt{b_f b_g},
 \qquad J=1+L^{-1}\log(1/(b_f b_g)).
$$
Take both endpoints neutral in the neutral version. For the two TH119 thermal indicators this $d_{fg}$ equals exactly the cosine defining $D_1$, since the two masses and $Z_L$ cancel. For each $i$ let $F_i(D)$ be the affinity of the laws of $Dz_i$ under $Q_f,Q_g$, defined as the integral of the square root of the product of their densities. Then, for arbitrary fixed linear readings $D_i$ of ranks at most $k$,
$$
 F_i(I)\le d_{fg},\qquad
 \frac1L\sum_{i<L}F_i(D_i)
    \ge \exp[-C_1 k(\beta/b^2+b^2 J)].                            \tag{8}
$$
The lower also holds with the exponent replaced by $-C_1 J(n+\sum d_e^2)$ for the raw coordinates in (6).

Indeed the $Q_f$ density at $z_i$ is
$$
  (BR^i f)(z_i)(BR^{L-1-i} f)(z_i)/b_f .
$$
Integrating the square root of the product, group the first $f$ factor with the second $g$ factor and conversely. Both cross integrals equal $\langle f,R^L g\rangle$ before the denominators. This proves the upper.

For each $i$ choose one face $p_i$ maximizing the $Q_f$ expectation of scaled cost among the incoming spatial row and mixed faces of that bond. Denote the maximum by $M_i(f)$. Applying the weakened one-step estimate of §2 on each step separately, the exponential moment at coefficient $1/4$ of the **sum** is at most $e^{62L}/b_f$. In fact the unnormalized integral is bounded by a product of operator norms. The choice may vary with $i$ but is fixed before sampling a path. Thus
$$
   \sum_i M_i(f)\le 248 L+4\log(1/b_f).
$$
Repeat for $g$. The proof of (7) on each bond uses only these first moments of its spatial and mixed costs and gives $C(b^{-2}+b^2 M_i(f)/\beta)$ for its mean squared distance per link after rotation, also for the midpoint. Its distribution is invariant since the open law has invariant endpoints. Apply the common gauge argument for $f,g$ at that bond and average by Jensen. This proves (8).

For TH119's qualifying events and polynomially bounded $\beta$ one can use $B_{\rm heat}=Z_L$ with $\log B_{\rm heat}=O(V\log(2+\beta))$ by [RC113 §1](robust113.md). Hence $J=1+O(\log m/L)$ at $s=m^{12}$. Taking $k=12V$ in (8) gives an unconditional lower on $D_1$ of order at least $\exp(-C V\sqrt\beta)$ when $b\asymp\beta^{1/4}$ fits and $L\gtrsim m$. This estimate controls the cross **relative to both returns**, but vanishes much too fast. If the cosine is smaller than the right side of (8) at lower rank, the average extra affinity from projection is at least the difference. It is invalid to replace the full affinity in the first bound by a projected one.

## 4. Scale, replication and controls

A simpler reading for exact draws uses the events $z_i\in H$ for every $0\le i<L$. Write $U_L$ for the definition of $T_L$ using these events, so it uses $E_P Y_H$ and $E_P Y_{H^c}$. Then
$$
 r^{2L}\le U_L\le Z_L((1+r)/2)^L .                                \tag{9}
$$
For the lower, Cauchy in (3) gives $a_H^{2L}\le Z_{2L}E_P Y_H^2\le Z_{2L} E_P Y_H$ at the top boundary. The upper follows from the trace as before. There is no independent-copy gain from the $L$ decisions. They use the same field at one period and private Gaussian noise per position. Reusing even the private noise need not give the conditional product.

For a specified decision use independent full $2L$ circles across replicas and count both outcomes in (9). If $B'\ge Z_{2L}$ is a proved bound, for one frequency $p$ the empirical mean of $N$ such indicators has variance $p(1-p)/N$. Chebyshev gives error at most $\epsilon\max(p,1/B')$ for both with probability at least $1-\alpha$ for $N\ge 2B'/(\alpha\epsilon^2)$. The cost per independent ordinary draw for $2L\le s$ is $O(LV)\exp[(1296/19)\beta V]$ in [SC56](cost56.md)'s model by [PT118 §7](tensors118.md), plus $12LV$ independent scalar normals and $L$ decision evaluations. Alternatively ordinary and neutral draws both admit direct rejection at expected proposal count at most $\exp(24\beta LV)$, using the full Haar reference and independent center flips in the latter case. This accounts separately for simulation of rare probabilities and normalization. It supplies neither $B'$ nor a uniform estimate over measurable $H$. No finite favorable draw proves a spectral inequality.

For every centered $v$, every integer wait $w\ge0$ with $R^w v\ne0$ and every extra integer $t\ge0$, (2) gives
$$
 \frac{\|R^{w+t}v\|}{\|R^w v\|}\le
 \min\{1,e^{-1}+(1-e^{-1})\sqrt{T_L}\}^{t/L}.
$$
For the neutral test take neutral $v$. For instance $L\sim m\tau$, $\tau>0$, and $T_L\le1/4$ give strict contraction over every fixed further physical interval, even after waits diverging with the cutoff. For the weaker late input take $L\asymp mS^a$, $S=s/m$, $a>0$. Either $T_L\le1/4$ or $U_L\le1/2$ gives $-m\log r\gtrsim S^{-a}$. This vanishing bound by itself gives no fixed physical drop. With **separate** early bound $\log Z_{L_0}\le S^{\delta+o(1)}$ at $L_0/m\sim C_*\log S$ and the matching, calibration and comparison inputs of [LT118](late118.md) ($a<19/44$, $a+\delta<39/55$) or [NZ119](neutral119.md) (neutral traces and $a+\delta<1$), their respective full buffered second-norm or bounded local completions have the conditional further-time bound $e^{-t_{\rm phys}(3-\delta)/C_*}$. This takes stationary volume limits, a common refinement on fixed physical windows and only then arbitrary waits in the limit. No nonzero interacting identification or estimate of the early heat follows from this argument.

A single collapsing mode of energy $1/S$ has $r=e^{-1/(mS)}$ and forces $\liminf T_L,\liminf U_L\ge1$ for $L=o(mS)$ by (2),(9). This includes an oscillator whose early log heat is only $O(\log S)$, and also applies to the order-$1/S$ first mode of the zero-deleted free gas, which already fails the early condition by [PR118 §6](periods118.md). With a fixed positive physical mass and $G_L=\log Z_L=o(L/m)$, both upper bounds vanish for $L/m\to\infty$. A rank-two reset with rare stationary probability $p\to0$ and $r^L\to1$ fails both tests regardless of $p$. These controls use the common positive factorization, with scalar normal noise for the Gaussian chain and a discrete auxiliary channel for the reset. [Finite checks](theta120.py) concern finite identities only.

## 5. Dependencies and source checks

For the gauge construction compare Bandeira, Singer and Spielman, [A Cheeger Inequality for the Graph Connection Laplacian, §2.2, Algorithm 2.3 and Lemma 3.6](https://arxiv.org/pdf/1204.3873#page=7). Their normalization of a bottom eigenvector uses a scalar graph spectral gap in its estimate. Here the tentative vector comes from transported independent Gaussian seeds and the fourth real dimension supplies a finite inverse squared radius. No graph gap bound is imported.

Reopened the [earlier source record](reading-alpoge.md), Levent Alpöge's [November outline](https://alpo.ge/remark.pdf) p. 1, p. 3 n. 4, p. 4 items 8–10, 12, 14–16 and the following unofficial November mirror at dfb571ff830b527224f1af09b00c7cccfc3b7ab3. The outline separately describes iterating theta lifts for multiplicity at square-root length, comparing norms with divisibility, a shared Bessel period and averaging across characters. [Descent 15–16](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean#L15-L16) combines descent-dependent double unfolding with compact rank-zero Fubini. [Ascent 15–41](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/BesselPeriodAscentOfTowerRungs.lean#L15-L41) uses TowerEx, Rung0, RungB and RungJ, advancing by two and closing at an even top. [Period relation 82–149](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean#L82-L149) requires local finiteness, consecutive scalars at 90–108, rapid decay at 110–120 and the common finite support before sum interchange at 132–149. The common weighting here is the single $K_L^2$ in (3). The $L$ repeated factors in (9) still pay the full marked power. There is no arithmetic divisibility or multiplicity premise.

The [finite chain statements, 10–45, 59–74, 80–104](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/ThetaLiftIndependence/Statement.lean#L10-L104) make the costs explicit. Composition retains the intermediate weight. ChainInt and ChainIntM require every scaled weight to belong to the subring, with integral kernels or preservation of the designated additive subgroups. Their conclusion keeps the product of the denominators. The orbit version weights by reciprocal stabilizer size, with invariance required under changes of representatives. [ClassSumLemmas 34–58](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/LocalToGlobal/Divisibility/ClassSumLemmas.lean#L34-L58) expands the form by finite interchange and proves the weight divides the common least common multiple. [IsotypicCorollary 21–33, 51–59](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/SharpRestriction/Divisibility/IsotypicCorollary.lean#L21-L59) includes the small-level rank equality in Stmt before extracting equal multiplicities, and defines separate bad-prime integrality and scaled generator bounds. These are distinct requirements. The continuous Gaussian and Haar chain in (8) has no such subring or rank input.

Separately checked the [December Alpöge–Anonymous–Claude distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and selected Lean lines in the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M40988 lines 12–28 define the integrated weight. M29208 lines 18–39 and 50–58 distinguish nonnegative shares, the displaced finite cutoff and the all-finite-set goal. M56340 lines 291–328 form singleton inequalities and multiply them only after checking nonnegativity. M62381 lines 21–49 use strict exponent slack and the ceiling of the square root. M98999 lines 12–17, 46–73, 81–109 use share bounds and pay tail and displacement separately. M71675 lines 18–48 impose ideal, norm and metric conditions. In (8) the positive integral permits one tilt **per** time followed by summation, and the denominator loss is explicitly retained. No corresponding ideal estimate is available. No archive identity, full dependency audit or Lean replay is claimed.

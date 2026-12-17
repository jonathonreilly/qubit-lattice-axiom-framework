# ET54. What an arbitrary remote exterior can predict

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead54. Same-family exploratory proof. [Search and scope](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round54.md). No numerical or empirical premise.

Work at **each fixed** $0<\beta<\infty$ with any translation-invariant infinite-volume Gibbs law $\mu$ of isotropic four-dimensional pure SU(2) Wilson theory, density per plaquette proportional to $\exp(\beta\operatorname{Re}U_p)$ in half trace and probability Haar. The DLR property means conditioning on the exterior of any finite link set gives precisely the normalized Wilson weights on that set with all touching terms. Use the ordinary link sigma algebra, completed modulo null sets. Write $\mathcal T$ for the decreasing intersection of the exteriors of growing boxes, $\mathcal I$ for joint translation invariants. Use [CU52 §§1–3](continuum52.md) for axial positivity and local moves. The argument here adds a distinction between selecting a translation phase and conditioning on **all** data at infinity.

## 1. Equality and a test with two copies

On this law
$$
            \mathcal T=\mathcal I=\mathrm{Fix}(U_i^k)
             \qquad (0\le i\le3,\ k\ge1).                          \tag{1}
$$
In particular any translation-ergodic DLR law here is extremal even among DLR laws not assumed stationary. This does not say that two extremal laws agree.

Here is a proof via arbitrary dependent replicas. Let $\nu$ be a jointly translation-invariant law of two Wilson fields which is DLR for the **sum** of their separate actions. One may choose different positive couplings. CU52 applies to the pair. Indeed in temporal gauge both the row weight and the convolution are tensor products, the latter strictly positive on a dense polynomial span in both fields together. A local moving operator can couple the two layers. The support and simultaneous disjoint-set factorization in CU52 (2) use the union of the two supports. The boundary comparison uses the sum of the two action oscillations. In particular $\nu$ is invariant under simultaneous axial site reflection of both fields. One can also obtain just this invariance by the odd estimate of §2 below.

Translate only the second field by one step and reapply reflection symmetry. The new law satisfies exactly the same DLR specification because each interaction uses only one layer, and it is still invariant under simultaneous translations. Pull back and compose the two reflections. This proves invariance under the translation of the **second field alone** by two steps. Consequently for bounded cylinder functions $F,G$ and second marginal $\nu_2$,
$$
       E_\nu[F(X)G(Y)]=E_\nu[F(X)\,E_{\nu_2}(G\mid\mathcal I)(Y)].   \tag{2}
$$
Indeed average over these even shifts, use mean ergodicity and CU52 (1) and §3 on $\nu_2$. Gauge invariance of the laws under independent finitely supported transformations follows from DLR, so reflection symmetry on gauge-invariant tests implies the assertion on cylinders by local gauge averaging. Repeating on the first factor leaves only the joining of the two invariant algebras. No independence of the unconditional fields has been assumed.

Now sample two conditionally independent copies given $\mathcal T$ of $\mu$. This coupling is jointly translation invariant by covariance of the tail projection. It is DLR for the sum. To see it, test the conditional Wilson integral identity on each copy against a bounded exterior multiplier after also conditioning on $\mathcal T$, which is included in each such exterior. Multiply the two identities and average. Products determine the joint exterior law. Thus (2) applies. Joint invariants are tail measurable, since any cylinder approximation to such an invariant can be translated off a prescribed box without changing its error. Take $F=\bar G$ to obtain
$$
       \|E(G\mid\mathcal T)\|_2^2
                =\|E(G\mid\mathcal I)\|_2^2 .
$$
Density proves (1). For extremality, a DLR summand in a nontrivial finite convex decomposition has bounded density relative to $\mu$. Its conditional law on every finite box given the exterior is the same specification. The density therefore equals its conditional expectation on every exterior and is constant when $\mathcal T$ is trivial.

A pair of identical samples is not a permitted joining. At fixed positive coupling its two conditional links would coincide with probability one in place of two continuous independent conditional laws. A common phase is permitted. This is why the Gibbs condition on the pair matters even when each marginal is a pure phase.

## 2. A finite bound before conditioning at infinity

Let $\mathcal B_R$ be the exterior of the links with both endpoints in $[-R,R]^4$. For each fixed real continuous gauge-invariant axial-odd cylinder mark $G$, $|G|\le1$, and $\epsilon\in(0,1]$, let $d,K$ be the pitch and skew operator bound of CU52 §2 at tolerance $\epsilon$. Enlarge $d$ to contain the mark and all the moved supports. Uniformly over translation-invariant DLR laws, for $R\ge C d$,
$$
 E|E(G\mid\mathcal B_R)|\le \epsilon+
          C(1+K)d^2\sqrt{(1+\beta)/R}.                             \tag{3}
$$
The same bound with summed coupling holds for a fixed finite number of layers, with constants depending on that number. This proves the assertion used in §1 even without applying the invariant-algebra part of CU52 to the pair.

Tile a box of side $\lfloor R/2\rfloor$ by $M\ge c(R/d)^4$ interior translates $G_b$. **Fix its whole exterior first.** In CU52 (3) the cost of comparing this conditional integral to the free-ended cylinder is uniform in that exterior. The conditional and free boundary weights differ only in $O(R^3)$ plaquettes. The ratio to the Perron power in the free integral is bounded by $e^{C\beta R^3}$ by the kernel ratio on one row. For arbitrary signs the positive exponential is bounded via the factors $1+t\sigma_b\widetilde G_b$ of the moved marks. Their skew factors on a cut have norm at most $\sqrt{1+t^2 K^2}$ and multiply on disjoint supports. The replacement errors cost $M\epsilon t$, and the logarithmic remainder at most $4Mt^2$ for $0<t\le1/4$. Take each sign to be the sign of the **conditional mean** at that translate, before doing the conditional integral. Jensen gives
$$
 \frac1M\sum_b |E(G_b\mid\text{box exterior})|
     \le\epsilon+(4+K^2/2)t+C(1+\beta)R^3/(Mt).
$$
No union over signs is needed. The radius-$R$ box centered at each tile contains the tiled box. Its exterior is a smaller sigma algebra, so the expected absolute conditional mean can only decrease there. Average, use stationarity and optimize $t$, using the trivial bound 1 when the choice exceeds $1/4$. This proves (3). For local gauge averaging against a finite exterior take all edges incident to the transformed vertices strictly inside the box. Alternatively (3) alone implies that the tail projection kills odd marks. Composition of site and bond reflections then makes every projected cylinder translation invariant.

For any fixed bounded real local $F$, $\|F\|_\infty\le1$, put $a_R(F)=\|E(F\mid\mathcal B_R)\|_2$. For a time shift $U$, let $b_R=E|E(F-UF\mid\mathcal B_R)|$. For $1\le k\le R/2$,
$$
  a_R(F)^2 \le \left\|k^{-1}\sum_{l=0}^{k-1}U^lF\right\|_2^2
                           + (k-1)b_{\lfloor R/2\rfloor}.           \tag{4}
$$
Indeed telescope the difference of $F$ from its mean of translates, taking conditional first norms. Each term costs at most $b_{\lfloor R/2\rfloor}$ by inclusion of translated boxes and stationarity. The squared conditional means differ by at most twice their absolute difference. A translation is a product of two reflections, so (3) bounds this error on each fixed continuous gauge-invariant word, with the two corresponding odd parts. For fixed word and tolerance their supports and costs stay fixed. No rate uniform in a moving word is used. For raw noninvariant words in the tail argument, average over their finite vertex gauges once the support is interior.

Thus the exterior at infinity predicts exactly the invariant part, including a common phase. The first norm in (3) remains meaningful with a hostile, exterior-dependent sign. The argument does not condition at zero cost on the fields of a second replica inside the box.

## 3. Limit order and controls

In a translation-ergodic volume-first component (1) makes the full tail trivial. The stationary reflected time limit at this fixed coupling has a simple vacuum. For instance the invariant component of a reflected future word is read by Cesàro averaging its translates in raw space, using the equal axial invariants. The physical contraction is normalized by the law, $R[1]=[1]$. On a stationary finite cylinder its analogue is division by that cylinder's own top. No change of spatial volume has been inferred from this identification.

The fixed-cutoff tail conclusion is strictly weaker than the requested uniform estimate. Consider a reversible sign chain with correlations $r^{|l|}$, $0<r<1$, stationary fair signs and a positive transition. Given the two boundaries at $\pm R$ the squared norm of the predicted central sign is $2r^{2R}/(1+r^{2R})$, by the two independent arms conditional on the center. At every fixed mesh its full tail is trivial. With $r=e^{-1/m^2}$ and spacing $1/m$ this norm tends to one at every fixed physical radius and the limit has a second invariant. With $r=e^{-E/m}$ at fixed $E>0$ the norm decays at physical rate $2E$ in the square. Independent signs with energies $1/l$, $l\ge1$, have simple vacuum on the generated product by density of finite cylinders, but no positive common edge. Even a single centered reading $\sum_l 2^{-l}X_l$ has waited norm ratio tending to one for every fixed increment by concentration of its squared spectral weights at zero. These are controls outside Wilson theory.

For the physical question one needs either direct uniform decay of $a_R$ at large physical radius, or control of the long averages in (4) with errors uniform through refinement. An exponential bound on $a_R(F)$ for every local generator with one common rate and word-dependent prefactors would bound correlations with every distant unit-norm reading by conditional Cauchy. It would give an edge on a total matched span, including the zero test after centering. Neither (1) nor (3) gives that estimate. A first concrete task is to bound (3) on a full class of bounded slice functions without qualitative inversion costs.

[Finite diagnostic](tail54.py) · [output](TAIL54.txt). No independent reading or formal verification.

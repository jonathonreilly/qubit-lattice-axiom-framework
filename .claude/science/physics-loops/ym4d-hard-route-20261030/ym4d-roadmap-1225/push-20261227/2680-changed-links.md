# Extract of row 2680 (gpt-6.3-astra max, after four sessions, 28 December 2026): current summary and sections 523 to 541

**Expert prompt, imagined for David Brydges.** Build an exact comparison of two scales with a buffer between the regions. Isolate the term that can suppress a photon, and bound everything discarded by the change of variables. Raw slice prices lose to the existing optimum, touching regions pay ultraviolet costs, and reflection positivity alone admits Maxwell theory. Test the comparison on a massless field before trying to iterate it. If it fails, prove how broad the obstruction is.

# 2680 — What changed Yang–Mills links can hide

## Current summary

**FAILED to prove a cold pure Wilson box or the mass gap.** I keep the Jaffe–Witten existence and spectral question for every compact simple group. The price of a periodic trace can count several vacua. I ask what decrease survives the return to the original integral on both volumes. I use pure SU(2) because its quaternion link law gives quantitative estimates on that return. No purchase, account or owner action was needed. New work starts at §480. All new proofs are on paper, with the additional inputs stated where used. None is kernel checked.

**PROVED, a class of changes that cannot win, §§532–537.** On a short torus and its time double, write \(p_j=2\log Z_{j,s}-\log Z_{j,l}\) for Wilson at each of a list of couplings. Let a summed auxiliary field choose a coupling on every block. For sharp blocks under (1385), or the translated overlapping blocks (1389) under (1390), the actual price obeys
\[
                 e^{-p_*}=(1+O(E_n))\sum_j w_j^2 e^{-p_j}.
\]
Here the \(w_j\) are the shares among the constant patterns on the short box. For overlapping blocks, \(E_n\to0\) already for suitable side lengths of order \((\log n)^{3/4}\) at bounded positive additive spacing of the couplings of order \(\log n\). This costs vanishing physical thickness. The error is relative and uniform in every fugacity. Some correlated choices are allowed. A fixed improvement on the best member is impossible. Even matching the best to vanishing error forces selection of essentially one member on **both** volumes. No claim covers arbitrary overlapping actions. For one-cell switches with a much larger second coupling there is also the direct bound (1359).

**PROVED, what fails for an elementary switch at the physical coupling, §§523–531.** Let each four-cell choose Haar or the matched Wilson coefficient. At equal odds for an empty or selected majority in the short box, the price lies between \(\log2\) and \(\log4\) up to exponentially small errors. A component-by-component matching of two covers cancels all the small patches of the sparse phase. This accounts for one eigenvalue to exponential accuracy in trace norm. The remaining purity measures the displacement of the two switching points. The identity (1378) isolates the cost of restoring the missing plaquettes in the dense phase. Even after forgetting the choices, that phase and pure Wilson have TV tending to one on a band only \(\lceil B^{11}\rceil\) layers thick at \(B\asymp\log n\). Closeness of the microscopic laws cannot remove the cost.

**PROVED conditional on §481 and the stated extensions, §§480–502 and 538.** A fixed decrease \(\eta\) from a common homogeneous, reflection-even, gauge-invariant microscopic log change forces changed long-box probability at least \(1-e^{-\eta}-o(1)\) on an event of Wilson probability at most \(n^{-1/1000}\). Thus forward relative entropy \(o(\log n)\) on the long geometry rules out that gain. The range can grow as a small power of \(\log n\), or be a sufficiently small physical fraction with the exact reflection hypotheses. Clipped errors permit approximation in ordinary probability. This comparison depends in particular on the unverified prediction estimate (1294), which fails in the compact photon control of §539. The block inequalities above do not depend on it.

**PROVED, no reverse inference, §§503–515.** An analytic binary cell weight can preserve all one-step transfer positivities and warm every fixed physical box by a diverging amount while both normalized relative entropies on a specified expanding box vanish. Its coefficients vary extremely with the cutoff. Agreement on that expanding box supplies no common finite-volume normalization.

**Open.** There is no estimate making the original price small at a fixed physical size. For the two terms in (1379), §540 proves cancellation of the initial restoration costs through order \(\log n\) expected holes under (1295). The remaining interval and transition shift are uncontrolled. See §541 for the next step, [checks](work/cover_exact.log), unrun drafts and [digests](work/box_sources.sha256). The incoming notebook through §479 had SHA-256 62b8e4fa6d4df52a1e67ec26256287ebdca1c899053c84a9c276a7c48e6feb40.

## 523. Reaching logarithmic separation by pricing under the actual mixture

**PROVED, Theorem HA, §§523–525.** There is another use of the interface estimate at coupling ratios **much smaller** than (1345). It gives a quantitative obstruction at coexistence even for the switch from product Haar to the matched Wilson action. Both laws here live on the same long torus. Write \(Q_*\) for the joint law of the links and the binary choices in (1335), let \(q=Q_*(C\in S)\) be the occupation probability at one cell, and use the bracket in (1358a), capped at one and maximized over the four axes on the long torus, as \(\xi'\). Suppose the four periods are multiples of four, comparable to n and sufficiently large. Then for \(\xi'\) sufficiently small, **uniformly in the fugacity and the volume**,
\[
             \sup_{C,D} Q_*(1_{C\in S}\ne 1_{D\in S})
                                          \le C_7 \xi'.        \tag{1360}
\]
The constant may depend on the side comparison. In particular this conclusion still has content when the sum of the upper bounds on all small interfaces in (1352) diverges. The estimate is for disagreement of the auxiliary labels. Their cost in the thermal price will be determined below.

**Proof, a list of disjoint neighboring pairs.** Fix an axis i and a parity of the initial cell along it. This partitions the sites into ordered pairs of neighbors, with orientations from each initial site in the positive direction. Prescribe a list of k different pairs in that grid, specifying either 01 or 10 on each one. The other cells have their full annealed weights, meaning their choices are summed. We claim that
\[
          Q_*(\text{all the prescriptions})\le(\xi')^k.        \tag{1361}
\]
An arbitrary list can include neighbors in transverse directions and through joins. The positivity of the *restricted* layer operators in the first three directions is essential.

In the numerator integral keep fixed choices on the stated cells, including their fugacities. Apply the geometric mean bound of §512 successively in the three directions transverse to i. Every layer operator is a positive sum over its allowed switches, so this remains valid with unrestricted cells in the same layers. Divide by the homogeneous mixed partition function after taking that bound. There are M column factors, each with the pattern of one column repeated across the whole transverse section, having weight \(1/M\) in the geometric mean.

Read any such column in direction i. An unspecified pair now contributes \(T_*^2\), for \(T_*\) the summed one-step mixed transfer. A prescribed pair contributes \(\lambda^M T_\beta T_B\) or its adjoint. Denote the respective pair operators by E. Apply trace Hölder with exponent \(L/2\) per pair. For an unspecified pair its norm is exactly \(Z_*^{2/L}\), where \(Z_*={\rm Tr}\,T_*^L\). For a prescribed pair its norm raised to \(L/2\) is \({\rm Tr}(EE^*)^{L/4}\), the partition function of a repeated pattern 0110 or 1001. This is why we used multiples of four. That circle has \(L/2\) changes and \(L/2\) occurrences of either label. Hence (1358a) in the cyclic trace bounds that integral by
\[
          [Z_\Lambda(\beta)\lambda^V Z_\Lambda(B)]^{1/2}
                       (\xi')^{M L/2}
                  \le Z_* (\xi')^{M L/2}.                     \tag{1362}
\]
The last inequality uses just the two positive homogeneous terms of the actual sum. Thus every prescribed pair costs a factor \((\xi')^M\) after normalizing, for that column. Taking the geometric mean gives (1361). Importantly the free pairs canceled using the true mixed transfer. They did not pay a factor per unobserved cell.

**Proof, a component at an arbitrary location.** For any fixed set of j grid edges choose one of the eight axis/parity classes carrying at least \(j/8\) of them. If all edges are binary changes, each retained pair is 01 or 10. A union bound using (1361) yields
\[
                Q_*(\text{all j edges change})\le (2\xi')^{j/8}
                                                               \tag{1363}
\]
for \(2\xi'\le1\). This is an upper bound for each specified set, irrespective of what happens on every other edge. Write \(L_-\) for the shortest period. A union bound over the connected components of §518 now makes the probability of any component of size at least \(L_-/20\) at most
\[
                    4V\sum_{j\ge L_-/20}
                          [C_4(2\xi')^{1/8}]^j .
\]
For sufficiently large n and small \(\xi'\) this is \(O(\xi')\), and is exponentially small in \(L_-\) with a fixed sufficiently small upper bound on \(\xi'\). To see the first assertion remove the first eight powers, absorbing their constants, then bound the remaining base by \(1/2\). The volume is \(O(L_-^4)\).

Each smaller component with j edges is contained in a cube of radius \(2j+2\) about an endpoint. Indeed each step of adjacency uses only one square. Its mod-two edge function is closed and has zero periods by the same argument as in §518, using a parallel circuit disjoint from the cube in each direction. It is the difference of a binary function which may be set equal to zero outside that cube, because the exterior of the embedded cube is connected. Explicitly the exterior is the union of the four slabs with one coordinate outside the corresponding interval. Each slab is connected and distinct slabs intersect. The choice by integration along paths is therefore constant there. On the event of only small components, the occupation function is a constant modulo two plus the sum of these binary functions. If C and D disagree then at least one of them lies in a covering cube of some component. For each of the two fixed locations there are at most \(C(1+j)^4 C_4^j\) candidate components of size j whose cube can contain it. Use (1363) and sum from j equal to **eight**. This costs \(O(\xi')\). This proves (1360). In particular small droplets in both regions were allowed, without trying to rule them out everywhere simultaneously.

## 524. The thermal price of the two choices

**PROVED.** Let the long time be \(2s\), and write \(p_*=2\log{\rm Tr}\,T_*^s-\log{\rm Tr}\,T_*^{2s}\). Mark a particular cell in one temporal layer. Write \(T_0,T_1\) in this section for the two positive semidefinite layer contributions with the marked choice fixed to 0 or 1 and every other choice in the layer summed. These are not the two uniformly occupied layers. Their sum is \(T_*\). There exist positive contractions \(E_0,E_1\) adding to identity on the support of \(T_*\), with \(T_i=T_*^{1/2}E_i T_*^{1/2}\). Indeed on its square-root range set the form at \(T_*^{1/2}x,T_*^{1/2}y\) to \(\langle x,T_i y\rangle\). It is well defined and bounded by the two norms by positivity and \(T_i\le T_*\); extend to the closure and represent the bounded form there. Their sum represents the inner product.

Normalize \(A=T_*^s/\sqrt{{\rm Tr}\,T_*^{2s}}\). For the same spatial cell at opposite layers the actual joint probabilities are
\[
       P_{ij}={\rm Tr}\,(E_i A E_j A)
              =\|E_i^{1/2} A E_j^{1/2}\|_{\rm HS}^2.           \tag{1364}
\]
Indeed the intervening powers have length \(s-1\) on each side before the two half powers are restored. Define the isometry \(Jx=(E_0^{1/2}x,E_1^{1/2}x)\). The two diagonal blocks of \(JAJ^*\) have operator norm at most \(\sqrt{1-q},\sqrt q\) respectively, by (1364). Its off-diagonal part has norm at most \(\sqrt{P_{01}+P_{10}}\). Thus for any such mixed transfer,
\[
   e^{-p_*/2}=\frac1{{\rm Tr}\, A}
        \le\|A\|_{\rm op}\le
          \sqrt{\max(q,1-q)}+\sqrt{P_{01}+P_{10}} .            \tag{1365}
\]
The first inequality is \({\rm Tr}\,A^2=1\le\|A\|_{\rm op}{\rm Tr}\,A\). This step uses the marked characteristic of the actual transfer. Correlation of an independently manufactured label would not justify (1364).

**PROVED conclusion.** With \(q=1/2\), (1360) and (1365) give
\[
                         p_*\ge\log2-C_8\sqrt{\xi'}.            \tag{1366}
\]
Such a fugacity exists uniquely on the given finite long torus. The mean occupied fraction goes from zero to one as \(\lambda\) runs from zero to infinity, with derivative in \(\log\lambda\) equal to \({\rm Var}(|S|)/V>0\) by the positive finite expansion. Use this same fugacity on the short box. More generally a box with \(p_*\le p_0<\log2\) must have
\[
                   \min(q,1-q)\le 1-e^{-p_0}+C_9\sqrt{\xi'} .
\]
This is only a necessary condition. The bounds do not assign a spectral gap to either pure component.

## 525. A switch at the matched coupling, and its limitation

**PROVED.** Set the background coupling of (1335) to zero, \(B=\beta_n\asymp\log n\) the actual matched Wilson coupling, \(t=B/4\). Now \(r=1+B\), and (1358a) gives \(\xi'\le C(1+B)^{-3/2}\) at fixed positive physical side lengths. The exponent losses \(O(\log(1+B)/n)\) in the log of the bracket are bounded. Thus the exactly half-occupied box has
\[
                  p_*\ge\log2-O((\log n)^{-3/4}) .             \tag{1367}
\]
This estimate is at the physical sizes in the question on the indicated multiples-of-four geometries. It uses the unaltered Wilson convolutions on selected layers and the product-Haar convolutions on empty ones. There is no assumption on the mass, any flow to order-one coupling or the sign of a beta derivative.

For a further consequence let \(X=|S|/V\). The expectation of \(X(1-X)\) is at most \(C\xi'\) by averaging (1360) over ordered cell pairs. If \(1/4\le q\le3/4\), then
\[
                 {\rm Var}(X)=q(1-q)-E X(1-X)\ge 1/8
\]
eventually. The \(\log\lambda\) interval carrying this entire change in occupancy has length at most \(4/V\), by the derivative just proved. Conversely its length is at least \(2/V\) by \({\rm Var}(X)\le1/4\). These are finite-volume statements. They do not presuppose an infinite-volume phase transition. The same estimates hold with \(1/4,3/4\) replaced by any fixed pair strictly between zero and one, with different constants. A change from Haar to Wilson by tuning one such field necessarily passes a warm price at a very narrow change of occupancy.

**FAILED inference to the original Wilson price.** At \(\lambda\to\infty\) first on a fixed lattice every cell is selected. Dividing by \(\lambda^V\) leaves exactly \(Z_\Lambda(B)\) in the unnormalized integral. In (1365) the label is then deterministic and the estimate is \(p_B\ge0\). Passing the warm region in (1367) gives no direction of motion on its far side. The bounds in (1360) and (1363) are uniform in that region but measure only the binary choices. They give no control on the propagation of a neutral excitation inside one large uniformly selected region. Also \(V(\xi')^2\) is not controlled by a vanishing bound at \(r\asymp\log n\). Using (1353) there without controlling the small components would be incorrect.


## 526. A cancellation that still works when the number of small components diverges

**PROVED, Theorem HB, §§526–529.** There is a stronger two-volume consequence of HA. Use the switch from product Haar to Wilson in §525, with *both* short and long periods multiples of four. Write s for short and l for long, with time lengths s and \(2s\), all sides comparable to n. Use the two weights at exactly the same \(\lambda>0\) and B. In this section define
\[
   a_i=\Pr_i\{|S|\le V_i/2\},\quad b_i=1-a_i,\quad
   R=\frac{Z_{*,l}}{Z_{*,s}^2}=e^{-p_*},\qquad i=s,l .
\]
These probabilities concern the entire volume, not the location of a particular interface. Then for some \(c>0\), uniformly in \(\lambda\) for all sufficiently large n,
\[
   \boxed{\quad |R a_l-a_s^2|\le e^{-cn},\qquad
           R b_l\le b_s^2+e^{-cn} .\quad}                       \tag{1368}
\]
In particular
\[
    a_s^2-e^{-cn}\ \le R\le\ a_s^2+b_s^2+2e^{-cn}.              \tag{1369}
\]
The first equality to high accuracy uses the independent links of the empty phase. The second is one-sided. In that inequality the difference can contain all the information we want. The estimates charge neither a small bubble per unit volume nor an entropy per unit cut area.

### 526.1 The macroscopic choice can be read on a layer

**PROVED.** For either geometry, discard the event of a component of size \(j\ge L_-/20\) in §523, at cost \(O(e^{-cn})\). Associate to each remaining boundary component \(\Gamma\) the same covering cube of radius \(2j+2\) around a deterministically chosen endpoint. Off their union the labels equal one bit, by the path integration argument in §523. With exponentially small exception this union occupies less than \(1/20\) of the full volume **and** less than \(1/20\) of each single time layer.

Here are the details for the simultaneous statement. In dimension d equal to 4 for the full set or 3 for a specified layer, put \(m_\Gamma\) equal to the number covered there by the one cube. It is at most \(C j^d\). The number of candidates meeting the set is at most
\[
                 C n^d(1+j)^4 C_4^j .
\]
Count by a site covered, a nearby edge, and the connected set containing it. Let \(I_\Gamma\) indicate that the specified edge set occurs as one whole boundary component. Distinct occurring components have disjoint edge sets. The joint probability for any list is therefore at most \(z^{\sum j}\), \(z=(2\xi')^{1/8}\), by (1363), with incompatible lists contributing zero. In particular for \(h=n^{1-d}\), expanding a finite product of nonnegative terms gives
\[
 \log E\exp\!\left(h\sum_\Gamma m_\Gamma I_\Gamma\right)
       \le \sum_\Gamma z^j (e^{h m_\Gamma}-1)
       \le C n \sum_{j\ge8}(1+j)^{4+d}(C' z)^j=o(n).          \tag{1370}
\]
In the last step \(h m_\Gamma\le C''j\) since \(j=O(n)\), and \(e^x-1\le x e^x\) for \(x\ge0\). Only the small candidates enter this sum. The threshold in the exponential for \(1/20\) of the given set is at least a fixed positive multiple of n. Markov's inequality and a union bound over all layers now prove the claim. Constants c can be decreased to absorb fixed prefactors throughout this argument.

Consequently, outside that exception, the global majority and every layer majority agree, with the minority occupying less than \(1/20\) of each. If the majority is empty, **every selected cell belongs to a covering cube**. The argument counts whole components even if their cubes nest. No assertion about the number of microscopic holes being bounded is needed.

### 526.2 The dense phase inequality

**PROVED.** In (1364) mark the event of a strict selected majority in the entire layer. Both restricted sums of one-step transfers remain positive semidefinite, by §512. Then
\[
  P_{11}=b_l+O(e^{-cn}),\qquad
  {\rm Tr}(E_1 A)=R^{-1/2}(b_s+O(e^{-cn})).
\]
Indeed the latter trace uses a single marked layer in the short cycle, normalized by \(\sqrt{Z_{*,l}}\). By positivity the sum of squared eigenvalues of \(E_1^{1/2} A E_1^{1/2}\) is at most the square of their sum. This gives \(R P_{11}\le(b_s+O(e^{-cn}))^2\). Since \(0<R\le1\) by the same trace inequality for the ordinary mixed transfer, the second estimate of (1368) follows. This argument works for the empty phase too, but loses the opposite inequality there.


## 527. Cutting a different seam for each occupied component

**PROVED.** Regard either one long torus or two independent short tori as a two-sheeted cover of the short torus by reduction of time modulo s. In the latter case the sheets are disconnected. Project all selected cells onto this common base, retaining a site whenever at least one lift is selected. Join projected sites at maximum-coordinate distance at most one, so any two cells using the same link have adjacent or identical projections. Define the event H on the cover by the two tests

* fewer than \(V_l/5\) lifted cells are selected in total,
* each component of the projected set fits in a time interval of at most \(\lfloor s/2\rfloor\) consecutive residues.

For every sufficiently large s the **unnormalized** integrals restricted to H agree exactly on these two covers.

Indeed, fix the projected set in this event. For each component choose a fitting interval by a common deterministic rule on the base. Extend it by one layer at both ends. Since the extended interval still misses a seam, the vertices, oriented links and cells used there have two coherent lifts in each cover. Match these two copies in the two covers, for example by numbering the lifts at the initial time by their time coordinates or copy indices and then following increasing time. Carry the selection on each fiber over in this matching. This is a bijection preserving the projected set, both tests and the total number selected. Each occupied product uses only the links in these two lifted neighborhoods of each component. Distinct components use disjoint links already on the base, even if the chosen intervals overlap. Thus the matching is consistent on every used link, with orientations and plaquette words preserved, and extends to a bijection of unused links by counting. Product Haar measure is preserved. At zero background coupling the entire integrand for this pattern is \(\lambda^{|S|}\prod_{C\in S} e^{-B A_C/4}\), so the two integrals agree. At positive background coupling unused links can be coupled across different seams, and this last identity is unavailable.

### 527.1 The error in requiring a fitting interval

**PROVED.** On either cover, assume that in every constituent torus the majority is empty. The probability of this event together with failure of H is \(O(e^{-cn})\), unconditionally, even when the event of an empty majority is itself rare. Conversely a dense majority on any constituent together with H has probability \(O(e^{-cn})\). For the latter implication use §526.1 and \( (19/20)V_s>V_l/5\). For the former the count test also follows there. It remains to control winding after projection. A union of small clusters on different sheets could wind even if neither sheet did.

Outside the exceptional events all occupied projections are covered by the projections of the small component cubes in §526.1. Join two such cubes when their projections are within maximum-coordinate distance one. A connected occupied component with no fitting interval forces a simple path of distinct cubes of sizes \(j_1,\ldots,j_k\) in this graph with
\[
                              \sum_{\nu=1}^k j_\nu\ge c_0 n .
\]
To see this, fix one of its occupied times. If all its other times were at circular distance \(<s/5\), the component would fit. Take two times at distance at least \(s/5\) and a simple path between covering cubes for those times. Each cube contributes time diameter at most \(4j_\nu+4\) and each join at most one. Circular distance cannot increase under time projection. This proves the assertion.

For prescribed sizes summing to J, there are at most \(C n^4 C_0^J\) candidate paths. The first edge has \(O(n^4)\) choices with the sheet included. After a cube of size j, a next anchor of size k has at most \(C(1+j+k)^4\) choices on the two sheets by proximity of projections, then at most \(C_4^k\) choices for its component. The product of the polynomial factors is at most a constant to the power J. The number of ordered compositions of J is at most \(2^J\). For distinct occurring components the probability is at most \(z^J\) by (1363), using independence on the disjoint cover. The union bound from \(J\ge c_0 n\) is \(O(e^{-cn})\). This completes the two implications.

It follows that the probability of H on the connected cover is \(a_l+O(e^{-cn})\), and on the disconnected cover it is \(a_s^2+O(e^{-cn})\). Multiplying the first by R gives the second exactly by the unnormalized equality. Use \(R\le1\) to conclude (1368). This proof changes the cut on the basis of the projected pattern before integrating links. The projection retains both possible lifts, so the choice introduces no volume-dependent factor. It changes no boundary conditions of the original pure Wilson law.


## 528. Removing one eigenvalue, with a trace error uniform in the power

**PROVED.** In the setting of HB put \(M=T_*^s/Z_{*,s}\). It has trace one and squared trace norm in the Hilbert–Schmidt sense \({\rm Tr}\,M^2=R\). Use the majority layer effects \(E_0,E_1\) of §526.2 and put
\[
     M_i=M^{1/2}E_i M^{1/2},\qquad
     \alpha={\rm Tr}\,M_0,\qquad \gamma={\rm Tr}\,M_1=1-\alpha .
\]
These are positive operators and \(\alpha=a_s+O(e^{-cn})\), \(\gamma=b_s+O(e^{-cn})\). There is a choice of one unit vector v such that, writing \(P=|v\rangle\langle v|\), \(D=(1-P)M_1(1-P)\), one has
\[
      \|M-(a_s P+D)\|_1=O(e^{-c'n}),\qquad
         D\ge0,\quad PD=0,\quad {\rm Tr}\,D=b_s+O(e^{-c'n}).    \tag{1371}
\]
Here \(\|\cdot\|_1\) is trace norm. One can use this conclusion whenever \(\alpha\) is bounded below, including the transition. To make (1371) uniform even as \(\alpha\) vanishes, one may extend the ambient space by an extra zero direction.

Indeed, by (1364), (1368) and the majority estimate on the long box,
\[
 \alpha^2-{\rm Tr}\,M_0^2=O(e^{-cn}),\qquad
                 {\rm Tr}\,(M_0M_1)=O(e^{-cn}).               \tag{1372}
\]
Take a common positive upper bound \(\epsilon=O(e^{-cn})\) on both errors and \(|\alpha-a_s|\). If \(\alpha\le\epsilon^{1/4}\), take the extra zero direction, at total cost at most \(2\epsilon^{1/4}+\epsilon\). Otherwise the largest eigenvalue x of \(M_0\) satisfies \(x\ge\alpha-\epsilon/\alpha\) by \({\rm Tr}\,M_0^2\le x\alpha\). Choose a corresponding unit vector v. Then
\[
 \|M_0-\alpha P\|_1=2(\alpha-x),\qquad
        \langle v,M_1 v\rangle\le\epsilon/x,\qquad
        \|M_1-D\|_1\le 2\sqrt{\epsilon/x}.
\]
The middle inequality uses \(M_0\ge xP\) in the trace. The last follows by expanding \(M_1-D=P M_1+(1-P)M_1 P\) and using the rank-one norm and \(M_1^2\le M_1\). This proves (1371). It is a statement about the actual mixed transfer, irrespective of uniqueness of any limiting state.

For **every** integer \(k\ge2\) this gives
\[
 \left|\frac{Z_{*,ks}}{Z_{*,s}^k}-a_s^k-{\rm Tr}\,D^k\right|
                                      \le C k e^{-c'n}.        \tag{1373}
\]
Use telescoping of powers of two contractions and the trace norm bound. The same D works at all k. In particular the sparse term is the k-th power of **one** weight up to the displayed error, even though the logarithm of the partition sum of its small components may be extensive. No lower bound on the spectral separation within D follows.

**PROVED, precise test at the transition.** At the unique \(\lambda_s\) for which \(a_s=1/2\), let \(H_s=M_1/\gamma\) have trace one. Then
\[
              4e^{-p_*(\lambda_s)}
                      =1+{\rm Tr}\,H_s^2+O(e^{-cn}).          \tag{1374}
\]
Use (1372) in \({\rm Tr}(M_0+M_1)^2\). The weight \(\gamma\) is within \(O(e^{-cn})\) of \(1/2\). Existence and uniqueness follow since the derivative of \(b_s\) in \(\log\lambda\) is the strictly positive covariance of the strict majority indicator with \(|S|\), by conditioning on its two values. It varies from zero to one. Thus
\[
                 \log 2-O(e^{-cn})\le p_*(\lambda_s)
                                  \le\log4+O(e^{-cn}).         \tag{1375}
\]
At this choice a near-\(\log2\) price means the **dense marked** transfer is nearly pure. It would be inaccurate to identify that transfer with the Wilson transfer. Holes still occur in the marked layer and all other layers are fully summed. A mark at another location is represented by the same construction.


## 529. Measuring the dense contribution by a shift between two transition points

**PROVED.** Let \(u_i=\log\lambda_i\) be the point of equal majority probabilities on geometry i and let
\[
       \Delta_n=V_l(u_l-u_s),\qquad
       K_n={\rm Tr}\,H_s^2,\qquad x_n=\max_i\xi'_i .
\]
We have \(x_n=O((1+B)^{-3/2})\) in HB. Uniformly for bounded real y,
\[
 \begin{split}
  R(u_s+y/V_s)
     &=\frac{1+K_n e^{2y}}{(1+e^y)^2}+O_y(x_n+e^{-cn}),\\
  a_l(u_s+y/V_s)
     &=\frac{1}{1+K_n e^{2y}}+O_y(x_n+e^{-cn}),               \tag{1376}
 \end{split}
\]
where a function of u means evaluation at \(\lambda=e^u\), and the constants are uniform on any compact y interval. Consequently
\[
       \liminf\Delta_n\ge0,\qquad
       e^{-\Delta_n}-K_n\longrightarrow0.                      \tag{1377}
\]
This controls the entire finite-size transition window without assuming existence of a limiting dense-branch pressure.

**Proof.** Write \(J=1_{\{|S|>V_i/2\}}\) and \(X=|S|/V_i\). By (1360), \(E|X-J|\le2 E X(1-X)\le C x_n\), uniformly in \(\lambda\). Thus a change by \(y/V_i\) multiplies the partition function by
\[
              E e^{yX}=a_i+e^y b_i+O_y(x_n),
\]
and the part with \(J=0\), divided by the old total, is \(a_i+O_y(x_n)\). This follows by the derivative bound for the exponential on \([0,1]\). Apply at \(u_s\) with y for short, \(2y\) for long. At the starting point \(R a_l=1/4+O(e^{-cn})\) and \(R b_l=K_n/4+O(e^{-cn})\) by (1368) and (1374). Division gives (1376), with denominators bounded below on compact intervals. For any fixed \(y<0\) the second expression is above \(1/2\) by a fixed margin since \(K_n\le1\). Monotonicity implies \(\liminf\Delta_n\ge 2y\), proving the first claim. On a subsequence where \(K_n\to k>0\), bracket the crossing by two fixed y values on either side of \(-\tfrac12\log k\), then bring them together. If \(K_n\to0\), every fixed y lies below the crossing eventually. These alternatives on further subsequences prove the second claim even when the shift diverges. This proves HB and its consequences.

**PROVED, what remains when restoring the field.** For i short or long, keep the reference \(\lambda=\lambda_s\) and let \(P_{B,i}\) be the *pure* normalized Wilson law. Write
\[
 \mathcal H_i =
 E_{B,i}\sum_{\substack{F\ \mathrm{a\ set\ of\ cells}\\ |F|<V_i/2}}
        \lambda_s^{-|F|}
             \exp\!\left(\frac B4\sum_{C\in F}A_C\right).
\]
The set F is the set of unselected cells. Each plaquette occurs four times in the fully selected product. Factoring that product out of the strict majority sum gives
\[
    Z_{*,i} b_i=\lambda_s^{V_i} Z_{B,i}\mathcal H_i,\qquad
    e^{-p_B}\frac{\mathcal H_l}{\mathcal H_s^2}
       =\frac{R b_l}{b_s^2}=K_n+O(e^{-cn}).                    \tag{1378}
\]
In particular **if** \(\Delta_n\) is bounded, the exact price of restoring the pure integral is
\[
                 p_B=\Delta_n+\log(\mathcal H_l/\mathcal H_s^2)
                                      +o(1).                 \tag{1379}
\]
The sign of the logarithm is important. An upper bound on the long-to-two-short ratio is needed for cooling. Without a lower bound on \(K_n\) one should keep the additive estimate on the purity in (1378). The first equality in (1378) is just accounting. The exponentially accurate replacement by a marked transfer, the cancellation of all sparse contributions and the direction of the shift use HB. None is a bound making the right side of (1379) small.

**FAILED shortcuts.** Even exact equality of the leading pressures per site would permit an order-one shift on the scale in (1377). The derivative of \(p_*(u)\) is \(V_l(q_s-q_l)\), since \(2V_s=V_l\). The factor \(V_l\) cancels the small window width of §525. Integrating from Haar to Wilson without a signed estimate is just another expression for the question. Small *density* of holes is also insufficient for (1379). The total number need not vanish, and a field decorating many disconnected holes may propagate between them through the fully selected Wilson background. Cutting the lifts of those holes independently as in §527 would change that background. This is the first obstruction to promoting the sparse cancellation to a statement on both terms.


## 530. The cost cannot be removed by a small change of law, even in a thin band

**PROVED, Theorem HC, §§530–531.** At \(\lambda_s\) of HB, write \(Q_i^+\) for the **link marginal** of the switch conditioned on strict selected majority in its own volume. Let Z be all links in a band of \(\lceil B^{11}\rceil\) layers in any one direction, or a larger observation containing them. Uniformly over positions, for \(i=s,l\),
\[
  \boxed{\quad
   \mathop{\rm Aff}((P_{B,i})_Z,(Q_i^+)_Z)
        :=\int\sqrt{d(P_{B,i})_Z\, d(Q_i^+)_Z}
             \le e^{-c n^3 B^2} .\quad}                       \tag{1380}
\]
In particular TV tends to one and **both** relative entropies diverge, even on that band of vanishing physical thickness. The same argument gives \(e^{-c V_i/B^9}\) on the whole volume. This result needs no prediction input from §481. It rules out a specific restoration by closeness of laws. It does not rule out signed cancellations of the partition errors. In particular it gives no converse to GS.

### 530.1 Locating the switching cost

**PROVED.** For the empty background put \(W_i=\lambda_s^{V_i} Z_{B,i}\). Then
\[
      |\log W_s|\le C V_s B^{-3}+C,\qquad
                   c B^{9/2}\le\lambda_s\le C B^{9/2}.         \tag{1381}
\]
For \(W_s\ge1\), sum the bound in §522 over the sparse half using \(W_s^{|S|/V_s}\le W_s^{1/2}\). The component count in §518 including the empty boundary gives at most \(2 W_s^{1/2}\exp(C V_s x_n^2)\). This equals or exceeds half the full partition, which is at least \(W_s/2\) after halving. For \(W_s\le1\) use the dense half and the same upper bound, now with lower bound \(1/2\). Taking logs gives the first claim. Apply (1357) to get the second, since \((\log B)/V_s=o(1)\).

Cutting and joining two short tori along a common time seam changes at most \(C n^3\) cell actions, each with absolute log cost at most \(12 B\), by \(0\le v_p\le2\). This uses a common list of links indexed by positive starting vertex and direction, with the final temporal links pointing across the new seams. Selection and fugacity are unchanged. Two strict majorities give one strict majority. Hence
\[
       b_s=\tfrac12,\qquad b_l\ge \tfrac14 e^{-C B n^3},       \tag{1382}
\]
by \(Z_{*,l}\le Z_{*,s}^2\). The same comparison in both directions on pure Wilson gives \(|\log W_l-2\log W_s|\le C B n^3\).

In fact the two restoration terms of (1379) each have diverging size, with
\[
           c V_i B^{-9/2}\le\log\mathcal H_i\le C V_i B^{-3}.  \tag{1383}
\]
For the lower bound drop every positive action in the exponent, retaining the strict cardinality cutoff. The remaining sum is \((1+\lambda_s^{-1})^{V_i}\) times the probability that a binomial count with parameter \(1/(1+\lambda_s)\) is below \(V_i/2\), at least \(1-2/(1+\lambda_s)\) by Markov. Use (1381). For the upper bound sum the §522 estimate over all patterns and divide by \(W_i\). This gives \(2\max(1,W_i^{-1})\exp(C V_i x_n^2)\). Use (1381) and the seam bound, since \(B^4=o(n)\). In (1380) it is essential to show that something survives *normalization*. A large \(\mathcal H_i\) by itself could be caused by a constant.


## 531. Seeing the change after forgetting the choices

**PROVED.** Work in either geometry and first use the unconditioned mixed link law Q. Relative to \(P=P_{B,i}\) its density up to constants is
\[
                  \prod_C (1+\lambda_s^{-1}e^{B A_C/4}).      \tag{1384}
\]
Let \(w=\lceil B^{11}\rceil\) and work away from the edges of the observed band. Choose \(m\ge c w n^3\) links in the interior with mutually disjoint fixed neighborhoods, each neighborhood containing all cells touching the given link. This is possible by a greedy packing since each selection excludes only a bounded number of centers. Given the remaining links of Z, the chosen links are independent under **each** marginal law, by factoring all terms that contain them before integrating any unobserved links. Each conditional law is the full one-link law in that local environment. Also \(m\le C w n^3\). For the full torus take \(w\) the period, using the same packing.

With P probability \(1-e^{-c m}\) at least half the environments admit a link value \(x_0\) for which every plaquette incident to that link costs at most \(D/B\), for a sufficiently large fixed D. To prove this with a band probability, let \(S_I\) denote the unscaled action of the w transfer layers in the band, assigning half the spatial cost at either endpoint of each layer. Take only centers with their full stars strictly inside. For period L along that direction,
\[
 E_P e^{B S_I/2}=
 \frac{{\rm Tr}\,(T_{B/2}^{w}T_B^{L-w})}{Z_{B,i}}
          \le\left(\frac{Z_{B/2,i}}{Z_{B,i}}\right)^{w/L}
          \le \exp(C V_i w/L).
\]
This is trace Hölder and (1357). The endpoint convention is the same as in §512. Taking w one or two less if the terminal plane is excluded makes no difference to the argument. In fact only the interior stars need to be observed. At each failing environment any value of its link costs \(>D/B\) on at least one incident face. The stars are disjoint. Markov's inequality now gives the claim since \(V_i w/L\le C m\). The event that an environment admits such a value depends only on retained links, and is measurable by compactness.

For one such environment, denote the link variable by \(x\in S^3\). Each of the six incident face costs equals \(|x-h_p|^2/2\) for a unit quaternion \(h_p\) specified by the three other links, by bi-invariance and inversion. Thus \(|h_p-x_0|\le\sqrt{2D/B}\). Compare the cap \(|x-x_0|\le1/\sqrt B\) with the annulus \(K/\sqrt B\le|x-x_0|\le(K+1)/\sqrt B\), with \(K>2\sqrt{2D}+4\) fixed. The conditional P probabilities of **both** are bounded below by a positive constant depending on D and K. Their Haar volumes are bounded below by \(c B^{-3/2}\) for large B by the spherical radial integral. The unnormalized Wilson density there is bounded below by a fixed constant by the six distance bounds, and its full integral is at most \(C B^{-3/2}\) by retaining just one incident face.

Going from any cap point to any annulus point increases every incident \(B v_p\) by at least one. Thus for every cell containing this link the exponent \(B A_C/4\) increases by at least \(1/4\). All other terms are unchanged. The derivative of \(z\mapsto\log(1+\lambda_s^{-1}e^z)\) on \(z\ge0\) is at least \(1/(1+\lambda_s)\). Consequently the **normalized** conditional log likelihood increases by at least \(d=1/(4(1+\lambda_s))\), since the normalizer cancels. Either it is \(\le-d/2\) throughout the cap or \(\ge d/2\) throughout the annulus. For the conditional likelihood W use
\[
             1-E_P\sqrt W=\tfrac12 E_P(1-\sqrt W)^2
                          \ \ge\ c d^2\ \ge\ c' B^{-9}.
\]
Here the expectations are conditional, and the inequality follows from the positive masses of the sets and \(1-e^{-d/4}\ge c d\) for \(0<d\le1\).

Finally integrate the product of the one-link affinities against the geometric mean of the two remaining marginals. Cauchy–Schwarz as in §482 bounds the squared affinity by the ordinary mean of the squared product. The failing set costs \(e^{-c m}\), the rest at most \(e^{-c m/B^9}\). The conditioned law on Z has density relative to the unconditioned one bounded by \(1/b_i\), by taking the conditional probability of the majority given Z. Thus conditioning multiplies the affinity upper bound by at most \(b_i^{-1/2}\le2 e^{C B n^3}\) by (1382). This is absorbed by \(m/B^9\ge c n^3 B^2\) for large n. For the full torus \(V_i/B^9\) also dominates \(B n^3\). This proves (1380), including larger observations by conditional Cauchy–Schwarz. TV is at least one minus affinity by integrating the lesser density. Jensen applied to the log of the square-root likelihood gives either relative entropy at least minus twice log affinity.

**PROVED, scope of the test.** The distinguishing statistic can be chosen gauge invariant, for example the sign of the difference of the two marginal densities with respect to product Haar. Local vertex gauges act on retained links by the same rule under either law, including at boundary vertices by extension to the full torus. The test uses the actual links. It need not survive smoothing or projection to fixed physical resolution. An assertion of singularity of two continuum field laws would require precisely such additional control.


## 532. Distinguishing nearby Wilson couplings on one spatial slice

**PROVED, Theorem HD, §§532–535.** A different estimate at a junction removes the large fixed separation that the bracket in (1358a) would need. Write \(b\) for the smaller coupling and B for the larger one. Set
\[
       \delta=1-b/B,\qquad R_0=\lceil C_0/\delta\rceil,\qquad
             R_0\le b^{1/100}.
\]
Take \(0<b<B\), with b sufficiently large, \(C_0\) a sufficiently large absolute constant and all side lengths sufficiently large multiples **in size** of \(R_0\), without requiring divisibility. Put \(L\) for the time period, \(M\) for the spatial volume, \(V=LM\). For \(D_b,D_B\) of §522, one has
\[
   \frac{\|D_b D_B^*\|_L}{(\|T_b\|_L\|T_B\|_L)^{1/2}}
               \le 2\exp\{-c M\delta^2/R_0^4\}.                \tag{1385}
\]
Here and throughout this estimate the norms with subscript L are Schatten norms. In particular every fixed ratio strictly above one is covered at large b. Even ratios approaching one with \(\delta\ge C b^{-1/100}\) are allowed. This is an estimate in the original pure actions. It does **not** give a speed for the change of the normalized thermal price within a phase.

The issue is to find *one spatial* test that distinguishes the two couplings with an exponential cost in four-volume when the test is imposed at every time. A low spatial mode can have a large conditional mean caused by the boundary of a ball. Instead compare two neighboring spatial plaquettes after parallel transport. The following proof uses a finite Dirichlet problem, with an explicit estimate on its mean. The exponents are chosen for convenience.

### 532.1 A local Dirichlet estimate

**PROVED.** In §§532–534 use \(R=R_0\), unrelated to the purity R in HB. Take a nonwrapping four-dimensional cube \([-R,R]^4\) of vertices. Freeze all tangential boundary links, retain the entire plaquettes in the cube and integrate the other links. The only plaquettes outside that can touch the cube use frozen links there. Write h for the coupling b or B. Suppose the boundary admits a filling with
\[
                 h\sum_{p\subset {\rm cube}} v_p\le R^5.
\]
Let E be the minimum of this left side, attained by compactness. On the central time slice take all positive 12-plaquettes based at \(z=(0,z_1,z_2,z_3)\) with \(|z_i|\le\lfloor R/4\rfloor\). For each such z let
\[
  f_z=\exp\{-b\,|U_{12}(z)-
       U_3(z) U_{12}(z+e_3) U_3(z)^{-1}|^2\},
\]
using the quaternion chord distance. It is spatial and gauge invariant. There are numbers \(1/6\le s_z\le2\), fixed by the cube alone, such that the conditional mean of the average \(\bar f\) satisfies
\[
 \left| E_h(\bar f\mid\partial)-
             \mathop{\rm av}_z (1+2s_z b/h)^{-3/2}\right|
           \le C R^{-2}+ C E/R^5 .                            \tag{1386}
\]
We need the displayed dependence on E, since many cubes will be summed.

**Coordinates.** Gauge a boundary spanning tree to one, rooted at a corner, with root paths of length \(O(R)\). Such paths exist by shortest paths on the boundary grid, since one can hold a boundary coordinate fixed while bringing the others to the corner and then finish along an edge. Extend it to a tree by attaching each interior vertex toward the lower time face on its own straight line. This is a forest rooted on the frozen boundary before adjoining the boundary tree. Conditional on its link values the remaining unfrozen links still have product Haar reference after the gauge transformation, by invariance under translation on both sides. Integrating the forest therefore costs one for the invariant action and test. The boundary gauge is fixed independently of the filling.

Every link in these coordinates with total scaled action at most \(2R^7\) lies within \(C R^{11/2}/\sqrt h\) of one. Close it by the tree paths of length \(O(R)\) to the root. A closed grid walk of that length in a rectangle contracts by \(O(R^2)\) unit square interchanges and backtracking. Sorting axes preserves the coordinate excursions in their own order, so no move leaves the rectangle. Each face costs at most \(2 R^{7/2}/\sqrt h\) in chord distance. In particular this bound holds for the frozen links via the minimizing extension. Use local exponential coordinates \(U_e=\exp(a_e/\sqrt h)\) for imaginary quaternions, with tree coordinates zero. In the box \(\max |a_e|\le C_1 R^{11/2}\) the scaled action differs from
\[
                            \mathcal E(a)=\tfrac12\sum_p |(d a)_p|^2
\]
by at most \(C R^{21}/\sqrt h\), for any sufficiently large **fixed** \(C_1\). Here d is oriented addition around a square. Indeed expand each product to first order with error \(O((\max |a|)^2/h)\) by the convergent exponential series, then use \(v_p=|1-U_p|^2/2\) and sum over \(O(R^4)\) squares. The same expansion on the two transported products shows that \(f_z\) differs by at most \(C R^{21}/\sqrt h\) from
\[
               \exp\{-(b/h)|(d a)_{12}(z)-(d a)_{12}(z+e_3)|^2\}.
\]
The transporter cancels at first order. The Haar Jacobian apart from a constant per variable has total log error \(O(R^{15}/h)\) by \((\sin x/x)^2\). All these errors are \(O(R^{-3})\) since \(\sqrt h\ge R^{50}\).


**Tails and normalization.** In the tree coordinates with m free links, the Wilson integral is at least \(h^{-3m/2}\exp(-C R^5)\). Take balls of radius \(h^{-1/2}\) about a minimizing filling and use the squared triangle inequality and bounded face incidence. On the other hand the unscaled action S bounds \(\sum_{\rm free}|1-U_e|^2\le C R^8 S\), by the same tree loops without restricting S. Thus the integral at half coupling is at most \(h^{-3m/2}\exp(C R^4\log(2R))\) by the single-link radial integral. The probability that \(h S>R^7\) is at most \(e^{-c R^7}\) for large R, uniformly even when h is much larger than any power of R.

The quadratic energy is strictly convex on the free coordinates. A zero-curl difference with zero tree values is zero by the tree loops with additive instead of group variables. Its minimum is at most \(E+O(R^{-3})\) by testing the logarithms of the minimizing group filling. Under the normalized Gaussian with this energy, twice the excess above the minimum is the sum of \(3m\) independent squared standard normal variables by linear diagonalization. Its exponential moment at \(1/4\) is \(2^{3m/2}\) by the one-dimensional Gaussian integral, so \(\mathcal E>R^7\) costs at most \(e^{-cR^7}\). Additive tree loops again put every coordinate with \(\mathcal E\le R^7\) in the same box as above. Thus both full integrals have negligible relative tails outside the common box. On it the density ratios up to a constant are between \(e^{-C R^{-3}}\) and \(e^{C R^{-3}}\). Dividing by the integrals on the box proves the stated \(O(R^{-3})\) Gaussian approximation for the bounded test. This avoids any comparison of a tiny probability with an unnormalized absolute error.

## 533. Estimating the harmonic part on a single slice

**PROVED.** Let \(F=d a_{\rm min}\) for the minimizer of the additive Dirichlet problem above. In the interior \(d F=0\) by cancellation and \(d^* F=0\) by variation of **all** free links before fixing the tree. Indeed any such variation can be made zero on the interior forest by subtracting a gradient which is zero in potential on all boundary vertices. Neither curl nor boundary values then change. The normal equation holds on edges away from the boundary. Each component of F is therefore scalar discrete harmonic on the inner cube of radius \(3R/4\) for R large. Explicitly d uses forward differences with alternating signs, and its adjoint uses minus backward differences with contraction of the corresponding coordinate. In \(d^*d+dd^*\) terms with different coordinates cancel in pairs by commutation and opposite signs. The remaining terms in each component are the sum of \(2f(z)-f(z+e_i)-f(z-e_i)\).

For any such real harmonic component g multiply its equation by \(\chi^2 g\), with \(\chi=1\) up to radius \(R/2\), zero from \(2R/3\), and nearest-neighbor differences \(O(1/R)\) by linear interpolation in radius. Sum by parts on edges, using
\[
 (g_x-g_y)(\chi_x^2 g_x-\chi_y^2 g_y)
      =(\chi_x g_x-\chi_y g_y)^2-g_x g_y(\chi_x-\chi_y)^2 .
\]
It follows that the sum of squared differences on all inner edges is bounded by \(C R^{-2}\sum g^2\). In particular the **sum** on our one time slice of the squared means of the differences used in (1386) is at most \(C R^{-2}(E+O(R^{-3}))\). Dividing by the number of z gives \(C(E+O(R^{-3}))/R^5\). No pointwise harmonic estimate and no uniform good-environment claim are necessary.

For one real color the centered Gaussian curl has covariance the orthogonal projection onto the range of the free curl map. This follows by writing the map as A and its covariance as \(A(A^*A)^{-1} A^*\). Thus the variance \(s_z\) of the face difference is at most two. It is at least \(1/6\) since varying a single edge of the first face that does not belong to the second has pairing of modulus one with the tested difference, and its curl has squared norm six. If necessary subtract the gradient just described to give a valid free-tree variation. The three real colors are independent with identical covariance. Completing the square in each one-dimensional Gaussian integral gives the mean for the additive test at mean difference m as
\[
       (1+2s_z b/h)^{-3/2}
                \exp\!\left(-\frac{(b/h)|m|^2}{1+2s_z b/h}\right).
\]
Replacing the final exponential by one costs at most \(|m|^2\). Averaging and using the previous bounds proves (1386).


## 534. From the spatial test to a normalized junction

**PROVED.** Use identical spatial centers, separated by at least \(3R+3\) in maximum norm, on every slice. A maximal list has at least \(c M/R^3\) entries by covering. On a single slice measure the average of the \(\bar f\)'s at these centers. Compare this to the midpoint of the two deterministic averages in (1386), for h equal to b and B respectively. The second deterministic average exceeds the first by at least \(c_0\delta\) for some absolute \(c_0>0\), by the derivative of \((1+2s_z u)^{-3/2}\) on \([0,1]\) and the two bounds on \(s_z\). Let P denote the spatial multiplication projection of the event of being **above** the midpoint. It gives the B answer. Ties give the b answer.

In a torus at h use only a maximal set of time centers separated by \(3R+3\). There are at least \(c L/R\) of them. All the cubes product-indexed by the two lists have disjoint interiors, with no plaquette meeting two free interiors. The total number N of cubes satisfies \(N\asymp V/R^4\). Condition on the exterior, including their frozen boundary links. The conditional laws inside are independent. If \(E_j\) are their individual minimum scaled actions, then except for a set of exterior probability at most \(e^{-cV}\),
\[
                         \sum_j E_j\le C V.
\]
Indeed their sum is bounded by the actual full scaled action, and the latter has exponential moment at \(1/2\) bounded by \(e^{C' V}\) by (1357). This also proves the estimate for h arbitrarily large. The fraction with \(E_j>R^5\) is thus at most \(C/R\). Averaging (1386) on the rest and bounding each remaining error by one, the conditional expectation of the combined average is within \(C/R\) of the deterministic value. Choose \(C_0\) large enough that this is at most \(c_0\delta/4\).

If the test gives the wrong answer on every time layer it does so at all selected times. The combined average must deviate from its conditional expectation by at least \(c_0\delta/4\). For completeness, for an independent variable in \([0,1]\) the log moment of its centered value is at most \(t^2/8\), since its second derivative is a tilted variance at most \(1/4\) and the value and slope vanish at zero. Multiply moments, use Markov and optimize at four times the desired deviation. We obtain
\[
  P_b(\text{P on all layers}),\
  P_B(\text{\(1-P\) on all layers})
             \ \le\ \exp(-c\delta^2 V/R^4) .                 \tag{1387}
\]
Here a constant prefactor from adding \(e^{-cV}\) can be absorbed when \(\delta^2 V/R^4\) is sufficiently large. In the complementary range the junction estimate (1385) is already trivial with c reduced, by the bound one. We use (1387) only in the large range.

Split \(D_b D_B^*\) by inserting \(P+(1-P)\). For the first term use trace ideal Hölder with exponents \(2L,2L\), keeping the first restricted norm. By \(D_b^*D_b=T_b\),
\[
      \frac{\|D_b P\|_{2L}^{2L}}{\|T_b\|_L^L}
             =\frac{{\rm Tr}(P T_b P)^L}{{\rm Tr}\,T_b^L}
             =P_b(\text{P on all layers}).
\]
For the second term keep the restriction on the B side. Combine by the triangle inequality to get (1385). The power \(2L\) in the norm is why a small one-time misclassification probability alone would give too little. The proof uses no reflection tests or change of action on the observed slice.


## 535. A whole menu of couplings and one choice per block

**PROVED, completion of HD.** Partition each torus into aligned \(k^4\) blocks of elementary cells, with k dividing every period on both geometries. Take all periods comparable with n. Use normalized Haar links and choose a label j in each block, with positive fugacity \(\lambda_j\) per block. Label j charges \(b_j A_C/4\) for each cell C there. Sum the choices. Distinct labels have distinct couplings. Let m be the menu size, and let
\[
 Z_{j,i}= Z_i(b_j),\quad N_i= V_i/k^4,\quad
 w_j=\frac{\lambda_j^{N_s} Z_{j,s}}
             {\sum_h\lambda_h^{N_s} Z_{h,s}},\qquad i=s,l .
\]
Allow m and the fugacities to depend on the cutoff. Assume the pairwise normalized bounds in (1385) are at most \(e^{-\kappa M}\) for all axes on both tori, with \(\kappa>0\) allowed to decrease with n. It suffices to have this last bound from any proof, in particular (1358a) if one coupling is zero and the other is matched. Assume the block grid has at least four sites per axis. Then, with \(E_n=4 N_l m e^{-\kappa k^3/4}\), when \(E_n\le1\),
\[
 \boxed{\qquad
  e^{-p_*}=
       \left(\sum_j w_j^2 e^{-p_{b_j}}\right)(1+O(E_n)),
 \qquad
  p_*\ge \min_j p_{b_j}-\log\sum_j w_j^2-O(E_n).
        \qquad}                                               \tag{1388}
\]
The constants are independent of the menu and of all fugacities. The price uses the actual summed action with its common aligned grid. It has positive transfer for **one block** along each axis. No one-lattice-step translation symmetry or positivity at every site plane is asserted for this version.

**Proof.** For a fixed label pattern, along a transverse direction each slab has k identical elementary layer operators, each positive by §512. Apply the geometric mean trace inequality to these k-th powers using the number of slabs in that direction. Do this on three transverse axes so as to keep one direction t. There are \(M/k^3\) transverse columns in this mean. Each disseminated pattern in t is a circle of constant-coupling layers, the labels repeated k times. The proof of §522 applies to the product with those labels in order, inserting \(D_{b_j}\) at each layer. Equal junctions cost the homogeneous L-norm. Every different junction costs at most \(e^{-\kappa M}\) times the geometric mean of the two homogeneous L-norms. Thus, if d is the total number of unequal nearest-neighbor label pairs in the block grid, take t carrying at least \(d/4\) such changes. The geometric mean gives an upper bound on the integral of this pattern including its fugacities of
\[
            e^{-\kappa k^3 d/4}
                  \prod_j(\lambda_j^{N_i}Z_{j,i})^{n_j/N_i},
\]
where \(n_j\) counts blocks of label j. This also proves positivity of the block transfer after summation since it sums positive k-th powers for the possible transverse patterns. The fugacities are constant across a slab once its pattern is fixed.

To sum, specify the d changed edges. Deleting them leaves at most \(d+1\) connected pieces. Fix a root block. For a given label j at the root there are at most \(m^d\) assignments since labels are constant on each remaining piece. For a bound **relative to the sum of the homogeneous weights**, use the arithmetic mean in place of the geometric mean in the last display, with coefficients \(n_j/N_i\). Equivalently average the homogeneous weight of the root over all possible root positions. For each root position the counting bound then costs at most \(m^d\) times the sum of all homogeneous weights. Summing subsets of the \(4N_i\) edges gives
\[
    1\le \frac{Z_{*,i}}{\sum_j\lambda_j^{N_i}Z_{j,i}}
         \le (1+m e^{-\kappa k^3/4})^{4N_i}\le e^{E_n}.
\]
The lower bound retains only the constant patterns. This argument allows branching of the interfaces. Taking the ratio on the two geometries proves (1388), since \(N_l=2N_s\).

**PROVED, physical regimes and limitation.** For \(c\log n\le b_j\le C\log n\), and minimum pair separation \(\delta=\min_{b_j<b_h}(1-b_j/b_h)\) with \(\lceil C_0/\delta\rceil\le(\min b_j)^{1/100}\), (1385) allows \(\kappa=c'\delta^6\) for all large n. Thus \(k^3\ge A\delta^{-6}\log(nm)\) suffices to make \(E_n=o(1)\) with A sufficiently large, whenever the indicated tiling exists. For example on dyadic pairs choose a dividing power of two rounding this k upward for the indicated logarithmic ranges. This costs vanishing physical thickness. With Haar and a single \(B\asymp\log n\), (1358a) instead permits \(\kappa=c'\log(1+B)\), so \(k^3\ge A\log n/\log(1+B)\) suffices. The independent choices then almost surely agree across the entire lattice under the joint law, with probability of any exception at most \(e^{E_n}-1\).

This last modification **removes** the restoration problem of §531 if one retains the all-selected pattern, and it also removes any gain that would beat both endpoints. At equal short homogeneous weights with Haar and B, \(4e^{-p_*}=(1+e^{-p_B})(1+O(E_n))\). A comparison to a colder member of the menu would still require a proof about that member. The argument does not reach additive \(O(1)\) differences of bare couplings at \(b\asymp\log n\), since \(\delta\) would then be \(O(1/\log n)\). It also leaves open a fine grid of interpolating labels with weak mismatches, spatially overlapping choices, or a nonlocal map of a connected high-coupling field.


## 536. Additive changes of coupling by overlapping blocks

**PROVED, Theorem HE.** The restriction on relative separation in HD can be removed for a different block transformation, including in the regime of a fixed **additive** change at \(b\asymp\log n\). Use the same menu, tiling and independent sums over labels as §535. For a fixed label assignment let \(u(C)\) be its sharp piecewise constant coupling on elementary cell centers. Replace it by the convolution
\[
     \bar u(C)=\frac18\sum_{d=1}^4
                           \{u(C+h e_d)+u(C-h e_d)\},           \tag{1389}
\]
where \(1\le h\le k/4\), with k even and at least 8. The cell log cost is \(\bar u(C) A_C/4\). The same labels still have the same fugacities. Equivalently one sums each block label independently with an action on the eight translated copies of its block, charging one eighth of each copy. Thus the transformation has an explicit local expression after summation, and leaves all constant patterns unchanged. Nonnegative couplings are allowed. Put
\[
      b_{\max}=\max_j b_j,\qquad
      \epsilon=\min_{j\ne j'}\frac{|b_j-b_{j'}|}{1+b_{\max}}.
\]
For at least two labels, (1388) holds with the new bound
\[
                E_n=4N_l m \exp\{-c\epsilon^2 h k^3\}.         \tag{1390}
\]
No small-field hypotheses or matched-scale inputs occur here. Taking \(h=\lfloor k/4\rfloor\) charges a four-dimensional volume per disagreement. In particular take any fixed positive minimum additive separation, \(b_{\max}=O(\log n)\) and m polynomially bounded. A dividing k of order \((\log n)^{3/4}\) with a sufficiently large constant suffices for \(E_n=o(1)\). More generally it suffices to have \(\epsilon^2 k^4\ge A\log(nm)\). For a grid k of order \(n^\alpha\), \(0<\alpha<1\), this covers relative spacings as small as \(C n^{-2\alpha}\sqrt{\log(nm)}\). These last regimes are subject to the indicated tiling and spacing, and constants in all of them are independent of the fugacities.

**Proof.** Denote the log Wilson integral at arbitrary nonnegative plaquette coefficients a by \(\Phi(a)\). For a cell field u use \(a_p(u)=\tfrac14\sum_{C\supset p}u(C)\). The finite estimate (1199) in §441 gives
\[
    \nabla^2\Phi(a)\succeq \frac{c}{(1+b_{\max})^2} I
                   \quad\text{throughout }[0,b_{\max}]^{\#p}.
\]
The Hessian is the covariance of the plaquette costs by differentiation on the compact group. The lower bound uses the mixed fluctuation of two perpendicular links in one plaquette. Even after fixing all other links, their tangent three-planes have a common two-dimensional part after the orthogonal transport, as shown there. One cannot replace this assertion by ordinary convexity.

For the eight translates \(a_r\) of \(a(u)\) appearing in (1389), subtract the indicated lower quadratic form divided by two from \(\Phi\) and apply Jensen. Since all eight sharp integrals agree by translation, we obtain
\[
       \Phi(a(\bar u))\le\Phi(a(u))-
       \frac{c'}{(1+b_{\max})^2}
                   \sum_{r<r'}\|a_r-a_{r'}\|_2^2 .            \tag{1391}
\]
The number eight is fixed, so its averaging constants are included in \(c'\). Retain just the four opposite pairs of translates. At a changed block face normal to d, take plaquettes containing direction d and one other fixed direction. Their incident cell centers all have the same d coordinate. Choose that coordinate on the h layers just before the face. Keep the other coordinates away from the transverse block edges by one unit, so all incident centers have the same transverse block index. There are at least \(c h k^3\) such plaquettes. Under the two opposite translations their coefficients differ by the full jump, since one translate is on either side and both are less than one block away. These sets are disjoint for different parallel faces, and the other directions have separate squared norms. Thus d changed edges of the block graph cost at least \(c\epsilon^2 h k^3 d\) in the log integral. Here d in the count denotes a number of edges, independent of the coordinate notation in (1389).

For the remaining sharp integral use the geometric mean of the constant-pattern partitions from §512, or the argument of §535 dropping all junction costs. Complete the sum over patterns by the rooted counting argument of §535. This proves (1390) and (1388). It avoids any need to control a single-slice measurement to the precision of an additive change in the coupling.

**PROVED, layer interpretation.** For (1389) choose any coordinate as time. Keep the transverse field of block labels as part of the state at the central time slice of each k-layer slab. Between consecutive centers with label arrays i and j, only these two arrays enter the coefficients, since \(h\le k/4\). Use the elementary layer transfers with these coefficients, charging half the product of the appropriate fugacities at each endpoint in the sense of a square root of each array's fugacity product. Time reversal interchanges i and j and reverses the order of these self-adjoint layers, by the two opposite translates in (1389). The resulting transfer on the direct sum over arrays is self-adjoint, with bounded kernels at finite cutoff. Its trace powers on circles with at least two slabs give exactly the joint partition sums by gluing. Its square is positive semidefinite. Thus, for even short block periods, (1388) has a thermal interpretation on the enlarged state space with two slabs as one step. Positivity of a **single** such transfer has not been established. The deterministic grid changes microscopic translation symmetry, as in HD. The estimates make no universality claim for the new action.


## 537. Correlated choices and the price paid for losing the label

**PROVED.** In either HD or HE let \(\tau\) be the guaranteed cost per unequal edge before summing patterns, respectively \(\kappa k^3/4\) or \(c\epsilon^2 h k^3\). Allow any nonnegative extra weight \(J_i(\sigma)\) on the array of labels \(\sigma\), equal to one on every constant array and bounded by \(e^{j_0 d(\sigma)}\) where d is the number of unequal edges. The weight can correlate all decisions, even with hard exclusions of some nonconstant patterns. The normalized estimate (1388) holds with \(E_n=4N_l m e^{j_0-\tau}\), by exactly the rooted count. More generally the same proof applies to nonnegative corrections depending on both links and labels with these pointwise bounds, unchanged on every constant array. This extension concerns the partition combination. Arbitrary such corrections need not preserve a transfer interpretation.

Use \(p_{\min}=\min_j p_{b_j}\) on the given pair. If \(E_n\to0\) and \(p_*\le p_{\min}+v_n\) with \(v_n\to0\), then there is an index j, possibly depending on the cutoff, with
\[
          w_j=1-o(1),\qquad p_{b_j}-p_{\min}=o(1).
\]
Indeed \(\sum_j w_j^2\le\max_j w_j\), while (1388) bounds this sum below by \(e^{-v_n-O(E_n)}\). Divide the purity formula by \(e^{-p_{\min}}\). The other terms contribute \(o(1)\), forcing \(e^{p_{\min}-p_{b_j}}=1-o(1)\). On the short torus the joint probability of the constant j pattern is then \(1-o(1)\), by the relative partition bound. On the long torus its fraction within the constant terms is \(w_j^2 e^{-p_{b_j}}/\sum_h w_h^2 e^{-p_{b_h}}=1-o(1)\), and nonconstant terms again have vanishing mass. Given this pattern the links are exactly Wilson at \(b_j\). Therefore the two **link marginals** on their entire tori differ in TV from that same member by \(o(1)\). This also holds for a growing menu and diverging \(p_{\min}\).

Thus within this family one cannot obtain a fixed improvement by hiding which coupling was used. If the price remains competitive to vanishing error, revealing the label is asymptotically trivial. The theorem bounds a fixed class of genuinely summed changes of field with no entropy or coefficient bound on the normalized link density. It gives no estimate of the member prices themselves.

## 538. How the probability bound enters a restored trial

**PROVED conditional on the inputs of GV, (1141) and GF.** There is a second use of the small-cost obstruction besides the direct pressure comparison. Use \(n=4a\) and the same reflected arrangement as §§425 and 436–439. Suppose a positive half-weight f is repeated by the four reflections, giving the **actual** normalized long weight of §502. Assume the splitting conditions of GF around four cuts \(l,a+l,2a+l,3a+l\), \(a/4\le l\le3a/4\), either at the slices or at equal bands of width at most \(n^{4/5}\) satisfying §439, and the required finite path integrals. Splitting means that conditional on those data the inserted factors separate between consecutive arcs, with no remaining shared variable. Require one approximant F on the long geometry as in §501 and use \(L,t_A,a_L\) of §502 there. For small enough right side,
\[
              |U_f^*-U_1^*|
                 \le C\sqrt{t_A+a_L+O(n^{-1/1000})}.           \tag{1392}
\]
Indeed the second line of (1322) estimates the four-band TV, which is the argument of (1188) and its band extension in §439. The additive error inside the root can be taken positive. For this conclusion no short-box approximation cost appears. Uniform integrability and approximation of the log in ordinary long-box probability suffice by taking L fixed then increasing it. In particular the trial is subject to a small-cost obstruction even when the accuracy of the approximation in the extreme tail is unknown. A general homogeneous action need not arise from four such halves. No application to it by fiat is intended.


## 539. Which calculation could tell us there is a photon?

**PROVED as an implication of the compact control in §448.** The original-law hypothesis (1294) of the entropy comparison fails in the four-dimensional compact cosine model on the sequence tested there. For \(16\mid n,\ \beta=C_*\log n\) with \(C_*\) sufficiently large, use exactly X and \(Y_0\) of (1208). The sine plaquettes in X are separated by at least \(n/16\) in time from the receiver. By inversion each sine is centered. If (1294) held, choose \(r=c n\) with c fixed and small enough that the entire receiver is exterior to each such patch. By (1295) on the reference itself and Cauchy–Schwarz,
\[
   |E[X\,{\rm clip}_M(Y_0)]|
       \le C M\sqrt{\beta}\ n^{-2} n^4 n^{-17/5+o(1)}
       \longrightarrow0.
\]
This contradicts the positive lower bound after (1211) for a fixed M. In the original SU(2) derivation of the prediction estimate the four conjugations in §264.3 eliminate the linear adjoint curvature. A linear abelian curvature is gauge invariant. There is also a different failure for the axial comparison. [U, §4.6, (31)](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L745) gives \(K_{L/4}\ge c\beta L\) for the stated range up to \(e^{c\beta}\), incompatible with uniform bounded axial comparisons there. These are citations to paper arguments, not new certifications of the compact-law estimates. The detector in (1208) is inhomogeneous. Its role here is to test the input. I do not infer that a homogeneous even change of action cools compact U(1).

**ARGUED, what the other tests exclude.**

* With soft supersymmetry breaking the four conjugations still average an adjoint vector to zero. They do not kill a quadratic scalar singlet. The link-only conditional specification in §§481–482 and the product of independent Wilson temporal convolutions in §§516 and 521 have not been established in the matter theory. Integrating out matter changes the measure. Inferring (1294) for its light operators from ultraviolet asymptotic freedom or center symmetry would add an assumption.
* For the three-dimensional abelian Higgs example without monopoles, the constrained flux and matter law does not give the unconstrained pure Wilson conditional integrations used here. The linear curvature also survives. The dimensions in the harmonic averages, volume estimates and component counts were four. I make no claim based on a phase diagram.
* In three-dimensional compact U(1), the linear signal is again allowed. With the usual test scaling \(\beta\) proportional to n, the logarithmic matching used in GS and in turning (1380) into a physically thin observation is lost. Neither a lattice gap at each coupling nor a cost for changing that coupling gives a positive gap in common physical units.
* For a photon emerging only on fixed physical patches, none of the measured mismatches in §§516–537 suppresses a neutral excitation *within* a single homogeneous phase. A conjunction of good local estimates with that photon has not been contradicted. In particular HD uses local Gaussian fluctuations present in a free-field approximation. Agreement of all the binary labels can hold in a massless world.

**CITED comparison of scope.** The fixed-grid issue in [2668, §2.12(iv)](drafts/push/2668.md#L754) is material. A physical coarse law does not supply a fine translation comparison or the pure microscopic conditionals. In [2688, §68](drafts/push/2688.md#L3695) the independence of disjoint pure plaquette stars conditional on the other links, including the remaining temporal links, concerns exactly the kind of input used at (1297), (1380) and in (1199). The binary example of §511 retains all axis transfers and analyticity at every cutoff, but changes the action with very large parameters. The tiled examples in §§535–536 have only a grid symmetry. Neither construction realizes a fixed-action emergent photon.


## No-Go Discipline Gate for §§480–539

**ARGUED, scope of the negatives.** The following records the limits of the written implications. The wider search remains open. No general impossibility of cooling by changing variables is claimed.

### N1. Quantified families and attempted routes

| Family, at each cutoff | What one might gain | Outcome |
|---|---|---|
| ATTEMPTED. Any common microscopic change in GS or GU with the stated old-law inputs and forward entropy \(o(\log n)\) on the denominator | A fixed decrease in an equal-count pressure comparison, possibly using unbounded peaks | (1291)–(1292) and §500 exclude it. For approximate changes (1322) charges the clipped error explicitly. |
| ATTEMPTED. A bounded-oscillation physical-range perturbation in GT with a correction of oscillation \(o(1)\) restoring the stated reflection tests | Moving any of the listed prices with a small nonlocal correction | (1312) forces the movements to zero under its old-law hypotheses. |
| ATTEMPTED. Positive reflected trials satisfying the extra splitting and small costs of §538 | Gain after optimizing the product trial | (1392) excludes a fixed gain, conditional on the cited transfer and old-law inputs. |
| ATTEMPTED. Two-sided price continuity from both normalized entropies on the long geometry, or on an expanding geometry | Use the observed agreement to control the unobserved short normalizer | Explicit failures in GW–GY. The reverse sign has a different denominator. |
| ATTEMPTED. The elementary binary action (1335) with matched background and ratio at least \(n^2\), at any fugacity | Create a new cold entrance below \(\log2\) with a fixed gain across the threshold | (1359) excludes it. No inference at arbitrary ratios. |
| ATTEMPTED. The one-cell Haar-to-matched switch of HB at equal short majority odds | Avoid a mixed thermal price, or restore the dense majority by TV agreement on thin whole bands | (1375) excludes the former. (1380) excludes the latter at the stated thickness. Other forms of restoration remain open. |
| ATTEMPTED. Every summed sharp or overlapping block assignment in HD, HE and §537 with \(E_n=o(1)\) | Beat all the constant choices at once | (1388) and the correlated extension exclude any fixed gain, and near equality forces one choice. |

These are universal estimates over the indicated families or specific counterexamples to universal inferences. The entries are not a count of separate barriers to the mass gap.

### N2. Dependence

The proposed *sufficient* approach via (1379) uses a small displacement and control of a normalized ratio of hole sums. There is no claim that both must be small for a cold box. Their sum is what enters, and cancellation is possible.

| Pair | Forward implication | Reverse implication |
|---|---|---|
| Upper bound on \(\Delta_n\) alone, upper bound on \(\log(\mathcal H_l/\mathcal H_s^2)\) alone | Unresolved for the pure switch | Unresolved |
| Bounded total log oscillation, small forward entropy \(o(\log n)\) on that same geometry | Yes, the normalized log is bounded by the oscillation | No for arbitrary densities, e.g. a half mixture with an interval of length \(1/\log n\) as in §491 has diverging oscillation. No converse is used for the restricted models. |
| Small clipped long cost in (1322), small mark TV under its hypotheses | Yes | Unresolved in the GS domain. Mark control alone need not see a density on hidden variables. |
| Cost of the mixed transfer at equal odds, shift of the two transition points | (1374) and (1377) give the conversion at the level of purities | Yes at that resolution, so this is one measurement. |

The different block estimates are sufficient methods to bound the same pattern sum. They cannot be counted as separate physical inputs. No independence between the hypotheses in §481 is asserted.

### N3. Assumptions affecting the result

The common log density includes all volume-dependent constants. A Jacobian ignored on just one box would invalidate the inference. The growing support in GU requires the extended prediction bounds of §496, and the physical-radius alternative requires *strict* finite range and the indicated site tests. GT uses a bound on total log oscillation. Four reflected trials require the actual splitting. HA–HC require multiples of four where stated, a zero empty coupling for the cover match, and pure Haar link reference. The large-volume examples permit changing parameters with the cutoff. HD and HE require a common aligned grid. The nonnegative label corrections in §537 may lose reflection positivity. None of the conditional inputs follows from the existence of the continuum field alone.

### N4. Matching prior inputs to the use here

| Source and location | What it supplies | Use and match |
|---|---|---|
| [§§264–266](attack.md#L14148), (804), and [§255](attack.md#L13646), (782) | Exterior prediction for a fixed patch and an upper density bound | Yes as retained hypotheses at (1294), including the stated uniformity. No uniform estimate on a changed law is borrowed. |
| [§291](attack.md#L15775), (909) | Inner and outer raw records at separated radii | Yes as the mesoscopic input of §481. |
| [U, Lemma 5](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L196) and [§4.5](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L669) | Small surface filling and shell comparison | Yes for the repair and fixed collar, respectively, subject to those paper inputs. |
| [§474](attack.md#L21766) and [§477](attack.md#L21871) | Exact reduction of support under full or invariant site tests | Yes in the exact positive alternative of GS. GT requires a further quantitative proof. |
| [§436](attack.md#L20462) through §439, (1188) | Four observations bound the spectral trial under splitting and (1141) | Yes in §538 only with those extra hypotheses. |
| [§441](attack.md#L20603), (1199) | Hessian lower bound for arbitrary real bounded plaquette profiles | Yes for the full segment of plaquette arrays in (1391), including zeros. |
| [§448](attack.md#L20771), after (1211) | Compact cosine signal at a remote receiver | Yes for testing (1294). It is not a witness for a spectral change of the homogeneous theory. |

No prior failure of a tensor price is used as proof against a different change of variables.

### N5. Resolution

The entropy obstruction concerns a whole denominator law and the indicated full microscopic marks. It is silent on independent per-site costs. The spectral trial comparison is at the level of an optimized singular value under its own hypotheses. The cover match sums all small components and controls a trace, with no pointwise equality on a winding configuration. HC detects an entire spatial band with many unsmoothed links, without asserting distinguishability of one physical mode. HD detects a repeated spatial test. The block bound compares full partition combinations on two tori. None bounds the energy of a neutral particle in one fixed infinite-volume vacuum.

### N6. Partial closure

Several estimates can be retired for special routes. The old prediction inputs disappear from the elementary and tiled switch calculations. The sparse branch in HB is settled without a convergent expansion in the *number* of holes. Local overlapping blocks remove the restriction to large relative separation in HD. Each such simplification still leaves the original physical pressure unbounded in the required direction. No new axiom or decision about terminology has been inferred from any failed step.

### N7. Strongest counterproposal

**ARGUED.** The microscopic-law test in HC may measure almost exclusively the cost of short-distance noise. The sheet matching in §527 already cancels partition terms despite a macroscopic number of available components. A challenger should compare the two dense *normalized* hole sums in (1378) by cancelling connected corrections supported on small patches, retaining signed changes of the background Wilson law across the two volumes. The claim to prove would be an upper bound on the integrated difference in (1393) below, even allowing the total variation in (1380). Another escape is an auxiliary continuum of couplings with arbitrarily small neighboring changes so that (1390) gives no small error. Neither lies inside a proved obstruction to the restored price.

### N8. Prior work and what changed

**CITED and ARGUED.** I used [the parallel summary](drafts/push/README.md) and searched [the log](record/FINISH.md) by mechanism, including earlier local tilts, reflection tests, toron factors, changing coupling, switching and covers. The fixed-rectangle exponent of row 1143 is earlier work. The uniform bounds (1357) and the use in the summed switch have proofs here. The high-frequency construction in §507 has a precursor in [2675, near (177)](drafts/push/2675.md). In this notebook §221 already uses the Dirichlet curl projection. In §533 a spatial derivative and an energy budget give a bound adequate for repeated classification without an infinite-volume identification. GG used a fixed polynomial degree. GS gives up its spatial inhomogeneity to remove that restriction, and GT addresses the small-tail question in §479. The exact transfer counterexamples in §§511–515 preclude the tempting reverse extension. No priority or exhaustive literature claim is made. The separate project ledger and review infrastructure are absent in this job folder. No repository workflow was run.


## 540. A cancellation in the dense phase with a growing number of holes

**PROVED conditional on (1295) of §481, Theorem HF.** A first part of the dense restoration comparison can be made without closeness of laws at the switching point. Insert a fugacity z for the holes in (1378), writing
\[
 \mathcal H_i(z)=
       E_{B,i}\sum_{|F|<V_i/2}
              (z/\lambda_s)^{|F|}\prod_{C\in F} Y_C,\qquad
 Y_C=e^{B A_C/4},\qquad
 x_i(z)=\frac{z}{V_i}\frac{\mathcal H_i'(z)}{\mathcal H_i(z)} .
\]
For positive z, \(x_i\) is the mean fraction of holes under the indicated restricted sum. Write \(\mu=P Y_0\) on the **ordinary matched reference cube** at B. Use the two geometries and the common switching point of HB. By log differentiation,
\[
    \log\frac{\mathcal H_l(1)}{\mathcal H_s(1)^2}
           = V_l\int_0^1 (x_l(z)-x_s(z))\,\frac{dz}{z}.        \tag{1393}
\]
There is a constant \(\eta>0\) such that with \(z_0=\eta\lambda_s\log n/V_l\),
\[
 \begin{split}
   &\log\mathcal H_i(z)=\mu z V_i/\lambda_s+O(n^{-1/2})
                                      &&(0\le z\le z_0),\\
   &V_l\int_0^{z_0}|x_l(z)-x_s(z)|\,\frac{dz}{z}
                                            =O(n^{-1/2}).       \tag{1394}
 \end{split}
\]
Here \(1\le\mu\le C\). Thus at the upper end the two separate log corrections are of order \(\log n\), yet even the integrated absolute difference in (1393) on that interval vanishes. This is a comparison in the ordinary Wilson law at the matched coupling. It does not use any hypothesis on propagation in a changed law. It covers only \(z_0\asymp (\log n)^{11/2}/n^4\), a very small initial interval.

### 540.1 Uniform majorants before taking differences

**PROVED.** Call two distinct cells near when the maximum periodic coordinate distance between their indices is at most three. A member of F is isolated if it has no near partner in F. For r isolated cells and j others,
\[
 E_{B,i}\prod_{C\in F}Y_C
       \le C^r \left(Z_{B,i}^{-1/V_i}\right)^j,\qquad
 E_{B,i}\prod_{C\in F}Y_C^2\le C^{2r}\quad(j=0).              \tag{1395}
\]
These estimates hold also on the reference cube. To see the first bound, start with the cell coefficients B everywhere and set the j nonisolated cells to zero. For each isolated cell take the at most \(3^4\) cells within coordinate distance one of it, including itself, and lower all their coefficients to \(3B/4\). The neighborhoods are disjoint and avoid the j cells. Each plaquette of an isolated hole is incident only on cells of its lowered neighborhood. It thus loses \(B/4\), sufficient for the factor Y, while other losses are favorable since costs are nonnegative. For the squared assertion lower to \(B/2\) instead. Apply the geometric mean estimate of §512 to the resulting nonnegative cell pattern, dividing by \(Z_{B,i}\). At \(3B/4\) and \(B/2\) the single-site roots of the partition ratios are bounded by (1357). Zero has partition one. This proves (1395), including \(\mu\le C\). In particular \(Z_{B,i}^{-1/V_i}/\lambda_s\le C\) by (1357) and (1381).

For a polynomial or entire series \(D(z)=\sum_m d_m z^m\), write
\[
          \|D\|_{t,1}=\sum_m (1+m)|d_m|t^m .
\]
Since \(1+m\le2^m\), it suffices to estimate the absolute coefficient sum at twice t. The total there from sets with at least one nonisolated cell is bounded, for \(0\le t\le z_0\), by
\[
       \exp(C V_i t/\lambda_s)
                    \{\exp(C V_i t^2)-1\}.                    \tag{1396}
\]
Indeed isolated sites can be summed freely using (1395). The others form connected sets of size at least two in a bounded-degree graph. There are at most \(V_i C^k\) candidates of size k by walking a spanning tree in both directions. Each costs at most \((C t)^k\). Sum over families by expanding the product of one plus these weights and deleting the empty family. Dropping all incompatibilities increases the result. This proves (1396) since t tends to zero. It controls the possibility of completely removing the coefficient of a plaquette at several neighboring holes, where a squared-moment estimate could fail.

### 540.2 Separated products on two volumes

**PROVED on the stated input.** Compare \(\mathcal H_i(z)\) with \(\exp(\mu V_i z/\lambda_s)\). In the exponential the m-th coefficient is the sum over ordered m-tuples, repetitions allowed, divided by \(m!\), with each reading replaced by \(\mu\). In the true sum use ordered distinct tuples with the same divisor. The tails of the exponential at \(m\ge V_i/2\) are bounded at radius \(2z_0\) by \(2^{-V_i/2}\exp(4\mu V_i z_0/\lambda_s)\) using twice that radius. The true terms with a nonisolated member were bounded above. For isolated sets that have a pair at distance at most \(d=\lfloor\sqrt n\rfloor\), and for exponential tuples having any such pair including coincidences, use the fraction bound
\[
                  C m^2 d^4/V_i
\]
among all ordered tuples by selecting the pair. For the true isolated tuples (1395) suffices. Thus at \(2z_0\) the error from these terms is at most
\[
        C(d^4/V_i)(1+T)^2 e^{C T}, \qquad
                         T=V_l z_0/\lambda_s=\eta\log n.
\]
All remaining tuples are separated. Condition one Y minus \(\mu\) against the product of all the others. The latter has ordinary \(L^2\) norm at most \(C^{m-1}\) by (1395). The conditional mean of the first has \(L^2\) norm at most \(C n^{o(1)} d^{-17/5}\) by (1295) at radius \(\lfloor d/3\rfloor\), since \(P|Y-\mu|\le 2C\). The reference centering is the same for both volumes. Replace one factor at a time. The difference of the product expectation from \(\mu^m\) is at most
\[
                    m C^m n^{-17/10+o(1)} .
\]
Crucially this uses (1295) for a growing **value** of a fixed-patch statistic. A prediction bound times its supremum would not give this estimate. Sum in m to get \(C T e^{C T} n^{-17/10+o(1)}\). Combining these bounds with (1396), \(d^4/V_i=O(n^{-2})\) and \(V_i z_0^2=O(n^{-4}(\log n)^{11})\), choose \(\eta>0\) sufficiently small once. We obtain
\[
        \|\mathcal H_i-\exp(\mu V_i z/\lambda_s)\|_{z_0,1}
                                               \le n^{-1}.     \tag{1397}
\]
The powers displayed leave a strict margin for all constants in the exponentials.

Both functions are at least one on the positive interval, so the log difference is at most \(n^{-1}\). With \(a=\mu V_i/\lambda_s\) and \(D=\mathcal H_i-e^{a z}\), the difference of the logarithmic derivatives is \((D'-aD)/\mathcal H_i\). Its absolute integral is at most \((1+a z_0)n^{-1}\), by termwise absolute integration using (1397). The two leading terms cancel exactly because \(V_l=2V_s\). This proves (1394). At \(z_0\) the expected number of holes in each geometry is \(\mu V_i z_0/\lambda_s+o(1)\) as well, by the same norm with the weight m.

**FAILED extension.** At larger z the factor \(e^{C T}\) comes from charging every unmarked Y by an absolute second moment. It cannot be disposed of by lowering the exponent loss in the single marked prediction. Even before reaching a fixed density one would need estimates *relative* to the growing background partition. At \(z=1\) the band obstruction in HC precludes one simple route to those estimates. It does not decide the sign in (1393).


## 541. Checks, first unproved step and continuation point

**Status of proofs.** New calculations run from §480 through §540. The old matched-law estimates of §481 are used as hypotheses, with the stronger radius requirement in §496 when needed. The entropy and dilute comparisons inherit their status. The binary and block calculations through §537 have paper proofs without the continuum prediction assumptions, except for the separately identified spectral extension in §506. No external certification, priority claim or proof of the entrance-to-gap implication is made here.

**Finite diagnostics, outside the proofs.** The calculations were serial, with one thread for numerical libraries. The [digest list](work/box_sources.sha256) identifies the source snapshot and the new check files. The current summary records the incoming notebook revision.

* [box_fold.py](work/box_fold.py) checked three full two-dimensional quaternion-group examples of the signed fold, counted 104,976 anchor charts with 16 surviving terms in four dimensions, and checked 373,248 local choices for the contraction. The [first log](work/box_fold_initial.log) records a failed diagnostic. I had set the face multiplicity to 16 everywhere. A transverse boundary vertex has only one preimage on that axis. The exact multiplicity is four times the two transverse counts, each one or two. I corrected the diagnostic and completed the affected contraction check. The proof uses the upper bound. [Completed output](work/box_fold.log).
* [cell_count.py](work/cell_count.py) enumerated 65,536 subsets on each of two periodic four-dimensional incidence tests and compared three exact two-dimensional sums. The small grids test incidences only. [Log](work/cell_count.log).
* [switch_exact.py](work/switch_exact.py) compared direct polynomial differentiation with the derivative pairing in 300 cases, checked 4,080 noncommuting cyclic words including singular layers, and counted 1,296 rectangular trees. [Log](work/switch_exact.log).
* [domino_exact.py](work/domino_exact.py) checked 22,140 words of free and prescribed pairs and 12 marked-layer traces. [Log](work/domino_exact.log).
* [cover_exact.py](work/cover_exact.py) independently summed a binary link model with a nonconstant four-link factor on the two covers. The histograms of the 55,151 accepted patterns per cover agreed. The script also solved a 140-free-edge Dirichlet curl projection with rational arithmetic and no tree choice, giving difference variance \(576970105/692440056\) inside the bounds of (1386). It checked the rooted assignment bound on 6,561 three-label patterns for each of three weights, and the face counts for five block sizes. [Log](work/cover_exact.log).

**Unverified.** [BoxFold.lean](work/BoxFold.lean), [BinarySwitch.lean](work/BinarySwitch.lean) and [CoverMenu.lean](work/CoverMenu.lean) are partial drafts for finite algebra, counting and inequalities. Lean was unavailable. None has been run or kernel checked. They do not formalize the integrations, analytic estimates or limiting arguments. No repository suite was applicable or run. All changes are confined to this notebook and the stated work files. No commit, push, record edit or external action.

**FAILED, first unproved step.** On the one-cell switch route, choose a fixed physical pair on the matched sequence. After (1394) the first new estimate to try is a signed or absolute comparison on the interval immediately above \(z_0\). A concrete target is, for one fixed \(\alpha\in(0,1)\),
\[
      V_l\int_{z_0}^{\lambda_s n^\alpha/V_l}
                        |x_l(z)-x_s(z)|\,\frac{dz}{z}=o(1).    \tag{1398}
\]
This target uses the actual normalizers, allows a power of n holes, and does not assume the pure gap. Even success there would still require reaching \(z=1\) with a useful upper bound and proving a sufficiently small finite-volume shift \(\Delta_n\). For example with bounded shift a sufficient target on that pair, using the requested conservative entrance, would be
\[
    \limsup_n\left[\Delta_n+
       V_l\int_{z_0}^1(x_l(z)-x_s(z))\,\frac{dz}{z}\right]<1/46 .
\]
This last expression is a bookkeeping target by (1379), not itself progress. No estimate here makes the pure Wilson price cold. The proved gains are the scoped exclusions, a cancellation on two different covers, and the limited dense comparison. The next analytical issue is to center the unused hole products against their own partition before applying the prediction estimate, without bounding the whole likelihood by a second moment. The shift still needs information that can exclude an emergent photon.


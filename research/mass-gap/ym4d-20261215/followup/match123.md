# AC123. Thin adjoint collars are total for bounded Wilson readings

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, match123. Working proof on the supplied law. No independent verification, empirical running or framework input.

## 1. A local estimate

Use isotropic Wilson SU(2) in four dimensions with probability Haar and cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$. Use either an ordinary even periodic four-cube, or a Gibbs state in infinite volume, with the following input for every finite face set $J$:
$$
 E\exp[(\beta/12)\sum_{p\in J}h_p]\le e^{C_0|J|}.                 \tag{1}
$$
See [LR114i (2)](likelihood114i.md) for its stationary axial site and bond reflection hypotheses and [GM119 §1](matching119.md) for even tori with $\log(2+\beta)=O(s^4)$ at side $s$. A common $C_0$ suffices. No conditioning on the absence of negative faces.

Take a closed rectangular integer box $B$ of positive side lengths at most $n$. Thicken in all directions by $d\ge1$ to $B^+$, without wraps or identifications and with one further layer of room. The collar $L=B^+\setminus\operatorname{int}B$ includes both boundary surfaces. Use the cubical complexes, retaining cells contained in each closed region. Observe only
$$
 A=(\operatorname{Ad} U_e:e\subset L),\qquad QF=E(F\mid A)
$$
under the **actual** law. Let $X$ be the links of $B$ and $Y$ all links contained in the closed exterior of $B^+$. For $\beta$ sufficiently large depending on $C_0$, put
$$
 \eta=\min(1,C(1+n)^3e^{-c\beta d}).
$$
For the true joint distribution,
$$
 \left\|\mathcal L(A,X,Y)
  -\mathcal L(A)\mathcal L(X\mid A)\mathcal L(Y\mid A)\right\|_{\rm TV}
 \le \eta .                                                     \tag{2}
$$
TV denotes a supremum over events. In particular for arbitrary readings of the respective records,
$$
 |E[(F(X)-QF)G(Y)]|\le 2\min\{\eta\|F\|_\infty\|G\|_\infty,
             \sqrt\eta\|F\|_2\|G\|_\infty,
             \sqrt\eta\|F\|_\infty\|G\|_2\}.                     \tag{3}
$$
The conditional mean inherits gauge invariance for an invariant input, using a version averaged over the finite vertex gauge group product. Each local gauge change preserves the law. These are local orbit data on the true marginal. They carry no independent SO(3) plaquette prescription.

### Exchange proof

Given $A$ draw two independent copies $U,V$ of **everything else**, including both exteriors. Write $V_e=(-1)^{z_e}U_e$ on $L$, $z$ a one-cochain over $\mathbb F_2$. Mark faces where $Dz=1$ for cubical coboundary $D$. Two marked faces are neighbors when contained in a common elementary three-cube of $L$. Let $\mathcal E$ be the event that a marked component meets faces in both the inner and outer boundary.

Off $\mathcal E$, keep the marked components meeting the inner boundary, setting all other face entries to zero. The resulting cochain $w$ is closed since all marked faces of any one three-cube belong to the same component and $D^2=0$. It agrees with $Dz$ on the inner boundary and vanishes on the outer one. There is a one-cochain $b$ on **the whole collar** with
$$
 Db=w,\qquad b|_{\partial B}=z|_{\partial B},\qquad b|_{\partial B^+}=0 .
$$
Indeed the region between these nested boxes retracts radially from the common center onto the inner three-sphere. Thus its second cellular cohomology vanishes, giving a primitive. The differences from the prescribed values are closed on each boundary three-sphere and hence exact since the first cohomology vanishes there. Extend both vertex corrections to the entire collar and add their coboundary. Select one solution deterministically from $z$. No primitive on an irregular component is required.

Exchange the two open interiors (all links of $B$ except its boundary links), multiply both collar fields by $(-1)^b$, and keep both exteriors fixed. The inner boundary links exchange exactly and the outer ones are fixed. Consequently all interior face weights exchange, while any collar face either stays fixed or exchanges holonomies since $w=1$ only where $Dz=1$. All exterior weights stay fixed. Faces on common boundaries are counted once. Both $A$ and $z$ stay fixed, so this is an involution.

For the measure statement fix also the two exteriors, including the outer boundary links. By the Gibbs rule and disintegration, each remaining open interior has Haar reference and the unfixed collar links have counting reference on their two lifts, times the corresponding Wilson weights. This follows by disintegrating Haar over the double cover before normalizing. The two conditional denominators are fixed throughout the map. On each $z$ sector the reference is preserved by permutation. Thus the involution preserves the joint law on $\mathcal E^c$. In particular $(A,X(U),Y(U))$ there has the same restricted law as $(A,X(V),Y(U))$. The unrestricted latter law is precisely the conditional product in (2).

A crossing contains a simple marked path of $k\ge d$ faces, since successive face centers are at maximum-norm distance at most one. Its initial face has $O((1+n)^3)$ choices, and each further step at most 20. On a prescribed path $J$, each disagreement gives $h_p(U)+h_p(V)=2$. The copies need not be independent after forgetting $A$. Cauchy and (1) give
$$
 P(J\text{ marked})\le e^{-\beta k/12}
  \big(Ee^{(\beta/12)\sum_J h_p(U)}Ee^{(\beta/12)\sum_J h_p(V)}\big)^{1/2}
 \le e^{(C_0-\beta/12)k}.
$$
Summing gives $P(\mathcal E)\le\eta$. This proves (2). On the exceptional set estimate the two products separately, using Cauchy for a single second-norm input. This proves (3).

## 2. Consequences on one common calibration

If $B^+$ is strictly in positive time, the reflected tests of $F-QF$ lie in $Y$. For the reflected norm on the hypotheses of [MA63](match63.md), or the corresponding half-period form on the ordinary torus with disjoint reflected boxes,
$$
 \|[F]-[QF]\|^2\le 4\eta\|F\|_\infty^2 .                         \tag{4}
$$
Use (3) with $G=\theta(F-QF)$ including conjugation. The same $QF$ can replace $F$ against **every** bounded exterior test. Apply the operation to a whole word when its factors overlap.

Take inverse spacing $m\to\infty$, fixed bounded physical supports with positive time buffer and $\beta_m\to\infty$. A width $d=o(m)$ with $c\beta_m d-3\log(1+n)\to\infty$ suffices for bounded families. At $\beta_m\ge b\log m$, $b>0$, even a fixed sufficiently large number of layers works. For $\log^+\|F\|_\infty=o(\beta_m m)$ one can still choose $d=o(m)$ to make (4) vanish. The contraction $\|QF\|_2\le\|F\|_2$ preserves raw second-norm budgets.

On a common all-family refinement as in MA63 §4, **the bounded buffered completion equals the closed span generated by bounded gauge-invariant adjoint collar readings**. One may also include uniformly square-integrable families by clipping first. On a prescribed countable system include the corresponding conditional readings in the common extraction. The isometry to the adjoint span preserves the constant and all forward time pairings by (4) and contraction. Thus on MA63's ergodic and swap hypotheses the same simple vacuum is obtained. At the diagonal moving choice of [CQ111 (1),(5)](calibrate111.md) the ordinary torus two-delay difference is unchanged up to $o(1)$ on replacing its whole smoothed reading by $QF$, by (3) twice at each delay. For a countable raw continuous algebra, a further small box average of translates can be taken before sending the physical averaging width to zero, using reflected continuity on the matched space. This last assertion concerns reflected vectors, not raw convergence of the original readings. No comparison between a diagonal law and a volume-first law follows from (2) alone.

**Finite precision.** In the bounded case one can also retain finitely many bits. If $N$ is the number of collar links, an adjoint mesh of radius $r$ in the quotient chordal metric gives error at most $\|F\|_\infty(e^{C\beta Nr}-1)$ for a version of the conditional mean when $F$ uses only links disjoint from the collar. Indeed identify the two lifts of each link at two records by the closer sign, preserving counting measure. Each changed incident face exponent changes by at most $\beta$ times the sum of the link changes, giving $C\beta Nr$ including normalization. In infinite volume take a finite surrounding box and integrate all remaining links with the exterior law and the Gibbs normalizer for that exterior. Those reference factors are unchanged. Enlarge the inner box by a layer first to keep $F$ off its boundary. One may gauge-average the resulting approximation without increasing the error. At polynomial coupling and fixed sufficient $d$ this uses $O(m^3\log m)$ input bits before gauge averaging. No cost of evaluating the integral is asserted.

## 3. Limits, controls and sources

Both a visible massive and a visible massless process can pass (2) when $A$ already separates the records. A static sign hidden from $A$ in both records contributes TV $1/2$ for equal probabilities and $2p(1-p)$ at probability $p$. Thus an arbitrarily rare bit can meet a small TV budget while its normalized correlation stays one. Neither the two-raw-unit version of (3) nor agreement of raw products in overlapping boxes follows. Global twists never enter the collar proof. The surviving adjoint correlations, a matched interacting theory and the positive physical edge remain open.

* Malin Palö Forsström, [Lemma 8.1 using Lemma 5.2 and the proof of Theorem 1.1](https://arxiv.org/pdf/2104.03752#page=22), exchanges finite Abelian plaquette configurations in boxes with free boundary. Arka Adhikari and Sky Cao, [Definition 3.1, Lemma 3.2 and §5](https://arxiv.org/pdf/2202.10375#page=9), construct measure-preserving swaps on two independent finite-group configurations. Here the two fields share a continuous record. Only their relative lift on a collar is Abelian, and (1) supplies the path price on the two true marginals.
* Andrei Alexandru and Richard W. Haymaker, [§2, (1)–(4)](https://arxiv.org/pdf/hep-lat/0108004#page=2), describe the sign constraints with SO(3) representatives. The local primitive above treats the two boundary values explicitly. Compare [adjoint19](adjoint19.md), [NZ119](neutral119.md) and [MC113](match113.md) on modified measures, sector and phase comparisons. Main and open PR searches for “adjoint replica”, “conditional adjoint”, “Wilson cocycle”, “replica signs” and “disagreement percolation” revealed no matching collar estimate in the returned material.
* [Finite self-check](match123.py) tests the prescribed boundary primitive, the exchange of noncommuting link lifts, a forced crossing and the hidden-state controls. These are finite checks only.

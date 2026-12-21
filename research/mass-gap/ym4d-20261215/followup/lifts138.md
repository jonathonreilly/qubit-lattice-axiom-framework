# FD138. One projected period and a determinant with bounded second moment

21 December 2026 UTC. Working argument on [FR138 (1), (3)](finite138.md) with [G6](grid138.md) or [GR137 §§3–4](grid137.md). The sign needed on Wilson records is open. The expectation below needs $5/2$ independent record pairs on average. For fixed absolute precision the outer sample count has no factor from the heat or a rare record probability. Generating an independent field can still cost exponentially much.

## 1. The sign on each of four boxes

Choose the four sorted spatial triples with sides in $\{n,6n\}$ for G6, or $\{n,32n\}$ for GR137. Use common $\beta=\beta(m)\to\infty$ bounded above by a polynomial in $m$, a common period $M$ and the two finite strip records of FR138 §1, with $M/m\to A>0$, $n/m\to D<\infty$, $8\mid M$, $n$ even and $M\le n/32$. Use each box's own symbol law and volume $V$ in sites. The four-dimensional isotropic SU(2) Wilson law uses probability Haar, both spatial halves, all time-link integrations, gauge projection and the box's own Perron divisor. The eight flat signs are averaged on **each** arc before multiplication. With $J=P_0R^{M/2}$, $Z_0=\operatorname{Tr}P_0R^M$, the antipodal pair has law $F=J^2/Z_0$ with the square taken pointwise in Haar coordinates. Let $G$ be the projected joint symbol law. Form
$$
 B(x,y)=\sqrt{G(x,y)},\qquad C=B^*B,\qquad
 p=\|C\|,\qquad D_G=\det(I-5C/4).
$$
Here $B$ is the entrywise root, the product forming $C$ is matrix multiplication and $\operatorname{Tr}C=1$. A sufficient target is
$$
       \boxed{\limsup_{m\to\infty}\max_{\rm four\ boxes} D_G<0.}       \tag{1}
$$
Indeed $p$ is the maximum **squared** square-root affinity against a product probability. Absolute values of the singular vectors can only improve the pairing, and squaring either nonnegative unit vector gives a probability. Send both laws through FR138's same product of local completions. Affinity increases by conditional Cauchy. If the reconstructed law is within $\delta$ of $F$ in total variation, its root is within $\sqrt{2\delta}$ in second norm. Since $J$ is pointwise nonnegative with operator norm one,
$$
       \sqrt p\le Z_0^{-1/2}+\sqrt{2\delta}.                         \tag{2}
$$
For the complete rows $C=P_0R^M/Z_0$ and $p=1/Z_0$ exactly. For the finite records $\delta\le m^{-a}$ with constants chosen for any fixed $a>0$. No rare state was discarded in (2).

Write $c_i$ for the eigenvalues of $C$ including multiplicities. At most one exceeds $4/5$. Hence $D_G<0$ exactly for $p>4/5$, when
$$
  \tfrac34(5p/4-1)\le -D_G\le 5p/4-1 .
$$
The other factors have product at least $1-5(1-p)/4$. Thus (1) gives $Z_0-1<1/4$ eventually on all boxes. This optimizes the product in FR138 (2). Its $9/10$ test implies (1).

With sides $n,6n$, use [G6 (1)–(2)](grid138.md) and [NF138](match138.md) on their stated inputs. They give uniqueness among translation-invariant Gibbs laws at each passing cutoff and centered lower edge at least $5/(16A)$ on the strictly buffered common refinement with bounded raw norm. Here space goes first at fixed coupling, with NF138's time equal to its growing side, before physical refinement.

With sides $n,32n$, on GR137 and the [DB130](doubling130.md) phase, information and tail inputs, enlarge the boxes and take space first at each cutoff and period, then the indicated pressure and fixed-time refinement limits. The resulting physical lower edge on that centered Gram completion is at least $1/(8A)$, including after arbitrary prior waits. Both tests are on finite boxes before enlargement. No exchange with a sample limit, construction of an interacting theory or totality assertion enters.

## 2. No long cycle is needed

Take $k$ independent pairs $(X_i,Y_i)$ of law $G$, using a fresh full circle and observation coins for each. Here $X_i,Y_i$ denote the two records. For the positive symbol law put
$$
   W_{ij}=B(X_i,Y_j)/B(X_i,Y_i),\qquad A_k=E\det W.
$$
Set the empty determinant to one. Write $e_k$ for the elementary symmetric function of $c$. Then
$$
      A_k=k!e_k,\qquad E(\det W)^2=(k!)^2e_k\le k!.                  \tag{3}
$$
In the second moment the sampling weights cancel the squared row divisors. Summing the squared minor of $B$ over ordered lists of rows and columns gives $(k!)^2$ times the sum over unordered minors, since repetitions vanish. By Cauchy–Binet the latter sum is $e_k$. In the first moment one copy of the diagonal product remains. Antisymmetrize it in the columns to get another determinant divided by $k!$. Finally $k!e_k\le(\sum c_i)^k=1$. With zero entries the first identity still holds, but the second moment may be smaller because only the sampled support is integrated.

Draw $K$ independently with law $\operatorname{Pois}(5/2)$, then use that many pairs and output
$$
   U=e^{5/2}(-1/2)^K\det W,\qquad
   EU=D_G,\qquad EU^2\le\tfrac83e^{5/2}.                          \tag{4}
$$
The first series is $\sum_k(-5/4)^k e_k$, absolutely convergent. The second costs at most $e^{5/2}\sum_k(5/8)^k$. Thus the **absolute** precision for a fixed negative margin costs no growing number of replicas. The determinant counts distinct spectral directions with their actual multiplicities. Reusing one pair $k$ times forces the determinant to vanish for $k\ge2$ and would report the rank-one answer even for a slow binary level.

**A bounded three-pair alternative.** Set $S_2=\operatorname{Tr}C^2$. Using three independent pairs let $z_\sigma=\prod_i W_{i,\sigma(i)}$. Then
$$
 S_2=E\frac{2w}{1+w^2},\quad w=W_{12}W_{21},\qquad
 A_3=E\frac{(\det W)^2}{\sum_{\sigma\in S_3}z_\sigma^2}.
$$
Swapping the first two terminal labels changes density by $w^2$, inverts $w$ and leaves the bounded score fixed. Its expectation is $Ew=S_2$. Averaging the second score over all six terminal assignments replaces the sampling density by the mean of the six squared products of entries of $B$. The result is the integral of the squared minor divided by six, equal to $A_3$ by (3), as in [DP48 §1](det48.md). Its range is $[0,3]$ by Cauchy on each permutation parity. Both means use the same triple. A sufficient replacement for (1) is
$$
      \liminf_m\min_{\rm four\ boxes}
              (S_2+\tfrac5{13} A_3)>17/25 .                          \tag{5}
$$
For $p\le1/2$, use $A_3=1-3S_2+2\operatorname{Tr} C^3$, $\operatorname{Tr}C^3\le S_2/2$ and $S_2\le p$ to bound the score by $1/2$. For $p\ge1/2$ let $r$ be the remaining spectrum. Then
$$
 S_2=p^2+(1-p)^2-2e_2(r),\qquad
 A_3=6p e_2(r)+6 e_3(r)\le2(1+2p)e_2(r).
$$
This uses $3e_3(r)\le(1-p)e_2(r)$. Up to $p=4/5$ the coefficient of $e_2(r)$ in the upper is nonpositive, and the first two squares sum to at most $17/25$. Above that point the bound is continuous uniformly since $e_2(r)\le1/2$. Hence (5) supplies a fixed margin in (1). At $p=4/5$ spreading $1/5$ equally over a growing number of levels gives $S_2\to16/25$, $A_3\to13/125$. Thus $5/13$ is the largest permissible coefficient at this threshold using only nonnegative trace-one spectra. Diagonal positive-semidefinite square-root matrices approximate this example with strictly positive entries by adding a small positive all-ones matrix and renormalizing.

## 3. The actual symbol integrals, including a second randomization

For FR138 (3) one need not estimate a rare conditional probability by counting occurrences. Fix the two records. Set their disjoint strip trees to identity with the roots fixed, also rotating incident exterior links. The observations then concern **distinct** corner links. In each put $U=n_j V'$ for the specified quaternion node. Haar is preserved and $n_j\cdot U=\operatorname{Re} V'$. Draw those $V'$ independently with density $[(1+\operatorname{Re} V')/2]^b/d_b$ against probability Haar. For example $(1+\operatorname{Re} V')/2$ has beta law with parameters $b+3/2,3/2$ and the imaginary direction is uniform. Take the remaining non-tree links Haar and the two seam labels independently uniform. The action uses the seam transformations, equivalently central plaquette twists outside both strips. This tree change is legitimate on the full torus because the twists commute with vertex rotations. Tree values integrate out.

Let $I(x,y)$ be the expectation of $e^{-S}$ under that proposal, $S$ the entire Wilson action. Thus $G(x,y)$ equals $I(x,y)$ times separate products of the positive node weights for $x$ and $y$, divided by the common twisted partition. This proves strict positivity. Accept a proposal with probability $e^{-S}$. There are $6MV$ plaquettes, each cost in $[0,2\beta]$, so the mean number of trials is at most $e^{12\beta MV}$ **uniformly in both records**. The statement is in ideal sampling and arithmetic. Unconditional circles have the same bound by Haar proposal before reporting symbols.

For one ordered entry $i\ne j$ replace $W_{ij}$ by
$$
       L_{ij}=\sqrt{I(X_i,Y_j)/I(X_i,Y_i)} .
$$
This is one diagonal similarity of the matrix, so every complete permutation product and the determinant are unchanged. Rotate the nodes of $Y_i$ to those of $Y_j$ on constant-speed sphere geodesics over $t\in[0,1]$, keeping the variables $V'$ and their proposal law fixed. At antipodes choose a fixed convention. The intermediate centers need not be quadrature nodes. The rejection bound applies unchanged. With $N_Y$ the number of second-strip products, draw $t$ uniformly and an independent accepted field at this $t$. Then
$$
       H=-\tfrac12\partial_t S,\qquad E H=\log L_{ij},\qquad
       |H|\le B_*=3\pi\beta N_Y .                                    \tag{6}
$$
Each moving link has speed at most $\pi$ and six incident plaquettes. Differentiate the integral under this bound and integrate its log derivative. No inverse symbol likelihood occurs.

For **each ordered entry independently given all pairs**, take $P\sim\operatorname{Pois}(d)$ with $d=1+B_*+5B_*^2$, and fresh draws of (6) for all factors. Set
$$
   \widehat L_{ij}=\prod_{l=1}^{P}(1+H_l/d),\qquad
   \widehat L_{ii}=1 .
$$
The Poisson series gives conditional mean $L_{ij}$ and second moment $L_{ij}^2\exp(EH^2/d)\le(5/4)L_{ij}^2$. The determinant is conditionally unbiased by independence. For a second-moment bound expand it in the centered entry errors. The term for a partial bijection $\pi:I\to J'$ of size $r$ is, up to sign, the product of its errors times the complementary minor of $L$. In the square only matching partial bijections survive because each unmatched centered entry occurs just once. The contribution is bounded by
$$
  4^{-r} E\left[\prod_{i\in I}L_{i,\pi(i)}^2
           (\det L_{I^c,(J')^c})^2\right]\le 4^{-r}(k-r)! .
$$
Every monomial before squaring uses each row and column once, so replace $L$ by $W$ throughout the bracket. After canceling the sampling density the chosen edges sum to one on their own slots. The remaining independent reference slots give the squared-minor integral of (3) at size $k-r$. Counting $\binom{k}{r}^2r!$ partial bijections proves
$$
 E(\det\widehat L)^2\le k!(5/4)^k,\qquad
 E\widehat U=D_G,\qquad E\widehat U^2\le(32/7)e^{5/2},            \tag{7}
$$
using (4) with $\widehat L$ and the geometric ratio $25/32$. The expected number of accepted conditional fields is $d E[K(K-1)]=25d/4$ in addition to $5/2$ unconditioned circles. For absolute error $u$ with failure at most $v$, $\lceil(32/7)e^{5/2}/(u^2 v)\rceil$ independent trials suffice by Chebyshev on one box. This is a population identity and an exponential finite-cutoff algorithm. It gives no uniform relative guarantee near a zero of the determinant. Plugging noisy ratios into the bounded nonlinear scores in (5) is not covered by (7).

## 4. Spatial exponential cost and constant expected fields per ratio

Start with a second implementation of (7) for the polynomial channel FR138 (3). It uses [AL26 §3](alpoge26.md)'s type of cubature, with an additional continuous sampling step. Take
$$
 r+1=\left\lceil\max(2e^2\beta,\log(48MV))\right\rceil,\qquad
 q=6r+b,\qquad c=7/8 .
$$
In each face weight write $e^{-2\beta}e^u$, $u=\beta(1+\operatorname{Re}U_p)\in[0,2\beta]$ with any prescribed central sign included in $U_p$. Replace $e^u$ by its degree-$r$ Taylor sum. The omitted relative tail is at most $u^{r+1}/(r+1)!\le e^{-(r+1)}$. Thus the product $P$ of the replacement factors satisfies
$$
                  c e^{-S}\le P\le e^{-S}.                         \tag{8}
$$
Let $I_P$ be the integral of $P$ against §3's proposal, including both seam sums and all corner densities. For unconditioned circles omit the corner densities. With the trees removed, the full polynomial integrand against free Haar has degree at most $q$ separately in each link, by six-face incidence. Fixing any subset of links keeps this bound.

Use the exact positive Haar cubature of degree $q$ from FR138 §2. For an explicit choice take the two complex components $\sqrt z e^{i\phi},\sqrt{1-z}e^{i\psi}$ with $z$ uniform on $[0,1]$ and the phases uniform on the circle. Use $q+1$ equally spaced values of each phase. Surviving monomials are balanced in each component and polynomial in $z$ of degree at most $q$, so $q+1$ Gauss–Legendre nodes more than suffice. There are $O((1+q)^3)$ nodes per link. Sum over the two seam labels and integrate any remaining links by successive time slices. In each step retain the two adjacent spatial slices, sum the intervening temporal variables and use one trace to close the circle. Tree links and already fixed links occupy one slot each. The factors involve at most these neighboring times. Thus each integral, including any prefix, costs at most
$$
                 \operatorname{poly}(MV)[C(1+\beta+\log(MV))]^{O(V)}
                                                               \tag{9}
$$
in ideal arithmetic with the cubature available. No stationary eigenfunction is used.

Draw seam labels with their computed weights. Draw the links successively in the **continuous** proposal with density proportional to $P$ against the §3 reference. For each next link the normalized conditional density against Haar is a nonnegative degree-$q$ polynomial, obtained from two prefix integrals. Its supremum is at most the dimension $d_q=O((1+q)^3)$ of the polynomial space on the sphere. Indeed the orthogonal projection kernel has constant diagonal $d_q$ by rotations and its trace, hence absolute value at most $d_q$ by Cauchy. Apply this kernel to the density of integral one. Thus one-link Haar rejection takes at most $d_q$ proposals in mean, retaining (9) for a complete field. Multiplying by the acceptance coin $c e^{-S}/P$ now draws a true field with at most $1/c$ attempts in mean, by (8). This step would fail for the discrete cubature law itself.

The same coin has success probability $s=cI/I_P\in[c,1]$ at any ordered assignment, averaging over fresh proposal fields. Let $F_*$ count failures before first success in fresh proposal draws. For $a_j=\binom{2j}{j}/4^j$,
$$
 E a_{F_*}=\sqrt s,\qquad E[(2F_*+1)a_{F_*}]=1/\sqrt s .
$$
Use $\sum a_j z^j=(1-z)^{-1/2}$ and its derivative at $z=1-s$. The respective second moments divided by the squared means are at most $1/\sqrt s$ and $2-s$. Indeed $a_j\le1$ and $(2j+1)a_j^2\le1$ by the successive ratio. Multiply the root estimate at the numerator of $L_{ij}$ by the inverse-root estimate at its denominator, using independent streams, and multiply by the deterministic root ratio of their $I_P$ values. The second moment divided by the squared mean is at most
$$
                      (2-c)/\sqrt c <5/4 .
$$
This gives (7) unchanged, with at most $16/7$ continuous proposal fields on average per ordered off-diagonal entry. Recompute or reuse **deterministic** integrals freely. All random draws for different entries remain independent given the pairs. Bound (9) is still exponential in spatial volume. It concerns ideal operations, with no claim about finite precision, mixing or physical affordability.

**Smaller alphabet.** Equations (1)–(5), (7) and (9) also work with the [CN138 §1](critic138.md) channel on its FR138 inputs. For this version take $I$ to include the entire symbol probabilities against Haar, including their position-dependent denominators. Put $\epsilon=1/(144MV)$ and increase $\log(48MV)$ above to $\log(144MV)$. Shift the exponentials to $v_j=\exp[\gamma(n_j\cdot U-1)]$. By the packing and covering in CN138 the sum $Z=\sum_j v_j$ lies between absolute constants $c_0,C_0>0$. Use the same Taylor rule with $\gamma\le\beta$ to get $(1-\epsilon)v_j\le P_j\le v_j$, and set $Z'=\sum_jP_j$. Use the polynomial
$$
     (1-\epsilon)\frac{P_j}{C_0}
                  \sum_{i=0}^{l-1}(1-Z'/C_0)^i
$$
for the exact probability $v_j/Z$. Choose $l=O(\log(MV))$ so $(1-c_0/(2C_0))^l\le\epsilon$. The polynomial divided by the probability lies in $[(1-\epsilon)^3,1]$ by summing the geometric series. There are at most $4MV$ distinct observed links and $6MV$ faces. Thus the entire polynomial surrogate is between $1-18MV\epsilon=7/8$ and one times the exact integrand, including the observation factors. The link degree is $O((1+\beta+\log(MV))^2)$, leaving (9) unchanged after enlarging its absolute exponent. Use the same continuous rejection and failure counts with the full integrand. Dropping the denominator instead would change the law.

## 5. A converse with a short change of period

Put $\ell=2W-1$ for the number of steps in either observed strip and $q=M/2-\ell>0$. Write $Z(t)=\operatorname{Tr}P_0 R^t$ on the same spatial box, so $Z(M)=Z_0$. Let $\psi$ be the positive unit Perron function, invariant under each flat flip by simplicity. For either alphabet,
$$
 \frac{[1-\sqrt{(Z(M-2\ell)-Z(M))/2}]_+}{\sqrt{Z(M)}}
             \ \le\ \sqrt p\ \le\ \frac1{\sqrt{Z(M)}}+\sqrt{2\delta}.    \tag{10}
$$
Take as a trial product **two independent stationary raw strips** at this finite side, including their internal time links. Denote their initial and final spatial rows by $x_-,x_+$ and $y_-,y_+$. Put
$$
 k(u,v)=\frac{(P_0R^q)(u,v)}{\psi(u)\psi(v)},\qquad
 a=k(x_+,y_-),\qquad b=k(y_+,x_-).
$$
Against this trial the actual projected strips have density $ab/Z(M)$. Each stationary strip supplies the two Perron factors and an ordinary path of length $\ell$, and each missing gap supplies one projected kernel. In particular, under the trial $Ea=Eb=1$, $Ea^2=Eb^2=Z(2q)$ and $Eab=Z(M)$. Thus
$$
 E\sqrt{ab}=1-\tfrac12 E(\sqrt a-\sqrt b)^2
      \ge 1-\tfrac12 E|a-b|
      \ge 1-\sqrt{(Z(2q)-Z(M))/2}.
$$
Apply the two local observation channels to both laws. The product remains a product and affinity can only rise. This proves the lower side of (10) without a sampling premise.

At an earlier period $M_0$ with $d=M-M_0-2\ell\ge0$,
$$
 Z(M-2\ell)-Z(M)\le \frac{2\ell}{d+1}(Z(M_0)-1).
$$
Indeed $\lambda^d(1-\lambda^{2\ell})\le 2\ell/(d+1)$ on $[0,1]$ by summing the first $d+1$ geometric terms. Consequently bounded earlier heat gives $p=1/Z(M)+o(1)$ if $M-M_0=o(m)$ and $(M-M_0)/\ell\to\infty$. In particular a uniform **strict** heat margin below $5/4$ at $M_0$ implies (1) at such a later common multiple of eight when the aspect allows it. Use the largest strip width to choose the displacement across the four boxes. Neither the earlier heat nor the extra room at a saturated aspect follows from (10).

## 6. Controls and next estimate

* The spectrum $(81/100,19/200,19/200)$ passes (5) while $S_2<17/25$. For the diagonal root its affinity against its own product marginals is $\sum_i c_i^{3/2}<9/10$. Both separations persist under sufficiently small strictly positive perturbation. An independent record pair has $p=1$ and $D_G=-1/4$.
* On a two-state positive transfer with Perron unit vector proportional to $(n,1)$ and half-period eigenvalues $1,q$, the full row test gives $p=1/(1+q^2)$, independent of how small the second stationary mass becomes. A fixed mass $\mu>0$ gives $q\to e^{-\mu A/2}$, passing for $\mu A>\log4$. A collapsing mass or an exact zero energy fails. The latter can have zero entries, where only the inequality for the second moment survives. The retained massless parity pair of GR137 already contributes $e^{-4\pi M/n}>1/4$ or more. All these slow tests survive (2) as obstructions to a negative margin. An omitted shared fair bit can make $G$ independent and violates the requisite reconstruction bound.
* Averaging a shared sign can leave a charged square in the law. For the eight signs take the half-kernel $K_0\otimes\Pi+K_1\otimes(I-\Pi)$ with $\Pi$ uniform averaging, $K_0$ the two-state uniform projector and $K_1=\operatorname{diag}(3/8,0)$. A single shared flip gives the entrywise square average $(K_0^{\circ2}+7K_1^{\circ2})/64$ on each sign pair. Two separately averaged arcs give $K_0^{\circ2}/64$. Even the neutral coordinate marginals differ after normalization.
* [Exact controls](lifts138.py) sum all paired lists up to degree three for several finite matrices and contract two permutations with independent multiplicative errors. They also check one-link Haar and tilted moments, the correction series, (10) on two raw binary strips, and bias from a shared error on opposite entries. No Wilson numerical values are assigned.

**Next estimate.** On the four actual Wilson symbol laws bound the **joint** two- and three-pair expression in (5) from below. The favorable third-order term is lost by bounding only the swap. Keep (1) if that truncation loses the margin. The access cost in (7)–(9) does not prove either sign.

## 7. Source distinctions

[AL27 §1](alpoge27.md) expands a permanent-squared mixture, DP48 uses the normalized triple minor, [CP49](period49.md) prices longer cycles and [WT126](cycle126.md) compares each cycle after eliminating hidden fields. Here the signed sum over all degrees uses iid projected symbol pairs at a single physical period. Compare Daniel Cullina, Prateek Mittal and Negar Kiyavash, [Definition 1](https://arxiv.org/pdf/1805.03829#page=2), Folkmar Bornemann, [§3 (3.4)](https://arxiv.org/pdf/0804.2543#page=10), and Paul Fearnhead, Omiros Papaspiliopoulos and Gareth Roberts, [§4 (15)](https://arxiv.org/pdf/0710.4245#page=11) on the Poisson estimator attributed there to Beskos and coauthors. A targeted main-code and open-PR search for Fredholm with Wilson gave no additional input.

After [the earlier source reading](reading-alpoge.md), Levent Alpöge's [November outline with Claude](https://alpo.ge/remark.pdf), pp. 1, 3 n. 4, 4 items 8–10, 12, 14–16, proposes square-root length theta-lift chains to gain multiplicity, a character-independent Bessel period, divisibility and separate averaging costs. Its timeline is qualified. In the [November preservation copy][nov] see Main.lean 1–11 for the zeta and Dirichlet targets. Under Formalism/ThetaLiftIndependence, Statement.lean 232–276 gives a scalar chain implication under subspace preservation and a separate determinant implication requiring matching block dimensions. ThetaOrbitSums/ChainScalar.lean 10–29 proves the adjoint recursion and subspace membership. Following [CG137 §8](period137.md) one rung further, under Development/AbelianVarietyTheory/Proofs/TwistedOperators, FourierJacobiToBesselNonvanishingTower.lean 39–108 uses FockTot and PartFixed, decay, the linked vector and the imported Fourier–Jacobi-to-Bessel implication at 78–79. It updates one datum while preserving earlier ones to contradict vanishing. This reading does not independently supply those inputs. Our multiplicities come from distinct minors and the common permutation weights in (3), with no automorphic nonvanishing inference.

The December Alpöge–Anonymous–Claude [archive inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and Andrew Sutherland's [project-zeros record, ExtendedRiemannHypothesisProvedB](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern a distinct release with the Dedekind-zeta target there. In the [unofficial December mirror][dec], M56340.lean 17–30 takes five named hypotheses for its square-scale comparison. Following M24888.lean 155–167, M99927.lean 34–81 obtains the step expansion by monotone differences on a disjoint grid with a zero tail. M12591.lean 150–204 combines the approximants under a size constraint, retaining errors $30Ne_0+e_1$ and $N\epsilon_0+e_1$ and a separate weighted exceptional set. This motivates keeping the cost of the combination explicit. The independence in (7) is proved separately here. These are readings of selected source modules, without a reconstruction, original-archive byte comparison or Lean replay here. Neither an arithmetic theorem nor the separate OpenAI tensor work is a premise. Same-family exploration, independent verification open.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

# PR107. Two Wilson products using every rotation twice

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, exploratory argument. Independent verification open. Pure isotropic four-dimensional SU(2) Wilson law, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta\ge2$, finite spatial torus $n\ge8$ with infinite stationary time first. The physical transition $0\le P\le I$ divides the actual transfer by its Perron value and conjugates by the vacuum. No physical running, measurement or framework assumption enters.

## 1. Result and records

Use the transported parallel links of [PF106 §1](period106.md) at $m\ge20$ distinct longitudinal coordinates of row zero, in prescribed order. In each section use between two and $k$ links. The transverse frames use unselected links only. Call one transported link $M_i$. Aggregate the rest into a unit quaternion $C_i$ by any measurable function equivariant for simultaneous right multiplication. For example, normalize a sum with fixed real weights and use the first link on zero. The assignments and order are prescribed independently of the field. The frames use prescribed transverse paths. For the rule one may also use unselected row links and relative matrices among the links being aggregated, excluding $M_i$. Write
$$
 B_i=M_i C_i^{-1},\qquad
 R_i=\frac{C_i+sM_i}{|C_i+sM_i|},\qquad
 D_iR_i=\frac{sC_i+M_i}{|sC_i+M_i|},\qquad
 D_i=(s+B_i)(1+sB_i)^{-1}.
$$
Take a fixed $0<s<1$, e.g. $s=1/2$. Products are ordered in the same direction,
$$
                 Y=\left(\prod_i R_i,\ \prod_i D_i R_i\right).
$$
Both products use **all** the same rotations. In a winding example choose $m=n$, common consistent frames, and for $k=2$ use the same two parallel lines with the two different weights. The reading $\operatorname{Tr}(Y_1Y_2^{-1})$ is gauge invariant and even under a simultaneous center flip. It has zero mean on product Haar.

The retained row data $S_0$ consist of all unselected row links and all relative matrices within each aggregate, formed against its first member. The larger row data $S_1$ also contain **all** $B_i$, equivalently all $D_i$. This recovers every within-section relative matrix. Write $Z_0$ for $S_0$ plus both adjacent rows and temporal rails, $Z$ for $Z_0$ plus all $D_i$. Use $K=\beta k$. With constants depending only on $s$, put
$$
               \Delta=C K^{19/2}\exp(-c m/K).
$$
For $q_Z$ the conditional pair density relative to product probability Haar $\nu$,
$$
 E[\|q_Z-1\|_\infty\mid Z_0]\le\Delta.                         \tag{1}
$$
Consequently any square-integrable $f=f(S_1,Y)$ Haar centered for each retained record satisfies
$$
       \boxed{\quad \|P f\|_2\le\sqrt{2\Delta}\,\|f\|_2 .\quad}                \tag{2}
$$
The centering means $f$ is $\nu$-integrable with $\int f(S_1,y)d\nu(y)=0$ for almost every $S_1$. There is no lower bound on stationary support mass. Unlike separate estimates on the two products, (2) controls arbitrary readings of their relative product, with all microscopic relative matrices retained. No arbitrary adaptive change of the weights using the special $M_i$ is allowed.

## 2. A common relative matrix in two replicas

Condition throughout on $Z_0$. No plaquette touches two selected sections at distinct longitudinal coordinates. The remaining sections are independent under their actual local Wilson weights since the neighboring rows fix the Perron factors. Before weighting, within each section the remaining coordinates $C,M$ have product Haar. Indeed, given the aggregate's relative matrices, the aggregate is a fixed left translate of its first member. Passing to $(D,R)$ amounts to replacing $M$ by $B=MC^{-1}$, translating $C$ on the left by $(1+sB)/|1+sB|$, and changing $B$ to $D$. The latter change is a smooth diffeomorphism of the unit three-sphere with inverse $(D-s)(1-sD)^{-1}$. Its Jacobian, inverse Jacobian and required derivatives are bounded for fixed $s$.

Write $p(D,R)$ for the normalized one-section density on these coordinates, $p_0(D)=\int p(D,R)dR$. In the unit sphere metric,
$$
   I_D(p)+I_R(p)\le CK,\qquad
   \sup_R p(R\mid D)\le C K^{3/2},\qquad
   E|\operatorname{Im}D|^{-1}\le C\sqrt\beta.                     \tag{3}
$$
Here $I$ integrates the squared score against the indicated joint law. Each of at most $6k$ face terms has first and second derivatives bounded by $C\beta$ in these coordinates, since all selected links are bounded smooth functions of $D,R$ for fixed shapes. The log Jacobian adds bounded derivatives. Integration of minus the log Laplacian gives the Fisher bounds. In $R$ a ball of radius $K^{-1/2}$ about a maximum has log density within a constant of the maximum by the Hessian bound. Its Haar volume is at least $c K^{-3/2}$, giving the second estimate. For the third, condition further on $C$, **before** fixing $D$. Only six faces involve $M$, so the same maximum argument bounds its density by $C\beta^{3/2}$. The bounded Jacobian and ball volume at the two central points give $\Pr\{|\operatorname{Im}D|<t\}\le C\beta^{3/2}t^3$ for $0<t\le1/2$. Integrate the inverse tail, splitting at a constant times $\sqrt\beta$.

Use the irreducible unitary representation $W=V_d\boxtimes V_e$ of the pair group with dimensions $d,e\ge1$, $(d,e)\ne(1,1)$. Put
$$
 T_D=E[W(R,DR)\mid D],\qquad A=E[T_D\otimes\overline{T_D}].
$$
The key uniform estimate is
$$
                           \|A\|\le 1-c/K.                       \tag{4}
$$
To see the price of replication, draw $R,R'$ independently conditional on a **single** $D$. The density of this triple is
$$
             p(D,R)p(D,R')/p_0(D).
$$
Each rotation score has its old Fisher cost. The $D$ score is the sum of the two individual $D$ scores minus their conditional mean (one copy of $\nabla\log p_0$). Thus its squared cost is the mean square of the conditional mean plus twice the expected conditional variance, at most $2 I_D(p)$. One cannot draw $D$ a second time or omit the normalizing denominator.

In these variables $A=E U$ with $U=W(R,DR)\otimes\overline{W(R',DR')}$. For right multiplication of $R$ and $R'$ independently, $U$ is multiplied on the right by the corresponding diagonal group actions. For left multiplication of $D$ by $h$, $U$ is multiplied on the left by the action $(1,h,1,h)$ in the four factors. Let $J$ project onto the joint input invariants for the first two actions and $Q$ onto the output invariants for the third. For unit $v,w$,
$$
 \|(1-J)A^*w\|^2\le CK(1-\|A^*w\|^2),\qquad
 \|(1-Q)Av\|^2\le CK(1-\|Av\|^2).                              \tag{5}
$$
For example, differentiate $U v$ along the three left translations of $D$. Integration by parts identifies each generator on $Av$ with minus the expectation of $(Uv-Av)$ times the corresponding score. Sum Cauchy's inequalities and use (3) and the replica costs. The sum of negative generator squares is at least three off the invariant space, by the SU(2) eigenvalues $r^2-1$ for dimension $r$ (PF106 §1). Apply the same argument to $U^*w$ and both independent right actions for the other estimate.

If $d\ne e$, $J=0$. If $d=e\ge2$, $J$ has rank one with unit vector $\omega\otimes\bar\omega$, $\omega$ the unit diagonal singlet in $V_d\otimes V_d$. This follows from SU(2) self-duality and Schur's lemma. The reduced density on either factor of $\omega$ is $I/d$ since it commutes with the irreducible action. Hence the reduced density on factors two and four of $U(\omega\otimes\bar\omega)$ is $I/d^2$ for **every** triple. On those two factors $Q$ is rank one. Thus $\|QUJ\|=1/d$ and $\|QAJ\|\le1/2$. Take leading left and right singular vectors of $A$ with singular value $\sigma$. By (5),
$$
           \sigma\le 1/2+2\sqrt{CK(1-\sigma^2)}
$$
for $\sigma>0$, by bounding $(1-Q)Av$ and $\sigma(1-J)v$ separately. This implies (4), also when $J=0$. A single pair of identical products would have no $D$ variation, invalidating the output estimate.

## 3. Summing all representations

First use five consecutive factors, with their $D_i$ fixed. Temporarily replace the five $R_i$ by independent Haar. The partial products $H_j=R_1\cdots R_j$ are independent Haar by the triangular substitution. The second product times the inverse of the first is
$$
          D_1\prod_{i=2}^5 H_{i-1}D_iH_{i-1}^{-1},
$$
independent of $H_5$. The central law of each conjugate has dimension-$r$ Fourier scalar $\chi_r(D_i)/r$ by Schur. For eigenangle $\theta$ the symmetric-power weights sum to $\sin(r\theta)/\sin\theta$. Thus Fourier inversion bounds the pair density by
$$
                 \sum_{r\ge1} r^{-2}\prod_{i=2}^5|\operatorname{Im} D_i|^{-1}
$$
whenever the four matrices are noncentral, as holds almost surely. Restoring the five actual conditional rotation densities costs at most $C K^{15/2}$ by (3). The squared $L^2(\nu)$ norm of a probability density is at most its supremum. Independence of sections given $Z_0$ and (3) now give
$$
             E[\|q_{\rm five}\|_2^2\mid Z_0]\le C K^{15/2}\beta^2
                                                \le C K^{19/2}.    \tag{6}
$$

In a block of $b\ge10$ consecutive factors reserve five at each end. For fixed end data let $L_W,H_W$ denote the two end Fourier matrices and $N_W$ the middle matrix. At fixed $D_i$ all these transform matrices multiply in order. With $\|\cdot\|_F$ denoting the Hilbert-Schmidt norm, averaging over the middle $D_i$,
$$
 E_{\rm mid}\|L_W N_W H_W\|_F^2
 \le e^{-c(b-10)/K}\|L_W\|_F\|H_W\|_F.                     \tag{7}
$$
Indeed pair $L_W^*L_W$ with the image of $H_WH_W^*$ under $X\mapsto E_{\rm mid}N_W X N_W^*$. On Hilbert-Schmidt space the map is the ordered product of the independent section matrices (4) under vectorization. Each end Fourier matrix is an average of unitaries. Its singular values are at most one, giving $\|L_W^*L_W\|_F\le\|L_W\|_F$ and likewise for the other end. Sum (7) with weights $de$ over nontrivial representations. Apply weighted Cauchy, Plancherel on both sums, then Cauchy over the end blocks and (6). This gives
$$
                 E[\|q_{\rm block}-1\|_2^2\mid Z_0]
                       \le C K^{19/2}e^{-c b/K}.                    \tag{8}
$$
The end densities are square integrable almost surely, so convolution with the remaining probability laws and Plancherel are valid. Split into two nearly equal blocks. The full density minus one is the convolution of the two centered densities. Its supremum is at most the product of their second norms. Conditional Cauchy and (8) give (1), with changed constants.

## 4. The actual physical norm

For $d_Z=\|q_Z-1\|_\infty$, Haar centering gives
$$
            |E[f\mid Z]|^2\le 2 d_Z E[|f|^2\mid Z].
$$
Use conditional Jensen for $d_Z\ge1/2$. Otherwise subtract the Haar integral and use $q_Z\ge1/2$. Conditioning this **first-moment** bound after taking square roots on $X_1$ and applying Cauchy gives
$$
 |E[f\mid X_1]|^2\le 2 E[d_Z\mid X_1] E[|f|^2\mid X_1]
                   \le2\Delta E[|f|^2\mid X_1].
$$
Reversibility gives (2). Bounding an unweighted error and then multiplying by the squared signal at the same exterior would be invalid.

For $f$ as in (2) with $\epsilon=\sqrt{2\Delta}<1$, also $|\pi f|\le\epsilon\|f\|$. Hence for $0<u\le1$,
$$
  \|1_{[u,1]}(P)(f-\pi f)\|
        \le \frac{\epsilon}{u\sqrt{1-\epsilon^2}}\|f-\pi f\|.        \tag{9}
$$
This applies to a single pair and to $J$ pairs on disjoint section links with no face between groups. Use one joint $S_0$ containing only the row links outside the union of selected sets and the internal relative matrices of each aggregate. The rules, transports and any shared skipped factors use only jointly permitted data. Add all $D_i$ to obtain the joint $S_1$, and center jointly under product Haar. Conditional on the combined $Z_0$ the groups are independent, so in (1)–(2) replace $\Delta$ by $\prod_{j=1}^J(1+\Delta_j)-1$ using the product density. The number of genuine pairs costs explicitly. One may append a common right factor to both rotations in each section, fixed from the unselected links. This only translates $R_i$, permitting shared skipped portions of a winding path. Reordering or correcting the two paths after observing $D_i$ is excluded, since inserting $D_i^{-1}$ before the second factor would remove the entire effect.

## 5. Prediction with actual centering

For row data $S$ let $H_S$ be the projection $E[\,\cdot\mid S,Y]-E[\,\cdot\mid S]$. For one pair the following two choices work, with constants allowed to change.
$$
 \begin{array}{lll}
 S\subseteq S_0 &\quad b_S=C K^{19/2}e^{-c m/K},\\[2pt]
 S=S_1          &\quad b_S=C K^{19/2}e^{-c m/(\beta K)} .
 \end{array}
 \qquad
       \|P f\|\le b_S\|f\|\quad (f\in\operatorname{ran} H_S).         \tag{10}
$$
Thus for every physical vector $F$ in the band $[u,1]$ of $P$, $u>0$,
$$
                     \|H_S F\|\le (b_S/u)\|F\|                    \tag{11}
$$
by duality and the spectral theorem. These estimates require centering under the **actual** law given $S$. Haar centering in (2) does not give (10) by itself.

For the first line the pair density given $Z_0$, and therefore that given $S$, is within $\Delta$ of one uniformly by (1). When $\Delta\le1/2$, subtract the density given $S$ from that given $Z_0$ in the conditional integral of $f$. The difference is bounded by $2\Delta$, so conditional Cauchy gives $|E[f\mid Z_0]|^2\le 8\Delta^2 E[|f|^2\mid S]$. Integrate and use $X_1\subset Z_0$. For larger $\Delta$ use contraction.

For the second line we need an event **visible in the retained data**. Work first at fixed $Z$ with an individual $W$ as in §2. Let $J_1$ project on the diagonal invariants of $W$. For unit $x$ and a single matrix $T_{D_i}$,
$$
 1-\|T_{D_i}x\|^2\ge(c/K)\|(1-J_1)x\|^2 .
$$
Indeed apply the input argument of (5) to the single conditional rotation, whose conditional Fisher bound is uniform by the log Hessian proof of (3). On $J_1$ the norm is preserved and the image of its orthogonal complement is orthogonal to that image, since $T_D=W(1,D)E[W(R,R)\mid D]$. Restricted to the complement every singular value has squared loss at least $c/K$.

For consecutive matrices $T,T'$ with later correction $D'$, this implies
$$
       1-\|TT'x\|^2\ge (c/K)|\operatorname{Im}D'|^2 .              \tag{12}
$$
When $J_1=0$ this follows at once. Otherwise the left side controls $c/K$ times the sum of $\|(1-J_1)x\|^2$ and $\|(1-J_1)T'x\|^2$. The singlet overlap of $T'\omega$ is $\chi_d(D')/d$ by the reduced density. Pair adjacent symmetric-power weights. Each pair has sum of magnitude $2|\cos\theta|$ at eigenangle $\theta$, and at most one weight remains. Hence $1-|\chi_d(D')|^2/d^2\ge c\sin^2\theta$. Writing $x=\alpha\omega+z$ gives $\|(1-J_1)T'x\|+\|z\|\ge c|\alpha|\,|\sin\theta|$, proving (12).

Call an index usable if $|\operatorname{Im}D_i|\ge c_0/\sqrt\beta$. Choose $c_0$ small enough that the failure probability given $Z_0$ is at most $1/100$, by (3)'s proof. Divide the string into two halves, then each half into three nearly equal consecutive parts. In each outside part require a consecutive run of five usable indices. In each middle part pair successive indices, disregarding a leftover, and require at least half the later indices usable. These conditions define $G\in S_1$. By independence, testing disjoint five-runs and the elementary binomial bound $2^r100^{-r/2}$ for $r$ pairs,
$$
                  \Pr(G^c\mid Z_0)\le C e^{-cm}.
$$
Increase $C$ for small lengths. On $G$ each outer part contains smoothing as in (6), now deterministically bounded by $C K^{19/2}$ for its squared second norm. Extra factors are probability convolutions. Each middle Fourier matrix has norm at most $C e^{-c m/(\beta K)}$ by (12). Plancherel on one smoothed end per half, contraction on the other, and convolution of the two centered half densities give $d_Z\le C K^{19/2} e^{-c m/(\beta K)}$ on $G$. Since $G\in S_1$ this bound holds for the density deviation given $S_1$ there as well. Subtract conditional densities on $G$ as in the first line. On $G^c$ use
$$
 \|E[f1_{G^c}\mid X_1]\|_2^2\le \|\Pr(G^c\mid X_1)\|_\infty\|f\|_2^2 .
$$
This proves (10). The same second line works for a subrecord of $S_1$ containing the event $G$. We do not assert it for an arbitrary partial record mixing special and exterior data.

## 6. Changing placements and posterior flags

One may include in $S_0,Z_0$ **all** flags of a placement in [AF106 (1)](anchor106.md), with the actual anchor used for the trial and then omitted from that flag record. Select longitudinal coordinates at cyclic distance at least three, so no closed cube of this color meets two sections. The conditional law then includes the actual likelihood factors $l$ and $1-l$. Each selected link touches at most one such cube. Independence between sections given $Z_0$ still holds. For the multiple-pair assertion require also no shared likelihood across groups.

Here are details checking (3) in this case. Along a unit geodesic of $D$ or $R$, or of $M$ at fixed $C$, the variable raw links have bounded first and second derivatives. For the sum $V$ in AF106 (2) this gives $|V''|\le C\beta$ and $|V'|^2\le C\beta V$. Indeed the squared chord costs have the corresponding bounds termwise, and (2) of that note controls the subtracted term by the retained costs. The integrated likelihood has $-(\log l)''=E_V V''-\operatorname{Var}_V V'\le C\beta$. Also $|l''|+|l'|^2\le C\beta$ by absorbing $(1+V)e^{-V}$ into $C e^{-V/2}$ and using AF106's five tree integrals with halved exponent and the unchanged denominator. Thus $-(\log(1-l))''\le C\beta$ by $l\le1/2$. Only this upper bound on the negative log Hessian is needed, both for Fisher and for the ball lower bound at a density maximum. In the anti-concentration argument vary $M$ alone so only its own cube is charged.

For a reading using flags, the left sides of (2) and (10) mean $\|E[f\mid X_1]\|$ on the enlarged experiment. This equals $\|P f\|$ for a row reading. For any row $F$, including in the flagged case, duality in (10) gives
$$
            \|H_S F\|\le b_S\|F\|+\sqrt{\|F\|^2-\|PF\|^2}.         \tag{13}
$$
Subtract $PF(X_1)$ from $F(X_0)$ and use the exact projection error. This proves the estimate also on rare events by the usual stationary second-moment argument. Explicitly, let $I$ have success probability $p>0$, and suppose $\|F\|^2\le p$, $\langle F,(1-P)F\rangle\le p\phi/N$ as in [PS105 (4)](period105.md). At $T$ prescribed stationary placements, with fresh posteriors and the same $F$, for any $v>0$,
$$
   \Pr\{\max_{h\le T}|(H_{S_h}F)_h|>v\mid I=1\}
      \le v^{-2}\left(2\sum_{h\le T} b_{S_h}^2+4T\phi/N\right).
$$
Only stationary marginals before selection enter. At $T=O(N)$, $\phi\to0$, sufficient uniform lengths are $m/(K\log(2KT))\to\infty$ for the first line and $m/(\beta K\log(2KT))\to\infty$ for the second. These bounds concern which measurements predict a given signal. They do not assert that the scan itself mixes.

## 7. Costs, controls and remaining question

For one exact conditional replication, sample a section from its original law, retain $D_i$ and draw one additional rotation from the true conditional law at that $D_i$. Across $m$ sections this costs $m$ extra rotations. A crude conditional sampler uses probability Haar proposals for the second rotation with expected cost at most $e^{12\beta k}$ per section without flags, since the changed faces have total cost at most $12\beta k$. For flags, Taylor's lower bound at a maximum in (3) gives expected cost at most $CK^{3/2}$ with Haar proposals **if** an exact maximum of the full unnormalized rotation density and exact likelihood integrals are available. This does not supply those oracles or an efficient stationary path sampler. With $h$ draws conditional on the same $D$, the relative score has one conditional-mean cost plus $h$ conditional variances. Reusing a draw invalidates this accounting. Independent selected experiments cost $1/p$ initial trials each in expectation. For a positive conditional failure probability $v$ and an evaluable test, $\lceil 1/(v\eta\xi^2)\rceil$ independent selected trials suffice by variance for relative error $\xi$ at failure level $\eta$. Shared exteriors across trials estimate a different quantity.

With $a\downarrow0$, $an\to\infty$, $aj\to D_0>0$, take $u=e^{-aH}$ for a fixed finite $H$. Use (9) or (11) when their length errors vanish. The band estimate is uniform after every wait followed by normalization inside that band. It does **not** bound the normalized survivor from an arbitrary test. A squared overlap $j^{-4}$ at energy $1/j$ can dominate a unit-order component at energy one after physical time $20\log j$. Even a perfect loss on the complement of the relative data leaves the relative data themselves. In a control with an independent bit retained and fresh Haar factors, every pair gain vanishes for both $P_*=\Pi+e^{-aE}(1-\Pi)$ at fixed $E>0$ and at $E\downarrow0$, where $\Pi$ refreshes the bit. Their physical returns tend to $e^{-D_0 E}$ and one respectively. The massless free Bose control in [GA30.5](activation30.md#limits-and-discrimination) has $\log Z\gtrsim (L/\log L)^3$ at period $C_*\log L$ by counting nonzero momenta below inverse period. For a free field with mass $\mu>0$, the same log heat with the vacuum energy subtracted is at most $C e^{-\mu C_*\log L/2}(1+L/\log L)^3$ for large $L$, using $\sqrt{\mu^2+|p|^2}\ge(\mu+|p|)/2$ and summing the exponential in each lattice coordinate. This passes GA30.5 for sufficiently large $C_*$. A single hidden line tending to zero can still cost at most $\log 2$. Neither heat nor a uniform loss on all relative predictors follows from (1).

A further test is to charge a decoder of the $D_i$ themselves under a different spatial placement, retaining the physical loss when passing between records. Distinguish measurements built from ordered products from those reconstructing all intermediate rotations. The counterexample $(Y,XY)$ of PF106 §6 remains valid without a dispersed relative correction. Vacuum uniqueness, matching and the physical lower edge stay open.

## 8. Source trail

Reused [the separate Alpöge reading](reading-alpoge.md) and [PF106 §7](period106.md). Targeted searches of default-branch code and open PRs for Wilson replica singlets, diagonal singlets, orbital measures and conditional holonomies, and a public search on SU(2) conjugacy convolutions, did not supply this conditional Wilson estimate. §3 derives the needed special case directly. No priority claim.

* Levent Alpöge with Claude, [original outline](https://alpo.ge/remark.pdf#page=4), pp. 1, 3 n. 4 and 4 items 8–10, 12, 14–16. The proposed multiplicity from iterating definite unitary theta lifts to order $\sqrt X$ requires control of level, norms and divisibility. A common Bessel period through seesaw and further averaging over characters are separate steps. In the [November mirror][nov], Formalism/SharpRestriction/GrowthBounds/MultisetValuation/YEPEComm.lean 127–185 splits a duplicate-free list, commutes the complement onto the integral input and charges a negative prime-power correction on the selected terms, using the intertwining and local lower bounds. Under Development/AbelianVarietyTheory/Proofs, DecoratedLatticeProofs/IteratedThetaUnfoldingOfDoubleStepLastTwoSteps.lean 15–43 moves a translate to the test and inducts using double-step and last-step laws. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 requires tower existence, bottom and both rung laws with even length at least two. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 uses module, rapid decay, local finiteness, period and family hypotheses. It uses the same coefficient list across the index sum and vanishing at every translate, keeping the $c_I c_I$ and $c_V c_K c_K$ costs distinct.
* Separately, Alpöge, Anonymous and Claude, [December source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [December mirror][dec], M40988.lean 12–16 integrates the fourth-power profile. M29208 18–39 constrains nonnegative shares to total at most one, one outside a finite prime set, and gives displaced and full comparisons. M56340 18–35 uses five arithmetic inputs and a parameter package for the $C\ell^{2c+8}/m$ price. M62381 21–49 adds scale data and takes $m=\lceil\sqrt x\rceil$ with $\delta<1/2$ to absorb logarithms. M98999 12–109 uses $0<\delta\le1/2$, nonnegativity and separate $12\log(4)X/Z$ and $12\log(4)(X-x')/x'$ charges before M13249 24–37 combines implications.
* These locations were reread at the linked revisions. No archive byte comparison or Lean replay. The concrete use here is a single shared relative variable for the two copies, a comparison averaged before changing Fourier index, and separate costs for multiplicity, summation and exceptional records. No arithmetic implication is assumed. [Finite checks](period107x.py) test the change of variables, two projections on the quaternion subgroup, the conditional score identity, middle multiplication and adverse controls. They provide no evidence of a positive physical rate.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

[Finite checks](period107x.py) and [recorded output](PERIOD107X.txt). These test identities and controls only.

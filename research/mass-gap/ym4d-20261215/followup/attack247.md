# CP247. Three corrected periods for the full Wilson bridge

28 December 2026 UTC. Working argument on the ordinary isotropic four-dimensional SU(2) Wilson cylinder. Use probability Haar, cost $\beta h_p=\beta(1-\operatorname{Tr} U_p/2)$ once per face, even spatial side $s$, infinite time first. The transfer $T$ has both spatial half weights and integrated time links. Write $P$ for the stationary Markov conjugate using its actual Perron root $\lambda$ and positive Haar unit Perron vector $v$. Thus a path of $d$ bonds uses the two end factors $v$ and divisor $\lambda^d$. Use the original time links on the path. The quantitative input for the arbitrary-pin version is [PX114i (1)](pins114i.md) on fixed boxes, as used in [BR208 §2](bridge208.md). The stationary variant (8)–(9) uses ST227 (2) instead. No empirical input or independent verification.

## 1. Objective and bounds

The spatial flat signs act modulo vertex signs by $H=(\mathbb F_2)^3$. Apply each flat sign to all spatial rows and leave time links unchanged. These symmetries commute with $T$ and fix $v$ by simplicity. On the spatial gauge invariants of the Perron-normalized $P$ on $L^2(v^2\,dU)$ let $r_0$ be the centered neutral transfer norm, $r_\chi$ the norm on each nontrivial real character $\chi$ of $H$. These are the top eigenvalues there by compactness and nonnegativity of the transfer. The charged subspaces are nonempty by winding traces and their products. Take sufficiently large $\beta,k$, $k$ integer, $s\ge64k$ and
$$
 d=16k+2b_0,\qquad \epsilon=C s^3 k e^{-c\beta k}<1/4
$$
with $b_0$ a sufficiently large fixed integer. All unspecified constants are absolute. A short band $D$ runs from $b_0$ to $b_0+16k$ in a bridge $[0,d]$. Record all adjoint links $A$ in $D$, three corrected periods $B\in H$ and an acceptance bit $G$. Call this record $Z$. Put $B=0$ on failure.

* Given **any** end rows the failure probability is at most $\epsilon$. On the stationary path, for any two real endpoint units $f(X_0),h(X_d)$,
$$
 \left| E[f(X_0)h(X_d)]-
 E[G E(f(X_0)\mid Z)E(h(X_d)\mid Z)]\right|\le C\epsilon .       \tag{1}
$$
In particular for every real invariant unit, centered or otherwise,
$$
 \|f(X_0)-G E(f(X_0)\mid Z)\|_2^2
 \le 2\langle f,(I-P^d) f\rangle+C\epsilon .                       \tag{2}
$$
The same record works for arbitrarily rare units and for all charges, without the neutral average of BR208. In a character space the predictor on acceptance is $\chi(B)$ times a function of $A$ alone.
* For integer $m>2d$ and $q_i=r_i^m$, define $D_0,D_m$ by translating $D$ by $0,m$. There is a deterministic $K$ in $H$ computed from **only adjoints** throughout the interval between and including those bands. Write $A_0,A_m$ for the short adjoint records. For a nontrivial character take
$$
 D_\chi=\inf_{a}\Pr\{\chi(K)\ne a(A_0)a(A_m)\},\qquad
 \eta=C s^3(m+d)e^{-c\beta k}.
$$
Here $a$ ranges over measurable signs with the same convention at both ends. The probability uses the ordinary stationary Wilson adjoint marginal. There is no postselection, sign observation or rare-event denominator in this optimization. Then
$$
 \boxed{\quad
 (1-r_\chi^{m-d})/2-\eta\ \le\ D_\chi\ \le\
 C\left(\frac{1-q_\chi}{1-q_0}+\eta\right) .\quad}                  \tag{3}
$$
Consequently if $\eta\to0$, a uniform strict loss on the full centered space at $m$ is equivalent to the neutral loss and a uniform positive lower for all seven $D_\chi$. This includes sequences $\beta\asymp\log m$, $s/m\to\infty$, $\log s=o(\beta m)$ by choosing $k$ a sufficiently large fixed minimum or $\lceil C'\log(sm)/\beta\rceil$, whichever is larger. Polynomial sides permit constant $k$. The order $s\to\infty$ at a fixed $m$ is not covered by this choice. The full norm upper, if obtained, applies unchanged to every normalized state after every wait.

## 2. Local corrections and a pinned tail

Use bands of spatial tori times a closed integer interval. Join faces in a common three-cube of the band. Call a lift good if every connected set $T'$ of at least $k$ faces has
$$
 H_{T'}(U)=\sum_{p\in T'}h_p(U)\le |T'|/16 .
$$
For a band of length $n\ge16k$ padded by $b_0$ rows at both ends the probability of failing goodness under any two pins outside the padding is at most
$$
 C s^3(n+1)e^{-c\beta k}.                                          \tag{4}
$$
Here are the input details. As in [MD230 (2)](middle230.md), for one fixed connected set of size $l$ use a grid of boxes of sides between $J$ and $2J$ with fixed large $J$. A tree walk of length at most $2l$ cut in pieces of length $J$ meets at most $C l/J$ boxes for $l\ge k\gg J$. Assign faces by initial vertices. Pad each box to concentric cubes of radii $3J,6J$. Use boundedly many colors so the large cubes of each color are separated. Fix $b_0\ge 20J+20$. At identity pins the log moment at $\beta/12$ of the sum of assigned costs $h_p$ in a box is at most $C_J\log(2+\beta)$ by the Haar cap of radius $\beta^{-1/2}$ in the denominator and the upper one on the tilted integrand. Taking the second event to be the whole space in PX114i (1) adds at most $C\beta+C_J\beta^{17/80}(\log\beta)^{3/4}$ for arbitrary pins, with $C$ independent of $J$. Condition off disjoint large cubes of one color and multiply the moments there. With $J_0$ colors a failure puts cost at least $l/(16J_0)$ in one color. First choose $J$, then $\beta$ large, absorbing these log prices in the negative exponential. Count by a root and a tree walk in bounded degree, and sum over $l\ge k$. This proves (4). No periodic moment bound was applied after fixing pins.

Fix a Borel section for each adjoint link. Given adjoints in a band, choose the first good lift $C$ in a fixed order of sign lists if one exists. A short band is accepted if $C$ exists and every component of the face differences of the actual lift from $C$ has fewer than $k$ faces. Indeed if the link ratio is $(-1)^u$ then the differences are the support of the coboundary $du$ over $\mathbb F_2$. Good actual lifts are accepted, since the two costs sum to two on every differing face. The same fact for **three** good lifts shows the union of all pair differences has only components of size below $k$. A face of disagreement costs at least two among the three. This observation will be used separately for the long interval.

Each component $F$ of $du$ is a closed two-cochain, since all marked faces in a cube belong to the same component. For $|F|<k$ fix a primitive $p(F)$ supported in a small spatial box around $F$, vanishing on either end wall it misses. More explicitly its spatial projection lifts to a box of side at most $2k+4$ by a tree walk and $s\ge64k$. Write $F_j$ for its spatial part on slice $j$ and $V_j$ for its temporal faces as spatial one-cochain between $j,j+1$. Then $F_{j+1}+F_j=d_{\rm sp}V_j$. Start at an end missed by $F$, set the spatial primitive zero there and integrate the $V_j$ toward the other end, temporal component zero. This gives $dp=F$, with spatial support in that box. If the other wall is also missed, the spatial primitive there is closed with zero periods, since representative loops can avoid the box. It is a vertex gradient by path integration on the torus, with potential chosen zero in the connected exterior of a slightly enlarged box. Add the coboundary of this potential extended by zero off that wall to kill its wall value. Use fixed choices for all these operations. A component cannot meet both walls. Wall contact here includes a vertex.

Write $p(U;C)=\sum_F p(F)$. The period vector
$$
                  B(U;C)=[u+p(U;C)]\in H                          \tag{5}
$$
is taken on any spatial slice, since the remainder is closed. On acceptance, flat sign $h$ adds $h$ to $B$ and preserves acceptance. Different primitive choices supported in the indicated box give the same periods. Also, for a small component in a longer band the restriction of its primitive and the sum of primitives of the restricted components differ by a closed one-cochain of zero periods. All these supports lie within one enlarged spatial box, and closedness follows by restricting the coboundary. The box can be chosen within distance $2k+6$ of the original projection. For three good lifts the periods add under composition of ratios. Indeed on each component of their union the sum of the three corresponding primitive lists is closed, supported in a box missing representative loops, hence has zero periods. These facts need no choice of a global continuous section of the adjoint cover.

## 3. The ordinary bridge with four arbitrary endpoints

Condition two independent accepted bridges on the same $A,B$, with arbitrary respective endpoint pairs. Conditional on adjoints each observed link has the two possible lifts with equal reference weights before applying the Wilson density and the record constraints. In $D$ form the union of their face differences from $C$. A union component touching both walls has probability at most $C\epsilon$ uniformly in these data. To see this take a simple path in such a component across the middle, and $k$ successive faces starting near level $8k$ toward the final wall. Each step changes the minimum time by at most one. Take all whole individual components in either copy hitting these $k$ faces. Their connected union $T'$ has $l\ge k$ faces and misses both walls, since individual components have size below $k$. Call the two selected supports $F_U,F_V$. Delete them by the individual primitives in each copy. This preserves the ends, the adjoints, acceptance and (5), because exactly the deleted primitives drop out of the correction. At fixed labeled supports the map is injective. The cost decreases by
$$
 2\beta (|F_U|+|F_V|-H_{F_U}(C)-H_{F_V}(C))
 \ge 2\beta(l-2H_{T'}(C))\ge\beta l .
$$
There are at most $Cs^3 k C_1^l$ choices by a tree walk and three nonempty labels per face. This proves the asserted bound even on an arbitrarily unlikely accepted record.

Off that crossing, select the union components touching the initial wall. Let $q$ be the sum of all their individual primitives in the two copies together. Write $z=u_U+u_V$ for their relative signs. On the initial wall $z+q$ is exact. Indeed the omitted primitives vanish there and the two corrected periods agree. On the final wall $q=0$. Add a vertex coboundary to $q$ making it agree with $z$ on the initial wall and retaining zero on the final wall. Use a deterministic potential, zero off the initial wall. Flip both fields by this adjusted cochain in $D$, and exchange their entire earlier histories. All endpoint half weights are exchanged or fixed. On selected union components the two face values exchange, elsewhere they remain fixed. Each new individual component comes from an old one intact, so its size test persists. The primitive sum in either copy changes by $q$, preserving (5). The relative signs, selected union and combined primitive list persist, making the transformation involutive. It permutes lift signs and exchanges Haar variables with invariant product weight. This removes precisely the possibly nonexact wall correction of BR208 §3. There is **no initial flat-sign average**.

In particular, at fixed accepted record, the unnormalized bridge density $M(x,y)$ satisfies
$$
 (1-C\epsilon)M(x,y)M(u,v')\le M(u,y)M(x,v')
$$
and the reverse inequality with the endpoint assignments exchanged. Disintegrate with respect to product adjoint Haar and counting measure on $B$. The claim holds almost everywhere and zero records contribute nothing. Multiplication by independent positive end factors preserves this estimate. Thus on the stationary accepted law the conditional endpoint density relative to the product of its conditional marginals lies between $1-C\epsilon$ and $(1-C\epsilon)^{-1}$, by integrating the other two endpoints. Enlarge the defining constant in $\epsilon$ so these bounds are effective. Integrate against the endpoint units by Cauchy. On failure the original pairing costs at most $\epsilon$ by (4) given both endpoints. This proves (1), including for unbounded units by truncation. Taking $h=f$ and using that the second predictor has norm at most one proves (2) by orthogonal projection. Equivariance of the conditional mean under all eight flat signs proves its asserted character form.

### A consequence for the full ordinary heat

Let $\pi=v^2\,dU$ be the stationary row probability. Integrate the product of the two conditional endpoint probabilities in (1) against the subprobability $G\,dP_Z$ and average this pair measure with its transpose. Denote its density relative to $\pi\otimes\pi$ by $\mathcal S$, also used for the corresponding operator on $L^2(\pi)$. This uses the true Perron ends. The conditional relative estimate above and (4) given both ends imply the following pointwise kernel comparison for an absolute $C_2$,
$$
 e^{-C_2\epsilon}P^d(x,y)\le \mathcal S(x,y)\le e^{C_2\epsilon}P^d(x,y).
$$
Here $P^d(x,y)$ also uses reference $\pi$. In fact the actual accepted pair density is at least $(1-\epsilon)P^d(x,y)$, and each accepted conditional product compares in both directions before symmetrizing. The kernel is Hilbert–Schmidt by this bound at fixed parameters. For integer $j\ge1$,
$$
 \left|\log\operatorname{Tr} \mathcal S^{2j}-\log\operatorname{Tr} P^{2jd}\right|
 \le 2jC_2\epsilon,\qquad
 \sup_i |\lambda_i(\mathcal S^{2j})-\lambda_i(P^{2jd})|
 \le e^{2jC_2\epsilon}-1 .
$$
Multiply the comparison around a cycle for the trace and along an open chain for the kernels of the powers. The absolute difference kernel of the powers is dominated by $(e^{2jC_2\epsilon}-1)P^{2jd}$. Pair against absolute values of unit vectors and use Markov contraction, then min-max on the positive even powers ordered decreasingly with zeros appended. Pointwise order alone would not imply form order. This is the ordinary counterpart of BR208 (2) with corrected periods retained. It neither computes the Perron ends nor bounds the size of the resulting heat.

### Dropping the arbitrary-pin input at the physical and thermal scales

There is a second version of the comparison. Use **only** the unpinned cell moment [ST227 (2)](tilt227.md) for the quantitative probability input. Take $8\mid s$, $b_0=4$, $d=16k+8$, $k\ge1$, $s\ge64k$. Replace the goodness threshold $1/16$ throughout by $1/2$. For each fixed $0<c<1/2$ the stationary conclusions (1)–(3) and (6)–(7) hold for sufficiently large $\beta$ with this $c$ in $\epsilon,\eta$. The assignments and records use the new threshold. We do **not** conclude (4) at arbitrary pins in this version.

Indeed three good lifts would spend at most $3l/2$ on a union component of size $l\ge k$, whereas their disagreement costs at least $2l$. For the deletion in §3 retain the extra unit of multiplicity on faces in both supports. Write $I=F_U\cap F_V$. Since $1-h_p\ge-h_p/2$ for $0\le h_p\le2$, the decrease in units of $\beta$ is at least
$$
 2(l-H_{T'}(C)+|I|-H_I(C))\ \ge\ 2l-3H_{T'}(C)\ \ge\ l/2 .
$$
Thus at any fixed accepted record and endpoints the same relative comparison holds, with any stated $c<1/2$ absorbing the connected-set count. For $k=1$ every accepted individual difference is empty.

Let $U$ be the unnormalized transfer kernel of length $d$ restricted to rejection, with physical time links integrated. For a **specified** connected set of $l\ge k$ faces the probability of cost above $l/2$ in the ordinary period is at most $\exp[(C_\theta-\theta\beta/2)l]$ by ST227 (2), for fixed $2c<\theta<1$. For multiple disjoint bands the product of these upper bounds holds for simultaneous specified violations by applying the moment once to their union. In each band the failure implies at least one such violation. Sum over rooted walks **in each band**, giving at most $\epsilon^a$ for failure on $a$ specified disjoint bands, with either orientation. In particular
$$
 \operatorname{Tr}(U^*U)^j\le\epsilon^{2j}\operatorname{Tr}T^{2jd},
 \qquad \|U\|\le\epsilon\lambda^d .                                  \tag{8}
$$
Here the traces are in spatial Haar, with a separate padded interior for every mark. The second statement takes roots at fixed cutoff. In (1) rejection therefore costs at most $\epsilon$ even on unbounded units by pairing against their absolute values conjugated by $v$. Under stationary time the long-band failure for (6) costs at most $\eta$ by the single-band count, taking the period to infinity at fixed band length. The other steps use only these errors and the accepted relative estimate. A small rejection probability alone would not justify (8) on rare states.

There is also a heat test **without computing either Perron end**. For the unnormalized accepted kernel $M_z$ of §3, use spatial Haar and integrate the other end to form $l_z(x),r_z(y)$, with total $m_z$. With $dz$ product adjoint Haar times counting measure on the three bits, set $L(x,z)=l_z(x)/\sqrt{m_z}$ and $R(y,z)=r_z(y)/\sqrt{m_z}$, using zero for impossible records. Define
$$
 B'=(LR^*+RL^*)/2,\qquad V=(L,R)/\sqrt2,\qquad
 H'=(V^*V)^{1/2} J (V^*V)^{1/2},
$$
where $J$ exchanges two copies of the record space. These kernels $L,R$ are Hilbert–Schmidt since the squared integral in $x$ is bounded by $\sup_x l_z(x)\le1$ and likewise for $R$, using probability Haar before splitting lifts. Thus $H'$ is self-adjoint trace class on the doubled record, with the same nonzero eigenvalues as $B'=VJV^*$ by polar decomposition. The doubling avoids a time-reversal assumption on the section.

Before symmetrization $LR^*$ compares entrywise to $T^d-U$ within $e^{\pm C\epsilon}$ by integrating the two endpoint inequalities in §3. Thus by (8) and testing absolute values,
$$
 \|B'/\lambda^d-(T/\lambda)^d\|\le C\epsilon,\qquad
 |\|H'\|/\lambda^d-1|\le C\epsilon .
$$
For $2j\epsilon$ sufficiently small the ordered eigenvalues of $(H'/\|H'\|)^{2j}$ and $(T/\lambda)^{2jd}$ differ by at most $Cj\epsilon$ by telescoping contractions and min-max, with zeros appended. Moreover
$$
 \left|\log\operatorname{Tr}(H'/\|H'\|)^{2j}
 -\log\operatorname{Tr}(T/\lambda)^{2jd}\right|\le Cj\epsilon .       \tag{9}
$$
Expand the symmetric kernel around the cycle into its $2^{2j}$ equally weighted orientation choices. For each, replacing the factors by the corresponding accepted kernels costs $e^{\pm 2jC\epsilon}$. Relative to the ordinary trace the resulting ratio is a probability of joint success in that orientation, at least $1-2j\epsilon$ by the one-band bounds. Include the norm comparison. This proof keeps multiplicity without estimating a trace from an operator norm error.

For example at $\beta\asymp\log m$, $s/m\to\infty$, $s$ at most polynomial in $m$, choose fixed $k$ sufficiently large for $j\epsilon=o(1)$ and $\eta=o(1)$ with $2jd/m\sim C_*\log(s/m)$. Thus [GA30.5](activation30.md#limits-and-discrimination) transfers at these periods with $o(1)$ additive log cost. This is an actual comparison, not an upper on either log trace. Each of $2j$ factors consumes its own padded segment. The arbitrary-pin estimate above, when available, has the additional pointwise strength and permits arbitrarily many periods at the stated accumulating error.


## 4. Test the physical separation using adjoints alone

Take the long band from the start of $D_0$ to the end of $D_m$. Use its good reference $C_*$ and the two short references $C_0,C_m$ to compute
$$
 K=B(C_*|_{D_0};C_0)+B(C_*|_{D_m};C_m),
$$
assigning zero when the long reference does not exist. Its restrictions are good. If the long actual lift is good, the restriction and three-lift properties following (5) show
$$
             B(U|_{D_0};C_0)+B(U|_{D_m};C_m)=K .                 \tag{6}
$$
The period of $U$ relative to $C_*$ occurs twice and cancels. Failure of long goodness costs at most $\eta$ by (4). This argument uses an ordinary joint Wilson trajectory at all times.

The good-section rule may depend on a chosen frame. The test does not require gauge invariance of that rule. For each sign $a$ form $S=G\chi(B)a(A)$ and its translate $S_m$. Then $E[SS_m]\ge1-2\Pr\{\chi(K)\ne a(A_0)a(A_m)\}-2\eta$. The conditional means of the two tests on rows $d$ and $m$ are charged and gauge invariant. Invariance follows by changing variables under vertex rotations supported on the conditioning row, disjoint from the tested links. Their norms are at most one. Markov separation gives $E[SS_m]\le r_\chi^{m-d}$ and the lower in (3).

For the converse take a real charged eigenunit $f$ at $r_\chi$. Taking the modulus cannot increase the two-time Dirichlet cost, and $|f|$ is neutral, so
$$
 (1-q_0)\operatorname{Var}|f|\le1-q_\chi,\qquad
 E(|f|-1)^2\le 2(1-q_\chi)/(1-q_0).
$$
By (2) the predictor $g=G E(f(X_0)\mid Z)$ has squared error at most $2(1-q_\chi)+C\epsilon$. On acceptance write it as $\chi(B)b(A)$ with real $b$ and take $a=\operatorname{sgn} b$, resolving zero as plus. If $|f|\ge1/2$ and $|g-f|<1/2$, acceptance holds and the two signs $\operatorname{sgn} f,\chi(B)a(A)$ agree. The same holds on the translate. Outside the two small-modulus events a disagreement of the two true signs costs at least one in $|f(X_0)-f(X_m)|^2$, whose expectation is $2(1-q_\chi)$. Apply Markov's inequality to these errors and add (6)'s exception. This proves the upper in (3), with no supremum assumption on the eigenunit.

### A remaining positive test and a failed estimate

For $p_\chi=\Pr(\chi(K)=1\mid A_0,A_m)$, one has
$$
 D_\chi\ge E\min(p_\chi,1-p_\chi)\ge E[p_\chi(1-p_\chi)].          \tag{7}
$$
The last quantity is half the disagreement probability of two conditionally independent **intervening adjoint records** given the same two short adjoint records. A uniform lower along the stated sequence would suffice for the charged part once the neutral estimate holds. Resampling only the hidden lifts given all those intervening adjoints fails as a way to create this disorder. By (6), two conditionally independent full lifts given all the long adjoints disagree on the relative corrected character with probability at most $2\eta$. This is an actual Wilson upper and holds even if the physical charge is gapped. It gives no lower in (7).

For separate controls take three independent stationary symmetric binary chains with correlation $r=e^{-g/m}$ per step, and independent refreshed neutral noise. Flat signs act by global flips. Display only increments and neutral noise in each band, with the initial sign vector as the three extra bits. The relative sign is exactly the product of the intervening increments, which are independent with mean $r$. The centered neutral row norm is zero. For one character of weight one, at band length $l\le d$ the undisplayed increments give $(1-r^{m-l})/2\le D_\chi\le(1-r^m)/2$, the upper by constant assignment. For weight $j$ replace $r$ by $r^j$. Fixed $g>0$ gives a positive physical gap and all seven losses. The last expression in (7) is $(1-r^{2j(m-l)})/4$ for weight $j$. Taking $g=1/m$ gives collapse and failure of a uniform lower in (7). In either case redrawing hidden lifts at a fixed full display gives zero relative disagreement. Conversely a separate neutral slow bit with correlation $e^{-1/m^2}$ leaves the charged tests at fixed $g$ positive if it is displayed independently. Thus the neutral obligation cannot be dropped. At lag three with only one displayed increment per band, a single binary chain and no additional displayed noise the unrestricted two-record prediction error is $(1-r^2)/2$. The conditional mean of the relative sign is $r^2$ times the first increment. The common-sign restriction gives $(1-r^3)/2$, since a sign of one binary increment is either constant or that increment up to an overall sign. Thus even the best arbitrary pair predictor need not give the statistic in (3).

**Decision.** Test (7) under two independent interiors sharing only the two short adjoint records. If that lower fails, retain the restriction to one common sign function at both ends in (3). Seek neutral contraction including the rare events of (2) separately. Neither loss, the GA30 heat upper, unselected vacuum simplicity nor a total interacting continuum match follows here.

**Sources and verification.** [BR208 §§2–3](bridge208.md) supplies the neutral bridge comparison, [RA231 §§1–3](rare231.md) the accepted exchange in a spherical collar. The additional issue here is the three nontrivial generators of the spatial torus. For the correction idea see Robert Alicki, Michał Horodecki, Paweł Horodecki and Ryszard Horodecki, [On thermal stability of topological qubit in Kitaev's 4D model](https://arxiv.org/pdf/0811.0033#page=7), §V.B, Lemma 3 and (65)–(68), §VI steps 1–5. Their corrected character uses short syndrome loops, a multiplicative observable and a homology class after filling. Their weak-coupling dynamics supplies no Wilson probability estimate. Here the primitives act on two-cochains with free time ends and have to be compatible with the swap and with restriction. David Ponarovsky's recent [local fault tolerance search hit](https://arxiv.org/abs/2610.38847) concerns a sweep rule under stochastic Pauli noise. Its proof was not available in the search text and no claim from it is used. Default-branch and open-PR searches for “Wilson corrected periods” and “Wilson adjoint band” found no matching bridge proof. [Finite controls](attack247.py) test the corrected periods, exchange, rare probabilities, heat and charge distinction. Independent proof review remains open.

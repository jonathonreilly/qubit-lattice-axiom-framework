# Can centre-sign positivity control a neutral Wilson plaquette?

FINISH row 2213. Source revision `0c5dda853f69defd5edc4ea7cfe7d9d3fe6cd941`. The test concerns the homogeneous four-dimensional periodic SU(2) Wilson measure. The neutral observable is the normalized trace of a contractible plaquette in the middle of the box.

**PROVED by hand.** A positive expansion bounds the change of the mean plaquette between two periodic boxes by twice a crossing probability. That probability decays exponentially in box radius at small coupling. At large coupling it approaches one uniformly in radius, even as frustrated cubes become rare. The signed plaquette difference on the crossing remains available in an exact identity. Its pressure integral is the first open estimate.

## 1. What the comparison must buy

**CITED (P, lines 10–32 and C, lines 143–172, 203–226).** Fix the Sussman–Alpoge release witnesses $L,M,g_0,K,\ldots$ first. At index $j$ write $a_j=L^{-K_j}$, $\beta_j=\mathrm{betaAt}(L,M,K_j,g_0)>0$. Fix an even physical radius $r\ge4$, put $n=r/a_j,\ D=4n,\ q=256$, and embed $B=[-n,n]^4$ in each untwisted torus $T_D,T_{qD}$. The neutral purity reading is $\operatorname{Tr}(P_0T^{2u})/\operatorname{Tr}(P_0T^u)^2$, with $T$ the Wilson time-transfer operator, $P_0$ the average of the eight spatial centre translations and $u=\text{side}/512$. P asks for at least $457/625$ at arbitrarily late cutoffs on one fixed physical side. We use the sufficient periodic cubic pressure test in C, whose output side is $2qD$.

**PROVED (finite-volume identity).** Use normalized product link Haar measure, reverse bonds by inversion, and count each geometric face once. Throughout the interpolation *all six orientations have the same coupling* $s\in[0,\beta_j]$. Set

$$
 x_p(U)=\tfrac12\operatorname{Re}\operatorname{tr}U_p,\qquad
 Z_d(s)=\int\exp[-s\textstyle\sum_{p\subset T_d}(1-x_p)]\,dU,\qquad
 \Phi_s=q^4\log Z_D(s)-\log Z_{qD}(s).
$$

Here and below a subscript $d$ on $T$ or $Z$ is a side length. Let $p$ be the unit $12$-plaquette based at the origin and $\Delta_j(s)=\langle x_p\rangle_{D,s}-\langle x_p\rangle_{qD,s}$. Multiplying all links through a dual centre cut by $-I$ fixes this observable because a contractible plaquette crosses the cut evenly. Its value can change under a flip of one link. Translation and axis symmetry identify all oriented means, and differentiating these finite integrals is justified by boundedness. The constants in $1-x_p$ cancel between the two derivatives, and $Z_d(0)=1$. Hence

$$
 \Phi_{\beta_j}=6q^4D^4\int_0^{\beta_j}\Delta_j(s)\,ds . \tag{1}
$$

**PROVED (conditional implication).** Let $C_j(s)$ be the boundary connection event under the *two actual periodic Wilson marginals* constructed in §3. A sufficient chain with a budget of one pressure unit is

$$
 |\Delta_j(s)|\le 2\,\mathbb P_{j,s}(C_j(s)),\qquad
 12q^4D^4\int_0^{\beta_j}\mathbb P_{j,s}(C_j(s))\,ds\le1
 \quad\Longrightarrow\quad \Phi_{\beta_j}\le1 . \tag{2}
$$

Equation (9) proves the first inequality. The coupling average required by the second is at most $1/(12q^4D^4\beta_j)$, of order $n^{-4}/\log n$ on the release witnesses (S, lines 298–309). It must hold for arbitrarily late $j$ on those witnesses. Equation (1) proves the implication, and one unit lies inside C's allowance $(q-1)/81$. For comparison, E, lines 314–351, starts from an anisotropic endpoint with a proved pressure bound. Its derivative sums the four plaquette orientations whose couplings are varied.

## 2. Conditional link signs and the elementary cube

**PROVED.** Choose a measurable lift $V_e$ of each $v_e\in SO(3)=SU(2)/\{\pm I\}$, and set $U_e=z_e V_e$. Under Haar the quotient links have product Haar law and the fibre variables are independent uniform signs because multiplication by $-I$ exchanges the two lifts of each link. Write $t_p=x_p(V),\ a_p=|t_p|,\ \tau_p=\operatorname{sign}t_p,\ z_p=\prod_{e\in\partial p}z_e$, so $x_p(U)=t_p z_p$. Either convention at $t_p=0$ gives the same weight. All face-parity statements are on nonzero traces, an event of full measure. Under product Haar, integrating one edge gives a Haar face holonomy, whose zero-trace equator has zero Haar mass on the unit three-sphere. Wilson weighting preserves this null set. At fixed $v$ the sign law is proportional to $\exp(s\sum_p t_p z_p)$, with its normalizer included in the marginal of $v$. This is a plaquette interaction among link signs.

**PROVED (absolute comparison at fixed quotient).** For any link monomial $z_A$ under the finite periodic sign law with fields $J_p=st_p$,

$$
 |\langle z_A\rangle_J|\le \langle z_A\rangle_{|J|}.
$$

Take independent copies $u$ with fields $|J|$ and $z$ with fields $J$. Given $h_e=u_ez_e$, the fields for $u$ are $|J_p|+h_pJ_p\ge0$. For any nonnegative fields $k_p$, expand each plaquette exponential as $\cosh k_p(1+u_p\tanh k_p)$. Summing the free link signs retains only nonnegative terms in each monomial numerator. Therefore each of $\mathbb E[u_A(1\pm h_A)]$ is nonnegative, proving the two signed inequalities above. This costs the sign of the monomial. In particular $a_p\langle z_p\rangle_{|J|}$ bounds a *single* absolute conditional physical plaquette mean. Subtracting such upper bounds for two volumes is unjustified. For a covariance, conditioning on $v$ also leaves the covariance of the two conditional means under the quotient marginal.

**PROVED.** Orient the top square of an elementary $123$-cube cyclically. On its four bonds put $A=\operatorname{diag}(e^{i\pi/4},e^{-i\pi/4})$ in that cyclic direction, storing $A^{-1}$ whenever the stored bond runs oppositely. Use identity on the remaining cube bonds. The face readings are

| Face | Holonomy up to inversion | Half-trace | Sign |
|---|---|---|---|
| Top $12$ | $A^4=-I$ | $-1$ | $-$ |
| Opposite $12$ | $I$ | $1$ | $+$ |
| $13$ at either value of coordinate 2 | Each contains one top edge, $A^{\pm1}$ | $\cos(\pi/4)$ on each | $+,+$ |
| $23$ at either value of coordinate 1 | Each contains one top edge, $A^{\pm1}$ | $\cos(\pi/4)$ on each | $+,+$ |

Changing lifts to $\epsilon_e V_e$ multiplies $\tau_p$ by $\prod_{\partial p}\epsilon_e$. Every cube edge occurs twice in its boundary, so $\eta_c=\prod_{p\subset\partial c}\tau_p$ is invariant. Here $\eta_c=-1$, also equal to the product of the six *physical* trace signs for every $z$. No choice of lifts makes the six conditional couplings nonnegative for $s>0$. Every nonempty proper subset of the boundary has a free edge incident to just one of its chosen faces (take neighbouring chosen and missing faces in the connected dual face graph). Consequently it supports no nonempty closed subcollection and imposes independent sign equations.

**PROVED (minimal face count on these tori).** Inconsistency of face-sign equations over $\mathbb F_2$ requires a dependence of their incidence rows with odd total right-hand side, hence a nonempty closed face set. Every other unit face shares at most one edge with a chosen face when the periods are at least four. Covering the four edges requires at least five faces in total. Every closed set has even cardinality on these even tori. Indeed assign $\lambda_j(x)=(-1)^{\sum_{i<j}x_i}$ to a forward link in direction $j$. This is periodic and its product around every $ij$-square is $-1$, since exactly the $j$-link sign changes under translation by $e_i$ for $i<j$. Multiplying over a closed set cancels every link. Thus six faces are the minimum, attained by the cube above. Larger winding obstructions are possible.

**PROVED (support under the sewn law).** These are strict signs. Continuity gives a product of open link balls $\mathcal O$ in which they persist, of product Haar mass $h>0$. One may also vary the four angles together on an interval about $\pi/4$. For any fixed exterior, let $m$ be the number of faces touching the chosen cube links. The normalized Wilson factors for these faces lie in $[e^{-2s},1]$. Integrating the other links and dividing by the conditional partition function gives
$\mathbb P(\mathcal O\mid U_{\rm outside})\ge h e^{-2sm}$.
Projection to $SO(3)$ keeps the obstruction for any section, including discontinuous ones. The bound survives integration over every induced periodic exterior. It also applies to two compatible prescribed cubes using the Haar volume of the *joint* open set and the number of distinct incident faces. Positive mass at fixed $s$ is consistent with dilute defects at large $s$.

**PROVED (the smallest sign test).** With only the six faces of this cube and free link signs at fixed $v$, the physical face signs $y_p=\tau_p z_p$ have the law of independent signs of means $b_p=\tanh(sa_p)$ conditioned on $\prod_p y_p=\eta_c$. The image of the link-to-face sign map consists of the assignments of even product. To realize one, pair its negative faces along paths of a spanning tree of the dual graph and flip the crossed edges. All fibres have equal size by translation of the kernel. Inserting the parity indicator $(1+\eta_c\prod y_p)/2$ in the independent law gives the factor $1+\eta_c\prod b_p$ in its normalizer. For distinct faces $p,h$, two derivatives of its log partition function in the two fields $sa_p,sa_h$ give

$$
 \operatorname{Cov}(x_p,x_h\mid v)=
 a_pa_h\,\frac{\eta_c\bigl(\prod_{k\ne p,h}b_k\bigr)
     (1-b_p^2)(1-b_h^2)}
 {(1+\eta_c\prod b_k)^2}. \tag{3}
$$

The factorized $\prod\cosh(sa_k)$ has zero mixed derivative. Thus for every finite $s>0$ (3) is strictly negative on the open frustrated set, even for opposite faces. This defeats a nonnegative truncated-correlation comparison for *every conditional cube*. Reflection positivity of the integrated periodic Wilson law is a different assertion.

## 3. Sewing, the cost of frustration and a positive grouping

**PROVED (joint law of the two collars).** In either periodic torus take nested cubical cuts with disjoint boundary link sets $b_0,b_1,b_2$, for example at radii $n/2,n,3n/2$. They fit inside $T_D$. Integrate the core to $H(b_0)$, the two collars to $K_1(b_0,b_1),K_2(b_1,b_2)$, and the true periodic exterior to $R(b_2)$. Assign each boundary face factor to one piece. The cuts freeze tangential links, so the free links of any one plaquette belong to a single piece. Thus ordinary integration gives, for events $B_i$ supported in the respective closed collars,

$$
 \mathbb P_{\rm sew}(B_1B_2)=
 \frac{\int H(b_0)\,K_1^{B_1}(b_0,b_1)\,K_2^{B_2}(b_1,b_2)\,R(b_2)\,db_0db_1db_2}
 {\int H(b_0)\,K_1(b_0,b_1)\,K_2(b_1,b_2)\,R(b_2)\,db_0db_1db_2}. \tag{4}
$$

All boundary integrations are product Haar. In particular the common interface is biased by *both* integrals. Equation (4) applies to cubes on opposite sides of a flat part of the common wall, sharing one face. Putting four cyclic rotations around each of the two outer faces and identity elsewhere realizes two frustrated cubes. The support proof in §2 gives a joint open set of positive measure. Multiplying separately normalized bad-cube probabilities generally changes (4).

**PROVED (sign lost in a two-cube grouping).** In the entire periodic torus, put $b_p=\tanh(sa_p)$. Summing the centre signs against *normalized* counting measure leaves the factor

$$
 e^{-s\#P}\prod_p\cosh(st_p)\ \mathcal H(v),\qquad
 \mathcal H(v)=\sum_{\partial S=0}\prod_{p\in S}\tau_p b_p>0. \tag{5}
$$

The expansion $\cosh(st_p)(1+z_p\tau_p b_p)$ eliminates every term of odd incidence at a link. The surviving closed surfaces include winding surfaces. On a frustrated cube the pair consisting of the empty surface and the cube boundary sums to $1-\prod_{\partial c}b_p$, with absolute weights summing to $1+\prod_{\partial c}b_p$.

For adjacent frustrated cubes $c_1,c_2$ in (4), take the orbit of the empty surface under toggling their two boundaries. Write $h=b_{p_*}$ on the shared face and $u_i=\prod_{p\in\partial c_i\setminus\{p_*\}} b_p$. The signed and absolute weights of its four members sum to

$$
 W_-=1-hu_1-hu_2+u_1u_2,\qquad W_+=1+hu_1+hu_2+u_1u_2 . \tag{6}
$$

The shared face disappears when both boundaries are present. The signed sum is positive, since $W_-=(1-u_1)(1-u_2)+(1-h)(u_1+u_2)$. The amount counted in excess by replacing this orbit by positive monomials, restricted to $\mathcal B=\{\eta_{c_1}=\eta_{c_2}=-1\}$ and divided by the *full* torus partition function, is exactly

$$
 \mathbb P_{\rm sew}(\mathcal B)\,
 \mathbb E_{\rm sew}\!\left[\frac{2h(u_1+u_2)}{\mathcal H(v)}\,\middle|\,\mathcal B\right]. \tag{7}
$$

Indeed the marginal of $v$ contains the factor $\mathcal H(v)$ in (5). On a smaller joint open set all face magnitudes on the pair are bounded below by a positive constant. There $W_-/W_+\to0$ uniformly as $s\to\infty$. Even positive regrouping on this pair retains no coupling-uniform fraction of its absolute weight. Equation (7) prices only the indicated orbit. Other surfaces can compensate, and (4) can make the event rare.

**PROVED (positive grouping including the neutral variation).** A way to keep the signs without an absolute-value relaxation is to give each face one of three marks. Removing the common factor $e^{-2s}$ from $e^{-s(1-x_p)}$ leaves the sum of three nonnegative terms,

$$
 1,\qquad N_p=e^{s(1-a_p)}-1,\qquad
 F_p=e^{s(1-a_p)}(e^{2sa_p}-1)\,\mathbf1_{\{z_p=\tau_p\}} . \tag{8}
$$

Their sum is $e^{s(1+x_p)}$, by considering the two values of $z_p$. Label the terms empty, $N$ and $F$. The $N$-mark pays for the varying $SO(3)$ interaction left if only signs are explored. At fixed $v$, summing $z$ for a prescribed set $A_F$ of $F$-marks multiplies the scalar terms by $2^{-\operatorname{rank}D_{A_F}}$ if $D_{A_F}z=\tau|_{A_F}$ is consistent, and by zero otherwise. Here $D_{A_F}$ is the face-edge incidence map in additive mod-two coordinates. This is the size of an affine fibre divided by the size of its domain. In particular a frustrated cube with all six faces $F$-marked has exactly zero weight although each of its five-face subproblems has positive weight when $s>0,\ a_p>0$. Formula (8) applies in both collars and their exterior.

**PROVED (failure after averaging on the frustrated class).** Split the six faces into two nonempty proper sets. Conditional on $\eta_c=-1$ under the sewn periodic law, each increasing event “every face of my set carries an $F$-mark” has positive probability. At nonzero traces one can solve its sign equations on the cube, extend those link signs to the torus and leave every other mark empty, all with positive conditional weight. The intersection has probability zero by parity. The covariance of the two indicators is therefore the negative product of their conditional probabilities. This is a failure of positive association even after integrating the quotient and both collars on this positive-mass class. Six constrained faces are minimal on this cell. The claim concerns this conditional class, while (11) bounds its unconditional frequency.

**PROVED (spin to the actual even observable).** Sample two independent such marked Wilson fields, one on $T_D$ and one on $T_{qD}$, using the same physical plaquette $p$ and common interior $B=[-n,n]^4$. Declare a face active if it carries either nonempty mark in either copy. Connect the four links of each active face as a hyperedge. Wire together the four links of $p$ as the starting set, whether or not $p$ is active. Let $C_j(s)$ be a connection inside $B$ from that set to a tangential boundary link of $B$.

On the complement of $C_j(s)$, exchange the complete link variables of the two copies in the component of this starting set, together with the marks of *both* copies on all active faces incident to the component. Each such face lies wholly in it. An incident face empty in both copies has constant weight. A free link of $B$ has all incident faces in $B$. Thus the exchange preserves the product weight, product Haar measure and the union of the marked faces, also for different exterior pins. On each piece of the partition by mark patterns, the map is a coordinate permutation onto the exchanged piece and is its own inverse. It reverses $x_p(U)-x_p(U')$. Consequently

$$
 \Delta_j(s)=\mathbb E[(x_p(U)-x_p(U'))\mathbf1_{C_j(s)}],\qquad
 |\Delta_j(s)|\le2\mathbb P(C_j(s)). \tag{9}
$$

Here the law includes the actual normalizers in (4) in each replica. Dropping $N$-marks would allow an $N$-term across the exchange boundary to change. A crossing of centre-sign constraints alone has no such exchange proof. Equation (9) identifies exactly the sign and size discarded in (2).

## 4. Where the bound works, and where it loses the pressure budget

**PROVED (a strong-coupling interval).** Conditional on the two complete link fields, marks are independent from face to face in each copy. The empty probability in one copy is $e^{-s(1+x_p)}\ge e^{-2s}$. The probability that each of $k$ *specified distinct* faces is active in the union is therefore at most $(1-e^{-4s})^k$, also after annealing either sewn law. A link belongs to $m=2(4-1)$ faces, two in each transverse direction. A path of distinct active faces from the four starting links has at most $A_0=4m$ first choices and $B_0=4(m-1)$ choices at each later step. The starting vertices have sup-norm at most one. A face sharing a link with the path increases its reach by at most one lattice spacing. Thus $C_j$ requires a simple path with at least $n-1$ faces. Counting just its first $n-1$ faces gives

$$
 |\Delta_j(s)|\ \le\ 2\,\mathbb P(C_j(s))
 \ \le\ 2(A_0/B_0)\,[B_0(1-e^{-4s})]^{n-1}. \tag{10}
$$

For instance take $s_0=1/(8B_0)=1/160$. Since $1-e^{-4s}\le4s$, (10) decays at least as $2(A_0/B_0)2^{-(n-1)}$ uniformly on $[0,s_0]$. On this interval the two periodic means and their pressure integral satisfy the required large-side rate. This proof also works for arbitrary exterior pins on $B$.

**PROVED using the site chessboard inequality (CB, lines 58–71).** In a homogeneous even torus of side $d\ge4$ let $V=d^4$. Choose $\epsilon>0$ with $6\epsilon<1/4$, and a ball of normalized Haar mass $v_0>0$ about the identity so small that four bonds in it give $1-x_p\le\epsilon$, including inversions. Restriction of all $4V$ bonds to this ball gives $Z_d(s)\ge v_0^{4V}e^{-6s\epsilon V}$. Define

$$
 b(s)=v_0^{-4}\exp[-s(1/4-6\epsilon)],\qquad
 d_0(s)=v_0^{-4}\exp[-s(1/2-6\epsilon)] .
$$

For any $k$ specified 3-cubes carried by **distinct** unit 4-cells (each cube may be a boundary face of its carrier),

$$
 \mathbb P_{\rm sew}(\eta_{c_i}=-1\ \text{for all }i)
 \ \le\ \min\{1,[6b(s)]^k\}. \tag{11}
$$

In one replica the probability that $k$ specified plaquettes assigned to distinct carrier cells are *all empty* in (8) is at most $\min\{1,d_0(s)^k\}$.

To see both bounds, use the site reflections in the boundary planes of unit cells. For the marked law, each scalar in (8) is expressible in terms of the physical $x_p$ and $|x_p|$, hence is invariant under reflecting and reversing the plaquette. Condition on tangential links and the marks in the fixed planes, split their nonnegative factors by square roots, and integrate the two reflected interiors. This gives the reflection Schwarz inequality also for the marked law. The chessboard inequality of CB bounds a joint probability by a product of single-cell fully reflected probabilities, each to power $1/V$. Shared plane variables are allowed. A specified face in one reference cell reflects to $V/4$ distinct plaquettes because its longitudinal coordinates are free and its two transverse coordinates have fixed parities. One negative physical half-trace on each of these distinct faces costs at most $e^{-sV/4}$ in the unnormalized integral, since all other normalized Wilson factors are at most one. Frustration requires a negative physical half-trace on one of the six faces. Taking the union in each of the $k$ cells gives (11). A disseminated empty mark instead supplies exactly $e^{-2s}$ per distinct empty plaquette, with all other marks summed. This costs at most $e^{-2sV/4}$. Dividing each bound by the lower bound on $Z_d$ gives the stated factors. This proves (11) on the torus-induced law (4). In (9), for two such cubes in different collars of one replica, their exceptional contribution obeys

$$
 \big|\mathbb E[X\,\mathbf1_{C_j(s)}\mathbf1_{B_1B_2}]\big|
 \le 2\mathbb P_{\rm sew}(B_1B_2)\le 2\min\{1,[6b(s)]^2\},
$$

where $X=x_p(U)-x_p(U')$ and $B_i=\{\eta_{c_i}=-1\}$. This is the sign loss for the bounded physical insertion. A union over candidate pairs costs the sum of their joint bounds. A uniform estimate under arbitrary fixed adverse pins would require a separate argument.

**PROVED (large-coupling failure of this particular positive upper bound).** The marked Wilson law has $\mathbb P(C_j(s))\ge 1/2$ for every sufficiently large $s$, uniformly in $n$ above. It suffices to use *one* replica and the plane of $p$. In that plane distinguish open sites (nonempty plaquettes of (8)) and closed sites (empty ones). Nearest-neighbour sites share a link. Assign each plaquette its 4-cell based at the plaquette's base, so a prescribed set of $k$ distinct closed sites has probability at most $d_0(s)^k$.

If the root plaquette is closed it costs at most $d_0(s)$. Otherwise grow its open planar component up to the sides of the planar square in $B$. Reaching a side gives $C_j$. If it fails to reach a side, the union of the unit squares of the component has a boundary separating the root centre from infinity in the lifted plane. Every edge between the component and its complement is a boundary segment. Following these segments with occupied squares on the left yields edge-disjoint loops, splitting vertex contacts if needed. Summing the oriented boundaries of the component squares cancels common edges and gives total winding one about the root centre. Some separating loop uses $l$ distinct edges. Across each of its edges there is a closed site, since an open neighbour would belong to the component. These sites lie in the embedded planar box. A closed site accounts for at most four of the edges, so at least $l/4$ distinct sites must be closed.

For a loop around the root, each coordinate range brackets the root and has width at most $l$. There are at most $(2l+3)^2$ starting vertices and at most $4^l$ walks. Even allowing two choices of the closed side at each edge costs at most $2^l$. Thus, for $d_0(s)<1$,

$$
 1-\mathbb P(C_j(s))
 \le d_0(s)+\sum_{l\ge4}(2l+3)^2[8d_0(s)^{1/4}]^l . \tag{12}
$$

The right side tends to zero as $s\to\infty$, uniformly in side length, by geometric summability. Choose $s_*$ so it is at most $1/2$ for $s\ge s_*$. Since $\beta_j\to\infty$, the crossing integral in (2) is at least $(\beta_j-s_*)/2$ on the late tail. It cannot have the required $D^{-4}$ decay. This is a failure under the homogeneous periodic Wilson law of the *unsigned crossing estimate* in (2), even though (9) holds and (11) makes frustrated cubes dilute. The cancellation that the unsigned price loses can be tested without the factor of two.

**PROVED (even the absolute plaquette difference on crossings costs too much).** Let $C^{(1)}$ be the crossing using the first replica alone. The planar proof of (12) gives $\mathbb P(C^{(1)})\ge1/2$ for $s\ge s_*$. For fixed $u\in[-1,1]$, integrate one link of $p$ in the *second* replica with all its other links fixed and its marks summed out. Its conditional density relative to Haar is at least $e^{-2ms}$, where $m=6$ is the number of incident faces. A Haar link makes the face holonomy Haar. Its half-trace $Y$ is symmetric under multiplication by $-I$, so $\mathbb E_{\rm Haar}|u-Y|\ge\mathbb E_{\rm Haar}|Y|=:c_H>0$ by the triangle inequality. The replicas are independent and $C^{(1)}\subset C_j(s)$. Conditioning on the first replica therefore gives

$$
 \mathbb E[|X|\mathbf1_{C_j(s)}]\ \ge\
 c_H e^{-2ms}\,\mathbb P(C^{(1)})\ \ge\ \tfrac12 c_H e^{-2ms},
 \qquad X=x_p(U)-x_p(U'),\quad s\ge s_* . \tag{12a}
$$

On the single fixed interval $[s_*,s_*+1]$, eventually inside $[0,\beta_j]$, the integral of this absolute cost has a strictly positive lower bound independent of the box size. Thus even keeping the actual insertion size and taking its absolute value on the crossing loses the $D^{-4}$ pressure rate. This tests exactly the triangle inequality in (9).

## 5. Which hypotheses survive coexistence?

**PROVED (phase test).** Let $\mu=w\mu_1+(1-w)\mu_2$, $0<w<1$, for two translation-invariant Gibbs states of the same action, and let $f_p$ be a bounded local plaquette reading with means $e_i=\mu_i(f_p)$. Expanding $\mu(f_pf_{p+y})-\mu(f_p)^2$ gives

$$
 \operatorname{Cov}_{\mu}(f_p,f_{p+y})=
 w\operatorname{Cov}_{\mu_1}(f_p,f_{p+y})+
 (1-w)\operatorname{Cov}_{\mu_2}(f_p,f_{p+y})
 +w(1-w)(e_1-e_2)^2 . \tag{13}
$$

If the components cluster for this reading, the last term is the limit. If the components are reflection positive and the two plaquettes are mirror images, each component covariance is nonnegative by reflection positivity applied to $f_p-e_i$, which makes the last term a lower bound at every such separation. Either test defeats a vanishing upper bound for the corresponding mixed-state correlation. Also, for every box enclosing $p$, the central conditional mean with boundary pins $b$ has oscillation at least $|e_1-e_2|$ because its integrals against the two Gibbs boundary laws recover $e_1,e_2$.

**PROVED (scope for two periodic means).** Coexistence alone need not create a discrepancy between periodic one-point means. If each mean equals $w_d e_1+(1-w_d)e_2+\rho_d$, their difference is $(w_D-w_{qD})(e_1-e_2)+\rho_D-\rho_{qD}$. Equal phase weights can cancel the entire between-phase term. A reflected covariance, a worst-pin oscillation and the signed difference in (1) therefore require separate witnesses.

**CITED and CHECKED by Claude Opus 5.5 (W, lines 19–45, 123–171, 184–213 and WC, lines 33–48, 62–88).** The proved example uses one analytic homogeneous *sum of two* Wilson weights per face,

$$
 W(x)=e^{-b(1-x)}+e^{t_*}e^{-Rb(1-x)},\qquad R\ge2^{512},\quad y\ge R .
$$

For each prescribed $y\ge R$, the coexistence parameters $t_*, b=y(1+e^{t_*})/(1+Re^{t_*})$ give one action on all volumes with head slope $(\log W)'(1)=y$. It has the same group, dimension, compact link measure, lattice symmetries and centre translations, an increasing positive one-plaquette weight, positive character coefficients, both site and link reflection positivity, zero remainder outside its one-plaquette action, and $e^{-yd}\le W(1-d)/W(1)\le e^{-yd/R}$. The normalized weight differs from $e^{-yd}$ by at most $2^{15}R^{-3/4}$. W guarantees a prescribed bound $C y^{-\theta}$ on a fixed large-deficit interval once $y$ exceeds the sufficient parameter-dependent threshold in lines 184–192, as corrected in WC, lines 43–48.

The separated plaquette reading is specifically the posterior probability of the stiff label,

$$
 f_p=h(1-x_p),\qquad h(d)=\frac{e^{t_*-(R-1)bd}}{1+e^{t_*-(R-1)bd}} .
$$

The two translation- and orientation-invariant link states have means $e_1\ge3/4,\ e_2\le1/4$ for this reading. The kink is in the label fugacity $t$ **at fixed $b$**. The sources establish neither distinct means of $x_p$ itself nor pointwise clustering of these two components. The finite tori balanced by varying $t_d,b_d$ have their own variance bound (W, lines 203–213). The strict seed failure recorded in W, lines 163–171 and WC, lines 71–75 concerns the **full** transfer trace.

**PROVED here from the checked construction.** The phase construction uses limits of periodic reflection-positive laws as $t\to t_*$, so the reflection inequalities for bounded continuous half-space tests pass to each state. Applying (13) to plaquettes tangential to a site reflection gives a lower bound $w(1-w)/4$ at arbitrarily large mirror distances, without a clustering assumption. This establishes failure of reflected clustering for $h$. The calibrated pure-Wilson pressure comparison remains open.

**PROVED (crossing test on the actual coexisting action).** The same positive grouping applies to W. For $m_W=W(-1)>0$ and $a=|t_p|$, monotonicity gives three nonnegative terms,

$$
 W(t_pz_p)=m_W+[W(-a)-m_W]+[W(a)-W(-a)]\mathbf1_{\{z_p=\tau_p\}} .
$$

Use the last two terms as active marks. Draw the two exterior pin laws from the *two different coexisting states*. Conditional on the pins, the interior actions agree. The exchange in (9) therefore gives $|e_1-e_2|\le(\sup h-\inf h)\mathbb P_{\mu_1,\mu_2}(C)$. Since $0\le h\le1$, this crossing has probability at least $1/2$ at every radius. Thus W supplies the exchange identity and violates the small-crossing premise for these phase-induced pins. A comparison of two periodic boxes of the fixed W action uses other pins. W and WC supply no charged two-point decay that could be inserted into a spin inequality.

**PROVED (where the actions differ).** Every positive class weight has the two-point disintegration

$$
 W(z_p t_p)=\sqrt{W(t_p)W(-t_p)}\,e^{J_W(t_p)z_p},
 \qquad J_W(t)=\tfrac12\log[W(t)/W(-t)] . \tag{14}
$$

For the homogeneous Wilson action $J_W(t)=st$ and the prefactor is constant. For W, $J_W(t)$ has the sign of $t$. Conditioning also on the face labels gives fields $bt_p$ or $Rbt_p$. Sewing integrates those labels with their Wilson weights. After summing the labels, write $W(x)=c_1e^{bx}+c_2e^{Rbx}$. The square of the prefactor in (14) is $c_1^2+c_2^2+2c_1c_2\cosh((R-1)bx)$, which varies with $|x|$. The odd log-ratio at coexistence is also nonlinear. Line 201 of W gives $d_*=t_*/((R-1)b)<1$, so $c_1=e^{-b}\ne c_2=e^{t_*-Rb}$. A linear odd log-ratio $J_W(x)=kx$ would make $e^{-kx}W(x)$ even. Independence of distinct real exponentials would then force $k=(1+R)b/2$ and $c_1=c_2$. Independently, W, lines 194–201, finds $(\log W)''\ge y^2/16$ at the crossover, while $(\log W_{\rm Wilson})''=0$ everywhere. Fixing the slope matches neither the full quotient law nor the release calibration.

**CITED measurement, with an exact conditional-law check.** In the fundamental–adjoint model the face weight is proportional to $\exp[\beta_F x+\beta_A(4x^2-1)/3]$. Thus its $J_W(t)=\beta_Ft$ is *identical* to ordinary Wilson at $\beta_F$. Its even prefactor in (14) tilts the quotient and the sewn pins. At nonnegative couplings it has link reflection positivity. The fundamental and adjoint characters are $2x$ and $4x^2-1$, and products of their nonnegative exponential character expansions have nonnegative coefficients. Rinaldi and collaborators measured hot/cold fundamental-plaquette branches on finite tori, including at $\beta_A=1.50$. That observed mixed-action transition supplies a comparison for the exact conditional field, with no proof here of infinite-volume coexistence. The proved coexistence witness above is the two-stiffness weight W. [Rinaldi et al., §2, Figs. 1–2, pp. 2–3](https://arxiv.org/pdf/1212.0635#page=3).

| Tool | Hypotheses used and conclusion supplied | Full implication tested and its outcome |
|---|---|---|
| Conditional sign comparison, **PROVED** in §2 | At fixed quotient, absolute fields dominate every single sign monomial. If the signs of the fields are a link coboundary, relifting makes the free sign model ferromagnetic. | “Every Wilson environment in support can be relifted to positive fields, hence every conditional physical plaquette pair has nonnegative covariance” fails on the free cube (3). The absolute comparison survives. |
| Reflection positivity, **CITED** in CB, lines 58–79, with **PROVED** applications (11), (13) | Site reflection gives reflection Schwarz and the site chessboard. Link RP gives a positive transfer. For a reflected pair centering gives a lower bound of zero. | “These properties, centre symmetry, a prescribed slope and the stated rough-face tail imply clustering of every neutral plaquette reading in every invariant Gibbs state” fails for the mixture of W, already for $h$. |
| Spin to even energy, **CITED** | In the zero-field pair Ising ferromagnet, $G_{ij}=\langle\sigma_i\sigma_j\rangle$ gives $0\le\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)\le G_{ac}G_{bd}+G_{ad}G_{bc}$. This follows from GKS and the nonpositive fourth cumulant. [Lebowitz, (1.1), (1.5), p. 91 remark (i)](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf#page=5). | With decaying $G$ **in that model**, the bound gives decay of the bond-energy covariance. Neither cube nor coexistence refutes this implication. The gauge comparison would require a matching pair model, control of its two-point functions and a bound on the quotient contribution. These remain additional hypotheses. |
| Two-copy crossing, **PROVED** (8)–(12) | A positive factorization of the entire Wilson weight and exchange of both link fields on isolated components give (9). | “The ordinary Wilson law on the prescribed tori makes the integral of this crossing at most $1/(12q^4D^4)$ at arbitrarily late $j$” fails by (12). With that premise, the implication to pressure in (2) remains valid. |
| Normalized wall response, **CITED** in E, lines 76–95, 116–175 | For the pinned Wilson cube in E the nontrivial wall-spin trace fraction obeys $p_\partial\le2H$. Excited wall singlets lie in $p_{00}$. | “On a class closed under wall-trivial tensor factors, $H\le1/8$ forces an order-one untwisted cubic defect” fails for E's spectator with $H=0$. The pure Wilson pressure in (1) can still be accessed by an estimate using its full action. |

## 6. The remaining Wilson estimate and the role of the centre

**PROVED reduction with a GUESSED bound.** On the late tail $\beta_j>s_0$, let $X=x_p(U)-x_p(U')$ and $\varepsilon_n=12(A_0/B_0)q^4D^4s_0\,2^{-(n-1)}$. Equations (1), (9) and (10) give $|\Phi_{s_0}|\le\varepsilon_n\to0$. In pressure units it is enough to prove, for arbitrarily late indices on the fixed witnesses,

$$
 6q^4D^4\int_{s_0}^{\beta_j}
       \mathbb E_{\rm sew}^{D,qD}[X\,\mathbf1_{C_j(s)}]\,ds
       \ \le\ 1-\varepsilon_n . \tag{15}
$$

The superscript denotes the product of the two torus laws, with all pins integrated as in (4). The exact consumer allows $(q-1)/81-\Phi_{s_0}$ on the right. The left side equals $\Phi_{\beta_j}-\Phi_{s_0}$. Thus this rewriting locates the missing signed estimate, and (12a) rules out obtaining it by integrating the absolute plaquette difference on this event. A positive probability of a barrier in an auxiliary sign system would enter only with an exchange or comparison for the whole Wilson insertion, its sewn probability of failure, and a rate giving this pressure budget.

**PROVED for SU(2).** The central element $-I$ acts by a scalar minus sign in the fundamental representation. Its link translations preserve Haar measure and commute through the plaquette word. This supplies the independent binary fibre before weighting, the coboundary $z_p$, the lift-invariant cube product, and the affine consistency test in (8). The centre enters the target separately via $P_0$, the spatial electric-flux projection. The unsigned part of the exchange proof works even for the two-term decomposition $e^{-s(1-x)}=e^{-2s}[1+(e^{s(1+x)}-1)]$. A shared identity can therefore be a valid step, as (10) demonstrates.

**CITED group structure, PROVED exchange, ARGUED replacement.** For compact $G_2$, the centre is trivial and the defining real representation has dimension seven. The centre projector is the identity on the gauge-invariant space. Taking $x_p=\operatorname{Re}\operatorname{tr}_{7}(U_p)/7$ in the two-term decomposition gives the same exchange proof and strong-coupling bound. There is no central binary lift whose face signs could supply (5) or the $F$-mark. An open substitute is a direct estimate of the signed, sewn plaquette response on the left of (15), or of a centred gauge-invariant insertion against its distant reflection, uniform on a specified $G_2$ physical-scale trajectory. Any claimed $G_2$ gap would need its own calibrated consumer. The SU(2) fibre comparison remains a theorem for SU(2). [Holland et al., §2, centre and fundamental representation](https://arxiv.org/pdf/hep-lat/0302023).

## No-Go Discipline Gate

| Scope check | Finding |
|---|---|
| N1. Family actually tested | **PROVED.** All lifts of the exhibited open set fail the unfrustrated-cube test. For (8) with all nonempty marks active, both the crossing price in (2) and the absolute insertion in (12a) fail along every stated calibrated sequence. |
| N2. Relation between failures | **PROVED.** Equations (8)–(9) bypass the local sign obstruction. Equation (12) refutes the remaining unsigned estimate even after that repair. Equation (12a) also tests the repair that retains the actual insertion magnitude. The signed pressure in (15) suffices for this route. |
| N3. Hypotheses | **PROVED scope.** The chessboard step needs full, homogeneous, even periodic tori. The exchange needs the same action on the common interior and constant double-empty faces. Component clustering suffices for the limit in (13). Component reflection positivity suffices for its reflected lower bound. |
| N4. Matching witnesses | **CITED.** W and WC distinguish the reading $h$ in (13). E, lines 129–175, tests wall-blind products. Neither comparison decides (15). Its unsigned replacement is tested directly on Wilson in (12). |
| N5. Resolution | **PROVED.** The one-cell obstruction concerns conditional signs. Equation (7) concerns one two-cell orbit. Equation (12) concerns a specified positive event on a whole periodic torus. Each has its own quantifiers. |
| N6. Partial closure | **PROVED.** The $N$-term restores the full exchange. Equation (11) bounds joint defect probabilities on sewn tori. Equation (10) pays for the prefix from Haar. |
| N7. Strongest escape | **ARGUED.** Keep $X$ on the crossing in (9). Exact exchange removes all disconnected contributions, and the two nearly ordered replicas may have cancelling central readings on their connected components. The test of such an estimate is the signed integral (15). |
| N8. Earlier comparison | **CITED.** E, lines 314–351, 374–395, also identifies cancellations between actual pin laws lost by worst-pin oscillations. Its small mixed-coupling interval demonstrates that an extra Wilson estimate can close a restricted pressure comparison. It leaves the calibrated homogeneous endpoint open. |

## Source and verification record

All repository sources below refer to `0c5dda853`. Their line numbers in the text refer to this revision.

| Key | Repository-relative source |
|---|---|
| P | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-purity-crux-card.md`, lines 10–32, 38–53 |
| C | `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-term/GapChain/CubicSeed.lean`, lines 143–172, 203–226 |
| S | `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean`, lines 298–309 |
| Wilson normalization | `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Wilson.lean`, lines 121–129, 144–161 |
| E | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-exit-check-astra62.md`, lines 74–95, 116–175, 269–288, 314–395 |
| W | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md`, row 1953, lines 19–45, 104–171, 184–213 |
| WC | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62-check-opus.md`, row 1958, lines 13–20, 33–48, 50–88, 172 |
| CB | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-middle-fable-check-astra62.md`, row 1917, lines 58–79 |

**CHECKED by the author, by hand.** The cube orientation follows from the diagonal one-parameter subgroup. The sign comparison, both sewn normalizations, the replica exchange, the reflected-cell and planar boundary estimates, and the phase covariance are written arguments. None uses a finite enumeration or a numerical fit. The new arguments await independent review.

**CHECKED by the author (verification limit).** The optional integer orientation and edge-incidence replay is `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-negpos/Cube.lean`. SSH returned exit status 255 with `Operation not permitted`, before the required 40% free-memory check. The Lean 4.36.0 job did not start. Both theorems request `#print axioms`, and no kernel output was produced. No numerical job was used.

RESULT: PROVED by hand, a sewn positive comparison controls the ordinary periodic neutral plaquette at strong coupling, and joint frustrated cubes obey (11). A single cube defeats uniform ferromagnetic relifting. Even the absolute plaquette difference on a crossing fails the calibrated pressure budget by (12a). The first unproved Wilson step is the signed two-volume pressure estimate (15).

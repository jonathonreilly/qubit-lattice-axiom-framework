# CR214. The entire normalized heat from two sparse observations

26 December 2026 UTC. Working argument conditional on the local pin and cell estimates used in [WA208 §§1–3](wall208.md). Use that note's stationary isotropic Wilson SU(2) law including the temporal links, probability Haar and both spatial half weights, with spatial size $s$ and actual ground state transform $P$. No coupling or period is inferred from data.

## 1. The comparison

Write $X=X_0$, $Y=X_d$ for **whole** spatial rows. Read only the grid walls of WA208 in two disjoint time intervals $[0,h]$, $[d-h,d]$, $d>2h$. Denote these observations by $A,B$. Include spatial wall edges in the closed intervals and temporal wall links with both ends inside. The two grids may be translated independently. Use WA208's divisibility and size hypotheses and $2\le r\le \beta^{1/24}$, $a=\beta^{5/6}$, large $\beta$, $h\ge C\beta^2$. Require also $h\exp(-C r^3a)\ge C$ with sufficiently large absolute constants, as used in (4). The walls occupy $O(1/r)$ of the links in each interval. Put
$$
 D=C s^3\exp[-c h\exp(-C r^3a)],\qquad \eta=e^D-1 .
$$
Use regular conditional laws under the **same** stationary measure $\pi$. Then
$$
 R(dx,dy)=\int\pi(da',db')\pi(dx\mid A=a')\pi(dy\mid B=b'),
 \qquad e^{-D}\pi_{XY}\le R\le e^D\pi_{XY}.                   \tag{1}
$$
Thus a real resampling gives a relative estimate even for rare events. There is no claim of uniformity at every fixed wall history.

Let $K$ be conditional expectation between the two observed histories and $H_t=\|P^t\|_{2,c}=(\operatorname{Tr}P^{2t}-1)^{1/2}$. The subscript $c$ denotes centering and $2$ the Hilbert–Schmidt norm. Include the full spatial row space here. Independent row gauge transformations kill the extra nongauge directions of $P$ in one step. Then
$$
 H_d-\eta\sqrt{1+H_d^2}\le
 \|K\|_{2,c}=\sqrt{\chi^2(\pi_{AB}\Vert\pi_A\otimes\pi_B)}
 \le H_{d-2h}.                                                   \tag{2}
$$
Indeed $R$ has the same marginals and factors through $K$ with two conditional contractions. Take the centered triangle inequality using (1) before integrating the squared error. Conversely the ordinary row Markov property factors $K$ through $P^{d-2h}$. The noncentered bound $1+H_d^2\le e^{2D}(1+\|K\|_{2,c}^2)$ follows directly. If the endpoint spaces are identified, (1) also compares any integral of $|f(x)-g(y)|^2$ within the same factors, even for tests normalized after arbitrary prior waits. There is no need for a lower overlap.

At $L=s/m$, $2d\sim C_*m\log L$, $\beta\asymp\log m$, choose $h=\lceil C_J\exp(C r^3a)\log L\rceil$ with constants large enough for $D=O_m(L^{-J})$, any prescribed fixed $J>0$. Take the spatial limit first. The fraction $h/d$ then tends to zero in refinement since $r^3a\le\beta^{23/24}$. Use admissible sizes, for instance $s$ multiples of $r+1$, with $r$ tending to infinity. An absolute squared upper $L^{-\gamma+o(1)}$ on the middle of (2), $2J>\gamma$, gives the same upper on centered heat. The largest ratio then gives norm at most $e^{-\gamma T/C_*}$ at every fixed physical increment $T$ in the iterated limit. For the weaker logarithmic hypothesis of [GA30](activation30.md) use the noncentered comparison and retain that note's separate matching, probe and vacuum conditions. This reduces the spatial observations at a vanishing fractional shift of the period. It does not establish either upper.

## 2. Odds at fixed private endpoints

Use one interval. Call a cell bad as in WA208 §2, using $n=\lfloor h/4\rfloor$ steps in the middle third. For **either** interval, and even conditional on $X=x,Y=y$,
$$
 \Pr(I\subseteq\mathcal B\mid x,y)\le\exp(-c n a |I|)          \tag{3}
$$
for every list of distinct prescribed cells. To check this change of conditioning, in WA208 §2 all the enlarged boxes for a color lie strictly inside the strip's surrounding interval and avoid both full pins. Condition on their exterior, which includes both pins, before applying that argument's uniform pin bound. The covering, color count and bounded face multiplicity are unchanged. In the small-side case condition first on the two spatial rows just outside the middle strip. The conditional interior law no longer reads either distant pin. This proves (3) under exactly the local estimates in that argument. Neither the other wall history nor an arbitrary conditioning **inside** the enlarged boxes is allowed in (3).

At fixed walls consider a single private cell bridge kernel $H(u,v)$ between the private end rows of that interval. Assign all purely endpoint factors to either exterior. Write
$$
 Q=H(u,v)H(u',v'),\qquad Q'=H(u,v')H(u',v).
$$
On every cell $|\log(Q/Q')|\le C\beta r^3$. Indeed cut across one interface and exchange the later halves. Only $O(r^3)$ temporal faces change and their individual action ranges are $2\beta$. For a good cell we claim uniformly
$$
                |\log(Q/Q')|\le C\exp[-c h e^{-C r^3a}]         \tag{4}
$$
when $h e^{-C r^3a}$ exceeds a sufficiently large absolute constant. Only this range is used.

Give the two assignments of the terminal pins weights $Q,Q'$, fixing the initial assignment. Fix reference orders at **both** endpoints independently of the realized assignment, so the terminal sign is positive exactly for the $Q$ assignment. Split both paths into blocks at the $n$ interfaces as in WA208 §3, with the translated temporal links in the earlier block. The axial frame transformation preserves the temporal Haar integrals and fixes every boundary frame. Given unordered pairs of blocks, the initial sign is fixed and the terminal sign is **free**, since both assignments were included. The product of the aligned weights is unchanged by reversing both signs at an interface, as is the product of the crossed weights. The sign increments are therefore independent with means $\tanh K_j$ for the couplings of WA208. Equivalently sum over the two assignments per interior block and over the terminal assignment, with the initial block held in order. This yields
$$
 \frac{Q-Q'}{Q+Q'}=E\prod_{j=1}^n\tanh K_j .
$$
Repeated endpoint values give ratio one directly. No endpoint probability lower bound enters. The framed deterministic inequality $\sum|K_j|\le C r^3(S_1+S_2)$ and the good-cell bound $E e^{S_i/2}\le e^{Cna}$ in WA208 §3 apply after conditioning on the private rows at the two ends of the middle strip. They are uniform in those pins and hence survive both outer assignments. Except on probability $e^{-cna}$, at least half the $|K_j|$ are at most $C r^3a$. Thus the mean product in absolute value is at most $C\exp[-c h e^{-C r^3a}]$. In the stated range it is below $1/2$, giving (4) by the inverse hyperbolic tangent.

## 3. Reassemble under the correct law

This is the open time law. Before conditioning, the raw path density across $d$ steps is the product of the $d$ Wilson step weights, each with two spatial half weights, times the two positive Perron factors at the ends and the inverse $d$th power of the Perron value, with the Perron vector normalized in row Haar. All time links are included in the path. This follows by telescoping the stationary conjugations. A thermal circle would introduce an additional coupling between the outside endpoints. For fixed wall data $A$, private bridges between the two ends of the first interval factor by cell. In particular the absolute log cross ratio of the conditional kernel between $X$ and the rest from time $h$ onwards is bounded by
$$
 d(A)=C s^3\exp[-c h e^{-C r^3a}]+C\beta r^3 |\mathcal B(A)|.
$$
The initial ground weight and any terminal factors cancel in cross ratios. With a wall fixed at the initial row use only its compatible private variables. The same statement for $B$ holds in reverse time. Integrating against positive measures on each side preserves a cross-ratio bound by multiplying out four factors and integrating the pointwise inequality. In particular the conditional law of $X$ given $A,B,Y$ is between $e^{\pm d(A)}$ times its law given $A$. One can see this by normalizing two columns of the private kernel, whose ratio then lies between these factors, and taking mixtures. Similarly $Y$ given $A,B$ is between $e^{\pm d(B)}$ times its law given $B$.

Consequently the ratio of the resampled law on $X,A,B,Y$ to the true law is between $e^{\pm(d(A)+d(B))}$. To drop $A,B$ average this ratio under the **true** posterior given $x,y$. For either interval (3) gives
$$
 E[e^{2C\beta r^3 |\mathcal B|}\mid x,y]
 \le (1+(e^{2C\beta r^3}-1)e^{-cna})^{s^3}
 \le \exp(C s^3 e^{-c'na}).
$$
Expand the product over distinct cells for the first inequality. For the second use $\beta r^3=o(na)$ in this range. Cauchy–Schwarz pays for the two intervals without requiring independence. The reciprocal lower follows from $E e^{-Z}\ge1/E e^Z$. Enlarging constants proves (1) in the range of (4).

## 4. Discrimination

A hidden sign with transfer ratio $e^{-1/(mL^2)}$ contributes $e^{-2d/(mL^2)}$ to the centered heat. If the sign is retained among the walls, (2) forces the test to fail even if the visible coordinates are all massive. If erased, the approximation (1) fails on the sign with opposite endpoints. A rare variant has stationary probabilities $(1-\varepsilon,\varepsilon)$ and transition $\lambda I+(1-\lambda)\Pi$ with $\Pi$ stationary refresh. For $\lambda=e^{-1/(mL^2)}$ deleting the sign changes total variation by $2\varepsilon(1-\varepsilon)\lambda^d$ but loses exactly $\lambda^{2d}$ of its own centered heat for every $0<\varepsilon<1$. Thus closeness of bounded tests would not suffice. The soft oscillator cube in GA30 violates even its logarithmic criterion and cannot be hidden with the pointwise distortion in (1).

The unresolved estimate concerns the joint density of the **two retained histories**. Repeated conditioning on further grids needs bounds on their induced conditional laws, since (3) permits the two endpoint pins but need not survive a previously revealed interior. A useful next test is whether one can thin the two observations successively while the sum of the log distortions remains $O_m(L^{-J})$. Reverse course if the necessary pin estimates see an already revealed dense frame in the middle strip. No interacting upper, construction, nonzero calibration or vacuum theorem follows.

## 5. Replication and primary comparison

One computational reading has an explicit cost. In total let $q$ be the number of observed links in $A,B$. Partition each copy of SU(2) into measurable cells of chord diameter $\delta$ or less and Haar mass $\ge c\delta^3$, $0<\delta\le1$, using Voronoi regions of a maximal $\delta/2$-separated set. On a pair of product bins the density $f=d\pi_{AB}/d(\pi_A\otimes\pi_B)$ has log oscillation at most $C q\beta\delta$. Indeed changing one link with the others fixed affects just its six plaquettes in the full stationary Gibbs specification. This persists on integrating any exterior. Equivalently include one step of stationary padding beyond each observed end before varying links. Let $Z_\delta=\sum_{ij}p_{ij}^2/(p_i p'_j)$ for joint and marginal bin probabilities. Conditional variance within bins gives
$$
  0\le1+\|K\|_{2,c}^2-Z_\delta\le(e^{Cq\beta\delta}-1)^2 Z_\delta .
$$
For two independent draws from the actual **joint** law, score $1/(p_i p'_j)$ when both land in bin $(i,j)$ and zero otherwise. With exact marginal probabilities this has mean $Z_\delta$ and second moment at most $M Z_\delta$, $M=(e^{12\beta}/(c\delta^3))^q$, by the single-link conditional lower bound. Thus $\lceil M Z_\delta/(\xi u^2)\rceil$ independent pairs suffice for additive accuracy $u$ with failure probability $\xi$ by Chebyshev, or replace $Z_\delta$ by $M$. This is a cost with independent samples and known marginal masses. Rare-state control explains why bounded-test closeness cannot simply replace the collision comparison.

For an independent comparison with no good-wall hypothesis, let the private links in the two intervals consist of the same set of $k$ spatial edge columns, chosen so no two share a spatial plaquette, and observe everything else there, including the time links. The stepped private kernels factor by column. On each column the one-step absolute log cross ratio is $\le4\beta$ because only the single temporal plaquette couples consecutive values. Narrowing to a fixed wall path leaves positive one-variable factors. A product of $h$ such kernels has absolute log cross ratio at most $4\operatorname{atanh}((\tanh\beta)^h)$. Consequently (1)–(2) hold in this alternative geometry with $D=8k\operatorname{atanh}((\tanh\beta)^h)$. This can be costly when $m e^{-2\beta}$ fails to grow and the observed fraction here need not vanish.

The last product estimate is the mechanism in Samuel N. Cohen and Eliana Fausti, [Hyperbolic contractivity and the Hilbert metric on probability measures](https://arxiv.org/pdf/2309.02413), 13 November 2024 text, Definition 2.5 and Theorem 2.6, (7)–(8), pp. 5–6. Their theorem uses a real locally convex space with a proper closed convex cone and a linear map preserving nonzero cone elements. It contracts $\tanh(\mathcal H/4)$ by its image diameter in that distance, where $\mathcal H$ is Hilbert projective distance. Here is the needed argument directly. For positive functions $f,g$ on one column let $m_0\le f/g\le M_0$ be the extremal ratios. For the next kernel $T$ put $u=T(f-m_0g)$ and $v=T(M_0g-f)$. Unless the ratio is constant, $u/v$ has range in $[a_0,a_0 e^{4\beta}]$ by integrating the kernel cross-ratio bound. Now $Tf/Tg=(M_0 u+m_0 v)/(u+v)$. The ratio of its extreme values is bounded by maximizing
$$
 \frac{(M_0 a_0 e^{4\beta}+m_0)(a_0+1)}
 {(a_0 e^{4\beta}+1)(M_0a_0+m_0)}
$$
at $a_0=e^{-2\beta}\sqrt{m_0/M_0}$. Taking the hyperbolic tangent of one quarter the log gives at most $\tanh\beta$ times the same function of $M_0/m_0$. Start at two columns of the first kernel. This proves the stated product estimate without a citation premise. The sparse wall estimate (4) uses the two-copy bridge with action control in place of charging all possible configurations the one-step worst case.

[Exact binary diagnostic](critic214.py) checks the open transfer, free terminal sign, two separated wall readings, normalized heat and rare hidden state. The first run evaluated the signed product in the sampled terminal order and failed. Fixing a common terminal order corrected the check. No numerical evidence for a Wilson upper is inferred.

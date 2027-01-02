# Signed interaction of two replica cuts in the periodic SU(2) Wilson law

FINISH row 2272, Phase I. Source revision `d6286d10002cd77fc1e6aca07d882d9e07e710bd`. The dispatch is recorded in `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2355`.

**Target (from the brief).** On the cubic torus of lattice side $D$, bound twice the one-direction doubling cost $A_0=2\log Z(D^4)-\log Z(2D,D,D,D)$. The whole-cut allowance is $1/750$. All integrals use Haar probability, the Wilson vacuum factor and both replicas. A physical entrance requires a common bare coupling across volumes and a side fixed in physical units before refinement.

**PROVED below.** At the fixed isotropic coupling $\beta=0.816009492$, every $A_i\le1/1500$ for all sufficiently large integer $D$. The telescope $\Phi_2(D)=8A_0+4A_1+2A_2+A_3$ then gives $\Phi_2(D)\le1/100$. In the opposite direction, the cubic shape violates its allowance whenever $\beta\ge10^3D^3$. On the prescribed running families at fixed physical side $r=4$, the conditional response along each spatial link history and the total error in reducing the rest to local seam readings are summable with the explicit price (9). The signed response of those remaining readings is open.

## Two cuts on one Haar space

**PROVED.** Take direction $i$ as time, of period $n\ge3$. Write $\Sigma$ for the periodic transverse lattice, $V=|\Sigma|$, and $e=(x,y=x+\hat k)$ for a positive spatial link. A spatial link $U^b_{u,e}$ and a time link $H^b_{u,x}$ both belong to their **departing** vertex on sheet $b\in\{0,1\}$. At time step $u$ the latter arrives on sheet $b\oplus\epsilon_u$. Only $u=0,h$ can have a nonzero bit, where $h=\lfloor n/2\rfloor$. The oriented temporal plaquette based at $(u,x,b)$ is

$$
 H^b_{u,x}U^{b\oplus\epsilon_u}_{u+1,e}
 (H^b_{u,y})^{-1}(U^b_{u,e})^{-1}.                                      \tag{1}
$$

Both time links in (1) have the same departing sheet, including at a periodic wrap. Spatial plaquettes use just their own sheet. With unit quaternions, $B^b=(H^b_{u,x})^{-1}U^b_{u,e}H^b_{u,y}$ and $C^b=U^b_{u+1,e}$, the half trace in (1) is $B^b\cdot C^{b\oplus\epsilon_u}$. Thus the log-weight change at one positive edge, already summed over both copies, is

$$
 j_{u,e}=-\beta(B^0-B^1)\cdot(C^0-C^1),\qquad
 J_u=\sum_{e\subset\Sigma}j_{u,e},\qquad |j_{u,e}|\le4\beta.              \tag{2}
$$

Let $W_{00}$ contain every Wilson factor, including each $e^{-\beta}$. Define $Z(s,t)=\int W_{00}\exp(sJ_0+tJ_h)\,dH_{\rm all}$ with product probability Haar on every stored link. Write $\langle\cdot\rangle_{s,t}$ for expectation under this normalized density. Relabeling sheet $b$ at layer $u$ by $b\oplus d_u$ sends $\epsilon_u$ to $\epsilon_u\oplus d_u\oplus d_{u+1}$. This permutes the stored links and preserves Haar. Even parity gives two separate periods $n$, odd parity a single period $2n$. In particular $Z(0,0)=Z(1,1)=Z(n,\Sigma)^2$ and $Z(0,1)=Z(1,0)=Z(2n,\Sigma)$. Complementing the labels on the interval $1,\ldots,h$ also gives $Z(s,t)=Z(1-s,1-t)$.

**PROVED.** The scores are bounded on a finite product of compact groups. Differentiating the normalized integral, then integrating on the square, gives

$$
 \partial_t\partial_s\log Z=\operatorname{Cov}_{s,t}(J_0,J_h),\qquad
 \int_0^1\!\!\int_0^1\operatorname{Cov}_{s,t}(J_0,J_h)\,ds\,dt
 =2[2F(n,\Sigma)-F(2n,\Sigma)].                                         \tag{3}
$$

There is no mixed derivative of the action, even for $n=3$ where marks share a spatial layer. A function of either one of $s,t$ separately has zero corner difference. At fractional parameters the normalizer in (3) belongs to the joint measure on all link variables. In particular the two $H$ fields at the joins are still integrated. Taking the same vertex gauge on the two sheets at an arrival makes both possible wirings covariant. Each $H_x$ also occurs at all incident marked edges, so choosing independent frames on individual edges can prescribe incompatible values.

**PROVED (placements).** Set $j_{u,x}=\sum_{k\ne i}j_{u,(x,x+\hat k)}$. For each pair of orientations $k,l$, the double placement sum is $V$ times the sum over relative displacement $y-x\in\Sigma$ of the covariance with $x=0$. On the cube, the three choices of $k$ have equal sums against the entire opposite cut. Consequently the integrated signed response of one site is $2A_0/D^3$, and that of one oriented edge is $2A_0/(3D^3)$. Sufficient per-mark allowances are $1/(750D^3)$ and $1/(2250D^3)$ respectively. There is no extra replica or oppositely oriented plaquette factor. Periodic translations have no boundary loss. This argument counts coincident transverse coordinates on different cuts as genuine pairs.

## A lower bound in the full homogeneous Wilson law

**PROVED.** For every integer $D\ge3$ and $\beta>0$ on the cubic shape, put $[z]_+=\max(z,0)$. Then

$$
 m=\left[\frac17-\frac{54\log 2}{\beta}D^3\right]_+,\qquad
 2A_0\ \ge\ -2\log(1-m^2/2).                                             \tag{4}
$$

In particular $\beta\ge 10^3 D^3$ gives $m\ge1/14$ and $A_0\ge-\log(1-1/392)>1/1500$. By (3) this violates the integrated one-site allowance in the specified interpolation. At the single isotropic coupling $\beta=10^9$ the violation holds uniformly for every integer $3\le D\le100$. With $\beta=10^3D^3$ it holds at arbitrarily distant cuts. This proof covers a bounded side range at each fixed $\beta$. It keeps the vacuum and all electric characters.

**PROVED (one temporal face).** Write $u(g)=\operatorname{tr}g/2$, $w_b(g)=e^{-b(1-u(g))}$, $z_b=\int w_b\,dg$. On the spatial slice, let $M$ multiply by the square root of the product of spatial plaquette weights. Let $P$ average over vertex gauges and $K_\beta$ be the tensor product of the unnormalized one-link convolutions by $w_\beta$. Then $T=M P K_\beta P M$ has $\operatorname{Tr}T^d=Z(d,\Sigma)$ for integer $d\ge3$. Indeed, integration of the time links implements exactly the relative gauge average in the convolution kernel. Multiplication of the $d$ kernels places two half weights on each slice and retains its closing Haar average. We use the gauge-invariant Hilbert space with every spatial centre sector. Central convolution commutes with independent left and right translations of its argument.

The normalized one-link multiplier in dimension $j\ge1$ is $I_j(b)/I_1(b)$. It is positive and nondecreasing in $b$. One proof writes it as the product of $I_{k+1}/I_k$, $1\le k<j$. Each ratio is the mean of $x$ under the probability proportional to $e^{bx}(1-x^2)^{k-1/2}\,dx$ on $[-1,1]$, by integration by parts. Its derivative is the variance of $x$. The character expansion gives a positive trace-class convolution (the trace is its continuous diagonal integral), and $M,P$ preserve positivity in the sandwich. For derivations of the Fourier formula and the single-mark operator comparison see `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-wilsonentrance-astra62.md:39–55` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve4-astra62.md:216–225`. The underlying positive Wilson transfer is also described by [Lüscher](https://bib-pubdb1.desy.de/record/396349?ln=en).

Halving $\beta$ at one temporal plaquette replaces just one convolution in just one layer by $K_{\beta/2}$ on that edge. The new layer is bounded above, in positive-operator order, by $(z_{\beta/2}/z_\beta)T$, by the normalized multiplier comparison. Taking its trace against $T^{D-1}\ge0$ and applying Jensen gives, for any temporal plaquette $p$,

$$
 \frac{\beta}{2}\,\mathbb E(1-u(U_p))
 \ \le\ \log \mathbb E e^{(\beta/2)(1-u(U_p))}
 \ \le\ \log\frac{z_{\beta/2}}{z_\beta}
 \ \le\ \tfrac32\log2 .                                                 \tag{5}
$$

For the last step the Haar density of $y=1-u(g)$ is proportional to $\sqrt{y(2-y)}$ on $[0,2]$. Substituting $y=2v$ in $z_{\beta/2}$ bounds its integrand by $2^{3/2}$ times that of $z_\beta$ on $[0,1]$. Denote the resulting bound on the mean deficit by $\delta=3\log2/\beta$.

**PROVED (a charged observable at every coupling).** Choose a common base vertex in one slice. Let $H_1,H_2,H_3$ now denote its three spatial winding holonomies in positive coordinate directions. For each subset $S$ of the three directions let $Q_S$ be the ordered product of its holonomies, including $Q_\varnothing=1$. For distinct $S,S'$ put $O_{SS'}=Q_S\cdot Q_{S'}$. Conjugating at the base preserves this real observable, and $|O_{SS'}|\le1$. A centre flip across a spatial dual plane in any direction in $S\triangle S'$ reverses its sign. Such a flip commutes with $T$ since spatial plaquettes cross it evenly and simultaneous translation of the two ends of a temporal convolution leaves its kernel invariant.

For every configuration the eight $Q_S$ are unit vectors in $\mathbb R^4$. The positive matrix $G=\sum_S Q_S Q_S^{\mathsf T}$ has trace $8$ and rank at most $4$. Hence $\operatorname{Tr}G^2\ge8^2/4$. Subtracting the eight diagonal inner products and dividing by the number $8(8-1)$ of ordered distinct pairs shows that their mean squared inner product is at least $1/7$. After Wilson integration some fixed pair therefore has $\mathbb E O^2\ge1/7$. This uses neither an assumed distribution on flat connections nor a choice of centre vacuum.

**PROVED (propagation to half a period).** For this $O$ let $C(t)=\operatorname{Tr}(T^{D-t}O T^t O)/\operatorname{Tr}T^D$, $0\le t\le D$. Writing $O$ in an eigenbasis gives a positive sum of exponentials of affine functions of $t$, with coefficients $|O_{ab}|^2$. It is finite by the weighted arithmetic-geometric mean inequality and $\|O\|\le1$, and is convex. $C(0)=\mathbb E O^2$ and $C(0)-C(1)=\frac12\mathbb E(O(1)-O(0))^2$, where the latter expectation is on the ordinary periodic Wilson path.

The loop word for $O$ has at most $6D$ edge occurrences. Transport the upper slice back by the time links, including the common transport at the base. Replacing each spatial factor in the word by its transported partner changes its chord distance by at most the sum of their individual chord distances, by telescoping and bi-invariance. Each squared distance is $2(1-u(U_p))$ on that edge's temporal plaquette. This applies also to inverse edges and repeated occurrences. Cauchy–Schwarz on the list of occurrences and (5) yield $C(0)-C(1)\le(6D)^2\delta$. The secant bound for convex $C$ now gives

$$
 C(D/2)\ \ge\ C(0)-\tfrac D2[C(0)-C(1)]
 \ \ge\ 1/7-18D^3\delta .
$$

For odd $D$, the half power here is defined by the transfer spectrum. Only the one-step difference used a sampled time slice.

**PROVED (direction of the spectral inequality).** Let $\rho=T^D/\operatorname{Tr}T^D$, and $p_\pm$ be its probabilities of the two eigenvalues of the centre flip that reverses $O$. The sum of both is one. $O$ maps each parity into the other. In a joint eigenbasis with individual probabilities $p_a$, Cauchy–Schwarz gives

$$
 C(D/2)=2\sum_{a+,b-}\sqrt{p_a p_b}\,|O_{ab}|^2
 \le2\sqrt{p_+p_-}.
$$

Indeed the sums with weights $p_a$ and $p_b$ alone are bounded by $p_+$ and $p_-$, since $O^2\le1$. Thus $C(D/2)\ge m$ and $\operatorname{Tr}\rho^2\le p_+^2+p_-^2\le1-m^2/2$. The identity $e^{-A_0}=\operatorname{Tr}\rho^2$ proves (4). The inequalities use a charged test to give a **lower** bound on the response. Applying a trial Rayleigh quotient in the upper direction would drop competing states.

## A whole-cut upper bound at one coupling above the recorded strong interval

**PROVED using the cited strong-coupling certificate.** Take the single homogeneous isotropic coupling

$$
 b_0=816009490/10^9,\qquad \beta_\dagger=b_0+2/10^9=0.816009492 .
$$

At $\beta_\dagger$ the integrated response (3) tends to zero on each of the four shapes, uniformly for all sufficiently large integer $D$. In particular every $A_i\le 1/1500$ on that common side range. The increment above the recorded endpoint is small. It comes from an existing certified strict inequality and a uniform comparison over *all* representation dimensions.

**CITED (the quantitative input).** The recorded interval ends at $b_0$ on even rectangles of minimum side 26. A polymer is a set of plaquettes connected through links retained after a forest gauge choice. $M(S)$ sums the nonnegative character coefficients times the modulus of the completed Haar integral for each coloring of $S$. For $K=\sum_{p\in S} k_p$, $k_p$ being dimension minus one, the proof bounds each colored walk profile by $r_{\star}^K$ times geometric and visit factors, where $r_{\star}=I_2(b_0)/I_1(b_0)$. The visit factors use $t_0=1+b_0^2/24$. The walk enumeration and its discounts are calculated at a fixed price $x$, separately from the inequality $r_{\star} e^Y<x$ paying for $K$ strands. An elementary fundamental cube has weight $4r_{\star}^6$ and supplies a **lower** bound for the discount for counting it repeatedly. The constants $x,c,b=x^{14},Y$ throughout this section are exactly the ones in the certificate. In particular $c,b>0$ and

$$
 r_{\star}+\frac{1}{2\cdot10^9}<xe^{-Y}.
                                                                         \tag{6}
$$

The certified left side uses an upper bound for $r_{\star}$ and the right side uses the cubic Taylor lower bound for $e^{-Y}$. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:72`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-inner-astra62.md:17–19,66–77`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-walk85b-repair-astra62.md:188–199`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-walk85c-repair-astra62.md:153–176,204–206`, `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-walk85c-repair/Price.lean:11–21,62–74`, and the check in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-walk85c-repair-check-opus.md:119–134,173–189`. The prior kernel output for the margin, verbatim from `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-walk85c-repair/receipts.txt:47`, is

```text
'WalkRepair2186.Strong.margins' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**PROVED (absorbing the change of coupling).** Write $r_k(z)=I_{k+1}(z)/I_1(z)$, so $r_1(b_0)=r_{\star}$ in the preceding notation and the trivial multiplier is one. For $z'\ge z>0$,

$$
 r_k(z')\le (z'/z)^k r_k(z)\qquad(k\ge0).
$$

Indeed, with $v=z^2/4$, $I_{j+1}(z)/(z I_j(z))$ is one half the mean of $1/(m+j+1)$ with weights proportional to $v^m/[m!(m+j)!]$, $m\ge0$. Differentiation with respect to $\log v$ gives one half its covariance with $m$, which is nonpositive by pairing two independent draws. Multiply for $j=1,\ldots,k$. The same formula at $j=1$ gives $r_{\star}/b_0\le1/4$. Put $d=\beta_\dagger/b_0$. Then $d r_{\star}\le r_{\star}+(\beta_\dagger-b_0)/4<xe^{-Y}$ by (6).

To apply the certificate, dominate the new normalized coefficients by the positive sequence $d^k r_k(b_0)$. Every fixed-color, fully integrated majorant term acquires **exactly** $d^K$ under this replacement. The Haar integral and the dimensions are independent of the coupling. In the rooted estimate of row 2165, lines 66–77, this changes $r_{\star}^K$ into $(d r_{\star})^K$ with the *same* $t_0$ and visit factors. In the rooted exploration, the charge $e^{YF}$ for $F$ occupied faces is still paid by $x^K$ since $F\le K$, $Y>0$ and $d r_{\star} e^Y<x$. All upper walk sums, including repeated-visit and overlap discounts within those sums, are evaluated at the original $x,t_0$. The fundamental cube in the dominating sequence now has weight $4(d r_{\star})^6\ge4r_{\star}^6$, so the old lower discount on redundant cube offers is valid too. This verifies the two uses of the physical coefficients with their respective inequality directions. No continuity assumption on a signed activity is needed.

**PROVED (check directly on the Wilson coefficients).** One can also keep the actual coefficients throughout the rooted proof. Write $r(z)=I_2(z)/I_1(z)$ and $t(z)=z/(4r(z))=1+(z/4)I_3(z)/I_2(z)$. For $0<z\le1$, the Bessel recurrence gives $I_4/I_3=z/(8+zI_5/I_4)\ge z/9$ since $I_5/I_4\le z/10$. Applying the recurrence once more gives

$$
 t(z)\le1+\frac{z^2}{24+4z^2/9}.
$$

For $b_0\le z\le\beta_\dagger$, $54(z^2-b_0^2)\le108(\beta_\dagger-b_0)<(1/2)^4<b_0^2z^2$. Thus $t(z)\le t_0$, so the old visit factors dominate the actual ones at the new endpoint. At the same time $r(z)\le (z/b_0)r_{\star}$ by the ratio proof, and $r(z)\ge r_{\star}$ by the variance proof following (4). These are respectively the strand ceiling and the cube floor in the original argument.

It follows, with $E'(S)$ the retained links of $S$, that the actual majorants at $\beta_\dagger$ satisfy the same rooted inequality $\sum_{S\not\sim X} M(S)e^{a(S)+b|E'(S)|}\le a(X)$ as in row 2186, including self-incompatibility. Here $0\le a(X)\le c|E'(X)|$. We use it on even periodic rectangles of minimum side 26.

**PROVED (summing the true connected terms and their complement).** Set $h_p=w_{\beta_\dagger}(U_p)/z_{\beta_\dagger}-1$ and $\Xi_\Lambda(z)=\int\prod_p(1+z h_p)\,dH$. Put $R=e^{b/12}>1$ and $B=48c$. For $|z|\le R$ the activity of $S$ is $z^{|S|}\int\prod_{p\in S}h_p\,dH$, with magnitude at most $R^{|S|}M(S)$. Each face has a retained link, and each link meets at most six faces. Hence $|S|\le6|E'(S)|$ and (6) with the rooted inequality pays these markers. Integrating the forest by successive vertex Haar translations gives the same physical integral on every face set. Components with disjoint retained footprints factor. The exact gas identity with these separate face markers is in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-forest-astra62.md:15–19`.

For clarity, let $\zeta_S$ be the marked activity and $u_S=|\zeta_S|e^{a(S)}$. In a restricted polymer list, deleting $S$ gives the ratio $1+w$, where $w=\zeta_S$ times the ratio removing all neighbours of $S$ from the smaller list. By induction their deletions cost at most the sum of their $u$'s in absolute log. As $S$ itself is incompatible with $S$, $|w|\le u_S e^{-u_S}\le1-e^{-u_S}$. Thus the analytic log costs at most $u_S$ in this deletion, starting from the empty list. Summing gives $|\log\Xi_\Lambda(z)|\le\sum_S u_S\le B|\Lambda|$. For the last inequality charge each support to a retained link in it. For each such link $l$ choose an elementary cube $C_l$ containing it. Its six-face support is an admissible test in the cited forest proof, and all charged supports are incompatible with it. Their total $u$ is at most $a(C_l)\le12c$. There are at most $4|\Lambda|$ links. The logarithm here is its branch through $\Xi_\Lambda(0)=1$.

In the original Haar variables any disconnected face support with no shared link factors on every submask. Its mixed coefficient in the logarithm vanishes. At degree $k$ the connected terms use at most $k$ faces, with repetitions allowed. Anchor a face occurrence, retaining its orientation and dividing out the number of choices of anchor (equivalently use ordered cumulants with the Taylor factorial). A chain of at most $k$ incident faces has its vertices within $2k+2$ coordinate steps of the lifted root. For $4k+4<D$ this chart and all shared-link incidences agree on both comparison tori of minimum period $D$. Translation of the root then gives equal coefficients **per four-volume**. This argument includes roots at a coordinate seam. It uses physical links for the lift and thus permits different forest gauges on the two tori.

Set $k_0=\lfloor(D-5)/4\rfloor$ for even $D\ge26$. All terms through degree $k_0$ cancel exactly from the doubled log difference. Cauchy's coefficient bound prices *all* higher connected terms, including colliding footprints and windings, by a geometric tail for each volume-normalized log. As the full one-face constant cancels, for a starting rectangle $\Lambda$ on the four-shape path we obtain

$$
 0\le 2A_i\le H_i(D):=
 8|\Lambda| B\,\frac{R^{-(k_0+1)}}{1-R^{-1}},\qquad
 |\Lambda|=2^iD^4.                                                       \tag{7}
$$

This is an endpoint resummation of exactly the integral (3). The available slack on an even side is at least $1/750-H_i(D)$. The area factor is present also when (7) is expressed per marked site by dividing it by $V=2^iD^3$. Neither representation selects an electric sector.

**PROVED (uniform side range).** Equation (7) tends to zero uniformly along the tail of the even integers. It gives the same conclusion for odd $D$ by pressure monotonicity. Write $p_u=F(u^4)/u^4$. With all other sides fixed, the per-site log partition function decreases as any side increases, because $\log(\sum_a\lambda_a^n)^{1/n}$ decreases for a nonnegative transfer spectrum. Thus, for $E=2\lfloor D/2\rfloor$, $E\le D\le2E$ and $2D\le4E$ give

$$
 0\le\Phi_2(D)\le (D/E)^4[\Phi_2(E)+\Phi_2(2E)/16].
$$

The right side tends to zero by applying (7) to the two even telescopes. Each bracket $A_i$ in the odd telescope is nonnegative by the same transfer argument. This proves the claimed uniform integer side range at $\beta_\dagger$. The quantitative tail can be very long since $b=x^{14}$. This fixed-coupling statement uses the small excess in (6) only once and supplies no fixed physical side for a coupling tending to infinity.

An explicit common side range follows by taking $x=20065024/10^8$, $c=45458565/10^{10}$, $b=x^{14}$, $B=48c$, and

$$
 C_*=\frac{64\cdot24\, B\,5!\,96^5}{b^6},\qquad
 D\ge\max\{27,\lceil256\cdot1500\,C_*\rceil\}.
$$

Indeed $1-e^{-b/12}\ge b/24$ and $k_0+1\ge D/8$ for even $D\ge26$. Using $e^y\ge y^5/5!$ in (7) gives $H_i(D)\le C_*/D$ for every shape. The sum of the two even telescope bounds in brackets is at most $(15/2)(1+1/32)C_*/E\le8C_*/E$. Since $E\ge D/2$, the whole odd or even telescope is at most $256C_*/D$. Every $A_i$ is at most that telescope. Equation (7) gives a sharper side range through its exponential rate.

## Distant marked patches at running coupling

**PROVED (exact conditional split).** There is a positive enlargement of the *fractional* law in (3) in which every spatial link history can be integrated. For each spatial plaquette, in its own layer and replica, let $A,B$ be its two forward two-link paths. Its full Wilson factor is

$$
 e^{-2\beta}\int e^{w\cdot(A+B)}\,d\gamma_\beta(w),
$$

where $\gamma_\beta$ is centered Gaussian on $\mathbb R^4$ of covariance $\beta I$. For each path $U_1U_2$ use $a=U_1^{-1}w$, $v=U_2$ and
$e^{a\cdot v}=e^{-(|w|^2+1)/2}\int e^{z\cdot(a+v)}\,d\gamma_1(z)$. Both identities follow from the Gaussian exponential moment. Quaternion conjugation is real-linear, so the spatial links now enter the spatial factors only through linear fields at each link. Integrating the auxiliaries recovers exactly the original joint law and (2). This representation and the ordinary one-column estimate are in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-global-reform-max.md:382–390` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve7-astra62.md:48–59,76–86`.

Let $E$ comprise these auxiliary variables and **all** time links. Its marginal $\nu_{s,t}$ includes the integrals of every spatial history, with their partition factors. At fixed $E$, the *pairs* of spatial histories belonging to distinct edges $e$ are independent. Each pair has two ordinary chains between the cuts, with the exact two-copy interactions at the cuts, including both convex weights there. Write $m_{u,e}=\mathbb E_{s,t}(j_{u,e}\mid E)$. The law of total covariance gives

$$
 \operatorname{Cov}_{s,t}(J_0,J_h)=
 \sum_e\mathbb E_{\nu_{s,t}}\operatorname{Cov}(j_{0,e},j_{h,e}\mid E)
 +\sum_{e,f}\operatorname{Cov}_{\nu_{s,t}}(m_{0,e},m_{h,f}).             \tag{8}
$$

This is a calculation in the full exterior integral. In particular $\nu_{s,t}$ changes with both parameters. The first sum has one diagonal term per edge even when many different histories share a time link in their plaquette descriptions.

**PROVED (a price uniform in the exterior).** Put $q=\tanh\beta$, $\Delta_d=4\beta q^{d-1}$ for $d\ge1$. A single ordinary step on a fixed column has kernel $\exp(\beta u\cdot Rv+H\cdot v)$, with $R$ orthogonal and an arbitrary field $H$. Its four-point log ratio has absolute value at most $4\beta$. Positive endpoint factors have no effect on this ratio. For a product of $d$ steps the bound is $\Delta_d$, also in reverse time. To verify the contraction, give two input densities log-ratio oscillation $v_0$ and interpolate geometrically between them. At two outputs the derivatives of the log masses differ by at most $v_0$ times the total variation between two tilted input laws. If a tilt has max/min ratio $D_0$, scale it to $[1,D_0]$. With mean $z$ its TV is at most $(z-1)(D_0-z)/(z(D_0-1))$, by the chord bound for the positive part. Maximizing at $\sqrt{D_0}$ gives $\tanh(\log D_0/4)$. Here $D_0\le e^{4\beta}$. The first step bounds the oscillation between outputs of arbitrary input measures by $4\beta$, directly by integrating its cross ratio. Each further step contracts by $q$. This proof permits unbounded external fields of finite value, as occur in the Gaussian representation.

For $h\ge2$, fix $e$. The points at the two ends of each marked bond form two disjoint groups $Y,Z$ (both copies in each). After integration of the interiors the four open kernels between the groups have lengths $h-1,h-1,n-h-1,n-h-1$. Their total four-point log ratio is at most $2\Delta_{h-1}+2\Delta_{n-h-1}$. All other factors depend on just $Y$ or just $Z$, including the possibly strong fractional seam bonds. Thus the TV diameter of the conditional law of $Z$ as $Y$ varies is at most

$$
 k_{n,\beta}=\tanh\bigl((\Delta_{h-1}+\Delta_{n-h-1})/2\bigr).
$$

By (2) each score has oscillation at most $8\beta$. Covariance is bounded by one quarter the product of oscillations, applying this fact to the left score and the conditional mean of the right one. Consequently the absolute conditional covariance on that column is at most $16\beta^2 k_{n,\beta}$. The integrated absolute price of the **entire first sum of (8)** is at most $48V\beta^2 k_{n,\beta}$. For $n=3$ use $k_{n,\beta}=1$ from the score ranges. There is no separation saving for the shared layer there.

**PROVED (localizing the complementary sum).** Take $\ell\ge1$ with $2\ell+2\le h$. Define $\widehat m_{u,e}$ by integrating just the column pair on $[u-\ell,u+1+\ell]$, with independent free Haar end variables, the observed fields on that interval and the original fractional interaction at $u$. Conditional instead on any four end pins, the central bond distribution is the product of its own seam factor and four incoming messages. Changing a pin to the free-end input costs at most $\Delta_\ell$ in the oscillation of each log message. This holds for backward messages by transposition, with endpoint fields assigned as one-sided factors. The joint log-ratio oscillation on the central pair of slices is at most $4\Delta_\ell$. Mix over the actual end pins, including their correlations, to obtain

$$
 |m_{u,e}-\widehat m_{u,e}|\le8\beta\tanh(\Delta_\ell).
$$

Expectations of all these quantities below are taken in the unchanged marginal $\nu_{s,t}$. By Cauchy–Schwarz, replacing one conditional mean in a covariance costs at most $8\beta\tanh(\Delta_\ell)\,4\beta$. Both replacements cost at most $64\beta^2\tanh(\Delta_\ell)$. Define

$$
 R_\ell=\int_0^1\!\!\int_0^1
 \sum_{e,f}\operatorname{Cov}_{\nu_{s,t}}
   (\widehat m_{0,e},\widehat m_{h,f})\,ds\,dt .
$$

Equations (3) and (8) give the absolute, whole-cut estimate

$$
 |2A_i-R_\ell|\le
 E_\ell:=48V\beta^2 k_{n,\beta}
             +576V^2\beta^2\tanh(\Delta_\ell).                            \tag{9}
$$

Both placement sums were taken *before* asserting an absolute small error. The first term needs only $3V$ pairs. The second pays for all $(3V)^2$ pairs. An independently sampled marginal at the opposite cut would replace the remaining physical quantity.

**PROVED (overlaps and boundaries).** Each local reading uses only the fields on the spatial faces incident to its edge and the temporal links at its endpoints, within its collar. Its transverse support lies within coordinatewise distance one of its base, using periodic distances. For a fixed left orientation and base, at most $3\prod_{j\ne i}\min(5,L_j)$ right edges can overlap this transverse neighbourhood. Each contributes at most $16\beta^2$ in absolute covariance. Summed over the $3V$ first marks, the crude absolute price of all projected overlaps is $144V\beta^2\prod_{j\ne i}\min(5,L_j)$. Equation (9) retains these pairs, so it pays no discarded-overlap error. The two time collars are disjoint. Each ordered orientation pair and each relative offset has exactly $V$ translates. There are no discarded boundary patches, hence zero boundary error. For comparison, tiling a cubic face by boxes of side $b'\mid D$, $b'\ge2$, and dropping a one-site rim loses at most $6V/b'$ anchor sites per face. Dropping ordered pairs with a rim anchor on either face would cost up to $9(12V^2/b')16\beta^2$ by the raw range bound. Such a tiling is unnecessary in (9).

**PROVED (return to ordinary link variables).** Given the complete original link configuration $U$ of the two sheets, the auxiliary variables at distinct spatial plaquettes are independent. Their conditional law at a plaquette depends only on its four links. The time links in $E$ are then fixed. Thus for $g_{u,e}(U)=\mathbb E(\widehat m_{u,e}\mid U)$ the disjoint time collars give, exactly,

$$
 R_\ell=\int_0^1\!\!\int_0^1 \sum_{e,f}
       \operatorname{Cov}_{s,t}(g_{0,e}(U),g_{h,f}(U))\,ds\,dt .           \tag{10}
$$

These functions are bounded by $4\beta$ and have the same transverse footprint as above, measured in vertices. Equation (10) integrates every exterior link in the true joint Wilson law. It identifies precisely what a correlation estimate for the remaining patches would have to bound.

For a specified pair the proof also gives the pointwise, uniform-in-$s,t$ error

$$
 \left|\operatorname{Cov}_{s,t}(j_{0,e},j_{h,f})
       -\operatorname{Cov}_{s,t}(g_{0,e},g_{h,f})\right|
 \le {\bf1}_{e=f}\,16\beta^2 k_{n,\beta}
       +64\beta^2\tanh(\Delta_\ell).
$$

For one oriented first mark against the entire opposite cut, the corresponding error is at most $16\beta^2k_{n,\beta}+192V\beta^2\tanh(\Delta_\ell)$. Summing the $3V$ first marks recovers (9). The unconditioned local covariance is present on the left even for disjoint projected footprints.

## The physical meshes and the remaining allowance

**CITED (bare inputs).** In the October construction the single-plaquette energy uses the normalized defining trace. On the selected family the running estimate holds simultaneously in the period, with $\beta_{N,P}/\log(1/a_N)\to c_*=11/(3\pi^2)<1/2$ for defining SU(2). In this color normalization the adjoint Casimir is $8$: the physical metric is $-\operatorname{ReTr}(XY)/2$ and the trace of $\mathrm{ad}_X\mathrm{ad}_Y$ on traceless matrices equals $4\operatorname{tr}(XY)$, by expanding left and right multiplication. The slope is $11 C_A/(24\pi^2)$. We use the stated family and running law as inputs. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-couplingwin-astra62.md:11–15,84–86`, [Wilson density, lines 21–38](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L21-L38), [uniform running, lines 13–30](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Pert/Asymptotics/RawAxis.lean#L13-L30), and [the selected slope, lines 13–25](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/HierarchyBridge.lean#L13-L25).

**PROVED from the bare inputs.** Fix $r=4$ in physical units before refinement and fix the increasing refined period order. For each $P\ge4$ in that order take $D=4/a_N$, $X=P/a_N$. Eventually $3\le D\le X$, $a_N D=r$. Use $\beta=\beta_{N,P}$ on the original, doubled and all intermediate rectangles, with $n=D$, $V=2^iD^3$. For any fixed $\kappa$ strictly between $c_*$ and $1/2$, eventually $\beta\le\kappa\log D$ uniformly in $P$. Choose

$$
 \ell=\left\lceil 1+ e^{2\beta}(\log D)^2\right\rceil.
$$

Then $\ell=o(D)$, $2\ell+2\le h$ eventually, and $a_N\ell\to0$. Since $\log(\tanh\beta)\le-2e^{-2\beta}$, $\Delta_\ell\le4\beta e^{-2(\log D)^2}$ and the two long-arm diameters have at least this decay eventually. For every fixed $M>0$, $D^M E_\ell\to0$, uniformly in the required bare values even after the $V^2$ in (9). Thus both the diagonal conditional response and the error of localizing the complementary response are paid on **all sufficiently fine meshes** at every such period. This applies to all four shapes. The residual (10) still contains both marks and all relative transverse displacements.

The same argument applies with the same $r=4$ on the Sussman–Alpöge family, $a=L^{-K}$, $D=4L^K$, $\beta=\beta_K$ the prescribed largest positive inverse-square root for the fixed release data. The every-infinite-set subsequence theorem in the lane implies the same slope on its full tail: an infinite violating set could not contain a subsequence tending to $c_*$. The integral and all comparisons at a given $K$ use that one $\beta_K$. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:150–155,298–309` and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/PurIo.lean:389–405,417–429`.

**PROVED using an earlier whole-response bound (cubic shape).** For every $0<\sigma<1/16$, the checked short-time comparison gives

$$
 0\le 2A_0\le 2C_\sigma D^3\beta^{-\sigma},\qquad
 -E_\ell\le R_\ell\le 2C_\sigma D^3\beta^{-\sigma}+E_\ell .              \tag{11}
$$

The cited comparison on the spatial cube uses $\beta\to\infty$, $\beta=O(\log D)$ and a short comparison time at most $D/2$. In its proof the tiling needs $D\gg\lceil\beta^\gamma\rceil^2$ for $\gamma<1/12$, uniform here. To use the result at time $D$, write $f(s)=\log\operatorname{Tr}(T/\|T\|)^s$. Convexity of $f$ implies $2f(s)-f(2s)$ is decreasing, so the checked bound at $D/2$ bounds $A_0$. This costs $O(\beta^{-\sigma})$ per marked **site** but grows in whole-cut units on these meshes. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve5-astra62.md:423–456` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve5-check-opus.md:65–76,129–142`.

**ARGUED (status of the target).** On the first shape a sufficient remaining upper allowance for (10) is $1/750-E_\ell$. A passing mesh necessarily has $R_\ell\le1/750+E_\ell$. The corresponding per-site allowance is $(1/750-E_\ell)/D^3$ and an oriented-edge allowance is one third of that by cubic symmetry. Equation (11) does not give this precision. The upper bound (7) applies at its own fixed bare coupling. The lower bound (4) excludes microscopic choices $D^3\le\beta_{N,P}/1000$ if made on an October mesh. In that range even $8A_0\ge8/392>1/100$. Choice $D=4/a_N$ is outside this excluded range at late cutoffs. For full October entrance one still needs cofinally many $P$ with arbitrarily fine **jointly passing** meshes, or one common infinite set of $K$ for the release. Only the localization error is known here to be that uniform.

## Gauge and independence checks

**PROVED (integrating a join in a common frame).** Hold all spatial slices fixed in the two independent ordinary copies. Let $K(X,Y)=\int\prod_{e=(x,y)}w_\beta(H_x^{-1}X_eH_yY_e^{-1})\prod_x dH_x$ be a one-layer electric kernel. Given the slices, the time integrations at distinct joins are independent. Define the positive function

$$
 f_u=\frac{K(X^0,Y^1)K(X^1,Y^0)}
           {K(X^0,Y^0)K(X^1,Y^1)}
$$

of the two copies' slices immediately below and above $u$. Magnetic half weights cancel in this ratio. Each $K$ is a single vertex-gauge integral for the entire face. At a vertex the same $H_x$ serves all its incident edges. In the ordinary product law,

$$
 \mathbb E_{00} f_0=\mathbb E_{00}f_h=e^{-A_i},\qquad
 \mathbb E_{00} f_0 f_h=1,\qquad
 \operatorname{Cov}_{00}(f_0,f_h)=1-e^{-2A_i}.                           \tag{12}
$$

These follow by respectively closing one or both swapped seams. This second derivation fixes the sign in (3). For fractional parameters the exact layer integral is the integral of the geometric interpolation of the raw weights with the same $H$ variables. Geometrically interpolating the *integrals* would in general use a different measure. Conditioning on all spatial slices in the original fractional law makes the two marked time-link integrations independent. It leaves the covariance of their conditional means. Formula (12) displays that dependence already after a complete endpoint resummation.

**PROVED (independent copies and independent cuts).** At the straight corner a wrong-sheet trace at a cut averages to zero under a centre gauge flip at a single upper vertex in one copy. Each such trace transforms nontrivially only at its upper endpoints under the straight wiring. Thus multiplying by a straight trace or by a wrong-sheet trace at the *other* cut still gives zero. The two correct-sheet terms in each score then give $\operatorname{Cov}_{00}(j_{0,e},j_{h,f})=2\beta^2\operatorname{Cov}_{D}(u(U_{0,e}^{\square}),u(U_{h,f}^{\square}))$, where the superscript denotes the ordinary temporal plaquette. Independence of the two replicas alone preserves the ordinary single-copy energy correlation. At $\beta=0$ both scores vanish and (3) is zero.

For a check with fluctuating scores, delete the temporal couplings on one unmarked interface in each open arc between the cuts ($h,n-h\ge2$). The two remaining slabs have disjoint link variables after the unused time links integrate to one. Their log mass is a sum of a function of $s$ and a function of $t$. The covariance in (3) is zero at every $s,t$. For positive remaining coupling each local swap score has nonzero variance: the action is strictly positive and the continuous score takes different values on open sets, as is seen by varying the two upper edges at fixed unequal transported lower edges. This checks cancellation with nonzero one-interface fluctuations.

**PROVED (gapless control at any separation).** Put a two-state chain at every transverse site, independently, with uniform reference and positive kernel $1+\rho\,ab$, $a,b=\pm1$. The one-site transfer has eigenvalues $1,\rho$. At side $D$, set $\rho=2^{-1/D}$ on *both* comparison tori. The gap in lattice energy is $(\log2)/D$. The four sewings are implemented on the actual spin variables by exchanging the upper spins on a marked bond, so the differentiation in (3) applies. On one chain the ratio $Z_D^2/Z_{2D}$ is $(1+\rho^D)^2/(1+\rho^{2D})=9/5$. After summing placements the integrated mixed response is $2D^3\log(9/5)$, with a nonzero contribution from each aligned patch pair. The rank-one limit $\rho=0$ has zero cost. This model refutes a universal small answer derived from cut cancellation and positivity alone. Equation (4) gives a separate violation within homogeneous Wilson theory.

**CITED and PROVED (coexistence with short conditional memory).** A stronger control uses the fixed isotropic SU(2) plaquette weight $w_b+e^\tau w_{Rb}$ at a coexistence point. The cited result gives $\Phi_2(D)>1/100$ for every integer $D\ge3$. Expand each face as a sum over its two positive slope labels. At the marked steps keep each label on its departing plaquette and interpolate its two log weights before summing labels. The four corners are precisely those of the mixture. Condition also on the labels in (8). Every ordinary open step now has coefficient at most $B'=Rb$, and each seam score has magnitude at most $4B'$ by summing two differences of half traces. The same proofs of (8)–(9) apply with $\beta$ replaced in their prices by the fixed $B'$. With $\ell=\lceil1+e^{2B'}(\log D)^2\rceil$, the error tends to zero faster than any inverse power. Yet the telescope forces at least one of the four shapes at every $D$ to have $2A_i>1/750$. Thus even arbitrarily short conditional memory relative to $D$ can coexist with a remaining exterior covariance this large. This control changes the plaquette weight and does not identify which shape fails. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md:23–43,159–171`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62-check-opus.md:71–75` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-exit-opus.md:72–79`.

**CITED and PROVED for the comparison.** Equation (12) of the previous Wilson entrance note leaves a signed remainder after summing specified masks. Its equation (13) has an exponentially growing positive subfamily. Neither quantity can be identified with one raw score covariance. The cap diagonal in the second assigned source contributes a lower Rayleigh bound. Even its factorized column has competing off-diagonal paths, and its surrounding spatial faces mix the proposed channel. The fixed-skeleton interval exchange in the third source controls $\operatorname{Var}(J_{\rm left}+J_{\rm right})$ along a common interpolation, with a volume-order lower contribution from one interface under its stated conditioning. Expanding that variance gives both self variances and twice the cross covariance. Its lower bound yields no lower or upper smallness test on the mixed integral (3). The disconnected-slab check distinguishes these quantities without any asymptotics. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-wilsonentrance-astra62.md:169–200`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-signedext-opus.md:78–98,104–146,170–195,221–259` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve15-astra62.md:100–106,122–139`.

**CHECKED by the author, numerical guide only.** Direct two-replica enumeration and quadrature of the fractional covariance were compared with independent single-replica transfer products, including a transversely interacting pair of chains. Doubling the Simpson resolution roughly divided the errors by sixteen in the three nonzero cases. On the disconnected slabs the mixed response agreed with zero to rounding, while the midpoint sum-of-scores variance exceeded five. The calculation ran at niceness 15, with one BLAS/OMP thread and peak RSS below 16 MiB. Two initial attempts to set a data-segment limit were rejected by the local runtime before any calculation. An attempted priority change was also denied. The successful run verified the inherited niceness and used bounded state lists (at most 256 single-replica paths), a streamed pair sum and an RSS check. See `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-signedseams/seam_controls.py` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-signedseams/seam_controls.out:1–6`.

## No-Go Discipline Gate

**CHECKED by the author (scope of the counterexample).** The negative claim is confined to the violation proved by (4). The running-coupling upper estimate is a partial result with a stated remainder.

| Check | Finding |
|---|---|
| N1. Family and routes | **ATTEMPTED.** For every integer $D\ge3$ and every homogeneous isotropic Wilson $\beta\ge10^3D^3$, evaluate the cubic whole-cut observable of (3). The charged-sector purity inequality (4) contradicts the proposed numerical upper bound for that observable. Raw interpolation, conditional integration and endpoint resummation have the same value by (3), (8) and (12). The contradiction applies to each route independently of how it partitions its terms. |
| N2. Remaining condition | After (9), there is one unpriced signed sum on a specified physical cube, namely (10). Its per-site and per-orientation forms follow by translation and rotation. Joint selection of meshes for all four shapes is a quantifier in the requested entrance. No independence between the four tests is assumed. |
| N3. Hypotheses | Equation (4) uses homogeneous periodic weights, positive transfer, a spatial centre flip, the single-face comparison (5) and the explicitly constructed charged word. The half-time power for an odd side is defined spectrally. It uses no continuum or effective-action assumption. |
| N4. Residual matching | Equation (4) bears directly on $2A_0$. The variance in the fixed-skeleton calculation of row 1173 concerns the sum of scores. The cap Rayleigh term in the cited signed-exterior note bounds a trial channel. Neither is used as a witness for (4) or for the size of (10). The analytic independent-slab check above separates these residuals. |
| N5. Resolution | The finite-volume contradiction is for the full lattice integral and hence for its cubic site and oriented-edge averages. It asserts no sign or threshold for a specified pair of marks or for an individual electric mode. The transfer proof retains every mode. The accompanying numerical guide tests finite spin controls only. |
| N6. Partial closure | The actual fixed-coupling upper bound (7) and the conditional class in (9) provide two explicit settings where the cancellation can be priced. The latter leaves the covariance of the exterior readings. A bound on that quantity in the original Wilson variables would apply directly without a new physical postulate. |
| N7. Strongest escape | A Wilson-specific signed correlation estimate on the disjoint collars at $D=4/a$ could bound (10) after summing all displacements. At this scale (4) gives $m=0$ on the required late meshes, so this route stays open. The October target asks for arbitrarily fine jointly good meshes at each of cofinally many refined periods. The largest-root target asks for a common infinite set of cutoffs. |
| N8. Earlier walls | The earlier signed-exterior note located a slow Gaussian propagation mode and identified the compact-mode extrapolation as a guess. Its unfreezing problem concerns the full exterior. Here (4) uses no Gaussian approximation, while (10) still keeps that exterior in the target regime. The rooted Wilson certificate independently prices it at the fixed coupling in (7). See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-signedext-opus.md:249–259` and the sources for (6). |

**CHECKED by the author (scope).** The Wilson arguments are analytic. The numerical controls supply no proof premise. The sole newly used numerical margin in the fixed-coupling extension is a cited, previously kernel-checked theorem, with its recorded axiom output above. The SSH memory preflight for a new replay was denied by the operating system. No row-2272 Lean job started and there is no new kernel axiom output. These additions have had author review only.

RESULT: PROVED the signed covariance identity, a whole-cut upper bound at the fixed isotropic coupling $0.816009492$ on all four shapes for all sufficiently large integer sides, and failure of the cubic allowance for $\beta\ge10^3D^3$. On the October and largest-root meshes at fixed $r=4$, the full price of the conditional column terms and the localization error is smaller than every inverse power of $D$. The physical entrance was not proved. The first unproved step of this estimate is a signed upper bound on (10) on the cube. A sufficient whole-cut allowance is $1/750-E_\ell$.

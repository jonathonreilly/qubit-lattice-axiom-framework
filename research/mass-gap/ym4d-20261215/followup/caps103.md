# CP103. A single time row and the entropy of the remaining disclosures

20 December 2026 UTC. Working proof, same family, independent verification open. Use [RT102](tail102.md) at fixed $0<\beta<\infty$ for ordinary four-dimensional isotropic Wilson SU(2), plaquette half trace and probability Haar. No framework or empirical input.

## Result

Use the stationary infinite local limit of RT102. Write $X_t$ for the full spatial row at time $t$, $U_t$ for the connecting time links to $t+1$, and $Z$ for the seam $0,1$ in noise units. Thus
$$
 Z_e=\sqrt\beta (X_{0,e}+U_{0,x}X_{1,e}U_{0,y}^{-1})+N_e,
 \qquad e=(x,y),
$$
where the $N_e$ are independent standard four-dimensional Gaussians independent of the history. Let $Y_q$ be the retained list, $\mathcal R_q$ its relative exterior tail, and $a,b,H_*$ the functions of RT102, including the use of an omitted test edge in $a,b$. Use $h$ and $i$ for entropy and mutual information **per spatial site**, taking the spatial limit first. Define
$$
 J(t)=i(X_0;X_t),\qquad s=\lim_{t\to\infty}J(t),\qquad
 K(q)=\lim_{t\to\infty} i(Y_q;X_t).
$$
For every $q\in[0,1]$, every finite symbol $W\in\mathcal R_q$ and **each** integer $t$, the field of spatial translates satisfies
$$
 \boxed{h(W\mid Y_q,X_t)=0.}                                      \tag{1}
$$
Moreover
$$
 \boxed{K(q)=\int_0^q(a-b)(v)\,dv,\qquad
 K(1)=s,\qquad
 H_*(q)\le s-K(q),\qquad K+H_*\ \text{is nondecreasing}.}           \tag{2}
$$
Thus the two caps in RT102 can be replaced by one cap even at fixed distance. A positive residual $r$ there forces $r\le s$. The lower price in RT102 (3) and the new upper at every $q<1$ give
$$
 \sum_i\int_q^1[a_i(v)-b_i(q)]_+\,dv
 \ \le H_*(q)\le\int_q^1(a-b)(v)\,dv.                              \tag{3}
$$
The upper allows positive entropy even though the raw tail is translation invariant under [ET54](tail54.md). In §4 a pointwise version holds for the relevant predictors under an additional ordinary Markov input.

## 1. Spatial rates and the cut at the Gaussian seam

For fixed finite lists of layers use entropy relative to product Haar on links, counting measure on masks, Lebesgue measure on retained readings, and counting measure on finite symbols. An omitted value has just one dummy outcome. For the mask with a retained reading the underlying reference is the disjoint union of that dummy point and Lebesgue measure. Joint and conditional entropy rates exist by tiling and subadditivity. They are finite. In a fixed list the raw single-link conditionals are bounded above and below by constants depending on $\beta$ before adding readings. The Gaussian conditional entropy given the raw input is fixed and the second moments are bounded. Including finite symbols changes joint entropy by at most the log alphabet per site. Use outgoing edges for rates. In the raw and Gaussian prism comparisons below we can use just spatial edges internal to the cube instead. At a fixed number of layers the missing boundary contributes $O_\beta(L^2)$, with a layer-dependent constant. Indeed the omitted raw coordinates have conditional entropy bounded below by the raw Gibbs bound after conditioning on the other raw coordinates, less at most the Gaussian capacities of their incident readings. The omitted readings have bounded entropy above and a noise floor.

For a finite symbol list $A$ and an arbitrary stationary conditioning array $D$, the entropy rate conditioning on all of $D$ agrees with that giving just its restriction to the growing cube. One direction follows by conditioning. For the other tile by fixed small cubes, keep the conditioning data in a fixed enlargement of each small cube away from the fringe, and take the large-cube limit. Increase the enlargement by martingale convergence and then the small cube size. This also works for a masked Gaussian list against raw side information unused by the noises, by the Gaussian envelopes in RT102 §2. Spatial translations may include the random flags. In particular finite-array chain rules and data processing pass to these rates. For side information on infinitely many time layers we use conditioning on the entire field in the finite-symbol or Gaussian entropy rate.

Raw rows separate in **rate**. Conditional mutual information between fixed finite slabs on opposite sides of $X_j$ given that row is zero. Here and below the slabs may include independent local readings on their own side. One proof works on finite spatial cubes without any infinite-plane Markov assumption. In a prism of $m$ time steps and spatial side $L$, compare the raw marginal to the free density keeping just plaquettes contained in the prism. The log likelihood ratio is bounded in absolute value by $C\beta(mL^2+L^3)$ by the Gibbs conditional rule, since only boundary plaquettes are lost. Thus the divergence is bounded by the same amount. Replace the marginal by the stationary Markov chain of its successive block rows, generating $(U_j,X_{j+1})$ given $X_j$ with its true block conditional. Use all internal spatial edges and all time links between these vertex sets. The expected free log weight is unchanged. The entropy gain is a sum of nonnegative conditional informations of each step with its earlier history given the entering row. The gain is bounded by the original divergence by nonnegativity of the new one.

More explicitly, for fixed $k,l\ge1$, each of $m-k-l+1$ interior cuts has conditional information of the previous $k$ steps with the following $l$ given the cut row bounded by the sum of the $l$ corresponding step gains. Expand the following steps in order and enlarge the earlier side in each term. Each gain occurs at most $l$ times. Divide by $m-k-l+1$, send $m\to\infty$ at fixed $L$, then divide by $L^3$ and grow $L$. This proves the asserted vanishing. Hence $J(t)$ for $t\ge1$ and $i(Y_q;X_t)$ for $t\ge1$ are nonincreasing and have limits, by chain rule. The same applies in the negative time direction.

The Gaussian list $Z$ also separates the two rows in rate.
$$
                         i(X_0;U_0,X_1\mid Z)=0.                  \tag{4}
$$
To prove it attach independent readings at every internal time step on the internal spatial edges of the prism. Attaching the same channels to the reference leaves its divergence unchanged. In the augmented free log weight each internal temporal face cancels against the Gaussian quadratic, leaving, up to constants, the terms
$$
 -|z|^2/2+\sqrt\beta\,z\cdot x_0+
                  \sqrt\beta\,z\cdot(U_x x_1 U_y^{-1}).
$$
Replace the augmented prism law by successive sampling of $Z_j$ given $X_j$, then $(U_j,X_{j+1})$ given $Z_j$, using the original block conditionals. All $X_j$ retain their original marginal by induction, as do the two displayed adjacent groups. The free log weight again has unchanged expectation. The entropy gain dominates $m I(X_0;U_0,X_1\mid Z)$ for the spatial block by the chain rule. The same boundary divergence divided by $mL^3$ proves (4). This argument needs neither uniqueness nor continuity of conditioning on an infinite observation.

By the raw cuts at $0,1$, the distant rows $X_{-t},X_t$ have zero conditional information rate given $Z$ by (4) and the chain rule. Thus
$$
 J(2t)\le i(Z;X_t)\le J(t-1)\qquad(t\ge2),
$$
which proves $K(1)=s$.

## 2. Removing the second cap

Fix an integer $t$ and let $P_u$ be the raw slab from $-u$ to $u$, including its endpoints. A translated finite symbol $W$ can be approximated by $\widehat W$ using $Y_q$ and that slab with $H(W\mid\widehat W)\le\epsilon$, for some fixed $u>|t|+1$. For every $T>u+3$, the prism argument of RT102 (4), with caps $X_{-T},X_T$, gives
$$
 h(W\mid Y_q,X_{-T},X_T)\le\epsilon
$$
after enlarging $u$ if needed for a finite spatial approximation. Retain both distant caps and put $D=(X_{-T},X_T)$. By the chain rule
$$
 \begin{split}
 h(W\mid Y_q,X_t)
 &\le \epsilon+i(W;D\mid Y_q,X_t)\\
 &\le 2\epsilon+i(P_u;D\mid X_t).
 \end{split}                                                       \tag{5}
$$
For the second inequality include the approximant at cost at most $\epsilon$ and then the whole slab. The flags and noises are independent given the raw slab, and $Y_q$ is generated within it. An infinite spatial conditioning list can be used by the tiling argument of §1 or replaced throughout by a finite approximation to $\widehat W$ with vanishing fringe. By the raw cuts,
$$
 i(P_u;D\mid X_t)
 \le [J(T-u)-J(T+t)]+[J(T-u)-J(T-t)].
$$
Indeed the caps have zero conditional information rate given $X_t$, and their individual informations with $P_u$ are both $J(T-u)$. Each difference vanishes as $T\to\infty$ at fixed $u,t$. Then let $\epsilon\downarrow0$.

For large $t$ the same approximation gives
$$
 h(W\mid Y_q)+i(Y_q;X_t)
     =i((W,Y_q);X_t)\le\epsilon+J(t-u).
$$
Taking limits and the supremum proves $H_*(q)\le s-K(q)$. For $q<q'$ couple the lists by independent thinning of $Y_{q'}$. Write $V'$ for the independent thinning flags. By (1) and chain rule,
$$
 h(W\mid Y_q)-h(W\mid Y_{q'},V')
       \le i(Y_{q'};X_t)-i(Y_q;X_t) .
$$
Indeed the left side is the information gain from the thicker list and its extra flags given the thinner one. Adjoining $X_t$ to the predicted field costs zero further conditional entropy for $W$, and the flags are ancillary given the thicker list. By the independent-factor approximation of RT102 (5), $h(W\mid Y_{q'},V')\le H_*(q')$. Take $t\to\infty$ and the supremum over $W$ to conclude monotonicity in (2).

## 3. The exact production identity

For $t\ge2$ let $D_t$ be all raw data from row $t$ onward. Define $a_i^t(q)$ as in RT102 but additionally condition on $D_t$. Put $b_i^t(q)$ for conditioning on $\mathcal R_q^{-i}\vee D_t$, again subtracting noise entropy. At each $q$, $b_i^t(q)\le a_i^t(q)$, and $a_i^t$ is nonincreasing in $q$. For every $q<1$ we have
$$
              \sum_i\int_q^1 [a_i^t(v)-b_i^t(q)]_+\,dv=0.           \tag{6}
$$
Use the restoration proof of RT102 (3) with $D_t$ given throughout. The finite partitions approximating the second entropy can still be chosen in $\mathcal R_q^{-i}$, because $D_t$ is held fixed. Their translated entropy rate given $Y_q,D_t$ is zero by (1). All new clocks are independent of $D_t$ and the unused noise independence is unchanged. This proves (6).

Consequently $a_i^t(q)=b_i^t(q)$ at every right continuity point of $a_i^t$ in $(0,1)$. In particular $a_i^t(q)\le b_i(q)$ there. On the other hand the fields $D_t\vee Y_q^{-i}$ decrease to a subfield of $\mathcal R_q^{-i}$. Reverse martingale convergence with the Gaussian envelopes gives
$$
                  a_i^t(q)\uparrow b_i(q)
                   \quad\text{outside a countable set of }q.        \tag{7}
$$
Here the exceptional set is a union over integer $t$ and orientations. By the same reasoning (7) holds using all raw data up to $-t$ instead.

To relate this to $K$, on a finite cube reveal only the readings there with independent probability $v$. The derivative of their conditional entropy given the flags, minus the mean noise entropy, is the sum of the missing-edge conditional entropies minus noise. This follows by differentiating one selection probability at a time. Repeat with the whole $D_t$ supplied. Subtract and integrate from zero to $q$. In the spatial limit the normalized derivative terms converge to $a(v)$ and $\sum_i a_i^t(v)$ respectively by squeezing an interior site's conditioning between all other readings and those in a fixed neighborhood. Send the neighborhood radius to infinity by the same conditional-density convergence as in RT102. The bound $6\log(1+\beta)$ permits integration.

The resulting information rate with $D_t$ equals $i(Y_q;X_t)$. Indeed replacing $D_t$ by any fixed finite future slab gives that equality by §1, and a decreasing sequence of the corresponding conditional entropy rates converges to the rate with all of $D_t$. The latter assertion follows by writing each rate as the infimum over spatial cube sides with **all spatial translates** of the conditioning data supplied. The two infima commute, and for a fixed cube conditional entropy converges by martingale convergence and the Gaussian envelopes. Therefore
$$
 i(Y_q;X_t)=\int_0^q \sum_i [a_i(v)-a_i^t(v)]\,dv .
$$
Equation (7) gives (2). This proves the upper of (3) and the identification of the integral in RT102 (2) without interchanging a decreasing intersection with an observation field.

## 4. Exact recovery of the tail prediction

Use the following extra premise for the last step only. Given $X_t$, the raw incoming and outgoing time halves are conditionally independent, with all time links assigned to their respective sides. This is the ordinary-plane input of [PH70 §1](phase70.md). We distinguish it from the rate statement of §1.

At each $q\in(0,1)$ outside one countable set, for **every finite set** $S$ of tested seam edges and every bounded Borel function $f$ of $Z_S$, the predictor
$$
 M_S=E[f(Z_S)\mid\mathcal R_q^{-S}]
$$
is a function of $Y_q^{-S}$ together with **any one** row $X_t$, $t\in\mathbb Z$. Here all of $S$ is omitted, with no flags there. Even without the extra premise, $M_S$ belongs to the two separate intersections
$$
 \mathcal T^\pm=\bigcap_{n\ge2}
       (\sigma(Y_q^{-S})\vee D_n^\pm),                            \tag{8}
$$
where the raw half-spaces start at $n$ going forward or $-n$ going backward.

For one edge, both intersections are contained in $\mathcal R_q^{-S}$ and give the same conditional entropy of its Gaussian reading by (7). The entropy difference is the expected conditional relative entropy and all densities are positive. Hence the conditional laws agree. For a finite list $S$, order its edges. In the single-edge assertion prescribe all preceding edges in $S$ disclosed and all following ones omitted. This is an event of positive probability of the other flags. In that conditional experiment each of the three fields is just its field for omissions $S$ joined with the preceding readings. To justify commuting this **finite** join through a decreasing intersection, replace the preceding readings by independent standard Gaussians. The two joint laws, on the other variables and these readings, are equivalent because the conditional likelihood is everywhere positive and finite. Under the product law the projection factors on products and commutes with the decreasing limit by density. Equivalence preserves completed measurability. The same argument restricting to the prescribed flags uses a finite partition already visible at each stage. Thus the single-edge conditional kernels given the preceding readings agree, and iterating them proves the claim for the whole list. A countable determining class suffices for all these laws.

For a fixed $t\ge1$ the seam is in the incoming half together with the cut row. Given $X_t,Y_q^{-S}$ the two raw halves are still conditionally independent by the extra premise, since the list uses only that incoming half, the row and independent randomization. For $t\le0$ interchange the halves. A variable measurable on each enlarged half equals its projection on the common conditioning field, by conditional independence. This proves the one-row assertion. In particular a positive $a_i(q)-b_i(q)$ where (7) holds requires a nonconstant posterior law, given the retained readings, recoverable exactly from them and **each** individual row. No common finite spatial radius for these recoveries was proved.

## 5. Exactly where a positive residual would appear

The following two limits use the *same* seam and the same masks as RT102. Let $L$ be the torus side, $V=L^3$, $B$ its even period, and use the full transfer $T_L$ and $R_L=T_L/\|T_L\|$. Write
$$
 r_* = \inf_{j\ge3}\limsup_{L\to\infty,\ L\ {\rm even}}
                 V^{-1}\log\operatorname{Tr} R_L^{2j}.
$$
The infimum is the large-$j$ limit by spectral monotonicity. Take any locally converging sequence of these tori with both sizes diverging and $h_B/V\to r_*$. A diagonal subsequence exists. For $e=(0,i)$ let $A_R$ be all other spatial edges based in the radius-$R$ cube about zero and write $Y$ for $Y_q^{-i}$. Then, outside a countable set of $q\in(0,1)$, in the **finite** experiments with the distant reading $G$,
$$
 \begin{aligned}
 &\lim_{R\to\infty}\limsup_{L,B}
                  I(Z_e;G\mid Y_{A_R})=0,\\
 &\lim_{R\to\infty}\limsup_{L,B}
                  I(Z_e;Y_{A_R^c}\mid Y_{A_R})=0,\\
 &\lim_{R\to\infty}\liminf_{L,B}
                  I(Z_e;Y_{A_R^c}\mid G,Y_{A_R})
     =\lim_{R\to\infty}\limsup_{L,B}
                  I(Z_e;Y_{A_R^c}\mid G,Y_{A_R})
     =a_i(q)-b_i(q).                                               \tag{9}
 \end{aligned}
$$
All inner limits follow the chosen sequence. The sum over orientations of the last line integrated in $q$ is $r_*=s$. The first line uses [ET54 (1)](tail54.md), also used for the last line. The second does not require it. Thus the far portion of the retained list can be cheap by itself while accounting for the **entire** pressure residual when the distant display is supplied. No positivity of $r_*$ is asserted.

### Identifying the maximizing value

For completeness the short entropy comparison of [EL79 (1)–(2)](likelihood79.md) gives $J(j)\le\liminf_L V^{-1}\log\operatorname{Tr} R_L^{2j}$. Here is the argument. Read the block of outgoing raw links of the infinite law on a spatial cube of side $L$, for $m$ time steps including the end rows, with distribution $P_m$ and single-row marginal $\pi$. For comparison impose spatial periods, assigning outgoing links on the rim to the wrapping edges. Use the open temporal log weight $A_m$ with half the spatial weights on the two end rows. Its normalizer is $\langle 1,T_L^m1\rangle$. The Gibbs boundary bound of §1, including the changed rim and half end weights, gives
$$
 H(P_m)+E A_m\ge \log\langle 1,T_L^m1\rangle-C\beta(mL^2+L^3).
$$
Here $H$ denotes entropy relative to product Haar. For $m=nj$, subadditivity conditional on each entering row bounds $H(P_m)$ by $H(\pi)+n[H(P_j)-H(\pi)]$, and $EA_m=nEA_j$. Divide by $n$ and send $n\to\infty$. The positive continuous symmetric transfer has a nonnegative top eigenfunction with positive overlap with $1$, so the leading logarithm divided by $n$ tends to $j\log\|T_L\|$. This bounds the divergence of $P_j$ to the subprobability of density $\sqrt{\pi(x)\pi(y)}e^{A_j}/\|T_L\|^j$ by $C\beta jL^2$. Its mass is at most one by the operator norm.

Project to the two ends with true joint density $p(x,y)$ and subprobability density $Q=\sqrt{\pi(x)\pi(y)}R_L^j(x,y)$. The nonnegative divergence to the probability density $(R_L^j(x,y))^2/\operatorname{Tr}R_L^{2j}$ gives
$$
 I_{P_j}(x;y)\le\log\operatorname{Tr}R_L^{2j}+2D(p\Vert Q).
$$
This proves the claimed inequality. Send $j\to\infty$ for $s\le r_*$. Conversely RT102 (2) and (2) above give $r_*\le s$ on this sequence.

### No slack in the two entropy slopes

Let $a_{i,L,B}$ be the entropy of $Z_e$ given $Y$, minus noise, and $b_{i,L,B}$ the same with $G$ supplied. By the finite neighborhood and exterior arguments of RT102 §2,
$$
 \limsup_{L,B}a_{i,L,B}(q)\le a_i(q),\qquad
 \liminf_{L,B}b_{i,L,B}(q)\ge b_i(q).
$$
The sum of the integrated differences is $I(G;Z)/V$, between $h_B/V$ and a quantity of upper limit at most $s$ by RT102 and (2). Hence both families of slopes converge separately in $L^1(0,1)$ to their indicated limits. Indeed the integrals of the wrong signs tend to zero by the displayed pointwise bounds and the common capacity bound, leaving total slack tending to zero. Monotonicity upgrades this convergence to pointwise convergence at all continuity points of the limiting slopes. In particular the gain from all retained readings given $G$ and $Y_{A_R}$ is obtained by subtracting $b_{i,L,B}$ from the corresponding local entropy with $G$.

### Learning the phase with positive retention

Let $\mathcal I$ be the raw invariant algebra of the infinite law. For each $q>0$, each finite list of excluded flags and every bounded cylinder $f$ of the **full** Gaussian readings, $E[f\mid\mathcal I]$ is measurable in the retained list off those flags. Indeed average the spatial translates of $f$ multiplied by the indicator that all its finitely many arguments were retained, divided by the probability of that event. Drop the finitely many positions meeting the exclusions. Conditional on the raw history, bounded terms with disjoint supports in the flags and noises have zero covariance. Thus the error from replacing the average by its raw conditional mean tends to zero in second norm. That conditional mean tends to $E[f\mid\mathcal I]$ by spatial mean ergodicity and [ET54 (1)](tail54.md), which identifies the spatial invariant algebra with $\mathcal I$.

In particular $E[f(Z_e)\mid Y,\mathcal I]=E[f(Z_e)\mid Y]$. To check this implication, encode the conditional law of the full reading array given $\mathcal I$ by the countable list $D$ of probabilities on a generating family of finite rectangles. The law of that array and the independent flags given $\mathcal I$ depends only on $D$, so the augmented array is independent of $\mathcal I$ given $D$. Since $D$ is measurable from $Y$, conditioning on $Y$ proves the assertion.

For fixed $R$, the first information in (9) has upper limit at most $I(Z_e;\mathcal I\mid Y_{A_R})$. Indeed give the complete exterior at fixed large radius and use the finite conditional kernel limit as in RT102 §2. Then increase the radius. The decreasing intersection after adjoining this **finite** list is precisely the raw tail with that list adjoined, by the equivalent-product argument of §4 and the independence of flags. Apply ET54. As $R\to\infty$ the upper tends to zero by the conditional-law assertion and martingale convergence. This proves the first line. The local entropy without $G$ converges to its infinite counterpart at each fixed radius by the Gaussian envelopes. As $R\to\infty$ this gives $a_i(q)$, also with $G$ by the first line. Subtracting the converging full-list entropies proves the other two lines. The bounded capacity also permits integration of these bounds.

## 6. Discrimination and next test

In the finite-alphabet control with independent spatial fair bits copied forever in time and independently retained exact bits on the seam, $J(t)=s=\log 2$, $K(q)=q\log 2$ and $H_*(q)=(1-q)\log 2$. The bit field is in the raw tail and the conditioning leaves precisely the missing bits. Both sides of (3) agree. The example lacks Wilson finite energy and the raw invariant conclusion of ET54. A single common bit has zero rate. With independent stationary sign chains at the sites having one-step correlation $\rho\in(0,1)$,
$$
 J(t)=\log 2-H_{\rm bin}((1-\rho^t)/2)\to0
$$
by direct conditioning. A different control puts independent sign chains of rates $1/j$ on each site for $j\ge1$. At any lag $t>0$ the sum over all species is infinite, so a finite-rate test should first specify what is counted. For example randomize the species once per **whole** array with probabilities $2^{-j}$ and condition on that choice. The average information rate tends to zero by bounded convergence. The common choice carries at most its finite entropy, thus no rate. This mixture lacks vacuum uniqueness, and its centered sign correlation $\sum_j2^{-j}e^{-t/j}$ has no positive exponential rate. After any fixed increment the ratio of those correlations tends to one as the wait grows, since each finite set of species loses all normalized weight. These tests concern the separation of density, purity and rate.

For [GA30](activation30.md) a full massless Bose gas with the zero oscillator removed contributes at least a constant times $(L/\log L)^3$ to log heat at physical period $C_*\log L$ by counting modes in the low momentum cube there. Its density still vanishes as that period grows. A single centered level of energy $L^{-2}$ adds at most $\log 2$ to log heat and its normalized return after any wait tends to one for any fixed physical increment. Neither the required sublinear power nor exclusion of an isolated collapsing level follows from (1)–(8).

The open estimate is to suppress the gain in (3) on the actual Wilson law. By (8), one can ask just for approximating the **predictor of a fixed missing reading** by the retained readings and a raw row, with the portion of the retained list outside a fixed box unnecessary uniformly at diverging row distance. With a fixed finite retained list, the raw tail input of ET54 leaves at most a translation phase in the distant limit. Section 5 accounts for its detection by the retained list. Exact one-row recovery with an unrestricted spatial list does not give that approximation. The physical exponential rate, nontrivial continuum matching and vacuum question remain separate.

Compared [RT102](tail102.md), [the earlier symbol and noisy-plane results](sources77.md), [the future observation argument](sources91.md), and [PH70](phase70.md) on the ordinary reflection join. The production identity here uses the specific Gaussian crossing, the single-cap rate and the restoration interpolation. No novelty or independent certification is claimed.

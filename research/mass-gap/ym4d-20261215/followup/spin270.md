# TR270. Ground-state weight and thermal cycles on independent triangular plaquettes

29 December 2026 UTC. Working proof, same family. [Rational controls](spin270.py). Sections 1–4 use the face estimate [ST227 (2)](tilt227.md) with its inputs for the obstruction. The finite upper in §5 does not need that estimate. No empirical premise.

## 1. A loss for a whole class of row amplitudes

Use ordinary isotropic pure Wilson SU(2) in four dimensions, probability Haar and $H_p=\beta(1-\operatorname{Tr}U_p/2)$ per face. Take a spatial cube of side $s$, $V=s^3$, the transfer $T$ including both spatial half actions and all temporal link integrals, $R=T/\|T\|$, $Z_j=\operatorname{Tr}R^j$. Fix the spatial tree of [PL220x §5](critic220x-length.md) in three dimensions. Work in the resulting product Haar space with $2V+1$ coordinates. The kernel in tree gauge is invariant under separate root conjugations at its two ends. Its additional directions outside the physical space have eigenvalue zero. Write $p_j(x)=R^j(x,x)/Z_j$ for the thermal row density, and $\pi=\Omega^2$ for the stationary one, $\Omega$ the positive unit Perron function.

There are absolute constants $c>0$, $s_0,\beta_0$ such that for $8\mid s$, $s\ge s_0,\ \beta\ge\beta_0$ the following holds. A proposal $\nu$ is any product law on the triangular coordinates below. Arbitrary different laws, point masses and dependence of the proposal on the cutoff are allowed. In fact only the specified subset of increments must be mutually independent and independent of the remaining coordinates. A mixture of at most $e^{cV}$ such laws is also allowed, with $c$ reduced as necessary. There exists a measurable set $E$ depending on the proposal such that, with $F=E^c$,
$$
 \boxed{\quad \nu(E)\le e^{-cV},\qquad p_j(F)\le e^{-cV}\ (8\mid j),\qquad
 \|\mathbf1_F R\mathbf1_F\|\le e^{-cV} .\quad}                       \tag{1}
$$
Here $j$ is any positive finite period divisible by eight. This also bounds $\pi(F)$ by taking the long-period limit at fixed cutoff.

For every $L^2$ unit $f$ whose absolute square gives such a law, including arbitrary phases, $\|R^{1/2}f\|\le 2e^{-cV/2}$ by splitting over $E,F$. Thus for any unit $u$ on levels at least $\rho>0$,
$$
 \|\mathbf1_F u\|^2\le e^{-cV}/\rho,\qquad
 |\langle u,\sum_i a_i f_i\rangle|
       \le 2\rho^{-1/2}e^{-cV/2}\sum_i |a_i| .                          \tag{2}
$$
In the first claim use $u=R^{1/2}v$ with $\|v\|\le\rho^{-1/2}$. The second claim uses a separate application to each unit $f_i$ and needs no common exceptional set. At $\rho=e^{-b/m}$ for fixed $b>0$ this holds after any wait and renormalization within the band. It includes the vacuum as well as the whole slow complement. For unit combinations of $r$ orthonormal products, or nonnegative sums of nonnegative unit products, the coefficient sum is at most $\sqrt r$. A nonvanishing overlap therefore requires exponentially many such terms. The estimate leaves arbitrary ill-conditioned signed sums undecided. It does not separate the vacuum from another slow direction.

### Coordinates

In vertex representatives $0,\ldots,s-1$, set to identity the links $(x,i)$ with every later coordinate zero and $x_i<s-1$. Keep the three axial wrap links through the root. Replace the remaining $2V-2$ nontree links by triangular plaquette products. Process directions $i=1,2,3$ in order.

* On wraps with later coordinates zero and earlier ones having positive sum, choose the largest earlier $j$ with $x_j>0$. Use the square in $j,i$ based at $x-e_j$. Process in increasing earlier sum. The previous wrap and both $j$ edges are known.
* For a link with positive later sum choose the largest later $j$ with $x_j>0$ and use the square in $i,j$ at $x-e_j$. Both $j$ edges are tree edges. The parallel $i$ edge has smaller later sum. Process in increasing later sum.

Each step preserves Haar conditionally on the preceding coordinates by translations and possibly inversion. In particular all direction-three links between successive layers without wrap are identity. For every horizontal edge the step from layer $z-1$ to $z>0$ multiplies its quaternion by one triangular coordinate or its inverse. The orientation with the lower horizontal edge first gives left multiplication by the inverse since the face is the lower edge times the inverse upper edge.

## 2. An elementary estimate on products in the unit quaternions

Fix $\delta>0$ small. Call an increment narrow if some closed chord ball of radius $\delta/\sqrt\beta$ has probability greater than $1/4$, and diffuse otherwise. For any fixed $L\ge1$ choose an integer $K\ge 2048 L^2/\delta^2$. For all sufficiently large $\beta$ depending only on these constants, a product of $K$ independent increments, of which at least half are diffuse, misses every prescribed ball of radius $L/\sqrt\beta$ with probability at least $1/96$. Fixed rotations interspersed in the product are allowed.

If a diffuse increment has no ball of radius $L/\sqrt\beta$ carrying at least $1/2$, freeze all others and use invariance of chord distance. Otherwise choose such a ball for each of the $r\ge K/2$ diffuse increments. With probability at least $1/3$, at least $r/4$ of these hit, by the expectation and the upper bound $r$ on their count. Condition on the hits and misses and freeze everything except the hits. The remaining $J\ge K/8$ variables are independent, each supported in its chosen ball and giving probability at most $1/2$ to any ball of radius $\delta/\sqrt\beta$.

Move their centers and all fixed factors to the left, conjugating deviations by deterministic unit quaternions. After removing the resulting left factor the product is $\prod(1+\epsilon_i)$ with independent $\epsilon_i$ of norm at most $L/\sqrt\beta$. Each $1+\epsilon_i$ is a unit quaternion. For $S=\sum\epsilon_i$ and an independent conditional copy $S'$, write
$$
 v=E|S-ES|^2\ge J\delta^2/(4\beta)\ge64L^2/\beta .
$$
Indeed a hit and an independent copy are farther than $\delta/\sqrt\beta$ with probability at least $1/2$. Their squared difference has mean twice the variance. For independent centered vector summands of $S-S'$, expanding the fourth power and bounding squared inner products by products of squared norms gives
$$
 E|S-S'|^2=2v,\qquad E|S-S'|^4\le 3(2v)^2+4(L^2/\beta)(2v)\le16v^2 .
$$
Here the repeated-index fourth powers cost at most the squared diameter times the second moments, and each unordered pair costs at most six times the product of second moments. By Cauchy, $\Pr(|S-S'|^2\ge v)\ge1/16$. The uniform expansion error relative to $1+S$ is at most $(1+L/\sqrt\beta)^K-1-KL/\sqrt\beta\le L/\sqrt\beta$ for large $\beta$ at fixed $K,L$. If both products hit the same target ball, $|S-S'|\le4L/\sqrt\beta<\sqrt v$. The one-product miss probability is at least $1/32$ on the selected histories, giving the claim.

## 3. An event repeated at many times

For the Wilson law a raw link given every other link has density proportional to $e^{a\cdot x}$ with $|a|\le6\beta$. Its supremum against Haar is at most $C\beta^{3/2}$ for $\beta\ge1$, by integrating a ball of radius $\beta^{-1/2}$ about the maximizing direction. The Haar volume of a chord ball of small radius $d$ lies between constant multiples of $d^3$ by the spherical radial density. Fix $\delta$ so each prescribed $\delta/\sqrt\beta$ ball has conditional probability at most $1/64$. Let $\alpha=1/192$ and choose $L$ large enough that $\alpha L^2/4>C_{1/2}+1$ for the constant of ST227 (2). Fix $K$ from §2 and then take $s,\beta$ sufficiently large.

In each layer $z=K,2K,\ldots,\lfloor(s-1)/K\rfloor K$ use the horizontal $12$ squares with both horizontal base coordinates even. Their number in total is $D=(s/2)^2\lfloor(s-1)/K\rfloor\ge c_K V$. To each square assign the $K$ vertical increments ending there on its first direction-one edge. Only these $KD$ increments need the product assumption. They are distinct. Fix one proposal component.

* If at least $D/2$ squares have at least $K/2$ diffuse assigned increments, keep those squares. Freeze all increments outside the retained groups and all seeds first. Given the earlier retained groups, the terminal plaquette values are products as in §2. Indeed the other three edges use horizontally disjoint columns from the selected increments, and the starting edge is known by proceeding up the layers. Let $E$ require at most an $\alpha$ fraction of the retained squares to have chord to identity greater than $L/\sqrt\beta$. Its proposal probability is exponentially small in $V$. For example with $a$ trials and conditional failure probabilities at least $2\alpha$, the probability of at most $\alpha a$ failures is at most $e^{\alpha a}(1-2\alpha(1-e^{-1}))^a$ by successive conditioning. Under Wilson, $F$ requires total cost on these faces above $\alpha aL^2/2$. For any $l$ specified distinct time rows the probability that this failure occurs on all $l$ is at most $e^{-al}$, by ST227 (2) at fraction $1/2$ applied to the full union.
* Otherwise take one narrow increment from each of at least $D/2$ distinct groups and a witnessing ball. Retain the larger parity class of the upper layer indices. For these $a\ge D/4$ increments take $E$ to require at most $a/8$ ball hits. Its proposal probability is exponentially small by the preceding exponential test with $\alpha$ replaced by $1/8$. Under Wilson condition on all links except the upper horizontal edges of the chosen increments. Those edges lie in no common face, by the even horizontal grid, layer parity and exclusion of wrap steps in the vertical direction. The tree gauge changes are fixed, since all these edges are nontree. Each ball condition is on just its own free link up to fixed isometries. On any $l$ distinct **even** time rows the same disjointness holds simultaneously, with the time links retained. Thus the Wilson probability of $F$ on every one of these rows is at most $e^{-al/8}(1+(e-1)/64)^{al}$ by conditional independence.

For a mixture take the intersection of the component events $E$. Under each component this only lowers the probability. On $l$ even time rows expand the failure union at each row, paying at most the number of components to the power $l$. For each assignment keep the more frequent of the two types of failure, at least $l/2$ rows. Both arguments above permit different face sets, coordinates and balls on each retained row, giving $e^{-c_0Vl}$ before paying for the assignments. Take the exponent allowed for the number of components small enough. This proves the first two estimates of (1) and the simultaneous thermal bound for all even rows. The trace of $(\mathbf1_F R\mathbf1_F)^j$ is bounded by $Z_j e^{-c_1Vj}$, since the path integral requires $F$ on every row. Here normalization divides by the original Perron power. Positivity and $Z_j^{1/j}\to1$ at fixed cutoff prove (1) by taking roots along multiples of eight.

### Blocks whose length can grow

There is a variant with arbitrary dependence **inside** runs of $h$ successive vertical increments. Choose any integer $1\le h\le (s-1)/K$, possibly depending on the cutoff. Replace the sampled layers by $Kh,2Kh,\ldots,\lfloor(s-1)/(Kh)\rfloor Kh$. In one assigned column take $K$ consecutive disjoint runs of length $h$ leading up to that layer. Require the vectors of increments in all these runs to be independent across runs and independent of the remaining coordinates. Then (1) and (2) hold with $V$ replaced throughout the exponents by $V/h$, including the mixture allowance.

Indeed the ordered product of the left multipliers of a run is the horizontal quaternion at its top times the inverse of the one at its bottom. There are again $K$ independent multipliers per selected square. Apply the dichotomy to these products. The count of squares is at least $c_K V/h$. For the narrow case keep the larger parity class of the **run indices** (upper layer divided by $h$). This keeps all lower endpoints frozen and the selected upper endpoints at least two layers apart within each column. The periodic separation through layer zero is also at least two. Because the columns use even bases, no selected edges from distinct columns share a square. The conditional ball test therefore applies without a length cost. In particular the obstruction still has area order in the exponent even at $h$ a sufficiently small fixed fraction of the side. This argument does not allow arbitrary interactions between neighboring columns.

## 4. A finite test without the Perron divisor

Take a positive density $\nu(x)$ against row Haar and let $X_1,\ldots,X_N$ be iid from it. No product restriction within a row is needed for the identities. Given any $1\le j\le N$ let $U_j$ be the average over **ordered tuples of distinct indices** of
$$
      \prod_{h=1}^j\frac{T(X_{i_h},X_{i_{h+1}})}{\nu(X_{i_h})},
                    \qquad i_{j+1}=i_1,\qquad E U_j=Q_j=\operatorname{Tr}T^j .
$$
The last equality follows by independence. The average uses one random set of rows. Reuse of labels within a tuple generally changes the expectation. With $B=\sup_x R(x,x)/\nu(x)$, one has
$$
 \boxed{\quad \frac{j^2}{N}\left(\int\frac{p_j(x)^2}{\nu(x)}\,dx-1\right)
 \ \le\ \frac{\operatorname{Var}U_j}{Q_j^2}
 \ \le\ \exp((B-1)j^2/N)-1 .\quad}                                  \tag{3}
$$
A divergent upper is vacuous. For the lower, assuming finite second moment, conditional expectation of $U_j/Q_j-1$ given $X_i$ is $(j/N)(p_j(X_i)/\nu(X_i)-1)$. These projections are orthogonal for distinct $i$, so the squared norms sum to at most the full variance.

For the upper, take two uniform independent index tuples. If disjoint they cost exactly one in the relative second moment. Given the first tuple's values, integrate out all unshared sites on the second. When $r\ge1$ labels are shared, this leaves $r$ arcs of lengths $d\ge1$ between successive shared sites. Each contributes
$$
 \frac{R^d(x,y)}{\sqrt{\nu(x)\nu(y)}}\le B
$$
by kernel Cauchy and $R^d(x,x)\le R(x,x)$, using positivity and contraction. The product is divided by $Z_j\ge1$. Thus the relative second moment is at most $E B^r$. With $(a)_k$ the falling factorial, $E\binom rk=\binom jk(j)_k/(N)_k\le\binom jk(j/N)^k$, by conditioning on the first set. Expand $B^r$ in powers of $B-1\ge0$ to get (3).

For the product mixtures of §1 and $8\mid j$, the integral in (3) is at least $p_j(E)^2/\nu(E)\ge (1-e^{-cV})^2 e^{cV}$ by Cauchy. There is also failure in probability. With $N\le e^{cV/2}$ all sampled rows are in $F$ with probability at least $1-e^{-cV/2}$. On that event even a single required row in $F$ bounds the restricted mean of $U_j/Q_j$ by $p_j(F)$. Hence
$$
    \Pr(U_j/Q_j>e^{-cV/2})\le 2e^{-cV/2}.                             \tag{4}
$$
This is a failure of estimating each raw trace by this method. Two large errors may cancel in a ratio.

With $M\le N/2$, the ratio $U_{2M}/U_M^2$ estimates $Z_{2M}/Z_M^2$ when $BM^2/N\to0$ by (3). Joint relative tolerances $\epsilon\in(0,1)$ give the multiplier interval $[(1-\epsilon)/(1+\epsilon)^2,(1+\epsilon)/(1-\epsilon)^2]$, with failure probability at most $2(\exp(4(B-1)M^2/N)-1)/\epsilon^2$. There is no assumption of independent period estimates. This retains every spectral level at the ordinary [OR263 (1)](orbit263.md) test. Computing the distinct sums may itself be very expensive.

## 5. One positive table for all powers

For $\beta\ge1$, $s\ge4$, take the three free seeds Haar and every triangular plaquette independently with density $e^{-H}/z$, $z=\int e^{-H}dg\asymp\beta^{-3/2}$. The resulting density is $\nu_0=z^{-(2V-2)}\exp(-\sum_{\rm tri}H)$. A pointwise version of [CL216 (1)](close216.md) gives
$$
          B\le e^{CV}\beta^{9/2}.                                    \tag{5}
$$
Indeed in $T(x,x)$ discard all temporal face weights except those over tree edges. Integrate the time transports from tree leaves, obtaining $z^{V-1}$ independently of the two spatial rows. On the diagonal retain all the triangular spatial weights. This yields $T(x,x)/\nu_0(x)\le z^{3V-3}$. For the denominator use a normalized indicator of the $2V+1$ nontree quaternions within chord $\beta^{-1/2}$ of identity. For two such rows restrict temporal transports to this distance from the root transport. Every face cost is bounded by a constant by the triangle inequality. With ball mass $p\asymp\beta^{-3/2}$ the Rayleigh quotient yields $\|T\|\ge e^{-CV}p^{(2V+1)+(V-1)}$. Dividing gives (5) with a changed absolute constant. This part has no ST227 input.

For any proposal with finite $B$, form the positive semidefinite matrix with strictly positive entries
$$
 C_{ik}=\frac{T(X_i,X_k)}{N\sqrt{\nu(X_i)\nu(X_k)}} ,\qquad
 \widehat R=C/\|C\| .
$$
Include the diagonal here. With probability at least $1-B^2/(N\epsilon^2)$, $0<\epsilon\le1/2$, simultaneously for all ordered eigenvalues (pad by zeros) and all integers $j\ge2$,
$$
 \boxed{\quad \sup_i|\lambda_i(\widehat R)-\lambda_i(R)|\le2\epsilon,\qquad
       |\log\operatorname{Tr}\widehat R^j-\log Z_j|\le4j\epsilon .\quad} \tag{6}
$$
There is no rank loss in the second estimate. With (5), $\epsilon=e^{-dV}$ for fixed $d>0$, $N=\lceil e^{C_d V}\beta^9\rceil$ suffices for failure at most $e^{-dV}$ with suitable $C_d$. The table uses the original one-step temporal integrations. It requires neither a thermal-row sampler nor a Perron-vector oracle.

For a direct proof take vectors $h_x$ with $\langle h_x,h_y\rangle=R(x,y)$. The continuous kernel is positive semidefinite on finite point sets by approximating deltas with small Haar balls. Equivalently complete its formal Gram space modulo null vectors. The vectors depend continuously on $x$. The map $Jv=\int h_x v(x)\,dx$ from row $L^2$ is Hilbert–Schmidt by Parseval and $\int\|h_x\|^2dx\le B$. Hence $J^*J=R$ and
$$
 A=JJ^*=\int |h_x\rangle\langle h_x|\,dx,\qquad
 S=N^{-1}\sum_i |h_{X_i}\rangle\langle h_{X_i}|/\nu(X_i)
$$
have the following properties. The nonzero spectrum of $A$ is that of $R$, and that of $S$ is that of $C/\|T\|$ by the finite Gram identity. Independence gives $E S=A$ and
$$
 E\|S-A\|_{\rm HS}^2
  =N^{-1}\left(\int R(x,x)^2/\nu(x)\,dx-\|A\|_{\rm HS}^2\right)
  \le B^2/N .
$$
Outside the stated exceptional set, $\|S-A\|_{\rm HS}\le\epsilon$. Hence $|\|S\|-1|\le\epsilon$, giving the first estimate by min–max. For every $j\ge2$ the Schatten $j$ norm of $S-A$ is also at most $\epsilon$, and that of $A$ is at least one. The triangle inequality makes the log ratio of the two $j$ norms at most $2\epsilon$ in absolute value. Pay another $2\epsilon$ for $\log\|S\|$ before multiplying by $j$. This proves (6). A failure of one of the two normalizations would matter over many steps.

At the other extreme, under the proposal assumptions of (4), $w=J\Omega$ has unit norm and $\langle w,h_x\rangle=\Omega(x)$ almost everywhere. On the event of all samples in $F$ the restricted mean of $\langle w,S w\rangle$ is at most $\pi(F)$. With probability at least $1-2e^{-cV/2}$ this Rayleigh quotient is at most $e^{-cV/2}$. This rules out approximating $A$ in operator norm by that empirical covariance at subexponential size. It does not rule out accurate normalized eigenvalue ratios by other means.

## 6. Discrimination, sources and decision

For a two-state reversible refresh chain with Perron weights $(1-p,p)$ and second eigenratio $r$, the symmetric normalized matrix is $R=rI+(1-r)|\Omega\rangle\langle\Omega|$, $\Omega=(\sqrt{1-p},\sqrt p)$. The estimates retain $Z_j=1+r^j$ at every $p>0$ below one. If $r=e^{-1/m^2}$ and $M/m\to A_0>0$ the purity tends to $1/2$ even at vanishing $p$. At $r=e^{-g/m}$ for $g>0$ it approaches one as $A_0$ increases after this limit. For the different gapless test of [CR266 §1](crit266.md), the six unit modes alone give limiting purity $\tanh(\pi/2)^6<41/50$ and heat at least $1+6e^{-\pi}>10/9$. These are comparisons. In the Wilson law (1) itself excludes a large family from the vacuum, so it cannot be applied to only the excited spectrum.

* [H19.1–4](heat19.md) controls total Peter–Weyl degree on neutral arcs by complex endpoint shifts. [CT216](cubature216.md) gives positive polynomial cubature and [TI269](isometry269.md) positive local signed functionals. Here the triangular variables are independent **only under the proposal**. The obstruction concerns approximation with those products. The actual mixed transfer in (6) may correlate all of them.
* Compare Lorenzo Rosasco, Mikhail Belkin and Ernesto De Vito, [On Learning with Integral Operators, §§3.1–3.2, Propositions 8–10](https://jmlr.csail.mit.edu/papers/volume11/rosasco10a/rosasco10a.pdf#page=10), for the common covariance space and the empirical nonzero spectrum. Here the kernel against the proposal has the two inverse square-root weights. We prove the second-moment bound and the normalized power comparison directly. Equation (3) uses the first orthogonal projection of a symmetrized U-statistic in the sense of [Wassily Hoeffding](https://doi.org/10.1214/aoms/1177730196) (bibliographic attribution only). No asymptotic distribution theorem is required. Main-code and open-PR searches for Wilson thermal Nystrom, Wilson empirical covariance transfer and Wilson analytic spin cubature returned no corresponding result. No priority inference.
* The saved [OpenAI](reading-openai.md) reading of Arithmetic tensor geometry at d8a83e95, main.tex 432–520 and 6991–7084, distinguishes small error in a common norm from rank information on an unweighted subgroup code. Here the separated row functions have exponentially small overlap only after paying their coefficient sum. No divisibility or height hypothesis is imported. Separately [Levent Alpöge's outline](reading-alpoge.md) p. 4 items 8–10, 12, 14–16 prices multiplicity through theta lifts and uses a common period. In (3) the common sample is paid for by its actual intersections. The product of independent unbiased estimates has relative second moment equal to the product of their relative second moments. Reusing the same draw twice instead gives an ordinary fourth moment in the numerator and can even change the mean. The separate December Alpöge–Anonymous–Claude taper and displaced estimates are not inputs.

**Decision.** At $s=2M$, $8\mid M$, $M/m\to A_0>0$ on [UV235](outside235.md), (6) allows testing the ordinary heat upper with fixed slack below $10/9$ at the same period on one finite matrix, or (3) the purity above $41/50$. A spectral bound at this size would use [OR263 (1)](orbit263.md) on the full complement after every wait. To lower the size in (3) by changing the proposal, first couple the omitted horizontal plaquettes across the layers and test the actual relative second moment. Under ST227 the stated mixtures fail even before comparing the periods. No upper at the required physical scale, total interacting match, unselected vacuum uniqueness or physical edge is proved.


# BC40. Typical paired likelihood on the Wilson cylinder

17 December 2026 UTC. Working argument by wtaudit40, OpenAI GPT-6.3 Astra at max, same family, separate context. Starts from [fe39612f](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/fe39612fbedc79a1e731f2f47b61a5b3d04532e3). Conditional on the indicated local Wilson calculations. No independent review or formal verification.

## 1. A volume cost on typical histories

Use the ordinary isotropic four-dimensional pure Wilson SU(2) Perron cylinder of [HI39](heat39.md), infinite time first at fixed even spatial side $n$. Let $R$ be the physical transfer divided by its actual Perron top, in stationary form. Take dyadic $s\to\infty$, $n/s\to\infty$, $1\le u\le s$. Assume the local arguments of [WM39 §3](critical39.md) at packet scale $s$ with either its original range $s^{1.499}\le\sqrt\beta\le s^{10}$ or the [SF40](suffix40.md) extension $s^{5/4+\varepsilon}\le\sqrt\beta\le s^{10}$ for some fixed $\varepsilon>0$. We use the signed estimates **inside** the proof, including (10) of SF40 in that extension. There is no hypothesis on the heat.

Use a real nonnegative nonzero smooth product bump supported inside $(0,1)^4$ with weights $s^{-2}\phi(z/s)$ on spatial faces 12. Take a reflected copy before time zero and a forward copy after time $u$. Use coordinate paths inside each packet, reflected with it. Let $X^\pm$ be the resulting three-vectors of scaled rooted imaginary plaquette sums. Draw two private signs with means $F^\pm=\tfrac12\operatorname{sinc}|X^\pm|$, using independent coins given the field. On a regular spatial grid of spacing $\lceil KDs\rceil$, take $N\asymp (n/(Ds))^3$ copies, with $K$ a sufficiently large absolute geometric constant and $D$ large and fixed. Leave the last gap at least the prescribed spacing. Write $P$ for the joint law of the two sign strings and $Q$ for the product of their actual marginals.

Let $p_\tau$ be the two-sign law for the Gaussian packets of HI39 at $\tau=u/s$. With $v$ the one-color variance and $c(\tau)$ the reflected covariance, put
$$
 b=e^{-v/2}/2,\qquad \gamma(\tau)=e^{-v}\big(\sinh(c(\tau))/c(\tau)-1\big)/4,\qquad
 p_\tau(i,j)=\tfrac14[1+(i+j)b+ij(b^2+\gamma(\tau))],\quad i,j=\pm1.
$$
Indeed spherical averaging of the Gaussian characteristic function gives this formula. The spatial Fourier representation of [MA39](matching39.md) gives $c(\tau)$ by multiplying the two time Laplace factors, the squared spatial transform and $(p_1^2+p_2^2)e^{-\tau|p|}/(2|p|(2\pi)^3)$ and integrating. Thus $c(\tau)\ge c(1)>0$. Write $p_-,p_+$ for the marginals of $p_\tau$ and $I_\tau=\sum p_\tau\log(p_\tau/(p_-p_+))$. By continuity and strict dependence $I_*=\min_{[0,1]} I_\tau>0$.

There is a constant $C$ independent of $D$ such that
$$
 \left|\,N^{-1}\log(dP/dQ)-I_\tau\,\right|
       \le C D^{-4}+o_P(1).                                             \tag{1}
$$
The positive part of the excess tends to zero in probability at each fixed $D$. This also bounds the error in the expected information per pair, by boundedness. In particular for all sufficiently large **fixed** $D$ the event
$$
 A=\{\log(dP/dQ)>N I_*/2\}
 \qquad\text{satisfies}\qquad P(A)\to1,\quad Q(A)\le e^{-N I_*/2}.        \tag{2}
$$
All signs use the same two time windows. A lower bound on mean information alone would allow a fixed positive fraction of trials with no signal.

Let $K_u^0$ be the kernel density of $R^u$ on the gauge and flat-sign orbit space against the stationary law there. For the true pair of cut slices at $0,u$,
$$
 \Pr\{\log K_u^0\le N I_*/4\}=o(1).                                    \tag{3}
$$
Indeed each string uses contractible gauge and flat-invariant readings. By HI39 the two laws result from the same observation channel on either the true or independent orbit endpoints. On the region in (3) true mass with $A$ costs at most $e^{N I_*/4} Q(A)$. True mass without $A$ tends to zero. Equivalently the endpoint event that the conditional acceptance of $A$ exceeds $1/2$ has true probability tending to one and independent probability at most $2e^{-N I_*/2}$. Squared integration of $K_u^0$ costs exactly $\operatorname{Tr}_{0}R^{2u}$.

At $a=1/m$, $L=n/m$, $2au\sim C_0\log L$ with $C_0>0$, take $s$ the dyadic ceiling of $u$. Then $N\asymp_D (L/\log L)^3$. This includes [CE37](coexist37.md) at the noisy first crossing by the bounds in HI39. It also includes the SF40 range with sufficient slack at the **enlarged** scale, for example $m^{5/4+2\varepsilon}\le\sqrt\beta\le m^{10}$ and $\log L=O(\log m)$. These are additional spacetime readings. The conclusion concerns the ordinary dynamics at those parameters, without identifying the gap of the unsmoothed first crossing.

## 2. Removing the annular error from the predictor

For one of the scalar two-form weights $f$ in a pair, use the infinite-lattice Green potentials of WM39 §3 cut off between $Ds$ and $2Ds$, with enough fixed room for the two packets. Denote them by $h_f,l_f$ and set
$$
 f'=d h_f+d^*l_f=f-q_f,\quad
 \|q_f\|_\infty\le C s^{-2}D^{-4},\quad
 \|q_f\|_2\le C D^{-2},\qquad
 \|h_f\|_\infty+\|l_f\|_\infty\le C/s .
$$
Use counting norms. The annulus contains $O((Ds)^4)$ cells. Here the two undifferentiated terms cancel off the original support and the cutoff difference costs $O((Ds)^{-1})$ times the $O(s^2(Ds)^{-3})$ Green bound. These estimates also hold for the fixed linear combinations with bounded color frequencies below.

Use a common root by adjoining fixed trunks to the two packet paths, without changing either length of a color vector. For the added faces use coordinate paths from that root. All are in the scope of SF40. Let $F'^\pm$ denote the radial readings after replacing $f$ by $f'$. These auxiliary variables **can cross the time cut**. They will only be used inside the proof on one ordinary field. By the sphere integral and the packet comparison,
$$
 \mathbb E U_i^2\le C D^{-4}+o_D(1),
 \qquad U_i=|F_i^--F_i^{\prime-}|+|F_i^+-F_i^{\prime+}| .                \tag{4}
$$
Indeed Jensen on the sphere bounds each squared difference by the sphere average of $(1-\cos X_{q_f})/2$, inserting the unit color in $q_f$. Its expectation costs at most $C\|q_f\|_2^2+o_D(1)$ by WM39 (2) or SF40, since the covariance projection has norm one. Here and below $o_D(1)$ is a cutoff error with $D$ held fixed. Constants before $D^{-2}$ are independent of $D$.

For any combination $g'$ of the corrected smears with unit or zero color frequencies, write $h,l$ for its combined potentials, $W=X_{g'}$ for the real packet in the common dyadic frame and $B$ for any $|B|\le1$ exterior to this pair's enlarged box. The box includes the roots, trunks, paths, potential supports and a margin for the varied links. The characteristic equation is now
$$
 \frac{d}{dt}\mathbb E B e^{itW}
   =-t\|dh\|_2^2\,\mathbb E B e^{itW}+o_D(1),\qquad 0\le t\le1 .        \tag{5}
$$
To see the distinction from simply applying the exterior conclusion, change to the common dyadic frame as in WM39 §3 before differentiating. For fixed $D$ this costs $o_D(1)$ in the characteristic function by the path change and gauge average there. In that frame apply [W11.2, W11.4](signed11.md) with $g'=dh+d^*l$ exactly. The action and cube errors, summed against the two deterministic potentials, are $o_D(1)$ in first norm by WM39 (4) and §3, or SF40 (3)–(4) and §5. Their proofs use bounded multiplicity, $O_D(s^{-1})$ potential weights and $O_D(s)$ support. The direct variation obeys $\lambda^{-1}D_h W=\langle dh,g'\rangle+o_{L^1,D}(1)$ by the same differentiated-packet bound since $|g'|\le C_D s^{-2}$, $\lambda=\sqrt\beta$. The Haar divergence is zero and $B$ sees no varied link. Finally $\langle dh,d^*l\rangle=0$. There is **no** residual $\langle q_f,F\rangle$ in this equation. Apply (5) in the dyadic frame and return to the chosen paths after integration.

For each of the four outcomes let $V_i=(1+i_1F_i^-)(1+i_2F_i^+)/4$ be its conditional probability, $V'_i$ the corrected version, using $i_1,i_2=\pm1$ for the signs and $i$ for the cell. Spherical integration in (5) gives
$$
 \sup_{|B|\le1,\ \mathrm{exterior}}
  |\mathbb E B(V'_i-\mathbb E V'_i)|=o_D(1).                           \tag{6}
$$
The same holds for either marginal. One can use bounded convergence on the spheres for the integrated uniform errors, taking the conditional first norm of each characteristic error. The estimate concerns averaged conditioning. It gives no uniform approximation on prescribed rare exteriors.

## 3. Projecting unobserved errors onto sign histories

For every deterministic subset of a fixed positive fraction of the cells, the average of $U_i-\mathbb E U_i$ tends to zero in second norm. So do the centered frequencies of each sign pair under $P$. For the latter, different private coins are averaged before computing cross covariances. For $U_i$ approximate the absolute values uniformly by fixed polynomials in the radial readings. Products are bounded sphere integrals of fixed linear frequencies. At distance greater than $Rs$ the exterior bound of WM39 or SF40 gives asymptotically vanishing covariance as $R\to\infty$ after the cutoff, at fixed $D$ and polynomial. In detail the exterior multiplier can be the distant bounded variable, while the nearer combination has fixed support $O_D(s)$ and weights $O_D(s^{-2})$. The fraction of closer pairs is $O_D((1+R)^3/N)$, hence negligible at fixed $R$. Then remove the polynomial approximation. This uses no convergence hypothesis on a growing joint list.

Both statements for $U_i$ apply also to $U_i^2$ since it is a bounded continuous function of the same readings. For any increasing fields of information $\mathcal F_i$,
$$
 N^{-1}\sum_i \mathbb E[U_i-\mathbb E U_i\mid\mathcal F_i]\to0
                      \quad\text{in second norm}.                     \tag{7}
$$
Indeed test against any real $A$ of second norm one. Write $M_i=\mathbb E[A\mid\mathcal F_i]$ and split the ordered indices into $k$ successive blocks of nearly equal sizes. In each block freeze $M_i$ at the first index. The frozen terms tend uniformly to zero for fixed $k$ by the preceding block averages. The cost of freezing is at most
$$
 2\sum_{\rm blocks}\frac{\#\mathrm{block}}{N}
       \|M_{\rm last}-M_{\rm first}\|_2
 \le 2\sqrt{1/k+1/N}.
$$
Use boundedness of $U_i$ and orthogonality of disjoint martingale increments. Send $k$ to infinity last. In particular $U_i$ need not be observed when the $i$th sign is drawn. The proof gives (7) also with $U_i^2$, changing two to four in the freezing bound.

Take $\mathcal F_i$ generated by the earlier sign pairs. Their coins are private and all their marks exterior to the $i$th enlarged box. Apply (6) by integrating those coins into $B$. Conditional prediction of the original outcome therefore differs from its unconditional mean by at most
$$
 \mathbb E[U_i\mid\mathcal F_i]+\mathbb E U_i
       +|\mathbb E[V'_i-\mathbb E V'_i\mid\mathcal F_i]| .
$$
The average of the squared last term is $o_P(1)$ by (6), boundedness and Markov. By conditional Jensen and (4), (7) for $U_i^2$, the first two have average squares at most $C D^{-4}+o_P(1)$. The actual marginal mean of $V_i$ tends to $p_\tau(i_1,i_2)$ up to $o(1)$ by the packet limit, uniformly along varying $u/s$ by subsequences and continuity. The same reasoning applies to each earlier **one-string** history predicting its next sign.

Now factor $P$ into these pair probabilities and $Q$ into the two products of marginal predictors. This factorization is evaluated on $P$ histories. All real and Gaussian conditional probabilities in use are at least $1/16$ by the private coin rule. For each of the three strings (pairs, first signs, second signs), let $z_i$ denote its conditional probability vector given its own earlier symbols, $p$ its corresponding one-site Gaussian law and $a_i$ its symbol. Then
$$
 N^{-1}\sum_i\log[z_i(a_i)/p(a_i)]
 =N^{-1}\sum_i D_{\rm KL}(z_i\Vert p)+o_P(1)\le C D^{-4}+o_P(1).
$$
Indeed the centered terms are bounded martingale differences in that string's filtration, with variance of their average $O(1/N)$. By $\log x\le x-1$ each divergence lies between zero and $\sum_j(z_i(j)-p(j))^2/p(j)$. Apply the preceding average squared bound to all outcomes. Subtracting the three comparisons leaves the empirical mean of $\log[p_\tau/(p_-p_+)]$ up to the asserted error. The centered frequency estimate above proves (1).

The likelihood test can require exponentially many histories or exact conditional probabilities. A version avoiding the predictor tables uses an extra conditional draw. Draw the first full stationary field through the first endpoint and the second future through the second endpoint, independently given the endpoints under both hypotheses. In the first field redraw the interiors of the disjoint enlarged boxes, independently given the exterior, with the exact ordinary Wilson conditional law. No plaquette meets two interiors. Let $\widetilde F_i^-$ be the new readings. Under the independent law,
$$
 W_N=N^{-1}\sum_i(F_i^--\widetilde F_i^-)F_i^+
$$
averages independent centered terms given the exterior and second field, each in $[-1,1]$. Hence $\Pr(W_N>\min_\tau\gamma(\tau)/2)\le \exp[-N(\min_\tau\gamma(\tau))^2/8]$ by the conditional exponential bound. Indeed the log moment generating function of a centered variable there has second derivative at most one by tilted variance. Under the true law the original exterior halves have their stationary lag pairing, so $N^{-1}\sum_i(F_i^--b) F_i^+=\gamma(\tau)+o_P(1)$ by the same covariance argument. Conditional on both original fields the redraw errors about their conditional means average to $o_P(1)$ by conditional independence. The mean deviations from $b$ average in absolute value to at most $C D^{-2}+o_P(1)$ by (4), (6), (7) with the common exterior. Thus acceptance tends to one for large fixed $D$. The added continuation across the first cut is private to the first field, even under the true law. Exact stationary and local conditional sampling costs have not been bounded.

## 4. Direct rejection by the retained lists of WT40

The preceding sign-string event differs from the test in [WT40 §4](witness40.md). Here is a direct lower bound on **that test** without any long-period heat estimate. Use its vacuum input, normalized real mark $G$ with $k\ge2$ differences in each of the nine directions and grid side $M$. Draw independent conditional outer paths given cut endpoints $x,y$. Denote the grid average of the products of the two readings by $H$, its conditional mean by $S$, and the retained score of WT40 by $Y$. Let $P_1$ use lag $u$ and $P_0$ independent stationary endpoints. Then
$$
  \mathbb E_1 S=c_u,\qquad Y\ge |S|^r-b_0,\qquad
  \mathbb E_0 Y^2\le \mathbb E_0 H^{2r}\le (C r/M)^{3r}.                 \tag{8}
$$
Indeed before deletion the score is $\mathbb E[H^r\mid x,y]$. The **same** placement list is used at the two ends. Jensen and the absolute deletion cost give the lower bound. Apply conditional Jensen to the square of the retained score. Before conditioning, expand that square with two independent lists. Under $P_0$ each summand averages to the square of a real one-field expectation. Dropping the two list restrictions now increases the sum. [GA30.4](activation30.md) applies to the remaining axial second differences, absorbing all other normalized differences into the base mark. The grid spacing is $100w$ and the occupied span is at most $n/10$, so cyclic grid distances are lower bounds in grid units. Read each spatial axis on an ordinary temporal circle, divide by its own trace and then send time to infinity. No diagonal closure estimate enters (8).

Use $a=1/m$, $2au\sim C_0\log L$ and the fixed-mark limits on their respective domains in [PA39](pa39.md), [MA39](matching39.md) for the nonzero-integral sinc example, or [SF40 §5](suffix40.md) for the high-coupling MC35 reading with nonzero second wave. Apply the WT40 time filter with step $m$ and order 16, then its spatial filters with all steps $m$ and any fixed $k\ge2$. The extra squared multipliers in the fixed-time limit are
$$
 [(1-e^{-E})/2]^{32}\prod_{v\in V}|\sin(v\cdot p/2)|^{2k}
$$
at total energy $E$ and total momentum $p$. The surviving wave in each cited expansion has a density in the individual momenta. The excluded planes of the total momentum have zero measure. Thus the filtered mark retains positive weight in every sufficiently small open positive band. Fixed-time polynomial approximation in $e^{-H_m}$ on compact positive bands gives $c_u\ge c_E e^{-auE}$ eventually for each small fixed $E>0$. Sending $E$ down to zero **after** this bound gives $c_u=L^{-o(1)}$. No convergence at growing wait has been inserted.

Take the $b=0$ grids of WT40 §3, $M=L^{\mu+o(1)}$, $\mu=1-2\sigma>\delta'>0$, $r=2\lceil L^{\delta'}\rceil$, $b_0\le L^{-r(\nu+o(1))}$ with $\nu>0$. At $j=\lceil r\log_2(2/c_u)\rceil+2=o(r\log L)$, (8) gives
$$
 P_1(Y>2^{-j})\ge P_1(S>c_u/2)\ge c_u/2,\qquad
 P_0(Y>2^{-j})\le L^{-r(3(\mu-\delta')-o(1))}.                         \tag{9}
$$
Hence the WT40 binary cost has log at least $(3(\mu-\delta')-o(1))r\log L$, contradicting its proposed upper input for every $\delta<\delta'$. The threshold belongs to the stated list even though selecting this one index uses $c_u$. On the concrete high endpoint $\beta=m^{16}$, $n=4\lceil m^2\log m\rceil$, [H37 (1)](heat37.md) supplies polylogarithmic $\log Z_{n/2}$, so the other binary criterion premise can hold. This obstruction also applies to the simpler score $S$, or directly to $H$ at threshold $c_u/2$, by (8) and Jensen. In particular true acceptance there is at least $L^{-o(1)}$ without evaluating high powers.

For a growing-support control use the first section's packet scale $s$, all difference steps $s$, a fixed order $k\ge2$ in space and the same bounded time filter in $s$ units. Take $w\asymp s$, so $M\asymp n/s$. Its lag return is bounded below by a fixed $\zeta>0$ uniformly for $u/s\in[0,1]$ by the same multiplier argument and continuity. The spatial covariance proof in §3 applied to $H$ gives $\operatorname{Var}_1 H=o(1)$, hence $\operatorname{Var}_1 S=o(1)$. Take $r=2\lfloor c M/2\rfloor$ with sufficiently small fixed $c>0$. For the deletion parameters of WT40 use window one, fixed $0<\eta<1/4$, then $A$ sufficiently large, then $c$ sufficiently small that $b_0\le(\zeta/4)^r$ eventually. In (9) replace $c_u$ by $\zeta$. The true probability tends to one and the independent probability is at most $\exp(-c' M)$ by further decreasing $c$ in (8). The cubic rate in (2) was for a different event.

## Controls and next step

The proof uses the original sign marginals in the denominator. A common latent bit shared by many cells can invalidate an independent-site denominator. A half mixture of perfect copies of a fair length-$N$ string and independent fair strings has mean information of order $N$, yet on about half the trials its log likelihood is negative. If all sites copy one pair, even the information per site vanishes. The [diagnostic](contrast40.py) and [output](CONTRAST40.txt) test these failures, the unobserved projection, compact form pairing and shared-list identities. They use no Wilson data. Direct independent-event counting at probability $p>0$ costs at least $(1-p)/(p\xi^2)$ independent full trials for relative RMS error $\xi$. A small additively estimated null probability cannot establish the required rate.

Search of the pinned handoff, default branch and open PRs included Wilson paired information and binary events. Read [GI35](geom35.md), [TH37 §2](theta37.md), [FD38 (2)](finite38.md), [NT39](tensor39.md) and [sources39](sources39.md). For background on bounded conditional increments see Steven R. Howard, Aaditya Ramdas, Jon McAuliffe and Jasjeet Sekhon, [Lemma 3(c) and its proof on p. 49](https://arxiv.org/pdf/1808.03204). Only the scalar fixed-sample argument proved above is needed. A next question is whether a comparable concentration of conditional histories holds for the **original** packet at the unsmoothed MC35 crossing, where the fixed-box signed estimates used in (5) are unavailable. None of these lower bounds identifies all local sectors or decides the general gap or vacuum problem.

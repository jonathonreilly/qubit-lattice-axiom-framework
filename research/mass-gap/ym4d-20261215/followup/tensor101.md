# DE101. Deleting Gaussian seam readings with spatial detours

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor lane. Working argument on the supplied Wilson model, input 843ec5851. No framework or arithmetic premise. Independent verification open.

Use the ordinary isotropic four-dimensional SU(2) circle of [ES100 §5](entropy100.md) with probability Haar, half trace, $\beta>0$, even spatial side $s\ge8$, $V=s^3$, $N=3V$, even $B=2d\ge6$. Keep its $A,G,U_w,Z,m_w$ and full normalized log heat $G_b=\log\operatorname{Tr}(T/\|T\|)^b$. For integers $2\le l<d$ set
$$
                   b_*=(G_l-G_B)/(d-l).
$$
Write $D$ for the opposite signal, the two incident arrays summed in their common gauge, with the independent seam gauges used in ES100 §5. Write $Z_t=tD+W'_t$ with a fresh Brownian motion and $Z=Z_\beta$. An auxiliary reading above $\beta$ continues this same path. It makes no change to the coupling.

## 1. At the original precision

A set $S$ of omitted links admits the detours used below if each $e\in S$ has a spatial plaquette whose other three edges lie outside $S$. For instance all links in direction one whose base has even second coordinate form such a set of size $V/2$, using the plaquettes in directions one and two. Every subset works. Each retained edge can be used at most four times since the chosen plaquettes are distinct. For each of the $4N$ starting coordinates $j$, choose a deterministic such set $S_j$ of size at most $k$. Write $c_j=Z_{S_j^c}$. Then, for $t\ge1$ and absolute constants,
$$
 \boxed{\displaystyle
 \int_0^\beta\sum_j E\operatorname{Var}(m_{w,j}(Z)\mid U_w,c_j)\,dw
           \le C e^{C(k+t)} b_* + C V e^{-t}.}                     \tag{1}
$$
Twice the left side is the integrated mean square change under independent posterior redraws given the displayed data, with neither adjacent label retained. Random sets chosen independently of the experiment are allowed by averaging. This result does not include arbitrary hidden positions or adaptive choices as in ES100 (7).

For a *single* such set $S$, the integrated estimate for the sum can replace $CV e^{-t}$ by $C e^{-t}$. In particular
$$
   I(G;Z_S\mid Z_{S^c})\le C e^{C(k+t)} b_*+C e^{-t}.              \tag{2}
$$
The gain over the factor $e^{2\beta k}$ in ES100 (7) is uniformity at large coupling on the indicated geometry. For $V\ge\beta\ge2$, even $l$ near $d/2$, $l\ge6$, [CP100 (1)](period100.md) gives $b_*\le CV/B$. Taking $k,t$ near $c\log B$ for sufficiently small absolute $c$ makes (1) per site $O(B^{-c'})$ with $c'>0$ absolute, even on joint sequences. At fixed coupling the same conclusion holds with a coupling-dependent prefactor by $G_2\le C_\beta V$. This does not sum over a whole partition of deletions.

### Proof

In the seam-label factorization of ES100 the two adjacent labels $R=(Y_{d-1},Y_{d+1})$ separate $G$ from $(D,Z)$. Indeed conditional on these labels the rank-one factors at their seams split the intervening raw histories from the outside. The two rows, their joining transport, the independent common gauge and noise defining $(D,Z)$ are internal. Also $Z$ is generated from $D$ with independent noise. Hence ES100 (6) and the information derivative in §2 there give
$$
 I(G;D\mid Z)\le I(G;R\mid Z)\le 2b_*,
 \qquad
 \int_0^\beta E|E[A\mid U_w,D]-E[A\mid U_w,Z]|^2\,dw
                      =2 I(G;D\mid Z).                             \tag{3}
$$
The derivative uses nested observations $(D,Z)$ and $Z$. Adding $Z$ to $D$ has zero effect on the first predictor.

Fix one deletion set, write $c=Z_{S^c}$, $X=Z_S/\sqrt\beta$ and let $a_e$ be twice the ordered product of $Z_f/|Z_f|$ along its detour with inverse for reverse orientation. Put
$$
          H=\beta\sum_{e\in S}|D_e-a_e|^2,\qquad
                         E e^{c_0 H}\le e^{C_0 k} .                  \tag{4}
$$
To verify (4), write $D_e=x_e+y_e$ in the common frame and $Z_f/\beta=D_f+\xi_f/\sqrt\beta$ for standard independent four-dimensional normal vectors. Then
$\big|Z_f/|Z_f|-x_f\big|\le |y_f-x_f|+|\xi_f|/\sqrt\beta$
by normalization compared with $2x_f$. The square of $|y_f-x_f|$ is twice the action of the intervening temporal face. The same chord identity compares $x_e$ with the detour of the three exact $x_f$. Telescoping unit products and using the bounded multiplicity proves
$H\le C\beta\sum_{p\in F}h_p+C\sum_{f\in J}|\xi_f|^2$
for at most $Ck$ distinct faces and edges, $h_p=1-\operatorname{Re}U_p$. Now use the ordinary Wilson estimate [AT97c (3)](arithmetic97c.md),
$E\exp[(\beta/4)\sum_F h_p]\le 2^{3|F|/4}$,
and Gaussian moments. No conditional plaquette bound given the readings is asserted.

Flag $E_0=\{H>C_1(k+t)\}$, with $C_1$ large absolute, and append to $c$ the observation $J_0$ consisting of the flag and, only on $E_0$, the entire $X$. With $h_2$ binary entropy, (4) gives
$$
 I(G;J_0\mid c)\le h_2(P(E_0))+\tfrac12 E[H1_{E_0}]\le Ce^{-t}.   \tag{5}
$$
Indeed the flag is determined by $D,c$ before the missing noise, so on the flagged part compare $X$ to a unit normal with mean $\sqrt\beta\,a(c)$. This step prices the rare event by information and avoids multiplying its probability by $\beta$.

For fixed $U_w,c,J_0$ on the unflagged part, the channel $D\mapsto X$ has unit Gaussian covariance and means in a ball of radius $r=\sqrt{C_1(k+t)}$. Any two laws have overlap at least $2\Phi(-r)$ by bisecting their line of centers. Thus conditional expectation from $D$ onto $X$ has squared norm at most $1-2\Phi(-r)$ on centered functions. Indeed the return kernel $D\to X\to D'$ contracts oscillation by this factor and is positive self-adjoint. Iterating on bounded centered tests and using the spectral theorem gives the norm bound as in ES100 §5. For $a_j^*=E[A_j\mid U_w,D]$ the variance of its prediction from $X$ on this fiber is therefore bounded by
$[2\Phi(-r)]^{-1}$ times its mean squared prediction error. On the flagged part this variance is zero. Dropping the flag from the error by projection and using $[2\Phi(-r)]^{-1}\le Ce^{C(k+t)}$ proves the desired bound for the variance with $J_0$ retained.

Without $J_0$, the original variance is bounded by the variance gain from adjoining **both** $J_0,X$ to $U_w,c$. Split that gain by first adjoining $J_0$. Its integral on any one coordinate costs at most twice (5) by the Gaussian information derivative, and so does the sum of all coordinates when the set is common. The second gain was just bounded by the corresponding component error in (3) times $Ce^{C(k+t)}$. Summing proves (1) and its common-set version. For that version the original integral equals $2 I(G;Z_S\mid c)$ by the same derivative. This proves (2).

## 2. Independent omissions on a positive fraction of the lattice

Take $0\le u\le\beta$ and fix a candidate list $J$ of links on the opposite seam. Omit each independently with probability $p$ to form a random subset $S\subset J$. Coins are independent of all fields. Keep
$$
    \mathcal C=(S,Z_{S^c}),\qquad Q=(Z_h-Z_\beta)_{J\setminus S},
                  \qquad \beta<h\le2\beta.
$$
Thus retained candidates receive extra precision. For any fixed $\beta>0$, **even for $J$ the entire seam**, if
$p\le 1-(\beta/h)^{1/L}$ with $L=C_2(1+\beta)^2 e^{4\beta}$ and $C_2$ sufficiently large absolute, then
$$
               I(G;Z\mid U_u,\mathcal C,Q)\le 2b_*.                         \tag{6}
$$
With $J$ admitting the detours of §1 one can instead use absolute $c,C,\nu>0$ independent of the coupling, and
$$
 \boxed{\quad
 0<p\le c\log(h/\beta)\quad\Longrightarrow\quad
 I(G;Z\mid U_u,\mathcal C,Q)\le 2b_*+
         C|J|p\left(\frac{p}{\log(h/\beta)}\right)^\nu .
 \quad}                                                            \tag{7}
$$
A redraw of $Z$ given $(U_w,\mathcal C,Q)$ has integrated squared prediction change on $[u,\beta]$ at most **sixteen** times the right side for the original $m_w(Z)$, and four times for the predictor using all four data. The difference matters because $Q$ can change a prediction even with all of $Z$ available.

### One-coordinate comparison

For a mixture $\mu$ of standard normals with means in a ball of radius $R$, one can use the log-Sobolev bound
$$
 \operatorname{Ent}_\mu f^2\le 2L_R E_\mu|\nabla f|^2,\qquad
             L_R=C_3(1+R^2)^2e^{R^2/2}.                           \tag{8}
$$
Here is a derivation. Use the standard unit Gaussian inequality (as in [SP95 §2](probes95.md)) inside each component $\gamma_a$. For the variance of component means, integrate their derivative on the segment from $a$ to $b$. The intermediate density at fraction $z$ is bounded by
$e^{R^2/2}[(1-z)\gamma_a+z\gamma_b]$
by the weighted geometric mean and $|a-b|\le2R$. Cauchy and averaging therefore give Poincaré constant at most $1+2R^2 e^{R^2/2}$.

For entropy set $v_a=E_{\gamma_a} f^2$. Jensen bounds the remaining component entropy by $E_{a,b}v_a\log(v_a/v_b)$ for independent component indices. Jensen under $f^2\gamma_a/v_a$ bounds that integrand by
$$
 \int f^2\log(\gamma_a/\gamma_b)\,d\gamma_a
 =\tfrac12|a-b|^2 v_a+2(a-b)\cdot E_{\gamma_a}(f\nabla f).
$$
Thus $\operatorname{Ent}_\mu f^2\le 3E_\mu|\nabla f|^2+6R^2 E_\mu f^2$. Apply this to $g=f-E_\mu f$ and add $2 E_\mu g^2$ to bound the original entropy. For this last centering inequality, the second derivative of $\|E_\mu f+z g\|_q^2$ in $z$ is at most $2(q-1)\|g\|_q^2$ for $q>2$ by Hölder. The first derivative at zero vanishes. Integrate to $z=1$, then differentiate the bound in $q$ from the right at $2$ where equality holds, as in [RP95 §1](sparse95.md). Poincaré now gives (8). Smooth cutoffs and limits suffice throughout, since the Gaussian likelihood ratios used below and their first derivatives have at most exponential growth in the radius at fixed parameters.

Replace one candidate observation at a time, holding $U_u$ and all other current observations and masks as side data $K$. At this candidate $e$, write
$$
       F(t)= I(G;Y_t\mid K),\qquad Y_t=\sqrt t D_e+N_0,
$$
where $N_0$ is an independent standard four-dimensional normal. The derivative is half the mean squared difference of the conditional means of $D_e$ given $(K,Y_t,G)$ and $(K,Y_t)$, respectively. Equivalently $2tF'(t)$ is the averaged relative Fisher information in $Y_t$ by differentiation of Gaussian densities. This is [RP95 §2](sparse95.md) with bounded signals. Apply (8) at fixed $K$ to the square root of the density ratio conditional on $G$ relative to the marginal. With $R=2\sqrt h$, one gets $F(t)\le L t F'(t)$ for $\beta\le t\le h$. Integrating gives $F(\beta)\le(\beta/h)^{1/L} F(h)$. The retained pair at $e$ is equivalent to $Y_h$ and an independent Brownian bridge, so random retention with probability $1-p$ gives at least the original information in this comparison.

For (7), always retain the three detour observations in $K$. Put $H_e=\beta |D_e-a_e|^2$ as in (4) for this link alone, and use the ball of radius $R=\sqrt{2T}$ about $\sqrt t\,a_e$, $T\ge1$. The part $H_e\le T$ gives a mixture supported in that ball in its mean parameter. We claim uniformly on this whole interval
$$
                    F(t)\le L_R t F'(t)+ C e^{-cT}.                \tag{9}
$$
At fixed $K$ decompose the marginal $\mu$ into the two Gaussian mixtures from $H_e\le T$ and $H_e>T$, with their actual conditional masses. Write $f_G=dP(Y_t\mid G,K)/d\mu$. Decompose the entropy of $f_G$ over this mixture and average over $G$ given $K$. The within-good entropy with its mass is at most the full Fisher term in (9), by applying (8) to $\sqrt{f_G}$ on the good component and dropping its indicator from the nonnegative integral. The entropy of the two means costs at most the binary entropy of the two masses. Indeed sample a flag from its marginal posterior given $K,Y_t$ independently of $G$ conditional on those data. This gives precisely that entropy of means after averaging. Its average over $K$ is $O(e^{-cT})$ by (4).

For the remaining within-bad entropy, the subtracted means times their logarithms have nonnegative average by Jensen. For every $G$, with $D'_e$ a fresh conditional draw given $K$,
$$
       \log f_G(y)\le \tfrac12 E[|y-\sqrt t D'_e|^2\mid K].
$$
This follows by bounding the numerator by the normal peak and using Jensen on the denominator. Average $f_G(y)$ first over $G$ given $K$ to get one. Integrating this upper bound against the bad component with its mass and averaging $K$ costs at most
$C E[1_{H_e>T}(1+H_e+E[H_e\mid K])]\le Ce^{-cT}$
by Cauchy, conditional Jensen and (4). This proves (9) without a worst-case claim on the conditional tails.

For any $p\le 1-(\beta/h)^{1/L_R}$ it follows that
$$
                 F(\beta)\le (1-p) F(h)+ C p e^{-cT}.
$$
Integrate (9) after subtracting its constant error, using monotonicity if $F(h)$ is below that constant. Since $L_R\le C e^{CT}$, a sufficiently small absolute multiple of $\log(\log(h/\beta)/p)$ can serve as $T\ge1$ after reducing the allowed constant in (7). Summing these single-coordinate losses yields
$I(G;Z\mid U_u)-I(G;\mathcal C,Q\mid U_u)$ at most the second term of (7), or zero as an upper bound in (6). Finally,
$$
 I(G;\mathcal C,Q\mid U_u,Z)\le I(G;D\mid U_u,Z)\le I(G;D\mid Z)\le 2b_* .
$$
The penultimate comparison uses the independent starting Brownian bridge given $G$. The chain rule proves (6) and (7).

### Prediction and the remaining charge

Write $P_Z,P_M,P_D$ for predictions of $A$ given $U_w$ and, respectively, $Z$, $M=(\mathcal C,Q)$ or $D$. Conditionally on $D$ the observations $(Z,M)$ use independent randomness from the starting experiment. Thus the integral over $[u,\beta]$ of $E|P_Z-P_D|^2$ costs at most $4b_*$ by (3), and that of $E|P_M-P_D|^2$ is
$2 I(G;D\mid U_u,M)$, at most twice the right side of (6) or (7) by the same comparison with $I(G;Z\mid U_u)$. A redraw of $Z$ given $U_w,M$ has squared prediction change at most $2E|P_Z-P_M|^2$ in expectation. The triangle inequality in squared form gives the stated factor sixteen. For a predictor using $Z,M$ together, the integrated price equals $4 I(G;Z\mid U_u,M)$ directly.

Removing the extra precision leaves the **signed** difference
$$
 I(G;Z\mid U_u,\mathcal C)-I(G;Z\mid U_u,\mathcal C,Q)
       = I(Z;Q\mid U_u,\mathcal C)-I(Z;Q\mid G,U_u,\mathcal C).                    \tag{10}
$$
The first term on the right alone is at most $2|J|\log(h/\beta)$ by data processing through $D$, Gaussian differentiation and predicting each retained $D_e$ by $Z_{t,e}/t$ at precision $t$ (risk $4/t$). This loses the small factor $p$ in (7). At fixed coupling and $p>0$, it does not vanish per site for $|J|$ proportional to $V$ as an upper allowance. Estimate the difference at that fixed $p$ before trying to remove the retained labels as well. Equations (1), (6) and (7) leave the independent redraw given $U_w$ alone open.

## 3. Replication, limits and controls

The charges in (1) and (6)–(7) are for one circle. Independent copies, with a separate realization of the pins and mask in each, multiply all the information and mean square costs by the number of copies. At fixed pins, the conditional laws of the two completions must be independent for the variance identity. For example for (6) one unbiased read of the integrated squared change per site takes a uniform $w$ on $[u,\beta]$, one draw of $(U_w,\mathcal C,Q)$ and two independent completions at that common value, using the exact predictors. The read is bounded by $48(\beta-u)$ since each $A_e$ has length at most two. Thus $\lceil48^2(\beta-u)^2/(\epsilon^2\zeta)\rceil$ independent repetitions suffice for additive error $\epsilon$ with failure probability $\zeta$ by Chebyshev, ignoring a zero-length interval. Repeating a single completion gives zero. The estimate assumes exact evaluations and draws. Rejection for a binned pin of probability $a>0$ costs $2/a$ full proposals on average for two completions and tests only the binned experiment. Independent continuous pins almost surely do not agree.

For all the following controls use the spatial-first order in ES100 unless indicated otherwise.

* The sign transfer of ES100 §5 has the analogue of (6) by the same bounded-signal argument with $\beta=1$. For every fixed $p<1$, even the original retained readings identify the constant sign with error tending to zero at fixed $B$ as the number $n$ of coordinates grows. Indeed given a constant sign and $m$ retained coordinates the error from the sum is $\Phi(-2\sqrt m)\le e^{-2m}$, averaging to at most $(p+(1-p)e^{-2})^n$. The chance of a nonconstant bond list is $O_B(e^{-4n})$ by the two necessary transitions. Thus $I(G;Z\mid \mathcal C)\to0$ by the conditional entropy of the finite bond list. But $4I(G;Z)\to4\log 2$. This is an abstract nonlocal example concerning absolute costs. Its lost bit is subextensive.
* For the two-sign Markov transfer of physical eigenvalues $1,e^{-aE}$, with $aB\sim C_*\log L$ and $L=as\to\infty$, $G_B=\log(1+e^{-aBE})$. The centered unit state returns $e^{-a j E}$ over $j$ steps after any prior wait. For $E=g>0$ the log heat is $L^{-C_*g+o(1)}$. For $E=L^{-2}$ it tends to $\log 2$ and the return tends to one at each fixed physical increment. In both examples $b_*\le C/B$ for $l$ near $d/2$. More sharply $b_*=O(aL^{-2})$ in the latter case by differentiating the elementary log heat. A small deletion budget cannot test every surviving state.
* For free Bose energies $\omega_j=\sqrt{m^2+|2\pi j/L|^2}$ the log heat is $\sum_j-\log(1-e^{-a B\omega_j})$, omitting the zero oscillator at $m=0$. At $m=0$ there are at least $c(L/(aB))^3$ nonzero modes with $a B\omega_j\le1$. This violates [GA30 (5)](activation30.md). For $m>0$ and $m C_*>3$, use $\omega_j\ge m-\epsilon+c_\epsilon |2\pi j/L|$ for $0<\epsilon<m-3/C_*$. Summing geometric series gives $O(L^{3-C_*(m-\epsilon)+o(1)})$. These are heat comparisons, without the bounded Wilson signal assumption.

For the Wilson **density** question, if the original $I(G;Z\mid U_u,\mathcal C)/V$ vanished for $J$ the entire seam and a sequence $p\uparrow1$ at fixed coupling after space then period, the same would follow with $\mathcal C$ removed. Indeed $I(G;\mathcal C\mid U_u)\le2\beta N(1-p)$ by comparison to centered Gaussian noise. Neither (6) nor (7) reaches those omissions.

For the actual Wilson test one still needs $I(G;Z\mid U_u)$, with no shared opposite coordinates, at arbitrarily small $u$ in [CP100 (10)](period100.md). For example at $aB\sim C_*\log L$, both $V(u/\beta)^2$ and that information bounded by $L^{\delta+o(1)}$ for some $0\le\delta<1$ in its small-$u$ range would meet GA30's heat requirement. This leaves its matching assumptions, the full zero space and nontriviality separate. None of those inputs, a vanishing residual at fixed coupling or a physical rate is proved here.

[Finite checks](tensor101.py) test detours on three tori, the likelihood-ratio identity underlying (10) on a 64-atom distribution, the different posterior flag used in (9), and fresh versus reused completions by rational arithmetic. They do not test a Wilson limit.

## 4. Source and comparison record

I reused [the initial comparison](reading-openai.md), [GA30](activation30.md), [LB100 §7](bridge100.md), [CP100 §8](period100.md) and the [round 100 record](sources100.md). The earlier [SP95](probes95.md) and [RP95](sparse95.md) replace observations by randomly reported *exact* links on incident rows. Here even the strengthened observations have Gaussian noise on the **sum**. The default-branch search for random erasure and Wilson seam estimates returned no match. The open PR search for Wilson and erasure returned a consolidation about records and Born statistics. Literature searches included Wilson transfer, entropy factorization and channel erasure comparisons. [Yury Polyanskiy and Yihong Wu, Propositions 15–16, PDF pp. 18–19](https://arxiv.org/pdf/1508.06025#page=18) compare contraction to a flagged erasure channel, one coordinate at a time with the other data held fixed. Formula (9) keeps a defect averaged in the actual spatial law. No priority inference.

I reopened the following argument ranges in the original LaTeX at [OpenAI math d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676), extending the previous readings through the subsequent steps. Access was to these selected sources through the repository connector. I did not rebuild the manuscripts, check the complete dependency chains, verify a prime-counting theorem or replay a formal proof. The comparisons concern methods.

1. [Euclidean geometry, width.tex 37–162](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L37-L162). In the exposed tag construction with $w\ge h$ and the stated large gap, keep through $\lfloor s/h\rfloor$ errors, price the rest by $(hz)^{1+\lfloor s/h\rfloor}(1+z+1/h)^s$, then route the exact corrections into a short list. Splitting a wider payload copies the same tags on each slice and charges substitution. Our rare correction in (5) includes the flag itself. There is no tensor-power tail estimate for correlated spatial omissions.
2. [Arithmetic tensor geometry, 2373–2502](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2502). Under the modular-flat hypothesis, correlated diagonal signs kill inconsistent symbols and common permutations equalize the survivors. At cosine $\gamma$ the powered projection uses $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ independent samples. Approximation before tensoring keeps individual widths in the separation argument. The two-error trace bound then pays the diameter times the log of the **whole** format, including zeros. Our per-coordinate gain comes from conditioning first in (4)–(5), without a rank or modular hypothesis.
3. [Adelic comparison, 16326–16510](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16326-L16510). Use one sample for the dyadic replica levels. Decreasing tail unions of success events retain probability at least one half. Positive cylinder probabilities allow simultaneous realization with the template tests. After fixing the limiting phases, take $\eta\ge\sqrt{\epsilon'_k}$ on the successful mesh and choose a high successful replica number for the finite calibration. This order avoids assuming independence of success indicators. It cannot justify independent posterior draws or an all-wait estimate.
4. [Simultaneous adelic comparison, 8267–8476](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8267-L8476). Raising a reading uses an old maximizing basis and the cleared Cramer relation. The reverse bound completes the coordinates in two orders with fresh residue labels, a common band and sufficient alphabet sizes. Basis exchange preserves the combined row list. Subsequent sensors have separate seeds and add their own baseline. In (10) both costs must use the same original observation. Extra precision has an explicit price.
5. [Dedekind application, 11205–11488](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11205-L11488). Auxiliary fan splits through degree $2k$ give unique components modulo already known signals. Multiplying by letters preserves that submodule, with separate copies at different degrees. A low residue recovers the pad, its displacement falls below the window and the correction cancels. The final contradiction compares the lower growth proportional to $\lfloor\sqrt{\log m}\rfloor$ and the vanishing upper on the *same* family. Here single-side terms in (10) cancel by chain rule. No pad identity cancels the surviving conditional terms.

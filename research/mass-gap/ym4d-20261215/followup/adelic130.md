# SD130. Which covariance is paid by a selection?

21 December 2026. Working arguments, no framework or empirical input and no independent or formal verification. Keep the supplied pure isotropic four-dimensional Wilson SU(2) action with probability Haar and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. The counterexample below is a comparison transfer only.

## 1. A signed test with linear selection price

Use the complete antipodal rows at even period $p\sim Cm\log S$, $S=s/m$, with [WH129](whole129.md)'s enlarged side or $s=m^{12}$. Use the actual symmetric Perron-normalized transfer $R$, including both half spatial weights and all temporal transports. Average the eight flat center twists in each gap. Write
$$
 g_p=\log\operatorname{Tr}P_0R^p,\qquad K=P_0R^{p/2}.
$$
This $g_p$ is WH129's $g_{p/2}$. The raw joint density is $K(x,y)^2 e^{-g_p}$. Observe both complete rows by [OP127 §2](outside127.md)'s private binary readings with independent $1/16$ flips. At the enlarged side take cell diameter $h^{-J}$ and code length $O_J(\log h)$ per link, $h=2+s+\beta$. A quaternion cube grid restricted to the group, discarding null cells, gives polynomially many cells in $h$. For every fixed $a>0$ take $J$ and then the code length constant sufficiently large. If $F$ is the noisy joint law, the matrix of entrywise roots satisfies
$$
 \|\sqrt F\|_{\rm op}^2\le e^{-g_p+h^{-a}} .
$$
Indeed the raw log oscillation on any cell pair is $O(\beta s^3 h^{-J})$ by the six incident plaquettes and integration. Spreading the cell table uniformly thus costs this much on the log scale by positivity. Before averaging, the square-root kernel is $K e^{-g_p/2}$ of norm $e^{-g_p/2}$. After the channels, subadditivity of square root gives an entrywise majorant by the cell root matrix multiplied on either side by channel root matrices. The latter have squared norm $1+o(h^{-a})$ by tensoring the single-link Grams as in [DC128 §1](decoy128.md). There is no extension of an adjoint-wall padding estimate to the enlarged side here.

Put $D=F_X\otimes F_Y$. For any law $T$ on observed histories let $U=D_{\rm KL}(T\Vert D)$, $V=D_{\rm KL}(T\Vert F)$ and $I=I_T(X;Y)$. Fix a pair of orders. On each common prefix $X_{<j},Y_{<i}$ let $x,y,c$ be the two next-bit forecasts and covariance under $F$ and $x',y',c'$ those under $T$. Use the original Wilson posterior even on selected histories when computing $x,y,c$. Put
$$
 A=\frac{c}{x(1-x)y(1-y)},\quad W=\sum c^2,\quad
 w=E_T W,\qquad b=E_T\sum A(x-x')(y-y').
$$
Then for an absolute constant $B$,
$$
 \begin{aligned}
 |V-U+b|&\le B(w+\sqrt{wI}),\\
 g_p&\le U+I-b+B(w+\sqrt{wI})+h^{-a},\qquad I\le U.             \tag{1}
 \end{aligned}
$$
In particular, on a selected set of $D$-mass $e^{-u}$ use $T=D(\cdot\mid\text{set})$. It suffices that $u+w+(-b)_+=o(s)$ there. This removes the product $u\sqrt{w+1}$ from [the earlier signed test (5)](pre129.md) **by changing the two comparison forecasts**. A conditional set need not be rectangular. For a rectangular selection $I=0$ and each primed forecast uses only its own selected law. Even on a nonrectangular set the primed forecasts need no new Wilson coupling between the two independently generated circles.

To prove (1), the true conditional bit-pair density relative to its two local marginals equals $1+A(X_j-x)(Y_i-y)$. It is a ratio of next-bit probabilities before and after adding the opposite bit and lies in $[1/15,15]$. The product on the whole grid telescopes to $F/D$. Its log differs from the sum of linear terms by at most a constant times $W$, since each forecast variance is bounded below by $15/256$. Conditional expectation under $T$ gives $U-V=b+E_T\sum A c'+O(w)$. By the two chain rules $I$ is the sum of the expected conditional bit-pair informations. Each is at least $8(c')^2$ by Pinsker, since the conditional table has total variation $2|c'|$ from the product. Cauchy gives the first line, including for deterministic selected bits. Finally Jensen on the affinity against $T_X\otimes T_Y$ gives $g_p-h^{-a}\le V+I$. Relative entropy against $D$ splits as $I$ plus both marginal divergences.

**Exact cancellation test.** At each prefix define $l(a,b_0)$ to be the log conditional density ratio just used, evaluated at bits $a,b_0$. Let $L$ be its conditional mean under the *product* of the two primed forecasts and $J=l(1,1)+l(0,0)-l(1,0)-l(0,1)$. There is no quadratic remainder in
$$
     U-V=E_T\sum (L+J c').                                       \tag{2}
$$
This follows by subtracting the product table from the joint table. Keep $Jc'$ when the selected bits are dependent. In particular, replacing $b$ by $E_T\sum L$ in (1) leaves only $B\sqrt{wI}$ as error. This allows extensive $w$ on a rectangular selection if the actual signed log sum is favorable. It does not justify omitting its negative part.

These are sufficient tests on the supplied dynamics. In the enlarged-side case (1) with sublinear right side would give the centered physical edge $2/C$ under all the [WH129 (1)–(3)](whole129.md) premises. The required Wilson estimate remains open.

### Keeping all original forecasts

There is also an exact signed test with **no primed forecasts and no $w$**. Let $x^0,y^0$ be the original one-sided forecasts and $L^0$ the mean of $l$ under their product at the current cell. Put $e_j=X_j-x^0$, $f_i=Y_i-y^0$ and
$$
    A_T=E_T\sum_{ij}\big(L^0_{ij}-J_{ij} e_j f_i\big).
$$
For any selection, with an absolute $B_0$,
$$
 |U-V-A_T|\le B_0\sqrt U(\sqrt U+\sqrt V),\qquad
 g_p\le B_0'\{U+(-A_T)_+\}+h^{-a}.                               \tag{2a}
$$
In general the realized cross term must stay. There are two useful ways to eliminate almost all of it.

* For $T=T_X\otimes F_Y$ or its transpose its mean is zero in every cell.
* Generate $T$ in synchronized order, choosing at step $j$ any coupling of the two one-sided forecasts given both pasts. This is a bicausal coupling. Its price $U$ is the sum of the expected mutual informations of these conditional couplings. In this case
$$
   A_T=E_T\left[\sum_{ij} L^0_{ij}-\sum_j J_{jj}\gamma_j\right],       \tag{2b}
$$
where $\gamma_j$ is the covariance chosen at the current step. Indeed for $j>i$ the multiplier $J_{ij}f_i$ is known before drawing step $j$, and $e_j$ is centered there. Transpose for $i>j$. On the diagonal the conditional covariance is specified by the sampler. Using a common uniform variate to couple the two Bernoulli readings at $k$ adaptively chosen synchronized steps and independent variates otherwise costs at most $k\log 2$ in $U$. Either orientation of the common variate for the second reading works. The same intervention can still change the off-diagonal $L^0$ throughout the future.

For the proof, the bilinear expansion on two bits gives the cell identity
$$
 l(X_j,Y_i)=L^0+ e_j [l(1,Y_i)-l(0,Y_i)]
                 +f_i[l(X_j,1)-l(X_j,0)]-J e_j f_i.
$$
The first bracket summed over $i$ is the logit change from predicting $X_j$ with its own past to predicting it with its own past and all of $Y$. The other bracket telescopes in the opposite direction. For this first sum call the two forecasts $a,b$ and let $r$ be the full-opposite forecast under $T$. The expected contribution is $E_T\sum_j(r-a)(\operatorname{logit}b-\operatorname{logit}a)$. By the chain rule revealing $Y$ first and Pinsker, $E_T\sum_j(r-a)^2\le U/2$ and $E_T\sum_j(r-b)^2\le V/2$. The logit is Lipschitz on the flipped range of $a,b$. Apply Cauchy, repeat with $X$ first and sum to prove the first estimate. Absorb half of $V$ and use $I\le U$ to prove the second. In (2b), $L^0=A(x-x^0)(y-y^0)+O(c^2)$ and $|J|\le C|c|$ by the same ratio bounds. Thus with $\tau$ as in [the signed test (4)](pre129.md), $U+w+(-E_T\tau)_+=o(s)$ also suffices for these couplings, since $\sum E_T\gamma_j^2\le U/8$.

The first Wilson experiment for (2b) can use identical orders and couple only the first readings on a fixed list of $o(s)$ links that close cycles. While the first link readings in each prefix still extend a forest, their current $l$ vanishes by independent vertex gauges on the two rows. This does not bound their effect on future terms. At the chosen steps test both orientations, retaining **every** future term of $L^0$. Reverse course if the effect ends at the coupled readings. Indeed if $F$ is a product of independent correlated bit pairs in matching order, all off-diagonal $l$ vanish and each diagonal $L^0$ is independent of the past. In this control $k$ common steps change $A_T$ by only $O(k)$ since $J$ is bounded. Large nonlocal changes of future predictions would be essential for this intervention to offset an extensive deficit.

## 2. True-law selection still requires a price

[The independent-history example (1)](pre129.md) left the true-law case open. The multiplier $U$ in [OP126 (1)](outside126.md)'s *true-law* $UW$ criterion cannot in general be lowered to $o(U)$ even for $U$ of logarithmic order. At $n=s=m^{12}$ and the same $p$, there are strictly positive symmetric positive-definite transfers of Perron value one with the identity projection, and full, injective binary codes before noise, such that
$$
  g_p\asymp -\log Q_2(F)\asymp n,\qquad
  F\{W\le C_1 n/\log n\}\ge n^{-4}.                              \tag{3}
$$
Here $Q_2(F)=\operatorname{Tr}[((\sqrt F)^*\sqrt F)^2]$ with entrywise roots. The fixed order below uses all coordinates. The example has no claim to Wilson locality. The point is the distinction between the true posterior on a selected path and the posterior *conditioned on the selection*.

### Transfer and selection

Put $u=\log n$, $N=n^2$, $r=k/(2N)$ for $0\le k\le N$ and $r_*=1/2$. A row consists of the index $k$ and two words of $n$ fair signs each, called A and B. For a desired antipodal correlation $z\in[0,1/2]$, set $t(z)=z/(1+\sqrt{1-z^2})$. A binary symmetric stochastic chain whose one-step nonconstant eigenvalue is $t(z)^{2/p}$ has period-$p$ trace $1+t(z)^2$ and antipodal law $(1+zab_0)/4$ on signs $a,b_0$. This follows by squaring the half-period entries and dividing by the trace.

In block $k$ use the tensor product of these chains with correlations $r$ on A and $q(r)=\tfrac12 1_{r<1/4}$ on B. Its trace at $p$ is
$$
 H_k=[(1+t(r)^2)(1+t(q(r))^2)]^n .
$$
Multiply the transfer of each block by $(e^{-4ur^2}/H_k)^{1/p}$ and take the direct sum, then divide by its top eigenvalue. The heat is $\sum_k e^{-4ur^2}$ divided by $\max_k(e^{-4ur^2}/H_k)$. Thus $g_p\asymp n$ since each $H_k\ge(1+t(1/4)^2)^n$. The two antipodes have a common index of law proportional to $e^{-4ur^2}$ and, given it, independent sign pairs with exactly the specified correlations. Selecting $r_*$ costs probability at least $n^{-1}/(N+1)$. We only use this selection to lower bound a probability under $F$.

Read A first, increasing site order on $X$ and decreasing on $Y$, then B, then an ordinary fixed-length binary encoding of $k$. Repeat each individual bit consecutively an odd $L\asymp\log n$ times with fresh independent $1/16$ flips. Choose the length constant large enough that each whole-row channel root Gram differs from identity in operator norm by $o(1)$, by the per-bit off-diagonal $(\sqrt{15}/8)^L$ and restriction to valid words. The four-Gram expansion of OP127 §2 gives $Q_2(F)=(1+o(1))\exp(g_{2p}-2g_p)$, using the raw cycle identity. Since $0\le g_{2p}\le g_p$ this gives the indicated order.

### Bounds before the index is read

For a site in A, denote by $a,b_0\in[-1,1]$ the two separate posterior sign means given only the private repetitions so far at that site, starting from a fair sign. Its prefix likelihood relative to separate fair signs equals $1+r a b_0$. This is also true for a missing reading, whose mean is zero. The next $X$ forecast at fixed $r$ is
$$
   \tfrac12+\tfrac7{16}\frac{a+r b_0}{1+r a b_0}.
$$
Its derivative is bounded in magnitude by $C(1-a^2)$. The $Y$ formula interchanges the letters. Under the selected $r_*$ each one-sided sign is fair. After $l$ repetitions,
$$
   E_*(1-a^2)\le 2(\sqrt{15}/8)^l,                                 \tag{4}
$$
by averaging the two sign likelihoods and bounding their harmonic mean by their geometric mean. This summability keeps the price independent of $L$.

For the two A targets at sites $i$ on $X$ and $j$ on $Y$, let $d$ count other sites on which both words have already been read completely. The posterior log weight of $r$ under the **unselected** law is, up to a constant,
$$
     -4u r^2+\sum_v \log(1+r a_v b_v).
$$
Its second derivative is at most $-c_0(u+d)$, since odd completed repetitions give $|a_v|,|b_v|\ge 7/8$. Therefore the posterior variance is $O((u+d)^{-1})$ uniformly. Indeed from a grid mode the successive outward log ratios start nonpositive and decrease by at least $c_0(u+d)/(2N)^2$. Shifting a tail starting $j\ge4$ steps away back by $\lfloor j/2\rfloor$ bounds its mass by $\exp(-c_2(u+d)j^2/N^2)$ on each side. Integrate that bound, including the first four steps. An extra likelihood factor of log oscillation $D_0$ increases this bound on the second moment about the old mode to $O((1+D_0)/(u+d))$ by integrating the tail capped at one.

For distinct target sites the covariance comes only from the posterior on $r$. By taking two independent copies of $r$, the derivative bounds give
$$
    |c|\le C (1-a_i^2)(1-b_j^2)/(u+d).
$$
For $i<j$ the opposite targets are both unread, so $c=0$. For $i>j$, $d=i-j-1$. By (4) and Cauchy the sum of expected squares over the repetitions of this site pair is $O((u+d)^{-2})$. For $i=j$ there is no other overlap. The posterior pair is obtained by updating the sign pair of correlation $\bar r$ equal to the *prior* mean, $O(u^{-1/2})$ by Gaussian summation. Its conditional sign covariance is $\bar r (1-a^2)(1-b_0^2)/(1+\bar r a b_0)^2$. Thus the repetitions contribute $O(1/u)$ per matched site. Summing gives $E_*W_{AA}=O(n/u)$. A target in A opposite one in B gives zero, since just one B word has been touched and its whole marginal is independent of the index and both A words.

### Remaining cells and strict positivity

Once both A words have been read, the posterior weight of $r<1/4$ is $e^{-\Omega(n)}$ simultaneously at all B and index prefix lengths along a selected random history with probability $1-o(1)$. For each such $r$ the first flips of the two A words at each site have sign correlation $(7/8)^2r$, separated by a fixed amount from its selected value. Thus the affinity to the selected distribution on these $n$ pairs is at most $e^{-c n}$ by tensorization. Including all other observed bits only decreases affinity. This is the expectation under selection of the square root likelihood ratio, so Markov and a union bound over polynomially many indices and prefix pairs give the assertion after charging the prior odds $\le n$ at each index. For $r\ge1/4$ the B readings are separate, independent of the index. Hence all B–B and B–index covariances are exponentially small on this event.

For an A target opposite an index target, the latter side has already read all its A and B bits. Its B word contributes no index likelihood. The partial index likelihood has log oscillation $O(\log^2 n)$. The previous tail estimate and the A forecast derivative bound give $c^2\le C(1+\log^2 n)/(u+d)$ by Cauchy, with $d$ the number of completed A sites on the unfinished side. Summing over $d$, $L$ and the $O(\log^2 n)$ index readings costs $O(\log^6 n)$. The index–index grid is itself of size $O(\log^4 n)$. Intersect with the event for B and use Markov on $W_{AA}$. This gives selected probability at least $1/2$ for $W\le C_1 n/u$ with a suitable constant.

Finally add $e^{-n^2}(I+\Pi)$ to the normalized transfer and normalize again, where $\Pi$ is uniform redraw on the whole row. The result is strictly positive entrywise and positive definite. At period $p$ and $2p$ the trace change is $e^{-n^2+O(n)}$ by telescoping the powers, using dimension $(N+1)4^n$ and polynomial $p$. The change of the antipodal law in variation obeys the same bound by Cauchy on the entrywise squares of the half-period powers. All noisy prefix probabilities are at least $16^{-O(n\log n)}$, so the change of each posterior and of the entire sum $W$ is smaller than every inverse power. Increasing $C_1$ absorbs this error. This proves (3) with an event defined on the noisy readings alone. The perturbed transfer has a collapsing physical mode. For all large $n$ a top block is attained at the smallest $r\ge1/4$, since below that threshold $H_k$ is exponentially larger. The nonconstant binary A eigenvalue there is $t(r)^{2/p}$ times the top before perturbation, so the smallest nonzero physical energy is at most $O(m/p)=o(1)$ by the variational principle.

## 3. Controls and choice of next test

For $S^3$ independent binary modes with fixed physical energy $E>2/C$ and eigenvalue $e^{-E/m}$ the log heat is at most $S^{3-CE+o(1)}=o(s)$. The raw antipodal correlation $2 e^{-pE/(2m)}/(1+e^{-pE/m})$ gives $I_F\le 4S^3 e^{-pE/m}$ by chi-square and projection. Thus $T=F$ has $U=o(s)$, $8w\le I_F$ and $b=0$ under (1). One more binary rate $S^{-2}$ adds at most $\log 2$ to both information and heat while the physical gap collapses. In contrast the free massless Bose gas in a physical periodic cube with zero mode omitted has order $(S/\log S)^3$ modes of bounded period times energy, by counting nonzero lattice momenta with $\|j\|_\infty\le S/(12C\log S)$. Their log heat alone exceeds order $s$ on both choices of side. These spectral controls supply none of the phase or locality premises of WH129.

For the actual Wilson test first seek $T$ by independently restricting both readings to a common rectangular event of sublinear log price. Evaluate $E_T\sum L$ before taking absolute values. Then try a joint restriction and retain $Jc'$ in (2). The true-law example (3) rules out discarding the effect of selection on forecasts solely because the probability is inverse polynomial. If using rejection sampling, a set of $D$-mass $e^{-u}$ costs $e^u$ independent pairs of marginal draws on average. For each accepted history take **two fresh independent draws** from $T$ at a common prefix to evaluate $L$ without bias using the first draw's $X_j$ and second draw's $Y_i$. One actual paired draw instead includes $Jc'$. These statements assume the log table of the Wilson posterior is already available. Conditional sampling by rejection from $D$ has mean cost $1/D(\text{set and prefix})$ per accepted draw. For $c^2$ under $F$ use two independent copies of the estimator $(X_j^{(1)}-X_j^{(2)})(Y_i^{(1)}-Y_i^{(2)})/2$, from four fresh conditional pairs. Matching a prescribed $k$-bit prefix under $F$ by rejection takes at most $16^k$ pairs on average. No efficient sampler or discretization of the log table is assumed.

## 4. Source contacts and limits

After the [saved tensor reading](reading-openai.md), [OC127 §5](tensor127.md) and [the preceding comparison §5](pre129.md), the following original OpenAI TeX passages were reread at revision d8a83e95f2784780115951f4e26343f0de305676. They motivate bookkeeping tests. No arithmetic statement is a premise.

* [Euclidean geometry, exact.tex 232–268](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L232-L268) fixes the exterior and selector readings before summing compatible stream assignments. Here each ordered prefix belongs to one fixed noisy experiment. Changing the order of one word can invalidate the synchronized cancellation unless its sampler also changes.
* [Arithmetic tensor geometry, main.tex 2390–2437](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2390-L2437) uses fresh averaging after common alphabet permutations, charging the reciprocal squared cosine to the tensor power. In (2) a swap within one dependent draw can fail to produce the product expectation. For $d$ independent accepted draws, the average of any bounded statistic of magnitude at most $M_0$ has variance at most $M_0^2/d$, while the expected rejection cost is multiplied by $d$. Repeating an entire selection independently $d$ times multiplies the log price by $d$.
* [Adelic comparison, main.tex 14377–14413](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14377-L14413) moves a vanishing fraction to balance common histograms in pairwise comparisons. In (3) the entire selected mass vanishes. The positivity perturbation is estimated before division by noisy prefix probabilities.
* [Simultaneous comparison, main.tex 10328–10386](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10328-L10386) identifies which input remains fresh under each of two orders. In (2b) the later of the two bits remains centered conditional on both pasts. At a tie the chosen covariance survives.
* [Dedekind zeta application, main.tex 7339–7380](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7339-L7380) first removes a known difference, then retains the carry in the successive congruences and identifies a fresh digit. In (2a) subtracting the two original forecasts leaves a mixed term whose coefficient is the conditional log odds ratio. Its diagonal survives synchronized sampling.

For causal transport terminology compare Julio Backhoff Veraguas, Mathias Beiglböck, Yiqing Lin and Anastasiia Zalashko, [Proposition 2.3, (2.1)–(2.3)](https://www.mat.univie.ac.at/~mathias/Causal_arxive.pdf#page=3) in both directions. The conditioning proof above is direct. Targeted main and open-PR searches for Wilson prefix covariance, Wilson posterior drift, Wilson heat selection, bicausal and causal Wilson coupling, and literature searches on two-parameter martingales, posterior covariance and discrete causal transport supplied no Wilson upper used here. [Finite checks](adelic130.py) test the two log decompositions, the synchronized and reordered histories, the sign formulas and the block trace tuning. No continuum construction or mass gap is asserted.

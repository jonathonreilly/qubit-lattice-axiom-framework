# LP130. Average the Wilson source before testing the two readings

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument on [LP129 §5](lifts129.md) and [WH129](whole129.md). Independent verification open. No arithmetic or empirical premise.

The four-row event in LP129 (6) can miss the desired price even for a gapped product. A same-period repair uses the actual source posterior twice, with different observations. It admits a bounded test with a hard cap of $O(M\log(2M))$ conditional bit draws for $M$ bits, even on the rare probability scale. The cost of one such draw can still be exponential in Wilson four-volume.

## 1. Which common averages lose a period?

Use pure four-dimensional isotropic Wilson SU(2), probability Haar, face cost $\beta(1-\operatorname{ReTr}U_f/2)$, both spatial half weights, temporal integrations and the actual Perron divisor. At even spatial side $s\ge4$ take time $2p$, $p\ge2$ even, with an independent uniform average over the eight flat spatial center signs in **each** quarter. In Perron coordinates with stationary reference $\pi$ put $K=P_0R^{p/2}$, $T=K^2$ by composition, $Z=\operatorname{Tr}T^2$, $g=\log Z$. This is $g_p$ in WH129 and $g_{2p}$ in LP129. At the four rows $U,X,V,Y$ write $\theta=(U,V)$. Both $\theta$ and $(X,Y)$ have the same marginal
$$
 F_0(x,y)=T(x,y)^2/Z .
$$
Given $\theta$, $X,Y$ are independent with density $B_\theta(x)=K(U,x)K(x,V)/T(U,V)$. LP129 uses the information density $L=\log(B_\theta(X)B_\theta(Y)/F_0(X,Y))$.

Take instead $n=\lfloor S^3\rfloor$ independent binary comparison factors, $s=mS$, $2p\sim C m\log S$, $m=S^{o(1)}$ as in WH129. Give each physical energy $E$, uniform $\pi$, trivial projection and one-step eigenvalue $e^{-E/m}$. Each quarter kernel is $1+rux$ on signs, $r=e^{-pE/(2m)}$. Then
$$
 g=n\log(1+r^4),\qquad
 E e^{-L/2}=(1-r^2/2+O(r^4))^n .                                 \tag{1}
$$
Indeed the one-factor affinity is the uniform average over four signs of
$$
 (1+r^2uv)(1+r^2xy)\sqrt{(1+rux)(1+rxv)(1+rvy)(1+ryu)}
                    /(1+r^4)^{3/2}.
$$
The four single-edge quadratic coefficients sum to $-1/2$, every distinct edge pair averages to zero, and reversing $x,y$ together makes the average even. Thus at $2/C<E<4/C$, $g=o(s)$ but $nr^2/s\to\infty$. For **every** $b=o(s)$ the probability of $L\le b$ is at most $e^{b/2}E e^{-L/2}=\exp[-\Omega(nr^2)]$. Enlarging the constant $C$ can change this conclusion.

Even a menu of $k$ sources with their correct individual marginals cannot in general remove this loss cheaply. For each realized menu use any convex mixture $W$ of the products $B_{\theta_j}\otimes B_{\theta_l}$, including menu-dependent weights. Then
$$
 E\operatorname{Aff}(W,F_0)^2
 \le k \left(1-\frac{r^2(1+r^2)}{2(1+r^4)}\right)^n .              \tag{2}
$$
Project to the first reading of marginal $\mu$. Its mixture root is at most the sum of the component roots times the square roots of their marginal weights. Cauchy gives a bound by $\sum_j\operatorname{Aff}(B_{\theta_j},\mu)^2$ for the squared affinity. Per factor $\mu$ is uniform. If $U\ne V$ the bridge is uniform. On equality, of probability $(1+r^2)^2/[2(1+r^4)]$, its bias is $\pm 2r/(1+r^2)$ and the squared affinity is $1/(1+r^2)$. Multiply and average. No independence between menu entries was used. Selecting menus of probability at least $e^{-u}$ multiplies the bound by at most $e^u$. Thus even $\log k+u=o(s)$ cannot give affinity $e^{-o(s)}$ on such a selection in mean square. This restriction concerns averaging whole bridges. It allows fresh, history-dependent integrations.

## 2. One real circle, two posterior forecasts

Encode the complete antipodes $X,Y$ independently as in [OP127 §2](outside127.md), now using $O_A(\log(s(2+\beta)))$ bits per spatial link and error $\epsilon=s^{-A}$ for any fixed $A>0$. Reuse $X,Y$ for the strings and put $F$ for their joint law, $D=F_X\otimes F_Y$, $M$ for the length of $Y$. For $a=\operatorname{Aff}(F,D)$,
$$
                  e^{-3g/2}\le a\le e^{-g/2+\epsilon}.             \tag{3}
$$
In fact before coding $\mu(x)=\int T(x,y)^2\,d\pi(y)/Z\ge1/Z$ since $T1=1$. The affinity is $Z^{-1/2}\langle\sqrt\mu,T\sqrt\mu\rangle$, between $Z^{-3/2}$ and $Z^{-1/2}$ by kernel positivity and operator norm one. Coding increases it. For the upper, cells of chord diameter $(s(2+\beta))^{-J}$ cost at most $O(\beta s^3(s(2+\beta))^{-J})$ in log oscillation by incident faces after integration. Spreading the cell table in Haar coordinates therefore bounds its square-root operator norm by $e^{-g/2+\epsilon/2}$ for large enough $J$. Haar and Perron coordinates give unitarily equivalent root operators. The cell count per link is polynomial in $s(2+\beta)$. Independent $1/16$ flips on codewords of length $h$ and separation $h/4$ give off-diagonal Gram entries at most $(\sqrt{15}/8)^{h/4}$ for the channel roots. Choose $h$ a large multiple of $\log(s(2+\beta))$ so the product Gram norm is $\le e^{\epsilon/2}$ by row sums. Such lists exist by independent fair words and a union bound. The output root is bounded entrywise by the left channel root times the table root times the transposed right channel root. Test on the two unit marginal roots to get (3). No polynomial relation between $s$ and $m$ was used.

On the genuine pair put
$$
 q_i(\theta)=\Pr(Y_i=1\mid\theta,Y_{<i}),\quad
 d_i=E[q_i(\theta)\mid X,Y_{<i}]-E[q_i(\theta)\mid Y_{<i}],\quad
 H=\sum_{i=1}^M d_i^2 .
$$
The first conditional expectation integrates the source with **all** the first reading pinned. Conditional independence gives exactly the next-bit forecast with those pins. The second integrates over the first reading as well. The law of the prefix is always $F$. In particular one may sample each forecast by one whole circle with just the indicated pins. The square requires independent posterior draws. Reusing one source across the two factors would add a variance.

For $D_c=-\log E_F e^{-cH}$, $K_0=256/15$,
$$
                g\le3D_{K_0/3}+2\epsilon,\qquad D_{1/2}\le9g/2 .   \tag{4}
$$
Indeed let $J=D/F$ on the realized strings. For the next-bit likelihood multiplier $j$ with true and alternative success probabilities $p_i,b_i$, one has $E_F j^{-1}=1+d_i^2/[b_i(1-b_i)]\le e^{K_0d_i^2}$ conditionally. Also $E_F j^{3/4}\le(E_F\sqrt j)^{1/2}\le e^{-d_i^2/4}$ by Cauchy and the affinity versus variation bound. Iterate the two conditional inequalities, then apply Hölder as in OP127 (2a) to obtain $E e^{-K_0H/3}\le a^{2/3}$ and $a\le(E e^{-H/2})^{1/3}$. Apply (3). Since $D_c$ increases and is concave in $c\ge0$ with $D_0=0$, any fixed positive $c$ works up to constants. Thus $g=o(s)$ is equivalent at the **same period** to $F(H\le u)\ge e^{-u}$ for some $u=o(s)$, by splitting the exponential at a threshold in one direction and restricting to this event in the other. Compare [OP126 (1)](outside126.md) for the sufficient side. The gain over LP129 is averaging the posterior before squaring, without an independent decoy or a shorter-period premise.

## 3. A bounded test without a forecast oracle

Given one real pair, draw fresh independent differences $Z_i=A_i-B_i$ on demand, with independent Bernoulli responses from the two posterior specifications at bit $i$, so $E Z_i=d_i$. There is a binary test of this pair with conditional success probability $P$ satisfying
$$
 c_1 e^{-C_1 H}\le P\le C_2 e^{-c_2 H}                             \tag{5}
$$
using at most $C_3 M\log(2M)$ individual posterior draws, with absolute constants.

Use scales $t=4^{-j}$, $0\le j\le\lceil\log_4 M\rceil$. Independently for every $(i,t)$ offer a Poisson number of trials of mean $t$. A trial uses fresh batches of $\lceil256\,2^l/t\rceil$ differences, $l=0,\ldots,L$, where $L$ is the first nonnegative integer with $2^L\ge\log(2M)$. Pass the trial as soon as a batch mean has absolute value $\le\sqrt t/2$. Reject the trial if no batch passes. Require all trials to pass. Finally reject if the total work would exceed the stated cap.

Before the cap, if $h_{it}$ is the rejection probability of one trial, success is $\exp(-\sum_{it}t h_{it})$. For $|d_i|\le\sqrt t/4$ the last batch alone gives $h_{it}\le2e^{-8\cdot2^L}$ by the bounded-difference tail $2e^{-n x^2/2}$ for means of $n$ independent variables in $[-1,1]$. For $|d_i|\ge\sqrt t$ the chance to pass at batch $l$ is at most $2e^{-32\cdot 2^l}$, hence $h_{it}\ge1/2$. The first regime contributes $O(1)$ overall, and summing $t<16d_i^2$ costs $O(d_i^2)$ per bit. Conversely every $d_i^2\ge1/M$ has a tested scale in $(d_i^2/4,d_i^2]$. Smaller terms cost at most one in total. This proves (5) before the cap.

Condition on the absence of rejections. For each trial type the expected total work left is $t$ times the **unconditional** mean work of one trial multiplied inside the expectation by its pass indicator. Indeed independently marking Poisson trials by first passing batch or rejection gives independent Poisson counts with the corresponding thinned means, by expansion of the probability generating function. In the small-bias regime, reaching batch $l>0$ costs probability at most $2e^{-8\cdot2^{l-1}}$. In the large-bias regime use the bound on passing at $l$ times the cumulative cost $O(2^l/t)$. In either regime the weighted single-trial work is $O(1/t)$. The intermediate regime has only a bounded number of scales per bit, each costing at most $O(\log(2M)/t)$. Thus the conditional total expectation is $O(M\log(2M))$. Twice a uniform upper bound as cap loses at most a factor two by Markov. This argument keeps the cap valid on exponentially rare successes.

With $\rho=E_F P$, (4)–(5) give $-\log\rho=o(s)$ exactly when $g=o(s)$. At a proposed floor $\rho\ge e^{-u}$, $\lceil e^u/(\eta v^2)\rceil$ independent outer trials suffice for relative error $v$ with failure probability $\le\eta$ by Chebyshev. In ideal arithmetic each pinned response can use rejection from independent probability Haar and independent seam priors. The $12ps^3$ face factors together are $\ge e^{-24\beta ps^3}$ and the at most $2M$ pins contribute $\ge16^{-2M}$. Thus the expected proposals per call are at most $16^{2M}e^{24\beta ps^3}$. No efficient posterior sampling follows.

## 4. Decision and sources

At WH129 (1) with $2p\sim Cm\log S$, a lower $\rho\ge e^{-o(s)}$ would give the full centered edge $2/C$ on **its** phase, comparison and fixed-window inputs. The test passes the gapped product in (1) and also permits one extra binary mode of energy $S^{-2}$ costing at most $\log2$. For $\lfloor(S/\log S)^3\rfloor$ modes of energy $1/\log S$ the heat is of that order and (4)–(5) force exponential suppression on that scale. These are comparison spectra. On Wilson try bounding the sum of rejections after conditioning on no earlier rejections, retaining the first-reading pins in each posterior. The Wilson lower, nontrivial total match and vacuum remain open. [Finite controls](lifts130.py) test normalization, posterior averaging and the rejection argument.

Reopened [Levent Alpöge's outline](https://alpo.ge/remark.pdf), p. 3 footnote 4 and p. 4 items 8–10, 12, 14–16, after [the saved reading](reading-alpoge.md). It distinguishes square-root multiplicity, divisibility and lift costs, the common Bessel period and an additional column estimate. In the [November mirror][nov], Formalism/ThetaLiftIndependence/Statement.lean 10–45 gives weighted composition and the denominator product. Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 uses tower existence and three rung hypotheses, while DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 carries both normalization factors, checks decay twice and exchanges the finite sums. The Wilson distinction is between averaging entire products in (2) and common conditional **means** in (4). No divisibility input is supplied.

Separately reopened the [December Alpöge–Anonymous–Claude source listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), target table and whole build. In the [December mirror][dec], M40988.lean 12–28 sets the profile and truncation. M29208.lean 18–58 specifies shares and scale displacement. M71675.lean 30–48 includes distinct approximation and weighted constraints. M56340.lean 284–328 passes from singletons to the weighted inequality, M62381.lean 21–62 budgets the rounded square root, and M98999.lean 46–109 treats the tail and shift separately. In (5) the small terms and the cap are charged separately. These selected readings do not compare archives or replay Lean. Targeted main, open-PR and literature searches on Wilson bridge heat, joint affinity and replica transfer yielded no further bound used here.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

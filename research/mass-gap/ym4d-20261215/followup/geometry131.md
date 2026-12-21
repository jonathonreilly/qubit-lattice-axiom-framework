# GE131. Whole Wilson rows with a typical history

21 December 2026 UTC. Working argument, same family, no independent check. Use [LP130 §2](lifts130.md) and [WH129](whole129.md). No arithmetic theorem or empirical assumption enters.

The rare outer event in LP130 can be removed at the **same asymptotic constant** by allowing a vanishing relative increase in period. At an **exact prescribed period** a second version uses ordinary histories from one longer circle and three squared forecast differences. Neither requires a gap for the comparison. The resulting whole-row Wilson upper remains open.

## 1. The true history and a change of period

Take the pure isotropic four-dimensional Wilson SU(2) action with probability Haar and cost $\beta(1-\operatorname{ReTr}U_f/2)$ per plaquette. Include both spatial half weights and all temporal integrations, divide by the actual Perron value, and write $K_j=P_0R^j$, $Z_j=\operatorname{Tr} K_j$, $g_j=\log Z_j$. Use independent uniform averages over the eight spatial flat center signs in each gap, before weighting. The formulas also hold with the identity projection used throughout. Take $n=2p$ divisible by four, $p\ge4$. The raw antipodes have joint density $K_p(x,y)^2/Z_n$. Write $F$ for their full noisy binary readings in LP130 with $M$ bits per row, $D=F_X\otimes F_Y$ and $\iota=\log(F/D)$. Use a precision with entrywise root matrix bound $\|\sqrt F\|_{\rm op}\le e^{-g_n/2+\epsilon}$, $\epsilon\le s^{-2}$. This bound is the cell oscillation and product Gram argument of [SD130 §1](adelic130.md), valid also on the enlarged side. It gives $E_F e^{-\iota/2}\le e^{-g_n/2+\epsilon}$.

For $0<\alpha<1$ with $(1-\alpha)p\ge2$,
$$
 \boxed{\quad \log E_F e^{\alpha\iota}
       \le g_{(1-\alpha)n}-(1-\alpha)g_n .\quad}                  \tag{1}
$$
One may keep $(1-\alpha)n$ divisible by four. Under any law $A$ of the observed histories at divergence $u=D_{\rm KL}(A\Vert F)$,
$$
 \frac{g_n-2\epsilon-3u}{K_0}\le E_A H
 \le g_n+\frac{g_{(1-\alpha)n}-g_n}{\alpha}
                      +(2+\alpha^{-1})u,\qquad K_0=256/15.          \tag{2}
$$
Here $H$ is LP130's **entire** sum. Keep all of $X$ and preceding $Y$ bits in the first forecast, and the same $Y$ prefix alone in the second, always under $F$. Conditioning on earlier successes of any randomized procedure of joint probability $\ge e^{-u}$ costs at most $u$ by marginalization. Any deterministic order works. The right side at $\alpha=1/2$ is [RU130 (1)](run130.md).

**Proof.** For $b\ge2$, $k>b$ even and $0<\theta<1$ set $d(x)=K_k(x,x)$ and $d\nu=d(x)d(y)\,dx\,dy$ with Haar variables. The kernel interpolation needed twice is
$$
 \int \left|\frac{K_{\theta b+(1-\theta)k}(x,y)}
                  {\sqrt{d(x)d(y)}}\right|^{2/\theta}d\nu\le Z_{2b}.
                                                                    \tag{3}
$$
Indeed on the line $\Re z=b$ the normalized kernel has squared $L^2(\nu)$ norm $Z_{2b}$ by the spectral theorem. On $\Re z=k$ its supremum is at most one by Cauchy on the two $K_{k/2}$ rows with the imaginary power between them. Use zero on the null space. The rows of $K_1$ have bounded $L^2$ norms and $d$ has a positive minimum at each fixed lattice. Factoring off those two rows gives bounded continuous scalar kernels on the closed strip, analytic inside by the spectral theorem. To see the interpolation directly, parameterize $z=k+(b-k)w$. Pair the normalized kernel against $\operatorname{sgn}(f)|f|^{q'(1-w/2)}$ for real simple $f$ of unit $L^{q'}(\nu)$ norm, $q=2/\theta$ and $q'$ dual. Set zero terms to zero. The test has norm one in $L^1$ and $L^2$ on the respective boundaries. The scalar three-lines lemma and duality prove (3).

Use $k=n$, $b=(1-\alpha)p$, $\theta=1/(1+\alpha)$. The left side of (3) multiplied by $Z_n^{\alpha-1}$ is exactly the raw moment. The coded likelihood ratio is the conditional mean of the raw ratio under the product reference, so Jensen for power $1+\alpha$ proves (1). On the binary tree the conditional affinity at each step is at most $e^{-(p_i-b_i)^2/2}$ for forecasts $p_i,b_i$, and their chi-square divergence is at most $K_0(p_i-b_i)^2$ by the private flips. Thus
$$
 E_F e^{-\iota/2+H/2}\le1,\qquad E_F e^{\iota-K_0 H}\le1.
$$
Hölder between the first and (1) yields $\log E_F e^{\alpha H/(1+2\alpha)}\le[g_{(1-\alpha)n}-(1-\alpha)g_n]/(1+2\alpha)$. Between the second and the negative moment it gives $E_F e^{-K_0H/3}\le e^{-g_n/3+2\epsilon/3}$. Jensen under $A$ after including $F/A$ proves (2).

A useful sum follows without changing any forecasts. For $I_j$ the coded mutual information at period $j$, Jensen in (1) with $\alpha=4/j$ gives
$$
 \frac{4 I_j}{j(j-4)}
    \le \frac{g_{j-4}}{j-4}-\frac{g_j}{j}.
$$
Hence $\sum_{l\ge1}4 I_{n+4l}/[(n+4l)(n+4l-4)]\le g_n/n$ at every finite size. At a single period the limit $\alpha\downarrow0$ in (1) gives $I_n\le g_n-ng'_n$, the entropy of the normalized spectral weights. Termwise differentiation at $n\ge8$ follows by the finite Hilbert–Schmidt norm. This entropy may greatly exceed $g_n$.

**Consequence for the criterion.** Fix any budget $u_m=o(s)$ in advance. Existence of a period $n\sim Cm\log S$ with $g_n=o(s)$ is equivalent to existence of a period $n'\sim Cm\log S$ with
$$
   \sup_{D_{\rm KL}(A\Vert F_{n'})\le u_m}
      \ \sup_{\text{fixed orders}} E_A H_{n'}=o(s).               \tag{4}
$$
Take $n'\ge n$ rounded up to a multiple of four with $\alpha=1-n/n'\to0$ and $(g_n+u_m)/(\alpha s)\to0$, possible since $n\to\infty$. Apply (2) at $n'$. The reverse uses $A=F_{n'}$ in (2). The same equivalence holds using the unselected mean in just one order. It also holds using the unselected $E_F W$ of SD130 in **any** fixed pair of orders, even the supremum. Indeed $2E_F H\le I_F\le K_0 E_F H$. The two chain rules decompose $I_F$ over the bit grid. Conditional Pinsker and chi-square give $8 E_F W\le I_F\le K_0^2 E_F W$, since the four differences from the product table are $\pm c$ at covariance $c$. This last assertion does not extend the unadjusted $W$ estimate to a paid selection.

## 2. An exact target with unselected histories

Keep the prescribed $n=2p$. Observe the same two rows at separation $p$ on a neutral circle of length $k=p+r>2p$ even. Use the identical codes, and call this observed law $Q$. Its raw density is $K_p(x,y)K_r(x,y)/Z_k$. Set $B=Q_X\otimes Q_Y$, $L=\log(Q^2/(F B))$, $a=(r-p)/(2p)>0$. Then
$$
 \begin{aligned}
 E_Q e^{-L/2}&\le e^{-g_n/2+\epsilon},&
 E_Q e^{aL}&\le e^{(1+a)g_n-g_k},\\
 g_n-2\epsilon &\le D_{\rm KL}(Q\Vert F)+I_Q(X;Y)
              \le g_n+(g_n-g_k)/a.                               \tag{5}
 \end{aligned}
$$
The first bound uses the two marginal roots of $Q$ in the operator estimate for $F$. For the second, the raw likelihood is $e^{g_n}K_r(x,y)^2/(d(x)d(y))$. Apply Cauchy to $K_p$ against $K_r^{1+2a}/(d(x)d(y))^a$ in Haar coordinates. The first squared integral is $Z_n$. The second is at most $Z_n$ by (3) with $b=p,\theta=p/r$. The outer factor is $Z_n^a/Z_k$. Coding contracts $\sum Q^{1+2a}/(F B)^a$ by Hölder on each channel fiber with exponents $1+2a,(1+2a)/a,(1+2a)/a$. Jensen proves the second line. Compare [CP75 (3)](period75.md) for the separate identity $\log\int Q_{\rm raw}^2/F_{\rm raw}=g_n+g_{2r}-2g_k$.

Read $X$ then $Y$. At each bit use conditional forecasts $q,f,b_0$ under $Q,F,B$, all on exactly the observed past. Put $H_*=\sum [(q-f)^2+(q-b_0)^2]$. In $X$ the second square vanishes, **the first remains**. In $Y$ only $b_0$ ignores $X$. Then for $u=D_{\rm KL}(A\Vert Q)$,
$$
 \frac{g_n-2\epsilon-4u}{K_0}\le E_A H_*
    \le g_n+(g_n-g_k)/a+(4+a^{-1})u.                            \tag{6}
$$
Indeed conditional Cauchy on the two likelihood increments and the same bit inequalities give $E_Q e^{-L/4+H_*/4}\le1$ and $E_Q e^{L/2-K_0H_*/2}\le1$. Combine with the two moments (5) as before. Taking $k=3p$ charges at most $3g_n+6u$ and at $A=Q$ Pinsker halves the $3g_n$ bound. No earlier heat occurs. In particular on [RU130 (3)](run130.md)'s inputs the entire mean per link is $o(1/\log m)$ at this later history. This remains far above the required $o(s^{-2})$.

## 3. Replication at the scale of a mean

Here is a finite test of $h=E H$ or $E H_*$ using $N=M$ or $3M$ candidate squares. For $0<b\le N$ it separates $h\le b/200$ from $h\ge32b$ with error below $1/4$ in $O(x\log(2x))$ full histories and conditional responses, $x=N/b$. Repetition with independent randomness and majority costs an extra $O(\log(2/\delta))$ for error $\delta$.

For every scale $t=4^{-j}$ down to the first $t\le1/(16x)$ offer an independent Poisson count of mean $xt$. Each offer uses a **fresh** history and uniform candidate index. Use the trial in [LP130 §3](lifts130.md) with $L_0$ the first integer with $2^{L_0}\ge\log(4x)$. At stage $l=0,\ldots,L_0$ take a fresh batch of $\lceil256\,2^l/t\rceil$ differences of independent posterior Bernoulli responses of the specified two forecasts. Pass the offer at the first absolute batch mean $\le\sqrt t/2$. Otherwise reject at the last stage. Require all offers to pass.

For true difference $d$ the bounded sum tail $2e^{-n z^2/2}$ for $n$ differences gives rejection probability at most $2(4x)^{-8}$ if $16d^2\le t$ and at least $1/2$ if $d^2\ge t$ by summing the passing probabilities $2e^{-32\cdot2^l}$. Poisson thinning gives pass probability $e^{-J}$ with
$$
               h/(8b)-1/128\le J\le22h/b+.001 .
$$
Indeed keep one scale in $(d^2/4,d^2]$ for $d^2\ge1/(16x)$ for the lower. For the upper sum $t<16d^2$ geometrically, then use $xE d^2=h/b$. For the work cap count only passing offers. At $16d^2\le t$ the probability of reaching stage $l>0$ is at most $2e^{-8\cdot2^{l-1}}$. At $d^2\ge t$ charge the cumulative work at the passing stage against its passing probability. Both give expected work times the pass indicator $O(1/t)$. For a fixed history and index only a bounded number of intermediate scales cost $O(\log(4x)/t)$. Average over that same distribution at every scale. The expected work of the passing offers is $O(x\log(2x))$. Reject on exceeding 16 times this upper bound, losing at most $1/16$ of pass probability by Markov since on success all offers pass. This proves the test. Independent posterior differences matter even for a single square. Reusing one noisy difference adds its variance.

For each response the elementary upper bound on expected proposals is $16^{2M}e^{12\beta k s^3}$ by Haar and independent seam rejection with at most $2M$ pins and at most $6ks^3$ faces. Use $k=n$ in the single-period test. Thus the bound counts ideal responses only. No efficiency for the full path sampler or inference about an asymptotic sequence from finite data is assumed.

## 4. Sharpness, choice and scope

For diagonal comparison transfers (1) is equality before coding by summing the diagonal probabilities to power $1-\alpha$. Take one vacuum and $2^s$ distinct words of common eigenvalue $e^{-s\log 2/n}$. At $n$ the heat log is $\log 2$ and the raw pair is a shared label of entropy $(1+s/2)\log 2$. After encoding a flag and the word with $O(\log s)$ independent repetitions per bit and the stated flips, the word decoding error on each side is $o(1)$ by a union bound. The information loss is $o(s)$ by conditioning on decoding failure and charging the whole label there. Adding $e^{-s^2}(I+\Pi)$ for uniform redraw $\Pi$ and renormalizing changes the heat and row laws by $e^{-s^2+O(s)}$ by telescoping powers and Cauchy on the squared kernels. The decoded entropy conclusion persists. The physical gap diverges when $n\sim Cm\log S$ on either side sequence. At $n'=n(1+o(1))$ with $(n'/n-1)s\to\infty$ the diagonal excited mass vanishes. Hence the slack in (4) cannot simply be removed under positivity alone. The same construction with eigenvalue $e^{-s\log 2/k}$ instead has $g_n=(1-n/k)s\log 2+o(s)$ and $I_Q\ge (s/2)\log 2-o(s)$, demonstrating the need for a growing coefficient in (5) as $k/n\downarrow1$.

**The budget in (4) really must be specified first.** Use the first diagonal example, with the positive perturbation above. At every $n'\sim n$ the coded law $F$ dominates $e^{-v}A$, where $A$ draws one uniform excited word on both sides followed by the independent noises. Here $v=\log(1+2^{s(n'/n-1)})+o(1)=o(s)$, by keeping just the diagonal paths in the unnormalized integral. Decoding gives $I_A\ge s\log2-o(s)$. Therefore
$$
 E_A\iota\ge I_A-D_{\rm KL}(A\Vert F)\ge s\log2-o(s),\qquad
 K_0 E_A H\ge E_A\iota-v .
$$
The first step expands the product-reference divergence and drops the two marginal divergences. The last uses $E_F e^{\iota-K_0H}\le1$. Since $H\le M=O(s\log s)$ in this example, the **observed** event $H\ge c s$ has $A$-probability at least $c'/\log s$ for some $c,c'>0$, hence $F$-probability $e^{-o(s)}$ or larger. No single asymptotically unchanged rounding tolerates all sublinear budgets in this class.

For $S^3$ independent binary rates $E>2/C$, $g_n\le S^{3-CE+o(1)}=o(s)$. A hidden binary rate tending arbitrarily fast to zero, or an extra zero, adds at most $\log 2$ and passes. Even $g_n=o(1)$ alone permits a closing rate $(\log S)^{-1/2}$. The zero-deleted free massless Bose gas fails by the order $(S/\log S)^3$ count of [GA30](activation30.md). These are spectral controls. GA30's differenced probe conclusion requires a strict exponent below one and does not detect spatially invisible zero states. For the whole centered completion use (4) or (6) only with [WH129 (1)–(3)](whole129.md)'s enlarged side, volume-first phase, rare-support and common fixed-window hypotheses. Then $o(s)$ would yield edge $2/C$ by taking long physical waits after common refinement at fixed windows. Total interacting identification and a vacuum on the intended target remain open.

**Decision.** Test the true mean (4) first. Retain (6) if the exact period is fixed. Under (6) at $k=3p$ the informative scale is $s/N$ per uniformly chosen term. A positive lower on the mean divided by $s$ along a subsequence defeats that prescribed heat test, even after earlier selections of sublinear divergence. The missing estimate is an upper at this scale with every conditioning bit retained. No count of typical short runs supplies it.

## 5. Sources and checks

After [the saved reading](reading-openai.md) and [SD130 §4](adelic130.md), the following proof steps were read in OpenAI's pinned TeX. The transfers are methodological. No arithmetic verification or implication for Wilson dynamics is claimed.

- [Euclidean, exact.tex 162–171, 193–201](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L162-L201) verifies one layout and zeros the unused guesses, then matches internal streams in replica order. In §3 the random index and observed prefix are shared within an offer only.
- [Arithmetic, main.tex 2430–2446](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2430-L2446) amplifies the separate tests before multiplying so their individual geometric widths survive, then uses separation for a common measure. It reads the modular-flat hypothesis of the correlation theorem. Here a single prescribed period must handle every order, and (2) is uniform without pooling unrelated histories.
- [Adelic, main.tex 14417–14462](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14417-L14462) recovers a common statistic up to bounded ambiguity using fibers translated from boxes and the bounded covering of their sumsets. Arbitrary Wilson prefixes have no such box-fiber premise. Their full dependence is retained in (2).
- [Simultaneous, main.tex 10385–10429](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10385-L10429) checks each input covers the output energy separately before charging the capacity beyond its period. In (5) the two boundaries of the analytic strip are checked separately. Replacing the moving diagonal measure by a fixed product without a cost is unjustified.
- [Dedekind, main.tex 7382–7415, 7447–7468](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7382-L7468) discards the all-digit carry before using the triangular carry and a fresh tensor, then reuses a circuit with independent copies across a precision block. Common pasts within each offer differ from independent repetitions across offers.

For the scalar strip bound see [Ian Tice, Lemma 1.2.10](https://www.math.cmu.edu/~iantice/notes/interpolation_notes.pdf#page=34). Compare [IR121 (1)](initial121.md) for a changed product reference against a three-row law and [CI62 (1)](circle62.md) for the four-row divergence. Targeted main, open-PR and literature searches on Wilson prefix affinity, likelihood chains, posterior Rényi bounds and random binning supplied no further Wilson estimate used here. [Finite checks](geometry131.py) test both moments, coding, forecasts, omitted costs, sharpness and spectral controls. No Wilson simulation.

# TK45. Four projections of a hidden change on the Wilson cylinder

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor45. Working implication from [SC43](tscheck43.md), [TS43](tensor43.md), [TR42](tensor42.md), [GA30](activation30.md) and their inputs. Same family, no independent verification. The new step uses the arithmetic projection bound of Nets Hawk Katz and Terence Tao on **one realized record**. It concerns slow neutral signals with a local reading. Completely invisible factors and the actual upper heat bound at [MC35](matching35.md) remain open.

## 1. Scope and conclusion

Ordinary isotropic pure Wilson SU(2) on even spatial side $n$, positive coupling, probability Haar, half trace, infinite time taken first. Keep the positive physical transfer $R$ at the true Perron normalization, $H=-a^{-1}\log R$ on its positive spectrum, full physical heat $Z_j=\operatorname{Tr} R^j$, spacing $a\downarrow0$, $L=an\to\infty$. Assume
$$
 2au\sim C_*\log L,\qquad C_*>0,\qquad A=1+\log Z_{2u}=o(L),\qquad T=L/A.
$$
For a real gauge-invariant mark $|F|\le1$ on $[0,h]\times[-h,h]^3$ with $ah$ bounded above and away from zero, let $g$ be its prediction at the initial slice and $\nu_g$ its spectral measure. For each fixed $0<e<1/C_*$,
$$
 \boxed{\displaystyle
 \int_{[0,e]}\min(Tx,1)\,d\nu_g(x)
       \lesssim T^{-7/40}(\log T)^{41/20}.}                          \tag{1}
$$
The log power is conservative. The earlier SC43 (1) gives $T^{-1/6}\log T$. One can still take the minimum with SC43 (2) when the long heat is smaller. If $Z_j^0$ is the flat-neutral heat, then $Z_j\le8Z_j^0$ by averaging the eight nonnegative twisted integrals including the identity. The short assumption can therefore use neutral heat. No charge has been removed from the ordinary torus in the proof.

For example if $A\le L^{7/47-\epsilon}$ for fixed $\epsilon>0$ and a centered mark keeps squared weight $b>0$ in $[0,e]$, then on that subsequence
$$
 \liminf\langle g,R^{n/2}g\rangle\ge b,\qquad
 \liminf Z^0_{n/2}\ge 2
$$
for neutral marks. Indeed $A$ times the right side of (1) tends to zero and $1-e^{-Lx/2}\le A\min(Tx,1)$. For the trace, each fixed $\eta>0$ must eventually admit positive spectral weight with $Lx\le\eta$, above the simple finite-cutoff vacuum. Let $\eta\downarrow0$ after taking the lower limit. The same conclusion holds for a matched atom $b$ by testing continuously inside $[0,e]$, using polynomials in $e^{-x}$ with zero constant and positive-time Gram convergence. Thus vanishing of every such centered long return would rule out the additional kernel on a total matched family. The positive edge above the kernel still uses TR42, e.g. at least $(3-\delta)/C_*$ if $A\le L^{\delta+o(1)}$, $\delta<1$. No control of the ratio of two disappearing cutoff signals follows.

## 2. How to use the third spatial direction

Write $m=\lfloor T^{1/4}/(\log T)^{3/2}\rfloor$ for the row length here, unrelated to the inverse spacing notation in MC35. Keep SC43 §§1–3, including its $J=\lfloor T^{3/4}\rfloor$, $x$ average $\mathcal B$ and $G=J^{-1}\sum_{i=1}^J U_0^{2hi}\mathcal B F$. Choose $s$ divisible by four with $as\sim T/(128m)$ and $M=\lfloor n/(64s)\rfloor\asymp A m$. The support radii of $G$ are $o(s)$. Use a common threshold $z$ uniform on $[-1,1]$ and set $B=2\mathbf1_{G>z}-1$. Fix $z$ before evaluating probabilities and entropies and denote the final threshold integral by a bar.

A row at spatial position $p$ is $V_p=(B(ks,p))_{k=0}^m$, with arguments denoting translates on the same field. We only need the straight-array consequence
$$
 \overline{\Pr(V_p\ne V_{p+s e_i})}\lesssim 1/m \quad(i=1,2,3).       \tag{2}
$$
Indeed SC43 (5) gives entropy $O(A)$ for $M$ rows at pitch $s/4+h_i+1$ along this axis, $h_i$ its support radius. Use the spare direction $z_{\rm space}$ for the first two axes and $y$ for the third, leaving the $x$ average fixed. The latter follows by permuting the two nonaveraged axes, with the correspondingly permuted initial mark. Categorical reflection charges the whole-row discrepancy with the opposite orientation at distance $s/2$ to each conditional row entropy after the first. Sum, use translation, then reverse the ordering and combine two comparisons as in SC43 §3. This is where the full conditional history and its $O(A)$ budget are needed.

Now take $p_j=js(9,3,1)$ for $0\le j<M$. Call a row good when it agrees with all six neighbors $V_{p_j\pm s e_i}$. Retain a symbol $W_j$ which is null unless the row is good and changes, in which case record its first change index $k_j\in[0,m-1]$ and the sign of the bit before that change. Write $W=(W_j)$. By (2), a union bound and telescoping thirteen steps,
$$
 \overline{\mathbb E\#\{\text{bad rows}\}}+
 \overline{\mathbb E\#\{j:W_j\ne W_{j+1}\}}\lesssim A,\qquad
 \overline{H_{\rm Sh}(W)}\lesssim A\log(2m).                        \tag{3}
$$
For entropy condition each next symbol on the preceding symbol, disclose a mismatch bit and on mismatch its new value among $2m+1$. Use binary entropy concavity over positions and threshold. Pay also $\log(2m+1)$ for the first symbol. There is no spare axis for copying the whole sloping array. The small alphabet in (3) avoids that unlicensed step.

For $c=9,-3,3,1$ let $S_c$ be the set of integers $k_j+cj$ for nonnull rows. Then
$$
        \overline{\mathbb E\sum_c |S_c|}\lesssim A\log(2m).            \tag{4}
$$
In fact choose the spatial direction $d=e_1,-e_2,e_2,e_3$ respectively. Agreement with the indicated neighbor means that the signed half difference of the bit at $(k_js,p_j)$ and the bit translated from there by $s(e_0+d)$ is **one** on the recorded event. Greedily select one row at each of a maximal $D$-separated subset of $S_c$ for large fixed integer $D$. This selects at least $|S_c|/(2D+1)$ rows. The projected levels fit inside a half period since $9Ms+ms<n/2$ eventually. All are even.

At each fixed realized code, regard these signed differences $X_i$ as deterministic functions before taking the ordinary $n^4$ torus expectation $Q$. The proof of TS43 (4) with a **single** diagonal gives
$$
  \left|Q\prod_{i\in I}X_i\right|\le
         (Z_{n/2}^2/Z_n)(C/D)^{|I|}.
$$
Indeed one transfer step moves two levels by $e_0+d$, and the difference has step $s$ in those units. Projected gaps are at least $Ds/2$, slabs have width $O(s)$, and the displacement discs of radius $Ds/8$ leave the GA30.3 padding. Cauchy on half radii and integration give $C/D$ per difference. The closing translation and the single plain trace bound of TS43 remain in force. A singleton difference has mean zero. Expanding $\prod(1+X_i)$, nonnegative everywhere and two per factor on the event, bounds its code probability under $Q$ by $(Z_{n/2}^2/Z_n)(3/4)^{|S_c|/(2D+1)}$. The record lies within a time half. Thus TR42 (1) bounds stationary divergence to the torus by $\log Z_n$ after observing the code. Averaging negative log torus probability costs stationary entropy plus that divergence, proving (4). Different slopes can select different witnesses because they bound the same four sets of this one word.

## 3. The four projections of every run

Partition $j$ into consecutive blocks $I$ of size $m$ or less, and split each run of equal nonnull symbols at block ends. Let $R_I$ count the runs there. By (3) their expected total after integration is $O(A)$. Put $K_I=\sum_c|S_c(I)|$ for the projections from just this block. Since $|c|\ge1$ and the time range is $m$, a given projected integer comes from at most two blocks per slope. Hence $\sum_I K_I\le 2\sum_c|S_c|$.

Inside each run take groups of $l$ successive rows with a remainder shorter than $l$. For each complete group with start $j$ and common change $k$ form
$$
 a'=\lfloor(k+9j)/l\rfloor,\qquad b'=\lfloor(k-3j)/l\rfloor.
$$
The differences $a'-b'$ are distinct since starts are at least $l$ apart and the unfloored difference is $12j/l$. There are at most $C K_I/l$ possible values of **each** of $a',b',a'+b',a'+2b'$. To see this, each group fills $l$ distinct entries of the relevant $S_c(I)$ within $9l$ of its starting projection. Each occupied starting bin of length $l$ therefore has at least $l$ entries in a fixed enlargement. The enlargements have bounded overlap. The last two linear forms differ by bounded carries from twice or three times the corresponding binned projections, since the exact sums are $2(k+3j)$ and $3(k+j)$.

Here is the required [Katz–Tao bound, Theorem 1.1 (6), §4 pp. 5–6](https://arxiv.org/pdf/math/9906097). Given a set $P$ of pairs $(a,b)$ with distinct differences and each of the four ranges above of size at most $N$, let $V$ be the triples $(a,b,b')$ with both pairs in $P$. Cauchy gives $|V|\ge |P|^2/N$. The number of pairs of such triples sharing $(a+2b,b')$ is at least $|V|^2/N^2$. They are encoded injectively by $(a_0+b_0,a_0+b'_0,b_1)$, since $a_1-b'_1=2(a_0+b_0)-2b_1-(a_0+b'_0)$ fixes that pair, then the shared coordinates recover the rest. Thus $|V|^2/N^2\le N^3$ and $|P|\le N^{7/4}$. All arithmetic is on integers, with no modular identification.

The nonnull count in $I$ is consequently at most
$$
 lR_I+\min\{m,C l(K_I/l)^{7/4}\}\le lR_I+C (m/l)^{3/7}K_I .
$$
Take $l=\lfloor m^{3/10}\rfloor$, sum, average and divide by $M$. With the bad rows restored, the chance that the endpoint bits disagree is $O(m^{-7/10}\log(2m))$ by spatial stationarity. The common threshold identity and $|G|\le1$ give the same order for $\mathbb E|G-U_0^{ms}G|^2$.

Exactly as in SC43 §3 this bounds the integral in (1) through $1/J$ for $\mathcal B g$. The squared displacement dominates the quadratic form of $1-R^{ms-(2J+1)h}$ on the initial prediction of $G$, whose time average multiplier is bounded below on that band. Replacing $\mathcal B g$ by $g$ on that low band costs $O((\log m)/m)$ in squared norm by SC43 (3) and its sharper version. SC43 §4 controls the remaining band through $e$ at that same smaller order. This proves (1).

## 4. Conditioning costs and adverse tests

A global time-varying bit repeated at every spatial site may have small code entropy. But on a change (4) charges all $M$ distinct values even for a single common change time. Calling these $M$ independent draws would be false. The code entropy is a cost paid once per slope, while independent full replicas multiply those costs and all log heats. For an event of probability $p>0$ direct counting on independent exact records costs $\lceil (1-p)/(p\eta^2)\rceil$ samples for relative RMS $\eta$ when $p<1$. Conditioning by rejection on a prescribed record costs $1/p$ trials on average. The likelihood argument never requires a separate conditional draw for every row.

The free massless Bose heat with zero oscillator omitted fails $A=o(L)$ by GA30, since order $(L/\log L)^3$ modes have bounded thermal exponent. At positive mass $\mu$ and $C_*\mu>6$ the heat tends to one by the momentum sum of [EH44 §5](exterior44.md). An independent neutral two-state factor with energy $L^{-2}$ adds at most $\log2$ to $\log Z_{2u}$, leaves all original record laws unchanged and contributes $e^{-1/(2L)}$ to the long excess. A frozen fair bit in a mixture gives an extra invariant with zero left side in (1), violating simple finite-cutoff top if introduced already at cutoff. Both examples separate the need for an undifferenced test from the positive-band estimate. For a normalized signal with squared weights $1/(1+L^{-8}),L^{-8}/(1+L^{-8})$ at energies $1,L^{-2}$, the slow weight is negligible in every fixed-time limit but dominates after $16\log L$. None of these controls identifies the interacting limit. At a positive MC35 crossing the high-end comparisons do not provide the short upper heat required here.

## 5. Targeted source readings

Used the [OpenAI record](reading-openai.md), [TR44 §5](tensor44.md) and the search in the round digest. The additional readings below are in OpenAI's math repository at d8a83e95. These are selected method comparisons. No arithmetic theorem supplies a Wilson probability inequality.

* [Euclidean ew.tex 251–282](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L251-L282) recovers a finite signed measure by a triangle difference quotient, restriction to hemispheres and Gaussian testing of all even moments. The argument needs all directions. Four integer projections here work only with extra injectivity.
* [Arithmetic main.tex 7642–7690](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7642-L7690) inserts successive translates with spanning common inputs and uses submodularity, continuity and homogeneity for a common segment. Here shared translates have an explicit conditional symbol cost (3). [Adelic 8408–8455](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8408-L8455) restricts its integrated defect metric formula to local pairs with a common cap interval. Our averaged error (2) must likewise be at the very spacing used by all four readings.
* [Simultaneous 8673–8726](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8673-L8726) requires independent fresh sector inputs, positive increasing radii summing to the output radius and a window on their weighted angular sum. Its monomial supply is limited by simultaneous degrees. Here only complete constant runs fill all four bins. [Dedekind 7655–7711](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7655-L7711) bisects sectors with an antipodal starting cut and bounds simultaneous positive overlap of two wall supports by an angular integral. Our bin overlap is instead bounded by counting expanded integer intervals. The direct additive-combinatorial input, found by a separate search on partial sums and differences, is rebuilt in §3.

[Finite diagnostics](tensor45.py) cover the projection injection, signed changes, rounding and adverse controls only. Next prove a bound on the actual neutral $A$ at the unsmoothed stationary crossing that makes $A T^{-7/40}(\log T)^{41/20}\to0$, and test the undifferenced neutral long return on a total matched family. The one-dimensional crossing calibration alone and every change statistic above leave an unobserved slow factor undetermined.

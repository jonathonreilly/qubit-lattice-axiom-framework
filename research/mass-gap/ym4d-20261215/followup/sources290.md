# RS290. A common random cut of an ordinary Wilson pair and many full sweeps

30 December 2026 UTC. Working proof continuing [AR290](angular290.md), [MC290](critic290.md) and the two [tensor](reading-openai.md) and [lifting](reading-alpoge.md) records. [Enumeration](sources290.py). No empirical input or independent verification.

## 1. A cut may move a whole block

Use [AR290 §1](angular290.md)'s genuine stationary pair $(X,Y)$, $h=\Omega$, carried into one temporal frame, unit round quaternions. The normalized operator $P$ on invariant functions is the physical Perron transform. The statements on this pair hold also with the ordinary periodic $h$ if one uses **its own** conditional operator, as in [MC290 (3)](critic290.md). Thus the action is pure isotropic four-dimensional SU(2) Wilson with probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$, $\beta>0$, integer periodic spatial side $s\ge4$, both spatial halves and the integrated time links.

Partition the spatial links into **arbitrary** disjoint nonempty blocks indexed by $1,\ldots,n$. For a set of blocks $S$ keep exactly the row
$$
 Z_S=(Y_S,X_{S^c}),\quad \pi_S=\operatorname{law}(Z_S),\quad
 F_S=E[f(X)\mid Z_S],\quad h_S=\|F_S\|_{\pi_S}^2 .
$$
The letter $h_S$ denotes a number only. The cut law is obtained by integrating all unobserved links, with no additional gauge choices. Sample $t$ uniformly on $[0,1]$ and then include each block independently with probability $t$. Equivalently take a uniform cardinality from $0$ to $n$ and a uniform set of that size. Write $E_*$ for this average.

For fixed $S$ and block $e$, keep $Z_S$ outside $e$. Draw the opposite side of $e$ given the present record, then draw the original side given the opposite one and the same rest, forgetting its old value. Denote this return operator by $T_{S,e}$. It is a reversible nonnegative self-adjoint contraction preserving $\pi_S$, by the two orders of the conditional-expectation map and its adjoint. It commutes with the common vertex gauge. There is an exact bound
$$
 \boxed{\quad E_*\sum_{e=1}^n
 \langle F_S,(I-T_{S,e})F_S\rangle_{\pi_S}
 \ \le\ \|f\|^2-\|Pf\|^2,\qquad
 \|P f\|^2\le h_S\le\|f\|^2\ \text{ for every }S.\quad}              \tag{1}
$$
No factor for the size of a block appears. For the **full conditional redraw** $U_{S,e}$ given the rest of the record, if blocks have at most $k$ links each,
$$
 E_*\sum_e\langle F_S,(I-U_{S,e})F_S\rangle
     \le \cosh^2(k\beta)\,(\|f\|^2-\|Pf\|^2).                         \tag{2}
$$
The sum charges every block, on both sides, in a single record. This is a different observation from the interpolated row in AR290. There is no additional polynomial in $\beta$ in (2).

### Proof

For $e\notin S$ write $W$ for the common record off $e$, and $C$ for prediction from $X_e$ to $Y_e$ at fixed $W$. The conditional joint law has density proportional to
$$
      a_W(x)d_W(y)\exp\left(\beta\sum_{l\in e}x_l\cdot y_l\right)
$$
with separate positive factors. Indeed for every other crossing one end is fixed. Integrating the unobserved $X$ coordinates against the first endpoint therefore does not involve $Y_e$ and conversely. The same argument applies with $f(X)$ inserted. Thus $F_{S+e}=C F_S$, where $S+e=S\cup\{e\}$. This is the essential Wilson factorization. For a generic dependent pair it can fail.

It follows that $\Delta_e(S)=h_S-h_{S+e}\ge0$ is exactly the loss for the return $C^*C$ at $S$. At $S+e$ the loss for $CC^*$ is at most $\Delta_e(S)$ since $0\le C^*C\le I$. These statements are integrated over $W$. Monotonicity from the empty to the full record gives the two norm bounds. For fixed $t$ let $H(t)$ average $h_S$ under the independent choices. Direct differentiation in each inclusion probability gives
$$
             -H'(t)=\sum_e E_{t,-e}\Delta_e(S),
$$
where the average is over the other labels. The average return loss from both choices is at most this same sum, since their weights are $1-t$ and $t$. Integrating gives (1).

For (2), at fixed exterior the log likelihood ratio of the two conditional laws of $Y_e$ at any two $X_e$ has oscillation at most $4k\beta$, and conversely. Hence each channel has total variation contraction at most $\tanh(k\beta)$. Indeed if a likelihood ratio lies in $[a,b]$ with mean one, its mean positive excess is at most $(b-1)(1-a)/(b-a)$ by the secant, at most $(\sqrt{b/a}-1)/(\sqrt{b/a}+1)$ by optimization. The constant case is immediate. Pairwise contraction gives contraction of signed mass-zero measures by the two Jordan parts. Applying both channels to an eigenfunction times the conditional probability therefore bounds every centered return eigenvalue by $\tanh^2(k\beta)$. These conditional kernels are compact by continuity at fixed geometry. Thus the return loss dominates $\operatorname{sech}^2(k\beta)$ times the conditional variance, proving (2). The exponent is sharp for a channel on two opposing unit spins in each coordinate with just two allowed constant configurations per block and equal endpoint weights. Its nontrivial correlation is $\tanh(k\beta)$. This does not show sharpness for the Wilson spatial weights.

## 2. A linear cost even for overlapping sweeps

At fixed $S$ make any sequence of the returns, or any sequence of full redraws, using each block at most $N$ times, in any order chosen from $S$ and external randomness independent of the row. Keep the same cut. Call the resulting product $V_S$ and set $C_*=1$ for returns, $C_*=\cosh^2(k\beta)$ for full redraws. Then
$$
 E_*\operatorname{Re}\langle F_S,(I-V_S)F_S\rangle
 \le 2N C_*\,(\|f\|^2-\|Pf\|^2).                                      \tag{3}
$$
Indeed for a product of positive self-adjoint contractions put $v_0=F_S$, $v_i=A_i v_{i-1}$ in application order and $L=\operatorname{Re}\langle v_0,v_0-v_{\rm last}\rangle$. Cauchy on the telescoping sum gives
$$
 L^2\le\left(\sum_i\langle v_0,(I-A_i)v_0\rangle\right)
        \left(\sum_i\langle v_{i-1},(I-A_i)v_{i-1}\rangle\right).
$$
The second sum is at most $\|v_0\|^2-\|v_{\rm last}\|^2\le2L$. Apply (1) or (2). The mean squared change under the stationary sequence is twice the real loss in (3). This extends the projection step of [CR213x](critic213x.md) and [GE272 §4](match272.md) to these positive contractions.

Use the stationary Wilson law. For **every** centered unit survivor $u=P^w v/\|P^w v\|$ at any wait $w\ge0$, put $f=P^M u$ and $q=\|f\|^2$. The right side of (3) is at most
$$
                     2(N/M)C_* (1-q) .                               \tag{4}
$$
This follows from $(1-x)x^M\le(1-x^M)/M$ on $[0,1]$. Also $h_S\ge q-(1-q)/M$ for every mask. With $M/m\to A>0$, $\beta/\log m\to b=11/(3\pi^2)$ as in [UV235 §1](outside235.md), the return experiment permits $N=M$ whole sweeps with cost at most $2(1-q)$ even for macroscopic blocks. With full singleton redraws, $N\le m^{1-2b-\epsilon}$ gives $o(1)(1-q)$ for every fixed $\epsilon>0$. Neither estimate uses a polynomial volume ceiling or a lower on the weight of a hidden event.

### A sufficient lower on a fraction of cuts

Write $g_S$ for the infimum of $\operatorname{Re}\langle F,(I-V_S)F\rangle$ on invariant centered unit vectors of the **single cut**. It need not be a reversible sweep. Suppose at $N=M$, for returns on some partition at each side, a fraction at least $\theta>0$ in cut probability has $g_S\ge d>0$, uniformly on all sufficiently fine cutoffs and every integer side $s\ge 2M$. Then by (3), applied directly to $f$ a first excited unit,
$$
       \rho_1^M\le(1+\theta d/(2M))^{-M/2}.                           \tag{5}
$$
Indeed $F_S$ is centered and $h_S\ge\rho_1^2$ for every $S$. For full redraws replace the $M$ inside the parenthesis by $N\cosh^2(k\beta)$. The same result holds if only the average gap is bounded below by $\theta d$. For the single sum operator $\sum_e(I-T_{S,e})$ instead, an average first level $\ge d/M$ gives $(1+d/M)^{-M/2}$ by (1). For periodic endpoints these tests control $\sigma_1$ first and require [MC290 (2)–(3)](critic290.md)'s preparation cost before drawing a conclusion for $\rho_1$.

The stationary (5) would give relative loss after every wait for the entire ordinary complement by spectral powers. At $M/m\to A>0$, stationary time first and spatial limit at each cutoff, a total matched family as in [JS289 §1](joint289.md) with converging means and translated Grams at fixed physical times then gives a simple vacuum and physical edge at least $\theta d/(4A)$ there. The statement needs no convergence at a growing time. One can also test (3) just on the predictions in (4), requiring a fixed positive lower when $q\ge1/2$. This avoids demanding mixing on unrelated cut functions.

## 3. Can independent copies erase a common survivor?

For unit $f$ use $a$ independent Wilson pairs with a **common** random cut. At that cut the product predictor has squared norm $h_S^a$. Its summed return loss for separate updates in the $a$ copies is exactly
$$
         a h_S^{a-1}\sum_e\langle F_S,(I-T_{S,e})F_S\rangle .
$$
A simultaneous return in the same block of all copies costs no more by $x^a-y^a\le a x^{a-1}(x-y)$ for $0\le y\le x$. Thus (3) costs at most $2Na(1-\|P f\|^2)$ for either scheme. At square-root depth $a=\lceil\sqrt M\rceil$ one cannot drop the factor $a$. For the independent reset control with one block and nonconstant ratio $r$, the two cut values of $h_S$ are $1,r^2$ and the return is the square of the reset. The simultaneous one-step loss is $(1+r^{2a})(1-r^{2a})/2$, asymptotic to $a(1-r^2)$ when $a(1-r^2)\to0$. This is already a sharp loss calculation with a single label. Reusing a pair does not produce the tensor law. At independent cuts the integrated norm is $(E_*h_S)^a$ instead of $E_*h_S^a$.

The exact statements are expectations. With a bounded input $|f|\le K$, one sample of half the squared change using exact predictions lies in $[0,2K^2]$, with variance at most $2K^2$ times its mean. Conditional on the records one can instead use two independent initial completions and two independent terminal completions. Multiply the two independent initial-minus-terminal differences and divide by two, for real inputs. Its expectation is the same and its absolute value is at most $2K^2$. With $l$ fresh independent experiments including masks, Chebyshev then bounds the chance of absolute error above $\epsilon$ by $4K^4/(l\epsilon^2)$. For a sequence of $nN$ returns each experiment uses at most $2nN$ conditional side draws aside from preparing the record and those four completions. Costs of realizing exact conditional draws and of preparing a normalized late input have not been bounded by this count. Reusing the mask adds a between-mask variance. No uniform clipping bound for arbitrarily rare normalized states is claimed.

### Discriminating controls

For independent Gaussian autoregressions with ratios $r_i=e^{-E_i/m}$ in a finite grid and any partition into blocks of these coordinates, the mixed record is the same product at every cut. The two-leg return in each block squares each regression coefficient there. One complete sweep thus squares the original operator on this product space, by composition, for all orders. Hermite degrees give the products of the resulting powers by the Gaussian exponential generating function. For $E_i=\sqrt{h^2+4\pi^2|i|^2/L^2}$, $h>0$, (5)'s cut hypothesis at $N=M$ holds with any $d<1-e^{-2Ah}$ eventually. With $h=0$, delete zero and let physical side $L\to\infty$. Even on the even space the squared Hermite mode of a lowest nonzero frequency has loss $1-e^{-8\pi M/(m L)}\to0$. An extra independent bit with $r=e^{-1/m^2}$ and arbitrarily small nonzero stationary mass defeats (5) too. A static bit survives exactly. Full conditional redraw on a product, in contrast, kills every centered mode on one pass even in the gapless example. Its cost in (3) requires the bounded Wilson likelihood premise, which these controls need not obey. Do not use an unpriced redraw as the decisive test.

## 4. Source steps and limits of the transfer

Read the saved records and [SQ289 §3](sources289.md). These are targeted readings, with no number-theoretic premise in (1)–(5).

* OpenAI, [Euclidean introduction](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L47-L118). A common label and separately sampled edges have different prices even on the same triangle. An interior copy on a segment has zero incremental width. Here the *same* cut must carry a full sum over edges. Changing the cut separately per edge would lose the probability weights in $-H'(t)$. Extra physical draws still have the linear price in §3.
* [Arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L530). The identity blocks of a shared-index flattening give a block with controlled Frobenius error, then a nonzero minor is charged by its row divisibilities and its singular values. The selection of a favorable block in (5) works in the opposite direction. A fixed probability of good masks charges every original unit since each individual prediction retains at least its terminal norm. There is no divisible perturbation for these normalized real kernels.
* [Adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L490) subtracts the global product inequality from the sum of local norm terms to price expected losses. [Simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L925-L1058) uses the two exterior-degree changes to halve an off-diagonal coefficient repeatedly, then a common functional at scale one to compare all scales and take a monotone limit for an integral tensor. Here the *one* product interpolation in the inclusion parameter gives the whole difference of endpoint squares. Its derivative is computed before any separate cut optimization. Arbitrary reweighting by masks does not have this cancellation.
* [Dedekind application](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6060-L6215). At a decreased envelope the minimizing clause is selected after lowering and the maximizing facet before it. The same near-optimal characteristic-zero sector is used at all places, dropping unselected terms by integrality. At differentiability the price for new degrees is bounded by the tangent with remainder $D_f e^{-R}$. In (3) every local cost is first measured on the unchanged input even though the evolving vectors can differ greatly. There is no positive arithmetic lower on that cost here.
* Levent Alpöge's [original outline](https://alpo.ge/remark.pdf#page=4), pp. 1, 3 n. 4 and 4 items 8–10, 12, 14–16, proposes iterated theta lifts at square-root depth for multiplicity, pays norms and level with divisibility, and uses a common Bessel period by seesaw and more averaging over characters. The common choice in §3 permits all replicas to be evaluated at one cut, but there is no multiplicity gain against the reset. Independent trials and a common latent label differ.
* Separately, the December Alpöge–Anonymous–Claude [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern the later Lean release. Continued using the unofficial Deicyde mirror. [M40988](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L34) defines the integrated quartic profile and two finite-sum tests, [M29208](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L1-L81) distinguishes displaced cutoffs from all finite sets with the nonnegative shares, and [M98999](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L85-L157) uses the bound one on each share and a half-line integral to pay displacement separately from truncation. The analog here of moving the averaging window is explicit. Keeping only $t\in[u,v]$ with the conditional uniform prior changes the right side of (1) to $(H(u)-H(v))/(v-u)$, bounded by the original price divided by $v-u$. No pointwise derivative follows for a prescribed cut or at an endpoint. No comparison with the tarballs or replay of the Lean project.

For (3) see Ryan O’Donnell and Ramgopal Venkateswaran, [§2, Lemma 2.1 and proof of Theorem 1.3](https://arxiv.org/pdf/2103.07827#page=2), following Jingliang Gao. The pure-vector version pairs the original cost with the accumulated loss. The proof above uses only positivity and contraction. Main searches for Wilson random cut conditional, Wilson switched link prediction and Wilson mask resampling returned no matches. The latter two open PR searches returned none. The first returned broad assembly and recovery records, from which no input was taken.

**Decision.** Prefer the two-leg return, with no exponential charge for large blocks, to full redraw as the fixed-interval test. Try a partition into slabs of growing thickness and prove a positive average symmetric sweep loss after $M$ passes at a *fixed cut* per realization, or find a slow direction in the retained record not reachable from the original predictor. Keep (4) on the actual predictions if the stronger all-record test fails. A single block gives back the original transfer squared, so use many blocks to exploit conditioning. Neither the interacting lower, total match, physical edge nor a conclusion for other groups is established.

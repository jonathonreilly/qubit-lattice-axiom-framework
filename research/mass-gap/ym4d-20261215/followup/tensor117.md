# TP117. Matching posterior copies across a Wilson strip

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor117. Working argument on [TC116](blocks116.md), [SE116](external116.md) and [AC116](affine116.md) at 209669c931. No empirical or framework inputs. Independent checks and physical uppers open.

## 1. A two-copy upper that retains both arcs

Use TC116's isotropic pure Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial halves, all temporal integrations and genuine Perron normalization. Use $u=d,T/2$, $n=S^3,2$ respectively, $t=1/n$, $l=0$. Write $D_h$ for the whole display through $h$ including the exact temporal forest. At fixed $D_h$ take **two independently sampled fields** from the true posterior. Let $p$ be the single-field law of the complete target rows $A,C'$, $q=p_A p_{C'}$, $r=p/q$. Write $W_n(h)=n(1-E_p r^{-t})$ with outer expectation over $D_h$ implicit. For $0\le a<b\le H$ let $\mathcal I[a,b]$ denote TC116's signed integral restricted to this interval. By SE116 §2,
$$
 \mathcal I[a,b]=W_n(a)-W_n(b).
$$
In particular this operation retains the entire negative interaction square. No termwise absolute value is taken.

Fold both arcs from $A$ toward $C'$ into a common ordered chain. Keep paired separators, one on each arc at each intermediate level. A separator can contain a whole block of spatial layers. Never split a time block in a display factor. Integrate the omitted regions with all their weights. This gives an open chain with positive edge kernels $K_j(x,y)$ and node factors, since no interaction skips a separator. End nodes may contain additional variables besides their targets. The two arcs between given separators contribute a **product**. Arbitrary redistribution of positive single-node factors cancels in
$$
 R_j=\frac{K_j(x_1,y_1)K_j(x_2,y_2)}{K_j(x_1,y_2)K_j(x_2,y_1)},
 \quad \tau_j=\frac{R_j-1}{R_j+1},\quad z=\prod_j\tau_j ,
$$
where the two values at each node are the two draws in any order. Put
$$
 g_t(z)=\tfrac12\{(1+z)^{1-t}(1-z)^t+(1-z)^{1-t}(1+z)^t\}.
$$
Then, with $U_n(h)=E n[1-g_t(z)]$,
$$
 W_n(h)\le U_n(h)
 \le E\min\{n,2z\operatorname{atanh}z\},\qquad
 U_2(h)=2E[1-\sqrt{1-z^2}].                                      \tag{1}
$$

Indeed keep all unordered pairs and the two end orientations. In the posterior product, conditional on unordered data the relative orientations across successive edges are **independent** signs of means $\tau_j$. Each sign list permits exactly two global assignments with equal weight, because the chain is open. Hence the relative end orientation has mean $z$. Compare this law to itself with the final orientation reversed. Their conditional affinity of orders $1-t,t$ is $g_t(z)$. Project to the first copy's target rows. Before reversal the result is $p$, after reversal it is $q$. Hölder on the fibers increases affinity. This proves the first upper, and $1-e^{-x}\le x$ applied under the binary law proves the other. All labels must be drawn under the same $D_h$, including the quadratic block likelihood. Separate independent circles for the two arcs would give a different matching law.

For any $0<\epsilon<1$, $\Pr(1-|z|\le\epsilon)$ contributes at most $n$ times that probability to (1), and the rest at most $\log(2/\epsilon)$. Thus the early upper follows, for example, from $\Pr(1-|z|\le e^{-S^\rho})\le S^{\rho-3}$ at the initial point for $0<\rho<3$. The late sufficient condition is $E\sqrt{1-z^2}>1/\sqrt2$ with a uniform margin. These are sufficient estimates only. The following choice of kernels cannot deliver them.

## 2. A resolved assignment fails on the actual measure

Take every spatial row in one of the nodes, grouping consecutive rows as necessary to keep displayed blocks intact and synchronize the two arcs. Put each free temporal link with its predecessor in the direction from $A$ to $C'$, reversing the link if needed. Thus each junction crosses one time step on each arc, with terminal $C'$ shared. Internal links of the observed forest are fixed. For this choice there are absolute $c_0,c_1>0$ such that, uniformly for $0\le h\le c_0/w$,
$$
 \Pr\{|z|\ge1-O(T e^{-c_1\beta V})\}\ge1-O(e^{-c_1 V}),\qquad
 U_n(h)=n(1-o(1)).                                                \tag{2}
$$
Here $V=s^3$, $s=m^{12}$, $w$ is TC116's width, $T\asymp m^{3/2}$ and $\beta>\tfrac14\log m$. This failure concerns the enlarged assignment experiment, with no lower on $W_n$.

First work at zero precision. On any one temporal step the sum of the $3V$ unscaled temporal costs exceeds $V/4$ with probability at most $\exp(-c\beta V)$ for large $\beta$. To see this, temporarily use the unnormalized transfer $F$ with the nonnegative costs in the exponential and let $\widetilde F$ halve only its temporal costs. The exponential moment at $\beta/2$ is
$$
 \frac{\operatorname{Tr}(\widetilde F F^{T-1})}{\operatorname{Tr}F^T}
 \le\frac{\operatorname{Tr}F^{T-1}}{\operatorname{Tr}F^T}
 \le\left(\frac{\operatorname{Tr}F}{\operatorname{Tr}F^T}\right)^{1/(T-1)}
 \le e^{CV\log(2\beta)} .
$$
Use the ordinary positive transfer, $\|\widetilde F\|\le1$ by its kernel bound, log convexity of the traces and $\operatorname{Tr}F\le1$ by the continuous diagonal. Restricting all $4VT$ links to a cap of radius $1/\sqrt\beta$ gives $\operatorname{Tr}F^T\ge e^{-CVT\log(2\beta)}$ since each plaquette then costs $O(1)$. Apply Markov. The temporal list is a forest, so the same bounds hold at any fixed list by a vertex change of variables on invariant face readings.

For the crossed assignment at a junction each temporal plaquette now uses the destination spatial link from the other copy, all its other free arguments from the first. At fixed forest rotate independently in each copy by independent Haar gauges at spatial vertices of the destination row, extended along any fixed columns through these vertices by conjugate transport. This preserves the joint law at zero precision. Each crossed half trace has mean zero under these rotations because the two destination vertices are distinct and the two copies use independent gauges. Indeed the three-link open path transforms just at its two ends, even if some of those links are fixed. Changing one gauge affects only a bounded number of crossed terms of that step. The conditional bounded differences estimate therefore bounds the probability of a crossed half-trace sum greater than $V$ among $3V$ terms by $e^{-cV}$. Apply this separately at each step and orientation, then take a union over at most $O(T)$ tests. With the original copy order the true half-trace sums are at least $11V/4$ and the crossed sums at most $V$. The node factors cancel, giving $\log R_j\ge c\beta V$ at every junction.

The probability estimate survives the common display. Relative to the zero-precision field law at fixed forest, the density of the posterior pair averaged over its display is
$$
 \int f_{X_1}(y)f_{X_2}(y)/f(y)\,d\gamma(y)
 \le e^{3hM/2},\qquad M=6Vw .
$$
Here $\gamma$ is standard Gaussian, $f_X=\exp(\sqrt h\,y\cdot Q(X)-h|Q(X)|^2/2)$ and $f=E f_X$. The aligned spatial links have zero mean by residual vertex gauge, and $|Q|^2\le M$. Jensen gives $f\ge e^{-hM/2}$, and the integrated numerator is $e^{h Q_1\cdot Q_2}$. Taking $c_0$ sufficiently small preserves the exponential exceptional bound. This proves the first assertion of (2). Since $\beta V/n\to\infty$, the affinity tends to zero even at the growing cap, proving the second. The upper saturates on a whole factor-of-two band. The true signed contribution of that band could be small or negative.

## 3. An exact signed read without a likelihood oracle

At fixed $D_h$ and fixed target values form two assignments for two new fields. In the joined assignment the pins are $(AC',\varnothing)$, in the split assignment $(A,C')$ on separate fields. Give the joined choice prior odds $e^{-v}$ and normalize **jointly** over assignments and fields. Its posterior odds are $e^{-v}r$, since the two partition products have ratio $Z_{AC'} Z_\varnothing/(Z_A Z_{C'})$. Use Haar densities at the pins. Let $B_+$ record a split choice at targets drawn from $p$, $v\sim\mathrm{Exp}(t)$, and $B_-$ a joined choice at targets from $q$, $-v\sim\mathrm{Exp}(1-t)$. Put
$$
 Y_h^*=\frac{\sin(\pi t)}{\pi t}\left(B_++\frac{t}{1-t} B_-\right).
 \qquad
 E Y_h^*=1-W_n(h)/n,\qquad
 \mathcal I[a,b]=n E(Y_b^*-Y_a^*).                               \tag{3}
$$
Indeed integrate $r^{-t}=(\sin(\pi t)/\pi)\int_{\mathbb R} e^{-tv}/(1+r e^{-v})\,dv$ by the beta integral. Below zero use $p/r=q$ to reverse the choice and replace $e^{-tv}$ by $e^{(1-t)v}$. The formula holds with an arbitrary bounded function of the targets and common display multiplying each vote, evaluated at that vote's own targets. Hence it also weights the signed bracket itself using TC116's two independent batches for its three products, independently of the assignment conditional on each record. The endpoint version needs no such products.

Use the same planted field and Brownian prefix at $a,b$. The positive vote may use this field's own targets. For the negative vote use two fresh posterior copies to obtain independent marginal targets at the indicated display. Conditional integration of a later display under an earlier accepted law would invalidate (3). The coefficient of $B_+$ differs from one by $O(t^2)$, the other is $O(t)$ and $E(1-B_+)\le tW_n(h)+O(t)$. Thus
$$
 E[n^2(1-Y_h^*)^2]\le C n(1+W_n(h)).
$$
For $1\le B\le n$ a fixed-confidence estimate with error $\delta\max(B,W_n(h))$ uses $O(n/(\delta^2 B))$ independent runs by Chebyshev. For a band the second moment costs $Cn(2+W_n(a)+W_n(b))$, which may be large even for a small difference. Every vote needs one exact joint assignment draw. With $R_D=12\beta VT+2\sum_i\sqrt{|I_i|}|Y_i|+\frac12\sum_i\lambda_i|I_i|$ in TC116's original Brownian coordinates, prior assignment and Haar proposals on the unpinned variables cost at most $e^{2R_D}$ pairs in expectation by the common oscillation bound. This is no efficiency claim. At $k$ independent complete repetitions the affinity becomes $(1-W_n(h)/n)^k$. Products of independent vote estimates of relative variance $v_0$ cost relative second moment $(1+v_0)^k$ for one per factor. Copying a trajectory does not provide these repetitions.

**Discrimination.** A frozen fair sign shared by both rows and omitted from the display has raw $W_2=2-\sqrt2$ and saturates (1) at $n=2$ only if the enlarged overlap equals the projected one. In fact two independent signs coincide half the time, so their swapped overlap is $1/2$ and $U_2=1$. A constant positive gap in a fixed symmetric bit with step eigenvalue $\exp(-E/m)$ gives $U_2\to0$ with only the two end nodes, by the limiting independent law at the late lag. In the massless oscillator control without its zero mode SE116 §5 forces $U_{S^3}(0)\gtrsim(S/\log S)^3$ by projection. Independent targets with a displayed parity can increase conditional dependence, so replacing (3) by unsigned band contributions is unsafe. In particular (2) does not refute the physical tests.

**Next.** Integrate both temporal gauges and short-distance links before exposing any assignments. Use one central paired separator with the rest integrated on each side. Bound $U_n(a)-W_n(b)$ using (1) and the exact second term of (3), or test (3) directly to avoid loss on the reversed likelihood. The strict late margin and early power saving on the actual integrated kernels remain open.

## 4. Source checks and limits

At the pinned openai/math LaTeX revision d8a83e95f2784780115951f4e26343f0de305676 I followed these proof steps beyond [round 116 §4](sources116-slow.md). These are design comparisons only.

* [Euclidean width 211–272](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L211-L272) keeps the permutation tag on exposed ports, counts all selectors before discarding low-priced terms and distinguishes installed slots from active ones. In (1) all assignments stay in the conditional sum. The spectral price discount in that proof is unavailable for the positive Wilson weights.
* [Arithmetic geometry 3129–3180](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3129-L3180) minimizes energy over all blocks with a six-point substitution requiring the stated CAT(0) comparison. Splitting integer widths includes rounding loss. No contraction of each block separately follows. In (2) even the aggregate of the microscopic switches fails.
* [Adelic comparison 14221–14312](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14221-L14312) distinguishes replica and point counts, proves quadratic tail control by adjoining a spectator, taking a midpoint and then applying Walsh and taking a second midpoint. Here the spare field is integrated in the joint assignment. Replacing its partition by one without the common factor would change the odds.
* [Simultaneous comparison 4790–4859](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L4790-L4859) decouples by translating a separate context until congruent to zero, then uses convexity. Its deficit propagation takes a third independent input. In (3) a third draw shares the conditioning but cannot share the field noise in a square. Eventual constancy under translation is unavailable.
* [Dedekind application 7290–7380](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7290-L7380) separates common baselines from carry cost and exchanges two masks only after their difference is known under the earlier reads. Here $Z_\varnothing$ cancels only against the other normalizations. The difference of the two assignments is not a free reading.

I also compared Ben Poole, Sherjil Ozair, Aäron van den Oord, Alexander Alemi and George Tucker, [On Variational Bounds of Mutual Information, §2.5 (12)–(13)](https://proceedings.mlr.press/v97/poole19a/poole19a.pdf). Inclusion of the actual label in the empirical denominator versus leaving it out changes their log comparison. Equations (1) and (3) use the two conditional partitions with a fractional affinity. Main code and open PR searches for Wilson logistic affinity, posterior overlap and posterior canonical correlations found no hits in the queried material. No priority or number-theoretic assertion is needed here.

[Finite controls](tensor117.py) enumerate all assignments in a three-edge chain with asymmetric kernels, check partition odds and projection, and integrate two choices of the fractional exponent by a deterministic midpoint rule on the exponential quantiles. Python 3 output was `TP117 orientations, normalized votes, projection and frozen sign pass`. These calculations do not check the analytic Wilson bounds.

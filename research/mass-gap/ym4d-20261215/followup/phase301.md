# CP301. Recovering the slowest Wilson loss with bounded phases

30 December 2026 UTC. Working argument with [finite checks](phase301.py). The quantitative kernel ceiling in §1 is available under [RE216 (1)](rare216.md). No independent verification. See [the earlier tensor analysis](sources300.md), [RE216 §3](rare216.md) for balanced unions and [BT232 §§1–2](tensor232.md) for balanced signs.

## 1. A relative comparison with one calibrated variance

Use the ordinary four-dimensional isotropic pure SU(2) Wilson measure with Haar probability and action $\beta(1-\operatorname{Tr}U_p/2)$ on each positive face. Take stationary time at finite periodic spatial side $s\ge3$ first. With both spatial halves and integrated time links, let $R=T/\|T\|$, $\Omega$ its positive unit vacuum, $\pi=\Omega^2\,dX$ and $P f=\Omega^{-1}R(\Omega f)$. For an integer $M\ge1$ take
$$
 K=P^M,\qquad \lambda=\|K|_{1^\perp}\|,\qquad g=1-\lambda .
$$
Use real or complex gauge-invariant rows. The continuous positive kernel of $K$ against $\pi$ is denoted by $p_M$. Suppose
$$
                p_M(x,x)\le e^U\quad\text{for all }x .
$$
For example [RE216 (1)](rare216.md) gives $U=C_\xi s^3(\beta^{-1/2+\xi}+\beta^{3/2}/h)$ with any fixed $0<\xi<1/2$, sufficiently large $\beta$, $32\lceil\sqrt\beta\rceil\le h\le M$, $s\ge4h$, on the full [AD164i](adaptive164i.md) inputs. [PC301 (1)–(2)](slab301.md) gives $U=C_\xi s^3\beta^{-1/2+\xi}$ already at $M\ge\lceil\sqrt\beta\rceil$, $s\ge8\lceil\sqrt\beta\rceil$, on its stated inputs. Only the diagonal **upper** is needed below. The lower there separately gives $1-\|P|_{1^\perp}\|\ge e^{-U}/h$ by subtracting $e^{-U}\pi$ from every $h$-step row and using Markov contraction for the normalized remainder. This improves the volume exponent of [WT300 (9)](ward300.md) at $h=\lceil\beta^2\rceil$, $s\ge4h$, $\xi<1/10$, under different inputs.

Fix $0<\epsilon\le1/2$, $N\ge\lceil4e^U/\epsilon\rceil$. Draw $N$ independent pairs $(X_i,Y_i)$ from $\pi(dx)K(x,dy)$. For any measurable invariant $|z|=1$ with $q=1-|\pi z|^2=1/N$ set
$$
 F=\prod_{i=1}^N z(X_i),\qquad G=\prod_{i=1}^N z(Y_i),\qquad
 C_z=E[\overline F G],\qquad B=|EF|^2=(1-1/N)^N .
$$
The product has variance $1-B$ bounded away from both zero and one. Such phases exist even without spectral information. The trace of a single elementary plaquette has a continuous distribution by Haar conditioning on one link and equivalence of $\pi$ to Haar for $s\ge3$. On a median cut take opposite angles $\pm\arcsin(1/\sqrt N)$. Then
$$
 \boxed{\qquad
     g\le L_N:=\inf_z N(1-C_z^{1/N})\le (1+\epsilon)g .
 \qquad}                                                        \tag{1}
$$
The infimum includes phases depending on the full row. For every $z$ write $v=\langle z,(I-K)z\rangle$. Positivity and the centered spectral bound give $gq\le v\le q$. Independence gives $C_z=(1-v)^N\in[B,1]$, proving the first inequality.

For the other inequality $g\ge1/(1+\epsilon)$ is immediate since $Nv\le1$. Otherwise $\lambda>\epsilon/(1+\epsilon)$. Take a real centered unit eigenfunction $f$ at $\lambda$, which exists by compactness. Then
$$
                 D=\|f\|_\infty^2\le e^U/\lambda .
$$
Indeed the integral kernel of $K-\lambda|f\rangle\langle f|$ is continuous and positive semidefinite, so testing shrinking neighborhoods gives nonnegative diagonal. Here $f=Kf/\lambda$ is continuous, $\pi$ has full support and gauge averaging also permits the kernel test on the raw space. In particular $D/N\le3/8$. No mass of a particular event or overlap with a chosen probe is prescribed.

Set $z_t=\exp(it f/\sqrt N)$. With $\widetilde X$ an independent stationary row the variance obeys
$$
 \frac{t^2}N\left(1-\frac{t^2D}{3N}\right)
 \le q_t=E\left[1-\cos\left(\frac{t(f(X)-f(\widetilde X))}{\sqrt N}\right)\right]
 \le\frac{t^2}N .                                                  \tag{2}
$$
Use $x^2/2-x^4/24\le1-\cos x\le x^2/2$ and the squared difference at most $4D$ with mean two. On the genuine pair the same upper gives $v_t\le t^2g/N$.

If $g\le1/2$, then $D/N\le\epsilon/2$. At $t^2=1+\epsilon$ the lower in (2) reaches at least $1/N$ since $(1+\epsilon)^2\le6$. By continuity take $1\le t\le\sqrt{1+\epsilon}$ with variance exactly $1/N$, giving the desired upper. If $1/2<g<1/(1+\epsilon)$, at $t^2=2$ the lower also suffices. Take the calibrated $1\le t\le\sqrt2$. From the imaginary part and $\sin x\ge x-x^3/6$ for $x\ge0$,
$$
 N|\langle f,z_t\rangle|^2
 \ge t^2(1-t^2D/(6N))^2\ge 1-2D/(3N).
$$
The positive remainder after removing both constant and $f$ gives
$$
 Nv_t\le1-\lambda N|\langle f,z_t\rangle|^2
        \le g+2e^U/(3N)\le(1+\epsilon)g .
$$
This proves (1), including the cases where the norm has multiplicity. An exact additional invariant at finite parameters would give zero loss in the argument whenever the positive compact kernel assumptions are relaxed to allow it and the diagonal bound is retained.

## 2. Which repetitions carry the signal?

In each slot independently keep the genuine pair with probability $t\in[0,1]$ and use an independent pair of stationary rows otherwise. Keep one $z$ and the same genuine lag $M$ throughout. The phase correlation is
$$
 C_z(t)=(1-1/N+t(1/N-v))^N,\qquad
 C_z'(0)=(1-1/N)^{N-1}(1-Nv).                                   \tag{3}
$$
Indeed write $z=\pi z+(z-\pi z)$ in each slot. The subset of $j$ centered factors gives the term $\binom Nj(1-1/N)^{N-j}t^j(1/N-v)^j$. The total coefficient at degree one has order-one prefactor because the $N$ choices pay exactly for the small variance. The degree-zero value $B$ stays fixed. No differentiation of a supremum or exchange of limits is needed. The root in (1) recovers the same loss from $t=1$.

In [round 300](sources300.md) the tensor product of unit real readings and simultaneous path exchanges could only worsen the single-copy affinity lower. Here every phase has a large constant component, and we use the **ordinary** correlation. The separate issue of retaining too much data arises even for one real eigenfunction. Take $n$ independent fair refresh signs with common interval ratio $0<r<1$. The centered unit normalization of $\sum_{j=1}^n3^{-j}\sigma_j$ is a top centered eigenfunction and encodes all signs injectively by the first differing digit. At two independent starts $x,y$, the affinity of the two terminal readings against their exchange equals
$$
             (1-r^2)^{\#\{j:x_j\ne y_j\}} .
$$
The one-sign laws for opposite starts have affinity $\sqrt{1-r^2}$, and the exchange squares it. Under the initial weight $(f(x)-f(y))^2/2$ the mean affinity is exactly
$$
                 (1-r^2)(1-r^2/2)^{n-1}.                         \tag{4}
$$
Flipping both signs at a coordinate kills each off-diagonal term of the squared difference. A diagonal term forces a mismatch there, leaving the other coordinates independent. Thus a uniform positive exchange affinity for the exact terminal values of **every** slow eigenfunction can fail even for $1/2<r<1$ fixed and a uniform gap. This does not invalidate its sufficiency.

## 3. Cost and sharpness for the specified observations

For one fixed calibrated $z$ use $H=(1-\operatorname{Re}(\overline F G))/2\in[0,1]$. Then
$$
 (1-e^{-1})Nv/2\le E H=(1-C_z)/2\le Nv/2 .
$$
This uses $0\le Nv\le1$. The map $C\mapsto N(1-C^{1/N})$ is $4$-Lipschitz on $[B,1]$ since $B\ge1/4$. Estimate $C$ by $1-2\overline H$ clipped to this interval. Since $\operatorname{Var}H\le EH$, Chebyshev gives relative accuracy $0<\delta<1$ on $Nv>0$ with failure probability at most $\eta$ from $\lceil32/(\eta\delta^2Nv)\rceil$ independent groups. Each group uses $N$ independent stationary starts and $N$ true $M$-step paths, or their exact endpoint pairs. The displayed budget uses the unknown value, so is a sufficient count, not an adaptive stopping rule. It applies to a fixed supplied phase with known calibration. It does not include selection of a nearly optimal phase or simultaneous certification of (1).

One can achieve logarithmic confidence cost without knowing $Nv>0$. Given $H$, generate a Bernoulli success with probability $H$ by independent private randomness. Set $w=EH$, $k=\lceil512/\delta^2\rceil$ and take the waiting time $T_k$ through $k$ successes. It is the sum of $k$ independent geometric waits, hence has mean $k/w$ and variance $k(1-w)/w^2$. Except with probability $1/8$,
$$
 |T_k w/k-1|\le\delta/8,\qquad |k/T_k-w|\le\delta w/4 .
$$
Substitute $k/T_k$ for $\overline H$ above. The Lipschitz bound gives relative error at most $\delta$ on $Nv$. Take the median over the least odd $b\ge2\log_2(1/\eta)$ independent repetitions. The failure probability is at most $2^b 8^{-b/2}\le\eta$. Expected raw pair count is exactly $Nbk/w$. The procedure would never stop at zero loss. A finite Wilson interval with strictly positive continuous kernel has $g>0$, with no uniform lower presumed.

For large $U$ take a two-point space of rare mass $p=2e^{-U}$, averaging operator $\Pi$, and interval transition $K_g=(1-g)I+g\Pi$ with $g=e^{-U}$. Also take $K_{g'}$ at $g'=(1+4\delta)g$, $0<\delta\le1/8$. Each is an $M$th power of a strictly positive reversible transition by taking the positive $M$th root of its centered ratio. Both interval density kernels lie in $[e^{-U},e^U]$. A one-slot phase has variance at most $4p(1-p)$, so achieving $q=1/N$ needs $N\ge e^U/8$. This order is sufficient for fixed $\epsilon$ by (1) on these examples, since arbitrary variances from zero through $4p(1-p)$ are realized by changing the relative angle and $Nv=g$ or $g'$ exactly. With one common start in all slots, $z(X)^N$ has variance at most $4p$ regardless of $N$. Even resampling independent futures at that start fails the input calibration. Copying an entire pair or translating a single field does not justify (3).

There is a matching raw-pair lower for estimating $g$ in this comparison family. Conditional on the start the probability of switching labels is $a=g\pi(\text{other})$ or $a'=(1+4\delta)a$. The divergence in the first direction is at most $(a-a')^2/[a'(1-a')]\le32\delta^2 a$ by $\log x\le x-1$. Averaging gives at most $64\delta^2 p g$ per pair. Relative-$\delta$ intervals for $g$ and $g'$ are disjoint. With error at most $0<\eta\le1/4$ under both laws, projecting to the distinguishing decision costs at least $(1-2\eta)\log((1-\eta)/\eta)$ in relative entropy, by the binary formula. For a sequential test with finite mean, sum the bounded log likelihood increments up to stopping. The event of reaching each new pair depends only on the earlier pairs and private randomness, so the stopped divergence equals the one-pair divergence times the first law's expected count. Thus $\Omega(e^U\log(1/\eta)/(\delta^2g))$ pairs in expectation are required even with their labels. For fixed $\epsilon$ the preceding construction attains this order here since the same calibrated phase works for both alternatives. This is a lower for that pair observation model on positive transfers. It does not cover arbitrary conditional samplers, computation from the action, or a Wilson minimax statement.

## 4. Physical scope and decision

For each nonzero centered survivor normalized after any wait, the squared loss through $M$ further steps is at least $1-(1-L_N/(1+\epsilon))^2$. At inverse spacing $m$, $\beta_m\asymp\log m$, $M/m\to A>0$, a uniform lower $L_N\ge c>0$ would therefore give a physical lower edge $-A^{-1}\log(1-c/(1+\epsilon))$ on a total match with converging means and translated positive-time Gram forms including the constant. Use the same sequence of limits as the match. When all larger sides are covered one may take the stationary spatial limit first at each cutoff. This implication requires a bound over all calibrated phases at each cutoff. A single successful phase gives an upper on the gap.

An added sign with step ratio $e^{-b/m}$, $b>0$, has interval loss tending to $1-e^{-bA}$. A sign with step ratio $e^{-1/m^2}$ has vanishing interval loss even when its stationary mass tends to zero. For the lowest nonzero massless oscillator at frequency $2\pi/s$ in lattice units, the interval loss $1-e^{-2\pi M/s}$ tends to zero as $s/m\to\infty$. The oscillator tests the spectral distinction, with no assertion of a bounded diagonal on its noncompact state space. A static sign has zero loss outright, whereas it changes log heat by only $\log2$. The distinct logarithmic-period condition [GA30.5](activation30.md#limits-and-discrimination) can leave zero energy and fails on the many-mode massless Bose control there. The upper on log heat from RE216 alone is still extensive. The rare sign example demonstrates that this density budget alone allows a collapsing level.

**Decision.** Use (3) to test the centered degree at a **common** lag on independent pairs. A bound $C_z(1)\le1-c$ uniform in the calibrated phase would suffice since $Nv\ge1-C_z(1)$. The product argument gives no such Wilson upper. Drop the requirement of an affinity floor on every exact terminal reading in view of (4). Total interacting matching, simple limiting vacuum and a physical gap remain open.

## 5. Source comparisons and failed hypotheses

These targeted readings continue [the OpenAI record](reading-openai.md), [the two Alpöge records](reading-alpoge.md) and [round 300](sources300.md). The mathematical input to (1)–(4) is the normalized transfer and its diagonal bound. No number-theory conclusion enters. Default-branch and open-PR searches for Wilson balanced phase, Wilson replicated phase calibration, and Wilson characteristic function maximal correlation returned no matches. In the branch [RP123](tensor123.md) uses replicated phases of partial-row forecasts for a log heat test. [RE216](rare216.md) already treats the full-row ceiling and the cost of balanced unions. The comparison here is relative in the entire centered loss and uses a bounded complex reading.

For the background tensorization of maximal correlation see H. S. Witsenhausen, as stated in Venkat Anantharam, Amin Gohari, Sudeep Kamath and Chandra Nair, [Theorem 2 and the finite singular-value proof credited to G. Kumar](https://chandra.ie.cuhk.edu.hk/pub/papers/manuscripts/MC-HC-DP.pdf#page=4). Independent pairs give a Kronecker product of normalized joint matrices, whose second singular value is the largest individual one. On the Wilson product, splitting each real factor into constants and its orthogonal complement proves the same upper since every nonempty centered subset contains at least one contraction by $\lambda$. This does not supply a relative converse for a prescribed class of bounded phases. The shrinking one-slot variance in (2) supplies it.

**OpenAI manuscripts.** Read the following original build sources at revision d8a83e95f2784780115951f4e26343f0de305676.

* [Euclidean geometry, introduction 77–129](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L77-L129) distinguishes a shared bit from three independent wires on one triangle, allows a copy on a segment at no additional width and tests the proposed geometric mean of two cut ranks on a direct sum. The ranks $(2,1)$ and $(1,2)$ become $(3,3)$, giving $3$ in place of $2\sqrt2$. In (3) the alternatives are disjoint coordinate subsets in an orthogonal expansion. The subsets contribute by addition with their actual weights.
* [Arithmetic tensor geometry 7023–7039](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7023-L7039) gives $|\pi_S C||\pi_{S^c}C|/|C|$ for the cut rank of the unit tensor of a finite abelian subgroup code. [Lines 7075–7100](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7075-L7100) relate copying a whole code along a segment to the length times the log code size. Across the cut from original to copied bits, duplicating a single bit $N$ times has rank two. Copying $N$ unrestricted bits has rank $2^N$. This is a support calculation on the unweighted code. A rare binary label can have the same rank and variance at most $4p$ for every phase.
* [Adelic comparison 446–502](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L446-L502) varies a prime power at fixed residual rank and outlines local approximants followed by a global height comparison using lifts and unnormalized field trace. There is no number-field lift with a common height bound for arbitrary Wilson phases in this argument.
* [Simultaneous adelic comparison 9240–9299](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9240-L9299) truncates first, pays for at most $(nD+1)^{ks}$ degree projections, uses ordered limits and bounds the selected degrees from both sides by changing one score. Fresh inputs are used in passing from increments to capacities. In (3) we keep every subset until grouping by degree. Using one common starting row would replace a power of an expectation by an expectation of a power.
* [Dedekind zeta application 5878–5945](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5878-L5945) identifies the exponent $a+b-e$ in the coefficient of $Y^e$ in $(z+Y)^aY^b$. Shifting all intercepts of a sensor keeps the dummy pressure fixed. Shifting only the first clause in the next lemma also charges the dummy change, and the entry count uses weak compositions. Here (3) changes the real pair fraction while keeping the independent value fixed. Changing the mean phase along with that fraction would also change $B$, invalidating the singleton reading.

**Levent Alpöge's separate outline.** The [four-page remark](https://alpo.ge/remark.pdf), p. 1, p. 3 footnote 4, p. 4 items 8–10, 12 and 14–16, discusses chains of theta lifts between totally definite unitary groups at square-root length, the proposed multiplicity, norm, level and divisibility comparisons, a Bessel period independent of Hecke characters by a seesaw, and additional character averaging. The footnote qualifies the retrospective descriptions. Our common $M$ is an ordinary time separation. The multiplicity $N$ in (3) requires $N$ independent pairs. Taking only $N$ of order $e^{U/2}$ fails the variance requirement in §3. Neither an arithmetic period identity nor divisibility has been transferred.

**Alpöge–Anonymous–Claude, December.** See the [source distribution received 12 December](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report, opening and whole-build checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Our Lean line readings use the **unofficial Deicyde mirror**, without archive comparison or local replay. [M71675 lines 51–79](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L51-L79) lists separate size, independence and modular approximation hypotheses. [M56340 lines 25–35](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L25-L35) combines input estimates for the square-scale comparison. [M62381 lines 98–129](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L98-L129) traps a displaced scale between $qx(1-x^{-\delta})$ and $qx$ and bounds each Frobenius share by one. [M98999 lines 30–58](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L30-L58) splits a finite prime set at a cutoff and starts bounding the discarded tail. In (2) the controlled displacement from unit squared amplitude pays the fourth-moment error. A variance calibration cannot be dropped merely because the phase is bounded. These are separate comparisons of steps, without an identification of the two December arguments.

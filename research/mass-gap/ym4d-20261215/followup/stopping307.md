# ST307. Interleaved Wilson questions without a charge for each change of row

31 December 2026 UTC. Working proof on [IR306](reorder306.md) and [FH306](history306.md) with their named Wilson inputs. [Finite controls](stopping307.py). Same-family work, no independent check or formal verification.

## 1. For the whole surviving square

Use IR306's stationary isotropic pure Wilson SU(2) in four dimensions, probability Haar, both spatial half actions, integrated time links and actual Perron transform $P$. Use one target cube $Y$ of side $\ell\le\beta^{3/20-\gamma}$, fixed $0<\gamma<3/20$, and the entire source row $X$ a lag $M$ earlier, with inverse spacing $m\to\infty$, $M/m\to A>0$, $s\ge2M$, $\beta\asymp\log m$. Put
$$
 \delta=\ell^4\beta^{-3/5},\qquad B=m^{1/2-\alpha},\quad 0<\alpha<1/2 .
$$
Fix a nested list of source observations of any finite length, for example raw links in a prescribed order. At each step use the transcript so far to ask for the next source observation or for an arbitrary function of $Y$. The target functions and order may change with the answers. The source list must be fixed before observing $Y$. Use independent design randomness, standard Borel data, measurable questions and a finite horizon at each cutoff.

For every real source unit $v(X)$ let $\Delta_i v$ be its increment of conditional expectation upon the next answer. Then for sufficiently large $m$,
$$
 \boxed{\quad
 \left(E\sum_{i:\,Y\ {\rm question}}|\Delta_i v|^2\right)^{1/2}
 \le C\delta^{1/4}\log^{3/4}(e/\delta)
        +\sqrt{\omega_v(e^{-B/2})},\qquad
 \omega_v(t)=\sup_{\pi(D)\le t}\int_D |v|^2\,d\pi .
 \quad}                                                              \tag{1}
$$
Here $\pi$ is the stationary source law. There is no number of runs in (1), even if every target link is read separately between source questions. Use IR306 (5) for few runs. The cost in (1) is on the same unit after any normalized wait. It does not remove concentration on exceptionally rare source histories.

Put $\nu=\mathcal L(Y)$ and $K_x=\mathcal L(Y\mid X=x)$. By FH306 (1) with all of $X$ disclosed and no new pin, and IR306 (3)'s argument,
$$
 D(K_x\Vert\nu)\le C\delta \text{ off } D_0,\qquad
 \pi(D_0)\le e^{-B},\qquad
 D(K_x\Vert\nu)\le C\beta\ell^3\text{ everywhere}.                    \tag{2}
$$
Indeed take order two and a sufficiently high fixed even order $q$ simultaneously using the stronger $e^{-2B}$ in FH306 §2. The common reference is within $O_q(\sqrt\delta)$ of $\nu$ in both root distances by convexity of their powers, since the exceptional set contributes at most $2e^{-B}$ to each power. The log density ratio is bounded by $C\beta\ell^3$ by face incidence. Bound the entropy integrand by the squared root distance near one and by $C_q(1+\beta\ell^3)$ times the high root power off $[1/2,2]$. This gives (2) since $\delta\le\beta^{-4\gamma}$.

## 2. A source measure fixed before the target is read

Write $\mathbb P=\pi(dx)K_x(dy)$ and $\mathbb Q=\pi(dx)\nu(dy)$. Condition on any fixed design seed. Write $\mathcal A_0,\ldots,\mathcal A_r$ for the source filtration alone, with trivial start and the whole source appended at the end if necessary. Work with the good set
$$
 U=\{\max_k\pi(D_0\mid\mathcal A_k)\le e^{-B/2}\}.
$$
It is disjoint from $D_0$ up to null sets. Stopping the nonnegative conditional probability at its first excess gives $\pi(U^c)\le e^{-B/2}$. Constants are uniform in the list. The exceptional term in (1) thus handles lists randomized before the experiment.

Take $A\subset U$, $p=\pi(A)>0$. Let $F$ denote the current posterior $\mathbb P(A\mid\text{transcript})$ and put $G_k=\pi(A\mid\mathcal A_k)$. Choose $0<\theta<1/2$. Stop the source list the first time $G_k\ge\theta$, writing $J$ for its index and $\infty$ if absent. This is a rule on $X$ alone. The actual experiment need not reach that index. After reaching it, the sum of expected squared target increments of $F$ is bounded by
$$
                             C\delta p/\theta.                         \tag{3}
$$
Indeed $\pi(J<\infty)\le p/\theta$. Given a stopped source prefix the conditional mean entropy in (2) is at most $C\delta+C\beta\ell^3 e^{-B/2}\le C'\delta$ because $G_J>0$ implies the prefix has conditional bad probability at most $e^{-B/2}$. This bounds the conditional mutual information by the mixture identity. Replay the policy from the beginning with that prefix already known, answering its early source requests from it. Once the policy reaches the end of the prefix the posteriors are exactly the original ones, since this prefix and its stopping status are then recorded. Apply IR306 (2) to the replay and integrate. This does not condition the whole replay on reaching that point by a particular target transcript.

For the earlier questions assume $p<\theta$, since otherwise (3) covers everything. We construct **one** $0\le l(X)\le 1_{D_0^c}$ of mass $p/(2\theta)$ such that
$$
    E_\pi[l\mid\mathcal A_k]\ge R_k=1_{\{k<J\}}G_k/(2\theta)
                       \quad(0\le k\le r).                             \tag{4}
$$
Indeed $R$ is a supermartingale and is at most $U_k=\pi(D_0^c\mid\mathcal A_k)$, since wherever $G_k>0$ we have $U_k\ge1-e^{-B/2}$. Start $l_0=R_0$. If $R_k\le l_k\le U_k$, set $l_{k+1}=R_{k+1}+c_k(U_{k+1}-R_{k+1})$ with $0\le c_k\le1$ chosen from $\mathcal A_k$ to give conditional mean $l_k$. The possible means fill $[E_k R_{k+1},U_k]$, including the singleton case. Take $l=l_r$.

Let $T_a$ be the event that $F$ reaches $a\in(0,1]$ **before** the source index reaches $J$, including the initial or last transcript if eligible. Then
$$
                         \mathbb P(T_a\mid A)\le C(\theta/a+\delta).  \tag{5}
$$
Under $\mathbb Q$, at every transcript the conditional law of $X$ is the prior given just the current source prefix. This follows inductively because each question reads one side, retaining conditional independence. At first crossing, (4) thus gives $\mathbb Q(A,T_a)\le 2\theta E_{\mathbb Q}[l1_{T_a}]$. Under $\mathbb P$, $\mathbb P(T_a)\le p/a$ by stopping. For either weight $z=1_A,l$, squared Hellinger distance between $z\mathbb P$ and $z\mathbb Q$ is at most $C\delta E_\pi z$ by (2) and the entropy bound on squared Hellinger distance. Event mass under either is at most twice that under the other plus twice this cost, by triangle on square roots. Apply this first to $1_A$, then to $l$, using $l\le1$. Division by $p$ now proves (5). The enlargement in (4) has canceled. Choosing a new weight at each step would not give this argument.

## 3. Paying for the realized posterior

For $c>0$ let $\phi_c(t)=t^2$ on $[0,c]$, continued by its tangent above $c$. The difference $\phi_c(y)-\phi_c(x)-\phi_c'(x)(y-x)$ is nonnegative and equals the squared increment when both values are at most $c$. For the posterior martingale, the conditional expected sum of all future such differences is at most $2c F$ at the current transcript, by telescoping.

Group earlier target steps by the larger of the two consecutive $F$ values, using dyadic bands $[a,2a)$, $a=1,1/2,\ldots$ down to $\theta$, and a last part with maximum below $2\theta$. A step in the band is at or after the first crossing defining $T_a$, since the source index stays fixed during a target question. The crossing step itself, if charged in this band, costs at most $2aF_{\rm hit}$ since it starts below $a$. All later steps charged there have conditional total cost at most $4aF_{\rm hit}$ by the tangent argument. Thus the expected band cost is at most $6ap\,\mathbb P(T_a\mid A)$ by conditioning at the hit. The last part costs at most $4\theta p$. Summing (5) and adding (3) gives
$$
 E\sum_Y|\Delta_i 1_A|^2
       \le Cp\,[\theta\log(e/\theta)+\delta+\delta/\theta]
       \le Cp\sqrt{\delta\log(e/\delta)}                              \tag{6}
$$
on taking $\theta=\sqrt{\delta/\log(e/\delta)}$. This price is relative to the actual probability, even for arbitrarily small $p$.

For completeness put $T f=\sum_Y\Delta_i f$ on the full experiment. It is an orthogonal projection since each martingale difference projection is multiplied by a predictable indicator, leaving orthogonal subprojections. In particular $\|Tf\|_2^2$ is the sum being estimated. It also has a universal fourth norm bound. Indeed for a real martingale $M$ starting at zero, with terminal value $M_*$ and square function $S$, the identity $M_*^2-S^2=2\sum M_{i-1}\Delta M_i$ gives
$$
 \|M_*^2-S^2\|_2\le 2\|\max |M_i|\|_4\|S\|_4
                         \le (8/3)\|M_*\|_4\|S\|_4 .
$$
The last inequality follows by integrating the first-hit estimate $t\Pr(\max|M_i|\ge t)\le E[|M_*|1_{\{\max|M_i|\ge t\}}]$ and applying Hölder. Hence $\|S\|_4$ and $\|M_*\|_4$ bound one another up to constants. Use this twice since selecting the target increments decreases the square function, subtracting the initial mean if needed.

For $f$ supported on $U$ split into pieces $f_k$ on $2^k\le |f|<2^{k+1}$, $x_k=\|f_k\|_2$. Layer cake on each sign of a piece and (6) give $\|Tf_k\|_2^2\le C\eta x_k^2$, $\eta=\sqrt{\delta\log(e/\delta)}$. For $j>k$ use also
$$
 |\langle Tf_k,Tf_j\rangle|
   =|\langle Tf_k,f_j\rangle|\le C\|f_k\|_4\|f_j\|_{4/3}
   \le C 2^{-(j-k)/2}x_k^{1/2}x_j^{3/2}.
$$
Sum first at fixed separation by Hölder. Up to separation $\lceil2\log_2(1/\eta)\rceil$ use the first estimate and Cauchy, then the geometric tail. This gives $\|Tf\|_2^2\le C\eta\log(e/\eta)\|f\|_2^2$, first on finite sums, then by contraction. Apply this to $v1_U$ and contract directly on the omitted part to prove (1).

## 4. Two source tests and a cost that survives changes of law

Reused the saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records and revisited the following texts. These are structural comparisons only.

* In OpenAI's [Euclidean introduction 70–124](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L70-L124), a repeated shared label and independent wires have different prices. Averaging cut log ranks fails additivity on a direct sum. The [arithmetic theorem and wire tests 2031–2121](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2031-L2121) assume a modular spectral flat in the two-error bound and distinguish divisibility from Frobenius error. For the auxiliary wires, repetition at each fixed pair forces distance errors of order inverse repetition before passing to a flat. In the [adelic comparison 1302–1445](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1302-L1445) one first fixes the boundary precision and block length parameters. After balancing embeddings by a common unit, randomized rounding centers the other lifts. Different input indices disagree in a centered independent entry, eliminating cross terms in the second moment. Independence between expanded terms is not used. The trace is unnormalized. The [simultaneous comparison 948–1045](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L948-L1045) halves an off-diagonal coefficient after each size limit, then uses the same scale-one choice for the first-order loss. In the [Dedekind application 6070–6179](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6070-L6179) the clause minimizing after lowering and the facet maximizing before lowering witness an envelope loss. A single near-optimal sector survives all the changes before differentiation.
* Here (4) chooses a common source measure by a conditional interpolation with prescribed mean. The capacities hold **before** inspection, while the band and its hitting time in (5) may be selected after observing the answers. This is a way to transfer the order of the two choices without arithmetic inputs. The orthogonality in §3 is between conditional martingale increments, with no independent-lift hypothesis. There is no demonstrated modular flat, common arithmetic height or divisibility for normalized Wilson kernels.
* Separately, [Levent Alpöge's original note](https://alpo.ge/remark.pdf), p. 3 footnote 4 and p. 4 items 8–10, 12 and 14–16, outlines multiplicity from successive theta lifts on totally definite unitary groups at square-root length. A seesaw gives a common Bessel period in the outline, with level, norm, divisibility and integral averaging over characters to account for. The distinct December Alpöge–Anonymous–Claude [source release](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) has a [project-zeros record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Lean passages read through the **unofficial Deicyde mirror**, without tarball comparison or replay, were [M40988 1–34](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L34) defining the fourth-power cutoff primitive, [M62381 70–151](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L70-L151) squeezing the displaced square-root scale and absorbing the log power for exponent below one half using bounded Frobenius shares, and [M71675 42–104](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L42-L104) including independence, size and modular approximation assumptions. None of these supply a Wilson period or a small error on it.

One continuous version of the common averaging step uses $\Phi(t)=(4t)^{-1}\int_0^t(1-(1-u)_+^4)du/u$, $\Phi(0)=1$. As in IR306 §4, $\Phi(t)=\int_{[0,1]^2}(1-rst)_+^3dr\,ds$. Put $a_i=\max(F_{\rm old},F_{\rm new})$ at an earlier target step and distribute its square using the measure
$$
    [\Phi(a_i/t)-\Phi(2a_i/t)]\,\frac{dt}{t\log 2},\quad t>0.
$$
At $a_i>0$ this has mass one by telescoping the integral at zero and infinity. A zero maximum carries no increment. The density relative to $dt/t$ is bounded by $C\min(a_i/t,(t/a_i)\log(e+a_i/t))$ by the primitive. Thus the same bound (6) holds after averaging, and summing independent replicas of the cost multiplies its expectation by their number. No gain in (5) comes from resampling a common transcript.

For a fixed indicator and policy the realized square sum $U'$ has $E(U')^2\le3 EU'$ since each square is at most one and the conditional expected future sum after each answer is at most one. If $EU'\le C p\eta$, Chebyshev gives error at most $\epsilon p$ with failure at most $\zeta$ using $\lceil 3C\eta/(\zeta p\epsilon^2)\rceil$ independent whole transcripts and exact conditional means. The rare factor remains. Independently redrawing all data gives additive entropy and independent moment errors. Copying the same answers gives no extra conditional information. With $r$ conditionally independent targets at one common source the reference product costs at most $r$ times (2)'s entropy on each good source. None of these comparisons implements exact pinned sampling.

A rare positive label in the [GE306](gate306.md) style explains why the source exception matters. On a binary refresh chain with rare mass $e^{-3B}$ and retention $h=e^{-EM/m}$ over the physical interval, the common label marginal is an excellent reference for the usual source value, but the rare source has entropy of order $B$ for $h$ bounded below. The centered unit's target increment has squared norm $h^2$ after any normalized wait. This example violates the polynomial-in-$\beta$ worst entropy allowance of (2). To meet that allowance instead let the source first disclose a gate of mass $e^{-3B}$ and an independent fair sign be retained **only** on the gate, with fresh fair target sign elsewhere. Then $D(K_x\Vert\nu)\le\log 2$ everywhere, zero off the gate, yet the unit gate indicator times sign divided by the square root of the gate mass gives $h^2$ at the target question following the gate. For a reversible realization keep the gate static and use this sign transition inside each class. This adds an invariant gate. These are non-Wilson controls. The full interval test rejects a static sign and $E=2\pi m/s$ as $s/m\to\infty$, whereas fixed $E>0$ gives a strict loss on the sign. The last parity control of IR306 still defeats promotion from separate target cubes.

**Decision.** Remove run count from the cost of one cube against a fixed source filtration. Keep the rare term until there is a bound on source concentration or a Wilson argument charging the gate under the actual square. Next test this for an entire joint ladder or for successive neighboring target regions after one of them has already been observed. No full physical loss, GA30.5, interacting total construction or unselected simple vacuum is obtained. Default-branch and open-PR searches for Wilson interleaved stopped posterior entropy returned no matching estimate. The same-family critique covered the stopping construction and amplitude argument. No novelty claim.

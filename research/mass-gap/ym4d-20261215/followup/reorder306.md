# IR306. What a Wilson box can reveal during a whole source-row interrogation

31 December 2026 UTC. Working argument on [SV306](smooth306.md), [FH306](history306.md) and their named inputs. [Finite checks](reorder306.py). No empirical input, independent verification or formal standing.

## 1. A sum across both axes

Use FH306's stationary pure isotropic four-dimensional Wilson SU(2) cylinder with probability Haar, integrated time links, both spatial half actions and actual Perron normalization. The inverse spacing is $m$, $M/m\to A>0$, $s\ge2M$, $\beta\asymp\log m$. Write $X$ for the **entire** source row at time zero. At time $M$ take $K$ cubes of side $\ell\le\beta^{3/20-\gamma}$ with $0<\gamma<3/20$ fixed, corners separated by cyclic maximum distance at least $20\lfloor\beta^{1/5}\rfloor$. Write $Y$ for all their internal links and $\delta=\ell^4\beta^{-3/5}$. With relative entropy in nats,
$$
   \boxed{\quad \sum_{i,j} I(X_i;Y_j\mid X_{<i},Y_{<j})
             = I(X;Y)\le C K\delta .\quad}                             \tag{1}
$$
The two lists can be any fixed finite ordered decompositions of the two readings. This is a full double sum with no number of source prefixes. The summands use the **actual** histories, averaged in the stationary law. Mutual information does not bound maximal correlation in this direction at a rare atom.

More usefully, choose **any** finite interrogation, at each stage deciding from the answers so far whether to ask a function of $X$ alone or of $Y$ alone and which function. This includes each intermediate order of [RC304 §2](reveal304.md) restricted to these rows and boxes. Let $H_i$ denote the history before that question. For any bounded real source $f(X)$, let $\Delta_i$ be the change in its conditional expectation upon receiving the answer. Then
$$
  \boxed{\qquad E\sum_{i:\,Y\text{ question}} |\Delta_i|^2
                        \le 4\|f\|_\infty^2 I(X;Y) .\qquad}          \tag{2}
$$
All statements use measurable questions and standard Borel answers. Unused steps can be padded. Including independent design randomness in the starting information is harmless. A decision allowed to use an unrevealed source coordinate would require a new charge.

### Wilson proof of (1)

For one cube let $L$ be its law given its QS306 exterior and $\nu$ its stationary law. By SV306 at unit weight and mixing to compare the reference to $\nu$,
$$
             E d_q(L,\nu)^q\le C_q\delta^{q/2}
$$
at every fixed even order. Also $t=dL/d\nu$ satisfies $|\log t|\le C\beta\ell^3$ by bounded face incidence, conditioning first on everything except the cube reading and mixing. On $[1/2,2]$, $t\log t-t+1\le C(\sqrt t-1)^2$. Outside this interval it is at most $C_q(1+\beta\ell^3)|t^{1/q}-1|^q$. Since $\delta\le\beta^{-4\gamma}$, a sufficiently high fixed $q$ gives
$$
                       E D(L\Vert\nu)\le C\delta.                    \tag{3}
$$
This step converts the root estimate to an entropic cost without a factor $\beta\ell^3$.

Condition on all links except the interiors of the separated spacetime charts. The interiors are independent by the Gibbs law and each conditional kernel is the same as given its own exterior, since all of its boundary data are retained. The common exterior contains $X$. Thus the relative entropy to the product of the stationary single-cube laws, averaged over this exterior, is at most $CK\delta$. Replacing the exterior by $X$ can only reduce that cost by convexity. Replacing the product reference by the true joint $Y$ marginal then subtracts its relative entropy against that product. This proves the upper in (1). Factor the density into successive conditional densities of $Y_j$, then telescope the log ratios as $X_i$ are disclosed. Taking expectations gives the equality.

### Proof of (2) and its stronger weighted form

Conditional on $H_i$ before a target question let $\lambda$ be the posterior of $X$, $K_x$ the conditional answer law given $X=x$, $K=\int K_x\lambda(dx)$ and $L_x=dK_x/dK$. For the observed answer,
$$
 |\Delta_i|^2=\left|\int f(x)(L_x-1)d\lambda\right|^2
     \le 4\int |f(x)|^2(\sqrt{L_x}-1)^2d\lambda .
$$
Indeed the second Cauchy factor integrates $(\sqrt{L_x}+1)^2$ against $\lambda$, at most four because $\int L_xd\lambda=1$. This uses the square of the original signal on the full source. After averaging,
$$
 E\sum_{Y}|\Delta_i|^2
       \le4 E\left[|f(X)|^2\sum_Y d_2(K_X,K)^2\right].                 \tag{4}
$$
Here the conditional kernels change at every question. To obtain (2) use $d_2^2\le D$ by Jensen on the affinity. Compare two transcript laws including the full initial $X$. The actual experiment uses $K_X$ at target questions. The comparison uses $K$ given only the transcript, and answers source questions with the same actual $X$. Their relative entropy is the sum of expected conditional target entropies by multiplication of likelihoods.

For an upper, compare instead with a target independently drawn from the true marginal of $Y$ before any questions, retaining the same source and rules. Given the transcript in this product experiment, the source and target remain independent. Indeed a source question updates just the source conditional law and a target question just the target law, inductively. Hence its next target answer law depends only on the transcript. Replacing $K$ by this answer law adds an expected nonnegative relative entropy at each target step by the conditional mixture identity. Data processing bounds the product comparison by $I(X;Y)$, proving (2). No step treats conditional Wilson answers as independent experiments.

## 2. Interleaving with a possibly unbounded survivor

For one target box and a **fixed** order interleaving raw source links with target readings, let $J$ be the number of nonempty runs of target readings. Group each run into a single answer. Orthogonality gives exactly the same expected sum of squared increments. For $B=m^{1/2-\alpha}$, $0<\alpha<1/2$, and any unit $v(X)$,
$$
 \left(E\sum_Y |\Delta_i|^2\right)^{1/2}
       \le C\sqrt{J\delta}
          +\sqrt{\omega_v((J+1)e^{-B})},\qquad
 \omega_v(t)=\sup_{\pi(D)\le t}\int_D |v|^2\,d\pi .                    \tag{5}
$$
There is no assumption on how many links are disclosed between target runs. The number of runs can be as large as the number of target links, with a vanishing first term for $\ell=o(\beta^{3/35})$.

Indeed by [FH306 (1)](history306.md) with no extra pins at $q=2$, outside the union of the indicated source events the full $Y$ laws given $X$ and given each earlier source prefix are all within $C\sqrt\delta$ of the same $Q$. For a fixed good source value, call these laws $A$ and $B'$ for one run. They are compared on the target answers so far and on the new run, using their fixed target maps. If $A_0$ denotes the first marginal, then
$$
   E_{A_0}d_2(A_{1|0},B'_{1|0})^2
      =d_2(A_{01}, A_0 B'_{1|0})^2\le4d_2(A,B')^2 .
$$
Use $B'_{01}$ as intermediate measure and contract on the first marginal. These conditional kernels are exactly those in (4), since the current source prefix was held fixed. Apply (4) to $v$ restricted to the good source set, and bound the square sum for its complement by its squared norm using martingale orthogonality. Triangle gives (5). It is important to decompose the signal *before* taking conditional expectations. The same argument with a target order selected by unrevealed $X$ would not compare common maps.

For $v=P^u f/\|P^u f\|_2$ at arbitrary integer wait $u$, (5) uses the actual surviving square. In (2) the cost is at most $C K\delta\|f\|_\infty^2/\|P^u f\|_2^2$. Thus with $K\delta\to0$, for each bounded matched $f$ and each fixed physical wait with positive limiting norm the assigned target energy tends to zero uniformly over the interrogations of §1. This also applies to uniformly square-integrable unit families by clipping first and using orthogonality on the tail. These quantifiers do not provide a bound uniform at arbitrarily large simultaneous cutoff-dependent waits.

## 3. What was transferred and what still fails

A single reference and a single normalized signal survive the changes of order in (1)–(4). In contrast, summing small conditional maximal correlations can miss the actual allocation of variance. For a uniform label with retention $h\in[0,1]$ and independently redrawn uniform selector on $n$ symbols as in HP306 §4, the two-question target has $I(X;Y)\le H_{\rm bin}(1/n)$ while the last conditional correlation is $h$. A bounded test is cheap in (2) even at $h$ near one. For a genuinely rare binary label of stationary mass $p$, the conditional variance of its normalized centered test explained by the future label is $h^2$, although $I(X;Y)\le H_{\rm bin}(p)\to0$. Thus the boundedness price cannot simply be deleted. [GE306](gate306.md) further challenges the strategy of bounding every direction at each crossing under the survivor law.

The estimate leaves a concrete unresolved scale. On a parity row split the target into two proper parts. If the first part has already been disclosed, the second part supplies the parity through their product. For a unit source parity, the entire last increment has squared norm $h^2$, although the two separate unconditioned target costs are zero. With $h=e^{-EM/m}$, fixed $E>0$ gives a fixed loss, $E=2\pi m/s\to0$ gives none, and $E=0$ retains an extra invariant. This is a positive semidefinite comparison outside the Wilson class. It defeats stitching (1) even with bounded signals and is rejected by the required physical interval test in the latter two cases.

**Decision.** Keep the entropy sum for actual bounded signals and the weighted version (4) for rare directions. Test the **conditional** cost when connecting two target boxes after their interiors were revealed. A sum of marginal entropies without controlling the intervening links has the wrong implication. Seek a bound on the resulting martingale energy at all remaining levels, strictly below the full surviving norm for some fixed physical interval, or use actual Wilson spatial regularity to exclude the parity control. Neither [GA30.5](activation30.md#limits-and-discrimination), nontrivial interacting identification, a unique unselected vacuum nor a physical lower edge is obtained.

## 4. Two distinct source tests and the cost of repetition

This uses the saved [OpenAI record](reading-openai.md), [Alpöge record](reading-alpoge.md) and [SA305 §4](simultaneous305.md). The cited passages were revisited in the primary texts or the pinned mirror as indicated. The Wilson argument is proved above and assumes no result on zeta functions.

* OpenAI's [Euclidean introduction 70–124](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L70-L124) distinguishes a common label from independent edge labels and shows why averaging log cut ranks fails on direct sums. In [arithmetic geometry 2031–2121](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2031-L2121) the two-error bound assumes a modular spectral flat and shared labels, with a divisible term and a Frobenius remainder. Its wire lemma repeats every pair on finite sets to force vanishing distance losses at each fixed pair and combines probes for finitely many bounds. The [adelic comparison 455–526](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L455-L526) describes lifting separate local approximants, centering matrix entries at other embeddings and taking a number-field trace. The [simultaneous comparison 948–1045](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L948-L1045) halves off-diagonal coefficients after the size limit at each step, uses the same scale-one law and passes to the first-order loss by monotone convergence. The [Dedekind application 6070–6179](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6070-L6179) selects the minimizing clause after lowering, its maximal facet before lowering, and keeps the same near-optimal sector independently of the lowering parameter before differentiating the bound. In (2) the current question can change after the past is read, but both comparisons evaluate that question on the same transcript and the same source vector. The transcript entropy proof works because the product reference still separates after these decisions. It gives no right to optimize anew over a hidden source direction at each step. There is no supplied arithmetic divisibility, height estimate or spectral flat for the normalized Wilson kernels.
* In [Levent Alpöge's original note](https://alpo.ge/remark.pdf) p. 3 footnote 4 and p. 4 items 8–10, 12 and 14–16, the outline links multiplicity to iterated theta lifts between totally definite unitary groups at square-root length. It calls for norm, level and divisibility estimates, a common Bessel period by seesaw and integral averaging over characters. It does not give a multiplicity theorem on the present trajectory law. For the **separate December Alpöge–Anonymous–Claude project**, see the [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland's project-zeros record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Lean passages below were read via the **unofficial Deicyde mirror**, with no tarball comparison or replay. [M40988 1–34](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L34) defines the fourth-power primitive. [M62381 70–151](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L70-L151) squeezes a displaced argument after square-root rounding, uses Frobenius shares between zero and one, then absorbs a fixed logarithmic power for the exponent below one half. [M71675 42–104](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L42-L104) includes size, independence and modular approximation hypotheses. None is inferred here from independence of separately sampled trajectories.

To test the first-order and common-period steps together, put $\Phi(t)=(4t)^{-1}\int_0^t[1-(1-u)_+^4]du/u$ with $\Phi(0)=1$, using the latter project's primitive. The identity
$$
   \Phi(t)=\int_0^1\int_0^1(1-rst)_+^3\,dr\,ds
$$
follows by integrating $r$ first. For any finite positive costs $b_i$ assigned to the realized target questions, the nonnegative weights
$$
       w_{ik}=\Phi(2^k b_i)-\Phi(2^{k+1}b_i),\qquad k\in\mathbb Z
$$
sum to one by telescoping and dominated convergence at infinity. Consequently $\sum_k E\sum_Y w_{ik}|\Delta_i|^2$ (summing over question indices $i$ inside) has **the same** bound (2). A zero cost is missed by every difference and must be retained separately. This is a simultaneous loss comparison with one conserved budget. The last parity reveal can carry the whole budget at one location. Averaging its scales does not force a strict margin.

For $r$ genuinely independent copies the relative entropy in (1) multiplies by $r$ by the product density. With one common source and $r$ conditionally independent targets the comparison to the product of their marginal laws costs $r I(X;Y)$ and subtracting the dependence of the targets gives an upper on their joint information about $X$. Repeating the same answer deterministically adds zero conditional information. In neither experiment does the centered operator norm of an unconditioned independent tensor product improve merely by replication, since one may use a single nonconstant coordinate.

There is a sampling distinction even for the simpler energy in (2). For one exact transcript let $U=\sum_Y |\Delta_i|^2$, $L=\|f\|_\infty$ and $a=EU$. Then $EU^2\le6L^2 a$. Indeed each squared increment is at most $4L^2$ and, after each answer, the conditional expected sum of all future squares is at most $L^2$ by orthogonality. Thus with $a\le A_0$, $\lceil6L^2 A_0/(\zeta\epsilon^2)\rceil$ independent whole transcripts suffice for absolute tolerance $\epsilon$ at failure probability $\zeta$ by Chebyshev, using at least one draw and **exact conditional expectations**. Alternatively, at each target step difference two independent conditional samples of $f$, one from the updated history and one from the earlier history. Multiply two independently constructed differences. Given the transcript this is unbiased for the squared increment. Squaring the same noisy difference adds its conditional variance. With fresh samples at each of at most $n$ questions, one replicate needs up to $4n$ conditional continuations and adds at most $16n L^4$ to the variance bound. These costs do not implement an exact pinned Wilson sampler or certify a supremum over orders.

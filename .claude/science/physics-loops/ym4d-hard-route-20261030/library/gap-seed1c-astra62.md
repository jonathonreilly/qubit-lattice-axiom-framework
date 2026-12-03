## Repo search

Row 2120, research at `cc38ce65b`. On `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` the terms `cubicDefect`, `neutralPhysicalSeed`, selected-link graph, signed non-backtracking paths, and Ihara/Hashimoto with Wilson, Haar or holonomy gave no matching target. “Cubic seed” in `pr/10133:.claude/science/toe-ruleset-20261021/agents/ym4d-proof/checks/review_mixed_cap_chart_source_first_findings.md`, line 156, is a local Gaussian vertex factor. The target-specific prior is absent. The November 8 digest covers RG suppliers. The sparse checkout outside this lane and `library/open-registry.md` gave no competing target. Paths below are lane-relative unless a repository ref is named.

- **CITED.** On `pr/10133`, the file `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md`, lines 208–233 and 320, gives $I_{2j+1}/I_1$ for the one-bond spectrum. Its O-KP test assumes a counting bound for link-connected plaquette sets. `MASS_GAP_CROSSOVER_REDUCTION.md` and `checks/cw/README.md` summarize that same test.
- **CITED.** Carbon (agy), row 2016, and Neon (agy), row 2105, constructed the four-colouring. Rows 2097/2101 give the two-sided singlet contraction. Rows 2116/2117 reach $11/20$ on the selected-link graph. Rows 2118/2119 reach $7/10$ by retaining complementary centre parity. Item 6 of check 2119 gives the fixed-coupling cubic application at $q=256$, even $n\ge63126$, as ARGUED. The neutral spectator in §0b S2 of the combined skeleton defeats an exit based only on wall stiffness. [2116](gap-sfsheet-repair-astra62.md), [2117](gap-sfsheet-repair-check-opus.md), [2118](gap-walks-push-astra62.md), [2119](gap-walks-push-check-opus.md), [skeleton](gap-crux-skeleton-combined.md).
- **CITED.** The lane search for “signed nonbacktracking” found row 1985. Its (11) gives radius $1/5$ for matched paths on two Wilson time slices. Its (13)–(14) control the negative even trace, and it already proves $I_2(1)/I_1(1)>1/5$. Check 1987 verifies the argument. Here we identify its hypotheses on the plaquette graph of row 2116. Earlier ingredients are the scalar cube determinant in 1348/1350 and the nearly flat box for the adjoint Laplacian in 1270. [1985](gap-m1r-astra62.md), [1987](gap-m1r-astra62-check-opus.md), [related discussion, §6.3](gap-dia-fable.md), [1348](gap-blockstep3-astra62.md), [1350](gap-blockstep3-check-opus.md), [1270](gap-solve-fresh2-astra62.md).
- **CITED.** Outline index chunks 01 and 02 and obligations 36–44 locate GL3–GL4 and the polymer hypothesis. Ethan Sussman and Levent Alpoge, with Claude and Codex, prove the one-bond spectrum. For the logarithm they write, “The estimate on the activities remains a separate analytic task.” CA-I 2705–2711 excludes a mass-gap claim, and 22645–22659 assumes its RG activity bounds. The signed walk test had no index hit. Balaban's RG papers enter the lane through the quoted account. [Outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1150-L1157), [KP hypothesis](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1271-L1280), [GL3–GL4](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2195-L2239), [Balaban quotations](lit-balaban.md).

## Decision fixed before computation

The target is $q^4\log Z(n^4)-\log Z((qn)^4)\le(q-1)/81$ for some $q\ge256$ and even $n\ge4$ at $\beta=1$, with ordinary periodic Wilson weights. [CubicSeed.lean, theorem neutralPhysicalSeed_of_cubic](../ym4d-term/GapChain/CubicSeed.lean#L154).

**GUESSED mechanism for reaching one.** Keep the full quaternion transport around each first-harmonic circuit and sum the signed traces before integrating the complementary links. On a simple circuit this keeps the exact Wilson coefficient $r(\beta)=I_2(\beta)/I_1(\beta)$ per step. Try summing the unrestricted first-harmonic walks as a separate series, with repeated-visit corrections to be taken up only if it passes. Cancellations between transports could reduce the exponential rate enough to leave a positive length weight at one. Such a weight is needed in this approach to control the terms that survive the subtraction of the two periodic free energies. This tests neutral partition-function terms.

**Falsifier.** On the untwisted $4^4$ torus, let $B_U$ advance one non-backtracking step on the selected-link graph with the real four-dimensional plaquette transport at the fixed complementary links $U$. Write $dU$ for their product Haar measure. Test
\[
 L(\beta)=r(\beta)\limsup_{j\to\infty}
 \left|\int\operatorname{Tr}(B_U^{2j})\,dU\right|^{1/(2j)}<1.
\]
This is the smallest even side admitted by the target. Also give the value on $6^4$, the smallest side of the inherited KP family. Evaluate at $7/10,4/5,1$. A value below one passes this necessary test only. A value at or above one at $\beta=1$ kills this separate-series method (K3). Find the supremum of passing couplings if killed. All three decisions must follow from hand-checkable inequalities or a kernel-checked calculation.

## Exact Wilson weight on a circuit

**PROVED by hand.** Use normalized Haar measure on the unit quaternions. For the first coordinate $x=\tfrac12\operatorname{tr}g$ write $M_j=\int x^j\,dg$. Its density is $(2/\pi)\sqrt{1-x^2}$ on $[-1,1]$. Integrating the derivative of $x^{2k-1}(1-x^2)^{3/2}$ gives $M_{2k}/M_{2k-2}=(2k-1)/(2k+2)$. Starting at one gives $1/4,1/8,5/64,7/128,21/512$. Rotations then give $\int x_i x_j\,dg=\delta_{ij}/4$. The fundamental character is $2x$, has dimension two at the identity and has Haar squared norm one. Thus the coefficient of $2x$ in $e^{\beta x}/\int e^{\beta x}$ is $2r$, where
\[
 r(\beta)=\frac{\int x e^{\beta x}\,dg}{\int e^{\beta x}\,dg}=\frac{I_2(\beta)}{I_1(\beta)} .
\]
The last identity is GL3. The linear term is $\beta/4$, also obtained directly from $M_2$. The omitted one-plaquette normalizers cancel in the cubic defect because the larger torus has exactly $q^4$ times as many plaquettes.

Take the pair of colours and the orientation $X\to Y$ in row 2116. A plaquette $p$ gives an edge $a=(v,w)$ of the selected-link graph $G$. Its conditional half-trace is $\operatorname{Re}(g_v A_p g_w^{-1}B_p)=x_v^t R_a(U)x_w$, where $x_v,x_w$ now denote the four-component unit vectors. Indeed cyclicity and quaternion conjugation give $R_a:g_w\mapsto B_p^{-1}g_w A_p^{-1}$ under the real Euclidean inner product. These matrices are orthogonal, $R_{\bar a}=R_a^t$, and $R_a=I_4$ when all complementary links are the identity. Each selected link is in six plaquettes. The colouring only reads coordinates modulo two. At even periods at least four a perpendicular pair of adjacent links determines its square, and the two one-step translates of a parallel link in a transverse direction are distinct. Thus this graph is simple and six-regular already on $4^4$.

The fundamental plaquette term is $4r x_v^tR_a x_w$. On a simple circuit $C$ of $m$ selected graph edges the selected Haar integrals give exactly $r^m\operatorname{Tr}(R_C)$, by the covariance just checked. This is an actual connected coefficient of the physical logarithm after the remaining Haar integral. To see this, mark the spin-$k/2$ character at face $p$ by $t_p^k$ in the normalized Wilson expansion. The coefficient of $\prod_{p\in C}t_p$ uses each of its faces once in the fundamental representation. All other faces contribute their constant term, so the complementary links here have product Haar measure. Every nonempty proper subset of the circuit has a selected vertex of degree one and zero moment. Thus the logarithm has the same coefficient as the integral. This identifies precisely where a neutral circuit enters the defect calculation.

The attempted summation takes the free term $\sum_{m\ge1}r^m\int\operatorname{Tr}(B_U^m)\,dU/(2m)$ separately. With the face markers inserted on each passage, it agrees on every such simple-circuit monomial, since there are $2m$ choices of directed rooting. Repeated visits in this free term contract a fresh second moment on each passage. The physical expansion at those vertices uses joint higher Haar moments. It also has higher representations and correlations between circuits that use common complementary links. Subtracting the free term coefficient by coefficient is well-defined as a formal series. A bound on the full Wilson logarithm cannot be inferred by ordering the two signed series. The falsifier asks whether the proposed free term itself has the required exponential reserve.

## Exact exponential rate after the complementary Haar integral

**PROVED by hand.** For every fixed finite torus in the preceding construction,
\[
 \lim_{j\to\infty}\left|\int\operatorname{Tr}(B_U^{2j})\,dU\right|^{1/(2j)}=5 .
\]
Here the trace sums all closed non-backtracking walks before any absolute value. In particular the integral includes the centre cancellations of row 2118 as well as the remaining continuous-group cancellations.

**CITED input and verification of its hypotheses.** Use the matrix pencil and even-trace bound (13)–(14) of [row 1985](gap-m1r-astra62.md). In its convention $(B_U f)_{vw}=\sum_{y\sim w,\,y\ne v}R_{wy} f_{wy}$, with $f_{vw}$ in the fibre at $w$. Put $(A_U x)_v=\sum_{w\sim v}R_{vw}x_w$. The graph has degree six, the fibres have dimension four, and the inverse transports above make $A_U$ real symmetric. Thus (13) specializes to $(s^2I-sA_U+5I)x=0$ for eigenvalues $s\ne\pm1$, with its converse. Nonreal roots have modulus $\sqrt5$. All real roots have nonnegative even powers. Counting algebraic multiplicities, the possible negative contribution to the trace at even power $m$ is at worst $-24V(\sqrt5)^m$ for $V$ selected nodes. The same row's trace bound uses only these pointwise spectral facts and positive probability of a nearly flat configuration. Its path-by-path positivity argument for matched time slices is unnecessary for this total trace.

For the required probability, take any $\sqrt5<s<5$. At the identity complementary field a constant quaternion vector has Rayleigh quotient six for $A_U$. There are finitely many complementary links and the quotient is continuous in all of them. A product-Haar neighborhood of probability $p_s>0$ therefore has $\lambda_{\max}(A_U)>s+5/s$. On it (13) supplies a positive real eigenvalue of $B_U$ greater than $s$. The total trace consequently obeys
\[
 p_s s^m-24V(\sqrt5)^m
 \ \le\ \int\operatorname{Tr}(B_U^m)\,dU
 \ \le\ 24V\,5^m\qquad (m\text{ even}).
\]
For the upper bound $B_U$ is a sum of five orthogonal transports in each directed-edge row, so its operator norm for the maximum of the fibre norms is at most five. There are $24V$ real dimensions. The lower bound is eventually positive for each fixed $s$. Taking roots and letting $s$ increase to five proves the limit at each fixed volume, even if $p_s$ is arbitrarily small. The exact test value on both $4^4$ and $6^4$ is $L(\beta)=5r(\beta)$.

## Falsifier and sharp cutoff

**PROVED by hand.** Put $R_k=I_{k+1}(\beta)/I_k(\beta)$ for $\beta>0$. The positive series in GL3 gives $R_k>0$. Its adjacent-order recurrence gives $R_k=\beta/(2k+2+\beta R_{k+1})$, so $0<R_3<\beta/8$ and $\beta/(6+\beta^2/8)<R_2<\beta/6$. Substitution into $L=5\beta/(4+\beta R_2)$ gives
\[
 \frac{30\beta}{24+\beta^2}<L(\beta)<
 \frac{5\beta(48+\beta^2)}{192+12\beta^2}.
\]

| $\beta$ | Strict lower bound | Strict upper bound | $L<1$ on $4^4$ and $6^4$ |
|---|---:|---:|---|
| $7/10$ | $2100/2449$ | $33943/39576$ | Pass |
| $4/5$ | $75/77$ | $38/39$ | Pass |
| $1$ | $6/5$ | $245/204$ | **Fail** |

For example, at one the lower bound is $30/(24+1)$ and the upper bound is $5(48+1)/(192+12)$. At $4/5$ the upper bound reduces to $4(1200+16)/(4800+192)=38/39$. At $7/10$ it is $7(4800+49)/[2(19200+588)]<1$. These comparisons decide the falsifier without numerical evaluation of a Bessel function.

The passing set is exactly $[0,\beta_*)$, where $\beta_*$ is the unique positive solution of $5I_2(\beta_*)=I_1(\beta_*)$. Indeed $r(0)=0$ by its integral formula and $r'(\beta)$ is the variance of $x$ under the positive one-link tilted Haar density. This is strictly positive. Continuity and the failed test at one give existence and uniqueness. The strict criterion has a supremum, with no largest passing real coupling. A hand-certified enclosure is
\[
 0.822=\frac{411}{500}<\beta_*<\frac{4113}{5000}=0.8226 .
\]
At the left endpoint $5\beta-4=11/100$. Here $\beta^2>27/40$ since $411^2=168921>168750$, and $6+\beta^2/8<49/8$. Hence $\beta R_2>27/245>11/100$. At the right endpoint $5\beta-4=113/1000$ and $\beta^2<(823/1000)^2=677329/10^6<678/1000$, giving $\beta R_2<\beta^2/6<113/1000$. Equality of the exponential rate to one at $\beta_*$ rules out a positive exponential reserve there. The unweighted boundary series requires a different test.

**Scope of K3.** At $\beta=1$ even the signed, Haar-integrated free term has coefficients growing exponentially, including after division by $2m$. This kills summing it separately on a finite torus. The estimate gives no lower bound on the physical cubic defect. In particular it leaves open cancellations with the higher Haar moments at repeated visits, or cancellations performed directly between the two volumes. The weak endpoint on the yardstick remains existential. The band still has no proved gap lemma.

**Verification.** The proof uses finite-dimensional real linear algebra, product Haar measure and GL3–GL4. The rational inequalities above are written out. The exact [Python check](../ym4d-seed1c/bounds.py) reproduced the five comparisons in [its run output](../ym4d-seed1c/bounds.txt). It also bounded $\int e^{\beta x}$ and its derivative directly from their moment series with positive geometric tail bounds. The [Lean arithmetic file](../ym4d-seed1c/RateBounds.lean) is for Lean 4.36.0, Init only, using ordinary kernel reduction with `by decide`. Its statements are the finite moment products, table fractions and threshold comparisons. The spectral and integral arguments are written proofs. A local Lean executable was unavailable. The arithmetic file awaits kernel replay, and the research result awaits a cross-provider check. Replay from the lane directory with `lean -M 1024 ym4d-seed1c/RateBounds.lean`.

RESULT: KILLED by the rule at beta = 1 on 4^4 (K3, separate signed first-harmonic walk series). The named cubic inequality at one is open. The walk test passes exactly for 0 <= beta < beta_* on each untwisted even rectangular four-torus of periods >= 4, with 0.822 < beta_* < 0.8226. The cited full-KP endpoint is 7/10 on every even four-torus of periods >= 6 with arbitrary plaquette signs. No new physical seed is certified.

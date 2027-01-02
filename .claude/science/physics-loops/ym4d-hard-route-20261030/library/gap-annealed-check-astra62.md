## Repo search

Row 2136, Codex, requested gpt-6.2-astra xhigh, pinned at `d6e8a8cbc`. Cross-provider research check of Claude Fable's row 2135. No audit standing. Lane paths below are relative to the folder containing `FINISH.md`.

**CITED.** Searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` for annealed transport/contraction/kernel, transported sum/kernel, six staples, links sharing no plaquette, random rotations/transports and block-response estimates. The pinned checkout outside the lane returned no matching target. The relevant hits supply the following steps.

- On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/CODEX_REVIEW_OSLEAF.md:65` factors the conditional law of spaced direction-1 links. Its circle-subgroup tilt is used for a variance bound. Sibling `CODEX_REVIEW_SRCCD.md:129` bounds the six-staple matrix norm by six. On PR 10134, the lane's `parts/upper-chain.md:232` already proves conditional independence for a plaquette-independent selection and rotates each SU(2) link to the density proportional to $e^{\beta s\operatorname{tr}(V)/2}$, $s\le6$. This supplies the local law for G.
- Other hits were the covariant-gradient telescoping identity in `FLOW.md:4679` beside those two reviews, a blocking map in `checks/upper-chain_criteria.md:78`, a contour derivative in `library/composite-adjoint.md:24`, and the reflection-positivity caveat at `docs/NATIVE_UNIFORM_CUBIC_FLUX_DEFECT_STIFFNESS_NOTE_2026-09-08.md:399`. None counts the weighted path pairs. The November 8 prior-search digest concerns earlier RG suppliers. Registry entries H-C6c and H-C8a concern healed histories and marked sources. No competing row for this check was found. The target-specific prior file is absent.
- Rows 2116–2119 supply the two-colour graph and the strong endpoint. Carbon (agy, row 2016) and Neon (agy, row 2105) supplied the colouring constructions. Rows 2128–2129 supply the real trace and the two geometric classes of first arc. Their finite bounds use product Haar and equality of parity marks. Row 2135 uses Gibbs expectation and multiplicity exactly one. Row 2137 owns the consumer. See `library/gap-sfsheet-repair-astra62.md:70–86,108`, `library/gap-exercise-fable-2128.md` §8.3, `library/gap-exercise-check-astra62.md` (Lemma T), `library/gap-annealed-fable-2135.md` §§3–6.
- Ethan Sussman and Levent Alpoge, with Claude and Codex, give the normalized Wilson law and the one-bond Bessel spectrum in `YM4_sketch_500.tex:238–271,2195–2239` at the supplied source revision `31a47c543775`, indexed in `library/sa-index/chunk-01.md` and `chunk-02.md`. CA-I, `theorem_0_complete_account_raw_I.tex:447–488`, uses normalized trace with $\operatorname{tr}1=1$, equivalent here to the fundamental half-trace. GL3 of the outline supplies the ratio below. The index and obligations search located no Gibbs walk-pair count. Balaban's papers are credited through `library/lit-balaban.md` for the RG setting.

## Lemma G — HOLDS

**PROVED.** Condition on all physical links outside the chosen set $L$. Orient every incident face so its selected link is forward. SU(2) trace is real, cyclic and invariant under inversion. Each face then depends on at most one remaining variable, so the Wilson density factors against product Haar. At link $l$ the field is a sum $sW$ of six unit quaternions with $0\le s\le6$. For $s=0$ choose any $W$. The law of $V=U_l W$ is a central tilt by $e^{a x}$, $a=\beta s$, $x=\operatorname{tr}(V)/2$. Conjugation invariance gives a scalar mean with scalar part $\mathbb E_a x$. By GL3 the spin-$1/2$ convolution eigenvalue divided by the spin-zero eigenvalue is $u(a)=I_2(a)/I_1(a)$, with $u(0)=0$ by symmetry. Thus the mean of $U_l$ is $u(a)W^{-1}$ and that of $U_l^{-1}$ is $u(a)W$. Differentiation on the compact group gives $u'(a)=\operatorname{Var}_a(x)>0$ and $u(a)<1$ at finite $a$. Aligning all six staples attains $s=6$.

Independence permits substitution in any separately linear expression, using quaternion conjugation for an inverse. Choose $L$ among links occurring exactly once across all the trace words. The unreplaced factors are unitary, and $|\operatorname{tr}A|\le2\|A\|_{\rm op}$ gives $2^{\#\mathrm{traces}}u(6\beta)^{|L|}$. For partial conditioning disjoint from $L$, the tower property gives the same uniform inequality. The explicit product replacement itself is conditional on the full complement.

**PROVED, normalization.** Haar on the unit quaternions has coordinate density $2\sqrt{1-x^2}/\pi$ on $[-1,1]$. Integration of the derivative of $x^{2j+1}(1-x^2)^{3/2}$ yields $M_{2j+2}/M_{2j}=(2j+1)/(2j+4)$, $M_0=1$. In particular $M_2=1/4$, $M_{10}=21/512$, and $u'(0)=1/4$. This fixes both the half-trace convention and the first-order normalization of $r(\beta)=u(\beta)$.

## Theorem G2 — analytic bound HOLDS

**PROVED.** With $T_{fg}=\sum_{p:f\to g}R_p$, Jensen gives $\mathbb E\|T_{fg}\|_{\rm HS}\le (\mathbb E\|T_{fg}\|_{\rm HS}^2)^{1/2}$. The square expands over **ordered** path pairs. In the side orientations of row 2116, $R_p(y)=a_p y b_p$. Reversing a step transposes its orthogonal transport. The trace of $R_p^T R_q$ on real quaternions is the trace of $y\mapsto A y B$ with $A=a_p^{-1}a_q$, $B=b_q b_p^{-1}$. Summing its diagonal over $e=1,i,j,k$ gives $\sum_e\operatorname{Re}(\bar e A e B)=4\operatorname{Re}(A)\operatorname{Re}(B)=\operatorname{tr}(A)\operatorname{tr}(B)$. At $p=q$ this is exactly four.

Read the two free sides of each visited square before reducing the words. Opposite selected sides leave two one-link paths. Adjacent selected sides leave a two-link path and an empty path. Thus every step inserts one link of each complementary colour exactly once in total. Reversal and word concatenation preserve these occurrence counts. For a pair let $d_c$ count physical links of colour $c$ with total multiplicity exactly one in its $2k$ squares. The common last square contributes no singly occurring link on its two sides. Repetitions elsewhere, including odd multiplicity greater than one, earn no factor here. Apply G separately to each pair with $L$ the better single colour. This bounds its expected real trace in modulus by $4u(6\beta)^{\max(d_2,d_3)}$. If $H_g(d)$ counts these ordered pairs, the resulting upper bound on $r(\beta)^k\sum_g\mathbb E\|T_{fg}\|_{\rm HS}$ is
$$
\Theta_k(\beta,f)=2r(\beta)^k\sum_g\sqrt{\sum_d H_g(d)u(6\beta)^d}.
$$
Every summand increases weakly with $\beta$.

**PROVED, tori and first arcs.** Lift from the midpoint of the head link of $f$. Midpoints of any two sides of a unit square have $\ell^1$ distance at most one. Every endpoint midpoint and every complementary midpoint in $k$ further steps is within radius $k$. Two distinct lifted positions in that ball cannot be identified by a period greater than $2k$. A positive physical link is determined by its midpoint and the local square choices lift uniquely. Even periods preserve the colouring. Hence both the end-arc partition and all multiplicities are exactly those of the cover on the advertised even rectangular tori with periods $\ge26$ at $k=10$.

The geometric orbit argument of row 2116 must also respect the two *individual* complementary colours. Write its colour as $C(z,i)=i+J(Pi+S)$ in $\mathbb F_2^2$, $P=\sum_jz_j\bmod2$, $S=\sum_j(z_j\bmod2)j$, where $J$ cycles $1,2,3$. Either endpoint $z$ gives the same colour. Reflections preserve it, even-parity translations add a fixed colour, and an axis shift $i\mapsto i+h$ adds $h$. For an odd translation $t$ combined with the axis permutation $H$ exchanging bits 1 and 2, the new colour is $J^2 H C+J S(t)$ by $HJ=J^2H$ and $1+J=J^2$. These are global permutations of colours. Row 2116's isometries matching directed adjacent arcs, or directed parallel arcs, therefore either preserve the complementary colours or interchange them when the pair is matched. In both cases the maximum defining $d$ is invariant. This argument uses isometries on the cover before the period comparison.

## Lemma G3 — HOLDS

**PROVED.** This analytic check uses only G and the trace bound. For fixed arcs, let $D_j$ contain all complementary links on all $k$-step paths from $h_{j-1}$ to $h_j$. Put $\mathcal F_{i-1}=\sigma(U_l:l\in D_1\cup\cdots\cup D_{i-1})$. For each pair contributing to the $i$th second moment, select the colour that maximizes the number $d_i$ of singly occurring physical links *outside this union*. Conditional on all links except that selected set, G bounds the trace by $4u(6\beta)^{d_i}$ in conditional mean modulus. Take the tower down to $\mathcal F_{i-1}$, add over pairs and use conditional Cauchy–Schwarz on the norm. The first $i-1$ factors are nonnegative and $\mathcal F_{i-1}$-measurable. Pull them out, apply the uniform deterministic bound to the last factor, and iterate backwards. This gives exactly the product of $2(\sum_{p,q}u(6\beta)^{d_i(p,q)})^{1/2}$. If the previously revealed sets cover every side of a block, its exponent is zero. G3 gives no uniform product of the single-block contraction constants in that case.

## Finite bound at nine tenths

The exact small-case test is five distinct terminal arcs at $k=1$, each with one diagonal ordered pair and $d=0$, giving $\Theta_1=10r$. At each depth require total path multiplicity $5^k$ and endpoint histogram mass $N_g^2$. The strict test at depth ten is an outward rational upper bound below one for **each** of the two first arcs. The source checkout contains the author's depth-four through depth-nine histograms and depth-ten printed results, but no depth-ten histogram files. The independent count reached every requested depth.

**PROVED, the two ratios needed for a strict upper bound.** Put $R_i(a)=I_{i+1}(a)/I_i(a)$. GL3–GL4 give $R_i=a/(2i+2+aR_{i+1})$ with positive tail. Truncate by putting $R_{m+1}=0$. Each substitution reverses order, so even $m$ gives a lower bound on $R_1$ and odd $m$ an upper bound. At $a=9/10$, depths 2 and 3 give
$$
180/827<r(9/10)<14643/67240<109/500.
$$
At $a=27/5$, depths 4 and 5 give
$$
1064880/1451947<u(27/5)<25516323/34525880<37/50.
$$
For a hand check at $a=p/q$, start a numerator-denominator pair $(A,B)=(0,1)$ and successively replace it by $(pB,(2i+2)qB+pA)$ for $i=m,\ldots,1$. They suffice for the strict comparison on the recounted histograms.

**PROVED, check on the kill at one.** The last square supplies two visits to its side in each complementary colour, so $d\le2k-2$. Since $\sum_g N_g=5^k$ and there are $N_g^2$ ordered pairs at $g$,
$$
\Theta_k(1,f)\ge 2(5r(1))^k u(6)^{k-1}.
$$
The depth-two lower bound gives $r(1)>6/25$, and depth six gives $u(6)>2685/3521>19/25$. For $1\le k\le10$ the right side therefore exceeds $(12/5)(114/125)^9> (12/5)(3/4)^3=81/80$, since $4\cdot114^3>3\cdot125^3$. This proves the K3 test at one by hand for both first arcs and all ten depths. The claim of a lower bound of 2.87 at every depth in row 2135's RESULT fails at depth one, where $\Theta_1(1)=10r(1)<10(49/204)<2.87$, using depth three. The threshold needed for the kill is one. The test makes no inference about the true mean at $\beta=1$.

### Exact recount — HOLDS as arithmetic on the enumerated paths

**ARGUED, external computation.** `ym4d-annealed-check/count.cpp` constructs the graph from row 2116's even/odd endpoint neighbour rules. Each five-way descent contributes once to its directed terminal arc, with the path retained as a chain of prefixes. Within each terminal arc delete **all** occurrences of the two sides of its common last square, including any earlier occurrences. Those two links can never be singles in the pair. For each remaining link, write $a,b$ for its multiplicities on the two prefixes. Its contribution to the pair's single count is exactly
$$
{\bf1}_{a=1}+{\bf1}_{b=1}
-{\bf1}_{a=1,b>0}-{\bf1}_{b=1,a>0}.
$$
The code evaluates this identity in blocks of 64 second paths, separately by colour. It counts each diagonal once at $d=0$ and each off-diagonal twice. Local IDs retain physical link equality. The largest single count is at most 20, and each bin is bounded by $5^{20}<2^{47}$. At depths four through nine the full **multiset** of terminal-arc histograms agrees with the source files for each first arc. The five separate $k=1$ diagonal pairs fix the pair and trace normalizations independently of that agreement.

**ARGUED, rational enclosures.** For higher precision `ym4d-annealed-check/recount.py` uses the moment recurrence above in $\mathbb E[x e^{ax}]/\mathbb E[e^{ax}]$. It includes the even terms through 38 in the denominator and the odd terms through 39 in the numerator. Since $M_j\le1$ and the ratio of successive omitted exponential terms of the same parity is below $1/2$ for $0<a\le6$, the respective tails are bounded by $2a^{40}/40!$ and $2a^{41}/41!$. The integer lower and upper endpoints for $10^{12}r(9/10)$ are 217771003275 and 217771003276. For $10^{12}u(27/5)$ they are 738398969515 and 738398969516. For each square root the script floors or ceilings on a $10^{-9}$ grid and checks the squared endpoint in the required direction by integer multiplication. The table gives outward decimal enclosures for $\Theta_k(9/10,f)$.

| $k$ | Adjacent first arc | Parallel first arc |
|---:|---:|---:|
| 1 | [2.177710032, 2.177710033] | [2.177710032, 2.177710033] |
| 2 | [2.371210493, 2.371210494] | [2.371210493, 2.371210494] |
| 3 | [2.549745330, 2.549745331] | [2.517586220, 2.517586221] |
| 4 | [2.471264952, 2.471264954] | [2.457570830, 2.457570832] |
| 5 | [2.233283801, 2.233283803] | [2.209652870, 2.209652872] |
| 6 | [1.895988598, 1.895988600] | [1.881412197, 1.881412199] |
| 7 | [1.580111919, 1.580111920] | [1.571090528, 1.571090529] |
| 8 | [1.316699397, 1.316699399] | [1.311953557, 1.311953558] |
| 9 | [1.106487006, 1.106487007] | [1.104068836, 1.104068837] |
| 10 | [0.940433067, 0.940433068] | [0.939297407, 0.939297408] |

At $k=10$ there are 9,765,625 paths from each first arc. The adjacent run counts 19,199,989,753 ordered pairs in 28,094 terminal arcs. The parallel run counts 19,759,719,929 in 27,519. At $\beta=1$ their outward intervals are $[2.875920180,2.875920181]$ and $[2.873819397,2.873819398]$. All twenty depth and first-arc combinations are in `ym4d-annealed-check/recount.txt`.

### First failed proof step for row 2137

**FAILS as a proof under the computation rule (K2).** The exact point is the passage in row 2135 §§4–5 from the path definition of $H_g$ to the claimed strict numerical upper bound on its sum. It runs `pairs.c` and `theta.py` outside the kernel. The independent implementation reproduces the strict inequality in both arc classes. The remaining proof obligation can be stated with small integers. For $k=10$ set
$$
C_f=\sum_g\left\lceil\sqrt{\sum_d H_g(d)(37/50)^d}\right\rceil .
$$
The independent outputs give $C_{\rm adj}=1{,}990{,}443$ and $C_{\rm par}=1{,}988{,}080$. The program checks both sides of each integer ceiling by squaring. With the hand bounds on $u,r$, either cap gives $\Theta_{10}\le 2 C_f(109/500)^{10}<1$. Even the larger cap gives numerator 942420490909231520722913286 against denominator 976562500000000000000000000. Thus the part needing formal certification is the bound on $C_f$ **from the graph and walk definition** in each class. A check that assumes the printed histograms or either cap leaves this step open.

**Replay and trusted base.** The recount ran with the acquired machine numeric lock, one thread and one active enumeration, exited zero, and released the lock. Peak child RSS was 143,949,824 bytes. The sandbox declined lower scheduling priority. Run `python3 -I ym4d-annealed-check/recount.py` from the lane under the numeric lock to regenerate the aggregate log. All path data stay in memory. `ym4d-annealed-check/Arithmetic.lean` supplies the small closed continued-fraction and scalar comparisons for the lead. Their intended trusted base is Lean 4.36.0's kernel with Init and ordinary reduction of `decide`. Lean was unavailable in the permitted environment. No kernel result is claimed for that file or for the enumeration. The enumerator and rational evaluator are evidence for the recount only. The check stops at this finite proof obligation.

RESULT: Row 2135's proof of Gibbs-mean contraction at $0<\beta\le9/10$ on all even rectangular 4-tori with periods $\ge26$ fails the formal-computation rule at the path-count step (K2). The named strict inequality is reproduced at $9/10$ for both first arcs and remains unproved, with no counterexample. G, the analytic G2 inequality, G3 and the period condition are PROVED. At $\beta=1$ the one-colour test is killed for every $1\le k\le10$ on the stated family (K3, hand proof). No new certified coupling for row 2137. The strong endpoint is $7/10$ on even periods $\ge6$ (rows 2116–2119), the weak endpoint is existential, and the yardstick records no proved lemma inside the band.

# OW104. Two finite wall records for arbitrary normalized Wilson signals

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working proof, same-family only. No framework or empirical premise. Start at c4445f5e with [SW56](wall56.md), [WG56](wallgauge56.md), [RC55 §3](rare55.md), [TW97b §1](improved97b.md), [SW101](wall101.md), [the handoff](sources103-slow.md) and [GA30](activation30.md).

## 1. A finite comparison

Use ordinary pure isotropic four-dimensional Wilson SU(2), action $\beta h_p$ with $h_p=1-\operatorname{ReTr}(U_p)/2$, probability Haar, periodic spatial side $n\ge8$, $\beta\ge2$. Use infinite time at this fixed cutoff, with the positive unit vacuum $\psi$ of the symmetric Wilson transfer $T$, $R=T/\|T\|$, $r=\|R|_{\psi^\perp}\|$. The stationary path has spatial row law $\psi^2dx$, transition $R(x,y)\psi(y)/\psi(x)$, and the actual temporal links restored by their conditional laws.

Choose $b\ge2$ dividing $n$, $n\ge2b$, $K=(n/b)^3$, $E=3b(b-1)^2$ and integers
$$
 s=1+\lceil4000 b^3\rceil\lceil\log_2(1+8\beta E)\rceil,
 \qquad L\ge4s,\qquad j>2L.
$$
Keep the [SW56 §1](wall56.md) walls on $[0,L]$, and the reflected walls on $[j-L,j]$. A spatial edge is kept if some transverse coordinate is zero modulo $b$, a temporal edge if some spatial coordinate is zero modulo $b$. The strips include their end rows and only internal temporal links. Reflection inverts temporal links. Write $S,S'$ for these two records in like orientation. Each uses $m\le 9n^3(L+1)/b$ links. Quantize each quaternion into a common finite measurable partition of chord diameter at most $d$, applied **after** reflection. Write $A,A'$ for the two lists, and $\rho_d$ for the centered maximal correlation of these finite lists.

Put
$$
 u=e^{-L}+\exp[-L\exp(-580000000 b^5)],\quad
 p=K e^{-L},\quad v=\exp(2K\operatorname{atanh} u)-1,
 \qquad t=\sqrt{\exp(45m\beta^2d^2)-1}.
$$
Assume $u<1$. Then
$$
 \boxed{\quad \rho_d\le r^{j-2L},\qquad
 r^j\le \rho_d+2t+2v+3p.\quad}                                    \tag{1}
$$
For a centered raw row function the normalized return after $w$ prior steps and $j$ more is bounded above by the right side for **every** $w\ge0$ whenever the denominator is nonzero, by the positive spectral theorem, identifying row functions with vectors by multiplication by $\psi$. This includes arbitrary normalized rare signals. The first inequality is by conditioning at the two inner rows and using Markov separation. There is no heat, density, lower event probability or prior wait in the error of the second inequality.

In particular if $j\to\infty$, $aj\to D>0$, $\log(2+\beta)=O(\log j)$, $\log n=O(\log j)$, take compatible divisors $b\to\infty$ with $b^5=o(\log j)$, $L=\lceil j^{1/3}\rceil$ and $d=o(1/(\beta\sqrt m))$. All errors vanish. In fact $|r^j-\rho_d|=o(1)$ uniformly since $x^{j-2L}(1-x^{2L})\le 2L/(j-2L)$ for $0\le x\le1$. Thus a fixed margin on this finite law at **one fixed physical duration** suffices for contraction on the whole vacuum complement. No fixed margin is proved here.

## 2. An operator estimate for the exceptional walls

Call a wall bad for a specified box if the supremum in SW56 (1) exceeds $u$. The deterministic implication of [WG56 (7)–(9)](wallgauge56.md) and [SW56 §§2–3](wall56.md) says that on a bad wall, for **every** choice of augmented end pins in the axial coordinates,
$$
 E_Q\exp[(\beta/12)B]>\exp(1000 b^3L),\qquad
 B=\sum_{i=1}^{L-1}(S_i+M_i).                                      \tag{2}
$$
Here $S_i$ sums spatial actions $h_p$ in the closed box including walls and $M_i$ the crossing actions on nonwall edges from row $i$. The symbol $S_i$ in this formula is an action, distinct from the record $S$. The conditional law $Q$ is the interior path with these pins and walls. Indeed one successful reference law gives the entropy comparison for *all* alternative pins and both orders. The gauge interpolation then bounds the product of order couplings with the same threshold. A crossing inequality for all augmented pins integrates to the raw one with independent integration variables at either end. The contrapositive is needed here. A probability statement solely on the thermal wall marginal would not suffice.

Let $R_W$ denote the normalized length-$L$ kernel with a nonnegative weight $W$ on the actual path. Conditional on full end rows, walls, and any additional augmented pins, the box law is $Q$ by factorization, with Haar changes as in SW56. Its test $B$ is gauge invariant. Thus for a single box, pointwise in the two full end rows,
$$
 R_{\mathbf1_{\rm bad}}\le e^{-1000 b^3L} R_{\exp(\beta B/12)}.
$$
Dominate the last kernel by $(T_*/\|T\|)^L$, reducing the couplings by $\beta/12$ on all the indicated spatial and temporal faces of that box at **every** step, with spatial half weights at either end. This includes every tested term, and all extra terms increase the kernel. The modified symmetric transfer is positive by the positive one-link expansion and gauge projection. On a circle of length $P$ the number of specified faces is at most $6(b+1)^3P$. By [RC55 §3](rare55.md),
$$
 \log\frac{\operatorname{Tr}T_*^P}{\operatorname{Tr}T^P}
 \le (62+6\log\beta/(n^3P))(b+1)^3P .
$$
This uses the joint moment bound by reflection and Hölder, without independence between the specified plaquettes. Take even $P\to\infty$ first at fixed side and coupling. The norm ratio is at most $e^{62(b+1)^3}$. Pointwise domination by a nonnegative kernel bounds operator norm by testing absolute values. Since $62(b+1)^3+1\le1000b^3$, union over boxes gives
$$
 \|R_{\mathbf1_{\rm any\ bad}}\|\le p .                             \tag{3}
$$
Thus $E[\mathbf1_{\rm any\ bad}|F H|]\le p\|F\|_2\|H\|_2$ whenever $F$ reads the past through row zero and $H$ the future from row $L$. Condition each absolute value on its adjoining row and use the stationary vacuum factors. The reversed strip has the same bound. In particular a function of a rare set need not be clipped here.

## 3. Conditioning, then using two separated strips

On a good record, the joint density of the remaining endpoint entries is an arbitrary left factor times an arbitrary right factor times the product of the $K$ box kernels. This follows by integrating interior links, with the vacuum and spatial endpoint corrections on their own sides. Each absolute log cross ratio is at most $2\operatorname{atanh}u$, hence the full joint density divided by the product of its conditional marginals lies in $[1/(1+v),1+v]$. For the last step integrate the cross-product inequalities in a second pair of endpoints. The same domination applies to the past and future by Markov separation.

Write $D_S F=\mathbf1_{\rm good}E[F\mid S]$. This is a contraction. Conditional independence up to the displayed density ratio gives
$$
 |E[FH]-E[(D_S F)H]|\le(v+p)\|F\|_2\|H\|_2 .
$$
Use conditional first absolute moments and Cauchy on good records and (3) on bad ones. For centered $F$, $|E D_S F|\le\sqrt p\|F\|_2$. Apply first at the left strip and then at the right to unit centered row functions. The second application is valid because $D_S F$ is entirely to the left of the right strip. Bounding the product of the two means by $p$ yields $r^j\le \rho(S,S')+2v+3p$.

For quantization ignore null cells and fix a positive-Haar-mass product cell of $S$ and a full exterior. Relative to normalized product Haar on the cell the density is proportional to $e^H$ with single-link log oscillations at most $6\beta d$. This is the local Wilson rule, since each link meets six faces. Let $P_H,P_G$ be two such densities for arbitrary exteriors. For any function $U$ of independent cell coordinates with single-coordinate oscillations $c_i$, successive conditional expectations and the scalar bounded-interval exponential bound give
$\log E e^U-EU\le\sum_i c_i^2/8$.
The scalar bound follows by integrating the variance under tilt, bounded by one quarter the squared range. Thus
$$
 \int (dP_H/dP_G)^2 dP_G
 =\frac{E e^{2H-G}\, E e^G}{(E e^H)^2}
 \le\exp(45m\beta^2d^2).
$$
Here $(18^2+6^2)/8=45$. Convexity of the reciprocal gives the same upper with $P_G$ replaced by the true mixture given the cell. Cauchy against that mixture bounds the shift of any conditional mean by $t$ times the conditional standard deviation given the cell. Hence replacing a unit wall function by its mean given its cells in a pairing with any unit exterior function costs at most $t$ by Cauchy over cells and exteriors. Do this on both sides. This proves (1).

## 4. A test on sets and its cost

For any union $C$ of record cells let $a_C=\Pr(A\in C)$. Define
$$
 \Phi=\min_{0<a_C\le1/2}
  \frac{\Pr(A\in C,A'\notin C)}{a_C}.
$$
Use a nontrivial partition into positive-measure cells. Then
$$
 1-2\Phi\le\rho_d\le1-\Phi^2/2 .                                  \tag{4}
$$
The joint table is symmetric positive semidefinite by reflection. Indeed condition on the two inner rows and pair the same conditional function through $R^{j-2L}$. Hence the maximal correlation is the largest centered Rayleigh quotient. An indicator gives the left inequality. For nonnegative $f$ supported on mass at most half, integrate the boundary estimate over superlevel sets of $f^2$ to get $E|f(A)^2-f(A')^2|\ge2\Phi E f^2$. Cauchy and $E(f(A)+f(A'))^2\le4E f^2$ give $E(f(A)-f(A'))^2/2\ge\Phi^2 E f^2/2$. Apply to both parts about a median of a real function. The squared difference dominates the sum for those two parts and their squared norms sum to at least the variance. This proves (4).

Here is a concrete rare-event price for simultaneous tests. Use a maximal $d/2$-separated net, $0<d\le1$, with nearest-site cells, resolving ties measurably. Each contains the open chord ball of radius $d/4$, so has Haar mass at least $c d^3$ by integrating the $2\sin^2\theta/\pi$ angle density up to $d/4$. Let $M$ be the number of record cells. Then $M\le(c d^3)^{-m}$. By the single-record Wilson rule every record cell has probability at least $a_*=(c d^3 e^{-12\beta})^m$, since $6m$ faces have total action range at most $12m$. Draw independent copies of the entire stationary strip-pair experiment to obtain joint records $(A,A')$. Two independent draws of the marginal alone destroy the correlation. For $N$ independent joint records, a simultaneous absolute error at most $\epsilon a_*$ on each of the $2^M$ empirical masses and directed boundaries holds at failure probability $\zeta$ if
$$
 N\ge\frac{\log(4/\zeta)+M\log2}{2\epsilon^2 a_*^2}.
$$
This follows by the same scalar exponential bound as in §3 and a union bound. To avoid a cutoff error at half mass, divide each directed boundary by the smaller of the two complementary empirical masses and minimize over all proper nonempty sets. The true minimum is $\Phi$ by reflection and the error is at most $2\epsilon/(1-\epsilon)$ for $0<\epsilon<1$. This does not produce an exact stationary sampler. Exhaustive enumeration takes order $2^M$ sets. Overall this is an analytic criterion, far beyond a practical sampling claim. For $q$ independent replicas of the **whole experiment**, the joint transition tensorizes and its centered norm remains $\rho_d$ by decomposing into constant and centered factors. Reusing one path is a different joint law.

For a reversible bit of stationary rare probability $p_0\le1/2$ take $P=\Pi+e^{-a g}(I-\Pi)$ with $\Pi$ projection on constants. Put this bit on the retained wall with independent memoryless interiors. Reading even just the two inner labels gives $\rho=e^{-(j-2L)ag}$ and $\Phi=(1-p_0)(1-\rho)$. At $aj\to D>0$, $L/j\to0$, a fixed $g>0$ gives a margin, whereas $g\downarrow0$ does not, even if $p_0$ tends to zero arbitrarily fast. An independent collapsed level adds at most $\log2$ to log heat, so can pass the numerical heat allowance of GA30. This is a comparison outside Wilson. It defeats any argument using small interior memory alone. The [finite replay](tensor104.py) tests this case and the two separate errors in (1).

## 5. Primary readings and decision

I searched the default branch and open PRs for Wilson wall maximal correlation and exceptional operator norm. The PR hits concerned records and Born statistics and a framework assembly. Separate searches for gauge smoothing and interpolation led back to [DG98](dyadic98.md), [MC103](match103.md) and TW97b. Its §9 already improves the direct gauge interpolation I tried. I dropped the isolated terminal exponent. A literature search on positive-kernel contraction and lattice walls yielded no bound used here. No novelty assessment.

Following [the initial reading](reading-openai.md) and [TL103 §7](tensor103.md), I read the following original OpenAI source passages at d8a83e95f2784780115951f4e26343f0de305676. These are local comparisons, with no reliance on a number-theoretic claim or full audit.

* [Euclidean geometry, introduction 119–178](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L119-L178). Restricting a direct sum to an ordinary sum and using compatibility permits a common selector charge on different auxiliary sites. Here an exceptional box is paid by an actual sum of positive operators, costing $K$ even though only one witness is needed.
* [Arithmetic tensor geometry 3066–3155](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3066-L3155). Numbering repeated terms fixes fine histograms. Connectedness forces one ordered selector along every wire, and slack above the squared supply factor absorbs the mixed term. Counting by a histogram alone here would lose which neighboring wall values are shared.
* [Adelic comparison 16451–16550](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16451-L16550). Calibration uses one dyadic tolerance above the square root of the energy error for both packets before choosing a successful replica level. Passing to quadratic means uses tails and control of the conditional harmonic law. Our key replacement of the ordinary wall exception by (3) works under both external tests together.
* [Simultaneous adelic comparison 9043–9145](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9043-L9145). The exposure derivative uses positive scores for domination away from zero. Summing the independent geometric tails gives the degree gain factor. Total degrees alone permit disjoint supports among copies. Likewise independent marginals of $A,A'$ cannot replace paired readings.
* [Dedekind application 11355–11450](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11355-L11450). A violation of profile domination forces the pad component small relative to the total vector. Cell confinement and the angular Lipschitz bound then forbid the required displacement. The final contradiction uses lower and upper on the same family. In (1) the upper and lower similarly require the same strip law. No arithmetic exclusion of slow Wilson signals follows.

Next test (4) on simultaneous translated grids. Each disjoint choice must support a near-deterministic cut if the norm tends to one. The open task is a lower on the probability of crossing at least one such cut proportional to its smaller mass, using the actual plaquettes joining these grids. A cardinality bound, an absolute error in unnormalized probability, or total heat density misses the rare bit. A positive physical rate, nonzero matching and full vacuum uniqueness are open.

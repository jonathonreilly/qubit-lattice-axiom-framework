OpenAI gpt-6.3-astra | reasoning effort persistent (Codex persistent mode), as launched per row 2463 brief | not an audit

# How the two Diophantine problems gave way · FINISH 2463

**CITED, unrefereed.** [OpenAI Math at d8a83e95f](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676), `history.md` 5–15, `CONTENTS.md` 9455–9491, `overview.pdf` p. 5 (extracted `scratch/pdf-O/005.txt` 33–42), `lean/docs/385.md` 10–23. The headline covers two distinct arguments for Beal, one in the paper and one in the Lean sources. It also covers a paper proof of the Erdős–Mollin–Walsh (EMW) conjecture. The authors explicitly distinguish the Lean proof of Beal from the paper proof and exclude the other three papers’ main results from this formalization. The collection describes its varying verification levels in `README.md` 3–12. Its ten public discovery summaries and aggregate timings (24–46) give no discovery transcript for this family.

**CHECKED by this reader, source inventory only.** File numbers below are lines of the corresponding `preprints/…/build/main.tex` at the pin unless a different file is given. The older sources used here are available in the adjacent December 12 snapshot `0a7d702ba75db81ba09de7600adeefcd637588c1`. I matched their Git blob IDs to the December 14 tree. The inventory, exact paths, versions and matches are in `scratch/inventory.sh`, `scratch/versions.txt`, `scratch/source-objects.tsv` and `scratch/lean-hashes.tsv`. I used row 2456’s `reading.md` as background, especially lines 30–86, 204–224, 284–320 and 323–416.

| Code | Manuscript, named by the release directory date |
|---|---|
| B | Beal’s conjecture and primes of order three, Dec 14 |
| E | The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions, Dec 14 |
| S | Simultaneous adelic comparison and arithmetic tensor geometry, Dec 14 |
| A | Absolute spectral height inequalities on the projective line, Dec 14 |
| T | Arithmetic tensor geometry, Dec 11 |
| H | Adelic comparison for tensors and Hodge filtrations, Dec 11 |
| C | The abc conjecture, Dec 11 |
| R | The extended Riemann hypothesis for Dedekind zeta functions, Dec 11 |
| V | Vojta’s conjecture and strong Bombieri–Lang, Dec 11 |

**CITED** marks a report of an argument, including when I supply explanatory notation. **ARGUED** marks my inference about what did the work. **PROVED** is reserved for a written argument here. No paper or formalization gets a new verification status from this reading.

## Answer in brief

**ARGUED from the cited derivations below.** Both problems needed an inequality whose *losses fit an exclusion*, even after paying for the exceptional local configurations. For Beal, the December 11 abc bound already made a large part finite in principle. For EMW it even gave a better asymptotic exponent. Neither gave a workable last case. The following is a reconstruction of mathematical dependencies. I found no account of the order in which the ideas were discovered.

* **S** makes one comparison survive changes of tensor, scale and field. It turns the cost of adding a measurement into a quantity one can compose, price exactly on fresh data and sometimes collect on dependent data. H and R already contained substantial parts of this.
* **E** builds the data on which a value and one derivative can be collected for almost the full predicted price. A twelve-sheeted cover makes a repeated factor at the **center** pay for height and repeated factors at the **neighbors** prevent a derivative loss. Higher powers save on the search variable too. Factorization in quadratic orders and an exhaustive search finish the reported proof.
* **A** gives a field-independent bound on the sum of local gains for whole profiles of orders. It computes what changes when two readings share a column. A symmetric power amplifies the gain, but leaves a trace error just as large. Integer carry functions that vanish on the zero side of an explicit formula and a sequence of subspace and quotient operations dispose of that error and optimize the cross terms.
* **B** changes the problem twice. Two covers of the same triangle price different positions in a primitive sum. Prime valuations **exactly three** are where much of the loss sits. With at most one cube this yields a small search. With two cubes an old factorization rotates the product into another sum over the Eisenstein integers. The high exponent now controls **all three** new terms away from one ramified prime. A height inequality in the new coordinates brings the exponent into range.
* **Lean Beal** takes a different bargain. A single band with two layers, a matrix of conjugates, cyclic covers and more case-specific descents and certificates suffice. The import inventory and the exact target statements are at the end. This distinction matters for transferring a method. One need not reproduce A’s full theory to get a useful inequality.

**ARGUED.** For the comparison between weeks, start at [what changed](#what-changed-in-the-comparison). For what a physicist could take away, see [the separate transfer with proofs](transfer.md). “Spectral” in A is a way of pricing arithmetic measurements. Identifying it with a Hamiltonian spectral theorem would skip the problem.


## Beal, working back from the bottleneck

**CITED · B 104–185, 187–235, 336–350.** For \(x^i+y^j=z^k\) in positive integers with \(i,j,k\ge3\), Beal predicts a common prime factor. In a counterexample any prime dividing two terms would divide all three. So the problem is to exclude a *primitive* sum, with signed terms, pairwise coprime, nonzero. Division of the bases by a common divisor preserves the equation in the equal-exponent Fermat corollary. One has no such maneuver in general.

**CITED · B 187–235.** Fixed signature with \(1/i+1/j+1/k<1\) had a finiteness theorem via curves of genus greater than one and Faltings. Several individual signatures and families had actual exclusions. Even two cubes against exponent \(k\) had been treated through \(10^9\) by results culminating in Chen–Siksek. The paper mentions a recent claim by Jaswal, unused here. The new abc estimate at \(\varepsilon=1/42\) gives a uniform bound for the hyperbolic signatures. Indeed \(\operatorname{rad}(xyz)^{43/42}\le M^{1763/1764}\) for largest value \(M>1\). That leaves a tower of six twos over \(43\cdot10^{15}\). The Beal paper does not use that estimate. Three cubes have reciprocal sum one.

**ARGUED.** The obstacle that survives even the December 11 argument is the *size of the additive error in log height divided by the small excess in its coefficient*. Finiteness per signature, a vast uniform bound and a bounded search with no overlap between its range and that bound all leave a logical gap. Here the comparison has to be economical enough to cross that gap. There is also a genuine obstruction to relaxing the inputs too far.

**CITED · B 137–185, 3088–3166.** An integer is \(r\)-full if every positive prime order is at least \(r\). The example \(919^3-271^3=9\cdot438^3=2^3 3^5 73^3\) has a 3-full right side whose prime orders have gcd one. The paper puts this on \(Y^2=X^3-34992\) using \((73,595)\), establishes infinite order by tracking the 2-adic order under doubling, and uses recurrence in a compact product of real and local groups to keep the indicated orders in infinitely many examples. A theorem excluding all primitive 3-full sums, even keeping two actual cubes, would be false.

**CITED · B 138–163, 2736–2813, 2871–3011.** Instead put \(H=\log M\) and \(P(T)=\prod_{p\ge5,\ v_p(T)=3}p\). “Order three” here means exact valuation three. For a primitive 3-full sum of three rational integers the theorem gives, for *any* pair,
\[
 M<2^{65}P(T_iT_j)^{37500/5027},\qquad
 M<2^{42}P(T_1T_2T_3)^{17550000/4362877}.
\]
The decisive sharper clause is \(M<2^{57}\) when two terms are 4-full outside 3. This disposes of every signature with at most one exponent three once the short search is done. Two cubes will require changing the three terms to which one applies the method.

### How to buy that small a bound

**CITED · B 270–310, 711–759, 807–933, 935–1096.** Write \(A=B+C\), use \(-B/C\) on the projective line, and let \(\zeta\) be a primitive cube root of unity. Orders of \(B,C,A\) give proximity to \(0,\infty,1\) respectively. There are two ways to pull this back to the *same* six rational flags \(P_\omega=[1-\omega:\zeta-\zeta^2\omega]\), \(\omega^6=1\). The algebraic point \(P_U\) being tested is called a mark.

| Cover and leading mean height | Equations | What is visible for \(p>3\) |
|---|---|---|
| \(D,\ H/6\) | \(r^2=-B/C,\ U^3=(1+r)/(1-r)\) | All six points go to one triangle or the other when \(B\) or \(C\) vanishes locally. Contact is half the order. |
| \(X,\ H/12\) | \(t^4=-B/C,\ U^3=i(1+t)/(1-t)\) | For \(A\) vanishing, half go to the six simple flags \(t=\pm i\) with the full order. The rest approach \(U=0,\infty\) with ramification three. |

**CITED · B 811–849, 854–933, 935–1096.** Rationality of the mark would force \(U\in K=\mathbb Q(\zeta)\) and \(|U|=1\). On \(D\) take \(A\) smallest in absolute value, so \(r\) is real and nonzero. On \(X\), even over the Eisenstein integers, \(t\) would be purely imaginary while the automorphism over \(K\) negating \(i\) would invert \(t\) and fix \(t^4\). This forces \(t^4=1\). Both contradictions matter because nonrationality opens up the weight choices in A. The determinant-one Gram matrix with diagonal \(2/\sqrt3\) and off-diagonal \(1/\sqrt3\) gives two flag heights \(S_0=\tfrac12\log(2/\sqrt3)\) and \(S_1=S_0+\tfrac12\log3\). Average over *all* points of the fibre. Besides the leading term the height has \(\tfrac14\log3\), a real shape term determined by positive cubic roots, and finite corrections at 2 and 3. The estimate on \(X\) keeps opposite fourth roots paired.

**CITED · B 1097–1171, 1221–1309, 1311–1398.** For each mark, at a finite place \(v\mid p\) use one flag of height \(S\) and weight \(w\log p\) across frequencies \(z\). Read \(a(z)\) layers, with
\[
 dR=dz/z^2,\quad
 a_D=2\mathbf1_{[1,2)}+\mathbf1_{[2,5)},\quad
 a_X=2\mathbf1_{[1,4)},\quad
 R=\int a\,dR=13/10,\ 3/2\ \text{respectively}.
\]
At \(z=p^k u,\ 1\le u<p\), all \(k\) use one input column. A pivot \(m_{ki}\) is the minimum valuation of a nonzero layer output on the common kernel of the preceding readings. One can choose the interleaving across \(k\) without changing the weighted sum. A's inequality, in B's normalization, permits
\[
 g_v\le\frac{\int_1^p\sum_k p^{-k}\sum_{i<a(p^ku)}m_{ki}(u)\,dR(u)-Sw}{R},
 \qquad \sum_{p,v\mid p}n_v g_v\log p\le h(P_U)+\Phi .
\]
There is **one** flag charge. The same-side and reflected archimedean integrals and the finite scalar contacts combine, after the paper's upper bounds, to \(\Phi_D<-.256040,\ \Phi_X<-.31891\). The sign is important. The manuscript bounds logarithms and remainders explicitly. These and the rate decimals below are the authors' rational bounds.

**CITED · B 1399–1511, 1512–1597, 1599–1814.** Over \(A_{\rm inf}=W(\mathcal O_{\mathbb C_p^\flat})\), use \(\theta_k=\theta\varphi^k\), with kernel generated by \(\xi_k=\varphi^{-k}(p-[p])\). The Teichmüller lift using compatible roots is multiplicative. The first-order algebraic lift of \(s\) has expansion \([s]+\xi\partial s\bmod \xi^2\) at slot zero. The coefficient follows a product rule and need not be integral, even for integral \(s\). In flag coordinates \([\alpha+s\beta]\) read the value of \(Y_1+\widetilde s_k Y_2\), then on its kernel divide by \(\xi_k\) and read again. If \(v(s)\ge c,\ v(\partial s)\ge d,\ d\le c,\ x=wz\), the isolated one- and two-layer **totals** admit lower bounds
\[
 I_1(x)=\min(x/2,c-x/2),\qquad I_2(x)=\min(x,d,2c-x).
\]
At \(c=3/2,d=1/2,x=3/2\) the second bound drops below the first. This explains the one-layer tail on \(D\).

**CITED · B 1599–1814, 2132–2177, 2187–2213, 2224–2335, 2344–2445, 2446–2524, 2555–2617, 2629–2690.** Only 2 and 3 have overlapping slots. A low derivative valuation can hurt the first slot and at the same time force the rescaled second coordinate to vanish to higher order on its kernel. A Frobenius estimate carries some of that order to the next slot. At 2 with \(c=w=0,d=-1/2\), pairing can lift the isolated lower estimates \(-1/2,-3/4\) to zero. A particularly instructive three-slot case is B 2302–2319. Keep the *actual* \(\delta=v(\partial s)\ge1/2\), count the common lower reading \(L=\min(x,\delta)\) once in \(J_2+J_4-L\), and use
\[
 \min(1/4,\delta-1/2)+\min(1/4,(x-\delta)_+)\ \ge\ 1/4,\qquad x\ge3/4 .
\]
Separate infima could give zero. At 3 collision of flags also calls for a different coordinate, rescaling \(\epsilon U-1\) by \(\rho=\zeta-\zeta^2\) so the reduced cubic has derivative \(-1\).

**CITED · B 1815–1887, 1889–2045, 2072–2131, 2736–2813.** Choose rational weights near stationary values. Integrate each affine piece against \(dR\). Superadditivity of minima of linear functions lets the estimates at small orders and a bound on increments handle all orders. Per unit of order at \(p\ge5\), the rates are

| Position | Order 3 | Order at least 4 |
|---|---:|---:|
| \(D\), short flag | .09989 | .12199 |
| \(D\), long flag | .04202 | .05112 |
| \(X\), measured term | .10009 | .10729 |

**CITED · B 2736–2813, 2815–2869, 2871–3011.** Multiply by orders and \(\log p\), then use the product formula to turn them into log sizes. On \(D\) the 4-full sum of rates is \(.17311>1/6\). Order three incurs deductions \(.02210,\ .00910\) times \(3\log P\). On \(X\) even \(.10009>1/12\), but an order-three prime in either *other* term can cost \((\log p)/8\). For a general pair add both orientations on \(D\) or measure the remaining term on \(X\), switching at relative size .455. Combining inequalities for different pairs also bounds the total product of exceptional primes.

**CITED · B 2916–2938.** For the 4-full-outside-3 pair, switch at \(1/2\). If the remaining term is small, assign the better \(D\) rate to the largest term. The other is at least \(M/2\). Otherwise measure the remaining term on \(X\). The respective bounds are
\[
 H<\frac{.313-.0948+.05112\log2}{.17311-1/6}
 \quad\text{or}\quad
 H<\frac{.368+.224+.10009\log2}{.10009-1/12}.
\]
Both are below \(57\log2\).

**ARGUED.** The small denominator on \(D\) explains why calling a term “bounded” would throw away the solution. A change of even a tenth in its numerator would cost over fifteen units of log height. The two covers also avoid asking either test to be good for every shape of a triple. This is a precise place where local design and global optimization meet.

### Two different finishes

**CITED · B 336–399, 3012–3087 and the Beal folder's `verification/README.md` 3–38.** For at most one cube, list the positive values below \(2^{57}\) with some exponent at least four, including one. For each unordered pair test the sum and nonnegative difference against the larger list allowing cubes, with size, positivity and gcd checks. The authors report 23,299 and 546,773 values, 271,433,350 pairs, 167 sum hits and 258 difference hits, none primitive. The much larger 3-full search is for a stronger corollary. I did not run either search or treat a rerun as a proof.

**CITED · B 401–485, 2691–2734.** With two cubes, arrange \(x^3+y^3=z^k\) using signs. Gauss's rotation of the three factors gives
\[
 S=x+y,\quad \beta=\zeta x+\zeta^2 y,\quad
 S+\beta+\bar\beta=0,\qquad S\beta\bar\beta=z^k .
\]
Divide all three by \(\rho^j,\ j=\mathbf1_{3\mid S}\). The result is primitive in \(\mathbb Z[\zeta]\). Away from \(\rho\) every positive ideal order is a multiple of \(k\). At \(\rho\) the only possible positive order is \(2k v_3(z)-3\) in \(S/\rho\). For \(k\ge4\) this gives **three 4-full terms**. Now \(X\) on a largest one gives \((.10729-1/12)H<.4008+.49851\), hence \(H<37.54\) for the new maximum modulus. Every prime of the nonunit \(Q/3^j=\beta\bar\beta/3^j\) sees \(-x/y\) of multiplicative order three, so \(7^k\le Q/3^j\le M^2\) and \(k\le38\).

**CITED · B 486–532, 533–682, 685–710.** This is already inside the previously known two-cube range. The paper gives a shorter dependency chain. Reduce to \(4\) or an odd prime. It gives the Euler–Gauss descent at 3, cites Bruin's computer-assisted results at 4 and 5, and handles primes \(p\ge7\) by writing \(\beta=\rho^j\alpha^p\) in the Euclidean ring, absorbing units. The small trace \(T=-\operatorname{Tr}(\rho^j\alpha)\) divides \(S\), with \(|T|<804\). Its gcd with \(S/T\) could only involve \(p\), and \(p\mid S\) would force \(p^{p-1}\mid T\) by expansion modulo \(p^2\). Thus \(3^jT\) and \(S/T=t^p\) are both \(p\)-th powers. For \(p\ge11\), \(j=0,\ |T|=1,\ t\equiv1\bmod 6p,\ |t|<32\). Yet the binomial congruence for \(t^p\) modulo \(pN(\alpha)^2\) excludes one. Small congruences handle the remaining possibilities at seven. Equal exponents give Fermat after division by the gcd of the bases.

**ARGUED.** The factor rotation is old. What makes it decisive here is a bound proved over precisely the ring in which the *product* becomes a second *sum*. It recovers the information that the infinite family defeats. Neither a stronger search over two cubes alone nor the tower-height abc specialization supplies this argument.

**CITED · B 3167–3276, 3278–3447, 3448–3555, 3557–3683.** The paper also applies the \(D\) rates to \(1=x^n-(x-1)N_n(x)\) for repunits. Exceptional factors are controlled through \(x-1\) and the higher-order increment .146745 paired with .04202 exceeds \(1/6\). Small lengths receive separate treatment including a forced cube and a factor \(x^6+1\). Earlier perfect-power results finish the classification. In the signed rational Catalan application a common denominator that preserves both powers reduces the exponents above two to Beal. Square cases still require other results and descents, including the curves \(y^2=x^3\pm1\). These are consequences with extra inputs.
## What changed in the comparison

### The December 11 starting point

**CITED · T 107–123, 195–334.** Group tensor legs at the same point of an auxiliary Euclidean plane. Maps may mix those legs, separately at each point. Values add on tensor products. The value of a label shared by \(q\) alternatives on \(S\) is mean width \(W(S)\) times \(\log q\), with width normalized to distance on a pair. T uses bits in its planar example. A shared diagonal on an equilateral triangle and a sum of three wires can agree on every bipartition rank while their values separate without bound. T's two-error theorem already tolerates a Frobenius-small error plus an arbitrarily large highly dyadically divisible error under a denominator condition.

**CITED · H 151–208, 305–503, 1840–1907, 16335–16422, R 2244–2478, C 116–155, 3592–3717, 3838–3880.** The division of labor in that release matters.

* H, Theorem A.1, fixes a totally imaginary field \(K\), gives one homogeneous geometric functional \(H_K\), and for every \(\lambda>0\) distributions of local functionals over completions. The product inequality in expectation and pointwise domination by \(H_K+\lambda\log F_v\) are already there. So are the example \(\operatorname{diag}(1,p^m)\), mean width, the direct-sum rule with the extra \(\lambda/2\) at infinity, and even using a common sample rescaled across dyadic replica counts.
* R §4.3 already has a single geometric \(H\) over \(\overline{\mathbb Q}\). Its height inequality uses local **suprema**. A witness may depend on the tensor. R 2665–2785 explicitly warns that an increment alone misses the unused copying allowance and the loss under reduction.
* C already has simultaneous motion of the legs by an exterior algebra argument, and a place-by-place choice of what to subtract if the removed part loses a strict amount of geometric value per copy. C's direct long-list argument controls the number of exceptional height intervals. Its tower threshold uses a further one-triple argument from the effective Vojta work. A count of intervals by itself would not locate the last exception.

### What “simultaneous” adds

**CITED · S 123–239, 246–265, 279–341, 698–817.** For \(W(S)=\tfrac12\int h_S(n)\,d\theta\), \(h_S(n)=\max_{x\in S}n\cdot x\), disjoint blocks at every point combine by \(W\log\sum e^{a_i/W}\) (max at zero). A wire moving a \(q\)-valued leg costs at most distance times \(\log q\). Exhaust \(\overline{\mathbb Q}\) by totally imaginary fields. Use this Lipschitz bound to reduce to countably many test placements, bound evaluations by entries and width, and extract a common subsequence for the geometric functional **and the laws** of the restricted finite-place functionals. Restrictions agree by closed conditions, place marginals are local-degree weights, and domination survives on the whole support. First keep finitely many primes, then use nonnegative losses. At each prime one draw of a place and \(P_1\) now works for all tensors and all scales via
\[
 P_\lambda(T;\mathbf x)=\lambda P_1(T;\mathbf x/\lambda),\quad
 L_T=H(T)-P_\lambda(T)\ge0,\quad \sum_p\mathbb E L_T\le\lambda h_\infty(T)
\]
for nonzero integral tensors. Here \(h_\infty\) averages \(\log\) Frobenius norm over embeddings. There can be many samples at one place. The summed bound is in expectation.

**CITED · S 314–341, 819–1043.** For a record \(T\mapsto T'\), \(c_P=P(T')-P(T)\). On one draw, \(c_P-c_H=L_T-L_{T'}\). Consequently \(\sum_p\mathbb E|c_P-c_H|\le\lambda(h_\infty(T)+h_\infty(T'))\). Recording a function preserves norms if assignments are already distinguished. Joint convexity in positions makes the perspective \(P_\lambda\) convex, hence the nonnegative loss concave, nondecreasing and with \(L_T/\lambda\) nonincreasing. Monotone convergence gives \(\sum_p\mathbb E\lim_{\lambda\downarrow0}L_T/\lambda\le h_\infty(T)\) for each \(T\). With matrix Smith factors \(d_j\) the local value at unit distance is \(\log\sum_j|d_j|_p^\lambda\), and this derivative loss is \((\log p)\sum_j v_p(d_j)/\operatorname{rank} T\).

**ARGUED.** The order of the quantifiers is the improvement. Two suprema do not evaluate a difference at one functional. Conversely, for a single calculation inside a fixed field a great deal was already available. S uses H as input and discards some of H's extra archimedean structure. The proof does not postulate a probability law for a physical system.

**CITED · S 1045–1220, 1222–1413, 1416–1660, 1662–1688.** S extends the functionals to formal parameters with weighted Gauss valuations. For degree \(D\) in \(d\) variables at weights \(t\), the value differs from
\[
 \frac1n\max_e\{\Pi([U^e]T^{\otimes n})-t\cdot e\}
\]
by at most \(W(S)\log\binom{nD+d}{d}/n\). Generic evaluation and interpolation over the infinite residue field give the two directions. This permits *Newton cuts*, linear inequalities in normalized exponents. For one coefficient of nearly maximal geometric value \(C\), at each deformation place expand through a different presentation \(S(X,d)=T(X)\). Leave a prefix of additional variables formal in state \(i\), assign extra weights \(w_i\), and let its value be \(C_i\). Remove groups with \(C_i+w_i\cdot e/n\le C-\delta\). Prefix groups nest or are disjoint, so maximal discarded groups can be counted once without breaking cancellations. Reverse inequalities and Cauchy or Gauss norm bounds control survivors. Combine local corrections using Chinese remaindering and a lattice approximation, spreading denominators over a fixed auxiliary set so each prime costs less than the strict drop. For the common corrected tensor the expected loss outside the deformation set is bounded by the weighted sum of \(\lambda M+\sum_i m_i(C_i-C)\) there, with nonnegative masses, compatible radii and log norm bound \(M\) as in S 1321–1364.

**ARGUED.** The new point in that last step is simultaneous control of *groups* of coefficients under different specializations with a single surviving comparison. The number of variables and the repertoire of cuts are fixed while taking powers. Letting either grow freely would invalidate the argument for negligible overhead.
### How S makes a conditional cost composable

**CITED · S 1689–1776, 1826–1903, 1916–1967, 1998–2090, 2121–2202, 2215–2380, 2382–2516.** A *tap* appends a basis vector for a function of a finite assignment. Make copies far behind a sector \(I\) and subtract the value for the same variables recorded at the origin with the same distant copies. Conversion tensors bound this difference independently of the distance. Convexity gives a finite limit. Directions outside \(I\) disappear, copying downward is free, and copying a value of type \(I\) from \(A\) to \(B\) costs at most
\[
 [W_I(A\cup B)-W_I(A)]\,\mathrm{Ent}(f),\qquad W_I(A)=\tfrac12\int_I h_A(n)\,d\theta.
\]
The entropy is for independent **uniform assignments**, even in the presence of body factors. In high powers choose a type nearly maximizing the value *after* adding taps. At the common distant copy an entropy deficit costs distance times deficit, whereas changing the body costs a bounded amount per copy. This forces near-uniformity. Taps separating the assignments preserve Frobenius norms and the reference subtraction cancels from the height comparison.

**CITED · S 2517–2583, 2620–2750, 2756–2852, 2854–2981, 2999–3178, 3186–3278, 3315–3469.** A probe \(F\) has an input in a finite abelian group and auxiliary variables. Its shifts, negation and shear must have simultaneous integral implementations. Subtract the value at input zero with all auxiliaries retained. The resulting increment is nonnegative. A reading is *supplied* if it costs zero **in every extension**. To remove a supplied intermediate step, reverse the two attachments. Their increments are nonnegative and their sum is independent of order. The conclusion must concern an original value. With length \(\ell(F)\) measured on a freely varying input, the directed defect
\[
 D(G\mid F)=\ell(F\vee G)-\ell(F)
\]
is the maximum extra cost of \(G\) in any context supplying \(F\) on the same argument. Mix in the port of an independent \(F\). Convex translation shows mixing cannot lower the increment. A triangular change of variables and shear evaluate the mixed cost as that defect. Testing on \(F\) itself attains it. The join reads both, the meet reads \(F(y),G(x-y)\) with witness \(y\). Length is a modular valuation on this lattice. Pullback along a homomorphism contracts defects. If it preserves a whole endpoint increment it preserves all intermediate ones, and the witness transfer gives surjectivity onto the interval.

**CITED · S 3478–3590, 3592–3742, 3750–3822, 3824–3931, 4057–4171.** Length and defect add exactly when the input sector is partitioned, even with auxiliary sectors crossing the partition. Translate a second copy far along a direction with opposite signs on the two pieces, bound two successive increments below on their respective pieces, then use equality between bounding taps. One can also realize a prescribed probe on each piece with auxiliary summands and a high tap on the residual. Limits retain differences before taking limits of diverging values. For growing lists, a vanishing error per item is insufficient.

**CITED · S 4292–4361, 4368–4447, 4474–4504, 4572–4598, 4687–4704, 4790–4928.** A fragment on a smaller sector agrees for bounded readings there. It can be statistically independent of the original label. Agreement is relative to the enlarged context. For a biadditive gate, place the output sector strictly between the two input sectors in \(n'=n/(n\cdot e)\). Barycentric shares propagate heights. A minimum product of shares along paths controls precision. A second useful quantity is the *deficit* of a list, the sum of fresh capacities less the joint increment. If a reading on the second input supplies the output reading and a fresh replacement gives output deficit \(\delta\), then \(d_{\rm out}\le d_{\rm in}+\delta\) under the independence conditions of S 4839–4859. Attach a reading of the difference of actual and replacement inputs. Biadditivity lets the output be exchanged in the presence of that reading. Compare the two orders and cancel the two capacities. Conditioning on other old readings handles correlated old inputs. Fresh first inputs are still required for iteration.

**CITED · S 4930–5005, 5014–5073, 5100–5220.** To obtain one small integral representative working in all finite quotients, lift a fragment centered modulo a larger auxiliary integer. A steeply sloped tap handles this nonlinear step across the cut. A carry in a coordinate has probability at most \(e^{-L}\), costs at most \(2Le^{-L}\) in entropy, and must be recorded. For ring rank \(d\), total sector mass \(\omega(I)\), floor \(a\), required height \(h\) and minimum path factor \(\sigma>0\), the resulting cost is at most \(4\omega(I)d(h-a)\sum_g L_g e^{-L_g}/\sigma\). The same estimate holds in every extension. Reversing the order with the original readings bounds the perturbation of their joint increment by that amount.

**ARGUED.** This is a strong and also limited form of robustness. The proof pays for the possibility of future use, including the change of order with any original reading. There is no uniform long-chain bound without controlling both the path factors and the accumulated costs.
### From old pressure estimates to exact windows

**CITED · R 3053–3077, 3191–3275, 3501–3544, 3607–3669, 3909–3952, 3977–4059, 4089–4134, 4313–4407, 4524–4565, 4648–4700, 5071–5116, 5440–5499, 5501–5566.** Several very modern-looking ingredients are already in R. They include subtraction of the zero-input contribution, rules certified to persist in extensions, reversing attachments, comparison to independent variables, the Bose law, a maximum over bases for linear models, piecewise linear masks, infimal convolution for products, recovery on one prime-field band, and a compactness argument from abstract spectral constraints to finite certificates. For example the old mask theorem gives an upper bound by \(\int(f-g)_+\,d\nu\) after subtracting the dummy pressure, with \(f(0)<g(0)\). Its linear Bose formula at finite places assumes reduction preserves the bases.

**CITED · S 5232–5340, 5341–5439, 5468–5556, 5558–5639, 5725–5765, 5767–5831, 5833–5961, 5968–6032.** S sends powers of a lift of a ring element. For a multiplier of valuation \(s>0\), precision \(N\) and distance \(d\), a diagonal gives \(-d\log(1-e^{-s/d})\). Put the coefficient index of a perturbation of the lift back at the input to restore shear. The cost at zero is the same function at \(s+N\). Vandermonde inversion supplies the matching bound as precision and the number of residues grow. This determines the sum over all directions. Monotonicity under displacements ordered on a sector, angular additivity and a Mellin transform determine its distribution. For nonintegral \(\alpha>1\) the angular kernel \(\cos_+^\alpha\) has no missing Fourier mode by \((\alpha+j+2)c_{j+2}=(\alpha-j)c_j\). No rotational symmetry of the individual tensor functional is assumed. The projection tail \(1/(e^s-1)\) is the logarithmic derivative with sign reversed of a geometric series.

**CITED · S 6090–6202, 6221–6319, 6330–6417, 6454–6588, 6629–6679, 7186–7300.** In vertical coordinates the query reads \(a\vee(h-s/r)\) at floor \(a\). To combine two queries, bound each thin layer by a steeper line with the same superlevel interval. Upper bounds for join and meet sum exactly to the two known individual capacities, forcing equality in each. The resulting functions are still monotone in \(1/r\). For a Lipschitz target subtract \(k/r\) to obtain monotonicity, **lower the floor first** so clipping loses nothing, invert multiplication's pull on an interval with unchanged length, then restore the floor. No inverse in the ring is required. Metric completion and splicing allow bounded measurable profiles.

**CITED · S 7194–7300.** First take the precision limit, then shrink the old radius to \(r/b\) with \(b\lambda_b\) bounded. For a window \(f\) equal to its floor outside a compact positive radial range, and \(d\omega=(n\cdot e)d\theta/2\), the exact rules become
\[
 |F|_a=\int(f-a)\,d\omega\,dr/r,\qquad
 D(G\mid F)=\int(g-f)_+\,d\omega\,dr/r.
\]
Joins and meets of windows are maxima and minima. A scalar of rescaled valuation \(k=\lim_b b\,\mathrm{val}(c_b)\) changes \(f\) to \(a\vee(f-k/r)\). These are capacity and worst conditional increment. The increment on a dependent input can be smaller.

**CITED · S 6691–6882, 6884–6982, 6995–7159, 7302–7367, 7440–7522, 7544–7628, 7638–7701.** With \(\xi=rn/(n\cdot e)\), put \(E_f(\xi)=rf(\xi)\), \(E_f(0)=0\). To supply \(g\) on a product it suffices that \(E_g(\sum \xi_i)\le\sum E_{f_i}(\xi_i)\) for **every** splitting. For powers distribute multiplicities and add the multinomial coefficient valuation on the right. The decomposition proof uses one witness per momentum cell. Nonmatching total momenta can be separated by a displacement. At a matching sum the inequality itself is needed. All mixed terms of a \(p\)-power have the divisibility that yields a Frobenius rule. For \(q\) a positive power of \(p\), one representative per \(q^\mathbb Z\) orbit suffices to read a residue label. For \(b\lambda_b=\kappa>0\) and \(r(f-a)\le\kappa\log p\), descent modulo \(pR\) and restriction to \(\mathbb F_q\) give the *periodic maximum* \(f^\circ(\xi)=\max_j f(q^j\xi)\) integrated over **one** logarithmic period. An implication between two dilated bands becomes equality because they are comparable and both attain the same capacity. Two identical periods do not give two independent copies.

**ARGUED.** The gain over R is an exact calculus of conditional costs, with a stated domain of saturation and a rule for repeated frequencies. Calling the auxiliary variables “momentum”, “temperature” or “energy” does not turn them into spacetime, Gibbs temperature or a Hamiltonian.

### Realizing a reading and proving it actually sees something

**CITED · S 7702–7832, 7883–7969, 7977–8080, 8098–8128, 8130–8266.** A finite polynomial tensor can realize the same tent
\[
 f(r)=\max\{a,\min(T-A/r,-T+B/r)\},\qquad -T<a<T
\]
at several chosen primes. Use two formal Gauss costs \(A/b,B/b\). Send powers through degree \(<b^2\) of \(u(x+dcw)\) to \(T\), with \(c\) a unit at the assignments and the tuple for the seed \(w\) tapped at \(-T\). At each chosen prime take \(m_p\) a power of \(p\) in \([b^2,pb^2]\) and the \((m_p-1)\)-st roots of unity with one duplicate. Multiply the coordinates to form the numerical seed. Conditional defect gives the upper bound. For the reverse inequality raise the old data high enough to undo the shift, evaluate the remaining cost there and use convexity and the constant tail. Truncation and the binary entropy of a duplicate vanish. Subtract the seed contribution *before* passage to the limit. The sensitivity formula on a fixed active band \([s,qs)\) has linear terms \(\omega(-\alpha/s-\gamma/(qs)-\Delta\log q)\) for changes in the two scores and the floor, with a controlled second-order remainder. Varying a separate weight needs the earlier tap. An inequality that is harmless at order one could overwhelm this derivative.

**CITED · S 8267–8343, 8345–8436, 8454–8476, R 4089–4134.** For linear forms append the coordinate rows with their initial heights \(h_j\). The bound integrates
\[
 \max_{\text{row bases }B}\left(\sum_{i\in B}t_i-\frac{k(\det C_B)}r\right)-\sum_j h_j .
\]
The proof uses Cramer's rule with denominators cleared, raising one row at a time. In the fresh fixed residue-label model on a single sector within one period, completion back to high coordinate readings gives equality under the stated hypotheses. Compare R's good-reduction condition. With rows \(x+y,\ x+(1+p)y\) at 2 and 1, coordinate floor zero and normalized cost \(k(p)=1\), the maximum is \(\max(2,3-1/r)\). Invertibility over the fraction field does not buy a second unit of height at every frequency.

**CITED · S 8478–8577.** For the indicated bounded families with log Frobenius cost \(O(b^2)\), use a common law and scale \(b^{-4}\). The expected absolute errors are summable. On a full-measure set the ordinary errors go to zero and \(b\lambda_b\to0\) erases fixed nonzero determinant costs. Identifying the limit on every free ultrafilter gives an ordinary geometric limit. A single ultrafilter alone would not suffice.

**CITED · S 8618–8717, 8757–8854, 8943–9029, 9032–9105, 9110–9132, 9216–9308, 9332–9481, 9483–9631, 9633–9708, 9710–9797.** The hard direction for a product is a **lower** bound. For fresh independent full-ring inputs at zero floor in sectors \(I_i\), suppose the output covers the weighted interval sum \(\sum m_i I_i\) in the \(n'\) coordinate. On \(A<r<B\) at height \(T\) the lower bound for the monomial is
\[
 \frac{T\log(B/A)}{\sum_i m_i/\omega_i}.
\]
More generally, for increasing shares \(R_i(r)\) summing to \(r\) it is \(\int rT(r)\,dr/(\sum_i R_i^2/(\omega_i R_i'))\) under S's coverage hypotheses. The exponents \(a_i\) disappear. Here is how the paper gets that effect.

1. Add convex piecewise linear prices with matched hinges at \(v_l\) and \(R_i(v_l)/a_i\). The modified conditional increment is convex and bounded above on a ray, hence nonincreasing. Large slope jumps isolate the cheap queries. Only barycentres close to the prescribed sectors can be relevant.
2. In many copies project to blocks of fixed total degrees \(d_{ij}\). There are polynomially many types. Differentiability of the price pins down the limiting totals per copy, the exposures \(A_{ij}\) from integrating \(b\,d\mu_b/r\) over active cells. Totals alone allow different copies to carry all the degree in different inputs.
3. S's Lemma L3 converts a degree price to a *mean*. If symmetries satisfy \(\Pi(LUT)=\Pi(LT)\) for every \(L\) and their separate leg spans give matrix units with loss \(E_j\), then \(\Pi(LT)-\Pi(T)\ge\sum_j(\Pi(\det L_j)/\dim_j-E_j)\). Nearly minimize squared log singular values under determinant and price constraints. Comparing \(M,MU\) and their midpoint bounds the conjugated symmetries. The matrix units then control the extreme spread. Mixing the copies of each input simultaneously on all lines and interpolating gives the spans. A sparse overlap table with at most \(2n\) nonzeros and digit interpolation at spacing set by \(p^{1/b}\) keep per-copy losses \(O_p((1+\log b)/b)\).
4. The mean is over independent uniform weak compositions. At one copy these give geometric degrees \(G_i\) of means \(A_{ij}\), in the limit. The expectation of \(\min_i\lfloor G_i/a_i\rfloor\) is \(1/(\prod_i(1+1/A_{ij})^{a_i}-1)\). Combined with the \(1/a_i\) in the share, this gives the harmonic expression. The copy limit precedes the large rear distance, precision, scale and mesh limits.

**CITED · S 9799–9901, 9903–10082, 10084–10144, 10145–10287, 10289–10433, 10435–10487.** For a fixed finite polynomial on fresh full-ring inputs in a common sector, with least rescaled nonconstant coefficient valuation \(\beta\), the result is exact, \(\int (F-\beta/r)_+d\omega\,dr/r\) at zero floor. Separate a unique weighted leading monomial among terms of least valuation by interpolation of unit scalings with small error taps. Higher-valuation terms are free along a short initial segment above the free part. Convexity extends saturation along the rest. The list assertion needs disjoint leading supports and a common weighted degree as specified there. For \(X^q-X\) the difference between full-ring and Teichmüller inputs can be the entire capacity. Even for a product of fresh finite-field inputs the lower bound can lose a logarithmic spread \(\sigma\) of shares, replacing \(\log q\) by \((\log q-\sigma)_+\) in the harmonic expression. The argument introduces independent lift differences and pays for excess over a period. One trades a linear gain against a quadratic loss near the endpoint.

### Extra layers

**CITED · S 10488–10744, 10746–10912, 10917–11153, 11155–11232.** Over an unramified integer ring modulo \(p^L\) with residue size \(q\), let \(v=\kappa\log p\), \(L>k+E/v\). On a band \(D\) of ratio at most \(q\) with \(D_+(t-a)\le E\), the order \(j\le k\) reading has capacity
\(j(t-a)\omega\log(D_+/D_-)\). When the cost in radial units is at most \(v\) it reads \(j\) digits. For a product rule, require the surviving inputs to cover the output height **after every deletion** \(S\) of total order \(\sum_{i\in S}j_i<j\). Their contributions use minimum path shares \(b_i\) and heights \(t_i-a\), with the required interval coverage. Larger deletions are killed by the order. A residue relation \(\bar y=\bar x^{p^d}\) supplies a reading on the dilated band for \(x\) at \(r/p^d\) with height \(a+\min(t-a,\min(j,p^d)v/r)\). The construction uses weighted Witt ghost polynomials and a high ghost modulo \(p^L\). After adjoining compatible roots of \(p\), the difference \(X\) between \(p\) and a Teichmüller lift of those roots lies in the specialization kernel. Read the embedded input modulo \(X^j\) by allowing subtraction of \(X^j y\) with a witness. Multiplying the corrected inputs explains the deletion rule.

**CITED · S 11233–11301, 11303–11437, 11438–11592, 11594–11728, 11730–11795, 11797–11972, 11974–12081, C 724–851.** This differs from C's truncation of a polynomial in increments by weighted degree. In S a complementary multiplier
\[
 Y_j=\sum_{i=0}^{L-j}\binom{j+i-1}{i}p^{L-j-i}P^i
\]
makes \(X^jY_j\) divisible by a high enough power of \(P\) to be free. On a small band in height, \(P\) is invisible and \(X^j,Y_j\) act like \(p^j,p^{L-j}\). Recovering the digits on a fundamental domain proves complementary capacity lower bounds there. Convexity extends the two bounds, whose sum uses up the entire capacity. Thus the witness reading is exactly pullback by \(Y_j\). Two more saturation arguments identify order one with the ordinary reading via the ghost. A formal multiplier needs its \(p^m\)-th root introduced before taking the limit. Ordered heights \(t_1\ge\cdots\ge t_k\) on a common set with at most one representative per orbit cost the integral of \(\sum_i(t_i-a)\). For a binary product with costs \(c_1\le c_2\) per unit of output height and caps \(M_i\), the mixed rule pairs order \(s\) on one side with \(j+1-s\) on the other. The best price under this rule for height \(h\le M_1+M_2\) is \(j[c_1\min(h,M_1)+c_2(h-M_1)_+]\). Varying the split by order buys nothing here. Two ordinary sensors can also supply order two if either survives alone. Actual conditional cost can be lower if the context has prior information.

**ARGUED.** Three apparently different uses of equality have one logic. A translation, a pullback or an extra recording is first shown to be one-sided. A larger operation has an exactly known cost. When the pieces exhaust it, intermediate inequalities are forced to be equalities. This explains why explicit *lower* bounds, saturation on the correct alphabet and the domain of the joint calculation matter as much as formal product rules.

## EMW and the missing middle of the Beal argument

**CITED · E 221–315, 326–422.** A powerful integer has no prime occurring just once, including 1 by convention. Consecutive *pairs* cannot be excluded. Pell gives infinitely many and every fixed positive difference occurs infinitely often even with coprimality. The authors cite a Lean check of the triple problem up to \(10^{14}\) by Mian and Siddique. Write \(P(m)=\prod_{p\parallel m}p\) in this section. The old radical argument applies abc to \(D^2+(N^2-D^2)=N^2\) for the reduced fraction \(N/D=n/d\). With \(g=(n,d)\), \(P(N(N^2-D^2))\mid g\) for a powerful progression. The bound \(\operatorname{rad}(m)^2\le mP(m)\) then gives \(d\gg_\varepsilon n^{1/2-\varepsilon}\). The exponent is attractive given constructions at square-root scale. The effective constant from C defeats the desired exclusion for \(d=1,2\). E gets a **weaker exponent with a small constant** and, more importantly, additional savings in the variables of a feasible enumeration. It treats equal gaps. It does not claim the predicted growth of the span of three arbitrary consecutive members of the increasing sequence of powerful numbers.

### Which multiplicities pay

**CITED · E 424–506, 510–540, 634–657, 675–719, 743–806, 880–954, 1030–1132.** The cover
\[
 z^6-z^{-6}=2ix,\qquad z^6=ix+\eta,\quad\eta^2=1-x^2,\qquad x=N/D
\]
has twelve distinct flags at the center and ramification two at the neighbors. With \(D=1\) the height of \(z\) is \(\log(n+\sqrt{n^2-1})/12\). Their product of distances to the flags is \(2in z^6\), giving the full central order at one flag when \(p>3\). For a neighboring order \(r>0\) and \(p>3\), write \(\eta^2=p^r c\), \(c\) a unit. Comparing the algebraic lift to the integral multiplicative lift gives \(2\eta\,\partial\eta=rp^{r-1}c+p^r u\) with \(u\) integral. Thus \(v_p(\partial\eta)\ge r/2-1\), exactly \(-1/2\) at \(r=1\). A powerful neighbor avoids this denominator. The center produces positive gain. The neighbors can remove a loss without producing positive gain.

**CITED · E 1134–1172, 1193–1305, 1306–1416, 1418–1430, 1517–1557, 1580–1653.** E's own first-order height inequality applies over a flag field \(F\) of degree \(f\) in a totally imaginary Galois \(E/\mathbb Q\) of degree \(e=fk\). Write \(I=[a,b]\), \(B_0=\log(b/a), R=1/a-1/b\). For integral row \(\lambda=r(\alpha_v+s\beta_v)\), require conjugate rank two, bases over \(\mathcal O_F\), \(\nu_v(s)\ge c_v\ge0,\ \nu_v(\partial s)\ge d_v\le c_v\) with the derivative bound for every embedding at \(v\), including at inactive places. Here \(\nu_v(p)=\log p\). Half the total nonnegative weight less the largest weight on a single flag must exceed \(R/f\). Put \(\delta_v=\nu_v(r)\). On the graph \(x=T_\lambda y\) of the \(k\) conjugate rows the metric is \(\Xi=1+e^{-4B_0/[E:\mathbb Q]}T_\lambda^*T_\lambda\), using the exponential here. Set \(j_\lambda=\tfrac12\operatorname{avg}\log\det\Xi,\ S_v=\tfrac12 j_\lambda+\operatorname{avg}\log\|\alpha_v\Xi^{-1/2}\|\). These are volume and shape from projecting the two flag forms off the difference forms \(x-T_\lambda y\). Then
\[
 \sum_v n_v(\Psi_v+2R\delta_v-fw_vS_v)
 \le R(j_\lambda+2B_0/f+4B_0/e+2D_F+4\Theta),
\qquad
 \Psi_v=\int_I\big[\min(2w_v,2c_v/u,w_v+d_v/u)-w_v\big]\,du/u .
\]
Here the sum is finite-place, \(D_F\) log root discriminant, \(\Theta\ge\psi(b/a)-\tfrac12\log(2\pi\exp(1))\) from the second-moment cost below. With \(c'=c_v/u,\ d'=d_v/u,\ w=w_v\), buy extra value depth \(\eta'=\min((w-c')_+,c'-d')\) on the weaker row. It improves both \(\min(w,c'+\eta')\) and \(\min(w,c',d'+\eta')\). Subtract the purchase and the baseline \(w\). This gives the integrand. If \(w=0,\ d_v<0\), one still pays \(R|d_v|\).

### A separate product formula inside E

**CITED · E 1929–1946, 2086–2196, 2366–2491, 2546–2568, 2649–2667, 2788–2846, 2886–2924, 3003–3041, 3309–3365, 3440–3536.** E uses S's calculus. E 3513–3532 gives a useful test of its limits. Two fresh field variables in sectors translated by \(\pm1\) from the interval \([-1/8,1/8]\) are separately transparent on that interval. Raising the mask of their pair costs zero. The product has strictly positive cost there by S's harmonic bound with penalty \(\log(5/3)\). A joint mask is weaker than literal knowledge at one point for nonlinear operations.

**CITED · E 3538–3595, 3597–3734, 3763–3823, 4218–4367, 5146–5167, 5201–5249, 5290–5355, 5365–5491.** Write \(C(T)\) for one common scale-zero value, \(W_v(T)\) at scale \(\kappa>0\). For tests with taps and constant-top rectangular windows, any finite set containing all denominator places satisfies
\[
 \sum_{v\ {\rm in\ set}}n_v(C(T)-\mathbb E_v W_v(T))
 \le\sum_{v\mid\infty}n_v(C(T'_v)-C(T)+F_v).
\]
Allowed sector endpoints for the common result are countable dense. In contrast to the Borel law in S, the positive-scale mean on systems here need only be finitely additive. Choose an increasingly fine net including growing sensors before choosing the very small parameter at scale zero. At positive scale restrict to sets of probability tending to one with small losses for tap contexts. Extend the limiting expectations by Hahn–Banach. Integral tests have \(W_v\le C\), taps alone equality. Convexity and a bounded cost of clearing denominators give \(W_v(\xi+\xi')\le W_v(\xi)+C(\xi')\) for the positions and tops. Exact taps across a sector use reduction by a growing modulus. A bounded representative in the smaller sector through prescribed height, with S's carry estimate, lets one fixed modulus \(m\) approximate this at cost \(O(m^{-1/2}\log m)\) for fixed data uniformly over the systems. This step licenses taking the means.

**CITED · E 3665–3688, 3737–3761, 3837–3910, 3936–4016, 4024–4109, 4111–4216, 4865–4920, 5050–5096.** Add a second independent noise to S's tent, recorded at the desired top. Below that lid it can be removed. Above, it realizes the entire excess capacity by decoupling and saturation of a larger query. Subtract the *same nominal* baseline and excess at every place. Steepening the sides gives a rectangle plus explicit changes at its two edges and its lid. In recalibration mode, a uniform \(|x|_v\le\exp V_v\) changes the top by \(\kappa V_v/r\) on \([l,u]\) and costs \(\kappa\omega(I)\log(5)/l\), where \(I\) here denotes the whole angular sector. Denominator terms cancel by the scalar product formula. As \(l\) grows, a sufficiently small form can lower the top substantially for vanishing cost.

**CITED · E 4369–4510, 4512–4565, 4591–4694, 4696–4827, 4830–4863, 4922–5010, 5012–5048, 5097–5145.** In marker mode on an entire sector, integral input \(x\), leave the top fixed and pay
\[
 \kappa\omega(I)(1/l-1/u)
 \left(\tfrac12\log(1+\mathbb E|x|_v^2)+\psi(u/l)\right),\qquad
 \psi(1/z)=\frac{1-\gamma-z\log z-(1-z)\log(1-z)}{2(1-z)} .
\]
A single exceptionally large assignment need not set the price. Two different averages are needed.

* Retain one empirical type nearly maximizing the **unshifted** geometric value for every place and every proposed shift to test against. The distant copy forces that type to uniform. This puts the average of assignment log bounds *inside* the supremum over the complex torus.
* A penalty \(f(i/b)\) on the \(i\)-th power, nondecreasing with the growth conditions of E 4522–4552, loses at most \(\mathbb E f(mX)\) for \(X\) unit exponential and \(m=(t-d)\omega(I)/A\) at score \(A/b\), send depth \(t\), floor \(d\). Even if the real input lacks the symmetries, mix with a fresh full-ring query using \(rX'+Z\) for units \(r\). Move the penalty by the binomial formula using integrality of every required ratio. Interpolate back to \(r=0\) in many copies. Only the **fresh** query needs the matrix-unit argument of S. Its uniform compositions yield a geometric law and then the exponential. Pick \(f(\tau)=[\tau(\tfrac12\log(\tau/m)+C_0)]_+\) with \(m=\omega(I)/l\) in the steep limit. Apply a small penalty and undo it with a large mass in the height inequality. The penalty bounds the entry logs by a multiple of the squared input. The exponential average gives \(1-\gamma=\mathbb E X\log X\), and optimizing the remaining radius gives the binary entropy term.

**ARGUED.** This passage is a particularly good candidate for transfer. The authors exhibit an inequality moving the *loss*, without equating the actual data distribution to a symmetric reference distribution. A proposed application should exhibit both the move and the bound on the reference system.

### Why one global test can use different local flags

**CITED · E 5493–5560, 5632–5737, 5739–5815, 5857–5929, 6214–6356, 6440–6492, 6551–6628, 6692–6755, 6764–6817, 6839–6960, 6972–7031, 7033–7139, 7142–7229, 7243–7353.** E adapts S's jets to ramified Witt vectors. Keep \(Q\), residue cardinality, separate from \(d_\pi=\nu(\pi)\), which sets the cost of one digit. Use weights \(Q^{i-m}\) and high ghost index \(m\) after inverse Frobenius. The frame contains the finite literal ring. Two terms of the geometric inverse construction now give \(\xi^*G_2=G_1\). In a band meeting each \(Q\)-orbit at most once, independent residue tiles of \(j\) digits saturate the \(j\)-layer capacity for \(j=1,2\), even when their **lifts depend on all the tiles**. It suffices to prove this first at small depth on full periods then use convexity. Ordinary readings at nearly half the frequency on both leaves with four times the depth suffice for order two on the product. Each survives erasure of the other. For unramified \(K\), switch to a \(\mathbb Q_p\) frame. One ghost step sends \(\xi\) to \(p-p^p\). A \(j\)-layer reading at \(u/p\) therefore supplies a one-layer reading at \(u\) on the Frobenius conjugate up to excess energy \(j\log p\). This is the forward direction needed here.

**CITED · E 5936–5998, 6097–6185, 7355–7440, 7449–7555, 7557–7638.** For sufficiently high common top \(T\) above the floor, normalized by angular mass, pulling the jet by scalar \(P\) gives
\[
 jB_0 T-jR\nu(P)-j^2 L_K(I),\qquad
 L_K(I)=d_\pi\sum_{s\ge1}\int_{I\cap Q^s I}du/u^2 .
\]
Align all dilates of a small base piece on a common window by changing the ghost index. Removing one shift via \(\xi_s^j\) acts with valuation \(j d_\pi/Q^{\max(s,t)}\) on each of the \(j\) layers at another shift \(t\). For exactness under a scalar \(c\), choose \(x_s\) with \([x_s]\equiv c\bmod\xi_s\). The difference of \(\prod_s[x_s]^j\) and \(\prod_s([x_s]-c)^j\) is a multiple \(bc\) acting like one bracket at every shift. Its known loss exhausts the upper bounds for \(b,c\). Summing gives the formula. Thus the order-two loss matches the sum of the two leaf losses \(2L_K(I/2)=4L_K(I)\). The overlap with a prefix tap modulo \(P\) is \(jR\nu(P)\) by restricting to the kernel.

**CITED · E 5999–6064, 7640–7766, 7768–7879, 7883–7937, 7940–8023, 8026–8105.** In the lattice of readings use
\[
 \mathcal Q=(b\vee M)\wedge(b\vee A)\wedge(b\vee T)
\]
for prefix \(b\), jets \(M\) on conjugated \(x\), difference and flag taps \(A\) and finitely many more digits \(T\). The bound on the extra digits is **independent of the prefix length**. Remove the prefix by restriction to its kernel. Use difference taps to ask only for jets on \(\lambda\tau^{-1}(y)\). Resolve the flag coordinates in an integral basis over the smaller local field. The conjugates matrix has determinant of valuation \(k\nu(\mathfrak D)/2\) by the trace pairing, where \(\mathfrak D\) is the relative different. It affects both layers. Also \(\xi_F\) maps to \(w\xi_E\) with \(\nu(\theta w)=\nu(\mathfrak D)\) by differentiating the Eisenstein polynomial of a uniformizer. This affects the first-order layer. Smith form, the adjugate and enough height separation preserve both savings on adjoining the shorter readings. After clearing possible lift denominators at equal cost on the two sides, buy the extra first layer described above. The lower bound for capacity above the prefix is \(k[2B_0 U_0+\Psi_v+2R(\delta_v+\nu(\mathfrak D))-4L_K(I)]\) at mean flag height \(U_0\). Counting both sources of the different is what will remove \(D_E-D_F\).

**CITED · E 8112–8234, 8265–8377, 8389–8459, 8466–8538, 8540–8624.** The comparison theorem takes one list, yet the desired pair of flag readings varies by place. Replace the two equal taps of \(y\) by high-frequency windows of forms \(\chi\sigma(y)\). At active places constrain the two coefficients in the transformed flag basis in opposite directions. At large unramified primes with \([r/p,hr/p]\subset I,\ \varphi_v|_F=\sigma|_F\), allow a \(p^2\) denominator in the direction \(\varphi_v(\lambda)\), using the forward ghost step on the jet, with the correct conjugate selected. By fixed-field Chebotarev, averaging over **places above each prime**, the coefficient for this coset is \(1/f\). Minkowski's second theorem puts the sum of the two log minima at \(-2r\Delta+O(r\log h)+o(r)\), \(\Delta=R/f\). This alone cannot bound the second minimum. If successive geometric bands are bad, a cheap integer rescaling takes the first short row to the next lattice below its second minimum. Thus a single line persists. Its height is \(O(r)\) at the start, whereas at the end \(r'\) it is at most \(-(\rho-\Delta)r'+O(r)+O(r'\log h)+o(r')\) by the flag weights. Nonnegative height and the strict stability margin bound the run length for \(h\) close enough to one.

**CITED · E 8626–8691, 8693–8748, 8750–8833, 8835–8917.** To cover a full period for every conjugate at one split prime \(P\), consider the intervals missed modulo \(\log P\) by the positive-density good bands. For distinct primes the missed periodic sets are pairwise independent in the long average because \(\log P/\log Q\) is irrational. The second moment forces \(\sum 1/\log P\) over exceptional primes to converge. There remain arbitrarily large split primes giving a cover with \(O(\log P)\) bands. At scale zero invert the two rows. A fresh \(P\)-box of integers has its full tap value from the windows by Chinese remaindering and saturation. Add a bounded coordinate \(y\) to that box. The tap on the sum must pay for the box and the information still missing on \(y\), by subtraction and decoupling. The shadow estimate bounds the log size increase and total error \(\delta_P=o(1/\log P)\). Use only fraction \(2\log p/(pa(U-U_0))\) of the depths at denominator primes, enough for the overlap, then apply the recession inequality. This makes the weighted errors \(O(\delta_P\log P)\) regardless of how far out the bands start. At infinity shortness of both rows permits lowering both tops by \(\Delta\). For the baseline \(T^0\), lowered \(T^-\) and locally adjusted \(T^v\) we get
\[
 \sum_{v\ {\rm selected}} n_v(C(T^0)-\mathbb E_v W_v(T^v))
 \le C(T^-)-C(T^0)+F_\infty(T)
\]
under the signal and all-dilation hypotheses of E 8161–8209.

### The calibration argument

**CITED · E 8919–8955, 8981–9024, 9027–9156, 9170–9219, 9232–9388, 9424–9469.** A capacity is an upper bound. To *collect* it in the presence of previous readings, E builds its own input distribution. In a batch of \(q\) coordinates a packet has two independent leaves and one bilinear output. Narrow, equally spaced sectors make the frequency shares very nearly half. A slot records a conjugate on a band at the output by reading both leaves at nearly half frequencies. A packet's residual width \(w\) means that each leaf has log alphabet size \(eq(w+\ell/e)\) up to negligible normalized error, where \(\ell\) counts the log lengths of the slots. Also record outputs modulo \(P_L=(\prod_{p\in\mathcal P}p)^L\). After a common integral unimodular change of basis among batches, start at specified depths \(d_\alpha\). Two families \(X,Z\) are independent. Only the \(x\) packets of \(X=(x,y)\) carry the current slot. \(Z\)'s residual width is smaller by \(\log p_0\). Its product scale is smaller by \(p_0^{-2}\).

**CITED · E 9534–9637, 9641–9706, 9718–9753, 9786–9841, 9852–9911, 9914–9976, 9990–10057, 10065–10163.** The bilinear map is designed to retain almost the full cost of tapping both leaves. For coefficient vectors of length \(K\) form **all** coefficients \(y_m=\sum_{i+j=m}a_i b_j\). Over any domain the product polynomial vanishes only if one side does. Thus \(a_i b_j\) lies in the radical of the ideal generated by the \(y_m\) over the integers. Take a common power, use the pigeonhole principle and extract a \(y_m\) repeatedly in each term, staying bihomogeneous. The number extracted is at least the smaller of the **total** degrees on each side minus a constant depending only on \(K\). The older Dedekind–Mertens identity even supplies \(K-1\) as the constant. Apply S's hinge and determinant comparison on the inputs. One gains for each extracted coefficient. In the large-power limit the count now involves \(\mathbb E\min(\sum_{i=1}^K X_i,\sum_{i=1}^K X'_i)\) with independent unit exponentials. Twice this is at least \(2K-\sqrt{2K}\). Coordinatewise pairing would give only \(K\). Compare with fresh residue inputs by reading the differences once on one period. Near-equal shares keep the band loss small.

**CITED · E 10165–10226, 10228–10312, 10314–10392, 10394–10451, 10470–10528, 10529–10631, 10633–10676.** Work in \(\mathcal O[T]/(T^q-\delta)\) with \(\delta\) of order one at all relevant places. Apply an invertible local matrix to each leaf first. At a large split prime random projection to the first \(d\) coordinates of the transformed vector has a pair-collision bound. A lattice ball with a tiny relative enlargement has enough points that all but an exponentially small fraction of targets have short representatives. Fill misses with longer ones. This preserves the sharp root mean square bound, including \(D_E/2-\tfrac12\log(2\pi\exp(1))\). Below this last block put independent local digits. The residue convolution omits carries. Give digit \(i\) depth \((K-\tfrac12-i)u\) and output prefix ending at \(r\) depth \(h+(K-\tfrac12-r/2)u\). At \(u\ge10h\) all earlier terms and terms using later digits outside the new block are already supplied. Subtract them before reduction. The resulting increment equals old cost plus the cost \(D(u)\) of convolution over residue fields. For either sign the growth bound on convex \(D\) gives tiny slopes because of the narrow sectors. Convexity of the real increment \(F\) then gives \(F(0)\ge2F(10h)-F(20h)\). This returns to equal depths with all costs controlled.

**CITED · E 10677–10698, 10719–10748, 10751–10798, 10809–10913, 10915–11043, 11045–11093.** In \(G\) levels enlarge each leaf by \(z\mapsto mz+s\) with independent low digits, \(m=m_0\) for no new slot or \(m=m_1\) with \(e\log(m_1/m_0)\simeq B_0\) for a new slot. Measure the output block modulo \(m^2\). The crude quarter-depth jet would leave much of the marker cost unpaid. Instead temporarily ask for heights \(H(1-i/q)\) on both leaf coefficient lists. The direct convolution gives a value height near \(H(1-r/(2q))\) and a first-order height near \(H(1-r/q)/2\). The wrapped terms have a uniformizer factor, so only the ordinary height is needed there for the second layer. The two output areas \(3H/4,H/4\) pay for the two leaf areas \(H/2,H/2\) up to controlled grid and sector errors. Deduct the temporary extensions. At uniform depth \(t\), after subtracting marker capacities, get \(e[(\log P_L)T_P+(2w-\log P_L)t]\) up to negligible error, with \(T_P\) the prefix depth.

**CITED · E 11094–11136, 11140–11240, 11256–11320, 11322–11414, 11416–11512, 11514–11642, 11653–11714, 11716–11791.** Unequal heights are needed to see the geometry. Index packets by words of length \(G\). Use a tensor product basis, assigning each row a sum of bounded depths, nonincreasing in each factor index. Predict each width by a common term plus a sum of log Gram–Schmidt lengths, deducting two layers per slot at its last nonzero row. Raise the rows in decreasing depth order. Projection of independent centered shadows off the earlier rows bounds the residual variance. A lattice entropy bound after rounding in the known residue coset costs only a polylogarithmic error in width. To justify the slot deduction, add an independent multiple of \(P_L\) from a box at another split prime large enough to fit all bands in one period. The sum tap has essentially the same bound and pays also for the counted jets on this fresh box.

* For a uniform random row, the depths concentrate within \(\sqrt G\log G\) of the mean. Sweep from or to nearby uniform depths, clipping negligible tails. Total signed discrepancy between actual and predicted cost is \(O(\sqrt G\,\mathrm{polylog}(G))\) per packet **uniformly along every allowed history**. Convexity on a much longer interval also gives \(o(1)\) error for a bounded common shift.
* Average that discrepancy over \(1\le L\le G^{40}\), choices fixed across \(L\). If at every stage some next matrix and depths raised it by more than \(G^{-1/4}\), choose them successively. This would accumulate \(G^{3/4}\), too much. At the selected stage the identity extension with zero extra depths cannot lower it appreciably, even separately by letter using the previous enlargement estimate and the fixed alphabet size. Thus one history works for **all** allowed next tests. An average along a preassigned history would have different quantifiers.

**CITED · E 11793–11930, 11932–11988, 11990–12098, 12100–12194, 12196–12317.** This gives upper bounds for raising rows on \(X'\) alone or on \(X'+Z'\). Adding \(Z'\) changes each log length by \(o(1)\) uniformly. On \(Z'\) a fixed prefix extension by \(r\) steps attains its capacity to \(o(1)\) in mean and \(L\)-average. Indeed only old, remote bands occur on \(Z\), so the product formula costs little. The discrepancy difference at \(L+r,L\) telescopes, costing \(O(r\sqrt G\,\mathrm{polylog}(G)/G^{40})\). Every intermediate reading inherits this error pointwise before averaging.

The pure case requires equality for the differences \(\mathcal C=x-T_\lambda y\). Pair them with a nearly orthogonal transverse pair \(\mathcal B=Qy+\Lambda\mathcal C\) rounded simultaneously at infinity, adjusting a minor to ensure unimodular completion and invertibility on \(y\) modulo the auxiliary prime \(Q\). At opposite endpoints raise only one block by \(h\). At the midpoint raise both by \(h/2\) but **retain at full height** the two common residues of \(\mathcal B\bmod Q\) and the common jets of \(T_\lambda\mathcal B=Q(x-\mathcal C)+T_\lambda\Lambda\mathcal C\). Their extra cost is bounded below by setting \(x=0\) after the common raise. It is available in the new block on \(y\), with capacity \((h/2)(2e\log Q+2B_0 k)\) by surjectivity at distinct places. Convexity with this extra cost fills the shortfall between the common raise and the two endpoint upper bounds. Each bound must be sharp. Thus on raising the differences by \(u\) and \(y\) by \(t\le u\), the pure increment is the weighted volume prediction less \(2B_0 k t\), up to \(o(1)\) in the stated average.

**CITED · E 12319–12444, 12447–12527, 12529–12594, 12597–12690, 12692–12769, 12771–12854, 12878–12956.** The closing comparisons are worth recording because differences of upper bounds would fail.

| Potential loss after division by \(k\) | Where it is paid for |
|---|---|
| \(4R\bar W\) for residual width in current markers | Exact decrease on lowering both \(y\) depths, \(\Delta e=Rk\) |
| \(4R\bar\ell/e\) for old slots enlarging the inputs | At large primes the current window supplies part of the old window under Frobenius. Now the prescribed element has coefficient \(1/e\) in a sum of \(\log p/p\). Reduced depths and recession keep the total error small. |
| \(2R\log P_L\) | Overlap of jets and prefixes, scalar product formula |
| \(4L_K(I)\) lost in the local jet | The two leaf windows at half frequency already lose that much on the finite quotient |
| The relative part of \(2RD_E\) | Twice the different as above |
| Common depth term \(2B_0U_0\) | Difference between mixed and pure calibration |

**CITED · E 12771–12892.** The decisive exchange occurs within a single system. The three-way common probe is supplied on \(X'\) by the jet and prefix and on \(X'+Z'\) by the mixed taps and prefix. Hence the mixed test supplies it on \(Z'\). Insert it first on \(Z'\), where it lies in the prefix extension and therefore really costs the claimed amount up to that extension’s shortfall. The factors are still separate, so the remaining mixed increment is at least that on \(X'\) by decoupling. The probes may be local. Only ordinary tests and the whole reserve shortfall pass through the mean.

**ARGUED.** The novelty of the calibration is manufacturing a near-equality in a deliberately chosen family with independent inputs. The level selected can depend on the problem data and need not be any level in a pre-existing model.


### Turning E into a feasible search

**CITED · E 1447–1516, 12976–13053, 13063–13220, 13239–13372.** Over \(F=\mathbb Q(\sqrt3)\) use the rows \(L(t)=(t,1)P_0\) where \(P_0\) has rows \((1,\zeta),(1,\zeta^{-1})\) for \(\zeta=\exp(\pi i/6)\). Complex conjugation swaps these rows. All twelve target lines descend to \(F\), with finite norms unchanged by \(P_0\) and split heights \(\tfrac12\log2\). They have primitive bases because \(\mathcal O_F\) is principal. The point field \(F([L(z)])\) is Galois over \(\mathbb Q\) with even relative degree \(k\le12,\ k\mid24\). Wedge the point with each target and use the scalar product formula. Proximity on one line is at most the sum of their heights. In the range where the desired bound could fail this gives stability. Rescale the point simultaneously at all archimedean places by rounding in a full lattice. The normalized graph metric tends to twice the mean of the rank-one projectors of the split rows. The diagonal becomes one, the off-diagonal vanishes for all twelve conjugates by rotation. At smaller degree the saving in \(\log(12/k)\) pays for the error. The height charge is now \(2R h_{\rm sp}\) up to additive terms, with
\[
 h_{\rm sp}=h+\tfrac12\log(1+\exp(-4h))+\tfrac1{12}\log(D/(2,D)),\qquad
 h=\tfrac1{12}\log(x+\sqrt{x^2-1}).
\]

**CITED · E 13380–13421, 13455–13624, 13626–13773, 13775–13971.** At an active place set \(q=d_v/c_v\) and \(t=w_v/c_v\). Net gain per unit proximity is
\[
 \int_a^b\min(t,q/u,2/u-t)\,du/u-t\log2.
\]
For the hard double powers at \(p>3\), \(q=1/2\). Choose \(ab=3/8\) to kill the derivative at \(t=1\). In general the optimizer for \(1/2\le q\le1\) is \(t=2\sqrt{q(2-q)/3}\), by integrating about the two breaks \(q/t,(2-q)/t\) and using concavity. The maximum at \(q=1-1/m\) is \(J_m=(4/\sqrt3)\sqrt{1-m^{-2}}-2/b\). For an active \(p^m\parallel N\) the gains in units of \(\log p\) are
\[
 mJ_m\ (p>3),\qquad(m-1)J_{2(m-1)}\ (p=3),\qquad (m-1)J_\infty\ (p=2).
\]
At 2 the relative uniformizer occurs to power \(j=2(m-1)\). Differentiating gives a factor \(j\) that saves the usual half-unit loss. For inactive primes away from \(6D\) the only cost is \(R/2\) per log simple neighbor prime. The explicit table of other defects (E 13646–13658) includes the denominators from taking sixth roots.

**CITED · E 13000–13040, 13824–13842, 13920–14028, 14031–14143, 14145–14261.** Write \(Y=J_2,\ A_b=Y-R/6,\ A_0=A_{\sqrt3}\). The critical sign is \(A_0>0\) (about \(0.172\)). The third power and further powers give extra weight
\[
 W_*(N)=N\left(\prod_{p^3\mid N}p\right)^{3.09}
             \left(\prod_{p^m\parallel N,\ m\ge4}p^{m-3}\right)^{1.801}.
\]
The bound is
\[
 A_b\log N + A_0\log(W_*(N)/N) <
 C_2(N,D)+Y\log P(N)+(R/2)\log P(N^2-D^2)+(5R/6)\log D .
\]
Choose \(b=\sqrt3,\ \Theta=-0.962\) for the small-step constants. Parity gives \(4\mid n\) at step one and \(n\) odd at step two. Both cases are primitive. For \(n=r^2s^3,\ s\) squarefree the result is \(ns^3\le W_*(n)<2^{112.15},2^{127.35}\) respectively. In contrast, \(b=1+\sqrt{5/8},\ \Theta=-0.9752\) maximizes \(Y/R=6(b-1)/(8b^2-3)\). Restoring the powerful common divisor \(g\), the product of separate simple parts divides \(\operatorname{rad}(g)\le\sqrt g\). They get \(d>n^{1-3/\sqrt{10}}/52\). Another use of the *first* interval with \(N=a^r\) and a count of repeats by multiplicative order gives more than \(0.119\log X/\log a-11\) odd non-Wieferich primes to base \(a\) up to \(X\), uniformly for \(a,X\ge2\).

**CITED · E 14263–14368, 14369–14518, 14532–14669, 14710–14861, 14863–15000, 15002–15116.** Even just square centers leave more than \(2^{55}\) possibilities. Now call the odd-exponent support \(b\), so \(n=bh^2,\ b\mid h,\ b^6\le nb^3\). Express \(d(n+d)\) as the norm of \(\alpha=d+h\sqrt{-db}\). Factor \(n+d\) into a square times a cube. To handle nonprincipal ideals in the order, use a shortest element of their product to find a reduced auxiliary ideal \(J\) of index \(a\). Multiplying by \(J^3\) and \(\bar J^2\) principalizes the two factors at a scalar cost. They obtain
\[
 t^2s^3=d a^6\alpha,\quad t\in J^3,\quad s\in(d,\sqrt{-db})\bar J^2.
\]
With each norm divided by the lattice index, \(q(t)^2q(s)^3=n+d\). One vector is within the fifth-root bound. Fix it. The other must take an integral binary quadratic or cubic form to \(\pm1\). Subdivide unimodular cones by inserting the sum of adjacent rays. Length growth and same-sign coefficients exclude whole open cones. Subtractive Euclid shows coverage of primitive vectors. Integer powers correct floating root estimates. The reported counts are 137 hits, 46 distinct pairs for step one through \(nb^3\le2^{114}\) and 43 hits, 15 pairs for step two through \(3\cdot2^{126}\). Every \(n-d\) has a simple prime witness. Thus their triple result involves an exhaustive computation. The general spacing bound does not depend on this search.

**CHECKED by this reader.** The two enumeration source digests here match E 15011–15012 (see `scratch/e-search-hashes.txt`). **CITED · E's `verification/computations/README.md` 5–43, 47–67.** Checking saved prime certificates and log partitions leaves enumeration completeness dependent on the algorithm and its execution. Different compilers running that algorithm are a reproducibility check. The direct small search is a different data path only through \(2^{42}\). I did not run their code.

**ARGUED.** The authors found two separate ways of exploiting high central multiplicity. It improves the analytic inequality even when a square would have sufficed. It also penalizes the variable that determines how many lattices must be searched. Without the second use, the analytic cutoff in isolation gives a misleading idea of feasibility.


## A goes from E's two layers to an absolute inequality

### What the adjective means

**CITED · A 260–316, 348–406, 423–480, 665–712, 844–868.** The comparison is simultaneous in a second sense here. Vary **both** the algebraic point \(P(u)\) and its order \(a(u)\) by finitely many steps on compact positive frequency ranges. At finite places choose rational flags \(\alpha_v\) completed over \(\mathbb Z\), weights \(w_v\ge0\) of finite support. Use a common real determinant-one metric \(L\) at infinity. With \(dB=du/u,\ dR=du/u^2\), write \(B(a),R(a)\) for integrals. Distribute \(a\,dR\) over the conjugates of the marks \(P\), add masses \(n_vw_v\) on the flags, and require that no line take more than half the total. They get
\[
 \sum_v n_v(G_v-w_vh_L(\alpha_v))\le
 \int a\,h_L(P)\,dR+\tfrac12(C_P(a)+D_P(a)).
\]
No point-degree error, no field discriminant term and no strict stability margin. Everything here is invariant under enlarging the finite Galois field of definition. The order-one local term is familiar from twisted heights in the parametric subspace theorem. This inequality bounds specified tests, with a price for interactions. The authors explicitly identify E as the two-layer predecessor. A is a separate theorem. B can use a more specialized argument.

**CITED · A 714–804, 892–953, 956–1052, 1054–1118, 1120–1195.** For \(z=p^su,\ 1\le u<p\), all slots \(s\) share a column over \(A_{\inf}\), shifted by \(\pm uw_v/2\) in the flag basis by Teichmüller lifts of those valuations. Work at \(\theta_s=\theta\varphi^s\) with kernel generator \(\xi_s=\varphi^{-s}\xi\). Use the unique algebraic lifts of primitive representatives modulo \(\xi_s^{a_s}\) after inverting \(p\), by square-zero Newton correction. On the kernel of earlier readings, divide by \(\xi_s^j\) at layer \(j\), evaluate, take the minimum valuation \(m_{s,j}\) of a nonzero result, and restrict to this new kernel.
\[
 G_v=\int_{[1,p)}\sum_s p^{-s}\sum_{j<a_s}m_{s,j}\,dR(u)
        -\tfrac12(\log p)\sum_{k\ge1}\int a(z)a(z/p^k)\,dR(z).
\]
The deduced half-contact is half the pivot sum on a single scalar shared input. Eliminate against a minimizing column, then multiply that column by \(\xi_s\). Adjacent admissible exchanges give the same total because the added weighted pivot is the smaller of the contact \(p^{-\max(s,t)}\log p\) at distinct slots and a weighted valuation of two-row minors of normalized lifts. Below that contact both valuations agree by reduction modulo \(p\). Common shifts move weighted pivots one for one and monotonicity gives continuous extension. Separating slot groups can lose up to all cross contact from the pivot sum. Even at zero flag weight, order-one marks \([1:0],[1:t]\) on \(I,pI\) give opposite signs of gain according to \(p\mid t\) or \(p\nmid t\). Separately they both give zero.

**CITED · A 300–339, 1137–1195, 1197–1227, 1687–1762, 1764–1825.** With \(x=zw_v\), \(c=\nu_v(t)\), \(d=\min(c,\nu_v(\partial t))\) and \(P=[\alpha_v+t\beta_v]\), the isolated first pivot is \(r=\min(x/2,c-x/2)\). The eliminated column on the next layer gives valuation \(\nu_v(\partial t)-r\), the retained column \(r\), so the total is \(\min(x,d,2c-x)\), as in E. At unramified places \(v_p(t)=m>0\) this \(d\) is \((m-1)\log p\) unless \(p\mid m\), when it is \(m\log p\). At \(t^2=p\), \(p\) odd, \(d=-(\log p)/2\). With zero flag height on \([1,T)\), optimizing the mean over one weight subtracts
\[
 \frac{(\sqrt{T d_+}-\sqrt{2c-d})_+^2}{T-1}
\]
from \(d\). This is the loss for missing the plateau. For nonrational points with the ordinary Euclidean metric and coordinate flags chosen for zeros and poles they bound the sum of these optimized gains by \(2h_2-0.8588\) at \(T=2\), by \(2h_2-1.3753\) at \(T=3\) for totally real points. The prime-power scalar contact correction is already included.

**CITED · A 806–842, 870–890, 1254–1361, 1367–1470.** In the reciprocal variable \(s=1/u\) the unordered off-diagonal pairs in \(C_P\) carry kernel \(1/|s-s'|\) with coefficient \(-a_Ia_J/2\) for equal marks and the opposite for different ones. A single interval contributes
\[
 \tfrac12 a_I^2 R(I)
 \left(\frac{T_I\log T_I-(T_I-1)\log(T_I-1)}{T_I-1}
          -\gamma-\log(2\pi)\right),\qquad T_I=\sup I/\inf I .
\]
Splitting adds exactly the interaction that is then subtracted, by \((s\log s)''=1/s\). The full-square reflected kernel \(1/(s+s')\) in \(D_P\) has coefficient \(aa'/4\), negated exactly when every complex conjugation takes the first mark to the second.

For the optimal metric, fold the finite norms into rows \(z_i\), write \(M\) for total mass and \(p_i\) for mass fractions. A probability \(q_{ij}\) on unordered independent pairs with marginals \(\sum_j q_{ij}=2p_i\) exists exactly under the half-mass condition. Pair antipodes of a mass circle, placing each line's atoms contiguously. The infimum height sum is
\[
 \frac M4\max_q\sum_{ij}q_{ij}\log\frac{4p_ip_j|\det(z_i,z_j)|^2}{q_{ij}} .
\]
Jensen and Cauchy–Binet give one bound. At a minimizing sequence, \(S=\sum 2p_i b_i^*b_i\) for normalized transformed rows \(b_i\) tends to identity. Otherwise rescaling by \((\det S)^{1/4}S^{-1/2}\) lowers the objective by a fixed amount. The limiting squared minors with weights \(4p_ip_j\) have the required marginals and attain the dual bound. A minimizing metric need not exist at equality. A heavier line lets the metric infimum run to \(-\infty\). A relates this geometry to semistability, reduction of binary forms and Barthe's rank-one determinant constant (A 445–456, 1300–1315, 1379–1383).

**CITED · A 1472–1579, 1580–1636, 1638–1686.** An overweight line must be rational. If all marks are nonrational use arbitrary nonnegative weights with \(h_L(\alpha_v)\) replaced by \(\max(h_L(\alpha_v),-B(a)/2)\). A single negatively shifted column bounds each pivot with contacts. Determinant heights against the heavy line and a scalar contact estimate from two opposite coordinate lines suffice. The slope at large weight makes the floor sharp. If the line itself is marked, one can restore equality by adding mass on another rational line at a fresh prime where the change in gain is exactly computable.

**ARGUED.** Absolute here concerns heights under field extension. Spectral here concerns the frequency representation of tensor measurement costs. Even the two singular kernels above are applied to arithmetic order profiles, without a time evolution or a vacuum.


### How they get the archimedean cross terms

**CITED · A 1973–2053, 2054–2206, 2219–2435, 2437–2613, 2659–2716, 2718–2857, 2859–3021, 3023–3137.** The older comparison, probe rules and directed defects, S's rescaling and E's test comparison still do the basic conversion. At relative frequency \(u\), multiplying an input by an integral scalar \(c\) saves \(\nu_v(c)/u\) of depth up to exhaustion. Charging depth against \(du/u\) charges valuation against \(du/u^2\). Jet **order** counts layers, independently of their **depth** above the floor. Measure products \(x_i\), tap differences \(x_i-L_i y\), and use subtraction to measure rows on \(y\). Compare with local flag readings on the same input. A calibrated system is needed to make the local capacities count at their actual price. E's leading cancellation persists because a share \(c_l\) multiplies log size by \(c_l\) and reciprocal bandwidth by \(1/c_l\).

**CITED · A 3138–3213, 3237–3357, 3359–3410, 3521–3626, 3686–3826, 5136–5206, 5246–5328.** E had a second moment cost for separate signals. A needs a *joint* bound for windows of conjugates. At each dilation multiply frequencies by \(t\), divide depths and sites by \(t\), restore units by multiplying costs by \(t\), then take a multiplicatively invariant mean. Apply the comparison first to a finite cascade. Use one power leg per column along a chain of windows. Its argument is a nested sum \(z_j=x_j+w_j+V_{j+1}z_{j+1}\) with independent noises \(w_j\) and a final noise-only term. The lowest of the depth profiles of the noises selects the requested band. Partition by the minimizing noise. Once the sum is known, read each noise off its winning set. Subtraction supplies the remaining readings. The separate noise lower bounds then prove that the subtracted cost of the sum is sharp. This works before letting the potentially divergent baseline go to a limit. For different endpoint ratios \(s_i\), take copies at dilations \(t\prod_i s_i^{J_i}\) with \(\sum J_i<n\). Window \(i\) continues at \(J+e_i\). After averaging, only a terminal cost remains, exponentially small times a polynomial in \(n\).

**CITED · A 3412–3496, 3828–4009, 4016–4099, 4109–4160, 4190–4258, 4260–4347, 4357–4438, 4450–4514.** For a centered argument \(z\) at a node use
\[
 \tfrac12\left(\mathbb E[z^*Gz-\Re(z^tKz)]+\operatorname{Tr}G\right),\quad
 G=U^{-*}U^{-1}>0,\qquad G-K^*\bar G^{-1}K=L^*L>0 .
\]
Hermitian correlations see repeated arguments. Complex symmetric correlations see conjugate ones. Upper and lower triangular factors use the endpoint orders on opposite edges. Deform powers to multivariate Hermite coefficients \(k![X^k]\exp(X^ty-X^tZX/(2b))\) with a damping penalty. Cauchy and a completed square give a Gaussian bound. Transmit parameters by unitary rotations and a Siegel–Jacobi transformation for which the change of this quadratic bound is the real part of a holomorphic function. Remove its nonconstant phase contribution by a common scalar polynomial approximation. A variable \(D\) restores the original array at \(D=1\). The two triangular orders at a shared edge make the diagonal coefficient exactly one and force off-diagonal corrections to have at least the larger of the two required scores up to bounded errors. Paying extra depth by rank deals with bounded shortfalls and telescopes. This makes the deformation admissible for S's cuts even though \(D\) has negative weight, and gives the weighted log diagonals in A 3465–3468.

**CITED · A 4516–4667, 4670–4691, 4756–4828, 4863–4949, 4951–5026, 5074–5134.** Average assignment log norms **before** supremizing over phases. Project the original tensor and every deformation onto a common empirical distribution in a large power. The number of types is polynomial, a near maximizing type suffices at scale zero, and distant rear taps drive it to uniformity. A Newton cut with one state for the deformation and one for removing penalties at \(D=1\) charges the exponential penalty expectation from E. The baseline and restoration of endpoints then give the node cost and the sole terminal term.

**CITED · A 5330–5400, 5402–5549, 5561–5589, 5595–5648, 5701–5766, 5782–5901.** Reflect one conjugate's reciprocal intervals and list \([a_i,b_i]\) left to right, \(m_i=b_i-a_i\). For strictly separated intervals put diagonal \(b_i\) and entries \(m_j\) above the diagonal in column \(j\) of \(B\). Then \(B-\mathbf1m^t\) is lower triangular with diagonal \(a_i\). The residues of
\[
 \prod_i\frac{\lambda-a_i}{\lambda-b_i}=1+m^t(\lambda-B)^{-1}\mathbf1
\]
are positive by interlacing. They give the squared lengths of the eigencomponents of \(\mathbf1\) in the unique metric making both operators self-adjoint with \(P\mathbf1=m\). Split \(P\) by the two signs to obtain \(G,K\). Compute its pivots in the two orders. Each pair in the weighted log diagonals gives the mixed endpoint difference of \(s\log s\), hence the integrated kernel. At contact the log combination stays finite but even two unit intervals have trace diverging as the inverse gap. Insert artificial distances **only when forming the metric**, retaining the original endpoint multipliers. This leaves kernel error density \(t^2/[s(s+t)^2]\) at separation \(s\) increased by \(t\). A single choice of spacings by Brouwer balances this loss against the trace cost. Splitting long lists loses at most an entropy of the sublist widths. The asymptotic error for fixed piece count \(N\) is \(O_N(1/Y)\) per unit reciprocal width at root mean square bound \(Y\), uniformly up to contact. An error in the leading bandwidth still multiplies \(\log Y\).


### Local savings at arbitrary order

**CITED · A 5904–5940, 6019–6054, 6056–6205, 6219–6308, 6310–6383, 6395–6479, 6481–6499, 6515–6631.** Combine S’s unramified arbitrary orders with E’s ramified first-order tests in one ordinary Witt frame. The new device is an exact length calculus for *all* finite column corrections below a common weighted probe. At fixed aligned energy \(x\) on \(I\) put \(D=A_{\inf}/(p^L,T_x)\) with \(T_x\) a bracket of valuation \(x\). Filter finitely presented modules by \(p\), refine to cyclic torsion factors over the tilt, sum valuation lengths to get additive \(\lambda\). Coherence follows from the \(p\)-filtration of \(D\). The probe that allows arbitrary corrections by columns in a finitely generated \(U\subset D^r\) has capacity \(R(I)\lambda(D^r/U)\). In a cyclic step of length \(y\) the loss is at most \(yR(I)\) because the new column modulo the old is killed by \(p,T_y\), and literal Witt saturation sees all remaining digits. These upper bounds sum exactly to the drop from full to empty measurement. **Every** step is sharp. Sum, intersection and inverse image of correction modules give meet, join and pull of the probes.

**CITED · A 6071–6095, 6125–6136, 6147–6205, 6316–6341, 6648–6702, 6736–6748, 6780–6885, 6918–6967, 7081–7176, 7178–7218, 7249–7377, 7384–7494.** Extend by an integral basis to \(S'=A_{\inf}\otimes_{\mathbb Z}\mathcal O_E\). The aligned slot \(\tau=(g,s)\) evaluates by \(\theta\varphi^s\otimes g\), selecting component \((g^{-1}v,\operatorname{Fr}^{-s}\bar g)\). Write \(\xi_\tau\) for the kernel generator. A jet of order \(j\) allows corrections by its \(j\)-th power. At ceiling \(X\) with \(p^s X\le n\log p\) and \(L\ge j+n-1\), expanding \(p^L\) in a bracket lifting \(p\) and a multiple of \(\xi_\tau\) factors \(p^L=\eta\xi_\tau^j\bmod T_X\). This realizes the correction by a single pull for all subprofiles. At a gate the product of corrections has the sum of the orders. Each cross term must be supplied separately using the other factor's energy and the equilibrium shares.

Two first-layer jets share per unit \(dR\) the minimum of their two energies and contact \(c_{\tau,\tau'}\). This contact is zero across components, the discounted valuation of the difference of conjugate uniformizers at equal shift in one component, and \(p^{-\max(s,s')}(\log p)/e_v\) otherwise within that component. For orders \(j,k\), energies \(x,y\), transfer on a simple band is exactly \(y\le x,\ \xi_\tau^j\in(T_y,\xi_{\tau'}^k)\). If \(k\le j\), \(y\le(j-k+1)c_{\tau,\tau'}\) suffices for that inclusion, with necessity when the relevant binomial is a unit. The example at 2 improves the sufficient threshold. Completing a simple band to a full period, convexity from tiny energies and the capacity upper bound give saturation on independent residue labels, even if each lift depends on all labels. Count the maximum height at each layer, integrating against \(dB\).

**CITED · A 7550–7582, 7670–7747, 7750–7808, 7811–7865, 7880–7913, 7979–8000, 8031–8094, 8107–8126, 8157–8241, 8244–8324, 8326–8412.** On a common tuple the local volume is integrated cokernel length. Pivots compute it one layer at a time. At depth \(H\), the capacity increment for jets after flag taps on the same tuple is \(H B(q_{\rm tot})\) less the truncated volume. This holds even with dependent rows. For rows independent at each slot, multiplied by a scalar integer \(P\), the subtracted volume stabilizes to \(D_v+\nu(P)R(q_{\rm tot})\) once \(H>C(1+\nu(P))\). A filtration-preserving row change adds the valuation of the product of the determinants at every layer, once with measure \(dR\). Large block gaps give exact splitting by leading restrictions because earlier contributions are in the diagonal image.

For \(b,M,A_0\) the prefix, jets and difference/flag taps as in E, the common probe \((b\vee M)\wedge(b\vee A_0)\) lies inside \(b\) joined with just a fixed number of further digits. Remove \(b\) by restricting to its kernel. A bounded power of \(p\) is in the ideal generated by the product of the active \(\xi_\tau^{J_\tau}\) and a bracket at the **smaller** tap energy. Both generators kill the meet. At sufficient depth, common capacity above \(b\) equals the volume for the graph rows \((e_i,L_i)\) less the self-contacts of each jet list. Both \(H\) and \(\nu(P)\) cancel. Keeping the graph includes, for example, information on the difference of two outputs with *equal* \(L_i\) even with no flag depth on \(y\).


### Calibrating a tree and an entire family of flags

**CITED · A 8422–8522, 8586–8659, 8661–8731, 8733–8839, 8841–8899.** A fixes a finite binary multiplication tree with \(m\ge2\) leaves. Marking leaf \(\ell\) of \(x_i\) in a slot contributes one layer there. Write \(q_i\) for the count, \(B_i=\int q_i\,dB\) including the sum over embeddings. Take integral rows \(L_i\), spanning the \(y\) space and independent among the active indices at each slot. For each \(a\), \(V_a\) is the span of those with \(q_i\ge a\). Write \(\beta_j\) for the integrated sum over layers of the dimension jumps of \(V_a\cap\langle e_1,\ldots,e_j\rangle\). This counts when a new coordinate can be isolated using the earlier ones. Use decreasing increments \(h_j\), \(b_L=e(\bar W-\log P_L)\), \(S_x\) diagonal of entries \(\exp(B_i/e)\) on \(x_i\) and 1 on \(y\), and \(\gamma_j\) the sum over embeddings of the log residual length of row \(j\) in \(MS_x\). Put
\[
  \Phi_L(M,h)=\sum_j h_j(b_L+\gamma_j).
\]
For \(X=(x,y)\), test \(x_i-L_i y\) first, at common increment \(H\), then \(y_j\) at increments \(t_j\le H\). The price is \(\Phi_L-\sum_j t_j\beta_j\). For a unimodular test on \(X+Z\) with entries bounded by \(G\), where \(Z\) is the small independent reserve, it is \(\Phi_L\) with no subtraction. Both formulas are in system normalization, up to \(o(1)\) in the **signed average over prefix lengths** for choices held fixed across the average. The same system works for all these choices.

**CITED · A 8901–8947, 8950–9024, 9058–9127, 9147–9171, 9185–9251, 9253–9288, 9296–9350, 9361–9477, 9497–9544, 9546–9642.** Give each child an interval of slopes near \(+\eta\) or \(-\eta\), width of order \(\eta^2\), \(\eta=\exp(-(\log G)^4)\). The two equilibrium shares are \(1/2+O(\eta)\), at least \(1/3\). A leaf at depth \(\lambda_\ell\) gets fraction \(c_\ell=2^{-\lambda_\ell}\) of the digits. In finite approximations one high inclined tap per cut makes leakage arbitrarily cheap. The deficit of field convolution at \(u\) is bounded by the fresh-input deficit plus the child deficits at \(3u\) by S's propagation rule. Independence is needed across the two factors. This permits dependence within them. For a fixed tree the relative error remains \(O(K^{-1/2}+\eta)\). Varying the digit depths with gradients \(-i/(c_\ell K_v)\) recovers the output gradient \(-j/K_v\) by the equilibrium shares, then convexity recovers zero tilt.

**CITED · A 9643–9743, 9745–9843, 9845–9950, 9964–9999, 10031–10127, 10129–10166, 10179–10243, 10249–10318.** To insert disconnected marking patterns while keeping the *same* fillers across blank letters and candidates, complete the periods in batches. Use split principal prime factors, a fine common grid, separate auxiliary primes and the Chinese remainder theorem for phases. All required bands stay separated even modulo the larger period. A step \(z'=\pi_\ell z+d\) on the leaves changes each output by the same multiplier \(\Pi\) and terms involving new digits. This is why the old readings of **linear combinations** can be recovered. The old markers exploit a very small ratio of frequencies. The product over the level is a rational integer, which gives the required archimedean size control.

**CITED · A 10319–10346, 10390–10460, 10482–10578, 10605–10683, 10686–10791, 10800–10908, 10964–11067.** E's entropy sweep, now crediting pivots at each layer, controls the total discrepancy over every admissible history. Hence at some level the upper estimate holds for every extension, including every one of \(G^2\) candidate scales. Shifts of the base are still evaluated by a telescope over prefix lengths.

**CITED · A 11073–11163, 11166–11214, 11250–11358, 11360–11435, 11437–11518.** The matching **lower** estimate poses an adversarial problem. Allow a different matrix \(M\) of size up to \(C\exp(G^2)\) at each candidate. Write \(W=M\mathcal D\), \(\mathcal D=(X,Z)\). Use an upper estimate on \(W_j\) at \(h_j\), and a second one in reverse order at \(H-h_j\) on \(\mathcal H=RW+UY_0\). Here \(R\) is lower triangular, approximating residuals at infinity with different split prime denominators \(Q_j\) on its diagonal. \(k+1\) blank letters \(Y_0\) preserve row rank even after dropping \(k\) marked columns and reducing at a denominator. Tap them to \(H\) in the first test. The literal midpoint is now a straight shift by \(H/2\). Additional matched rows at both ends leave midpoint gains summing to
\[
  \frac12\sum_j(H-h_j)(J_j+e\log Q_j),
\]
where \(J_j\) counts integrated last pivots of marked rows in these coordinates. A pivot may split this gain among several rows. At a denominator place the extra relation is the left kernel of \(R\), with single last pivot \(j\). The extra charge is exactly what is needed to cancel the reverse estimate's overhead.

**CITED · A 11520–11623, 11625–11677, 11679–11729.** Decouple the midpoint extras by setting \(x=0\). They still have full row rank and now live on the *same* blank packets. Convexity lets all \(G^2\) lists be charged together with their extra depths divided by \(G^2\). One sweep of depth \(H/(2G^2)\) covers them. Its polylogarithmic error per unit depth is now harmless. Passing to the zero-scale mean, subtracting the reverse bound and averaging over prefixes leaves \(o(1)\) average shortfall over candidates. Choose a maximally bad matrix at each candidate for one interior depth vector. Some candidate is good for all matrices there. The shortfall is concave, bounded below by \(-o(1)\) throughout the closed depth simplex. The smallest barycentric coordinate of the interior point is positive, so the estimate extends to the **whole** simplex. In the pure test the marked space modulo the differences maps to \(V_a\), with zero kernel by independence. In the mixed test a row on \(X+Z\) cannot be purely marked. This gives the two formulas above.

**CITED · A 11731–11784, 11786–11837, 11839–11891.** Over the field use the prefix volume less log norm of its maximal-minor ideal, hence invariant under row basis change. Take as many copies as the exponent of the ideal class group. Each successive quotient is now free by the Steinitz isomorphism, the unit theorem controls the sizes of the adapted lifts, and equal depths within each block of copies recover the formula on division by that exponent.

**ARGUED.** Three different uniformity devices are doing work here. A bounded total error along *adaptive* histories buys one good step. An adversary allowed to choose a different test for each candidate buys one good candidate. Concavity extends a single interior estimate to all depth vectors. Swapping an average and a supremum by fiat would invalidate the first two.


### The intermediate inequality which still has the wrong error

**CITED · A 11893–11988, 12009–12068, 12077–12150.** Use \(dB=du/u,\ dR=du/u^2\), counting embeddings. At each slot change basis subject to preservation of all order filtrations \(V_j\), assigning the new rows to their last nonzero block with independent leading restrictions there. Let \(D_{\rm mult}\) be the product of the row change determinants, one per level. Denote total order on block \(h\) by \(Q_h\), its dimension by \(r_h\), \(\Delta_h=R_h/(e r_h)\). Blocks are scalar or stable symmetric powers with orders affine in monomial index. \(G_h\) is mean log volume of the coordinate basis in the quotient metric and \(S_v\) sums the weighted mean log residual lengths of the flags there. Define
\[
 \mathcal W(f)=A_\Gamma(f)+\tfrac12 D_E R(f^2)+B(f)R(f)/e-C(f),
 \quad A_\Gamma(f)=A(f)-\tfrac12\log(2\pi\exp(1))R(f^2).
\]
Here \(D_E\) is log root discriminant, \(C\) the averaged finite contact form, \(A\) the archimedean form, including diagonal regularization. For weights satisfying \(\sum_i t_i^2|L_i y|^2\le\|y\|_*^2\), Theorem D with its frame corollary says
\[
\begin{split}
 \sum_v n_v\sum_h D_v(h)
 \le{}&\sum_h\Delta_h(B_h-eG_h)+e\sum_v n_v S_v+
       \int\operatorname{avg}\log|D_{\rm mult}|\,dR-\sum_i R_i\operatorname{avg}\log t_i\\
 &+\sum_i\left[A_\Gamma(q_i)+\tfrac12 D_E R(q_i^2)
        +\sum_\ell c_\ell\mathcal W(d_{i\ell}/c_\ell-q_i)\right].
\end{split}
\]
In particular splitting a packet among leaves has a cost even when their orders sum exactly to the packet order. The comparison eventually needed is sensitive to the *quadratic* dispersion as well as the row norm term.

**CITED · A 12166–12243, 12246–12314, 12316–12380, 12382–12461, 12463–12506.** The short basis argument in E now admits equality in the half-mass test. A scalar takes care of the common order offset. Take monomials of the two short rows in a rank-two lattice for the rest. The log minima sum is \(-2s\Delta'+O(\delta s)+o(s)\), \(\Delta'=R(a)/(2e)\) for the slope \(a\). On consecutive bad bands the shortest line \(U\) persists. New here, its restricted log minimum is
\[
 m_U(s)=s(W/2-M(\sigma^{-1}U))+O(1+h_{\max}(U))+O(\delta s)+o(s)
\]
where \(W\) is total flag mass and \(M\) counts exact matches among flags and resonant directions. Bound all other matches by applying the product formula to a fixed finite list of nonvanishing coefficient forms. The height costs only order the *initial* scale of a run. At the final scale \(M\le W/2+\Delta'\) suffices to contradict an anomalously small first minimum on any long enough run. For excess mass \(\tau>0\) on a fixed line the second log minimum really loses \(s\tau\) to leading order.

**CITED · A 12508–12595, 12597–12661, 12664–12752, 12754–12850, 12859–12914, 12916–12953, 12955–13082, 13083–13175, 13177–13274, 13276–13361, 13364–13476, 13479–13560.** E's neutral substitution goes through because a pole of order \(q\) now has a matching order-\(q\) jet before the Frobenius step. The filtration lets one subtract earlier blocks at the required depth even if they have smaller order. The per-block decrease at infinity cancels the leading marker widths by \(e\sum_h r_h\Delta_h=\sum_i R_i\). At large primes recover the old log lengths. At the fixed places recover the leaf contacts and the prefix separately, then use the same three-way meet on \(Z'\) to obtain
\[
 \sum_h(t_h^{\rm block} B_h+D_v(h))
 -\int\nu_v(g(D_{\rm mult}))\,dR-\sum_i C_v(q_i).
\]
The first contributions \(t_h^{\rm block}B_h\) cancel the pure test's pivot deductions. The third bracket in A 13290–13297 contributes the weighted residuals with the flag change. Use the ordinary product formula on \(D_{\rm mult}\).

**CITED · A 13561–13654, 13656–13713, 13716–13746.** The graph gives squared dual norm \(\|y\|^2+\sum_i e^{-2B_i/e}|L_i y|^2\). Realize other metrics by scaling the rows and adding zero-order rows for the positive semidefinite remainder, then take the scale to infinity **after** the packet limit. The change of determinants pays the normalization. For line projections \(P_i\) and mass proportions \(p_i=R_i/R_*\), the optimum \(\lambda_i=t_i^2\|L_i\|^2\) under \(\sum_i\lambda_iP_i\preceq I\) is \(p_i/\operatorname{tr}(DP_i)\). Here the density matrix \(D\) maximizes \(\sum_i p_i\log\operatorname{tr}(DP_i)\). Differentiate toward each pure state to get feasibility and use Jensen for sharpness. On a weighted tight frame of dimension \(d\) the excess beyond the log row norms is \(R_*(\mathcal H(p)-\log d)/2\). For the application it suffices to bound the norm of the row synthesis operator by \(\Lambda\) and use the common \(1/\Lambda\).


### Why the error finally disappears

**CITED · A 13748–13824, 13826–13889, 13891–14019, 14021–14077, 14079–14157, 14159–14238, 14241–14305.** Fix even \(n\), \(r=n+1\). Give monomial \(\lambda^i\mu^{n-i}\) with \(\det(\lambda,\mu)=1\) order \(nt+a(i-n/2)\), \(t\ge a/2\). Pull the line back by \(g^{-1}\) so that evaluation is the same for all \(g\). At each rank-two pivot with evaluated triangular matrix of diagonal \(X,Y\), put \(x=\nu_v(X),\ z=\nu_v(XY)\). One more layer on \(\lambda\) requires \(i\) more on monomial \(i\). At offset \(b\) only columns \(l>b\) contribute since entry \(i,l\) is divisible by \(\xi^{(i-l)_+}\) and column \(l\) already has \(\xi^{\min(b,l)}\). The active matrix is triangular with diagonal \(X^i Y^{n-i}\). This maintains the **whole symmetric power of the kernel basis**, even at primes dividing binomial coefficients. The sum of pivots in this step is
\[
 J(x-z/2)+r(n/2)^2 z,\qquad
 J=2\sum_i(i-n/2)^2=n(n+1)(n+2)/6 .
\]
Here \(z\) counts contacts. Raising all orders equally adjusts just the scalar contact, giving integrated volume \(J(V-\mathscr C(a)/2)+r\mathscr C(nt)\). The coefficient change from \(A_{\inf}\) to \(A_{\inf}\otimes\mathcal O_E\) adds \(e(j+1/2)\delta_v\) before discount **on layer \(j\) starting at zero**. A half comes from the embedding determinant, \(j\) from the ratio of the two local parameters with evaluated valuation of the different \(\delta_v\). This explains the square \(q^2/2\) at order \(q\) and cancels the discriminant on summing over places. At infinity the successive log lengths in decreasing \(i\) are
\[
 (2i-n)\log\|\lambda\|-\tfrac12\log\binom ni .
\]
The binomial part is symmetric and the varying part of the order antisymmetric. The resulting height and the flag term each get **the same \(J\)** as the centered finite volume.

**CITED · A 14307–14364, 14370–14419, 14422–14510.** An overall division by \(eJ\) leaves the rank-two inequality, with four normalized errors (leaf dispersion, residue on scalar blocks, archimedean mismatching and metric cost) **plus** \(rn^2 W_{\mathbb Q}(t)/J\). Here \(W_{\mathbb Q}=A_{\rm real}+BR-\sum_p C_p^0\) on the same profile in both arguments. The factor \(6n/(n+2)\) does not go to zero. The authors need a nonnegative integer majorant of \(a/2\) that is arbitrarily cheap in this precise quadratic form. Also, for the desired interaction signs the order list on each piece must pair in the same order for equal lines and in reverse for different lines. Three different lines would require three pairwise reversals. No global numbering does that.

**CITED · A 14512–14620, 14622–14669, 14709–14750, 14752–14854, 14856–14915, 14917–14985.** The answer to the first problem exploits an identity with the zero side of Weil's explicit formula. On a cyclotomic quotient modulo an auxiliary prime \(M\), pair the fibers over \(h,-h\) and take Fourier components in the multiplicative characters. For a character component \(\bar\chi f\) the polarized energy divided by \(e\) is
\[
 \tfrac12\sum_\omega H_f(\omega)
              \overline{H_{f'}(1-\bar\omega)},\qquad
 H_f(s)=\int_0^\infty f(u)u^{-s}\,dB,
\]
at nontrivial zeros of the primitive inducing \(L\)-function. Contacts at unequal frequencies give prime powers, equal ones along with the different give the conductor, the two reciprocal kernels give the log gamma derivative, and the principal poles account for \(BR\). Right translation invariance permits averaging the other test inside each fiber.

**CITED · A 14579–14599, 14987–15036, 15038–15082, 15084–15134.** A carry
\[
 d_h(u)=\lfloor(U+V)u+\theta_h\rfloor-\lfloor Uu+\theta_h\rfloor-\lfloor Vu\rfloor,
 \qquad \theta_h=\{ch/M\},
\]
is binary. For \(\theta=0\) its transform is \(((U+V)^s-U^s-V^s)\zeta(s)/s\). In character components the shifted jumps run over residue classes, again giving the matching \(L\)-factor. Thus the full transforms vanish at the required zeros. This is related to Nyman–Beurling. To actually use it, truncate at \(X\). On a dyadic tail block of size \(Y\) the sum of squares of normalized transforms on zeros of height about \(T\) is \(O((1+\log T)\min(1,Y^2/T))\) by mean value, Plancherel and variation. Pair reflected zeros using the sum of their real parts equal to 1 and the fixed-conductor classical zero-free region. Two tails cost \(O((1+\log X)^3/X)\) per degree. Against a fixed compact step test the bound is \(O(\exp(-\eta_M\sqrt{\log X}))\). This argument requires neither positivity of that quadratic form nor a prior GRH conclusion.

**CITED · A 14607–14669, 15136–15165, 15167–15234, 15236–15318, 15320–15377, 15384–15443, 15445–15530.** Cover the support of \(a\) by first carry intervals to make the trace cheap. A shifted carry can prescribe the interval \([\ell,r')\) on one side by \(ch=-1\bmod M,\ U+V=1/(M\ell),\ U=1/(Mr')\). Its opposite side starts only at \((M-1)\ell\). There can be large orders in other clusters, with no archimedean interaction with this one. Use the diagonal in two unit lines to take **minimum** order, the quotient to take **maximum**. This split preserves the product of volumes at each positive level. Two pieces contribute an extra archimedean cost only for opposite strict comparisons, the kernel times the product of the gaps. Monotone extensions by carries and these splits let an auxiliary line receive prescribed orders on the cluster and dispose of the displaced orders in \(K\) small steps. The residue per operation costs \(O_M(K(1+n/K)^2)\). The core-to-exterior cost is \(O(n^2/M)\) uniformly in \(K\) since all decreases at a core slot telescope. Binary marking on dyadically weighted leaves costs \(O_{M,K}(n)\) in dispersion after taking the common truncation limit.

**CITED · A 15533–15618, 15620–15672, 15674–15738, 15740–15804, 15846–15932, 15934–16010.** The answer to the second problem is to form the symmetric block as a subquotient. Start all orders at \(nt_s\). Change one class of flags at a time. Clip the target lists in \(J_0\) rounds to \([nt_s-b_s h_j,nt_s+b_s h_j]\), \(h_j=\lfloor nj/(2J_0)\rfloor\), \(b_s\ge a_s\). First perform all increases via quotients, then decreases via subspaces. Give each auxiliary line a sufficiently low or high order at every other class so their filtrations survive. Lifts can approach orthonormality preserving the flag exactly. The exchange maps have bounded norm in the limit and preserve the product of volumes. Reverse pairing across classes is now just a way to **account** for the cost. For a pair with coefficient \(-\kappa_{sz}\), write \(r_s=a_s/b_s\) or zero at zero envelope. After the exchanges the extra cost above reversal is
\[
 \kappa_{sz} b_s b_z\left(\tfrac J4(r_s-r_z)^2+
 O(n\max_j(h_j-h_{j-1})^2)\right).
\]
The square is the area left after one clipped list has reached its target while another still moves. A common envelope equal to the common order kills this term.

**CITED · A 16012–16049, 16052–16101, 16103–16136.** At fixed \(J_0,M,K\) the number of sequential maps stays bounded as \(n\) grows because operations on orthogonal summands can be simultaneous. Metric and dispersion errors are \(O_{J_0,M,K}(n^2)\). In the indicated limits the sum of all four errors divided by \(eJ\) is bounded above by
\[
 O(J_0^{-2})+O(J_0/M)+O_M(J_0/K).
\]
Choose the cheap trace first, then \(J_0\), \(M\), \(K\), large even \(n\), sufficiently distant truncation, sufficiently accurate bases. Merge conjugate pieces only for the pairs taken to each other by **every** complex conjugation, as required by the reflected sign. Stability survives the field enlargement. Let the remaining tolerance go to zero.

**CITED · A 16138–16220, 16222–16290, 16292–16380, 16383–16493, 16496–16569, 16571–16650, 16653–16704.** Theorem V also allows algebraic flags and separate orders and lines at each embedding. Height and stability use \(\Lambda_g\), evaluation uses \(g\Lambda_g\). Over \(E\) normalize
\[
 G_v^E=(V_v^E-C_v(\mathbf a)/2-\delta_v R(\mathbf a^2)/4)/e.
\]
With data pulled back from embeddings of the field \(F\) of a flag, both the volume and contact have the same relative-different change. Subtracting half the latter explains the quarter correction and gives invariance, even for nonnormal \(F\) and marks outside it. Principalize finitely many flag ideals by extension. For unequal profiles the square correction above remains, with envelopes constant on each orbit of even products of conjugations, also for real envelopes by scaling and approximation.

**CITED · A 16706–16792, 16794–16856, 16859–16931, 16933–16969, 16971–17018.** Split a flag among several choices at one place by a disjoint cyclic extension in which the weighted primes split. Approximate probabilities with small supplementary flag masses to retain stability at equality. With common evaluated marks and one real metric, uniform distribution on conjugate lines keeps the gain and height. In a different specialization, weight the orders by fixed factors \(f_\sigma\) at the embeddings of \(F\). Balance the envelopes using \(S_A=\sum_{\sigma\in A} f_\sigma^2\) for each even orbit. The positive reflected coefficient uses \(\sum_A\sqrt{S_A S_{\bar A}}\). In a CM field take one embedding per conjugate pair. The reflected term disappears. The local test, weight and different corrections still apply.

**ARGUED.** I would credit three distinct advances here. The local calculus gets the right signal on an actual thickening. The global construction suppresses losses large enough to destroy that signal, including a trace term of exactly its order. The Diophantine reduction chooses lines and a height at which the small remaining absolute constant suffices. In particular \(J\) alone would amplify several unwanted terms just as efficiently.


## What the Lean sources actually do

**CHECKED by this reader, static only.** The following paths are under `lean/OAI/NumberTheory/Beal/` unless qualified. `scratch/lean-structure.pl` reads the 655 matched files for imports and declaration headers. `scratch/lean-structure.log` 1, 10–22 and `scratch/module-edges.tsv` give 98,128 text lines, 653 files reachable from `Main` including itself, plus `GCD` and `FermatLastTheorem` in succession. `SpectralBound/Inequality` alone reaches 504. These are source import closures, not term dependencies. `scratch/imports-outside.txt` 1–45 includes earlier ABC Witt and discriminant, extended RH price and transcendence arithmetic and tensor modules. Importing such modules says nothing by itself about use of their headline conjectures. A plain token scan (`scratch/token-lines.tsv`) found no `sorry`, `admit`, `axiom` or `native_decide` tokens in the 655 files. It does not certify their axioms, dependencies, build or correctness.

**CHECKED by this reader · `scratch/extra-source.log` 1–4.** The sparse checkout lacks the Beal comparator and manifest. Asking Git for blob sizes would require a write in that checkout, which failed. I used its tree IDs and fetched those files and `lean/lean-toolchain` individually as data at the same commit. Their Git blob IDs match. The release toolchain says `leanprover/lean4:v4.34.1`. No build, comparator run, kernel replay, fresh `#print axioms` output or rerun of the searches is claimed.

**CITED · `lean/docs/385.md` 10–23, `lean/formalization.yaml` 1193–1195, 1533–1535, `lean/ComparatorChallenges/{Beal,FermatLastTheorem}.json` 1–14, respective `.lean` 18–29 and 18–25, `Main.lean` 6–44, `GCD.lean` 22–47 and `FermatLastTheorem.lean` 18–38.** The `sorry` in each comparator is a placeholder for a statement to match. The manifests point at the solution modules. Both list `propext`, `Quot.sound`, `Classical.choice` as permitted and `enable_nanoda` false. These are settings. In the solutions the target of `conjecture` is an actual prime dividing the three positive bases. `BealConjecture.beal_conjecture` deduces \(1<\gcd\{A,B,C\}\). `OAI.NumberTheory.Beal.fermatLastTheorem` calls Mathlib's reduction to coprime bases and contradicts that gcd bound at equal exponents.

### A different analytical compromise

**CITED · `Jets.lean` 14–36, `Band.lean` 10–24, 47–61, `Spectral.lean` 21–131.** A `Jet` is an approximate derivation on \(\overline{\mathbb Q}_p\) with values in \(\mathbb C_p\). The additive and product-rule error norms are bounded by the larger input norm and the product of the norms respectively. `JBound` requires the ordinary valuation bound and a second bound for **every** such derivation. A `Flag` is an integral determinant-one pair with \(w,c\ge0,\ d\le c\). It must fit the slope of the row. The shift is one band \(I=[l,h)\) with \(B=\log(h/l)\), \(R=1/l-1/h\). The input over a totally complex Galois number field has an integral row \(x\ne0\), a matrix \(L\) including a row for each Galois translate and two dummy zeros, and strict stability of flags in the sense of `Spectral.lean` 72–75. With \(\Xi=1+L^*L\) at each embedding, \(j=\operatorname{avg}\frac12\log|\det\Xi|\), \(S_v\) the average normalized flag fee, \(\delta_v=-\log\max_i|x_i|_v\) here, the proposition actually used is
\[
 \sum_v n_v\left[\int_I\min\{w,2c/u-w,d/u\}\frac{du}{u}
              +2R\delta_v-w S_v\right]\le R(j+2B+4\theta(I)).
\]
The definition of \(\theta\) is at 80–84. Compare the two-layer local calculation with the much greater generality of A. In particular the cost here still includes the matrix of conjugates.

**CITED · `SpectralBound/Inequality.lean` 3–31, `Cone.lean` 10–39, `Gauss/Existence.lean` 26–57, 97–114, `Profile/Existence.lean` 10–32, `Degree/Penalty.lean` 25–45, 68–121, `Sensor/Main.lean` 17–20, `WindowPrice/Existence.lean` 12–21, `WindowPrice/System.lean` 12–42, 59–71.** `Spectral.inequality` instantiates the intermediate laws. There is a common cold price \(C\), positive-scale prices \(W_{v,\kappa}\), simulation of affine tests, domination for pure tests and
\[
 \sum_{v\in S}n_v(C(T)-W_{v,\kappa}(T))
     \le C(T_{\rm discount})-C(T)+\kappa\,{\rm fee}(T).
\]
For taps alone the two prices agree. The fresh model's approximate translations and the resulting penalty comparison are present in the source. A theorem packaged as an argument at a lower layer is supplied in the top assembly.

**CITED · `JetBounds/JetLaws.lean` 20–68, 70–100, 102–145, 153–200, `JetBounds/LocalJets.lean` 16–27, `NeutralSubstitution.lean` 44–81, `Calibration/Calibrated.lean` 28–78, `Calibration/TreeSelect.lean` 237–268, 280–298, `Calibration/Calibrate.lean` 22–28, `SpectralBound/Exchange.lean` 26–59, `SpectralBound/GlobalEstimate.lean` 65–117.** `Feeds` records two-layer supply from a bilinear gate. `FlagOverlap` gives one probe supplied both by markers and by the differences plus flag taps. `JetAPI` includes twice the ordinary Frobenius energy allowance, sweep saturation on arbitrary lifts of a fresh tile, and a covering rule. `Calibrated` packages the pure and mixed inequalities, prior contributions and sharp reserve. The lemma `bottleneck` finds one level with a point controlling *all* values at the next level. `exchange_lab` uses decoupling to collect the overlap. The final estimate combines the local source and calibration with a prime estimate and removes the tolerances.

**CITED · `Cyclic/Cover.lean` 14–44, `Cyclic/Local.lean` 14–55, `Cyclic/LocalBridge.lean` 14–49, `Cyclic/LocalEstimate.lean` 21–57, 61–104, `Cyclic/BridgeBounds.lean` 100–116, 125–167, 172–195, 199–238, `Cyclic/Bridge.lean` 35–65, `Cyclic/Global.lean` 17–59.** Two cyclic shapes use \(n=2,3\) with \(e_0=0,1\) respectively. The row is \((1-z,w-(-w-e_0)z)\), \(w^2+e_0w+1=0\), \(z^n=a/b\). The local rule distinguishes inactive, active and light, corrects for wild order, determinant and content, and compares contact with \(+1\) and \(-1\). A global bound for a family of ratios uses an inverse-stable set \(\mathcal R\) and pays a frame term in
\[
 A_{\rm arch}+\delta_{\rm shape}+
       \max(0,\log(n|\mathcal R|/2)+\mathrm{budget}(q)).
\]
It has explicit size, nondegeneracy, support, local and content hypotheses. `global_of_spectral` adjoins the roots, builds the frames and applies the finite-field-of-definition bound.

### Where the finite work went

**CITED · `PrimitiveSum.lean` 16–28, `ReducedPowers.lean` 9–14, `Signatures.lean` 6–81, `SmallSignatures.lean` 18–59, `Main.lean` 31–44.** Reduce each exponent to an odd prime or 4 and sort, allowing every orientation in `PrimitiveSum`. Deal with \(333,334,344\) separately by Mathlib at three and Eisenstein and quartic arguments. The rest enter four branches.

| Branch | CITED, sources below the Beal root |
|---|---|
| \(i\ge4\) or \(j\ge5\) | `Pair.lean` 74–125, 127–163, 166–209, 218–231 and `Pair/Rectangles.lean` 78–124. All fourth or higher use \(2^{74}\) and Mathlib at \(444\). The \(355\) case uses a lower bound. \(35k,\ k\ge7\) uses two different rectangles. \(3jk,\ j\ge7\) uses \(2^{102}\) for each of the last two powers. Capping an exponent handles bases equal to one. |
| \(33p,\ p\ge5\) | `TwoCubes/Main.lean` 16–42, `TwoCubes/Height.lean` 254–290, `TwoCubes/Finite.lean` 150–189. Normalize an Eisenstein equation. A degree-four cyclic estimate bounds \(N(\alpha)^p\) by \(2^{177}\). Use a split-modulus sieve. |
| \(345\) | `Edwards/Main.lean` 15–20, `Edwards/Descent.lean` 14–38, 342–345. Reduce a determinant-one up to sign real frame with an integral binary form and a primitive hit to a small obstruction, excluded by a search. |
| \(34p,\ p\ge7\) | `Mordell/Signature34.lean` 35–73, 94–142, `Klein/HeightExclusion.lean` 5–9, `Klein/Signature347.lean` 16–23, `Klein/Sieve.lean` 9–18, `Mordell/Descent.lean` 8–20, 28–42, 52–72. The bounds here include \(M\le2^{191}\), and \(p\)-th power \(\le2^{167}\) for \(p\ge11\). Seven or a unit base goes to the Klein exclusion through \(2^{240}\). For the remaining odd exponents put most of \(z^{2m+1}\) in a square and reduce a binary cubic of discriminant \(z\). |

**CITED · `Cyclic/RationalBounds.lean` 14–25, `Cyclic/DegreeSix.lean` 13–29, `Cyclic/DegreeTwelve.lean` 14–23, `Numerics.lean` 6–8, 45–85, 192–216, `Pair/Verify.lean` 4–24, `Klein/Verify.lean` 323–332, `Mordell/Certificate.lean` 3118–3132.** The source uses different power-dependent coefficients and thresholds from B. `beal_num` constructs proof terms from interval certificates. Some sieves explicitly use `decide +kernel` and there are assembled certificates for others. All these finite claims are reports about the authors' work.

**ARGUED.** The useful distinction is how the proofs spend precision. B gets a very strong uniform range by a more expensive analytic theory. The source takes a less general comparison and pays with signature-specific mathematics and larger finite certificates. Neither route warrants treating the general statements of A, S or E as kernel-checked. A transfer attempt should likewise distinguish which strength is actually needed from which strength the most general theorem provides.

RESULT: CITED, unrefereed, the papers report proofs of Beal and EMW by effective height inequalities and arithmetic exclusions. CHECKED by this reader, the Lean sources give a separate route to Beal and Fermat. ARGUED, the decisive gains are multiplicity-sensitive joint tests and a change of variables that pays for the exceptional cases. No independent proof or replay here. The direct transfer fails for lack of an arithmetic product formula for physical correlations. The first missing physical estimate is identified in [transfer.md](transfer.md).

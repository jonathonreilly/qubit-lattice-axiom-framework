# Repo search

**CITED.** At the lane pin `54a251411`, the target-specific prior note is absent.
I searched Markdown and TeX on `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`).
“Bare Gaussian decrement”, “charged colour bulk trace”, the row names, “hard ternary”, “quaternion path mean” and “hard-mean coefficient” gave no target hit.
The broader charged-determinant search gave these results.

- On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/CHARGED_DETERMINANT_SIGN_ASTRA.md`, CH2, CH3–4 and CH33–34, treats the soft penalty. It gives the affine Cartan field and its paired-path fluxes. It states $b_N(\kappa)\le -N^2$ for $0<\kappa\le\kappa_{\rm sign}(L)$. Its checkpoint `gates/charged-sign-b1979a0173.md` records a partial check. The hard constraint in this row has no small penalty parameter.
- The same directory's `DETERMINANT_SIGN_ASTRA.md`, DS15, gives $b_N=N^2 C_L-B_L$. Its registry and handoff repeat this identity. The subtraction retains the charged trace as an input. Other broad matches concerned unrelated operators.
- [Prior search, §12](prior/repo-search-2026-11-08.md) records equal flat minima in `pr/10141:research/ym4d/library/fp1.md`, lines 142–168. The first variation of a field-dependent constraint also enters this task. [Row 1860](gap-weak-tool-astra62.md) specifies the ternary Wilson step. [Row 1868](gap-weak-gauss-astra62.md), (2), (8), (11) and (13), supplies its bare saddle, full finite trace, flat inverse and neutral interval. Its charged number (10) has one finite translation sector and external momentum $\pi$.
- The [open registry](open-registry.md) assigns `C-one-loop` and `OL-TRANSFER` to bounds on the cumulative coefficient and `B3-NONLINEAR` to nonlinear errors. The search found no separate owner for this bare trace.

**CITED.** The earlier dyadic straight-pin calculation also uses a strip estimate and integer inverse witnesses. Its Lean source checks endpoint arithmetic subject to charged matrix hypotheses. Its full charged witness fields were not kernel-replayed. Its map and grid differ from the present ones. [Dyadic calculation](gap-floor-fl2b-astra62.md) · [Exact scope of the Lean check](gap-fl2b-lean-astra62.md)

**CITED.** The index points to QC3, RF10–12 and RF12c. QC3 uses an average of logarithms. RF10 asks for an actual lattice trace. RF12 includes two determinants. RF12c cancels the current in the coefficient after differentiation. CA-I cites Bałaban for a bound $c_2$ on partial sums. CA-II expressly reserves the value of an individual increment. CA-III bounds successive differences under stationarity hypotheses. These statements give no $1/16$ first-step estimate for the normalized quaternion mean. Credit for these sources goes to Sussman and Alpoge, with Claude and Codex. [Index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [QC3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7976-L7987) · [RF10–12](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20412) · [RF12c](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L21307-L21322) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3901-L3930) · [CA-II](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27108-L27118) · [CA-III](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L36809-L36860) · [Bałaban quotations](lit-balaban.md)

## Plan

1. Check the prior-work notes, the open registry, and the stated sources. Record what each already proves.
2. Recover the charged operator, its weight in the bare decrement, and the pass window from row 1868.
3. Seek an analytic bound or an exact arithmetic certificate. Bound the full integral, including any singular sets and truncation errors. State the trusted base for any proof computation.
4. Record the rerun command and output. Compare the full decrement with the window and give the U(1), five-dimensional, and K7 readings.
5. Record the bare-link decision and both band endpoints.

Research text for FINISH row 1880 at revision `54a251411`. The numerical stop and the remaining inequality are recorded below.

## Charged integrand at zero external momentum

**ARGUED from row 1868, (8).** Use the current cancellation and the lift $a_2(x)=e^{ipx_1/3}/3$ proved after (8). Coordinates below count coarse cells. Let $S(k)$ be the flat raw saddle on the 244 tree-fixed links and four constraints. Write $X=S^{-1}$. For the positive external wave write the charged first derivative as $iB(p,k)$ from $k$ to $k+p e_1$. Set $B=A+pD+p^2E+O(p^3)$. Write $C$ for the coefficient of $p^2$ in the charged second derivative, summed over the cosine and sine probes. The opposite-wave product in (8) gives the squared term
$$
 [p^2]\operatorname{tr}\big[X(k+p e_1)B(p,k)X(k)B(p,k)^*\big].
$$
The cosine and sine leave two opposite shifts with weight one half each. Translating the integration variable and cycling the second trace gives the first. The squared term enters the decrement with positive sign. Put $U=XA$, $V=XD$, $T=X\partial_1 S$ and $R=X\partial_1^2 S/2$. Since $A^*=-A$, the charged integrand for both colours is
$$
 f(k)=\Re\operatorname{tr}\big[(R-T^2)U^2+2UTV+VX D^*-2XEU-XC\big]-8/27 .
$$
Here $X(k+p e_1)=X-pTX+p^2(T^2-R)X+O(p^3)$. The last constant comes from two raw lengths in (8). Integrate with $dk/(2\pi)^4$. The uniform gap in row 1868 permits differentiation. This expression has no division by external momentum.

The [integer stencils](../ym4d-weak-charged/stencil.py) build these matrices from oriented paths. An occurrence on a 2-link at coordinate $h$ contributes its signed moments $(1,h,h^2)$. Other orientations contribute zero. A linear combination with moments $(m_0,m_1,m_2)$ has amplitude $(m_0+ipm_1/3-p^2m_2/18)/3$ through order two. The coefficient of $p^2$ in its squared modulus is $(m_1^2-m_0m_2)/81$. In a first derivative translate $h$ to the **output** cell before taking moments. All path weights have denominator $81\cdot24$. The columns of the stencil still need the divisors $1,3,9,54,81,81$, respectively, and the first-moment factor $i$ and second-moment minus sign in $B$.

**GUESSED from floating-point guides.** The midpoint grids with four and eight points per axis gave charged values near $0.5291$ and $0.5375$. The corresponding neutral values were near $0.2370$ and $0.2369$. They point to failure above the upper margin. Neither grid has a certified integral error. The proof still needs a one-sided lower bound for the charged integral and an upper enclosure.

## A uniform strip for the hard constraint

**PROVED by hand, from the flat row in 1860 and the tree saddle in 1868.** Let $Q_N f$ be the full tensor midpoint average on $N^4$ cell momenta. Then
$$
 |b_{\rm ch}-Q_N f|\le {8\,2^{320}\over \exp(N/128)-1}.                 \tag{1}
$$
The estimate includes the modes at the centre and edges of the zone. It gives an error below $1/64$ at $N=32768$. It is too large at the grids in the run. The high-alias gauge used for the dyadic straight pin suggests the following construction. The tree map below accounts for the actual ternary row. [Dyadic strip argument after (9)](gap-floor-fl2b-astra62.md) · [Flat ternary row](gap-weak-tool-astra62.md) · [Tree saddle and inverse](gap-weak-gauss-astra62.md)

**Change of variables.** Vary one component of the coarse momentum from $x$ to $x+it$, with $x\in[-\pi,\pi]^4$ and $|t|\le1/128$. All other components stay real. The fine aliases are $q_m=(k+2\pi m)/3$, with each $m_i=0,1,-1$. Use bond midpoints in both Fourier bases. Write $w(u)=(1+2\cos u)/3$ and $v_{m,i}=2\sin(q_{m,i}/2)$. The flat curl form on alias $m$ is the square of $v_m\wedge$. On real momenta, adding its divergence square gives $a_m I$ with $a_m=\sum_i v_{m,i}^2$. In these coordinates the straight row has diagonal entries
$$
 s_{mi}={(-1)^{m_i}\over3}\,w(q_{m,i})\prod_j w(q_{m,j}).
$$
This follows from the straight symbol in row 1868, (11). The factor $1/3$ includes the unitary alias normalization $3^{-2}$. For complex $k$ use analytic continuation of every adjoint, $M^\sharp(k)=M(\bar k)^*$.

Let $J$ remove the rooted tree gradients. Let $V$ put a coarse value on its 27 face links. Let $\sigma$ be the mean internal path and $g=d_c$ the coarse gradient. The flat row satisfies $Qh=S^{\rm str}h-g\sigma h$ and $QV=I$. Thus
$$
 P_0h=Jh+Vg\sigma h,\qquad QP_0h=S^{\rm str}h .
$$
The tree representative $P_0h$, extended by zero on tree edges, differs from $h$ by a fine gradient. Indeed $Vg$ is the gradient of a cell-constant site field. In particular the curl does not change.

Adjoin the 80 high divergences to $P_0h$. This gives 324 coordinates. If all vanish together with $P_0h$, then $h$ is a gradient. Each high divergence sets its high site potential to zero since $a_m\ne0$. The straight constraint then sets its remaining low links to zero since $s_{0i}\ne0$. The estimates below prove both inequalities throughout the strip. The coordinate map $P$ is therefore invertible. Carry the four multipliers by identity. On the real torus the resulting saddle is $P^\sharp\operatorname{diag}(S,I_{80})P$, with a permutation of coordinates understood. This identity follows by adding the squares of the 80 divergences to the tree form. It extends analytically to the strip.

**Eliminate the low alias.** Let $B=\operatorname{diag}(s_{0i})$, and let $L$ send the high links to the four rows with entries $s_{mi}/s_{0i}$ in orientation $i$. If the straight datum is $b$, the low links are $B^{-1}b-Lh_H$. Write $H_0=(v_0\wedge)^T(v_0\wedge)$. With $b=0$ the resulting high form is
$$
 K=\operatorname{diag}_{m\ne0}(a_m I)+Z^T Z,\qquad Z=(v_0\wedge)L.
$$
The transpose here is the analytic continuation of a real midpoint matrix.

For each high alias at least one real component has fine momentum magnitude at least $\pi/3$, modulo $2\pi$. Hence $\Re a_m\ge1-2(\cosh(t/3)-1)>3/4$. Also $\Re w(q_{0j})\ge2/3$ in every coordinate. Thus $\|B^{-1}\|\le729/32<32$.

Here are bounds for $Z$ along the shifted coordinate. Form the three-vector $r$ whose entries are $w(q_j)/w(q_{0j})$ in one axis. On each real axis $\|r\|_2\le3/2$ and $\max|r|\le1$. This uses $\sum w^2=1$ and the central alias having the largest absolute weight. On the shifted axis the three weights satisfy
$$
 \sum |w|^2={1+2\cosh(2t/3)\over3},\qquad
 \sum |\partial_k w|^2={2\cosh(2t/3)\over27}.
$$
Division by the low weight gives $\|r\|_2<8/5$ and $\|\partial_k r\|_2<6/5$. For the derivative use $|\partial_k w(q_0)|<1/4$ and the quotient rule. The elementary bound $\cosh u\le(1-u^2)^{-1}$ for $|u|<1$ suffices throughout. The componentwise square has norm below 3 and derivative norm below 4 on the shifted axis. On a real axis its norm is at most $3/2$.

Each row of $L$ is a tensor product of these vectors, with one factor squared, signs of modulus one, and the central term removed. Different rows occupy disjoint link orientations. It follows that $\|L\|<3(3/2)^3<11$ and $\|\partial_k L\|<4(3/2)^3<14$. The sine formula gives $\|v_0\|<3$ and $\|\partial_k v_0\|<1/2$. Exterior multiplication has norm at most the Euclidean vector norm. Thus $\|\partial_k Z\|<48$. Starting from real $Z$, integration along the segment gives $\|\Im Z\|\le48/128=3/8$. Writing $Z=Z_R+iZ_I$ gives
$$
 \frac{K+K^*}{2}\ \succeq\ (3/4)I-Z_I^T Z_I\ \succeq\ (1/2)I .
$$
In particular $\|K^{-1}\|\le2$.

**Bound the original inverse.** Use the coordinates $(h_H,b,\lambda)$. The remaining blocks of the saddle are $E=-L^T H_0 B^{-1}$ between $h_H$ and $b$, $G=B^{-T}H_0B^{-1}$ on $b$, and identity between $b$ and $\lambda$. The multiplier diagonal is zero. We have $\|E\|,\|E^\sharp\|<2^{12}$ and $\|G\|<2^{14}$. Solving the last row first gives inverse blocks $K^{-1},-K^{-1}E,-E^\sharp K^{-1},E^\sharp K^{-1}E-G$, two identity blocks, and zeros. Their norm sum is below $2^{26}$. The substitution $h_0=B^{-1}b-Lh_H$ has norm below $2^6$, also at $\bar k$. The inverse on the full alias and multiplier coordinates therefore has norm below $2^{38}$.

To return to the tree inverse, multiply on the two sides by the tree and multiplier rows of $P$ and $P^\sharp$. Each has norm below $2^{11}$. To see this, take site coordinates in one cell. The tree potentials have norm at most $\sqrt{4\cdot80}<18$ times the fine link norm. Every path has at most four links. A fine gradient, including a face phase, has norm below 5 in this strip. Thus $\|J\|\le91$. The internal path row has norm at most 4, the face injection below 6, and $\|g\|<5$. This gives $\|P_0\|<212$ in the site coordinates. Each change between site and midpoint Fourier conventions costs less than 2. Indeed the alias transform is a unitary three-point transform in each axis times diagonal phases. Their moduli are at most $\exp(|t|/2)$ on fine and coarse bonds. The four multiplier rows obey the same bound. This proves $\|X(k)\|<2^{60}$ on each stated strip.

**Bound the trace and its tail.** Count occurrences before any signed cancellations. A fine bond belongs to six plaquettes, each of length four. The raw row reads paths of length at most 11. A bond occurs in at most eight coarse rows. Thus 112 bounds the absolute row and column sums of the underlying unsigned flat stencil, including displacements. In an odd plaquette entry $d_j-d_i-f$ each path occurrence has coefficient $0$, $1$ or $-1$ before its orientation sign. The same holds in $d_i-f$. After the translation to the output cell, all fine first coordinates have magnitude at most 7. The three moment bounds are therefore $11,77,539$. In $C$ use $|m_1^2-m_0m_2|\le77^2+11\cdot539$. Every shift has magnitude at most one in each coordinate. With the divisors above, every vertex, including both momentum derivatives of $S$ used in $f$, has norm below $2^{15}$ on the real torus and $2^{16}$ on the strip. These bounds follow from the maximum absolute row and column sums.

Each trace term has at most four inverse-vertex pairs. The absolute scalar coefficients sum to eight. The matrix size is 248. The complex continuation of the real part is the half-sum with the conjugate at the conjugate argument. Hence $|f|<2^{320}$ on the strip. Using the real bound $\|X\|<2^{30}$ from row 1868 gives the hand enclosure
$$
 -2^{192}\le b_{\rm ch}\le2^{192},\qquad
 239/1296-2^{192}\le b^0\le20/81+2^{192}.                                 \tag{2}
$$
For one integration coordinate, moving its Fourier contour gives $|\hat f(j)|\le2^{320}e^{-|j|/128}$. Midpoint sampling retains only multiples of $N$, with unit-modulus signs. Summing the two geometric tails gives $2\cdot2^{320}/(e^{N/128}-1)$. Telescope the four integrations and averages, each of norm one on real bounded functions. This proves (1). At $N=32768$ use $e>8/3>2^{4/3}$, so $e^{256}>2^{341}$. The full grid at that choice has $2^{60}$ points.

## Finite sums and the missing inequality

**PROVED by hand, folding.** The midpoint grid with even $N$ has no fixed point under reversal of one coordinate. The tree used in the code joins each offset to its parent along its first nonzero coordinate. Each coordinate reflection preserves this tree. Bond reversal in symmetric exponential coordinates sends a variation to its negative. It also reverses a raw row, since each path has the same weight as its translated inverse in the reversed bond. Thus reflection acts on each flat Bloch space by a signed permutation with the phases for translated bonds. The two factors in the opposite-wave trace transform at $k$ and $k+pe_1$. Both changes of basis cancel in the trace. Reflection of axis 1 changes $p$ to $-p$. Reflection of axis 2 changes the sign of both probe variations. Taking the quadratic coefficient removes those signs. The traced second vertex and the length term obey the same symmetries. Hence the $N^4$ average of $f$ equals the equally weighted average of its $(N/2)^4$ positive-orthant nodes. This uses the specified tree and sums both real probes.

**ARGUED, exact finite arithmetic awaiting Lean.** For $N=4$ the integer checks returned the following *grid averages*. The charged column includes both charged colours.

| Quantity | Lower numerator | Upper numerator | Divisor |
|---|---:|---:|---:|
| $Q_4 f$ | 814719152 | 878477745 | 1600000000 |
| Neutral midpoint rule | 379095948 | 379342879 | 1600000000 |

The first interval is $[50919947/100000000,175695549/320000000]$. The neutral row gives a separate check on units. The run used at most 99,532,800 bytes. The guide's full and folded four-point rules agreed at the printed precision. [Integer check](../ym4d-weak-charged/certify.py) · [Floating guide](../ym4d-weak-charged/guide.py) · [Run output](../ym4d-weak-charged/run.txt)

The following describes the interval check. All phases have scale $P=2^{36}$. The Machin identity gives $\pi=16\arctan(1/5)-4\arctan(1/239)$. It follows by the tangent addition formula and the quadrant. Thirty alternating terms and the next term enclose each arctangent. After quadrant reduction, $|x|<1$. Use the cosine polynomial through degree 20 and sine through degree 21. The remainder of each is at most $1/21!$. The code checks that the angular error and this remainder together cost less than $1/(2P)$. Rounding to the nearest phase then costs at most $1/P$ in each real component. The completed matrix entries round down. For each slot the checker sums the error weights on rows and columns. Their larger sum bounds the operator norm error.

A floating-point solve proposes three dyadic matrices $Y_j$, in units of $1/W$ with $W=2^{44}$. They approximate the coefficients of $X(k+p e_1)$ for $j=0,1,2$. An arbitrary proposal is admissible. Put $S_1=\partial_1 S$ and $S_2=\partial_1^2 S/2$. Form the coefficient residuals of
$$
 (S+pS_1+p^2S_2)(Y_0+pY_1+p^2Y_2)-I\pmod {p^3}.
$$
Let $e_j$ bound their Frobenius norms. In the products, multiply integer limbs of base $2^{18}$ and propagate signed carries by floor division. The rounding costs less than $2\cdot248/W$ in Frobenius norm per matrix product. The code checks the signed 64-bit range before each sparse product and carry. It adds the true slot errors times $\|Y_j\|_F$. For a dot product, it splits each operand into three base-$2^{20}$ limbs. Each limb sum has magnitude at most $248^2 2^{40}<2^{62}$. Python integers combine those sums. An integer square root rounded up bounds each Frobenius norm.

Set $h=(1-e_0)^{-1}$ after checking $e_0<1$. The coefficients of the inverse residual factor $(I+E(p))^{-1}-I$ through degree two have norms at most
$$
 he_0,\qquad h^2 e_1,\qquad h^2e_2+h^3 e_1^2.
$$
This follows by multiplying the two series through degree two. Multiplying by the $Y_j$ gives the bounds for each exact inverse coefficient. Form the four opposite-wave trace products before adding their weights $1,2,1,2$. For two approximate factors $U,V$ with Frobenius errors $d_U,d_V$, their trace product has error at most $\|U\|_F d_V+\|V\|_F d_U+d_Ud_V$. A single traced factor has error at most $\sqrt{248}\,d_U$. The final node endpoints round outwards to units of $10^{-8}$ before the integer sum. The floating proposals have no role in these implications.

**Trusted base and replay.** The grid numerators currently rely on Python integer arithmetic, the checked ranges for NumPy and SciPy integer operations, and the path implementation. A Lean kernel has not verified those numerators or the stencil construction. The permitted source directories and the command path contained no Lean compiler. The executable named in the lane's existing Lean receipts was absent on this laptop. Under the owner rule the computed grid bounds carry the label **gap**. The written strip proof uses no numerical output.

Use the shared FINISH lease in a full checkout for a replay. From its root run the acquire command below and check for `acquired`. From the code directory run the second command. Return to the root for release. Python 3, NumPy and SciPy are required. The guard sets single-thread limits, invokes `nice`, monitors the one-minute load, and stops at a 1.9 GB RSS threshold. The first run inherited nice $+15$. macOS denied the additional priority adjustment. The next interval run stopped before its first node when the one-minute load exceeded 8. The lease was released. [Guard](../ym4d-weak-charged/guard.py) · [Stop output](../ym4d-weak-charged/midpoint8.txt)

```sh
python3 scripts/lab_ops.py numeric-lock acquire --holder row1880-replay --purpose 'ternary charged trace'
python3 -B guard.py python3 -B certify.py 4
python3 scripts/lab_ops.py numeric-lock release --holder row1880-replay
```

**PROVED, conditional decision.** A kernel check of the lower grid bound and a bound $Q_4 f-b_{\rm ch}\le1/6$ would suffice for failure above the window. Indeed $Q_4 f>1/2$ would give
$$
 b^0>1/2-1/6+239/1296=671/1296>121/270+1/16>c+1/16 .
$$
Here $c=11\log(3)/(3\pi^2)$. The last step uses $\pi>3$ and $e^{11/10}>3$ from its first six terms. Estimate (1) supplies a truncation proof for large grids. At $N=4$ it does not prove the required one-sided error. The guide at $N=8$ supplies no bound on that error.

## Twin readings

- **CITED, 4D U(1).** There are no charged colours. The full decrement lies in $[239/1296,20/81]$, strictly below the 4D SU(2) window. This is also the neutral contribution for Wilson SU(2). [Row 1868, (12)–(13)](gap-weak-gauss-astra62.md)
- **CITED, 5D SU(2).** In coarse units the tree stiffness is $3y$. The neutral term lies in $[242/405-13/180,242/405]$. Add the five-dimensional charged trace from (8) with 243 fine sites per cell. The Gaussian child stiffness is $3y-b^0_5$ at bare entry. The four-dimensional grid gives no numerical enclosure for that charged pair. [Row 1868, (2), (8) and the bounds after (13)](gap-weak-gauss-astra62.md)
- **CITED, K7 at matched stiffness.** Write $Y=\beta_F+8\beta_A/3>0$ and $\alpha=4\beta_A/(3Y)$. The full 4D identity-well decrement is $b^0+200\alpha/81$. The neutral shift is $40\alpha/27$. Thus the shift for the charged pair is $80\alpha/81$. At $(\beta_F,\beta_A)=(3/2,9/10)$ the full shift is $800/1053$, greater than the window width $1/8$. At most one of these Wilson and K7 coefficients can pass that window. [Row 1868, (6)](gap-weak-gauss-astra62.md)

## Ladder update

**ARGUED.** The bare Gaussian decision for 4D Wilson SU(2) is open at this pin. The same number tests every $y>0$. **GUESSED.** It fails above the upper margin. The eight-point floating guide gave $b^0\simeq0.77446$. The integer four-point rule and (1) still leave a gap between the computed grid and the bulk. No other provider has checked this note.

**CITED.** Both band endpoints moved by zero. The checked strong endpoint is $b_*=0.50212460335\ldots$ on the specified untwisted tori with two planar periods at least $2^{72}+2$. The weak endpoint remains the finite existential $y_F>2^{2800}$. The bare decision alone would still leave the interacting and marked returns open. [Band ledger, last update](gap-band-ledger-opus.md) · [Row 1860](gap-weak-tool-astra62.md)

RESULT: The four-point charged grid lies above one half in the external integer check. A proved strip bound controls the bulk tail at larger grids. No checked enclosure decides the bare Gaussian link. Neither band endpoint moved.

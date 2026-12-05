# Repo search

Row 2185. Codex cross-provider research check of Claude Fable 5.2's row 2184 at `f6e81cd5f`. No audit or status change. Paths beginning with `library/` or `ym4d-` are relative to the lane containing this note.

The five-ref search covered `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` in Markdown and TeX. Terms included `walk85[bc]`, `812812054`, `2040/9889`, `215191/10`, `patchWindow`, `15m + 55D`, zero-mark blocks/walks, penultimate mark, piece-tree induction, deferred route parity, parity-weighted collision and first-return supermartingale. Neither the statement search nor the method search returned a hit. The row-specific prior file is absent. The November 8 digest (`library/prior/repo-search-2026-11-08.md`) covers earlier RG work. The registry and open-core searches returned no competing assignment for this check.

A broader KP search found `origin/main:docs/GAUGE_WILSON_SPATIAL_LOOP_AREA_SUPPRESSION_BOUNDED_THEOREM_NOTE_2026-09-07.md:69`: a verified incompatibility sum bounded by the root charge gives a pinned sum bounded by its exponential. `origin/main:research/mass-gap/library/gap-sc-box.md`, Theorem SC, proves zero-freeness for a spatial box with free walls and periodic time on the disc $|\beta|\le1/12800$. The KP references in `pr/10114:.claude/science/toe-ruleset-20261021/agents/ym4d-proof/HW.md:2052` explicitly disclaim a KP criterion in that argument. None evaluates this bare Wilson block price at $17/20$.

The Sussman–Alpoge index (chunk 01 and `obligations.md`) leads to `YM4_sketch_500.tex:1271–1308`: under the KP hypothesis the nonnegative height recursion gives the pinned rooted-tree bound. Lines 5466–5480 use a common activity majorant for a logarithm comparison, and 19745–19754 assume a uniform KP criterion. Credit Ethan Sussman and Levent Alpoge, with Claude and Codex, for that text at the supplied source pin `31a47c543775`. The explicit table price and the interval exclusion are lane calculations.

Claude Fable's earlier GUIDE in §2 of `library/gap-walk85-fable.md` estimates an endpoint near $0.8124$ using row 2172's finite tables and zero tails at the older pole. Row 2184 changes both the price and the domain of that test. The local antecedents are `FINISH.md` rows 2178–2184. Rows 2178/2179 price the chains and residues at $808825368/10^9$. Rows 2180/2181 bound a piece/interpolation method under its charge. Rows 2182/2183 use a different marked tail and a distinct-cube saving through $812812054/10^9$. Row 2184 supplies the proposed fixed-depth obstruction and the new piece constants. This check compares the two tail conventions, reconstructs the optimistic charge and the interval implication, and tests the conditional sector estimate.

## 1. Which price was copied

**HOLDS for row 2178. FAILS as a literal port of row 2182.** In `ym4d-e85/Endpoint.lean` the three capped rays use ordinary/physical-zero/residue-zero returns, the appropriate cyclic subtraction before the minima, and the earlier caps through half-lengths 11 (ordinary) and 10 (marked). The winding correction starts at length 26. The collision cap is $d_i=6\cdot5^i+5W_i+16\sum_{j=2}^{i-1}(i-j)5^{i-j-1}\mathrm{ray}_j$, and $f_i=\min(\mathrm{ray}_i+W_i,d_i)$. With $(r_o,r_m,r_c)=(29,24,24)$, each full column has interior indices $2\le i<r$ and terminal $d_rx^{2r}T$. Two copies give $U,Z,C$, with the $48x^6$ cube subtraction in the ordinary and residue columns and a minimum with $U$ for $C$. In $H$ the factor is four, the peaks cover $4\le i\le10$, the marked collision caps cover $11\le i<24$. In $J$ the factor is two, the inner minimum is between $f_i(o)-24\mathbf1_{i=3}$ and $d_i(v)$, and the outer minimum is with $U$. These are exactly the entries of `ym4d-walk85c/Walk85c.lean`. Both sources add the *same* residue price
$$
 (4x^4-32x^6)\left(C+\frac{2UJ}{1-2U}\right)
$$
to $Z+U(H+32x^6)/(1-2U)$. The premium $4x^4-32x^6$ for the last physical mark applies only when the prefix residue vanishes. A one-walk prefix then costs $C$. For a longer prefix the penultimate walk has a prescribed residue and costs $2J$, with unrestricted intermediate walks at $2U$. These are the root conventions in `library/gap-e85-repair-astra62.md`, “Pricing a block by its penultimate mark.”

The first different line in `ym4d-walk85b-repair/Price.lean` is the marked terminal in $Z,H$. Its contents, *before* multiplying by 2 or 4, are
$$
 d_{24}(M)x^{48} T_{<171}+6z_f\,489(x/z_f)^{390},\qquad
 z_f=2101/10^4,\quad T_{<171}=\sum_{j=0}^4w^j+w^5\sum_{k=0}^{165}q^k .
$$
Here $w=25x^2, q=wt^2$, and $48+2\cdot171=390$. The ordinary and residue tails use full $T$, with row 2182's own $t$. Row 2184 uses $d_{24}(M)x^{48}T$ in both marked slots. On the domain of the split estimate, $T_{<171}\ge1$ and the surcharge is nonnegative, so both slots dominate the row-2184 **unit** terminal. This componentwise comparison transfers the floor to the split price. Row 2183 §5 checked the split price at its own endpoint.

## 2. The fugacity inequality and its slack

**HOLDS as a necessary budget ceiling. FAILS as an attained or largest admissible budget.** Row 2182 checks $r_{\rm hi}<x(1-Y+Y^2/2-Y^3/6)\le xe^{-Y}$ with $Y>0$. Thus the necessary test used here is $r e^{Y}\le x$. The minus sign on $Y$ in the question's $r e^{-Y}\le x$ would give a *lower* bound on $Y$ and gives no budget ceiling. For the row-2178 charge replace $Y$ by $\kappa c$.

Write $s=17/20, q_j=I_{j+1}(s)/I_j(s)$. The positive Bessel series and recurrence give $0<q_j<s/[2(j+1)]$ and $q_j=s/[2(j+1)+s q_{j+1}]$. From $q_2<s/6$, $r=q_1>r_{\rm lo}=s/(4+s^2/6)=2040/9889$. Four decreasing substitutions, starting with $q_5<s/12$ and applying $j=4,3,2,1$, give $r<r_{\rm hi}=16140267857/78207130080$ as encoded. See `YM4_sketch_500.tex:2210–2239` (GL3–GL4), `library/gap-walk85-check-astra62.md` §1 and row 2178's penultimate-mark section. CA-I's `theorem_0_complete_account_raw_I.tex:22645–22664` assumes its own RG activity estimates for logarithm convergence.

For the on-file visit comparison $\rho\in[\rho_{\min},1]$, $\rho_{\min}=2(1+s^2/24)/3$. Row 2182 takes $h=4r_{\rm lo}^6, f=4x^6, w_s=h+\rho f, w_u=h+f$. Its distinct-cube saving gives $Y=\kappa c-S, S=49w_s/10+77w_u/20, \kappa=2+7(1+\rho)/10$. These are the coefficients checked in row 2183 §3. At fixed $x,\rho,h$ the exact ceiling from this test *alone* is $(\log(x/r)+S)/\kappa$. Replacing the logarithm by $x/r_{\rm lo}-1$ and $h$ by $4r_{\rm hi}^6$ strictly enlarges the ceiling. With these relaxations the quotient is affine over affine in $\rho$, with positive denominator and derivative of constant sign. Its maximum on the closed interval is at an endpoint. Each endpoint quotient increases in $x>0$. This proves the upper-envelope use of `cMax`, also for an exponent at least $Y$ at the same parameters. Ignoring $b=x^{14}>0$ in the price test is one more relaxation. The actual endpoint admissibility requirements can only shrink this room.

## 3. The interval proof

**HOLDS on the convergence domain.** For the six-strand coefficient the finite ordinary, marked and residue columns before the root factor are $168,24,36$. For example, the ordinary raw count $184$ loses 16 reversals, the residue count $52$ loses 16, and the marked count $24$ loses none. The short caps and the collision caps preserve these values. Subtracting $48x^6$ thus leaves positive coefficients $288$ and $24$ in the two columns used for $U,C$. The exceptional ordinary coefficient in $J$ is $168-24=144$ before its minimum. All other coefficient subtractions in the rays are legitimate by row 2178's `tailSubtractions`. Each candidate in a minimum is nonnegative and nondecreasing in $x\ge0$ and each terminal multiplier. Their pointwise minimum has both properties.

On the entire grid $x\le215191/10^6<1/4$, so $12x^2<1$. The derivative of $4x^4-32x^6$ is $16x^3(1-12x^2)$. This gives the requisite increase as well as positivity. The weaker check $8b_i^2<1$ in `gridChain` gives positivity alone. The geometric sum $1/(1-2U)$ increases **while $2U<1$**.

For any proposed witness on $[a_i,b_i]$, first require $2U(x;T)<1$. Then $2U(a_i;1)\le2U(x;T)<1$, and
$$
 P(x;T)\ \ge\ P(a_i;1)\ >\ c_{\max}(b_i)\ \ge\ c_{\max}(x)\ \ge\ c .
$$
This contradicts $P+b<c$. The same argument works with separate terminal factors that dominate the respective unit terms. If $2U(x;T)\ge1$, the witness already fails the summability test. The unqualified sentence “$P(x;T)>c_{\max}(x)$ for every $x,T$” **fails** across the pole. The rational expression beyond the pole has lost its meaning as a geometric price. The kernel only compares prices at the **left** endpoints. Below $r_{\rm lo}$, the Bessel bound and the nonnegative charge force $x\ge re^Y>r_{\rm lo}$. This is a fugacity floor. At and beyond the top, monotonicity of $U$ alone gives $2U(x;T)\ge2U(215191/10^6;1)\ge1$. No first-return pole is needed at either end.

The zero-step middle is the identity, with norm one and weight $x^0=1$. A nonnegative majorant of the full **normalized middle series** or its prefix containing $j=0$ must include it. Thus $T\ge1$ is forced in the factorization $d_rx^{2r}T$ used here. The terminal collision coefficient $d_r$ is itself an upper bound. A direct count of the two halves together, a different endpoint projection, or a sharper coefficient at $2r$ need not cost $d_rx^{2r}$.

**Independent fraction check.** The 27 pairs from `grid.txt` agree with the four lists embedded in Lean (7, 7, 7, 6). Every join matches and every left endpoint has $2U<1$. The smallest interval slack $P(a_i;1)-c_{\max}(b_i)$ is in $[41604,41605)10^{-12}$, on interval 10 starting at $210703/10^6$ (numbering from 1). The quoted $7.7\,10^{-5}$ is a different diagnostic, the smallest sampled $P(a_i;1)-c_{\max}(a_i)$, at $210921/10^6$. At the top $2U$ lies between 1.04871 and 1.04872. These decimal enclosures describe the independent arithmetic. The signs of the interval inequalities have row 2184's kernel receipts.

## 4. Removing the terminal and testing the patch

**`noTail` HOLDS for its stated point tests.** At $T=0$ the price is above the relaxed ceiling at $0.2100,0.2125$, and below it at $0.21005,0.2105,0.21243$. No continuous window endpoints or uniqueness of the window follow from these tests. The stated endpoints on the $10^{-5}$ search grid are exploratory. The scan uses only the $\rho_{\min}$ endpoint of the relaxed budget. The Lean comparisons use the maximum of both endpoints. The discarded shallower-depth scan supplies no obstruction for those depths. At $x=0.2105$ the two prices break down as follows (rounded from exact fractions).

| $T$ | $U$ | $Z$ | $U(H+32x^6)/(1-2U)$ | Residue term | $P$ |
|---|---:|---:|---:|---:|---:|
| 0 | 0.232813 | 0.00493111 | 0.00233082 | 0.00052880 | 0.00779073 |
| 1 | 0.246763 | 0.00496987 | 0.00264435 | 0.00058000 | 0.00819423 |

The ceiling is $0.00805610$ to eight places. `noTail` certifies that the positive slack at $T=0$ is below $3/10^4$ and the unit increment exceeds $4/10^4$. **FAILS** if “the finite tables use the whole room before any tail” means the interior $i<r$ sums already exceed this ceiling. The point $x=0.2105,\ T=0$ is the certified counterexample to that reading. **HOLDS** if “finite” includes the collision charge at $i=r,\ j=0$ in every retained terminal: setting every $j>0$ contribution to zero still fails globally. The free first walk times the prescribed-mark supremum is expensive. The certificate tests the sum of three terms and gives no necessity to change that particular product. Sharpening some other part sufficiently could also change the outcome.

**`patchWindow` HOLDS for the scalar ratio.** With $A=617/1000,\ B=964/1000$, it evaluates
$$
 \frac{2B(x+x^3)+2Ax^2+2x^4}{1-x^4}
 \left(1+\frac{4x}{1-x}\right).
$$
The signs relative to one are $-,-,-,+$ at $r_{\rm lo},\,21/100,\,2105/10^4,\,2107/10^4$. Its positive series makes it strictly increasing on $0<x<1$. The last two points bracket the scalar crossing.

**FAILS as a derivation of the quoted open-path constant 59 at the bottom point.** Row 2182 also needs the two-adjacent-run inequality from `ym4d-walk85b-repair/Patches.lean`. At $x=r_{\rm lo}$, write $p=1-x^2/(1+x^4)$, $v=p^2+(1-p)^2$, $\gamma=144/169$. Here $p>45/47$ by substitution, so $v>2029/2209$ by monotonicity for $p>1/2$. Direct rational comparisons give
$$
 (2029/2209)^3>774/1000>(241/250)^7.
$$
Since $0<v<1$ and $\gamma<6/7$, these imply $v^\gamma>v^{6/7}>B^2$. In the case of two adjacent exits and no opposite exit the visit exponent $(3a+2b-4)_+/2$ is zero. Hence the required scalar factor bound fails there. **GAP** for the actual mass bound 59 from the cited inputs. The failed scalar inequality invalidates that evaluation of the discounted row sum. Finiteness of the actual prescribed-mark mass at the smaller fugacity still follows by positive-coefficient comparison with row 2182's verified larger $z_f=0.2101$, where its bound is 489. The K3 uses only the price-floor calculation, independently of this patch diagnostic.

## 5. What the K3 permits the lead to rule out

**HOLDS.** At $|\beta|=17/20$, on the row-2165 bare Wilson SU(2) comparison (even rectangular four-tori, minimum period 26, prescribed signs and row-2159 forest gauges), no positive trial fugacity and charge give a witness with all of the following properties:

1. The penultimate-residue chain uses the on-file ordinary, marked, residue and short-peak tables, their stated winding and collision caps, the stated minima and half-depths $(29,24,24)$.
2. Each terminal still charges at least its unit $d_rx^{2r}$, including a split marked tail with this property. The geometric chain requires $2U<1$.
3. The planted price must fit $P+b<c$ with $b\ge0$, and $re^Y\le x$ with the row-2182 charge and its on-file visit and cube assumptions, or a larger nonnegative exponent under the same comparison. This includes row 2178's $\kappa c$.

Changing only the $j>0$ middle bound within this family cannot succeed. Other half-depths with their own honest tails, sharper or deeper finite tables, a new charge, a changed chain factorization, a joint or non-chain price, and other activity systems remain open. In particular the interval result does not force the next proof to use a non-chain price. A floor on this specified numerical upper bound supplies no lower bound on the true block mass. FINISH rule 13(g) therefore gives K3 and no K1. The established strong endpoint remains $812812054/10^9$.

## 6. Lemma P

**HOLDS for the displayed sector.** Use the exact block weight $W_x$ in row 2182's “First unproved step” with $x=21/100,\ t_0=1+(17/20)^2/24$. The proof uses four inputs. The torus corner bound counts minimal binary cycles through a face. Selected-link connectivity gives $h_0\le D+1$. The fixed-profile labelled pairing bound includes the power and copy divisors. The piece-tree induction handles either kind of physical root. Row 2182 proves these in its falsifier and “Pairings and the winding loss in the piece estimate.” Row 2183 §§1,7 checked those arguments. The corner sum contributes at most $6z_c$ for a rooted binary piece and the double face at most $6z_c^2$. Each $k$-strand piece offers at most $k$ selected attachment vertices. Ordered child lists costing at most $(1-b)^{-1}$ per vertex give the tree criterion $v/(1-b)\le z_c,\ \delta(6z_c+6z_c^2)<b$.

With the row-2184 constants $q=\eta v/x=385947/350000>1$, $b=1/50,\ \delta=1/88,\ \eta=999/1000,\ z_c=2366/10^4,\ v=2318/10^4$, `pieceSector` verifies these inequalities and the corner threshold. At a fixed face-multiplicity profile $K,D$ are fixed. Skip empty sectors, and let $m_*=\lfloor(K-55D-46)/15\rfloor$. The restricted pairing sum costs at most $4^{m_*}(\sqrt5\,t_0)^Dx^K$. Using $4\le q^{15}$, $\sqrt5\,t_0\le203\delta$, $203\le q^{55}$, $88\le q^{46}$, one gets
$$
 4^{m_*}(\sqrt5\,t_0)^D x^K
 \le q^{K-46}\delta^D x^K
 \le \eta^K v^K\delta^{D+1}
 \le \eta^K v^K\delta^{h_0}.
$$
A deterministically chosen multiset of pieces gives back its face multiplicities, so summing the tree majorant charges each profile and does not omit pairings. For $K>N$ pull out $\eta^N$. The rooted sum is at most $b\eta^N$. At $N=15000$, $\eta^{1000}\le1/2$ gives $b\eta^N\le1/1638400<10^{-6}$. Only the constants in this argument are kernel-checked by `pieceSector`.

The claim that the displayed sector contains *all* earlier paid sectors is stronger. For example, tile an allowed $124\times124$ coordinate two-torus by the $2\times2$ squares of row 2182, fixing the other coordinates. Start with a patch in its two selected directions and translate its centre by even steps along those directions, preserving the colours. Put one four-step square walk at each centre. Its complementary mark is the eight-link perimeter. Across each common tile side the two neighboring choices must agree for the total mark to vanish, so the full connected tiling is a minimal zero-mark multiset. The four selected links incident to each centre occur just once, and different centres use disjoint selected links. Thus $K=124^2>15000,\ m=K/4,\ D=0$. This block was already paid by the many-walk bound and violates $15m+55D+46\le K$. More generally a bound on $h_0$ alone cannot substitute for an upper bound on $D$ using $h_0\le D+1$. Within the earlier remainder $18m<K$, the cases $D\le K/4096$ do lie in Lemma P for $K>15000$, since $15m+55D+46<(5/6+55/4096)K+46<K$. The old sectors may still be used alongside Lemma P. Neither this inclusion issue nor the patch-factor failure is a counterexample to the target KP inequality.

## The ten statements and the independent arithmetic

| Statements in `ym4d-walk85c/Walk85c.lean` | What the propositions say |
|---|---|
| `copyCheck` | $10^{-12}<c-P(x,T_{78})-x^{14}<2\,10^{-12}$ at row 2178's witness. |
| `roomBasics` | $s/[4(1+s^2/24)]=2040/9889<r_{\rm hi}<2064/10^4$, and $\rho_{\min}<687/1000$. This is rational arithmetic on the endpoints. |
| `floor0`, `floor1`, `floor2`, `floor3` | All 7, 7, 7, 6 left-price/right-ceiling comparisons, respectively, with $T=1$. |
| `gridChain` | Length, end values, exact adjacency, positive interval widths, $8b_i^2<1$, and $2U(b_{26};1)\ge1$. |
| `noTail` | Five pointwise signs and the two bounds on slack and unit cost in §4. |
| `patchWindow` | Four signs for the displayed rational scalar ratio. |
| `pieceSector` | Corner, tree, square of the pairing bound, three powers of $q$, $1/\delta=88$, and the two terminal decay comparisons in §6. |

All ten match in this arithmetic scope. The on-file `ym4d-walk85c/lean.out` records success in Lean 4.36.0, `decide +kernel` and the printed axioms `propext`, `Classical.choice`, `Quot.sound` for each theorem. No compiled evaluator or `sorry` is used. Kernel replay is assigned to the lead and was skipped here. The lattice interpretation, Bessel bounds, monotonicity, scope of the obstruction and application of the piece lemmas are written steps.

`ym4d-walk85c-check/check.py` reads the three return columns from `ym4d-e85/returns.tsv` and the four short tables from `ym4d-walk45-lean/Tables.lean`. It compares every literal with row 2184 (including odd-length zeros), builds the collision sums by two successive convolution recurrences, and evaluates the finite prices by Horner's rule. It imports no pricing or grid-generation code. `ym4d-walk85c-check/check.out` records outward decimal enclosures computed by integer division of exact fractions. At the row-2178 witness the slack is in $[11014,11015)10^{-16}$. At row 2182's own witness, just substituting the single full marked tail changes the slack from $[2840,2841)10^{-16}$ to approximately $-8.52474\,10^{-5}$. This independently distinguishes the two implementations. The script reproduced every arithmetic test under the numeric lock. The sandbox declined the requested scheduling-priority change and the calculation completed at the available priority. Its output is a cross-check. The existing kernel propositions and the written arguments carry the proof.

VERDICT: K3 holds for the row-2178/2182 penultimate-residue chain at 17/20 with the on-file tables and caps, half-depths (29,24,24), every normalized middle T >= 1 (including the split marked tail above its unit floor), every fugacity, and row 2182's charge or larger under the same assumptions; K1 none; Lemma P holds; new endpoint none

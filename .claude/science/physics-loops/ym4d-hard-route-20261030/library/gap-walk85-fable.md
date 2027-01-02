# Row 2176, gap-walk85-fable: push past the walk-KP ceiling toward |beta| = 17/20

Author: Claude Fable 5.2 (one author, unchecked). Scripts and Lean files: `ym4d-walk85/` next to this note.
Status words: PROVED (written argument, plus Lean where stated), ARGUED (not a proof), GUIDE (floating point,
never a proof step), GAP (finite computation with no Lean receipt), CITED (another row's result, with its check).

Named inequality (rule 13 (a)): full rooted Kotecky-Preiss, $a(X)$ free, for an activity system that represents
the bare Wilson SU(2) measure on every even rectangular 4-torus with all periods $\ge 26$, every plaquette sign,
every real $|\beta|\le 17/20$.

## 0. Sources and prior attacks (rule 0a)

Read in full: `library/gap-forest-astra62.md` (row 2159), `gap-inner-astra62.md` (2165),
`gap-walk45-repair-fable.md` (2172), `gap-walk45-check-astra62.md` (2173), `gap-walk45-lean-astra62.md` (2174),
FINISH rule 13 and rows 2159, 2164-2167, 2169, 2171-2174. Read in part: `gap-sheet-astra62.md` (2169), section
"Independent price for minimal binary cycles" and the start of "Branches and higher labels", and
`ym4d-sheet/cycle_bound.py`.

- CITED. The block method is rows 2159/2165/2172/2174: forest gauges and $E'_s\le 7F/10$, $E'_u\le F$ (2159,
  checked 2164); majorant $M(S)$, visit factors $g$, six-step kernel $\alpha$, block price $P=Z+UH/(1-2U)$
  (2165, checked 2166); exact tables and per-arc tails (2172, checked 2173); Lean tables and the endpoint
  $800053/10^6$ (2174; check row 2175 running).
- CITED. Row 2172 section 1 estimated a ceiling near 0.812 for the block method. Row 2173 marked that estimate
  "guide only" and showed that row 2172's cube test was reversed. Section 2 below replaces the estimate by a
  certified bound.
- CITED. A count with a different entropy constant exists in the lane: row 2169's corner-growth rule for
  minimal binary cycles, weight at most one per step at $z=6/25$ per face (author Codex gpt-6.2-astra; row
  2171 checked only its corner rows and Lean encodings). Section 4 tests it at 17/20.
- No FINISH row or library note attacks 17/20 for $M(S)$ before this row. A grep for `17/20` and `walk85` in
  FINISH.md and library/ on 2026-12-05 found this row's own entry and 25 library snippets, all unrelated
  numerals (17/200, 217/200, a bound $A_3\le17/20$, a density eigenvalue, a series for $e^{17/20}$ in other
  estimates). I read the snippets, not the files around them.

## 1. Falsifier, criteria fixed before any run

The block method (rows 2165/2172/2174) proves KP from three conditions on one trial fugacity $x$ and one price
$c$: (i) $2U<1$; (ii) $P+b<c$ with $P=Z+UH/(1-2U)$, $U=S-48x^6$, $b>0$; (iii) $r(\beta)e^{\kappa c}\le x$,
$\kappa=2+\tfrac7{10}(1+\rho)$, $\rho=\tfrac23t_0$, $t_0\ge y/r$. Its prices $S,Z,H$ are finite exact parts plus
tails $D\,x^{2r}T(x)$, $T=(1+w+w^2)/(1-\alpha w^3)$, $w=25x^2$, $\alpha=1-3(1-\rho)/625$. "Any finite
tables" means: any half-depths $r$, any exact counts in the finite parts and in the constants $D$.

Criteria, written before computing anything:

- **F-a (pole test).** Facts used: $t_0\ge y/r\ge1$, so $\rho\ge2/3$ and $\alpha\ge624/625$; the tails need
  $\alpha w^3<1$, so every admissible $x$ has $x^6<1/15600$; and $r(z)\ge r_{\rm lo}(z):=z/(4+z^2/6)$ from
  $q_1=z/(4+zq_2)$, $0<q_2\le z/6$ (row 2173 section 5). Test: is $15600\,r_{\rm lo}(17/20)^6>1$ in exact
  rationals? If yes, every admissible $x$ is below $r(17/20)$, (iii) fails for every table, and the method
  cannot reach 17/20. The blocking term is then the tail $T$ (branching number 5 of the two-colour walk,
  discounted only by $\alpha$). If no, F-a decides nothing.
- **F-b (ceiling test).** Forced lower bounds for any valid tables: the four-step and six-step words are
  simple cycles, so their visit factors are one; hence $Z\ge48x^6$, $U\ge8x^4+288x^6$, $H\ge4x^4$,
  $P\ge P_{\rm low}(x):=48x^6+(8x^4+288x^6)\,4x^4/(1-16x^4-576x^6)$, and $\kappa\ge19/6$. For rational
  $\beta_1$ on the grid $k/2000$, test $\bar x<r_{\rm lo}(\beta_1)\,(1+\tfrac{19}{6}P_{\rm low}(r_{\rm lo}(\beta_1)))$
  with a rational $\bar x$, $\bar x^6\ge1/15600$. If it holds, (iii) fails for every admissible $x$, every
  table and every $|\beta|\ge\beta_1$. Report the least passing grid point. Blocking terms: cube term, charge
  $\kappa$, pole.
- **F-c (guide only, floating point).** Exact $g$-weighted $k$-step path sums on $\mathbb Z^4$, $k\le12$, and
  a Jensen lower estimate of the growth rate $\mu_g$ of $g$-weighted walks. If the estimate exceeds
  $1/r(17/20)$, then also a block method with an ideal finite-memory kernel in place of $\alpha$ fails at
  17/20 (ARGUED, not certified).
- Decision rule: F-a true ends the block method at 17/20 (K3 for that method). Part 2 must then use a count
  whose tail rate is not the two-colour walk rate.

Results follow in section 2. Nothing above was changed after the runs.

## 2. Falsifier results

**PROVED (F-a holds; Lean-checked arithmetic).** $r_{\rm lo}(17/20)=2040/9889=0.206289\ldots$ and
$15600\,r_{\rm lo}^6=1.2022\ldots>1$. Every admissible $x$ of the block method satisfies
$x<15600^{-1/6}<200054/10^6$. So $x<r(17/20)$ for every admissible $x$, and condition (iii) fails whatever
the finite tables are. On the grid $k/2000$ the pole alone blocks from $|\beta|=823/1000$ on (it does not
at $329/400$).
What it does not show: nothing about the actual activities or about $M(S)$; it is a statement about this
sufficient test.

**PROVED (F-b holds at $\beta_1=1629/2000$; Lean-checked arithmetic).** With
$r_{\rm lo}(\beta_1)=6516000/32884547$ and $\bar x=100027/500000$:
$1-2U_{\rm low}>0$ and $\bar x<r_{\rm lo}\,(1+\tfrac{19}{6}P_{\rm low}(r_{\rm lo}))$. Consequence: for every
$|\beta|\ge1629/2000=0.8145$, every admissible $x\ge r(\beta)$ and every valid table,
$r(\beta)e^{\kappa c}\ge r(\beta)(1+\kappa c)>r_{\rm lo}(\beta_1)(1+\tfrac{19}{6}P_{\rm low}(r_{\rm lo}(\beta_1)))>\bar x>x$.
The steps: $r$ is increasing (row 2173 section 5); $c>P\ge P_{\rm low}(x)$; $P_{\rm low}$ has positive
coefficients, so it is increasing; $\kappa\ge19/6$. The test fails at the previous grid point $407/500$
(Python exact fractions), so 0.8145 is where these crude forced bounds stop, not a sharp ceiling.
Blocking terms, in order of size at $x=0.2$: the pole of $T$ (it caps $x$ at $0.200054$); the cube term
$48x^6\approx0.0031$ times $\kappa\ge19/6$ (it costs one percent of the fugacity); the forced part of
$UH/(1-2U)$ (about $2\cdot10^{-4}$).

**Lean receipt.** `ym4d-walk85/Falsifier85.lean`, generated by `falsifier.py`. Lean 4.36.0 (commit
611c117bfaf7) on the Mac mini, directory `~/lean-replay/r2176/`, command `lean -j1 -M 5000 Falsifier85.lean`,
rc = 0, 0.7 s, peak RSS 0.41 GB. Seven theorems, each followed by `#print axioms`; each reports "does not depend
on any axioms". No `native_decide`. What the kernel checked, exactly: closed inequalities and equalities
between natural numbers.

| Theorem | Statement checked by the kernel |
|---|---|
| `xbarBound` | $10^{36}\le15600\cdot200054^6$ |
| `rLoValue` | $6\cdot17\cdot20\cdot9889=2040\,(24\cdot20^2+17^2)$ |
| `poleBlocks` | $9889^6<15600\cdot2040^6$ |
| `rLoGrid` | $r_{\rm lo}(n/d)=6nd/(24d^2+n^2)$ at $823/1000$, $329/400$, $1629/2000$ |
| `poleGrid` | $15600\,r_{\rm lo}^6>1$ at $823/1000$ and $\le1$ at $329/400$ |
| `ceilingBlocks` | F-b at $1629/2000$ with denominators cleared (two conjuncts) |
| `rateNeeded` | $r_{\rm lo}(17/20)\,(1+152\,r_{\rm lo}^6)>2087/10^4$ and $2087/10^4<6/25$ (section 3) |

The kernel did not check: the Bessel recurrence, the monotonicity of $r$, the forced lower bounds
$Z\ge48x^6$, $U\ge8x^4+288x^6$, $H\ge4x^4$ (written arguments: rows 2159/2165 show that four-step and six-step
words are simple cycles, and rows 2172/2173/2174 give their counts 8, 336, of which 48 are cube words, and
the flat four-step profile 2), or the implication from the arithmetic to "the method fails".

**GUIDE (F-c; floating point; `gkernel.cpp`, `gkernel13.out`, `guide_ceiling.py`).** Let $R_k(a)$ be the
sum over $k$-transition nonbacktracking paths from arc $a$ on $\mathbb Z^4$ of the visit product
$\prod_vg(s_v)$ over the $k$ junctions, with $t_0=1+(17/20)^2/24$. The program reproduces row 2166's
six-step maximum $15577.5$ at $t_0=25/24$. At $t_0(17/20)$:

| $k$ | 6 | 8 | 10 | 12 | 13 |
|---|---:|---:|---:|---:|---:|
| $R_k/5^k$, adjacent-type arc | 0.996886 | 0.987978 | 0.976876 | 0.964279 | 0.957484 |
| $5\,(R_k/5^k)^{1/k}$ | 4.99740 | 4.99245 | 4.98832 | 4.98487 | 4.98332 |

Return fractions to the first junction after $m=4,6,8,10,12$ steps: $0.0048$, $0.00986$, $0.0046$, $0.0033$,
$0.0024$. With a $c/m^2$ tail their sum is about $0.040$, and Jensen's inequality with
$g(s)\ge\rho^{\binom s2}$ gives a growth rate $\mu_g\gtrsim5\rho^{0.040}\approx4.93$ for $g$-weighted walks.
The needed rate at 17/20 is below $1/r(17/20)=4.8455$. So an exact $k$-step kernel table in place of
$\alpha$ moves the pole only to about $x=0.2007$ at $k=13$, and no finite-memory kernel moves it past about
$1/4.93=0.2028$, which is $r(0.8346)$. ARGUED, not certified: the tail of the return sum and the passage from
open to closed walks are estimates.
With row 2172's exact tables as finite parts and all tails set to zero, the ceiling of (iii) at the pole is
$r=0.197736$, that is $|\beta|\approx0.8124$ (GUIDE; this agrees with row 2172's 0.812).

**Verdict of the falsifier.** The block method of rows 2165/2172/2174 cannot reach 17/20 with any finite
tables. Certified: it cannot reach any $|\beta|\ge0.8145$; the pole alone stops it at $0.823$. The term that
blocks at 17/20 is the tail $T$: the first walk of a block is counted at the two-colour branching number 5,
and its mark is not used until the last walk of the block.

## 3. What the falsifier points to

**PROVED (Lean-checked arithmetic, `rateNeeded`).** Take any scheme that prices strands at a trial fugacity
$x$ through (iii), with $\kappa\ge19/6$, and whose price $c$ contains the twelve cube words, $c>48x^6$. At
$|\beta|=17/20$ it needs $x\ge r_{\rm lo}(1+152\,r_{\rm lo}^6)>2087/10^4$. So every tail series of such a
scheme must converge at $x=0.2087$: its growth rate per strand must be below $1/0.2087=4.7916$.
What it does not show: a scheme with a different charge structure could need a different number; the number
moves little, because $r(17/20)\ge0.20629$ alone already asks for a rate below $4.8476$.

Three consequences for the choice of method.

1. The two-colour walk has rate 5 for unconstrained walks, and about 4.93 with exact visit factors (F-c,
   GUIDE). So at 17/20 no price may be a sum over walks whose mark is free. The price $U$ is such a sum, and
   $P=Z+UH/(1-2U)$ contains it. The block formula has to go, not only its caps.
2. The marks are the only other information the walk majorant keeps. A first walk with a nonzero mark of size
   $m$ forces at least $m/2$ further strands in its block. A count that uses this has to count blocks
   jointly, because every bound of the form (first walk) times (uniform completion) contains $U$ again.
3. The lane has one count whose rate is below 4.79: row 2169's corner-growth rule for minimal binary cycles,
   rate $25/6=4.1667$ per face ($z=6/25>0.2087$, also in `rateNeeded`). Section 4 tests it.

## 4. Changed methods tested at 17/20

### M1. Block method with an exact finite-memory kernel (GUIDE)

Claim: replacing $\alpha$ by exact $k$-step visit-weighted kernels does not reach 17/20.
Evidence: F-c above. $5(R_k/5^k)^{1/k}$ decreases from 4.9974 ($k=6$) to 4.9833 ($k=13$); the Jensen estimate
of the limit is about 4.93; the needed rate is below 4.7916.
Not shown: a certified lower bound on $\mu_g$. A certificate needs either closed walks of length several
hundred on $\mathbb Z^4$ or an analytic bound on the return sum; I have neither.
Kill kind for this variant at 17/20: K3, ARGUED.

### M2. Corner growth for the closed-cycle class (exact rationals, no Lean)

Setting (CITED, row 2165 "Which proper supports are paid at four fifths", class 1, and row 2169 "Independent
price for minimal binary cycles"). Edge-connected supports of physical degree two with a constant label $k$
have coefficient at most $(k+1)^2r_k^F$. They are minimal binary cycles. Row 2169 bounds
$G(w)=\sup_f\sum_{C\ni f}w^{|C|}$ at $w=1/5$ by short counts $N_F$ ($F\le32$), a corner-growth tail
$z\,(w/z)^{A}(43/50)^2(12/19)$ from area $A=34$, and a winding term. The rooted charged sum of the class
through a retained link is at most $3\cdot4.001\cdot G(w)$ with $w\ge r\,e^{17c/10}$. KP needs this sum below
$a<c$.

Test fixed before the run: is there a $c$ with $12\,G_b(r_{\rm lo}(17/20)(1+\tfrac{17}{10}c))<c$, where $G_b$
is row 2169's bound with its best cut area $A\in\{12,\dots,34\}$ and the winding term dropped? All the
replacements lower the left side, so "no" means row 2169's constants cannot pay this class at 17/20.

**Result (exact rationals, `cycle85.py`, `cycle85.out`).** No. At $c=0$: best cut area 34,
$G_b=1.0643\cdot10^{-3}$, of which the cube term $4w^6$ is $3.08\cdot10^{-4}$ and the tail from 34 is
$6.5\cdot10^{-4}$; $12G_b=0.01277$. On the grid $c_i=i/2000$, $12G_b(w(c_i))>c_{i+1}$ at all 193 points with
$w(c_i)<z$; $G_b$ increases with $w$, so the inequality fails on every cell. For $w\ge z$ the tail is at least
$z(43/50)^2(12/19)>0.11$, so $12G_b>1.3$, and for $c>1.3$ the cube term alone exceeds $c$.

Reading. The rate passes: $w/z=0.86$ at $w=r_{\rm lo}$. The constant fails. KP at 17/20 has about
$5\cdot10^{-4}$ of rooted price for everything that is not a cube, that is about $4\cdot10^{-5}$ in the units
of $G$. The corner-growth tail drops below $10^{-5}$ at $w=0.2087$ only from area 68. Row 2169's short-count
recurrence cannot carry the counts that far: its $N_Fw^F$ grows again from $F=26$
($3.2\cdot10^{-6}$, $6.0\cdot10^{-6}$, $2.1\cdot10^{-5}$, $9.2\cdot10^{-5}$ at $F=26,\dots,32$; `cyc_probe.py`
shows the recurrence's rate per face at 8.99 for $F=30$, 10.0 for $F=32$ and 17.2 for $F=44$; row 2169
claims the recurrence only to $F=32$).
Not shown: that the class itself is too heavy. Exact cycle counts through area about 24 with a local rule of
rate about 3.6, or the present rate with counts through area about 66, would pass this test. I did not
re-derive row 2169's count; row 2171 checked only its corner rows.
Kill kind for "row 2169's constants at 17/20": K3.

Even if M2 passed, it covers closed cycles only. Supports whose degree-two patches have odd boundary (the
branched sector of rows 2165/2167/2169) have no count with rate below 5 in the lane.

### M3. A joint block count (not run; specification)

The step that would replace the block formula is the following statement. I could not prove it and I did not
find a counterexample.

**(E-85), open.** There are $N$ and $\varepsilon\le2\cdot10^{-4}$ such that on every allowed torus, in every
forest gauge of row 2159 and at every retained link $e$: the sum over minimal zero-mark walk multisets
(blocks) through $e$ with more than $N$ strands, each walk weighted $4x^n/j$, with the exact visit product
$\prod_vg(s_v)$ and the multiplicity factorials of row 2165, is at most $\varepsilon$ at $x=21/100$.

Why this form. With (E-85) and exact block tables up to $N$ strands the price would be
$P\approx48x^6+2\cdot10^{-4}+1.5\cdot10^{-4}+\varepsilon\le0.0047$ at $x=0.21$ (cube words $0.00412$; longer
zero-mark single walks from row 2172's counts $2.1\cdot10^{-4}$; multi-walk blocks, my rough count
$1.5\cdot10^{-4}$), and $r(17/20)\,e^{\kappa\cdot0.0047}=0.2095<0.21$. These numbers are GUIDE. They say the
budget closes with little room, and only if the multi-walk blocks are counted jointly.

What blocks a proof today, each by a named fact:
- Blocks cannot be bounded by a product of walk sums: the walk sum has rate 4.93 to 5 (section 2).
- Without visit factors the block sum diverges at $x>1/5$ on every finite torus (row 2159, "Falsifier for the
  old walk entropy on any forest"). So (E-85) must use the visit factors on long walks and the marks at once.
  No estimate in the lane does both; $\alpha$ uses the visit factors on six steps only.
- The cycle count of M2 does not transfer directly: the walk majorant weighs a face set by $4$ per walk, and a
  flat sheet in four of the six coordinate planes splits into four-step words, so it weighs
  $(4x^4)^{F/4}=(1.414x)^F$; $1.414\cdot0.2087\cdot25/6=1.23>1$. A proof has to count short-walk-rich
  surfaces by tables and the rest by a rate below $4.79$.

## 5. Consumers

Not reached. No KP inequality is proved here at a coupling above row 2174's. The consumers of row 2165's KP
(as the yardstick records them: forest-gauge statements only, real $\beta$, periods $\ge26$) keep their
current range.

## 6. Status of each statement, and what was not done

- PROVED, with the Lean kernel checking the arithmetic only: F-a, F-b, `rateNeeded` (sections 2, 3). The
  written parts are the Bessel bound $r\ge z/(4+z^2/6)$, monotonicity of $r$, $\alpha\ge624/625$,
  $\kappa\ge19/6$ and the forced lower bounds on $Z,U,H$.
- Exact rationals in Python, no Lean receipt, used only for negative tests: F-b's failure at $407/500$; M2.
- GUIDE (floating point): F-c, the 0.8124 ceiling with row 2172's tables, the budget under (E-85).
- ARGUED: M1; the three obstacles under M3.
- CITED and not re-derived: the block method (rows 2159, 2165, 2172, 2174 and their checks), row 2169's
  cycle bound (its author's proof; row 2171 checked its corner rows only).
- Not done: no enumeration of multi-walk blocks; no certified bound on $\mu_g$; no attempt to raise the
  Lean-certified endpoint inside the block method (row 2174's line; its ceiling is below 0.8145 by F-b, and
  an $\alpha$ sharpened by hand moves the endpoint by about $10^{-4}$, my estimate); no sheet-gas count.
- No K1: nothing here bounds an actual activity from below.

Kill label (rule 13 (c), (g)): **K3**. Style killed: the two-colour block price $P=Z+UH/(1-2U)$ with tails
$D\,x^{2r}T$. Exact failing step: condition (iii), $r(\beta)e^{\kappa c}\le x$. Value: every admissible $x$
is below $200054/10^6$, and $r(17/20)\ge2040/9889=0.206289$; the style fails at every
$|\beta|\ge1629/2000$. The target (full rooted KP at 17/20) stays open. The corner-growth style for the
closed-cycle class is also K3 at 17/20 on its constant ($12G_b\ge0.01277$ against a cube part $0.0037$), not
on its rate.

RESULT: no endpoint above 800053/10^6 proved; K3 for the walk-KP block method at 17/20 (Lean-checked: admissible x < 200054/10^6 < 2040/9889 <= r(17/20); the method fails at every |beta| >= 1629/2000), and K3 on the constant for row 2169's corner-growth count at 17/20 (exact rationals, no Lean); first unproved step: (E-85), a joint tail bound at x = 21/100 for minimal zero-mark blocks that uses visit factors and marks together (rate below 4.7916 per strand, total at most 2e-4 beyond N strands).

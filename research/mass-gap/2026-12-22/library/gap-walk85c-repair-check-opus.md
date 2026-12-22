# Row 2187: check of row 2186 (gap-walk85c-repair-astra62)

Checker: Claude Opus 5.5 (Claude Code subagent). Lane clone, read only. No Lean run. Python checks in
`ym4d-walk85c-repair-check/` beside this file.

## Progress log
- Read the brief, the row 2186 note and all files in `ym4d-walk85c-repair/` (8 .lean, replay.py, extended.py,
  short_guide.py, receipts.txt).
- Read context: row 2182 note, my row 2183 report, row 2178 note, rows 2184/2185 notes, FINISH rows 2183, 2186, 2187.
- Scripts (own code unless stated): `geom.py` (my row-2183 colour-formula geometry), `heat.py` (five-image return
  tables), `theirs.py` (replays the lane's `propose` arithmetic on the lane board, for comparison only),
  `pending14.py` (exact $\mathbb Z^4$ pending DP), `born257.py` (lane-style birth bound on the 257-fold with my
  geometry), `price86.py` (exact-rational price from the note formulas), `sectors86.py`, `firstprice.py`,
  `short86.py` (short walks and mark classes), `perim.py` (perimeter independence by $\mathbb F_2$ rank),
  `ld.py` ($L_d$ sanity), `loadbearing.py`, `thin.py`. Outputs are the matching `.out` files.

---

## 1. Short physical marks and refunds: HOLDS

- Own enumeration on $\mathbb Z^4$ (`short86.py`). There are 2 flats through a selected link and 4 through a
  complementary link. Each flat mark is its 8-link perimeter, and the 4 marks are distinct. No six-step mark equals
  a flat mark. Every six-step closed word has 6 distinct selected vertices.
- At a selected root there are 84 unoriented six-step words: 168 rooted oriented words, 12 cubes (24 rooted).
  At a complementary anchor there are 136 unoriented words: 336 oriented through-words, 12 cubes (48).
- Physical-mark classes at the anchor (not the hash): exactly **40** nonzero-mark walks pass the anchor once and
  are the only six-step walk with their mark. This matches the 40 size-two hash classes, so the hash lost nothing.
  At a selected root I count **24** walks with a unique six-step completion. The note's bound of 20 is valid.
  The double-counting argument for 20 is also correct.
- Price terms. $U$ and both sums defining $C$ have $x^4$ coefficient $8$. So the separated charge for "first flat,
  short last" is $8x^4\cdot32x^6+8x^4(4x^4-32x^6)=32x^8$. The true charge is $32\rho^4x^8$ at a complementary root
  ($4\times8\rho^4x^8$). At a selected root it is $16\rho^4x^8$ counted once, or $32\rho^4x^8$ with visit
  multiplicity, so the bound holds at both roots. For six-step first walks the coefficient $2\cdot168-48=288$ equals
  the actual normalized weight. Each walk $W$ is charged at least $32x^6$ for its short completion. When $\pi(W)=0$
  the charge is $4x^4\ge32x^6$, since the $C$ coefficient $2\cdot36-48=24$ covers the residue-zero walks. The true
  cost is at most $32x^6-4(1-\rho^6)x^6$, and $4\rho^6x^6$ for a unique-completion walk. This gives
  $1152(1-\rho^6)x^{12}+28\cdot80\,x^{12}$, at most $32x^6$ per walk in total.
- No double refund. The pair refunds act on two-walk blocks $\{F,F\}$ and $\{W,W\}$. The singleton refunds act on
  the one-walk blocks $\{F^2\}$ and $\{W^2\}$. These are different minimal blocks. $Z$'s $x^8$ and $x^{12}$
  coefficients are at least $2\cdot4$ and $2\cdot168$, because the discard subtraction removes only noncyclic words.
  Each refund subtracts at most the charged term. The total $-40(1-\rho^4)x^8-[1488(1-\rho^6)+2240]x^{12}$ equals
  Lean's `pairSaving + knownSaving`.
- All refunds are needed. Without them $c-P-b=-9.7\cdot10^{-5}$. Without $2240x^{12}$ alone it is $-9.5\cdot10^{-6}$.

## 2. Smoothing: HOLDS

- Suffix erasure, $L_d$ and Cauchy–Schwarz are correct. On $\mathbb Z^4$ (`ld.py`), $\sum_uF_d(v,u)^2=L_d$ exactly
  for $d\le8$ when $V$ is the exact return count. So the erasure map is a bijection there. $\max_uF_{2d}\le L_d$.
- $G_z$ is a sum over skeletons with fixed endpoints. Each skeleton weight is a product of reversal-invariant run sums
  and the factors $A^aB^b$. So $G_z(u,v)=G_z(v,u)$, and its column sums equal its row sums, which are at most the
  closed form. Revealing the prefix fixes a shift of the target mark. The junction constraints are dropped. Visits are
  split using the fact that $g$ decreases for $s\ge1$. The bound $\sum_{\rm prefix}z^{1+2d}G(u,v_0)\le z^{1+2d}L_dC_z$ follows.
- Numbers: $G(0.2104)=274.69$, $Q(1+4z/(1-z))=0.99174$, $M_z=0.943049<0.944$. The base-case table for
  $(a,b)\le12$ with $\gamma=12/13$ and $\rho_*=0.687$ has worst ratio $0.99998$ at $z=0.2104$, in the case $b=2$.
  Exact: $\mathrm{twice}(p)^{12}/B^{26}=0.99978$.

## 3. Perimeters with retention 12/13: HOLDS

- `perim.py` uses my own colour code. Every complementary link lies in exactly 4 perimeters, centred at $s\pm e_i$
  and $s+e_j\pm e_k$, with $i\ne k$. The type pairing $w=v+e_i+e_j-e_k$ is a fixed-point-free involution. I oriented
  the degree-two multigraph and erased one random $j(a)$-level per type. The kept perimeters had full $\mathbb F_2$
  rank on the tori $(4,4,4,4)$, $(4,6,4,8)$, $(6,6,6,6)$ and $(8,4,6,4)$, 3 trials each. Without erasure the rank is
  deficient, for example 960 of 1296. So the erasure is needed and it suffices.
- Written argument. Own erasure kills $\Delta_{a,\bar j(a)}$. The incoming edge arrives at the other selected axis,
  because the two incidences at a type are on different axes, also for a double edge. It kills $\Delta_{a,j(a)}$. So
  $f$ is constant on each 2-plane through the erased slice, and $f=0$. Retention is $1-1/p_{j(a)}\ge12/13$.

## 4. Ordinary returns through length 118: HOLDS

- **Own tables reproduce the lane's exactly.** `heat.py` uses my geometry, types $(v\bmod2,i)$ and cells
  $\lfloor v/2\rfloor$. Both the fifth-image $O_j$ and $W_j$ equal the lane's values for all $j<60$
  (`theirs.py`: `wrap == my W: True`, no index where `folded` differs). $O_j$ equals the exact $\mathbb Z^4$ return
  count for $j\le8$ (`ld.py`).
- Aliasing. $|d_i|\le j\le59$ and $2\cdot59<127$, so multiples of $p$ do not alias. $W_j$ is invariant under signed
  permutations, which is why mine matches. Every nonzero translate has some axis with $d_i\in p_i\mathbb Z\setminus0$.
- $o_j$: the discarded words are lift-closed and noncyclic, so the subtraction is valid. A fixed arc has at most
  $W_j$ nonzero-translate returns, so $o_j+6W_j$ is a uniform bound.
- Unequal lifts. Strip the common slot arc and the final arc (5 choices). Then the $k=0$ case gives a linear return
  of length $2(r-1)$ from the head of the slot. Each slot starts at a different link, hence the factor $6W$. Each
  $k\ge1$ adds $4\cdot5^{k-1}$ suffix choices and keeps the lift difference. This gives $30[\dots]$. The map is
  injective.
- Heat.lean. Each digit of the positive side is at most $36\cdot5^{118}<2^{288}$. The true new digits are
  nonnegative, so packed Nat subtraction has no borrow. The recurrence holds on the fold because the fold projection
  commutes with the lift recurrence.

## 5. Interpolation: HOLDS

The coefficients $a_n=d^{\rm mark}_{24}25^j\mathrm{ramp}(j)$, $n=48+2j<234$, do not depend on $v$. For each fixed
mark: $x^n-(x/z)^{234}z^n>0$ for $n<234$ and $\le0$ for $n\ge234$. With $p_n\le a_n$ and
$\sum p_nz^n\le M_z$ this gives $A(x)+(x/z)^{234}(M_z-A(z))$, whatever the sign of $M_z-A(z)$. Here
$A(z)=0.93086<M_z$ and $q(z)=1.0946>1$. In $Z$ the mark is 0. In $H$ it is the single mark fixed by the prefix, and
$H$ takes a supremum over that mark. The per-length sups below length 48 are summed separately. That is valid.

## 6. Wide pending returns: HOLDS

- Exact $\mathbb Z^4$ DP (`pending14.py`): $Q_{14}=1.6062811$ (square) and $1.4402817$ (parallel), so
  $\le1607/1000$. $Q_{10}$ reproduces 1997205 and 1682411.
- Exact first-return probabilities by $h=4..14$: square class 0.0048, 0.014656, 0.019233, 0.022436, 0.024677,
  0.026345; parallel class higher. The birth formula with exact counts gives 0.0048, 0.014656, 0.0192256,
  0.0224184, 0.0246540, 0.0263174, all at least the stated probabilities.
- Lane-style bound (`born257.py`, own geometry, $L=d_0+7d_1+19d_2+43d_3\bmod257$). The 257-fold is **not faithful
  at $n=12,14$**: 701812 vs 701740, and 13219092 vs 13186872. It is still an upper bound, which is all the note
  claims. All six first arcs pass. The thinnest margins are at $h=12$ ($8.6\cdot10^{-7}$) and $h=14$ ($6\cdot10^{-7}$).
- Releases. The counts behind $\min(2,(k-h)_+)$ and $(k-h_{\max})_+$ are lower than the possible numbers (2 and
  $k-h_{\max}+1$), so they are valid. Shorter horizons only lower the scores. For $h\le14$ the period 26 rules out a
  second lift. $\mathbb E[\rho^IF_{i+1}]\le F_i-p_i$ follows as in row 2182. The switch at $j=20$ is a free choice.
- Removing the wide horizons gives $c-P-b=-3.2\cdot10^{-5}$, so they are load-bearing.

## 7. Price and KP: HOLDS (own exact rationals, all parts recomputed)

`price86.py` implements the note formulas. It reads `returns.tsv`, the row-2174 counts and **my own** length-118
tables, which are identical to the lane's.

| Quantity | Value |
|---|---|
| $U,\ Z,\ C,\ H,\ J$ | 0.1192937, 0.0037363, 0.0421928, 0.0018686, 0.0735362 |
| middle $T$, $q(x)$ | 229.853, 0.995469 |
| $M_z$, $A(z)$, marked tail at $x$ | 0.943049, 0.930857, $1.5382\cdot10^{-4}$ |
| refunds pair / known | $6.9945\cdot10^{-5}$ / $2.7209\cdot10^{-5}$ |
| $P$ | 0.00454585432 |
| $c-P-b$ | $2.0042\cdot10^{-9}$ ($>10^{-9}$) |
| $x\,E_{\rm lo}(Y)-r_{\rm hi}$ | $1.1599\cdot10^{-9}$ ($>5\cdot10^{-10}$) |
| $Y$; $2U$ | 0.010432; 0.23859 |
| $c-b-12h$ | 0.00160996 ($>0.0016$) |
| coefficients $(1+\rho)c-7w_s-w_u/2$, $2c-15w_u/2$ | $4.44\cdot10^{-3}$, $5.30\cdot10^{-3}$ |

- Price.lean encodes $0<2U<1$, $0<Y<1$, $P+b<c$, the footprint signs, $12h+b<c$, $x<z$, $8x^2<1$,
  $\rho\le0.687$, $q(x)<1$, `biasOK z`, `denom z > 0` and the Bessel inequality, with margins.
- FirstPrice witness: $c-P-b=4.35\cdot10^{-7}$ and Bessel slack $3.16\cdot10^{-6}$. It holds.
- Load-bearing: refunds, wide pending and the new tables all matter. With the row-2178 ordinary arm and the new
  middle, $U=0.281$.
- Extension. The prices are independent of $\beta$, using the ceilings $r(\beta_0)$ and $t_0(\beta_0)$. Refunds at
  $\rho(\beta_0)$ are lower bounds on the true savings at smaller $\beta$, so they are conservative. The KP
  conclusion and gauge transfer are as in rows 2182/2183.

## 8. 17/20 sectors: HOLDS

- Sparse sector. Lean's $\gamma=12/13$ factor table holds: $2^{-\gamma}=0.52738\le0.5274$ and
  $\mathrm{loss}\cdot\rho/A^2=0.99945$. $G(0.21125)=3076.9<3200$ and $\delta\,{\rm closed}(z)=3.107\cdot10^{-5}<B_0$.
  Twelve oriented faces through either root give $12=2\times$ six slots, so $8f_i$ is right. Revealed faces,
  parallel steps and runs have $\le8$ slots, which covers child contacts. $\eta z'/x=1.005433$, so the
  threshold is $m/K\le1/2806$, which covers $1/2820$. $B_0\eta^{15000}=7.8\cdot10^{-7}$.
- Dense sectors. $s/(1-2s)=10.105$ and $8.799$. $H_1^{32}=6.160<6.3$ and $H_1^{33}\rho^5=0.9959$.
  $H_2^{19}=2.5976<2.6$ and $H_2^{299}\rho^{40}=0.9898$. Costs are $3.07$ and $5.66$ per $10^6$.
  $19/2820+(299/40)(2/15)=1.0034>1$, so every $D\ge2K/15$ is paid. The remainder has $D<0.13288K$.
- Allocation. The residual is $124.63/10^6>124/10^6$, and `residualRoom` gives $43.08/10^6$. The first dense row
  contains $18m+25D/4\ge K$. The widePoleAtTarget value is $5t_{14}(2040/9889)=1.0258$.

## 9. Lean statements: HOLD

Each of the 8 files states what the note uses: Price (7), FirstPrice (6), Sector (5; `typePairs` matches my
geometry), Dense (3), Ordinary, Heat, WidePending and Windows. The `born`/`lower`/`upper` formulas, `smallLift`
over $[-7,7]^3$ with the least-residue $d_0$, the guard-bit maximum and the digit bounds are all as stated. The
receipt family counts sum to 430, and so do the axiom-set counts.

## Errors and loose statements (none changes a bound)

1. "First unproved step": "a price of $19/10^6$ on this smaller remainder would suffice". This is true but
   understates the room. The displayed target is the allowance, which exceeds $124/10^6$.
2. Line 98: the digit bound $36\cdot5^{120}$ is loose. $36\cdot5^{118}$ suffices. Harmless.
3. Line 21: a complementary link belongs to "at most four" patches. It is exactly four (`typePairs`).
4. Line 143: "at least 20" unique walks at a selected root. The actual count is 24. This is a valid lower bound.
5. The 257-fold is not faithful at lengths 12 and 14. The note correctly uses it only as an upper bound. "By the
   row-2174 symmetry" holds for true counts. The fold counts differ between arcs of the same class, as in row 2182's
   frame convention. All six arcs pass.
6. Thin exact margins: $c-P-b=2.0\cdot10^{-9}$, Bessel $1.16\cdot10^{-9}$, $M_z$ 0.94305 vs 0.944,
   $\mathrm{twice}(p)^{12}/B^{26}=0.99978$, $Q_{14}$ 1.60628 vs 1.607, birth margins $\sim6\cdot10^{-7}$,
   $H_2^{19}$ 2.5976 vs 2.6.

## Scope (not checked)

- I did not run Lean; the lead replays it.
- I cite these and did not re-derive them: row 2165/2159's forest identity, majorant and rooted exploration; row
  2178's collision identity, tilt winding bound $W_i$ and discard counts (row 2179); the Bessel bounds; and
  $E'_s\le7F/10$, $E'_u\le F$. I took the row-2174 Walk45 counts and `returns.tsv` as inputs.
- I did not check the repo-search paragraphs, the guide script output or the raw /tmp logs.

VERDICT: HOLDS at 816009490/10^9; 17/20 sectors HOLDS

Reason: The new load-bearing ingredients each hold and each is needed. Without the short refunds, the wide pending
bound or the length-118 tables, the witness fails. My own geometry reproduces the lane's five-image tables
($O_j$, $W_j$, all $j<60$) exactly. My exact $\mathbb Z^4$ DP gives $Q_{14}=1.60628\le1.607$ and birth bounds above
every stated probability. My own enumeration confirms the short-mark facts: 40 unique-completion walks at a
complementary anchor, 24 at a selected root, flats determined by perimeter, and no six-step mark equal to a flat mark.
The refunds subtract disjoint terms that are present in the price. The one-slice perimeter erasure gives full
$\mathbb F_2$ rank on test tori, and the written argument is correct. The smoothing, symmetric-kernel and
interpolation arguments are valid for a single fixed mark. My exact-rational price reproduces every Price.lean
inequality: $c-P-b=2.004\cdot10^{-9}$ and Bessel slack $1.16\cdot10^{-9}$. The sparse and dense 17/20 sectors and
the allocation check arithmetically and logically. The errors found are wording and loose constants.

# Row 2175: check of row 2174 (gap-walk45-lean-astra62)

Checker: Claude Opus 5.5 (claude-opus-5-5), laptop subagent, cross-provider to the Codex author.
Lean was **not** run here. The lead replays the kernel run separately. Every statement below about
what the kernel checks is about what the Lean propositions *say*, read from the source. Whether they
compile is the lead's replay.

Sources read in full (lane `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`):
`library/gap-walk45-lean-astra62.md`; all 11 `.lean` files and all 5 `.py` files in
`ym4d-walk45-lean/` (and `axioms.txt`); `library/gap-walk45-repair-fable.md` (row 2172);
`library/gap-walk45-check-astra62.md` (row 2173); FINISH.md rows 2159, 2165, 2166, 2169, 2171, 2172,
2173, 2174. Searched in `library/gap-inner-astra62.md` and `library/gap-inner-check-opus.md` for the
six-step kernel argument.

Own scripts (scratchpad `py/`, none imports lane code; `lean_data.py` only parses the data
literals of Board/Basis/Tables.lean):

- `port.py`: line-by-line Python port of `Packed.lean`/`Direct.lean` (`tile`, `spread`, `faceBits`,
  `transport`, `allowedWord`, `rowEq`, `returnBound`), tested against a naive
  (cell, bin, time) array model on random data. 0 failures.
- `geom.py`: own construction of the colouring, faces, arcs and rules from the physical
  description. All 192 rules equal `board` in Board.lean entrywise; `selected`, `otherLinks`
  equal Basis.lean; all 96 face residues carry four distinct colours.
- `dp.py`: own quotient DP (explicit successor loops, not the six-slot subtraction form) with the
  Board.lean `linkPlanes`. All four count tables equal `counts0..counts3` in Tables.lean exactly.
- `classes.py`: exact $\mathbb Z^4$ closed-walk counts (period-10 torus, exact for $n\le8$) at all
  192 arcs. They are constant on the `arcParents` labels (128 arcs label 0, 64 label 4); label 4 is
  exactly "parallel selected sides". Values 0, 1/0, 28/28, 257/200 at $n=2,4,6,8$.
- `short.py`: exact enumeration on $\mathbb Z^4$ of the closed 4- and 6-words through the 12 arcs at
  the lifted anchor link 0, with marks as exact link sets.
- `prices.py`: exact `Fraction` recomputation of $T,S,Z,H,U,P$, both certificates, the margin
  table, and a separate Bessel/exponential enclosure (60-term series with tail bound; 30-term
  alternating exponential).
- `screen41.py`, `screen_other.py`: the design table rows (not load-bearing).

## 1. Semantics of `certified` (Direct.lean): HOLDS

Layout. Coefficient $(j,h,n)$ sits at digit $(j2^d+h)(N+1)+n$, 64 bits per digit, `field` $=64(N+1)$
bits per (cell, bin), `cell` $=$ `field`$\cdot2^d$ bits per spatial cell, `width` $=q\cdot$`cell`.

- `tile w b c` $=\sum_{i<c}w\,2^{bi}$ when $w<2^b$. The recursion depth $\lfloor\log_2c\rfloor+1$
  suffices; `c = 0` gives 0. Every call site has $w<2^b$. Ported and tested.
- `spread x s L` puts bit $j$ of $x$ at position $js$ for $x<2^{2^L}$. Tested for $q=41$ ($L=6$) and
  $q=257$ ($L=9$). Then `(tag <<< cell) - tag` is the union of the selected cell blocks, adjacent
  ones included.
- `transport`, stage $k$: `lows` selects bins with bit $k$ clear in every cell (copy count
  $q\,2^d/2^{k+1}$ covers exactly `width`). `flips` is the XOR of a lower group with its sibling at
  distance $s=$`field`$\cdot2^k$, restricted to active cells, so `x ^ flips ^ (flips << s)` swaps
  bin $h\leftrightarrow h\oplus2^k$ in exactly the cells where bit $k$ of `faceBits` is set. The
  stages commute and compose to $h\mapsto h\oplus\lambda_a(j)$ with
  $\lambda_a(j)_k=\mathrm{lab}(l_1,j+s_1)_k\oplus\mathrm{lab}(l_2,j+s_2)_k$ (the `rot` by
  $-d \bmod q$ in `faceBits` reads bit $j+d$). The final `rot` by `cell`$\cdot(\mathrm{jump}\bmod q)$
  is a cyclic shift $j\mapsto j+\mathrm{jump}$ of whole cells, valid because the input is below
  $2^{\mathrm{width}}$. So `transport` is a digit permutation: the source arc's mark is added at the
  source cell, then the cell moves. My port agrees with the naive model on 180 random cases.
- `allowedWord`: word below $2^{\mathrm{width}}$ and every digit below $2^{61}$. It is checked inside
  `rowEq` for every slot $6v+i$, i.e. for all 192 histories. Since `transport` permutes digits, every
  `sent` digit is also below $2^{61}$.
- `rowEq`: `first` masks digit 0 of every location, so the time-0 condition is "the time-0 layer is
  exactly $\mathbf 1_{(j,h)=(0,0)}$ at the root slot and 0 elsewhere". `earlier` masks digits
  $0..N-1$. In `(word >>> 64) + arrive` digit $n<N$ is $w_{n+1}+d_n<2^{62}$; the total of six
  arrivals has digits $<6\cdot2^{61}<2^{64}$. No carry crosses a digit on either side, the digit
  that `>>> 64` drags in from the next location lands in the masked-out digit $N$. Hence the check
  is exactly $w_{b,n+1}+d_{b,n}=\sum_{i=0}^5d_{6v+i,n}$ for $0\le n<N$ in every (cell, bin).
- `recv i = sent(rev(b+i))`: the arc into $v$ through the face of slot $b+i$. Subtracting it removes
  exactly the backtracking continuation. With the time-0 data the equations determine every
  digit by induction, so `history a` is the true quotient DP: walks $a_0=\text{seed},a_1,\dots,a_n=a$,
  nonbacktracking at each junction, cell $=\sum$ jumps, bin $=\lambda$-image of the source marks of
  $a_0..a_{n-1}$. At $a=$ seed, cell 0, these are the cyclic words of length $n$ through the seed,
  closing junction included, each arc's mark once.
- `returnBound`: `vals` holds digit $n$ of every bin of cell 0 at positions $h\cdot$`field`. Per bin
  $2^{63}+m-v_h\in(2^{63}-2^{61},2^{63}+2^{61})$, so the subtraction never borrows across bins and bit
  63 is set iff $v_h\le m$. The bin-0 digit equals `zeroAt` exactly. Tested on 600 random cases.
- `All P a 6` at 0, 64, 128 covers arcs 0..191; `All P 0 5` covers nodes 0..31.
  `out.size = depth/2` and time $2(i+1)\le N$.

Index convention. `out[i]` is length $2(i+1)$. Prices.lean `coeff i` reads `c[i-1]`, i.e. length $2i$;
`poly` ordinary $i=2..11$ (lengths 4..22), zero/peak $i=2..10$ and $4..10$; `collision r` sums
$i=2..r-1$. Short.lean reads `counts0[1]`, `counts1[1]` (length 4), `counts0[2]`, `counts1[2]`,
`counts2[2].2`, `counts3[2].2` (length 6). All consistent.

Independent data path: my DP from my own geometry reproduces all four `counts` arrays exactly.
At $n\le8$ they equal my exact $\mathbb Z^4$ counts (1/0, 28/28, 257/200).

## 2. Majorization by the quotient: HOLDS

- A lattice word from a fixed lift is determined by its slot sequence (the six slots are
  translation-labelled), so lattice to quotient is injective on rooted words, and a closed lattice
  word closes in the quotient (cell $=t\cdot(1,7,19,43)\bmod q$ is a function of the lattice
  position).
- $\varphi(\text{link})=\mathrm{lab}(\text{type},\ t\cdot w\bmod41)\in\mathbb F_2^8$ is well defined on
  lattice links ($p=4t+s$ uniquely) and extended linearly. The transport adds
  $\varphi(l_1)\oplus\varphi(l_2)=\varphi(\{l_1,l_2\})$, the image of the arc's physical mark. By
  `validArc` (and my geometry) $l_1,l_2$ are exactly the colour-2 and colour-3 sides of the face,
  i.e. the two unselected (complementary) links. So a word's bin is $\varphi$ of its physical mark
  (symmetric difference), zero marks go to bin 0, and a fixed mark $h$ goes to bin $\varphi(h)$,
  bounded by the all-bin maximum (bin 0 included in the maximum). No injectivity of $\varphi$ is used.
- Offsets: `validArc` checks `location l₁ == s₁`, `location l₂ == s₂`, `location u == jump` against
  the geometric definitions. I rebuilt all 192 rules independently and they match entrywise.
- Torus to lattice: closed words of length $\le24$ and collision pairs with $r\le12$ (ordinary),
  $r\le11$ (marked) lift as in row 2173 §2. A fixed torus mark has a unique lift in the radius-12
  box, so the bound is per physical mark.

## 3. Geometry.lean / boardFacts: HOLDS

- `isometry op 0 1` (permutation check on `op[0..3]`, reflections `op[4]`, translations by 2 in
  doubled coordinates `op[5]`) tests on all 64 residues that the selected set maps onto itself.
  The map is affine on $\mathbb Z^4$ and the colouring depends only on residues mod 4, so it is a
  symmetry of the selected graph, its arcs and its marks.
- `arcEdge`: the image of the parent's tail residue is the child's tail residue and the image of the
  parent's face residue is the child's face residue. The face minus the tail is a signed unit
  vector, and $+1\not\equiv-1\pmod4$, so the image arc is a translate by $4\mathbb Z^4$ (doubled) of
  the child arc. Strictly decreasing rank with the label carried along forces every chain to end
  at arc 0 or 4 with that label. So every arc is isometric to seed 0 or seed 4 as labelled.
- `incidence` gives exactly 4 label-0 and 2 label-4 out-arcs at each of the 32 selected residues, and
  8 and 4 through-arcs at each of the 32 unselected types. A through-arc residue lifts uniquely to an
  arc through a given lifted anchor, so these are the 12 arcs through it (my `short.py` finds 12).
- `reverseTypes` gives reversal invariance of the label, used for $D(\bar a)$. `holeMaps` maps every
  unselected type to type 0. The pair maps show every selected colour pair is equivalent to {0,1}.
- Counts are class functions on the lattice (isometry before projection). $O_i,B_i,G_i$ with
  $4A+2B$ are therefore valid per-node bounds and $2O_i$ etc. are through-anchor bounds.
- Corroboration: my exact counts are constant on the labels at all 192 arcs, and the labels are
  128 adjacent / 64 parallel, as row 2173 found.

## 4. Short.lean / shortFacts and the $4x^4$ price: HOLDS

- `shortResult` walks the board from the 12 through-arcs of type 0, starting in the cell where the
  anchor has cell 0, rejects reversals, and requires return to the same arc and cell mod 257. A
  return to the same arc residue within six steps has lattice displacement $2z$, $|z|_1\le3$, and
  `shortLift` gives $z=0$. So all 344 listed words are genuine lattice closed words. Strictly
  increasing `codeKey` with `c < 6^n` makes them distinct words.
- Completeness: the lattice through-count is at most $8o_A+4o_B$ from the (upper-bound) quotient
  tables, which `shortSize` evaluates to 8 and 336. 344 distinct genuine words meet those bounds, so
  the list is complete.
- The 127-bit projection is $\pi(\text{link})=$ bit $(32\,((t_\text{link}-t_\text{anchor})\cdot w\bmod257)+\text{type})\bmod127$,
  a fixed linear map of the lattice link relative to the anchor. It is the same for all 12 starting
  arcs, so one physical $h$ has one $\pi(h)$.
- If $\pi(h)\in$ `flatMarks`: no six-word has mark $h$ and at most two four-words do (multiplicity
  check), mass $\le2\cdot2x^4$. Otherwise no four-word has mark $h$ and the six-word through-count is
  at most $8\cdot4+4\cdot4=48$ (q = 41 all-bin maxima), mass $\le96x^6$. With $96x^2\le4$ (in
  `budgetOK`) the bound is $4x^4$.
- Independent corroboration (`short.py`, exact link-set marks): 8 four-words with 4 marks of
  multiplicity 2, 336 six-words, no physical mark shared between the two lengths, largest nonzero
  six-word multiplicity 16, 48 zero-mark six-words (the cubes).

## 5. Collision bound, tail and prices: HOLDS

- $\mathcal D_r(V)=6\cdot5^r+16\sum_{i=2}^{r-1}(r-i)5^{r-i-1}V_i$. I re-derived the identity: for an
  ordered pair of distinct $r$-transition paths from one arc with the same end arc (and the same mark),
  let $k$ be the last common prefix index and $m$ the first index of the common suffix. Then
  $e_{k+1..m-1}$ followed by the reversed $f_{m-1..k+1}$ is a cyclically nonbacktracking closed word of
  length $2i$, $i=m-1-k\ge2$ (two links share at most one face), with zero mark in the marked case.
  The pair is recovered from (rooted core, $k$, prefix, suffix); the last prefix arc has 4 choices,
  each earlier one 5; the first suffix arc 4, each later one 5; $k=0..r-i-1$. This gives
  $16(r-i)5^{r-i-1}$ per rooted core, with equality. Summing over a large torus and using that all
  nodes have the same per-node sums (class functions, 4A+2B) gives the per-node identity. Nonnegative
  coefficients make it an upper bound with quotient $V$.
- Numerical check with row 2173's independently enumerated exact counts: the identity gives
  48833590184422 at $r=12$ (ordinary) and 4809158, 31845214, 224190806, 1670408750 at $r=8..11$
  (zero mark), exactly row 2173's directly enumerated collision totals.
- Quotient values: $\mathcal D_{12}(O)=52213455096838$, $\mathcal D_{11}(B)=17928105998$ (my
  recomputation equals `collisionCaps`). Every $O_i\ge C_{2i}$ and $B_i\ge N_{0,2i}$ of row 2173.
- Prices against rows 2172/2173: $S=2\sum_{2}^{11}O_ix^{2i}+2\mathcal D_{12}(O)x^{24}T$ has row 2172's
  shape with $D_S=2\mathcal D_{12}$ (row 2172: $D_S=2\cdot48833590184422$). $Z$ likewise with
  $D_Z=2\mathcal D_{11}(B)$, $H$'s tail with $D_H=4\mathcal D_{11}(B)$ (through-list sum is twice the
  per-node sum; the through list is closed under reversal). $H$'s middle part uses
  $4G_ix^{2i}$, i.e. $2x^n$ times the through-count bound $2G_i$, a lengthwise supremum. $U=S-48x^6$:
  the 12 cubes through a link are counted in the length-6 quotient count, so subtracting their exact
  mass from an upper bound of the total leaves an upper bound of the rest; the cube count itself is
  a short hand fact (a 3-cube's six selected links are 2-regular in its faces, bipartite, no double
  faces, hence one six-cycle; each unselected link meets two cube faces, so the mark vanishes).
  $P$ is increasing in $Z,U,H$ for $2U<1$.
- Switch points: $S$ finite $i\le11$ (lengths $\le22$), tail from 24 ($r=12$); $Z$ finite $i\le10$
  (lengths $\le20$), tail from 22 ($r=11$); $H$: lengths 4, 6 by §4, 8..20 by $G$, tail from 22.
  $2r\le24$ and $r+1\le12$ keep all lifts valid. The middle kernel acts on the torus, so windings at
  and beyond 26 sit in $T$.

## 6. Prices.lean: HOLDS. Own exact recomputation

Encoding: $\rho=r_n/r_d$, $\alpha=a_n/a_d$, $\kappa=k_n/k_d$, $T=t_n/t_d$ with $t_d=a_dx_d^6(1-\alpha w^3)$,
`den` $=x_d^{24}t_d$, `mon n` $=x^nx_d^{24}$. Then `sNum`, `uNum`, `zNum`, `hNum` are $S,U,Z,H$ times
`den`; `rem` $=(1-2U)$`den`; `pn` $=$`den`$^2(1-2U)P$; the last conjunct is $P+x^{14}<c$. All Nat
subtractions are guarded ($r_n<r_d$, $a_nw^3<a_d$, `cube ≤ sNum`, $2u<d$). `fugacityOK` is
$0<y<1$, $E_\text{lo}>0$ and $r_\text{hi}<xE_\text{lo}$ with $y=\kappa c$,
$E_\text{lo}=1-y+y^2/2-y^3/6\le e^{-y}$ for $y\ge0$. `besselHi` starts at $q_5\le z/12$ and applies
$q_j=z/(2(j+1)+zq_{j+1})$ for $j=4,3,2,1$: four decreasing maps compose to an increasing one, so
the result bounds $q_1=I_2/I_1$ from above. $t_0=1+\beta_0^2/24$ is valid since
$y/r=1+zq_2/4\le1+z^2/24$.

My `Fraction` values from the Tables.lean counts:

| | $4/5$, $x=991/5000$, $c=26541/5000000$ | $800053/10^6$, $x=4955413/25000000$, $c=2667067453/(5\cdot10^{11})$ |
|---|---|---|
| $T$ | 54.330394 | 54.817519 |
| $S,\ Z,\ H$ | 0.135612398, 0.003777697, 0.008472291 | 0.136495919, 0.003786597, 0.008489619 |
| $2U$ | 0.26540520 ($<2654052/10^7$) | 0.26716933 ($<2671694/10^7$) |
| $c-x^{14}-P$ | $6.0854\cdot10^{-9}$ ($>6085368/10^{15}$) | $9.8716\cdot10^{-13}$ ($>987/10^{15}$) |
| $r_\text{hi}$ | 0.19487127577 ($<194871275771/10^{12}$) | 0.19488353238 ($<194883532378/10^{12}$) |
| $E_\text{lo}$ | 0.98326623029 ($>983266230292/10^{12}$) | 0.98318515467 ($>983185154671/10^{12}$) |
| $xE_\text{lo}-r_\text{hi}$ | $1.20911\cdot10^{-5}$ ($>12091073886/10^{15}$) | $7.4973\cdot10^{-9}$ ($>7497265/10^{15}$) |
| true $xe^{-\kappa c}-r$ (separate enclosure) | $>1.2092\cdot10^{-5}$ | $>8.188\cdot10^{-9}$ |

Every inequality of `budgetOK`, `fugacityOK` and the margin table holds in my exact arithmetic,
and every table entry is a correct outward bound. The second certificate is thin
($c-x^{14}-P\approx9.9\cdot10^{-13}$) but exact.

## 7. Extension and KP conclusion: HOLDS

$r(\beta)=I_2/I_1$ is even in $\beta$ in modulus and increasing in $|\beta|$ (row 2173 §5);
$t_0(\beta_0)$ bounds $y/r$ on the whole interval, so $\rho,\alpha,\kappa$ at $\beta_0$ stay valid; $S,Z,H$
do not depend on $\beta$; at $\beta=0$ every nonempty activity vanishes. With $r(\beta)e^{\kappa c}\le x$,
$2U<1$ and $P<c-x^{14}$, row 2165's inequality (checked in row 2166 items 4 and 7 and row 2173 §4)
gives planted mass $\le P<a=c-b$ at KP exponent $a+b=c$, $b=x^{14}$. The pop-price step
$(c+\rho c)\tfrac7{10}F+2cF=[2+\tfrac7{10}(1+\rho)]cF$ is correct. The written six-step bound
(two projected squares per node, at most one lap lost to the incoming arc, 75 repeating paths) is
row 2165 line 80 as checked in row 2166 item 3; it is a hand argument, not a table.

## 8. Falsifier.lean: not load-bearing

`Conclusion.lean` imports Family0..3, Short and Prices only; `finiteWalkCertificate` does not
mention Falsifier, and nothing in the RESULT depends on it. (Read anyway: the interval test
$77\,h\,k_dj_d<15\cdot10^6(k_dj_d+k_nj_n)$ encodes $h/(1+\kappa J(l))<15/77$, and
$77\cdot120=15\cdot616$ encodes $15/77=0.8/(4+0.64/6)$.)

## Errors and loose statements found (none affects the endpoint)

I found no false mathematical step. Loose or unverified statements:

1. Collision paragraph: "two different paths with the same endpoints". The bound, and the identity,
   need the same **end arc** (and, for $B$, the same mark). "Endpoints" is loose wording. "At most
   four choices ... five per step" is in fact exact; the identity holds with equality.
2. Collision paragraph: "divide by the number of nodes (and sheets in the parity cover)". On the
   auxiliary torus the marks are exact link sets, so no parity cover is needed. Harmless.
3. Falsifier section, first design (257-cell ordinary, 29 cells, 9 bits, half-depths 12/10,
   $c=13309/2500000$, margin $>2031/10^9$): NOT REPRODUCED. That design used signed character
   components, which the note does not specify. My unsigned-bin version of the same quotient gives
   $c=6489/1250000$ and margin $84073/10^9$ at $x=991/5000$, so the sentence is at least not
   contradicted. Design evidence only.
4. Screen table: the four $q=41$ rows (−1790948, −575425, −141427, 11571) and the $q=27$ row (3517,
   $x=991/5000$, $c=13303/2500000$) reproduce exactly with my DP. The count "76 pairs" is right.
   "Least expensive passing member" and the replay timings and RSS figures are not checked.
5. Finite facts used outside the kernel, each a short written argument from cited rows, not a
   table: the 12 cube six-cycles through a link and their $48x^6$ (lower-bound use in $U$; hand
   proof in §5 above); two projected squares per node for $\alpha$ (row 2165 line 80, row 2166 item 3);
   bipartiteness for even $k$ (each face has one colour-0 and one colour-1 side, by `validArc`);
   no length-2 core (two links share at most one face; also `counts[0] = (0,0)`). Their status
   matches the note's "rest a written argument".
6. Axiom receipts: `axioms.txt` has 397 lines, 22 axiom-free, 359 `[propext]`, 16
   `[propext, Classical.choice, Quot.sound]`, no `ofReduceBool` or `sorryAx`, as the note says.
   192 transfer and 128 node receipts. This is the recorded file, not my replay.

## Scope of this check

Not done: no Lean run (lead's replay); the forest identity, $|H(S)|\le M(S)$, visit factors, block
price and KP implication are cited from rows 2159/2164, 2165/2166, 2172/2173 and only compared,
not re-derived; Carbon/Neon colouring faithfulness is taken from those rows (Geometry.lean and
my script use the same formula as row 2173's `geometry.py`).

VERDICT: HOLDS at 4/5; HOLDS at 800053/10^6

Reason: the Lean propositions mean what the note says. `certified` forces the packed words to be
the unique quotient DP (no carries, $2^{61}$ digit bound, one-digit time shift, exact time-0 layer,
guard-bit comparison), so `counts0..3` are the exact zero-bin values and all-bin upper bounds of
cyclic nonbacktracking words at length $2(i+1)$ through seeds 0 and 4, with source-arc marks mapped
linearly. Those dominate the lattice and torus counts at every length used. `boardFacts` gives the
class reduction and the 4A+2B and 8A+4B incidences. `shortFacts` gives the $4x^4$ short price
consistently across the 12 arcs. $\mathcal D_r$ is a correct exact identity (re-derived, and it
reproduces row 2173's directly enumerated collision totals), so quotient inputs bound it from
above. `budgetOK` and `fugacityOK` encode exactly $2U<1$, $P+x^{14}<c$ and
$r_\text{hi}e^{\kappa c}<x$. My own geometry, DP and exact fractions reproduce every board rule,
every count table and every certificate inequality, with margins $6.1\cdot10^{-9}$ and
$1.2\cdot10^{-5}$ at $4/5$, and $9.9\cdot10^{-13}$ and $7.5\cdot10^{-9}$ at $800053/10^6$. The verdict
depends on the lead's kernel replay compiling these files with the recorded receipts, and on the
cited written rows.

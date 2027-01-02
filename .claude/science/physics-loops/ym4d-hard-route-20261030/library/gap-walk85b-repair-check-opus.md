# Row 2183: check of row 2182 (gap-walk85b-repair-astra62)

Checker: Claude Opus 5.5 (Claude Code subagent). Lane clone at f97ff1e8246a. No Lean run. Python checks in
`ym4d-walk85b-repair-check/` beside this file.


## Progress log
- Read the brief, row 2182 note and all of `ym4d-walk85b-repair/` (5 Lean files, replay.py, receipts.txt).
- Read context: row 2178 note and `ym4d-e85/` Endpoint, Transfer, Ordinary, Corner, ShortMarks; rows 2179, 2180, 2181 notes;
  row 2165 note in full; row 2159 sections on cuts, (1) and cube connectivity; row 2174 geometry section;
  FINISH rows 2178 and 2182.
- `geom.py`, `check_geom.py`: own colour formula and projected graph on $\mathbb Z^4$. At every selected link: 4 square arcs
  (two at each endpoint) and 2 parallel arcs, parallel direction $a\oplus3$, parallel runs continue straight. At every site
  the selected axes differ by 1 (even site) or 2 (odd site).
- `check_patch.py`: each $P_v$ has its four selected sides at $v$; $B_v$ is the 8-link perimeter, all complementary.
  The highest midpoint of $B_v$ is $v+e_i+e_j/2$ and the pivot map is injective, for all 24 coefficient orders.
- `pending.py`: exact $\mathbb Z^4$ (unfolded) DP. Reverse-path maxima equal 1997205 (square incoming arc) and
  1682411 (parallel incoming arc), the same as the fold values. Returns at 4,6,8,10: (3,154,1797,32252) and
  (4,152,1856,32776). Birth bounds 0.0224178176 and 0.0240693248, both above 22417/10^6.
- `price.py`: own exact-rational implementation of $T,T_{<171},U,Z,C,H,J,P$ from the note formulas and returns.tsv.
  All endpoint inequalities hold (numbers in item 5).
- `patches_num.py`, `sectors.py`: patch constants, run sums by enumeration, $C$, $C_f$, pairing bound, sector arithmetic.
- `cubes.py`, `cubes_holes.py`: brute-force test of the per-cube saving inequality and of $L(E')\ge16F/3$ on 300 random
  binary cycles (no holes) and 323 with random holes (at most one hole per cube). No violation. The tightest case is a
  single cube, with slack $w_u/2$ in total.
- `visits.py`: on 4000 random nonbacktracking open paths, $2D\ge\sum_v(3a_v+2b_v-4)_+$. No violation; slack reaches 0.
- `loadbearing.py`: all three new ingredients are needed at the witness (see item 6).

---

## 1. Piece graph: HOLDS

- Connectivity. All copies of a face lie in pieces that share its selected sides, so they lie in one component.
  Consecutive faces of a walk share a selected link, so a walk lies in one component. A component's face multiset is
  therefore the face multiset of a sub-multiset of walks. Each piece (pair or binary cycle) is even at every physical
  link, so that sub-multiset has zero complementary mark. Minimality forces one component.
- Count. At a selected link with $s$ visits the total face incidence is $2s$. Each incident piece has even incidence
  $\ge2$, so at most $s$ pieces meet there. Merging at that link lowers the component count by at most $s-1$. With
  $\sum_v s_v=K$ and $D=\sum_v(s_v-1)$, $1\ge h_0-D$. So $h_0\le D+1$.
- A piece of $k$ strands has $2k$ selected incidences, all even, so at most $k$ selected vertices.

## 2. Patch argument: HOLDS

- Projected graph (own geometry, `check_geom.py`, `check_patch.py`). The colour of axis $i$ at $v$ is
  $i\oplus hJ(i)\oplus b$. The selected axes at $v$ XOR to $(I+hJ)^{-1}(1)$, which is 1 at even and $J(1)=2$ at odd sites.
  Each selected link has two square arcs at each endpoint and two parallel arcs. Parallel arcs move along $a\oplus3$
  and continue straight, so a parallel run has one continuation. $B_v$ is the 8-link perimeter, all complementary.
- Pivots. With $c_i>c_j$ the top midpoint of $B_v$ is $v+e_i+e_j/2$. The axis $j$ and the parity of $v+e_i$ give
  $i=j\oplus(1\text{ or }2)$, then $v$. I checked injectivity for all 24 coefficient orders. A kept patch lifts into the
  cut box. A pivot can appear in another kept column only below that column's own pivot, so the top pivot of a
  relation cannot cancel. Retention is $(1-2/L_i)(1-2/L_j)\ge(12/13)^2$.
- Run sums. Enumeration matches $(z+z^3)/(1-z^4)$, the parity split $(z+z^7):(z^3+z^5)$, the exact half for
  opposite exits, and $2z^4/(1-z^4)$ for returns. $p(421/2000)=0.955777$.
- One parity vector. At a fixed skeleton the total mark is $M_0+\sum_v(\bigoplus_{r\in v}\varepsilon_r)B_v$.
  Independence of the kept columns fixes the XOR at each kept patch. An opposite run gives exactly $1/2$. With only
  adjacent runs the XOR of independent biased bits gives $p_b$. The visit bound depends only on $(a_v,b_v)$, so it
  comes out of the sum first.
- Geometric mean. The left side does not depend on the cut, so it is at most the geometric mean of the per-cut bounds.
  That mean is $\prod_v f_v^{\Pr(\text{kept})}\le\prod_vf_v^\gamma$. No joint independence of retention is needed.
- Visits. Distinguished visits at one patch are distinct times. Per link, $(m_1-1)_++(m_2-1)_+\le2(s-1)$ covers a
  visit counted by both squares. With four vertices per patch the product is at most
  $\prod_v\rho^{(3a_v+2b_v-4)_+/2}$. The random-walk test agrees.
- Constants. $2^{-\gamma}=0.553989<0.554$. My float check of $f(a,b)\,\rho^{(3a+2b-4)_+/2}\le A^aB^b$ over
  $a,b\le12$ gives a worst ratio of $0.99974$ at both $z$ and $z_f$. $Q(1+4z/(1-z))=0.998907$ and $C=2081.53<2100$ at
  $z=421/2000$. $Q\cdot(1+4z/(1-z))=0.995355$ and $C_f=488.865<489$ at $z_f=2101/10^4$.
- Cyclic to open. Removing the first face leaves an open path whose $n$ vertices are the $n$ cyclic junctions. The
  open-path bound holds for every prescribed mark, so adding the removed face's mark is allowed.

## 3. Distinct-cube charge: HOLDS. No double subtraction found.

- $L(E'(S))\ge16F/3$. The per-$n$ retained-side bounds $3,5,6,8,9,9$ give $d_C-1\ge4n/3$, and each face lies in four
  3-cubes. The random tests agree.
- $c-b-12h=1.912\cdot10^{-3}>0$, so $a(X)\ge0$ and $a$ increases with the footprint. Each link lies in 12 cubes.
- Top-up. $\tilde M(\partial C)=M_\beta(\partial C)-4r(\beta)^6+4r(\beta_0)^6\ge M_\beta\ge|H_\beta|$, and
  $\tilde M(\partial C)\ge4r(\beta_0)^6\ge4R^6=h$. The $k=1$ cube term in the walk majorant is exactly one six-strand
  word of weight $4r^6$, so the $r(\beta_0)$ walk bound still covers $\tilde M$. KP for $\tilde M$ with the same $a$
  implies KP for $|H_\beta|$.
- Pop rule. Any block of the configuration that touches an earlier popped link was acquired at that pop, so the
  restricted list still encodes every configuration. The cube singleton $\partial C$ is an actual term of the list at
  every $e\in C$. It is a minimal zero-mark walk of weight $4x^6$, carries a factor $\rho$ at a selected pop, and has
  two incidences halved at a complementary pop. Each pop has its own exponential series. Distinct cubes give distinct
  singletons, so no list loses the same term twice. $\sum_e n_e=\sum_C(d_C-1)_+$ for every pop order.
- KP side. A cube polymer is counted $d_C(X)$ times in $\sum_{e\in E'(X)}$, and its term is at least $h$ because the
  exponent is nonnegative. The exploration saving (inside the rooted bound for $S$) and the overcount saving (in the
  sum over $S\not\sim X$) are different sums. The $-hL(E'(S))$ in $a(S)$ only lowers the requirement.
- Extensions. $T'$-connected implies $T$-connected, and $E''\subseteq E'$. The coefficient is gauge invariant and
  $a+b|E'|$ is monotone. The rooted bound transfers, and cubes stay connected in any forest.
- Sharper saving. Per cube with $n_C\ge1$: $h(d_C-1)+\sum_{e\neq\text{first}}f_e\ge\sum_{e}w_e-w_u$. Cubes through
  $e$ that contain an $S$-face at $e$ number exactly $4d-p_e$, since no cube holds three faces at $e$.
  $\sum_Cp_C=\sum_ep_e$ is a bijection. $p_C\le2(n_C-1)$ holds, including $n_C=6$ (three fixed-colour edges on
  three axes, at most one hole) and $n_C=5$ (8 shared edges). $p_e\le\binom d2-(d-3)_+\le1+11(d-2)/4$. The
  coefficient of $p_e$, $w_e-w_u/2$, is positive. I rederived
  $Y=\kappa c-\tfrac{49}{10}w_s-\tfrac{77}{20}w_u$ from these steps. The random tests agree.

## 4. Pending first returns: HOLDS

- $G_a^f/5^9$ bounds an outstanding event's conditional success probability. Returns occur only at even
  $\ell\ge4$ (bipartite, girth 4). Folding only enlarges counts, so the fold DP is an upper bound in any case.
- The vertices of ages $1..9$ lie on one reverse nonbacktracking path starting with $f$. `Pending.nextValue` adds
  $G_a$ at the arc head and takes the cellwise max over the five arcs other than `rev`. That is the stated DP, and the
  rotation direction matches `Walk45.rot`.
- Independent value. The exact $\mathbb Z^4$ DP (no fold) gives **1997205** (square incoming arc, $f=0$) and
  **1682411** (parallel, $f=4$), equal to the kernel values. $1997205/5^9=1.022569\le1.023$.
- $p$. The return counts are (3,154,1797,32252) and (4,152,1856,32776). The extras bounds $4/5^4+154/5^6$ and $4/5^4$
  are the class maxima. No extra return can follow a first return at 8. The lower bounds are 0.0224178176 and
  0.0240693248, both $>22417/10^6$.
- Supermartingale. $B_{i+1}\le Q_0$ gives $(1-\rho_0)F_{i+1}\ge1$, so $\rho_0^IF\le F-I$ and
  $\mathbb E_i[\rho_0^IF_{i+1}]\le F_i-p_i\le tF_i$ on a release. There is at most one success per junction.
  $t=1-p/(Q_0+1/(1-\rho_0))=0.99465983$.

## 5. Price: HOLDS (own exact rationals)

`price.py` implements the note formulas independently, from `returns.tsv` and row 2174's counts. With
$\beta_0,x,c,\rho_0$ as stated: $T=105.96923$, $U=0.15617228$, $Z=0.00366080$, $C=0.02921082$, $H=0.00180807$,
$J=0.05984244$, $P=0.0047832428$.

| Check | Value |
|---|---|
| $q=wt^2<1$ | $0.99006$ |
| $2U<313/1000$ | $0.312345$ |
| $c-P-x^{14}>0$ | $2.840\cdot10^{-13}$ |
| $c-12h-x^{14}>0$ | $1.912\cdot10^{-3}$ |
| $(1+\rho_0)c-7w_s-w_u/2$, $2c-15w_u/2$ | $4.907\cdot10^{-3}$, $5.848\cdot10^{-3}$ |
| $0<Y<1$ | $0.0112659$ |
| $x\,E_{\rm lo}(Y)-r_{\rm hi}(\beta_0)$ | $9.80\cdot10^{-11}$ |
| $\rho_0-2t_0/3$ | $1.6\cdot10^{-6}$ |

- Replacement. The braces in $Z$ and $H$ sum oriented rooted words with weight 2 each. That is 6 first arcs at a
  selected root, and 12 arcs times the outer 4 at a complementary root. Lengths $48+2j$ with $j<171$ are
  $T_{<171}$, and lengths $\ge390$ are covered by $6z_fC_f(x/z_f)^{390}$ because $x<z_f$. The walk's own visit
  product is not spent elsewhere: block splits use $g(i+j)\le g(i)g(j)$, and pop splits take one $\rho$.
- `Price.lean` encodes exactly the listed inequalities. `besselUpper` is four decreasing continued-fraction maps from
  $q_5\le\beta/12$. $R\le r$ follows from $q_2\le\beta/6$.

## 6. Extension and KP conclusion: HOLDS

The prices do not depend on $\beta$. For $|\beta|\le\beta_0$: $|r(\beta)|\le r(\beta_0)$, $y/r\le t_0(\beta_0)$, and
$\rho_0\ge2t_0/3$. With $r\,e^{Y}<x$, $F\le K$, $Y>0$ and $P<c-b$, the rooted bound holds. Summing over $E'(X)$ with
the cube overcount gives KP with $a(X)$ and margin $b$. The cluster consequences follow. Load-bearing test
(`loadbearing.py`): without the $C_f$ tail, $P-(c-b)=+8.5\cdot10^{-5}$. With row 2178's $Q,p$,
$P-(c-b)=+1.7\cdot10^{-4}$. With no cube saving, the fugacity slack is $-7.8\cdot10^{-4}$, and with only the $16/3$
saving it is $-3.4\cdot10^{-4}$. All three new ingredients are needed, and all three hold.

## 7. 17/20 sectors: HOLDS

- Multiwalk. Minimal blocks have a connected complementary-contact graph by the mark argument. The slots (2, 2, 8) cover
  every contact and depend only on the skeleton. The joint mark is fixed by the pinned faces. One factor
  $(1-B_0)^8$ per token pays up to 8 slot lists of $(1-B_0)^{-1}$. $48\delta zC=8.49\cdot10^{-5}<B_0$. Threshold
  $\delta^{-1/16384}<1.0013<\eta z_1/x=1.00148$ at $21/100$ (true limit $m/K\le1/13083$), and $1/3093$ at $209/1000$.
  $B_0\eta^{15000}=2.23\cdot10^{-5}<1/40000$.
- Pairing. Orbit-stabilizer holds: label permutations fixing a pairing are rotations and swaps of equal walks.
  Reflections would fix a face or a junction and are excluded. $(2s-1)!!g(s)=t_0^{s-1}{\rm Cat}_s$. The balanced
  minimum (exhaustive check for $s\le5$) and a scan to $s=400$ give
  ${\rm Cat}_s/\sqrt{\prod k_p!}\le5^{(s-1)/2}$, with equality at $s=3$.
- Winding corner. A nonwrapping positive odd ray at the top vertex would end higher. A wrapping downward ray would
  also end higher. So the grid case has only downward odd rays on distinct axes, as row 2178's local count needs. An
  exceptional face contains a wrapping edge, which has probability $\le2/26$. Jensen gives
  $z_c\le(6/25)(5/6)^{1/13}=0.2366576$, and $2366/10^4$ is below it.
- Piece tree, $v=2363/10^4$: $v/(1-B_p)\le z_c$ and $\delta_p(6z_c+6z_c^2)=8.78\cdot10^{-4}<B_p$.
- Ordinary walks: $S(u)=0.264450$, $\lambda S/(1-2\lambda S)=59.662<60$. Sector (1) pays $D/K\ge0.1373$ at $21/100$
  and $\ge0.1246$ at $209/1000$ ($H^8\rho=0.99873$).
- Few pieces. $\lambda^{89}\ge4^{40}$ and $5^{20}t_0^{40}\rho^{89}=0.9634\le1$. The allowed $h_0/K$ is up to $1/3287$
  at $21/100$ and $1/429$ at $209/1000$. $(60+B_p)\eta_p^{15000}=1.82\cdot10^{-5}<1/45000$.
- Remainder. It is the complement of the six priced sectors. The leftover allowance is $1.9080\cdot10^{-5}>19/10^6$.

## 8. Lean statements: HOLD

Each theorem in Falsifier, Patches, Pending, Pieces and Price matches the note's use. `retention` and `repeatedRuns`
encode the cases (1,0), (2,0) and (1,1), plus the extension factors. `green`, `secondaryGreen` and `connectedTrees`
encode $C$, $C_f$ and the child mass. `birth` encodes $p$. `cubeCases` encodes the $n_C$ and $p_e$ tables. Packed
maximum: $u_d+2^{31}-v_d\in[1,2^{32})$, so there is no carry or borrow, and bit 31 is set iff $u_d\ge v_d$. The
precondition $<2^{31}$ follows inductively from age 9: true values are $\le36\cdot5^9<2^{31}$, and
$G+\text{best}\le36\cdot5^9$ does not overflow. receipts.txt has 165 distinct receipts. There is no
sorry/native/ofReduceBool. Peak RSS is 1,760,526,336 B (Age4_1).

## Errors and loose statements (none affects the endpoint or the sectors)

1. Line 91 calls $E'_s\le7F/10$, $E'_u\le F$ "row 2159's bounds". Row 2159 proves $F_{\rm good}\ge3F/5$ and
   $|E'|\le17F/10$. The split form is row 2165's reading of it. This is attribution only.
2. In the remainder, $4096D>K$ is implied by the other conditions: row 2178's piece sector holds for $0<D\le K/4096$
   when $18m<K$. It is redundant, not wrong.
3. Line 150 says torus equality "implies equality on the fold". Only fold $\ge$ torus is needed. Both hold here: the
   unfolded maxima equal the fold values.
4. Scope of "row 2165's consequences": $a(X)$ is no longer linear. The per-link decay rate is at least
   $c-b-12h=1.91\cdot10^{-3}$, not $c-b=4.78\cdot10^{-3}$. Normalization, log convergence and rooted cluster bounds
   with root factor $e^{a(X)}$ are unaffected. A consumer that used the linear rate $c-b$ must restate it.
5. Thin exact margins: $c-P-b=2.84\cdot10^{-13}$, Bessel slack $9.8\cdot10^{-11}$, $C_f=488.865$ vs 489, birth
   $0.0224178$ vs $0.022417$, $2^{-\gamma}=0.553989$ vs $0.554$, $\rho_0-2t_0/3=1.6\cdot10^{-6}$. All are positive in
   exact arithmetic.

## Scope (not checked)

No Lean run; the lead replays it. I took row 2178's tables from `returns.tsv`, which row 2179 reproduced with an
independent DP. These are cited, not re-derived: the forest identity and the majorant $|H|\le M$; row 2165's rooted
exploration, root and multiplicity conventions; $E'_s\le7F/10$ and $E'_u\le F$; row 2178's grid corner weights and its
three sectors (row 2179); and $r(17/20)\ge2040/9889$. Not checked: the repo-search paragraphs, the GUIDE rank and scalar
tests, and the raw logs under /tmp. My geometry is my own code from the colour formula. Its return counts and pending
maxima match the lane's kernel values exactly.

VERDICT: HOLDS at 812812054/10^9; 17/20 sectors HOLDS

Reason: The three new load-bearing ingredients hold, and each is needed at the witness. First, the pending maxima
1997205 and 1682411 and the birth bound $p$ equal my exact unfolded $\mathbb Z^4$ DP and return counts. Second, the
$C_f<489$ tail is valid: the highest-midpoint pivot makes the kept patch perimeters independent over $\mathbb F_2$ on
every allowed torus, so a prescribed total mark fixes one parity vector. The geometric mean over random cuts is
legitimate. The patch-distinguished visits bound the visit product. My run sums and constants give $C_f=488.865$.
Third, the distinct-cube saving is valid. The pop exclusion removes actual cube singletons from separate per-pop
lists. The $X$-side overcount is a separate sum, and the topped-up cube atom keeps a majorizing gas. The per-cube count
$4d-p_e$, the $p_C$ and $p_e$ tables and $Y$ check out by derivation and by brute force on random cycles with holes. My
independent exact-rational price reproduces every Price.lean inequality: $c-P-b=2.84\cdot10^{-13}$ and fugacity slack
$9.8\cdot10^{-11}$. The 17/20 sector bounds (multiwalk, pairing, winding corner, ordinary-walk and few-piece) hold
arithmetically and logically. The displayed remainder is exactly the complement of the priced sectors, with allowance
$1.908\cdot10^{-5}$. The errors found are an attribution, a redundant condition and wording. None changes a bound.

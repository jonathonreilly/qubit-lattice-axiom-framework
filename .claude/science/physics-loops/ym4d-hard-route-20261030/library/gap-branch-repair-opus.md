# Row 2126: repair of the row-1892 residual at beta = 13/20 by Haar-contracted pricing (Claude Opus 5.5)

Status: complete (2026-12-03). Lane-relative paths `library/...`; my scripts are `ym4d-branch-repair/<name>`.

Author of the proof under repair: Codex (gpt-6.2-astra), FINISH row 1892, `library/gap-strong-branch-astra62.md`,
building on row 1886 `library/gap-strong-cluster-astra62.md` (checked in row 1893). The repair idea is from
rows 2116/2117 (`library/gap-sfsheet-repair-astra62.md`, check `library/gap-sfsheet-repair-check-opus.md`) and
row 2118 (`library/gap-walks-push-astra62.md`). The rooted-logarithm consumer is the account of Ethan Sussman and
Levent Alpoge, written with Claude and Codex (`YM4_sketch_500.tex` 1302-1326, 1357-1373, as cited in row 1892).

## 0. Criteria fixed before any computation (written first)

F1 (falsifier, examples). For the 84-face and 109-face residual supports of row 1892 (lines 953-957, 980-982),
compute the exact Haar-contracted face cumulant summed over all spins at beta = 13/20, times e^{lF},
l = 101/1800, times the number of placements through a fixed face (an upper count). Budget share: these two
families must each cost less than 1/1000 of the physical allowance 253/5000. A failure here kills the repair
(it would mean a single contractible family exceeds the budget).

F2 (falsifier, recursion). Price every exceptional patch (at most eleven faces, fewer than two Haar boundary
walks) by its Haar-contracted interface weight, and run the row-1892 branching recursion with that price.
The repair passes only if the recursion closes with total residual charge <= 253/5000 per face (physical),
and separately I report whether 9/2500 (literal) holds. If it does not close, I stop, name the binding patch
type, and report the largest beta at which it closes. No floating point or Monte Carlo is decisive; every
decisive number is an exact integer or Fraction (python3 -I).

N (normalisation, before anything else). Haar on SU(2) = S^3: E[x_0^2] = 1/4, E[x_0^10] = 21/512; one
fundamental cube boundary has Haar-contracted activity 4 r_1^6 (row 2116 eq. (1) check).

## 1. Normalisation (done first)

**PROVED (exact, `ym4d-branch-repair/exact.py`).** With $x=\tfrac12\operatorname{tr}g$ (one $S^3$ coordinate),
$E x^{2j}=\binom{2j}{j}/(4^j(j+1))$, equal to the recurrence product $\prod_{i\le j}(2i-1)/(2i+2)$. This gives
$E x^2=1/4$ and $E x^{10}=21/512$ by both routes. A fundamental cube boundary: Schur integration gives
$\int\prod_{p}\chi_1(U_p)=2^{V-E}=2^{-4}$, times $b_1^6=(2r_1)^6$, so $4r_1^6$, the value used in rows 2116-2118.

## 2. The residual being repaired (step 1, restated from row 1892)

Row 1892 (lines 553-568, 943-947) defines $\mathcal R$: supports with $F\ge17$, $B>F/512$, $P>1+F/128$, outside the
unit-cube, tube, simple-loop-tree and cactus families. The final residual removes further the sheet-cut networks,
supports with zero or one nonzero patch boundary, supports with all patch boundaries equal, keeps only typed terms
with $F_o>F/10$, drops the pure-odd terms with $16P\le F$, and drops the trivalent and two-walk classes. Covered
charge $<11/2500$. Sufficient allowances on the final residual: $9/2500$ (literal $1/125$ test), $253/5000$
(gap and purity), $143/5000$ after removing all simple trivalent networks. Every residual support has an
exceptional patch (at most eleven faces, fewer than two boundary walks using some link once). Test quantity:
$\sum_{S\ni p}|k(S)|e^{lF}$, $l=101/1800$, $\beta=13/20$, periods $\ge10$, fixed centre signs.

## 3. Falsifier F1: the 84- and 109-face examples

**PROVED (exact rational upper bounds, `ym4d-branch-repair/exact.py`).** In both examples every branch link has
degree three or the middle loop has degree four (row 1892 lines 953-957, 980-982), so the cumulant is the moment.
At fixed labels the activity is the product of patch scalars and loop multiplicities: an annulus of area $f$
contributes $r_j^f$ in modulus, a disc cap $d_jr_j^f$, a trivalent loop at most 1, the four-valent middle loop of
the 109-face support at most $\min(d_a,d_b)$ (caps $a,b$). Dropping all multiplicity constraints and using
$r_j\le t(\beta/6)^{j-1}$ (GL4), $t<4/25$ at 13/20, $e^{lF}\le(1-l)^{-F}$, and at most $384F$ placements per
fixed face:

| family | patch areas | rooted family charge at 13/20 | budget share $(1/1000)(253/5000)$ |
|---|---|---|---|
| 84 faces | 31, 31, 4, 17, cap 1 | $<1.4\cdot10^{-60}$ | $5.06\cdot10^{-5}$ |
| 109 faces | 41, 41, 4, 17, caps 1 and 5 | $<4.2\cdot10^{-79}$ | $5.06\cdot10^{-5}$ |

F1 PASSES by about 55 orders of magnitude. Both supports are contractible, so they also lie in the lifting class
of section 4 and are paid a second time there. The examples were never the danger; the danger is the sum over
geometry.

## 4. The main proved lemma: every support with even odd-direction winding is paid by the walk bound

### 4.1 The face test on all-even tori at 13/20

**PROVED (row 2118 machinery, CITED; new final comparison).** Row 2118 (checked by row 2119, HOLDS) proves on
every rectangular four-torus with all periods even and $\ge6$, every fixed plaquette sign assignment, an
edge-rooted bound for the Wilson character polymer gas. Its only coupling-dependent step is the record comparison
$y^K(A_2/A_1)^Fe^{(c+s)E_s+(c+u_*)E_u}\le x^K$ with $y=\beta/4$, $r_1=yA_2/A_1$, $E_s,E_u\le F\le K$.
A face mark $e^{lF}\le e^{lK}$ is absorbed in the same way: it suffices that $y\le x$ and
$r_1e^{2c+s+u_*+l}\le x$. All walk masses depend only on $x$ (row 2118 formulas for $S,Z_s,Z_u,H,D$).

At $\beta=13/20$ take $x=87/500$, $a=s=43/10000$, $u_*=77/10000$, $b=0$, $c=a$. Exact Fractions give
$Z_s+D<43/10000$, $Z_u+2D<77/10000$, $2S<1$, $25x^2<1$; and with $\tau=169/1600$,
$r_1\le\frac{13}{80}\frac{1+(\tau/3)/(1-\tau/8)}{1+\tau/2}<0.15986$, $z=3(43/10000)+77/10000+101/1800<1$,
$r_1/(1-z)<87/500$, $13/80\le87/500$. Hence, uniformly over even tori, signs and edges $e_0$,
$$\sum_{\Gamma\ni e_0}|\phi_\beta(\Gamma)|\,e^{a|E(\Gamma)|+lF(\Gamma)}<\frac{43}{10000}<a,\qquad 0<\beta\le\frac{13}{20},$$
monotone in $\beta$ because $t,y$ increase. (With row 2118's own constants unchanged the face-marked
comparison also holds at 13/20: $r_1e^{77/2000+l}<0.1766<9/50$, planted mass $<73/10000$.)

The face cumulant $k(S)$ is the squarefree coefficient of $\log Z(y)$ with polymers = link-connected face sets,
incompatible when they share a link. The KP hypothesis with $a(\Gamma)=a|E(\Gamma)|$, $d(\Gamma)=lF(\Gamma)$ follows
by summing the display over the links of $\Gamma$. The rooted KP bound (the step row 1892 uses at its line 661)
gives $\sum_{S\ni p}|k(S)|e^{lF}\le\sum_{\Gamma\ni p}|\phi(\Gamma)|e^{lF+a|E|}<43/10000$.

**Consequence (PROVED, given rows 2116-2119).** On every rectangular four-torus with all periods even and $\ge6$,
every fixed sign assignment (so every closed centre twist), $0<\beta\le13/20$: the full face-rooted sum, not only
its branched part, is $<43/10000<1/125$. Row 1892's literal and physical tests both hold there.

### 4.2 Lifting to the even double cover

Let $T$ have periods $L_i\ge10$, odd set $O$. Let $T'$ double each odd period (periods $2L_i\ge22$ or $L_i$), all
even, with the covering $\pi:T'\to T$ and deck group $\mathbb Z_2^{O}$. For a support $S$ let $X_S$ be the union of
its closed faces. Its monodromy sends a closed edge path to its winding numbers mod 2 in the odd directions.

**Lemma L (PROVED).** If the monodromy of $S$ is trivial ("$S$ lifts"), choose the component $S'$ of $\pi^{-1}(S)$
through a fixed lift $p'$ of $p$; it maps isomorphically onto $S$ (faces, links, vertices, orientations). Every
$B\subseteq S$ has the same Haar moment as its lift with the pulled-back signs, so $k_T(S)=k_{T'}(S')$ by the
moment-cumulant formula. $S\mapsto S'$ is injective. Therefore, at $0<\beta\le13/20$ and every fixed sign assignment,
$$\sum_{S\ni p,\ S\ \text{lifts}}|k_T(S)|e^{lF}\le\sum_{S'\ni p'}|k_{T'}(S')|e^{lF}<\frac{43}{10000}.$$

**Lemma W (PROVED).** If $S$ does not lift and $k(S)\ne0$, then some odd direction $i$ has a closed edge path of
odd winding, every $i$-slab is crossed by an $i$-link of $S$, the transverse graph of each such slab has minimum
degree $\ge2$ (no private link) hence a cycle of length $\ge4$ (periods $\ge3$), and the faces spanning distinct
slabs are distinct. So $F\ge4L_i\ge44$ and $S$ meets every slab in direction $i$.

**Corollary.** On every torus of the target family the following are paid by $<43/10000$: every support with fewer
than 44 faces, every contractible support, both residual examples, and every residual support whose cycles have
even winding in each odd direction. The only unpaid part of row 1892's residual is the **non-lifting** part:
supports with a cycle of odd winding in an odd direction ($F\ge44$, crossing every slab of that direction).
Allowance left for all non-lifting supports together: $1/125-43/10000=37/10000$ (literal),
$1/18-43/10000>0.0512$ (physical). This is not a strict weakening of row 1892's residual input (different set,
comparable allowance); the lead decides under rule 13 (d).

## 5. Why the walk bound stops at the non-lifting supports

Rows 2116-2118 need a **two-sided selection**: two selected links per plaquette, traversed in opposite
$X\to Y$ senses (row 2117, item 1). Encode it as $\omega:\text{links}\to\{-1,0,1\}$ with exactly two nonzero values
on every plaquette and zero oriented sum.

**Lemma P (PROVED).** A rectangular four-torus with three or more odd periods has no two-sided selection.
Proof: $\omega$ is a closed 1-cochain, so its sum $w_i$ along a straight $i$-loop does not depend on the loop. In an
$(i,j)$ coordinate slice ($L_iL_j$ plaquettes, each slice link in exactly two slice plaquettes) the selected $i$- and
$j$-links number $a+b=L_iL_j$, with $a\equiv L_jw_i$ and $b\equiv L_iw_j$ mod 2 (count loop by loop). So
$L_iL_j\equiv L_jw_i+L_iw_j$. Three odd periods $i,j,k$ give $w_i+w_j\equiv w_j+w_k\equiv w_i+w_k\equiv1$, whose
sum is $0\equiv1$. $\square$

**Exhaustive searches (exact backtracking with sound propagation; `ym4d-branch-repair/selsearch.py`,
`selsearch2.py`).** No selection on $(3,3,2,2)$ or $(3,3,4,4)$ (two odd periods, beyond Lemma P), nor on
$(3,3,3,2)$, $(3,3,3,3)$. Selections exist on $(3,2,2,2)$, $(5,2,2,2)$, $(7,2,2,2)$, $(3,4,2,2)$, $(3,4,4,4)$,
$(5,4,4,4)$ and on the diagonal quotients by $\langle(3,3,0,0),(6,0,0,0)\rangle$ with periods 2 or 4 in the other
axes. Neon's selection (verified valid on $2^4$ and $6^4$, `neon.py`) fixed on a single $x_1$-layer has **no**
completion on $(9,2,2,2)$ or $(9,4,4,4)$ (`wall.py`).

**ARGUED from these.** Selections on odd covers, where they exist, are not locally Neon's, so the short-walk
constants of rows 2116-2118 (4, 170, 1430, 73630, the zero-mark table, 27000) do not transfer without a new local
count. GUESSED: a selection exists exactly when the mod-2 image of the period lattice has dimension at most one.
Non-lifting supports whose odd-direction monodromy is three-dimensional have no two-sided cover at all
(Lemma P). This is the global-parity class; it is exactly what section 4 leaves open.

## 6. Steps 2-3 as briefed: Haar-contracted patch prices in the row-1892 recursion (falsifier F2)

**Step 2, PROVED (prices).** An exceptional disc patch of area $f$, label $j$, has fixed-boundary kernel
$d_jr_j^f\chi_j(g_\partial)$ (Euler characteristic one). Contracted exactly at a trivalent simple seam the
multiplicity is 0 or 1, so its Haar-contracted price is $d_jr_j^f$. Summed over spins with the two-step ratios
$r_{j+2}/r_j<9/1000$ (odd) and $<1/140$ (even) of row 1892:

| exceptional patch | row-1892 price | exact contracted price (spin-summed) | allowance in the 1892 recursion without discount |
|---|---|---|---|
| odd one-face cap | $(25/6)t$ | $\le 2t/(1-2\cdot9/1000)<2.04\,t$ | $(389/2000)/q<1.16$ times $t$ |
| even one-face cap | $10\,r_2$ | $\le3r_2/(1-(5/3)/140)<3.04\,r_2$, and $\ge3r_2$ when nonzero | see below |

A valid local price can be no smaller than the trivalent-seam value, which occurs (both examples carry it).

**Step 3, F2 FAILS (PROVED necessary test, `exact.py`, Lean `nec_fails_13_20`, `nec_fails_13_25`).** In the
row-1892 positive-density recursion (lines 855-876) an odd sheet parent pays $16FW_E$ for even children, $W_E$ is
the rooted even charge through a prescribed outside face, and the odd cycle sums need the effective odd mark below
the uniform torus radius $231/1000$ (its tail $(231/1000)(z/(231/1000))^F$ diverges otherwise). The one-face even
cap at that face alone forces $W_E\ge3s$, $s=r_2e^l$, and the odd weight per face is at least $q=te^l$ (an odd
fundamental sheet has exact activity $4t^F$). With lower bounds $t>0.15963$, $r_2>0.017143$,
$e^w\ge\sum_{k\le6}w^k/k!$:
$$q\,e^{16\cdot3s}>0.402>\frac{231}{1000}\quad(\beta=13/20).$$
The recursion cannot close at 13/20 even with exact local prices. **Binding patch type: the one-face adjoint
(label-two) cap, the cap $Q$ of both examples**, through the even-child contact charge. Since $t,r_2$ increase in
$\beta$, the same test fails for every $\beta\ge13/25$ (lower bound $0.238$ there); it is not excluded at
$51/100$ ($0.229$). So the briefed repair cannot close above $13/25<13/20$. I did not replay the full recursion
below $13/25$ (row 1892's separate parity proof gives the full test through $4/11$).

**ARGUED, not a proof.** The failure sits in the contact count, not the price: with coefficient one and the
one-face term only, $q\,e^{16s}<0.2266<231/1000$; charging an even child once per its four contacts gives
$q\,e^{4\cdot3s}<0.2107$ (upper bounds, `exact.py`). A recount of that kind is a change of counting, outside the briefed repair. The odd one-face
cap ($2.04t$ against $1.16t$) also needs a discount, but a much smaller one.

## 7. Consumers

**ARGUED.** Row 1892's gap and purity readouts use spatial cubes of side $512m$ and periodic time; an
excited-eigenvalue bound needs only even time periods, so they run on all-even tori, where rows 2116-2119 already
give the strong endpoint $7/10$ and section 4.1 gives the face test at $13/20$. The open odd-period question is
the literal test (and any consumer whose torus has an odd period).

## 8. Verification

All decisive numbers are exact Fractions or exact searches (`python3 -I`): `ym4d-branch-repair/exact.py`
(output `exact.log`; all assertions pass), `selsearch.py`, `selsearch2.py`, `neon.py`, `wall.py`, `show.py`.
`ym4d-branch-repair/Repair2126.lean` (Lean 4.36.0, Init only, `decide`, `#print axioms` on all eleven theorems)
checks only arithmetic: the Haar tenth-moment product, the four walk-mass inequalities at $x=87/500$, the
13/20 final comparison, and the F2 necessary inequalities at 13/20 and 13/25. I have no Lean binary; the lead
replays it. `lean_mirror.py` evaluates the same unreduced-pair arithmetic in Python: every statement is true
(largest numeral 274 digits). The written proofs (Lemma L, Lemma W, Lemma P, section 4.1) are not
machine-checked. No Monte Carlo or floating point enters a proof. The K1 embedded-sheet-cover assertion of row
1892 (lines 401-403) was not touched.

## 9. Credit

Row 1892 and its residual, the examples and the recursion are the work of the Codex (gpt-6.2-astra) author; row
1886 (`gap-strong-cluster-astra62.md`) and its check row 1893. The two-colour selection is Neon's and Carbon's
(rows 2105, 2016); the Haar projector walk bound and its check are rows 2116/2117 (and rows 2097/2101 for the
projector); the 7/10 walk bound and its check are rows 2118/2119. The rooted-logarithm consumer is the account of
Ethan Sussman and Levent Alpoge, written with Claude and Codex. New here: the face-marked comparison at 13/20,
Lemmas L, W, P, the selection searches, the exact patch prices and the F2 necessary test.

RESULT: killed (K3) for the briefed repair: with exact Haar-contracted prices the row-1892 branching recursion fails its necessary test at 13/20 (binding patch: the one-face adjoint cap; the recursion cannot close above 13/25). PROVED instead, at every 0<beta<=13/20, on every rectangular 4-torus with periods >= 10 (odd allowed) and every fixed sign assignment (so every closed centre twist): the face-rooted sum over all supports with even winding in each odd direction is < 43/10000 (rows 2116-2119 on the even double cover); on all-even tori this is the full test. Both examples and every support under 44 faces are paid; the open remainder is the non-lifting (odd-winding, >= 44 faces) supports, for which two-sided walk selections do not exist when three or more periods are odd.

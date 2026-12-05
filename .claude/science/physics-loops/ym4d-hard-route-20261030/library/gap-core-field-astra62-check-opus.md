# Check 1964 of row 1957 (gap-core-field-astra62.md), Opus

Checker: Claude Opus 5.5 (Anthropic). Author of the checked note:
gpt-6.2-astra at max effort (OpenAI). This is a cross-provider,
line-by-line check. It is research text. This check grants no status.

Sources read in full: the note `library/gap-core-field-astra62.md`, the
script `ym4d-core-field/check_bounds.py`, the Lean file
`ym4d-core-field/CoreField.lean` and its receipt
`ym4d-core-field/RECEIPT-CoreField.md`. Sources read in part: row 1912
(`gap-irx-dobrushin-astra62.md`: §1, §3, §4 "Extending the interval",
§5 in full, §6), row 1751 (`gap-cont-ct4-fable.md`, §§2-3), row 1924
(`gap-middle-arch-fable.md`, K1 and line 242), check 1956 in full, and
the band ledger entries of 2026-11-30. I did not reread rows 1143/1144,
1885/1894 or the Sussman-Alpoge sources.

Branch head at the start: `ec4f87346` (then `48f4c3d33` after the lead's
record commit). File hashes (SHA-256 prefix) agree with the receipt:
`CoreField.lean` 8b3f04c898d86718. Script hash 77410f6aa2fb8bf7.

Runs by this checker:
- `python3 -I ym4d-core-field/check_bounds.py` from the lane folder, one
  BLAS thread: exit 0, under one second. The printed lines agree with the
  receipt.
- A separate scratch script (outside the repository, not committed)
  recomputed every load-bearing constant in `Fraction` by its own
  formulas. All assertions passed. Details are under each item. It is a
  different implementation of the arithmetic, not a different
  derivation of the analytic lemmas.
- I did not run Lean. The receipt records the lead's Mac mini run (exit 0;
  every CoreField theorem depends on no axioms).

## Item 1. The meaning of entry: HOLDS WITH CORRECTION (substantive)

**Short answer.** For Rules (3) and (P), entry into the scalar-exempt
ball tells nothing new about the Wilson model. All the information that
the consumer reads sits in the finite-period residue of $\log Z_f$. The
note pays that residue with row 1912's period comparison applied to the
**fine** Wilson model directly. So entry is shown exactly where the fine
model already lies in a row-1912 ball. The consumer's consequence
survives there, but it was already available without any block step.
No twin contradiction arises, because outside that range the residue is
not bounded and entry is not shown.

**1a. The field part of each rule carries no fine information.**

- Rule (P). Formula (P) says
  $\rho'(V)/Z_f=\sum_S\prod_{p\in S}\eta\sigma_px_p(V)$ with
  $\eta=m_y/248832$. The right side depends on the fine law only through
  the constant $m_y$. The rule chooses that constant itself. The note
  also allows the frozen bias $m_{11/25}$. Then the normalized coarse
  marginal is **the same law for every** $y\ge0$, including $y=0$. I
  rederived (P): $E[B_p\mid\text{unmarked}]=m_y/3$ for every fine
  Wilson law, by the reflection across $S_\ell$. So the positive head is
  the bias that the rule puts in. It is not a transported Wilson
  coefficient. The positive covariance $\operatorname{Cov}(t_p,\sigma_px_p(V))$
  is a statement about the **joint** law of $(U,V)$. It holds (item 2c).
  The coarse marginal does not see it.
- Rule (3). On any set of coarse links that contains no complete
  circuit, the conditional law of $V$ given $U$ is exactly product Haar
  (the note says this in "The loss of local observables"). Every
  circuit has length $m=4\operatorname{lcm}(n_i)$ and winds in every
  direction. On $\mathbb Z^4$ the kernel is the trivial kernel: $V$ is
  Haar and independent of $U$.

**1b. Where the content goes.** For any exact map,
$\int\rho'/Z_f\,dV=1$ on every torus and in every sector. So the
normalized field part $G=\log(\rho'/Z_f)$ has partition function exactly
one, and it contributes **exactly zero** to $X(t)$, not just
$2^{-46}$. With the note's split
$\log Z_f=cN+\sum_{\rm spatial}+\sum_{\rm time}$, the coarse $X(t)$ of
row 1751, (X2), is
$$
 X^{c}(t)=\log\operatorname{avg}_z e^{T_z(t)},\qquad
 T_z(t)=n^3tL^4\big(p(L\mathbf n,z)-p_{\rm cyl}\big),
$$
where $T_z$ is the sum of the time-circle constants in sector $z$. The
scalar $cN$ and the spatial-circle constants are linear in $t$ and
common to the sectors, so they cancel. By (X3), $X^c(t)=X^{f}(Lt)$. So
the time-circle constants **are** the fine finite-time correction,
divided over the $n^3$ time circles. Each circle carries
$T_z(t)/n^3$.

**1c. How the note pays the residue.** The bound (5) is (19) of row 1912
applied to bare Wilson on the fine lattice. That needs the fine model
itself inside a strict row-1912 test.
- Near the requested input, the note uses test (17) at zero radius. Row
  1912, (18), gives that test for every bare $\beta<3366/7625$. I
  checked $11/25+1/30720<13201/30000<441/1000<3366/7625$ exactly.
  So $13201/30000$ is outside row 1951's literal zero-step ball (head
  capped at $11/25$), but it is **inside** row 1912's own certified
  Wilson range. At $s=1+1/350$, (17) gives $q_*<0.99748<399/400$ for
  the fine model directly.
- At the larger side, $Y=b_0+\Delta/(30720b)$ is by construction the
  last coupling at which bare Wilson lies in row 1912's large-square
  ball with an excess plaquette term (the note says so: "This
  fine-input certificate itself ends at $Y$").

So the certified entry interval of (3) and (P) equals the fine model's
own certified interval. The coarse route then gives a weaker bound on
$X^f(Lt)$ (rate $\tfrac18\log s$ per coarse time) than the fine input
(rate $\tfrac L8\log s$).

**1d. Consequence for the consumer (row 1912 exit, row 1751 (X3), row
1924 "a seed for B(y_c), then Theorem S").** On $y\le Y$ the consequence
survives: (19) on the coarse side and (X3) give the fine bound. It adds
nothing to (19) on the fine side. For $y>Y$ the note shows no entry. Its
own (8) shows that entry of (3) or (P) at a fixed side $L$ forces a fine
spectral bound $Lm_i\ge(\log2)/2$. So at each fixed $L$, entry stops at
$y<45+180nL^2$. Twins with no finite-period decay (TWIN, the coexistence
variants of rows 1948 and 1953, U(1) at weak coupling) have time-circle
constants that do not decay. They do not enter. There is no
contradiction, and no information is lost: the scalar residue carries
all of it.

**1e. Is the scalar common and controlled?** Yes for commonality:
$c=L^4p_\infty(y)$ is one number for every period, spatial side and
sector. The spatial-circle constants depend only on the spatial periods.
Both cancel in $X(t)$ before and after the sector average (check 1956,
item 4). The residual meets row 1912's compatibility rules: the time
circles have size $t$ and never enter a truncation at $k<t/2$; the
spatial circles are the same on every time period and in every sector;
constants scale under $\theta\in[0,1]$. $p_\infty(y)$ exists at every
$y$ by the standard thermodynamic limit, but the note proves its Cauchy
bound (5) only in the certified range. Its value is not computed, and
the commonality argument does not need it.

**1f. Finding of this check (argued, not a new theorem).** In the
scalar-exempt form, with the finite-period residue allowed as global
circle constants, CORE no longer depends on the block map:
- (entry $\Rightarrow$ decay) For any exact map, entry plus (19) on the
  coarse side plus (X3) give fine finite-time decay of $X^f(Lt)$. For
  (3) and (P) the note's (8) also gives $Lm_i\ge(\log2)/2$.
- (decay $\Rightarrow$ entry) If the fine law has finite-size pressure
  decay in all four directions with $16L^4C_0/A\le 1/64-2^{-46}$, then
  Rule (3) enters, by (4) and the split (6). This holds for any input
  law, since (4) is uniform in it.

So for a class $B(y_c)$, CORE in this form is, up to constants, the
statement "each member has finite-size decay at a fixed finite scale".
That is the "seed for the class $B(y_c)$" of row 1924, line 242, which
row 1924 records as stopped by size. The block map, where the scale
chain should do its work, drops out. A useful CORE must forbid this.
One option: require the coarse representation to come from a local map
of the input representation, as in (L-k) of row 1751, so that a long
term on the coarse torus is bounded by long input terms, and no term is
computed from the global $\log Z_f$. A second option: count entry as
progress only from inputs outside the fine model's own row-1912 range.

**Correction to the note.** The RESULT line and the summary table must
say: (i) the field parts of (3) and (P) carry no fine information (the
(P) marginal is a fixed law given its bias); (ii) the finite-period
residue holds all of $X$ and is paid by row 1912 applied to the fine
model; (iii) $13201/30000$ is inside row 1912's (17) range for bare
Wilson, and $Y$ is the end of bare Wilson's own large-square
membership; (iv) hence these entries give no new seed and do not move
CORE. The last paragraph of the note ("The common scalar and its
finite-period residue account for the difference") points at this, but
the RESULT line reads as progress on CORE.

## Item 2. The three constructions

### 2a. "Integrate the coarse vertex rotations first" (kernel (D)): HOLDS

- Actual marginal. Fine gauge invariance at the coarse vertices plus
  Fubini gives $\rho'=Z_f\,E_\mu\exp F_U$. I agree.
- Polymer gas. Odd degree at a vertex dies under $g_a\to-g_a$. Polymers
  are connected even edge sets, conflict at a shared vertex. Minimum
  size 4. HOLDS.
- Count $7^{k-2}$. Rotate an Euler circuit to start at $i$ in the fixed
  direction; $k-2$ free steps with at most 7 choices; the last edge is
  forced (no parallel edges). HOLDS. Vertex sum at most $4B$ by the
  eight incidences and degree at least two. HOLDS.
- Constants. $B=\sum_{k\ge4}7^{k-2}15^{-k}=49/27000$ (exact; partial
  sums agree), $4B<1/128$, $(1/16)(128/127)<1/15$. The extra factor
  $(1+K^2)2^{-K}$ has maximum $17/16$ at $K=4$ (checked to $K=59$; the
  ratio is below one for $K\ge3$). So $r(F_U)\le833/432000<1/512$.
  HOLDS.
- Head. $\sup_{K\ge4}K4^{-K}=1/64$, so
  $\delta_i\log\rho'\le B/64$. The antipodal flip gives
  $|4\int x_p\log\rho'|\le4(B/64)E|x_p|\le B/32=49/864000$, using
  $E|x_p|\le1/2$. HOLDS.
- Degree seven. $F_U$ starts in degree four, so $\operatorname{Var}F_U$
  starts in degree eight. HOLDS.
- First two-loop coefficient. I rederived the vertex integrals with
  $\langle u,v\rangle=\operatorname{Re}(uv^*)$. Three joins give $4^{-3}$
  and $\operatorname{Re}((V_p)^*\,g A_p g^*)$. The last integral
  $\int gAg^*dg=\operatorname{Re}(A)$ gives $4^{-3}x_pW^A_p$. The
  two-plaquette coefficient $4^{-6}x_px_q\operatorname{Cov}_\mu(W^A_p,W^A_q)$
  HOLDS.
- The bound $|\operatorname{Cov}|\le\min(1,2^{31}s^{-d_f})$: read, not
  rederived from (10) of row 1912. It is not load-bearing; the note uses
  it only to say that it cannot pay $2^{|X|}$. Lean `smallScale` checks
  its integer product.
- The full uniform norm of (D) stays open, as the note says.

### 2b. "A local exact step with an all-orders field bound" (Rule (3)): HOLDS, scope per item 1

- Kernel. Positive since $\alpha<1$; integrates to one; vertex gauges
  absorbed by left multiplication at the start vertex of each edge,
  fine endpoint gauges by right multiplication. I checked that the
  successor of $e$ starts at the end of $e$, so both absorptions are
  consistent. HOLDS.
- Orbits. The fourth successor translates by $(1,1,1,1)$ in one signed
  order, so every orbit has length $4\operatorname{lcm}(n_i)$ and winds
  in every direction. The script replays this on $10\times10\times6\times6$
  with a mixed-sign order. HOLDS.
- Expansion. A term survives only if each selected edge's predecessor
  (in the same order) is selected. So it is a union of complete,
  edge-disjoint circuits. HOLDS.
- Bound (4). Compositions $2^{a-1}$, list overcount $(Md^3)^a$, support
  at most $2ma$ edges, Lipschitz factor $a$. Then
  $(1+2ma^2)[2d^3(4\alpha)^m]^a\le2^{a(1-2m)}$. I checked the
  inequality exactly for $m=24,\dots,196$ and $a\le5$, and the hand
  steps ($d^3\le2^m$, $1+2m\le2^m$, $a^2\le4^{a-1}$,
  $(m-2)(a-1)\ge0$). With $m\ge24$, $r(G)<2^{-46}$. HOLDS for every
  input law, so for every $y\ge0$.
- Zero head in the single order. HOLDS (odd edge multiplicity on a
  face cannot be a union of winding circuits).

### 2c. "A block that retains a local Wilson plaquette signal" (Rule (P)): HOLDS WITH CORRECTION

- Exact marginal (P). Selection probability $6^{-4|S|}$ for
  edge-disjoint $S$; conditional independence of marked links given the
  unmarked ones (no fine plaquette holds two marks); $E[B_p\mid\cdot]=m_y/3$
  by the reflection across $S_\ell$. So
  $\eta=\lambda m_y/(3\cdot6^4)=m_y/248832$. HOLDS.
- $|D_p|\le1$ and $|B_p|\le2/3$. HOLDS.
- Head bounds. $y(1-y)/4\le m_y\le1$ on $0\le y<1$; on
  $[11/25,3/5)$, $11/62208000\le\eta\le1/248832$. HOLDS.
- Residual (P1). At most 21 conflicting faces (20 others plus itself);
  $21\cdot(1/128)\cdot2\le1/2$; six marks per link give $3/32$;
  $16\cdot128\eta\le2/243$; the cost ratio
  $(1+4(k+1)^2)/(1+4k^2)\le4$. So the tail from $k=2$ is
  $(3/32)\cdot17\cdot(2/243)^2=17/157464<1/8192$, and the zero-head
  bound is $5/1296$. HOLDS.
- Positive covariance. $E[\sigma_px_p(V)\mid U]=\lambda B_p/(4\cdot6^4)$;
  off the selection event the four links of $p$ are independent Haar.
  $t_pD_p=(|S_\ell|^2/36)(\langle U,P_\|\rangle\langle U,P_\perp\rangle+\langle U,P_\perp\rangle^2)$,
  and the reflection kills the first term. HOLDS.
- Fitted head $\eta+\tfrac{31}{6}\eta^3$: $\tfrac43M_4=1/6$ with
  $M_4=1/8$, and 20 conflicting faces at $4M_2^2=1/4$ each. Total
  $31/6$. HOLDS. The tail factor $(3\cdot65/32^2)(2048\eta)^4$ HOLDS.
- Head enclosures. A separate degree-60 Taylor evaluation gives
  $10^{12}\eta=438541.934\ldots$ at $11/25$ and $438574.630\ldots$ at
  $13201/30000$, inside the stated integer brackets. The Lean
  `headEnclosure` coefficients match $M_{2j}=1,\tfrac14,\tfrac18,\tfrac5{64},\tfrac7{128}$.
  HOLDS.
- **Correction.** "Retains a local Wilson plaquette signal" holds only
  for the joint law of fine and coarse fields. The coarse marginal is a
  fixed law given the bias (item 1a). The "positive head" is the chosen
  bias.
- Side-two spatial variant: marks at even bases in one direction cannot
  share a fine plaquette. HOLDS. Reflection-positivity paragraph: read,
  not checked line by line; not load-bearing.

## Item 3. Finite period scalar and the fixed-side bound

### 3a. "The scalar left by a finite period": HOLDS, scope per item 1

- (5). It is (19) of row 1912 for the fine model, per fine site, with
  $\Omega=s^{-1/8}$ for $s\le\sqrt2$. In the proof of (19) the
  transverse volume enters only through the block count and the link
  count, so the rectangular form holds. Spatial comparisons permute the
  axes; all fine periods are far above $N+2$. HOLDS.
- Split. $N/u$ spatial circles and $N/t$ time circles; the sum plus
  $cN$ equals $L^4Np(L\mathbf n,z)=\log Z_f$. Each link lies in at most
  one circle of each kind. Cost (6):
  $3C_0L^4u2^uA^{-u}+C_0L^4t2^tA^{-t}\le16L^4C_0/A$ when $A\ge4$.
  HOLDS.
- Near the requested input: $\tau=s\cdot441/440$; (17) ratio
  $<199/200$; $C_0=2^{38}$; $L=2^{25}$; $A\ge2^{209}$; (6)
  $\le2^{-67}$. Exact. HOLDS.
- Table. $j=350$: (17) ratio below $399/400$ (margin
  $2.59\cdot10^{-5}$); $C_0<2^{33}$; $A\ge2^{23}$; six-period bound
  $2^{2+64+33+12-138}=2^{-27}$. $j=1000$: ratio below $39999/40000$
  (margin $2.02\cdot10^{-6}$); $C_0<2^{42}$; $A\ge2^{32}$; $2^{-64}$.
  HOLDS.
- Larger interval. $\Delta\ge2^{-234}$; $s=1+2^{-278}$ since
  $8h\le2^{44}$; $1-q\ge2^{-235}$; $C_0<2^{606}$
  ($2^{3+86+2+235+279}=2^{605}$ plus $16r$); $L=2^{292}$ gives
  $A\ge2^{2048}$ and (6) $\le2^{4+1168+606-2048}=2^{-270}$. The smaller
  side: $\Delta>2^{-12}$ (Lean `carbonMargin`), $C_0<2^{162}$,
  $A\ge2^{512}$, $2^{-74}$. The exact $Y$ fraction matches the script
  and Lean `certifiedEndpoint`. HOLDS. The lower bound $480(y-b_0)$ for
  any head at most $b_0$ repeats check 1956, item 2, on the fine
  lattice. HOLDS.
- Totals. $17/157464+2^{-27}<1/64$ and $2^{-46}+2^{-67}<1/64$. HOLDS.

### 3b. "A finite upper bound when the block side is fixed": HOLDS (inputs from rows 1143/1144 not reread)

- Convexity step $1-u_T\le\langle A\rangle/V\le2[F_T(y/2)-F_T(y)]/(yV)$:
  $\langle A\rangle_s$ decreases in $s$, and the three time-space
  orientations each contribute a nonnegative term. HOLDS.
- $s^{3/2}I(s)$ increasing, hence $I(y/4)/I(30y)\le120^{3/2}$; and
  $9\log120<45$ since $\sum_{k<8}5^k/k!>120$. HOLDS.
- (7): $Lm_i\ge1/(8\cdot20001)$ and $m_i\le45Ln/(y-45)$ give
  $y\le45+7200360nL^2$. HOLDS.
- (8) for (3) and (P): Haar means per site, common short lifts, tails
  $4r2^{-k}$, $|\int G|\le4\cdot2^{-8t}$ since $m\ge4t$. This gives
  $Lm_i\ge(\log2)/2$ and $y<45+180nL^2$; $7245$ at $n=10$, $L=2$.
  HOLDS. This is the (entry $\Rightarrow$ decay) half of item 1f.
- (D) under entry: $\beta<1/1024$, contraction below $1/16$,
  $Lm_i>1/32$, $y<45+1440nL^2$. HOLDS.
- Existence of a maximum: standard compactness (Arzelà-Ascoli on each
  finite support, closed compatibility conditions, lower
  semicontinuity of the norm). Read; I found no error.

## Item 4. Fine coefficients, summary table, script and Lean

- $d_j$: tail ratio at most $3/[5(j+2)]$, factor $5/2$ from
  $e^{-3/5}\ge2/5$. $(1-v)^{-2}-1\le3v$ for $v\le1/8$. For $F=576000$,
  $j=12$ gives $v=59049/187128906250<2^{-19}$, and $j=11$ does not.
  HOLDS.
- (P) with a truncated bias: $|\Delta m_y|\le3d_j$; the rooted cost
  $(9/32)d_j\sup_kk(1+4k^2)(2/243)^k=5d_j/432$ (maximum at $k=1$).
  HOLDS.
- (3) with a perturbed fine measure: $3v\,q/(1-q)^2+2q^h$. HOLDS.
- (D) on a fixed torus: $a\le B\le b$, $\delta_iD\le\alpha/(1+\alpha)=1/65$,
  the two tail terms. HOLDS. It is volume-dependent, as the note says.
- Haar moment formula and the rational log series: standard. HOLDS.
- Summary table. Rows for (3) and (P) are correct as numbers. They need
  the scope words of item 1. The row "Rule (3), any side including two,
  any finite $y$" is right only for the normalized field part; at side
  two (6) cannot pay the residue, since $A=s^{1/4}<4$. The table says
  so.
- Script. It computes in `Fraction` what the note states: the orbit
  and head constants, (P1), the two head enclosures, (17) at the three
  inputs, the scalar exponents, the Carbon margin from the integer
  profiles (asserted equal to the stored `q_upper`), $Y$, the routing
  replay and $d_j$. HOLDS.
- Lean. Every theorem is a natural-number or `Fraction` comparison by
  `decide +kernel`. I matched each to its note line: `orbitArithmetic`
  (B, 833/432000, 49/864000), `localPlaquette` ((P1), 5/1296),
  `targetHeads` (enclosures, 31/6, totals), `smallSquare`/`shorterSides`
  ((17) in the cross-multiplied form
  $[(83/85)+(1-1/J)(31/5)]\tau<(1-1/J)(36/5)$, which is (17) at
  $\rho_s=0$), `carbonMargin`/`certifiedEndpoint` ($\Delta$, $Y$),
  `largeScales`, `fixedSideObstruction`, `fineTaylor`. The analytic
  steps are hand proofs, as the receipt says. HOLDS.
- Minor. The Verification section still says the kernel check is
  pending. The receipt now exists. The note header names `cc8c65480`;
  the runner commit is `ec4f87346`.

## Summary

| Item | Verdict |
|---|---|
| 1. Meaning of entry | HOLDS WITH CORRECTION (substantive): entry is true on $y\le Y$, but the field parts of (3) and (P) carry no fine information; all of $X$ sits in the time-circle residue, paid by row 1912 applied to the fine model, whose own certified range is exactly the entry range; no new seed; in this form CORE is map-independent and equals a finite-scale decay statement for the class |
| 2a. Kernel (D) after vertex rotations | HOLDS |
| 2b. Rule (3), all-orders bound $2^{-46}$ | HOLDS (scope per item 1) |
| 2c. Rule (P), head $m_y/248832$, residual $17/157464$ | HOLDS WITH CORRECTION: the signal is in the joint law only; the coarse marginal is a fixed law given the bias |
| 3a. Scalar split, (5), (6), table, $Y$ at $L=2^{292}$ | HOLDS (scope per item 1) |
| 3b. Fixed-side bounds (7), (8), maximum | HOLDS (rows 1143/1144 inputs not reread) |
| 4. Fine coefficients, table, script, Lean | HOLDS (Lean not rerun by this checker) |

VERDICT: HOLDS WITH CORRECTION - the arithmetic and the exact-marginal constructions of row 1957 are right (Rule (3) field part below 2^-46 at every y, Rule (P) head m_y/248832 with residual 17/157464, entry with residual 17/157464 + 2^-27 at 13201/30000 and through Y at L = 2^292), but entry carries no information about the Wilson model: the field parts are fixed or Haar laws, all of X(t) sits in the finite-period residue of log Z_f, and the note pays that residue with row 1912 applied to the fine model, whose own certified range (bare Wilson below 3366/7625 in (17), and up to Y in the large square) is exactly the entry range; so no new seed follows, and the scalar-exempt CORE with circle-constant residues is equivalent to a finite-scale decay statement for the class itself, independent of the block map, and needs a locality condition (as in (L-k) of row 1751) to be a useful target.

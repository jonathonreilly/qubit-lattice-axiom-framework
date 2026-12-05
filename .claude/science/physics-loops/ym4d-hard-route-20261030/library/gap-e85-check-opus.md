# Row 2179: check of row 2178 (gap-e85-repair-astra62)

Checker: Claude Opus 5.5 (this session). Lane clone at `405e87b44dc3` (Dec 5 04:01). Read only. No Lean runs.
Scratch Python in `scratchpad/work/`.

## Progress log
- Read the brief, the row-2178 note, and all files in `ym4d-e85/`.
- Read context: row 2174 note and Prices/Tables.lean, my row 2175 check, row 2177 check, row 2169 corner growth and winding tilt, FINISH rows 2159/2165/2169/2172-2176 (row 2177/2178 rows are not yet in FINISH.md at this clone).
- Reusing my own geometry from row 2175 (`scratchpad/py/geom.py`, built from the colour formula, matched all 192 Board.lean rules then). New scripts go in `scratchpad/work/`.
- `work/short_ret.py`: exact $\mathbb Z^4$ returns (no fold) within ten steps. Returns from node 0 at lengths 4..10: forbid slot 0: 3,154,1797,32252; forbid slot 4: 4,152,1856,32776; all first arcs: 4,184,2180,38912. Exact lattice per-target maxima for $s=1..9$ equal the lane caps 1,2,4,8,36,184,537,2180,8457. Lower bounds on $P(\tau\le10)$: 0.022156 (A) and 0.023803 (B), both $\ge 21/1000$. $Q$ sum $=2672207/1953125=1.36817\le137/100$.
- `work/tables.py`, `work/cmp.py`: own arc-state DP (explicit successor loop, not the vertex recurrence) for O (exact ints), C (exact ints), M (mod $2^{64}$ plus float64, exact value recovered). All 29+24+24 entries of `returns.tsv` reproduced exactly.
- `work/words.py`: exact $\mathbb Z^4$ cyclic words at node 0 with exact link-set marks: length 4: 4 words, none zero-mark, all $\pi=0$; length 6: 168, of which 24 zero-mark (the cubes) and exactly 24 with $\pi=0$; length 8: 1428, 4 zero-mark, 228 with $\pi=0$.
- `work/price.py`: own exact Fractions of $o,z,v,d,f,W,T,U,Z,C,H,J,P$ from the note's formulas, my DP tables and row 2174's Tables.lean counts. All three endpoint inequalities and the table margins hold.
- `work/e85.py`, `work/corner.py`: exact E-85 sector arithmetic, Bessel series enclosure, K3 test; brute-force corner weights (no Fourier).

---

## 1. First-return middle kernel: HOLDS

- Supermartingale. With $I_{i+1}\in\{0,1\}$ and $(1-\rho_*)F_{i+1}\ge1$: $\rho_*^{I}F=F-(1-\rho_*)IF\le F-I$. So $\mathbb E_i[\rho_*^{I_{i+1}}F_{i+1}]\le C_0-\mathbb E_i(B_{i+1}+I_{i+1})=F_i-p_i$. The identity $\mathbb E_i(B_{i+1}+I_{i+1})=B_i+p_i$ is the martingale property of each event's conditional success probability, summed. On a release $F_i-p_i\le F_i-pF_i/C_0=tF_i$. Correct.
- $I_{i+1}\le1$: only the event born at the last earlier visit of $X_{i+1}$ can have its first return at $i+1$. Distinct success times are distinct repeated visits. With $g(s)\le\rho^{m-1}g(s-m)$ and $g\le1$, the middle's own repeats give at most $\rho^{\#\text{repeats}}\le\rho_*^{\sum I}$, compatible with the between-block $\rho$ split. Correct.
- Endpoints: no events before the middle ($B_0=0$); releases only at the first $(k-10)_+$ junctions, so all are resolved at the end ($B_k=0$). Hence $F_k=F_0=C_0$ and no prefactor. Row sum $5^kt^{(k-10)_+}$; reversal gives the same column sum; Schur. $T=\sum_{j\le4}w^j+w^5/(1-wt^2)$ is $\sum_j w^j t^{(2j-10)_+}$. Correct.
- $p$: $P(\tau\le10)\ge \mathbb E N_{10}/(1+\sup\mathbb E[\text{extra}])$ with $\tau\ge4$, so at most six steps remain. The Lean statement `birthProbability` encodes exactly this. My exact lattice counts give $0.022156$ (slot 0) and $0.023803$ (slot 4).
- $Q$: for $s$ moves ahead the outstanding births are at elapsed times $\ell-s$, $\ell\in\{4,6,8,10\}$, $\ell>s$ (the current junction's own event is excluded). The multiplicities 4,4,4,3,3,2,2,1,1 match `pendingOK`. One lift reachable for $s\le9$ since $18<26$. $Q=1.368170\le1.37$.
- Fold faithfulness: a same-type return within ten steps has cell displacement $z$ with $\|z\|_1\le5$; `tenLift` covers that ball. My unfolded $\mathbb Z^4$ maxima equal the caps 1,2,4,8,36,184,537,2180,8457 exactly, and my lattice returns 4,184,2180,38912 equal O[4..10].
- $\rho_*$: $\rho(17/20)=2(1+0.7225/24)/3=0.686736\le0.687$; at $\beta_0$, $0.68483$. $t=0.99539967$.

## 2. Tables O, M, C: HOLDS

- Recurrence: with $D_n=$ bias $+f_n$, `rowOK` reduces digitwise to $f_0=\delta$, $f_1=A_\chi f_0$, $f_2=A_\chi f_1-6\delta$ (the `seed<<<2·radix` term), $f_n=A_\chi f_{n-1}-5f_{n-2}$. All bias terms cancel exactly (12 or 7 bias units per side). Each side has 13 summands of digits $<2^{155}$, so no carry; 13 is fewer than 32. The Ihara step for $\pm1$ edge signs is right because $\sigma(e)\sigma(\bar e)=1$.
- `rotate` by $-\lfloor (j+\text{jump})/\text{phases}\rfloor$ reads copy $c+q$ into copy $c$; labels use $(j+s)\bmod$ phases. Consistent with cell $=$ phases·copy $+$ phase.
- Inversion: digits of $\sum_\chi$root$_\chi$ are $2^d2^{150}+\sum_\chi f_{\chi,n}\in(0,2^{160})$ since $|f|\le6\cdot5^{55}<2^{131}$; the right side is $<2^{159}$. Digitwise equality gives the averaged count. Uniqueness of the recurrence makes each witness the true signed sum. Ordinary slices: unsigned, digits $<6\cdot2^{155}$, chain of 57 checked steps.
- Labels: any labelling sends a lifted zero mark to bin 0. C has phase 1, so its label is a linear image of the 32-type residue $\pi$: $\pi=0\Rightarrow$ bin 0. Correct.
- Numbers: own arc-state DP reproduces every entry of `returns.tsv`.

## 3. Lifting and winding: HOLDS

- Each step moves a midpoint coordinate by at most 1, so width $\le i$, and complementary sides add at most 1 (the note's "two" is a valid looser bound). $i\le23$ gives width $\le25<26$.
- Core stripping: prefix and suffix cancel in the mark difference. A same-lift core of length $2j\le46$ with zero physical mark has zero lifted mark. $\pi$ needs no lifting. Unequal lifts differ by a period vector with a coordinate $\ge26$.
- Winding: `tilt` reproduces row 2169's inequalities ($F\in(2/5,2]$, row norm $\le8$). $W_n=6\cdot8\cdot5\cdot8^n(4/25)^{26}=240\cdot8^n(4/25)^{26}$; pairs give $6\cdot8\cdot25\cdot8^{2i}(4/25)^{26}=5W_i$. Correct.

## 4. Subtraction $D_i$ and caps: HOLDS

- A noncyclic vertex return of length $2i$ is tail$\cdot c\cdot$tail$^{-1}$. The tail face at the core avoids the two distinct faces $F_1\ne F_{\rm last}$ of $c$: 4 choices, then 5 per step. Maximal stripping recovers (tail, $c$), so the words are distinct, and they are noncyclic. Double counting on a homogeneous reference gives $4\cdot5^{i-j-1}L_j$ per root.
- Folded table $\ge$ #(lattice cyclic) $+$ #($D$ words) because projection is injective on rooted words. So the subtraction is legitimate before the min with the other upper bounds.
- $L_j$: my enumeration confirms 4 flats, 168 six-words, 24 zero-mark cubes per node, and $\pi=0$ for all flats. Even powers have zero mark. The table entries are correct lower bounds. Strong evidence: $O[6]-D_3=168$ and $O[8]-D_4=1428$ are exactly the lattice cyclic counts. At length 10, adding all tail-on-8-cycle words gives exactly $O[10]=38912$.
- Caps: $d_r$ is row 2159's collision identity plus $5W_r$. $d_i$ is the $k=0$ term of the CS tail, so $f_i=\min(V_i+W_i,d_i)$ is valid.

## 5. Block price $P$: HOLDS

- Lengths 4/6 for a fixed nonzero $h$: four-marks have multiplicity $\le2$ and $\pi=0$ (kernel `squaresModuloTwo`, my enumeration). They are disjoint from six-marks. Exactly 48 six-words have hash 0, and these are the 48 cube words, so every nonzero physical mark has a nonzero hash with multiplicity $\le16$. Hence the cost is $H+4x^4$ if $\pi(h)=0$, else $H+32x^6$. That equals $H+32x^6+\mathbf 1_{\pi=0}(4x^4-32x^6)$ when $8x^2\le1$.
- Sum over prefixes: all prefixes give $U/(1-2U)$. Prefixes with $\pi=0$ are a one-walk prefix ($C$, cubes removed from an upper bound) or $\ge2$ walks whose last walk matches the preceding residue ($2J$, through-link). That gives $C+2UJ/(1-2U)$. The two pieces of $J$ are valid: forget the residue and drop the 24 cube words, or use CS with the residue norm $d_i(v)$. Minimality makes every prefix physically nonzero. The residual-link rule and the halving at a complementary root are as in rows 2172-2174.
- $H$ for $i=11..23$ uses $d_i(z)$ by CS with a translated mark variable. No lifting is needed there.

## 6. Endpoint.lean and own exact margins: HOLDS

- Encoding: `admissible` has $0<1-2U$, $wt^2<1$, $8x^2<1$ and $\rho(17/20)\le\rho_*$. `planted` is $P+x^{14}<c$. `bareFugacity` is $r_{\rm hi}<x\,E_{\rm lo}(\kappa c)$ with $0<\kappa c<1$. `besselUpper` starts at $q_5\le\beta/12$ and applies $q_j=\beta/(2(j+1)+\beta q_{j+1})$ for $j=4,3,2,1$: four decreasing maps, so the result is an upper bound for $q_1$. $E_{\rm lo}\le e^{-y}$. $\kappa=2+7(1+687/1000)/10$. `ray`, `paired`, `finite`, `atDepth`, $U,Z,C,H,J,P$ match the note term by term (indices: sums $i=lo..hi-1$).
- My exact values ($\beta_0=808825368/10^9$, $x=199876962/10^9$, $c=4700771602/10^{12}$, depths 29/24/24): $t=0.9953997$, $T=100.568107$, $U=0.147014433$, $Z=0.003663150$, $C=0.028266135$, $H=0.001843022$, $J=0.058661550$, $P=0.004700771438$. $2U=0.2940289<0.295$. $c-P-x^{14}=1.1015\cdot10^{-12}>10^{-12}$. $xE_{\rm lo}-r_{\rm hi}=3.3109\cdot10^{-11}>3\cdot10^{-11}$. A separate 80-term Bessel series gives $r(\beta_0)=0.19691049797813$ and true slack $xe^{-\kappa c}-r=4.598\cdot10^{-10}$.
- The planted margin is about $10^{-12}$: thin but exact.

## 7. Extension and KP: HOLDS

The prices do not depend on $\beta$. $\rho_*$ and $t$ hold for every $|\beta|\le17/20$. $r$ increases in $|\beta|$ (tilted variance), and every nonempty activity vanishes at $\beta=0$. With $r e^{\kappa c}<x$, $2U<1$ and $P<c-x^{14}=a$, the forest argument of rows 2159/2165 gives rooted mass $\le P<a$ at exponent $a+b$, $b=x^{14}$. That is full KP with $a(X)=a|E'(X)|$. Same structure as row 2174 (my row 2175 check); $\kappa$ now uses $\rho_*$, which is conservative.

## 8. E-85 sectors at $x=21/100$: HOLDS (the three sector bounds); E-85 itself OPEN

- Enlarged walks: $S_*=0.1276605<1/7$, $3S_*/(1-6S_*)=1.636<3$. The finite part runs to length $22<26$ and the collision depth $2r=24<26$, so there is no winding outside the middle, and the middle acts on the torus. $h=1.0616677$, $h^{18}=2.936<3$, $h^6\cdot25/36=0.99442<1$, so $h^K\rho^D\le3^m$ when $18m+6D\ge K$ ($h>1$). Target version: $h^{25}\rho_{17/20}^4=0.99283<1$.
- $D=0$: each selected link has exactly two face incidences, in distinct faces. A doubled face forces a reversal. Circuits are determined by the face set, and a proper binary subcycle is a union of circuits with zero mark. So the face set is a minimal binary cycle, and the walks are primitive and distinct, with weight $4^mx^K$. $x4^{1/18}=0.22681<0.22977=(23/100)\eta$.
- Corner bound: brute force (no Fourier) gives max two-ray path weight $0.85676$; four-ray counts (2,12,63,260,793,1936) and (3,14,63,266,804,1904), the same as row 2169; prices $0.93747$ and $1.02813-2z^3-z^4=0.99717$. In all 27 known-edge cases there are at least 3 three-subsets and 28 four-subsets to delete (2 and 1 needed). Records are injective because only the whole minimal target terminates. The top-level step costs at most $5\cdot(1/5)=1$. A face touches at most 6 levels, so the probability is $\le6/26$. Jensen gives $[z(5/6)^{3/13}]^{|C|-1}$, and $(23/24)^{13}=0.57506<0.57870=(5/6)^3$. Valid for winding cycles too.
- $D>0$ pieces: the odd faces form a binary cycle by full parity. Pieces are connected (else a component is a zero-mark proper sub-multiset). A cycle piece avoiding defective vertices has multiplicity-1 faces, consists of complete walks and has zero mark. A pair on two degree-two vertices backtracks. Hence $h_0\le\sum_{s_v\ge2}s_v\le2D$. The pairings give $\prod(2s_v-1)!!$, and $(2s-1)!!g(s)=t_0^{s-1}{\rm Cat}(s)\le(4t_0)^{s-1}$. Tree encoding: attachment $\le(1-B)^{-4k}$, $u_0(1-B)^{-4}\le0.229081\le0.23$, root $\delta(6\cdot0.23+6\cdot0.0529)=0.0008487<B$. Budget rationals: $4<1.0801^{18}$, $4t_0/\delta^2<1.0041^{4096}$, $0.21\cdot1.0801\cdot1.0041=0.2277510<0.2277720=\eta u_0$.
- Tail: $(1+1/999)^{1000}>2$, so $\eta^{15000}<2^{-15}$. The three disjoint sectors total $4.381\cdot2^{-15}=1.33698\cdot10^{-4}<2\cdot10^{-4}$.
- **What remains open for E-85.** At $x=21/100$, $N=15000$, the blocks through a retained link with $K>N$, $D\ge1$, $4096D>K$, $18m+6D<K$ (or $18m+25D/4<K$ at the target visit factor), and $4^m(4t_0/\delta^2)^D>(\eta u_0/x)^K$. Their total must be $\le 1/5000-4.381\cdot2^{-15}=6.630\cdot10^{-5}$ in this allocation. Also not done: exact prices for blocks with $K\le15000$, and row 2176's GUIDE claim that $P\le0.0047$ closes 17/20. That is the route the row-2178 middle bound cannot supply at 17/20 (item 9). The E-85 sum counts each block once, unrooted; whether that is the quantity the 17/20 consumer needs is row 2176's statement, not checked here.

## 9. K3 at 17/20: HOLDS

$r\ge(\beta/4)/(1+\beta^2/24)=2040/9889=0.2062898$ (series: $r(17/20)=0.2063785$). The pole of $T$ is at $x=1/(5t)=0.2009243$, and $5t\cdot2040/9889=1.026704>1$. So $r e^{\kappa c}\le x$ and $wt^2<1$ are incompatible at 17/20 for this middle bound. This kills this price only.

## Errors and loose statements (none affects the endpoint or the sector bounds)

1. The section title says "Two sectors of E-85", but three disjoint sectors are priced (enlarged walks, $D=0$, $D>0$ pieces).
2. "Including the complementary sides increases width by at most two": the true increase is at most one. The stated bound is still valid.
3. "The parity-cover projection preserves row mass": no parity cover is used for this middle kernel (it acts on the physical torus). Harmless leftover.
4. Kernel scope is slightly overstated. "Every finite count checked by the Lean kernel" does not cover the lower bounds behind the $D_i$ subtraction (4 flats, 168 six-words, 24 cube words per node) or the identification of the 48 hash-zero six-words with the cube words. These are written conversions from row 2174's kernel-checked anchored list plus the written cube count, as in rows 2174/2175. I confirmed all of them by exact $\mathbb Z^4$ enumeration with link-set marks (Python, not kernel). The 168/24 lower bounds now enter the M and C subtractions, not only $48x^6$.
5. The local-oracle numbers (25, 121, 451, 1439.867, 3967) are GUIDE only and were not re-run. The quoted rates $451^{1/4}=4.6084$ and $3967^{1/6}=3.9788$ are arithmetically right.
6. Not checked: the repository/literature search paragraphs and line citations; the replay counts "425 invocations" and the RSS figures. I did confirm the receipt count: `axioms.txt` has 528 receipts (256 `sectorM`, 16 `sectorC`, 57 `ordinaryStep`; 16 axiom-free, 489 `[propext]`, 23 with all three standard axioms; no sorry, native or ofReduceBool).

## Scope

No Lean was run (the lead replays it). Statements about the kernel describe what the Lean propositions say. Cited and not re-derived: the forest identity, $|H(S)|\le M(S)$, visit-factor merging, rooted exploration and multiplicity conventions (rows 2159/2165/2166/2172-2174), and row 2169's tilt function (only its inequalities were rechecked here). My geometry is my own construction, which matched all 192 board rules in row 2175. My labels reuse the lane's `key` formula, which is a free choice that must match to compare numbers.

VERDICT: HOLDS at 808825368/10^9; E-85 sectors HOLDS

Reason: the new first-return kernel is a correct supermartingale argument. Successes are distinct repeated visits, $B$ vanishes at both ends so there is no prefactor, and $p\ge21/1000$ and $Q\le137/100$ hold with my own exact lattice counts, which equal the fold caps. The three new tables mean what the note says: the packed checks encode the signed Ihara recurrence without carries, and character averaging recovers the zero-label counts. My independent arc-state DP reproduces every entry of `returns.tsv`. The $D_i$ subtraction, the lifting and winding charges, the residue split in $P$ and the 16-fold hash multiplicity are valid. My exact fractions reproduce $2U=0.29403<0.295$, $c-P-x^{14}=1.10\cdot10^{-12}$ and fugacity slack $3.31\cdot10^{-11}$ at the stated witness. The three E-85 sector bounds are correct, including the corner bound $\sum_{C\ni f}(23/100)^{|C|-1}\le1$ (brute-force local weights, top-level step, Jensen). E-85 itself remains open in the sector $4096D>K$, $18m+6D<K$ with the piece budget failing, which must fit in $6.63\cdot10^{-5}$. The middle bound is K3 at 17/20. The endpoint depends on the lead's kernel replay and on the cited written rows.

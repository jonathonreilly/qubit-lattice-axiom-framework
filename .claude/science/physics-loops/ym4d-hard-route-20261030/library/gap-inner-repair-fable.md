# Row 2167, gap-inner-repair-fable: repair round for row 2165 (INNER-B)

Author: Claude Fable 5.2 (repair author under FINISH rule 13 (g); row 2165 was written by Codex gpt-6.2-astra)

Status of this file: written first, extended as the work went. Labels: PROVED, CITED, ARGUED, GUESSED. Paths are relative to the lane folder. Scripts are in `ym4d-inner-repair/` (scratchpad copy; the lead commits).

## Sources read

- **CITED.** `library/gap-inner-astra62.md` (row 2165) in full. `library/gap-forest-astra62.md` (row 2159) in full. Row 2116's conditional walk bound, `library/gap-sfsheet-repair-astra62.md` lines 25, 29, 88-100. Row 1892, `library/gap-strong-branch-astra62.md`, lines 218-272, 343-400 and 906-912. FINISH rows 2116-2119, 2157-2159, 2164-2167 (first 1800 characters each) and rule 13's kill labels.
- **CITED.** Credits. Carbon (agy), row 2016, and Neon (agy), row 2105: the four link colours. Rows 2097/2101 and 2116/2117: the SU(2) node projector and the two-colour walk bound. Rows 2118/2119: centre parity and blocks. Rows 2157-2159, 2164: forest gauge, hole rule, $|E'|\le17F/10$. Row 1892: minimal binary cycle counts and the tree of cycles. Row 2165: the majorant $M$, the two paid classes. Ethan Sussman and Levent Alpoge (with Claude and Codex): the account in which the KP hypothesis sits. Balaban: the multiscale papers behind that account. No bound from those papers is used here.
- Row 2166 (check of row 2165) was running. I did not wait for it. Row 1892 was never sent for a check (its FINISH row says so). Both facts matter below.

## Falsifier, fixed before computing

1. The exact inner value on two cubes with a common face, middle label 2, outer labels 1, must be $1/256$ in units of $b_1^{10}b_2$, by a derivation that shares nothing with row 2165's Schur and character steps. I use exact Haar tensors built from monomial integrals on $S^3$ and contract the network. The normalisation is accepted only if the same code gives $\int a^2=1/4$, $\int a^{10}=21/512$, the cube value $1/16$ and the one-link two-cube value $1/256$.
2. The literal split of the FINISH row (remaining price $139/10000-684171/10^8-704/100000$) is tested against an exact lower bound for the open sector. If the lower bound is larger, the literal split is dead and only a re-split can pass.
3. Positive test: a volume-uniform rooted bound for the open sector below a re-split price. A lower bound above every re-split price allowed by row 2165's two class estimates would be K3 for that style. A lower bound on the actual activity sum above the KP price would be K1.

(Results are appended below as they were obtained.)

## Result 1. The exact inner value on the smallest branched supports

**PROVED (exact computation, own derivation).** With normalized Haar links, $\int\prod_p\chi_{k_p}(U_p)$ equals $1/256$ for two cubes with a common face when the common face has label 2 and the ten outer faces have label 1. This holds for the straight pair and for the bent pair. It agrees with row 2165's table.

Method. Write $g=\begin{pmatrix}a+ib&c+id\\-c+id&a-ib\end{pmatrix}$ with $(a,b,c,d)$ uniform on $S^3$. The monomial integral is $\prod_i(2e_i-1)!!/\prod_{m<n}(4+2m)$ with $n=\sum e_i$ and even exponents $2e_i$. The script builds every link tensor $\int\prod(g\text{ or }g^\dagger)_{ij}$ entry by entry from these integrals. It then contracts the index network of the plaquette traces with exact integers. For label 2 it uses $\chi_2(U)=(\operatorname{tr}(U)^2+\operatorname{tr}(U^2))/2$. No Schur gluing, character product or pairing sum enters.

Normalisation checks in the same code: $\int a^2=1/4$, $\int a^{10}=21/512$, $\int(a^2+b^2+c^2+d^2)^2=1$, fundamental cube $1/16$ (so $(2r)^6/16=4r^6$), both ten-face shells $1/256$ (so $4r^{10}$), middle face kept with label 1 gives $0$, two cubes meeting in one link $1/256$ (so $16r^{12}$). The two networks for label 2 give $\operatorname{tr}^2$: $1/128$ and $\operatorname{tr}(U^2)$: $0$.

Files: `ym4d-inner-repair/haar_exact.py`, output `ym4d-inner-repair/haar_exact.out`. Run time 0.2 s, one thread. This checks the value. It does not check row 2165's relaxed value $5/512$; that number is a property of the two-colour walk bound and I re-derived it by hand only ($40/2^{12}$, same count as row 2165).

## Result 2. The literal split of the FINISH row fails; a re-split is forced

**PROVED.** At $\beta=4/5$, in every forest gauge of row 2159 and at every retained root $e$ whose selected pair contains the forest colour, the open sector's rooted sum of $M$ is at least $8160\,(15/77)^{12}>2.43\cdot10^{-5}$, before any link charge. The literal remaining price is $139/10000-684171/10^8-704/100000=1829/10^8$. So the named inequality is false with the literal numbers. This is a statement about the split, not about INNER.

Proof. Take a cube $A\ni e$ (12 choices). $A$ has exactly three links of the forest colour (row 2159, "Forest deletion"), so at least 8 retained links other than $e$. Take such a link $\ell$ and one of the 5 cubes $B$ with $A\cap B=\ell$ (row 2159, falsifier ii). This gives $12\cdot8\cdot5=480$ supports. The support determines $(A,\ell,B)$: $\ell$ is its only link of degree four and $A$ is the cube that contains $e$. With $\ell=e$ there are 30 more unordered pairs. Each cube is retained-connected and $\ell$ is retained, so each union is one polymer. Its fundamental colouring has $K=F=12$ and $N_s\ge11$, so $K-N_s\le1<36/32$, and $\ell$ has physical degree four. It lies in the open sector. Its term in $M$ is $16r^{12}$ (Result 1; also row 2159). All terms of $M$ are nonnegative. Finally $r(4/5)\ge15/77$ since $(\beta/4)/r=1+(\beta/4)I_3/I_2\le1+\beta^2/24$. The exact comparison $8160(15/77)^{12}>1829/10^8$ is in `ym4d-inner-repair/prices.py` (ratio 1.33).

**PROVED (arithmetic on row 2165's own two class estimates; those estimates are CITED and unchecked).** A re-split can raise the price. Row 2165's class-1 estimate needs $r/(1-17c/10)<1/5$. Its class-2 estimate needs $(194872/10^6)(9652/10^4)e^{L}<39/200$ with $L=(17/10)(c+s)$, $s\ge7036/10^6$. The largest admissible link charge is $c<0.014186$. The remaining price is then below $3.08\cdot10^{-4}$. The same two-cube family, now with its charge $e^{17c}$ (at least 17 retained links), is above $3.10\cdot10^{-5}$. So after re-splitting, INNER-B asks for an open-sector bound inside a window of ratio 9.9. No family I found fills that window. I have no K3 and no K1.

Reason the window cannot be reached with row 2165's tools: the open sector has no visit discount, so its strands cost $re^{17c/10}\ge0.1996$ at $c\ge0.0139$ before any exploration charge. The two-colour walk count needs a fugacity strictly below $1/5$ and prices that are already above $7\cdot10^{-3}$ at $x=0.195$. The large $c$ comes from the two paid classes being bounded at $0.0068$ and $0.0070$. Class 2's bound is the whole planted walk mass and counts the single cubes again.

## Result 3. A sharper majorant: resolve all four link colours (surfaces instead of walks)

**PROVED (same argument as rows 2097/2101 and 2116, applied to every link; one author, unchecked; tested only on the supports listed below).** For a colouring $k$ let $K=\sum_pk_p$ and let $2s_\ell$ be the number of strand ends at the link $\ell$. Put $y=\beta/4$, $q(s)=2^s/(s+1)!$. Then

$$
\prod_pb_{k_p}\Bigl|\int\prod_p\chi_{k_p}(U_p)\Bigr|\ \le\ \prod_p\frac{y^{k_p}A_{k_p+1}}{A_1}\ \prod_\ell q(s_\ell)\ \sum_{\Sigma}\frac{\prod_{X\in\Sigma}2^{\chi(X)}}{\prod h!}. \tag{S}
$$

The sum is over multisets $\Sigma$ of closed connected surfaces made of square sheets, $k_p$ sheets over the plaquette $p$, glued in pairs along sides that lie over the same link, with no two sheets of one plaquette glued to each other. $h$ are the multiplicities of identical components.

Proof. Insert the symmetrizer on each $k_p$-strand block. Integrate every link with the projector $\sum_P|\epsilon_P\rangle\langle\epsilon_P|/(s+1)!$ of rows 2097/2101. A pair inside one block vanishes. After all links are integrated no group element is left. Each vertex circuit of a pairing tuple is a trace of a product of $\pm1$, $\pm\epsilon$, of modulus at most 2. The strand permutations are absorbed by relabelling slots, and a fixed multiset has at most $\prod k_p!/\prod h!$ labelled tuples, exactly as in row 2116. A tuple with $V$ vertex circuits has $E=2K$ glued sides and $K$ sheets. So $\prod_\ell(s_\ell+1)!^{-1}\,2^V\prod_p b_{k_p}k_p!=\prod_p(b_{k_p}k_p!/2^{k_p})\,\prod_\ell q(s_\ell)\,2^{V-E+K}$, since $\sum_\ell s_\ell=2K$. The Bessel identity $b_kk!/2^k=y^kA_{k+1}/A_1$ is row 2165's. $\square$

Consequences.
- **PROVED.** Per sheet the cost is $r$ and each repeated visit of a link costs at most $\rho_4=\tfrac23\sqrt{y/r}\le\tfrac23\sqrt{77/75}<0.6756$ at $\beta=4/5$. Indeed $\prod_py^{k_p}A_{k_p+1}/A_1\le r^Fy^{K-F}=r^K(y/r)^{K-F}$ (from $A_{k+1}\le A_2$) and $K-F\le\tfrac12\sum_\ell(s_\ell-1)$ because at most $2F$ links are occupied. With $g_4(j)=(y/r)^{(j-1)/2}q(j)$ one has $g_4(i+j)\le\rho_4g_4(i)g_4(j)$.
- **PROVED (hand count; exact value from Result 1).** On two cubes with a common face of label 2, (S) gives $82/20736$ in units of $b_1^{10}b_2$. The exact value is $81/20736=1/256$. The two-colour walk value is $5/512=202.5/20736$. Count: at each of the four middle links the middle sheet $m_1$ joins the outer face of cube $A$ or of cube $B$ (two choices; $q(2)=2/3$). A middle vertex has two circuits if its two links agree and one otherwise; the other eight vertices have one each. The 16 tuples have 4, 2, 0 agreements with multiplicities 2, 12, 2. So $\sum2^V=2^{12}(2\cdot16+12\cdot4+2\cdot1)=82\cdot2^{12}$, and $82\cdot2^{12}/(6^4\,2^{16})=82/20736$.
- **PROVED.** On a connected support of physical degree two with label 1, (S) has one term and is exact: $2^{\chi}r^F$. The winding tube and the four-band torus of row 2165's table get $r^{4L}$ and $r^{16}$, where the walk bound gives 16 times as much.

**ARGUED (pair averaging; it uses row 2165's class-2 estimate for each of the six colour pairs and both kinds of root, which I did not re-derive).** Row 2165's class 2 can be replaced by a geometric class. Let $N$ be the number of occupied links of all colours. If $f_\pi(k)$ is the walk bound of $k$ in the pair $\pi$, then $|{\rm coeff}(k)|\le\prod_\pi f_\pi(k)^{1/6}$ and Hölder's inequality gives $\sum_k\prod_\pi f_\pi^{1/6}\le\prod_\pi(\sum_kf_\pi)^{1/6}$. The visit excess averaged over the six pairs is $K-N/2$, because each link lies in three pairs. Row 2165's class-2 estimate has $s=v$ and uses only $|E'|\le17F/10$, and its block price is the same at both kinds of root. So it holds for each pair with the discount $\rho_\beta^{\,{\rm excess}_\pi}$, and the geometric mean of the six discounts is $\rho_\beta^{K-N/2}$. Hence the class "$K-N/2\ge3K/32$" is paid at the same price $704/100000$. The open sector becomes pair-free: $X+2Y<3K/16$ with $X=2F-N$ (half the total excess link degree) and $Y=K-F$ (extra strands). These supports are surfaces with sparse branch links and sparse extra sheets.

## Result 4. The surface tree test at 4/5, and exactly where it stops

Row 1892 has the needed count and the tree argument, at $13/20$. I rebuilt its cycle sum at weight $1/5$ from its tables.

**CITED (row 1892, one author, never checked).** Let $G(z)=\sup_f\sum_{C\ni f}z^{|C|}$ over minimal binary cycles. Row 1892's table $N_F$ for $F\le30$, its bound $N_F\le5^F/100000$ for $32\le F\le38$ and its torus tail $(176/625)(231/1000)(200/231)^{40}$ give $G(1/5)<522128/10^9$ (finite part $2.780\cdot10^{-4}$, of which the cube is $2.56\cdot10^{-4}$; middle $4\cdot10^{-5}$; tail $2.042\cdot10^{-4}$). Row 1892 and row 2165 quote $57/100000$. Arithmetic in `prices.py`.

**ARGUED (not a proof; the missing step is named below).** Fundamental labels. Decompose the support into face-disjoint minimal binary cycles $C_1,\dots,C_m$ with $m$ maximal. Row 1892, "Fundamental labels at moderate branch density", bounds the resolved sum in (S) by $4^m2^{B_4}5^{B_6}$ ($B_4,B_6$ the numbers of links of degree four and six). The cycles are joined through retained links (two faces that share a retained link put that link in both cycles). Each cycle has all link degrees at least two, so $|E'(C_i)|\le17|C_i|/10$ by (1) of row 2159. Explore a spanning tree of the contacts. A child at a link of its parent uses two of the four other faces there, so the child sum per link is at most $2\cdot4G(z)$. If only tree contacts carried the branch factor 2, the test would read

$$
 r\,\exp\!\bigl[\tfrac{17}{10}(a+b+t)\bigr]\le\tfrac15,\qquad a=12G(\tfrac15),\quad t=16G(\tfrac15)(1+o(1)).
$$

With $G=57/100000$ this fails ($re^L\le0.200236$). It passes only if $G(1/5)\le5.45\cdot10^{-4}$, and the rebuilt value $5.2213\cdot10^{-4}$ is below that (margin 4.2 percent). With branch factor 1 in place of 2 it passes with $re^L\le0.19869$.

**Where it stops.** Two steps are missing. I could not prove either.

1. *Branch links that are not tree contacts.* A link of degree four where two already explored cycles meet again, or where one minimal cycle meets itself, costs no entropy in the tree but still carries a factor from $\tfrac23\sum_{\rm 3\ pairings}2^{V}$. The trivial bound is 2 per such link, and their number is not bounded by anything the tree pays. Row 1892 pays them with a density assumption ($B_4+\tfrac73B_6\le F/5$ at face weight $39/200$); at $4/5$ there is no such room. What is true link by link: with all other pairings fixed, the three pairings at a link $\ell=uv$ give $2^{V_0+2}(2^{[\pi=\mu_u]+[\pi=\mu_v]})$, where $\mu_u,\mu_v$ are the matchings induced at the two ends. So $\tfrac23\sum_\pi2^V$ is $2^{V_0+4}$ if $\mu_u=\mu_v$ and $\tfrac56 2^{V_0+4}$ otherwise. For two cycles in contact along one link this is exactly the product $4\cdot4$ (factor 1, as the exact value $16r^{12}$ shows). For two cycles in contact along two links with no common vertex the nine resolutions sum to $16+16+4=36$, again factor 1 after $(2/3)^2$. **ARGUED:** for one minimal cycle that meets itself along a link whose two sheets share one abstract vertex, the three resolutions can be $4,4,2$, which gives $10\cdot\tfrac23=\tfrac{20}{3}>4$; so "4 per minimal cycle and 1 per branch link" is false in general and the right statement must be local at vertices. The bipartite Cauchy-Schwarz bound $\sum_{\rm tuples}\prod_u2^{V_u}\le\prod_u(\sum4^{V_u})^{1/2}$ is rigorous (each link has one even and one odd endpoint, so each half factorises over vertices) and gives factor exactly 1 at every vertex with at most one branch link. On the falsifier of Result 1 it gives $100/20736$. A vertex with several branch links needs the finite table of $\sum4^{V_u}$ over the even subgraphs of the corner graph $K_{2,2,2,2}$ and a cycle count weighted by that table. I did not build it.
2. *Extra sheets.* Colourings with labels above 1 give components in (S) that cover a plaquette more than once. Row 1892's count is for sets of faces. Each extra sheet costs at most $y\rho_4^2<0.0913$ relative to nothing, but I have no count of such components at weight near $1/5$ per first sheet.

So INNER-B is not proved. The surviving positive statements are Results 1 to 3.

## What this row does and does not change

- The strong endpoint is unchanged. Checked yardstick: $0.76532$ (rows 2159/2164). Candidate: $0.782008$ (row 2165, check 2166 not read here).
- No statement here is a lower bound on the actual rooted activity sum above a KP price. No K1.
- No certified lower bound on the open sector exceeds every re-split price. The scalar walk test of row 2165 stays killed by its own K3; this repair round did not close the sector by another route.
- Not verified: row 1892's cycle counts (CITED, unchecked, and load-bearing for row 2165's class 1 as well); row 2165's two class estimates (CITED; check 2166 pending); the ARGUED self-contact example has no explicit lattice realisation.
- No Lean file was written. The two scripts are exact (Fractions and integers). `prices.py` uses bisection only to locate the largest admissible $c$; the two comparisons that carry Result 2 are single exact inequalities.

RESULT: INNER-B is NOT PROVED at beta = 4/5 and not refuted as a re-split statement; no certified beta beyond row 2165's candidate and no new torus family. PROVED here: (i) the exact inner value 1/256 on both two-cube supports with middle label 2, by an independent exact Haar-tensor computation; (ii) the literal split is false: the open sector's rooted sum is at least 8160 (15/77)^12 > 2.43e-5 > 1829/10^8, so a re-split is forced, and under row 2165's two class estimates the re-split price is below 3.08e-4 against a charged lower bound 3.10e-5; (iii) a four-colour surface majorant (S) that is exact on degree-two supports and gives 82/20736 against the exact 81/20736 on the falsifier. The repair stops at two named steps (branch links that are not tree contacts; components with extra sheets). Kill kind: the repair round failed without a counterexample, so the line ends under rule 13 (g) with row 2165's K3 standing (no K1, no new K3 for the majorant M); the literal-number failure in (ii) is a K2 on the row's stated split only.

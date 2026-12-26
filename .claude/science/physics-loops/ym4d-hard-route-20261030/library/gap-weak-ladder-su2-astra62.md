## Repo search

**CITED.** FINISH row 1906 at `10bde8bc9`. I searched `origin/main` (`8b11ae2bb95e`) and `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` (`f76f6c649cff`, `89faef229ff6`, `1e70c7211a2c`, `c73ad7b177d9`). Terms included “CURV-L”, “gap-weak-ladder”, “gap-weak-charged”, “depth-one decrement”, “charged nine-block”, “successive Schur complements”, “plain fibres” and “rooted Faddeev–Popov”. Exact target names, nine-block alias poles, composite Stieltjes bounds and bordered ghosts yielded no window decision. One sparse-pin Git blob was unavailable. The full five-ref search and the working-file search ran. The row-specific prior file is absent.

- Under `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/` on PRs 10114 and 10133, `UNIFORM_ONE_LOOP_COUPLING_ASTRA.md`, lines 535–547, 594–605 and 705–718, factors the soft determinant by successive Schur complements. UL26 gives the neutral coefficient $-(N-1)(1-1/V_f)/4$. Its finite test gives $-3/16$ charged and $-20/81$ neutral at wave density $3/4$. Row 1902 uses the factorization.
- In the same directory, `CHARGED_DETERMINANT_SIGN_ASTRA.md` gives $C_L(\kappa)=-7\log(1/\kappa)/(16\pi^2)+c_L+O_L(\sqrt\kappa)$ at small soft penalty. CH3–CH4 and CH20 give the commuting-saddle readout and signed path areas used below. PR 10133's `BARE_DETERMINANT_COUPLING_ASTRA.md`, lines 526–557, gives the soft formula BD29 and distinguishes its background ghost from probability Haar. Equation (14) needs the hard rooted factor.
- Main and PR 10141, `research/ym4d/library/fp1.md`, Lemma 4, equates the plain and straight flat minima and bounds their energy by one to 256 times the coarse curl energy. The trace also needs row derivatives. All five refs have `docs/NATIVE_UNIFORM_CUBIC_FLUX_DEFECT_STIFFNESS_NOTE_2026-09-08.md`, lines 491–496, with rational phase and Gram checks for a different density. PR 10114's CURV-lin treats soft linear curvature.
- A search for constant Cartan flux and magnetic translations found PR 10114's `FLOW55.md`, lines 193–197. It needs the critical-background identity $H_{\rm Wilson}D_U=0$ for its factorization. Its `REVIEW_FLOW_S13.md`, lines 694–698, leaves the exchange of the plane-wave and constant-flux readouts open as T-c. I use the specified plane-wave readout in both windows. Both files are in the same proof directory as UL26.
- In this lane, Fable sets the windows. Row 1883 gives 2,592 node groups and the bulk tail. Opus checks $|g|\ge137/68$ and a subset of the groups. Row 1902 gives the neutral bound and SU(2) equation (10). C-one-loop, OL-TRANSFER and B3-NONLINEAR own the cumulative and nonlinear questions. [Design, §6.2](gap-weak-design-fable.md) · [Row 1883](gap-weak-charged2-astra62.md) · [Opus check](gap-weak-charged2-astra62-check-opus.md) · [Row 1902](gap-weak-ladder-astra62.md) · [Registry](open-registry.md) · [Repository prior, §12](prior/repo-search-2026-11-08.md)

## Two window tests

| 4D Wilson SU(2) | Bulk information | Decision |
|---|---|---|
| Bare $b^0$ | $[0.758187368,0.790770219]$ | **ARGUED. Passes** $c+100/243\pm1/16$. |
| Depth one $b_1$ | Neutral plus charged ghost $[0.073917982,0.073953651]$. The charged vector determinant remains open. | **Undecided** against $c\pm1/16$. The complete eight-point sum is $[0.453205657,0.453205658]$. |

Here $c=11\log3/(3\pi^2)$. The full four-dimensional bound for depth one is $|b_1|\le 6.26\times10^{20}$. The projected trace calculation below gives the exact integer bound and the error left by the finite rules. The intervals from code use outward integer arithmetic. No computation was checked by the Lean kernel. This row grants no status.

## Plan

1. Read the target's prior-work note, the lane rules, the source index, and the cited calculations. Check scope and ownership before deriving a bound.
2. Trace the two decrement definitions to their sources. Reuse the recorded arithmetic and test where its intervals widen.
3. Bound the bare decrement and the depth-one decrement with recorded exact or outward-rounded arithmetic. Apply each window test to the full enclosure.
4. Record the U(1), five-dimensional SU(2), and K7 readings, proof dependencies, and rerun commands.

**CITED, published comparison.** Sussman and Alpoge, with Claude and Codex, use an average of logarithms in QC3. RF10 asks for a lattice trace with bounded cumulative error and geometric control of successive coefficients. CA-I cites Bałaban CMP 109 and 116 for a finite cumulative constant $c_2$. CA-II reserves the sign and value of each increment. CA-III gives a bound with $C_D$ under stationarity and offset assumptions. These statements leave both hard quaternion-mean increments to be evaluated. [Index](sa-index/README.md) · [Chunk 07](sa-index/chunk-07.md) · [Chunk 19](sa-index/chunk-19.md) · [Obligations](sa-index/obligations.md) · [QC3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7976-L7987) · [RF10–11a](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20390) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3901-L3930) · [CA-II](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27108-L27118) · [CA-III](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L36809-L36831) · [Bałaban source notes](lit-balaban.md)

## Reusing the depth-zero certificate

**PROVED, reduction.** The old radius can be reduced without changing a witness or a quadrature node. Let $Y_j$ be the three old inverse proposals. Retain the old Frobenius bounds $x_j$ on $X_j-Y_j$. For each of $M=A,D,E$ it suffices to certify $\|M(k)\|_2\le r\,o_M$ for every real $k$, where $o_M$ is the absolute row or column sum used in `certify.py`. Take $r\ge\sqrt{2}/2$. In the old `get` function the complex floor on a product costs at most $\sqrt{2}n/W$ in Frobenius norm. Each component of the symbol error has the same entry bound, so its Schur bound costs $\sqrt{2}$ times the component bound. The old bounds use 2 in both places. Thus all three terms in the factor radius shrink by at least the factor $r$. Adjoint factors obey the same estimate. The bilinear trace radius $n_Ud_V+n_Vd_U+d_Ud_V$ shrinks by at least $r$ since $r^2\le r$. The computed central trace stays fixed.

For each of the single traces $M=C,N$, it is enough that $\|M\|_F\le r(\lfloor\sqrt n\rfloor+1)o_M$. Apply Frobenius Cauchy–Schwarz directly to $\operatorname{tr} M(X_0-Y_0)$. Apply the same complex floor and symbol-error estimates to the product with $Y_0$. These bounds suffice for a common contraction of both old radii. If $l_i,u_i$ are the published outward-rounded endpoints in a group of nodes, the new endpoints for its sum are $(l_i+u_i)/2\pm r(u_i-l_i)/2$, **with at most one endpoint unit per node added for safety**. This follows by writing each original endpoint as its unrounded value plus its directed rounding error. The quadrature tail is added after the grid average. A positive verdict also needs a finite stencil bound for $r$.

The stencil bound can be tested using integer Laurent coefficients only. Form $M^*M$, collect equal displacements first, then take absolute values and sum over displacements to make a nonnegative symmetric matrix $U$. If $Uw\le s w$ for some positive vector on its nonzero rows, $\|M(k)\|_2^2\le s$ by the weighted row-sum test. The two single traces need only the sum of squared entry bounds. This reduces a possible improvement of every node to five finite, momentum-independent checks. The numeric lease was held by row 1889 at the initial acquisition attempt.

**ARGUED, the depth-zero entry passes in the external interval check.** For $A$ the first Gram estimate gave $r_A=42347/50000$ and a lower endpoint of $0.757056$. This missed the lower window edge. Square the signed Laurent matrix $A^*A$ before taking coefficient absolute values. The fourth root of its new weighted row-sum bound gives $r_A=15891/20000$. The ratios for $D,E,C,N$ are bounded by $37517/50000,70711/100000,70711/100000,70711/100000$, respectively, after allowing for both component floors. The charged and neutral radii thus contract by $15891/20000$ and $70711/100000$. All original node centres and inverse residual bounds are reused.

The same exact stencils bound the five vertex norms on the old $\log4$ strip by $34/3,14/3,3133/2187,862/2187,1702/2187$ in the order $A,D,E,C,N$. Use the corrected row 1883 inverse bound $M_X=7{,}800{,}000$ and its Cauchy factors $1,17,17^2$. The full tail is at most $297/(5\cdot10^9)$. The four archived endpoint sums, in charged-low, charged-high, neutral-low, neutral-high order, are $17153852442666$, $18514391278139$, $7858582381347$ and $7863869217186$, each divided by $331776\cdot10^8$. Apply the two contractions before adding the strip error. Directed rounding gives
$$
             0.758131\ \le b^0\ \le 0.790827 .
$$
The unrounded interval clears the lower edge by at least $0.00096184$ and the upper edge by at least $0.09134263$. The comparisons use rational bounds for the Machin formula for $\pi$ and the positive series for $\log3$. The archive is identified by its SHA-256 in the checker. The integer test and the archived result have not run in Lean. [Stencil checker](../ym4d-weak-charged/row1906_stencil.py) · [Guarded output](../ym4d-weak-charged/row1906-entry.txt) · [Archived node sums](../ym4d-weak-charged/row1883-midpoint48.tsv)

**ARGUED, strongest entry enclosure.** The independent scalar quadrature (13) at 48 points per axis also measures the neutral bare entry. Keep the charged centre and its contracted radius, add one endpoint unit, and use $297/(5\cdot10^9)$ for the charged tail alone. The bound is valid for charged alone since it was formed by summing positive charged and neutral majorants. This encloses the charged entry in $[0.521243594,0.553826445]$. The independent neutral entry lies in $[0.236943774,0.236943775]$. Adding the unrounded outward intervals gives
$$
                 b^0\in[0.758187368,0.790770219].
$$
The lower and upper margins are at least $0.001018177$ and $0.091398971$. Since $b_1=B_2-b^0$, a standalone full $B_2$ enclosure inside $[c+0.728270219,c+0.820687368]$ would also settle the depth-one test. The endpoints of that sufficient window are rounded inward. [Combination checker](../ym4d-weak-charged/row1906_entry_combine.py) · [Guarded entry output](../ym4d-weak-charged/row1906-entry.txt)

## A smaller determinant for depth one

**PROVED, on the regular branch of row 1902.** Use the first ternary block as the unit of length on the middle lattice. Fix its inner trees as in row 1880. In each final cell fix a tree of middle *bonds*. Gauge equivariance allows these two choices in sequence. The site integral on either tree is product Haar of mass one. In the second choice the target of a middle bond is its saddle value, also on the tree.

Let $x$ denote the free fine variations and $u$ the free middle variations. Let $P$ insert $u$ on the middle bonds and put zero on its tree. Use a symmetric exponential chart around each moving saddle. If $f_i(x)$ is the imaginary part of the inner **unit** mean in its centred target chart, its constraint reads $f_i(x)-\operatorname{Im}\exp(Pu)=0$. The second term has first derivative $P$ and second derivative zero at the moving origin. Both chart densities there equal one. Let $E$ insert all middle bond components in the multiplier slots of the first bordered matrix $S_i$. Use the actual first-stage Lagrange multiplier in $S_i$. For the outer unit rows write $Q_o=\partial_u f_o$, and write $H_o=-\partial_u^2\langle\lambda_o,f_o\rangle$. Thus $Q_o,H_o$ act on free middle variations. All matrices can depend on the probe amplitude $t$. Before taking its two derivatives, the joint bordered matrix in these coordinates is

$$
\begin{pmatrix}
 S_i&-EP&0\\
 -P^*E^*&H_o&Q_o^*\\
 0&Q_o&0
\end{pmatrix},\qquad
 T=\begin{pmatrix}
 H_o-P^*E^*S_i^{-1}EP&Q_o^*\\ Q_o&0
 \end{pmatrix}.                                                     \tag{1}
$$

To check the mixed entry, expand the inner Lagrangian with multipliers adjoining $+f_i-\operatorname{Im}\exp(Pu)$ in the border. Only that border couples $x$ and the middle variables in the displayed grouping. The usual convention for the sign of the physical multiplier in the Hessian is the one in row 1902 (9). Block elimination has determinant one and gives $\det S_i\det T$. Equivalently, solve the inner linearized stationarity and constraint equations on a prescribed middle variation. The Hessian of the minimized inner action in that variation is $-P^*E^*S_i^{-1}EP$. It includes the inner multiplier's curvature term. The second Gaussian determinant is therefore $T$. Its readout equals $-b_1$ because the inner Gaussian action at the middle saddle has the same 4D readout as the standalone inner step. This last equality is in the two limits of row 1902. One must keep the inner term when comparing *finite* traces on unmatched backgrounds. [Row 1902, composition and (9)–(10)](gap-weak-ladder-astra62.md)

For $V$ final sites the middle lattice has $81V$ sites. Its $324V$ bonds lose $80V$ tree bonds. The outer block has $244V+4V=248V$ rows per colour. At $t=0$ each inner Bloch solve has 248 rows per colour. Its 81 momenta over final momentum $k$ are $(k+2\pi a)/3$, $a\in\{0,1,2\}^4$. A derivative with a middle plane wave shifts its momentum, so retain the shifted inverses between the two first insertions. The original nine-block has $3\cdot9^4+5=19688$ rows per colour and final cell. Even one dense array with two signed 64-bit components per entry would require more than 6 GB. Equation (1) avoids this allocation. It does not assume a constant spectral gap at all depths.

**PROVED, inverse jets needed for the middle Hessian.** Write $S(t)=S_0+tS_1+t^2S_2$ through degree two and solve with $X=S_0^{-1}$. With $B=EP$ fixed, set
$$
 S_0Y_0=B,\quad S_0Y_1=-S_1Y_0,\quad
 S_0Y_2=-S_1Y_1-S_2Y_0.                                            \tag{2}
$$
Then the coefficients supplied to the middle Hessian are $-B^*Y_j$. This follows by multiplying the two polynomials. At flat links $B$ has only four distinct bond-colour right-hand sides per middle momentum in each colour, before Fourier synthesis and the tree injection. When taking the two plane-wave derivatives keep both opposite shifts and both normalizations. A multiplier-row answer at one unshifted momentum alone cannot supply the bubble in (10).

## A tighter neutral input at depth one

**ARGUED, conditional on the row 1883 integer bounds.** Row 1902 already proves $B_2^{\rm n}=T_9+C_9$ with $T_9=1640/6561$ and $-(82/81)(37/648)\le C_9\le0$. Row 1883 bounds $B_1^{\rm n}$ in $[236864,237024]/10^6$ after its neutral tail. Subtracting gives the narrower interval
$$
 I_{\rm n}=\left[\frac{1640}{6561}-\frac{82\cdot37}{81\cdot648}
                 -\frac{237024}{10^6},\quad
                  \frac{1640}{6561}-\frac{236864}{10^6}\right].     \tag{3}
$$
If $I_{\rm n}=[l,h]$, enclosing the charged pair in $[c-1/16-l,c+1/16-h]$ suffices for the full test. The available width is $1/8-(82\cdot37)/(81\cdot648)-160/10^6$, greater than $1/15$ after clearing positive denominators. This spends the measured neutral entry once. The earlier budget based only on the hand bound (8) was $1789/104976$. [Row 1883, finite certificate](gap-weak-charged2-astra62.md) · [Row 1902, (7)–(10)](gap-weak-ladder-astra62.md)

**PROVED by hand, a tighter nine-block neutral budget.** Use (3)–(7) of row 1902. Write $A_i=|e^{ik_i}-1|^2$ and $v_i=A_i/(D_iG)$, so $\sum_i v_i=1$. This paragraph bounds the straight part of the *outer* ternary digit. At fixed $b=A_\nu$, the three weights are $w_1\ge w_2\ge0\ge w_3$, with $b=27w_j^2(1-w_j)$. On each ordered prefix,
$$
 \sum w_j\ \le (1+\sqrt b/4)\sum w_j^2 .
$$
For length one the excess ratio is $(1-w_1)/w_1=b/(27w_1^3)\le b/8\le\sqrt b/4$. For length two put $w_3=-t$. The excess is $t/(1-t)$ by the two full-sum identities in (5) of row 1902. For $0\le t\le1/3$, $(1-t)\sqrt{27(1+t)}\ge4$ by monotonicity, giving the claim. The full prefix has equal sums. Summation by parts applies with the decreasing weights established in (6) of that row. The loss per ordered pair is at most $(1-v_\mu)\sqrt{A_\nu}/12$. Average over the 12 ordered pairs and the uniform torus. Since $\int\sqrt{A_i}=4/\pi$ and $\sum_\nu v_\nu\sqrt{A_\nu}\le2$, the loss is at most $(32/\pi+2)/144<17/200$, using $\pi>25/8$. The inner digit keeps its bound $1/8$.

For the internal paths, let $s=3$ at the outer digit and $s=9$ at the inner digit. Row 1902 proves $D_\nu\ge sD_{*,\nu}$. Its (4) and (7) bound the mean loss per ordered pair by $57/(16\cdot9\cdot12s)$ times the mean of $\sum_\nu A_\nu(1-v_\nu)$. This mean is at most $8-\mathbb E\min_i A_i$. To evaluate the latter, the four $|k_i|$ are independent uniform variables on $[0,\pi]$. Their minimum has density $4(1-t/\pi)^3/\pi$. Integrating $2-2\cos t$ gives $\mathbb E\min_i A_i=2-24/\pi^2+96/\pi^4$. Thus the mean is at most $15/2$, since $24/x-96/x^2\le3/2$ for $x>0$. The internal losses are bounded by $95/1152$ and $95/3456$. Combine these estimates with the two coefficients $2\rho_n$ to get
$$
 -\Delta\le C_9\le0,\qquad
 \Delta=2\left(\frac{17/200+95/1152}{9}
             +\frac{1/8+95/3456}{729}\right).
$$
The same two outer-digit estimates at $N=3$ give $C_3\ge-2(17/200+95/1152)/9$. Thus $20/6561-\Delta\le b_1^{\rm U(1)}\le20/6561+2(17/200+95/1152)/9$ by hand.

In (3) one can now replace $82\cdot37/(81\cdot648)$ by $\Delta$. Together with the row 1883 neutral entry this leaves a sufficient charged interval of width $1/8-\Delta-160/10^6>87/1000$. The preceding nine-block estimate is a hand bound. The use of the measured three-block endpoints in the last comparison is **ARGUED**. [Neutral alias formula and decreasing weights](gap-weak-ladder-astra62.md)

## Signed contribution of the two row lengths

**PROVED by hand.** This calculation refers to the *single* fine tree per final cell in (9) of row 1902. Let $\widetilde L_N$ use exactly its fine Hessian $H$, including the multiplier, both probes and the same Cartan saddle. In the constraint differential alone, replace each unit-mean differential by the differential of the raw sum projected onto the tangent plane at its unit mean. Use the true unit quaternions as inputs to the next stage. Average the readout over the ordered pairs of distinct wave and link axes. The full $L_N$ has the same bulk readout under this average by hypercubic invariance of the measure and the block law. Use the average explicitly for $\widetilde L_N$.

For one middle or final bond let $r=|\mathbb E e^{it f_\gamma+O(t^3)}|$ be the length of its raw Cartan mean. In centred target frames the true differential is $r^{-1}$ times the projected raw differential. At flat links $r=1$, $r'=0$, and $(r^{-1})''=\operatorname{Var}_\gamma f_\gamma$. At incoming mesh $n$ in fine units, the two real probes give a relative path angle divided by $|e^{ip}-1|$ tending, in squared sum, to the square of $3n^2 t_\nu/N^2$ on each active orientation. The centred offset $t_\nu$ takes $-1,0,1$ with equal weights. This is the signed area of the strip between the path and its reference straight bond. The other orientations have zero strip area in the probing plane. Row 1902 derives these areas from the actual saddle (1). Therefore the limit of $(r^{-1})''/|e^{ip}-1|^2$, summed over probes, is $6n^4/N^4$ for either active orientation. After averaging over probing planes each bond is active with probability $2/4$, giving the **scalar** $3n^4/N^4$ on every bond and colour at that stage. The fixed cell has finitely many residues, so the errors tend uniformly to zero. [Row 1902, the two insertions](gap-weak-ladder-astra62.md)

The first differential of each row as a function of $t$ agrees in the two prescriptions because $r'=0$. Thus the squared first-jet trace cancels in $L_N-\widetilde L_N$. The second-jet difference in the composed constraint is the sum of the insertions of $(r^{-1})''$. The scalar just found commutes with each flat row. At fixed depth the inverse is bounded on the real Bloch torus, as in row 1902, so these limits may be taken inside this linear trace. Scaling every final row by $1+s$ and its conjugate column by $1+s$ adds $2r_f\log(1+s)$ to the log absolute determinant, where $r_f=4mV$ and $m$ is the number of real colours. This is a congruence by a diagonal matrix. The factor $1/(2V)$ in $L_N$ gives
$$
 L_N-\widetilde L_N\ \longrightarrow\ 4m\sum_{n=1,3,\ldots,N/3}\frac{3n^4}{N^4}.           \tag{4}
$$
The arrow denotes the same ordered bulk and small-momentum readout as (10). At $N=3$ this gives $4m/27$. At $N=9$ the outer length gives the same $4m/27$, and the inner length adds $4m/2187$. Since $b_1$ uses $L_3-L_9$, its explicit row-length contribution is **$-4/729$** for all three colours, **$-8/2187$** for the charged pair, and **$-4/2187$** for the neutral colour. The single-stage sign also reproduces the raw length term per colour in row 1880. Squaring a flattened mean of composite paths would discard the internal insertion.

Apply the same row operation to the geodesic parent. The quartic changes only the fine Hessian insertion in the readout. The common flat matrices and the first jets agree, so (2) of row 1902 still gives the Wilson-minus-geodesic difference. Write $R$ for the plane-averaged difference $\widetilde L_{3,\rm geo}-\widetilde L_{9,\rm geo}$ in the two limits. Then
$$
 b_1^{\rm SU(2)} = R+\frac{100}{19683}-\frac4{729}
                  = R-\frac8{19683}.                               \tag{5}
$$
Thus the required window for $R$ is centred at $c+8/19683$. Equation (5) removes two signed terms of known size. The remaining geodesic determinant still contains charged commutators, the raw row derivatives and the fine constrained Hessian. A value or bound for $R$ is required to decide the window.

## Two checks on the charged vertices

**PROVED by hand.** In fine units set $U_2(x)=\exp(Fx_1 T)$ and all other fine links to one. This is an identity of Taylor coefficients at zero field. On this Cartan background a path in the third direction has zero net angle. The signed first variation on a forward straight occurrence has charged phase $e^{2iF h}$, where $Fh$ is the prefix angle. Consider the fine 3-bond at $(1,1,1,0)$ for the length-three output from zero. It crosses the positive 3-face at specified transverse coordinates, with probability $1/27$. Half its prefixes traverse the 1-step before the 2-step. The matrix entry is $(1+e^{2iF})/54$.

For the length-nine output take the 3-bond at $(4,4,4,0)$. It crosses the fine face between two middle cells. Only their middle 3-bond can read it, and only a straight segment of the outer path can read that middle face. Each face contributes $1/27$. The outer order supplies phases 0 or $18F$. Translating the inner row to $(3,3,3,0)$ supplies $6F$, and the inner order supplies 0 or $2F$. The four exponents in fine units are $6,8,24,26$. Hence this actual charged entry has the jet
$$
 \big(Q_9(0),\ Q'_9(0)/i,\ Q''_9(0)\big)_{c,e}
          = (1,16,-338)/729 .                                       \tag{6}
$$
For the Fourier probe set $u=p/9$. Before the factor $1/9$, the charged prefix amplitude for this same entry is $6e^{iu h_o}(1+2\cos u)/3+2e^{iu h_i}$, where $h_o=0,3$ and $h_i=3,4$ independently with equal weights. Thus its zeroth moment is 8, its mean first moment is 16, its mean second moment is 56, and the mean squared first moment is 338. The numerator of the paired second vertex at $p^2$ is $8\cdot56-338=110$, prior to the factors $1/729$ and $1/9^4$. The length-three numerator vanishes because its charged prefix is one phase of length two. The [six-column row generator](../ym4d-weak-ladder/row1906_moments.py) collects these moments without forming composite path products. The direction-3 row has raw length one in both means for this entry. This independently tests two path orders, the middle translation, and the cross term in the second derivative.

**PROVED by hand.** A charged root gauge variation gives a separate test that *does* read the lengths. With symmetric link frames its fine-link value is $e^{-iFa_e}v_x-e^{iFa_e}v_{x+e}$. Each path's derivative telescopes. Its raw row multiplies the output gauge variation by $r$, and division by $r$ cancels it. At two stages the true row therefore gives exactly the gauge difference at the final endpoints. Omit just the inner division. For the final 1-bond at zero, set $v_0=1$ and all other site values to zero. The erroneous second derivative is $-6$ times the flat outer weight of active directions at that root. For nonempty offsets the first axis is uniform on four axes, two active. At zero offset the first axis is active. A return through zero on a collinear path cancels its two opposite steps. The weight is $(80/81)/2+1/81=41/81$. The erroneous coefficient is $-82/27$, whereas the true coefficient is zero. The [integer implementation](../ym4d-weak-ladder/row1906_charged_rows.py) builds both rows and compares the composed site gradient at every site through order two. These are checks on vertices of the charged determinant. The integral still needs an upper and a lower bound.

## A bulk quadrature bound for the nine-block

**PROVED by hand, pole location.** For the flat nine-block inverse, with three real coarse momenta, the first possible pole in the fourth momentum has distance
$$
 t_* = \operatorname{arcosh}(163/80).
$$
A transverse constant mode attains it. The following extends the one-variable proof of row 1883 to the longer cell. The length-nine Dirichlet window and its poles determine the nine-block bound.

Put $N=9$, $g=2-2\cos k_j$, $x=2-2\cos q$ for $Nq=k_j\pmod{2\pi}$ and $w(q)=N^{-1}\sum_{s=-4}^4 e^{isq}$. Thus $xw^2=g/N^2$. For a transverse alias let $A$ be the sum of its three $x_i$. Define $P(A)$ by $P(2\cosh u-2)=2\cosh(Nu)-2$. The monic polynomial $P(A)+g$ is $\prod_q(A+x)$. Also $\sum_q w^2=1$ and $\sum_q w^4=1-hg$ with $h=(N^2-1)/(6N^2)=40/243$. Indeed the coefficients of the squared window are $(N-|s|)/N^2$ at $|s|<N$. Alias summation of its square retains just frequencies $0,\pm N$. The coefficient of each extreme frequency after summation is $\sum_{s=1}^{N-1}s(N-s)/N^3=h$. The value at $k_j=0$ fixes the constant. For $S_e=\sum_q w^e/(A+x)$ this gives
$$
 A S_2=1-\frac{gP'(A)}{N^2(P(A)+g)},\qquad
 A S_4=1-hg-\frac{g}{N^2}S_2.                                      \tag{7}
$$
At $A=0$ take the continuous value $S_2=N^2/g-(N^2-1)/6$ for $g\ne0$.

Let $b_i=2\sin(k_i/2)$ for $i\ne j$, $b=(b_i)$, $u=N^{-2}\prod_{i\ne j}w_i^2$ and $K_A=\operatorname{diag}(w_i^2)-bb^T/(N^2A)$. This last matrix is positive semidefinite by $b_i^2=N^2x_iw_i^2$ and Cauchy–Schwarz. The three transverse rows of the straight coarse mean have axial covariance
$$
 M(g)=\sum_A u\left[K_A S_2(A,g)+\frac{bb^T}{A}(1/g-h)\right].      \tag{8}
$$
To obtain (8), remove the fine $j$ links in axial gauge. On each alias the inverse of the remaining flat curl form is $(I+v_\perp v_\perp^T/x)/(A+x)$ in bond-midpoint coordinates, with $v_i=2\sin(q_i/2)$. The diagonal term gives $S_2$ with the orientation window $w_i^2$. The longitudinal term gives $bb^T S_4/g$. Equation (7) combines them. The nested centred straight means compose to the length-nine mean. The nested path mean differs from it by a coarse gradient, as in row 1902. [Flat row and lift, (3)](gap-weak-ladder-astra62.md) · [One-stage pole argument](gap-weak-charged2-astra62.md)

For $A>0$, $S_2$ is a real constant plus $P P'/(AN^2(P+g))$. Its pole weight is positive. Hence $-\operatorname{Im}M$ is positive definite for $\operatorname{Im}g>0$ because the central transverse alias has all $w_i\ne0$, and the two forms in (8) have trivial common kernel there. For $b=0$ only the central alias contributes and the scalar formula at $A=0$ applies. For $0<g<1/h$, $S_2>0$. To see this, write $P(A)=\sum_{r=1}^N c_r A^r$ with $c_1=N^2$ and $c_{r+1}/c_r=(N^2-r^2)/[(2r+2)(2r+1)]$. The recurrence follows by differentiating the defining hyperbolic identity twice, to get $A(A+4)P''+(A+2)P'=N^2(P+2)$. It gives $P\ge(P'/N^2-1)/h$ coefficient by coefficient. Equation (8) is then positive definite.

For $g=-\nu$ with $0<\nu\le83/40<9/4$, write $a=N^2A$, and use subscript 0 for the central transverse alias. At a high transverse alias, $a\ge9$ because $\sin u/u\ge3/\pi$ on $[0,\pi/6]$ and one folded angle has magnitude at least $\pi/N$. Also $P\ge a$ and
$$
 \frac{P'}{N^2P}\le\frac1a+\frac{N^2-1}{12N^2}\le\frac7{36}.
$$
In the product at $g=0$, the $x=0$ term is $1/a$ and the sum of the other reciprocals at $A=0$ is $c_2/(N^2c_1)$. Thus $0<A S_2<8/5$ at all high aliases. Indeed $1+(9/4)(7/36)/(1-(9/4)/9)=19/12$.

For $a_0>0$ set $D=\operatorname{diag}(w_{0i}^2)$ and choose $v=D^{-1}b/(b^TD^{-1}b)$. Then $b^Tv=1$, $K_{A_0}v=0$ and $v^TDv=1/a_0$. Let $T=\sum_Au/A$. Since $w_i^2\le w_{0i}^2$, the quadratic form on $v$, divided by $T$, is at most $(8/5)T_{\rm hi}/(a_0 T)-1/\nu-h$. For $a_0\ge3$ the positive term is at most $8/15$. For $a_0<3$ the central fraction $u_0/\sum u$ is at least $1-a_0/12>3/4$. In fact $1-w_{0i}\le(N^2-1)x_{0i}/24$ by $1-\cos(sq)\le s^2(1-\cos q)$. Multiplying the squared factors gives the claimed bound. Then $T_{\rm hi}/T\le a_0/27$. In both cases $v^TMv<0$. If $P(A_0)>\nu$, $M$ is positive on $b^\perp$ and has one negative direction. It is invertible.

If $P(A_0)<\nu$, then $a_0<9/4$. Both negative coefficients of the central term in the metric $D$ have magnitude at least $N^2u_0/\nu$. Use $-S_2\ge N^2/\nu$ from (7) and the complementary projection forms $K_{A_0},bb^T/(N^2A_0)$. The total positive high term is at most $(8/45)N^2(\sum_{\rm hi}u)D$ with $\sum_{\rm hi}u<u_0/3$. Hence $M$ is negative definite. At $P(A_0)=\nu$ the rank-two central residue acts off the line through $v$ and the last diagonal entry has the strict negative bound just proved. In a basis ending in $v$ this makes $(P(A_0)+g)^2\det M$ finite and nonzero.

For clarity, the test is on the whole tree saddle. In the unitary alias basis write $v_{mi}=2\sin(q_{mi}/2)$, $a_m=\sum_i v_{mi}^2$, $s_{mi}=(-1)^{m_i}N^{-1}w(q_{mi})\prod_h w(q_{mh})$, $B_i=s_{0i}$ and $E_{ii}=\sum_{m\ne0}s_{mi}^2/(B_i^2a_m)$. The centred factors $B_i$ are nonzero in this strip. Each high $a_m$ has positive real part because on the real axis $N^2a_m\ge9$, and the loss in its real part is at most $2(\cosh(t_*/N)-1)<5/N^2$, using $t_*<3/2$ and $\cosh x\le(1-x^2)^{-1}$. Remove the rooted gradients and adjoin the $N^4-1$ high divergences exactly as in row 1880. To see that this map has zero kernel, a zero tree component gives a gradient, the high divergences kill its high potentials, and the straight row then kills its low links. Eliminating the low alias gives a high diagonal $a_m I$ plus the pullback of $H_0=a_0 I-v_0v_0^T$ (here $a_0$ denotes the full four-axis low eigenvalue, not the scaled transverse variable). Dividing by its high diagonal reduces invertibility to
$$
 \det(I+H_0 E)
 =\frac{(\prod_h w(q_{0h}))^2}{N^4\prod_i B_i^2}\,a_0^2 g\det M(g).             \tag{9}
$$
Indeed factor $I+a_0E$ then make the rank-one subtraction $v_0v_0^TE$. With $D_i=B_i^2(1/a_0+E_{ii})$, use $v_{0i}^2B_i^2=g_i(\prod_h w(q_{0h}))^2/N^4$ and $g\det M=\sum_i g_i\prod_{h\ne i}D_h$. At $P(A_0)=\nu$ the other longitudinal factors $A_0+x$ are nonzero. Thus $a_0^2$ removes the rank-two pole. At $g=0$ the real flat saddle has full rank. At zero transverse momentum the scalar $S_2(0,g)$ first vanishes at $g=1/h=243/40$. This gives the stated pole at $k_j=\pi+i t_*$ and completes the strip proof.

**PROVED by hand, a contour norm.** On a one-axis strip $|\operatorname{Im}k_j|\le\log(7/2)$ the nine-block tree inverse satisfies $\|X_9\|<2^{40}$. Here are constants to make the bound reproducible.

In axial gauge take the nine time layers and combine each pair $s,-s$, $1\le s\le4$, into its even and odd parts with the unitary normalization. The internal time differences and the spatial curl split into even and odd quadratic forms. Put every odd part equal to $i\tan(k_j/2)$ times a new variable. The closing bond of the chain becomes $g|e_4-u_4|^2/2$. The internal odd form, including the bond to the central layer, has coefficient $g/(4-g)$ and is positive definite before that factor. The straight transverse constraint reads the sum of layers, hence has no odd component. The bordered matrix in these variables is rational in $g$. In the upper half plane its imaginary part is nonnegative. A kernel vector would have all its odd components and its outer even component zero. The remaining real energy is a sum of nonnegative squared internal differences and spatial curls. On a kernel vector the multiplier contributes zero by the constraint. The zero outer value forces all layers to vanish. The constraint rows have full rank from the central transverse alias. This proves invertibility and gives the inverse $R(g)$ nonpositive imaginary part. Its real poles lie outside $(-83/40,243/40)$ except possibly at zero, by (8)–(9) and the nonsingular axial change when $g\ne0,4$. At $g=4$ the unscaled axial inverse exists, and the inverse change on the odd rows and columns is bounded, so this pole is removable.

At $g=1,2,3$ the unconstrained axial form is at least $gI/N^2$ because $g\le N^2x$. On real fibres $M\succeq\operatorname{diag}_{i\ne j}D_i$ with $D_i=\sum_m s_{mi}^2/a_m$. Since $a_m\le16$ and $\sum_m s_{mi}^2=(1-hg_i)/N^2>1/(3N^2)$, $\|M^{-1}\|\le48N^2$. Denote the fine and border blocks by $F,B$. At $g=2$ the three block norms of $R$ are at most $N^2/2,5N^2,48N^2$ for $FF,FB,BB$. The middle estimate follows from the energy of the minimizing lift and the axial lower bound. At $g=1$ the squared inverse change on odd variables costs at most 3. The fine block is a constrained covariance and the border block is $-M^{-1}$. Hence for $\Delta=R(1)-R(3)$, the two diagonal blocks have norms at most $3N^2,48N^2$ once $\Delta\succeq0$.

For the last sign and the contour estimate, apply the elementary rational partial-fraction argument of row 1883. In $R=K-gD+\sum N_\lambda/(g-\lambda)$, $D,N_\lambda\succeq0$. A higher-order pole, a polynomial part above degree one, or a wrong-sign residue would violate the imaginary-part sign on a semicircle. This gives $\Delta\succeq0$. On the contour $|g-2|\le53/14$ and $|g|\ge7/2-2/7-2=17/14$. For an exterior pole the ratio $|(\lambda-1)(\lambda-3)/((\lambda-2)(\lambda-g))|$ is bounded by $(163/40)/(163/40-53/14)<15$. At zero it is $3/(2|g|)<2$. Compare each residue in $R(g)-R(2)$ with its weight in $\Delta/2$. Block Cauchy–Schwarz and $15(53/14)/2<30$ give $\|R_{ab}(g)-R_{ab}(2)\|\le30\sqrt{\|\Delta_{aa}\|\|\Delta_{bb}\|}$. Undo the odd change at cost $9/5$ per fine index. The three unscaled block norms are less than $300N^2,660N^2,1500N^2$.

Choose a fine tree of Manhattan depth at most 16. Its potential map has norm at most $\sqrt{16(9^4-1)}<325$. The fine and coarse differences each have norm below 6 on either contour. In the tree return $W=J+Vd\sigma_N$, $J$ subtracts the tree gradient and $V$ injects the face values with norm 27. The nested internal path functional has norm at most 16. It adds the outer internal path on the inner straight sum to the inner internal path at the final root. Their unsigned lengths are bounded by $4\cdot3$ and $4$. Each such row stays in its final cell. Thus $\|W\|<4600$. The axial projection of the coarse rows is $P b=b_\perp-d_\perp b_j/d_j$, with $\|P\|<5$ since $|d_j|\ge5/7$ and $\|d_\perp\|\le\sqrt{12}$. The gradient lift $V_0 b=Vd b_j/d_j$ has norm less than 227. To see the tree return, write a tree field uniquely as $Wh+Vd\xi$ with axial $h$. Its curl is the axial curl and its row is the axial straight row plus $d\xi$. The $j$ row fixes $\xi=b_j/d_j$, leaving $Ch=Pb$. Source derivatives of this change give the fine block $WR_{FF}W^\sharp$, the mixed block $WR_{FB}P+V_0$, and the border block $P^\sharp R_{BB}P$, with the adjoint mixed block. Here $A^\sharp(k)=A(\bar k)^*$. The largest row sum of this two-by-two matrix of norm bounds is below $2^{40}$. The maximum principle gives the same bound inside. The Fourier-coefficient and three-lines argument of row 1883 then gives it on $\sum_j|\operatorname{Im}k_j|<\log(7/2)$. [Three-layer construction and tube argument](gap-weak-charged2-astra62.md)

**PROVED by hand, quadrature precision.** Define $f_N(k)$ as the coefficient of $p^2$ in the paired, per-cell log-determinant Hessian numerator of $L_N$, including its factor $1/2$. Use the corresponding unit rows and the current-free prescription below. Let $Q_m$ be the full $m$-point tensor midpoint rule in each final coarse axis. Then
$$
 \left|b_1-Q_{128}(f_3-f_9)\right|<2^{-24}.                        \tag{10}
$$
The index of the quadrature is distinct from the block side $N$.

At fixed $N$, the physical first multiplier is $O_N(p^2)$ by row 1902 (1). Introduce a separate source for the current in the fine Hessian. The difference of log determinants with and without that source vanishes identically at zero source. A derivative with respect to one local current is zero at the identity by colour symmetry, and is zero on a constant Cartan lift by a site gauge on the cover. Its mixed derivative on the actual lift is therefore $O_N(p)$ by analyticity of the gapped tree inverse and finite row support. The product is $O_N(p^3)$ and two current derivatives give $O_N(p^4)$. The same gauge argument for a local fine-field derivative kills its pairing with the constant lift at $p=0$. Replacing the fine saddle by $a_2^*(x)=e^{ipx_1/N}/N$ changes its first variation by $O_N(p^2)$ on each cell residue by (1), so gives $O_N(p^3)$ in this readout. For these statements take bulk first. The first Cartan derivatives of a normalized inner mean are its mean path angles, and its second angle derivatives vanish by odd parity. These arguments extend the actual one-stage current and lift proof to this fixed nested map. The two opposite internal shifts are retained. The integral of the paired numerator vanishes at $p=0$ by the same constant gauge, and is even by reflection. Division by $|e^{ip}-1|^2$ therefore takes its quadratic coefficient, without any pointwise division. [One-stage current and replacement lift](gap-weak-gauss-astra62.md) · [Nested lift and finite formula](gap-weak-ladder-astra62.md)

For detail on the size of the tail, take $\sum|\operatorname{Im}k_j|\le\log3$ and $|p|\le1/8$. Since $\log(7/6)\ge1/7$, both inverse arguments stay in the larger tube. Each fine probe angle has modulus at most 2 on the support in coordinates relative to its output cell, since the support is in the two endpoint cells, and $|x_1|\le4N$ suffices. Each ternary path has at most 11 occurrences. Each middle angle has modulus at most 22. A prefix phase $d_i-f$ of a charged row is a signed sum of path angles with each occurrence coefficient of magnitude one. Its modulus is below 1024 even with a target angle included. The neutral row uses the relative path angle. A first derivative of a path coefficient costs at most 1024. For a second derivative the phase costs at most $1024^2$ and the inverse raw length adds a covariance bounded by $4\cdot1024^2$. In a product of two row coefficients there are two second derivatives and two cross terms. Thus $2^{12},2^{25}$ bound the first and mixed second derivative costs per unsigned composite occurrence. The four-link plaquette entries obey the same bounds from their signed prefixes. A final row has at most 121 fine occurrences after weighted summation. A fine bond can occur only in rows incident to one of its two endpoint cells, at most 16 rows. The absolute column sum of multiplicities is at most $16\cdot121$, and a fine Hessian row adds at most 24 plaquette occurrences. A cell displacement costs less than 4 on this tube. The charged complex block and the neutral block consequently each have first and mixed second vertex norms below $2^{28}$ and $2^{42}$, including sharp adjoints and translated shifts.

The full number of real rows is below $2^{16}$. The trace bound $|\operatorname{tr}D|\le n\|D\|$ for the seagull and opposite-wave square, with the two shifts and both $N$, now bounds the paired numerator difference by $2^{157}$ on the $p$ circle. Use $2^{40}$ for both inverse bounds. Cauchy's inequality multiplies this by at most 64 to give $|f_3-f_9|<2^{163}$ on each strip of width $\log3$. In each axis only Fourier modes at nonzero multiples of 128 give a quadrature error. Telescoping the four real integrations gives at most $8\cdot2^{163}/(3^{128}-1)<2^{-24}$, using $3^4>2^6$. This supplies a bulk tail and leaves a *finite sum* to enclose. It supplies no measured centre of that sum.

## Projected calculation of the charged trace

The direct quadrature in (10) and the following smaller calculation have the same bulk target. Their point densities need not agree. In (1), let $l=(k+2\pi a)/3$, let $q=p/3$ and let $Y(l)=X_i(l)E$ with four columns. Drop the independent inner and outer current sources only after the same local Ward argument used above. At the actual saddle the inner multiplier is $O(p^2)$ because the inner row has a bounded right inverse and the fine Wilson gradient on the linear lift is $O(p^2)$. Use the fine wave $e^{ipx_1/9}/9$. Its middle 2-link angle is $(1+2\cos(p/9))e^{ipY_1/3}/9$, and all other middle angles are zero. This factor matters when expanding the outer vertices.

**PROVED, charged inner blocks.** In the conventions of row 1880 let $B(q,l)$ be the one-stage odd vertex with the factor $i$ removed. Use unit constraint rows. With $W(q)=B(q,l)Y(l)$, the flat middle Hessian, its positive-wave vertex with the $i$ removed, and its paired second vertex at $p^2$ are, respectively,
$$
 -E^*Y(l),\qquad \tfrac13Y(l+q)^*W(q),\qquad
 \frac{Y(l)^*C_i(l)Y(l)-2[q^2]W(q)^*X_i(l+q)W(q)}{81}.             \tag{11}
$$
Differentiate the inverse in $-E^*X_iE$ twice to obtain the last formula. The opposite shifts have equal quadratic coefficients. The neutral second vertex uses $N_i$ in place of $C_i$ and zero first vertex. Fold these four-by-four matrices with the ordinary cell Fourier matrices, keeping the output at $k+p$ on the positive-wave vertex. The outer unit rows add their own first and second vertices to the border of (1). This prescription needs only solves on four inner columns at a time. A tensor grid in the complete paired expression still requires its own interval evaluation.

**PROVED by hand, an independent charged test of (11).** Set $J_{\mu\mu}=1_{\mu=2}$ and give each fine 2-link a constant Cartan angle $t/3$. A site gauge sends this flat field to the identity. On middle symmetric link frames it shifts $l_2$ by $2t$ and multiplies direction $\mu$ by $e^{itJ_{\mu\mu}}$. If $W(l)$ is the flat middle stiffness in (3) of row 1902, the moving stiffness is $e^{-itJ}W(l+2te_2)e^{itJ}$. The unscaled inner odd block in (11) must therefore satisfy
$$
 iY^*AY=2\partial_{l_2}W+i(WJ-JW).
$$
Write $g_\mu=e^{il_\mu}-1$ in bond-midpoint coordinates. The phases in $g_\mu\bar g_\nu$ cancel the commutator, leaving twice the derivative of the real midpoint stiffness, conjugated by the flat midpoint phases. At $l=(\pi,\pi,\pi,\pi)$ every entry of $Y^*AY$ is zero by reflection. At $l=(-\pi/2,\ldots,-\pi/2)$ it is a nonzero purely imaginary symmetric matrix. Its sixteen entries can be found without any charged stencil. The fine aliases in one axis have $(x,w)=(2-\sqrt3,(1+\sqrt3)/3),(2,1/3),(2+\sqrt3,(1-\sqrt3)/3)$. Compute
$$
 D_i=\tfrac19\sum_q w_i^2\prod_jw_j^2/a(q),\qquad
 W=\operatorname{diag}(D_i^{-1})-
 \frac{(D^{-1}g)(D^{-1}g)^*}{g^*D^{-1}g}.
$$
Differentiate this finite expression using $x'_2=2\sin q_2/3$ and $w'_2=-x'_2/3$. Conjugation in $\mathbb Q(\sqrt3)$ permutes the aliases. The result is rational after removal of the common $i$. In particular the row sums of $Y^*AY$ at this point are $-iD^{-1}(e_2-\mathbf1/4)$, where $D$ is the common scalar $D_i$. The [charged Ward checker](../ym4d-weak-ladder/row1906_ward.py) compares the full rational matrix with the projected interval, and also checks the zero matrix at $l=(\pi,\ldots,\pi)$. **ARGUED, finite replay.** All sixteen entries agreed at both momenta. At $l=(-\pi/2,\ldots,-\pi/2)$ it gave $D=25928407/513350136$ and $(Y^*AY)_{11}/i=10095831273794994/672282289557649$.

**PROVED by hand, inversion and quadrature for this density.** At flat links let $L$ send the conventional nine-cell tree variables to free middle bonds. Insert zeros on the fine tree, apply the inner flat row, subtract the middle gradient of the sums on its tree, then keep its free bonds. Subtracting that gradient preserves the final row because the potential vanishes at the final roots. For any middle source $a$ and final constraint value $b$, solving on the fine tree with source $L^\sharp a$ gives the middle solution and the same final multiplier. This follows by minimizing the fine quadratic form at fixed middle field first. Consequently
$$
 T^{-1}=\operatorname{diag}(L,I)X_9\operatorname{diag}(L^\sharp,I).
$$
The real identity extends to the complex tube. Each middle tree path has at most four bonds and there are 80 nonroot middle sites in the cell. The tree potential map has norm at most $\sqrt{320}$. The middle gradient has norm below six on the one-axis contours, so the middle gauge change costs less than 110. For the folded inner row, each path has at most 11 bonds and each bond can enter at most eight incident rows, with multiplicity per row at most 11. A final-cell shift costs less than four. The Schur row and column norm bound is below 512 on either contour. The same bounds hold in the tube by the argument for $X_9$. Thus $\|L\|<2^{16}$ and $\|T^{-1}\|<2^{72}$.

Let $s(k)$ denote the decrement density obtained from (11), including the outer rows. For $\sum|\operatorname{Im}k_i|\le\log3$ and $|p|\le1/8$, each folded inner inverse has norm below $2^{23}$ by row 1883. The two cell Fourier transforms together cost at most four, including their shifted versions. This follows by taking out the diagonal factors $e^{\pm i k\cdot t/3}$ at the residues $|t_i|\le1$, leaving a unitary discrete transform. The one-stage first and mixed second vertices satisfy the bounds $2^{28},2^{42}$ already used in (10). Differentiating the inner inverse once or twice and adding the outer rows gives bounds $2^{77}$ and $2^{130}$ on the shell vertices. Here one may use the same path bounds for the actual outer field, whose magnitude is less than two on this circle. The 248-row trace, its two waves and both colour sectors now give a numerator below $2^{310}$. Cauchy's inequality gives $|s|<2^{316}$ on the one-axis strips. In particular
$$
 |b_1-Q_m s|\le 8\,2^{316}/(3^m-1),\qquad
 |b_1-Q_{224}s|<2^{-15}.                                           \tag{12}
$$
This conservative estimate pertains to the implemented shell. Equation (10) uses the direct density. The small rules below need a stronger error bound to decide the bulk window.

Integrating the direct density gives $|b_1|<2^{163}$ on this regular Gaussian branch. This bound covers both window edges. A passing enclosure needs a centre and a total error at most $1/16-|\text{centre}-c|$.

One can move the one-axis contour farther for a smaller external circle. Use $|p|\le1/64$ and $\sum |\operatorname{Im} k_i|\le\log(24/7)$. Their sum is less than $\log(7/2)$ since $\log(49/48)>1/64$. The same inverse bounds, Fourier factor four, displacement factor four and path estimates still hold. The numerator bound stays $2^{310}$ and the Cauchy factor becomes $2^{12}$. For this contour the four-axis error is at most $8\,2^{322}/((24/7)^m-1)$. For one axis the factor eight becomes two, including both signs of the Fourier index. At $m=192$ this last estimate is below $1/100000$. The other axes may be held at any real values.

**PROVED conditionally on the recorded stencil bounds, a smaller quadrature size.** On that same contour replace the inner one-wave vertex by its Taylor polynomial $A+qD+q^2E$. Keep the shifted inverse and Fourier phases. The replacement preserves all coefficients through degree two. Row 1883 bounds the mixed and multiplier blocks of its inner inverse by $1.24\cdot10^6$ and $0.12\cdot10^6$ on the one-axis contours. Applying the same maximum principle and tube argument to its four multiplier columns gives $\|Y\|<2^{21}$. The complete inner inverse has norm below $2^{23}$. [Row 1883, contour blocks](gap-weak-charged2-astra62.md) · [Opus check](gap-weak-charged2-astra62-check-opus.md)

When $|q|\le1/2$, the three stencil norms above give $\|A+qD+q^2E\|<15$. All required inner momenta obey $\sum|\operatorname{Im}l_i|+1/2<\log4$. The unit rows change only the paired second matrices. The extra part in $C_i,N_i$ is $6/81$ times active off-diagonal flat rows. The latter have norm at most $2\cdot11\cdot4=88$, by the four output rows, eleven path occurrences and the translation weight. Thus $\|C_i\|,\|N_i\|<8$. Applying Cauchy on $|q|=1/2$ bounds the quadratic coefficient of $W^\sharp X_i W$ by $4(15\cdot2^{21})^2 2^{23}<2^{76}$. Equation (11) gives an inner paired vertex below $2^{72}$ for the charged pair and $2^{40}$ for the neutral colour. Folding multiplies these by at most four. The outer correction $2C_0/243$ has norm below 12 because its unscaled phase integer has modulus at most 12 and its divisor is nine. The full paired vertices are therefore below $2^{75}$ and $2^{43}$.

For the odd vertex use $q=p/3$ with $|p|\le1/64$. Now $\|A+qD+q^2E\|<12$. The two lifts, the Fourier factor and the factor $1/3$ in (11) bound the folded term by $4\cdot12(2^{21})^2/3$. The outer border polynomial has norm below 12, including its $-p^2A_o/243$ correction. Restricting the two off-diagonal blocks of any full first-vertex matrix costs at most its norm. The surrogate odd matrix thus has norm below $2^{47}$ and has the same three coefficients as the implemented matrix. In its opposite-wave square, both shell inverses are below $2^{72}$. The trace has 248 complex rows. Allowing a factor two for the waves and $64^2$ for the coefficient gives a square term below $2^{259}$. Adding the two paired traces proves
$$
 |s(k)|<2^{260},\qquad |b_1-Q_m s|\le
 \frac{8\,2^{260}}{(24/7)^m-1}.                                    \tag{12a}
$$
In particular $m=160$ gives a full four-axis error below $10^{-6}$. A single continuous axis has error at most $2^{261}/((24/7)^m-1)$. A complete four-axis rule still contains $80^4=40{,}960{,}000$ folded momenta at size 160. The stencil inequalities used in (12a) have an external integer replay.

**PROVED by hand, a real bound on the inner lift.** Let $x$ be a fine field in the ternary tree gauge and $b=Q_i x$. Inject $b$ on each of its 27 face crossings, with zero internal field. Call the injection $V_i$. It is a right inverse of $Q_i$ and has norm $\sqrt{27}$. Its fine curl vanishes except where two coarse faces cross. Each coarse plaquette curl is then repeated nine times. Thus $\|\operatorname{curl}V_i b\|=3\|\operatorname{curl}_{\rm coarse}b\|\le12\|b\|$, and the minimized multiplier has norm at most $144\|b\|$.

Every internal free link is a signed sum of at most three distinct plaquette curls. The tree orders coordinate steps. Moving the link into that order takes at most three swaps, with immediate cancellation of opposite steps. Each swap gives one plaquette. In each fine cell the 136 internal free rows therefore have absolute row sum at most three and column sum at most 136. Their norm as a map from curls is at most $r=\sqrt{408}<81/4$.

On a face let $c$ be the crossing-link values and $\bar c$ their mean. The open three-site interval has first nonzero graph-Laplacian eigenvalue one. Its threefold product gives $\|c-\bar c\|\le\|\nabla_\perp c\|$. A transverse crossing difference equals one fine curl and two internal tangential links with signs. These curls are distinct over the faces. Each internal tangential link occurs at most three times, once per other axis. The row and column sums for the two links are at most two and three. Thus the norm of all face fluctuations is at most $(1+\sqrt6\,r)\|\operatorname{curl}x\|<51\|\operatorname{curl}x\|$.

It remains to bound the difference of the face mean from $b$. The internal part of a straight triple has unsigned row sum two and column sum at most $1/27$. Its norm is at most $\sqrt{2/27}$. The internal path mean $\sigma_i$ on a tree field is itself a sum of curls. A uniform ordering differs from the tree order by one swap per inversion. Its mean inversion count over centred offsets is $\binom42(2/3)^2/2=4/3$. Each root row stays in its own cell. This bounds $\|\sigma_i x\|$ by $(4/3)\|\operatorname{curl}x\|$. The real coarse gradient has norm at most four. Since $Q_i=S_i-d_m\sigma_i$, the constant face part $V_i(\bar c-b)$ has norm at most $(\sqrt2\,r+16\sqrt{27}/3)\|\operatorname{curl}x\|<57\|\operatorname{curl}x\|$.

The internal, zero-mean face and constant face parts are orthogonal on real fibres. We obtain $\|x-V_i b\|\le\sqrt{408+51^2+57^2}\|\operatorname{curl}x\|<80\|\operatorname{curl}x\|$. At the minimizer the trial $V_i b$ gives the stated curl and multiplier bounds. They imply $\|Y\|<1000$ on the real torus. The mixed and multiplier bounds on the $\log4$ tube give $\|Y\|<1250000$ there. At the two inner arguments of the odd vertex the imaginary displacement is at most $\log(7/2)/3<\log4/3$. Interpolation gives $\|Y\|<11000$ since $1000^2\cdot1250000<11000^3$. [Coordinate tree](../ym4d-weak-charged/stencil.py)

**PROVED by hand, the fine tree cancels from the middle covariance.** Use $J_f,J_m$ for the fine and middle rooted tree projections in the final nine-cell. Write $V_f,V_m$ for the respective face injections of a final bond field, and $d_f$ for the final coarse gradient. At flat links let $Q_i=S_i-d_m\sigma_i$ and $Q_o=S_o-d_f\sigma_o$, where $S_i,S_o$ are the straight averages. The row of internal paths is $\sigma$. Since $Q_o d_m$ takes the final difference of the potential at the final roots, $S_9-Q_9=d_f\sigma_9$ with $\sigma_9=\sigma_o S_i+\sigma_i|_{\rm roots}$. Use this representative of $\sigma_9$ in $W_9=J_f+V_f d_f\sigma_9$ from (9).

The map $L$ from the fine tree to the free middle bonds is the restriction of $J_m Q_i$. The gauge removed by $J_f$ vanishes at every final root, so $L J_f=J_m Q_i$ on the full fine field. A fine face lift of a coarse gradient is a pure gradient and $L V_f d_f=V_m d_f$. Finally $J_m d_m$ sends a middle potential to $V_m d_f$ of its values at the final roots. These three identities give the exact cancellation
$$
             L W_9=(J_m+V_m d_f\sigma_o)S_i .
$$
In this expression $S_i$ takes an axial fine field with zero links in the contour axis. Its nonzero straight triples run in transverse directions. Their axial offsets stay inside the incoming three-cell, so there is no translation across the final boundary in the contour axis. All transverse Bloch phases have modulus one. The straight average has unsigned row sum three and column sum $3/81$. For each of the three occurrences and a given fine bond there is one centred offset and coarse cell. Hence $\|S_i\|\le1/3$ on the axial fields on both contours. Also $\|J_m\|\le1+6\sqrt{108}<64$, since each middle tree path has at most four edges and an edge serves at most 27 paths. The bounds $\|V_m\|=\sqrt{27}<6$, $\|d_f\|<6$ and $\|\sigma_o\|\le\sqrt{8/9}<1$ give $\|L W_9\|<(64+36)/3=100/3$. The gradient lift satisfies $\|L V_0\|<51$ since $|d_j|\ge5/7$.

**ARGUED, raw-row check on two contours.** Build $Q_oQ_i h$ from the original path stencils. For an axial test field $h$, the axial component of $S_9h$ vanishes, so the same component of $Q_oQ_i h$ gives the final potential directly. Apply the fine and middle tree projections to the left side of the cancellation. On the right form the straight inner sum and enumerate the outer internal paths. At a Bloch factor $7/2$ on axis one, the raw potential was $425/26244$. At $2/7$ on axis three it was $23275/4374$. All 324 middle bond values agreed exactly on each test field. [Rational contour test](../ym4d-weak-ladder/row1906_tree_return.py) · [Guarded output](../ym4d-weak-ladder/row1906-shell.txt)

Apply these estimates to the three axial blocks of $T^{-1}$. Its fine block is bounded by $(100/3)^2\cdot300\cdot81$. Each mixed block is bounded by $(100/3)\cdot660\cdot81\cdot5+51$, and its multiplier block by $25\cdot1500\cdot81$. The largest block row sum is at most $B=35910051$. The maximum principle and the tube argument give this bound on the $\log(7/2)$ tube.

The odd polynomial bound is now below $U=1840000000$. Its inner part is at most $(4/3)(34/3+(14/3)/192+(3133/2187)/192^2)11000^2$ and its outer part is below 12. The opposite-wave square costs at most $2\cdot248\cdot64^2(BU)^2$. The two paired traces cost less than $2^{115}$. With the finite stencil bounds of (12a), this gives
$$
 |s(k)|<2^{133},\qquad
 |b_1-Q_m s|\le\frac{8\,2^{133}}{(24/7)^m-1},\qquad
 |b_1-Q_{88}s|<10^{-6}.                                             \tag{12b}
$$
A complete tensor check at this precision has $44^4=3{,}748{,}096$ folded momenta. For one continuous axis the tail is at most $2^{134}/((24/7)^m-1)$. The grid runner verifies the scalar inequalities of (12b) with rational arithmetic and uses the unrounded majorant for its one-axis output. At sizes 84, 88 and 92 the resulting four-dimensional errors are at most 0.000079047, 0.000000573 and 0.000000005. In particular integrating the real density gives the conditional full enclosure $|b_1|<2^{133}$.

**ARGUED, smaller constants from the ternary tree.** Swap each oriented internal bond appended to its root path into descending coordinate order. Each swap gives one signed elementary plaquette. This gives an integer matrix from fine curls to internal links on the tree slice. Apply the same sorting to every ordering of each centred offset. Each word of length $r$ has probability $1/(81r!)$. The resulting single row maps curls to $\sigma_i$ on this slice. The [tree stencil program](../ym4d-weak-ladder/row1906_tree_norms.py) checks the oriented boundary of every sorted word. A positive-vector test on the absolute rectangular matrix gives $r\le10772/3125$ for the internal map. The Euclidean norm of the single row is at most $s=16973/100000$. In the real curl argument above, replace 51 and 57 by $1+\sqrt6\,r$ and $\sqrt2\,r+4\sqrt{27}\,s$. Orthogonality gives
$$
 \|x-V_i b\|\le13.12\|\operatorname{curl}x\|,\qquad
 \|Y\|_{\rm real}<218.
$$

There is also a direct finite stencil for $U_j=(J_m+V_m d_f\sigma_o)|_{h_j=0}$. Each row has an unshifted part and, only on a face, a part with one final translation. Collect the signed edge weights before taking absolute values. For a contour of radius $R$, weight the translated part by $R$ on axis $j$ and by one on all transverse axes. This dominates both contour orientations. For each of the four choices of $j$, the positive-vector test on this rectangular majorant gives $\|U_j\|<25$ at $R=7/2$ and $\|U_j\|<32$ at $R=17/4$. The rational bounds for every axis are in the [guarded tree output](../ym4d-weak-ladder/row1906-shell.txt).

At radius $17/4$ use the raw axial mixed and multiplier bounds 2450 and 4800 from row 1883. The ternary lift blocks are at most $32\cdot5\cdot2450+27$ and $25\cdot4800$. Their squared sum is below $411000^2$. At an inner momentum in (11), the fraction of this strip used is at most $7/24$, since $(7/2)^8<(17/4)^7$. Interpolation with 218 gives $\|Y\|<2000$. At radius $7/2$ the middle lift has norm at most $25/3$. Its gradient correction costs less than 26, since its squared norm is at most $27[1+12(7/5)^2]$. Inserting these two numbers into the three outer inverse blocks above gives $\|T^{-1}\|\le5265026$. [Axial bounds and tree return, row 1883](gap-weak-charged2-astra62.md)

On the real torus the inner minimized energy $E_1(x)$ is at least $\|\operatorname{curl}x\|^2$ by FP1, Lemma 4. The face trial also gives $E_1(x)\le9\|\operatorname{curl}x\|^2$. The lower estimate and the last curl-to-field bound give a fine-fine outer inverse block of norm at most $13.12^2$ on the outer fibre. With final datum $b$, the real trial $V_m b$ gives $E_1(V_m b)\le36^2\|b\|^2$. Thus the mixed block is bounded by $\sqrt{27}+36\cdot13.12$, and the multiplier block by $36^2$. The largest block row sum is below 1775. For real $k$ and $|p|\le1/8$, interpolation now gives $\|T^{-1}(k+p)\|<5000$ and $\|Y(l+p/3)\|<300$. For example $1775^7\cdot5265026<5000^8$ and $218^{23}\cdot411000<300^{24}$, with both full tube widths greater than one. Formula (11) with these bounds gives the full, signed bulk enclosure
$$
 |b_1|\le 1519396099096325204504770 .
$$
Both window edges lie inside this enclosure. [Flat energy theorem, Lemma 4](fp1.md) · [Integer interval pricing](../ym4d-weak-ladder/row1906_price.py)

To price the actual window, choose an integer $d\ge8$, set $|p|\le1/d$ and set $R_d=(7/2)(1-1/d)$. The inequality $\log(1-1/d)\le-1/d$ keeps the shifted argument in the outer tube. In (12b) replace $64$ by $d$, $B$ by 5265026, and 11000 by 2000 in the odd and paired bounds. The program minimizes the rational error bound over $8\le d\le128$. At $m=70,72,74$, the four-dimensional absolute errors are at most 0.031020886, 0.002676450 and 0.000230578. At size 68 the same calculation gives 0.358975549. A complete 72-point tensor sum inside $[0.348324,0.467970]$ therefore settles the whole depth-one window. Even after reflection this requires $36^4=1679616$ nodes. The 70-point rule needs a centre in the smaller interval $[0.376668,0.439625]$. These are sufficient tests on those sums. [Guarded window prices](../ym4d-weak-ladder/row1906-shell.txt)

**PROVED by hand for the stiffness. ARGUED with the finite tree bounds for the contour norms.** For $N=3,9$ let $g_i=2-2\cos k_i$, $h=(N^2-1)/(6N^2)$ and $t_i=1-hg_i$. Use the straight covariance $D_i$ in row 1902 (3). Its positive weights before division by the fine eigenvalue $a(q)$ sum to $t_i/N^2$, since $\sum w^2=1$ and $\sum w^4=t_i$. In these weights the mean of $a(q)$ is $\sum_{j\ne i}g_j/N+g_i/(N^2t_i)$. This follows from $xw^2=g_i/N^2$ in the varied axis. Jensen's inequality for the reciprocal gives
$$
  D_i^{-1}\le\frac{12N}{1-4h}+\frac4{(1-4h)^2}.
$$
The real stiffness is the diagonal $D^{-1}$ minus a positive rank-one matrix. The formula extends by continuity at zero momentum. The stiffness norms at $N=3,9$ are therefore below 113 and 351. The ternary case is the real covariance estimate already used by row 1883. With energy bounded by 113 the inner minimizing field has norm at most $\sqrt{27}+13.12\sqrt{113}$ per unit of data. Its stacked lift, including the multiplier, has norm below 185. At the second step FP1 bounds the middle curl by the square root of the minimized joint energy. That energy is at most 351 per squared unit of final data. The outer mixed block is thus bounded by $\sqrt{27}+13.12\sqrt{351}$, and $\|T^{-1}\|_{\rm real}<603$. [Straight covariance](gap-weak-ladder-astra62.md) · [Ternary estimate](gap-weak-charged2-astra62.md) · [Energy comparison](fp1.md)

For a one-axis contour $|z|=R$, the axial projection has squared norm at most $1+12/(R-1)^2$. On the reciprocal contour replace $R$ by $1/R$. A sharp adjoint interchanges the contours. The two bounds are 1.71 and 4.96 for $R=7/2$, and 1.47 and 4.65 for $R=17/4$, after taking square roots. Each rounded bound is upward. The recorded ternary tree operator at these radii is below 24.1 and 26.3, respectively. At the wider radius the two inner lift blocks have norms at most $26.3\cdot4.65\cdot2450+27$ and $1.47\cdot4.65\cdot4800$. Their stacked norm is below 305000. Interpolation with 185 gives $\|Y\|<1620$ at the required inner arguments. At $R=7/2$ put $w=24.1/3$. The Frobenius norm of the matrix of outer block bounds
$$
 \begin{pmatrix}
  w^2\cdot300\cdot81 & w\cdot660\cdot81\cdot1.71+26\\
  w\cdot660\cdot81\cdot4.96+26 & 1.71\cdot4.96\cdot1500\cdot81
 \end{pmatrix}
$$
is below 2950000. Transposition covers the other contour.

Two factors in the trace can also be reduced. Centered ternary residues give the cell Fourier transform norm bound $\exp(\|\operatorname{Im}k\|_1/3)$. Thus a folded odd or paired block on the large tube costs at most $(7/2)^{2/3}<7/3$. The actual square in the code is one quadratic coefficient. Expand
$$
 \operatorname{tr}\!\left[B(p)X(k)B(p)^\sharp X(k+p)\right],
 \qquad B(p)=A+pD+p^2E+O(p^3),
$$
where $X=T^{-1}$. At real momenta its $p^2$ coefficient has the four real traces used in the runner, with multiplicities $1,2,1,2$. The two mixed products with $D,A$ are conjugates, as are the two with $E,A$. Extending this equality analytically gives a single trace bound $248\|B\|^2\|X(k)\|\|X(k+p)\|$ before Cauchy's inequality. At real $k$ the unshifted bounds are 185 and 603. On $|p|=1/8$ the shifted bounds are 255 and 1800, and the Fourier factor is at most $e^{1/24}<21/20$. These constants give the last bulk and quadrature bounds in the [price checker](../ym4d-weak-ladder/row1906_price.py).

**ARGUED, final full-dimensional prices.** The real-axis bound gives $|b_1|\le 625349851579658763219$. It includes both edges. The table gives the improved full tensor error and the range in which its actual sum would decide the 4D test. The last column is rounded inward.

| Size | Folded nodes | Absolute error at most | Sufficient range for the sum |
|---:|---:|---:|---|
| 68 | 1,336,336 | 0.008253760 | $[0.353901,0.462392]$ |
| 70 | 1,500,625 | 0.000713249 | $[0.34636,0.469933]$ |
| 72 | 1,679,616 | 0.000061539 | $[0.345709,0.470585]$ |

[Directed prices and eight-grid check](../ym4d-weak-ladder/row1906-shell.txt)

Reflection in any coordinate preserves both chosen trees. It acts by a signed permutation and translated-bond phases on the middle and border variables. In each opposite-wave product the changes of basis at $k$ and $k+p$ cancel in the trace. Reversal of the wave direction sends $p$ to $-p$ and reversal of the link direction changes both probe signs. Neither operation changes the coefficient of $p^2$. This is the one-stage folding proof applied before and after the Schur complement. The full even-size tensor rule therefore has the same mean as its positive-orthant nodes. [One-stage folding](gap-weak-charged-astra62.md)

**PROVED by hand, independent neutral check.** In the neutral sector the first derivatives of the fine form and of both constraint rows vanish. Only the paired diagonal second derivative remains. A neutral gauge gradient is a site difference independent of the background. Changing between the fine and the middle tree gauges therefore gives the same trace at each internal momentum. In the shell the inner determinant subtracts its 81 folded copies. Their paired constants vanish already at each momentum. Each copy has weight $1/81$ from the squared fine probe amplitude and the squared external momentum in middle units. Average over the six probing planes. At each momentum the sum over plaquette orientations is the rank of the constrained curl projection, so the mean Wilson term is $T_N=(1-N^{-4})/4$. It follows that the plane-mean neutral shell density is
$$
  T_9+C_9(k)-\frac1{81}\sum_{3l=k}\bigl(T_3+C_3(l)\bigr).
$$
Here the $C_N(k)$ are the pointwise plane means given by the straight and internal terms in row 1902 (3)–(4). At a momentum with four equal coordinates the chosen plane has that mean by axis symmetry. The complete tensor grid has the same equality. The [scalar checker](../ym4d-weak-ladder/row1906_neutral.py) uses these alias sums and scalar intervals. The matrix computation uses the bordered inverse, both unit rows and their derivatives.

**PROVED by hand, a sharper bulk tail for the neutral colour.** Use the plane-mean point density $T_N+C_N(k)$ from the scalar check. Its Wilson term $T_N$ is constant. Its other term is the trace of the paired second row variation times the flat minimizing lift. The two off-diagonal blocks of the bordered determinant cancel its factor $1/2$. At each digit the normalized neutral variation weights a signed path by $\rho_n(t_\nu^2-2/3)$ on each active orientation. These weights have modulus at most $2\rho_n/3$. A ternary row has at most 11 occurrences and a composite row has weighted total length at most 121. Taking an absolute bound allows every orientation to be active. The absolute row sums before Bloch translation are therefore below one for $N=3$, and below $121(2/3)(1/9+1/729)<10$ for $N=9$. Each final-cell displacement costs less than four on the one-axis strip of width $\log(7/2)$. With four output rows the corresponding operator norms are below 8 and 80 by the Frobenius bound. These estimates include both digit insertions and the unit lengths.

The minimizing lift is the upper-right block of the tree inverse. For $N=3$ its norm is below $7{,}800{,}000$. For $N=9$ the contour proof above gives $4600(660\cdot81)5+227<2^{31}$ and the maximum principle extends this bound inside. Thus $|C_3(k)|<2^{28}$ and $|C_9(k)|<2^{40}$, by bounding the trace on four final bonds. Both expressions are analytic continuations of the real neutral trace. Take the two bulk integrals on the same grid variable $k$. Telescoping four midpoint rules gives
$$
 \big|b_1^{\rm n}-Q_m(T_9+C_9-T_3-C_3)\big|
 \le \frac{8(2^{40}+2^{28})}{(7/2)^m-1}.                          \tag{13}
$$
The corresponding individual tails use just $2^{40}$ or $2^{28}$. This rule compares the two depths at the same coarse momentum. Its bulk value is also the integral of the neutral shell in (11). For the scalar sum, permutations and coordinate reflections preserve the plane mean. At $m=32$ there are 3,876 sorted positive tuples, with weights $4!$ divided by the factorials of equal-coordinate multiplicities.

The [scalar bulk runner](../ym4d-weak-ladder/row1906_neutral_bulk.py) evaluates row 1902 (3)–(4) with [signed integer intervals](../ym4d-weak-ladder/row1906_neutral_bulk.c) in units of $2^{-42}$. In its straight trace, factor out the full squared window and set $r_i=(w_i-1)/(3w_i)$. The factor for output $\mu$ then contains $\sum_{\nu\ne\mu}r_\nu$. Every midpoint has $A_i>0$, so all its selected $w_i$ are nonzero. For internal paths combine the two orders of each pair $i,j$. They give $v_i v_j(|H_n(q_i)|^2+|H_n(q_j)|^2)$ times $1-(y_t+y_u)/6+y_ty_u/27$, where $y_k=|e^{inq_k}-1|^2$ and $t,u$ are the remaining axes. Each division checks the sign of its denominator. The runner compares this regrouping against the separate 100-bit scalar implementation before forming the grid.

**ARGUED, full neutral bulk.** At $m=32$ the two scalar implementations agreed at three points, including the smallest and largest positive corners. The weighted endpoint sums for $B_2^{\rm n}$ and $B_1^{\rm n}$ were $(68434925310203361,68434962802405963)$ and $(68294393144670124,68294393275844261)$, with common divisor $288230376151711744$. After both tails in (13),
$$
 B_2^{\rm n}\in[0.237397136,0.237465680],\quad
 B_1^{\rm n}\in[0.236943765,0.236943783],\quad
 b_1^{\rm n}\in[0.000453353,0.000521915].
$$
The last interval is also the full 4D U(1) depth-one result. It is positive and fits its zero-centred window. For SU(2) a charged-pair enclosure inside $[0.345194,0.470124]$ now suffices. The two endpoints of this sufficient window were rounded inward. [3,876 weighted rows](../ym4d-weak-ladder/row1906-neutral32.tsv) · [Guarded output](../ym4d-weak-ladder/row1906-shell.txt)

The 48-point rule tightened the full neutral result to $[0.000487564,0.000487703]$. Its individual bulk intervals were $[0.237431339,0.237431477]$ at block side nine and $[0.236943774,0.236943775]$ at block side three. The sufficient charged window, rounded inward, is now $[0.345159,0.470158]$. The four integer sums use the common divisor $1459166279268040704$. [17,550 weighted rows](../ym4d-weak-ladder/row1906-neutral48.tsv) · [Integer sums](../ym4d-weak-ladder/row1906-shell.txt)

## A common fine field for both depths

**PROVED by hand, an alternative trace reduction.** The two determinants can also use the same fine lattice and the same fine probe. This makes their ordinary fine determinants cancel. The remaining matrices have a fixed number of coarse rows per alias. This argument includes the rooted gauge volume.

Work first at finite volume on the regular constrained branch. Let $D$ map site variations to fine gauge directions in the moving symmetric link frames. Let $P$ inject a vector at each final root and put zero elsewhere. Let $J$ inject the nonroot sites, so $JJ^*=I-PP^*$. The matrix $D_r=DJ$ has full column rank since a pure gauge that vanishes at the roots and on all bonds vanishes at every site. With the full constrained Hessian $H$ and unit constraint row $Q$, rooted gauge invariance and stationarity give $HD_r=0$ and $QD_r=0$. Put $C=D_r^*$ and impose this gauge with a unit Gaussian on $Cx$. Integration over the tangent site variables gives the factor $1/|\det(CD_r)|$. Multiplying by $\det(D_r^*D_r)>0$ restores the tree slice with product Haar. In tree coordinates this can be checked directly by writing a field as $x_{\rm tree}+D_r\phi$. The tree minor of $D_r$ is triangular in root order and has determinant of modulus one, including the moving orthogonal link frames. The unit row imposes its usual delta function.

Write $A=H+DD^*$, $R=DP$, and $\Lambda=D^*D$. Up to a probe-independent constant the real-colour Gaussian is
$$
 L_N=\tfrac12\log|\det {\cal V}_N|-\log|\det {\cal G}_N|,\qquad
 {\cal V}_N=\begin{pmatrix}A&Q^*&R\\Q&0&0\\R^*&0&I\end{pmatrix},\quad
 {\cal G}_N=\begin{pmatrix}\Lambda&P\\P^*&0\end{pmatrix}.            \tag{14}
$$
Eliminating the last vector block adds $-RR^*$ and gives $H+C^*C$. Expanding the scalar border at the root coordinates gives $|\det{\cal G}_N|=\det(J^*\Lambda J)$. This last determinant is the rooted volume factor just derived. Formula (14) applies to the real colour system before combining the two charged colours. The Schur formulas also hold in their complex representation with the corresponding real multiplicity. [Rooted measure and stationarity](gap-weak-gauss-astra62.md)

For the difference, take fine wave number $s$ and final wave number $Ns$ for each block. Multiply the middle external probe by $1/3$ when viewed in one common nine-cell, so both ideal fine fields are $e^{isx_1}/9$ on direction-2 bonds. There are 81 middle cells per final cell. The square of the amplitude and the square of the long-wave momentum ratio each give $1/9$. Their product times 81 is one. Thus this matches the prescribed bulk readouts. The source and ideal-lift argument for (10) applies in (14) before eliminating any fine coordinates. At the identity the two rooted matrices have gaps at fixed $N$ by the preceding rank argument and compactness. Their local vertices transform covariantly on a constant pure gauge. A separate source for the omitted multiplier current therefore contributes zero to the quadratic bulk curvature coefficient by the same Ward argument. After this replacement the fine vector operator $A$ and scalar operator $\Lambda$ are identical in both depths, on the common fine field.

At flat links their fine Fourier symbols are $a(q)I_4$ and $a(q)$, with $a(q)=\sum_i|e^{iq_i}-1|^2$. The local Wilson and gauge-divergence vertices send a fine alias $q$ to $q\pm se_1$. At second mixed order they preserve $q$. The other vertices enter only through the constraint and root borders. For a continuous branch of the fine aliases keep the low alias in the border and eliminate the high flat diagonal $D_h$. Every high inverse is scalar in its four fine components. For a matrix $[D_h,U;U^*,B]$, its inverse is
$$
 \operatorname{diag}(D_h^{-1},0)+
 \binom{-D_h^{-1}U}{I}(B-U^*D_h^{-1}U)^{-1}
          \begin{pmatrix}-U^*D_h^{-1}&I\end{pmatrix}.
$$
In the nine-block, the retained vector and scalar matrices have sizes **nine and two**, respectively. The three-block folds into 81 middle momenta. The middle sector containing the same low fine alias keeps it, and the other sectors can eliminate all their fine aliases. In the full traced seagull and opposite-wave square, the terms using only the eliminated fine diagonal are identical on the two sides. They cancel at matched fine amplitude. All other terms contain a small border or a factor of the rank shown above. Cyclic contraction then needs sums over fine aliases of small matrix products. It does not require multiplying two matrices with 19,688 rows. One may follow labels locally at $k$ and $k+p$ and take the full trace before reindexing. This avoids assigning a separate infrared value to either massless fine determinant. The charged bulk sum from this alternative has not been evaluated here.

There is a direct flat check on (14). At $k\ne0$ let $g$ be the coarse gradient and $t=P^*\Lambda^{-1}P=N^{-4}\sum_q1/a(q)$. Gauge equivariance gives $QD=gP^*$, and $A^{-1}D=D\Lambda^{-1}$ at flat links. Thus $R^*A^{-1}R=I$ and $QA^{-1}R=gt$. The scalar coarse Schur factor is $-t$. The vector coarse Schur factor is the bordered matrix with upper-left block $-QA^{-1}Q^*$, off-diagonal $-gt$ and last diagonal zero. Dividing its absolute determinant by $t^2$ leaves $\|g\|^2$ times the determinant of $QA^{-1}Q^*$ on $g^\perp$. This is the straight-row compression in row 1902 (3) because the difference of the plain and straight rows is a coarse gradient. The check tests the power, sign convention and root choice of the ghost determinant. [Flat lift and compression](gap-weak-ladder-astra62.md)

### Positive rooted walks

**PROVED by hand.** The scalar ghost in (14) has a positive contribution to $L_3-L_9$. A search on the five refs and in the outline index for a rooted ghost, magnetic walk and squared loop area found no prior evaluation of this term.

For a directed nearest-neighbour walk $\gamma$ of length $r$ from zero back to zero, let $d_N(\gamma)$ be the number of distinct vertices it visits modulo $N$ in four dimensions. Its signed area in the probe plane is $A(\gamma)=\sum_{e\parallel2}\epsilon_e x_1(e)$. On the charged pair the rooted scalar factor is $-2\log\det K_N$ with $K_N=J^*D^*DJ=8(I-P_N)$. Each allowed fine step of $P_N$ has weight $1/8$ times the parallel-transport phase with charge two. Steps onto $N\mathbb Z^4$ are killed. Expand $\log(I-P_N)$ in walks. The sum of the two real probe squares on a fixed loop, divided by $|e^{ip}-1|^2$, tends to $A(\gamma)^2/N^4$ before its charge factor. This follows by integrating the fine slope $1/N^2$ from row 1902 around the loop. An average over starting sites supplies $N^4$ starts per final cell. In four dimensions these two powers cancel.

The average proportion of translates which hit a root is $d_N/N^4$. All 9-roots are 3-roots. Taking $L_3-L_9$, the two real charged colours and the squared charge give the ghost term
$$
 g_{\rm gh}=8\sum_{r\ge1}\frac1{r8^r}
   \sum_{\substack{\gamma:0\to0\\ |\gamma|=r}}
     A(\gamma)^2\left(\frac{d_3(\gamma)}{81}
                          -\frac{d_9(\gamma)}{6561}\right).          \tag{15}
$$
Each summand is nonnegative by inclusion of the two translated root events. The flat walk can reach a 9-root in at most 16 prescribed steps from any site. Its survival for $r$ steps is thus at most $(1-8^{-16})^{\lfloor r/16\rfloor}$. The plane-wave circulation divided by $|e^{ip}-1|$ is bounded by a constant times $r^2$ after subtracting a constant bond field. The geometric bound justifies the ordered limits and the differentiated walk sum. At length four there are eight directed unit plaquettes in the chosen plane, with $A^2=1$ and $d_3=d_9=4$. They already give $g_{\rm gh}\ge5/26244$. This bound isolates one term of the charged determinant in (14). The vector determinant still needs both endpoints. The [walk enumerator](../ym4d-weak-ladder/row1906_ghost_paths.py) sums further positive terms and checks each return count by a separate multinomial formula.

**PROVED, an upper sum for (15).** Write $r=2n$. A returning walk with $a,b,c,d$ positive steps on the four axes has the same counts of negative steps. In a uniform ordering at these counts the mean of $A^2$ is $ab/3$. To verify this, give each labelled step an independent uniform ordering time. In $A=\sum X_iY_j\mathbf1_{t_i<s_j}$, $X_i,Y_j$ are signed steps in the first two axes. In the square, the probabilities with both labels equal, only the first equal, only the second equal and both distinct are $1/2,1/3,1/3,1/4$. Summing the signed products gives $(2a)(2b)(1/2-1/3-1/3+1/4)=ab/3$. Group the first two counts by $j=a+b$. The unconditional moment $M_n=\mathbb E[A^2\mathbf1_{X_{2n}=0}]$ is
$$
 M_n=\frac{\binom{2n}{n}}{3\,8^{2n}}
  \sum_{j=2}^n\binom nj^2 j^2\binom{2j-2}{j}\binom{2n-2j}{n-j}.
$$
There are at most $2n$ visited vertices before return. The root-event difference in (15) is at most $\min(1,160n/6561)$ by a union bound. Through $n=256$ the runner sums $(4/n)M_n$ times this factor with outward rational rounding.

Let $p_{2n}$ be the unrestricted return probability. By axis symmetry $\mathbb E[ab\mid X_{2n}=0]\le n^2/16$, since $\sum a_i^2\ge n^2/4$. Thus $M_n\le n^2p_{2n}/48$. Fourier inversion gives $p_{2n}\le2(\int e^{-n(1-\cos t)/2}\,dt/(2\pi))^4$ by translating the negative half of the characteristic function by $(\pi,\pi,\pi,\pi)$. For $|t|\le1/2$, use $1-\cos t\ge47t^2/96$. On the complement use $47/384$. The one-dimensional integral is at most $\sqrt{48/(47\pi n)}+e^{-47n/768}\le23/(40\sqrt n)$ for $n\ge256$, using $\pi>25/8$ and monotonicity of $\sqrt n e^{-47n/768}$. From $257$ through $R=2^{19}$ the contribution is thus at most $(23/40)^4(77/60)$, since $\log(R/256)=11\log2<77/10$.

For the last tail use the periodic nine-cell. Its free eigenvalues for $I-P$ are $\lambda(q)=\sum_i(2-2\cos q_i)/8$. For a vector vanishing at the root, the constant Fourier coefficient equals minus the sum of the other coefficients. Cauchy–Schwarz bounds the inverse killed gap by $D=\sum_{q\ne0}1/\lambda(q)+\max_{q\ne0}1/\lambda(q)$. The runner encloses this finite sum from above. If $D<10^4$, average survival at time $2n$ is at most $e^{-n/5000}$ by the norm of the nonnegative killed transition matrix on the cell. With $|A|\le(2n)^2$, the tail is at most $64\sum_{n>R}n^3 e^{-n/5000}<2^{-60}$. Here $n^3\le R^3e^{3(n-R)/R}$, $3/R<1/10000$, and $R/5000>144\log2$. These estimates cover the full bulk ghost.

**ARGUED, first two-sided ghost bound.** The enumeration through length ten gives $g_{\rm gh}\ge107852783/110075314176$. It checked all $7{,}939{,}008$ ten-step returns and their total squared area against the independent multinomial moments. The finite reciprocal sum bounds $D$ by $8059.469417$. The short-bridge upper sum is at most $0.045500886266$. Thus the whole charged ghost lies in $[0.000979808,0.185785763]$. [Guarded sums](../ym4d-weak-ladder/row1906-shell.txt)

### Rooted ghost quadrature

**PROVED.** In the fine alias basis write $a_q=\sum_i(2-2\cos q_i)$ and $S_i=\operatorname{diag}(\sin q_i)$, with $Nq=k$ modulo $2\pi$. Vanishing at the root means that the alias components sum to zero. Let $X$ be the inverse of the compression of $\operatorname{diag}(a_q)$ to this subspace, extended by zero. A wave in direction one with fine link angle $e^{ipx_1/N}/N$ in direction two gives the odd vertex $4S_2/N$ between $k$ and $k+p$. The paired even vertex is independent of $p$. The two real probes give equal weights to the two shifts. The basis vectors at $k+p$ are the shifted alias waves, so the root constraint stays fixed. On integrating the coefficient of $p^2$ by parts,
$$
 g_{\rm gh}=\int (G_9-G_3),\qquad
 G_N=\frac{64}{N^4}\,\frac16\sum_{i<j}\operatorname{tr}[(X S_i X S_j)^2].                 \tag{16}
$$
Indeed $\partial_i X=-(2/N)X S_i X$. Integration by parts gives $-1/2$ times the trace of the two first derivatives. The signed scalar determinant in (14) supplies the remaining factor and sign. A permutation of aliases at the zone edge preserves the trace. The loop calculation (15) also shows directly why the ideal wave gives the same bulk curvature for this term.

For real $k$, keep the central alias and write $d_q=1/a_q$ for the high aliases, $u=(0,d_q)$, $h=\sum d_q$, $v=(1+a_0h)^{-1}$. Direct elimination of the root constraint gives
$$
 X=\operatorname{diag}(0,d_q)+[e_0,u]
      \begin{pmatrix}hv&-v\\-v&-a_0v\end{pmatrix}[e_0,u]^T .
$$
Expanding four factors in (16) needs only scalar moments. Put $w_i=d_q\sin q_i$. The term without a rank-two factor is $\sum w_i^2 w_j^2$. Between two such factors, a run of $s$ sine insertions gives a diagonal two-by-two matrix. Its second entry is $\sum d_q\prod w_i$, and its first entry is the low sine for $s=1$ and zero for $s>1$. There are four one-factor terms, six two-factor terms, four three-factor terms, and one four-factor term. The last uses $\operatorname{tr} B^2=(\operatorname{tr}B)^2-2\det B$. The driver compares this expansion with a product of full 81-row matrices on one plane at a symmetric momentum. [Projected trace and direct check](../ym4d-weak-ladder/row1906_ghost_bulk.py) · [High-alias moments](../ym4d-weak-ladder/row1906_ghost_bulk.c)

The one-axis contour for (16) has width $1/4$. Let $A$ be the real compressed fine Laplacian and $\delta$ a lower bound on its spectrum. The positive transition matrix on the periodic cell dominates every real Bloch fibre in absolute value. The finite gap check above gives $\delta_9=1/1010$, and the analogous three-cell check tests $\delta_3=1/40$. At $y=1/(4N)$, the real part of the complex form loses at most $2(\cosh y-1)I$. Thus $\|A^{1/2}X A^{1/2}\|\le(1-e)^{-1}$ there, where $e=y^2/[\delta(1-y^2)]$. For a real sine compression $S_i^2\preceq A$. A shifted sine has $\|A^{-1/2}S_i\|\le u=1+y^2/[2(1-y^2)]+y\lceil1/\sqrt\delta\rceil/(1-y^2)$. At most two of the four sine factors shift. The Schatten fourth-norm product inequality and eigenvalue interlacing therefore give
$$
 |G_N|\le M_N=\frac{64u^2}{N^4(1-e)^4}
    \left(\delta^{-2}+(N^4-1)N^4/81\right).
$$
Here each high alias has $a_q\ge9/N^2$. Interlacing bounds $\operatorname{tr}A^{-2}$ by the parenthesis. Each normalized sine $A^{-1/2}S_iA^{-1/2}$ has fourth norm at most $(\operatorname{tr} A^{-2})^{1/4}$, with the factor $u$ on a shifted axis. The complete midpoint error for (16) is at most $8(M_9+M_3)/(e^{m/4}-1)$. A finite positive exponential series supplies its rational denominator bound.

The native moments use $Q=2^{46}$. Each sine and each $2-2\cos q_i$ has centre error at most $1/Q$. At a high alias $d_q\le9$ and $|w_i|\le3$. The centre of each high-alias denominator exceeds $1/10$. The floors for $d_q$ and $w_i$ cost at most 361 and 372 units including input error. Applying the product rule for interval errors bounds the errors in $w_i^2$, $w_iw_j$, and $w_i^2w_j^2$ by 2977, 2977, and 95265 units. The runner pads each high-alias sum before forming the two-by-two traces. It uses arbitrary integers in the remaining 100-bit interval operations.

**ARGUED, full charged ghost.** The 96-point rule for (16) gave $[0.073447679,0.073448687]$ before the tail. The tail is at most $0.006963277$. With directed rounding on the unrounded sums, this gives $g_{\rm gh}\in[0.066484403,0.080411964]$ in the 4D bulk. This whole interval lies inside the independent walk bounds. The run compared the low-rank formula with a full 81-row product and evaluated 249,900 weighted representatives. The three- and nine-cell upper bounds on $D$ were $95.111139$ and $8059.469417$. [Endpoints, data hash and resource receipt](../ym4d-weak-ladder/row1906-shell.txt)

The 120-point rule finished all 595,665 weighted representatives. Its tail is at most $0.000017261$. It gives the true bulk bounds
$$
 g_{\rm gh}\in[0.073430418,0.073465948],\qquad
 b_1-v_{\rm ch}\in[0.073917982,0.073953651].
$$
Here $v_{\rm ch}$ is the charged vector-determinant contribution to $L_3-L_9$ in (14). The second enclosure adds the full neutral sector from (13). An enclosure of $v_{\rm ch}$ inside **$[0.271729,0.396692]$** would pass the depth-one window. These sufficient endpoints are rounded inward. The two independent integral formulas for the ghost agree within their bounds. [120-point endpoint sums and data hash](../ym4d-weak-ladder/row1906-shell.txt)

## Finite shell results and replay

**ARGUED, guarded integer intervals.** Each interval below encloses the full tensor midpoint *sum* at its stated size. The window decision needs a bound on its difference from the bulk. The shell prices above include that difference.

| Points per axis | Charged pair | Neutral | Full 4D SU(2) shell |
|---:|---:|---:|---:|
| 1 | $[1.078580725,1.078580726]$ | $[-0.018447439,-0.018447438]$ | $[1.060133286,1.060133287]$ |
| 2 | $[0.243578727,0.243578728]$ | $[0.003522066,0.003522067]$ | $[0.247100794,0.247100795]$ |
| 4 | $[0.426723826,0.426723828]$ | $[0.000644848,0.000644850]$ | $[0.427368675,0.427368677]$ |
| 6 | $[0.450383632,0.450383633]$ | $[0.000496789,0.000496790]$ | $[0.450880421,0.450880422]$ |
| 8 | $[0.452717457,0.452717458]$ | $[0.000488199,0.000488200]$ | $[0.453205657,0.453205658]$ |

The complete eight-point sum clears its nearer window edge by at least 0.017440898. This is the error budget for replacing that sum by the 4D integral. The available bound at size eight exceeds it. [All 256 eight-grid nodes](../ym4d-weak-ladder/row1906-midpoint8.tsv)

The independent scalar alias calculation gives neutral endpoints $[-18447439,-18447438]$, $[3522066,3522067]$ and $[644848,644849]$ in billionths at sizes one, two and four. Each overlaps its bordered-matrix result. The size-two and size-four full intervals lie on different sides of the lower window edge. [Sixteen four-grid nodes](../ym4d-weak-ladder/row1906-midpoint4.tsv)

The charged trace in this tree gauge depends on the order of the spectator axes at a single momentum. For example, in units of $\pi/6$, the charged intervals at $(1,1,1,3)$ and $(1,1,3,1)$ lie in $[0.663693783,0.663693784]$ and $[0.677359119,0.677359120]$. Their neutral intervals coincide to a trillionth. Each charged tensor sum therefore uses all folded tuples without sorting the spectator coordinates. [Eighty-one six-grid nodes](../ym4d-weak-ladder/row1906-midpoint6.tsv)

Two off-orthant evaluations check the distinct reflection law used for folding. Take $(1,3,5,1)$ in units of $\pi/6$. Flipping the wave component, or flipping the third component alone, gave $[0.961614729,0.961614730]$ for the charged pair and $[0.007645337,0.007645338]$ for the neutral colour. Both agree with the positive representative. [Guarded reflection outputs](../ym4d-weak-ladder/row1906-shell.txt)

**PROVED by hand, transverse reflections of the inner matrices.** For a reflection $r_j$ in a transverse axis use the middle bond Fourier basis with phase $e^{ilx}$ at the starting site. Reflection reverses a $j$-bond and moves its starting site by one. The diagonal matrix $U_j(l)$ therefore has $-e^{-il_j}$ in position $j$ and one elsewhere. Both centred trees and all path probabilities are preserved. The reflected flat stiffness is $U_j W(l)U_j^*$. The same change of basis acts on both ends of every inner block in (11). The external momentum is in direction one, so $U_j$ is independent of its shift. Reflection in direction two reverses the external link probe. This gives an extra minus sign exactly on its three odd Taylor matrices. The other five matrices and both spectator reflections keep their signs.

If the three transverse final momenta equal $\pi$, each transverse set of three inner aliases consists of a sign pair and a fixed alias. Thus $3\cdot2^3=24$ inner solves generate all 81 by the proved reflection. The final trace still sums all 81 aliases. **ARGUED, exact-arithmetic check.** On the one-point tensor rule the [reflected runner](../ym4d-weak-ladder/row1906_reflect.py) also solved each single reflected momentum directly. The enclosures overlap for every one of the eight matrices on each of the three axes. The complete reflected shell was $[1.060133272,1.060133302]$, containing the original interval $[1.060133286,1.060133287]$. [Guarded comparison](../ym4d-weak-ladder/row1906-shell.txt)

**ARGUED, one continuous wave axis.** Hold the three transverse momenta at $\pi/8$. The 72-point wave-axis rule, including its analytic tail of at most 0.000015385, gives $[-0.069416419,-0.069385649]$. The embedded eight-point line gives $[-0.070105371,-0.070105370]$. Its signed correction to the continuous line belongs to $[0.000688952,0.000719722]$. Four wave-axis nodes coincide exactly with the archived eight-grid. The runner reused their directed endpoints. [36 folded nodes](../ym4d-weak-ladder/row1906-line-low72.tsv)

**ARGUED, a second continuous line.** At transverse momenta $(\pi,\pi,\pi)$, the 70-point wave-axis rule gives $[1.116948505,1.117305142]$ after a tail of at most 0.000178313. The three transverse components are fixed in both continuous-line checks. [35 folded nodes](../ym4d-weak-ladder/row1906-line-pi70.tsv)

The two continuous values show transverse variation of at least 1.186334154. At the common momentum $(\pi/2,\pi,\pi,\pi)$ an additional evaluation used all 81 inner solves. Its charged and neutral intervals each overlap the corresponding reflected result. [Unfolded reference and sector intersections](../ym4d-weak-ladder/row1906-shell.txt)

**PROVED, a sharp degree limit for the small grids.** On the four-torus put
$$
 h(k)=4(1+\cos k_1)\cos^2(3k_1)\cos^2(4k_2)
                    (1+\cos k_3)\cos^2(2k_3)\cos^2(k_3)\cos^2(4k_4).
$$
Its mean is $1/8$. The four one-dimensional factors before multiplication by four have means $1/2,1/2,1/4,1/2$. The two different frequencies in the third factor are orthogonal. The function vanishes at every tensor node of sizes 1, 2, 4, 6 and 8. It also vanishes on any line with three transverse coordinates fixed at $\pm\pi/2$, because at least one odd cosine vanishes. With three transverse coordinates at $\pm\pi/8$, at least one frequency-four cosine vanishes. At three transverse momenta equal to $\pi$, one of the two factors $1+\cos k_j$ vanishes. All these properties survive averaging over the axis permutations. The largest coordinate frequency is eight. Eight is minimal because the size-eight midpoint rule integrates every polynomial of coordinate frequencies at most seven exactly. An invisible polynomial in that smaller space must have zero mean.

The modulus on the strip of (12b) is below $78400$. For $a=\log(24/7)$ use $|\cos(nt)|\le\cosh(n|\operatorname{Im}t|)$. The logarithm of the product bound is convex in the four absolute imaginary parts, since $1+\cosh y=2\cosh^2(y/2)$. Its maximum for $\sum |\operatorname{Im}k_i|\le a$ occurs at a vertex. There it is at most $16\cosh^2(4a)=4[(24/7)^4+(7/24)^4]^2<78400$, using $\cosh x\cosh y\le\cosh(x+y)$ for $x,y\ge0$. Thus two even functions with all these identical sample values and this much smaller strip bound can differ in mean by $1/8$. A decision from the small grids requires an additional property of the determinant or additional data.

The new one-stage evaluator at size two gives $[0.664182540,0.664182541]$ for the full coefficient. The earlier guide gave $0.664182540305$ at that size. The earlier guide supplies a scale and sign check only. Both charged affine row tests passed on every fine-link column, including the mutation that omits the inner normalization. [Shell output](../ym4d-weak-ladder/row1906-shell.txt) · [Row tests](../ym4d-weak-ladder/row1906-vertices.txt) · [Earlier one-stage guide](../ym4d-weak-charged/run.txt)

**ARGUED, arithmetic and trusted base.** Each shell matrix has integer real and imaginary centres in units of $2^{-138}$ and one outward Frobenius radius. Each root of unity has error at most one such unit in each component. The small grids use exact radicals or a rational Machin interval and trigonometric Taylor remainders. A complex product rounds both components down and adds a bound for both remainders. The C solver uses scaled integers to propose solutions. The outer inverse check bounds the full row and column residual at scale $2^{30}$, including the two component floors of the input. If that residual bound is $r<1$, a candidate of norm $p$ gives $\|T^{-1}\|\le p/(1-r)$.

For the four-column inner solves, multiply the proposed polynomial by the actual Laurent matrix through degree two. If the three residual bounds are $r_j$, the error in coefficient $j$ is at most $7{,}800{,}000\sum_{h\le j}r_h$. Indeed the first three coefficients of the one-stage inverse each have norm at most $7{,}800{,}000$ by Cauchy's inequality on the unit circle in the momentum shift. The circle lies inside the proved strip of row 1883. This checks the original equation after the integer triangular solve. Earlier points used a complete inverse residual on the same equation. On one common alias the resulting eight four-by-four block enclosures all overlap. The scalar neutral check uses the alias-lift formula and separate interval operations. The charged Ward test uses a different derivation of the odd vertex.

The fast sparse product multiplies three base-$2^{52}$ integer limbs and accumulates each convolution coefficient in signed 128 bits. It rounds the final quotient down at bit 138. The dense product uses modular integer dot products. Their digits are below $2^{26}$ and each dot has at most 248 terms. Chinese remaindering stops when the product of the primes exceeds twice a bound for the signed result. The program tests both kernels against arbitrary-precision integer products. These finite results trust the archived row 1883 endpoint checks, the stated hand bounds, the source code, Python integer and rational arithmetic, NumPy's bounded integer operations, the C compiler and the machine. No Lean kernel receipt exists. The floating inverse proposals of row 1883 had separate integer residual checks. The new shell uses integer proposals throughout. [Dyadic enclosures](../ym4d-weak-ladder/row1906_balls.py) · [Integer kernels](../ym4d-weak-ladder/row1906_proposal.c) · [Projected trace](../ym4d-weak-ladder/row1906_shell.py) · [Grid runner](../ym4d-weak-ladder/row1906_grid.py)

The largest RSS in a guard receipt was 255,066,112 bytes. Every receipt with a measured priority gave nice 15. The numerical workers used one thread. The guard stopped on high load and the saved rows allowed a restart. On one stop, the worker reported its own load limit and a process-group signal failed. The log had no live writer before restart. The shared numeric lease was released after the runs.

**Replay on macOS.** The run used Python 3.13.5 and Apple clang 21.0.0 on arm64. Start at the pinned checkout root. The sparse pin lacks the two current lock scripts. In the run I placed those scripts from the full repository's `origin/main` in a temporary checkout and used the default shared lease. Set `LOCK_SOURCE_REPO` to a checkout with those two Git objects when needed. The guards run one numerical job at a time. A load stop preserves completed alias or grid records. The following commands start a fresh replay.

```sh
set -e
lane=.claude/science/physics-loops/ym4d-hard-route-20261030
charged="$lane/ym4d-weak-charged"
ladder="$lane/ym4d-weak-ladder"
work=$(mktemp -d)
git -C "$work" init -q
mkdir "$work/scripts"
for file in lab_ops.py automation_lock.py
do
  git -C "${LOCK_SOURCE_REPO:-.}" show "origin/main:scripts/$file" > "$work/scripts/$file"
done
lease() { (cd "$work" && python3 -B scripts/lab_ops.py numeric-lock "$@"); }
holder="row1906-replay-$$"
lease acquire --holder "$holder" --purpose 'hard ternary SU2 ladder' --ttl-hours 4
trap 'lease release --holder "$holder"' EXIT
export ROW1906_STOP_EPOCH=$(date -v+4H +%s)
run() { python3 -B "$charged/guard.py" python3 -B "$@"; }
cc -std=c11 -O3 -Wall -Wextra -Werror -dynamiclib "$ladder/row1906_proposal.c" -o "$work/proposal.dylib"
cc -std=c11 -O3 -Wall -Wextra -Werror -dynamiclib "$ladder/row1906_neutral_bulk.c" -o "$work/neutral.dylib"
cc -std=c11 -O3 -Wall -Wextra -Werror -dynamiclib "$ladder/row1906_ghost_bulk.c" -o "$work/ghost.dylib"
run "$charged/row1906_stencil.py"
run "$ladder/row1906_charged_rows.py"
run "$ladder/row1906_tree_return.py"
run "$ladder/row1906_tree_norms.py"
run "$ladder/row1906_price.py" --previous
run "$ladder/row1906_price.py"
run "$ladder/row1906_moments.py"
run "$ladder/row1906_ward.py" --library "$work/proposal.dylib"
run "$ladder/row1906_reflect.py" 1 --library "$work/proposal.dylib" --table "$work/reflect-one.tsv"
run "$ladder/row1906_ghost_paths.py" 10
run "$ladder/row1906_neutral.py" 4 --grid
run "$ladder/row1906_neutral_bulk.py" 32 --library "$work/neutral.dylib" --table "$work/neutral32.tsv"
run "$ladder/row1906_neutral_bulk.py" 48 --library "$work/neutral.dylib" --table "$work/neutral48.tsv"
run "$charged/row1906_entry_combine.py" --neutral-table "$work/neutral48.tsv"
run "$ladder/row1906_ghost_bulk.py" 96 --library "$work/ghost.dylib" --table "$work/ghost96.tsv"
tail -n +2 "$work/ghost96.tsv" | shasum -a 256
run "$ladder/row1906_ghost_bulk.py" 120 --library "$work/ghost.dylib" --table "$work/ghost120.tsv"
tail -n +2 "$work/ghost120.tsv" | shasum -a 256
run "$ladder/row1906_shell.py" --size 6 --point 11 3 5 1 --library "$work/proposal.dylib"
run "$ladder/row1906_shell.py" --size 6 --point 1 3 7 1 --library "$work/proposal.dylib"
for m in 1 2 4 6 8
do
  run "$ladder/row1906_grid.py" "$m" --library "$work/proposal.dylib" \
    --table "$work/grid-$m.tsv" --cache "$work/aliases-$m"
done
run "$ladder/row1906_price.py" "$work/grid-8.tsv"
run "$ladder/row1906_grid.py" 72 --shape 72 8 8 8 --integrate-axis 0 --line-fixed 1 1 1 \
  --embedded-eight "$work/grid-8.tsv" --library "$work/proposal.dylib" \
  --table "$work/line-low72.tsv" --cache "$work/aliases-low72"
run "$ladder/row1906_reflect.py" 70 --shape 70 1 1 1 --integrate-axis 0 \
  --library "$work/proposal.dylib" --table "$work/line-pi70.tsv" --cache "$work/aliases-pi70"
run "$ladder/row1906_grid.py" 2 --shape 2 1 1 1 --library "$work/proposal.dylib" --table "$work/direct-high2.tsv"
```

## Ladder update

- **ARGUED, 4D Wilson SU(2).** The combined external bound $[0.758187368,0.790770219]$ passes the entry test centred at $c+100/243$. At depth one the charged pair must still be priced. A total charged enclosure inside $[0.345159,0.470158]$ suffices. In the rooted representation the ghost and neutral terms together give $[0.073917982,0.073953651]$ in the bulk. An enclosure of the remaining vector term inside $[0.271729,0.396692]$ would pass. A vector value at most 0.271692 would fail below the window. A value at least 0.396729 would fail above it. The finite arithmetic has no Lean kernel receipt.
- **PROVED by hand, 4D U(1).** The entry interval $[239/1296,20/81]$ lies in the window about $20/81$. Row 1902 gives $b_1\in[-5748,5585]/104976\subset[-1/16,1/16]$. The improved nine-block hand bound is $1640/6561-\Delta\le B_2^{\rm n}\le1640/6561$. **ARGUED, external interval.** The full positive depth-one value is enclosed in $[0.000487564,0.000487703]$ by (13). [Circle entry](gap-weak-gauss-astra62.md) · [Circle depth one, (8)](gap-weak-ladder-astra62.md)
- **CITED, 5D SU(2), with the pullback difference PROVED by subtraction.** One ternary step gives tree stiffness $3y$. The neutral bare decrement lies in $[242/405-13/180,242/405]$. The quartic part of the raw difference $B_{j+1}-B_j$ is $(2/3)3^j+(80/243)81^{-j}$. The physical pullback multiplies the parent contribution by three. For the quartic term $F_N=(N-N^{-4})/3$ this gives $F_{3N}-3F_N=(242/243)N^{-4}$, hence $242/19683$ at depth one. The 5D charged decrement is open. [Bare 5D comparison](gap-weak-charged2-astra62.md) · [Depth dependence](gap-weak-ladder-astra62.md)
- **CITED and PROVED conditionally, K7.** On the identity branch at $Y=\beta_F+8\beta_A/3>0$, put $\alpha=4\beta_A/(3Y)$. At matched stiffness add $200\alpha/81^{j+1}$ to the Wilson decrement at depth $j$. At $(3/2,9/10)$ one has $Y=39/10$ and $\alpha=4/13$. This adds $800/1053$ at entry and $800/(1053\cdot81)$ at depth one. **ARGUED from the Wilson intervals.** Its identity-branch entry is enclosed in $[1.517921461,1.550504313]$. Against the fixed Wilson window it exceeds the upper edge. When the centre includes the K7 quartic shift, it passes with the Wilson margins. At depth one the K7 identity-branch value minus the Wilson vector is in $[0.083297415,0.083333085]$. A Wilson vector value in $[0.26235,0.387313]$ suffices for the fixed Wilson centre. The mass of the second well is open. [Quartic identity, (2), and K7 reading](gap-weak-ladder-astra62.md)
- **GUESSED in the design.** The all-depth approach to $c$ at rate $9^{-j}$ remains a hypothesis. The finite-depth calculation gives no interacting return or weak floor. [Design, §6.2](gap-weak-design-fable.md)

RESULT: The external interval $[0.758187368,0.790770219]$ passes the 4D SU(2) entry test. The depth-one SU(2) bulk window is undecided. The finite computations have no Lean kernel check.

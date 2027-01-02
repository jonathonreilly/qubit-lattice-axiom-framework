# Repo search

**CITED.** The pin is `4b54718ad`. I searched the pinned checkout, including outside the lane, and the refs `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). The five-ref search for the exact token CURV-L, gap-weak-ladder, depth-one bulk or decrement, rooted ghost quadrature and the charged vector-determinant contribution gave no hits. The broader search for successive Schur complements and plane-wave versus constant-flux readouts found these results.

- On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/UNIFORM_ONE_LOOP_COUPLING_ASTRA.md`, lines 594–605, factors the joint soft Hessian into Hessians of successive minima. In the same directory `CODEX_REVIEW_OLDREV.md`, line 316, records that exchange of the plane-wave and constant-flux readouts is open there. PR 10114's `PROOF.md`, lines 7458–7473, gives the soft linear-curvature response and the bound $0\le dC^0d^*\le1$. The hard row here uses two unit quaternion means. PR 10134's `parts` and `library` live in this lane. Its [gauge Taylor note](gauge-taylor-contraction.md), lines 111–116, uses an exact constant-flux lift and a cumulative coefficient estimate. It gives no sign per step. The broad “bulk window” search also found a free Wilson-eta density on main and a Ward support window on PR 10114. Neither studies this Gaussian decrement.
- A second search used “magnetic product”, “Peierls”, “constant flux”, “paramagnetic” and “charged determinant”. On PRs 10114 and 10133, the same proof directory contains `CHARGED_DETERMINANT_SIGN_ASTRA.md`. CH3–4 and CH20 give signed path areas and the small-soft-penalty trace $-7\log(1/\kappa)/(16\pi^2)+c_L+O_L(\sqrt\kappa)$. `LCONV55.md`, lines 315–323, gives a negative second variation for a coarse-invisible stripe. On main, `docs/LANDAU_PEIERLS_PREFACTOR_NATIVE_DERIVATION_BOUNDED_THEOREM_NOTE_2026-06-13.md`, lines 59–82, gives the scalar magnetic product and its periodic integration by parts. The area algebra applies here. Neither the soft penalty coefficient nor the stripe eigenvalue specifies the hard determinant.
- Main and PR 10141, `research/ym4d/library/fp1.md`, Lemma 4, identify the plain and straight flat minima and bound their energy between one and 256 times the coarse curl energy. A moving-background determinant also needs derivatives of its constraint rows. [Prior search, §12](prior/repo-search-2026-11-08.md#12-a41-mean-versus-comb-averaging-and-the-saddle-operator)
- In this lane, [Fable, §6.2](gap-weak-design-fable.md) sets the windows. [Row 1902, (8)–(10)](gap-weak-ladder-astra62.md) proves the neutral hand enclosure and specifies the SU(2) limit. Its [check, items 3–4](gap-weak-ladder-astra62-check-opus.md) accepts both statements. [Row 1906](gap-weak-ladder-su2-astra62.md) reports the entry interval, finite shell sums and separate bulk neutral and ghost intervals. It leaves the charged vector integral open. [Opus, §1c](gap-middle-agy-check-opus.md) bounds local mark probabilities only in the stated range, below the design price $25/s^2$. The row-specific prior file is absent. The [registry](open-registry.md) assigns the cumulative finite part, transfer and nonlinear estimates to C-one-loop, OL-TRANSFER and B3-NONLINEAR, respectively. FINISH assigns this fixed-depth calculation to row 1920.

## Decision at the pin

**ARGUED PASS, formal-check gap.** The complete 42-point rule gives $[0.453414314,0.453431544]$ for the SU(2) depth-one bulk decrement. The four-dimensional error bound for its charged integral is $0.000008515$. The separate 36-point integer rule gives $[0.441894248,0.464951610]$. Both enclosures lie inside row 1902 (10). The determinant and contour computations have no Lean kernel receipt. The requested **PROVED** decision therefore remains open. This is a research result with no change in lane status.

## Plan

1. Read the prior-work note, the goal, and the specified finish rules. Check ownership and the pinned sources.
2. Trace the bulk observable and its test through the row notes and the outline index. Record all normalizations and the exact pass and fail tests.
3. Use the prior bounds that apply. Derive only the missing enclosure. Record exact or outward-rounded arithmetic and its rerun procedure.
4. Check the enclosure against equation (10), state its proof basis, and update the ladder.

The labels follow the lane rules. **PROVED** marks a hand deduction with its stated hypotheses. **CITED** marks an input from another row or source. **ARGUED** marks an external calculation with an open formal check. **GUESSED** is reserved for conjectures.

## Sources and decision test

**CITED.** Sussman and Alpoge, with Claude and Codex, use an exponential of a mean of logarithms at QC3. RF10 asks for the actual trace. RF11a requires control of the background substitution. CA-I cites Bałaban CMP 109 and 116 for a cumulative bound with a constant $c_2$. CA-II reserves the sign and value of an individual increment. CA-III gives a rate under stationarity and offset hypotheses with a constant $C_D$. None supplies the two ternary unit-mean traces in (10). [Index, chunk 07](sa-index/chunk-07.md) · [Chunk 19](sa-index/chunk-19.md) · [Obligations, line 1092](sa-index/obligations.md) · [QC3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7976-L7987) · [RF10–11a](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20390) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3901-L3930) · [CA-II](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27108-L27118) · [CA-III](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L36809-L36831) · [Bałaban source notes](lit-balaban.md)

**PROVED, criterion.** Put $c=11\log(3)/(3\pi^2)$. Take the infinite-volume limit at fixed external momentum before the zero-momentum limit. For a rigorous enclosure $[l,u]$ of their difference $L_3-L_9$, pass if $c-1/16\le l\le u\le c+1/16$. Fail if $u<c-1/16$ or $l>c+1/16$. An interval that crosses an edge leaves the test open. The eight-point sum in row 1906 is within the window. Its certified distance from the bulk is the missing input if that sum is used.

**PROVED by hand, rational edges sufficient for the test.** Machin's identity gives $\pi=16\arctan(1/5)-4\arctan(1/239)$. The alternating series gives the lower bound $16(1/5-1/375)-4/239>157/50$. For the upper bound add $16/(5\cdot5^5)+4/(3\cdot239^3)$ to that lower expression. The result is below $22/7$. In the positive series $\log3=2\sum_{j\ge0}2^{-(2j+1)}/(2j+1)$ the first three terms sum to $1+1/12+1/80$. The rest is at most $1/336$ by the geometric series. Substitution and integer cross multiplication give $81/200<c<21/50$. Thus even the stronger rational tests $l\ge21/50-1/16$ and $u\le81/200+1/16$ suffice. The last two emitted Lean tally goals use these stronger tests.

**CITED and PROVED, an alternative neutral input.** The lower bound $b_1^{\rm n}>-1/18$ is a hand result in row 1902 (8). For the upper bound one may use just the older three-cell estimate $B_1^{\rm n}\ge236864/10^6$. Row 1906 (3) gives $b_1^{\rm n}\le1640/6561-B_1^{\rm n}<1/4-236864/10^6=0.013136$. Consequently a charged enclosure with lower end at least $21/50-1/16+1/18$ and upper end at most $0.454364$ already passes the full window. This implication uses elementary arithmetic. The older measured three-cell input still has its own formal-check gap. [Row 1902, (8)](gap-weak-ladder-astra62.md) · [Row 1906, (3)](gap-weak-ladder-su2-astra62.md) · [Row 1883](gap-weak-charged2-astra62.md)

## A constant-curvature readout at fixed block side

**PROVED by hand on the regular branch of (10).** The following version of the affine-field test applies to the *complete* Gaussian. It permits an on-shell gauge calculation. The source of the signed area and magnetic product method is CH3–4 and CH20 on PRs 10114 and 10133, in `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/CHARGED_DETERMINANT_SIGN_ASTRA.md`. Those formulas concern a soft penalty. On main, `docs/LANDAU_PEIERLS_PREFACTOR_NATIVE_DERIVATION_BOUNDED_THEOREM_NOTE_2026-06-13.md`, lines 59–82, expands the scalar magnetic product and integrates a periodic divergence. Neither gives this hard depth-one value.

Let $N=3$ or $9$. Use a separate tree in each final cell. Retain the saddle, both unit row normalizations and product Haar as in row 1902. In the volume-first readout one may use the ideal fine wave $e^{ipx_1/N}/N$ and drop the current, by the fixed-depth Ward argument in [row 1906, “quadrature precision”](gap-weak-ladder-su2-astra62.md). Denote the current-free bordered tree matrix at fine Cartan angles $a$ by $S_N[a]$. Centre its final rows at the actual blocked field. The contribution per cell at zero is the trace over its link and multiplier indices of $\tfrac14\log(S_N[a]^2)$. The factor gives $\tfrac12\log|\det S_N[a]|$ after summing cells.

Here are the two facts needed to test this local trace on an affine field. First, its second derivative kernel $K_N(r,s)$ for fine direction-2 bonds, measured relative to the chosen cell, has a finite absolute second moment. At flat fields the tree symbol is a finite Laurent matrix with a real gap about zero by row 1902. Take a contour at a positive distance around the compact positive spectrum of $S_N[0]^2$, in the domain of the principal logarithm. On this contour the inverse remains bounded on a smaller complex momentum strip by compactness. A contour shift in a largest displacement coordinate gives exponential decay of its spatial entries. Differentiation of the logarithm's contour formula inserts either one second vertex or two first vertices between resolvents. Each vertex has finite support around its bond indices. The resulting kernels are bounded by sums of products of exponentials along paths from the cell to the insertions and back. These sums have finite moments of every fixed order.

Second, adding a constant to all direction-2 angles is a Cartan site gauge on the cover. In symmetric link frames it rotates each charged tangent by the phase at the midpoint of its endpoints. Conjugation of the output rows gives the corresponding rotations there. These rotations preserve the zero variations on the tree, and they conjugate $S_N[a]^2$ by a unitary that acts separately on each cell. Its diagonal cell trace is invariant, also at a nonconstant bounded Cartan field. Differentiate first in one finitely supported bond direction and then in the constant direction. Absolute convergence justifies the sums, so $\sum_s K_N(r,s)=0$ for each $r$ and, by symmetry, $\sum_r K_N(r,s)=0$ for each $s$.

The paired real probes now give the numerator per cell $N^{-2}\sum_{r,s}K_N(r,s)\cos(p(r_1-s_1)/N)$. Its value at zero is zero. After division by $|e^{ip}-1|^2$ the limit is
$$
  -\frac{1}{2N^4}\sum_{r,s}K_N(r,s)(r_1-s_1)^2
   =\frac{1}{N^4}\sum_{r,s}K_N(r,s)r_1s_1.                    \tag{1}
$$
The last expression is the second derivative for $a_2(x)=Fx_1$, in fine flux $F$, divided by $N^4$. It is defined by this absolutely convergent moment. Equivalently cut off the affine angles in growing boxes *before differentiating at zero* and pass to the limit by the moment bound. This construction requires no uniform analytic neighborhood for an unbounded potential and no continuous flux on a periodic finite torus.

For the uncut affine field every fine Wilson staple pair in a given plane has equal plaquette angles and opposite orientations, so the first variation vanishes. At either ternary digit, in a direction of the probing plane, the relative Cartan path angle is a symmetric signed transverse offset times the strip flux. On the other bonds it vanishes. Thus the raw mean is a positive real multiple of the central straight transport near zero flux. Its normalization gives that transport at both stages. The constrained multiplier is zero on this stationary field. These observations justify the use of the on-shell Ward identity in local affine jets. Equation (1) is the bridge to the plane-wave convention of (10).

## Cancelling the root factor before a momentum integral

**PROVED, finite matrix identity.** Write $D$ for the fine site gradient, $R$ for restriction of sites to roots, $d$ for the coarse gradient, $H$ for the on-shell Wilson Hessian and $Q$ for the derivative of the iterated unit mean. Write $A=H+DD^*$ and $\Lambda=D^*D$. Gauge invariance differentiated at a critical point gives $HD=0$. Equivariance gives $QD=dR$. In particular $AD=D\Lambda$. These are on-shell identities. Let $RR^*=I$. In this paragraph assume $A,\Lambda$ are invertible and $R\Lambda^{-1}R^*$ is positive definite. This holds on a flat charged fibre away from the zero coarse momentum. Put $Z=QA^{-1}Q^*$, $G=R\Lambda^{-1}R^*$.

In the vector border of row 1906 (14), eliminate $A$. Its remaining matrix is
$$
 \begin{pmatrix}-Z&-dG\\-Gd^*&0\end{pmatrix}.
$$
Indeed $QA^{-1}DR^*=dG$ and $RD^*A^{-1}DR^*=I$. The scalar border in (14) has Schur complement $-G$. Congruence by $\operatorname{diag}(I,G)$ in the displayed matrix contributes precisely the two powers of $\det G$ removed by the scalar logarithm. Up to field-independent constants the real-colour logarithm is thus
$$
 \tfrac12\log|\det A|-\log\det\Lambda+
 \tfrac12\log\left|\det\begin{pmatrix}-Z&d\\d^*&0\end{pmatrix}\right|.       \tag{2}
$$
Changing the signs of both off-diagonal blocks preserves this determinant. In particular $Q\mapsto Q+dU$ leaves (2) invariant for every $U$ of the indicated size. To check this, expand $Z$. Its change has the form $dV+V^*d^*$ with $V=UA^{-1}Q^*+\tfrac12 UA^{-1}U^*d^*$. Add suitable multiples of the final site row and column of the border to its bond rows and columns. This treats also the component along $d$ on both sides. The old flat check in row 1906 follows by taking $Q$ at zero field. Equation (2) retains the field dependence of the coarse gradient.

**PROVED, a form regular at the flat low momentum.** Put a fine vector row back into (2). Its matrix is
$$
 W=\begin{pmatrix}A&Q^*&0\\Q&0&d\\0&d^*&0\end{pmatrix}.
$$
In $\tfrac12\log|\det W|-\log\det\Lambda$ the two fine gauge zeros can be removed algebraically. Choose isometries $I_0,I_h$ whose concatenation is unitary in site space. The dimension of $I_0$ is the number of roots. Write $\Lambda_{ab}=I_a^*\Lambda I_b$. Define
$$
 J=I_0-I_h\Lambda_{hh}^{-1}\Lambda_{h0},\qquad
 l=\Lambda_{00}-\Lambda_{0h}\Lambda_{hh}^{-1}\Lambda_{h0}.
$$
Then $\Lambda J=I_0l$. Assume $R J$ and $\Lambda_{hh}$ are invertible. Replace the last block of the identity basis in $W$ by $(DJ,0,-RJ)^T$. Its Jacobian has absolute determinant $|\det RJ|$. The image of these columns under $W$ is $(D I_0 l,0,0)^T$. Their mutual block is $l^2$. Factoring out $l$ on the left and right gives
$$
 W_0=\begin{pmatrix}A&Q^*&D I_0\\Q&0&0\\I_0^*D^*&0&I\end{pmatrix}.
$$
Since $\det\Lambda=\det\Lambda_{hh}\det l$, the original rooted logarithm on this domain equals
$$
 \tfrac12\log|\det W_0|-\log\det\Lambda_{hh}-\log|\det RJ|.       \tag{3}
$$
The right side uses no inverse of $l$. In a flat $N$-cell take $I_0$ to be the central fine alias. Then $J=I_0$, $RJ=N^{-2}$, and the high scalar eigenvalues are $a(q)=\sum_i(2-2\cos q_i)\ge 9/N^2$. At $k=0$ the low gradient vanishes, while the zero-momentum unit row on the four constant bond modes is $N/N^2$ times the identity. After eliminating the positive high diagonal, the vector matrix consists of those four low modes paired to four constraint rows, with the last diagonal equal to one. Its determinant is nonzero. Thus the flat small matrices in (3) extend across the low zero. One must keep $RJ$ when the field or the low subspace moves. Replacing it by its flat value in a differentiated determinant needs a separate identity.

The large fine determinants in (2) are the same on the common fine affine field for both depths. Any use of their cancellation at zero momentum must use a common regulator or the nonsingular extension in (3) inside the **combined** trace. Equation (2) alone gives no bound on the remaining coarse determinant. This step removes the root Green matrix that produced the long scalar-ghost tail in the separate calculation of row 1906.

## The paired fine vertex in the charged vector determinant

**PROVED by hand.** Return to the plane wave and to the vector matrix in row 1906 (14). Write $F_N$ for its flat fine-to-fine inverse block, including the constraint. The paired second derivative of the fine block has a simple diagonal symbol at order $p^2$. Use a plaquette with first direction 1, second direction 2 and signed steps $(1,2,-1,-2)$. Remove the common amplitude and phase. Write $u=e^{ip/N}$ for the phase of its far direction-2 link. The total plaquette angle is $u-1$. The four doubled prefixes including the current half-link are $0,u,2u,2u-1$. For the six ordered pairs the differences of these prefixes minus the total angle are $1,u+1,u,1,0,-u$. The squared moduli have zero quadratic coefficient except at $u+1$, where the coefficient in $p/N$ is $-1$. Opposite signs of the two direction-1 occurrences and the minus sign in the charged second vertex give the entry $-1$ between those two parallel links. Each diagonal occurrence gives $-1$. Every other plaquette has constant first coordinate on its direction-2 occurrences or has none. It gives zero. In $DD^*$ two direction-2 links that meet at one site also have the same first coordinate. Thus it contributes zero at this order, as does the root border $DR^*$. This uses the actual paired derivatives, including the squared amplitude $N^{-2}$. [Wilson path vertices](gap-weak-gauss-astra62.md#the-unrestricted-form-trace)

For this plane the matrix is $-N^{-4}\operatorname{diag}(2+2\cos q_2,2,0,0)$ in the fine alias basis. Average over the twelve ordered planes, which preserves the bulk trace. Put $x_i=2-2\cos q_i$ and $a=\sum_i x_i$. The resulting positive weight is
$$
 E_i(q)=\frac{18-a+x_i}{12},\qquad \frac12\le E_i(q)\le\frac32.
$$
The fine paired-vertex contribution to $L_N$ for the **charged pair** is exactly $-N^{-4}\int\sum_{q,i}E_i(q)(F_N)_{qi,qi}$. The two colours remove the factor $1/2$ of the real determinant. The difference of these terms is one part of the missing vector coefficient. The explicitly differentiated constraint rows and the square of the first vertex remain.

**PROVED, scalar evaluation of the whole fine paired vertex.** Write $n=N^4$, $g_i=2\sin(k_i/2)$, $v_i=2\sin(q_i/2)$, $x_i=v_i^2$. The sums below average over $Nq=k$ with weight $1/n$, denoted by brackets. Scale the four constraint rows by $1/g_i$ on a positive open orthant. This does not change the fine inverse block. In midpoint frames its column for fine direction $i$, multiplied by $\sqrt n$, is $c_{i\mu}=\Omega\delta_{i\mu}/v_i+v_i t_i$. The root-gradient column in the same real convention is $v_i$. Write
$$
 I_i(x)=\int_0^1\prod_{j\ne i}(1-tx_j/3)\,dt,\quad
 \omega(x)=\prod_j(1-x_j/3),\quad y_i=x_i(3-x_i)^2.
$$
For $N=3$, $\Omega=\omega(x)$ and $3t_i=I_i(x)$. For $N=9$, $\Omega=\omega(x)\omega(y)$ and $3t_i=I_i(x)+(3-x_i)^2\omega(x)I_i(y)$. Indeed the straight row times $v_i$ is $g_i\Omega$. The internal path contributes $iv_i I_i/3$ before the coarse difference, by conditioning on the order time of step $i$. At the outer digit its input is the straight inner segment. The sine and segment each supply one factor $3-x_i$. The inner path at the final root supplies the first term. In particular $\Omega+\sum_i x_i t_i=1$ by the site-gradient identity. [Straight and internal paths, row 1902](gap-weak-ladder-astra62.md)

Set $T=\langle 1/a\rangle$. Form the real numbers
$$
\begin{aligned}
 D_i&=\langle\Omega^2/(x_i a)\rangle,& P_i&=\langle\Omega t_i/a\rangle,&
 H&=\langle\textstyle\sum_i x_i t_i^2/a\rangle,\\
 L_i&=\langle E_i\Omega^2/(x_i a^2)\rangle,& M_i&=\langle E_i\Omega/a^2\rangle,&
 U&=\langle\textstyle\sum_i E_i x_i t_i/a^2\rangle,\quad
 V=\langle\textstyle\sum_i E_i x_i/a^2\rangle .
\end{aligned}
$$
Let $m_0=1/\sum D_i^{-1}$, $s_i=m_0/D_i$, $\bar P=\sum s_i P_i$,
$h_i=s_i-(P_i-\bar P)/D_i$, and
$m=m_0+H+2\bar P-\sum(P_i-\bar P)^2/D_i$. The **positive** weighted trace $h_N=n^{-1}\operatorname{tr}(E F_N)$ is
$$
 h_N=6T-\tfrac14+\frac1n\left[
 -\sum_i\frac{1-s_i}{D_i} L_i
 -\frac{2}{T}\left(U+\sum_i h_i M_i\right)+\frac{m}{T^2}V\right].             \tag{4}
$$
For the proof eliminate the fine diagonal $aI$ in row 1906 (14). The border left over is $[-Z,-T\mathbf1;-T\mathbf1^*,0]$ with $Z=\operatorname{diag}D+P\mathbf1^*+\mathbf1P^*+H\mathbf1\mathbf1^*$. Its inverse has upper block $-W$, with $W=\operatorname{diag}(D^{-1})-ss^*/m_0$, mixed column $-h/T$ and last diagonal $m/T^2$. Multiplication checks these blocks, using $W\mathbf1=0$, $\mathbf1^*h=1$, and $Zh=m\mathbf1$. Contract the lifted inverse with $E$. Its uncorrected fine term is $6T-1/4$ since $\sum_i E_i=6-a/4$. The three corrected blocks give the bracket in (4). Thus the desired signed fine contribution is $\int(h_9-h_3)$. Axis permutations and all axis reflections preserve each scalar $h_N$.

**ARGUED, first exact and interval comparisons.** At all $k_i=\pi$ and $N=3$ the half-angle sines $v_i$ take the rational values $1,2,1$. Direct rational contraction of the five-row border gives $h_3=908659407110667166/1513890655002241425$. The outward evaluator for (4) contains this fraction. A separate test builds all 324 fine bonds of the antiperiodic cell, sums the original paths into the four unit rows, appends the rooted gradient, inverts the 329-row matrix modulo 65521, and traces the spatial shifts in $E$. The residue is 37169 by both routes. The complete 16-point midpoint sum of $h_9-h_3$ lies in $[0.047736763272,0.047736763276]$. This is a finite sum. [Interval kernel](../ym4d-weak-ladder/row1920_fine.c) · [Exact check and quadrature](../ym4d-weak-ladder/row1920_fine.py)

### A bulk error for (4)

**PROVED by hand.** Let $Q_m$ be the tensor midpoint mean. For the scalar trace in (4),
$$
 \left|\int(h_9-h_3)-Q_{160}(h_9-h_3)\right|<1/120000.             \tag{5}
$$
Here is a bound for the actual rooted gauge in (14). It also explains why retaining its isolated root matters to a strip estimate.

Use $D_r$ for the fine gradient on site potentials that vanish on the roots, $K=D_r^*D_r$, and $P=I-D_r K^{-1}D_r^*$. Write $F_T$ for the fine covariance in the tree slice with its tree links inserted as zeros. At real momenta,
$$
 F_N=P F_T P^*+D_r K^{-2}D_r^* .
$$
Indeed a field in the fibre splits as $P x_T+D_r\phi$. Its two terms have zero cross term in the form $H+D_rD_r^*$, with energies $\|\operatorname{curl}x_T\|^2$ and $\|K\phi\|^2$. Also $QD_r=0$. The coordinate Jacobian is constant in this Gaussian covariance. On a complex slice replace adjoints by $B^\sharp(k)=B(\bar k)^*$. Analytic continuation preserves the identity.

On real fibres $K\ge1/1200$ at $N=9$ and $K\ge1/27$ at $N=3$. For this bound extend a rooted field by zero. Absolute values reduce its nearest-neighbour energy to that of the periodic cell. In that cell the constant Fourier coefficient of a field vanishing at the origin is minus the sum of the other coefficients. Cauchy–Schwarz thus bounds the inverse killed gap by $\sum_{q\ne0}1/a(q)+\max_{q\ne0}1/a(q)$. At $N=3$ every nonzero $a$ is at least three. At $N=9$ the eight nonzero one-axis eigenvalues occur in four pairs. Lower bounds for one from each pair are $9/20,8/5,3,19/5$. The three nonintegral values solve $x(3-x)^2=3$ on $(0,1),(1,3),(3,4)$. Substitution and monotonicity give the displayed bounds. For two independent draws from the four nonzero values, the mean of $1/(x+y)$ is below $61/200$. For a short check, the four diagonal terms are at most $10/9,5/16,1/6,5/38$. The six off-diagonal terms are at most $20/41,20/69,4/17,5/23,5/27,5/34$ and occur twice. Divide their total by sixteen. For $s\ge2$ nonzero coordinates, convexity bounds the mean reciprocal sum by $2(61/200)/s$ by averaging over pairs. There are $384,2048,4096$ modes with $s=2,3,4$. The $s=1$ sum is below 28 and the extra maximum below 3. Thus the inverse gap is below $31+(384+4096/3+2048)61/200<1200$.

Spread a one-axis imaginary shift of size $1/4$ over the fine bonds and put $t=1/(4N)$. At real part $k$ let $K_0=K(k)\ge\delta I$. The real part of $K(k+i/4)$ loses at most $2(\cosh t-1)I$. Consequently $\|K_0^{1/2}K(k+i/4)^{-1}K_0^{1/2}\|\le(1-e)^{-1}$, $e=t^2/[\delta(1-t^2)]$. The shifted gradient times $K_0^{-1/2}$ has norm at most $1+t/[(1-t)\sqrt\delta]$, by subtracting its real value. The same bounds apply on the reciprocal contour. At $N=9$ these two bounds are below 14 and 2. At $N=3$ they are below $5/4$ and $3/2$, respectively. In the distributed basis this gives $\|P\|<57$ and $\|P\|<4$, respectively. The pure-gauge covariance term has norm below $4\cdot14^2\cdot1200$. The change back to the cell basis costs at most $e^{1/4}<2$ for a whole operator. The estimates also hold inside the strip.

To control the physical covariance, use the following auxiliary real gauge inside each final cell. Write $D_I$ for the internal gradient. Given a link field $x$, solve for the root-zero potential $\phi$ for which $y=J_c x=x-D\phi$ satisfies $D_I^*y_I=0$. This is orthogonal projection on the internal links. Let $C$ extend one coarse site value constantly over its cell, $P_0$ insert it at the root, and $V$ put a bond value on every face crossing. Thus $Vd=DC$, where $d$ is the final gradient. At flat fields use the actual relation $Q=S-d\sigma$ from row 1902, with the canonical internal path row $\sigma$. It stays within one cell, has unsigned length at most 16, and satisfies $\sigma D\phi=\bar\phi-\phi_{\rm root}$ by telescoping, where $\bar\phi$ is the mean in the cell. Set $M=(I-(Vd-DP_0)\sigma)J_c$. Both changes subtract gradients that vanish at the roots in site coordinates, so $PM=P$.

On real fibres $B=M F_T M^*$ has norm below $2^{17}$. To see this, on the open $N$-cube the co-closed internal field satisfies $\|y_I\|\le(N/2)\|\operatorname{curl}y\|$. On one interval the cosine vertex modes map to sine edge modes with singular values $2\sin(\pi j/(2N))$, $1\le j<N$. On their tensor products the exterior difference is exterior multiplication by that vector of singular values and its adjoint is contraction. The sum of the two squared norms is the squared norm of the vector times the squared mode norm. At least one edge frequency is nonzero, giving the stated bound. The same scalar calculation on a face bounds the crossing links minus their face mean by $(N/2)(1+\sqrt6\,N/2)\|\operatorname{curl}y\|$. Each transverse crossing difference uses one distinct plaquette and two internal tangential links. The internal map has unsigned row sum two and column sum at most three. In a field with $Qy=0$, the constant face term is $Vd\sigma y-V S_I y_I$, where $S_I$ is the internal part of the straight average. Its norm satisfies $\|S_I\|\le1/N$ by row and column sums $N,N/N^4$. The map $M$ replaces $Vd\sigma y$ by $DP_0\sigma y$. The bounds $\|V\|=N^{3/2}$, $\|DP_0\|=\sqrt8$, $\|\sigma\|\le16$ give $\|M x\|<300\|\operatorname{curl}x\|$ on the tree fibre for $N\le9$. Squaring gives the real bound on $B$.

On the wider one-axis contours $|\operatorname{Im}k_j|=\log(7/2)$, use the axial-to-tree map $W_T=J_T+Vd\sigma$ and the axial covariance $R_{FF}$ of row 1906. Its proved bounds for $N=9$ are $\|R_{FF}\|<300N^2$ and $\|D\|<6$. Since $J_cJ_T=J_c$, $J_cVd=Vd$ and $\sigma Vd=0$, the map from an axial field $z$ is
$$
 M W_T z=z-D(\phi-C\bar\phi)+DP_0\sigma J_c z .
$$
Here $\phi$ solves the internal equation for $z$. Internal projection and the scalar open-cube Poincaré inequality give $\|\phi-C\bar\phi\|\le (N/2)\|z\|$ on either contour. These internal operators carry no translated phase. It follows that $\|MW_T\|<76$ and $\|B\|<76^2\cdot300\cdot81<2^{28}$. The tree inverse is analytic throughout the wide strip. Apply the three-lines bound to each unit matrix element between the real axis and either wide contour. Since $\log(7/2)>1$, $\|B\|<2^{20}$ at height $1/4$. At $N=3$ one may use the earlier whole tree bound $7{,}800{,}000$ directly. [Nine-cell axial blocks and tree return](gap-weak-ladder-su2-astra62.md#a-bulk-quadrature-bound-for-the-nine-block) · [Three-cell bound](gap-weak-charged2-astra62.md)

In the cell basis $\|P\|<114$ at $N=9$. Hence $\|F_9\|<114^2\,2^{20}+2\cdot4\cdot14^2\cdot1200<2^{34}$. At $N=3$, $\|P\|<8$ gives $\|F_3\|<2^{29}$. The weight $E$ is the identity plus $1/12$ times the six transverse unit shifts in each polarization, so $\|E\|<2$ on these contours. Dividing the trace over $4N^4$ links by $N^4$ gives $|h_9|<2^{37}$ and $|h_3|<2^{32}$. Each one-axis midpoint error is bounded by $2\sup|h|/(e^{m/4}-1)$ by summing its nonzero aliased Fourier modes. Telescoping four axes, with the other axes real, proves (5), since $e^{40}>2^{57}$ and $8(2^{37}+2^{32})/(2^{57}-1)<1/120000$.

## A trace using only the affine vertices

**PROVED by hand.** Use physical midpoint positions for every bond type and actual site positions for the site types. Write $q$ in fine momentum units and use $x,y$ for the wave and link axes. Let $S$ be a flat, invertible bordered symbol of fixed period. The matrices below refer to one complex charged block. For an entry from position $v$ to output $u$, remove the straight transport phase $\exp[iF(u_x+v_x)(v_y-u_y)]$ on the affine field $a_y(z)=Fz_x$. Let $P_1,P_2$ be the coefficients of $F,F^2$ after this removal. They include any intrinsic second variation of a path weight or unit normalization. Write $X=S^{-1}$, $U_i=X\partial_iS$, $U_{xy}=X\partial_x\partial_yS$ and $T=XP_1$. The charged log determinant, with its paired plane-wave convention, has the integrated quadratic coefficient per fine site given by (6).
$$
 \frac1{N^4}\int\operatorname{tr}\left[
  2XP_2-T^2+i\alpha T(U_yU_x-U_xU_y)
  +\frac{\alpha^2}{2}U_xU_yU_xU_y
  -\frac{\alpha^2}{4}U_{xy}(U_yU_x+U_xU_y)
 \right],\qquad \alpha=2.                                             \tag{6}
$$
The normalized integral runs over the coarse Brillouin zone. The derivatives in (6) are in **fine** momentum units, hence multiply a coarse momentum derivative by $N$. The factor $N^{-4}$ covers both the fine amplitude and the fine external momentum of (10). Trace integrands in two different Fourier frames can differ by an integrated derivative. The midpoint convention in (6) fixes the frame.

For the proof use fine momentum $s$ for the external wave and internal arguments $q\pm s e_x/2$. For one oriented charged phase write its linear angle as $\sum_z w_z a_y(z)$. The constant-field weight is $m_0=\sum w_z=\alpha(v_y-u_y)$ by the constant site gauge. Centre the first and second moments $b,c'$ of $z_x$ at $(u_x+v_x)/2$. For the positive plane wave its first matrix vertex in this frame expands as $A+sB+s^2 C$, with $A=\alpha S_y$, $B=iP_1$. The second-moment term is $C=-i\sum c' S_{uv}e^{iq(v-u)}/2$ with the sum taken over oriented stencil contributions. Reversing $s$ gives the adjoint, so $A,C$ are Hermitian and $B$ is skew-Hermitian. The paired second vertex at order $s^2$ is $2P_2+2\alpha\partial_y C$. Indeed a phase contributes $-(b^2-m_0c')$ to this coefficient. Removing the affine straight phase gives $-b^2$ to $2P_2$, and the missing term $m_0c'$ is $2\alpha\partial_y C$. The Wilson diagonal cosine is a sum of two loop phases. For the normalized path rows one can expand scalar factors and products through order two first. Each such term is a signed sum of phases with the same endpoints. For example the inverse length expands using paired paths with zero net constant weight. These operations preserve the displayed relation. The adjoint covariance gradient has half-link phases and obeys it as well.

In the bubble expand
$\operatorname{tr}[X(q+s/2)(A+sB+s^2C)X(q-s/2)(A-sB+s^2C)]$.
Its $C$ term is $2\operatorname{tr}(XCXA)$. It cancels the integrated $2\alpha\operatorname{tr}(X\partial_y C)$ from the paired vertex since $X_y=-XAX/\alpha$. The mixed first derivatives in the bubble total $\operatorname{tr}X_x(BXA-AXB)$. The two derivatives of the shifted inverses give $\operatorname{tr}(X_{xx}AXA-X_xAX_xA)/4$. Integrate the first of these terms once in $x$ and insert $X_x=-XS_xX$. Subtracting the bubble gives (6). All integrations by parts are on traces with periodic endpoints, since a reciprocal-lattice shift conjugates every factor by the same constant diagonal matrix. For the full rooted vector and scalar matrices at fixed $N$, flat invertibility on the compact real zone justifies these derivatives.

Two checks fix factors in (6). For the site Laplacian restricted to root-zero variables the intrinsic vertices and $S_{xy}$ vanish. The remaining term in its log determinant is $32 N^{-4}\operatorname{tr}[(X\sin q_x X\sin q_y)^2]$ in the projected alias basis. The charged pair's ghost prefactor is $-2$. The difference of depths recovers the $64$ and the order $G_9-G_3$ in [row 1906, (16)](gap-weak-ladder-su2-astra62.md#rooted-ghost-quadrature). In the vector fine block $H+DD^*$, the flat symbol is $aI$. For the 12 plaquette the four midpoint pairs at adjacent corners have Wilson residual phases $\pm3F/4$ after removal of the straight phase. The gauge term at the same corner has the opposite stencil sign and residual phase $\mp F/4$. For example for the pair of positive links the two residuals are $-3F/4,+F/4$. The opposite parallel links have zero residual. Summing the four corners gives
$$
 (P_1)_{xy}=-4i\cos(q_x/2)\cos(q_y/2),\quad
 (P_2)_{xy}=\sin(q_x/2)\sin(q_y/2),\quad
 (P_2)_{xx}=(P_2)_{yy}=-1 .
$$
The reverse entries are conjugates and other fine entries vanish. In the diagonal second term the two incident active plaquettes give $2(\cos F-1)$. The root-gradient column consists of half-links and has zero intrinsic vertices. For a coarse constraint row with affine jets $(f_0,if_1,f_2)$ and straight phase $\varphi=(u_x+v_x)(v_y-u_y)$, the intrinsic entries are $i(f_1-\varphi f_0)$ and $(f_2+2\varphi f_1-\varphi^2 f_0)/2$. Both normalized means enter $f_2$. [Original affine row generator](../ym4d-weak-ladder/row1906_charged_rows.py)

## Numerical record for the fine paired vertex

**ARGUED, outward intervals.** The 160-point rule finished all 1,837,620 sorted positive-orthant representatives. The four weighted integer sums, in the order lower and upper for $h_9$, then lower and upper for $h_3$, were
$$
 (27608801114705079289,27608801114879110723,
  25653494782171704279,25653494782325564319).
$$
Their common divisor is $40960000000000000000$. Thus the finite difference lies in $[0.047736971005,0.047736971014]$. In (5) one may use $e^5>148$ by summing the Taylor series through degree 12. Integer comparison gives $8(2^{37}+2^{32})/(148^8-1)<5/10^6$. Adding this error gives the bulk interval
$$
                  [0.047731971005,0.047741971014].
$$
The earlier four- and sixteen-point finite intervals were $[0.047880903515,0.047880903519]$ and $[0.047736763272,0.047736763276]$. The error bound uses the contour proof above and the 160-point rule alone. The guard recorded nice 15, one numerical worker, peak RSS 195,182,592 bytes and exit zero. The SHA-256 of the uncompressed 160-point table was `df4f6b61a30708f6b2d398cc4ab9c464cbdf75036c311710f0cf4e1cc74be68c`. A machine-code computation supplies the endpoint sums. It has no Lean kernel receipt.

Combining this interval with the neutral and ghost intervals from row 1906 accounts for $[0.121649953005,0.121695622014]$ of $b_1$. An enclosure of the remaining vector terms inside $[0.224000,0.348949]$ suffices for a pass, using the inward vector window from row 1906. The remaining terms include both derivatives of the constraint rows and the full first-vertex product.

## Reducing the complete vector trace to a small matrix

**PROVED, finite algebra.** In midpoint frames the Fourier fold from a final cell to the fine aliases is constant in the common fine momentum. A final bond of type $\mu$ at $u=N e_\mu/2$ has symbol from a fine link $(z,i)$ at $v=z+e_i/2$ with factor $(-1)^{m_\mu}e^{iq(v-u)}/N^2$, where $q=(k+2\pi m)/N$. The factor is constant in $k$. A constant phase rotation of the root column makes its flat entry $2\sin(q_i/2)/N^2$. Reflections about the final bond midpoint pair the stencil displacements $v-u$ and $u-v$. Their intrinsic coefficients agree. The flat row, its momentum derivatives, and its real intrinsic jets are real on the real zone. Denote the real skew matrix $P_1/i$ by $M$ and the real symmetric matrix $2P_2$ by $E$. Write $x,y,t$ for the vertices $S_x,S_y,S_{xy}$ in a word. For any word $a_1\cdots a_p$ use the trace of $X a_1\cdots X a_p$. Transposition and cyclicity reduce (6) to the five words
$$
            E + MM -4Myx+2xyxy-2tyx.                           \tag{7}
$$
There are no shifted momenta in these traces.

Keep the four link directions of the central fine alias in the border along with the four unit rows and one root column. All high fine aliases then have positive diagonal $aI_4$. Write $D_b$ for their reciprocal diagonal, extended by zero on the nine border coordinates. If $U$ is the high-to-border part of the flat matrix and $C$ its border, set $K=C-U^*D_b U$ and $J=(-D_b U,I)^T$ in block-column notation. Block multiplication gives $X=D_b+J K^{-1}J^*$. For a trace word, expand each $X$ using these two terms. The term without a border uses only the fine diagonal matrices. In every other term cut the cyclic word where $JK^{-1}J^*$ was chosen. A segment $a_i,\ldots,a_j$ gives the nine-row matrix $J^* a_i D_b\cdots D_b a_j J$. Multiply one $K^{-1}$ and one such matrix for each segment, in order, and take the trace. For a segment of length one this is the full pullback $J^*a_iJ$. For length at least two, only the five outer border coordinates contribute to the high corrections. The central four rows and columns of the segment vanish. This follows from the absence of any high-to-low-alias coupling except through the five auxiliary coordinates. The formula is exact even where the low fine eigenvalue vanishes. It avoids an inverse of size $4N^4+5$.

**ARGUED, original rooted vector checks.** A separate dense inversion of the full 329-row symbol at $N=3$, $k_i=\pi/4$, gave intersecting intervals with the cut expansion for each of the five words individually. The positive-orthant midpoint sums for the complete vector alone, in the original root gauge, were $[0.411980102,0.412283021]$ at size four, $[0.403904552,0.404096099]$ at eight and $[0.384934841,0.385118254]$ at sixteen. These are finite sums in the midpoint convention of (6). They cannot be substituted in the tail bounds for the tree-frame integrand of row 1906.

## Moving the site condition from the root to the block average

**PROVED by hand.** This changes both the scalar and the vector matrices. At a final root let $U$ be minus the internal tangent sum along a random path to a uniformly distributed fine site. For $N=3$ use the canonical ternary path. For $N=9$ first go to the inner offset $r$. Then traverse the independent outer path to $r+3j$, with its steps split into fine bonds. Transport each tangent back to the root. Set
$$
 B=R+UD,\quad w=(BB^*)^{1/2},\quad P^*=w^{-1}B,\qquad Q'=Q+dU .
$$
Telescoping identifies $B$ as the average of endpoint adjoint transports. Its rows have disjoint site support, hence $w$ is diagonal in final sites. At zero field $w=N^{-2}I$, $P^*$ is the normalized cell average and $Q'$ is the straight mean. In fact the flat inner tangent path cancels the inner rooted legs. The outer tangent path applied to the inner straight average cancels the remaining legs. Along the affine field $w$ is a scalar times $I$. Gauge equivariance gives $Q'D=dwP^*$. Apply (2) with $R=P^*$ and $d$ there replaced by $dw$. The two factors $w$ in the last border determinant add $\log|\det w|$ per real colour. The allowed shift of $Q$ in (2) removes its other change. Thus the original charged logarithm equals the new vector logarithm minus twice the new scalar logarithm **minus** $2\log|\det w|$. Each new vector and scalar border uses the true moving $P^*$. These determinant identities hold on finite invertible blocks, or in the local affine readout (1) by composing the covariant operators before taking the trace. One may also change the site slice in a fixed finite volume at an on-shell quantized affine flux. The same identity for its perturbative trace uses the local differentiated products.

The last correction is elementary. If the path ends at $z$, let $A$ be its signed fine area $\sum x\,dy$ from the root. Then $(\log w)''(0)=-4\,\mathbb E_z\operatorname{Var}(A\mid z)$. For one digit a path with both active offsets nonzero has two equally likely orders, giving conditional variance $r_x^2r_y^2/4$. For two digits, at fixed $z=r+3j$ the area is the sum of the inner area, nine times the outer area and the constant $3r_x j_y$. The two orders are independent. Each ternary offset has second moment $2/3$. Consequently the two logarithmic derivatives are $-4/9$ and $-328/9$, respectively. The charged correction in $L_3-L_9$ after division by $N^4$ is $-8/59049$. The [integer path construction](../ym4d-weak-ladder/row1920_average.py) also checks both full moving site-gradient identities through order two, link by link.

**ARGUED, finite average-gauge evaluations.** At sizes four and sixteen the new vector, the new scalar and the exact local correction together gave the charged sums $[0.453220516,0.453220571]$ and $[0.452935261,0.452935322]$. The sixteen-point rule included 1,296 symmetry representatives. Its five signed word sums, each with lower and upper endpoint and common divisor $4096000000000$, were
$$
\begin{array}{rr}
65586270094&65586284937\\
1947829754287&1947829782329\\
13395277130&13395376328\\
-153591210851&-153591130106\\
-17442329718&-17442306602 .
\end{array}
$$
Add $-8/59049$ after dividing the sums. The sixteen-point result puts the finite value about 0.0172 below the upper charged test edge. The shift from size four supplies no upper bound on the bulk error. The 42-point calculation uses the same gauge. To compare it with the bulk, one must bound its four-dimensional integration error. The calculation also needs a kernel check for proof status.

For the passage from a finite on-shell gauge identity to the affine bulk coefficient, take tori of fine side $L$ divisible by nine and fine flux $F_L=2\pi/L^2$. At nonzero flux the charged site Laplacian is strictly positive because a parallel site field must vanish on a plaquette with nontrivial adjoint holonomy. If $A$ has a physical zero, add a small scalar times the orthogonal projection onto $\ker D^*$, apply the algebra there and pass to zero. This leaves $AD=D\Lambda$ intact. The finite determinant identity therefore applies without a mass on the gradients.

Here is a uniform control of the local expansion used in that limit. For each of the gapped flat borders, periodize its flat contour resolvent with the straight flux transport. The product of two transports differs from the direct transport by the phase of their triangle. Its excess from one is bounded by a constant times $|F_L|$ times the product of the two displacement lengths. The flat resolvent and its fixed polynomial moments decay exponentially. The finite-range field vertices have analytic intrinsic coefficients near zero. The Schur row and column sum estimate therefore makes the error in the periodized inverse at most $C|F_L|$, uniformly in $L$ and on the log contour. Expand the correction by the inverse series through degree two. Taylor's integral remainder and the same displacement moments bound the discarded terms by $C'|F_L|^3$. A path that winds around the torus contributes at most a polynomial in $L$ times $e^{-cL}$ after summation. On a contractible closed path the magnetic phase depends only on its enclosed signed area. Thus the normalized finite diagonal trace has the local affine expansion of (1), with uniform cubic and exponentially small errors. The symmetric combination of $F_L$ and $-F_L$ divided by $F_L^2$ gives its second derivative. This also justifies the change of site row without taking an inverse of the massless fine Laplacian in infinite volume.

## From a 42-point sum to a bulk error

**PROVED, reduction to a uniform one-axis bound.** Set $R=7/2$ and $r=1/21$ in coarse momentum units. Suppose the vector and scalar flat inverse norms on $|\operatorname{Im}k_j|=\log R$ are at most $M_{v,N}$ and $M_{g,N}$ for all real components and that the interiors are free of poles. The bounds extend to $\sum|\operatorname{Im}k_i|<\log R$. Indeed one-axis Fourier decay first gives an analytic continuation there. The three-lines inequality then gives the same norm bound on the convex hull of the axial points. In midpoint frames one can use the common period $4\pi N$ for entries. The physical trace has period $2\pi$. On the smaller strip of width $\log R-r$, Cauchy's inequality gives $\|X_y\|\le 21 N M$ in fine momentum units.

Set $H_s=N^{-2}\|s\|_{\rm HS}$ on this strip. Cyclicity gives $\operatorname{tr}(X S_x X S_y X S_x X S_y)=\operatorname{tr}(X_y S_x X_y S_x)$. The cubic words can likewise use $X_y=-X S_y X$ once. Hilbert–Schmidt Cauchy–Schwarz now bounds the five signed words per fine site in (7) by
$$
 B=\sqrt{d/N^4}\,M H_E+
 M^2[H_M^2+4(21N)H_M H_x+2(21N)^2H_x^2+2(21N)H_{xy}H_x],
$$
where $d$ is the number of rows. In particular the price uses two powers of the inverse norm. The four-axis midpoint error for the complete charged trace is at most
$$
 \frac{64}{(7/2)^{42}-8}\sum_{N=3,9}( B_{v,N}+2B_{g,N} ).                \tag{8}
$$
This uses $e^2<8$ and four successive one-axis rules. The local $w$ term integrates exactly.

For the mixed Fourier rows, Parseval sums the squared folded stencil coefficients. In a residue class, majorize each absolute coefficient by its raw absolute value times $1+5|r_j|/(4N)$, where $r=2(v-u)$. The support has $|r_j|\le2N$, so convexity gives this upper bound on $R^{|r_j|/(2N)}$. Square after summing within each residue. Add the fine-block bound and count both mixed blocks. The [integer price calculation](../ym4d-weak-ladder/row1920_price.py) gave $H_x,H_{xy},H_M,H_E$ at most $(5,1,6,5)$ and $(5,1,6,6)$ for the three- and nine-cell vectors. For the corresponding scalars the ceilings were $(3,1,0,1)$ and $(3,1,1,2)$. With $M_{v,N}=10^6$, $M_{g,N}=300000$, (8) gives $0.001936756$. This price requires inverse bounds on the full contour. The continuous covers below test those bounds for every real angle.

The first direct residual test on the coarse matrix did not cover the upper momentum corner even with boxes of width $\pi/256$. The inverse estimate passed at the corner point. On the surrounding box the residual was too large. A second test uses the transverse axial covariance already bounded by row 1906. The numerical guard also stopped one 42-point run on high load. Complete nodes are preserved for restart.

### The flat contour matrices

**PROVED by hand, normalization.** By reflection and axis permutation put the imaginary shift in coordinate zero, of size $\log R$. The four real parts range over $[0,\pi]$. Write $h$ for the fine alias and $v_{ih}=2N\sin[(k_i+2\pi h_i)/(2N)]$. Put $A_h=\sum_i v_{ih}^2$. Use index zero for the central alias and set $v_i=v_{i0}$ and $A=A_0$. Write $w_{ih}=N^{-1}\sum_{s=-(N-1)/2}^{(N-1)/2}e^{is(k_i+2\pi h_i)/N}$ and $p_h=\prod_iw_{ih}$. The straight row in direction $i$ has entry $s_{ih}=(-1)^{h_i} w_{ih}p_h/N$. The changing site row has flat entry $p_h$. Let $\rho_h=p_h/p_0$ and $d_{ih}=v_i/v_{ih}$, with $d_{i0}=1$ when that coordinate has alias index zero. The squared ratio $\rho_h^2$ equals $\prod_i d_{ih}^2$. Define the regular high sums
$$
 b=\sum_{h\ne0}\rho_h^2/A_h,\qquad e_i=\sum_{h\ne0}\rho_h^2 d_{ih}^2/A_h .
$$
Scale the four low fine columns of the nine-row Schur complement by $N$, the four constraint coordinates by $1/(Ns_{i0})$, and the last coordinate by $1/p_0$. Apply the same scale to rows. The resulting complex symmetric matrix and its scalar counterpart are
$$
 K_v=\begin{pmatrix}AI&I&v\\ I&-\operatorname{diag}e&-bv\\ v^T&-bv^T&1\end{pmatrix},
 \qquad K_g=\begin{pmatrix}A&1\\1&-b\end{pmatrix}.                       \tag{9}
$$
For the scalar the external scale is $1/(Np_0)$. To check the vector's bottom diagonal, subtract the high root-gradient squares from one and use $\sum_h p_h^2=1$. The low remainder is $p_0^2$. The mixed coarse entries follow from $s_{ih}v_{ih}=2\sin(k_i/2)p_h/N$.

At every high alias $\operatorname{Re}A_h\ge7$. A real high coordinate costs at least $4N^2\sin^2(\pi/(2N))\ge9$. The complex shift costs at most $2N^2(\cosh((\log R)/N)-1)<2$. Also $|d_{ih}|\le1$, since $|\sin(x+iy)|^2=\sin^2 x+\sinh^2 y$. For the central window $\operatorname{Re}w_{i0}\ge w_{i0}(\operatorname{Re}k)\ge2/\pi$ by the centred cosine sum. Parseval on the shifted axis gives $\sum_h|p_h|^2\le\cosh(\log R)<2$. Thus $\sum|\rho_h|^2<75$. Finally $\sum_i|v_{ih}|^2\le\operatorname{Re}A_h+8N^2\sinh^2((\log R)/(2N))<\operatorname{Re}A_h+3.5$.

For each scaled lifting column of $J$ let $s_a$ bound its Euclidean norm. The first four have norm $N$. The next four have squared norms at most $|Ns_{i0}|^{-2}+N^2\sum_{h\ne0}|\rho_h d_{ih}/A_h|^2$. The root has squared norm at most $|p_0|^{-2}+N^2\sum_{h\ne0}|\rho_h|^2\sum_i|v_{ih}|^2/|A_h|^2$. The scalar second column has squared norm at most $|Np_0|^{-2}+N^2\sum_{h\ne0}|\rho_h/A_h|^2$. Except for the root, distinct vector columns have disjoint support. For the root use $|x+y|^2\le2(|x|^2+|y|^2)$. With $W=\operatorname{diag}(s_a)$ the full inverse norm is bounded by $N^2/7+2\|W K^{-1}W\|$ in both systems. Uniform choices for the last five vector entries of $W$ are $(15,15,15,15,37)$ at $N=9$ and $(11,11,11,11,14)$ at $N=3$. The scalar second entries can be 12 and 5, respectively. The cover also uses the same inequalities with the local low windows and high gap.

**PROVED, three tests for a box.** The first test eliminates the four pairs of coordinates with blocks $[A,1;1,-e_i]$. Write $q_i=(1+Ae_i)^{-1}$ and $w=1+Ab$. The final Schur complement is $w^2 D$, with $D=1-\sum e_i v_i^2 q_i$. Where $A\ne0$ also $AD=\sum v_i^2 q_i$. The off-diagonal lifting column before the last pivot has entries $(e_i-b)q_i v_i,wq_i v_i$. The triangle inequality on these two-by-two inverses and the last rank-one correction bounds $\|WK_v^{-1}W\|$. The scalar pivot has inverse $[b,1;1,-A]/w$.

The second test uses all nine rows. Given a point proposal $Y$, bound the entrywise complex moduli of $I-KY$ by $D_0$. The code checks a strictly positive matrix $C$ with $C\ge |Y|+C D_0$ and positive slack in every column. Summing its rows gives a strict positive supersolution for $D_0$, so its spectral radius is below one. The inverse series then gives $|K^{-1}|\le C$. The exchange of symmetric entries can only improve this bound.

The third test uses the transverse axial covariance $M(g)$ in row 1906 (8). Here $g=2-2\cos k_0$, $H=\operatorname{diag}(Ns_{i0})_{i\ne0}$ and $\Pi=[-v_\perp/v_0,\ I_3]$ acts on the four coarse coordinates. If $A\ne0$, eliminate the low fine block in (9). The four diagonals left are $-D'_i=-(1/A+e_i)$ and the root column is $-v(1/A+b)$. On the three transverse coordinates $\mathcal M=\Pi \operatorname{diag}(D'_i)\Pi^T$ satisfies $\mathcal M^{-1}=H M(g)^{-1}H$. Indeed the original diagonal covariance is $(Ns_{i0})^2D'_i$ and $(Ns_{i0})v_i=2\sin(k_i/2)p_0$. Eliminating direction zero from the original gradient row gives row 1906 (8).

On this contour $|g-2|\le53/14$ and $|g|\ge17/14$. The real pole comparison for the axial multiplier inverse in [row 1906, “a contour norm”](gap-weak-ladder-su2-astra62.md) gives
$$
 \|\mathcal M^{-1}\|\le(1+s) |w_{00}|^2
 \min\left[J_N\left(\prod_{i\ne0}w_{i0}\right)^2
                  \max_{i\ne0}w_{i0}^2,\ 
                 \tfrac32\left(\sum_{i\ne0}v_i^2+\tfrac92\right)\right],
 \quad
 s=\frac{53}{28}\max\!\left(2,\frac{4.08}{4.07-|\operatorname{Re}(g-2)|}\right).
$$
Here $J_3=113$ and $J_9=351$. For details, compare $M^{-1}(g)$ to its value at 2. Its residue weights in the difference from 2 are dominated by $s$ times their positive weights in $M^{-1}(3)-M^{-1}(1)$. For an exterior pole $\lambda$, $|\lambda-2|\ge163/40$. The ratio $|(\lambda-1)(\lambda-3)/((\lambda-2)(\lambda-g))|$ is bounded by $4.08/(4.07-|\operatorname{Re}(g-2)|)$. At zero the ratio is below two. Congruence by the real transverse windows preserves this positive weight comparison. At $g=2,3$, $M$ dominates its real diagonal covariance. Its inverse is at most $J_N$ by the Jensen bound of row 1906. Keeping just the central alias instead bounds the scaled inverse by $|w_{00}|^2(\sum_{\perp}v_i^2+9/2)/w_{00}(2\pi/3)^2$. The real denominator is greater than $2/3$. Both inequalities apply to the positive difference by dropping $M^{-1}(1)$.

For an explicit norm price let $j$ denote direction zero, $c=1/[v_j(1/A+b)]$. After the low elimination the transverse part of the inverse is a pullback of $-\mathcal M^{-1}$ by $(\Pi,-cD'_j\Pi e_j)$. The remaining block has only the mixed entry $-ce_j$ and the root diagonal $c^2D'_j$. The low lifting columns have weighted norms bounded by $L_i=(N^2/|A|^2+s_i^2)^{1/2}$ and $L_r=(s_r^2+N^2\sum|v_i|^2/|A|^2)^{1/2}$. Put $P=|v_\perp|/|v_j|$. The price for $\|WK_v^{-1}W\|$ is therefore
$$
 N^2/|A|+
 \|\mathcal M^{-1}\|(\max_i L_i\sqrt{1+P^2}+L_r |cD'_j|P)^2
 +2|c|L_jL_r+|c|\,|cD'_j|L_r^2.
$$
This test avoids division by an individual straight-row covariance. The original physical matrix can stay invertible where that covariance vanishes. A box is accepted when any full test gives both requested upper bounds.

**PROVED, no interior poles once the contour tests pass.** Use the periodic cell basis for the determinant, which is Laurent in the shifted phase. At transverse momentum zero its averaged scalar border has determinant equal up to sign to $\prod_h a_h$ times $\sum_h p_h^2/a_h$. Only the central transverse alias contributes to the last sum. The one-dimensional formula is $N^2/g-(N^2-1)/6$. Its fine low pole cancels, and its first positive zero is $6N^2/(N^2-1)>2+R+R^{-1}$. The other transverse fine masses have $N^2 a_\perp\ge9$ and no zero in this strip. The vector determinant divided by the square of the scalar determinant is the flat tree determinant times a nonzero constant by (2) and row 1906 (14). The tree is pole-free there by the prior axial proof. Thus both determinants have no zeros in $R^{-1}\le |e^{ik_j}|\le R$ at zero transverse momentum. Continuity along any transverse path preserves the annular zero count if both boundary circles stay free of zeros. Complex conjugation and reflection give the reciprocal circle. This proves the required condition on the interior.

**ARGUED, complete continuous cover.** For each $N$ the contour checker tested all 960 starting boxes after symmetry in the three real transverse coordinates. The checker bisected each failed box. Each accepted box encloses **all** its real angles on the complex contour. At nine the calculation accepted 5,823 leaves in 11,112 tests and returned ceilings 999535 and 33436 for the vector and scalar. At three it accepted 4,981 leaves in 9,319 tests and returned 99980 and 1003. The scalar fallback caps and vector caps in (8) exceed these values. Both cover runs finished with exit zero. [Cover and residual test](../ym4d-weak-ladder/row1920_contour.py) · [Directed complex boxes](../ym4d-weak-ladder/row1920_contour.c)

### Independent rational check of all five words

**ARGUED, exact finite check.** At the ternary antiperiodic corner $k_i=\pi$, the [spatial oracle](../ym4d-weak-ladder/row1920_cell_exact.py) builds the Wilson kinetic matrix from the six plaquettes at each site and $DD^*$ from the eight incident link ends. It strips the affine phase on each actual entry and takes its momentum moments in the spatial basis. It checks that the resulting flat fine block is four copies of the scalar Laplacian. For that Laplacian $L$, the polynomial $[1-\prod_{j\in\{4,7,10,13,16\}}(1-L/j)]/L$ is an inverse. Multiplication checks it exactly. The oracle then solves both full bordered matrices over the rationals and checks both products with their proposed inverses against the identity. It obtains the traces by ordinary matrix multiplication. The fine vertex construction, Fourier fold and cyclic-cut expansion used by the quadrature are absent from this data path. The two routes share the prescribed moving unit rows.

All ten rational word values lay inside their corresponding outward node intervals. For example, the vector $Myx$ word before its factor $-4$ was $-654784/115296615$. The ghost $MM$ and $Myx$ words were zero. Including the scalar sign and the ternary local site factor, the full ternary charged integrand at this corner was
$$
 -214634253630450657315607/322415549461991936632500 .
$$
This is a point check on both the sign and the normalization. The guard recorded nice 15, peak RSS 88,506,368 bytes and exit zero.

### A second rule using integer endpoints

**PROVED, a sharper real-axis comparison.** In the axial test one can retain sixteen positive aliases at each real sample $g=2,3$. In each coordinate take indices zero and $N-1$. For transverse $i$ let $d_i^{(g)}$ be the sum of $\rho_h^2d_{ih}^2/A_h$ over these sixteen entries, including the central entry with $d_{i0}=1$. All omitted terms are nonnegative. Thus, writing $w^{(g)}$ for the central longitudinal window at the real sample, the previous real sample bound may also use
$$
 |w_{00}|^2\left[\frac{1}{(w^{(2)})^2\min_i d_i^{(2)}}+
             \frac{s}{(w^{(3)})^2\min_i d_i^{(3)}}\right].
$$
The same residue comparison proves this price. It uses the actual anisotropy of the real samples and exact nonnegative mode weights.

**ARGUED, sharper cover.** This test gave vector and scalar ceilings of 70000 and 6121 at nine, with 55,293 accepted leaves in 112,915 box tests. At three the ceilings were 49994 and 991, with 6,109 leaves in 11,762 tests. For even size $m$, take $r=2/m$ in (8) and replace $21N$ by $mN/2$. At $m=36$ the sum of the four signed-sector norm prices, taking absolute values and counting the scalars twice, is 6950918888623340. The resulting full charged integration error is at most $0.011528495$. This is small enough for a decision if the finite sum lies in $[0.356688,0.458629]$, using row 1906's charged window.

The [integer evaluator](../ym4d-weak-ladder/row1920_dyadic.py) uses the exact midpoint Fourier transform and rounds interval endpoints outwards to multiples of $2^{-44}$. The [high-alias kernel](../ym4d-weak-ladder/row1920_dyadic.c) checks every narrowing of an integer product or sum. The remaining nine- and two-row interval products use arbitrary-precision integers. A floating candidate for an inverse is rounded to an arbitrary integer matrix. An exact residual with row sum below one certifies the resulting enclosure. The proof of that check does not require any accuracy from the candidate solver. The four-point integer rule gave $[0.453220445,0.453220642]$. It contains the separate centre-and-radius evaluation. The 36-point integer rule uses the same arithmetic at all 29,241 representatives.

The one-minute load reached 13.11 with 26,599 complete rows saved. The worker stopped on its internal load check. The sandbox rejected the guard's process-group signal. The restart used the identical table and producer signature after the load fell below eight.

## Replay and proof boundary

From the checkout root, this command runs the exact corner, an independent test of the Fourier tables, both continuous contour covers and both grid sizes. The default uses the 36-point integer rule. The driver prints its scratch directory. Pass that directory to `--work` to resume a grid after a guard stop.

```sh
lane=.claude/science/physics-loops/ym4d-hard-route-20261030
python3 -B "$lane/ym4d-weak-ladder/row1920_replay.py" --second
```

For a short replay, add `--saved` to the command. It reads the archived grid and cover tables, checks the order and multiplicities, and recomputes the integration price and final inclusion. The full command also regenerates the node enclosures and contour tests.

The [replay driver](../ym4d-weak-ladder/row1920_replay.py) acquires the machine-wide `numeric-lock` through `python3 scripts/lab_ops.py numeric-lock` at a checkout root. The sparse pin supplies the two lock helpers in `ym4d-strong-planar/lock-source`. When the root scripts are absent, the driver copies these two pinned files to `scripts` in a scratch checkout. It runs one numerical child at a time through the existing guard, sets the thread limits to one and stops on a one-minute load above eight, at 1.9 GB RSS or at the wall-clock limit. This run used the supplied helpers in a scratch Git root. The two copies were compared byte for byte with their sources in a sparse checkout of the pin. The 160-point fine-vertex check is optional for the full decision. Compile `row1920_fine.c` with `clang -std=c11 -O3 -ffp-model=strict -ffp-contract=off -dynamiclib` and run `row1920_fine.py 160 --corner --library LIB --table TABLE` under the same lease and guard.

The [Fourier transform](../ym4d-weak-ladder/row1920_transform.c) starts from integer jets in units of the two path denominators. Put $Q=2^{50}$. The real and imaginary parts of each root of unity are dyadics with error at most $1/Q$ by the rational Machin and Taylor enclosures in row 1906. First collect the true integer coefficients at each folded site, weighted by its rounded base phase. Divide toward zero. Apply four length-$N$ integer transforms and the fine link midpoint phase, rounding toward zero after each transform. If $W$ bounds the sum of the absolute normalized coefficients and $H$ is the number of nonzero raw entries, a bound on **each** final component error is
$$
 Q^{-1}\{16\lceil W\rceil+3[\min(H,N^4)+N^3+N^2+N+3]\}.
$$
Indeed a phase error has complex modulus at most $2/Q$. At most six phase factors multiply any raw entry. Their accumulated error is at most $[(1+2/Q)^6-1]W<16W/Q$. At each truncation the modulus error is at most $2/Q$. One output uses at most $\min(H,N^4)$ occupied initial sites, then $N^3,N^2,N,1,1$ intermediate quantities. Multiplication by all remaining approximate phases costs less than $3/2$ at each such error source. These bounds include the final phase at a half-link. The raw support contains at most three copies of a residue on each axis, so even the initial 128-bit product sum fits. All later transforms have at most eighteen signed products of a 64-bit component and a $Q$-unit phase per component. The integer reducer checks every conversion back to 64 bits. The exact parity test pairs a displacement with its negative. The output also checks that the unwanted imaginary component fits the stated error.

**PROVED by hand, a second way to check every Fourier root.** Let $P=4Nm$ and $D=2^{112}$. Find integers $0\le a<b<D$ with $bP\le4D$ for which the real parts of $(D+ia)^{P/2}$ and $(D+ib)^{P/2}$ have opposite strict signs, positive first. On this interval the argument of the power is $(P/2)\arctan(t)$ with $t$ between $a/D$ and $b/D$. It increases from a nonnegative value to at most $2<\pi$. Its only possible cosine zero is $\pi/2$. Hence $a/D<\tan(\pi/P)<b/D$. The functions $(1-t^2)/(1+t^2)$ and $2t/(1+t^2)$ are decreasing and increasing, respectively, on this interval. They give rational bounds for the real and imaginary parts of $e^{2\pi i/P}$. Multiply the resulting rectangle repeatedly, rounding each endpoint out to a multiple of $1/D$. Induction encloses every root. Comparing those rectangles with the actual $2^{-50}$ input table tests each entry independently of the Taylor series that produced it. The [root checker](../ym4d-weak-ladder/row1920_roots.py) can emit the sign and rectangle checks as closed Lean goals with `--emit-lean-roots DIR`.

**ARGUED, root checks completed.** The integer power test checked all 3,744 roots used by the two grid sizes. At periods 432, 1296, 504 and 1512, the largest component widths in units of $2^{-112}$ were 150306, 480012, 177735 and 563616, respectively. Every component lay within one $2^{-50}$ unit of its recorded centre. The guard recorded nice 15, peak RSS 35,487,744 bytes and exit zero.

Reflections preserve the midpoint trace. Exchanging the two active axes changes the sign of $M$ and interchanges $x,y$ in (7). The skew transpose in the cubic word changes its sign back. The other words are invariant by transposition and cyclicity. The two spectator axes may also be exchanged. Thus the full even tensor rule has $\binom{m/2+1}{2}^2$ representatives, of weights one, two or four on the positive orthant. The signed word endpoints in each row already contain their weights. The site correction is added once after division by $(m/2)^4\,10^9$.

The [three-cell cover receipt](../ym4d-weak-ladder/row1920-cover3.tsv.gz) and [nine-cell cover receipt](../ym4d-weak-ladder/row1920-cover9.tsv.gz) record every starting tile. Their respective uncompressed SHA-256 values are `e1f8f34790fc2c0efd2e3c08805abb02b82944276d469a9fa256b040c7055ed4` and `e599f8c188919cb6925be1bce235b20e011019173a3ff6537b5425b0f4225ee3`. The cover code reruns all descendant tests.

The [subdivision recorder](../ym4d-weak-ladder/row1920_leaves.py) saves each split axis and each accepted box with its test and two norm ceilings. Its geometry check constructs both physical half boxes, allows permutations of the three transverse axes and counts their mesh volumes. It must reach every recorded box and cover $1024^4$ mesh cells with multiplicity. Run the driver with `--leaf-receipts` to produce these records. The original 960-row receipts suffice to rerun the analytical tests.

For a kernel input for the geometry alone, the recorder accepts `--emit-lean-partition DIR`. Its [Lean partition checker](../ym4d-weak-ladder/Row1920Partition.lean) computes both children from the recorded axis at each split. At a leaf it checks the rectangle, the test label and the two ceilings used by the integration price. The inverse estimate for that rectangle remains a separate obligation.

**ARGUED, recorded partitions.** At three, 2,452 leaves passed the direct Schur test and 3,657 passed the axial test. At nine, the counts were 9,020 and 46,273. These two tests cover every accepted leaf. The positive-matrix residual fallback can be omitted when checking the recorded partition. Each partition covers $1,099,511,627,776=1024^4$ unit mesh cells. At three the direct and axial ceiling pairs were $(49976,991)$ and $(49994,466)$. At nine they were $(69997,6121)$ and $(70000,1707)$. [Every three-cell split and leaf](../ym4d-weak-ladder/row1920-leaves3.tsv.gz) · [Every nine-cell split and leaf](../ym4d-weak-ladder/row1920-leaves9.tsv.gz)

A second pass read the recorded leaves and repeated only their stated direct or axial test. It verified all 6,109 and 55,293 ceiling pairs. Both workers ran at nice 15 and exited zero. Their peak RSS values were 38,453,248 and 110,542,848 bytes. The same pass emitted one closed partition goal for each of the 960 starting boxes at each depth. Use `--saved --second --leaf-receipts` on the driver to repeat both table tallies and all accepted contour tests.

The second grid stores a binary64 centre and a nonnegative radius. For an inner product of length $n$ it puts $(16n+32)2^{-52}$ times the absolute product sum into the radius. It inflates the positive radius sum by the same factor plus one. For at most $2n$ correctly rounded operations in a dot product, the usual product of the roundoff factors gives $\gamma_{2n}=2nu/(1-2nu)$, $u=2^{-53}$. The stated factor covers this error and rounding of the positive radius operations at the lengths used here. A floor of $2^{-1000}$ covers subnormal absolute errors. The implementation moves each final endpoint one representable number outward and reads it as an exact dyadic rational. Its inverse candidates are checked with residual bounds. [Interval operations](../ym4d-weak-ladder/row1920_vector.py) · [Second grid](../ym4d-weak-ladder/row1920_regular.py)

**ARGUED, computational trust.** The integer node rule uses exact path integers, dyadic enclosures, C 128-bit products and Python arbitrary-precision integers. Its inverse proposal carries no evidentiary weight until its integer residual passes. The separate 42-point rule uses outward component error bounds for IEEE binary64 sums, products and binary64 dot products. Both rules use the same contour cover. Its accepted tests use strict C directed rounding, outward rational-to-binary64 endpoints and exact rational trigonometric remainder bounds. The neutral interval retains the separate exact-integer and quadrature obligations of row 1906. A SHA-256 identifies data and does not validate an inequality. The [independent tally](../ym4d-weak-ladder/row1920_tally.py) checks the grid order, weights, sums, tail, neutral addition and both window edges. Its optional `--emit-lean-tally DIR` emits closed `by decide` goals for grid bookkeeping and interval assembly. A full kernel proof must also check the input enclosures for the angular rows and contour boxes. The compiler named in the lane's [Lean receipt](../lean/ring/RECEIPT.md) was absent, and no `lean` or `lake` command was available on PATH. No numerical result here has a Lean kernel receipt.

The [standalone final arithmetic](../ym4d-weak-ladder/Row1920Arithmetic.lean) encodes the sector prices, the five recorded word sums, both outward roundings and the stronger rational edge test. It imports only `Init` and requests `by decide`, with `#print axioms` for each result. This source has not been run in Lean. Its inputs still require the node and cover checks described above.

The external run used arm64 macOS, Python 3.13.5, NumPy 2.4.4 and Apple Clang 21.0.0 (`clang-2100.4.1.1`). The contour library used `-ffp-model=strict -ffp-contract=off`. The final saved-table replay built that library afresh, reproduced both grid enclosures and repeated every accepted contour test. The guard measured effective nice 15. The replay released the shared lock and exited zero.

## Completed enclosures

**ARGUED, full bulk comparison.** The charged column includes the moving vector border, the scalar determinant with coefficient $-2$, and the exact site correction $-8/59049$. Add row 1906's neutral interval $[0.000487564,0.000487703]$ once. All displayed interval endpoints round outwards. [Neutral bulk enclosure, lines 334–353](gap-weak-ladder-su2-astra62.md#projected-calculation-of-the-charged-trace)

| Grid | Representatives | Charged finite rule | Charged integration error at most | Charged bulk | Complete SU(2) bulk |
|---|---:|---|---:|---|---|
| 36, integer intervals | 29,241 | $[0.452935179,0.452935412]$ | $0.011528495$ | $[0.441406684,0.464463907]$ | **$[0.441894248,0.464951610]$** |
| 42, separate interval evaluator | 53,361 | $[0.452935264,0.452935326]$ | $0.000008515$ | $[0.452926750,0.452943841]$ | **$[0.453414314,0.453431544]$** |

The following sums include the signs, coefficients and symmetry weights of all five words in (7).

| Word | Size 36 lower | Size 36 upper | Size 42 lower | Size 42 upper |
|---|---:|---:|---:|---:|
| $E$ | 1680903986028 | 1680905176367 | 3114082871632 | 3114083568908 |
| $MM$ | 49920744812731 | 49920747239219 | 92484344419903 | 92484345762283 |
| $-4Myx$ | 343302884399 | 343313085033 | 636018043577 | 636022811483 |
| $2xyxy$ | -3936377529537 | -3936368997269 | -7292619434563 | -7292615511402 |
| $-2tyx$ | -447028554357 | -447026473478 | -828174207477 | -828173109440 |

At size 36, the sum before the site correction is $[47561545599264,47561570029872]/104976000000000$. The rational tests place the lower window edge in $[0.345646557,0.345646558]$ and the upper edge in $[0.470646557,0.470646558]$. The unrounded 36-point enclosure clears those edges by at least $0.096247691$ and $0.005694947$. The last grid segment finished at nice 15 with peak RSS 164,233,216 bytes. The separate tally finished at nice 15 with peak RSS 38,223,872 bytes. Both exited zero. [All 36-point rows](../ym4d-weak-ladder/row1920-integer36.tsv.gz)

The primary table has data-only SHA-256 `a8f0ea3c2e6308732133e284f7a00b5ebcdcc379265d561c295d834340d4d56c`. Its uncompressed SHA-256 including the producer header is `06c1e144b2834278a78bc9c9ea1be98bc9c0412ccf9627c09c641a6088d4f6d5`. The header fingerprints the source and compiled kernels for that run.

At size 42, the sum before the site correction is $[88113651693072,88113663521832]/194481000000000$. The four-sector contour price is $9437356919770460$. The full unrounded interval clears the two test edges by at least $0.107767756$ and $0.017215013$. The two rules share the affine formula and contour argument. They use different nodes and separate interval contractions. The 42-point worker resumed from 42,897 complete rows after a load stop. The final segment had peak RSS 200,163,328 bytes and its tally had peak RSS 50,921,472 bytes. Both finished at nice 15 with exit zero. [All 42-point rows](../ym4d-weak-ladder/row1920-average42.tsv.gz)

The 42-point table has data-only SHA-256 `d45f4ff9a01f6eeabdf9971c409e62dab140a49d4d55e92a3920856088ebcf92`. Its uncompressed SHA-256 including the producer header is `99e175f94a3e7fd2b5c721d47fc7a2a805fe7133a4a185f55ee108f6c8b2d947`.

### A coarser sufficient test for the 42-point rule

**PROVED, conditional implication.** Suppose the charged finite rule lies in $[0.4529,0.4530]$. The earlier contour bound $0.001936756$ then puts the bulk charged term in $[0.450963244,0.454936756]$. Use the three-cell neutral input above and its hand lower bound. The complete SU(2) result then lies in $[0.395407688,0.468072756]$. The same elementary estimates for $c$ give the stronger lower bound $c>13/32$, since $32\cdot11\cdot263\cdot49>13\cdot240\cdot3\cdot484$. Hence $c+1/16>15/32=0.46875$. The lower edge is less than $0.3575$. This enclosure suffices for a pass. This route uses the older three-cell neutral bound and the first continuous covers, which needed 4,981 and 5,823 accepted boxes. The completed 42-point charged interval meets the finite premise of this test. The finer neutral interval and cover give the sharper endpoints in the main table.

The first cover used vector and scalar admission caps of 100000 and 30000 at three, and 1000000 and 300000 at nine. The current checker can rerun these caps. Its extra sixteen-alias test may accept a larger box. [First three-cell receipt](../ym4d-weak-ladder/row1920-loose-cover3.tsv.gz) · [First nine-cell receipt](../ym4d-weak-ladder/row1920-loose-cover9.tsv.gz)

## Ladder update

**CITED.** Row 1906's entry enclosure is $[0.758187368,0.790770219]$. It fits the entry window centred at $c+100/243$. In the small-angle tests of the middle-session check, the cell threshold from Theorem 3.1 is about $2.7/s^2$. It leaves the CURV-L design price $25/s^2$ open. [Middle-session check, §1c](gap-middle-agy-check-opus.md)

**ARGUED.** Both complete bulk enclosures lie inside the CURV-L depth-one window. The open computation step under GOAL is a Lean kernel check of the charged nodes, the integration bound and a sufficient neutral input. The extension from this fixed depth to the later ladder steps remains open.

RESULT: ARGUED PASS for the SU(2) depth-one bulk window, with full enclosure [0.453414314, 0.453431544]. The PROVED decision remains open under the Lean kernel rule.

# Row 2307 · Does bounded pressure defect bound a Wilson cube's slow levels?

**PROVED (hand).** A bounded pressure defect at one fixed physical side bounds the number of slow excited levels on the calibrated SU(2) cube, including every electric-flux sector. Two derivations give the factor $1/8$ in the exponent. The second uses a spatial cover and a local reflection inequality. The calibrated conclusion remains conditional on the anchor for the chosen data. This is a finite-volume input to the [Jaffe–Witten problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).

**Record.** OpenAI Codex, independent check of row 2300 at `d7b6b1a77d593fac10909948b478d96021f77dd0`. Row 2299's anchor is under separate review. The [lane ledger][ledger] identifies rows 2282, 2299, 2300 and 2307 at lines 2365, 2382–2383 and 2390.

**Notation.** The mesh is $a=L^{-k}$, the side in lattice units is $D=rL^k$, and $\beta_k=\mathrm{betaAt}(L,M,k,g_0)$. For an integral dilation $b$ write $\Phi_b(s)=b^4 F(s^4)-F((bs)^4)$, with $F=\log Z_\beta$ and $s^4$ denoting four periods $s$. On a spatial box $B$, $N^T(E)$ counts positive excited eigenvalues $\lambda_i$ with $-D\log(\lambda_i/\lambda_0)\le E$. The truncated count $\widetilde N(E)$ uses $u_i=\widetilde\lambda_i/\widetilde\lambda_0$ in the same definition. Both count multiplicities and omit just the vacuum. The cube has $\widetilde N_k(E)=N_{0,k}(E)$ in row 2282.

## Falsifiers recorded before computation

- For the cutoff bound, a false denominator-cleared comparison for the slope or the Poisson base would invalidate that choice of constants. For any Taylor or trigonometric bounds used to certify the constants, a false rational endpoint or incorrect series remainder sign would invalidate that certificate.
- For the weighted sum or the envelope, a noncancelling intermediate coefficient, an incorrectly identified spatial shape, or a wrong weight on the selected time step would invalidate the claimed exponent. Any finite arithmetic used for these identities will be recorded with its exact domain.
- For a second proof, an uncontrolled gluing of spatial faces or a moment inequality in the wrong direction would leave the independent method open. A solvable-model match cannot discharge it.
- For counts and projectors, an admitted eigenvalue exactly at the threshold lost by a strict inequality, a terminal degeneracy split by a purported spectral projection, or a half-slab square without the required adjoint would require a correction.
- For the proposed tests, a sequence satisfying the stated hypothesis with a different rescaled-energy limit would falsify the claimed inference. An odd sector unseen by an observable tests visibility. Its invisibility alone cannot locate a transfer eigenvalue.

## C1. Theorem A — HOLDS

**PROVED (hand).** Write $F(\mathbf n)=\log Z_\beta(\mathbf n)$, with the *same* finite $\beta\geq0$ in every partition function. Give each spatial link of $B$ one copy of SU(2) with Haar probability. Let $A$ multiply by the square root of the product of the spatial weights and $P$ average over independent vertex gauges. In temporal gauge a bond joining two successive slices has kernel $w(u\cdot v)$, where $u,v$ are unit quaternions and $w(x)=e^{-\beta(1-x)}$. Expand
$$
 w(u\cdot v)=e^{-2\beta}\sum_{n\ge0}\frac{\beta^n}{n!}
       \langle(1,u)^{\otimes n},(1,v)^{\otimes n}\rangle .
$$
Tensor the resulting feature maps over the spatial links. The squared norm of the product feature at every field equals the diagonal electric weight, one. Integration against Haar therefore defines a Hilbert–Schmidt feature operator. The electric operator $K$ is its Gram operator. Integration over temporal links averages the relative vertex rotations, giving $T=A P K P A$. Here $K$ commutes with the simultaneous gauge action. Thus $T$ is positive semidefinite, self-adjoint and trace class. It has a continuous, everywhere strictly positive integral kernel. For $\beta=0$ it has rank one.

**PROVED (hand).** The cyclic integral of $t$ copies of that kernel supplies every temporal plaquette and joins the two halves of every spatial weight. It is the periodic integral with $t$ layers, including repeated edges when $t=1,2$ in the usual oriented plaquette convention. For $t=1$, the identity of the trace with the diagonal integral follows by the squared Hilbert–Schmidt norm of the gauge-averaged, spatially weighted feature map. For $t\ge2$, trace the product of two Hilbert–Schmidt kernels and compose the remaining kernels by integration. Thus $Z(B\times t)=\operatorname{Tr}T_B^t$ for all integers $t\ge1$. Projecting vertex gauges keeps the entire physical Hilbert space. The three independent centre-plane flips commute with $T$ because simultaneous flips on the two boundary slices preserve each plaquette weight. Their eight character spaces exhaust the physical space, and the untwisted trace includes each with multiplicity. Relabelling coordinates, and inverting a link if its orientation reverses, preserves product Haar and the isotropic plaquette weight. Each coordinate can serve as time.

**CITED (record and domains).** Row 2300 cites GL8 through row 2214. Row 2080 names SA outline GL3 (character positivity) and GL8 (periodic trace). Row 2282 provides the feature and sewing argument, including the $t=1$ diagonal. The repository's named Lean identification assumes $\beta>0$, valid spatial periods and $t\ge3$. The hand argument above supplies the extra cases. See [row 2300][w2300] lines 175–201, [row 2214][w2214] lines 21–29, [row 2080][w2080] line 13, [row 2282][w2282] lines 103–116 and [Assembly.lean][assembly] lines 18–38. For the original transfer construction, see [Lüscher](https://doi.org/10.1007/BF01614090).

**PROVED (hand).** Put $v_a=(\lambda_a/\lambda_0)^t$, including all multiplicities, $v_0=1$, and $M=\sum_a v_a=1+\theta_B(t)$. Then
$$
  2F(B,t)-F(B,2t)=\log\frac{M^2}{\sum_a v_a^2}\ \ge\ \log M\ \ge 0
$$
since $0\le v_a\le1$. Let $x_i$ have its first $i$ periods $2D$ and the others $D$. In $\sum_{i=1}^4 2^{4-i}[2F(x_{i-1})-F(x_i)]$ each interior value cancels, leaving $16F(x_0)-F(x_4)=\Phi_2(D)$. At step $i$ the period being changed is still $D$. Deleting that coordinate leaves $i-1$ long and $4-i$ short spatial periods, precisely $B_{i-1}$. Therefore
$$
 \sum_{j=0}^3 2^{3-j}\log(1+\theta_{B_j}(D))\le\Phi_2(D).
$$
Each excited level of energy $-D\log(\lambda_a/\lambda_0)\le E$ contributes at least $e^{-E}$. Discarding the other nonnegative terms gives (A2) on each shape, $N^T_{B_j}(E)\le e^E(\exp[\Phi_2(D)/2^{3-j}]-1)$, for every integer $D\ge3$ and every $E\ge0$.

## C2. Independent cube count — HOLDS

**PROVED (hand, spatial reflection of local weights on an eight-sheet cover).** For even $D\ge4$ and any integral time $t\ge1$, one has the following bound by integration on a *fixed* spatial $D$-torus.
$$
       Z_\beta((2D)^3\times t)\ \le\ Z_\beta(D^3\times t)^8.                 \tag{1}
$$
Row 2299, Lemma S, obtains (1) from three spatial transfer traces. The following proof compares the Wilson integrands. See [row 2299][w2299] lines 258–279.

1. Project the large spatial torus modulo $D$ in each direction, leaving time untouched. Each base link has eight lifts. Label these separately at each positive link and integrate eight independent Haar variables there. The choice of labels on different links need not agree. A lifted plaquette uses the four variables selected by the actual lift of its boundary. This reproduces the large partition function exactly, including plaquettes across the periodic cuts.
2. Cut the base spatial torus at the *vertices* of coordinates $0,D/2$ in every direction. This gives eight closed spatial blocks, indexed by three bits, extending through the whole time circle. Every plaquette lies in at least one block. Give each block the product of all the lifted weights above its plaquettes, raising a weight shared by $s$ blocks to $1/s$. Call the resulting local functions $f_b$. Their product under the original product Haar measure has integral $Z_\beta((2D)^3\times t)$.
3. For any such nonnegative block functions on the base, let $I_b$ be the integral obtained by reflecting just $f_b$ into all eight positions. Reflection keeps the sheet labels, permutes links and inverts their group values on orientation reversal. Then
   $$
       \int \prod_b f_b\ \le\ \prod_b I_b^{1/8}.                           \tag{2}
   $$
   To prove this chessboard inequality, condition on the links lying in the two cuts $x_i=0,D/2$ for one bit $i$. They are the tangent links fixed by that reflection. The interiors of the two halves now use disjoint independent variables. If $g_0,g_1$ are their conditional integrals, Cauchy–Schwarz bounds $\int g_0g_1$ by $(\int g_0^2\int g_1^2)^{1/2}$. Each square is the integral with one half copied onto the other by $x_i\mapsto -x_i\pmod D$, since the reflected interior has the same Haar law and the same boundary links. Apply this algebraic inequality to the second and third bits at every leaf. The reflections commute, so a final leaf contains reflected copies of one original block. Each leaf has exponent $1/8$. This proves (2) also for inhomogeneous block functions.
4. Evaluate a leaf **including its seams**. The restriction of the spatial cover to a closed half-side block times the time circle is trivial because the spatial block lifts to eight disjoint translates and time has no sheet permutation. On this single block, independent permutations of the eight labels on each link therefore turn $f_b$ into a product of eight ordinary single-sheet block weights. On the reflected tiling use the permutation of the folded reference link. A link shared by several blocks folds to the same reference link from each of them. The relabellings consequently agree there and commute with orientation inversion. They preserve Haar. The mirrored plaquettes carry the same weight because the real half-trace is invariant under reversing a plaquette. The fractional powers restore one copy of every plaquette on each sheet. Thus **every** $I_b=Z_\beta(D^3\times t)^8$. Equation (2) gives (1). The same argument works for *any* finite spatial cover of this base with $m$ sheets and untwisted time, giving $Z_{\rm cover}\le Z_{\rm base}^{\,m}$. Only trivialization on each spatial half-block was used. For instance, one may use two sheets with the same transposition on windings in directions one and two. Its spatial period lattice is $D\{v\in\mathbb Z^3:v_1+v_2\text{ even}\}$, a sheared torus. Thus (2) is a local integral comparison even for a cover with no rectangular one-axis doubling description. In (1) its Cauchy–Schwarz steps also act on block functions on one fixed torus.

**PROVED (hand, count).** Set $t=2D$, $w_a=(\lambda_a/\lambda_0)^D$ on the small cube, and $p_a=w_a/\sum w_a$. Equation (1) gives $\sum p_a^2=Z(D^3\times 2D)/Z(D^4)^2\ge e^{-\Phi_2(D)/8}$. Since $\sum p_a^2\le\max p_a=p_0$, we recover exactly
$$
 N^T(E)\le e^E\big(e^{\Phi_2(D)/8}-1\big).
$$
All calibrated sides are even. Theorem A additionally covers odd $D$.

**PROVED (hand, an alternative spectral bound).** There is also a count using the spread *within the counted levels*. Write $c=e^{-E}$ and $h=1+N^T(E)$. In the head $w_a\in[c,1]$. Appending a nonnegative weight at most the smallest head weight can only decrease the collision probability. With current sums $A=\sum w$, $B=\sum w^2$, the appended $x$ obeys $x\le B/A$, giving $(B+x^2)/(A+x)^2\le B/A^2$. Use descending order and then trace convergence. If $m$ is the head mean, the head second moment is at most $(1+c)m-c$, by $(w-c)(w-1)\le0$. The inequality $((1+c)m-2c)^2\ge0$ bounds the head collision probability by $(1+c)^2/(4ch)$. Hence
$$
 N^T(E)\le \cosh^2(E/2)\,e^{\Phi_2(D)/8}-1 .
$$
One may take the smaller bound. The first vanishes at zero defect. For $E>0$ the second has the smaller coefficient of $e^{\Phi_2/8}$. Both control an arbitrary bounded defect at one fixed threshold.

## C3. Lemma 1 — HOLDS

**PROVED (hand, (i)).** For $q=\lceil\log^2(D+1)\rceil$ and $x\in[-1,1]$, set $\mu=\beta(1+x)$. This is the degree $q_0$ of (9)–(11). Row 2282 uses $D^2$ for its separate estimate (7). The retained plaquette weight is $s_q(x)=e^{-2\beta}\sum_{n=0}^q[\beta(1+x)]^n/n!$. Dividing by $w(x)$ gives $e^{-\mu}\sum_{n=0}^q\mu^n/n!$. Its derivative is $-e^{-\mu}\mu^q/q!$, so the ratio lies in $[1-p_q,1]$, where $p_q=\Pr(\operatorname{Pois}(2\beta)>q)$. This includes $\beta=0$ and both endpoints. The product kernel uses $m=3D^3$ temporal factors and $m$ spatial half-factors at *each* end. Their lower factors multiply to $(1-p_q)^{m+m}=d_q>0$. The temporal-link integral and the vertex-gauge integrals have positive measures and the spatial factors are gauge invariant. Thus, pointwise in the two slice fields,
$$
       0\le (T-\widetilde T)(x,y)\le (1-d_q)\,T(x,y).
$$
The finite electric Gram expansion with truncated spatial half-weights gives a self-adjoint positive semidefinite $\widetilde T$ of finite rank. For any complex $f$, pointwise domination gives $|(T-\widetilde T)f|\le\epsilon T|f|$ with $\epsilon=1-d_q$, hence $\|T-\widetilde T\|\le\epsilon\lambda_0$. Applying the same norm argument to $\widetilde T(x,y)\le T(x,y)$, and the min–max perturbation inequality to each ordered slot (zero-pad the finite rank), yields
$$
  |\widetilde\lambda_a-\lambda_a|\le\epsilon\lambda_0,\qquad
  (1-\epsilon)\lambda_0\le\widetilde\lambda_0\le\lambda_0 .
$$
All comparisons between two *kernels* in this argument are pointwise. The norm proof requires no quadratic-form order between the two fully weighted operators. See [row 2282][w2282] lines 83–88, 103–116, 150–167 and [row 2300][w2300] lines 67–88, 95–112.

**PROVED (hand, (ii)–(iii)).** Set $X=\widetilde T/\widetilde\lambda_0$, $Y=T/\lambda_0$. Subtract at the common denominator $\widetilde\lambda_0$, then change the denominator of $T$. The two norm costs are each at most $\epsilon/(1-\epsilon)$. The telescoping identity for $X^n-Y^n$ has $n$ summands $X^i(X-Y)Y^{n-1-i}$ of at most that summed norm. Thus $\|X^n-Y^n\|\le 2n\epsilon/(1-\epsilon)$ for every integer $n\ge1$, including noncommuting transfers.

For $E\ge0$ let $z=e^{-E/D}$. Assume $4\epsilon/z\le1$. From $u_a\ge z$ we get $\lambda_a/\lambda_0\ge(1-\epsilon)z-\epsilon\ge z(1-2\epsilon/z)>0$. Conversely $\lambda_a/\lambda_0\ge z$ gives $u_a\ge z-\epsilon=z(1-\epsilon/z)>0$ by the upper bound on the truncated vacuum. For $0\le y\le1/2$, integration of $1/(1-y)$ gives $-\log(1-y)\le2y$. Both sets of indices therefore pass the other transfer's closed threshold $E+\eta$, where $\eta=4D\epsilon e^{E/D}$. Multiplicities and equality at the original threshold are preserved in these implications. They do not assert equality of the two counts at the *same* threshold.

**CITED and PROVED (quantifier in (iv)).** In [PurIo.lean][pur] lines 345–356, `coupling_limits_at_offset` assumes coupling conditions, a strictly increasing first-passage sequence, a fixed offset and first passages at the original `betaAt`. Lines 355–361 alone do not select a subsequence. The theorem at lines 389–405, proved through line 464, puts **every infinite** $A\subset\mathbb N$ *inside* `FixedObservableLimit`, after the choice of the admitted $L,M,\delta$ and $0<g_0<\delta$. It supplies a strictly increasing $K_j\in A$ on which $\beta_{K_j}/(K_j\log L)\to11/(3\pi^2)$. The outer order is $\exists L_0,\ \forall L$ odd sufficiently large, $\exists M,\delta>0$, with the reference-torus condition, and then all such $g_0$. The theorem makes no claim about arbitrary independently chosen $M$. The coupling is $(\mathrm{renormalizedBareCoupling}^2)^{-1}$. [SA definition of the outer quantifier, lines 57–64](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/FixedObservableContinuum.lean#L57-L64). See also [Stage0.lean][stage] line 151.

**PROVED (hand, (iv)).** An infinite bad set with $\beta_k>(38/100)\log D$ would contain such a subsequence. Since $\log D=k\log L+\log r\ge k\log L$, its limiting slope would be at least $38/100$, contradicting $11/(3\pi^2)<38/100$. In fact the every-infinite-set property implies convergence of the full sequence for these data, by the same argument on the complement of any neighborhood of the limit. No rate or effective first good cutoff follows. For $\lambda=2\beta>0$ and $m'=q+1>\lambda$, exponential Markov with parameter $\log(m'/\lambda)$ gives
$$
 p_q\le e^{-\lambda}(e\lambda/m')^{m'}\le(e\lambda/m')^{m'} .
$$
At zero mean the tail vanishes. Eventually $q+1\ge(\log D)^2$, $q+1>2\beta$, and $2e\beta/(q+1)\le 2.1/\log D<1$. Bernoulli's inequality gives $\epsilon\le2mp_q$, so
$$
 D\epsilon\le6D^4(2.1/\log D)^{(\log D)^2}=o(D^{-A})\qquad(A>0).
$$
Indeed the logarithm after multiplying by $D^A$ is bounded by $\log 6+(4+A)\log D-(\log D)^2\log(\log D/2.1)\to-\infty$. For every fixed finite $E$, the sandwich hypothesis holds eventually and its $\eta$ has the same superpolynomial decay. The elementary real-constant bounds and their exact arithmetic certificates are given below.

## C4. Corollary A and composition with the anchor — HOLDS WITH CORRECTION

**PROVED (hand).** For any fixed admitted data and $r\in8\mathbb N_{>0}$, on each cutoff passing the C3 sandwich,
$$
 \widetilde N_k(E)\le N^T_k(E+\eta_k)
 \le e^{E+\eta_k}\big(\exp[\Phi_2(rL^k;\beta_k)/8]-1\big).
$$
In particular, fix $E=1$. If $\Phi_2\le S<\infty$ on an infinite $K$, discard its finite initial segment until $\eta_k\le1$. The integer bound is $C=\lfloor e^2(e^{S/8}-1)\rfloor$. Since $\Phi_2\ge0$, this is nonnegative. It is zero whenever $S<8\log(1+e^{-2})$. Equality makes the displayed floor one, although taking $\eta_k<1$ gives zero even there. An infinite set stays infinite after the discard. If every member of the original set must be kept, one can enlarge $C$ by the finite maximum of the discarded counts. The input is boundedness of the *raw* defect, without a smallness requirement. See [row 2300][w2300] lines 205–212 and [row 2282][w2282] lines 175–192.

**PROVED (hand, a direct check for the specified truncated matrix).** The spatial reflection proof in C2 also applies to the positive plaquette factors $s_q$. Their finite Gram expansion gives the positive time transfer needed for the collision estimate. Fix the *same* degree $q=q(D)$ on both tori and denote their truncated defect by $\widetilde\Phi_2$. There are six plaquettes per site. Integrating the pointwise plaquette bounds with Haar gives $\widetilde Z(D^4)\le Z(D^4)$ and $\widetilde Z((2D)^4)\ge(1-p_q)^{6(2D)^4}Z((2D)^4)$. Therefore at any even $D$ in C2's range and any $E\ge0$,
$$
 \widetilde N(E)\le e^E\big(\exp[\widetilde\Phi_2/8]-1\big)
 \le e^E\left(\exp\{[\Phi_2-6(2D)^4\log(1-p_q)]/8\}-1\right).
$$
Under the logarithmic growth in C3 or the run-table estimate below, $D^4[-\log(1-p_q)]\to0$, since $-\log(1-p_q)\le p_q/(1-p_q)$. This verifies boundedness at the literal threshold of (11) directly from plaquette integrals, independently of eigenvalue perturbation.

**CITED (row 2299, conditional input).** For each sufficiently large odd $L$, that row selects $M,\delta$ by its strengthened root construction. Fix $0<g_0<\delta$. It claims constants $n_*,S_0,k_0$ with $\Phi_2(nL^k;\beta_k)\le S_0 n^4$ for *every* integral $L\mid n,\ n\ge n_*$, and *all* $k\ge k_0$. Take any fixed positive $r$ with $8\mid r,\ L\mid r,\ r\ge n_*$. As $L$ is odd, these are the sufficiently large multiples of $8L$. Then $S=S_0r^4$ is independent of $k$. There is no requirement that $r=8$, or that $C$ be uniform over $r,L,M,g_0$. See [row 2299][w2299] lines 207–218, 229–250, 288–316.

**PROVED (hand, the witness issue).** Two existential choices of $M,\delta$ need not coincide. There is a direct way to obtain the cutoff *loss needed for the count* on row 2299's own trajectory. Conditional on that row's proof, use its fixed run table and terminal bound $x_k\le W'$ in steps 4–5. At cutoff $k$, write $x_i$ for the flow at level $i\le k$. The flow starts at $\beta_k$ by its defining time-zero clause. Step 4's floor bound supplies the hypothesis `Run` through each $i<k$, so the release's `abs_flow_step_le` gives $|x_{i+1}-x_i|\le2T.B$ for each $i<k$, with one fixed table constant. Hence $\beta_k\le W'+2kT.B=O(\log D)$. The Chernoff proof in C3 with any fixed numerator in place of $2.1$ still yields $D\epsilon=o(D^{-A})$. This joins the truncation to the actual anchor witnesses without assuming they are the independently selected witnesses of the sharp SA slope. The specific constant $2.1$ in C3 remains attached to the slope-admitted data. See [row 2299][w2299] lines 229–248, [the initial flow, lines 9–12](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/FlowOfTheExpansion.lean#L9-L12), [SA root and tuning conditions, lines 9–22](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/ContinuumLimit/ReferenceRoots.lean#L9-L22), [per-step bound, lines 108–112, and flow identification, lines 148–153](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/ContinuumLimit/RunAboveTheFloor.lean#L108-L153).

**CHECKED (scope of the composition).** On row 2299's data, *if its anchor construction holds*, this is exactly the matrix, threshold, side and infinite-cutoff assertion (11). The cofinite conclusion is stronger in the cutoff variable. As an assertion for **any prescribed** data previously admitted by a different SA existence theorem, the quantification is weaker. Row 2299 itself labels identification with a continuum-limit witness selection ARGUED. A common construction can request the volume predicate with the other table predicates and choose a root height at least every required floor. Previously returned existential witnesses can differ. This check does not certify row 2299's volume or no-escape argument. See [PurIo.lean][pur] lines 405–421, [row 2299][w2299] lines 305–318 and [the release's continuum witness selection, lines 71–101, 157–166](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/FixedObservableContinuum.lean#L71-L101).

## C5. Lemma 2 — HOLDS WITH CORRECTION

**PROVED (hand, min–max and converse).** Put $A=(\widetilde T/\widetilde\lambda_0)^D$, and define $H_{\ge}=\operatorname{ran}{\bf1}_{[e^{-1},1]}(A)$. If $\dim H_{\ge}>R=\operatorname{rank}Q$, then $Q|_{H_{\ge}}$ has a nonzero kernel vector $v$. Its Rayleigh quotient is at least $e^{-1}$. On $\ker Q$ that quotient is bounded above by
$\|A^{1/2}(I-Q)\|^2=\|(I-Q)A(I-Q)\|\le\|A(I-Q)\|$.
The strict test in (a) is therefore sufficient for $\dim H_{\ge}\le R$, or $\widetilde N(1)\le R-1$. Commutation is unnecessary. Conversely, take $C$ integral (or first take its floor) and use the spectral projection onto $H_{\ge}$. It has rank $1+\widetilde N(1)\le C+1$ and the complementary norm is strictly below $e^{-1}$, since $A$ has finite rank. An **exact** rank $C+1$ may be obtained by extending with orthonormal eigenvectors, including vectors in the zero eigenspace if needed on this slice. When the final chosen index splits a degenerate eigenspace, that extension commutes with $A$ but is not its Borel spectral projection for a set of eigenvalues. For example, with eigenvalues $1,s,s$, $0<s<e^{-1}$ and $C=1$, a projection onto the vacuum plus one vector in the doublet splits that doublet. Thus the bounded-rank equivalence survives the wording of (b).

**PROVED (hand, vacuum and half-slab).** The truncated one-layer kernel is continuous and strictly positive on a compact space, since every retained sum starts with a strictly positive constant. A real top eigenvector can be chosen nonnegative by applying the Rayleigh principle to its absolute value. A sign-changing real maximizer would strictly increase its quadratic form on taking absolute values, by integration over its positive and negative sets. The positive integral kernel maps a nonzero nonnegative function to a continuous strictly positive function with a positive minimum. Two orthogonal real vacuum vectors are consequently impossible. This also proves that every commuting measure-preserving symmetry that preserves positivity fixes the normalized positive vacuum $\Omega$.

With $d\nu=\Omega^2 dx/\|\Omega\|_2^2$, $Uf=f\Omega/\|\Omega\|_2$ is unitary onto $L^2(dx)$. The kernel
$$
 p(x,dy)=\frac{\widetilde T(x,y)\Omega(y)}
                 {\widetilde\lambda_0\Omega(x)}\,dy
$$
has mass one and satisfies detailed balance since $\nu(dx)p(x,dy)$ is symmetric. It defines the stationary reversible chain with operator $P=U^{-1}(\widetilde T/\widetilde\lambda_0)U$. In the cylinder construction the external powers tend, in vacuum units, to the vacuum projection by the simple leading eigenvalue and finite-rank spectral theorem, giving these same transition probabilities. For even $D=2h$, time reversal gives $\mathbb E[f(X_0)\mid X_h]=(P^h f)(X_h)$. Thus
$$
 \langle Uf,AUf\rangle=\mathbb E[\overline{f(X_0)}\,f(X_D)]
 =\|P^h f\|_\nu^2
 =\|\mathbb E[f(X_0)\mid X_h]\|_2^2 .
$$
The displayed formula in row 2300 is literal for real $f$. Complex $L^2$ needs the conjugate.

**PROVED (hand, two or many scales).** If $f\perp V$, put $g=\mathbb E[f\mid\mathcal G]$, $h'=f-g$. Then $g\perp V$, $h'\perp L^2(\mathcal G)$, and $g\perp h'$. The two assumed operator bounds and scalar Cauchy–Schwarz yield $\|P^{D/2}f\|\le b\|g\|+a\|h'\|\le(b^2+a^2)^{1/2}\|f\|$. In a finite filtration ending at the full slice, use $g=\mathbb E[f\mid\mathcal G_0]$ and the orthogonal differences $\mathbb E[f\mid\mathcal G_s]-\mathbb E[f\mid\mathcal G_{s-1}]$. The same bound has squared coefficient $b^2+\sum_{s=1}^J a_s^2$. If that sum is strictly below $e^{-1}$, part (a) applies to $Q=U\Pi_VU^{-1}$, with $R=\dim V$. These are conditional norm tests. See [row 2300][w2300] lines 136–171.

## C6. The envelope and the four half-time sums — HOLDS WITH CORRECTION

**PROVED (hand).** In a $4n$-step chain each defect at step $s$, counted **starting at one**, has coefficient $2^{4n-s}$. Keep any one step and discard the other nonnegative defects by C1. The relevant clocks and weights are as follows. Here $D/4,D/2$ are integral and the starting boxes are in the stated domain, as holds at late calibrated cutoffs.

| Initial and final cubic periods | Spatial shape at the time step | Time just before doubling | Step | Coefficient |
|---|---|---:|---:|---:|
| $D/4,\ D$ | $D^3$ | $D/4$ | $6+1=7$ of 8 | $2$ |
| $D/2,\ 2D$ | $B_j$ | $D/2$ | $2j+(3-j)+1=j+4$ of 8 | $2^{4-j}$ |
| $D/4,\ 2D$ | $B_j$ | $D/4$ | $3j+2(3-j)+1=j+7$ of 12 | $2^{5-j}$ |

The first line yields the exact-cube envelope $N^T(E)\le e^{E/4}(\exp[\Phi_4(D/4)/2]-1)$. The second yields $\theta_{B_j}(D/2)\le\exp[\Phi_4(D/2)/2^{4-j}]-1$ on all four shapes. A counted level contributes at least $e^{-E/4}$ to a quarter-time sum. From the definition,
$\Phi_4(x)=16\Phi_2(x)+\Phi_2(2x)$ and
$\Phi_8(x)=256\Phi_2(x)+16\Phi_2(2x)+\Phi_2(4x)$, always at the same $\beta_k$. Thus each bound requires the named side bounds on a **common** set of cutoffs. See [row 2300][w2300] lines 190–222.

**PROVED (hand, scope and repair).** Row 2282 asks for an envelope for the **truncated spectrum on every $B_j$**, uniformly in all $E\ge0$. The first line alone gives only the exact cube. To transfer moments on shape $j$, use $m_j=3|B_j|=3\cdot2^jD^3$, $d_{j,q}=(1-p_q)^{2m_j}$. Integrating the one-layer upper kernel bound round a loop gives $\operatorname{Tr}\widetilde T_j^t\le\operatorname{Tr}T_j^t$, while the truncated vacuum is at least $d_{j,q}\lambda_{0,j}$. Consequently
$$
 1+\widetilde\theta_j(t)\le d_{j,q}^{-t}(1+\theta_j(t)).
$$
The converse inequality with exact and truncated moments follows from the cyclic lower bound and $\widetilde\lambda_{0,j}\le\lambda_{0,j}$, as in row 2282 (10). All four $d_{j,q}^{-D}$ tend to one by C3, also under its $O(\log D)$ version. The last table line gives, *uniformly in $E$*,
$$
 \widetilde N_{j,k}(E)\le e^{E/4}
 \left[d_{j,q}^{-D/4}\exp\{\Phi_8(D/4)/2^{5-j}\}-1\right].
$$
This supplies the full envelope if anchors hold at $r/4,r/2,r$ on the same cutoffs. The half-time route needs only $r/2,r$. To apply row 2299 at the quarter side one can choose $r$ a sufficiently large multiple of $32L$. The additive energy shift in C3 for fixed $E$ alone would not justify a uniform envelope for unbounded $E$. See [row 2282][w2282] lines 150–169, 188–192.

## C7. The projector estimates, tests and equation (9) — HOLDS WITH CORRECTION

**PROVED (hand, order of the projector obligations).** The flowed coarse links live in a fixed finite product of compact SU(2)'s, so their laws are automatically tight. A positive $k$-uniform lower Gram bound for the displayed generators in (E0) is a different claim. In the literal path list a path and its inverse have identical half-traces, and a retracing loop has constant half-trace one. The raw generating list is algebraically redundant. Removing identities still leaves a uniform lower Gram eigenvalue unproved for an independently chosen spanning family. For $V_n$ defined as a *span*, the orthogonal projection always exists and the monomial count already bounds its rank. Lemma 2(d) requires neither a lower Gram bound nor coefficient conditioning. Thus **(E0) is the first gap in the estimates as listed**. After discarding its unnecessary Gram demand, **(E1) is the first essential unresolved estimate in the proposed order**, followed by (E2). Calling (E1) alone equivalent to, or stronger than, the pressure anchor lacks a proof. For example the full slice $\sigma$-algebra makes the conditional complement trivial regardless of the spectrum. See [row 2300][w2300] lines 253–282.

**PROVED (hand, what the dictionary misses).** The uniqueness argument in C5 makes the positive vacuum centre invariant. A centre flip multiplies a closed loop by the parity of its winding through the flipped plane. The slice Wilson flow is equivariant under that flip, since the plaquette action and the group metric defining its gradient are invariant. Every (flowed or unflowed) contractible trace, and every polynomial in such traces times the vacuum, is therefore centre even. Orthogonality of the characters of $(\mathbb Z/2)^3$ puts every nontrivial electric sector in the complement. If that sector contains an eigenvector with $u^D\ge e^{-1}$, its Rayleigh quotient already fails the strict test, including at equality. **This conditional rejection is proved.** Existence of such a slow charged vector at the calibrated side is ARGUED in the source. Positivity and centre symmetry alone do not locate it. The actual dictionary also contains winding loops. The other three exclusions remain ARGUED for the interacting measure. The Cartan calculation identifies possible light charged fluctuations but supplies no conditional norm for such a gauge-invariant state. The bare-line variance comes from a free field, and the diverging rank with bare inertia is a result for the tree-level rotor. Neither fixes the interacting vacuum measure or its renormalized inertia. Sampling on the coarse grid distinguishes momenta modulo eight and does not itself prove a sharp cutoff on fine-lattice momenta. See [row 2300][w2300] lines 257–263, 282–306.

**PROVED (hand, Gaussian comparison for (E1)).** When the conditioning variables are precisely a separate zero-mode factor and the other factors are independent Gaussian oscillators, every vector orthogonal to that factor excites a nonzero mode. Its half-time norm squared is at most $e^{-D\omega_1}$ with $\omega_1=2\operatorname{arsinh}(\sin(\pi/D))$ in the massless case, a lower bound on the first nonzero-momentum energy in the massive case. Concavity of sine on $[0,\pi/2]$ yields $\sin(\pi/D)\ge2/D$. Integration of $(1+y^2)^{-1/2}\ge1-y^2/2$ yields $\operatorname{arsinh}y\ge y-y^3/6$ for $y\ge0$. First use monotonicity of $\operatorname{arsinh}$, then insert $2/D$. For $D\ge8$, $D\omega_1\ge4-8/(3D^2)\ge95/24>2$ and $e>2$, so $a^2<1/(2e)$. A noncompact free zero mode needs removal or a specified normalized separate factor. The actual flowed-link conditioning has no established oscillator factorization.

**PROVED (hand, Spectra A and B).** In Spectrum A, with exactly $n\ge1$ excitations at rescaled energy two, $\widetilde N(1)=0$, the half-time sum is $n/e$, and $\Xi=n/e^2$. Even one such excitation fails (9). Under a defect bound the exact-transfer estimate at $E=2$ bounds this multiplicity, and for the truncated transfer the finite-cutoff bound carries its C3 shift. In Spectrum B the implication $u_1\to1\Rightarrow u_1^D\to1$ is false. Let $D\to\infty$ and $u_1=e^{-1/\sqrt D}$. The two-state positive reversible stochastic matrix with diagonal $(1+u_1)/2$ and off-diagonal $(1-u_1)/2$ has precisely this excitation, $\Xi=e^{-\sqrt D}\to0$, and eventually zero slow levels. The intended example takes $u_1=e^{-1/D^2}$, giving $-D\log u_1=1/D\to0$, $\widetilde N(1)=1$ and $\Xi=e^{-1/D}\to1$. Even $u_1^D\ge e^{-1}$ suffices to fail (9). These are countermodels to a spectral inference, not counterexamples on a Wilson cube. See [row 2300][w2300] lines 310–319 and [row 2282][w2282] lines 150–154, 175–192.

**PROVED (hand, the photon test with a specified zero-mode convention).** Take the Gaussian transverse transfer, deleting the flat spatial modes on each slice. A nonzero momentum $p$ has independent real oscillator factors with
$\omega(p)=2\operatorname{arsinh}\sqrt{\sum_i\sin^2(p_i/2)}$.
The Gaussian kernel is $(2\pi)^{-1/2}\exp[-A(x^2+y^2)/2+xy]$ in kinetic units, $A=\cosh\omega$. Completing the square on $e^{-s y^2/2}$ with $s=\sqrt{A^2-1}$ gives the vacuum eigenvalue $(A+s)^{-1/2}$. On a polynomial of degree $n$ times that Gaussian the same integral preserves degree and multiplies the leading coefficient by the vacuum eigenvalue times $(A+s)^{-n}$. Orthogonalizing the polynomials gives the oscillator ladder with rescaled energy $nD\omega$. On $p=(2\pi/D,0,0)$, $D\omega_1\le 2\pi$ by $\sin x\le x$ and $\operatorname{arsinh}x\le x$. Hence $\Xi\ge u_1^D\ge e^{-2\pi}>1/1568>1/6000$, although the count at one is zero for $D\ge8$ by the preceding lower bound. This is a test on the exact Gaussian transfer. See [row 2282][w2282] lines 207–212 and [row 2300][w2300] lines 271–277, 317–319.

**PROVED (hand, what happens to the raw defect in that example).** The single photon cited in row 2282 proves failure of the test. To verify the accompanying claim about $\Phi_2$ one must specify the partition-function normalization as well. Use the Gaussian kinetic normalization just given for each surviving real oscillator and the same convention on both cubes. Per transverse polarization the exact cubic log partition function is
$$
 F(D^4)=-\tfrac D2\sum_p\omega(p)-\sum_{p\ne0}\log(1-e^{-D\omega(p)}).
$$
Here a zero term may be included in the first sum and $p=2\pi n/D$ on the spatial grid. Equivalently, the periodic Gaussian determinant for each nonzero spatial mode follows from
$\prod_{\ell=0}^{D-1}2(\cosh\omega-\cos(2\pi\ell/D))=e^{D\omega}(1-e^{-D\omega})^2$, by multiplying the roots-of-unity factors. Real conjugate Fourier pairs account for the two real coordinates associated with each pair of momenta. The two transverse polarizations multiply the log by a fixed factor. The fixed kinetic coupling can be absorbed in the normalized oscillator coordinates.

For centered momentum representatives, $D\omega(2\pi n/D)\ge c|n|$, with $c>0$ independent of $D$, by continuity of $\omega(p)/|p|$ away from the origin and its positive limit there. The second sum is bounded by the summable lattice series $\sum_{n\ne0}-\log(1-e^{-c|n|})$. This also bounds every fixed-threshold count. For the vacuum term write $\bar\omega$ for the Brillouin-zone mean. Its Fourier coefficients satisfy $|\widehat\omega(\ell)|\le C(1+|\ell|)^{-4}$. Indeed $\omega$ is smooth off the origin, and on a dyadic shell of radius $\rho$ its derivatives of order $j$ are $O(\rho^{1-j})$, by rescaling the displayed sine and inverse hyperbolic sine formula on a fixed annulus. A smooth shell cutoff gives the Fourier bound $C\rho^4\min(1,(|\ell|\rho)^{-5})$ by integrating five times along a largest component of $\ell$. Summing shells above and below $\rho=|\ell|^{-1}$ gives the claimed decay. The smooth remainder obeys the same bound. Summing the absolutely convergent Fourier series on the grid kills all frequencies outside $D\mathbb Z^3$, giving $\sum_p\omega(p)=D^3\bar\omega+O(D^{-1})$. Therefore $F(D^4)=fD^4+O(1)$ and $|\Phi_2(D)|=O(1)$ in this specified massless model.

If a noncompact massless zero mode is retained, the Gaussian integral has an infinite flat factor. Even at fixed $D$, a regulated zero oscillator with mass $m\downarrow0$ admits arbitrarily many levels below the rescaled threshold one, since its spacing is $2D\operatorname{arsinh}(m/2)$. At fixed *positive* lattice mass and $D\to\infty$, the least energy instead has a positive lower bound. The total half-time thermal log is $O(D^3 e^{-D\omega_{\min}/2})$, so (9) eventually passes in that massive model. Its raw defect is bounded as well because the massive dispersion is smooth on the momentum torus, so the same Fourier estimate applies. The source's massive numerical guide uses positive masses. These distinctions are needed for its statement about a “massless limit.” See [row 2300's Gaussian guide][guide] lines 99–115.

The distinction can be seen exactly for one real Gaussian field. If only the single *spacetime* constant mode is deleted, the spatially uniform oscillators at nonzero temporal frequencies supply the additional determinant factor $[\prod_{\ell=1}^{t-1}|1-e^{2\pi i\ell/t}|^2]^{-1/2}=1/t$. This follows by differentiating $z^t-1$ at $z=1$ in its linear factorization. Relative to deletion on each slice, the cubic defect then changes by $\log(2D)-16\log D$. Its absolute value becomes unbounded. The one-photon calculation alone cannot distinguish those normalizations.

**PROVED (hand, what remains for (9)).** Suppose $\Phi_4(D/2)\le S_4$ on a common set, as supplied by simultaneous bounds at $r/2,r$. By C6 define
$$
 \Sigma_{j,k}=d_{j,q}^{-D/2}\exp[S_4/2^{4-j}]-1
 \ \ge\ \sum_{a>0}u_{a,j}^{D/2}.
$$
The loss is shape dependent and its late supremum is finite. Choose that supremum if a single constant per shape is desired. If $\Sigma_{j,k}=0$, the excited sum and $\Xi_{j,k}$ vanish. Rank one is also automatic, with $u_1=0$. Otherwise, for $u_{1,j}>0$, it suffices that
$$
 u_{1,j}^{D/2}\le(6000\Sigma_{j,k})^{-1},
 \quad\text{equivalently}\quad
 -D\log u_{1,j}\ge2\log(6000\Sigma_{j,k}).
$$
When the right-hand energy threshold is nonpositive the test is automatic. Multiplication by the half-time sum proves (9) on each shape. This is a **sufficient** first-level estimate. The anchor gives it no positive lower bound, and the size of a possibly loose $\Sigma_{j,k}$ cannot prove that suppression occurs only at some particular physical scale. The implications from (9) to small pressure in row 2282 run in the other direction. Spectrum A and the corrected Spectrum B explain why a bounded count alone leaves this step open. See [row 2300][w2300] lines 321–328 and [row 2282][w2282] lines 150–154, 162–172.

## Exact constants and verification

**PROVED (hand, real-variable bounds used by the kernel arithmetic).** Put $a=\arctan(1/5)$, $b=\arctan(1/239)$. The double-angle formula gives $\tan(2a)=5/12<1$, $\tan(4a)=120/119$, and the subtraction formula gives $\tan(4a-b)=1$. Here $0<2a<\pi/4$ and $0<4a-b<\pi/2$, so $\pi=16a-4b$. Integrating $1-t^2<1/(1+t^2)<1$ for $t>0$ gives
$$
  \pi>16(1/5-1/(3\cdot5^3))-4/239>314/100,\qquad \pi<16/5<7/2 .
$$
The exponential series gives $e>2$. Its sum to degree five is $163/60$ and its remaining terms have first term $1/720$ and successive ratios at most $1/7$. Hence $e\le163/60+7/4320<272/100$. These elementary analytic inequalities and the series remainders are hand proofs. They imply the real comparisons in C3 and $e^{2\pi}<(272/100)^7<1568$ in C7 when combined with the integer certificates.

**CHECKED by the Lean 4.36.0 kernel on the Mac mini.** The first command through the requested SSH alias could not resolve it. The session was already on the Mini with its assigned replay volume mounted. The byte-identical file ran directly in its dedicated `r2307` replay folder with `lean -j1 -M 4000 R2307.lean`, lower scheduling priority, and 65% free memory at launch. The compiler reported commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` and exited zero. Init only, plain `decide`, with `#print axioms` immediately following each theorem. The source and verbatim transcript are [R2307.lean][kernel] and [lean.out][receipt]. The seven formal propositions are as follows, over natural numbers (the two lists use natural-number pairs).

| Theorem | Exact finite assertion checked |
|---|---|
| `machinRatios` | $2\cdot5\cdot12=5(5^2-1)$, $2\cdot5\cdot12\cdot119=120(12^2-5^2)$, $120\cdot239-119=119\cdot239+120$, $5<12$. |
| `piEndpoints` | $3\cdot5^3=375,\ 375=5\cdot75,\ 314\cdot375\cdot239+4\cdot100\cdot375<16\cdot74\cdot100\cdot239,\ 16\cdot2<7\cdot5$. |
| `expEndpoint` | $120+120+60+20+5+1=2\cdot163,\ 720\cdot6=4320,\ 60\cdot72=4320,\ (163\cdot72+7)100<272\cdot4320$. |
| `cutoffConstants` | $11\cdot100^3<3\cdot38\cdot314^2,\ 2\cdot272\cdot38\cdot10<21\cdot100^2,\ 2\cdot3=6$. |
| `dyadicWeights` | For $i=1,2,3,4$, the list $2^{4-i}$ is $[8,4,2,1]$. Also $2^3=8,\ 2^4=16,\ 2^8=256,\ 4^4=16^2,\ 8^4=16^3$. |
| `timeSteps` | $3\cdot2+1=7,\ 2^{8-7}=2$. For $j=0,1,2,3$, the pairs $(s,2^{8-s})$, $s=2j+(3-j)+1$, are $[(4,16),(5,8),(6,4),(7,2)]$. The pairs $(s,2^{12-s})$, $s=3j+2(3-j)+1$, are $[(7,32),(8,16),(9,8),(10,4)]$. |
| `gaussianMargins` | $8\cdot24\le3\cdot8^2,\ 4\cdot24-1=95,\ 2\cdot24<95,\ 272^7<1568\cdot100^7,\ 1568<6000$. |

Verbatim kernel output follows.

```text
'Row2307.machinRatios' does not depend on any axioms
'Row2307.piEndpoints' does not depend on any axioms
'Row2307.expEndpoint' does not depend on any axioms
'Row2307.cutoffConstants' does not depend on any axioms
'Row2307.dyadicWeights' does not depend on any axioms
'Row2307.timeSteps' does not depend on any axioms
'Row2307.gaussianMargins' does not depend on any axioms
```

## Scope for the team lead

**CHECKED (cross-provider hand review of row 2300).** C1 holds for the full untwisted isotropic Wilson action at every finite $\beta\ge0$, integer $D\ge3$, and threshold $E\ge0$. C2 independently verifies the cube bound on even $D$, covering every calibrated side. C3 transfers any fixed threshold to the specified polynomial transfer with a vanishing shift. C4 gives the unshifted count at $E=1$ on the late part of any infinite anchor set for matching data. For the trajectories constructed by row 2299, its own assumptions suffice on every late cutoff at each fixed eligible $r$. The new integral proof and the spectral counterexamples in this note have not themselves received a further provider check. The numerical guides from row 2300 were not rerun. The continuum mass gap remains open.

[ledger]: ../FINISH.md ".claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md"
[w2300]: cmtek-slow-levels.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-slow-levels.md"
[w2299]: cmtek-uvanchor.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-uvanchor.md"
[w2282]: cmtej-cruxledger-openai.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-cruxledger-openai.md"
[w2214]: cmte-pressure-opus.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-pressure-opus.md"
[w2080]: gap-phi-engine-astra62.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-phi-engine-astra62.md"
[assembly]: ../lean/gapchain/GapChain/Assembly.lean ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Assembly.lean"
[pur]: ../lean/gapchain/GapChain/PurIo.lean ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/PurIo.lean"
[stage]: ../lean/gapchain/GapChain/Stage0.lean ".claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean"
[guide]: ../ym4d-cmtek-slow-levels/guide.py ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-slow-levels/guide.py"
[kernel]: ../ym4d-cmtek-checkslowlevels-astra62/R2307.lean ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-checkslowlevels-astra62/R2307.lean"
[receipt]: ../ym4d-cmtek-checkslowlevels-astra62/lean.out ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-checkslowlevels-astra62/lean.out"

RESULT: PROVED by hand that bounded raw pressure defect bounds the exact and truncated slow-level counts on one calibrated SU(2) Wilson cube, with an independent local-reflection proof of the exact count and seven arithmetic propositions CHECKED by Lean. For row 2299's constructed data, conditional on its anchor proof, (11) holds at every late cutoff at every fixed sufficiently large multiple of $8L$. The raw path generators have Gram degeneracies, and the inference $u_1\to1\Rightarrow u_1^D\to1$ fails. The first unproved input to the count in this check is the anchor on the chosen data. Even granting the requisite anchors at $r/2,r$, first-level suppression on all four shapes for (9) remains open.

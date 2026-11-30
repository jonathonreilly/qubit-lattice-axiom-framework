# Repo search

FINISH row 1968, Codex, at `213be3b24`. The row-specific prior file is absent. The lead's 8 November search found the PR 10114/10133 one-step plaquette witness and copies of hard-route work. I checked the five cited refs, FINISH, the library, the Lean tree and the open registry. I found no prior supplier or separate owner of (7)–(13b). TWO-PER studies a two-period derivative and ANISO-TAIL studies transport in the spatial coupling. [Lead search](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**CITED.** PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–169, gives an upper energy bound for one excitation. PR 10133's crossover reduction 77–86 leaves its decay estimate open. PR 10134's `mass-gap-interface.md` I1–I4 distinguishes a nonzero excitation from a gap. PR 10141's `fp1.md` 303–311 bounds a gauge-fixed field by its curl on an ultraviolet block. On main, row 697, `research/mass-gap/library/gap-crux-restate.md` 90–106, integrates the difference of mean plaquette actions to get the cubic defect. The companion `gap-phys-seed.md` 115–128 gives a necessary physical size for a seed. Each hit leaves the full neutral trace at release open.

**CITED.** Rows 667/671 give the transfer integral. Row 1151 gives its diagram sum. Row 1290 deletes electric factors by a pin density. Row 1689 uses three square petals and a Poincaré bound for projectors. Here the deletion is a positive outcome in the long-period Wilson trace, and (13b) bounds its effect in a physical energy band. [Transfer](gap-transfer.md) · [Diagram sum](gap-solve5-astra62.md) · [Electric deletion](gap-solve33-astra62.md) · [Projector bound](gap-purity-rh-strategy-astra62.md)

**CITED.** GL3 and GL8 are due to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text. I used the index and outline lines 2197–2217 and 2315–2335 at `31a47c543775`. Outline lines 588–599 and 31871–31882 distinguish polynomial decay from a spectral threshold. CA-I 3204–3222 leaves the mass gap and vacuum uniqueness open. Tadeusz Bałaban developed the underlying ultraviolet method. [Index](sa-index/chunk-02.md) · [Obligations](sa-index/obligations.md) · [Outline, GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197) · [Complete account I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3204)

## Choice of entry

**ARGUED.** I choose the neutral trace. Its projection removes a known class of excitations before any bound. The cubic entry, row 1930, first bounds all eight electric sectors. Row 1947, Proposition R, gives the cost of this distinction in a frozen gauge model. I keep the Wilson action on both sides of one time cut. Integration of its time links makes a sum of squares indexed by closed spatial walks. Each summand has an exact centre character. This gives access to a probability measure on the cut even when the individual Wilson traces have either sign. The question is how much the choice of walks can change the state half a time period away.

**CITED.** For (PUR-io) choose an admissible release factor, its calibration, and a positive fixed ℓ divisible by 1024. The time is u = n/512 at spatial side n = ℓ L^k. The inequality is tr(P₀T^{2u}) / tr(P₀T^u)² ≥ 457/625 for every release cube of that side at infinitely many k. The alternative (CUB-SEED) fixes a release sequence K first, then requires an even n₀ > 0 and q ≥ 256 with q⁴ log Z(N⁴) − log Z((qN)⁴) ≤ (q−1)/81 frequently on that sequence, N = n₀ L^{K(j)}. [Purity card](gap-purity-crux-card.md) · [Offset, theorem at 701](../lean/gapchain/GapChain/Offset.lean) · [CubicSeedAlong and Theorem CUB](../ym4d-term/GapChain/CubicSeed.lean)

## The two estimates for a Wilson time cut

**CITED.** Row 1151 already found the closed-walk expansion, including the trace weights of a single diagram and of a reflected pair. Its counterexample after (25) shows how changing the rest can preserve the observed diagram laws to small absolute error and change the trace cost. I use its equation (25). The proof and its check are on file. Row 1689 already bounded the variance of a Hilbert-space projector by the Dirichlet form of a reversible update. There its state space consists of boundary fields. Neither identity, by itself, is a gap estimate. The new question below concerns a specified block update on the *walks*, including their multiplicities and all ways the walks join. [Row 1151, §10](gap-solve5-astra62.md) · [Check of (25)](gap-solve5-check-opus.md) · [Row 1689, (1)](gap-purity-rh-strategy-astra62.md)

Let $A$ denote all spatial links on one slice. Let $M(A)$ be the exponential of minus half the spatial Wilson action, including its coupling. Use the magnetic placement of the transfer matrix. Drop the common positive scalar $e^{-\beta |E|}$ from each time cut. Every trace ratio used here cancels it. On the spatial graph put $m_e$ labelled copies on edge $e$. Pair the ends at each vertex. Thus each vertex has degree $2r_x$ counted with multiplicity. The pairs form closed walks $\ell'$. Use ordinary two-dimensional traces, without the factor $1/2$, in

$$
 a_w=\prod_e{\beta^{m_e}\over m_e!}
       \prod_x{1\over 4\cdot6\cdots(2r_x+2)},\qquad
 f_w(A)=M(A)\prod_{\ell'\in w}\mathrm{tr}\,A_{\ell'} .
 \tag{1}
$$

An empty vertex product is one. Equation (25) in row 1151 gives $T=\sum_w a_w|f_w\rangle\langle f_w|$. In its convention every closed walk has a factor four in the weight, and its two normalized endpoint traces each have a factor $1/2$. This gives (1). The positive sum converges in trace norm. Indeed $|\mathrm{tr}\,A_{\ell'}|\le2$, $M\le1$, and the series of these trace-norm bounds is bounded by the finite electric integral at two identity fields. A centre cut multiplies $f_w$ by the sign of the total winding through the cut. The neutral projection keeps precisely the diagrams with trivial total mod-two homology. Individual walks can wind. Write $T_0$ for $T$ on the neutral physical space. [Finite kernel, lines 512–555](../lean/gapchain/GapChain/Transfer.lean) · [Centre projection](../lean/gapchain/GapChain/Stage0.lean)

Since $1024$ divides $n$, $u=n/512$ is even. Set $v=u-1=2s+1$ at late cutoffs. On the retained diagrams form

$$
 x_w=T_0^s f_w,\qquad
 \pi(w)={a_w\|x_w\|^2\over Z_v},\quad Z_v=\mathrm{Tr}\,T_0^v,\qquad
 R_w={|x_w\rangle\langle x_w|\over\|x_w\|^2}.
 \tag{2}
$$

Zero-weight choices can be dropped. The mean of $R_w$ is $T_0^v/Z_v$ by (1). Thus the cut law includes the entire Wilson cylinder on either side of the marked step. For a translated spatial cube $C$ of $b=n/2$ consecutive vertices on each axis, retain the edge counts except on edges with both ends in $C$. Retain the vertex pairings outside $C$. Counts on crossing edges are fixed, so all exterior copy labels still have meaning. Draw the remaining counts and pairings from their conditional law in (2). Let $Q$ pick the translate uniformly and perform this update. This is a conditional expectation for each $C$, hence reversible for $\pi$. It compares the independent pair law $\pi\otimes\pi$ with the pair law that keeps an actual exterior, $\pi(dw)Q(w,dw')$. It requires neither a fitted coupling nor a conjectured blocked action.

**GUESSED — The two bounds before marking.** Fix one admissible calibration. There are a fixed positive $\ell$ divisible by 1024, a number $\gamma>0$, and an infinite set of cutoffs such that on every cube required there the following two bounds hold with the same $\gamma$.

$$
 \begin{aligned}
 \mathbb E_C\mathbb E_\pi\,\mathrm{Var}(g\mid{\rm exterior}(C))
     &\ \ge\ \gamma\,\mathrm{Var}_\pi(g)
            &&(g\in L^2(\pi;\mathbb R)),\\
 \mathbb E_{\pi Q}\!\left[1-
   {|\langle x_w,x_{w'}\rangle|^2\over\|x_w\|^2\|x_{w'}\|^2}\right]
     &\ \le\ \gamma/4 .
 \end{aligned} \tag{3}
$$

The first bound tests whether a cube update can change every slow diagram variable. The second tests what such a change costs at half the time period. The cube side is $\ell/2$ in physical units. The magnetic fields and the intervening times are integrated at the calibrated Wilson coupling. No premise assigns a numerical effective coupling to this box. A proof confined to perturbative boxes would still owe (3) at this size.

**PROVED, implication.** Apply the first bound to the real coordinates of the self-adjoint Hilbert–Schmidt operator $R_w$. Sum the nonnegative terms. The conditional variance is half the mean squared distance between two independent conditional draws. For unit rank-one projectors this half distance squared is the integrand on the second line. Hence $1-\mathrm{Tr}[(T_0^v/Z_v)^2]\le1/4$. Purity increases with the positive integer time. Indeed, for positive eigenvalues $\lambda_i$, $h(t)=\log\sum_i\lambda_i^t$ is convex by Hölder. Its secant slope on $[2v,2v+2]$ is at least its slope on $[v,v+1]$ for $v\ge1$. Thus $h(2v+2)-2h(v+1)\ge h(2v)-2h(v)$. The resulting purity at $u$ is at least $3/4>457/625$. Equivalently the log loss is at most $\log(4/3)<\log(625/457)$. There is one comparison at a fixed physical scale and no sum over ultraviolet scales. The two bounds in (3) are open for Wilson. The local calculation and the counterexamples below test them separately.


## A local update that can be evaluated exactly

**PROVED — Support and moves.** Every finite neutral diagram in (1) has positive probability. Its trace function is continuous and nonzero at the identity field. The electric convolution on each link has strictly positive multipliers by GL3. On the gauge-invariant space the magnetic transfer is $M C_E M$ with $M>0$. Its quadratic form vanishes only on the zero vector. The same holds on the neutral subspace. Hence $x_w\ne0$. At fixed volume the states of $Q$ communicate. A block containing both ends can remove two copies of an edge and pair the remaining ends afresh. Repeat until the counts are zero or one. They form a mod-two cycle of zero homology, hence a sum of boundaries of elementary squares. For an explicit construction, decompose into walks, interchange adjacent perpendicular steps by adding a square, slide the resulting axial winding circuits to reference lines by strips of squares, and cancel pairs of the same winding. Toggle the boundary of each square in turn and re-pair at its vertices. Each step is allowed in a cube and has positive conditional probability. This reaches the empty diagram. Reversibility gives the reverse paths. This connectivity argument gives no rate.

For any specified small region $S$, take a square-integrable $g$ with zero conditional mean given all diagram data exterior to $S$. If $C$ contains $S$, the tower property gives zero conditional mean given the exterior to $C$. Consequently the first form in (3) is at least $\Pr_C(S\subset C)\|g\|_2^2$. For a single vertex this containment probability is $1/8$. This is an actual one-period bound for all such conditional fluctuations, at every coupling and time. A phase label visible at many distant vertices need not have the required zero conditional mean.

**PROVED — Four ends.** Hold the counts fixed and hold every pairing except that of four specified loose ends at a vertex. The rest connects the ends by two excursions back to the vertex. Call their holonomies $A,B$. Other closed walks give a common factor. The three new functions have local factors
$$
 t_0=\mathrm{tr}A\,\mathrm{tr}B,\qquad
 t_+=\mathrm{tr}(AB),\qquad t_-=\mathrm{tr}(AB^{-1}).
$$
The identity $B+B^{-1}=(\mathrm{tr}B)I$ gives $t_0=t_++t_-$. Multiplication by the common factors and application of $T_0^s$ preserve this relation. Call the resulting vectors $z,x,y$, respectively. All three choices have the same $a_w$ in (1). Put $S_0=\|z\|^2+\|x\|^2+\|y\|^2$. The conditional probabilities are the three squared norms divided by $S_0$. None exceeds $2/3$ because each vector is a sum or difference of the other two. The exact conditional projector variance is

$$
 {6\bigl(\|x\|^2\|y\|^2-|\langle x,y\rangle|^2\bigr)\over S_0^2}.
 \tag{4}
$$

Indeed the variance is $2/S_0^2$ times the sum of the three pairwise Gram determinants. All three determinants are equal by $z=x+y$. This gives a local term in the cost on the second line of (3). It includes the rest of the cylinder in the vectors.

**PROVED — Six ends.** Now leave six ends at a vertex and fix all other pairings. The rest supplies three excursions with holonomies $A=a_0+a$, $B=b_0+b$, $C=c_0+c$ in real quaternion coordinates. Set $d=a\cdot(b\times c)$. Keep the unnormalized trace convention of (1). In the sum of the fifteen rank-one operators at this vertex one term is exactly
$$
       32\,|F d\rangle\langle F d| .                                      \tag{5}
$$
Here $F$ includes the other closed traces and $M$. The other terms form a positive operator. Their local factors depend only on the three real parts and the pairwise scalar products. This last description holds with $F$ held fixed. One can apply any common linear map, including $T_0^s$, to all the columns.

To see the coefficient, one pairing leaves the excursions separate. Six join just two. Their traces depend only on the listed even data. The other eight each give one walk. Orient it along $A$. For each $\epsilon,\eta=\pm1$ there are two orders. Quaternion multiplication gives
$$
 \mathrm{tr}(AB^\epsilon C^\eta)-\mathrm{tr}(AC^\eta B^\epsilon)
 =-4\epsilon\eta\,d .
$$
Their average uses just the even data. For two vectors $h+k,h-k$, the sum of the outer products is $2|h\rangle\langle h|+2|k\rangle\langle k|$. Each of the four pairs thus contributes $8|Fd\rangle\langle Fd|$. Nothing was discarded to get (5). The trace identity itself is on file in the positivity work. Row 1689 used these three petals as a test subspace. Here (5) identifies their exact coefficient in the Wilson cut, including the rest of the diagram. [Trace identity](gap-positivity-fable.md) · [Six-end test](gap-purity-rh-strategy-astra62.md)

There is a sharp sign test. At $A=i,B=j,C=k$ all the even local columns vanish and $d=1$. Change $C$ to $-k$. Every even column keeps its value and $d$ changes sign. With $F$ stripped off, the six-end kernel is $32$ on either diagonal and $-32$ across this pair. The three walks can be chosen as edge-disjoint squares using the direction pairs $(+1,+2),(-2,+3),(-3,-1)$. A private edge in each square realizes the three prescribed holonomies on the spatial torus for $n\ge5$. Thus replacing this insertion by a nonnegative function of two boundary fields gives the wrong sign. Positivity of its outer product survives.

**PROVED — Positive Wilson weight for (5) on one step.** At trace time one, normalize the neutral trace by $\mathrm{Tr}\,T_0$. On the three squares just described, require one copy on each petal edge and zero copies on all other edges incident on their ten vertices. Leave the entire exterior free. Let $D$ be this incident edge set, $|D|\le60$. The share of the normalized trace supplied by (5) with these counts is at least
$$
 {3\,\beta^{12}\,e^{-\beta(|D|+24)}\over 4^9(4\cdot6\cdot8)}.             \tag{6}
$$

The nine noncentral vertices each have degree two. The common vertex has degree six. This gives the denominator from (1). The three petals carry zero homology. The neutral sum over all exterior diagrams on the diagonal is the electric kernel with the couplings on $D$ deleted and with centre projection. Denote it by $K_{\rm out}(U)$. It is independent of the petal links. The full neutral diagonal electric kernel is at most $e^{\beta |D|}K_{\rm out}(U)$. In each of the eight positive sign-twisted vertex integrals each restored factor is at most $e^\beta$. The full trace also has the multiplier $M(U)^2$.

Under the measure proportional to $M^2K_{\rm out}$, freeze all but one private edge of each petal. At most twelve spatial plaquettes read a private edge. Their action oscillates by at most $24\beta$, so the conditional density dominates $e^{-24\beta}$ times three independent Haar measures. They give three independent Haar holonomies after the fixed left and right transports and any inversions. Each imaginary vector has second moments $\delta_{ij}/4$ by sphere symmetry. Expanding the determinant by permutations and integrating gives $\mathbb E d^2=3!/4^3=3/32$. Multiply by 32 from (5), the common coefficient in (1), and the restoration bound. This proves (6), uniformly in volume. In particular the reference signal is positive throughout $1\le\beta\le2$. The lower bound is for one step. At $v=2s+1$ the same component has squared norm $\|T_0^s Fd\|^2$. Inequality (6) does not supply that norm.


## A positive marked part of the long-period Wilson trace

**PROVED — First buildable component.** Fix the three elementary petals of (6). At one time cut put copies of this patch at mutual distance at least six, with disjoint incident edge sets $D_j$. They can be placed at fixed positive spatial density. For every $\beta\ge1$, $n\ge 16$, and odd period $v\ge3$, there is the following exact binary marking of the neutral transfer. All simultaneous outcomes give positive operators and nonnegative position kernels. A success at patch $j$ multiplies both end columns by $d_j^2$ and replaces $\beta$ by $\rho\beta$ on its electric edges $D_j$. Here
$$
 t=1+\beta,\qquad \rho=\beta/t,\qquad
 \kappa=e^{-61}\beta^{24}/(64t)^{48}.
$$
The success kernel also has the scalar $\kappa$. Unmarked edges and all magnetic factors have their original Wilson weights. For any prescribed set of $m$ of these patches, the relative trace weight with no success among them is at most
$$
              (1-p_\beta)^m,\qquad
 p_\beta=\kappa e^{-60}\,36
            \left({e^{-2}\over4(1+6\beta)}\right)^6 .                    \tag{7}
$$
This estimate concerns a positively resolved part of the thermal trace, even when the spatial fields at the two ends of the cut differ. It compares the original Wilson law to a family with locally lowered electric couplings. The scalar and the two end insertions are part of the comparison.

**Proof of operator positivity.** Define $V e_w=\sqrt{a_w}\,f_w$ on the orthonormal diagram basis, keeping neutral diagrams. It is Hilbert–Schmidt by the bound after (1). Thus $VV^*=T_0$. For a base diagram $w$ put two additional labelled copies on each of the twelve petal edges, always the last two labels. At the nine noncentral petal vertices, run these copies along their respective petals without mixing either with the old ends or with each other. At the central vertex keep the old pairs. Pair the two extra sextets separately. This gives $15^2$ choices. The families for different $w$ are disjoint because deleting both last copies on the twelve edges recovers $w$ and its pairs.

Let $b_\pi$ on the fifteen choices be zero except on the eight single-walk orders from (5). On those two orders set $b_\pi=+\epsilon\eta/\sqrt8$ and $-\epsilon\eta/\sqrt8$, respectively. This is a unit vector. Its linear combination of local columns is $-4\sqrt2\,d_j$. Use its tensor square on the two sextets. The new columns then sum with these coefficients to $32d_j^2 f_w$. Write $w^+$ for any completion, $r(w)=a_{w^+}/a_w$, and $H=\sum_{e\in D_j}m_e$. From (1),
$$
 r(w)\ \ge\ {\beta^{24}\over(H+14)^{48}}.                                \tag{8}
$$
Indeed two copies on each of twelve edges give 24 factorial denominators, each at most $H+2$. The vertex factors give two new denominators at each of nine vertices and six at the common vertex. Each of these 24 is at most $H+14$. This count includes every old strand crossing the patch.

Map $e_w$ to the unit tensor-square combination of the $e_{w^+}$ multiplied by $\sqrt{\kappa\rho^H/(32^2r(w))}$. Denote this map by $J_j$. Since $\rho^H\le e^{-H/t}$ and $(H+14)e^{-H/(48t)}\le64t$, (8) gives $\|J_j\|\le1$. The latter elementary bound follows from $x e^{-x}\le1$ and $t\ge1$. Disjoint supports of the images of different basis vectors justify the norm bound on the whole space. On applying $V$ we obtain precisely $\sqrt{\kappa\rho^H a_w}\,d_j^2 f_w$.

Set $P_j=J_jJ_j^*$. It is a positive contraction, which need not be a projection. On separated patches these operators commute. To check this, on a completed family $P_j$ is a scalar times the rank-one matrix $|b\otimes b\rangle\langle b\otimes b|$ on the new central pairings. It vanishes off these families. Membership is tested from counts and pairings on the patch, the scalar reads only its incident counts, and the operation changes only the central pairs. An addition or removal on another patch commutes with all these tests and with $J_j,J_j^*$. The new copies form contractible walks, so the neutral constraint is preserved. For a set $I$ of successes, $V(\prod_{j\in I}P_j)V^*$ is the electric integral with the claimed multipliers and attenuated couplings. This follows either by applying the commuting $J_j$ to each $e_w$, or by (1) with the factor $\prod_{j\in I}\rho^{H_j}$ in its coefficients.

For an exact outcome use $P_j$ for a success and $I-P_j$ for a failure in this product between $V$ and $V^*$. These operators are all positive and sum to $T_0$. For the separate assertion about their *position kernels*, expand the failures by inclusion and exclusion. In the original positive Wilson integral on the cut, with its vertex gauges and its average over the eight centre signs, this inserts independent factors $h_j$ or $1-h_j$ as prescribed, where
$$
 h_j=\kappa\, d_j(A)^2d_j(B)^2
        \exp\!\left[-\beta(1-\rho)\sum_{e\in D_j}X_e\right].               \tag{9}
$$
Here $X_e$ is the signed temporal half-trace for that seam. The centre signs leave the contractible $d_j$ unchanged. The unshifted electric convention in (1) is essential for (9). Since $|X_e|,|d_j|\le1$, $|D_j|\le60$ and $\beta(1-\rho)<1$, we have $0\le h_j\le e^{-1}$. In particular the complementary kernels are pointwise nonnegative as well. Either of the two positivity assertions by itself would leave a gap in this argument.

**Proof of the trace estimate.** Sampling the positive Wilson cylinder, including its centre sign, and then independent Bernoulli flags of means (9) gives exactly the outcome weights in the neutral trace. We need a lower bound conditional on arbitrary other flag outcomes. Select one private spatial edge per petal at each of the two endpoint slices. Given its full exterior and the sign, one such link has density proportional to $\exp(z\cdot u)$ on $S^3$, $|z|\le 6\beta$. Other-patch flag factors involve none of the six private links. Thus the same one-link assertion holds after conditioning on their outcomes.

For this tilted sphere the matrix of uncentred second moments is at least $b_\beta I_4$, $b_\beta=e^{-2}/[4(1+6\beta)]$. To verify it, rotate the tilt to the first axis, of length $h$. Off-diagonal entries vanish. For $h\le1$ the tilted density dominates $e^{-2}$ times Haar. For $h\ge1$ each transverse entry is $\mathbb E_h u_0/h$, by integrating an infinitesimal rotation in its plane against $u_i e^{hu_0}$. The mean $\mathbb E_h u_0$ increases with $h$ because its derivative is a variance, and at $h=1$ it equals that transverse entry, at least $e^{-2}/4$. The longitudinal entry is at least $1/4$. In the untilted law the two functions $u_0^2$ and $\cosh(h|u_0|)$ increase with $|u_0|$, so their covariance is nonnegative by the two-copy formula. The change from a private link to its petal holonomy is orthogonal on $\mathbb R^4$ with the other links held fixed.

Condition successively on the complements of the chosen private links. Squaring $a\cdot(b\times c)$ and integrating the first vector gives at least $b_\beta |b\times c|^2$. The matrix $|c|^2I-cc^{\mathsf T}$ has trace $2|c|^2$, so the next integration gives at least $2b_\beta^2|c|^2$. The last gives $6b_\beta^3$. All inequalities can be multiplied by a nonnegative function independent of those private edges. Repeat at the other time slice. The six links are distinct and each holonomy uses no private edge of another petal or slice. The tower argument needs no conditional independence of these six links. We obtain $\mathbb E[d_j(A)^2d_j(B)^2\mid\text{other flags}]\ge36 b_\beta^6$. The exponential in (9) is at least $e^{-60}$. Therefore the conditional success probability is at least $p_\beta$. Revealing failures one at a time proves (7).

**PROVED — Size on the calibrated boxes.** Since $\beta\ge1$, $\beta\ge t/2$ and $1+6\beta\le6t$. Thus $p_\beta\ge c_* t^{-30}$ with $c_*=36e^{-133}/(2^{24}64^{48}24^6)$. Place petal centres on a grid of spacing eight in each direction, leaving a margin of four sites at the torus seam. Every translated cube of $n/2$ vertices contains at least $c_0 n^3$ complete patches for all large $n$. For instance, a wrapped interval of length $n/2$ has a nonwrapping piece of length at least $n/4$. Discarding the margins and two end patches still leaves at least $n/64$ grid points on that axis for all large $n$. Take $c_0=64^{-3}$. A union bound over the $n^3$ translates now gives
$$
 \epsilon_n=\Pr\{\text{some half-side cube has no complete successful patch}\}
       \ \le\ n^3\exp[-c_0 n^3 p_\beta].                                \tag{10}
$$
Use the fixed-offset release sequence, obtained for example by taking the set of all cutoffs in the fixed-offset theorem. There $\beta/(K\log L)\to11/(3\pi^2)$ and $n=\ell L^K$. Hence $\beta=O(\log n)$, $\beta\to\infty$, and (10) tends to zero. This passage uses the calibrated sequence itself. At fixed $\beta\ge1$ the number of time steps can also grow without changing the local price in (7). [Fixed-offset statement and coupling limits](../lean/gapchain/GapChain/PurIo.lean)


### Complete erasure of a neutral plaquette on a marked cut

**PROVED — Strengthening of (7).** The mark can remove *all four* electric couplings on one of its spatial plaquette boundaries. It can instead remove any designated subset $S$ of those edges. Write $h=|S|$. Use
$$
       p_{\beta,h}=e^{-2h\beta}p_\beta,\qquad 0\le h\le4 .                \tag{11}
$$
On a successful cut keep $\rho\beta$ on $D_j\setminus S$ and use zero coupling on $S$. The lower bound on the success probability conditional on the other patch outcomes is $p_{\beta,h}$. At fixed exterior spatial links on the two ends, the successful kernel has rank at most one as a kernel of the four erased links if $h=4$.

Indeed in $J_j$ use only base diagrams with $m_e=0$ on $S$. Replace $\kappa$ by $\kappa e^{-h\beta}$. The disjoint-family proof and (8) still give a contraction. In (9) the new factor for an erased edge is $e^{-\beta X_e}$ in place of $e^{-\beta(1-\rho)X_e}$. The new success function is bounded above by $e^{-1}$ and below by $\kappa e^{-60-2h\beta} d_j(A)^2d_j(B)^2$. The conditional sphere proof is unchanged. In the success kernel every dependence on the erased link variables is in $M(A)d_j(A)^2$ on the left and $M(B)d_j(B)^2$ on the right. The surviving vertex integral and the centre average use none of those links. This proves the rank assertion, for each pair of fixed exteriors. Integration over those exteriors can increase the rank.

For $h=4$ the bound (10) still tends to zero with $p_{\beta,4}$ in place of $p_\beta$. Its sign is close enough to warrant the arithmetic. Write $\alpha=11/(3\pi^2)$. Then $8\alpha<3$. For a hand check, $\pi/4=\arctan(1/2)+\arctan(1/3)$ by the tangent addition rule. Integrating the alternating geometric expansion of $1/(1+x^2)$ bounds the first term below by $1/2-1/24+1/160-1/896$ and the second by $1/3-1/81$. Their sum minus $47/60$ equals $407/362880>0$. Thus $\pi>47/15$ and $9(47/15)^2=2209/25>88$. Since $\beta/\log n\to\alpha$, for any fixed $0<\eta<3-8\alpha$ we have $n^3p_{\beta,4}\ge c\,n^\eta/(1+\beta)^{30}$ eventually. This beats $\log n$. With probability tending to one, **every translated half-side cube contains a complete four-link erasure at the specified cut**. The bound is uniform in its time position. A union bound also allows $O(n)$ time positions when the flag outcomes are read under the positive cylinder measure. This statement is about the assigned trace and the link variables on the original lattice.

There is a time-direction version with $h=1$. At each time cut mark a separated spatial grid. Cycle through its eight offsets in each of three directions, and through the three orientations of the edge to erase. Choose one petal departure as that edge. Since $8\mid n$, these translated grids cover every spatial link once in a fixed $3\cdot8^3$-cut schedule. For a given link retain only its scheduled cuts, which are farther apart than two time steps. Discard a cut at a period seam if needed. Their endpoint private links are disjoint. Conditioning on failure at earlier *retained* cuts leaves the six private-link conditional laws used in (7) unchanged. All other flags may be summed out. Thus the chance of missing any one of the $3n^3$ columns throughout a time interval of length proportional to $n$ is at most
$$
        3n^3(1-p_{\beta,1})^{\lfloor c n\rfloor}                         \tag{12}
$$
for a fixed $c>0$ small enough for that interval and schedule. This tends to zero because $2\alpha<1$. Flags at several times here have the ordinary positive path-integral law with factors (9) as modified. The estimate does not require an unsymmetrized product of different positive operators to be positive as an operator.

**ARGUED.** The four-edge mark has a direct use in this route. It destroys the transmission of one entire elementary electric plaquette through that cut once its spatial exterior is fixed. Equation (12) rules out attributing long-time memory to a single uninterrupted link column. A signal can still pass to a neighbour through a magnetic plaquette before a marked time and return afterwards. Neither count bounds the total weight of these paths.

**PROVED — Distances in physical units.** Take any $8\alpha/3<\sigma<1$ and $2\alpha<\tau<1$, fixed before the cutoffs. The same spatial grid has at least $c n^{3\sigma}$ patches in each cube of side $\lfloor n^\sigma\rfloor$ for all large $n$. Hence the probability of a missed cube on any of the $v$ cuts is at most $v n^3\exp(-c n^{3\sigma}p_{\beta,4})$, which tends to zero. With the one-edge schedule, every interval of $\lfloor n^\tau\rfloor$ cuts has at least $c' n^\tau$ retained trials per column. The union bound is $3v n^3\exp(-c'n^\tau p_{\beta,1})$, again tending to zero. Each claim uses its indicated marking. Their spatial and temporal windows have physical lengths at most $\ell n^{\sigma-1}$ and $\ell n^{\tau-1}$. Both tend to zero.

### A bound on which eigenvectors can carry the thermal weight

**PROVED.** Take a set $J$ of $m$ disjoint four-edge patches from one cut. For patch $j$ write a spatial configuration as $(x,t)$, with $x$ its four erased links and $t$ all remaining links. In $L^2(dx)$ take the orthogonal projection onto the span of $\varphi_j(x,t)=M(x,t)d_j(x,t)^2$ for each $t$. Denote the resulting operator on the slice by $\Pi_j$. A zero fibre gives the zero projection. Haar measure, $M$ and the contracted trace show that $\Pi_j$ commutes with gauge changes and centre translations. It therefore acts on the neutral physical space.

Let $T_0\psi_i=\lambda_i\psi_i$ be an orthonormal eigenbasis on the support, and write $\lambda_*=\|T_0\|$. For every $0\le a<1$,

$$
 \frac{1}{Z_v}\sum_{\{i:\ \lambda_*\sum_{j\in J}\|\Pi_j\psi_i\|^2
                                    \le a\lambda_i\}}\lambda_i^v
 \ \le\ \frac{(1-p_{\beta,4})^m}{1-a}.                        \tag{13}
$$

To prove this, let $B$ be the positive transfer for failure on all of $J$. Let $S_j$ be the positive transfer for success on $j$ with the other flags summed. The factorization after (11) gives $S_j=\Pi_j S_j\Pi_j$. Since $S_j\preceq T_0$, we have $S_j\preceq\lambda_*\Pi_j$. Sum the exact positive outcomes. Each outcome with at least one success is counted at least once in $\sum_j S_j$. Thus $T_0\preceq B+\lambda_*\sum_j\Pi_j$. In an eigenvector counted on the left of (13), $(1-a)\lambda_i\le\langle\psi_i,B\psi_i\rangle$. Multiply by $\lambda_i^{v-1}$ and sum. Positivity bounds the result by $\mathrm{Tr}(T_0^{v-1}B)$, which is at most $Z_v(1-p_{\beta,4})^m$ by (11). This proves (13), including in a degenerate eigenspace, for any chosen orthonormal eigenbasis.

For example, fix $a=1/2$ and use all the patches in a half-side cube. Eigenvectors that obey the displayed small-projection test then have vanishing total thermal weight, uniformly in the translate. The same statement holds simultaneously for the union of the exceptional index sets over all translates, by (10) with (11). Equation (13) constrains an actual part of the neutral spectrum. Two nearly equal leading eigenvalues could both have large projections.

**PROVED — Simultaneous projections in the low-energy band.** There is a stronger statement for the same set $J$. The $\Pi_j$ commute. To see this, fix all links outside the union of the erased sets. No magnetic plaquette meets two sets. The magnetic factor thus splits into a factor on the fixed links and one factor for each set. In the normalized fibre projection for $j$, all factors belonging to other sets cancel. Also $d_j$ reads no other erased set. In these coordinates each $\Pi_j$ acts on its own four links.

Write $p=p_{\beta,4}$, $N_J=\sum_{j\in J}\Pi_j$ and $H=\mathbf1_{[mp/2,\infty)}(N_J)$. Here $H$ counts compatible local ray projections on the *spatial field* Hilbert space. For $0\le\delta<1$,

$$
 \frac{1}{Z_v}\sum_{\lambda_i\ge(1-\delta)\lambda_*}
       \lambda_i^v\,\|(I-H)\psi_i\|^2
 \ \le\ \delta+\exp[-(1-\log2)mp/2].                          \tag{13a}
$$

If $Y$ counts successful flags, reveal the $m$ flags in order. The conditional bound (11) gives $\mathbb E\,2^{-Y}\le(1-p/2)^m$. Markov's inequality gives $\Pr(Y<mp/2)\le\exp[-(1-\log2)mp/2]$. Let $B'$ be the positive cut for these few-success outcomes. Each of the remaining positive kernels has range in all its successful $\Pi_j$ fibres. Indeed it is bounded above by each corresponding $S_j$. Joint diagonalization of the commuting projections puts its range in $H$. Their sum is bounded by $T_0$, hence by $\lambda_* H$ on this range. Thus $T_0\preceq B'+\lambda_*H$. For an eigenvector in (13a) this gives $\|(I-H)\psi_i\|^2\le\delta+\langle\psi_i,B'\psi_i\rangle/\lambda_*$. After weighting, $\lambda_i^v/\lambda_*\le\lambda_i^{v-1}$ and the last term is bounded by $\Pr(Y<mp/2)$. This proves (13a).

In particular take a physical energy bound $0\le E<\infty$ and a half-side cube, and set $\delta=1-\exp(-E\ell/n)$. The left side then includes every eigenvector of physical excitation energy at most $E$ above the finite-box vacuum. Its leakage, weighted by the full thermal law, tends to zero. Meanwhile $mp\to\infty$ on this cube. Thus the test constrains many local factors **simultaneously** in a physical low-energy band. It places no bound on the dimension inside $H$.

**PROVED — One projection for all small cubes.** Fix $\sigma=(1+8\alpha/3)/2$. For each translated cube $C$ of $\lfloor n^\sigma\rfloor$ vertices per side let $J(C)$ be its complete patches and $m_C=|J(C)|$. Let $H_{\rm all}$ project onto the intersection of the ranges of $H$ in (13a) for these cubes. Let $G$ be the flag patterns with at least $m_Cp/2$ successes in every such cube. For fixed $0\le E<\infty$ put $\rho_{\le E}=Z_v^{-1}\sum_{\lambda_i\ge e^{-E\ell/n}\lambda_*}\lambda_i^v|\psi_i\rangle\langle\psi_i|$. Then

$$
 \begin{aligned}
 \epsilon_G=\Pr(G^c)&\le
     n^3\exp[-(1-\log2)p\,\min_C m_C/2]\ \longrightarrow\ 0,\\
 \mathrm{Tr}[(I-H_{\rm all})\rho_{\le E}]
     &\le 1-e^{-E\ell/n}+\epsilon_G\ \longrightarrow\ 0 .
 \end{aligned}                                                     \tag{13b}
$$

The first line follows by summing the few-success bound of (13a) over all translates. Every positive cut for a pattern in $G$ has range in $H_{\rm all}$. Apply the operator proof of (13a) with the single complement of $G$ to get the second line. It pays the energy error once for all translates. Each cube's physical side tends to zero, and $\min_C m_Cp$ tends to infinity. Both estimates refer to the full neutral partition function, even when the band itself carries little thermal weight.

## The first physical lemma after the erasures

Use the four-edge marking on the specified cut of the period $v=u-1$. Retain the patterns $G$ of (13b). Every half-side update cube then contains many disjoint successes at late cutoffs. Put $K_F=\prod_j P_j^{[F_j]}$ on the diagram space, where $P_j^{[1]}=P_j$ and $P_j^{[0]}=I-P_j$. These are commuting positive contractions. Set

$$
 T_G=\sum_{F\in G}V K_F V^*,\quad
 Z_G=\mathrm{Tr}(T_0^{2s}T_G),\quad
 z_{F,w}=T_0^s V K_F^{1/2}e_w,\qquad
 \pi_G(F,w)=\|z_{F,w}\|^2/Z_G .
$$

Use positive-mass labels only. The exterior of a cube retains all data specified for (2) and all flags whose incident patch is not wholly inside that cube. Let $Q_G$ draw the cube uniformly and resample from $\pi_G$ given this exterior. Write $R_a$ for the unit ray projector of $z_a$ at label $a=(F,w)$ and $D_G=\mathbb E_{\pi_G Q_G}(1-\mathrm{Tr}(R_aR_{a'}))$. Both vectors in this comparison see the full time interval and its magnetic couplings.

**GUESSED — Marked-cut lemma.** For at least one admissible $L$, calibrated $M,g_0$ and a sequence $K$ supplied by the fixed-offset theorem on the set of all cutoffs, there exist $\ell\in1024\mathbb N_{>0}$, $\gamma>0$, and infinitely many $k$ in this sequence such that for **every** $\Gamma$ of side $n=\ell L^k$, at $\beta=\mathrm{betaAt}(L,M,k,g_0)$, the exact marked Wilson law just defined satisfies

$$
 \mathbb E_C\mathbb E_{\pi_G}\mathrm{Var}(g\mid{\rm exterior}(C))
       \ge\gamma\,\mathrm{Var}_{\pi_G}(g)
       \quad\text{for every real }g\in L^2(\pi_G),
 \qquad D_G\le\gamma/4.                                            \tag{14}
$$

The constants and the physical side are fixed before the infinite subset is selected. This is the first physical lemma I would attack. It puts the two bounds of (3) only on the ensemble for which the four-link factorizations have been proved. A proof on this ensemble has its own transfer to the consumer.

**PROVED — Cost in the consumer.** Put $\epsilon=1-Z_G/Z_v$. The normalized thermal state is $(1-\epsilon)\rho_G+\epsilon\rho_B$, with $\rho_G=T_0^sT_GT_0^s/Z_G$ and $\rho_B$ the normalized complement if it has positive trace. Each is a positive trace-class operator. The trace of the product of two positive trace-class operators is nonnegative. The projector proof of (3) applied to (14) gives $\mathrm{Tr}\rho_G^2\ge3/4$. It follows that

$$
 \mathrm{purity}(\Gamma,\beta,u)\ \ge\
 \mathrm{Tr}[(T_0^v/Z_v)^2]\ \ge\ (1-\epsilon)^2\,3/4
 \ \ge\ (99/100)^2\,3/4\ >\ 457/625                              \tag{15}
$$

at every sufficiently late selected cutoff, since $\epsilon=\epsilon_G\le1/100$ there by (13b). The last comparison is $29403/40000>29248/40000$. This spends at most $\log(4/3)+2\log(100/99)$ of the allowed $\log(625/457)$. All cubes at a selected cutoff have the same bound. The half-side cube is a block of fixed physical side. There is one cost in (15). An estimate on any bounded number of lattice sites still owes (14).

**PROVED — A rejection test for (14).** For any event $A$ of marked diagrams with probability $\theta\in(0,1)$, the first bound with $g=\mathbf1_A$ and the second imply

$$
 4D_G\,\theta(1-\theta)\ \le\
 \mathbb E_C\mathbb E_{\pi_G}\mathrm{Var}(\mathbf1_A\mid{\rm exterior}(C)).
                                                                    \tag{16}
$$

Both sides can be stated on the same two copies with the same exterior. A class that is visible from almost every exterior makes the right side small. Formula (4) shows exactly how a pair of distinct rays can increase the cost on the left before marking. The two examples below test the proposed deductions from a local pairing and from an occupied patch.

## Two failed ways to prove the lemma

**PROVED — The four-end constraint does not give the block gap.** Use $m$ disjoint four-end switches, spaced uniformly on a periodic line, with $m$ even. A half-side update meets at most $m/2$ switches if they are equally spaced at lattice sites with spacing dividing $n/2$. Use two boundary configurations. At each switch take $A=\exp(i\pi/4)$ and $B=\exp(\pm i\pi/4)$. After dividing all three columns by 2 and choosing their order, their values on the two configurations are $(1,1),(1,0),(0,1)$. These are actual trace values and satisfy the signed relation of (4).

Call the local functions $h_0,h_+,h_-$ and the two configurations $b_+,b_-$. For $\xi\in\{0,+,-\}^m$ take the column
$$
 x_\xi=\left(3\prod_j h_{\xi_j}(b_+),\ \prod_j h_{\xi_j}(b_-)\right).
$$
Normalize by $\sum_\xi\|x_\xi\|^2=10\,2^m$. The resulting $2$-by-$2$ state has diagonal $(9/10,1/10)$ and off-diagonal $3/(10\,2^m)$. Its purity exceeds $82/100$, already above the consumer threshold. The label law first picks a sign with probabilities $9/10,1/10$, then picks independently between that sign and zero at each site with equal probabilities. For $A=\{\text{some minus sign}\}$, $\mathrm{Var}(\mathbf1_A)>1/25$ for $m\ge2$. A retained minus forces $A$, and a retained plus excludes it. Its mean conditional variance is therefore at most $2^{-m/2}$. A uniform scalar $\gamma$ in (3) fails for this family of frames even though each live conditional switch satisfies the $2/3$ bound and the purity test passes. The two-point boundary law here is a test of that proposed deduction. The Wilson cylinder has a continuous boundary law with additional information.

**PROVED — Every link column can be cut while a second low state survives.** Use two binary variables with counting measure. Let $M(x)=1$ on the two aligned states and $M(x)=e^{-2n}$ on the other two. Put $\zeta=e^{-n}$ and
$$
 T_j(x,y)=M(x)M(y)
   \bigl(\mathbf1_{x_j=y_j}+\zeta\mathbf1_{x_j\ne y_j}\bigr),
 \qquad T=(T_1+T_2)/2 .
$$
Each branch is positive as an operator. The retained binary matrix has eigenvalues $1+\zeta,1-\zeta$, and the erased variable supplies the positive all-ones matrix. Each branch also has positive entries and rank at most one in the erased variable at fixed exterior. Write $P$ for the diagonal projection onto the aligned states. Every entry of $T_j-P$ has absolute value at most $e^{-n}$. Cauchy–Schwarz on four coordinates gives $\|T_j-P\|\le4e^{-n}$, and the same bound holds for $T$. The min-max principle now bounds the first two eigenvalues of $T$ and $T_j$ within $4e^{-n}$ of 1 and the other two within $4e^{-n}$ of zero.

For $v$ proportional to $n$, both $\mathrm{Tr}\,T^v$ and $\mathrm{Tr}\,T^{2v}$ tend to 2. The purity tends to $1/2$. In the positive trace expansion with a branch at every cut, the event that some variable is never erased consists of the two constant branch words. Its probability is $2^{-v}(\mathrm{Tr}\,T_1^v+\mathrm{Tr}\,T_2^v)/\mathrm{Tr}\,T^v$, which tends to zero. Spatial alignment carries the memory through all the one-variable erasures. This gives a concrete obstruction to deducing the midpoint ray estimate from (12).

## Tests against the comparison laws

The marked-cut lemma includes the exact Wilson resampling law. Two observations test its construction. Equation (7) assigns positive weight to the ordered triple trace. Equation (9) changes the weight of a specified electric coupling before the exterior is integrated. The following tests use both. The coverage count with the local multiplier suppressed would pass several of the twins.

- **PROVED — Four-dimensional compact $U(1)$ and $\mathbb Z_2$.** For the abelian test take the two-dimensional packet with charges $+1,-1$ and use the *same unnormalized trace* as in (1). The two ordered products have traces $2\cos(a+\epsilon b+\eta c)$ in both orders. Every difference in the unit vector $b_\pi$ is exactly zero at every field. This remains true in any representation of $\mathbb Z_2$. The success operator constructed with that normalized vector has zero trace for either group. Wilson has the strictly positive lower bound (11) on the same channel. Plain removal of an electric coupling, and the equality for thinning a cosine Wilson exponential, would miss the distinction. For $\mathbb Z_2$, row 1947, Proposition R, refutes the cubic entry in its stated regime. For weak periodic $U(1)$ the spectral bridge discussed in check 1950 is additional. This test uses group multiplication and needs neither spectral assertion. [Row 1947](gap-select-fable.md) · [Check 1950](gap-select-fable-check-astra62.md)
- **PROVED — SPIN and ANISO.** In the pinned-slab realization of the three-dimensional $O(4)$ spin law, the spatial boundary transports are flat. Equivalently assign $s_x^{-1}s_y$ to a spin bond. Each loop telescopes to one, so the ordered difference is zero. In ANISO the bilinear bond matrix is $D=\mathrm{diag}(a_1,a_2,a_3,a_4)$ with four distinct positive entries. A Wilson quaternion transport is orthogonal up to its scalar coupling. Independent orthogonal endpoint frames cannot change singular values, hence cannot make this bond a Wilson transport. Even if one uses the raw bond maps along a loop, products in a fixed frame are powers of the same $D$ and commute. The conditional one-spin spherical tilt shared by both spin models would pass the second-moment estimate in the proof of (7). It cannot supply the three order differences with positive Wilson weight. [SPIN, rows 1944/1946](gap-staple-interval-fable.md) · [ANISO, rows 1947/1950](gap-select-fable.md)
- **PROVED — TWIN, matched log modes, and the fixed-ratio two-Wilson weight.** In (9) thinning a specified electric multiplicity by $\rho^{m_e}$ replaces $w(x)$ by $w(\rho x)$ at fixed boundary fields and vertex gauges. The multiplicity expansion of (1) makes this substitution term by term in the Wilson exponential series. The required single-edge ratio is $w(\rho x)/w(x)=e^{-\beta(1-\rho)x}$ for every $-1\le x\le1$. Iteration and continuity at zero give $w(x)=w(0)e^{\beta x}$. Thus it tests all log modes. The TWIN logarithm $J[(1+x)/2]^q$ has degree $q>1$. In row 1948 the odd logarithm differs from the fitted linear function at higher orders even after all log modes through a prescribed degree have been matched. For row 1953, $w(x)=e^{b(x-1)}+e^t e^{Rb(x-1)}$, $R>1$. Its logarithmic second derivative is the variance of the two distinct slopes with their positive normalized weights, hence strictly positive. For each of these laws the squared difference $[w(\rho x)-w(x)e^{-\beta(1-\rho)x}]^2$ therefore has strictly positive Haar mean on a free plaquette. Continuity and full support give that sign. Its Wilson mean is zero. Noncommuting link fields alone would pass them. The row 1953 test uses no lower bound on its distance to Wilson, which can be very small. [TWIN](gap-middle-fable.md) · [Rows 1948/1952](gap-select-astra62.md) · [Rows 1953/1958](gap-wpar-astra62.md)
- **PROVED — BUMP.** The plaquettes in the field of row 1962 lie in a common circle subgroup before the site gauge is applied. At a petal centre their loop matrices after that gauge are conjugates by the same element. All order differences still vanish. The row 1962/1965 inequalities for Gaussian domination and coarse areas hold for this law. They cannot prove the positive part of (7). [BUMP and Corollary NO](gap-return-fable.md) · [Check 1965](gap-return-fable-check-astra62.md)
- **PROVED — Matched joint link marginals.** Before the neutral centre average, the fixed-exterior operation used to form (9) multiplies the prescribed Wilson plaquette factors, with the same surrounding fields, in each time orientation. In particular the one-link conditional density is proportional to the exponential of $\beta$ times the sum of the six incident half-traces. Suppose a strictly positive analytic density $f$ on the full link torus has these conditionals on every link. Its ratio to the Wilson density is independent of each link given the others. Apply Haar integration over the links in succession. The ratio equals its constant Haar integral almost everywhere, and normalization gives equality of the laws. This is the finite-volume conditional-law test used in row 1947. A bounded collection of joint marginals cannot replace it.

  One can make the distinction explicit within the choices in row 1963, without assuming that the Wilson block return holds. Use its $N^4$ even torus, $d=4N^4$ links and its fixed positive $\lambda$ in the proof of (9). Select $d/16$ edge-disjoint plaquettes parallel to the first two axes, taking even starting sites on these axes. On each require its half-trace within $\eta>0$ of the value in that row's prescribed background. Call this event $A$. Under product Haar these readings are independent. The half-trace of Haar has no atoms (each level is a lower-dimensional sphere), so the largest probability $\omega(\eta)$ of any such interval tends to zero by compactness. The Wilson density relative to Haar is at most $e^{3yd}$ since there are $3d/2$ plaquettes of cost at most two. Hence $\mu_y(A)\le e^{3yd}\omega(\eta)^{d/16}$. Choose $\eta$ small enough to make this at most $e^{-(1+\lambda)d}$.

  In row 1963 choose the independent link concentration tight enough that its all-good event implies $A$. This is allowed at fixed $y,k,\eta$ because a product of four unit quaternions changes in norm by at most the sum of the four link changes. The row's choice of the tail probability still gives all-good mass at least $e^{-\lambda d/8}$. Its bounds (1)–(4) give the product-law coefficient at least $\tau_y e^{-\lambda d/2}$, with $\tau_y>0$ fixed at this $y$. Gauge averaging preserves $A$. The identity space-group and centre images have weight at least $c/d$. Thus $\nu_N(A)\ge c\tau_y d^{-1}e^{-5\lambda d/8}>\mu_y(A)$ at every sufficiently large $N$. The row reselects its positive matched fraction after choosing the concentration. For this member of its family, at least one full one-link conditional differs, even though all the stated marginals and bounds survive. The gap between these event probabilities can vanish in the limit. An approximate conditional test needs an error estimate at the scale of its use. [Rows 1963/1966, (1)–(10)](gap-return-astra62.md)
- **PROVED — Neutral spectators.** Tensor the transfer with the identity on a two-state neutral space. The local Wilson flag probabilities are unchanged, and the purity is halved. Resolve both spectator states in the label law of (14). For the function $g=\pm1$ distinguishing them the Dirichlet form is $2\Pr(g\ne g')$, with variance one. Rays with different spectator labels are orthogonal, so $D_G\ge\Pr(g\ne g')$. The two bounds of (14) would require $\gamma/2\le D_G\le\gamma/4$. This rules out any update that overlooks a surviving neutral sector.

**ARGUED — Dimension, strong coupling and range.** The construction uses three spatial directions, six plaquettes through a link, and the four-dimensional release coefficient in $3-8\alpha>0$. In a five-dimensional $SU(2)$ box the same three petals in a three-plane still have a nonzero order difference. In gapped three-dimensional compact $U(1)$ the abelian packet still has zero order difference. The local mark therefore leaves open the physical sign test between four- and five-dimensional $SU(2)$, and the test between three- and four-dimensional compact $U(1)$. It does not pass those stronger dimension tests of the [purity card](gap-purity-crux-card.md). At $\beta=0$ the neutral transfer is the constant rank-one kernel and its purity is one. The double-sextet mark then has zero weight. This check makes clear that the proposed mechanism is sufficient. Its critical test is on the calibrated sequence at the physical size of (14).

Rows 1959/1960 exclude a fixed-range head with a sublinear remainder for the class treated there. Here $T_0^s$ keeps every range that the Wilson cylinder generates. Row 1957 with check 1964 shows how wiping a coarse field can bury the entire finite-time cost in a scalar. In (13)–(15) the denominator is the full Wilson neutral trace, and (11) proves rank one only at fixed exterior. The dimension of the surviving space, and the effect of the magnetic coupling between erased sets, are precisely what remains to control. [Fixed-range obstruction](gap-wpar-class-astra62.md) · [Check 1964](gap-core-field-astra62-check-opus.md) · [SU(2) ladder](ladders/SU2.md)

## Summary

**PROVED by hand in this row.** The neutral Wilson transfer is a sum of positive operators with nonnegative kernels. A specified outcome deletes all four electric couplings around a plaquette. Its two endpoint factors are the squares of the order-sensitive triple trace difference, up to the constant in (5). On the calibrated sequence, many such local rank-one constraints hold simultaneously in every cube of a specified shrinking physical side. Equation (13b) bounds the thermal weight of the part of any fixed physical low-energy band outside their common allowed space. The common space can still hold several low states.

**GUESSED.** The remaining physical lemma is (14). For the full marked Wilson cut it asks whether half-side updates change all slow diagram variables, and how much they can change a ray at half the thermal period. Inequality (16) tests a candidate slow variable against the actual ray cost. If (14) holds, (15) supplies the numerical purity required by the Lean consumer. The comparison laws fail particular parts of the Wilson construction or, for a neutral spectator, the proposed physical lemma itself. Only the Wilson construction and its thermal weight estimate have been obtained on the calibrated sequence.

**Verification.** The new estimates are hand derivations without numerical inputs. The companion Lean source gives the signed quaternion trace, the coefficients in (4)–(5), the finite weighted sum in (13a), and the rational budgets for replay. With the file in the lead's built release, the command is `lake env lean MarkedCut.lean`. Its kernel run is pending on the lead side. No result here depends on that run. The existing consumer receipts use Lean 4.33.1 with the recorded release and mathlib. They report `propext`, `Classical.choice` and `Quot.sound` for the two conditional conclusions. Those receipts cover the existing consumers. This is research text and grants no status. [Algebra source](../ym4d-direction-astra/MarkedCut.lean) · [Offset receipt](../lean/gapchain/RECEIPT-offset.md) · [Cubic receipt](../ym4d-term/RECEIPT-CubicSeed.md)

RESULT: The positive four-link erasure and the low-energy projection estimate (13b) are proved by hand. The macroscopic mixing and midpoint ray bounds (14) remain open. Neither (PUR-io) nor (CUB-SEED) is proved or refuted.

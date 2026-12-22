**Imagined brief from Scott Sheffield, written for this scan**

> Build a dated map from theorems to estimates, then try to break each promising transfer on a small example. Keyword searches miss useful methods, citation rankings lag, and starting at the team's preferred bound can hide a better route. Read the hypotheses and the proof step that does the work. Track the observable, measure, scale and constants. Teach the move, show the first failure, and leave a test whose outcome would change tomorrow's work.

# New mathematics for four-dimensional Yang–Mills · 22 December 2026

**ARGUED · Change the screening question.** A bound on the full cutoff measure can pay for fluctuations that disappear in the physical Hilbert space. Ask which part of that bound is needed to exclude low *physical* energies in the vacuum sector, and which part is doing a separate job in constructing a nontrivial limit. Test the former on positive spectral measures of fixed physical probes. Retain the full-measure route wherever it buys the latter or controls all probes at once. I see no reason in the brief alone to change the Clay problem. A calculation for one group would be an intermediate result.

**CHECKED · Scope.** The scan covers 4,397 papers, with 23 methods taught below. The count includes metadata screening and selected updates.

**ARGUED · Reading guide.** The six I would try are in §§1, 4, 7, 8, 10 and 23. The main result of this scan is the conditional relaxation in §23, equation (10). A sequence of favorable windows can suffice even if most windows give no estimate. Section 2 gives a counterexample to a step in the new all-groups manuscript.

**Reading key.** PROVED means a result with a proof in the cited paper, with its stated scope. CITED records a source's claim, definition or prior result. CHECKED marks a direct source check or a calculation here. ARGUED marks my judgment, transfer or proposed test. No label asserts a new Lean verification.


## Decision for the lane

**ARGUED.** Start at the signed face product in row 2553, equation (24). Section 1 bounds the total contribution of directions that lose enough information in one physical step. What remains is the signed agreement of two particular predictions in a shrinking spectral window. Section 4 gives a trial-function test. Section 10 gives a version using derivatives on the actual measure, leading to (9). Section 23 changes how often a bound is needed. I cannot bound the remaining contribution. Keep the thermal test as a second route. There I would measure the information lost by recording only a few winding observables. No purchase, new account or owner action was needed.

**CITED · The problem.** [Jaffe and Witten, §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) specify a positive-energy theory with a nonempty positive spectrum whose bottom is strictly positive. Their existence criterion also demands axiomatic control. The surrounding text asks for local gauge-invariant fields and their short-distance behavior, with renormalization understood. In particular, the identification of stress and the operator product expansion matters.

**ARGUED.** I would fix the physical time unit, joint field hierarchy and vacuum representation first. Neither an isolated particle at threshold nor a common mass for different groups is required. Use SU(2) first for its available conditional link between a stress observable and the full Hilbert space. Other compact simple groups still require arguments.

**CHECKED · Why check two different things.** For a positive Hamiltonian, a common rate $m>0$ for $\langle f,e^{-tH}f\rangle\le C_f e^{-mt}$ at unbounded times on a total set orthogonal to the kernel rules out spectrum in $(0,m)$. Indeed the weight in $(0,s]$ times $e^{-st}$ lower bounds the correlation for every $s<m$. Density kills the projection. One also needs a nonzero vector off the kernel. A heat trace must pay $N e^{-mt}$ for $N$ states at energy $m$. Multiplicities can defeat the trace test without changing this gap. Conversely, a single probe can miss a decoupled field. A detector argument or totality is essential.

### Two experiments worth keeping distinct

**CITED · Current November route.** The latest plan in the supplied record is `library/next-plan-2553-astra63.md` L14–117, 261–337 and 531–556. The snapshot lists its check as dispatched, with no verdict yet (`FINISH.md` rows 2553–54). Treat the plan as conditional. Take one matched periodic Wilson family with mesh limit first at fixed physical period, then the refined periods, and only then large shell radii. The signal combines bounded approximants to three spatial curls of mixed stress, at all the specified accuracies and displacements. The approximation uses a separated reflected norm. Its premise L on uniform approximation of the curls in that norm, the selected vacuum, reconstruction and the full-space detector comparison $m_W/2\le m_{\rm phys}\le m_W$ all matter. I did not recheck those imports.

**CITED · What A measures.** Predict this fixed vector from the shell at radius $jb$ and apply the plan's one sweep of leaf conditional expectations to obtain $h_j$. For a translated parent box $D$, fix its exterior $O$. Its two children overlap in a guard $G$ with two private regions $L,R$. Set $z=h_j-E[h_j\mid O]$. Predict $z$ separately from $(O,L)$ and $(O,R)$, obtaining $U,V$. Let $u,v$ be their projections to the respective inner faces with $O$ kept. At split level $s$ write
$$
 V_s=\overline{E\|z\|^2},\qquad
 C_s=\overline{E\,U\cdot V}=\overline{E\,u\cdot v},\qquad
 r_{js}=(C_s)_+/V_s .
$$
The bar averages the translations of the parent and both children together. Dot products are real, including all components. Take a zero ratio at $V_s=0$. Locality after conditioning on the two faces gives the middle equality. Take the positive part **after** the average. At each round there are four splits with common parent length $n>64$ in physical cells and child length $\lceil n/2\rceil+\lceil\sqrt n\rceil$. The full-circle split has two guards.

**CITED.** A asks for $\sum_s r_{js}\le C$ on a positive lower fraction of $N\le j<2N$ in the indicated limits. B requires $\max_s r_{js}\le1-\eta$ on enough of those same radii for some fixed $\eta>0$. The plan would turn these two bounds into a fixed loss per good shell. Its large-box argument already pays part of the sum when the rescaled conditional variance stays large enough. It leaves small denominators and levels within the support size open. Neither a single good radius nor a small median over exteriors suffices.

**CITED · Sussman–Alpöge (SA) route.** With Haar probability per link, weight $\exp[-\beta\sum_p(1-\operatorname{ReTr}U_p/2)]$ and unchanged spatial cube $(2D)^3$, let $Z_t=\operatorname{Tr}T^t$ at temporal period $t$. Keep multiplicities and all sectors. Fix the admissible construction parameters and $g_0$, then one integer $r\ge1$. At infinitely many $k$ one wants
$$
 D=rL^k,\quad \beta=\mathrm{betaAt}(L,M,k,g_0),\quad
 h=2\log Z_D-\log Z_{2D}=-\log\operatorname{Tr}(T^D/Z_D)^2\le 1/100 .
$$
This is equivalent up to one doubling to the recorded cube seed for $\Phi_2(d)=16\log Z_\beta(d^4)-\log Z_\beta((2d)^4)$. Another test pairs a neutral excited trace $\le1/2$ with average twist ratio $\ge3/4$ at the same $u\ge3$, $16u\le D$. The October one-phase neutral test and November cube/covariance tests have separate hypotheses. See `committee-Y/BRIEF-2483.txt` L16–37, `library/cmtey-crux-fable.md` L31–59 and `library/cmtey-crux-fable-check.md` L271–289. The leading growth $\exp(3\pi^2\beta/11)$ alone does not fix the sequence.

**CITED · Failure tests already earned.** All lane paths are relative to the supplied snapshot.

* `FINISH.md` L73–75 records rooted Kotecký–Preiss control through $|\beta|=0.816009490$ for the bare action on even rectangular tori with minimum period 26. Its effective-action neighborhood is exceptionally small. There is an existential weak endpoint and no intervening seed there. Past losses include dropping Haar contractions, taking worst-case local influences and using ambient curvature beyond its range.
* `library/cmtey-crux-neon.md` L308–340 and its check L501–512 distinguish curvature at the flat configuration from an average. The checker restricts a surface bound to nonwrapping supports and finds an incorrect electric bond weight. I do not use the claimed $D=O(\beta)$ electric estimate.
* `library/cmtey-crux-fable.md` L470–492, 685–712 and its check L255–280 show why constant twist translations pay transverse area. The identity $h=96D^4\int_0^\beta(\bar x_D-\bar x_{2D})\,db$ needs an integrated **difference** of mean plaquettes at most $1/(9600D^4)$. Two separately accurate pressure estimates can miss by powers of the volume.
* `library/prior/arxiv-scan-2026-12-20-astra63.md` L462–473 and the 21 December scan L413–457 already propose bounded conditional comparisons, signed redraw sums and finite-label lower tests. Today's first calculation uses losses at successive separating layers, keeping their two different prediction directions. It needs no contraction for arbitrary cut observables.


## 1 · Route one prescribed imbalance through the guard

**PROVED · The tool.** [Galanis, Štefankovič and Zhang, pp. 10–14, Theorem 2.1 and (2.6)](https://arxiv.org/pdf/2612.35408#page=11) control a change of equilibrium measure on random regular graphs. Their spin system needs strict non-reconstruction for its tree broadcast, a unique nondegenerate maximizer in the first-moment problem and positive triangle partition function. With high probability on their graph, at the schedule points, they bound the covariance of $f$ with the energy derivative by
$$
 C\sqrt{n}\,E\Big(\sum_x|f-P_xf|^2\Big)^{1/2}
   + n^{-\omega(1)}\operatorname{osc} f .
$$
Here $P_x$ redraws a specified neighborhood. The order of norm and expectation matters. The proof assigns the centered energy to functions $g_x$ of zero conditional mean under their own redraws, up to error. Then $E[g_x f]=E[g_x(f-P_xf)]$. Pointwise control of the vector of payments and Cauchy–Schwarz yield the estimate. The decomposition pays for one prescribed change in the distribution. A cut across which essentially no mass moves can be harmless if its mass need not change. A spin-flip symmetric sign with fixed probability illustrates this. No such random-graph theorem applies directly to Wilson links.

**ARGUED · Use the idea twice.** Ask for the loss incurred by each *of the two forecasts already present* as it moves by a fixed physical distance. Keep the part for which both changes are abnormally small. That leaves a precise question about almost shared information. The following hand argument uses only the Markov property of separated layers. It is my adaptation. It does not depend on the random-graph theorem.

### What can already be removed from A

**CHECKED · Geometry.** In the guard place $k+1$ ordered transverse separators $X_0,\ldots,X_k$, with $k\asymp\sqrt n$. One can take a complete layer of cells at each step, collecting the oriented links assigned to it. A plaquette reaches at most two consecutive cell layers in the split direction. Leave a layer at either end if needed. For the two arcs on a circle, take **both** cross sections at once, ordered on each arc from $L$ to $R$. Their common length is at least $\sqrt n$ in cells up to rounding. Integrate extra end pieces with their adjacent sides. With exterior fixed this gives a chain
$$
 L\;-\;X_0\;-\;\cdots\;-\;X_k\;-\;R .
$$
Indeed cutting at one separator separates all remaining nonconstant plaquette factors into a left and a right product given that separator. There is no free path round the other seam. This also works with layers grouped into fixed physical thickness. A bounded number of smallest rounds can always be left whole.

**CHECKED · Exact loss account.** Work in $L^2$ including the exterior and a uniform origin, with the same Hilbert-valued outputs. Include these two conditioning variables in every $X_i$. Write
$$
 a_i=E[u\mid X_i],\quad b_i=E[v\mid X_i],\quad
 T_i f=E[f(X_i)\mid X_{i+1}] .
$$
The reverse conditional expectation is $T_i^*$. In this section $T_i$ is a probability operator, distinct from the thermal transfer. The chain property gives
$$
 a_{i+1}=T_i a_i,\qquad b_i=T_i^* b_{i+1},\qquad
 C_s=\langle T_i a_i,b_{i+1}\rangle
$$
at **every** edge. There is no need for the signal $z$ itself to be a Markov variable. Put $A_i=I-T_i^*T_i$, $B_i=I-T_iT_i^*$. Both are positive contractions. Consequently
$$
 \sum_{i<k}\|A_i^{1/2}a_i\|^2
   =\|a_0\|^2-\|a_k\|^2\le V_s,\qquad
 \sum_{i<k}\|B_i^{1/2}b_{i+1}\|^2
   =\|b_k\|^2-\|b_0\|^2\le V_s .                         \tag{1}
$$
These are the actual squared changes in prediction. No count of boundary links occurs.

**CHECKED · The test.** For any $\delta>0$ let $\Pi_i=1_{[0,\delta)}(A_i)$ and record just
$$
 S_s(\delta)=\frac1k\sum_{i<k}
         \langle T_i\Pi_i a_i,b_{i+1}\rangle .
$$
In a singular pair of $T_i$ with singular value $\sigma$, this retains $1-\sigma^2<\delta$. In the complement, $\sigma\le(1-\sigma^2)/\delta$. Equivalently, polar decomposition moves the left and right square roots in (1) to the two factors, with a middle operator of norm at most $1/\delta$. This works with continuous spectrum. Cauchy–Schwarz over edges gives
$$
 |C_s-S_s(\delta)|\le {V_s\over k\delta}.
 \qquad
 \left|r_{js}-{(S_s(\delta))_+\over V_s}\right|
       \le {1\over k\delta}.                              \tag{2}
$$
Zero denominators cost zero throughout. The simple choice $\delta=k^{-1/2}$ already suffices. A narrower window is
$$
                  \delta_k={(1+\log k)^2\over k}.
$$
If this exceeds one, retain everything. The sum of errors is bounded uniformly in the mesh, period, reading and radius. Indeed each geometric size band contains a bounded number of rounds since the new length is at most $3n/4$. For $k\asymp\sqrt n$, summing $(1+\log k)^{-2}$ costs a convergent inverse-square series. Averaging before taking the positive part is crucial.

**CHECKED · Consequence and limitation.** Up to an additive constant in the threshold, A is **equivalent** to its version with only these near-unit singular directions. This follows both ways from (2), prior to any limits. The contribution discarded by (2) cannot make the scale sum diverge, even on levels where $V_s$ is tiny. The remaining sum could be as hard as A. This does not establish A or move the coupling endpoint. For B, a very long guard with $r_{js}\ge1-\varepsilon$ forces $\|a_k\|,\|b_0\|\ge(1-\varepsilon)\sqrt{V_s}$ by Cauchy–Schwarz. Both losses in (1) are then at most $(2\varepsilon-\varepsilon^2)V_s$. Short guards still need their own margin.

### A way to use it without computing a spectrum

**CHECKED.** Replace $\Pi_i$ by $(T_i^*T_i)^p$ for integer $p\ge1$. This asks for $p$ extra round trips between the same two separators in their **joint marginal** with exterior retained. Call the resulting signed average $S_s^{[p]}$. Since $1-x^p\le p(1-x)$ on $[0,1]$, the same proof gives
$$
             |C_s-S_s^{[p]}|\le (p/k)V_s .                \tag{3}
$$
Take $p=\lfloor k/(1+\log k)^2\rfloor$, allowing the identity at zero. Alternatively, geometrically randomize the number of trips with mean $p$. The filter becomes $(I+pA_i)^{-1}$ and $1-(1+px)^{-1}\le px$ gives the same price. The resolvent has the variational formula
$$
 \langle f,(I+pA_i)^{-1}f\rangle
   =\sup_g\{2\langle f,g\rangle-\|g\|^2-p\,E\operatorname{Var}(g(X_i)\mid X_{i+1})\}.
$$
Complete the square to verify it. A trial function gives a lower test. To get an upper bound one must control the supremum, or the signed bilinear form directly. In particular, drawing only the interior with the adjacent *outside* layers fixed is a different kernel.

**ARGUED · First test I would try.** Use the resolvent version. For pairs with large positive signed contribution, identify a trial $g$ that is both well predicted across one physical step and aligned with the two propagated forecasts. Check each candidate after subtracting $E[g\mid O,\text{origin}]$. Those exact invariants have zero pairing here. Check the same candidate with the signs reversed on one side. Control of the unsigned count of slow functions alone throws away this distinction. For a sufficient positive result, an upper bound $(S_s^{[p]})_+/V_s\le C(1+\log k)^{-1-\epsilon}$, $\epsilon>0$, on the levels of enough common radii would settle A. The sum version permits exceptional levels and is preferable.

**CHECKED · Two ways to break the test.** Take a chain of fair signs with independent successive sign multipliers of mean $\rho\in[0,1]$, and the normalized signal $z=(X_0+X_k)/\sqrt{2(1+\rho^k)}$. Then $u,v$ are the endpoint signs times $\sqrt{(1+\rho^k)/2}$. The unfiltered ratio is $\rho^k(1+\rho^k)/2$ and the extra trips multiply it by $\rho^{2p}$. Fixed $\rho<1$ is harmless. At $\rho=e^{-c/k}$, $c>0$, a fixed positive agreement survives even though no pair is exactly deterministic. Repeating this behavior on growing numbers of scales defeats a scale-by-scale bound. Conversely append an independent, perfectly transmitted sign unused by $z$. The full centered norm is now one, but the calculation for $z$ is unchanged. This control explains why I would keep a directional estimate. It is not a construction of the Wilson hierarchy.


## 2 · Check exactly what a slab certificate excludes

**CITED · A direct claim since yesterday's scan.** David Tom Foss, [Wirkung archive, commit of 21 December at 17:33 UTC](https://github.com/wirkung-research/ym4d-all13/tree/326c0bf008ac64d67ca8c31b33cd79485013601d), claims existence and a positive gap for all compact simple groups. Inspect the [local Bessel comparison](https://github.com/wirkung-research/ym4d-all13/blob/326c0bf008ac64d67ca8c31b33cd79485013601d/paper/Wirkung_4D_Yang_Mills_Existence_And_Mass_Gap_All13_2026.tex#L613-L647), [slab theorem and proof](https://github.com/wirkung-research/ym4d-all13/blob/326c0bf008ac64d67ca8c31b33cd79485013601d/paper/Wirkung_4D_Yang_Mills_Existence_And_Mass_Gap_All13_2026.tex#L673-L701) and [Lean declarations](https://github.com/wirkung-research/ym4d-all13/blob/326c0bf008ac64d67ca8c31b33cd79485013601d/proofs/Ym4dTrue4dWilsonCore.lean#L1136-L1191) together. This is the most important direct claim I checked.

**CHECKED · Useful move, missing bound.** On the pinned SU(2) star, opposite spokes share no plaquette. Conditional on the other spokes each sees a linear quaternion field $J$. Align its axis with the first coordinate. Integrating $\exp(\beta\langle U,J\rangle)$ on the unit three-sphere gives $2I_1(\beta|J|)/(\beta|J|)$, continuously one at zero. The two factors multiply. This removes variables exactly and keeps the dependence on the pins. The proof of part (2) then bounds a Bessel ratio by a continued fraction. I find no estimate there of the operator norm of **all** remaining invariant channels by $6(I_2/I_1)^4$. Vanishing of the Haar mean of one open matrix entry does not sum the surviving closed channels. For example, a fundamental SU(2) entry has Haar mean zero and mean squared modulus $1/2$, by the two equal column contributions to the norm of a row. The [integer lemma, L1139–1142](https://github.com/wirkung-research/ym4d-all13/blob/326c0bf008ac64d67ca8c31b33cd79485013601d/proofs/Ym4dTrue4dWilsonCore.lean#L1139-L1142) takes both $2\bar q<D$ and $\lambda\le2\bar q$ as hypotheses in integer units. The specialization at L1155–1162 still assumes the second bound. Neither declaration derives it for the Wilson operator.

**CHECKED · A separate exponent error.** Normalize a positive contraction $T$ to have vacuum eigenvalue one. The displayed recursion on its centered space is
$$
       \|T^d f\|^2\le q(\|f\|^2+\|T^{2d} f\|^2),\quad 0<q<1/2.
$$
For spectral value $x=e^{-m}$ it says $x^{2d}\le q(1+x^{4d})$. Thus $\cosh(2dm)\ge1/(2q)$. The bound on $m$ has denominator **$2d$**. The paper uses $d$. For an independent scalar check, use the fair two-sign chain with kernel $(1+xst)/2$, $0<x<1/2$. On the centered sign the recursion holds with equality for $q=x^{2d}/(1+x^{4d})$, yet $2q<x$. Hence even the stated exclusion $x\le2q$ does not follow from that recursion. A different premise $\langle f,T^d f\rangle\le q(\|f\|^2+\|T^d f\|^2)$ would give the $d$ formula. For $d>1$ that version bounds $x^d$ by $2q$, still not $x$ by $2q$.

**ARGUED · Decision.** An independently established uniform recursion with the factor of two repaired would still be useful. Demand the full norm bound on a fixed physical slab first. Test a second orthogonal invariant channel immediately after the spoke integration. A large Rayleigh quotient refutes that proposed constant. Small quotients on a chosen span leave its complement unpaid. I give this passage no credit as a crossover estimate. This objection is specific to the displayed implication. The rest of the manuscript deserves a separate check.

## 3 · Make an auxiliary twist depend on both copies

**PROVED · The tool.** [D'Ambrosio, Theorems 1–2 and Proposition 3.1](https://hexagonmath.org/pdf/2612.05908v1#page=5) treats homogeneous grand-canonical Bose–Hubbard tori with repulsion. Positive limiting condensate density gives positive static stiffness uniformly over the transverse frequencies specified there. In the hard-core case the bound is $2\exp[-8/(n_0-1/L)]$ for $n_0>1/L$. Zero temperature is taken by cooling the finite-volume response. The key is a mixed derivative involving two twists.

Fold two copies into channels with nonnegative hopping weights. The free-energy Hessian $Q$ in edge phases is positive semidefinite at zero. Put the physical phase $A$ on both channels and an auxiliary phase on them with opposite signs. On each transition use the midpoint of its two occupation-dependent values. For each anchor $u$ weight an antisymmetric divergence-free flow $I_u(x,y)$ by the folded occupation difference and divide by the two symmetrized correlations $S_{xu}S_{yu}$ and the hopping coefficient. The unwanted current term then has the form
$$
 \sum_{u,x,y} I_u(x,y)\,[F_u(y)-F_u(x)]=0 .
$$
The remaining mixed derivative is explicit. Cauchy–Schwarz in $Q$ and an upper bound $D_B$ for its auxiliary diagonal give $\Upsilon(A)D_B\ge2(\sum A_{xy} I_u(x,y))^2$. The price of the denominators in $D_B$ is decisive. [Table 1 and the paragraph below](https://hexagonmath.org/pdf/2612.05908v1#page=12) delimit the formalization. The paper explicitly leaves the flow inequality and the main stiffness results outside its reported Lean checks.

**ARGUED · Transfer and quick failure.** After the exact spoke integration in §2, look for a two-copy infinitesimal variation of the signed four-kernel difference in row 2553. Ask if its unwanted term is a **gradient** around each contractible loop. A nonzero circulation on one square prevents the proposed cancellation for all divergence-free flows. In particular, parallel transport of a Lie-algebra axis around a plaquette returns its adjoint rotation, which need not fix that axis. Test with noncommuting holonomies before optimizing weights. A scalar cancellation in a common Cartan direction misses this test. Also, stiffness is a lower bound on a response. It does not have the sign of the upper estimate on $h$. Only the cancellation looks transferable.


## 4 · Turn a spectral count into a rational majorant with a double zero

**PROVED · The tool.** In [Lucian Jasper Domeisen's 22 December manuscript, Theorem 2 and §3](https://github.com/lucianjasperdomeisen/beat-lieb/blob/5c946c8e0774473e9f6eb89089029f5b9104500b/work/proof.tex#L55-L69), write $1/\kappa_j$ for the positive eigenvalues of $(-\Delta)^{-1/2}V(-\Delta)^{-1/2}$ on $\mathbb R^3$, $0\le V\in L^{3/2}$. The claimed gain over a single resolvent comes from proving
$$
 P(t)=\sum_j {\sqrt t\over\kappa_j(\kappa_j+t)}
 \quad\text{is nondecreasing and bounded by}\quad
 {1\over 4\pi}\int V^{3/2}.
$$
The derivative of one summand changes sign. The [commutator argument](https://github.com/lucianjasperdomeisen/beat-lieb/blob/5c946c8e0774473e9f6eb89089029f5b9104500b/work/proof.tex#L373-L391) supplies the sign after summation. For smooth compactly supported potentials, a positive multiple of $P'$ is an integral of squared Hilbert–Schmidt norms involving $[\partial_i,(-\Delta+tV+E)^{-1}]$. The [short certificate](https://github.com/lucianjasperdomeisen/beat-lieb/blob/5c946c8e0774473e9f6eb89089029f5b9104500b/work/proof.tex#L140-L162) majorizes $1_{\kappa\le1}$ by a positive multiple of
$$
 {(\kappa-28)^2\over\kappa(\kappa+4)^2(\kappa+36)^2},
$$
normalized at one. It decreases up to one and is nonnegative elsewhere. Partial fractions give a positive coefficient of $P(36)$ and negative coefficients of $P'(4),P'(36)$. Their signs now help. The author's [verification report](https://github.com/lucianjasperdomeisen/beat-lieb/blob/5c946c8e0774473e9f6eb89089029f5b9104500b/work/lean/TRUST_REPORT.md#L1-L15) separates the final count from the full generality of Theorem 2. I have not verified the constants or priority.

**CHECKED · A direct use on (3).** For $A=A_i$, let $R_p=(I+pA)^{-1}$. A computable-in-principle upper bound on the slow spectral weight of a vector $f$ comes from
$$
 \|1_{[0,\delta]}(A)f\|^2\le
 \Big({1+p\delta\over1-\delta/b}\Big)^2
 \|[I-A/b]R_p f\|^2,\qquad b>\delta .
$$
This follows pointwise on the spectrum. The numerator kills an unwanted band at $b$. For a fast component concentrated *at* $b$ the saving is exact. The right side is just a combination of $\|f\|^2,\langle f,R_p f\rangle,\|R_p f\|^2$ since $AR_p=(I-R_p)/p$. Try the two vectors $a_i$ and $T_i^*b_{i+1}$ separately, keeping their cross term by polarization when both diagonal estimates are available to two-sided accuracy. A bound on two diagonal terms from above alone does not justify subtracting their upper bounds.

**ARGUED · Faster test.** Compare the rational price with the one-pole price on a two-band model *before* working on it. A broad fast band near the wrong zero can make the new price larger. A single atom also shows that the continuum sign of $P'$ does not follow from spectral positivity. Use the elementary square here. Any signed cancellation finer than that needs a Wilson-specific identity.

### A concrete upper certificate for the first experiment

**CHECKED · Combining 1 and 4.** Set $Y=X_{i+1}$, $X=X_i$. For any function $g_i(X,Y)$ with $E[g_i\mid X]=0$, put $e_i=b_{i+1}-E[g_i\mid Y]$. These may be vectors. The following bound comes from inserting that decomposition, using $E[g_i\cdot a_i]=0$ and summing (1).
$$
 r_{js}\le
 \underbrace{\left({\sum_{i<k} E\|g_i\|^2\over k^2 V_s}\right)^{1/2}}_{\text{cost of the centered terms}}
 + {(\sum_{i<k}E[a_{i+1}\cdot e_i])_+\over k V_s}.               \tag{4}
$$
Indeed the first term uses $\sum E\|a_{i+1}-a_i\|^2\le V_s$. Taking $g_i=\phi_i(Y)-E[\phi_i(Y)\mid X]$ gives $E[g_i\mid Y]=B_i\phi_i$ and $E\|g_i\|^2=\langle\phi_i,B_i\phi_i\rangle$. With $\phi_i=p(I+pB_i)^{-1}b_{i+1}$ the residual is precisely $(I+pB_i)^{-1}b_{i+1}$. This also explains how a good proxy can replace an exact inverse. The residual still has to be measured against the propagated *other* reading.

**ARGUED · What to try first on paper.** On these same conditional laws pick a small family of gauge-invariant functions of the second separator. Include spatial differences of local stress readings before including winding data. Use their Gram matrix of conditional variances given the first separator. Fit the forecast by solving the projected equation $B_i\phi_i\simeq b_{i+1}$ in that span. A sufficient pair of uniform targets is $\sum E\|g_i\|^2\le CkV_s$ and a second term in (4) bounded by $Ck^{-\epsilon}$, $\epsilon>0$, on enough common radii. The resulting sums over rounds converge. Components in the null space of that Gram matrix give no centered terms. A residual of fixed positive sign across a growing number of scales defeats this choice even if the fitted part is cheap. In the sign control of §1, exact inversion costs a factor $1/(1-\rho^2)$ per squared forecast. It stays bounded at fixed $\rho$ and grows like $k$ at $\rho=e^{-c/k}$. This is the first quantitative distinction I would check. I have no estimate of the residual for the Wilson family.

## 5 · Charge a high resolvent only to exceptional sites

**PROVED · The tool.** [Silas Hokanson, §12, Lemma 12.1 and (85)](https://hexagonmath.org/pdf/2612.05938v1#page=63) works with the cubic Anderson model with weak independent Bernoulli disorder, on compact energy intervals inside the open free band. In the final finite-volume step put $R=(H-E-it)^{-1}$ and $q_x=\operatorname{Im}R_{xx}=t\|R\delta_x\|^2$. A separately constructed partial imaginary potential controls some sites. Propagate control by the difference equation to sites from which all allowed forward paths of length $n$ reach them. Call the rest $B$. The large diagonal tail obeys
$$
                 \sum_{q_x>K^n} q_x\ \le C\sum_{x\in B}q_x .
$$
To compare resolvents, split the inverse of $I_B+itR_{BB}$ at singular value $1/2$. The well-conditioned part costs a Hilbert–Schmidt norm. Every discarded unit direction consumes at least $1/4$ of the squared Hilbert–Schmidt norm of $tR_{BB}$. Its rank, multiplied by a crude squared norm, is therefore affordable. Finally the exceptional sites fit inside a random set independent of the energy parameter. Integrating $q_x$ over real energy gives $\pi$ for each site, even if the set depends on the disorder. This is how small exceptional probability can pay for very large values.

**ARGUED · Transfer and failure.** In the Gram solve in (4), make any discarded family of separators or directions common to a range of resolvent parameters. Price its **spectral weight**. Its probability alone can be misleading. The source has a local difference equation and a diagonal sum rule. Neither is automatic for a conditional Wilson operator. To see the danger, give each sample a single unit spectral atom at a continuously random energy. For every deterministic energy the event of exact coincidence has probability zero. The random exceptional set nevertheless contains the entire spectral measure. Without the common exceptional set or a dominating weight, stop. The [project's actual statement](https://github.com/shok-ing/anderson-3d-lean/blob/94f1e30da53f2666f80596a6bbfefcaeaba2068c/spectrum/README.md#L1-L20) concerns absolutely continuous spectrum, quite a different conclusion from excluding spectrum.

## 6 · Compare the two halves of one variance array at every scale

**PROVED · The tool.** [Yan Ru Pei, Proposition 3 and Lemmas 4–5](https://hexagonmath.org/pdf/2612.05715v1#page=6) controls the variance of the energy error $W$ from cutting a two-dimensional disordered quantum spin square into tiles. Interactions can overlap and need not commute. The underlying disorder is iid, with square-integrable envelopes and bounded footprints. The normalized variance is at most $C[1/\log(2+\log R)+R/L]$ for dyadic tile side $R$ in side $L$. The mean error may be large.

Expose a tile in an order keeping every dyadic subsquare consecutive. A change in one cell costs at most the local envelope. It also costs at most the price of cutting a surrounding ring, since the identical inner systems then cancel. Off the rim those prices have independent inputs. Squaring their product bounds the fourth power of their minimum with only second moments. For the resulting truncated predictable variances $q_i$, compare half-square averages $A,D$. Refinement gains $(A-D)^2/4$ in the mean square. The same array must pay this at every scale. A stopped tilt of the second half forces a minimum discrepancy if the variance density stays high. Summing the discrepancies gives the slow logarithmic gain.

**CHECKED · Transfer and failure.** For Wilson links one can first condition on the entire intervening separator to separate the two sides of a ring. If two conditional prices have conditional second moments $a(O),b(O)$, the fourth-moment argument still needs $E[a(O)b(O)]$. Separate $L^1$ bounds fail when both equal $1/p$ on the same exterior event of probability $p$. Even with moments under control, constructing a fresh $q$ array at each level destroys the telescoping argument. I would use this as a test of proposed multiscale variance bounds, especially ones using (4) with different forecasts at each scale. The paper's logarithmic saving by itself is too slow for a sum over all geometric scales.


## 7 · Measure exactly what a coarse label loses

**CITED · The tool.** [C242, §§3–5, 22 December UTC](https://github.com/nihilist-narwhal/yang-mills/blob/89789ccddce611f1d4f8fb92f65bbecbbb62f37c/codex/research/242-records.md) separately normalizes a short and a long torus. Its concrete label sorts the absolute values of three smeared spatial winding traces and keeps the order and signs. This gives 48 outcomes under the symmetry assumptions there. Reported simulations and fitted eigenvalues are exploratory. The algebra works for any finite partition.

**CHECKED · Derivation and refinement.** Take even $D$ on the SA test, put $M=T^{D/2}$, $K=M^2$ and $P=e^{-h}$. Use symmetric nonnegative kernels in spatial Haar coordinates. The key laws are
$$
 r(dx)={K(x,x)\,dx\over Z_D},\quad
 q(dx\,dx')={K(x,x')^2\,dx\,dx'\over Z_{2D}},\quad
 p_x(dy)={M(x,y)^2\,dy\over K(x,x)} .
$$
The last law is the short-period midpoint given the starting slice. For a label $A=A(x)$ let $r_i=r(A=i)>0$ on the retained labels, $q_{ii}=q(A=A'=i)$. Set $\psi_x=\sqrt{dp_x/dy}$, $F_x=|\psi_x\rangle\langle\psi_x|$, $\rho_i=E_r[F_x\mid i]$ and $H_A=\sum_i q_{ii}/r_i$. Then
$$
 P H_A=\sum_i r_i\operatorname{Tr}\rho_i^2=1-\eta_A,\qquad
 \eta_A=E_r\|F_x-\rho_A\|_{\rm HS}^2,\qquad
 h=\log H_A-\log(1-\eta_A).                                 \tag{5}
$$
Indeed the inner product of two features is $K(x,x')^2/[K(x,x)K(x',x')]$. Average over two independent short starts with the same label, drawing the label with weights $r_i$. This proves the first equality. Each projector has squared norm one. Conditional variance gives the second.

**CHECKED · A lower test with a location.** For any finer label $B$ the tower law gives
$$
 P(H_B-H_A)=E_r\|\rho_B-\rho_A\|_{\rm HS}^2=\eta_A-\eta_B .
$$
Starting with the constant label shows $H_A\ge1$. Thus $\log H_A>1/100$ excludes this box. Every increase under refinement locates information the preceding record missed. If the short label is uniform on $m$ bins, $H_A=m\,q(A=A')$. Replacing $r_i$ by the long-period marginal without symmetry would be an error. A small fitted largest eigenvalue can coexist with a large sum of many modes.

**CITED and CHECKED · A numerical reading of the test.** In [C242's table](https://github.com/nihilist-narwhal/yang-mills/blob/89789ccddce611f1d4f8fb92f65bbecbbb62f37c/codex/research/242-records.md#L21-L32), at $N=2D=12$ and $\beta=2.45$, the SU(2) plug-in estimate of $H_A-1$ is $0.33$. Even with no unresolved information the allowed excess is $e^{0.01}-1$, about $0.01005$. If the population value were $0.33$, one would already have $h\ge\log 1.33>0.28$. This is a diagnostic for a small unmatched box. The simulation gives no rigorous rejection, and I did not rerun it.

**ARGUED · First measurement to request.** Refine signs and order by the first nonzero spatial Fourier modes and then by local orbit data. Use only common transformations of the two compared slices. Independently resetting the signs destroys the coincidence event. The [C241 bridge](https://github.com/nihilist-narwhal/yang-mills/blob/89789ccddce611f1d4f8fb92f65bbecbbb62f37c/codex/research/241-bridge.md) offers an Abelian control. A wave that retains order-one correlation there should register even after the winding label. Nothing about finitely many such lower tests proves that the rest are cheap. For that direction use §8.

## 8 · Replace perfect reconstruction by one reference law per label

**PROVED · The tool.** [George, Berta and Tomamichel, Theorem 1.1](https://arxiv.org/pdf/2612.34883#page=6) interpolate, for finite-dimensional states, between minus the base-two logarithm of optimal recovery fidelity at order $1/2$ and conditional mutual information at one. They put the square root of recovery fidelity into a norm on a purification and interpolate that norm with its other endpoint. The resulting quantity is additive and decreases under processing of either terminal. Processing the middle register is a different operation. I use the idea of choosing one recovery channel below. The classical calculation is in nats and does not require a continuum extension of the quantum theorem.

**CHECKED · An upper test to pair with (5).** For each short label choose any probability density $\nu_i$ for the midpoint. Write $\mathcal A$ for Hellinger affinity and $D_{\rm KL}$ for relative entropy. Define
$$
 d=E_r[1-\mathcal A(p_x,\nu_{A(x)})^2],\qquad
 J=E_r D_{\rm KL}(p_x\Vert\nu_{A(x)}).
$$
Testing $\rho_i$ on $\sqrt{\nu_i}$ and using Cauchy–Schwarz gives
$$
 1-\eta_A\ \ge\ \sum_i r_i
    \left(E[\mathcal A(p_x,\nu_i)^2\mid i]\right)^2
       \ \ge\ (1-d)^2 \ \ge\ e^{-2J}.
$$
For the last inequality apply Jensen to $\mathcal A=E_{p_x}\sqrt{\nu_i/p_x}$ and then average. Thus
$$
 \boxed{\log H_A\le h\le\log H_A-2\log(1-d)\le\log H_A+2J.}       \tag{6}
$$
For the exact mixture $\nu_i=E[p_x\mid i]$, $J=I(X;Y\mid A)$ in the short torus. Any other reference adds the mean divergence of that mixture from the reference. This lets one use a tractable trial law. An equal allocation, for example, is $\log H_A\le1/200$ and $d\le1-e^{-1/400}$. The second requirement is an **average over starts**. A pointwise theorem is unnecessary.

**CHECKED · How to look for a bad residual.** With the exact mixture, reveal the midpoint in successive records $Y_1,\ldots,Y_b$. Ordinary conditional mutual information adds as $\sum_i I(X;Y_i\mid A,Y_{<i})$ if the records generate the midpoint. For an incomplete list append the unobserved part. Any partial sum gives a lower test on this particular entropy budget. To see why the bounded alternative can be much better, let $Y=X$ deterministically with one atom of mass $1-\varepsilon$ and $m$ equiprobable rare atoms sharing mass $\varepsilon$. Use the constant label and the common atom as reference. Then $d=\varepsilon$, while even the optimal entropy cost is the binary entropy plus $\varepsilon\log m$. Rare perfect records can exhaust the entropy budget without spoiling the bounded test. Conversely if every outcome has the same midpoint law, $d=0$ with that law. This checks the normalization.

**ARGUED · What would end the attempt.** A cheap first diagnostic is within-label discrimination of two starts by one gauge-invariant midpoint measurement. Any recorded statistic increases affinity, so a measured deficit is a lower bound on the full deficit for the same trial law. Failure of a trial law calls for checking the best one. Its optimal average squared affinity in bin $i$ is $\|\rho_i\|_{\rm op}$, since the integral kernel is nonnegative and taking absolute values cannot decrease the quadratic form. The best such test is still a spectral problem. A label rich enough to make $d$ tiny may already have $\log H_A>1/100$.

## 9 · Switch a disconnected replica component before paying for a cut

**PROVED · The tool.** [Pei, Lemma 3 and the proof of (1), pp. 2–3](https://hexagonmath.org/pdf/2612.05729v1#page=2) obtains $o(L)$ mutual information across a planar Ising annulus with stationary integrable nearest-neighbor couplings, including signed ones, at finite positive temperature and zero field. Draw two replicas. Color each site by the product of its signs. Open a bond satisfied by both replicas with probability $1-e^{-4\beta|J_e|}$. Between opposite colors the two energies cancel. In one color with no crossing, flipping both replicas on the open components meeting the inner set exchanges the inner patterns up to sign. It preserves weights. Closing a cut of total absolute coupling $D$ costs at most $4\beta D$ in negative log probability. The information is bounded by $2\log2+4\beta ED$. Planar circuits and uniqueness of the infinite cluster of a color supply the small cut.

**CHECKED · A bounded Wilson version of the question.** Given two short starts $x,x'$ in the same label, compare $p_x\otimes p_{x'}$ to $p_{x'}\otimes p_x$. Their affinity is $\mathcal A(p_x,p_{x'})^2$. Its deficit is at most their total variation distance, by $\sqrt{ab}\ge\min(a,b)$. Thus an involution of two conditioned histories that preserves measure and exchanges the midpoints on an invariant event of probability $1-e(x,x')$ gives $\eta_A\le E e(x,x')$. On that event the output submeasure is shared, regardless of what happens on its complement. This is the scale of success needed for (5).

**ARGUED · Why a raw-link version is a poor bet.** Conditioning on unordered pairs of raw links keeps gauge-frame information. In the related cover experiment `library/gap-solve43-astra62.md` L46–92 derives a decoder using the locally preferred pairings and plane holonomies. `library/gap-solve38-astra62.md` L127–143 already treats parity of slice matchings. Neither is a theorem about the conditional experiment just defined. Both warn that preserving too much of the configuration makes the label reconstructible. Integrate internal gauges and the interior of physical cells before looking for an exchange. A single projected two-replica bond without the required invariance defeats the flip. Even a subarea information bound growing like $\log L$ would miss (6).


## 10 · Move the two forecasts onto a common Gaussian field

**CITED · The tool.** [Genovese, Mikulincer and Piana, Theorem 1.2 and (4.4)–(4.5)](https://arxiv.org/pdf/2612.32699#page=22) transfer functional inequalities between Ising spins and their Hubbard–Stratonovich mixture. In their positive-definite normalization the continuous Poincaré constant $C$ gives a spin Glauber constant at most $1+\beta\lambda_{\max}C$. Split the variance at the Gaussian variable. Conditional spins tensorize. The derivative of the conditional mean is a covariance with the conditional score. Bound the score covariance as an operator before summing any coordinates. This avoids a factor equal to their number. The reverse direction has a different price. The paper gives the detailed argument for logarithmic Sobolev transfer and indicates the parallel Poincaré argument at [Theorem 1.2](https://arxiv.org/pdf/2612.32699#page=5).

**CITED · Existing ingredient.** `library/gap-blockstep-astra62.md` L272–300 already uses a Gaussian diagonal on every plaquette. There the independent-bond smallness test fails by a triangle lower bound for $\beta\ge1$. I reuse the exact split and retain the interacting auxiliary marginal. Here is what the new transfer principle gives at that point.

**CHECKED · A directional calculation on the actual measure.** Restrict this calculation to bipartite even periodic four-tori, with periods at least six. Pinning the exterior of any parent is allowed. Orient links from even to odd. The two paths along a plaquette from one even corner to the other have unit quaternions $w_p,w'_p$ through its two odd stars. With $g_p$ a standard real four-Gaussian,
$$
 E\exp(\sqrt\beta\,g_p\cdot(w_p+w'_p))
                 =\exp[\beta(1+w_p\cdot w'_p)].
$$
The difference from the Wilson weight is a constant. Use one such variable per plaquette. Given $g$ the unpinned links factor over odd stars. Given the links the Gaussians are shifted independently. Write $\nu$ for the resulting marginal of $g$ conditional on the exterior. It is generally far from a product.

For a function $f$ of the links put $\widehat f(g)=E[f\mid g,O]$. Its derivative in a scalar unit field direction $t$ is the conditional covariance with
$$
        \sqrt\beta\sum_p t_p\cdot(w_p+w'_p).
$$
Each odd star has 24 incident plaquettes. Cauchy–Schwarz bounds the square of its unscaled contribution by $24\sum_{p\ni o}|t_p|^2$. Conditional independence sums variances and each face occurs twice. Taking a supremum in $t$ for each scalar output and summing outputs yields
$$
             E_\nu\|\nabla\widehat f\|_{\rm HS}^2
             \le48\beta\, E\operatorname{Var}(f\mid g,O).        \tag{7}
$$
The estimate holds for bounded readings at each fixed cutoff by differentiating the compact integral. For a vector, variance denotes the sum of component variances. A countable sum follows by finite projection and monotone convergence.

**CHECKED · Why connect this to §1.** Leave a whole intervening cell between paired separators, taking $k$ a smaller constant times $\sqrt n$. Then no odd star touches both. Conditional on $(g,O)$ their readings are independent. Consequently
$$
 C_s=E_\nu[\widehat a_i\cdot\widehat b_{i+1}],\quad
 E\operatorname{Var}(a_i\mid g,O)
       \le E\operatorname{Var}(a_i\mid X_{i+1})=\|A_i^{1/2}a_i\|^2 .
$$
Include the origin in $O$ here. The inequality follows by conditioning also on $X_{i+1}$, which adds nothing once $g,O$ are known. The analogous bound with the layers exchanged holds for $b_{i+1}$. The two gradient budgets in (7), each summed over all $k$ steps, are therefore at most $48\beta V_s$ each.

Take the nonnegative operator associated with the auxiliary Dirichlet form $\beta^{-1}E_\nu|\nabla f|^2$ for $\beta>0$, fiberwise over $O$. The smooth positive finite-dimensional Gaussian mixture permits the closed gradient form, or one can state the following using any subspace reduced by that form. Keeping only the spectral part below $\tau$ changes the averaged signed pairing by at most $48 V_s/(k\tau)$. Indeed on the complementary subspace the squared norm is at most the form divided by $\tau$, and (1) pays for both sides. This is a second realization of the test, with **local derivatives** and no singular decomposition of a long kernel. It is conditional on the indicated geometry. The derivation of (9) below uses only local parity after the first round. The full-torus reflection step of the plan retains its own period assumptions.

**CHECKED · Failure of the easiest version.** In the unpinned case at $g=0$, all links are Haar. Each quaternion path has covariance $I_4/4$. Two distinct paths have a private Haar link, so cross terms vanish. The negative log density of $\nu$ has Hessian $(1-\beta/2)I$ there. A uniform strictly positive Hessian proof already fails at $\beta=2$. This calculation leaves Poincaré and the directional estimate undecided. The real question is how much of these *two particular* conditional means lies in the low auxiliary spectrum. A global dimension-free bound after erasing the factor $\beta$ would be a strong additional hypothesis.

## 11 · Test stability of a plaquette before contracting a spherical polynomial

**PROVED · The tool.** [Ian D'Ambrosio, Theorems 1.1–1.2, 3.1 and 4.1](https://hexagonmath.org/pdf/2612.05780v1#page=4) treats ferromagnetic pair rotors on finite graphs, including four components. The zero-free domain for each field is $\operatorname{Re}h_1>|\operatorname{Im}h_\perp|$. Anisotropic transverse couplings must obey a norm domination by the first component. In stereographic coordinates homogenize the polynomial, including the boundary at which the chart has a pole. A heat-flow argument preserves zero-freeness in the Lie ball. At long time the spherical average remains. If the average vanished, the leading generic linear harmonic would force a zero. The resulting contraction lets one integrate one spin at a time in polynomial approximations to pair Boltzmann factors. Omitting the chart boundary makes the contraction false even on a circle.

**CHECKED · The four-component coincidence is deceptive.** Write $q(z)=(\cos z,\sin z,0,0)$ in a common complexified quaternion circle. For $z=\pi/4+it$, both $q(z)$ and $q(-z)$ satisfy the forward condition, since $\cosh t>|\sinh t|$. Give the four links, in the convention $U_1U_2U_3^{-1}U_4^{-1}$, the values $q(z),q(z),q(-z),q(-z)$. The analytic continuation of the half trace is $\cos(4z)=-\cosh(4t)$. For every $0<\epsilon<1$, choose $\cosh(4t)=1/\epsilon$. Then the natural plaquette approximant $1+\epsilon\,\operatorname{tr}(U_p)/2$ vanishes inside the proposed domain. This invalidates that direct local stability argument. It says nothing about zeros of the integrated partition function. A viable replacement would have to exploit compatibility of several plaquettes or a different domain.

## 12 · Convert a normal derivative into spherical curvature

**PROVED · The tool.** [Tang and Wang, Theorems 1.1 and 1.3, (1.12)](https://arxiv.org/pdf/2612.33009#page=3) characterize when the Dirichlet heat kernel on a convex spherical domain is log-concave in the spatial variable at every positive time. For a fixed pole the domain must fit in its radius-$\pi/2$ ball. For all poles the diameter must be at most $\pi/2$. Extend the equation to a degenerate parabolic equation in the Euclidean ball. The tangential Hessian of a restriction equals the ambient Hessian minus the outward normal derivative times the metric. The first part has a concavity estimate. The equation for derivatives supplies the normal term by comparison to a kernel in two higher dimensions.

**CHECKED · Transfer and failure.** A single SU(2) link has log conditional density $\beta\langle J,u\rangle+\text{constant}$ on $S^3$. Its spherical Hessian is exactly $-\beta\langle J,u\rangle g$, with the whole sign coming from the normal term. A cap about $J$ is attractive. But if the staple sum vanishes the law is Haar, and on the back hemisphere the curvature of the log density reverses. The paper's killed kernel cannot just replace this full conditional law. Price exit and return, or exhibit an invariant restricted domain. A bound that silently throws away either part fails at this first example.

## 13 · Carry a changing norm through the whole product

**PROVED · The tool.** [Li, Ke, Qiu and Zhang, §3.2 and Proposition 6.1](https://arxiv.org/pdf/2612.32945#page=7) study Kuramoto–Sivashinsky evolution on the line. A direct primitive energy estimate charges the integral of the velocity cap to the power $4/3$. Even polylogarithmic velocity growth spoils a fixed exponential rate this way. They use a weight adapted to the gap above a convex envelope. The material derivative of the gap produces a favorable contact-velocity variance. Matching weights on successive time pieces leaves a finite-interval estimate of the form $\log\|S\|\le r_*J+C(1+M^p)$ for duration $J$ and speed cap $M$ under their clamped-interval hypotheses. Only the two unfinished pieces and norm conversion pay the large endpoint price. The rate from a finer scale enters with coefficient one.

**CHECKED · Transfer and failure.** For the $T_i$ of §1 choose positive invertible changes of norm $W_i$. Then
$$
 T_{k-1}\cdots T_0=W_k^{-1}
 (W_kT_{k-1}W_{k-1}^{-1})\cdots(W_1T_0W_0^{-1})W_0 .
$$
If step $i$ has log price $-\gamma+e_i$, the endpoint log price plus $\sum e_i$ must be less than $\gamma k$ by a growing margin. Price the endpoints on the propagated readings if possible. Taking a fresh weight on the incoming and outgoing copies of every cut inserts extra changes of norm. Test the identity channel first. Artificial contraction from $W_i=e^{-i}I$ is exactly reversed at the last endpoint. A promising gauge weight has to be the **same function on both uses of a separator** and cannot be chosen after observing the sign of the final pairing.


## 14 · Lift a correlation bound to the whole reflection space

**PROVED · The tool.** [Liu, Shao, Shi, Xu and Zhang, (A.165)–(A.167), pp. 199–202](https://arxiv.org/pdf/2612.31833#page=199) give a particularly useful argument inside a paper on two-dimensional critical Ising magnetization. They work here with a **positive homogeneous field**. Positive association for nonnegative smearings and an input covariance decay imply the same exponential rate for bounded Lipschitz cylinder functions. For coordinate Lipschitz constants $a_i,b_j$, put $L_X=\sum a_i X_i$, $L_Y=\sum b_jY_j$. The two pairs $L_X\pm F$ and $L_Y\pm sG$ are increasing for either $s=\pm1$. Add the association inequalities with matching signs. The mixed terms cancel, giving
$$
       |\operatorname{Cov}(F,G)|\le\sum_{ij}a_i b_j\operatorname{Cov}(X_i,Y_j).
$$
Positive and negative parts handle signed tests. The constants may depend on the cylinder. The rate must be common. After reflection positivity passes to the limit, Cauchy–Schwarz and time doubling prove contractivity in the quotient norm. The spectral projection argument at the start of this report then applies on a dense set.

**ARGUED · Transfer and failure.** As a second route to identifying the physical sector, ask for a generating family of invariant coordinates with this comparison on separated reflected cylinders. Do not silently assume a lattice ordering. For a Haar SU(2) holonomy with half trace $x$, the half trace of its square is $2x^2-1$. They are not associated over their full joint law. For example the increasing event $x\ge0$ enlarged to $x\ge-a$ with $0<a<1$, and the increasing event $2x^2-1>2a^2-1$, have negative covariance. By symmetry the latter event has conditional probability $1/2$ of the former, whose unconditional probability exceeds $1/2$. Thus the natural list containing a loop and its double traversal cannot support a blanket association proof. A genuinely separated estimate or the lane's stress detector could still work.

## 15 · Control many modes by a determinant across common collars

**PROVED · The tool.** [Pei, Proposition 2.1, pp. 3–8](https://hexagonmath.org/pdf/2612.05720v1#page=3) treats planar critical random-cluster connectivities for $1\le q<4$, with the paper's point-limit inputs. Install the *same* annuli for every entry of a matrix of tests. Keep just the crossing and partition records necessary to decide the connectivity event. A tail estimate for the number of crossing clusters controls the Hilbert–Schmidt norms of the transitions. A determinant of order $s$ is a matrix element of the $s$th exterior power. If each transition has Hilbert–Schmidt norm at most $B$, the first $s$ singular values have product at most $(B/\sqrt s)^s$. Multiply over collars, paying the norms of the endpoint tests only once. Small high-order determinants need not imply small first-order correlations. The paper uses them to organize radial exponents.

**CHECKED · SA version with a stated price.** Suppose $D=q d$ with integer $q>2$. List the eigenvalues of $(T/\lambda_0)^d$ as $1=x_1\ge x_2\ge\cdots$ and suppose $\sum x_i^2\le B^2$. If $x_2\le\rho<1$, then for $J\ge2$
$$
 h\le2\log\left[1+(J-1)\rho^q+
                  B^2\left({B\over\sqrt{J+1}}\right)^{q-2}\right].          \tag{8}
$$
Indeed $x_{J+1}\le B/\sqrt{J+1}$. Peel off two powers in the tail and discard the favorable denominator $\sum x_i^{2q}\ge1$ in the log expression. This homogeneous version needs only the singular-value count. Exterior powers become useful for different successive maps. Keep the **same** spatial cube when testing shorter times.

**ARGUED · Fast failure.** Try a common finite-dimensional span of dominant boundary functions plus a Hilbert–Schmidt estimate on its complement. Changing the span without controlling its transport breaks the interpretation. An arbitrarily large multiplicity at one fixed positive energy kills a uniform $B$. Two nearly unit modes spoil the leading term even when all higher determinants vanish. Moreover, raising $q$ shortens $d$ at fixed $D$, so the estimates on $B,\rho$ must be repriced. No FK crossing-tail bound is available here for four-dimensional SU(2).

## 16 · Remove exceptional histories once for all sparse projections

**PROVED · The tool.** [Bob Hough, Proposition 25, p. 15](https://arxiv.org/pdf/2612.35427#page=15) constructs a common submeasure in a walk on a labelled cube. Conditional on a typical face calendar, the submeasure loses $O(N^{-3})$ mass and bounds the density on every allowed sparse pair graph by $1+O(N^{-2})$ relative to its reference. Expand a row in centered components indexed by the subsets of earlier neighbors. Demand that the sum of their sup norms over *all* small subsets is tiny for each row. Now fix any graph with an ordering having few earlier neighbors. The global test implies each local test. Integrate the last row first, costing a factor $1+N^{-3}$ for that row, and continue backwards. No union over orderings is needed. Dense supports use a separate argument.

**CHECKED · Transfer and failure.** For (4), suppose one retained law controls all sparse separator readouts. The omitted contribution on event $E$ is at most
$$
 \sqrt{E[1_E\|a_i\|^2]\,E[1_E\|b_i\|^2]} .
$$
Divide by $V_s$ before declaring it negligible. If both readings equal a fair sign times $1_E$, their squared norms and the entire covariance equal $\Pr(E)$. Small discarded mass then loses all the relative information. In addition, a parity constraint on many fair bits is invisible on every proper marginal. A successful sparse test therefore needs both a relative exceptional-set payment and a dense-component estimate. The paper [credits the strategy to a ChatGPT draft](https://arxiv.org/pdf/2612.35427#page=4).

## 17 · Round many separation constraints with one rule

**CITED · The tool.** Tapio Rajala's [22 December grid note, §§2 and 5](https://github.com/tmrajala/ai-mathematics/blob/69315f882a1ff2daba92c8aace17aeb3d2708719/grid-multicut.tex#L280-L335) is a verification draft. On a full dyadic grid with unit deletion costs, give edges nonnegative lengths so that every path joining a demanded pair costs at least one. The proposed rounding cuts all demands with at most a dimension-dependent constant times total length. [The terminal extension argument](https://github.com/tmrajala/ai-mathematics/blob/69315f882a1ff2daba92c8aace17aeb3d2708719/grid-multicut.tex#L814-L973) uses randomly shifted dyadic bands of distance to terminals. Within a band of scale $t$, separate every pair farther apart than $t/2$. A path escaping the enlarged band already spends $t/2$. Components can therefore be sent to nearby terminals and each edge is charged in only boundedly many bands.

**CHECKED · Useful part even conditional on rounding.** Suppose for every nonnegative edge price $\ell$ a retraction and paths joining the images of all neighboring sites have load vector $m$ with $\ell\cdot m\le C\sum\ell$. Then a *single distribution* of retractions and paths achieves $E m_e\le C$ simultaneously. Otherwise separate their compact convex hull from the box $m_e\le C$. The separating vector must be nonnegative because the box is unbounded below. This contradicts the given price test. Averaging pullbacks gives a positive linear extension whose total variation is bounded by $C$ times any competitor's, by summing along the paths.

**ARGUED · Transfer and failure.** Try this if a trial family of separator deformations in (4) has to serve many stress components at once. A deterministic routing chosen separately for each component can accumulate unbearable worst-edge cost. The dual test asks for control for **every price**, then fixes the routing distribution before the input. Unit deletion costs, a full grid and scalar variation are real restrictions. A single bottleneck carrying many mandatory paths gives an immediate dual witness. A path integral involving noncommuting parallel transports also needs a holonomy error term. This draft supplies neither a weighted Wilson theorem nor that error.

## 18 · Contract free motion before counting winding paths

**PROVED · The tool.** [Pei, toric-code erasures, Lemmas 3.3 and 4.2](https://hexagonmath.org/pdf/2612.05712v1#page=5) gives a positive noise threshold at each independent erasure probability below $1/2$ on the square torus. Contract each erased cluster. First exclude nontrivial cycles contained entirely in erasures. A wrong minimum-cost correction now has a simple cycle in the contracted multigraph with nontrivial lift and at least half its paid edges in error. Otherwise flipping that cycle improves the correction. The erased connections along a simple contracted cycle use disjoint clusters. Their disjoint occurrence is what licenses the van den Berg–Kesten bound. Tilt displacement by $s>0$. Counting $m$ paid steps gives an expected count bounded by $L^2 e^{-sL}(4e^s\chi_s)^m$ on the good event, with $\chi_s$ the exponentially weighted erasure susceptibility.

**ARGUED · Transfer and failure.** In a center-sector expansion, contract a connected patch of free or ambiguous marks before counting the next paid step. Retain the lift's winding class. Test first for a winding all-free patch, then for an actual disjoint-occurrence estimate under the tilted law. Adjacent Wilson sheets can share Haar variables even on a simple contracted graph. Independent percolation probabilities cannot be substituted. Even success would address the charged part only. Two equally weighted neutral states give perfect twist ratios and $h=\log 2$.

## 19 · Count collisions from the last common ancestor

**PROVED · The tool.** [Junxi Qiu, Theorem 1.1 and Lemma 2.2](https://arxiv.org/pdf/2612.34408#page=5) estimates the first correction to the critical probability for range-$R$ bond percolation. In four dimensions the upper price for $V(R)p_c-1$ is of order $R^{-4}\log R$, where $V(R)$ is the number of possible neighbors. Compare the exploration to branching random walk. For a pair of descendants at generations $j\ge k$, split off the common path up to generation $r$. Only $j+k-2r$ increments remain in their difference. Separate ancestor pairs and pairs with different roots. For common-root branching, $u=j-k,v=k-r$ give effective length $u+2v$ with order $\ell$ choices at length $\ell$. The return estimate in dimension four contributes order $R^{-4}\ell^{-2}$. Summing the product explains the logarithm.

**ARGUED · Transfer and failure.** Try the same accounting when bounding the error of independent arm growth in a surface expansion. Pay common ancestry once and sum the residual walk under the actual transition law. A single contact that forces a character cancellation or changes the sign of the remaining weight precludes treating the error as a lost infection. The logarithm is also a warning about marginal dimension. It does not determine the Yang–Mills running coefficient.

## 20 · Test the extreme layer of a putative conserved observable

**PROVED · The tool.** [Z. C. Tu, Theorem 1 and Lemmas 3–6](https://arxiv.org/pdf/2612.32158#page=6) rules out nonscalar finite-range additive eigenoperators for conjugation by the three-dimensional nearest-neighbor Ising transfer matrix at strictly positive finite couplings. Coefficients may vary by position. Take a maximal diagonal width among Pauli strings and organize them by flip set. The outermost neighbor of a finite diagonal layer has a unique predecessor. A term already spanning both extremes cannot depend on that new spin. Subtract the two evaluations of the exterior spin. A nonzero hyperbolic sine times the coefficient must vanish. The remaining one-ended cases need a second extremal argument. Global spin reversal is outside the class.

**ARGUED · Transfer and failure.** Test exact invariance of a fixed-support spin-network candidate for a slow mode in §1 by varying a boundary link with a unique incident extremal path. Project the new dependence onto an irreducible character. Another term with the same exterior representation can cancel it, so unique geometric incidence alone is insufficient. Even an exact rigidity theorem misses approximate modes on growing supports. A conserved vector and a sequence of Rayleigh quotients approaching one pose different questions.

## 21 · Separate a fitted slow pole from a certified support edge

**CITED · The tool.** [Aliberti et al., §2.1, eqs. (4)–(6)](https://arxiv.org/pdf/2612.32610#page=3) propose a consensus fit to the finite $z$-transform of equally spaced Euclidean data. A component $q^n$, $q=e^{-E\Delta t}$, contributes $(1-(q/z)^N)/(1-q/z)$. On circles where the omitted power is small one fits rational approximants, screens stable real poles in the unit interval across fits and refines their amplitudes in time. A smeared inverse-Laplace reconstruction estimates a different object. The paper compares these procedures on examples.

**CHECKED · Transfer and failure.** The exact finite expression has a removable singularity at $z=q$. A fitted pole is a model for the extension of the data. For a positive spectral measure supported on $q\le q_*$, the moment matrices must obey
$$
      [C_{i+j+1}]\ \preceq\ q_*[C_{i+j}] .
$$
Test on any polynomial and integrate $(q_*-q)|p(q)|^2$. This gives a one-sided way to challenge the inferred gap using the reflected stress correlations after taking the correct limits. On a thermal circle account for backward propagation first. Adding $\epsilon q_{\rm slow}^n$ with $q_{\rm slow}>q_*$ changes all measured entries by at most $\epsilon$ but changes the asymptotic edge. Stability of a fit or success at finitely many matrix sizes never closes this gap.


## 22 · Freeze a family of statements before judging a formal proof

**CITED · The tool.** [De Loera et al., §3](https://arxiv.org/pdf/2612.32282#page=13) report two supervised formalizations of the five-dimensional case of Kalai's face-count conjecture. They built the polytope library on the longer argument and reused much of it in the shorter one. The reported task counts are 530 and 156. The proofs also differ, so this is no controlled estimate of savings. [Alexander and Petersen, pp. 1–2](https://arxiv.org/pdf/2612.32601#page=1) trace statement and proof dependencies to rank useful transfers to Mathlib. Penalizing dependence on one project definition missed the eventual transfer of the definition with 59 lemmas. In the limited-budget comparison their uncertainty intervals include zero. A concrete design in [the rotor project](https://github.com/Nth-Research-Collective/research/blob/dfa6e75a8e058a08624c706681a2a497bde68a53/projects/lee-yang-rotors/README.md#L9-L28) puts the definitions and goal in a file importing only Mathlib, the solutions in a second file, and a type comparison and axiom check in a third.

**ARGUED · Transfer and failure.** Freeze a single finite Wilson family, the two conditioning maps, the exterior law, order of limits and the signed, averaged ratio. State (1)–(4) for an abstract chain using the same projections. Give a separate theorem identifying them with the specified Wilson projections. A formal proof of the abstract estimate leaves that identification and the estimate on the retained directions outstanding. Test whether replacing the Wilson law by the persistent sign example of §1 could satisfy the premises of the asserted *physical* conclusion. If so, inspect the premise carrying the rate. Two verifications sharing a wrong definition can agree perfectly. See §2 for the more immediate failure of assuming the desired bound. I did not run Lean or accept a repository's build report as kernel verification by me.

## Combining the tests on the two families

**ARGUED · Six tools, in two experiments.** Combine **1, 4 and 10** on A first, with **23** for selecting the radii where the joint test has to work. Use **7 and 8** together on the thermal problem if that route is active. The other sections give controls, possible later moves and reasons to stop. In particular §2 is a useful audit, with no physical rate to import.

### A signed upper test using separate one-sided data

**CHECKED · Removing a geometry restriction from §10.** Even if the lattice periods are odd, after the first complete round every parent occupies a proper subinterval of every axis, with at least a quarter of each circle omitted in cells. See the cell rule in `library/next-plan-2553-astra63.md` §§5.2 and 5.11. On fine meshes lift the parent and the one-plaquette neighborhood of all its free links to a rectangle in the covering lattice. This lift is injective since the omitted portions are wider than the two end collars. Assign parity there. Plaquettes outside this neighborhood are constant conditional on the exterior. Every free link still belongs to one odd star, pins are constants and the degree bound in (7) can only decrease. Thus (7) suffices on **all later levels**. The first four terms cost at most four in A. Nothing in this argument pays their margin in B.

**CHECKED · A version without cross terms between unknown forecasts on the right.** On a remaining split put $F_i=\widehat a_i$, $G_i=\widehat b_{i+1}$ and $\mathcal D=\beta^{-1/2}\nabla$ on the auxiliary law of §10. Include origins and exteriors in the scalar products, with derivatives only in the Gaussian coordinates. Write $\mathcal L=\mathcal D^*\mathcal D$, $R=\tau(\tau+\mathcal L)^{-1}$ and $Q(f)=\langle f,Rf\rangle$. For two vector fields $P_i,Q_i'$ and a test reading $w_i$ use the prices
$$
 U(f,P)=\|f-\mathcal D^*P\|^2+\tau\|P\|^2,\qquad
 L(f,w)=2\langle f,w\rangle-\|w\|^2-\tau^{-1}\|\mathcal Dw\|^2 .
$$
Use the adjoint and form domains respectively. Then $L(f,w)\le Q(f)\le U(f,P)$. The supremum on the left is attained at $w=Rf$. To see the upper bound directly, write $\langle f,w\rangle=\langle f-\mathcal D^*P,w\rangle+\langle P,\mathcal Dw\rangle$ and complete two squares. Equality is possible with $P=\tau^{-1}\mathcal D Rf$.

For each $i$, $2\langle F_i,RG_i\rangle=Q(F_i)+Q(G_i)-Q(F_i-G_i)$. The replacement of $I$ by $R$ in the average costs at most $48V_s/(k\tau)$ by $0\le I-R\le\mathcal L/\tau$ in form sense and (7). It follows that
$$
 r_{js}\le {48\over k\tau}
 +{\left[\sum_{i<k}
   \{U(F_i,P_i)+U(G_i,Q_i')-L(F_i-G_i,w_i)\}\right]_+
       \over 2k V_s}.                                                \tag{9}
$$
Take $\tau=(1+\log k)^2/k$. The first term is summable. In the second, the two upper prices are separate squares and the lower price uses the difference **linearly**. A common test for that difference can retain cancellation. Set the normalized contribution to zero if $V_s=0$, as in (2). Optimizing gives exactly the resolvent version, within the summable error of the original problem. The point of (9) is to permit inexact witnesses with a safe direction of error.

**CHECKED · What has to be evaluated.** For a smooth auxiliary field $P$ the weighted adjoint, component by component, is
$$
 \mathcal D^* P
 =\beta^{-1/2}(-\operatorname{div} P+g\cdot P)
   -\sum_p P_p\cdot E[w_p+w'_p\mid g,O].
$$
This follows by differentiating the density in §10. Its coefficients are one-star integrals. The last conditional mean splits into two such integrals. The expectations in (9) are still over the interacting marginal. As a check, if $F_i=G_i$ the best lower price on the difference is zero. If $F_i=-G_i$, taking the optimum gives a nonpositive signed contribution. Charging the absolute value gives the same cost for the two cases.

**ARGUED · Order of attack.** First use $P_i=Q_i'=0$ and predict $F_i-G_i$ from a common small set of spatial differences of local gauge-invariant readings. For trial functions $\psi_\ell$ the linear problem has matrix
$\langle\psi_\ell,\psi_m\rangle+\tau^{-1}\langle\mathcal D\psi_\ell,\mathcal D\psi_m\rangle$
and right side $\langle F_i-G_i,\psi_\ell\rangle$. Remove dependent directions. The optimal lower price in that span is the right side paired with the solution. Try star fields in the two upper prices only where the remaining cost is large. Use the same physical probes, radii and order of limits as A. A uniform bound by $C(1+\log k)^{-1-\epsilon}$ on the second term, or just a bounded sum on the required radii, would suffice. All these tests are proposals. I have no such Wilson estimate.

**CHECKED · A limit on what even optimal fields can do.** With $\sum_i\|P_i\|^2\le C k V_s$, the total reduction of $\sum\|F_i\|^2$ by the upper trials is at most $2\sqrt{48 Ck}\,V_s$ by (7) and the adjoint identity. The same holds on the other side. Thus cheap fields alone cannot absorb order $kV_s$ shared slow weight. Even unrestricted optimization of each upper price saves at most $48V_s/\tau$. The important task is getting sufficiently accurate **relative agreement or disagreement of the two readings**, or showing their individual propagated sizes are already small. A small absolute error as the mesh goes to zero need not suffice.

### A short thermal decision rule

**ARGUED.** Use even $D$ by fixing an even $r$ before selecting the sequence. Take the short and long laws on the *same* spatial cube. If $\log H_A>0.01$, discard that box. Otherwise try to spend the remaining budget on $d$ in (6). The allowed deficit is $1-\exp[-(0.01-\log H_A)/2]$. A partially observed midpoint can disqualify a proposed reference by data processing. It cannot certify one. If refining the start label raises $\log H_A$ too fast, the bottleneck is observable on the long torus. If it barely moves and the residual remains unbounded, the missing argument concerns unresolved short-period bridges. Neither outcome at one box settles the infinite subsequence.


## 23 · Select favorable scales before taking a spectral rate

**PROVED · The tool.** [Pei, Theorem 1.1 and §§3–4](https://hexagonmath.org/pdf/2612.05710v1#page=4) proves exponential decay of averaged boundary influence for finite-range ferromagnetic random-field Ising interactions in two dimensions at each fixed positive temperature, for almost every uniform field $h$. Site disorder is iid and may have atoms. If $m(L;h)$ is half the difference of the center magnetizations under plus and minus pins, the first step is
$$
                  \int_{\mathbb R}m(L;h)\,dh\le C/L .
$$
Differentiate half the difference of the two pressures in the common field. It is the **sum** of these nonnegative half-differences over free sites. Its integral is twice the weight of bonds to the changed pins, of perimeter order. Monotonicity compares the bulk terms to a common influence in a larger square. This pays for the inverse length. Fatou supplies a bounded average of $e^t m(\lfloor e^t\rfloor;h)$ on a sequence of long log intervals at almost every $h$. Shift a geometric sequence of radii by one common random log offset. Some offset has few bad tests.

The second step explains why those tests suffice. A long crossing nearly straight at one scale must pass through many separated thin rectangles. At a good scale a partition-function comparison bounds each crossing probability strictly below one. Choose the rectangles away from the final small subarc, reserving that neighborhood for finer tests. Enough straight parents on one branch then cost more than the number of encodings. A crossing would usually need $\gtrsim N^{1+\alpha}$ vertices for some $\alpha>0$, against expected available mass $O(N\log N)$ on the selected sequence. One sufficiently small annular crossing probability starts the exponential bound. The planar geometry and monotone pins are vital. A Wilson transfer of the pressure inequality at a prescribed coupling would be unjustified.

### The quantifier that can be dropped for the full shell test

**CHECKED · Conditional on row 2553's stated finite and limiting inputs.** The useful idea here is selection. For the *full* levels in that plan it is sufficient to have **positive upper density along some growing windows, on arbitrarily far ordered tails**. This is a change to the proposed target. The following is a hand derivation, with the finite sweep, L, reflected positivity, convergence of the unselected separated raw readings, character hypotheses and detector comparison all retained. See `library/next-plan-2553-astra63.md` L82–116, 224–304 and 359–423. It does not require Ising positivity inequalities.

Let $f_j=E[F^\circ\mid X(j)]$ be the unswept shell prediction, $q_j=\|f_j\|^2$, $M$ an upper bound on $\|F^\circ\|_\infty$. Write
$$
 W_j=\prod_s(1-r_{js})^2,\qquad
 B_N={1\over N}\sum_{N\le j<2N} W_j .
$$
All levels, both seams, one value of the exterior-averaged ratio per level. The exact multiplication of the plan's (8) with its (4)–(5) gives
$$
      W_j q_{j+1}\le D_0(q_j-q_{j+1}),\qquad D_0=\Gamma d^2>0 ,
$$
where $d$ here is the box conflict degree bound. If some ratio is one the left side is zero and nested prediction gives the inequality anyway. Put $\lambda=\log(1+1/D_0)$. Concavity on $0\le W\le1$ gives $\log(1+W/D_0)\ge\lambda W$. Thus
$$
       q_{2N}\le M^2\exp(-\lambda N B_N).
$$
The proposed replacement for the joint density assumption is
$$
  \boxed{\qquad \limsup_{N\to\infty}\ \limsup_{P\to\infty}\
               \limsup_{a\to0} B_N>0 .\qquad}                     \tag{10}
$$
The period $P$ and mesh $a$ range only along the matched refinements in the plan. The original joint density implies this since $\sum_s r_{js}\le C$, $\max_s r_{js}\le1-\eta$ give $W_j\ge e^{-2C/\eta}$. Conversely $B_N>c$ forces at least a fraction $c/(2-c)$ with $W_j\ge c/2$, hence on those same shells $\sum r_{js}\le\frac12\log(2/c)$ and $1-\max r_{js}\ge\sqrt{c/2}$. The product packages both tests. The actual relaxation is in the three upper limits. No strict separation on the matched Wilson class is claimed.

**CHECKED · Why favorable tails are enough.** Fix $c$ strictly between zero and (10). For unbounded integers $N$ there are arbitrarily large permitted periods, each with arbitrarily fine permitted meshes where $B_N>c$. Fix one such $N$ before using either tail. Set $k_N=\lceil4bN/u\rceil+1$ with $u$ the separation in L. At time $k_N u_a$ the distant reading is outside the last shell on sufficiently fine, large tori. Reflection positivity and the exterior prediction bound give for each fixed component of weight $d_i>0$
$$
    0\le K_{F_i}(k_N u_a)\le d_i^{-2} M^2
                                      \exp(-\lambda cN/2)
$$
on the favorable tails. This is **not** an upper limit over all cutoffs. The distinction matters.

For a fixed stress displacement $r$, fix an approximant $i$ of accuracy $\epsilon_i$ and an integer $1<l<k_N$. Put $\theta=(l-1)/(k_N-1)$. On those same tori, log convexity interpolates the approximant between $u_a$ and $k_N u_a$. Estimate the difference from the raw signal at $l u_a$ by the plan's (17), which uses L and the bounded reversed endpoint. The raw reading has a common ordered limit $K_r$ along any such choice. Taking mesh limits on the favorable subsequence at each favorable period and then those periods to infinity gives
$$
 \sqrt{K_r(lu)}
 \le \epsilon_i+
 (\sqrt{K_r(u)}+\epsilon_i)^{1-\theta}
 (M/d_i)^\theta\,e^{-\lambda cN\theta/4}.
$$
One may allow arbitrarily small positive errors on all endpoint bounds before taking these limits. No convergence of the approximants themselves is needed. Send $N$ to infinity through the chosen windows at fixed $i,l$, so $N\theta\to(l-1)u/(4b)$. Now send $\epsilon_i$ to zero at fixed $r,l$. This gives
$$
     K_r(lu)\le K_r(u)\exp[-\lambda c(l-1)u/(8b)] .
$$
For clarity, an individual character exceeding the corresponding consecutive ratio would exceed it on an open set by continuity. Log convexity propagates that strict excess to every later step. Full support would contradict the last mixture estimate. Pass to the selected character, then to the derivative at fixed separation. The stated detector hypotheses give $m_{\rm phys}\ge\lambda c/(16b)$. The antecedent **remains unproved**, so no physical rate has been established for Yang–Mills.

**CHECKED · Where averaging becomes legitimate.** At fixed torus and $N$, one may average $B_N$ over a menu of permitted cell origins of the tiling, split orders or sweep choices, each of which still performs the full internal translation average and has the same bounded $D_0$, shell spacing, support margins and unswept signal. Some choice attains at least that average for a finite menu. In fact one may take the best whole sweep and cover separately for each $j$ because the two $q$'s in the one-step inequality are unchanged. No dependence on a sampled configuration is permitted by this argument. No maximization separately over levels from incompatible covers is permitted either. This is where I would try the selection idea, together with (2) and (9). A bound on the average **product**, with the sign and variance in the prescribed order, would do.

**CHECKED · Fast failures.** A zero-one sequence equal to one just on $[4^n,2\cdot4^n)$ has window means one and zero along alternating subsequences. This separates the two frequency requirements on abstract scores only. A different failure occurs if the raw limit varies with the favorable periods. Then the inequality at each $N$ can belong to a different theory. Also the local-level alternative in the plan's §5.8 sums estimates over *all* later intervals to dispose of the remote residual. The sparse argument above cannot be inserted into that sum. Finally an integrated estimate in a free magnetic field need not imply anything at field zero. A spike of height one and width $L^{-1}$ centered at zero obeys the first integral bound.


## Other findings and watch list

### Direct gauge-theory claims

**CHECKED · New hep-lat listings.** [The Tuesday list](https://arxiv.org/list/hep-lat/new) had eight primary submissions. [2612.32610](https://arxiv.org/abs/2612.32610) supplies §21. [2612.34173](https://arxiv.org/abs/2612.34173) alternates stochastic moves and learned transport, with differentiable path weights. Its demonstrations are two-dimensional SU(2) and SU(3). A uniform error on a signed *difference* divided by $V_s$ would be needed here. [2612.33953](https://arxiv.org/abs/2612.33953) gaps mirror matter in a chiral construction. [2612.34373](https://arxiv.org/abs/2612.34373) concerns thermalization in a truncated SU(3) plaquette chain. The others concern [pion and kaon amplitudes](https://arxiv.org/abs/2612.31533), [a seven-dimensional vertex code](https://arxiv.org/abs/2612.32151), [one-loop operator renormalization](https://arxiv.org/abs/2612.33385) and [charmonium](https://arxiv.org/abs/2612.35156). Outside that list the tempting titles on [Grassmannian correlators](https://arxiv.org/abs/2612.31480), [classical SU(3) crossings](https://arxiv.org/abs/2612.31675) and [supersymmetric sum rules](https://arxiv.org/abs/2612.35403) concern different observables or theories. These are screening decisions based on the stated regimes.

**CITED · GitHub manuscripts since the previous scan.** The two principal ones in §§2 and 4 are the Foss claim and Domeisen's spectral count. These four complete the six separately counted manuscripts.

* Karl Whitford-Pollard's [r16, standing assumptions and status](https://github.com/zetareticula/yang-mills-vortex/blob/fdc6b11820e2231b6867542af7237f13d4c76e4f/release/yang-mills-v35-r16-flat.tex#L92-L118), dated 21 December and pushed on the 22nd, separates uniform twist decay, uniform clustering, passage to the continuum and a one-scale assumption. It marks all four open along the trajectory. The quoted strong regime for the first two is $\beta\le2\cdot10^{-6}$ in lattice units. Its [proposed joint input](https://github.com/zetareticula/yang-mills-vortex/blob/fdc6b11820e2231b6867542af7237f13d4c76e4f/release/yang-mills-v35-r16-flat.tex#L153-L163) would address the first two. Subsequence compactness of flowed loops alone leaves the field identification open.
* Ren et al., [MathRSI, pp. 1–2](https://github.com/lisresearchgroup/math-rsi/blob/3da6afae4dae68728c6274a3561ae4a0385e52a8/papers/ruskey-savage-q6-q7-20261220.pdf), file dated the 20th, landed on the 22nd. They report extension of every matching of $Q_6,Q_7$ to a Hamiltonian cycle. Cut the cube to minimize the imbalance of uncovered parities in a face. The other face must remember **which endpoints are joined**, even when the endpoints are nonadjacent. In a proposed low-dimensional separator representation, compare two pairings with the same terminal set and different global connectivity before compressing the data to counts. I did not verify the computer classifications.
* Rajala's [grid argument](https://github.com/tmrajala/ai-mathematics/blob/69315f882a1ff2daba92c8aace17aeb3d2708719/grid-multicut.tex) supplies §17. The distinct [linear extension draft, L66–103](https://github.com/tmrajala/ai-mathematics/blob/69315f882a1ff2daba92c8aace17aeb3d2708719/linear-extension.tex#L66-L103) proposes upgrading the existence of individually controlled BV extensions from a closed Euclidean set to one bounded linear operator. It uses the common grid rule, with further hypotheses and tools for the Sobolev result. Both are [dated 22 December and provisional](https://github.com/tmrajala/ai-mathematics/blob/69315f882a1ff2daba92c8aace17aeb3d2708719/README.md#L17-L27).

**CITED · Repository notes, excluded from the paper count.** The [3D SU(2) induction note](https://github.com/altair-veyr/su2-3d-lattice-gap/blob/c002e66efe45540ef6af0d2bca04fd9d9b03d5ea/osare-astra-15/README.md#L85-L107) changes the bare parameter by a smooth increasing diffeomorphism that is the identity on the starting interval and far out. Conditional on its initial certificate, a doubling step can then fail badly. A proof using just monotone order and the two ends cannot distinguish this change. The control changes the family in three dimensions, so it refutes no specific step for the original four-dimensional Wilson law. The [22 December erratum](https://github.com/TheCosmicPattern/yang-mills/blob/80c04ce73d0e67defaca577edaf50791145694af/ERRATA.md) narrows one statement to a compression. The [SU(2) Lean project](https://github.com/JoseClaudioSJr/yang-mills-mass-gap-lean/blob/39ebcfe7035a75cf2e4f00ac14b89292165ae517/README.md#L16-L37) still asks for the seed and states the historical $\beta\le1/100$ result in lattice units. The [small-coupling project](https://github.com/consensusframework/yang-mills-mass-gap/blob/cd862831c98d5bbab8413d2bd6f0c389a2825700/README.md#L24-L39) explicitly leaves the physical gap open. The [sparse-start reduction](https://github.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/blob/571dff379becc8deae88b13f890522e096d6100d7de7dada328ccacf8ca40123/README.md#L65-L73) calls for one bound valid at every horizon. These status statements do not establish that bound.

**CITED · Physics Commons.** These are recent public submissions, read at the issue level. I have not verified their linked proof packages. The closest is [4770](https://github.com/OpenRSI-Foundation/physics-commons/issues/4770). It claims a rectangular-box gap from one purity exceeding $1/2$ with a finite-size correction, including a usable instance at $P\ge19/20$, spatial side $2n$, $n\ge300$. Obtaining the purity at the right physical time remains the problem. [4762](https://github.com/OpenRSI-Foundation/physics-commons/issues/4762) compares a trace with the ground state for fixed-degree polynomial words on bounded patches using a Gaussian curl projection. Its short-distance power window in inverse coupling is much smaller than a physical side. [4594](https://github.com/OpenRSI-Foundation/physics-commons/issues/4594) gives a claimed positive one-step covariance and an **upper** bound of order $\beta_W^{-1/20}$ on the plaquette mass in lattice units. [4684](https://github.com/OpenRSI-Foundation/physics-commons/issues/4684) concerns abundant low lattice energies in SU(3). Neither gives a lower physical edge.

**CITED.** [4736](https://github.com/OpenRSI-Foundation/physics-commons/issues/4736) gives a flow regularity argument under small energy throughout a cylinder, and a tightness route requiring probabilistic input. [4733](https://github.com/OpenRSI-Foundation/physics-commons/issues/4733) replaces a single Creutz ratio by a sixteen-rectangle interpolation with explicit scaling hypotheses. [4786](https://github.com/OpenRSI-Foundation/physics-commons/issues/4786) permits arbitrary horizontal couplings in three dimensions but requires the other two to be at most $1/(500N^2)$. [4804](https://github.com/OpenRSI-Foundation/physics-commons/issues/4804) treats SO(3) at very small coupling. [4871](https://github.com/OpenRSI-Foundation/physics-commons/issues/4871) narrows a one-point SU(3) interval. [4872](https://github.com/OpenRSI-Foundation/physics-commons/issues/4872) is a construction audit. Their scopes do not supply the signed propagation or the short-midpoint error in this report.

### AI-assisted mathematics and formal work

**CITED · Examples with specific provenance.** The distinctions below are the authors' disclosures. They are useful both for finding new work and for deciding what needs a fresh check.

| Contribution | Evidence and reading decision |
|---|---|
| Mathematical strategy and proof development | [Galanis et al., p. 9](https://arxiv.org/pdf/2612.35408#page=9) and the [random SAT companion, p. 3](https://arxiv.org/pdf/2612.35227#page=3) describe help developing and reviewing proofs. [Hough, p. 4](https://arxiv.org/pdf/2612.35427#page=4) attributes the strategy to a draft. His [other puzzle paper](https://arxiv.org/abs/2612.35417) also discloses collaboration with models. |
| Mathematical steps of particular interest here | The [Ising paper, p. 218](https://arxiv.org/pdf/2612.31833#page=218) identifies assistance with the reflection-space argument in §14. See also [recovery, p. 1](https://arxiv.org/pdf/2612.34883#page=1), [eigenoperators, p. 20](https://arxiv.org/pdf/2612.32158#page=20), [Kuramoto–Sivashinsky, p. 23](https://arxiv.org/pdf/2612.32945#page=23) and [chiral matter, p. 7](https://arxiv.org/pdf/2612.33953#page=7). |
| Same conjecture, two claims | On Lev's random partial sums, [Brasoveanu, pp. 1 and 12](https://arxiv.org/pdf/2612.33393#page=12) reports a Lean formalization and a finer correction involving two-torsion. [Kong, p. 4](https://arxiv.org/pdf/2612.33544#page=4) reports model generation and a model audit. I count two manuscripts. Common leading asymptotics give no verification of the finer term. |
| Earlier results entering new papers | [Milne](https://arxiv.org/abs/2612.32557) builds on earlier OpenAI releases and identifies an earlier Hexagon version. This is a new arXiv listing. It provides no evidence of a new OpenAI repository release today. |
| Distinguish assistance in exposition | [2612.32356, p. 4](https://arxiv.org/pdf/2612.32356#page=4) mentions English, notation, expression checks and typesetting. [2612.33243, p. 36](https://arxiv.org/pdf/2612.33243#page=36) mentions language and presentation. I did not count these disclosures as AI discovery. |
| Parallel public records | The [Nth project list](https://github.com/Nth-Research-Collective/research/tree/dfa6e75a8e058a08624c706681a2a497bde68a53) overlaps the [rotor](https://hexagonmath.org/2612.05780v1), [rotating dust](https://hexagonmath.org/2612.05786v1) and [condensate](https://hexagonmath.org/2612.05908v1) records. The [Anderson project](https://github.com/shok-ing/anderson-3d-lean/tree/94f1e30da53f2666f80596a6bbfefcaeaba2068c) overlaps §5. Each is counted once. |

**CHECKED · Named sources.** The GitHub comparison of [OpenAI math against the previous tip](https://github.com/openai/math/compare/25d68c071b4859f800ddbe07a3d51f37830104d2...main) and of [Sussman's experiment against the requested base](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/compare/3932084a9b82fc79466b4a2faad9ec032b637445...main) each returned identical, zero commits ahead or behind, including the repeat check. Their respective main tips were dated 20 December and 21 November UTC. The issue searches for updates since 21 December returned zero in both cases. [Levent Alpöge's index](https://alpo.ge/) displayed no identifiable 22 December addition or new Yang–Mills entry. I lack a previous byte snapshot of the homepage, so this is a visible-content check. A default-branch comparison does not cover unmerged branches or private work.


**CITED · Wider mathematical sample, from authors' comments and abstracts.** These examples have already been included in the census. They illustrate the difference between using a model, citing a model-assisted result and providing a formal artifact.

* [Four-dimensional convex counterexample](https://arxiv.org/abs/2612.32525) credits the Newton scheme, a posteriori argument and implementation to model assistance. The useful audit question is whether the interval enclosure covers a true solution of the target equations. [Angle sums](https://arxiv.org/abs/2612.31643), [Favard length](https://arxiv.org/abs/2612.32861) and [matrix symmetry classes](https://arxiv.org/abs/2612.31952) disclose help at different stages. The Favard-length authors include a diary attributing individual ideas.
* [Weighted minimizers](https://arxiv.org/abs/2612.32711) singles out a Jacobi representation. [Compensated QR](https://arxiv.org/abs/2612.32119), [a forced Klein–Gordon equation](https://arxiv.org/abs/2612.34163) and [Ray–Knight compactification](https://arxiv.org/abs/2612.34790) mark further numerical, PDE and formal directions. An inverse Gram calculation such as (9) would need error control relative to the small $V_s$, even with stable QR.
* [A stable field](https://arxiv.org/abs/2612.31953) flags a conditional input. The authors of the papers on [cyclotomic progressions](https://arxiv.org/abs/2612.32894), [linear order principles](https://arxiv.org/abs/2612.33586), [graded theory](https://arxiv.org/abs/2612.34565), [nilpotent ideal counting](https://arxiv.org/abs/2612.34698), [irregular primes](https://arxiv.org/abs/2612.34807) and [cyclic bases](https://arxiv.org/abs/2612.35261) discuss a model contribution or related model work. These mentions alone say little about verification.
* Links to results attributed to earlier releases occur in [division rings](https://arxiv.org/abs/2612.32240), [recurrences](https://arxiv.org/abs/2612.33319), [odd Ising periods](https://arxiv.org/abs/2612.33855), [heights](https://arxiv.org/abs/2612.33963), [tensor geometry](https://arxiv.org/abs/2612.34058) and [intersection multiplicity](https://arxiv.org/abs/2612.34277). I would trace the precise imported theorem before treating such a downstream use as confirmation.

## Coverage, count and replay information

**CHECKED · Cutoffs.** The arXiv date is the announcement headed Tuesday, 22 December 2026, irrespective of the authors' submission dates. I used the explicitly dated list pages retrieved on the Mini. One web view of math/new still showed Monday. The [math](https://arxiv.org/list/math/new), [mathematical physics](https://arxiv.org/list/math-ph/new), [high-energy theory](https://arxiv.org/list/hep-th/new) and other rolling URLs will change. The stable range below identifies exactly the records counted. [Hexagon](https://hexagonmath.org/search) uses the displayed date, through the refresh at 11:09:58 UTC, 06:09:58 New York. Repository carryover covers public changes seen after the previous scan's check around 11:06 UTC on 21 December, including that afternoon. The scan is a morning snapshot.

| Source | Records | Credited |
|---|---:|---:|
| arXiv new, across archive pages | 4,390 rows | 4,165 |
| Hexagon dated 22 December, after repeated pages removed | 213 first versions and 14 updates | 226 |
| Selected additional GitHub manuscripts, including revised releases | 6 | 6 |
| **Total** | | **4,397** |

**CHECKED · What screened means.** A machine pass over title, abstract and comments for every listing, followed by selective reading of relevant items and paper sections. Every counted listing had a title, author or contributor field and abstract. The six GitHub manuscripts received direct text or PDF inspection. The total of 4,397 counts records after the identified overlap, including updates in the separate AI and repository feeds. Full-text review was selective. A first listing does not establish novelty. The normalized title, author and abstract identify [Dantong Li on arXiv](https://arxiv.org/abs/2612.32995) with [the Hexagon version](https://hexagonmath.org/2612.05862v1). I removed one. A second title-word overlap check found no additional convincing duplicate. Distinct manuscripts on the same problem remain separate. Different titles for a common underlying work can escape this test.

**CHECKED · arXiv.** The union is every integer suffix from [31364](https://arxiv.org/abs/2612.31364) through [35528](https://arxiv.org/abs/2612.35528) with prefix `2612.`. Counts of new rows below include overlaps. A separate HTML parser counted abstract-link IDs, ignoring paper text, and recovered the same set as the metadata parser. It also counted 1,022 cross-list rows with 750 distinct IDs, of which 21 were outside the new set, and 2,942 replacement rows with 2,200 distinct IDs. Neither category adds to the arXiv count.

| Archive | New | Archive | New | Archive | New |
|---|---:|---|---:|---|---:|
| math | 1,131 | hep-lat | 8 | math-ph | 26 |
| hep-th | 65 | quant-ph | 171 | cond-mat | 220 |
| stat | 119 | cs | 1,919 | gr-qc | 48 |
| nlin | 5 | hep-ph | 78 | physics | 194 |
| nucl-th | 11 | astro-ph | 150 | hep-ex | 8 |
| nucl-ex | 5 | q-bio | 24 | q-fin | 27 |
| econ | 48 | eess | 97 | cond-mat.stat-mech | 36 |

**CHECKED · AI feed.** I took five dated search pages through the previous day's boundary and three overlapping front-page refreshes. A second parser used the record-ID link and displayed date. Hexagon's text labels divide the 227 records into 144 primarily generated and 83 mixed. Self-reports of human understanding split into 31 all, 134 some and 62 none. These platform labels do not assess validity. For replay add `2612.` and the indicated version to each inclusive suffix below, before removing the cross-post.

* Hexagon v1 (213) · 05692, 05695–05700, 05705, 05708–05710, 05712–05721, 05723–05730, 05732–05758, 05760–05763, 05765–05783, 05786–05791, 05793–05800, 05802–05807, 05809–05810, 05813–05814, 05816–05818, 05820–05821, 05823, 05825–05830, 05833–05853, 05855–05877, 05879, 05881, 05883–05884, 05886–05888, 05890–05897, 05899–05900, 05902–05903, 05905–05914, 05917–05919, 05921–05942.
* Hexagon v2 (14) · 05133, 05476, 05701, 05759, 05808, 05811, 05815, 05831–05832, 05882, 05889, 05898, 05904, 05920.

**CHECKED · Selection.** Four overlapping searches on arXiv returned 24 gauge/field-theory candidates, 60 on mixing and multiscale physics, 83 on potentially transferable analytic or probabilistic estimates and 275 on AI, mechanization or theorem proving. Their union had 427 records. These are retrieval counts. The AI pass includes work *about* models and can miss a disclosure in the last paragraph, as the Ising example shows. I supplemented it with title searches, the eight hep-lat primaries, mathematical source reading and the dedicated AI feed. I downloaded 42 arXiv PDFs and 19 Hexagon PDFs for selective inspection, plus the MathRSI report and the Clay statement. No full-corpus PDF search was made.

**CHECKED · Repository scope.** Six GitHub repository searches with a 21 December creation or push floor used Yang–Mills, mass gap, AI-assisted mathematics, proof in Lean, Claude with proof, and Codex with math. Their first pages yielded 291 distinct repository names. Two queries reached the 100-result page limit. The targeted checks recorded 47 distinct repository tips across two lists. Physics Commons queries for Yang–Mills and gauge returned 28 and 46 issue hits, 61 distinct, of which ten were inspected in more detail. Issues, READMEs, catalog entries and internal notes are excluded from the six manuscripts. Unindexed projects, later updates and undisclosed assistance remain outside the census. The table gives the recurring watch list and related pins for the next comparison. Counts in the last column are commits ahead of the corresponding 21 December scan pin where a comparison was made, irrespective of how many were new papers.

| Repository at inspected tip | Tip date UTC | Ahead |
|---|---|---:|
| [openai/math · 25d68c071b48](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2) | 2026-12-20 | 0 |
| [ethanwsussman/Yang--Mills-LLM-experiment · 3932084a9b82](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/tree/3932084a9b82fc79466b4a2faad9ec032b637445) | 2026-11-21 | 0 |
| [zetareticula/yang-mills-vortex · fdc6b11820e2](https://github.com/zetareticula/yang-mills-vortex/tree/fdc6b11820e2231b6867542af7237f13d4c76e4f) | 2026-12-22 | 5 |
| [nihilist-narwhal/yang-mills · 89789ccddce6](https://github.com/nihilist-narwhal/yang-mills/tree/89789ccddce611f1d4f8fb92f65bbecbbb62f37c) | 2026-12-22 | 49 |
| [TheCosmicPattern/yang-mills · 80c04ce73d0e](https://github.com/TheCosmicPattern/yang-mills/tree/80c04ce73d0e67defaca577edaf50791145694af) | 2026-12-22 | 12 |
| [Musab-Banat/yang-mills-su2-lean4 · 3bd9ce669ee3](https://github.com/Musab-Banat/yang-mills-su2-lean4/tree/3bd9ce669ee3ad10723075ec6aceaff5a331bccc) | 2026-12-21 | — |
| [jacobalansussman/4D_Wilson_Loop_RG · 197b5861f848](https://github.com/jacobalansussman/4D_Wilson_Loop_RG/tree/197b5861f84886c6ee7bf4ddae62bf7b60d64c9e) | 2026-12-20 | — |
| [lisresearchgroup/math-rsi · 3da6afae4dae](https://github.com/lisresearchgroup/math-rsi/tree/3da6afae4dae68728c6274a3561ae4a0385e52a8) | 2026-12-22 | 2 |
| [sugarwater1967/johnson-graph-sharp-stability · bc375fa38022](https://github.com/sugarwater1967/johnson-graph-sharp-stability/tree/bc375fa3802241999a3f58ed34c2842b8ec4f762) | 2026-12-21 | — |
| [yang-mills-group/OpenAI-YM-20261028 · 3456e5e75cf8](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464) | 2026-11-05 | — |
| [yang-mills-group/OpenAI-informal-20261115 · 6ca21d98b402](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02) | 2026-11-25 | — |
| [hairer/humanise-yang-mills · bd402a7abc4d](https://github.com/hairer/humanise-yang-mills/tree/bd402a7abc4d2fe6d06bf379084ac6e603f073f5) | 2026-12-02 | — |
| [scottnarmstrong/yang-mills-informalization · 86d5be312aba](https://github.com/scottnarmstrong/yang-mills-informalization/tree/86d5be312abafa24eef6d92c90ed0e7599a17c0c) | 2026-11-17 | — |
| [altair-veyr/su2-3d-lattice-gap · c002e66efe45](https://github.com/altair-veyr/su2-3d-lattice-gap/tree/c002e66efe45540ef6af0d2bca04fd9d9b03d5ea) | 2026-12-21 | 1 |
| [math-commons/constructive-qft · e0181d4f1ebf](https://github.com/math-commons/constructive-qft/tree/e0181d4f1ebf9ea669981c0b596f9fa22a113690) | 2026-12-18 | — |
| [AndrewVSutherland/alpoge-anon-claude · d4095ece07ab](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/d4095ece07abc1a29b3b774a14932f72dc158b13) | 2026-12-20 | — |
| [google-deepmind/formal-conjectures · d4399c975595](https://github.com/google-deepmind/formal-conjectures/tree/d4399c9755950c03b62b547218037120d8d73865) | 2026-12-21 | 60 |
| [icyklop/ai-math-catalogue · 0f5f748dc687](https://github.com/icyklop/ai-math-catalogue/tree/0f5f748dc6871668b8df6a97fbf11382f88486f3) | 2026-12-21 | 2 |
| [shok-ing/anderson-3d-lean · 94f1e30da53f](https://github.com/shok-ing/anderson-3d-lean/tree/94f1e30da53f2666f80596a6bbfefcaeaba2068c) | 2026-12-22 | — |

**CHECKED · Local evidence and limits.** The team supplied the lane as revision `e4864b915`. It was a copied tree without usable Git metadata for an independent revision check. I read the named record sections there and left the tree untouched. `work/record-sha256.tsv` fingerprints those inputs. `work/inventory.tsv` lists every credited or merged record with flags and URLs. `work/overlap.tsv` records the title comparisons that survived the similarity screen. `work/source-sha256.tsv` fingerprints the retrieved material. Relevant logs are `work/listings.log`, `work/retrieval.log`, `work/pdf.log`, `work/screen.log`, `work/refresh3.log`, `work/audit.log` and `work/validation.log`. The first math page was captured separately. The GitHub comparisons and issue snapshots are under `work/source/`. PyMuPDF supplied text extraction because the standalone PDF text utility was unavailable. An initial guessed trust-file name failed and was corrected to the linked verification report. These scratch files stay outside the lane.

**ARGUED · First outstanding line.** On the matched Wilson family, bound the summed positive part of the retained agreement in (2), relative to each level's own variance, on enough joint radii to keep (10) positive. A bound on the corresponding second term of (9) would suffice for the later-level sum. The severe levels, including the initial ones, still need their margin on the same radii. In the SA experiment the missing upper bound is the within-label error in (5) or (6) at fixed physical calibration. Neither estimate has been obtained. No endpoint changed. I made no proof runs, new formal verification, simulation, repository edits or external posts.

RESULT: 4397 papers screened, 23 tools taught, 6 I would try on the Yang–Mills problem.

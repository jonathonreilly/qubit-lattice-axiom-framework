# New mathematics for the Yang–Mills gap · 21 December 2026

**Proposed prompt in the style of David Brydges, written for this scan** · ARGUED

> Build a ledger of what each scale change costs under the actual gauge measure. Rank the day’s methods by the first cost they can control. Topic searches miss transferable estimates, citation counts lag, and matching the team’s existing endpoints can hide a better observable. For each promising theorem, teach the proof move, track the constants through one transfer, and give the cheapest decisive test. Check whether the desired bound would actually prove a continuum gap.

**Question to ask first** · ARGUED. Keep the Clay goal. A bound at one physical scale needs a specific argument extending it to arbitrarily long physical times. Ask which estimates on gauge-invariant states can survive removal of the regulator and exclude *all* nonvacuum spectral weight near zero, while leaving some nonzero finite-energy weight. This separates two ways to get a misleading success, testing too few states and losing the theory in the limit. I would start with the reflection-positive vacuum sector and use SU(2) as a test case. The choice of sector, discretization and group needs a separate justification before claiming the full problem.

**First finding** · CHECKED. [Shabir, Gunara and Faizal](https://arxiv.org/abs/2612.30552) address precisely this issue. Their Wilson estimate is conditional. Start with their Appendix G, then §8, before reading the long construction. The first spectral test below uses two lags of one observed process. It can rule out a proposed comparison without diagonalizing the hidden states. No purchase or new account was needed.

**Where to start** · ARGUED. For the SA estimate, read §2 through (3), then [the one-box test](#one-box-two-numbers-no-iteration). A conditional redraw gives a mean-zero correction to the pairing predictor. If the correction captures at least $e^{-0.01}$ of the predictor's uncentered squared norm by projection, the box passes. Conversely a single balanced sign with half-period correlation greater in magnitude than $\sqrt{2(1-e^{-0.01})}$ rules the box out. Both implications are hand calculations. I cannot establish either premise at the required cutoffs. For a worked example with a shrinking mesh, see (7). For the best possible bound from a fixed list of normalized moments, see (11).

**Reading key.** PROVED attributes a result to the paper under its hypotheses. CITED gives a source statement or a prior result. CHECKED marks my inspection, hand calculations or bookkeeping. ARGUED marks a proposed transfer or judgment. No new kernel proof, computation used as proof, or claim of priority. The prompt above is my reconstruction, with no attribution of authorship or endorsement to Brydges.

## What a successful estimate would have to do

**CITED.** [Jaffe and Witten, §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) ask for a nontrivial theory for each compact simple group in four dimensions. Their spectral target is precise. For the physical Hamiltonian, no spectrum in $(0,\Delta)$ for some $\Delta>0$, and a finite bottom of the positive spectrum. Their existence requirement includes axiomatic strength, local gauge-invariant fields and ultraviolet behavior. Even the correspondence of composite fields with curvature polynomials involves renormalization.

**ARGUED.** The short brief understates the identification problem. I would specify the limiting local field family, the time unit and a cyclic vacuum representation before choosing an inequality. If a unique vacuum is claimed, check that too. A gap above a possibly degenerate kernel is a separate assertion. Keep the SU(2) test because the record already connects a finite-volume input to a specified limit. There is no inference from this one group to the others.

**CHECKED · Two different budgets.** Suppose the intended physical theory has been reconstructed, $H\ge0$, with vacuum projection $P$ onto the whole kernel. On a total subset of $(1-P)\mathcal H$, suppose that for one common $m>0$,
$$
\langle v,e^{-tH}v\rangle\le C_v e^{-mt}
$$
along unbounded times for each $v$. For $0<s<m$, the left side dominates $e^{-st}\|1_{(0,s]}(H)v\|^2$. The projection vanishes by density. This needs no trace bound. A nonzero centered state with a nonzero correlation at a fixed positive time witnesses surviving finite-energy weight if the kernel consists of the vacuum. Neither a state-dependent rate tending to zero nor a nondense collection suffices. Compare [§6, Hypothesis 6.5](https://arxiv.org/pdf/2612.30552#page=31) for the stronger cutoff-by-cutoff requirement, and [Hypothesis 7.1](https://arxiv.org/pdf/2612.30552#page=32) for the identification.

**CITED · The lane's stronger test.** On the periodic spatial cube $(2D)^3$, use the untwisted Wilson transfer $T$ with top eigenvalue $\lambda_0$. All traces count multiplicities. At inverse coupling parameter $\beta$ the weight per plaquette is $\exp[-\beta(1-\operatorname{Re}\operatorname{tr}U_p/2)]$ against link Haar probability. With $Z_t=Z_\beta(t\times(2D)^3)$,
$$
\rho_D=T^D/Z_D,\qquad h=2\log Z_D-\log Z_{2D}=-\log\operatorname{Tr}\rho_D^2.
$$
For the Sussman–Alpöge (SA) family, fix the construction parameters and allowed $g_0$. Choose **one integer $r\ge1$ before taking cutoffs**. Seek $h\le 1/100$ at $D=rL^k$, $\beta=\mathrm{betaAt}(L,M,k,g_0)$ for infinitely many $k$. On cubes the recorded doubling argument gives $\Phi_2(2D)\le68h^2$, where $\Phi_2(d)=16\log Z_\beta(d^4)-\log Z_\beta((2d)^4)$. This is why one scale still earns its place. The recorded conclusion is for the selected volume-first fixed observable hierarchy. See lane `committee-Y/BRIEF-2483.txt` L16–37, `library/cmtew-crux-fable-5-2.md` L51–78, 162–179, 183–206 and `library/cmtey-crux-fable-check.md` L280–289. The October neutral test and November covariance test have their own hypotheses.

**CHECKED.** If $N$ excited states have physical energy $m$ above a simple vacuum and $R=aD$, their contribution to $\operatorname{Tr}(T/\lambda_0)^D-1$ is $Ne^{-mR}$. A common gap can coexist with an arbitrarily bad trace bound as $N$ grows. Conversely a vanishing overlap can hide a slow state. In a two-mode correlation $e^{-t}+\varepsilon e^{-t/n}$, the second rate controls long times at every fixed $\varepsilon>0$, however small. Taking $\varepsilon\to0$ first erases it. Thus an estimate on a limiting dense family may avoid paying for modes that disappear. Proving that disappearance for the intended field family is substantive.

**CITED · Stop signs from the record.** `FINISH.md` L73–75 gives bare strong coupling $|\beta|\le0.816009490$ on even tori with periods at least 26, a much more restrictive perturbation class, and only an existential weak endpoint. There is no intervening seed estimate recorded there. The natural SA scale grows roughly as $\exp(3\pi^2\beta/11)$ in lattice units. Matching that leading exponent alone need not match the prescribed sequence.

- `library/cmtey-crux-neon.md` §§1–3 with `library/cmtey-crux-neon-check.md` L216–250 and 444–467. A curvature bound at the identity does not control the measure. Wrapping invalidates a naive all-axis surface estimate. The checker finds separate characters at the electric corner and a missed winding contribution in a pressure argument. I do not use either disputed conclusion.
- `library/cmtey-crux-fable.md` §§3–4 and `library/cmtey-crux-fable-check.md` L255–278. Constant twist translations pay transverse area. The two-dimensional spreading gain loses to transverse faces in four dimensions for the tested moves. Differentiating $h$ in $\beta$ needs an integrated difference of mean plaquettes at most $1/(9600D^4)$. Two good bounds on individual means miss the required cancellation.
- `library/prior/arxiv-scan-2026-12-{18,19,20}-astra63.md`, respectively L469–475, 518–522 and 373–391, 462–473. Previous proposals already include predicting a pairing, pricing a projection remainder, and bounding the neutral trace separately from twist ratios. I use these as baselines. Rewriting purity as a distance earns no credit by itself.

## 1 · Compare two observed lags before discarding any state

**PROVED · [Shabir, Gunara and Faizal, Proposition 3.1](https://arxiv.org/pdf/2612.30552#page=10), [Lemma G.31](https://arxiv.org/pdf/2612.30552#page=183) and [conditional Theorem 4.3](https://arxiv.org/pdf/2612.30552#page=22).** An exact block of the whole reflected history, compatible with gauge, support, reflection and time shift by $b$, gives an isometry $J$ of physical spaces with $T^bJ=JT'$. Its image reduces the self-adjoint transfer. With a simple retained vacuum and a strictly positive discarded edge, the bottom above the vacuum is the smaller of the retained and discarded edges in common physical units. Exactness sets the cross term to zero. It gives no lower bound on that second edge.

Keeping just a slice can behave differently. In the stationary law record its gauge orbit $Z_0$ and let $J$ now insert functions of that orbit. Put $K=T^b=e^{-\tau H}$ in vacuum normalization and $P=JJ^*$, $Q=1-P$. The observed lag operator $A=J^*KJ$ predicts $f(Z_b)$ from $Z_0$. A second observation at lag $2b$ supplies
$$
R=J^*K^2J-A^2=J^*KQKJ\succeq0.
$$
A repeated prediction forgets the hidden part of the intermediate state. In particular $\langle f,Rf\rangle=\|QKJf\|^2$. Zero error for a *single* compressed step need not imply $R=0$.

**CITED · What remains assumed.** [Hypothesis 4.2](https://arxiv.org/pdf/2612.30552#page=19) and [(4.21)](https://arxiv.org/pdf/2612.30552#page=21) require a tuned trajectory to a matched physical time, a terminal comparison with positive margin, and control on all earlier nonempty complements. The conductance branch includes [equation (8.1)](https://arxiv.org/pdf/2612.30552#page=37), a lower bound on escape from every small union of cells, including arbitrarily rare ones. It also needs internal cell control. Exact history blocking cannot produce these inequalities by intertwining alone. The paper also offers a localization branch. Neither is an established crossover for SA.

**CHECKED · Keep directional slack in the slice comparison.** Work off the vacuum. Write $K$ in two blocks as $\left(\begin{smallmatrix}A&B^*\\ B&C\end{smallmatrix}\right)$, so $R=B^*B$. A target $q=e^{-m\tau}<1$ follows if
$$
 C\preceq dI,\quad d<q,\qquad
 \boxed{R\preceq(q-d)(qI-A).} \tag{1}
$$
Indeed the cross term is at most $(q-d)\|w\|^2+\langle v,Rv\rangle/(q-d)$ on $(v,w)$. This proves $K\preceq qI$. Equivalently use the Schur complement with $(qI-C)^{-1}$. Equation (1) keeps the direction of the slack lost in a comparison of three scalar norms. Both methods still pay for $C$.

For example take retained eigenvalues $q-\epsilon$ and $a$ with $0<a<q-\epsilon$, one discarded value $0<d<q$ and $B=(0,b)$. Choose $0<b^2<\min(ad,(q-d)(q-a))$. This block is positive and (1) holds however small $\epsilon$ gets. The scalar sufficient test $b^2\le(q-d)\epsilon$ eventually fails. This example only compares tests.

**ARGUED · First of the trials.** Fix the *same* stationary Wilson state and physical duration at both lags. Use the span of selected spatial loop traces and their products, then enlarge it. In a nonorthogonal list with centered Gram matrix $G$ and lag matrices $M_1,M_2$, test
$$
 M_2-M_1G^\dagger M_1\ \preceq\ (q-d)(qG-M_1). \tag{2}
$$
**CHECKED.** If $V$ maps coefficients to the listed vectors then $VG^\dagger V^*$ is their orthogonal projection. Inserting it between the two $K$'s gives (2), valid also with null vectors. Recompute $d$ for the actual complement of this list. No inverse is needed on the null space. The matrices are covariances in the stationary vacuum process. A periodic thermal trace at finite time has different weights.

**Fast stop · CHECKED.** One vector with $M_1>qG$ in quadratic form rules out the target for that operator. A positive direction of the left minus right side of (2) rejects that allocation, possibly only the scalar $d$. Conversely an independent slow spectator makes $R=0$ on all observed functions while $C$ has norm close to one. Demand either a bound on that block or an exhausting sequence of subspaces with the same compression bound $q$ on each. The latter works by density and continuity of $K$. For a continuum-only conclusion density is needed there. Requiring it at every cutoff can be more costly. Neither variant alone prices the full thermal trace.

## 2 · Test just the time history generated by the pairing question

**ARGUED · My first choice for the actual seed.** Use one predictor and its first $j$ local updates. Ask for a lower bound on the loss on **their span**, with its uncentered norm. A useful bound could go to zero as $D^{-2}$. This bypasses the need to prove rapid relaxation of every possible reading of a Wilson history. The required inequality is open.

**CITED · Ingredients.** The 19 December scan §12 gives the two-copy predictor below and a test with one thick conditional redraw. The new [C222, §2](https://github.com/nihilist-narwhal/yang-mills/blob/c0d05edffe0ab46c50701396e068e312d6e00c9f/codex/research/222-axes.md) filters an odd spatial reading by a squared Chebyshev polynomial. [C224, final paragraph](https://github.com/nihilist-narwhal/yang-mills/blob/c0d05edffe0ab46c50701396e068e312d6e00c9f/codex/research/224-bridge.md) suggests restricting the functions tested. Here I change the reading to the full two-copy pairing, work in the periodic law, and optimize the filter on a *compressed* operator. This does not require their spatially odd sector to see all excitations.

**CHECKED · The observable.** Choose $4\mid r$ in this trial. In each of two independent Wilson histories on the $D$-period torus, keep spatial slices at $0,D/2$. Let $p$ be the joint density of the four slices and $p'$ its version with the two far slices swapped. Set
$$
 f=(p-p')/(p+p'),\qquad V=E_p f^2=E_p f.
$$
Use zero on a joint null set. Under the equal mixture, $f$ changes sign on swapping. Its square is even, which proves the last equality. In the positive symmetric kernel convention each pair has density $T^{D/2}(x,y)^2/Z_D$ where the square is pointwise. Sewing the four factors in $\sqrt{pp'}$ gives
$$
 e^{-h}=\int\sqrt{pp'}=E_{(p+p')/2}\sqrt{1-f^2}\ \ge 1-V. \tag{3}
$$
All expectations of functions of complete histories below use the original two-copy law $\pi$. Keep the pairing fixed during updates. Indeed $E_p f-E_{p'} f=2V$, whereas the mean of $f$ under the equal mixture is identically zero.

**CHECKED · Actual operator.** On the even torus choose one of 64 classes uniformly, specified by a link direction and the four parity bits of its tail. Refresh that class in both copies conditionally on everything else. Two active links share no face, so each draw uses just the six incident staples. The operator $M$ is an average of conditional expectation projections on $L^2(\pi)$, hence $0\preceq M\preceq I$, $M1=1$. Acting once enlarges either observed time window by at most one layer. Fix $1\le j<D/4$. Put
$$
 \mathcal K_j=\operatorname{span}\{f,Mf,\ldots,M^j f\},\qquad
 \gamma_j=\inf_{0\ne g\in\mathcal K_j}
 \frac{\langle g,(I-M)g\rangle_\pi}{E_\pi g^2}.
$$
If $f=0$, (3) settles this box. Centering $g$ in the denominator would change the test. A global constant has zero loss, and the point is to exclude a nearly constant linear combination *inside this short span*. Locality keeps the functions odd under either separate window swap while the windows are disjoint. The mean under the unswapped law need not vanish.

**CHECKED · An explicit sufficient bound.** Write $s=1-e^{-1/100}$. For the boxes in question it suffices that
$$
 \boxed{\quad \gamma_j\ \ge\,
 \tanh^2\!\left(\frac{\operatorname{arcosh}(s^{-1/2})}{2j}\right)
 \quad\Longrightarrow\quad h\le 1/100 .\quad} \tag{4}
$$
This is a hand implication. To see why the factor $2j$ occurs, compress $M$ to $\mathcal K_j$, calling the result $A$. For $0\le i\le j$, $A^if=M^if$ by induction. Projection at intermediate steps discards nothing **up to that degree**. A claim at higher degree would need another argument. For $0<\gamma<1$ with $\gamma\le\gamma_j$, the spectrum of $A$ is in $[0,1-\gamma]$. With $T_j$ now denoting the first-kind Chebyshev polynomial, take
$$
 p_j(x)=\frac{T_j(2x/(1-\gamma)-1)}
                  {T_j((1+\gamma)/(1-\gamma))}.
$$
Its value at one is one. On the indicated interval its modulus is at most $\operatorname{sech}(2j\,\operatorname{artanh}\sqrt\gamma)$ by the double-angle identity. Stationarity, Cauchy–Schwarz and the degree identity give
$$
 V^2=(E_\pi p_j(M)f)^2
 \le\|p_j(A)f\|^2\le V\,\operatorname{sech}^2(2j\,\operatorname{artanh}\sqrt\gamma).
$$
Divide by $V$ and use (3). This proves (4), including $\gamma_j=1$ by choosing a smaller $\gamma$. No simulation is needed to choose a threshold.

**CHECKED · What to hand to someone attempting it.** Take $j=\lfloor D/8\rfloor$ for the first pass, $D\ge8$. Define $c_i=\langle f,M^if\rangle_\pi$. The test is a single positive-semidefinite comparison, for $0\le a,b\le j$,
$$
 [c_{a+b}-c_{a+b+1}]\succeq \gamma [c_{a+b}],\qquad
 \gamma=\tanh^2\!\left(\operatorname{arcosh}(s^{-1/2})/(2j)\right). \tag{5}
$$
Expansion of a polynomial squared gives exactly the Rayleigh quotient, even with dependencies. Each entry on the left is an average of conditional covariances of the two updated readings at a common class. The last moment has degree $2j+1$ but can be evaluated as a bilinear form on windows of radius $j$ with one redraw. No disjointness assertion at radius $2j+1$ is needed. Section 1 explains why an uncontrolled replacement by repeated *compressed* one-step predictions could spoil this calculation.

**ARGUED · Cheapest stop.** Try $g=M^j f$ first. If $c_{2j}-c_{2j+1}<\gamma c_{2j}$ the proposed test already fails. Next minimize over two consecutive iterates. A large condition number calls for inequalities on the forms, without inverting the moment matrix. A persistent label copied at every slice makes $Mf=f$ if the exterior determines the label. At the other extreme, a perfect global refresh gives $Mf=V\,1$, so $\gamma_j=0$ for $V>0$. This last failure is real even for small $h$. Global refresh destroys the locality that motivated the test. Failure at one radius says nothing conclusive about the seed. The price in (5) is a lower bound on the *specific*, possibly highly concentrated conditional variance on the prescribed interacting boxes. I have no such bound.

## 3 · Remove a conserved radial variable with a random pole

**CITED · [C222 §1](https://github.com/nihilist-narwhal/yang-mills/blob/c0d05edffe0ab46c50701396e068e312d6e00c9f/codex/research/222-axes.md), [C223 §§1–4](https://github.com/nihilist-narwhal/yang-mills/blob/c0d05edffe0ab46c50701396e068e312d6e00c9f/codex/research/223-pole.md).** A Wilson link $x\in S^3$ given its exterior has density proportional to $e^{h\cdot x}$, with $h$ the staple field including $\beta$. Rotating about the staple direction leaves $x\cdot h$ fixed. Instead draw $m=h+\tau x+\sqrt\tau G$ with $G$ standard Gaussian in four real dimensions and $\tau=1+|h|$. Keep $m$ and the latitude $x\cdot m/|m|$. Resample uniformly on that two-sphere. This is the full angular kernel $Q$.

**CHECKED.** In the joint exponent $h\cdot x-|m-h-\tau x|^2/(2\tau)$, the only $x$ dependence left is $m\cdot x$. The latitude law is uniform. On the enlarged probability space the refresh is a conditional projection. Its compression preserves the Wilson conditional law and is positive. The random pole changes which radial information is protected.

**CITED.** C223 compares $I-Q$ to one-link heat bath with an absolute, potentially very small factor. It combines drift of $1+\tau(1-x\cdot e)$, $e=h/|h|$ for $h\ne0$, with minorization on a cap of radius of order $\tau^{-1/2}$ around $e$. For two circle averages about axes with absolute cosine $c$, their half-sum on harmonic degree $\ell\ge1$ has norm $(1+|P_\ell(c)|)/2$. The Legendre integral gives $|P_\ell(c)|\le(1+c^2)/2$. Thus one pays at least $(1-c^2)/4$ times the full angular loss, without cutting off angular momentum.

**ARGUED · Why I would skip this replacement in (5).** A normalized Lie bracket makes the axes orthogonal almost surely, at the cost of amplifying tiny brackets. The resulting comparison still needs a bound for heat bath. Moreover changing $M$ changes $\mathcal K_j$. A form comparison on the same functions does not compare the two restricted infima. With unmodified axes, the relevant test is where the *variation* of the reading lies. Putting the variation on the rare nearly parallel axes defeats a large unconditional mean angle. Intrinsic Abelian conjugation is trivial, but the controlled non-Abelian update has yet to separate phases.

## 4 · Locate the energy before averaging over rare events

**PROVED · [Yuichi Yoshida, Theorem 1, Propositions 3–4](https://hexagonmath.org/pdf/2612.05312v1#page=7).** Critical planar nearest-neighbor Ising on a torus, no field, unit single-site clocks. The integrated autocorrelation time of magnetization is at least $cL^{2+\delta}$ for some $\delta>0$. This is a slowdown theorem. Keep magnetization $m$ fixed and change only the resampling radius. For block generator $-H_r$, write $T_r=\langle m,H_r^{-1}m\rangle$ on centered functions. The method gains $T_r\ge2B^2T_{Br}$ for suitable fixed $B$ in the allowed scales.

The proof move is to split an inner product **after** taking local gradients. For $D_i=I-E[\cdot\mid\text{outside block }i]$, $f_r=H_r^{-1}m$, compare it with an approximation $F$ to $H_{Br}^{-1}m$. Then $\langle m,F\rangle=\sum_i\langle D_i f_r,D_iF\rangle$. Rare events carry almost all the first gradient's energy, and little of the second's. Split on each event. Each of the two Cauchy–Schwarz bounds now has one small factor. The paper needs conditional rarity even after seeing an inner and an outer region. Averaging shifted parallel bands makes $F$ insensitive to these events. The gain repeats across scales.

**CHECKED · A concrete test in the opposite direction for (5).** For class $J$ let $\eta$ be the exterior, and set $u=(f,Mf,\dots,M^jf)^\top$. For each active quaternion $x_i$ in either copy, compute, conditionally on $\eta$,
$$
 B_i=\operatorname{Cov}(u,x_i\mid\eta),\qquad
 S_i=\operatorname{Cov}(x_i,x_i\mid\eta).
$$
The four centered coordinates of different active links span mutually orthogonal spaces. Project a scalar $v^\top u$ onto each and sum the squared norms. This gives the matrix bound
$$
 [c_{a+b}-c_{a+b+1}]\ \succeq\,
 E_{J,\eta}\sum_{i\in J}B_iS_i^\dagger B_i^\top. \tag{6}
$$
Here $J$ includes both replicas. The matrices on the right use only conditional first harmonics in one active link at a time. They can be computed in any endpoint frames because the contraction is invariant under orthogonal changes of quaternion coordinates. At finite field $S_i$ is positive definite by full support. It is the Hessian in $h_i$ of $\log\int_{S^3}e^{h_i\cdot x}dx$.

**ARGUED · Second seed trial, with §2.** Try the right side of (6) against $\gamma[c_{a+b}]$. First restrict to exteriors with well separated axes or controlled staples. A lower bound can drop the rest because every summand is positive. Test a direction $v$ before taking any average ratio. The wrong inference would use high probability of good exteriors to assert high energy there.

**CHECKED · Failure and repair.** Even two independent fair signs have a product with variance one and both one-sign projections zero. For a Wilson class, products of distinct centered coordinates have the same defect. If this happens, reveal active variables in a fixed order. Take the covariance with $x_i$ after conditioning also on its predecessors. Each projection then lies in a distinct martingale difference space. The sum still gives a lower bound and now detects products ending at $i$. In a complete local orthonormal basis it recovers the full conditional variance. That last equality supplies no saving. The useful question is whether a *small* basis suffices on this particular span. This is where the spin-glass and critical Ising warnings bite.

### A positive control for (4) that keeps the mesh dependence

**CHECKED · Hand calculation in a different theory.** Consider a periodic two-state chain with transition $(1+qxy)/2$ for $x,y=\pm1$, $q=e^{-m/D}$, $m>0$, and two independent copies. Here $m$ is mass times physical circumference. Take $4\mid D$, $j=\lfloor D/8\rfloor$, $j+1<D/4$. Update all sites of one uniformly chosen parity in both histories by heat bath. Write $d_i=x_i^{(1)}-x_i^{(2)}$. The pairing predictor $f$ is a scalar multiple of $d_0d_{D/2}$ by oddness in each pair of binary spins. It vanishes when either pair agrees. For an updated spin its conditional mean is
$$
 E[x_i\mid x_{i-1},x_{i+1}]
   =\frac{q}{1+q^2}(x_{i-1}+x_{i+1}).
$$
Different active spins refresh independently. Thus all of $\mathcal K_j$ consists of bilinear sums of $d_i d_k$ on the two separated windows. This is the special closure used below.

**CHECKED · Pay for the seam once.** Include one extra layer around each window. Use as reference four independent stationary *open* segments, two windows in each copy. Write $b=D/2-2(j+1)>0$. Summing the two omitted arcs in one copy gives two transition factors $(1+q^bxy)/2$. The reference pays $1/2$ for each initial spin. Dividing by the ring normalization $1+q^D$, the two-copy density relative to the reference lies between
$$
 l=(1-q^b)^4/(1+q^D)^2,\qquad
 u=(1+q^b)^4/(1+q^D)^2.
$$
The extra layers make the conditional loss for the actual support of $g$ the same function of the exterior in both laws. Indeed the boundary spins used by any active support site have opposite parity. The variance integrand is nonnegative. Hence the numerator of the quotient costs $l$ from below and the denominator $u$ from above. There is no factor $(l/u)^j$.

**CHECKED · Pay for a refresh.** Under the reference, fix the far window. Then $g=\sum_i a_i d_i$ is centered in the near one. The covariance matrix there has entries $2q^{|i-i'|}$. Its row sum is at most $2(1+q)/(1-q)$. For one active spin the mean conditional variance is $1-2q^2/(1+q^2)$, by the displayed mean and the lag-two correlation $q^2$. There are two copies and each site is chosen with probability one half. The full conditional variance dominates the loss when all far spins are additionally held fixed, after averaging by total variance. The near contribution therefore gives at least $(1-q^2)\sum_i a_i^2/(1+q^2)$. Integrate over the far window. It follows that
$$
 \gamma_j\ \ge\,
 \left(\frac{1-q^b}{1+q^b}\right)^4
 \frac{(1-q)^2}{2(1+q^2)}. \tag{7}
$$
With the far variables revealed first, the near conditional loss here uses only linear coordinates, as in the ordered version of (6). Multiplying by $D^2$ and sending $D\to\infty$, the right side tends to $m^2\tanh^4(m/8)/4$. The scaled threshold in (4) tends to $16\operatorname{arcosh}^2(s^{-1/2})$. The test passes for sufficiently large **fixed** $m$. Here the coupling varies with the mesh.

**CHECKED · Different check.** The two transfer eigenvalues give $h=2\log(1+e^{-m})-\log(1+e^{-2m})$. This tends to zero as $m$ grows and to $\log2$ as $m$ decreases to zero. At the latter end (4) cannot pass. This check uses no sampler. It does not say (7) has the right constant.

**ARGUED · What to keep in four dimensions.** The check suggests comparing the two quadratic forms only on the generated functions. A pointwise seam comparison is fragile. With $N$ independent copies of the same channel its density ratio range compounds to $(u/l)^N$. Even a product of massive channels can be expensive at short distance. Also the SU(2) staple mean depends nonlinearly on the neighbors. The binary closure breaks on the first redraw. Try (6) on the actual law before any pointwise replacement. The scale at stake in (7) is the reason a uniform-in-mesh gap for the numerical dynamics is an unnecessarily strong starting demand.

## 5 · Choose a different resolvent for each moment order

**PROVED · [Jinzheng Li, Yuqi Li, Yidi Qi and Hao-Yu Sun, §§5.2–5.5](https://arxiv.org/pdf/2612.31314#page=35) and [Theorem 6.1](https://arxiv.org/pdf/2612.31314#page=40).** In the ferromagnetic cubic Ising model the authors give a series for the thermodynamic pressure, with a finite description of coefficients. Here is the move that gets the series to zero magnetic field. Fold reciprocal fugacities together by setting $w=\operatorname{sech}^2 h_{\rm mag}$. The circle of Lee–Yang zeros maps to $x=\cos^2(\theta/2)\in[0,1]$. After normalization the correction to the elementary pressure is subtracted as $\sum_{n\ge1}m_n w^n/(2n)$, where $m_n=\int x^n\,d\nu(x)$ for a probability law. The magnetization bound gives
$$
 \int(1-wx)^{-1}\,d\nu(x)\le(1-w)^{-1/2},\qquad 0<w<1.
$$
Keep $w$ below one here. Choose $w_n=n/(n+1)$. The derivative of $x^n(1-w_n x)$ is $nx^{n-1}(1-x)$. Thus the product increases up to $x=1$, where it equals $1/(n+1)$. Hence $m_n\le1/\sqrt{n+1}$. Summing the tail gives pressure error at most $w^{N+1}/\sqrt N$. The bound is uniform in volume before passage to the limit, where fixed orders stabilize. Every finite sum is even and smooth in the field. A cusp can survive the infinite sum, so its derivative at zero cannot be read off termwise.

**CITED.** The authors credit GPT assistance in the derivations and MerLean for formalization. Their [verification repository](https://github.com/DavetheSlayer/3d-ising-formalization-evidence/tree/3c6e9293e33e4cb5f704ebbdc4cbae9515d0adb4) reports comparator acceptance of ten selected targets for this second paper and ten for a separate first paper. The paper distinguishes its numerical estimates. I did not replay any targets. The series and the bounds on its truncations are the useful claims here.

**CHECKED · A single scalar alternative to (5).** Keep $M,f,V$ from §2. Let $\nu_f$ be the spectral probability of $M$ at $f/\sqrt V$ for $V>0$. Its atom at one is at least $V$ by projection onto constants. For any $n\ge1$,
$$
 V\ \le\ c_n/V\ \le\,
 \frac{\langle f,[I+n(I-M)]^{-1} f\rangle}{V}. \tag{8}
$$
The second inequality is exactly the moment comparison just learned. This resolvent is a geometric average of updates, mean count $n$. Its numerator equals
$$
 \sup_g\{2\langle f,g\rangle-\|g\|^2-n\langle g,(I-M)g\rangle\}.
$$
Thus the target is at most $sV$ for the supremum, with $s$ from (4). A single large value falsifies this route at the chosen $n$. Restricting the supremum to a few test functions gives a **lower** bound. For (5), a lower form bound on a short span suffices. This direction check is important in using a variational method.

**ARGUED.** Prefer (5) initially. In (8) taking $n\to\infty$ under ergodicity just recovers the original $V$. Importing the Ising resolvent estimate uniformly up to $w=1$ would even contradict the atom for $V>0$. Directly importing a separate $N^{-1/2}$ pressure error on each geometry would cost order $D^4/\sqrt N$ in $h$. That demands order $D^8$ terms before any saving, even if a suitable circle theorem existed. Look for a common representation of the difference before using an extensive error estimate.

## 6 · Keep the matrix until the last inequality

**PROVED · [Emanuel Milman, Theorem 1, Proposition 2, Lemma 5 and §5](https://arxiv.org/pdf/2612.30976#page=2).** This gives another proof of the Kannan–Lovász–Simonovits bound for isotropic log-concave probability on Euclidean space, with Poincaré constant at most 161. **CITED** Milman credits ChatGPT with the proof strategy and identifies the earlier solution by Bizeul, Klartag and Lehec.

**PROVED · The proof move.** Use a convex potential $\phi$ whose gradient pushes $e^{-\phi}dz$ to the target. The metric $\tau=D^2\phi$ can be large in one direction at a time. For a product of centered exponentials the largest diagonal value costs order $\log n$ on average, even for a test in one fixed direction. Work with a symmetric matrix field $F$ and the energy $\mathcal E$ of the weighted metric Laplacian $L$. The key bound in the smooth approximation is
$$
 E\operatorname{tr}(\tau F^2)\le80\big(\mathcal E(F)+\tfrac18 E\|F\|_{\rm HS}^2\big).
$$
For a symmetric field $G$ take $F=(\sum_i(D_iG)^2)^{1/2}$ in an orthonormal frame. The matrix version of Kato's inequality bounds its derivative by the entrywise Hessians of $G$. Integrated Bochner bounds their squared sum by $\|LG\|_2^2-\mathcal E(G)/2$. This absorbs the $1/8$ term. A vector put in the first row and column costs at most two. Duality then gives $2\cdot80+1$.

Why does the key bound close? For the best constant $\lambda$, stationarity in symmetric directions gives $(\tau F+F\tau)/2=\lambda(LF+F/8)$. The transport identity (9) cancels the derivative-of-metric cost in (17). At the extremizer this bounds $\|F-EF\|_2$ by $|EF|$. Test (17) again on the constant $EF$ to get $\lambda/8-1\le\sqrt\lambda$. Taking an operator norm at the outset forfeits this argument.

**ARGUED · Transfer the directional accounting.** The Wilson group product is not in the Euclidean log-concave class. Even on a single great circle the Wilson log density $H\cos t$ changes curvature. There is no asserted Wilson analogue of (9). The following alternative uses the actual independent links *within one class*. It implements the same decision to avoid a worst direction. It does not need KLS as an assumption.

### A lower bound using only single and double redraw losses

**CHECKED.** In (6) again condition on $J,\eta$. Let $D_i$ subtract the mean over just active link $i$, fixing every other link. These are commuting orthogonal projections because the conditional law is a product. For vector-valued $u$ as in (6), define
$$
 A_i=E[(D_i u)(D_i u)^\top\mid\eta],\qquad
 B_i'=\sum_{k\in J,\ k\ne i}E[(D_iD_k u)(D_iD_k u)^\top\mid\eta].
$$
The mixed difference uses all four corners of a two-link redraw. With independent replacement values, the expected outer product of the four-corner alternating sum is four times the summand. This follows by applying the two-copy variance identity in the two coordinates successively.

Then
$$
 \boxed{\quad
 \operatorname{Cov}(u\mid\eta)\ \succeq\,
 \sum_{i\in J} A_i(A_i+B_i')^\dagger A_i .
 \quad} \tag{9}
$$
To derive it, split $u$ into orthogonal product components $u_S$ by applying $D_i$ on $S$ and $I-D_i$ elsewhere. Write $H_S=E[u_Su_S^\top\mid\eta]$. For nonempty $S$, its contributions to $A_i$ and $A_i+B_i'$ for $i\in S$ are $H_S$ and $|S|H_S$. Charge only $H_S/|S|$ to $i$. The block matrix
$$
 \begin{pmatrix}
 H_S/|S|&H_S\\ H_S&|S|H_S
 \end{pmatrix}\succeq0
$$
is an outer product in the two block indices tensored with $H_S$. Sum for fixed $i$, take the Schur complement on the range of the bottom block and sum over $i$. The top charges sum to exactly the conditional covariance. Null directions of the bottom block kill every corresponding $H_S$, so they cause no exception.

**CHECKED · A way to avoid the inverses.** For arbitrary exterior-measurable matrices $L_i$, replace each summand on the right of (9) by
$$
 A_iL_i+L_i^\top A_i-L_i^\top(A_i+B_i')L_i . \tag{10}
$$
Completing the square proves the replacement. In particular $L_i=I/d$ is exact on a pure component of order $d$. On a component of order $k$ the sum credits $2k/d-(k/d)^2$ times its variance. High orders can make this version negative. Use (9) or stratify before committing to a scalar price.

**ARGUED · Third seed trial.** Average (9) in (5). For a first decision, use $u$ restricted to two columns, for instance $M^{j-1}f,M^jf$. A failing lower certificate there only rejects that certificate. An actual failure of (5) in this span rejects (5) at this radius. This distinction saves the cost of computing all moments when the exact comparison already fails. Seek a bound on the mixed differences in the directions that carry the first differences. The existing [C224 decomposition](https://github.com/nihilist-narwhal/yang-mills/blob/c0d05edffe0ab46c50701396e068e312d6e00c9f/codex/research/224-bridge.md) uses the sum of geometric misalignments on the active subset. Here one never needs to list all subsets or estimate an angle.

**CHECKED · Fast adverse model.** On $N$ independent signs take $g=N^{-1/2}\sum_i x_i+N^{-1/2}\prod_i x_i$ for $N>1$. Its variance is $1+1/N$. Each $A_i=2/N$ and $A_i+B_i'=1+1/N$. The right side of (9) is $4/(N+1)$, which vanishes. A small tail in variance can dominate the second difference. In this example (6) alone retains one unit. For a pure parity (6) gives zero while (9) is exact. Do not add the two lower bounds on the same energy. A safe combination projects out the conditional linear coordinates first, keeps their exact contribution, then applies (9) to the residual. Orthogonality separates the covariances.

## 7 · Flatten a coarse boundary density by convolution

**PROVED · [Yan Ru Pei, Theorems 1.1 and 1.3, Lemmas 2.1–2.4, 3.2 and 3.5](https://hexagonmath.org/pdf/2612.05159v1#page=3).** This November manuscript appeared in today's Hexagon listings. On square two-dimensional tori with a compact connected Lie group, bi-invariant metric and strictly positive $C^1$ central plaquette weight $w$, the **gradient** logarithmic Sobolev constant is bounded uniformly in side length at fixed weight. This includes groups with Abelian factors. The innovation over the Piazza–Shen argument is approximate tensorization for the coarse law in place of positive Ricci curvature.

Normalize $w$ to have Haar mean one and put $p=\min w$. Split $w=p+(1-p)v$. The Haar part erases all earlier factors. Thus
$$
 \|w^{*n}-1\|_\infty\le (1-p)^{n-1}\|w-1\|_\infty .
$$
Integrate along a dual spanning tree inside a rectangle. Every merge convolves two neighboring face weights, leaving $w^{*n}$ on the perimeter holonomy, with $n$ the area. Block interiors are independent given their boundaries. Set $\epsilon=(1-p)^{m^2-1}\|w-1\|_\infty<1$, $o=\log((1+\epsilon)/(1-\epsilon))$. Two boundary edges share at most two blocks, so changing one alters the normalized conditional density of the other by a ratio at most $e^{4o}$. Fewer than $16m$ partners matter. The entropy criterion costs at most
$$
 16m(e^{8o}-1)+8m(e^{4o}-1)e^{8o}.
$$
Choose $m$ to make this at most half. To return to the fine field, split entropy into conditional and marginal parts and differentiate the conditional root mean square. Differentiating the conditional density adds a covariance supported on the incident blocks. Inside those blocks the bounded-perturbation price already contains $\exp(4m^2\operatorname{osc}\log w)$.

**CHECKED · First failure in four dimensions.** A link belongs to six faces. Hold their staples fixed. Integrating the link yields $\int_{S^3}\exp(\beta x\cdot\sum_{a=1}^6 s_a)\,dx$ up to constants, with oriented unit quaternions $s_a$. Its quadratic Taylor term is $\beta^2|\sum_a s_a|^2/8$ by spherical symmetry. It couples *every* pair of staples, even transverse ones. Replacing the integral by a convolution on two chosen faces loses these terms immediately. For the normalized Wilson weight $\operatorname{osc}\log w=2\beta$ as well. Volume uniformity at fixed weight says little about the cutoff price.

**ARGUED.** The reusable test for a proposed block is its conditional density ratio under one changed boundary variable, after interior integration. Sum those ratios in the entropy criterion before any gradient argument. If the sum does not get below one, this sufficient criterion gives nothing. The paper's Remark 1.5 expressly excludes a fine heat-bath theorem. It cannot be substituted into (5).

## 8 · Tensorize directional score bounds

**PROVED · [Jinshi Fu and Li Gao, Theorems 2.1, 2.2, 2.5 and Proposition 2.4](https://arxiv.org/pdf/2612.30314#page=3).** Let $k_t$ be the positive density of a symmetric ergodic Markov semigroup with a compatible gradient and differentiable kernel as in §2. Set $\xi_t=(D_x k_t(x,y))/k_t(x,y)$, the log derivative for an ordinary gradient. Conditional on $x$ the score has mean zero. Integrate in $t$ the worst directional root mean square
$$
 C_2=\int_0^\infty\sup_{\|v\|=1}\operatorname*{ess\,sup}_x
       (E_{k_t(x,\cdot)}|v\cdot\xi_t|^2)^{1/2}\,dt .
$$
This controls the $L^1$ Poincaré inequality on arbitrary independent powers. For Banach-valued outputs they use the Chevet–Saphar $g_2$ gradient norm. The scalar proof writes a centered pairing as the integral of the negative time derivative of a smoothed pairing. Move one derivative to each side. Bound the derivative on the dual side by its kernel score. On products the cross terms vanish by centering. The norm of the block diagonal score covariance is its largest block norm. Taking the trace would charge every factor.

**ARGUED · Transfer and stop.** Apply the centering step conditionally inside a parallel Wilson class to a vector of predictions. The factors can differ, so use the largest directional variance of the individual factors for that exterior. On removing the conditioning, a derivative of the exterior law is missing. Already two equal copies of a scalar score would produce the cross term that independence removed. Moreover the paper gives $C_2\ge\pi/(2\sqrt{\gamma})$ for generator gap $\gamma$. A bound on $C_2$ for the full system already pays for a dynamical gap. Check the integral beyond the microscopic time range before invoking this approach. Its reliable use here is the local matrix estimate.


## 9 · If (5) fails, cancel the visible relaxation modes

**CHECKED · A sharper fallback for §2.** The same $2j+2$ numbers give an optimal endpoint bound in a precise, limited sense. This combines the polynomial idea of [C222](https://github.com/nihilist-narwhal/yang-mills/blob/c0d05edffe0ab46c50701396e068e312d6e00c9f/codex/research/222-axes.md) with the positive moment viewpoint of [§5](https://arxiv.org/pdf/2612.31314#page=35). It is a hand derivation using classical quadrature. For $V>0$ put $m_i=c_i/c_0$ and $e=(1,\dots,1)^\top$ of length $j+1$. Use the **shifted** form $H=[m_{a+b+1}]_{a,b=0}^j$. Then
$$
 V\le\nu_f(\{1\})\le U_j
 =\min_{\deg p\le j,\ p(1)=1}\int x p(x)^2\,d\nu_f(x)
 =\min_{e^\top z=1} z^\top H z . \tag{11}
$$
The first step was explained in §5. The second keeps the atom with coefficient one and adds a nonnegative remainder. The factor $x$ uses the last available lag and drops the kernel. If $H$ is invertible, $U_j=1/(e^\top H^{-1}e)$. A fixed candidate $z$ suffices for an upper bound. No inverse or fitted polynomial is required.

**CHECKED · Why optimal.** Among probability measures on $[0,1]$ with the specified normalized moments through degree $2j+1$, some measure has mass exactly $U_j$ at one. If the interior support has at most $j$ points, kill all of them with the polynomial. Otherwise take the degree $j$ orthogonal polynomial $p$ for $x(1-x)d\nu_f$, normalized at one. It has $j$ distinct interior roots. Indeed, multiplying by the product of its interior sign-change factors would contradict orthogonality if there were fewer. Use those roots and both endpoints as interpolation nodes. Give each node the integral against $\nu_f$ of its Lagrange basis polynomial. This quadrature is exact through degree $2j+1$. Division by $x(1-x)p$ leaves a quotient of degree at most $j-1$ whose contribution integrates to zero. The weights are nonnegative, as seen by testing $x p^2$, $(1-x)p^2$ and $x(1-x)(p/(x-t_i))^2$ for each interior root $t_i$. Each test isolates a single node. The weight at one is the value of (11) at $p$. As a positive matching measure it cannot exceed the minimum. This proves sharpness. The matching measure need not be realizable by a Wilson process.

**CHECKED · Strict improvement can occur.** A polynomial from (4) bounds (11) by $s$ whenever (5) holds, since $x\le1$. Now take a lazy global refresh $M=tI+(1-t)E_\pi$, $0<t<1$. For $0<V<1$ the normalized spectral weights are $V$ at one and $1-V$ at $t$. The first span already contains a constant and (5) fails at every positive threshold. Yet $(x-t)/(1-t)$ gives $U_1=V$. More generally the first inexpensive trial is
$$
 \boxed{\quad c_3-2t c_2+t^2 c_1\ \le\ s(1-t)^2 c_0,\qquad 0\le t<1 .\quad} \tag{12}
$$
For a nondegenerate interior part choose $t=(c_2-c_3)/(c_1-c_2)$, its mean under the weight $x(1-x)$. This follows from the same orthogonality. At higher order the roots reveal exactly which relaxation rates a polynomial would have to cancel.

**ARGUED · Decision rule.** If $U_j>s$, no argument using only positivity, support and these normalized moments can force the atom below the target. Exploit more Wilson structure or extend the window. If $U_j\le s$, (3) suffices. The usefulness of (12) depends on proving a *relative* bound on its two sides by cancellation. Computing $c_0$ accurately enough to know $c_0\le s$ would already solve the test. This is a way to choose the inequality to attack. It gives no estimate for free.


## 10 · Price all the terminals reached at a separator

**PROVED · [Ian D’Ambrosio, Theorem 1 and Lemmas 2–3](https://hexagonmath.org/pdf/2612.05140v1#page=5).** In a finite random-cluster model the weight of an open edge set is the product of its nonnegative edge weights times $q$ per connected component. Write $\tau(x,y)$ for connection probability. For a separating set $W$ of $k$ vertices, the best universal constant in
$$
 \tau(x,y)\le C_q(k)\sum_{w\in W}\tau(x,w)\tau(w,y)
$$
is $q^{k-1}/k$ for every real $q>2$. At $q=2$ it is one. For $k\ge3$ this is a jump. The author dates the matching Zenodo version to 20 December.

Explore from $x$ on the left. The terminals $U\subseteq W$ reached become wired in the unexplored graph. Compared with its free law, the tilt before normalization is $q^{|U|-b_U}$ where $b_U$ counts components meeting $U$. Expose the free cluster of $y$. If it hits $j\ge1$ terminals, its part of the tilt is $q^{j-1}$. The expected remaining factor is bounded by the original normalizer, by restoring deleted edges and marked vertices and using monotonicity. Pay at most $\max_{1\le j\le k}q^{j-1}/j$ per hit, then average the left exploration. This is the step where the constant enters.

The sharpness example realizes a rare simultaneous hit. Each of two independent terminal systems joins all its terminals with probability $p$, leaving all separate otherwise, in a graph limit. Glue the $k$ shared terminals. Only double activation changes relative weight, by $Q=q^{k-1}$. With $B=1+(Q-1)p^2$, the through probability is $Qp^2/B$ and each side probability is $(p+(Q-1)p^2)/B$. The ratio tends to $Q/k$ as $p$ decreases to zero.

**ARGUED · Transfer and stop.** In a proposed positive representation for a Wilson slab, expose how many boundary labels one connected object can force *together*. Compare the glued joint weight with the two free marginals on that event. A cost exponential in the number of labels defeats a per-site recursion with fixed slack. The example kills an argument from positivity and sparse marginal crossings alone. It gives no random-cluster representation of Wilson theory. The group SU(2) does not set $q=2$ in this theorem.

## 11 · Condition on two samples to get curvature in the disorder

**PROVED · [Yan Ru Pei, Theorem 2 and equations (2)–(4)](https://hexagonmath.org/pdf/2612.05167v1#page=3).** For compact spins with features $X_i$, use independent standard Gaussian blocks $J_i$ in $\sum_i b_i J_i\cdot X_i$. For every two samples assume a transformation preserving the base law exchanges them and acts by an orthogonal map on each feature block. Then the averaged log partition function $p(b)=P((b_i^2)_i)$ is concave in the variances.

With two independent Gibbs samples given $J$, set $\Delta=X(\sigma)-X(\tau)$, $C=\operatorname{Cov}(X\mid J)$ and let $D_b$ multiply each block by $b_i$. Conditional on the pair, the negative log density of $J$ has Hessian $I+2D_b C D_b$ from the two partition denominators. The exchange centers $J^\top D_w\Delta$ for every direction $w$. Apply Brascamp–Lieb *now*. On averaging back use $E(\Delta\Delta^\top\mid J)=2C$. Bounding the inverse Hessian by $I$ gives $\nabla_b^2p\preceq\operatorname{diag}(E\operatorname{tr} C_{ii})$. Gaussian integration by parts makes this very diagonal the term subtracted in changing variables to variances. The remaining Hessian is nonpositive.

**CHECKED · Wilson stop in one variable.** Fix representatives for link cosets modulo the center. The remaining signs have plaquette monomials multiplied by deterministic, exterior-dependent coefficients. Under a uniform starting law, multiplication by the product of two sign configurations exchanges them and flips each feature as required. A centered Gaussian experiment would qualify. The deterministic coefficients spoil that symmetry in general. Indeed for a single plaquette sign with bias $h$ and standard normal $G$,
$$
 \left.\partial_s^2 E\log(2\cosh(h+\sqrt{s}G))\right|_{s=0+}
 =\tfrac14(4\operatorname{sech}^2 h-6\operatorname{sech}^4 h).
$$
The Gaussian heat equation gives one quarter of the fourth derivative. This is positive when $\operatorname{sech}^2 h<2/3$. Even curvature of each separate pressure would leave the sign of their difference open. **ARGUED.** Require an actual exchange of the biased law, or retain and estimate the squared conditional mean omitted in the symmetric proof, before putting this into the Fable integral.

## 12 · Freeze the likelihood while changing the sampling law

**PROVED · [Pei, Theorem 1 and §§2–4](https://hexagonmath.org/pdf/2612.05164v1#page=3).** Start with a stationary finite-alphabet Markov field of finite interaction range, possibly in a known environment. Observe finitely many local binary signals per site through independent binary or Gaussian channels. In dimensions one and two, at each allowed parameter the infinite exterior adds no information about the signals given the observations, in the precise tail sense of Theorem 1. In higher dimensions the theorem allows countably many exceptional parameters. Hidden spins need not be recoverable from the signals.

For the Gaussian case write $Y_i=cX_i+G_i$, $X_i=\pm1$. On a cube of volume $V=L^d$, form the log likelihood ratio for the reports with and without the exterior $W$, evaluating both likelihoods at **fixed** $b$. Write $H_b(c)$ for its expectation under sampling at $c$. A shell variable $U$ mediates exterior influence. The denominator contains the conditional numerator with weight $\Pr(U\mid\text{environment})$. Hence $H_b(c)\le C L^{d-1}$ even at mismatch, while $H_b(b)\ge0$. At the matched law its derivative is $b$ times a sum of squared gains in posterior means, by differentiation and nested projections.

Move $c$ by $A/\sqrt V$. For $m$ reports per site the second moment of the likelihood ratio of the joint laws is at most $e^{mA^2}$. Thus for fixed $A$ the local approximations used in the derivative survive the change of measure. A positive limiting derivative per site would cost order $A\sqrt V$. Compare with the shell, sending $L$ to infinity before $A$. This order handles the borderline dimension two.

**ARGUED · Transfer and stop.** The hidden pairing in (3) has entropy at most $\log 2$ in every dimension. That looks better than the shell budget. But the method controls the gain **per report**. A single report revealing the bit exactly and a million irrelevant reports have negligible mean gain and perfect joint prediction. Even a vanishing density of informative modes can carry the whole pairing. For a spatial slice the original area comparison also loses, $L^2$ versus $L^{3/2}$. Demand an unnormalized bound on total prediction before using this route.


## 13 · Use reflection to compare just two Fourier modes

**PROVED · [Yunchao Zhang and Nisarga Paul, (3), (6), (7) and End Matter](https://arxiv.org/pdf/2612.29534#page=7).** For the square-lattice antiferromagnet with nearest and diagonal interactions, the crossing terms can be regrouped into spins of weight $J_1-2J_2$ and vertical neighbor sums of weight $J_2$. Reflection combined with time reversal therefore gives positivity when $0\le J_2/J_1\le1/2$. A single-column observable of reflection parity $\eta$ has structure factor satisfying, with transverse momentum held fixed,
$$
 \eta\,\frac{S(q)-S(q')}{\cos q-\cos q'}\ge0,\qquad 0\le q<q'\le\pi .
$$
On an even periodic lattice of length $L$, take the polynomial with roots $e^{ik}$ for all nonnegative grid momenta through $\pi$ except $q,q'$. Its degree $L/2-1$ fits the half lattice. Use its coefficients to weight translates in the reflected square. The factors at opposite frequencies kill all other modes. The two surviving grouped weights have zero sum and cosine-weighted sum one by orthogonality on the grid. This produces the quotient.

**ARGUED.** Test a time-reflection-even spatial plaquette in any claimed reflection-preserving effective theory, with the same single-slice support and time symmetry. A wrong-sign quotient is a direct check on blocking or subtraction. **CHECKED.** For correlations $x^{|t|}$ on the infinite time lattice the transform is $(1-x^2)/(1-2x\cos q+x^2)$. The quotient is positive for every $0<x<1$, uniformly in the sense of sign even as $x\uparrow1$. Positive mixtures can have rates accumulating at zero. Monotonicity alone cannot price the low-frequency edge.

## 14 · Build an adversary that first fails at filter order $n+1$

**PROVED · [Eren Ercan, Theorem A, Lemma 3.1 and §4](https://hexagonmath.org/pdf/2612.05386v1#page=2).** Fix $n\ge2$. In a scalar Euclidean Gaussian covariance use unit residues at masses $a_j=1+j/(n+1)$, $1\le j\le n$, and residues $\epsilon=2^{-22n-3}$ at $b=2+3i/2$ and its conjugate. Each mass $a$ contributes $(s+a^2)^{-1}$ times its residue at squared momentum $s$. The multiplier is positive and the time kernel decays exponentially. It passes the reflected quadratic form for every strictly proper rational Laplace filter with stable poles and **total** denominator degree at most $n$, at every spatial momentum.

At momentum magnitude $p$ the real samples of a filter $r$ are at $v_j=\sqrt{p^2+a_j^2}$. Its numerator has degree below $n$. Interpolate it at those samples, controlling the denominator ratios using the location of its poles. The complex values are bounded by $2048^n\max_j|r(v_j)|$, uniformly because both the separations and the displacements shrink at high momentum. Squaring this bound still leaves the complex contribution too small. At order $n+1$ use
$$
 r_A(z)=\prod_{j=1}^n(z-a_j)/(z+A)^{n+1}.
$$
At $p=0$ this kills all positive real contributions. Varying $A>0$ rotates the phase of $r_A(b)^2/b$ through more than $\pi$. Its real part can be made negative on a neighborhood of zero momentum.

**ARGUED · Transfer and stop.** For a rational surrogate of a blocked two-point function, put zeros on the proposed physical poles and vary the remaining phase. One negative reflected norm kills that surrogate. Finite-order success cannot license a reconstructed Hilbert space. For the original Wilson law keep exact reflection positivity. The finite filter in (11) is valid because the positive operator is already available, and the claim concerns just one spectral atom.

## 15 · Annihilate the entire local expansion with two test functions

**PROVED · [Yuanyang Hu, Theorem 1.1, Lemmas 2.2–2.3 and 3.1](https://hexagonmath.org/pdf/2612.05313v1#page=4).** For $d\ge2$, $d<\gamma<2d$, a family of small smooth random elliptic perturbations has summable algebraic correlations. In the specified expansion through $2d$ terms, no choice of the constant tensors gives mean-gradient error $O(\epsilon^s)$ for $s>\gamma$ outside an exceptional set of contrasts whose measure near zero decays faster than every power. The theorem leaves open membership of a particular contrast in that set.

Force with a radial gradient in a ball and test with another radial gradient in a disjoint annulus. In Fourier space each candidate term is homogeneous. The odd angular factors average to zero. The remaining even powers of radius act by integer powers of the Laplacian and cannot bridge the supports. Now expand the true resolvent in the contrast. The second coefficient sees the off-diagonal kernel multiplied by the covariance tail. After integration by parts it scales as a positive constant times $\epsilon^\gamma\iint\psi(x)\phi(y)|x-y|^{-d-\gamma-2}\,dx\,dy$. Analytic interpolation propagates this obstruction from a coefficient to the assertion about almost all small contrasts in the stated density sense.

**CHECKED · A finite-volume adaptation.** Hold the coarse field $U$ fixed. For two bounded insertions $A,B$ on separated fine regions, put
$$
 F_U(s,t)=\log\int e^{-S(U,V)+sA+tB}\,dV.
$$
Its mixed derivative at zero is $\operatorname{Cov}(A,B\mid U)$. A sum of terms each depending on at most one source has zero mixed derivative. If only an error in values is claimed, use the four-corner difference of $F_U$ itself. It annihilates the same sum and is bounded by four times any uniform error on those corners. **ARGUED.** Apply this before integrating the remaining coarse fields and only to a proposed representation that includes these source perturbations. A long-range response after integrating *all* fields is compatible with a local action. A nonzero difference refutes exact finite range. For an approximation compare its size with the claimed remainder, including the number of translated pairs.

## 16 · Measure fluctuations in sibling differences

**PROVED · [Ercan, Theorems 1.1, 5.1 and Proposition 6.2](https://hexagonmath.org/pdf/2612.05414v1#page=11).** For $n$ labelled points in the unit cube, penalize each pair lying in the same dyadic cell at level $j$ by a factor $e^{-\lambda_j}$ at that level. Assume finite penalties with positive infimum. For an interior $C^1$ domain in $d\ge2$, its count has variance of order $n^{1-1/d}$. A useful feature of the proof is which half of it needs stability.

Let $b=2^d$, $V_j$ be the variance of one cell count, $V_0=0$, and $\Delta_j$ the difference of two successive dyadic averaging operators. For $X_f=\sum_i f(x_i)$,
$$
 \operatorname{Var} X_f=\frac b{b-1}\sum_{j\ge1} b^j v_j\|\Delta_j f\|_2^2,\qquad
 v_j=V_j-b^{-2}V_{j-1}.
$$
Given parent counts the different parents split independently. Within a parent the children are exchangeable with fixed sum. Their expected conditional variance is $v_j$ and their expected off-diagonal covariance is $-v_j/(b-1)$. This diagonalizes the form on zero-sum child contrasts. Martingale orthogonality sums it. No polynomial stability has entered yet.

Stability of the count generating polynomial gives a Bernoulli sum in law for each count by real-rooted factorization. It also applies with one cell penalty removed. Restore that penalty to the log-concave unpenalized probabilities. The resulting probabilities satisfy $p_{k-1}p_{k+1}\le e^{-\lambda_j}p_k^2$, giving a uniform variance bound. Together these estimates bound $b^jv_j$ by a constant times $\min(b^j,n)$. For an indicator the mean square error of dyadic averaging is of order $2^{-j}$ at fine scales, from cells cut by the surface. Split where $b^j$ reaches $n$. The lower bound uses that an integer count with mean below $1/4$ has variance at least its mean times one minus its mean.

**ARGUED · Transfer and stop.** At fixed coarse labels in a Wilson block, test two disjoint child contrasts. The tree formula needs the conditional covariance between different parents to vanish, and the sibling covariance to act as a scalar on contrasts. A plaquette crossing a boundary can violate the first condition. Blocking introduces additional couplings as in §7. An exact replacement is a martingale of conditional predictions given successive boundaries, with the full within-level covariance retained. If its off-diagonal part costs as much as the diagonal, the tree saving is gone. A surface-order bound alone would still be extensive for $h$.


## 17 · Charge a correction to the mass that survives rejection

**PROVED · [Hongyang Liu, Chunyang Wang, Yitong Yin and Can Zhou, Theorems 1.2 and 3.2](https://arxiv.org/pdf/2612.31093#page=13).** In the general result, finite pair-interaction spins have rational weights, a fixed alphabet, a uniform positive lower bound on conditional marginals, and coupling independence under every feasible pinning. The last condition means that changing one pinned spin admits a coupling with bounded expected Hamming distance. They sample a requested spin exactly with expected work independent of total volume at fixed degree and local encoding length. The couplings are used in the analysis.

Write the desired marginal as $f(c)+\gamma\rho(c)$, a directly available subprobability and its residual. A trial with access to a residual oracle proposes from the full marginal. Let $d(c)$ be the probability of proposing $c$ without calling the oracle. When $d(c)$ exceeds $f(c)$ by known slack, reject a fraction $f(c)/d(c)$ of these no-call outcomes using the paper's division procedure. Accepted mass is exactly $\gamma\rho(c)$. Only accepted trials can have made recursive calls. Thus for $X$ direct calls per trial the reproduction mean per correction is $EX/\gamma$. Keeping this below one by fixed slack makes the recursion affordable.

**ARGUED · Transfer and stop.** For a local approximation to the law in a slab, split off a common part and account for the expected number of unresolved neighboring slabs per *residual*. A rare correction is expensive if it needs a whole surface on the event it occurs. If a fraction $\gamma$ of trials summons two further calls, the reproduction mean is two for any $\gamma$. This kills an argument from rarity alone. Discretizing SU(2) also loses the fixed marginal floor as the alphabet grows. Sampling one marginal cheaply would still leave the pairing estimate to prove.

## 18 · Count only the overlaps that can cause the error

**PROVED · [Jiaxuan Sun and coauthors, MathRSI uniform theorem and refined criterion](https://github.com/lisresearchgroup/math-rsi/blob/d641c0a6259de66f54d17d6c726132a8f13abfaf/case-studies/property-b/paper/sections/uniform.tex).** Property B asks for a red-blue coloring with no monochromatic edge. In a simple $k$-uniform hypergraph with $N$ edges, delayed recoloring has a failure bound of the form
$$
 1-\big[1-(1-p)^k\big]^{N/2^{k-1}}
 +\frac{\Gamma}{4^{k-1}}\int_0^p(1-y^2)^{k-1}dy .
$$
Here $\Gamma$ counts ordered distinct edge pairs meeting in **one** vertex. The paper credits the component probabilistic bounds to Radhakrishnan and Srinivasan. The improvement comes from reducing $\Gamma$ on a smallest counterexample, keeping the same favorable $p$.

Indeed two vertices never lying in a common edge could be identified, and a coloring would pull back. Hence the number $v$ of vertices satisfies $v(v-1)\le k(k-1)N$. Make a graph on edges, joining exactly the single intersections. A clique sharing one point has disjoint petals and size at most $(v-1)/(k-1)$. Otherwise fix a member. For each of its $k$ points choose another member missing that point. Members through the point, apart from the fixed member, must meet the chosen one at distinct points outside the fixed member. There are at most $k-1$ such points. Thus the clique size is at most $1+k(k-1)$ in this case. With clique cap $r$, Turán's bound gives $\Gamma\le N^2(1-1/r)$. This yields an additive improvement for $k\ge12$ over the budget defined by using $N(N-1)$ in that particular test.

**ARGUED · Transfer and stop.** For an expansion of the predictor in local pieces, build the graph only after specifying what mixed redraw can see. **CHECKED.** For a sum of terms with support sets $S_\alpha$, a term in $D_iD_k$ vanishes unless both indices belong to its support. A cross product in its squared norm needs at least two common indices, so the dangerous graph here uses intersections of size **at least two**. A cap for single intersections is immaterial. If many terms contain the same pair, the dangerous graph contains a large clique, and there is no universal identifications argument for Wilson links. This is why I would use the projection in §6 first.


## Which five I would try, in what order

**ARGUED.** Use §§9, 4, 6 and 2 together on the seed. Run the comparison of §1 separately on the route to a physical Hamiltonian. These are five methods in two investigations. A restriction to positive polynomial filters is optional. Here is the first test I would actually put on paper.

### One box, two numbers, no iteration

**CHECKED · Combining §§4, 6 and 9.** On the very first reading $f$ in §2 only 24 of the 64 classes can act. There are three spatial directions, eight space parities and one time parity, since $4\mid D$. A class acts in both copies. For an active class $J$ take
$$
 r_J=f-E[f\mid\eta_J],\qquad
 Rf=\tfrac1{24}\sum_{J\ {\rm active}}r_J,\qquad
 a=E_\pi[f Rf],\qquad b=E_\pi[(Rf)^2].
$$
Here active means the 24 possible classes, even if a particular term vanishes. Thus $Rf=(64/24)(I-M)f$ and $a$ is the mean of $E r_J^2$. The second number $b$ is the mean of all $24^2$ cross products $E r_Jr_K$. Both use the actual unswapped law. For $b>0$ the concrete target is
$$
 \boxed{\qquad a^2\ \ge\ e^{-1/100}\, b\,E_\pi f^2 .\qquad} \tag{13}
$$
Indeed $E_\pi Rf=0$, so
$$
 V^2\le\min_t E_\pi(f-tRf)^2=V-a^2/b.
$$
Under (13) divide by $V>0$ and apply (3). The same argument holds for any centered correction if $a$ and $b$ are recomputed with that correction. With exact redraws this is the unshifted degree-one version of (11). In particular (12) with the optimized polynomial can still succeed when (13) fails.

**CHECKED · A smaller class of corrections.** Replace $r_J$ by the conditional projection of $f$ onto the independent centered coordinates in (6), summing over links of that class. It is still centered and $E fr_J=E r_J^2$ still holds. For multiple corrections $z_\ell$ with mean zero, use the vector $a_\ell=E fz_\ell$ and matrix $B_{\ell k}=E z_\ell z_k$. The captured squared norm is $a^\top B^\dagger a$, by orthogonal projection. For a proposed coefficient vector $t$, a directly checkable sufficient inequality is $2t^\top a-t^\top B t\ge e^{-1/100} V$. This retains all cross terms. An energy lower bound from (9) by itself cannot be put into (13) as though it supplied the corresponding $b$.

**CHECKED · Why keep the cross terms.** Take symmetric signs $X,Y$ with correlation $0<u<1$ and refresh a uniformly chosen one conditionally on the other. Let $F=v+c(X+Y)$, $2c^2(1+u)=v-v^2$, $0<v<1$. Then $E F=E F^2=v$ and the averaged conditional residual is $(1-u)(F-v)/2$. The ratio $a^2/(b E F^2)$ is exactly $1-v$ even as $u\uparrow1$. Bounding the squared average by the average square gives only $a/E F^2=(1-u)(1-v)/2$. That bound loses everything. This example tests the algebra of (13), with no identification of $F$ as a gauge predictor.

**ARGUED · What would change my mind.** Look first for a structural upper bound on the squared *sum* of the conditional residuals, in the same directions as the lower bound on their pairing with $f$. A comparison with sums of squares will likely lose on a smooth slow mode. If several relaxation rates matter, use (11) and test whether the polynomial must resolve a whole band near one. For a wider band switch to the $j$ proportional to $D$ test (5) with the residual estimate (9). Preserve one fixed $r$ and the exact SA trajectory throughout. A proof only on chosen small boxes or at separately optimized $r_k$ would miss the quantifiers.

On the continuum side seek (2) on enlarging families of physical observables at a common duration, with a quantitative complement estimate when the family stops growing. Check that the vectors survive renormalization, span the intended sector and include a nonvacuum vector of nonzero norm. A strict compression bound in a different family or a gap for the resampling dynamics cannot substitute for that step.

### A fast way to reject a box without the predictor

**CHECKED.** Read a finite label from each of the two slices of one history. Write $P_{ia}$ for the resulting joint probabilities and $G_{ia}=\sqrt{P_{ia}}$. Cauchy–Schwarz on the preimage of each coarse outcome shows that recording just the labels increases the affinity in (3), or leaves it unchanged. The coarse affinity is $\operatorname{Tr}((GG^\top)^2)$ by summing the four factors. Since $\operatorname{Tr}(GG^\top)=1$, the sum of two-by-two principal minors of $GG^\top$, followed by Cauchy–Binet, gives
$$
 2\sum_{i<j,\ a<b}
   \big(\sqrt{P_{ia}P_{jb}}-\sqrt{P_{ib}P_{ja}}\big)^2
 \ \le\ 1-e^{-h}. \tag{14}
$$
The left side must be at most $s$. For a balanced binary sign at each slice with correlation $\rho$, the table is $(1+\rho xy)/4$, $x,y=\pm1$. The determinant of its entrywise square root is $\rho/2$. Thus $|\rho|>\sqrt{2s}$ kills the seed **on this box**. For an exact check in the chain of §4, taking the spin itself loses no information. There $\rho=2e^{-m/2}/(1+e^{-m})$, and $\rho^2/2$ equals $1-e^{-h}$ from its two eigenvalues.

**ARGUED.** Try the sign of a spatial loop trace about its median in the periodic law. Check balance or use the general table. A single failed box cannot disprove the existence of a fixed $r$ and infinitely many passing cutoffs. A successful small table cannot exclude information left inside its cells.

**CHECKED · Status.** I have no estimate of (13), (12) or (5) at the four-dimensional crossover. In particular the conditional expectation of the *predictor* still involves long Wilson kernels. The staple formula only makes a link redraw local. What has changed is the available sufficient inequality, its precise constant, and the set of negative tests. The recorded interval of couplings has not changed.


## What changed outside the listings

**CHECKED · Requested sources.** At the repeat comparison around 11:06 UTC, [Sussman’s experiment against 3932084a9b82](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/compare/3932084a9b82fc79466b4a2faad9ec032b637445...main) and [OpenAI math against 25d68c071b48](https://github.com/openai/math/compare/25d68c071b4859f800ddbe07a3d51f37830104d2...main) each returned identical, zero ahead and zero behind. The latter tip was committed 20 December UTC. I found no entry visibly dated 21 December on [Alpöge's homepage](https://alpo.ge/). These are observations about public surfaces and the compared branches. A new draft elsewhere could escape them.

**CITED · Read the status paragraph in the actual vortex manuscript.** Karl Whitford-Pollard's [repository front page](https://github.com/zetareticula/yang-mills-vortex/tree/4c659f21345617bb02010253be02243e5cf3e5ef) describes a broad program as established. It dates working release v35 r10 to 21 December. The [source at that commit](https://github.com/zetareticula/yang-mills-vortex/blob/4c659f21345617bb02010253be02243e5cf3e5ef/release/yang-mills-v35-r10-flat.tex#L98-L121) lists four open conditions. Uniform twist decay and uniform clustering are open on the trajectory. The small-coupling-parameter results quoted there are in lattice units at $\beta\le 2\cdot10^{-6}$. The order of limits and one-scale conditions are also open. The title macro retains an older December date. I count the release as an update. See also the [physical-scale assumptions I3, I4 and I8](https://github.com/zetareticula/yang-mills-vortex/blob/4c659f21345617bb02010253be02243e5cf3e5ef/release/yang-mills-v35-r10-flat.tex#L2741-L2754) and the [invariance of the twist ratio](https://github.com/zetareticula/yang-mills-vortex/blob/4c659f21345617bb02010253be02243e5cf3e5ef/release/yang-mills-v35-r10-flat.tex#L4138-L4146). These are specific checks on dependencies, with no certification of the full manuscript.

**CHECKED · A quick neutral-sector test.** An exact twist characteristic function $z(k)=\sum_e\nu(e)\omega^{e\cdot k}$ equals one for every $k$ if all mass is in the neutral sector. That sector can contain a vacuum and another equally weighted state. Then $\operatorname{Tr}\rho^2=1/2$ despite perfect twist screening. Lifting the degeneracy slightly leaves the same objection. Exact blocking that preserves $z$ does not shrink the missing neutral contribution. This is why the angular ideas from [C222–224](https://github.com/nihilist-narwhal/yang-mills/tree/c0d05edffe0ab46c50701396e068e312d6e00c9f/codex/research) were redirected to the unprojected pairing in §2.

**CITED · Other scope checks.** [TheCosmicPattern's open list](https://github.com/TheCosmicPattern/yang-mills/blob/06caae455ba4c9d7f4d1571af46543bb1fe159ab/OPEN_STATEMENTS.md) still calls for a cofinal four-dimensional family and a uniform physical mass. [Musab-Banat's SU(2) helpers](https://github.com/Musab-Banat/yang-mills-su2-lean4/tree/3bd9ce669ee3ad10723075ec6aceaff5a331bccc) are marked uncompiled. [The Wilson-loop RG project](https://github.com/jacobalansussman/4D_Wilson_Loop_RG/tree/197b5861f84886c6ee7bf4ddae62bf7b60d64c9e) limits the stated construction to finite volume. The [MathRSI publication](https://github.com/lisresearchgroup/math-rsi/tree/d641c0a6259de66f54d17d6c726132a8f13abfaf/case-studies/property-b) supplies §18. [Sugawara's 21 December manuscript](https://github.com/sugarwater1967/johnson-graph-sharp-stability/blob/bc375fa3802241999a3f58ed34c2842b8ec4f762/main.tex) controls distance to a balanced count on the *same* random subset for a nearly maximum-variance Lipschitz function on a Johnson slice. Its [Hexagon record](https://hexagonmath.org/2612.05332v1) is the same work. Its uniform fixed-size subset and single-exchange assumptions do not hold for Wilson histories.

**CITED · UTC rollover checks.** Three [Physics Commons](https://github.com/OpenRSI-Foundation/physics-commons) entries dated 21 December UTC fell on the previous New York evening. [4427](https://github.com/OpenRSI-Foundation/physics-commons/issues/4427) concerns three or four selected interacting faces in a modified $2^3$ model. [4434](https://github.com/OpenRSI-Foundation/physics-commons/issues/4434) treats SU(3) free boxes with side lengths growing successively much faster than the products of preceding lengths, at pressure differentiability points. Its displayed errors need not vanish on cubes. [4435](https://github.com/OpenRSI-Foundation/physics-commons/issues/4435) concerns a perturbative ghost term. I excluded issue posts from the paper count.

**CHECKED · Additional repository pins.** Default-branch tips checked include [October group](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464), [November informal](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02), [Hairer](https://github.com/hairer/humanise-yang-mills/tree/bd402a7abc4d2fe6d06bf379084ac6e603f073f5), [Armstrong](https://github.com/scottnarmstrong/yang-mills-informalization/tree/86d5be312abafa24eef6d92c90ed0e7599a17c0c), [3D SU(2)](https://github.com/altair-veyr/su2-3d-lattice-gap/tree/3f1a3be74afc8cec379588d2b0ae954c545f14b3), [constructive QFT](https://github.com/math-commons/constructive-qft/tree/e0181d4f1ebf9ea669981c0b596f9fa22a113690), [Alpöge compilation](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/d4095ece07abc1a29b3b774a14932f72dc158b13), [formal conjectures](https://github.com/google-deepmind/formal-conjectures/tree/280e5a84ca27025aa43f8cc96d3ff972b7f4a3d6) and [AI math catalogue](https://github.com/icyklop/ai-math-catalogue/tree/f894ba2e5f566c17ee42dc2ee56c02627b31891c). None of those tips was dated 21 December UTC. The repository sweep checked heads and selected files. It did not audit every branch, issue or proof.

## AI and formalization audit

**CITED.** The authors of the [direct Yang–Mills paper, acknowledgments](https://arxiv.org/pdf/2612.30552#page=529) describe AI use in the mathematical development as well as writing and acknowledge open arguments. [Milman](https://arxiv.org/pdf/2612.30976#page=2) and the [cubic Ising authors](https://arxiv.org/pdf/2612.31314#page=64) describe their use separately. More declarations worth following are [Arendt and Colbrook, p. 3](https://arxiv.org/pdf/2612.31100#page=3) on a positive-semigroup proof and Lean translation, [Galatan, p. 15](https://arxiv.org/pdf/2612.29892#page=15) on Gaussian chaos, [Zeng's abstract](https://arxiv.org/abs/2612.29841) on the Steiner ratio, and [Hai Zhang's submission comment](https://arxiv.org/abs/2612.31248) on assisted computations. These are author reports with different scopes. A mention in metadata can even be a denial, as in [30151](https://arxiv.org/abs/2612.30151).

**CITED · Formal scope matters.** [Dave Goel, one-dimensional gap paper, p. 1 note 2](https://hexagonmath.org/pdf/2612.05411v1#page=1) reports 4 of 17 checked statements unconditional and 13 with named inputs, including the principal equivalence among the latter. The author dates the v2 formalization to today and the mathematics to yesterday. [His thermalization paper, (1.1) and Theorem 1.1](https://hexagonmath.org/pdf/2612.05196v1#page=2) uses a family closed under induced restrictions and exponential insensitivity to **arbitrary** distant Hermitian perturbations. There is no bound on their strength within the distant region. The generator is specified. An ordinary covariance estimate for one state would leave those tests entirely open.

**CHECKED.** I inspected statements, dependencies and selected arguments. No Lean, comparator, simulation, proof search or build was run. I assign no new kernel-checked status. A formal implication with a named input still needs that input on the intended measure.


## Coverage, dates and reproducibility

**CHECKED · Counting rule.** I used the public [Monday arXiv announcement](https://arxiv.org/list/math/new?show=2000), including work submitted earlier and announced for 21 December. I counted a work once across new lists, then included distinct dated [Hexagon listings](https://hexagonmath.org/search) and two additional GitHub manuscripts. This is a morning snapshot in New York. Dates on manuscript covers, first discoveries and release dates can differ. There is no claim to all postings through midnight or to all AI use anywhere.

| Source | Screened rows | Contribution to count |
|---|---:|---:|
| arXiv, new sections of 21 lists | 2,028 | 1,913 |
| Hexagon, date shown as 21 December, through the 11:03 UTC refresh | 310 | 309 |
| GitHub, distinct manuscripts from Whitford-Pollard and Sun et al. | 2 | 2 |
| **Counted papers or updates** | | **2,224** |

**CHECKED · Archive accounting.** The first 19 new sections gave 2,006 rows. The last two are overlap checks. The union is the entire consecutive interval [2612.29451](https://arxiv.org/abs/2612.29451) through [2612.31363](https://arxiv.org/abs/2612.31363), inclusive. I checked the date, displayed versus total count and item sequence in the listings. A separate HTML element parser recovered the same set from the abstract-link IDs. The 547 cross-list rows added 15 older identifiers to the metadata screen, excluded from the result. I excluded arXiv replacements.

| List | New | List | New | List | New |
|---|---:|---|---:|---|---:|
| [math](https://arxiv.org/list/math/new?show=2000) | 453 | cs | 886 | stat | 43 |
| [cond-mat](https://arxiv.org/list/cond-mat/new?show=2000) | 106 | gr-qc | 38 | [hep-lat](https://arxiv.org/list/hep-lat/new?show=2000) | 6 |
| hep-ph | 43 | [hep-th](https://arxiv.org/list/hep-th/new?show=2000) | 35 | nlin | 1 |
| nucl-th | 8 | physics | 97 | quant-ph | 88 |
| astro-ph | 98 | hep-ex | 2 | nucl-ex | 0 |
| q-bio | 14 | q-fin | 15 | econ | 16 |
| eess | 57 | [math-ph](https://arxiv.org/list/math-ph/new?show=2000) | 11 | [cond-mat.stat-mech](https://arxiv.org/list/cond-mat.stat-mech/new?show=2000) | 11 |

**CHECKED · Screening depth.** I searched titles, abstracts and comments for gauge questions, scale and mixing estimates, transferable proof methods, and AI or formalization signals. On arXiv these flagged 21, 37, 29 and 99 records respectively, 178 in union. These counts are triage flags, with false positives and omissions. I examined selected abstracts, statements and proof passages, including work outside those flags. I fetched 50 listing PDFs for closer inspection and text search. I did not read 2,224 papers in full. I preferred exact estimates on a named measure, an explicit place to insert them and cheap adverse examples. The 18 numbered sections count taught methods, including the hand adaptations, once each. Supporting examples, source checks and (13) are included in those sections' count.

**CITED · All six new hep-lat records.** [29591](https://arxiv.org/abs/2612.29591) compares boundary tempering in SU(3) using cooled topological charge. [29608](https://arxiv.org/abs/2612.29608) concerns rotating plasma. [30922](https://arxiv.org/abs/2612.30922) studies lattice-spacing improvement in the Schwinger Hamiltonian. [31037](https://arxiv.org/abs/2612.31037) glues locally optimized deformations to reduce estimator noise. [31192](https://arxiv.org/abs/2612.31192) works through wavelet scales to address training slowdown in two-dimensional scalar theory. [31274](https://arxiv.org/abs/2612.31274) builds gates for a discrete subgroup. **ARGUED.** Better training and lower variance could help diagnose a model. Neither supplies an upper bound on the target expectation. The direct conditional paper was found outside this six-paper list.

**CHECKED · Hexagon identifiers.** Six complete pages and the three current-day entries on the seventh gave 303. A refresh added seven before a matching sequence of 43 old entries. Of the 310, 299 were v1 and 11 v2. I found 43 flags across the three mathematical filters. The declared text categories were 163 primarily AI-generated, 143 mixed and four primarily human-written. The separate self-reports of understanding were 83 all, 130 some, 97 none. These are metadata, with no inference of validity. I merged Baoyu Zhang's [arXiv 31224](https://arxiv.org/abs/2612.31224) and [Hexagon 05175](https://hexagonmath.org/2612.05175v1) by matching title and author. Different titles or unreported earlier versions can still conceal overlaps.

For reconstruction the following are Hexagon suffixes after `2612.`, inclusive ranges. The public search and arXiv new links will change.

- **v1** · 05075, 05080, 05089, 05091–05109, 05111–05126, 05128–05132, 05134–05160, 05162–05191, 05193–05200, 05202, 05205–05219, 05221–05232, 05234, 05236–05240, 05242, 05244–05246, 05248–05277, 05280–05282, 05284–05288, 05290–05313, 05315–05326, 05329–05335, 05337–05338, 05340–05342, 05344–05364, 05367–05368, 05370–05371, 05373–05398, 05400–05411, 05414–05417.
- **v2** · 02396, 03307, 05192, 05220, 05241, 05243, 05247, 05289, 05314, 05343, 05365.

**CHECKED · Search limits and local provenance.** In addition to the requested watch list, GitHub searches covered Yang–Mills, mass gap, AI-assisted mathematics, new Lean projects, Claude and Codex proof work with a 21 December UTC date filter. The six returned sets had 23, 9, 11, 40, 18 and 23 entries before overlaps and selection. I checked 59 repository tips across the watch list and discovery searches. Public web search and such repositories cannot identify undisclosed assistance, private work or all releases. The checks are selective outside the dated archives. The lane copy has no local Git metadata from which to authenticate the supplied `b9c9a5d48`. The source files themselves were read in place. The record was left unchanged.

**CHECKED · Local audit trail.** In this run folder, `work/manifest.tsv` has the paper identifiers, links and counting decisions. `work/ar.log`, `work/hx.log`, `work/hx-update.log`, `work/screen-final.log` and `work/audit.log` record the inventory. `work/heads.tsv`, `work/comparisons.tsv` and `work/search-hits.tsv` preserve the repository checks. `work/source-sha256.tsv` indexes local source captures. These are scratch records. The identifiers above suffice to reconstruct the counted lists without them.

**CHECKED · Retrieval notes.** A process-priority adjustment was unavailable. I continued the foreground source reads. Local PDF extraction used PyMuPDF. An initial Clay link failed and was replaced with the linked June PDF. I used the Johnson manuscript's actual `main.tex` filename after a guessed path failed. The corrected inventory scripts and final logs give the counts above.

RESULT: 2224 papers screened, 18 tools taught, 5 I would try on the Yang–Mills problem.

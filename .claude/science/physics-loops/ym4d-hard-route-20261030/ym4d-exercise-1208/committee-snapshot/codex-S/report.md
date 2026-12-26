# Phase S · What the two pressure results buy

**Aim for a full Wilson pressure defect of at most $1/100$ on a box within one fixed physical size on one SU(2) family. This is the seed $E(r)$.** Row 2338 bounds the error from removing the identity-field contribution on the Sussman–Alpöge (SA) family. Row 2339 gives a pressure lower bound in a regime that corresponds to shrinking physical boxes on both continuum trajectories. The upper bound on collective excitations at physical size remains open. I recommend zero immediate runs and one crux brief reserved for the next eligible top model. [Dispatch index](index.md) · [Lead’s entries for both results][ledger]

## Row 2338 · The part of the pressure that is now controlled

Use probability Haar on each link and one factor $\exp[-\beta(1-\operatorname{Re}\operatorname{tr} U_p/2)]$ per geometric plaquette. Write $Z_\beta$ for the resulting unnormalized periodic partition function. At depth $t$, the SA density $F_{t,n}(V)>0$ on the coarse $n^4$ torus integrates to the fine partition function at side $D=nL^t$. Put $I_{t,n}=\int F_{t,n}(V)/F_{t,n}(\mathbf1)\,dV$, with the identity on every link. At a common coupling and depth the exact equality is

$$
\begin{aligned}
\Phi_2(D;\beta)&=16\log Z_\beta(D^4)-\log Z_\beta((2D)^4)=A_t(n)+B_t(n),\\
A_t(n)&=16\log F_{t,n}(\mathbf1)-\log F_{t,2n}(\mathbf1),\\
B_t(n)&=16\log I_{t,n}-\log I_{t,2n}.
\end{aligned}
$$

The integral identity holds for all nonzero coarse sides and admissible step parameters. The estimate on $A_t$ needs stronger hypotheses. The released expansion writes each flat log density as a sum of site activities. Use **one list of steps on both tori**. At level $j$, the volume factors in the difference both equal $16n^4L^{4j}$. The activity difference is at most $2e^{-a_*L^jn}$, with $a_*=T.\mathrm{rt}/2^{10}>0$. The actual side $n$ appears before the outer release proof weakens it to a fixed threshold $n_S$. Hence

$$
 |A_t(n)|\le32n^4\sum_{0\le j<t} L^{4j}e^{-a_*L^jn}
 \le C_* n^4e^{-a_*n},\qquad
 C_*=32\sum_{j\ge0}L^{4j}e^{-a_*(L^j-1)}<\infty .
$$

This uses $nL^j\ge n+L^j-1$. For fixed $L>1$ the ratio of successive terms defining $C_*$ tends to zero. The bound requires the inverse coupling $x_i\ge y$ through $i=t$, $L\mid n$, and $n\ge\max\{L\,T.n_0,n_S x_t^{1/100}\}$. [Row 2338, Claims 1–2][flat] · [Activity estimate][activity] · [Use of the same steps at both volumes][two-tori] · [Exported theorems][assembly]

- **At $t=k$.** Choose the activity, volume and no-escape requirements together, then the common $M,\delta$, then $0<g_0<\delta$. This fresh existential choice matters. Row 2306’s previously selected table alone does not supply the new activity threshold. On the late tail $y\le x_k\le W'(g_0)<\infty$. Choose a sufficiently large, fixed multiple $n$ of $L$. The estimate holds at every late $k$, with physical side $r=n$ and mesh $L^{-k}$. [Row 2338, Claim 3][table] · [Continuum witness selection][selection]
- **At the last level above the floor.** Fix $g_0$. For a positive integer $J$ with $\lambda J>W'-y+c_r$, descent forces an exit within $J$ more steps. The last level before exit is $t=k+h$, $0\le h<J$, with $y\le x_t<y+2T.B$. Some $h$ recurs on an infinite set of cutoffs depending on $g_0$. Here $r=nL^h$ and the lower bound on $n$ can use $y+2T.B$. A prescribed $r=2^s r_0$ requires $L^{h+1}\mid r_0$, since $L$ is odd. Choose $n$ after $h$, or arrange the divisibility in the anchor. Increasing $s$ alone cannot supply it. The cold estimate is applied before the crossing. [Row 2338, Claim 4][stopping]

At a fixed admissible side with $|A_t|\le1/1000$, the decision is

$$
 B_t\le 9/1000\quad\Longrightarrow\quad\Phi_2\le1/100
 \quad\Longrightarrow\quad B_t\le11/1000 .
$$

The first inequality on an infinite common set would suffice. A value strictly between the two thresholds needs the signed $A_t$ to decide that box. The released estimates on $\log I$ grow with the volume. The sufficient lower bound $I_{t,2n}\ge e^{-9/1000}I_{t,n}^{16}$ for the *fluctuating* fields remains open. It still sees neutral and charged states. Multiplying each partition function by $c>0$ per connected torus would shift the full defect by $15\log c$ while leaving $I$ invariant if $F$ is rescaled with $Z$. Probability Haar and the exact flow integral fix that normalization. [Row 2338, budget and field-dependent estimates][budget]

Codex-R supplied the derivation of Carbon’s proposal. Claude Opus 5.5 checked it against the pinned SA source in a fresh session. Claims 1–4 as assembled are hand proofs. The lead’s Lean 4.36.0 replay checked seven arithmetic and divisibility statements, four axiom-free, one using `propext`, and two using `propext` and `Quot.sound`. The checker’s last run began at 39% free memory against the 40% appendix threshold. The lead replay began at 46% and exited zero. No other model has checked the 2338 note. The result earns the scalar allowance in codex-R rule 1. [Lean source][flat-lean] · [Recorded output][flat-log] · [Phase R rule][codex-rule]

## Row 2339 · What the cold lattice ray proves

Grok 4.7 wrote a hand corollary for bare periodic Wilson SU(2). For every $n\to\infty$ with $\beta_n\ge n^{32}$, it obtains $\Phi_2(n;\beta_n)\to\infty$. The decisive input predates this run. Row 1215, equation (19), gives $n\log(\lambda_0/\lambda^0_{j,+})\to0$ for each fixed excited neutral index $j$ of the **untwisted** spatial cube. Row 1221 checked that input. Each of the first $J$ levels therefore has time-$n$ weight tending to one. The full cube trace above the vacuum has $\liminf\theta_{\rm cube}(n)\ge J$ for every $J$. The transfer fold gives $\Phi_2(n)\ge8\log(1+\theta_{\rm cube}(n))$. The source already states the neutral trace divergence. Grok’s addition is its consequence for the absolute pressure. There is no effective onset $n_*$ in this proof. [Grok’s proof, steps A–D][ray] · [Equation (19) and the trace consequence][cold] · [Prior cross-provider check][cold-check]

The shell sum tested a different object. The Python integer GUIDE gives $5.0515<c_m<5.2137$ (rounded outward) for the spatially twisted vacuum constant. Its weight $e^{-c_m}$ would clear the single-state cube threshold $e^{1/800}-1$ **if it were an untwisted excitation**. It belongs to a different transfer operator. Grok withdrew the proposed contradiction with the strong-coupling expansion. Equation (23) transports only the magnetic vacuum energy, and the sign of its integrated response is open. The lead replayed six axiom-free integer lemmas, including power identities at $n=2,3,10$. The Python enclosure was not replayed. No second provider has checked the row 2339 corollary. [Guide and withdrawal][guide] · [Magnetic response identity][response] · [Lean source][ray-lean]

Grok recorded two K3s, each scoped to a proof style. With $N=n^3$, the first term $Nn(N/\beta)^{1/4}$ in (17), multiplied by $n$ and raised to the fourth power, is $n^{23}/\beta$. This error allowance cannot certify $o(1/n)$ accuracy for $\beta=O(n^{23})$. It supplies no lower bound on the actual error. Separately, (21) makes a sufficiently narrow tube around a flat connection have vanishing overlap with the bounded-energy band at $\beta=O(\log n)$. This tests concentration in a single tube. The Wilson law on regions with curvature fluctuations remains available to other methods. [Printed error][error] · [Flat-tube estimate][tube] · [Grok’s dispositions][ray-end]

**The scales and the measures matter.** At $D\asymp r/a$ for fixed positive $r$, the two bare trajectories grow like $(11/(3\pi^2))\log(1/a)$, far below $D^{32}$. Choosing $n=\lfloor\beta^{1/32}\rfloor$ on either bare schedule does give a failing sequence, at physical side $an\to0$. October allows a choice of $D\le r/a$. Failure at that one choice leaves the other sides available. Applying Grok’s theorem to the coarse $n$ of row 2338 would require a bare Wilson transfer and a growing side. Row 2338 gives a four-dimensional effective density $F_{t,n}(V)$ on a fixed coarse box with bounded $x_t$ for the chosen $g_0$. It provides no spectral comparison with the bare Wilson transfer at $x_t$. Likewise, the common one-loop slope supplies no matching bound between October and SA at their actual couplings. Row 2339 supplies neither an exclusion at fixed positive physical size nor an upper bound on the physical trace. The lead applied the record-only rule. [Family quantifiers in 2339][ray-domain] · [October versus SA][oct-coupling] · [R-opus return rule][opus-rule]

## The route to the full theorem

Jaffe and Witten ask for a nontrivial theory on $\mathbb R^4$ for **every compact simple gauge group**. For SU(2), the team needs one continuum theory with the gauge-invariant local field content, the expected short-distance behavior, and a Hilbert space containing excited states but no spectrum in $(0,m)$ for one $m>0$. On the Euclidean side the same Schwinger functions must have full $O(4)$ and translation covariance, reflection positivity, symmetry, reality, the required growth, and clustering in the chosen phase. Proving a one-size estimate is a sufficient way to attack mass generation. Field identification and reconstruction have their own obligations. [Jaffe and Witten, §§3–4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)

For the full pressure entrance $E(r)$, keep all four spatial boxes $B_j=(2D)^jD^{3-j}$ and weights $w_j=2^{3-j}$, for $j=0,1,2,3$. Write $T_j$ for the positive one-step Wilson transfer on the gauge-invariant slice of $B_j$, and $\lambda_{0,j}$ for its largest eigenvalue. Let $\theta_j(t)=\operatorname{Tr}[(T_j/\lambda_{0,j})^t]-1$. Sewing the four tori in turn gives

$$
 \sum_j w_j\log(1+\theta_j(D))\;\le\;\Phi_2(D)\;\le\;
 2\sum_j w_j\log(1+\theta_j(D)).
$$

A bound $1/4096$ on each full $\theta_j(D)$ suffices. All momenta, eight electric sectors and spectral multiplicities enter. Row 2336 gives $1+\theta_j=(1+\theta^{\rm neu}_j)/\bar z_j$ at time $D$, where $\bar z_j$ averages the eight temporally twisted partition ratios. This written decomposition has no separate check. It needs both a lower bound on $\bar z_j$ and control of neutral excitations. A neutral spectator can preserve every twist ratio and add $\log[(1+x)^2/(1+x^2)]$ to a one-axis fold, where $x$ is its excited weight at time $D$. Even one slow state can consume the allowance. On SA, rows 2330/2334 bound the high-energy contribution by $2^{-14}$ per shape and the weight visible to the specified bare graph by $o(D^{-p})$ for every fixed $p>0$. They leave the collective low-energy sum at ordinary time $D$ open. Once $\Phi_2(D)\le1/100$, the checked same-coupling inequality $\Phi_2(2D)\le70\Phi_2(D)^2$ propagates the entrance. [Four-box identity][fold] · [Transfer and twist decomposition][twists] · [Low-energy budget and spectator][low] · [Doubling check][double]

| Attack | Physical estimate and consequence |
|---|---|
| **October $E(r)$** | Prefer this for an argument on the bare Wilson law that works at the actual period-dependent coupling. Fix one witness and refinement. At each of cofinally many periods $P$, obtain $\Phi_2(D;\beta_{N,P})\le1/100$ on arbitrarily fine good meshes $a_N=1/d_N$, for some $3\le D\le r/a_N$. Use that period’s coupling on every auxiliary box. Take mesh before volume. Under the pinned release and finite-transfer inputs, the selected registered-field Hamiltonian has a simple vacuum, nonempty excited spectrum and a gap at least $\log(10/7)/(2r)$. [October transfer check][oct-seed] · [Registered-field scope][fields] |
| **SA $E(r)$** | Prefer this for an argument using the actual SA coarse law. Use $D=rL^k$, $\beta_k=\mathrm{betaAt}(L,M,k,g_0)$, on one infinite set common to all four shapes. Take volume first. With $\ell=2^{15}r$, the Offset theorem gives selected witnesses with a simple vacuum and gap at least $(2/\ell)\log(2^{18}/5041)$ for the centered smeared plaquette-energy scalar. A joint limit and reflection norms for mixed local fields on those witnesses are the next field-theoretic obligations. [Offset declaration][offset] · [Scope check, §6][scalar] |
| **October neutral alternative $N(r)$** | On the same October quantifiers, take $n=r/a_N\in4\mathbb N$, $n\ge2^{70}$, $u=\lfloor n/512\rfloor$. Require $\operatorname{Tr}(P_{\rm el0}T^u)/\lambda_0^u-1\le1/2$, with every neutral multiplicity. The corrected implication gives one clustering phase of weight at least $1/8$, with a nonzero normalized excitation and gap at least $2\log(52)/r$. Its identification with the publicly selected phase remains open. [Corrected propagation][neutral] · [Phase selection][atom] |

For each choice, fix $r$ after the witness data and independently of the cutoff. An aligned full seed implies $N(2^{15}r)$. The return from a neutral seed to the periodic pressure requires an additional elementary-twist estimate. R-opus reads the small-volume spectrum as a guide to side selection. Codex-R points out that even its application to $4r_0$ needs a comparison between $\log(4r_0)$ and $x_k$, and control of the spectral error. In particular $x_k\le W'$ gives no necessary lower bound of $3.88\,W'$ on $s$. Row 2339 does not supply that comparison. Q4 leaves $r$ and $s$ free. To exclude a given SA side required on an infinite subsequence one would need failure at *every sufficiently late* cutoff there. Refuting the existential seed would also have to cover the other admissible sides. [Neutral propagation and twist alternative][neutral] · [Row 2336’s verification limits][small] · [Owner decision Q4][owner]

To finish the SU(2) construction, carry a generating family of renormalized local polynomials in curvature and its covariant derivatives through the **same** phase and subsequence. Show that their mixed positive-time words have the required reflection norms and are dense in the physical space. The October work supplies mixed growth on diagonal-flat tests for finite bounded-degree families. Identifying contact extensions with lattice smears requires further estimates. A direct route around the pressure entrance would prove $\langle v,e^{-tH}v\rangle\le C_v e^{-mt}$ for a dense span of centered mixed words, with one $m>0$. Spectral positivity then kills the projection onto every $(0,m')$, $m'<m$, first on that span and then by density. After SU(2), the pressure formulation can be used for other groups. Each needs its own dynamical estimate and its local fields, including control of the relevant bundle sectors if a central quotient is used. [Mixed growth and contact domains][growth] · [Scope of the selected theory][fields]

## Where the bake-off agrees and where it can still decide something

The two R reports agreed on the physical target and proposed zero current-model proof briefs. Codex-R asked for the subtraction check. R-opus proposed none because the cold floor leaves the crossover open. The run establishes that the scalar can be made small and locates the unresolved dynamics in the integral over coarse fields. Carbon would split effort 45/45/10 between block disorder, stiffness running and the October or group extensions. I would release proof time on those directions when a concrete mechanism can attempt one of the calculations below. The current bounds stop on opposite sides of the crossover. The bare strong endpoint is $0.816009490$ for rooted Kotecký–Preiss on even rectangular tori of periods at least 26. The recorded weak endpoint is existential, $y_F>2^{2800}$. The SA flow floor $y\ge2^{1600}$ is a separate quantity. The missing dynamical step is to bound the neutral and electric weights at physical size while crossing the scales where the effective coupling becomes of order one. Grok’s lower bound changes neither endpoint. [Codex-R][codex-plan] · [R-opus][opus-plan] · [Carbon’s proposal, §4][carbon] · [Yardstick][yard]

| Live direction | First calculation and evidence that would change the ranking |
|---|---|
| **Cross from a weak action into a convergent strong expansion.** | Produce the blocked action on both boxes in the format the expansion accepts, including its normalization and a remainder bound on the full field domain. For example, rows 2194/2197 accept a Wilson head at $7/10$ and activities bounded by $\tfrac12 e^{-368 n_X}$ in their support convention. If a reference has coarse integral defect $b$ and its log-density error is at most $\varepsilon$ per site, separate estimates on the two boxes give $B_t\le b+32\varepsilon n^4$. Compare this with $9/1000$. Cancellation in the fold could give a better price. [Effective-action check, §9][eff] |
| **Couple fluctuating coarse blocks.** | Specify how the exterior is integrated and what transmits a disagreement. For a specified nearest-neighbor path of length $m$ in four dimensions, a joint bound $Cq^m$ with $7q<1$ could beat the count $8\cdot7^{m-1}$ of possible nonbacktracking paths from one origin. A sparse random winding sheet has arbitrarily small one-cell probability and still crosses the torus. The estimate also needs a sewing argument with the right sign for $I_{t,2n}/I_{t,n}^{16}$, including any seam cost. A conditional mixing estimate on normalized samples alone leaves that ratio undetermined. [Carbon’s block proposal][carbon] · [Existing upper-bound sources and their ranges][fold] |
| **Use a running stiffness or a twist.** | A signed estimate that survives integration across scales and controls a periodic *neutral* observable could change this ranking. Wall stiffness alone admits the coexistence counterexample. A twist ratio alone admits the neutral spectator. A sign measured on a few boxes supplies no uniform integrated margin. October’s pressure anchor and local stress have the specific reopening conditions in the owner’s decision. [Stiffness check][stiff] · [Neutral-crossing check][cross] · [Owner decisions Q2–Q3][owner] |

I would first test a proposed dynamical step on weak compact U(1) and on transverse Maxwell modes. On the largest shape the twelve lowest photon slots already contribute a limiting $12e^{-\pi}$ to the full low trace. Test a claim based on local data against the coexistence twins and the independent neutral spectator. Test an all-boundary requirement on a massive free field at large fixed $mr$. Failure there diagnoses a stronger hypothesis than a gap demands. Weak five-dimensional SU(2) is a dimensional guide. These tests can expose a false inference early. A small simulation or a second run of the same arithmetic cannot establish a uniform Wilson bound. [Comparator calculations, §§3–5][low] · [Upper-bound source check][fold]

Q5 allows a current-model brief to propose a new mechanism before its estimate is proved. For this wave I found no concrete new mechanism for bounding the coarse integral, the joint transmission along a block path, or the remainder at entry to a convergent expansion. Rephrasing the integral, cylinder tail, collar covariance, or twist factors would spend a model on the same missing weight. More bare strong-coupling digits, an uncalibrated side study, or a Lean wrapper around the conditional gap implication would leave the choice of route unchanged. The owner parked the October anchor and local-stress repairs and declined a separate unrestricted complete-cut repair. Row 2331 tested the collar condition. The separate neutral-seed brief is retired. [Decisions Q1–Q5][owner]

**Next probe.** Keep the R-opus text that actually went to Grok, once, for a genuinely new top model. The lead found no known unused eligible model in either R index. A proof on the stated family, a bound on a previously unpaid part of its spectrum, a new source of upper bounds at physical size, or a counterexample that would change routing triggers a targeted check by another provider. A restatement or another single-style K3 is recorded. An existing model can still take a genuinely new mechanism under Q5. Use the laptop for a cheap falsifier or a separate derivation and the Mini for proof-bearing finite arithmetic. The analytical Wilson bound needs its own proof. This recommendation creates no new owner decision. [Brief and return rules](index.md)

**Evidence used.** I read the two result notes and their Lean sources, compared the source files’ hashes with the lead’s replay identifiers, and inspected the relevant SA declarations at `3932084a9b82fc79466b4a2faad9ec032b637445` and October action and coupling declarations at `3456e5e75cf8d4cd558955a5c7638fba2d68f464`. The research snapshot was `4e015c0fbb819af007ac40e5b6c73338a98c6be6`. The Lean receipts and Python GUIDE above are attributed to their runs. I did not rebuild the releases or rerun the computations. This synthesis adds no independent validation row. [SA assembly][assembly] · [October coupling declaration][oct-source] · [FINISH entries][ledger]

[ledger]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md#L2423
[yard]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md#L72
[flat]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-check-flat-flow.md#L35
[table]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-check-flat-flow.md#L78
[stopping]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-check-flat-flow.md#L99
[budget]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-check-flat-flow.md#L113
[flat-lean]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmter-check-flat-flow/FlatFoldArith.lean
[flat-log]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmter-check-flat-flow/flatfold.out
[ray]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-crux-grok-4.7.md#L97
[guide]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-crux-grok-4.7.md#L57
[ray-end]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-crux-grok-4.7.md#L163
[ray-domain]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-crux-grok-4.7.md#L147
[ray-lean]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmter-crux-grok-4.7/RayIntegers.lean
[cold]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve23-astra62.md#L301
[cold-check]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve23-check-opus.md#L155
[error]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve23-astra62.md#L286
[tube]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve23-astra62.md#L333
[response]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve23-astra62.md#L375
[oct-coupling]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-october-anchor.md#L255
[fold]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteo-check-sources.md#L15
[twists]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteq-low-energy-complement.md#L62
[small]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteq-low-energy-complement.md#L130
[low]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtep-check-crux-carbon.md#L93
[double]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-contraction-opus.md#L17
[oct-seed]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkthermalport-opus.md#L13
[fields]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-selectedfields-opus.md#L258
[offset]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Offset.lean#L701
[scalar]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtep-check-crux-carbon.md#L166
[neutral]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-checkneutralprop-astra62.md#L38
[atom]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-checkoneneutralphase.md#L139
[growth]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkmixedgrowth.md#L153
[eff]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-effkp-check-opus.md#L109
[stiff]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkmixture-astra62.md
[cross]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkcrossing-opus.md
[owner]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteq-owner-decisions-neon.md
[activity]: https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/FreeEnergiesOfTheFlow/ValuesOnTwoTori.lean#L6-L15
[two-tori]: https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/FreeEnergiesOfTheFlow/ValuesAtFlatOnTwoToriProof.lean#L71-L107
[assembly]: https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/TheStatementsProvedTogether/FromSimilarityCarriesTheInfiniteLatticeProof.lean#L105-L133
[selection]: https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Formulation/FixedObservableContinuum.lean#L71-L103
[oct-source]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Source/Construction.lean#L37-L40
[carbon]: ../carbon2/B-carbon.md#L161
[codex-plan]: ../codex-R/report.md
[opus-plan]: ../R-opus/report.md
[codex-rule]: ../codex-R/index.md
[opus-rule]: ../R-opus/index.md

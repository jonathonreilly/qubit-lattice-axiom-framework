## Repo search

The lead's November 8 search covered main and PRs 10114, 10133, 10134 and 10141. The closest results assume admission. Main's `research/ym4d/library/out-lsc.md` 572–580 bounds a last-scale integral at an admitted coupling. PR 10141's `research/ym4d/library/ag1.md` 1173–1194 bounds live components above a supplied threshold. Its `fp1.md` 142–168 treats flat fibres. PR 10114's `RTARGET.md` 695–711 treats covariance at the trivial background. I checked those passages and searched the YM4D research and soft-route paths on all five refs for the release's floor identifiers and the quoted powers. That search returned no matches. R12 in the registry asks for transport from order-one bare coupling to the release floor. Row 1841 studies box doubling. This row concerns the floor in the release proof itself. The target-specific prior file is absent. [Lead's search](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md#L1019).

Rows 1464 and 1467 trace the radius bound. Row 1470 lists sixteen simultaneous conditions. Row 1754 eliminates the expansion budget between two of them. Row 1839 gives the bare Wilson coordinate and distinguishes the existential floor from its numerical lower bound. I reuse those results and leave the earlier block-readout tests to their rows. [Row 1467](lean-step-side-read-check-astra62.md) · [Row 1470](gap-k2-floor-sizing-opus.md) · [Row 1754](gap-floor-fl1-astra62.md) · [Band ledger, §3](gap-band-ledger-opus.md).

**Plan for row 1842.** Trace the floor into the return and the calibration. Prove smaller sufficient bounds for the steps that use it. Test the proposed interval at $2^{2800}$.

**Result at checkout `2231e05c2`.** The return proof accepts an explicit local threshold $H$ that saves more than 633,000 in $\log_2$ for one entry of its maximum. The separate calibration proof accepts a sharp smaller cutoff $Q$. The requested global endpoint is incompatible with the two published interfaces. At reference inverse coupling $G=2^{2800}$, the step-size hypothesis makes the prescribed test separation smaller than $2^{30}$. The cumulant estimate requires a separation greater than $2^{80}$.

**CITED.** Credit for the outline, complete account and release goes to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, using Tadeusz Bałaban's method. The outline and CA-I fetched at `31a47c543775` have the same Git blobs at `2bc0658f91d2`. The latter tree has no YM4 Lean construction. The local gap chain imports that construction and identifies its revision as `3932084a9b82`. The proofs below use that revision for Lean. [Outline index](sa-index/README.md) · [CA-I index](sa-index/ca-full/index.tsv) · [Public text revision](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/tree/2bc0658f91d2) · [Gap chain](../lean/gapchain/GapChain/Stage0.lean#L9-L15).

## Which floor enters the proof

**CITED.** In the outline, RF22 fixes the weak drift constants and the marked-error budget, then raises $Y_H$ to meet every error bound. RF23–RF25 require an analytic construction on the next scale. The step theorem at CA-I 4136–4207 cites Bałaban's CMP 109, Theorem 3, and CMP 116, (2.31), with thresholds that depend on the earlier constants. CA-I 1349–1366 gives $q\ge118$. Condition $\Gamma4$(e) requires $\gamma\le e^{-q}$, and CA-I 1686–1691 gives $Y_H\ge\gamma^{-2}+c_5+1$. These are the sources of row 1754's $e^{236}+c_5+1$. The separate Wilson-term ceiling $\gamma_W$ at CA-I 56321–56339 has no stated value. CA-I 3636–3653 gives $g^{-2}<x_K\le g^{-2}+B_\sharp$ once the prefix extension and drift hypotheses hold. The numerical release bound below comes from its own block map and parameters. [RF22–RF25](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20736-L20801) · [CA-I step](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4136-L4207) · [CA-I log-power condition](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L31818-L31826) · [Wilson ceilings](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56321-L56339).

**CITED.** Use the ledger's bare Wilson units. The release starts with $x_0=\beta$. A stage has inverse coupling $x$, range $R(x)=\lceil x^{1/100}\rceil$ for $x>0$, and box radius $\lfloor R(x)/2^{11}\rfloor$. Fix an admissible assignment $T$, write $L=T.\mathrm{side}$, $B=T.B\ge1$, $n_0=T.n_0\ge4096$, and $C=2^{40}L+4n_0+2^{17}$. The side is odd and $L\ge2^{40}$. Write $F$ for **any** inclusive witness for the sixteen fields $T.\mathrm{FloorConditions}(C,1,x)$ at every $x\ge F$. Distinguish $F$ from the expansion-return maximum $\max(y_C,y_D,y_R,y_P,F,T.\mathrm{floorMin})$ and from the reference inverse coupling $G=g^{-2}$ used in calibration. The latter has further lower bounds. [Definitions](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean#L63-L154) · [Sixteen eventual inequalities](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/FloorsOfTheParametersProof.lean#L580-L594) · [Return maximum](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/ExpansionReturnsAtDrawnParametersProof.lean#L25-L41).

At $x=F$, the radius field gives $R(F)\ge2^{11}C$, so $F>(2^{11}C-1)^{100}$. Dropping the side term leaves $2^{13}n_0+2^{28}-1>2^{28}$ inside the power. This is the source of $2^{2800}$. The polynomial weight and square-root budget together give $F>2^{1\,279\,085}$ at admissible sides (row 1754). Both are necessary bounds. The construction also takes maxima over witnesses of unspecified size, including $T.\mathrm{floorMin}=\max(T.y_C,2^{1600})$. [Radius proof, row 1467](lean-step-side-read-check-astra62.md) · [Weight proof, row 1754](gap-floor-fl1-astra62.md).

The response proof carries this return threshold into the chosen step floor $y$. The Wilson-pair proof requires

$$
G\ge\max\{U_1,U_2,X,y,2^{18},4B,(2^{13}L)^{1900},\,|2E_{\rm cal}|^{100}\}.
$$

Here $U_1,U_2$ come from the passage window and the comparison of flows. The cumulant estimate supplies $X$ and a coefficient in the error constant $E_{\rm cal}$. The top trajectory proof includes the pair threshold among five numbers $Y_i$, and takes $\gamma=1/\sqrt{\max(4,Y_1,\ldots,Y_5)}$. These inequalities describe witnesses one can exhibit by the published proofs. The exported existence statement does not specify a least witness. [Response threshold](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TheParametersAreDrawnParametersProof.lean#L41-L49) · [Pair thresholds](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TheTieOfThePairsToTheMeasureProof.lean#L191-L223) · [Top floor](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/QuaternionicWilsonModel/TheTopOfTheTrajectoryWithTheFlowProof.lean#L135-L145).

## A smaller sufficient threshold for the expansion return

**PROVED, for a fixed admissible assignment.** Put

$$
S=\max(2^{40}L,\,4n_0+2^{16}),\qquad
H=\max\left\{S^{100},\ 202B,\ 2B+(B/50)^{100/99}\right\}.
$$

In the return maximum one may replace the entry $F$ by $H$. Keep $y_C,y_D,y_R,y_P$ and $T.\mathrm{floorMin}$ as supplied. The conclusion is the same expansion return with all its density, regularity, price and uniqueness clauses.

Indeed, take $x\ge H$ and $|x'-x|\le2B$. Then $x'\ge x-2B>0$. The bound $x\ge202B$ gives $x\le(101/100)x'$ and $x'\le(101/100)x$. For $t$ between $x$ and $x'$, the derivative of $t^{1/100}$ is at most $1/[100(x-2B)^{99/100}]$. The definition of $H$ gives $2B/[100(x-2B)^{99/100}]\le1$. Hence the real roots differ by at most one. Their ceilings also differ by at most one. Finally $R(x)\ge S$ and $S\ge2^{16}+1$, so $R(x')\ge2^{16}$. These are precisely the two range comparisons, the next-range floor, the side floor, the base floor and the coupling comparison used at lines 54–66 and 74–83 of the return proof. The remaining inputs there come from the four retained estimates, admissibility, or the input expansion. The same bounds supply the numerical inputs of the well-posedness helper used by the cell proof. This is a proof of the actual projections used at these calls. [Return uses](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/ExpansionReturnsAtDrawnParametersProof.lean#L43-L85) · [Well-posedness helper](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ResponseInTheExpansion/MassAlongTheLevelsProof.lean#L138-L169) · [Cell call](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/CellOfTheFlow/TheDrawsStandOnGroundsProof.lean#L116-L131).

**PROVED. Size of the reduction at these calls.** For every such $T$ and every old witness $F$,

$$
H<F^{50/99},\qquad \log_2 F-\log_2 H>633\,000.
$$

For the geometry, use the intermediate inequality $F>32C(C/L^{1/640})^{16000}$ from row 1754. Since $L<C/2^{40}$, this gives $F>2^{1005}C^{15976}$. Thus $S^{100}<F^{50/99}$ because $1<S<C$ and $100\cdot99<15976\cdot50$. For the motion, the release sets $E_3=4B/\eta_3$ with $0<\eta_3\le1$. The square-root field gives $4B\le E_3<\sqrt F$. Hence $202B<51\sqrt F<F^{50/99}$, since $F>2^{2800}$ and $F^{1/198}>2^6>51$. Also

$$
2B+(B/50)^{100/99}
<\tfrac12\sqrt F+200^{-100/99}F^{50/99}<F^{50/99}.
$$

Apply row 1754's lower bound on $\log_2 F$. The bits saved exceed $49\cdot1\,279\,085/99>633\,000$. This compares two sufficient inputs to the same local use. The release also calls analytic theorems with separate thresholds. No upper bound on those thresholds enters this comparison. [Expansion weight](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean#L10-L14) · [Row 1754, Lean floor](gap-floor-fl1-astra62.md).

**PROVED. The assembled return can discard its outer $F$ entirely.** The regularity proof that supplies $y_R$ takes its own witness $F_R$ at $C_R=2^{40}L+4n_0+2^{16}+2$, with $y_R\ge F_R$. The release passes this very regularity proof to the return. Here $C_R$ is an integer, $C_R>2^{40}L$ and $C_R>S$. The preceding comparison therefore gives $F_R>2^{1\,279\,085}$ and $H<F_R^{50/99}<F_R$. With this choice of $y_R$, one may set the explicit outer entry to $1$ because $y_R$ alone supplies $H$. This removes a full invocation of the sixteen conditions at the return. It also identifies why removing that entry cannot establish a smaller endpoint. [Regularity maximum](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/RegularityOfTheImageProof.lean#L15-L29) · [Assembly of both calls](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TheStatementsProvedTogether/FromZetaOfAGroundIsBorelProof.lean#L73-L88).

One can instead replace *both* calls by $H$. At regularity lines 29–68 the only projections used are again the nearby bounds and the range. The proof of $H$ supplies them at lines 53–65 and 68. The three measurability thresholds still enter $y_R$. [Regularity proof](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/RegularityOfTheImageProof.lean#L29-L82).

**PROVED.** One range check in the price proof does pass below the target. Its class sum asks for $2^{16}+1\le R(y)$, which is equivalent to $y>2^{1600}$ for $y>0$. Thus $2^{1600}+1$ is an explicit sufficient input to that field. The same class sum also needs $2^{18}C_E R(x)^{12}\log x\le x^{1/6}\le r_{\rm gas}x$ for every $x\ge y$, and the nearby bounds. The price proof takes a separate witness for those conditions. [Price maximum](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/PriceOfTheImageProof.lean#L10-L25) · [Class sum](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/SumOfAClassAtAStep.lean#L9-L19).

## What still prevents a smaller band endpoint

**PROVED. Step admission.** The returned step has the field $2^{40}L\le R(x)$ in `StepSetup.IsWellPosed`. Since $L$ is odd and $L\ge2^{40}$, any such step obeys

$$
x>(2^{40}L-1)^{100}>2^{8000}.
$$

At the single test value $x_*=2^{2800}$ one has $R(x_*)=2^{28}$. The side term alone exceeds $2^{80}$. A floor below $x_*$ would have to admit $x_*$ for the claimed interval. This test survives the removal of every bundled floor field from the return proof. The release also has a bare Wilson input expansion at each $\beta\ge y$ under the stated admissibility and derivative bound. [Well-posed stage](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/FactorsOfAStep.lean#L115-L125) · [Wilson input](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/WilsonWeightHasAnExpansion.lean#L7-L13).

**PROVED. Terminal calibration.** This test uses a different consumer. Set $A=2^{12}L$, $G=g^{-2}$ and $P=G+2B$. The proof has $4B\le G$, hence $P\le3G/2$. At the terminal value $G<x\le P$ the mesh is one. The window-level cumulant theorem requires the separation $d$ to obey

$$
A R(x)\le d\le x^{1/90}. \tag{1}
$$

The calibrated observable itself uses $d=P^{1/95}$. Both powers and the factor $A$ are read by the next proof. [Cumulant theorem, hypotheses](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/FourPointCondition/LawsAtALevelOfTheWindow.lean#L10-L22) · [Calibrated test functions](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TopStatementDefs.lean#L39-L52) · [Invocation at mesh one](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TheTieOfThePairsToTheMeasureProof.lean#L218-L266).

Even a free choice of $d$ in (1) requires $x^{1/900}\ge A$, since $R(x)\ge x^{1/100}$. Thus $x\ge A^{900}\ge2^{46800}$. If one also replaces $R$ by *any* positive integer range, (1) still requires $x\ge A^{90}\ge2^{4680}$. These bounds use only the distance window and the side. The prescribed observable forces the stronger inequality

$$
(3G/2)^{1/95}\ \ge\ P^{1/95}\ \ge\ A R(x)\ >\ A G^{1/100},
\qquad G>(2/3)^{20} A^{1900}>2^{98788}.
$$

Here $1/95-1/100=1/1900$, $A\ge2^{52}$ and $(3/2)^5=243/32<8$. This gives a necessary reference-coupling bound without using the release's explicit calibration cutoff. It applies when the window theorem is used at an actual passage. Directly at $G=2^{2800}$ one has $P<2^{2801}$, so $d<2^{30}$, whereas $x>G$ gives $A R(x)>2^{80}$. There is also a test for any new upper distance $x^u$. With the present $R$ and $A$, it could reach the required lower distance at $x_*$ only if $u\ge 1/100+(\log_2 A)/2800>1/35$. This tests only whether a distance exists. The analytic estimate at that distance is a further obligation.

## The sharp cutoff for the prescribed separation

**PROVED.** One can also lower the printed calibration constant while keeping the observable and every downstream hypothesis. The old numerical hypothesis of `separation_scale_bounds` is $P\ge (2A)^{1900}$. Let $D=A^{19}$. The least threshold for its first conclusion to hold for every larger $P$ and every allowed $x$ is

$$
Q=[A(D+19)]^{95},\qquad
\log_2 Q=1900\log_2 A+95\log_2(1+19/D).
$$

To prove sufficiency, put $m=\lceil P^{1/100}\rceil$. We need $P\ge(Am)^{95}$, since $x\le P$. If $m\le D+19$, this follows from $P\ge Q$. If $m\ge D+20$, Bernoulli's inequality gives

$$
\frac{(m-1)^{20}}{m^{19}}=m(1-1/m)^{20}\ge m-20\ge D.
$$

Raise this inequality to the fifth power and use $D=A^{19}$. Then $P>(m-1)^{100}\ge(Am)^{95}$. The upper separation $P^{1/95}\le x^{1/90}$ uses only $G\ge2^{18}$, $P\le2G$ and $G<x$. Indeed $2\le G^{1/18}$, so $P\le G^{19/18}$. The release uses the two conclusions at the cumulant theorem. All test functions, torus size, mesh, first-passage bounds and error budgets are the same. At lines 218–223 one can therefore replace the entry $(2A)^{1900}$ for $G$ by $Q-2B$, since $P=G+2B$. [Original numerical lemma](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TheTieOfThePairsToTheMeasureProof.lean#L93-L141) · [Calibration and use](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TheTieOfThePairsToTheMeasureProof.lean#L218-L266).

For sharpness, take $m=D+19$. For $0\le u\le1$, the second derivative of $(1-u)^{20}$ is at most $380$, so $(1-u)^{20}\le1-20u+190u^2$. Hence $m(1-1/m)^{20}\le D-1+190/m<D$. It follows that $(m-1)^{100}<Q<m^{100}$, the last inequality using $D<m$. For $P$ just below $Q$ in this interval take $x=P$, $G=3P/4$. These meet the hypotheses of the numerical lemma. Now $R(x)=m$ but $P^{1/95}<Am$. This proves sharpness for the uniform lemma. It makes no assumption about where an actual Wilson trajectory lands.

The reduction from $(2A)^{1900}$ to $Q$ saves strictly between 1899 and 1900 in $\log_2 P$. In fact $1<(1+19/D)^{95}<2$ by bounding its binomial expansion by the geometric series of ratio $95\cdot19/D<1/2$. The original calibration entry itself lies below the old step witness, since row 1754 gives $F>2^{640045}L^{15976}>(2^{13}L)^{1900}$. The top proof first selects the step threshold, then maximizes the reference thresholds. Tightening this entry alone cannot move that maximum. [Response assembly](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TheParametersAreDrawnParametersProof.lean#L41-L49) · [Top trajectory](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/YangMills/Construction/QuaternionicWilsonModel/TheTopOfTheTrajectoryWithTheFlowProof.lean#L121-L151).

## Ladder update

**PROVED, row 1842.** The full sixteen-field witness is redundant at the outer return. The local bounds $H$ and $Q$ preserve the hypotheses used at the specified calls. Step admission and terminal separation each independently exclude the requested band endpoint when the respective consumer is kept. A new proof below $2^{2800}$ must supply a step on the shorter available range and a cumulant estimate for the prescribed Wilson bumps at their actual separation, or supply conclusions that bypass those calls. The existence of such estimates is open.

**CITED.** The TeX step and RF22–RF25 are reused on their stated domains. The release's density, regularity, price, Wilson input, first-passage and calibration conclusions stay as specified. The changes proved here concern the numerical inputs to the return, its regularity and well-posedness helpers, and the separation lemma. The original sixteen-field theorem still applies wherever a proof requests it in full. **ARGUED.** The published maxima give no ranking of the least sufficient analytic thresholds. In particular, calling the largest known lower bound the dominant threshold would be **GUESSED**.

This is research text. The new inequalities are hand proofs. Exact integer and fraction spot checks served as guides. These replacements have had no Lean kernel replay or separate review and carry no audit status.

RESULT: log_2 y_F' < 2800 has no solution with the published downstream hypotheses. The outer return entry can be set to 1. The complete weak endpoint remains existential.

## Repo search

Plan for row 1754. Check the lead's search, the prior work and the FLOOR ladder for overlap. Match the exact marginal in row 1751 to the maps in the published account. Trace each release constant to its estimate. Then test one block step with explicit constants and record the first open inequality if the proof stops there.

The lead's November 8 search covered main and PRs 10114, 10133, 10134 and 10141. Section 12 locates the nearest earlier work on a change of block average. PR 10114, `RTARGET.md` 695–711, treats the covariance at the trivial background. Its `BARE_COUPLING_MATCH_ASTRA.md` 362–375 computes a fixed-domain Haar prefactor for a different kernel. PR 10141, `research/ym4d/library/fp1.md` 142–168, compares two averaged flat fibres. Its `ag1.md` 1173–1194 assumes an admitted history. Main, `research/ym4d/library/out-lsc.md` 572–580, bounds a last-scale integral at an admitted coupling. These results leave open the signed drift for the single straight path. A further search for `FloorConditions`, `clusterRange`, either row name or “parametric weak-coupling block step” found zero Markdown or TeX files outside this lane on these five refs. The same search also gave zero files on PR 10144 at `1f20846b8057`. The five original refs were `8b11ae2bb95e`, `f76f6c649cff`, `89faef229ff6`, `1e70c7211a2c` and `a2f6a430e251` in that order. PR 10114 and Grok’s PR 10133 share the same one-loop review (`REVIEW_UNIFORM_ONE_LOOP_COUPLING_ASTRA.md`, 39–45 and 278–295). It controls accumulated finite parts for an odd-side paired mean and leaves the sign of an individual step open. The working source is `d59d63c1e`. The task-specific prior file is absent. The registry assigns R12 to a downstream carry on the bare trajectory (line 1019). It has no FL1, FL2 or W-par entry. [Lead's search, §12](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md).

Rows [1464](lean-step-side-read-opus.md), [1467](lean-step-side-read-check-astra62.md) and [1470](gap-k2-floor-sizing-opus.md) already trace the numerical floor of the Lean release. Row 1470 tabulates the sixteen floor fields. The later small-field work [uses a 384-contour mean](gap-k2-t1-small-field-astra62.md). Row [1741, §5.1](gap-largen-lv4-fable.md) uses a single path with a normalized group kernel. Row [1751, §§3.1–3.3](gap-cont-ct4-fable.md) carries the neutral quantity exactly and asks for a step on the resulting actions. Its count above $2^{2803}$ assumes one-loop running for this map. The outline index points to the transfer of block averages, the one-loop obligation and the conditions for forming the next step. The CA-I index gives the separate large-field and stopping conditions. [Outline index](sa-index/README.md) · [Open obligations](sa-index/obligations.md) · [CA-I 4.12–4.19 index](sa-index/ca-4.12-4.19/README.md) · [Three-part account index](sa-index/ca-full/README.md).

**Result for row 1754.** Two simultaneous Lean release conditions force $x>2^{1\,279\,085}$ at every admissible side. For the straight path, the exact leading Hessian preserves the long-wavelength coefficient and changes the finite-momentum action by order $y$. The unresolved quantity is the signed, order-one response in (8b). The repeated-step estimate (10) also limits a bounded-band proposal in terms of its actual locality constants.

## FL1. The step in the TeX account

**CITED, unchecked.** Ethan Sussman and Levent Alpoge wrote the outline and the complete account with Claude and Codex. They use Tadeusz Bałaban's method. References I, II and III below mean the three parts of their account at `31a47c543775`. On its regular set their map averages transports from all sites in a block. In QC3 the outer operation is the exponential of an average of logarithms relative to one straight path. CA-I uses a deterministic map. The single straight transporter occurs as a fallback on an exceptional null set. Row 1741 adds an independent group rotation to each straight path. Normalizing either operation conserves mass. The conditional integrals and their Hessians depend on the operation. The outline lists transfer between averages as open obligation A4. [Outline 3898–3906](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3898-L3906) · [Outline 7957–7987](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7957-L7987) · [I 786–842](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L786-L842).

**CITED.** The small-field one-step theorem is I 4136–4181. It takes a family with Bałaban's inductive bounds and returns one on the next scale with the same constants. Its hypotheses include the free-current operator bounds, the hereditary analytic domain, torus compatibility, and a coupling ceiling. For the modified cutoff it also needs $C_1g(\log g^{-2})^{p_1}\le\varepsilon_1^{\rm I}$ throughout the range and $(A_1/A_0)p_0(g)$ above the CMP 116 cutoff threshold. The account imports CMP 109, Theorem 3, and the independent threshold of CMP 116, (2.31), which depends on $M,\kappa$. In CMP **109**, pp. 259 and 264, Theorems 1 and 3, Bałaban assumes small running couplings. His $\gamma$ depends on the other constants. CMP **122**, p. 175, (0.1), and p. 185, (1.38)–(1.39), show why a hot plaquette needs a new estimate in four dimensions. A ratio of log powers must be small even after multiplication by a constant times $L$. The numerical constants of this argument depend on the charts and decay estimates. I checked the printed PDF pages. [I 4136–4207](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4136-L4207) · [I 4209–4237](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4209-L4237).

**CITED.** The following are the dependencies of the real step floor. A floor is a sufficient restriction on this construction. Some entries specify only an order of choice. “Structural” below refers to the kind of estimate this method needs.

| Source lines | Constants that enter | What sets their size |
|---|---|---|
| I 1345–1425 | $d=4,N=2,r,r_0,p_0,p_1,q,\kappa_0,v,\beta_s,\beta_0,\beta_H,\alpha_6$, the auxiliary windows, then odd $L\ge L_0(N)$. Stage 2 fixes $\delta(L),c_0,c_2,c_5=2c_2,M_1^{\rm thr},\delta_0,a_0,B_0,\delta_1$ and counting constants. | Counting powers and the margins $1/4,1/7,\kappa_0\ge17$ serve this proof. Oddness nests its centred blocks. It specifies $L>11$ and further floors on $L$. It leaves $L_0$ unevaluated. |
| I 1474–1555 | $\kappa\ge\max(10\log L+1,C_\delta/\delta,\ldots)$, $\kappa_1\ge\max(16\kappa+1,4L\kappa+1)$. Then $M_1,M_1^\sharp,M_2,R_1$, the walk constants $B_1,B_3,B_5,a_1,B_W,\delta_W,\mu_0$, widths $\Theta_1,\varpi_T$, lengths $r^\prime,\ell$, $\hat c$, and $M\ge L^3M_1$. Here $\hat c$ sets $\gamma_2=\hat c(LM)^{-4}$. For example $\delta_W M/4\ge32\kappa_1+2\log(LM)+C(d,L)$. | Positive decay after summing walks is structural. The powers of $L$, cube enlargements and spent fractions of decay are proof choices. Applying the pre-$M$ constants $B_W,\delta_W,\mu_0$ on local backgrounds is an incomplete input, I 2239–2255. |
| I 1558–1578, 1590–1638 | $A_1,A_0,C_0,C_1$, then $\alpha'_1,\alpha'_0,\alpha_1,\alpha_0,\alpha_2,E_0,\alpha_4,C_\beta,\varepsilon_0^{\rm I},\varepsilon_1^{\rm I}$. Representative conditions are $A_0/A_1\ge\max(c(d)(1+\beta_0)B_3L^{d+2},c'(d,L)M^2)$, $C_1>2B_3^2 O(1)MC_0$ and $(LM)^4\alpha_i\le1$ for the stated radii. | The fluctuation and background must fit a chart. Crude uniform norms, volume factors and slack fix the displayed margins. The $O(1)$ is unspecified. The running field also obeys $\sup O(1)LM\varepsilon^{\rm run}(x)\le R_1M_1a_1$ above the floor. |
| I 31784–31900, 32226–32289 | $\Gamma0$–$\Gamma3$ bound the marked kernel, its budget and the two cluster sums using $K_{CE},K_\varepsilon,K_R,c'_\Sigma,K_\pi,E_0,\nu_{\rm CL},\vartheta(\gamma)$. $\Gamma4$ bounds the change of running radii. $\Gamma5$ requires $3\vartheta(\gamma)\le1$. $\Gamma6$(i)–(viii) fits operator and exponential bounds. $\varphi1$–$\varphi6,\varphi B$ impose the earlier geometry and rate floors. | Activity smallness against the number of terms, covariance decay and room for derivatives are structural. Counting in absolute value, the half budgets, bounds on all sites and numerical margins are choices. The marked moment costs $C'=2C_\Pi K_{CE}/(c_T\min(C_0,C_1))^2$. Here $C_\Pi$ includes the response bound $4C_{\mathsf h}^2 C_A$. |
| I 1642–1718, 4012–4025, 56321–56378 | Choose $\gamma$ below the imported thresholds. Require $x\ge\max(8c_2+4,C_\beta+1,2c_5)$ for $x=\gamma^{-2}$, $2c_2/x\le1-(1+\beta_0)^{-2}$, and $\sup_{t\ge x} C_it^{-1/2}(\log t)^q\le\alpha_i$. Bound the unmarked error by $C_{\rm rem}\varepsilon_1^{\rm I}\le c_0/2$, and the marked error by $C'\gamma^{\kappa_0-8}\le\min(c_0/4,1)$. The action-domain ceiling $\gamma_W$ collects four first and three second Wilson-term ceilings, including their graded versions, $e^{-1}$ and the stage ceiling $\gamma_0$. Then $Y_H=\gamma_H^{-2}\ge\gamma^{-2}+c_5+1$. | Control of errors relative to drift and of the hot contribution relative to entropy is structural. The fractions, log powers and reserve of one are sufficient choices. The paper expressly gives no value of $\gamma_W$. Consistency of the order itself has hypotheses at I 2271–2299. |

**CITED. Details of the last choice.** In the cluster sums write $v=\vartheta(\gamma)=C_\vartheta(\log\gamma^{-2})^{-(q-p_0)}$, with $C_\vartheta=2C_sA_1\max\{1/(c_\alpha C_0),1/(c_T\min(C_0,C_1))\}$. Write $h=\kappa_0-5$ for the power of $g$. Chapter 4.7 calls it $\kappa_1$ and calls the CMP 116 spatial decay parameter $\varkappa_1$. The first four tests are

$$
\begin{aligned}
 2K_{CE}\gamma^h&\le E_0\quad\text{with the running budget},\\
 K_{CE}K_\varepsilon(1+\beta_0)^{2h}v&\le\tfrac12,\\
 K_Rc'_\Sigma(1+\beta_0)^{\kappa_0-2}v\gamma^3&\le1,\\
 [K_\pi+K_\varepsilon+K_Rc'_\Sigma\gamma^{\kappa_0-2}/E_0]E_0 v&\le\tfrac12\nu_{\rm CL}.
\end{aligned}
$$

Here $K_\varepsilon=c_\pi''\sigma_{L,\beta_H}$. The six radius comparisons in $\Gamma4$ use $c_5,C_\beta+1,\beta_0,q,\log\gamma^{-2}$. The eight local tests in $\Gamma6$ use the free-current radius $c_Tr_i\le 1/(4C_F')$, $b_i\le1$, and the frame constants $B^{109},c_{12},c_Q,\mathfrak b,O_{(3.37)},B_3,\bar\theta,\bar\theta_J$. They pay for exponential and derivative estimates on one chart. The auxiliary inequalities include $L\ge27$ odd, $R_1\ge L$, $\delta_0 M\ge32L$ and $2LR_1M_1\le M$. They already exclude $L=2$ in this construction. A separate large-field test assumes $q_*\ge p_1+1,\ p_0\ge5r,\ \ell_0^2\le L/3$ and a strengthened exponent with $8r_0$ in the older-shell bound. Its seven Wilson-term ceilings come from powers of $g$ times log powers, the small function $\mathfrak m'$, or $\Xi e^{-cM_1R(g)}$. Their inputs include $\mathfrak m,\mathfrak m',\Xi,\bar\sigma,b_0$ and imported bounds. The theorem assumes the first and second Wilson estimates and lists three further paper inputs without individual names there. These dependencies stop a numerical evaluation. [I 29147–29165](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L29147-L29165) · [I 30027–30041](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L30027-L30041) · [I 31784–31900](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L31784-L31900) · [I 56123–56188](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56123-L56188) · [I 56321–56340](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56321-L56340).

**PROVED from the printed conditions.** The TeX account already has a large numerical obstruction of its own. With $d=4$ and $r_0\ge r\ge2$, the printed floors give $p_0\ge9r_0+8r+3\ge37$, hence $q\ge3p_0+3r+1\ge118$. Condition $\Gamma4(e)$ gives $\gamma\le e^{-q}$. Thus its chosen $Y_H$ is at least $e^{236}+c_5+1$, even before the unknown thresholds can increase it. This floor pays for log-power radii. The function $x^{-1/2}(\log x)^q$ decreases for $\log x\ge2q$, as direct differentiation shows. A new norm or a direct supremum estimate would need its own proof. [I 1345–1369](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L1345-L1369) · [I 31818–31826](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L31818-L31826) · [I 1686–1691](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L1686-L1691).

**CITED.** For the account let $x=g_{\rm CA}^{-2}$, the coefficient of the normalized Wilson action. Row 1751 takes $y=g_{\rm std}^{-2}$, so $x=4y$ at the bare SU(2) Wilson input. The corresponding slopes are $c_0=11\log L/(3\pi^2)$ in $x$ units and $c_0/4$ in $y$ units. A comparison of the effective actions still needs a theorem for the two kernels. The finite part in I is $c_2=C_{\rm det}+\tfrac12C_{\rm cmp}$. From a bound on partial sums, one individual Gaussian decrement is bounded below by $c_0-2c_2$. The unmarked estimate at I 4031–4069 is incomplete at the comparison of its Cauchy domain and its response at radius $\delta_{l-1}/g_{l-1}$, I 4084–4127. The marked bound $C^\prime g_k^{\kappa_0-7}$ uses the free-current response and the second-moment bound in I 32226–32289. The conclusion for a formed prefix is $\lambda_\sharp(j-i)-c_5\le x_i-x_j\le B_\sharp(j-i)$, with $\lambda_\sharp=c_0/2-\bar\varsigma,\ B_\sharp=C_\beta+\bar\varsigma$. The reference window ends at $g^{-2}<x_K\le g^{-2}+B_\sharp$. A signed step at every scale would be stronger. [I 3901–3929, 3967–4025](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3901-L4025) · [I 4031–4127](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4031-L4127) · [I 32412–32446](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L32412-L32446) · [I 56342–56378, 56419–56449](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56342-L56449) · [I 3636–3653](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3636-L3653).

In the outline, B3 and RF20 allow an unmarked bound $Cx^{-1/2}(\log x)^p$ and a marked bound $C_vx^{-(\kappa_0-4)/2}$ on distinct domains. RF22 fixes the weak triple first. It raises $Y_H$ until the sum fits $\min(c_0/4,1)$ and the marked term fits $\bar\varsigma$. RF23 requires separate formation of the next action. CA-II assumes the flow and the one-loop lemma, at the additional correlation ceiling $g\le\gamma_J\le\gamma_H$. It retains an offset $2c_2$ and expressly withholds the single-step sign. CA-III controls level differences by $C_D L^{-\theta l/8}$ given covariance stationarity. With bounded offsets it gives $|\beta_l^0-c_0|\le C_D L^{-\theta l/8}/(1-L^{-\theta/8})$. Its tuned slope uses additional Cesàro and depth assumptions. None of these constants is a signed bound for the row-1741 kernel. [Outline 3986–4004](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3986-L4004) · [Outline 20682–20779](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20682-L20779) · [II 27042–27095, 27114–27118](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27042-L27118) · [III 36809–36829](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L36809-L36829) · [III 54816–54837](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L54816-L54837).

## FL1. The numerical floor in the Lean release

**CITED.** The release at `3932084a9b82` defines a third map. It averages over base choices attached to hot regions. Each bond factor uses a contour mean $\bar W$ and divides by $Z(a x\|\bar W\|)$. Section FL2 below computes a Hessian for the single-path kernel of row 1741. The release reads the running coefficient from a second spatial moment of the log density on increasing tori. This supplies a precise readout to test for FL2. [Release block kernel](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/LumpsOnATorus.lean#L52-L78) · [Second moment](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/RunningCouplingSlope/CoefficientOfATotal.lean#L21-L32) · [Running coordinate](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/WindowOfTheParameters/FlowOfTheTotalDensities.lean#L8-L29) · [Earlier comparison](prior/sa-ym4-lean-flow-vs-ca-opus.md).

| Lines in `ParametersOfARenormalizationStep.lean` | Floor fields and constants | Role in this proof |
|---|---|---|
| 63–70, 88–126 | $\sigma\le[2^{10}L(N(0)+1)]^{-1}$, $\kappa\le1/8$, $\delta_c\le\delta_1/2^6,\ r_t\le\delta_c/2^{14},\ \eta_3\le1,\ n_0\ge4096,\ n_1=L^{1/640}$. $B$ depends on $C_s,\max_{0\le j<4}N(j),r_t,n_1$. $E=4B,\ E_3=E/\eta_3$. The gas rate is $2^{-8}\min(c_E,\kappa\sigma^2,\kappa_1\sigma^2)$, $\kappa_1=\min(\kappa/16,c_E/(4\sigma^2))$. | These are the cold expansion, hot suppression and budgets. The side must be odd, $L\ge2^{40}$ and $L>11\cdot2^{12}J_0,\ J_0\ge625$. Its choice also meets the floors $L_K,L_A,L_{B1},L_{B2},L_C$. The published decay comparison costs $2^{32}j\le L(j-2)$ for $j\ge4$. Row 1467 gives the sharp side $2^{33}$ for that comparison alone. |
| 128–131 | `coupling_le`, `drift_le`, `sqrt_bounds`, `radius_ge`. The first three compare $2/a$, errors $C(1+E_3)+x^C e^{-cR}$, $C(1+E)+1$ and $1+E_3$ against $x,x\lambda/16,\sqrt{x\lambda/4},\sqrt{x}$, respectively. The fourth requires $\lfloor R/2^{11}\rfloor\ge\max(16,C)$, $R=\lceil x^{1/100}\rceil$. | Coercivity and small expansion errors are structural. The exponent $1/100$, the divisor $2^{11}$ and the common $C$ in distinct bounds are chosen margins. Here $\lambda$ belongs to the cold chain. |
| 132–140 | `cold_tail`, `rate_tail`, `square_tail`, `root_tail` spend exponential decay across the box radius against $\sigma,r_t,x^2,x^{-1/2}$. `weight_tail` spends $E/32$ at every integer $n\le C$. `range_ge` imposes $R\ge C$. `stretched_tail` compares $Cx^C e^{-cR}$ to $e^{-x^{1/200}}$ and spends that tail against $1/C$. | Decay must pay for the omitted terms. Absolute sums, polynomial weight 16000, split rates and tying the range to $x$ set the numerical price. |
| 141–154 | `log_powers` bounds $CR^8\log x,CR^{12}\log x$ by $x^{1/10},x^{1/6}$ and the latter by the gas rate times $x$. `stable_nearby` needs $x\ge200B$, ratio $1.01$, and range change at most one inside $2B$. `error_sum` budgets $\min(1,E/64)$. `gas_powers` uses $x^{1/90}$, the gas rate, degree 16000 and decay in $n$. `chain_tail` sums three tails with prefactors $4,3,2xN(0)$ at $64m\ge R-1$, against $e^{-r_tm/2^{12}}$. | Large-field suppression must beat counting. The powers, union estimates and rate splits are artefacts of this proof. Lowering any one bound leaves the other fifteen in force. |

The primary definitions give the exact inequalities, including every prefactor. [Floor fields](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean#L63-L154) · [Range and weight](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean#L10-L14) · [Weight constants](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/NumbersOfTheStep.lean#L17-L30).

The side selection and the two gradient bounds have separate hypotheses. [Side](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/ParametersCanBeChosenProof.lean#L204-L226) · [Rate conversion and additional floor](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/GradientsOfTwoSettingsProof.lean#L527-L593) · [Additional gradient floor](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/GradientsOfTwoSettingsProof.lean#L773-L777).

The floor proof intersects the sixteen eventual bounds. [Sixteen eventual bounds](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/FloorsOfTheParametersProof.lean#L580-L594) · [Return](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/ExpansionReturnsAtDrawnParametersProof.lean#L25-L41).

The separate cold, hull, regularity and price thresholds enter in the maximum

$$
Y_{\rm ret}=\max(y_C,y_D,y_R,y_P,y_F,T.{\rm floorMin}),\qquad
T.{\rm floorMin}=\max(T.y_C,2^{1600}).
$$

Here $y_F$ enforces all sixteen fields with $C=2^{40}L+4n_0+2^{17},\ c=1$. The cell assembly takes $\max(y_D^{\rm cell},y_G^{\rm cell},y_F,T.{\rm floorMin},1)$. The first two entries come from its density and hot-case estimates. The calibrated ceiling requires the reference inverse coupling to exceed or equal

$$
\max\!\left(y_1,y_2,X,y,2^{18},4B,(2^{13}L)^{1900},|2E_{\rm cal}|^{100}\right).
$$

The constant $E_{\rm cal}$ comes from lines 204–218 of the calibration proof. Row 1467 also traces the final choice $g_{\max}=1/\sqrt{\max(1,y,y_1,\dots,y_7)}$ in the total-density system. The maxima retain unevaluated thresholds. The published choices admit the lower bounds below. [Cell](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/CellOfTheFlow/TheDrawsStandOnGroundsProof.lean#L116-L131) · [Calibration](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/TotalDensitiesGiveASystem/TheTieOfThePairsToTheMeasureProof.lean#L218-L223). [Row 1467, §6](lean-step-side-read-check-astra62.md).

**PROVED. A stronger necessary floor without an unknown prefactor.** Rows 1464 and 1467 obtained $x>(2^{11}C-1)^{100}$ from the radius. This gives $x>2^{2800}$ even after dropping the side term and $x>2^{9100}$ at the allowed sides. Row 1470 observed that both the weight tail and the square-root test matter. Eliminate $E$ between them. Since $C$ is an integer, use $n=C$ in the weight test. The exponential in $w(C)$ is at least one since $r_t>0$. With $E>0$ and $0<\eta_3\le1$, the square-root test gives $E\le E_3\le\sqrt x-1$. Thus

$$
32C\,w(C)\le E\sqrt x <x,\qquad
w(C)\ge(C/L^{1/640})^{16000}.
$$

Now $C>2^{40}L$ and $16000/640=25$. Therefore

$$
\boxed{x>2^{640\,045}L^{15\,976}\ \ge\ 2^{1\,279\,085}.}
$$

The last exponent is $640\,045+40\cdot15\,976$. This holds for every $x$ subject to this instance of `FloorConditions`, including the chosen inclusive floor $y_F$. It needs no lower bound on $C_s$ or $N(0)$ beyond admissibility. At matched bare Wilson normalization it gives $y=x/4>2^{1\,279\,083}$ in row 1751's units. The bound prices the polynomial weight and its activity budget. Estimating the nonlinear error of the single-path kernel requires a different calculation. [Floor fields 65–70, 107–108, 130, 137](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean#L65-L137) · [Row 1470, clauses 3 and 9](gap-k2-floor-sizing-opus.md) · [Release Wilson action](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/FieldsOnATorus.lean#L83-L90) · [Release Wilson weight](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/WilsonWeightHasAnExpansion.lean#L7-L12).

## FL2. One straight-path step at the Wilson input

**CITED.** Use the unnormalized log density $\Phi$. Row 1751 proves equality of the fine and coarse partition functions for each of the eight centre twists at every compatible time length. With its neutral transfer hypothesis, their average $Z_0(t)$ and the limit $\lambda_0=\lim_t Z_0(t)^{1/t}$ give the same $X(t)=\log Z_0(t)-t\log\lambda_0$ after time rescaling. Keep all field-independent constants in those masses. That identity supplies no running coordinate. For this test I use the transverse flat-field Hessian, as in the release. Take a dyadic step and set $a=\alpha y$, with fixed $\alpha>0$, for the one-step calculation. Write $\beta=4y$ and $s=4a=\alpha\beta$. Given the fine field, the density of a coarse link is proportional to $\exp(s\operatorname{Re}(V_c^* W_c))$. Here $W_c$ is the ordered product of the two links on its straight fine path. The derivative formula below also applies to general $a>0$. I test periodic fields first. Admission would have to include them. Rows 1468–1469 give the Gaussian comparison for the contour average. The fixed-torus saddle in row 1479 survives its check in row 1483. [Row 1751, §§3–5](gap-cont-ct4-fable.md) · [Row 1741, §5](gap-largen-lv4-fable.md) · [Rows 1468–1469](gap-k2-tool-design-check-astra62.md) · [Contour-mean pole test](gap-mech-k2-solve-astra62.md) · [Finite-volume expansion for that mean](gap-k2-signed-readout-fable.md).

**PROVED. Exact Hessian on a finite torus.** Fix one unit imaginary quaternion $T$. Set $u_c=\operatorname{Re}W_c$, $\xi_c=\langle T,\operatorname{Im}W_c\rangle$. Brackets denote the fine measure with density proportional to $\exp(\Phi(U)+s\sum_c u_c)$ at $V=1$. Let $H$ be the Hessian of the *negative* coarse log density on $V_c=\exp(t_cT)$. Differentiation under the compact integral gives

$$
 H_{ce}=s\langle u_c\rangle\mathbf{1}_{c=e}-s^2\operatorname{Cov}(\xi_c,\xi_e).
 \tag{1}
$$

Indeed the first two derivatives of $\operatorname{Re}(e^{-tT}W_c)$ at zero are $\xi_c,-u_c$. This fixes the sign and includes the contact term. For parallel links in direction 2 and momentum in direction 1 put

$$
 D(q)=\sum_z H_{(0,2),(z,2)}\cos(qz_1),\quad
 w=4\sin^2(q/2),\quad Y(q)=\frac{D(q)-D(0)}{4w}\quad(q\ne0).
 \tag{2}
$$

The normalization gives $Y(q)=y$ for the bare Wilson action at every such momentum. Subtraction removes the contact term even on a finite torus. Define $y'$ by $q\to0$ on increasing compatible tori when this limit exists. If the covariances converge with summable second moments, (1) gives

$$
 y'=\frac{s^2}{8}\sum_{z\in\mathbb Z^4}z_1^2
       \operatorname{Cov}_{\Phi,V=1}(\xi_{(0,2)},\xi_{(z,2)}).
 \tag{3}
$$

This last passage uses $0\le1-\cos(qz_1)\le wz_1^2/2$. Equations (1) and (2) require no limit in volume.

**PROVED. The full leading quadratic form in this transverse channel.** Work on a fixed fine torus with twice each coarse period. Take coarse periods of at least three to avoid repeated bonds in a plaquette. For $\Phi=\beta\sum_p\operatorname{Re}U_p$, the exponent loss divided by $\beta$ is

$$
 \sum_p(1-\operatorname{Re}U_p)+\alpha\sum_c(1-\operatorname{Re}(V_c^*W_c)).
$$

At $V=1$ fix a spanning forest with one coarse site as root of each tree. Gauge transformations that equal 1 at these roots leave every $W_c$ unchanged. Successive Haar changes set the tree links to 1 with unit Jacobian in normalized Haar measure. Zero loss implies flatness and unit transport on every coarse bond. All periods then have unit holonomy. A pure gauge for this field has a common value at the coarse sites, so the forest slice has just one minimum.

Let $dA$ be the linear plaquette curl and $QA_\mu(x)=A_\mu(2x)+A_\mu(2x+e_\mu)$. The fine Hessian on the slice is $d^*d+\alpha Q^*Q>0$. A vector in its kernel is closed with all periods zero. It is a gradient with constant potential on the coarse sites. The vanishing tree components make that potential constant everywhere. On this fixed torus the loss away from a small chart has a positive minimum. Inside the chart it bounds a positive constant times the squared distance. Rescale $A$ by $\beta^{-1/2}$ there. Gaussian domination and the smooth Haar density give convergence of the first two moments of $\sqrt\beta\,\xi_c$ to those of $QA$ in the corresponding Gaussian. Also $\langle u_c\rangle\to1$. Insert these limits in (1). As $\beta\to\infty$, $H/\beta$ tends to the Hessian in $B$ of

$$
 \frac12\min_A\bigl\{\|dA\|_2^2+\alpha\|B-QA\|_2^2\bigr\}.
 \tag{4}
$$

One can minimize on all fine bonds because the objective is invariant under root-fixed gauge gradients. This proof takes the weak limit at fixed volume.

For coarse momentum $p=(q,0,0,0)\ne0$, the fine momenta that project to $p$ are $k=p/2+\pi m,\ m\in\{0,1\}^4$. The direction-2 multiplier of $Q$ is $1+e^{ik_2}$. It vanishes for $m_2=1$. For $m_2=0$ this component is transverse, has no mixing with the other components in (4), and has fine propagator $1/\sum_\mu4\sin^2(k_\mu/2)$. The squared ratio of the unitary Fourier normalizations is $1/16$. Put $t=\sin^2(q/4)$ and $j=m_3+m_4$. The pair $m_1=0,1$ contributes

$$
 \frac1{16}\left(\frac1{j+t}+\frac1{j+1-t}\right)
 =\frac{2j+1}{16j(j+1)+w},\qquad w=16t(1-t).
$$

The multiplicities for $j=0,1,2$ are $1,2,1$. Sum and minimize the scalar quadratic with pinning coefficient $\alpha$. The resulting eigenvalue of $H/\beta$ is

$$
  G(w)=\frac1w+\frac6{32+w}+\frac5{96+w},\qquad
  h_\alpha(w)=\frac{1}{\alpha^{-1}+G(w)}.
 \tag{5}
$$

At zero momentum a constant fine field matches a constant coarse field at zero quadratic cost. In particular $h_\alpha(0)=0$ and

$$
 0\le w-h_\alpha(w)\le(\alpha^{-1}+23/96)w^2,\qquad
 h_\alpha(4)=(\alpha^{-1}+7/15)^{-1}\le15/7 .
 \tag{6}
$$

Here $23/96=6/32+5/96$. The coefficient of $w$ is exactly one for every $\alpha>0$. Thus the quadratic step leaves the limiting slope in (2) equal to $y$. U(1) gives the same one-color transverse form. More generally the zero fine alias contributes $2^{4-d}/w+O(1)$ to $G$ in dimension $d$, from the path multiplier 2 and the squared volume factor $2^{-d}$. Thus the five-dimensional free step doubles the long-wavelength coefficient. Group dependence in four dimensions first enters the nonlinear term.

**PROVED. A restriction on the choice of coarse head.** Suppose the only head is a Wilson plaquette with $y'=y+O(1)$ and the other terms form a connected remainder $R=\sum_X R_X$. Use its rooted norm $\|R\|_\kappa=\sup_e\sum_{X\ni e}e^{\kappa |X|}\|R_X\|_{C^2}$, with the product metric for the Hessian operator norm. For a unit test vector $v$, sum $\|R_X\|_{C^2}\sum_{e\in X}|v_e|^2$ over $X$. This bounds the Hessian on $v$ by $\|R\|_\kappa$. Test the alternating mode $q=\pi$ on an even coarse period. Equations (4)–(6) give

$$
 \liminf_{y\to\infty}\frac{\|R\|_\kappa}{4y}\ \ge\
 4-h_\alpha(4)\ \ge\ 13/7 .
 \tag{7}
$$

For $a=y$ the bound is $73/22$. Thus discarding all but the plaquette costs order $y$ already in the Hessian at one background.

More generally, any fixed list of loops has finite range $r$ in direction 1. Its quadratic form on parallel links has an even Fourier symbol of the form $\sum_{j=0}^r b_j\cos(jq)$, a polynomial in $w$ of degree at most $r$. The same statement holds for its Fourier quadratic form if one averages the translates. The denominator in (5) goes from $+\infty$ to $-\infty$ on $(-32,0)$, so $h_\alpha$ has a pole there. After multiplication by $w(32+w)(96+w)$, equality between $h_\alpha$ and a polynomial of degree $r$ would require a polynomial of degree at most $r+3$ to vanish. Take one torus with more than $r+3$ distinct nonzero sampled values of $w$. The sampled vector of $h_\alpha$ lies outside the polynomial sample space. That space is finite dimensional and closed, also for coefficients that vary with $y$. Its positive distance from that space, together with (4), gives an order-$y$ lower bound on $\|R\|_\kappa$ for this torus and this head range. Row 1751 allows a general $\rho(y)$. A bound of order $y$ on a classical part of the remainder is compatible with this test. Equation (7) puts a number on the loss for its simplest head.

## FL2. The first signed estimate

**ARGUED.** With the choice (2), even a Wilson input at $V=1$ needs a volume-uniform estimate on a *centered* second moment. Put $d_2=11\log(2)/(12\pi^2)$, the continuum one-loop decrement in $y$ units. One sufficient version of the missing estimate is

$$
 \boxed{\left|\lim_{q\to0}\frac{s^2}{4w(q)}
      \sum_z (1-\cos(qz_1))\,\operatorname{Cov}_{\Phi,1}
        (\xi_{(0,2)},\xi_{(z,2)})-y+d_2\right|\le C/y .}
 \tag{8}
$$

The limit uses the growing tori of (2). A proof needs their convergence as well. More generally FL2 needs the quantity before $-y+d_2$ in $[y-\delta_2,y-\delta_1]$, with explicit $0<\delta_1\le\delta_2$ and all admissible inputs. The stronger formula (8) gives $(\delta_1,\delta_2)=(d_2/2,3d_2/2)$ for $y\ge 2C/d_2$, subject to the other admission conditions. A finite-volume Gaussian error $o(y)$ leaves the entire required constant unresolved. Decay of the absolute covariances only controls the sum. One must subtract the tree response and bound the remaining signed contribution uniformly. Even its one-step finite part can depend on the input action and on $\alpha$. A cumulative universal slope leaves room for step-dependent finite parts. [Row 1751, §3.2](gap-cont-ct4-fable.md) · [Fixed-volume and sign distinctions for the contour mean](gap-k2-signed-readout-check-astra62.md).

**PROVED. What remains after the Gaussian subtraction on a fixed torus.** This gives a finite expression whose sign can be tested independently of the proposed interval. Use exponential coordinates on the forest slice and put $\epsilon=\beta^{-1/2}$. Write $S_j(t)$ for the coefficient of $v^j$ in the loss $S(\exp(vt))$ displayed before (4), without its multiplier $\beta$. Let $\mathbb E_G$ denote the centered Gaussian with density proportional to $e^{-S_2(t)}$. For the two successive fine link vectors $u,v$ of a coarse bond $c$, set

$$
 L_c=\langle T,u+v\rangle,\quad M_c=\langle T,u\times v\rangle,\quad
 N_c=-\left\langle T,
       (\|u\|^2/6+\|v\|^2/2)u+(\|v\|^2/6+\|u\|^2/2)v\right\rangle .
$$

A forest link has vector zero. Quaternion multiplication gives
$\xi_c=\epsilon L_c+\epsilon^2 M_c+\epsilon^3 N_c+O_t(\epsilon^4)$.
The Haar volume factor of one free link is proportional to
$(\sin(\epsilon\|t_e\|)/(\epsilon\|t_e\|))^2$. Thus the density relative to the Gaussian has unnormalized expansion $1-\epsilon S_3+\epsilon^2 P+O_t(\epsilon^3)$, where

$$
 P=S_3^2/2-S_4-\tfrac13\sum_{e\ {\rm off\ the\ forest}}\|t_e\|^2 .
$$

Conjugation symmetry gives $\langle\xi_c\rangle=0$ exactly. Divide the expanded integral by its normalization. The odd terms have zero Gaussian integral. With $A_{ce}=\mathbb E_G[L_cL_e]$ this gives

$$
\begin{aligned}
 B_{ce}={}&\mathbb E_G\!\left[M_cM_e+L_cN_e+N_cL_e
                      -(M_cL_e+L_cM_e)S_3\right]
             +\operatorname{Cov}_G(L_cL_e,P),\\
 \beta^2\operatorname{Cov}_{\Phi,1}(\xi_c,\xi_e)
       ={}&\beta A_{ce}+B_{ce}+O_{\Lambda,\alpha}(\beta^{-1}).
\end{aligned}
\tag{8a}
$$

For the error on a fixed torus take $\|t\|\le\beta^{1/20}$, Taylor expand through degree five in $\epsilon$ for the product and density, and integrate the polynomial remainder against a fixed Gaussian bound. On this ball $\epsilon\|t\|^3\to0$. Outside it the quadratic lower bound in the chart gives a Gaussian tail, and off the chart the loss is bounded away from zero. This gives an $O_{\Lambda,\alpha}(\epsilon^6)$ error in the unscaled covariance. The constants include the size of this torus and its least sliced Hessian eigenvalue.

In the notation $0=(0,2)$, $z=(z,2)$, the order-one term of $Y_\Lambda(q)$ is

$$
 J_{\Lambda,\alpha}(q)=\frac{\alpha^2}{4w(q)}
           \sum_z(1-\cos(qz_1))B_{0z}.
$$

Thus $Y_\Lambda(q)=y h_\alpha(w)/w+J_{\Lambda,\alpha}(q)+O_{\Lambda,q,\alpha}(1/y)$ at fixed nonzero $q$. A concrete pair of missing estimates for (8) at the Wilson input is

$$
 \lim_{\Lambda\uparrow\mathbb Z^4,\ q\to0}J_{\Lambda,\alpha}(q)=-d_2,\qquad
 \sup_{\Lambda}\sum_z z_1^2
 \left|\beta^2\operatorname{Cov}_{\Phi,1}(\xi_0,\xi_z)-\beta A_{0z}-B_{0z}\right|
 \le C_*/\beta\quad(\beta\ge4y_a).
 \tag{8b}
$$

The second bound is sufficient. One could instead bound its signed Fourier sum. It contributes at most $\alpha^2 C_*/(32y)$ to (8), by the cosine inequality. Existence of the exact growing-volume readout is still required. The sign and size of the first limit in (8b) are unresolved even for this Wilson input. Exchanging the two limits needs further control.

**GUESSED.** The value $d_2$ and the $C/y$ error in (8) for this particular map come from the design in row 1751. Equation (4) fixes the leading coefficient only. An explicit signed interval could serve in its place. Even that interval alone would leave the uniform fluctuation estimate, the loop coefficient boxes, and the connected $C^2$ bound for the other backgrounds and both time lengths. Normalized link kernels keep $X$ exactly through this uncertainty.

## A necessary test for repeating the step

**PROVED, conditional obstruction.** The requested *one* step has to return an action on which the same assertion applies. This permits a test for any proposed constants. Assume a fixed head of range $r_{\rm head}$, a fixed $\kappa>0$ in the rooted norm above, and deterministic positive stiffnesses $a_j$. The initial fine action can be arbitrary. On a torus compatible with $k$ dyadic steps put

$$
 z_k=\sum_{j=1}^k\frac{2^{\,k-j}}{1+4a_j}.
$$

Given all original links, one final link has the product on its original straight path followed by an independent central rotation. For representation dimension $d$, the rotation has scalar multiplier $\prod_{j=1}^k m_d(4a_j)^{2^{k-j}}$, where $m_d(s)=I_d(s)/I_1(s)$. Indeed two successive child paths use disjoint link noises. Moving their central laws past the deterministic transporters preserves their laws. Induction gives the product and conditional independence across distinct final edges. The normalized GL3 formula and the Bessel ratio bound in row 1145, §1, give $0\le m_d(s)\le e^{-(d-1)/(1+s)}$. Row 1383 treated the corresponding Fisher information of a straight string. Here we need a pointwise mixed Hessian and its weighted spatial moment. [Outline 2197–2231](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2231) · [Row 1145, §1](gap-solve2-astra62.md) · [Row 1383, Lemma THIN](gap-short-step-variance-fable.md) · [Check, point 3](gap-short-step-variance-check-astra62.md).

Let $\tau=e^{-z_k}\le1/16$. Fourier inversion for the density $p$ of a final rotation gives

$$
 \|p-1\|_\infty\le\sum_{n\ge1}(n+1)^2\tau^n\le\frac{4\tau}{1-4\tau}\le\frac13,
 \qquad
 \|\partial_T p\|_\infty\le\sum_{n\ge1}(n+1)^2 n\,\tau^n
 \le\frac{8\tau}{1-8\tau}\le16\tau .
$$

Here $n=d-1$ is the highest weight for a generator with $\exp(\pi T)=-1$. The other weights have magnitude at most $n$. The estimates use $(n+1)^2\le4^n$ and $n\le2^n$. These convergent sums justify differentiation for any unit $T$. Every translated conditional factor thus has $|\partial_T\log p|\le24\tau$. For distinct final links a mixed log derivative of the integrated density is the covariance of the two log derivatives under the conditioned original law. Cauchy–Schwarz bounds its magnitude by $576e^{-2z_k}$ at every coarse background. In particular the bound has no volume factor.

If this final action is in $B(y_k)$, fix an integer $r\ge\max(1,r_{\rm head})$. Use (2) on any nonzero axial momentum. There are at most $(2r+1)^4$ second links within coordinate distance $r$ of the first. Use the preceding Hessian bound on the distinct links there. A coincident link has zero weight in (2). Farther out only remainder supports $X$ contribute. Each such connected support has $|X|>r$, contains at most $|X|$ possible second links and has $|z_1|\le |X|$ in shortest torus coordinates. The rooted norm thus bounds the far sum of $z_1^2|H_{0z}|$ by $\rho(y_k)\sup_{n>r}n^3e^{-\kappa n}$. The inequality $e^{\kappa n/2}\ge(\kappa n/2)^3/6$ gives the explicit finite-volume test

$$
 \boxed{8|Y_k(q)|\ \le\
  576\,r^2(2r+1)^4e^{-2z_k}
   +\frac{48}{\kappa^3}\rho(y_k)e^{-\kappa r/2}.}
 \tag{9}
$$

This argument applies to the periodic member of the claimed class and hence to any proposed uniform step. It also applies to its limiting readout when that limit exists.

Consider an interpretation of W-par with nonempty starting classes at arbitrarily large $y_0$, compatible tori of arbitrarily large size, and a readout $Y\ge c y$ on the outputs for fixed $c>0$. The choice (2) with $y=Y$ has $c=1$. Suppose $\rho$ is bounded on one fixed interval $[u,u+\delta_2]$ with $u\ge y_a>0$. If $a_1=O(y_0)$, such a step cannot have $y-\delta_2\le y'\le y-\delta_1$ at every iteration. Indeed, the first index $k$ with $y_k\le u+\delta_2$ exists by the lower decrement. It has $y_k\ge u$ and $k\ge(y_0-u-\delta_2)/\delta_2$. Thus $z_k\ge2^{k-1}/(1+4a_1)\to\infty$. Fix $r$ so the second term in (9) is smaller than $4cu$. Increase $y_0$ until the first term is smaller than $4cu$. This contradicts $8Y\ge8cu$. The same reasoning works when $\log(1+4a_1)=o(y_0)$.

For a finite band the constants give a bound on its length. Let $\rho_*=\sup_{[u,u+\delta_2]}\rho$ and let $r$ be an integer at least $\max(1,r_{\rm head})$ such that $48\rho_*e^{-\kappa r/2}/\kappa^3\le4cu$. For a reached output with $Y\ge cu$, (9) implies

$$
 2^{k-1}\le(1+4a_1)\max\!\left\{\log16,\,
       \tfrac12\log\!\left(\frac{144r^2(2r+1)^4}{cu}\right)\right\}.
 \tag{10}
$$

For $z_k<\log16$ this follows from its definition. In the other case send $q\to0$ in (9) and move the far term to the left. Thus a claimed long chain has to pay for its length through the stiffness, the localization data or the readout comparison.

For bare Wilson starting actions one can remove the restriction on $a_1$. For $2^k\ge5$ keep all but the end links of each original straight path as the selected integration variables, as in row 1145. The interiors of distinct collinear segments are disjoint. Parallel grid lines are separated by the block side. Two perpendicular selected links are too far from a common coarse corner to share a plaquette. Thus each plaquette contains at most one selected link. Given the exterior, their laws are independent translates of $p_s$ with $s\le6\beta=24y_0$. Each path has $2^k-2$ selected links. Their multipliers give the further exponent $(2^k-2)/(1+24y_0)$, even for a hard product. The final rotations can only reduce Fourier norms. The same absolute Fourier and log derivative bounds therefore give (9) with $z_k$ increased by this exponent. This corollary assumes the class contains those bare Wilson inputs at arbitrarily large $y_0$. [Row 1145, §1, conditional independence on a cubical grid](gap-solve2-astra62.md).

**ARGUED. Scope of (9).** Row 1751 also discusses entry in one *bounded* set supplied by a different flow. For such a fixed band (9) is a necessary numerical inequality. Its contradiction above uses unbounded entry couplings, a locally bounded remainder on the target window and a coordinate that the field Hessian detects. If a proposed $y$ is only a head label, one must prove how closely a physical readout tracks it. $X$ includes additive free energies in different sectors and time lengths. Equality of their masses survives the smoothing in (9). Neither (8) nor (9) computes their neutral purity ratio.

## Ladder update

- **FL1 — CITED, unchecked.** The TeX step is I 4136–4207. Its explicit log-power choices alone force $Y_H\ge e^{236}+c_5+1$. The Lean return uses a different block kernel. **PROVED by hand.** Two of its sixteen fields together force $x>2^{1\,279\,085}$ at every admissible side. These bounds apply to the respective choices of parameters. A numerical sufficient threshold for the straight path remains open.
- **FL2 — open.** Equations (1)–(7) give the leading step for the actual straight path. Equations (8a)–(8b) give the first nonlinear coefficient and the missing signed and uniform bounds at the Wilson input. Equations (9)–(10) exclude an unbounded, iteratable weak band with a Hessian-sized coupling, order-$y$ stiffness and bounded terminal localization data. A bounded band must satisfy (10). I obtained no $\delta_1>0$ and no finite certified $y_a$ for the full class in row 1751.
- **FL3 — open.** There is no FL2 threshold to lower. The exact carry of $X$ remains the input from row 1751.

This is research text at `d59d63c1e`. PROVED denotes a hand proof under the hypotheses next to it. The new arguments have no separate provider check or Lean kernel check. No numerical experiment enters them.

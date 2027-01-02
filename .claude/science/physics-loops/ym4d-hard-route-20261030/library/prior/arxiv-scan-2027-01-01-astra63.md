# Five days of mathematics for Yang–Mills · 28 December 2026 to 1 January 2027

**An imagined brief for Terence Tao** (my choice of expert and my wording, no attribution or endorsement)

> Build a dated ledger of primary sources, then test each promising theorem against the exact inequality it would have to supply. Keyword searches miss transferable ideas, citation counts lag, and a familiar list of failures can hide a better question. Separate what the authors prove from what we would need. Give each serious candidate a worked example and the cheapest test that could rule it out.

**ARGUED · Question to ask first.** Keep the Jaffe–Witten goal. Which estimates pass to a nontrivial continuum theory and exclude *all* positive energies below a fixed physical threshold in its vacuum sector? Test the proposed SU(2) estimate for that job. An upper bound on the entire cutoff measure could cost more than control of the observables that survive the limit. Conversely, one decaying observable can miss a light state.

**CHECKED · Access and scope.** No purchase, account or private input was necessary for the public search. [arXiv's holiday schedule](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/) places the Christmas backlog in the 28 December evening release, dated **29 December** on the [list](https://arxiv.org/list/math/recent). The next three list dates are 30 and 31 December and 1 January. The intake from 14:00 Eastern on 31 December through the next cutoff is scheduled for 4 January at 20:00 Eastern. Those unpublished submissions cannot be certified here. A complete list of undisclosed AI assistance is also unobservable. The platform restriction on cryptanalysis limits that part of the survey. I checked the date of the named repository and excluded research directed at breaking cryptographic protections.

**ARGUED · Start here.** First try bounding the information shared by two slices of the ordinary Wilson measure. For the rectangular propagation theorem at $n\ge3\,500\,000$, a sufficient upper bound is $\tfrac12\log(16/15)$ nats. This still needs an estimate on the full slice at a fixed physical separation. **I did not obtain that bound.** The strongest separate lead is [§30](#tool-30). It removes a loss from conditioning at one blocking step, subject to a restricted coarse geometry for the application.

| Question | Where to start | What to test |
|---|---|---|
| How small a thermal trace would suffice? | [§5](#tool-5) and [§2](#tool-2) | Untwisted purity at least $15/16$, then the separated-word test |
| Can the estimate use the ordinary law? | [§17](#tool-17), [§23](#tool-23) and [§15](#tool-15) | Predict the change in the force under noise and charge it over the whole slice |
| Can we replace the slices by a few records? | [§7](#tool-7), [§8](#tool-8), [§§26–27](#tool-26) | Budget the joint decoding error and count every required record |
| Can we integrate from zero spatial interaction? | [§20](#tool-20) and [§28](#tool-28) | Check the crossing speed on growing sections. A fixed-section shortcut fails |
| Can rare bad boundaries be made affordable? | [§25](#tool-25) | The reflection exponent improves by a factor above 107 on compatible tori. Check the pressure cost |
| Which recent claims depend on numerical certificates? | [§§18–19](#tool-18) and [§29](#tool-29) | Separate the fluids result and the small-box candidates through $\beta=0.95$ from the parts checked here |
| What should the next reader do? | [Ten priorities](#priorities) and [source ledger](#ledger) | Use the first rejection tests and check individual credits against the [evidence](work/ai-evidence.tsv) |

**Reading key.** PROVED means the source gives a proof of the stated result. CITED means I am reporting a claim, definition or previous result. CHECKED covers inspection of primary records and calculations here. ARGUED marks transfer proposals and judgments. I made no new Lean claims or proof runs. The supplied snapshot was labeled 8592dec1d. I could not independently verify its revision or the requested model and effort setting. Arithmetic examples are illustrations. No numerical experiment is a proof input.

## First sources and changes

**CHECKED · OpenAI.** I compared the [old map](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/CONTENTS.md) with the [31 December map](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/CONTENTS.md). There were **57 new papers**. I find 58 additional distinct preprint PDF paths including the reading guide. [History](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/history.md) gives 55 paper links in the new section. The other two are [family 158](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/CONTENTS.md#family-158) on plane coloring, both with 9 December folder dates. The [list of 57](work/openai.tsv) heads the [reading queue](work/ai-papers.tsv). I left their mathematics to the separate reads as requested. The merge at 22:34 UTC was the latest head returned. No later head appeared in this check.

**CHECKED · Other first sources.** See [pinned heads](work/heads.tsv) and [organization searches](work/orgs.json). The [OpenAI news feed](https://openai.com/news/rss.xml), [research index](https://openai.com/research/index/), [Anthropic research](https://www.anthropic.com/research), [Science team](https://www.anthropic.com/research/team/science) and [Alpöge page](https://alpo.ge/) yielded no additional dated paper in this interval. I found 30 OpenAI and 12 Anthropic repositories in the push searches from 28 December. [Formal mathematics](https://github.com/anthropics/formal-math/commit/6bb031d7ecd6f25331359cd20e5d4333f389da9b) still showed 2 December, crypto-notes 22 December. All eleven [Yang–Mills group repositories](https://github.com/yang-mills-group) had earlier heads. The only newer commit in [Sussman's experiment since 3932084a9b82](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/commit/0507d38d206d678d1fb02133271697bf437178c9) was a README change on 24 December. [QFT](https://github.com/ethanwsussman/QFT/commit/d4fb85792c77f6ee6948da85433e9ea25e289ece) showed 25 December.

**CHECKED · A major addition away from the personal pages.** The [1 January repository of Tristan Buckmaster](https://github.com/tristanbuckmaster/navier-stokes/tree/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e) contains an 89-page paper with Levent Alpöge. It follows the 57 OpenAI items in the queue. **CITED.** The authors claim finite-time blow-up for unforced three-dimensional Navier–Stokes on both Euclidean space and the torus. Their [§§1.5–1.6 and Appendix D](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=11) describe Claude throughout, Gemini on part of the audit, a conditional formal result, and a separate interval computation. The formalization contains no instance of the numerical certificate. I did not verify that computation, the audit or the formalization. Sections 18–19 extract two independent mathematical steps.

**CHECKED · Versions and associated work.** The [December manuscript commit](https://github.com/tristanbuckmaster/navier-stokes/commit/04d6f97e4a3092e2ab0f210a319eb97b551068ee) preceded the January acknowledgment change. The 20 November Lean history predates both. I counted one paper and the separate [31 December numerical audit](https://github.com/tristanbuckmaster/navier-stokes-certificate-audit/tree/4fa14c1f263d4cc78788d9670fef7dda10a5b2da). **CITED.** The [1 January Julia report](https://github.com/tristanbuckmaster/navier-stokes-certificate-julia/tree/9cfb4144e7bbb4e1855c5f96993c99d1e3c0d31a) lists 626 of 866 conditions complete and says the implementation was still unpublished there. It is a status report.

**CHECKED · Further author searches.** Next come the [cubic-surfaces paper](https://github.com/elliotglazer/astra-6-3-math/tree/0b14f7cbf6266145f800932de93160943de5de23) and three [Peano arithmetic papers](https://github.com/elliotglazer/peano-proofs/tree/49894349d5207cbbe26187c5105ae520113cba0d/releases/v1.50.0). The latter project's [README](https://github.com/elliotglazer/peano-proofs/blob/49894349d5207cbbe26187c5105ae520113cba0d/README.md) identifies a model author team. I found no comparably explicit attribution for the two [coin-flip manuscripts](https://github.com/elliotglazer/coin-flips/tree/0d37fb0d28f9173a7ef0271d851462b01563cf40). Their presence under the same account is insufficient. These are project attributions, without any inference of institutional affiliation.

**CITED · Separate verification records.** [Sutherland's new verification page](https://math.mit.edu/~drew/arithmetic-tensor-curve/) reports 88 successful checks on eleven challenge statements as of 1 January 16:55 UTC. His [separate GLₙ page](https://math.mit.edu/~drew/gln/) reports six passes and two checks without a verdict. The records concern different checks. Neither establishes by itself that a formal definition captures the motivating informal problem.

## Which estimate deserves the effort?

**CITED.** [Jaffe and Witten, §§3–4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) specify a finite positive lower edge to the excited spectrum. Their account of existence also asks for local fields corresponding to invariant curvature polynomials, with the expected short-distance behavior. **ARGUED.** State the scale-setting observable, field mixing and short-distance matching conditions in any proposed construction. A pure phase, a positive transfer operator or a sequence of finite gaps alone leaves these conditions open. SU(2) earns its place here because the lane has a specified way to consume a fixed-volume estimate. The other groups remain separate obligations.

**CITED · Precise finite-volume target.** Use the untwisted periodic Wilson law with Haar probability per link, $u_p=\operatorname{ReTr}(U_p)/2$ and action $\beta\sum_p(1-u_p)$. Fix the Sussman–Alpöge data $L,M,\delta,0<g_0<\delta$. Seek a single integer $r\ge1$ and infinitely many cutoffs $k$ such that, with $D=rL^k$ and $\beta_k=\mathrm{betaAt}(L,M,k,g_0)$,
$$
h_D=2\log Z_{\beta_k}(D\times(2D)^3)-\log Z_{\beta_k}((2D)^4)
=-\log\operatorname{Tr}\rho_D^2\le 1/100,\qquad
\rho_D=T^D/\operatorname{Tr} T^D.
$$
Here $T$ is the physical transfer operator on the spatial cube of side $2D$, including multiplicities. The lane relates this to $\Phi_2(D)=16\log Z(D^4)-\log Z((2D)^4)$ up to a doubling of the physical side. The two-number test uses the *same* $u\ge3$, $16u\le D$, neutral excited trace at most $1/2$ and averaged twist ratio at least $3/4$. The October one-phase and November covariance criteria have distinct hypotheses. Sources in the supplied lane are `committee-Y/BRIEF-2483.txt` lines 16–37, `library/cmtey-crux-fable-check.md` §§8.2–8.3 and `library/cmtey-crux-neon-check.md` §10.

**CITED · Cost of a false positive.** The yardstick in `FINISH.md` lines 73–75 records rooted Kotecký–Preiss through $|\beta|=0.816009490$ for even periods at least 26 with arbitrary plaquette signs. The weak threshold $y_F>2^{2800}$ is existential. In Fable §4, differentiating $h_D$ multiplies the difference of mean plaquettes by $96D^4$. Estimating each separately spends four powers of the side. In Neon §3 the pure-electric shortcut fails after the last conjugation average and the multiplicity of squares are restored. See the respective checks, Fable §§2,8 and Neon §§2,10. Mean contraction of one update, a bound at a special exterior and positive pointwise curvature have also failed to supply a usable uniform estimate.

**CHECKED · Why keep a second target.** At the level of a reconstructed theory, a dense spanning family of centered states $f$ with $\langle f,e^{-tH}f\rangle\le C_f e^{-mt}$ along unbounded times for a common $m>0$ excludes every spectral interval $(0,s]$, $s<m$. Its projection on each $f$ has squared norm at most $C_f e^{-(m-s)t}$. One nonzero excited state is needed as well. By comparison, $N$ orthogonal states of energy $m$ contribute $N e^{-mt}$ to a thermal trace. The distinction, also noted in the 27 December scan, matters whenever a new paper controls a norm but loses a factor for every state. A bound on a single channel needs a separate argument showing it detects the bottom.

<a id="tool-1"></a>

## 1 · Separate levels within a character

[Kévin Rémondière, 1 January, Lemma 2](https://zenodo.org/records/25865778/files/neutral-gap.pdf#page=3) · [Tool](tools/sector-phase.md)

**PROVED.** A neutral gap permits a slow charged state. It severely constrains a *second* slow state of that same charge. Conjugate a positive transfer at one physical time by the vacuum wavefunction to get a reversible Markov kernel $P$ with nonnegative spectrum. Let the norm off constants in the invariant sector be at most $a=e^{-\mu}<1$. For orthonormal eigenfunctions $f,g$ in the same character, with eigenvalues $\lambda,\gamma$, the implication along varying spaces with that common $a$ is
$$
\lambda\to1\quad\Longrightarrow\quad\limsup\gamma\le a.
$$

**PROVED · The useful trick.** The modulus $|f|$ is invariant. Thus $\lambda\le a+(1-a)(E|f|)^2$ and $\sigma=f/|f|$ (zero at zeros) is close to $f$ in $L^2$. The product $\bar\sigma g$ is neutral with small mean. The apparent obstacle is a small phase change multiplied by a possibly huge $|g|^2$. If $\gamma\ge b>a$, use positivity **before** trying to control that product,
$$
 b^n|g|\le P^n|g|=E|g|+R_n,\qquad\|R_n\|_2\le a^n.
$$
For $\Delta=|1-\overline{\sigma(X_0)}\sigma(X_1)|$ on a stationary edge, the error $E[\Delta|g(X_0)|^2]$ is at most $2b^{-2n}E\Delta+4(a/b)^{2n}$. First take $\lambda\to1$ at fixed $n$, then $n\to\infty$. This retains the exponent $\mu$.

**CHECKED · Control.** On two independent fair signs let the two transition eigenvalues off constants be $e^{-1/L}$ and $e^{-2\mu}$. Flip the first sign as the symmetry. The charged energies are $1/L$ and $1/L+2\mu$, while the first excited invariant energy is $2\mu$. A uniform positive lower bound on the lowest charged level would discard this example. Two charged energies tending to zero in a single character would falsify the invariant-gap premise.

<a id="tool-2"></a>

## 2 · Subtract times before selecting a phase

[Same paper, §§3–4, (6)](https://zenodo.org/records/25865778/files/neutral-gap.pdf#page=4) · [Tool](tools/thermal-difference.md)

**PROVED · Finite transfer statement.** Use $D$ here for the reciprocal mesh and $M=LD$ for the large period in lattice units. Normalize the top eigenvalue of $T$ to one. Let $H(h)$ be its neutral trace at $h$ steps, $Z(M)$ the full normalized trace. Assume a neutral gap $\mu$ in physical units, $H(h)\le C$ and $(M-h)/D\ge b_L\to\infty$, with $h\ge2$. Averaging the eight positive twisted partition functions gives $Z(h)\le8H(h)$. Hence outer indices of energy at least $\epsilon$ carry weight $\xi\le8Ce^{-\epsilon b_L}$ at time $M$.

Take an insertion $X$ on a strip of width $w$ avoiding all electric cuts. It preserves character. Put $s=tD$ for a fixed integer $t\ge0$, $Y_u=X^*T^u X$, and take $M>4w+2(s+D)$. Define
$$
 C_u=\operatorname{Tr}(T^{M-2w-u}Y_u)/Z(M),\qquad
 K_u=\operatorname{Tr}(T^{M-4w-2u}Y_u^2)/Z(M).
$$
For any $0<m<\mu$, take $\epsilon$ small enough by §1. Then
$$
 -\sqrt{\xi K_{s+D}}\le C_s-C_{s+D}\le e^{-mt}C_0+\sqrt{\xi K_s}.
$$
For low outer index $i$ the inner sum contains $(r_j/r_i)^u|X_{ji}|^2$, with $r_i$ a transfer eigenvalue. Each $i=j$ cancels at its own value. The other terms decay by §1. On the exceptional set, splitting off $r_i^{M/2}$ and using $|(Y_u)_{ii}|^2\le(Y_u^2)_{ii}$ gives the square-root errors. The reflected four insertions can lie on disjoint supports. This avoids a coincident product of renormalized fields.

**CITED · What this would buy.** On the October defining-representation family take the specified coupling in each row, at arbitrarily fine successful meshes per late retained physical period. For existence, successful cofinal periods must be chosen before refinement. Pass first to the row limit at fixed word and $t$, then to growing periods, then $m\uparrow\mu$. The paper invokes ordered convergence, off-diagonal continuity, a full-support phase measure, selection, a spectral intertwining isometry and a nonzero stress-trace excitation. I have not replayed those interfaces. The paper credits Fedotkin and Rubtsov for the phase argument and Ge for related slab comparisons.

**CHECKED.** In each phase, differences have the form $\int z^t(1-z)\,d\eta(z)$ with $0\le z\le1$. They are log-convex. One ratio strictly above $e^{-\mu}$ with positive denominator persists on an open set by continuity. The ratio can only grow with $t$, contradicting the averaged decay if the measure has full support. The factor $1-z$ loses only the zero-energy mass. Simplicity at zero must come from selection. A winding word crossing a cut, or a fourth moment outside the separated test class, breaks the argument immediately.

**CHECKED · Relation to the record.** In `library/cmtej-checkneutralprop-astra62.md` lines 28–37 and 66–87 the October seed takes one $r$, $n=r/a_{\rm lat}\in4\mathbb N$, $n\ge2^{70}$ and the neutral excited trace at $\lfloor n/512\rfloor$ on $n^3$ at most $1/2$. Its propagation already supplies a neutral gap and a small neutral trace at time at most half the target period. This meets the thermal margin in the finite argument. The prior conclusion concerned one phase of weight at least $1/8$. The interesting additional claim here concerns the *selected* realization. Checking that claim against the exact extraction and phase interfaces deserves a separate audit. No estimate producing the seed has been obtained.

<a id="tool-3"></a>

## 3 · Try four twists before summing sixty-four

[Same paper, §6](https://zenodo.org/records/25865778/files/neutral-gap.pdf#page=7) · [Tool](tools/paired-twists.md) · [Earlier ordinary-box criterion](https://doi.org/10.5281/zenodo.25790855)

**PROVED.** Write $Z_{01,23}$ for the torus with both indicated center twists. Consider
$$
 J=(Z_0+Z_{01}+Z_{23}-Z_{01,23})/2 .
$$
In any time direction one of the two bits is electric and one magnetic. Summing the electric bit $e$ against $(-1)^{eq}$ gives $\tfrac12\sum_e(-1)^{e(m+q)}=\mathbf1_{q=m}$. The other two pairs retain all ordinary charges but no magnetic twist. Thus this signed expression counts states with unit multiplicities and contains the vacuum. The other choices per pair are $m=0$ and $q=0$. The classification as products uses integrality on the nine axes in one frame, nonnegativity in all frames and vacuum coefficient one in every frame. The integrality assumption matters. The earlier Pfaffian completion in row 2297 uses $q=m$ on all three pairs.

**CHECKED.** Erasing incident twists gives $Z_{01,23}\le\min(Z_{01},Z_{23})\le Z_0$. The ratio of the signed sum to the sum with all positive signs is at least $1/2$. This protects against a vanishing mean sign. It does not estimate a change of duration.

**CITED · Proposed use.** For an October witness try one $b\in\mathbb N_{>0}$ and a multiple $r$ of four lattice spacings with $r\le2bD$ in the notation of §2. The input is
$$
 J(3r/2,2r,2r,2r)^4/J(2r,2r,2r,2r)^3\le 1.01402 .
$$
Keep the same choice and coupling throughout the comparison. The paper reports propagation to a rate $1/(10b)$ with the quantifiers of §2. I cite the numerical amplification table without treating it as a checked certificate.

**ARGUED · Kill test.** At the long cube, in vacuum units, any selected nonvacuum contribution exceeding $0.01402$ already rules out this input. The normalized short trace dominates the long one. Check the extra magnetic sector before estimating the whole signed combination. A success only on a thin or modified torus would leave the original task open.

<a id="tool-4"></a>

## 4 · Test two independently drawn slices

[Yu Tong, §2, Lemma 4 and (2.4)](https://hexagonmath.org/2612.12554v1) · [Tool and proof](tools/balanced-slices.md)

**CITED.** Tong uses a sign-balanced vector in the span of two high eigenmodes. **CHECKED · Adaptation allowing exceptional pairs.** Take $A=T^u/\|T^u\|_{\rm HS}$ for a positive integer $u$ on a fixed spatial box. The Wilson transfer is positive both spectrally and as a kernel. The square of the *entries* of $A$ gives the probability $J(dx,dy)$ of the opposite slices of a periodic $2u$-torus. Write $\mu$ for either marginal. For $0<c\le1$ set
$$
 R=\frac{dJ}{d(\mu\otimes\mu)},\quad
 \delta=(\mu\otimes\mu)\{R<c\},\quad a=(1-\delta)\sqrt c,\quad g=a\sqrt c/4.
$$
If $a>0$ and $\sqrt{\delta}\le a^2/8$, then for $q/u\ge2$,
$$
 E(q)=\sum_{j>0}(\lambda_j(T)/\lambda_0(T))^q
 \le (a^{-2}-1)(1-g)^{q/u-2}.
$$
Changing the reference measure to $\mu$ turns the kernel into $\sqrt R$ with every row of norm one. The constant function tests the top eigenvalue from below by $a$. If the next eigenvalue is within a factor $3/4$ of the top, there is a unit vector $f$ in the two-dimensional subspace with equal positive and negative squared masses. The row norm forces both signs to have appreciable first moments. Replacing $f$ by $|f|$ gains four cross terms. The bad pairs can absorb at most $\sqrt\delta/2$ of the product of those moments. This proves the separation $g$. Two powers pay for every multiplicity through the Hilbert–Schmidt norm.

**CHECKED · Two uses.** In the October test put $q=\lfloor n/512\rfloor$ and use $P_0T^u$ throughout, with $P_0$ the average over electric flips. Its top eigenvalue survives by positivity and averaging. The squared kernel integrates to the neutral trace at $2u$ before normalization. Expanding both averages gives the eight twisted laws weighted by their partition functions, with independent relabeling of the cut at an endpoint. On flip-invariant tests the relabeling disappears. Ordinary periodic data alone would give the full spectrum. In the full test put $q=D$ on $(2D)^3$. Then $h_D\le2\log(1+E(D))$. For orientation, $c=1/3$, $\delta=0$ and $q/u\ge20$ give $E(q)\le2(11/12)^{18}<1/2$. The same bound at $q/u\ge72$ suffices for $h_D\le0.01$.

**ARGUED · First experiment on paper.** Start with a flip-invariant event $B$ on one coarse slice and a second event $C$. Always
$$
 \delta\ \ge\ \mu(B)\mu(C)-J(B,C)/c.
$$
Use opposite tails of a spatially averaged local action, then two distinct flux labels where allowed. A fair bit copied without noise gives $\delta=1/2$, even though **no** joint draw sees a bad pair. That is why the test distribution matters. Compared with the affinity route of the 27 December scan, this permits a fixed likelihood floor well below one. It asks for it at a much shorter aspect. Passing any finite list of such rectangle tests supplies only necessary conditions. The missing theorem is a cutoff-uniform bound on the lower tail of the *full* likelihood. A coarse marginal can completely hide a copied bit.

<a id="tool-5"></a>

## 5 · Recover the entropy lost when a side grows

[Grigory I. Rubtsov, Theorem 1, §§2–7](https://github.com/rgbeast/pc141-purity/blob/822c8f8000a00cc6bdd1eb2629b5e7045dd0e9fe/paper.pdf) · [Submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/17859) · [Tool](tools/transverse-entropy.md)

**PROVED · Finite theorem.** At fixed $\beta\ge0$ in isotropic four-dimensional periodic SU(2) Wilson theory, take integer $n\ge3\,500\,000$. With exactly the ordinary purity $P_n=e^{-h_n}$ of the target, on **every** spatial rectangle with all integer sides at least $2n$, including odd sides,
$$
 -\log(\lambda_1/\lambda_0)\ge\gamma/n,\qquad E(v)\le e^{-\gamma v/n}\quad (v\ge\max L_i).
$$
The pairs $(P_n\text{ lower bound},\gamma)$ include $(15/16,1/200)$, $(47/50,1/8)$ and $(19/20,1/2)$. **CITED.** The author reports Lean verification for abstract spectra and a separate constants check. I did not replay them. Section 8 records a weaker purity requirement on *cubes* in earlier work, and better minimum sizes in some earlier rectangle tests.

**CHECKED · How to get the cancellation.** Write $U(t)=\log Z(t)$ with spatial arguments suppressed. Use $h=4m,s=7m,a=h/s,k=1+1/m$ and $W=U(h)-aU(s)$. The change of one transverse side from $s$ to $ks$ is a time extension in the exchanged frame. Let $J_t=U_{\perp,t}(s)-U_{\perp,t}(ks)/k$ be its cost with original time fixed at $t$. Let $U_0,U_1$ be the original readings before and after that side grows. By symmetry $J_s=U_0(s)-U_0(ks)/k$. Hence **exactly**
$$
 U_1(kh)-aU_1(ks)
 =k[U_0(kh)-aU_0(ks)]+ak[U_1(s)-U_1(ks)/k]-kJ_{kh}.
$$
The starting long cost has disappeared. The last term is favorable. With $H$ the entropy of normalized spectral weights, a cost lies between $(1-1/k)H(ks)$ and $(1-1/k)H(s)$ on its own spectrum. The proof first bounds the cooled ratio by the two-level extremizer, then recovers part of this favorable term when three sides growing together would cost too much.

**PROVED · Where the credit comes from.** In the difficult band a putative failure forces an intermediate excited trace above $0.019$ at $kh$. On the **same transverse spectrum** an earlier cube gives $\widehat E(t_0)\le0.08$ at $t_0=4\lfloor kh/7\rfloor$. Axis exchange gives $\widehat E(t)>0.015$ at $t=\lfloor4kh/5\rfloor$. Convexity of $\log\widehat E$ extrapolates a *lower* bound beyond the two times,
$$
 \widehat E(ks)\ge \widehat E(t)
 \left(\widehat E(t)/\widehat E(t_0)\right)^{(ks-t)/(t-t_0)}.
$$
This pays a strictly positive entropy credit without another measurement. Once a side stops growing the two remaining costs are affordable. The table in §7 of the paper gives the successive exponents.

**CITED · Scope.** Rubtsov §9 applies this conditionally to the selected scalar stress trace. The proof bounds a fourth Schatten norm by reflecting two pairs into separated, fixed windows. His stated continuum conclusion concerns that sector. It would take more to exclude light states orthogonal to it.

**CHECKED · Combining §§2 and 5 on full cubes.** The displayed tail starts at the longest side. This is already early enough for the time-difference argument on a cube. Let $d$ be sites per unit, $M=Ld$ the period, and $3\,500\,000\le n\le\tau d$ at the **same** coupling. For $L\ge2\tau$, §5 gives $r_j\le e^{-\gamma/(\tau d)}$ for all $j>0$ and $E(M)\le e^{-\gamma L/\tau}$. In §2 keep just the ground outer index. Now $\xi=E(M)/(1+E(M))$. All inner states other than the ground state decay, so there is no character constraint on $X$. With $s=td$,
$$
 -e^{-\gamma L/(2\tau)}\sqrt{K_{s+d}}\le C_s-C_{s+d}
 \le e^{-\gamma t/\tau}C_0+e^{-\gamma L/(2\tau)}\sqrt{K_s}.
$$
This uses the full trace at the actual period and requires no margin before it. The distinction between a **small full excited trace** here and a **bounded neutral trace** in §2 matters. On each late retained period take arbitrarily fine successful meshes, preserving the stated row limit, and then let the periods grow. Finite ordered limits of these separated moments suffice at each fixed $t$. Under the additional phase and spanning hypotheses of §2 for all the words this yields their common threshold $\gamma/\tau$. The finite argument does not identify the October lifts with the November ones.

**ARGUED · Decision.** Use $h_D\le\log(16/15)$ as a second target alongside $1/100$. For example a bound of $0.06$ passes the former. The premise still needs one bounded physical $n$-scale across arbitrarily fine cutoffs. Choosing $n$ by waiting until each individual lattice has cooled can send that physical scale to infinity.

<a id="tool-6"></a>

## 6 · Peel independent noise off every link at once

[Rubtsov, 1 January, Theorems 1 and 4, Corollary 5](https://github.com/rgbeast/pc141-noise/blob/c70930dc6b2b911cca5d0470fdf091afb5f2459f/paper.pdf) · [Tool](tools/resolvent-noise.md)

**PROVED.** This one acts on the **actual measure** for every $\beta\ge0$, including arbitrary frozen links on a periodic four-dimensional box of sides at least four. Take the nonpositive round Laplacian on each free SU(2) link, $N\ge\max(4,\lceil\beta/2\rceil)$ an integer, $t=\epsilon/(2N)^2$ and $0<\epsilon\le1/800$. For Wilson density $p$ the apparent backward smoothing
$$
 p_*=\prod_e(1-t\Delta_e)^N p
$$
is positive with mass one. The same holds with individually smaller powers. Every allowed increment has pointwise ratio within $300\epsilon$ of one. From $p_*$ run independent heat processes at independent gamma times of shape $N$ and scale $t$. The resulting density is exactly $p$. At minimal $N$ the mean time is asymptotic to $\epsilon/(2\beta)$.

**PROVED · Why this expansion survives large coupling.** Expand positions corresponding to the inverse factors, with two derivative slots apiece. In the product rule on an exponential, slots in one block differentiate the *same face*. Connect positions sharing a block. Pay $6t(2N)^2=6\epsilon$ per position including a counting weight. Opening one more slot costs at most ten in the rooted enumeration. The two-slot root costs $600\epsilon$. Deleting the component through one position and restoring the others halves this bound for the ratio. The small parameter comes from the inverse time. Multiplying all the resulting lower ratios would still lose volume.

**CHECKED · What to do with it.** Put $Qf=E[f(X)\mid Z_*]$ for the smoothed field $X$ and precursor $Z_*$. The posterior on any set uses the inverse factors on that set alone, since integrating over the other precursor links cancels their inverses. Nonincident faces cancel. Thus $K=Q^*Q$ is a reversible positive contraction expanding supports by one plaquette step. Given $Z_*$, disjoint sets have independent noise. For support distance $\ell$ this yields $\langle g,K^j f\rangle=\langle g,f\rangle$ for $0\le j\le\ell$. The polynomial
$$
 q(x)=T_\ell(2x/(1-\eta)-1)/T_\ell((1+\eta)/(1-\eta))
$$
in Chebyshev notation equals one at one. On $[0,1-\eta]$ its modulus is at most $2e^{-2\ell\sqrt\eta}$. A physical distance of order $d$ lattice steps can therefore use an auxiliary gap of order $d^{-2}$. For a centered word $f$ the unpaid term is $\|1_{[0,\eta)}(I-K)f\|\,\|g\|$. A large projection in that band kills this filter argument. An auxiliary slow mode need not be a physical excitation.

<a id="tool-7"></a>

## 7 · Decode separated regions from sparse observations

[Rubtsov, 1 January, Theorem 1, Corollaries 2, 4 and 5](https://github.com/rgbeast/pc141-grid/blob/3e0409704717fda188f77dafdf4e04d67f883786/paper.pdf) · [Tool](tools/sparse-screening.md)

**PROVED.** On an even $J^4$ Wilson torus take $A\sqrt{\log\beta/\beta}\le\lambda\le h^{-4}$ with positive integer $h$, $R=\lceil K\lambda^{-1/2}\log\beta\rceil$, $J\ge100R$. Take $K$, then $A$, then $\beta$ sufficiently large. Divide each axis into intervals of lengths $h$ to $2h$. On each straight coarse edge form its ordered link product $u$. With $s=\beta\lambda h^3$, choose a maximal $s^{-1/2}$-separated net in the unit three-sphere. Independently given the field, output one letter $a$ per edge with probability proportional to $\exp(sa\cdot u)$. Exact products also work. At smallest $\lambda$ and $h=\lfloor\lambda^{-1/4}\rfloor$, there are $O(h^{-4})$ letters per link and $O(\log s)$ bits per letter.

For sets $E_i$ separated by at least $4\ell$ in periodic maximum distance of link tails, $\ell\ge12R$, keep letters with last link within $\ell$ of each set. Preserve the **joint** law of these local records. Given them draw each $E_i$ independently using its own true conditional law from its local record. Total variation error on the joint restriction is at most
$$
 C\sum_i|E_i|\,e^{-c\ell\sqrt\lambda}.
$$
On $\beta\asymp\log d$ families with polynomial-sized sets, taking $\ell=C_M\lambda^{-1/2}\log d$ rounded up makes this smaller than any chosen $d^{-M}$ eventually, while $\ell=o(d)$.

**PROVED · Mechanism.** Gauge-fix trees inside the cells so that the products become single crossing links. The linear estimate charges $\|u_{\rm lin}\|^2$ to $Ch^4$ times the squared curls plus $Ch^3$ times the squared anchor values. Local charts with these anchors now have a positive Hessian estimate. Expose good regions around a possible disagreement. Failure to couple a distant region requires a chain of well-separated bad tests or failed comparison coins. Charge these tests to **completed** samples. This avoids assuming that they are rare after conditioning on an adversarial exploration. The paper separately predicts low modes of §6 with squared relative error $O_\epsilon(L/(\lambda d^2))$ on $d^2(I-K)\le L$ for gauge-invariant tests. That version needs exceptional continuous pins.

**ARGUED · Fast failure.** A single common fair sign stored in all the records would permit exact independent conditional reconstruction of deterministic copies at arbitrarily long range. The unresolved law of the letters is precisely where this obstruction could live. For the selected-phase route compare record pairings at $t$ and $t+1$ as in the paper's (18), keeping the square of the observable normalization. For the trace route use the next test.

<a id="tool-8"></a>

## 8 · Turn the record table into a purity test

[Derivation and hypotheses](tools/swap-affinity.md) · [Motivating decoding theorem](https://github.com/rgbeast/pc141-grid/blob/3e0409704717fda188f77dafdf4e04d67f883786/paper.pdf#page=2)

**CHECKED · Conditional reduction.** The 24 December scan already gives the following comparison. The new ingredients are the four-dimensional candidate in §7 and the sharper error estimate below. Take the two complete opposite spatial slices of the $D\times(2D)^3$ torus, $D$ even. For their joint law $J$ and any two-record table $p$ from which separate stochastic channels decode $J$ to total variation $\varepsilon$, define
$$
 S(p)=\sum_{a,a',b,b'}\sqrt{p_{ab}p_{a'b'}p_{ab'}p_{a'b}}.
$$
Then
$$
 \boxed{\ \sqrt{1-e^{-h_D}}\le\sqrt{1-S(p)}+2\sqrt{2\varepsilon}\ }.
$$
No factor here counts states, letters or fine links. The inequality is useful even if $p$ has zeros.

**CHECKED · Proof.** $S$ is the affinity of two independent copies with the law obtained by interchanging their second coordinates. For $J$, each square root is an entry of $T^{D/2}$ divided by $\sqrt{\operatorname{Tr}T^D}$. Integrating the four entries around the cycle gives exactly $S(J)=e^{-h_D}$. Decoding separately commutes with the swap. Affinity increases under the channel by Cauchy–Schwarz. With swap $U$ and $v_J=\sqrt{J^{\otimes2}}$, the square root of the swap deficit is $\|(I-U)v_J\|/\sqrt2$. Replacing $J$ by the decoded law $Q$ costs at most $2\sqrt{1-\operatorname{Aff}(J,Q)^2}$, since $\langle v_J,v_Q\rangle=\operatorname{Aff}(J,Q)^2$. Use $\operatorname{Aff}(J,Q)\ge1-\varepsilon$.

**CHECKED · Improved allowance for decoding error.** Work first with densities relative to common product reference measures. Write $U=\sqrt Q$, $V=\sqrt J$ entrywise. These are unit Hilbert–Schmidt vectors. Let $a=\|U\|_4=S(Q)^{1/4}$, with Schatten norms, and $W=UU^*U/a^3$. Then $\|W\|_2\le1$ by the sixth and fourth power sums of singular values, $\langle W,U\rangle=a$, and $\langle W,V\rangle\le\|V\|_4$ by Schatten Hölder. Resolve $W,V$ parallel and perpendicular to $U$. With $A=\langle U,V\rangle$ this gives
$$
 S(J)^{1/4}\ge aA-\sqrt{1-a^2}\sqrt{1-A^2},\qquad
 \boxed{\ \arccos e^{-h_D/4}\le\arccos(S(p)^{1/4})+\arccos(1-\varepsilon).\ }
$$
Here $a\ge S(p)^{1/4}$ and $A\ge1-\varepsilon$. Finite partitions give the general version in the tool file. With independent records the new budget is $\varepsilon\le1-(15/16)^{1/4}\simeq0.0160$, up from $1/128$. The factor four in the small-error loss cannot generally decrease. From a uniform $m\times m$ table move its diagonal mass to a single fresh row and column. Then $\varepsilon=1/m$ and $S(J)=(1-1/m)^4+(m-1)/m^4+1/m^2$. Section 17 gives the same first-order obstruction with correct marginals and positive spectrum. Realizability as a Wilson law remains separate.

**CHECKED · Even rectangular periods, using Rubtsov's local estimates.** Corollary 2 is stated for cubes. Its decoding bound also follows on $\prod_i(\mathbb Z/J_i)$ with *each* $J_i$ even and at least $100R$. This is my transfer of the argument, with the local lemmas taken from the paper. Here are the dependencies.

1. In §§3–4.3, a block pair across a seam lifts to a rectangle with sides in $[h,4h]$. There are at least three blocks per axis, so no second interface for the same pair. The circulation bound uses the doubled **local** rectangle, never the large periods. Each block still meets eight pairs. The chart and letter estimates use only those pairs, bounded incidence and zero extension of variations. Root frames still make the records one-link observations.
2. In §4.4 put $V_0=\prod_i J_i$. Tree fixing leaves $3V_0+1$ links. Opening the time chains pays for $3(J_0-1)V_0/J_0$ one-link integrals. Their uncanceled powers cost $O((3V_0/J_0+1)\log\beta)=O(V_0)$ since $J_0\ge100R$. For the product tail (12), normalize the elementary cube factors by the $V_0$-th root of the partition ratio. The product over the entire torus still counts every face four times. Reflect between opposite site planes in **one** axis at a time. Both halves are isomorphic. Among maximizing subsets take one with the fewest unlike adjacent pairs. Across any selected unlike pair the two reflected patterns both maximize by conditional Cauchy–Schwarz, and their average number of unlike pairs drops. Hence the maximum is one. This gives (12) with the same uniformity and then the disjoint-witness estimate (14).
3. In §5 balls of radius $R+O(h)$ lift without self-intersection. Thus (15)–(16) apply at a successful center with the same common pins. A shell at distance $3R$ separates because distance changes by at most one along an interaction. Each enlargement still costs at most $4R$ in distance. The backward chain has at least $r/(8R)$ centers for separation $r\ge12R$, spaced by at least $3R$. The number of length-$j$ chains is at most $|E|(CR^4)^j$. The charge to one of two completed samples or to the comparison coins uses (14) and the same conditional disintegrations, so costs at most $3^j\beta^{-Dj/3}$ with the paper's fixed $D\ge90$ here. Summing gives (3). Independent Haar tree variables at the two ends use disjoint blocks. Taking the far set to be the complement of the retained collar allows all the other patches and records to be drawn from that far set. Successive conditional replacement gives (4). No step calls for a coupling of a cube to a different volume.

**CHECKED · What the record size really costs.** Return to even time $D$ with $|E_i|=3(2D)^3$ per slice and $4\ell\le D/2$. An even $r$ suffices for parity in the lane. Check the coupling growth on the chosen sequence. For $\beta\asymp\log D$, $\ell\asymp\lambda^{-1/2}\log D$, smallest admissible $\lambda$ and $h=\lfloor\lambda^{-1/4}\rfloor$, the number of recorded edges per slice is of order $D^3\ell/h^4$. This follows by counting coarse vertices in the time collar, since $\ell\gg h$. The ratio to the number of fine links in a slice grows like $\sqrt\lambda\log D\asymp\beta^{3/4}(\log\beta)^{1/4}$. The record is finite and sparse per unit four-volume. Its cardinality alone gives no saving on a three-dimensional slice.

**CHECKED · Concrete target and falsifier.** For §5 bound the angular sum by $\arccos((15/16)^{1/4})$, or use $1/4$ for the earlier square-root sum. For the existing lane threshold the square-root allowance is $\sqrt{1-e^{-1/100}}$. Coarsening each local record increases $S$. For two fair bits with correlation $\rho$, diagonalizing the matrix of entrywise square roots gives $S=1-\rho^2/2$. Thus even *one* pair of such bit functions with $|\rho|>1/\sqrt8$ rules out the first table test, before paying any decoding error. Small pairwise correlations alone cannot certify the full sum. Compared with rounding every link trace, the new issue is whether the distribution of the observations itself admits a useful bound. A low cost per fine link does not imply a small total table.

<a id="tool-9"></a>

## 9 · Contract logarithms to control entropy

[Hongfu Guo and Chenxiang Pan, arXiv 2612.46366, §6](https://arxiv.org/abs/2612.46366) · [Tool](tools/odds-entropy.md)

**PROVED.** On a strictly positive finite product law, pin all but $i,j$ and take the worst absolute log cross ratio $\Delta_{ij}$ over all such tables, including the pinning. Let $R$ have off-diagonal entries $\tanh(\Delta_{ij}/4)$ and zero diagonal. If $\rho=\lambda_{\max}(R)<1$, write $P_A$ for refreshing block $A$ given the complement, $H$ for entropy and $\gamma=\min_i\sum_{A\ni i}\alpha_A$. For arbitrary nonnegative weights,
$$
 (1-\rho)\gamma H(f)\le\sum_A\alpha_A[H(f)-H(P_A f)].
$$
The bound survives all pinnings. In the paper's different main theorem the signed influence hypothesis needs pairwise structure, connectivity after pinning and a marginal lower bound.

**PROVED · Reusable argument.** A refresh at $j$ kills $d_j=\operatorname{osc}_j\log f$ and increases each $d_i$ by at most $R_{ij}d_j$. The important point is stability under the same tilt by $u^t$ on both conditional laws. Integrate the difference of their expectations of $\log u$ from zero to one. Tilt cancels from log-likelihood oscillation. Sweep a block using weights $v>0$ with $Rv\le av$, $\rho<a<1$. Then iterate the normalized *geometric* average $g\propto\exp(\sum_A\alpha_A\log P_A f/\lambda)$ for $\lambda>\sum_A\alpha_A-(1-a)\gamma$. The weighted oscillation contracts. Simultaneously the functional $\sum_A\alpha_AH(P_A f)-\lambda H(f)$ increases by
$$
 \sum_A\alpha_A D(P_Ag\Vert P_Af)+\lambda D(f\Vert g).
$$
It ends at zero. Let $\lambda$ and then $a$ decrease to the critical values.

**CHECKED · Kill the bare-link approach.** At periods at least four each link has 18 distinct cofacial partners. For any such pair the only mixed term is one plaquette. Set the others to identity and vary each link through $\pm I$. The log cross ratio is $4\beta$, also the upper bound. Continuity gives the essential supremum with Haar support. The analogous matrix therefore has radius $18\tanh\beta$, already fatal long before weak coupling. On a finite grid containing the two center elements the obstruction is literal. For the letter law test its own odds after marginalization. Worst tilts may be much harsher than the averaged decoding criterion.

<a id="tool-10"></a>

## 10 · Make the invisible barrier visible

[Guo and Pan, Proposition 8.1](https://arxiv.org/pdf/2612.46366#page=17) · [Tool](tools/pinned-bottleneck.md)

**PROVED.** Tilt $n$ independent signs, $n\ge5$ odd, by $(1+M^2)/(n+1)$ with $M$ their sum. Every conditional single-site probability stays at least $1/6$. The largest signed influence eigenvalue under every pinning is at most two. Indeed, pinning a sum $t$ and leaving $m$ sites free gives first and distinct second moments $2t/(m+1+t^2)$ and $2/(m+1+t^2)$. Yet $1_{M>0}$ can change on a single refresh only if the sum of the other spins is exactly zero. Counting this layer forces the singleton entropy constant to grow at least as $\sqrt{\pi n/8}$.

**CHECKED · A test of §8.** Split into two asymptotically equal odd groups and one unused sign. Under the fair reference law let their sums be $A,B$. The tilted sign correlation is
$$
 E[\operatorname{sgn} A\operatorname{sgn} B]
 =2E_0|A|E_0|B|/(n+1)\longrightarrow2/\pi.
$$
Only the cross term of $M^2$ contributes. The limit follows by the central limit theorem with bounded normalized second moments. Individual cross correlations are $2/(n+1)$. The two sign records alone force the full table's limiting upper bound down to $1-2/\pi^2$, below $15/16$. **ARGUED.** Use this control before trusting any pair-influence surrogate for a many-body letter table.

<a id="tool-11"></a>

## 11 · A tail bound that survives increasing dimension

[Xinyuan Xie, arXiv 2612.49131, Theorems 1–2](https://arxiv.org/abs/2612.49131) · [Tool](tools/cube-tail.md)

**CITED.** This is a new arXiv posting. An earlier version circulated on 3 December. **PROVED.** On a uniform cube in any dimension let $B$ be the supremum of mean absolute deviation from local means on *all* parallel subcubes. For $B>0$,
$$
 \Pr(|f-Ef|>t)\le2e^{-ct/B},\quad c=2^{-759}/(43e).
$$
A dyadic step can change density by $2^{\dim}$. Xie stops on a density threshold and reopens problematic parents using subdivisions coprime to the first cut. The old boundaries remain inside new intervals. Averaging the refinement choices controls repeated endpoint hits. Orthogonality bounds the total squared density change. The resulting mixed-cube theorem puts fractions at least $2^{-759}(1+M)^{-43}$ of *each* of two sets into one subcube whenever the separating set has measure at most $M$ times the smaller set. Applied to levels of $|f-Ef|$, slow tail loss would exhibit a subcube violating the oscillation budget.

**CHECKED · Trial on likelihoods.** Generate independent record marginals from a uniform cube. Take $f=\log(dp/d(p_1\otimes p_2))$ there, assuming strictly positive probabilities. With $a=c/B>1$ and $X=f-Ef$, integrate the remainder $e^X-1-X$ using the tail bound. The positive and negative weights are $e^t-1$ and $1-e^{-t}$, so
$$
 E e^X\le1+2/[a(a-1)].
$$
Because $E e^f=1$, Jensen gives $E e^{f/2}\ge(E e^X)^{-1/2}$. This affinity is a unit-vector pairing of the matrix $(\sqrt{p_{ab}})$, whose fourth Schatten power is $S(p)$. Thus $a\ge9$ would give $S(p)\ge(36/37)^2$. **ARGUED · Low priority.** A subcube equally split between two log values separated by more than $2c/9$ already refutes this sufficient input. Arbitrary parametrizations can create such jumps. The theorem removes dimension dependence, while the explicit constant makes this particular application unattractive.

<a id="tool-12"></a>

## 12 · Keep the orbit, remove the frames

[Rui Hao, Theorem 1.1](https://hexagonmath.org/2612.13213v1) · [Tool](tools/orbit-exchange.md)

**PROVED.** For a finite gauge group on a four-torus of dyadic side $N\ge16R$, take a conjugation- and inversion-invariant plaquette energy zero at identity, at least $\delta>0$ elsewhere. At large inverse coupling $t$ and large $R$, dependence in total variation between all links inside radius $R$ and all links wholly outside $3R$ is at most $CR^4\exp(-ctR^{1/6})$. The exterior can wind. Constants depend on group order and $\delta$.

On two independent samples use the **union** of defective plaquettes. Group nearby marks across scales. When the buffer works, a forest chosen from the marks makes all unmarked links in the working box identity in both frames. Exchange entire marked components meeting the interior. On each touched face the ordered products exchange. The same marks and trees are recovered so the operation is invertible. The price is the probability of a component reaching too far.

**CHECKED · What survives for SU(2).** For disjoint vertex sets arbitrary local gauge changes extend simultaneously. Haar averaging over each set is a channel from its complete orbit back to the restriction, reproducing their joint law. Orbit projection goes the other way. Since both are separate local channels, total variation from independence and the swap affinity of §8 are **exactly unchanged**. Apply this to the *exact* product records in §7, keeping endpoint frames consistent. The finite net of noisy letters need not be rotation invariant.

A spanning tree per component leaves loop quaternions up to one simultaneous rotation of their imaginary parts. For example the triples $(i,j,k)$ and $(i,j,-k)$ have identical scalar parts and pairwise dot products. Their triple products have opposite real parts. Keep a handedness test as well as the Gram data. **ARGUED.** Use the orbit identity. Discard the dilute-defect estimate for continuous Wilson fields, where nonidentity holonomies have infimum cost zero.

<a id="tool-13"></a>

## 13 · Change the polynomial off the group

[Reperta Laboratory and Jehu Lara, Proposition 7](https://hexagonmath.org/2612.09725v2) and [Theorem 4, §7](https://hexagonmath.org/2612.10764v1) · [Tool](tools/radial-plaquette.md)

**CITED.** The first paper's 28 December revision corrects priority, including Boiko and Yates. The second credits the Sussman–Alpöge manuscripts for the diagonal reflections and energy–momentum inequality in three and four dimensions for SU(2). The authors report Lean checks separately. I did not replay them.

**PROVED.** On periodic Wilson U(1) or SU(2), ambient real dimension $N=2$ or $4$, lattice dimension at least three and sides at least four, a real gauge-invariant polynomial of a slice satisfies
$$
 E|F(u)-F(v)|^2\le\sum_{\alpha\ne0}\frac{\beta^{-|\alpha|}}{\alpha!}E|\partial^\alpha F(u)|^2
$$
on adjacent slices. Project the complementary steps so the crossing factor is $\exp(\beta u\cdot v)$ with a positive semidefinite kernel behind it. Write this exponential as $\langle\Phi(u),\Phi(v)\rangle$. The vector $F(u)\Phi(u)-F(\beta^{-1}\partial_u)\Phi(u)$ gives, by the product rule, minus the squared difference plus derivative pairings. Integrate its Gram kernel against the complementary kernel and use equal marginals.

The freedom is to choose the *extension*. Substitute $h(u)=u(3-|u|^2)/2$ in each link of a plaquette. On the sphere $h$ is identity and $Dh=I-uu^T$. Each squared first derivative now costs $1-x_p^2$ for plaquette value $x_p$. A positive insertion of the negative link Laplacian gives $\beta E(1-x_p^2)\le(N-1)E x_p$. That saves a second inverse power. In weak limits as all periods grow, for $\beta\ge1$, the plaquette covariance spectral measure of one orientation has a possible atom at zero and a density at most
$$
 \frac{C}{(2\pi)^d\beta^2\max_j\sin^2(q_j/2)},\qquad C=57\ \text{or}\ 137
$$
respectively. Diagonal positivity supplies $\sinh(E/2)\ge|\sin(k_i/2)|$ in the joint spectrum.

**CHECKED · Length test.** For a simple loop of $l$ distinct links the plain multilinear extension costs $((1+N/\beta)^l-1)/N$, since derivatives in $j$ distinct links have squared sum $N^{j-1}$. A growing physical loop quickly loses the advantage. The dispersion inequality permits $E\to0$ with momentum. The infinite-volume improvement is insufficient to bound the zero-mode response on the finite box.

<a id="tool-14"></a>

## 14 · Price relative error before sampling a response

[Ken Umeno, Note IV, Theorem 2](https://zenodo.org/records/25872884/files/Wilson_IV_Tilts_v1_EN.pdf#page=2) · [Tool](tools/monotone-grid.md)

**PROVED.** For a nondecreasing $g$ on $[0,1]$ with $g(0)=0$, $g(1)\le M$, at most $m$ exact interior values, and $r\ge1$, the least additive allowance in $P\le\int g\le rP+eM$ is
$$
 e=(1+r+\cdots+r^m)^{-1}.
$$
Take descending widths $e,re,\ldots,r^me$ starting at one. Use the lower sum. Shifting its index gives the upper sum immediately. At $r=2,m=3$, sample $8/15,12/15,14/15$ and take respective weights $4/15,2/15,1/15$. The allowance is $M/15$.

**PROVED · Why binary search cannot improve this.** Answer adaptively chosen queries at $t$ with $Mt/(1+(r^{m+1}-1)(1-t))$. After all queries place a jump of the required height **in every remaining interval**. Moving the jumps to either end leaves all answers unchanged. The product of successive denominator ratios is $r^{m+1}$. The log inequality in the tool file gives the lower bound for the two extreme integrals. A single movable jump would give a weaker adversary.

**ARGUED · Failure on the pressure difference.** The paper's SU(3) Hamiltonian application uses an increasing symmetric response. In our setting each pressure is convex, but the difference of its two monotone slopes has no such guarantee. With two separate order-one responses, $r>1$ charges relative error on the unsubtracted terms. At $r=1$ the generic residual is $M/(m+1)$ before the factor $96D^4$ and the coupling interval length. Save this tool for a representation with a single nonnegative monotone residual.

<a id="tool-15"></a>

## 15 · Integrate the force difference without subtracting pressures

[DrEli7 lattice notes, Thermal entropy from noisy Wilson cuts, Theorems 2.1 and 5.2](https://github.com/DrEli7/yang-mills-lattice-notes/blob/a7fa11f2f02fb08e585f96cc972856a74cfb30cb/papers/heatinfo.pdf) · [Tool](tools/cut-heating.md)

**PROVED.** In a periodic Wilson box with even time $n\ge4$, spatial side $L\ge5$, let $X,Y$ be opposite cuts and $\mu$ the first marginal. With a bi-invariant metric, independently heat the second cut's links for auxiliary time $t$ by $\Delta$. Let $f_t^x(y)$ be the density of $Y_t$ given $X=x$. Set
$$
 a_t(x,x')=\int\sqrt{f_t^x f_t^{x'}},\quad B_t=E_{\mu\otimes\mu}a_t^2,\quad
 d\pi_t=B_t^{-1}a_t(x,x')\sqrt{f_t^x(y)f_t^{x'}(y)}\,d\mu(x)d\mu(x')dy.
$$
The unheated $B_0$ is exactly the swap affinity in §8. For the original action log weight $W$ define $b_{e,t}(x,y)=E[\nabla^Y_e W\mid X=x,Y_t=y]$ in one invariant basis. Then
$$
 2\log Z(n)-\log Z(2n)
 =\tfrac12\int_0^\infty\sum_e E_{\pi_t}|b_{e,t}(x,y)-b_{e,t}(x',y)|^2\,dt .
$$
Differentiate the affinity along heat flow. Integration by parts leaves a quarter of the squared score difference integrated against the geometric mean. The invariant derivative commutes with heat and differentiates the original Wilson density under the integral. This identifies the score as the predicted force. Integrate $B'_t/B_t$ up to $B_\infty=1$.

**PROVED · Large noise costs little.** For $r=\|h_u-1\|_2^2$ with $h_u$ the one-link heat density, $36r<1$, the tail after $u$ is at most
$$ 2L^3\left(3r^4+\frac{(36r)^5}{1-36r}\right). $$
In the centered link expansion different supports are orthogonal. Vertex gauge averaging kills every support with a leaf. The first surviving graph is a square. This accounts for the fourth power and gives an explicit truncation criterion.

**CHECKED · The whole bill on one link.** By spatial symmetry set $n=D,L=2D$. The target is exactly an integrated squared difference on one representative bond of at most $1/(1200D^3)$. For §5 replace that by $\log(16/15)/(12D^3)$. Any positive noise interval exceeding the budget rules out that size. The conditional expectations are under the physical law. The **outer** expectation has weight $\pi_t$. At $t=0$ this is a three-cut marginal of the doubled torus. Extending that description to $t>0$ without the weight would change the problem.

**CHECKED · Connection to §8.** For a finite pair of records $(A,B)$ successively erase letters of $B$. Given independent first records $a,a'$, write $p_a(y,z)$ for the law of the remaining letters $y$ and next erased letter $z$. Denote the conditional affinities before and after erasing $z$ by $H_-,H_+$. Then
$$
 H_+-H_-=\sum_y\sqrt{p_a(y)p_{a'}(y)}
 [1-\operatorname{Aff}(p_a(\cdot\mid y),p_{a'}(\cdot\mid y))].
$$
Omit zero-weight terms. Multiply by $H_++H_-$, average over $a,a'$ and sum over the erasures. This gives **exactly** $1-S(p)$, with all terms nonnegative. It is a finite version of the same accounting, related to the stopped conditional affinity calculation in the 26 December tool library. The identity needs no likelihood truncation. For rejection, erase all but a chosen small collection first and compute just the last contributions. For success, bound the entire sum. A common fair bit carried without noise costs exactly $1/2$ when its last copy is erased.

<a id="tool-16"></a>

## 16 · Find the part of curvature the exterior cannot predict

[Rubtsov, 1 January, Theorems 1 and 3, Corollary 2](https://github.com/rgbeast/pc141-curvature/blob/5aa057d7fd52d983f9f046d7c2d4bc6d882e8823/paper.pdf) · [Input, Lemma 2](https://github.com/rgbeast/pc141-lists/blob/95194c75039ac5a4e91dd4842e22640db777fdce/paper.pdf) · [Tool](tools/hidden-curls.md)

**PROVED.** On even $J^4$ Wilson tori let $\beta,J\to\infty$ with $\log\beta=o(J)$. Transport the imaginary quaternion parts of plaquettes to a common root by fixed paths and multiply by $\sqrt\beta$. Hide a fixed finite set $D_0$ of links, leaving the visible graph connected after deletion of isolated vertices. Use a visible root. On each fixed patch the conditional law of this curvature approaches a Gaussian centered at the actual conditional mean, in expected Wasserstein cost of every fixed finite order. Its covariance is the restriction of the orthogonal projection $P_{D_0}$ onto curls of one-forms supported on the hidden links, once per color. The random mean tends to a Gaussian with covariance $P-P_{D_0}$, where $P$ projects onto the closure of all square-summable curls.

Vary hidden links at scale $\beta^{-1/2}$. A bounded visible multiplier is untouched, so integration by parts still gives the Gaussian score identity on these curls. Why is there no unknown orthogonal component in the total field? The Fourier curl projection has rank three on six face directions almost everywhere. Symmetry makes its diagonal $1/2$. The one-face second moment from the companion paper gives precisely this variance, exhausting the available norm. For the prediction, $d^*(I-P_{D_0})w$ is a visible circulation. Decompose it into cycles, transport to the root, and linearize the finite holonomies.

**CHECKED · One hidden edge.** Its curl column has six entries of modulus one. An incident face has innovation variance $1/6$ per color, leaving $1/3$ predictable. For $k$ hidden edges of one square the oriented Gram matrix is $5I+\mathbf1\mathbf1^T$ and the projection diagonal is $k/(5+k)$. This tests coefficients in a proposed conditional-force estimate.

**PROVED · Order of limits.** The variance of the prediction of the central scaled action $\beta(1-x_p)$ from outside a hole of radius $R$ has order $R^{-8}$ **after** the fixed-hole weak-coupling limit. Under simultaneous escape one has convergence to zero without that rate. **ARGUED.** Section 15 needs noise-conditioned force differences with other nearby observations retained. Summing the iterated-limit power law there would be unjustified. The first obstacle in adapting the score proof is that differentiating retained nearby evidence adds an observation score. Compute that term before attempting any physical-scale extrapolation.

<a id="tool-17"></a>

## 17 · A sufficient test under the ordinary law

[DrEli7, Theorems 3.1 and 5.2](https://github.com/DrEli7/yang-mills-lattice-notes/blob/a7fa11f2f02fb08e585f96cc972856a74cfb30cb/papers/heatinfo.pdf#page=3) · [Tool](tools/force-information.md)

**CHECKED · A way around the outer weight in §15.** Start from the lower bound in the 27 December library entry on product affinity. For *any* joint law $p$ with marginals $p_X,p_Y$, let $I$ be its mutual information in nats. For densities, $\sqrt p$ denotes the integral kernel with those entries. Its largest singular value is at least its pairing $A$ with $\sqrt{p_X}\otimes\sqrt{p_Y}$. Since $S$ is the sum of fourth powers, Jensen gives
$$
 S(p)\ge A^4,\qquad
 A=E_p\exp[-\tfrac12\log(p/(p_Xp_Y))]\ge e^{-I/2}.
$$
Thus **$h_D\le2I(X;Y)$** directly on the required rectangular torus. The same inequality on the §8 records gives the alternative sufficient test $\sqrt{1-e^{-2I(A;B)}}+2\sqrt{2\varepsilon}\le1/4$.

**PROVED · How to compute the physical cost.** Heat both cuts independently, for times $s,t$. Write $I(s,t)=I(X_s;Y_t)$ and $F_e^X,F_f^Y$ for the original cut forces in §15. Then
$$
 \partial_s\partial_t I(s,t)=
 2\sum_{e,f} E\left\|\operatorname{Cov}(F_e^X,F_f^Y\mid X_s,Y_t)\right\|_{\rm F}^2 .
$$
Only the joint entropy contributes to the mixed derivative. The first derivative produces a squared score. Under heat on the other cut the density and its first derivative obey the same heat equation. Differentiating their Fisher integral leaves twice the squared mixed logarithmic derivative, with the positive sign above. The original mixed derivative of the action vanishes for the separated cuts, so the mixed logarithmic derivative is just a conditional covariance. Integrate over the quadrant to obtain $I(0,0)$.

**CHECKED · One sum instead of two.** Stop after the first differentiation, on the $Y$ side. Put $V=(2D)^3$, $H(u)=3r^4+(36r)^5/(1-36r)$ as in §15, $36r<1$. For any one bond $e$ set
$$
 v(t)=E\left|E[F_e^Y\mid X,Y_t]-E[F_e^Y\mid Y_t]\right|^2 .
$$
The marginal score is the conditional mean of the joint score. Subtraction of the two Fisher integrals is therefore exactly $3Vv(t)=-\partial_t I(0,t)$. The paper bounds $I(0,u)\le VH(u)$. Hence
$$
 \boxed{\ h_D\ \le\ 6V\int_0^u v(t)\,dt+2VH(u).\ }
$$
A larger, sometimes easier cost replaces the second predictor by any function of $Y_t$ alone. Replacing **both** predictors with local approximations requires an error bound. Without one, a poorly trained predictor could appear to pass. For a target $b$ allocate $2VH(u)\le b/2$ and $\int_0^u v\le b/(12V)$. The test uses the actual joint experiment at every noise level. It is independent of the decoding argument and averages over exterior fields.

**CHECKED · Small falsification test.** For a pair of unbiased sign observables on the actual two cuts, correlation $1/3$ gives mutual information $\tfrac23\log(4/3)+\tfrac13\log(2/3)>\tfrac12\log(16/15)$. Data processing already kills this sufficient test for that box. If these signs were the entire data their swap value would be $17/18>15/16$, so the purity test itself would pass. This separates the costs. **ARGUED.** Use §17 first while the physical conditional means are accessible. Keep §15 for the case in which rare states make the information cost excessive.

**CHECKED · Can positivity improve the factor two?** No, even at a fixed small target, if the only extra input is positivity of the symmetric square-root kernel as an operator. **CITED.** [Swartz, pp. 1–2](https://arxiv.org/pdf/2612.45508#page=2) recalls generalized quadrangles of order $(q,q^2)$ for prime powers $q$. His new nonexistence result concerns the different order $(q,q^2-q)$ for $q\ge3$.

**CHECKED.** In the point graph, two points are adjacent if collinear. A point has $d=q(q^2+1)$ neighbors. Adjacent points have $q-1$ common neighbors and nonadjacent ones have $q^2+1$, by uniqueness of the projection onto each line. Counting paths of length two to nonneighbors gives $d(d-q)/(q^2+1)=q^4$ such points. Let $v=1+d+q^4$. The adjacency matrix $B$ therefore satisfies $(B-(q-1)I)(B+(q^2+1)I)=0$ on the complement of the constants. Put
$$
 K=\mathbf{1}\mathbf{1}^{T}-B+(q-1)I,\qquad
 p_{ij}=K_{ij}^{\,2}/(vR),\qquad R=q^4+q^2 .
$$
Then $K\succeq0$. Each row has one $q$, $d$ zeros and $q^4$ ones. Both marginals are uniform. The information and the squared top singular value of the entrywise square root of $p$ are
$$
 I(X;Y)=\log(v/R)+2q^2\log(q)/R=1/q+O(q^{-2}\log q),\qquad
 s_1^2=(q^4+q)^2/(vR)=1-1/q+O(q^{-2}).
$$
Since $s_1^4\le S\le s_1^4+(1-s_1^2)^2$, we have $-\log S=2/q+O(q^{-2})$. Add an arbitrarily small multiple of $\mathbf{1}\mathbf{1}^T+I$ to $K$ and renormalize if strict positivity is wanted. By continuity the errors can be made smaller than $q^{-3}$. For any fixed $b>0$, take $\lfloor bq/2\rfloor$ independent copies. The two costs add under products, giving $-\log S\to b$ and information tending to $b/2$. This example does not produce a local transfer with nonnegative kernels at all intermediate times. A gain from that structure is still possible.

**CHECKED · A second use of the graph, for §8.** The sparse decoder reproduces the two marginals *exactly*. The factor four for small error survives this requirement and positive spectrum together. Start with independent uniform draws on the $v$ points. From each row remove all $d$ adjacent cells and move their mass onto the diagonal cell in that row. Symmetry preserves both marginals. Total variation from the independent law is $\varepsilon=d/v$. The new entrywise square root is
$$
 U=\big(\mathbf{1}\mathbf{1}^T-B+(\sqrt{d+1}-1)I\big)/v\succeq0
$$
since $\sqrt{d+1}\ge q$. Its leading singular value is $1-\varepsilon+(\sqrt{d+1}-1)/v=1-\varepsilon+O(q^{-5/2})$. Bounding the sum of the other fourth powers by $(1-s_1^2)^2$ gives $S=1-4\varepsilon+O(\varepsilon^2)$. Constant records with the true one-side decoders give the independent law. Thus an improvement in leading order must use structure beyond positivity and the exact marginals.

<a id="tool-18"></a>

## 18 · Choose the finite correction backwards

[Alpöge and Buckmaster, Proposition 4.3 and Lemmas 4.4–4.6, pp. 19–22](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=19) · [Tool](tools/weighted-monodromy.md)

**PROVED · Conditional on a profile.** Suppose the linearized evolution around a repeating rescaled solution is observed once per period $S$, undoing its rotation and dilation. On divergence-free homogeneous $H^1$ in three dimensions its one-period map $M$ is the sum of a map of norm at most $e^{-S/4}$ and a compact map. The free estimate is scaling. For the remainder use compactness at positive heat time and an integrable upper bound proportional to $(t_1-t)^{-3/4}$ in the Duhamel integral. The term near the final time is small in norm.

Choose $e^{-S/4}<\theta<1$ with the circle of radius $\theta$ avoiding the spectrum. There are only finitely many eigenvalues outside, counted with algebraic multiplicity. Project onto those generalized eigenspaces by $P$. If $x_{j+1}=Mx_j+f_j$ and $\|f_j\|\le C\theta^j$, set
$$
 Px_0=-\sum_{j\ge0} M_P^{-j-1}Pf_j,\qquad M_P=M|_{\operatorname{ran}P}.
$$
This solves for the dangerous part from the future. The rest evolves forward. Both convolutions cost finite constants by their strict spectral-radius bounds. A dense subspace of allowed adjustments maps onto the finite range of $P$. Thus the correction can be smooth, compactly supported and solenoidal, even when the eigenvectors are not. The resulting rate in rescaled time is $\kappa=-\log\theta/S$.

**CHECKED.** For $M=\operatorname{diag}(1/2,2)$ and $f_j=(0,(3/4)^j)$, the required second entry at time zero is $-4/5$. An adjustment of the first entry alone cannot work. **ARGUED.** In a lattice renormalization recursion, calculate the rank of the map from the allowed bare parameters to the outer modes. If two independent modes must be canceled while $\beta$ is the only adjustable coordinate and the required vector lies off its image, stop. One also needs estimates uniform along the varying scale maps. Compactness at each fixed cutoff is too weak.

<a id="tool-19"></a>

## 19 · Certify a quadratic bound with free variables

[Alpöge and Buckmaster, (B.39)–(B.44), Lemma B.7 and Proposition B.8, pp. 63–65](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=63) · [Tool](tools/free-pivots.md)

**PROVED · Finite algebra inside the certificate.** Suppose $Q(x)\ge N(x,z)$ for **every** choice of $d$ free scalars $z$, where $N$ is quadratic and $N(0,z)\le0$. Partition $N$ into local forms $N_i$ on a rooted tree. At a node prove, with $v=(x,z)$,
$$
 N_i(v)+\sum_{j\text{ child of }i}V_j(v)
 \ge V_i(v)+\sum_{k\in U_i}p_{ik}v_k^2-\|Y_i^Tv\|^2.
$$
Take $V_{\rm root}\ge0$, all $p_{ik}>0$, cover each coordinate by a pivot, and use at most $d$ columns of $Y$ in total. A symmetric residual $B$ can be charged to the pivots using weighted absolute row sums $w_i\sum_j |B_{ij}|/w_j$, including entrywise uncertainty before checking positivity.

Add the inequalities. Every nonroot $V_j$ cancels. On $\ker Y^T$ the form dominates a strictly positive diagonal. Consequently the kernel contains no pure free direction. Its codimension is at most $d$, so projection to $x$ is bijective. Choose the unique lift into it. Even the diagonal lower bound on $x$ survives. No computation of a global inverse is required.

**CHECKED.** Take $N=x^2+z^2-(x-2z)^2$. For $z=0$ it gives nothing. The lift $z=x/2$ certifies $5x^2/4$. **ARGUED.** In the anchored curl estimate of §7 one could try to sharpen constants by certifying one block after eliminating gauge freedom. A nonzero pure free vector in the kernel, an uncovered pivot, or any remaining gauge direction of zero cost kills a strict certificate. This is useful when an explicit constant in a finite coercivity problem is the bottleneck. The unresolved distribution of the anchors is a different problem.

<a id="tool-20"></a>

## 20 · Follow the time at which purity crosses the target

[Kévin Rémondière, 28 December, v1.1, Proposition 1 and Theorem 1](https://zenodo.org/records/25724222/files/switching-on-spatial-plaquettes-su2.pdf#page=2) · [Later release](https://zenodo.org/records/25728166) · [Tool](tools/purity-crossing.md)

**PROVED · Starting interval and method.** In four dimensions fix temporal Wilson coupling $\beta>0$ and vary spatial coupling $s\beta$ on the same spatial $(2n)^3$, $4\mid n$. Write $H=\max(1,\beta)$, $B=\lceil4H\rceil$, $s_0=\min(1,1/(175B\beta))$. At $s_0$ the physical transfer gap is at least $\log(5/4)/B$. For excitation energies $m_j=\log(r_0/r_j)$ and $F_s(t)=\log\sum_j e^{-tm_j}$, including $m_0=0$, the unique solution $v$ of
$$
 4F_s(3v/4)-3F_s(v)=\log(1.014)
$$
satisfies $v\le300H(1+\log n)$ there. The paper follows $v$ as $s$ increases. **CITED · Correction.** [Version 1.2, §7](https://zenodo.org/records/25728166) withdraws the conjecture of uniformly bounded logarithmic speed on arbitrary fixed spatial sections. In three dimensions the conjecture now requires $n\ge4\max(1,\beta)$ with $4\mid n$. The starting interval is unaffected. See §28 for the fixed-section obstruction in the four-dimensional setting.

**CHECKED · Adaptation to the precise target.** Instead define $\tau_b(s)$ by
$$
 2F_s(\tau_b)-F_s(2\tau_b)=b,\qquad 0<b<\log2.
$$
Use $p_j(t)=e^{-tm_j-F_s(t)}$ and $E(t)=\sum p_j(t)m_j$. The left side has derivative $-2(E(t)-E(2t))<0$, decreases from infinity to zero and at $t=n,s=1$ is the exact $h_n$. For $t=\tau_b$ put $q_j=p_j(t)-p_j(2t)$. **All excited coefficients are positive.** Indeed $P=\sum p_j(t)^2=e^{-b}>1/2$, $p_0(t)\ge P$, and $p_j(2t)/p_j(t)=p_j(t)/P\le(1-P)/P$ for $j>0$.

For the sum $S$ of spatial plaquette traces divided by two, write $\sigma(t)=\sum p_j(t)\langle j|S|j\rangle$. The transfer is a congruence by $\exp(s\beta S/2)$ of the electric kernel. Thus $m'_j=-\beta(\langle j|S|j\rangle-\langle0|S|0\rangle)$ with the correct basis at crossings. Implicit differentiation now gives
$$
 \omega_b(s)=\frac{d\log\tau_b}{d\log s}
 =s\beta\frac{\sigma(t)-\sigma(2t)}{E(t)-E(2t)}
 =\frac{\sum_{j>0}q_jm_j(-s\,\partial_s\log m_j)}{\sum_{j>0}q_jm_j}.
$$
The subtraction removes the vacuum and keeps every multiplicity. The time arguments in this formula need not be integers.

**CHECKED · Explicit budget in four dimensions.** At $s_0$, $u=3v/4$ satisfies $F(u)\le\log(1.014)$ by monotonicity. Also $F(2u)\le\log(1+0.014^2)$ by squaring the excited sum. Hence $\tau_b(s_0)\le C_b H(1+\log n)$ with $C_b=225$ for $b=\log(16/15)$, and $450$ for $b=0.01$. A sufficient input for $h_n\le b$ is
$$
 \int_{s_0}^1\omega_b(s)\,\frac{ds}{s}
 \le \log n-\log[C_b H(1+\log n)] .
$$
With the exact starting value replacing its upper bound this is necessary and sufficient. For $\beta\asymp\log n$ the allowance is $\log n-2\log\log n+O(1)$ over logarithmic length $2\log\log n+O(1)$. The target can afford a growing average speed. The coefficient of the leading term and the next loss both matter.

**ARGUED · Fast failure.** As a calibration let all positive levels rescale by $\exp(-c\beta s)$. Then $\omega_b=c\beta s$ exactly. A uniform bound in $s,\beta$ would miss that behavior. Test a proposed comparison against this scaling and degenerate spectra before estimating any individual level. An integrated lower bound above the *exact* budget rejects the box. A large slope on a subinterval does not do so without controlling possible decreases elsewhere. This does not reuse a pure-electric count past the coupling at which its hypotheses end.

<a id="tool-21"></a>

## 21 · Sort two walks before summing over windings

[Eriksson, Theorem 1, Lemmas 3–5 and Corollary 7](https://airr.science/papers/ARR-2026-7NQWT29VHP9Q4APX/) · [Tool](tools/chamber-swaps.md)

**PROVED.** For $SU(N)$ let $W_\lambda$ be the ordinary character coefficient of $\exp(t\,\mathrm{tr}(U+U^\dagger))$. With $\rho=(N-1,\ldots,0)$ put $w(x)=W_{x-\rho}$ for strictly decreasing integer $x$, zero elsewhere. Then every Taylor coefficient of
$$
 w(x\vee y)w(x\wedge y)-w(x)w(y)
$$
is nonnegative. On $SU(2)$ this gives $W_jW_{j+2}\preceq W_{j+1}^2$ for integer labels $j$ equal to twice the spin. The lane has $t=\beta/4$.

The fundamental and dual tensor rules give unit steps in the chamber from the translated starts $\rho+\mathbb Z\mathbf 1$. The product interleaves two walks. Fix the larger and smaller value in each coordinate. A sign chooses which walker gets which value. The useful invariant is positivity of **all** Walsh coefficients in these signs. Moving either walker one step and adding the results preserves it. At a tied coordinate the odd terms cancel. The two walls checking the same ordering in the two copies give an indicator $(a+b)/2+(a-b)\sigma_i\sigma_j/2$, with the aligned value $a$ at least the crossed value $b$. The start condition on differences has the same property. Now all signs positive maximize the sum. Translation of just one endpoint by $\mathbf1$ gives the nontrivial comparison on labels. **CITED.** §6 reports a Lean proof for the walks and specifies which representation theory and asymptotics remain on paper.

**CHECKED · Stop at a link.** A tempting way to compare two distributions of electric labels is to sort them face by face. Take the boundaries of two elementary three-cubes sharing just one face in a large four-dimensional box. On each boundary use the fundamental label, trivial off it. Every edge in either copy can couple to a singlet. After sorting, the smaller surface consists of one face. The larger has three incident fundamentals on each rim edge of that face. Both violate the central parity condition. **PROVED.** Even before coupling faces, dimension division changes the mixed sign for $SU(3)$ between small and large $t$ (Proposition 11). This comparison is safest before projection.

<a id="tool-22"></a>

## 22 · Pass entropy through a boundary once

[Eriksson, open boxes, Lemmas 3.2–3.4](https://airr.science/papers/ARR-2026-4YCG5SA1MT9FF94A/) and [periodic boxes, Lemmas 2.2–2.3 and 3.3](https://airr.science/papers/ARR-2026-2N1M46ZTAB8CP9D1/) · [Tool](tools/block-score.md)

**PROVED.** In two dimensions, integrate a shared segment with product $U$ between weights $w_1(AU)$ and $w_2(U^{-1}B)$. Haar invariance gives $(w_1*w_2)(AB)$ for central weights. Merge rectangles across a row and then across rows. A block of $n$ faces now carries $w^{*n}$. On a torus a top partition into two intervals per axis keeps each rectangle embedded. Its descendants still have the same property. The derivative of $\log w^{*n}$ is a conditional average of the one-factor score. In the author's convention $\exp(\beta\operatorname{ReTr}U)$ on $G\subset U(d)$ this bounds the norm by $\sqrt d|\beta|$ at **every** area.

**CHECKED · A reusable version of the entropy step.** Given a skeleton $Y$, let the interiors $X_i$ be conditionally independent. Take smooth positive densities on compact product manifolds. Use log-Sobolev constants $C_Y,C_X$ for the marginal and the individual conditionals, in the convention $\operatorname{Ent}(f)\le 2C E|\nabla\sqrt f|^2$. Suppose the conditional log-density derivative in $Y$ is a sum of centered block forces, each of norm at most $\Gamma$ before centering, with at most $q$ incident blocks per exterior coordinate. Put $a^2=E|\nabla_Y\sqrt f|^2$, $b^2=E|\nabla_X\sqrt f|^2$. Then
$$
 \tfrac12\operatorname{Ent}(f)\le C_X b^2+C_Y(a+\Gamma\sqrt{qC_X}\,b)^2 .
$$
Differentiate $g=E[f\mid Y]$. The extra term is a covariance with each block force. With other variables fixed, tilt one block by $f/E_i f$. Pinsker bounds the squared vector covariance by $2\Gamma^2(E_i f)\operatorname{Ent}_i(f)$. Average over the other blocks with Cauchy–Schwarz, sum with overlap $q$, and divide by $4g$. This gives the estimate for $\nabla\sqrt g$. Add the conditional entropy. Keeping the two by two quadratic form saves the loss from separating its cross term at each scale.

**CHECKED · Failure of planar closure.** In the plane $q\le2$ and $\Gamma^2$ costs at most maximum perimeter times $d\beta^2$. In four dimensions hold the four transverse staples at a shared link fixed. The integral now has an extra nonconstant weight. For example take both exterior planar products equal to identity and all transverse staples equal to $I$ versus all equal to $-I$. The two integrals differ at positive coupling by the strict increase of the one-link partition function in the magnitude of the total field. Conditional independence inside a full skeleton survives. The simple convolution law does not. **ARGUED.** Use this as a diagnostic for proposals that assume planar mixing along a ribbon. The log-Sobolev comparison alone leaves the thermal trace uncontrolled.

<a id="tool-23"></a>

## 23 · Test only gauge directions that the gradient can see

[Eriksson, Lemma 2.1, Theorem 1, Theorem 2(b) and its trial field](https://airr.science/papers/ARR-2026-6TP1Y9GH0F9FKVQ7/) · [Tool](tools/vertical-hessian.md)

**PROVED · Ingredient.** For a compact group with bi-invariant metric on each link let $u$ be a smooth gauge-invariant function and $H$ its covariant Hessian. In right trivialization write $(D\phi)_{ij}=\phi_i-\operatorname{Ad}(U_{ij})\phi_j$. The identity $du(D\phi)=0$ holds everywhere. Differentiate it along an edge $e=ij$, keeping the vertex field fixed. The bi-invariant connection gives
$$
 H(Z_e,D\phi)=\tfrac12\langle[Z_e,\phi_i+\operatorname{Ad}(U_e)\phi_j],\nabla_e u\rangle .
$$
The paper estimates the resulting quadratic form by a covariant Green matrix with its zero modes removed.

**CHECKED · Drop the finite-size correction on invariant gradients.** On a periodic grid of dimension $d\ge2$ and periods at least five set $q=2d$. Give the endpoints the same value $\xi$ in parallel frames. Extend from each endpoint to its collinear neighbor with factor $a$ and its $q-2$ transverse neighbors with factor $b$ by parallel transport. Set all other values to zero. Freeze this choice when applying the identity. For the map $T\colon \xi\mapsto D\phi$, the central edge costs zero and each transverse closing edge at most $4b^2|\xi|^2$. The remaining incident and outgoing edges give, in total,
$$
 \|T\|_{\rm op}^2\le 2[(q-1)-2a-2(q-2)b+qa^2+(q-2)(q+1)b^2].
$$
At $a=1/q$, $b=1/(q+1)$ this is $4/c_d$ for $c_d=2q(q+1)/(q^3-q^2-1)$. On the other hand the squared Hilbert–Schmidt norm of the row $H_e T$ is exactly $4\operatorname{Ric}_G(\nabla_eu,\nabla_eu)$ by summing squared brackets. Thus
$$
 \boxed{\ \sum_f\|H_{ef}\|_{\rm HS}^2\ \ge\ c_d\,\operatorname{Ric}_G(\nabla_eu,\nabla_eu).\ }
$$
No inverse is needed. The estimate acts on the actual gradient, so a stabilizer causes no loss. This does **not** assert the stronger minimum eigenvalue estimate for an unrestricted Green matrix. It permits separate positive spatial weights on every row.

**CHECKED · Application to §17.** In the second cut alone let $f_t$ be the conditional density given $X$, $g_t$ its marginal, $R_t=\log(f_t/g_t)$ and $J(t)=E|\nabla R_t|^2=3Vv(t)$. Independent vertex rotations of this slice leave both densities invariant even after heating. Here $d=3$ and $\operatorname{Ric}_{SU(2)}=1$ for the Hilbert–Schmidt metric. With $\partial_t=\Delta$ on the two densities, put $M(t)=E[\operatorname{Hess}\log g_t(\nabla R_t,\nabla R_t)]$. Then
$$
 J'=-2E[\|\operatorname{Hess} R_t\|_{\rm HS}^2+\operatorname{Ric}(\nabla R_t,\nabla R_t)]+4M
 \ \le\ -2(263/179)J+4M.
$$
Indeed $\partial_t R_t=\Delta R_t+|\nabla R_t|^2+2\langle\nabla\log g_t,\nabla R_t\rangle$. In differentiating $J$, the first derivatives of the densities combine into $2E[\nabla\log f_t\cdot\nabla|\nabla R_t|^2]$. Integration by parts and Bochner give the displayed sign and the factor four.

**ARGUED · A test worth making.** If $M\le\alpha J$ throughout $[s,u]$ and $\kappa=263/179-2\alpha>0$, then $2\int_s^u J\le J(s)(1-e^{-2\kappa(u-s)})/\kappa$. This can replace a stretch of the integral in §17 by a single observation plus an inequality for a *weighted* curvature. If $M/J$ reaches $263/358$, this particular constant no longer gives decay there. This is a test under the physical law. It still requires an upper bound on $J(s)$, the earlier times, and the heat tail. It gives no uniform gain in the cutoff by itself.

<a id="tool-24"></a>

## 24 · Compare stars after fixing one receiving link

[Eriksson, Lemma 3.2 and Theorem 3.3](https://airr.science/papers/ARR-2026-4283ZV4YM08GERT5/) · [Tool](tools/star-influence.md)

**PROVED · Finite comparison.** Partition an even periodic grid of dimension $d\ge3$ and periods at least four into the stars at even vertices, orienting outward. Measure a star by the sum of Frobenius link displacements minimized over a common left rotation. Suppose one changed neighbor alters a single link's conditional law in Wasserstein distance by at most $c$ times its displacement. Each changed link reaches $2(d-1)$ opposite stars, affecting two links on each. Gauge-fix the first receiving link to identity. The remaining direct source is a single link. The comparison graph is complete multipartite with one singleton and $d-1$ pairs. Solve the positive influence system by summing columns.

**CHECKED.** For its adjacency matrix $A$, the vector $(I-cA)^{-1}\mathbf1$ has values $a=1+2(d-1)cb$ at the singleton and $b=1+ca+2(d-2)cb$ in the pairs. The recipient belongs to a pair. Thus in the convergent regime the summed column costs
$$
 2(d-1)cb=\frac{2(d-1)c(1+c)}{1-2(d-2)c-2(d-1)c^2}.
$$
This is below one in four dimensions for $0\le c<(\sqrt{37}-5)/12$.

**CHECKED · Sharp enough to stop.** In $SU(2)$ choose the six staples of a link to cancel pairwise. They can be set independently using the six parallel opposite links. The conditional law is uniform on the quaternion sphere $S^3$. Rotate one staple through an angle $\epsilon$ toward a coordinate direction. In the lane convention the first-order tilt is $\beta\epsilon$ times that coordinate, of variance $1/4$. Test with $\sqrt2$ times the coordinate, which is 1-Lipschitz in Frobenius distance. Divide by the changed link displacement $\sqrt2|\epsilon|+o(|\epsilon|)$. Hence $c\ge\beta/4$ and the sufficient criterion needs $\beta<(\sqrt{37}-5)/3$, already less than $0.361$. This excludes the route using the worst single-link constant. It says nothing adverse about the large-rank results or the actual physical gap.

<a id="tool-25"></a>

## 25 · Keep a whole direction free in the rare-boundary test

[YM-GLUE8s, §§6, 9, revised by 30 December](https://github.com/ernestyalumni/mathphysics/blob/20360e4715614b1c508fd506cdbc852e027dedf4/docs/plans/yang-mills-mass-gap/notes/YM-GLUE8s-static-domination-suffices.md) · [Formalization note](https://github.com/ernestyalumni/mathphysics/blob/20360e4715614b1c508fd506cdbc852e027dedf4/docs/plans/yang-mills-mass-gap/notes/YM-GLUE8L-rare-boundary-values-lean.md) · [Tool](tools/prism-chessboard.md)

**CITED · Why this version matters.** Partition a four-dimensional torus into cells of side $L$. For a central cell, hold fixed *any subset* of its neighbors at sup distance one. For each such pinning, two good shells at distance two with the same fixed neighbors should change the central conditional law by at most $\delta$ in total variation. Call it a bad event $E$ if **any** such choice of the subset gives bad surroundings. The other input is that $k$ cells at mutual sup distance at least five are all bad with probability at most $z_0^k$. The companion reports a Lean covariance theorem with $544\delta<1$ and sufficiently small $z_0$. Its example takes $\delta=1/1088$ and $z_0=13600^{-446148000000}$. Transfer, scales and actual hypotheses remain separate. The December repair makes the good-set rule common to all tori for the one-torus certificate.

**PROVED · Source comparison.** Let $a_T(E)$ be the probability of imposing the reflected copies of $E$ on the entire five-cell grid on $T$, raised to the reciprocal number of tiles. On periodic Wilson boxes with all periods multiples of $10L$, Proposition 5 bounds this by
$$
 a_*=\left[P_{10L}(\text{all reflected }E)\exp\{\log Z((10L)^4)-p_{\rm low}(10L)^4\}\right]^{1/16}.
$$
Here $p_{\rm low}$ bounds the pressure per site from below. For the numerator two reflected slabs compose as $AA^*$. Increasing the number of pairs only decreases the corresponding Schatten norm. For the denominator the torus pressure is at least its infinite-volume limit. The source then colors displaced tiles by all $5^4$ residues, losing an exponent $1/625$.

**CHECKED · Improved exponent.** With $k$ separated centers as above, the following bound uses the ordinary periodic law and the same $a_*$.
$$
 \boxed{ P_T(\text{all }k\text{ bad})\le a_T(E)^{\alpha k}\le a_*^{\alpha k},
 \qquad
 \alpha=\begin{cases}
 1/8 &\text{all periods multiples of }10L,\\
 125/729 &\text{first three also multiples of }18L .
 \end{cases} }
$$
The second condition allows, for example, multiples of $90L$. The logarithmic cost required of the common tile drops by a factor $625\cdot125/729>107$ on this family. This is a paper calculation here, outside the reported Lean result.

1. **A strip with gaps.** Work in cells. Along a period $n$, let $S$ be the symmetric free one-cell transfer. Split the trace into tested strips of common width $w$ with $2w\mid n$ and free gaps of lengths $g$. For a tested kernel $A$, Schatten Hölder with exponent $n/w$ gives $(\operatorname{Tr}(A^*A)^{n/(2w)})^{w/n}$. Each positive gap gives $(\operatorname{Tr}S^n)^{g/n}$. Divide by the unrestricted partition function. Exactly the product of fully reflected strip probabilities to powers $w/n$ remains as an upper bound. Closed strips may share their wall. The same wall state is integrated only once. Reflection, which gives the adjoint, matters.
2. **A prism with many events.** Grid the first three directions with pitch $b=10$ or $9$. Keep lower corners of five-cell tiles in positions $0,\ldots,4$ of every transverse interval. They fit. Any two kept in the same prism have to be separated along the fourth axis. Apply the strip estimate in the first three axes to the events in each entire prism, disseminating by reflection. There are $R=\prod_{i=1}^3(n_i/b)$ prisms. Each prism product has exponent $1/R$. The last-axis intervals inside one prism have disjoint interiors, also after dissemination. Apply step 1 to these intervals with $w=5$.
3. **Remove the transverse gaps.** For a single resulting pattern, along each transverse axis $i$ there are $n_i/b$ tested strips of width five, with possibly unequal free gaps. Their fully reflected tests agree up to translation and reflection. Step 1 packs that direction at power $5/b$. The exponent on the probability of the fully packed pattern per retained event is therefore $(1/R)(5/n_4)(5/b)^3=1/\prod_i(n_i/5)$. This gives one full tile factor. Average the logarithmic bounds over all transverse shifts, or take the geometric mean if a probability vanishes. Each event was retained a fraction $(5/b)^3$ of the time.

**CITED · Comparison.** [Hadas and Peled, Lemma 3.4](https://arxiv.org/pdf/2206.01276#page=28) give a recursive chessboard estimate for aligned grids in another setting. Here the offset inside the larger grid can be arbitrary. The use of the same symmetric free transfer through every gap makes the packing step possible.

**CHECKED · Price in the lane's variables.** At fixed coupling let $m=10L$, $p$ the true limiting pressure and $\Phi_2(m)=16\log Z(m^4)-\log Z((2m)^4)$. Telescoping the pressure gives
$$
 \log Z(m^4)-pm^4=\sum_{j\ge0}\frac{\Phi_2(2^j m)}{16^{j+1}} .
$$
Thus even the ideal version of this certificate asks for
$$
 \log P_m(\text{all reflected }E)+\sum_{j\ge0}16^{-j-1}\Phi_2(2^jm)
 \le (16/\alpha)\log z_0 .
$$
Every summand in the series is nonnegative on these even tori. A violation already with the first summand rules out this certificate at the chosen $L,z_0$. A lower bound on pressure loses another $(p-p_{\rm low})m^4$. **ARGUED.** A very small disseminated probability could pay for an appreciable finite-size excess. The paper does not show this happens at physical cell size. Nor does the conclusion control an excited trace. It is a separate route to the covariance objective of §2 when the prefactors and the continuum limit can be controlled.

<a id="tool-26"></a>

## 26 · Change a prediction bound into a purity bound

[Nick Oak, btw, research, 1 January, skeleton erasure §§2–4](https://github.com/btw-research/yang-mills/blob/1146726b8dac81f48c8be7b226c6ad8696e7d2a7/notes/v-skeleton-erasure.md) · [Heat extraction §2](https://github.com/btw-research/yang-mills/blob/1146726b8dac81f48c8be7b226c6ad8696e7d2a7/notes/v-heat-factor.md) · [Credits](https://github.com/btw-research/yang-mills/blob/1146726b8dac81f48c8be7b226c6ad8696e7d2a7/NOTICE.md) · [Tool](tools/reveal-swap.md)

**PROVED · What the comparison must say.** A channel with input $X$ and output $Y$ costs at most $p$ for revelation if for **every** prior and square-integrable $B=B(X)$,
$$
 \operatorname{Var} E[B\mid Y]\le p\,\operatorname{Var} B.
$$
An independent flag that reveals the exact input with probability $p$ achieves equality. For positive row densities $F,K$ of the actual channel the optimal uniform $p$ is the supremum of
$$
 1-\int\frac{FK}{\alpha F+(1-\alpha)K}
$$
over pairs and $0<\alpha<1$. The centered binary space has dimension one. For general priors fix a bounded output test $f$ of mean zero and use duality. Pair the positive and negative parts of $u(X)=E[f\mid X]$ according to equal masses of $u_+d\mu$ and $u_-d\mu$. A pair with values $a,-b$ gets probabilities $b/(a+b),a/(a+b)$ and mixture weight $(1/a+1/b)$ times the matched mass. This decomposes the prior, keeping $u$ centered. Now $E u^2-p E f^2$ is linear on that class. Equal weights work for heat translates exchanged by an isometry. They can fail for mixtures. For sign outputs with means $31/32$ and $14/32$, equal prior gives $289/2071<1/7$ but prior $25/32$ gives $7225/40921>1/7$.

**CHECKED · A direct use on §8.** Suppose $X=(X_i)$ and $Z=(Z_j)$ have any joint law. Read each coordinate separately through independent channels of such costs $p_e$, obtaining $Y,W$. Input coordinates can overlap or be dependent. Given all the inputs the output coins must be independent, with each law determined by its own named input. Form independent masks $A,B$ on the two sets of coordinates, keeping coordinate $e$ with probability $\theta_e=1-(1-p_e)^2$. Then
$$
 \boxed{\quad S(Y,W)\ \ge\ E_{A,B} S(X_A,Z_B).\quad}
$$

To see this, compare two input laws $P,Q$ with densities $a,b$ and their mixtures $M_t=(1-t)P+tQ$. Set $J_t=\int(a-b)^2/((1-t)a+tb)$, ignoring joint zeros. The score $(a-b)/((1-t)a+tb)$ is centered and bounded at each interior $t$. Its posterior mean is the output score. Consequently $J_t$ after the channel is at most $p J_t$, exactly the value for flagged revelation. Integrate using
$$
 1-\operatorname{Aff}(P,Q)=\pi^{-1}\int_0^1\sqrt{t(1-t)}\,J_t\,dt .
$$
Pointwise the integral of the weight divided by $(1-t)a+tb$ is $\pi/[2(\sqrt a+\sqrt b)^2]$, by $t=\sin^2 u$. For side information, disintegrate both laws first and weight their conditional affinities by the geometric mean of the two side densities.

Use the two hypotheses on the doubled table, ordinary and swapped. Replace one channel at a time by flagged revelation, conditioning on the other outputs. Affinity can only decrease. The four sets of flags are independent with the same law under both hypotheses. Conditional on their values one can disclose **more** by using the union of the two masks on each side for both copies. The resulting conditional affinity is precisely the swap value on that restricted pair. This explains the square on $1-p_e$. Using the one-copy mask can be wrong. Take one fair bit on both sides and erase just the first side with retention $p$. Then $S=1-p+p^2/2$, smaller than the one-mask average $1-p/2$ when $0<p<1$.

**ARGUED · Decision.** This reduction asks for control of ordinary smaller marginal tables. Checking just the channel's variance ratio at the original prior gives no such conclusion. The binary priors can change when the other observations are given. The next method shows exactly how much room there is for erasing Wilson products.

<a id="tool-27"></a>

## 27 · Extract heat before exposing a Wilson line

[Nick Oak, btw, research, 1 January, heat extraction §§1–5](https://github.com/btw-research/yang-mills/blob/1146726b8dac81f48c8be7b226c6ad8696e7d2a7/notes/v-heat-factor.md) · [One-link estimate, §2](https://github.com/btw-research/yang-mills/blob/1146726b8dac81f48c8be7b226c6ad8696e7d2a7/notes/v-skeleton-erasure.md) · [Tool](tools/heat-product.md)

**PROVED · A uniform limit for a product.** On a connected compact positive-dimensional Lie group with bi-invariant metric let $m\asymp x\to\infty$. Take independent factors with smooth positive densities $f_i$ relative to Haar, with
$$ -D_v^2\log f_i\le A_i x |v|^2,\qquad 0<A_*\le A_i\le A^*<\infty $$
along one-parameter translations. For any deterministic interposed elements the product density differs in each fixed $C^k$ norm by $O_k(x^{-1/5})$ from
$$ H_T*\nu,\qquad T=\sum_i(A_i x)^{-1} $$
for some probability $\nu$. Here heat has generator $\Delta/2$, unlike §15. Arbitrary exteriors can change the residual measure.

1. Observe a temporary noisy location of each factor at width $r=x^{-2/5}$ with a smooth quadratic well. Its displacement has moments $O_j(r^j)$. Conditional on this location, integration by parts bounds score covariance by $(A_ix+Cr^{-2})I$. In local log coordinates the expected derivative differs from identity by $O(x^{-1/5})$ except at locations of probability $O(x^{-1/5})$. Cauchy–Schwarz with the score forces coordinate covariance at least $(1-Cx^{-1/5})(A_ix)^{-1}I$ there.
2. Subtract that isotropic part and realize the remaining covariance by a Gaussian with the original conditional mean, followed by exponentiation and translation. Keep the old draw at the exceptions. In each representation of Casimir $\lambda$, expansion to second order pays the scalar heat multiplier. The error per factor is $O((1+\lambda)^2 x^{-6/5})$ because $r^3=x^{-6/5}$ and the exceptional fraction multiplies a heat time of order $1/x$.
3. The other $m-1$ factors are essential. Integration by parts against the representation, after subtracting its mean, bounds the norm of each original Fourier matrix by $(1+\lambda/(A^* x))^{-1/2}$. The heat replacement obeys the same bound. Telescope while retaining these other factors. Their product beats every fixed inverse polynomial in $\lambda$ for sufficiently large $x$. Thus the errors sum even with derivatives and representation multiplicities. One finite convolution power need not contain any exact positive heat factor.

**PROVED · The comparison constant.** For pure heat translations on round $SU(2)=S^3$, the worst pair in §26 consists of antipodes. Heat is radially decreasing by reflection and the maximum principle. The function $2ab/(a+b)$ has nonnegative mixed derivative. Its integral thus reduces to weighted intersections of superlevel caps, smallest for opposite centers. With $E_t,O_t$ the even and odd parts under the antipodal map, the cost is
$$
 P(t)=\int O_t^2/E_t,\qquad
 \int O_t^2=\sum_{n\ {\rm odd}}(n+1)^2 e^{-tn(n+2)}.
$$
For $T\ge t>0$ the residual mixture is upstream of the common heat channel. All rows stay between positive constants. The binary integral in §26 is uniformly Lipschitz there, even as the binary prior tends to an endpoint. Thus $p\le P(t)+O_t(x^{-1/5})$ on **each** channel. No sum of approximation errors over the grid is required.

**CHECKED · A spacing for the doubled table.** On an ordinary four-dimensional periodic defining-representation SU(2) Wilson grid take straight coarse edges with every gap at least $2+\lceil 33\beta/4\rceil$ and at least four intervals per circle. Put disjoint sets of edges on the two sides of a table. In each edge hide $\lceil33\beta/4\rceil$ interior bonds. No two hidden bonds belong to a common plaquette. Given the remainder they are independent, with $A_i=6,x=\beta$ from the six normalized traces. The input for that edge consists of its fixed path links and the other links in the incident plaquettes of its hidden bonds. Now $T\ge11/8$. At $t=11/8$,
$$
 \int O_t^2<4/60+10^{-5},\qquad E_t>1-3/200-10^{-4}.
$$
Indeed $e^{33/8}>60,\ e^{11/2}>200$ by Taylor sums through order 12. The leading even correction is bounded below by $-3e^{-4t}$ from $\sin(3u)/\sin u\ge-1$. Bound the two tails by twice their first terms $16e^{-15t}$ and $25e^{-12t}$, respectively. This gives $P(t)<1/14$. For sufficiently large $\beta$ use $p=1/14$ in §26, so $\theta=27/196<1/7$. The chance that the union mask has a simple path of length $k$ from one fixed vertex is at most $8\theta(7\theta)^{k-1}$ on this degree-eight grid. The retained raw data still have their actual joint law. Disconnected components of the mask can be correlated.

**CHECKED · Why this does not close §§7–8.** Their $h\le\lambda^{-1/4}$ is at most of order $(\beta/\log\beta)^{1/8}$. At that spacing a uniform reveal cost for a product, or its letter, tends to **one**. Freeze all other links at identity. Each hidden interior bond has density proportional to $\exp(6\beta\operatorname{ReTr}U/2)$ and mean distance to identity $O(\beta^{-1/2})$ by the one-link cap integral. The product distance has mean $O(h/\sqrt\beta)$. Flip one endpoint frame by the central minus sign to get an antipodal row. The discrete net noise also tends to zero since $s\to\infty$. A hemisphere distinguishes the two rows with error tending to zero, so the binary variance ratio tends to one. Continuous dependence allows nearby exteriors if necessary. **ARGUED.** A fixed positive deletion fraction by this all-prior comparison fails at the decoding spacing. Conversely, §7 gives no decoder at the spacing where the union mask is subcritical. The source's finer single-copy analysis uses other inputs. The doubled-table estimate here uses only the six-staple bound.

<a id="tool-28"></a>

## 28 · Detect tunnelling by restricting the transfer to a wall

[Rémondière, version 1.2, §7, Proposition 3 and revision note, pp. 11–13](https://zenodo.org/records/25728166/files/switching-on-spatial-plaquettes-su2.pdf#page=11) · [Tool](tools/flux-tunnelling.md)

**PROVED · A correction that changes the test.** In three spacetime dimensions at fixed spatial side $L=2n$, $4\mid n$, the paper finds three electric-flux levels with $m_j\le C_L\exp(-c_L\sqrt\beta)$ at isotropy. The time in §20 must then grow faster than any power of $\beta$. The revised speed conjecture excludes fixed $n$ as $\beta$ grows. **CITED, then CHECKED.** The comparison at $\beta\le1.99$ in [§3](https://zenodo.org/records/25728166/files/switching-on-spatial-plaquettes-su2.pdf#page=3) concerns a **two-coupling** region $\beta/2+3b_{\rm sp}<1$ attributed to Bhattacharjee et al. On the diagonal $b_{\rm sp}=\beta$ this requires $\beta<2/7$. It does not reach isotropic coupling $1.99$.

**CHECKED · Four spacetime dimensions, fixed section.** The same obstruction applies to the purity test on a fixed **three-dimensional** periodic spatial cube. The following adaptation is mine and has no Lean verification. On $L^3$, $L=2n$ fixed as above, with defining SU(2) trace and the isotropic Wilson action, write $m_j=-\log(r_j/r_0)$ for the physical levels ordered with multiplicity. I get
$$
 m_j\le C_L e^{-c_L\sqrt\beta},\qquad 1\le j\le7,\qquad \beta\ge1.
$$

1. **The local comparison.** Work first on all spatial links. Normalize the electric convolution $K_\beta$ to preserve constants. Write $B=e^{-\beta V/2}K_\beta e^{-\beta V/2}$ with $V=\sum_{\rm spatial}(1-u_p)$. The strictly positive kernel gives a simple invariant top vector $\psi$, hence the same top on gauge invariants. At a flat connection the three commuting holonomies are conjugate into a single torus with angles $\theta_i$. A site gauge spreads each uniformly over its axis. Let $g(z)=\operatorname{arsinh}(\sqrt z/2)$, $\epsilon(k)=6-2\sum_i\cos k_i$ and sum over $k\in(2\pi/L)(\mathbb Z/L)^3$. The local Gaussian cost is
$$
 E(\theta)=2\sum_k[g(\epsilon(k))+2g(\epsilon(k+2\theta/L))].
$$
Indeed the linearized plaquette map in each color has symbol $a\mapsto d\wedge a$, $d_i=e^{\mathrm i(k_i+\eta_i)}-1$ with $\eta=0,\pm2\theta/L$. Its squared singular values off the kernel are $|d|^2$ **twice** when $d\ne0$. The two charged sums agree by momentum reversal. The one-coordinate Gaussian kernel $(2\pi)^{-1/2}\exp[-(z/4)(x^2+y^2)-(x-y)^2/2]$ has norm $e^{-g(z)}$ by a Gaussian eigenfunction for $z>0$ and convolution for $z=0$. As in §7 of the paper, $g'$ is completely monotone, being proportional to $z^{-1/2}(4+z)^{-1/2}$. Expand the heat exponentials in the resulting positive integral for $g$. The difference $E(\theta)-E(0)$ is a positive weighted sum of $1-\cos(2j\cdot\theta)$ over nonzero $j\in\mathbb Z^3$. Each weight is strictly positive from the three Bessel coefficients $I_{Lj_i}(2t)$. Only $\theta\in\pi\mathbb Z^3$ minimizes the cost.

2. **Uniformity at fixed $L$.** Take $w_i$ to be the normalized trace around one straight cycle of direction $i$ and $\chi=1_{\{|w_i|\le1/2\}}$. I claim $\limsup\|\chi B\chi\|<e^{-E(0)}\le\liminf r_0$. For the upper bound use a square partition of unity on balls of radius $\rho=\beta^{-2/5}$ with bounded overlap and derivatives $O_L(1/\rho)$. The localization error kernel is $B(U,U')$ times half the sum of squared partition differences. The electric second moment gives Schur cost $O_L(1/(\beta\rho^2))$. In exponential coordinates about the center $a$ write the face deviations as $c_a+\Lambda_a\xi+O_L(\rho^2)$. With $\delta=\beta^{-1/5}$,
$$
 V\ge(1-\delta)|c_a+\Lambda_a\xi|^2/2-O_L(\rho^4/\delta).
$$
The multiplied error tends to zero. The temporal quadratic has relative error $O_L(\rho^2)$. After scaling by $\sqrt\beta$, the Haar factor and one-link normalization give the unit Gaussian convolution constant up to $1+o_L(1)$ by the one-link Laplace integral. Extend the Gaussian majorant to all coordinates. Translating both arguments absorbs the range component of $c_a$ and the orthogonal component can only lower the norm. Along a maximizing subsequence centers have a limit. A nonflat limit costs exponentially in $\beta$. A flat limit has $|\cos\theta_i|\le1/2$, so the Gaussian norm is strictly below $e^{-E(0)}$ by compactness. For the reverse bound near identity use any fixed compactly supported approximate norm vector for the limiting Gaussian, rescale and pass to the limit first. One can use truncated oscillator ground states and increasingly broad bumps on the zero modes. This order avoids a uniform approximation at growing dimension.

3. **Make seven trials.** Conjugate by $D=\exp[\kappa\sqrt\beta(1/2-|w_i|)_+]$. Since a cycle trace changes by at most the sum of its link chords and the scaled electric chords have uniform sub-Gaussian tails, Schur gives $\|DBD^{-1}-B\|\le C_L\kappa$ for $0<\kappa\le1$. Choose it small compared with the wall-norm difference in step 2. In the eigenvector equation restricted to $\chi$, the complement has $D=1$. The bounded inverse of $r_0-\chi DBD^{-1}\chi$ on the wall gives $\|\chi D\psi\|\le C_L$. Thus $\psi$ has exponentially small norm in $|w_i|\le1/4$. Clip $4w_i$ to $[-1,1]$. Every nonempty product $f$ of these three clipped signs gives a different nontrivial character under the three commuting center flips. Its trial vector $f\psi$ is physical, has norm $1-o(1)$ and has Rayleigh loss
$$
 \frac12\iint |f(U)-f(U')|^2\,\psi(U) B(U,U')\psi(U')\,dU\,dU'.
$$
Either an endpoint lies in an inner wall, charged using $B\psi=r_0\psi$, or some $w_i$ jumps by at least $1/2$, of Schur cost $O_L(e^{-c_L\beta})$. Divide by $r_0$ and use the seven orthogonal sectors. Enlarging constants covers bounded $\beta$ by continuity.

**CHECKED · Consequence.** At any time $t>0$ the purity is at most the largest normalized weight, hence at most $(1+7e^{-tC_L e^{-c_L\sqrt\beta}})^{-1}$. For $0<b<\log2$ this forces
$$
 \tau_b(1)\ \ge\ C_L^{-1}e^{c_L\sqrt\beta}\log\!\frac7{e^b-1}.
$$
The starting bound in §20 is only $O_L(\beta)$. Even the **average** logarithmic speed over the fixed-section interpolation must eventually exceed every constant. **ARGUED.** Demand dependence on section size in any speed estimate. The compact wall separation and the Schur estimates here depend on $L$. They give no rejection of the lane's growing physical sections. The seven trials also carry nontrivial center characters, which is one reason to keep the neutral alternative in §2.

<a id="tool-29"></a>

## 29 · Break cycles before bounding a spin-network tail

[Tool](tools/spin-network-forest.md) · [Claude manuscript directed by Jesse Daniel Brown, §§1,5,8–9](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/paper/su2-gap-093/paper.pdf#page=4) · [30 December extension, Review 136, §§1,3–5](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/docs/certificate-atlas/NOTE-YM4-BOX-R136-20261230.md)

**CITED.** A corrected 31 December manuscript claims $\lambda_1/\lambda_0\le0.835$ through $\beta=0.92$ and $\le0.95$ from $0.92$ through $0.93$ on every periodic even spatial cube of side at least four. The separate note proposes the latter ratio through **0.95**. It reports $h_2\le0.0424720$ over the extra interval against a limit of $0.0425$. These are fixed-spacing candidates. They depend on small-box overlap tables, rounding allowances and iteration. The two programs share analytic inequalities. I did not run either, check the tables or certify the claims. This does not advance the lane's verified yardstick.

**PROVED · Source mechanism.** After Bessel's inequality, bound a high-state remainder by integrating $W^2\rho$, where $W$ is the spatial weight and $\rho=\sum_s|s|^2$ sums over an orthonormal spin-network basis at fixed edge labels. The manuscript's Lemma 8 bounds the density by projecting on one colour of a bipartite graph. Review 136 instead averages some character loops. For example, choose $k$ distinct links of a simple fundamental loop sharing no plaquette pairwise. Freeze the rest. On the three-dimensional slice the four staples at each link under $W^2$ give concentration at most $8\beta$. Independence and the spin-one Fourier coefficient give
$$
 \mathbb E\big[|\chi_{\frac12}(\mathrm{loop})|^2\mid\mathrm{rest}\big]
 \le 1+3\left(\frac{I_3(8\beta)}{I_1(8\beta)}\right)^k.
$$
Indeed the square decomposes into the trivial and spin-one characters. Each conditional matrix is an orthogonal matrix times a Bessel ratio. Each successive ratio increases with the argument since its integral representation is a tilted mean with derivative a variance. Repeated occurrences of a selected link invalidate the independence calculation.

**CHECKED · A stronger pointwise bound.** Let $d_e$ be the representation dimension, $D=\prod_e d_e$, $D_v=\prod_{e\ni v}d_e$, and $r_v$ the dimension of invariant tensors at $v$. Drop trivial links. If $F$ is any induced forest of vertices then
$$
 \sup\rho\ \le D^2\prod_{v\in F}r_v/D_v.
$$
Vectorize each unitary edge matrix and divide by $\sqrt{d_e}$. The two end states are maximally mixed. The product of all invariant projections has expectation $\rho/D^2$ in this tensor product of unit vectors, by the $\sqrt{d_e}$ normalization of matrix coefficients. Drop projections off the forest. This increases the expectation since the projections act on distinct endpoint factors. At a leaf, tracing over all the free ends leaves a scalar on the one remaining irreducible representation by Schur's lemma. Its value is $r_v/D_v$ by tracing once more. Remove leaves to finish.

**CHECKED · Example.** Spin one on all twelve edges of a cube gives $D=3^{12}$ and $r_v=1$ since $1\otimes1$ in spin notation contains spin one once. A colour gives $3^{12}$. Add any vertex of the other colour. The resulting star and isolated vertex give $3^9$, a factor of 27 saved. **ARGUED · Fast rejection.** Try the best of the averaged and forest bounds only on the dominant omitted sectors. For a simple cycle the forest costs $d^2$ against mean one and is sharp at identity holonomy. Independent copies multiply this loss. A uniform relative bound on growing supports needs information about the law.

<a id="tool-30"></a>

## 30 · Remove the coarse-field smearing in one blocking step

[Tool](tools/coarse-link-density.md) · [1 January, Brown project, Review 144 §§1,3,5–7](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/docs/certificate-atlas/NOTE-YM4-FULL-MEASURE-R144-20270101.md) · [map definition, VOL14-C §1](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/docs/certificate-atlas/NOTE-YM4-VOL14C-SYMMETRIC-PATH-BLOCKING-20261124.md) · [map retained in Review 128 §1](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/docs/certificate-atlas/NOTE-YM4-COULOMB-LOCALITY-20261227.md)

**CITED · The obstacle.** Block the periodic four-dimensional Wilson law in cubes of $3^4$ sites. I take even coarse sides at least four throughout. For a prescribed coarse field $C$ with all plaquette angles at most $3\cdot10^{-9}$ put a normalized ball kernel of radius $\eta$ on each coarse link. Write $Z_\eta$ for this unnormalized weighted measure, $N$ for the number of blocks and $\mathcal N$ for the closed event that every fine plaquette angle is at most $1/1300$. For $\beta\ge9^{19}$ and $e^{-10^6}\le\eta\le10^{-11}$ the note proposes
$$
 Z_\eta(\mathrm{all})\le(1+q)^N Z_\eta(\mathcal N),\qquad q=\exp[-\beta/(3\cdot10^7)].
$$
The repair shrinks the fluctuations around a bad block with strength $e^{-d/35}$ at distance $d$. Energy savings are first order in that strength. Neighboring strengths differ little, so their mismatch can be absorbed by a weighted curl estimate. The note sums over bad sets after paying the Jacobians. It leaves exact conditioning open because the kernel maximum diverges. I have not validated the source's coordinate estimates or computer-assisted inequalities. The following density calculation is separate.

**CHECKED · The seven useful variables.** Identify SU(2) with unit quaternions. For centers $x,y=x+3e_\mu$ average the path products from $x$ to $x+z$, then straight to $y+z$, then to $y$. Each offset $z\in\{-1,0,1\}^4$ has weight $1/81$. At each end independently average over all shortest monotone connectors. Call the unnormalized quaternion mean $V$ and its direction $\widehat V$. Freeze every internal link. The 27 crossing links on this face enter $V$ linearly. They are independent Haar before weighting. Other faces have disjoint crossing variables.

Group the three longitudinal offsets at each transverse position. At transverse zero, backtracks cancel and all three give the same product. At any of six transverse unit positions, change orthogonal frames so that the middle path contributes $X$ for the variable crossing link $X$. At either nonzero longitudinal offset each endpoint has two possible orders for its axial and transverse steps. One order at each end recovers the middle path by axial continuation or cancellation. Switching order contributes a left or right unit quaternion multiplication. Thus the coefficient of $X$ has the form
$$
 81M=I+\tfrac14(I+A)(I+B)+\tfrac14(I+C_1)(I+D)
$$
with orthogonal factors. For unit $u$, put $a=u+A^\top u,\ b=u+Bu$. Then $2\langle a,b\rangle=\|a+b-u\|^2-1$. Each quarter product contributes at least $-1/8$ to the quadratic form. Therefore **seven** coefficients have smallest singular value at least $(1-2/8)/81=1/108$, regardless of the internal fields. Treating the other twenty as fixed is harmless. In particular no alignment of the staples was assumed.

**CHECKED · The density.** One coordinate of uniform $S^3$ has density $2\sqrt{1-t^2}/\pi$ on $[-1,1]$ with derivative of integral norm $4/\pi<2$. Integrate by parts and multiply the seven bounds to majorize the characteristic function of $V$ by $\min(1,216/|\xi|)^7$. Fourier inversion in four real dimensions, followed by radial integration to radius one, bounds the density of $\widehat V$ with respect to probability Haar by
$$
 K=\frac{2\pi^2}{(2\pi)^4}216^4\left(\tfrac14+\tfrac13\right)\frac{2\pi^2}{4}
 =79\,361\,856 .
$$
The last factor is the conversion to probability Haar. The particular choice of the map at $V=0$ affects no integral.

**CHECKED · Exact fibers at all prescribed fields.** For a smooth test times the Wilson weight, integrate by parts on the same seven distinct variables per high-frequency face. Differentiating the angular parametrization $(t,\sqrt{1-t^2}\,\omega)$ costs at most $(1-t^2)^{-1/2}$, canceled by the Haar factor. The boundary terms vanish. Only mixed derivatives in distinct variables occur. Compactness now gives a finite constant times $\prod_f(1+|\xi_f|)^{-7}$. The constant can depend on volume, weight and test. Two frequency moments remain integrable. Joint inversion and radial integration give continuous, even $C^2$, coarse densities. For the denominator these are positive everywhere. Set internal links to one and every crossing on a face to its target. Varying the central crossing separately on every face gives a submersion there. Smooth tests determine the weak limit of the ball conditionals by uniform approximation. The continuous radial densities give zero conditional mass to any $V_f=0$ also in the limit. Thus the limit is supported on the specified fiber.

**CHECKED · Conditional transfer of Theorem F.** Assume the local repair, coordinate and error bounds of Review 144. After the repair inequality in §6 the comparison action is independent of the inner links. Conditional on the internals, each inner face kernel integrates for at most $K$. This replaces its inverse Haar ball volume. In the lower integral put $a=10^{-4}/\beta$ and let $v$ be Haar ball volume. The corresponding ratio costs at most
$$
 K\,v(\eta)/v(\min(\eta,a)).
$$
For $\eta\le\eta_0=e^{-10^6}$ this is at most the old allowance $1/v(\min(\eta_0,a))$. If $\eta\le a$ use $K v(\eta_0)<1$, and otherwise use $Kv(\eta)<1$. The outer kernel factors are matched and the local error bounds only require the upper limit on $\eta$. The same comparison therefore passes to arbitrarily small $\eta$. Since $\mathcal N$ is closed, the mass in the exact conditional law $\mu_C$ satisfies
$$
 \mu_C(\mathcal N)\ \ge\ \limsup_{\eta\downarrow0}\frac{Z_\eta(\mathcal N)}{Z_\eta(\mathrm{all})}\ \ge\ (1+q)^{-N}.
$$

**CHECKED · A conditional route to the stationary background.** Narrow the coarse angles to $10^{-10}$ and suppose the local estimates of §§2–5 of Review 144 hold. Declare a block bad if it owns a square above $1/20000$ instead of $1/2800$. For the **exact** fiber the same exterior hypotheses hold, since good blocks now have smaller angles. Every square meeting the bad set is paid for from scratch. The saving per bad block is at least $1-\cos(1/20000)>1.24\cdot10^{-9}$. In §5 the mean errors vanish at $\eta=0$ and the residual corner and boundary allowance per bad block is at most
$$
 [54(3/4)e^{1/35}(2.41\cdot10^7)+864(5.5)]\,10^{-20}<1.1\cdot10^{-11}.
$$
This is the place to check the dependence on the changed threshold. The other costs are charged to good-square action and use only its old upper bound. The repaired field has the same prescribed averages since all retained residuals vanish and the erased ones are set to zero.

The exact fiber is nonempty by the constant-on-each-face construction. A minimizing sequence for the action among fields with nonzero means must eventually have no bad block, since otherwise the repair decreases the action by a fixed positive amount. On this closed angle set the means are bounded away from zero by the path comparison in [VOL14-C §4](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/docs/certificate-atlas/NOTE-YM4-VOL14C-SYMMETRIC-PATH-BLOCKING-20261124.md). Compactness gives a constrained minimizer. The face derivative is onto here, either by the small-angle estimate of [Review 137 §1](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/docs/certificate-atlas/NOTE-YM4-SMALL-FIELDS-R137-20261230.md) or by varying the central crossing. Its tangent image projects invertibly onto the target tangent plane because the central path and the mean make an acute angle. Thus the minimizer is stationary.

**ARGUED · What this would buy.** Under those estimates plus [Review 143, Theorem E](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/docs/certificate-atlas/NOTE-YM4-NEARLY-FLAT-FIELDS-R143-20270101.md) and the chart and density identification in [Review 140 §1](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/docs/certificate-atlas/NOTE-YM4-LINKS-AND-SQUARES-R140-20261231.md), the image of the convex cutoff $\Omega$ modulo gauge transformations fixed at the block centers contains $\mathcal N$ on that fiber. For gauge-invariant observables the full exact law then differs in total variation from its restriction normalized on that image by at most $1-(1+q)^{-N}$. This connects two conditional calculations at one step under stated hypotheses. It gives no volume-uniform total variation estimate. The per-block log cost is at most $\log(1+q)$.

**ARGUED · Fast rejection.** First check whether a proposed blocking rule really uses independent equally weighted shortest connectors. Then inspect whether the repaired integrand still sees an inner crossing outside its ball kernel. Either failure invalidates this use of the bound. A per-block pressure error can also be useless for $h_D$, which takes a difference of extensive log partition functions. The all-flat coarse restriction, iteration of the induced action and cancellation in the two geometries remain open.

<a id="priorities"></a>

## What I would try

**ARGUED · Ten tools, in this order.** The first six address the missing estimate. One addresses a single blocking step. One addresses a covariance alternative. The last two change what we could do with an estimate. The other twenty are ingredients, diagnostics or lower-priority transfers.

1. **§17 with §23, then §15.** Set $b=\log(16/15)$ for the rectangular propagation question, $b=0.01$ for the existing lane. Test the ordinary conditional prediction gain first. Check whether the weighted Hessian term permits replacing part of the noise integral by the direct curvature bound in §23. A lower bound $I(X;Y)>b/2$ on any coarse data ends that attempt on that box. Keep the exact tilted expression alive. In the latter, a lower bound on any union of noise intervals costs no cancellation. To reject a fixed physical multiplier $r$ as a cofinal witness one must fail at **all sufficiently late cutoffs** for that $r$.
2. **§7 with §8.** In parallel as mathematics, seek an upper bound for the complete swap deficit of the sparse records. Start with the sign tests and exact letter erasures. For separate decoding error $\varepsilon$ on the *joint law*, budget $\arccos(1-\varepsilon)$ before spending the rest of $\arccos(e^{-b/4})$ on the records. There is no reason to pay for the ambient number of letters in this conversion. The cost of learning their joint law remains. Use the rectangular argument in §8. Test any claimed saving against the number of letters in the whole collar.
3. **§20.** Compare the integrated change in the crossing time with the explicit logarithmic budget on a fixed section. Keep the two negative logarithmic corrections in the sufficient bound. A universal speed bound at fixed spatial size fails by §28. Keep $n$ growing with the cutoff.
4. **§30.** Audit the dependence of the repair on the angle threshold. Compare the exact constrained minimizer with the convex chart. The first target is a conditional statement for one step on very flat coarse fields. Then ask for a bound on a local change of boundary conditions whose cost is independent of the untouched volume.
5. **§25.** For the separate covariance route use the reflected bad-event probability and the first pressure correction as a rejection test. The one-box influence requirement includes partially fixed neighbor cells.
6. **§5 and §2.** Check which shapes and times in the continuum interface can use the less restrictive purity threshold. Separately, check whether the selected phase is covered by the continuity and support assertions for all the separated four-insertion words. A successful neutral-seed argument may avoid paying for the lowest charged levels altogether. Neither downstream theorem supplies its seed.

**CHECKED · Bottom line.** The force calculation on the rectangle uses no geometric extension. The decoding comparison sharpens a December estimate. Neither provides a cutoff-uniform bound at fixed physical $r$. I found no basis for advancing the lane's proved endpoint or for treating the Clay problem as settled.

## Nearby claims and why they did not change the priority

* **CITED.** Bhattacharjee et al., [31 December v2, Theorem 13.29 and Remark 13.30](https://www.alphaxiv.org/abs/2612.proof-yang-mills-mass-gap-r4-two-finite-tori.pdf#page=128), give $h_T\le1/24$ at $T=\lfloor d_kt_1\rfloor$ as a sufficient condition on the released construction, for **all** large volume indices $p$ and then all $k\ge k_0(p)$. Their [Theorem 18.25, p. 355](https://www.alphaxiv.org/abs/2612.proof-yang-mills-mass-gap-r4-two-finite-tori.pdf#page=355) gives an alternative comparison with the excitation count of a reference gas, at **every** energy with multiplicities. See also the [version record](https://github.com/anaxia-research/4Y-M/blob/fe2b9ee15fe1b00a2c1e48d6430b11661de132a4/README.md#papers). **CHECKED.** The claimed implication still takes an upper estimate as input. A few measured masses cannot bound the whole counting function. The repeated limit, allowed subsequences and coupling choice must be compared before exchanging this threshold with either of ours. The paper cites OpenAI's construction. I found no explicit AI assistance disclosure in its text.
* **CITED.** [Whitford-Pollard, release r38, U10–U12, p. 11](https://hexagonmath.org/2612.07155v1) uses the largest coupling giving a specified box test at most $1/45$ and reports increasing couplings, a gap and an area law in those units. The text leaves divergence of those couplings open. **ARGUED.** The change of units is a serious alternative question. Matching that length to the asymptotically free scale and producing finite-energy local excitations remain essential.
* **CITED.** The [small twisted two-torus theorem](https://hexagonmath.org/2612.11698v1) assumes five inputs and Hypothesis R on compatible construction choices. [Rémondière's flux calculation](https://zenodo.org/records/25866534) freezes a lateral wall. [The quantum-deformed model](https://arxiv.org/abs/2612.49944) separates a leading gas result from hypotheses for the field theory. **ARGUED.** None gives the required untwisted periodic marginal.
* **CITED.** The [Hamiltonian bootstrap](https://arxiv.org/abs/2612.42170) reports **upper** bounds on the gap in its $2+1$ dimensional gauge examples. The [Wilson flow convergence theorem](https://arxiv.org/abs/2612.48297) assumes smooth continuum solutions. **ARGUED.** They do not rule out extra light states on the rough four-dimensional ensembles.
* **CHECKED.** [Goel's one-component gap paper](https://hexagonmath.org/2612.10136v1) reappears on 28 December. The [earlier deposit](https://doi.org/10.5281/zenodo.25684615) and the 27 December scan §5 already give the sign argument. The ferromagnetic spin premise still matters. I retained the dated release in the queue without counting it as another tool.

* **CITED.** Three further releases by Rémondière concern the distinction between pinned and typical walls. [Pinning, 30 December](https://doi.org/10.5281/zenodo.25814327) gives an all-coupling comparison on a thin strip and on special wall data. [Elastic walls, 30 December](https://doi.org/10.5281/zenodo.25808662) reports monotonicity for releasing whole median walls on side two but a possible sign reversal for four transverse links. [Flux stiffness, 1 January](https://doi.org/10.5281/zenodo.25870211) bounds the response to a prescribed holonomy in strong coupling or thin geometries. **ARGUED.** A maximum density at alignment does not control the integral of the squared density against its marginal. Test this distinction before using any of these bounds in the periodic trace.

<a id="ledger"></a>

## How to read the source ledger

**CHECKED · Unit and dates.** I used a dated public appearance or revision. On arXiv this means a new ID announced in the release window, including the holiday backlog. Elsewhere I used dated listings, UTC registration of a version, issue submission or a repository change. The date on a repository row can be the last in-window snapshot of that repository. It need not be the day the individual file was first added. A DOI can register an older result. The unit screened is a candidate manuscript, preprint, substantial mathematical note or research submission. A screen may use only the title, abstract, source metadata or opening text with searches for disclosures. The numbered sections above are the close mathematical reads. There is no claim of reading every proof in the ledger.

**CHECKED · arXiv.** The [holiday schedule](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/) and [lists](work/ar-lists.tsv) give **9,743** distinct new IDs, 2612.41458 through 2612.51200 inclusive. I checked [math](https://arxiv.org/list/math/recent), [math-ph](https://arxiv.org/list/math-ph/recent), [hep-lat](https://arxiv.org/list/hep-lat/recent), [hep-th](https://arxiv.org/list/hep-th/recent), the other two high-energy archives, both nuclear archives, condensed matter, quantum physics, relativity, nonlinear science, physics, astrophysics, statistics, computing, quantitative biology, quantitative finance, economics and electrical engineering. The contiguous ID runs ending 45394, 47191, 49160 and 51200 give 3,937, 1,797, 1,969 and 2,040 items respectively. A later cross-list can give a different display date. I did not add replacement-only IDs. Screening exclusions and merged versions account for differences from the retained counts below.

**CHECKED · Disclosure evidence.** [PostCutoff](https://postcutoff.com/) helped locate acknowledgments. A disclosure index alone misses papers. [Li and Sun, pp. 2–3](https://arxiv.org/pdf/2612.45232#page=2) credit AI for the change of direction and technical steps in a geometry problem. [The matching exposition, §12](https://arxiv.org/pdf/2612.48720#page=67) credits models for understanding and exposition. These are different contributions. I retained [a graph paper with figure help](https://arxiv.org/pdf/2612.45471#page=19) despite its authors' narrower negative statement about the mathematical argument. I set aside access grants alone, including [2612.47943](https://arxiv.org/abs/2612.47943). I excluded papers concerned solely with AI. A paper can address a mathematical question about circuits or complexity and separately disclose assistance.

**CHECKED · Other lab-related artifacts.** In the MIT-associated accounts I separated a [Lean contest](https://github.com/AndrewVSutherland2/FLTspeedrun), a [readable edition of formal statements](https://github.com/AndrewVSutherland2/alpoge-anon-claude) and [certificate software](https://github.com/AndrewVSutherland2/OneShotFastECPP) from new research papers. The readable edition distinguishes editorial summaries from author claims. A new readable edition by itself does not make all those theorems new. The author search was opportunistic. An institutional roster cannot be recovered from author names alone.

**CHECKED · The end of a paper matters.** For 7,120 arXiv IDs I attempted text extraction or retrieval beyond metadata. I obtained text for 7,092, including [one HTML fallback](https://arxiv.org/html/2612.45523v1) after a PDF reader failure. There were 26 unsuccessful fetches and two scope exclusions in that pass. I revisited the long documents. For instance [2612.51146](https://arxiv.org/pdf/2612.51146#page=632) has evidence on p. 632. A negative statement about creating the mathematical ideas can coexist with assistance in revising the draft, as on [p. 63 of 2612.49001](https://arxiv.org/pdf/2612.49001#page=63). The [Jane Street workshop volume](https://arxiv.org/pdf/2612.50916#page=2) has **13 mathematical contributions**. I split its one ID into 13 page links and checked the [disclosure pages](work/jane.tsv) individually. I excluded the two prefaces. [Papers With Lean](https://paperswithlean.com/) provided additional repository leads. A Lean file by itself gives no AI attribution. I kept research that uses machine learning to answer a separate question when the paper also gives evidence of AI assistance. Examples include [adaptive multigrid for lattice QCD, p. 18](https://arxiv.org/pdf/2612.46641#page=18) and [control of entangled states, p. 7](https://arxiv.org/pdf/2612.50416#page=7).

**CHECKED · Mathematical archives.** I followed 101 [Hexagon listing pages](https://hexagonmath.org/search). The 4,822 distinct candidate records included 499 later versions. The site labeled 3,173 primarily AI, 1,596 mixed and 53 primarily human. The [text pass](work/sources/hx-reads.jsonl) covered all 53 of the last group and 19 others. On [MathPreprints](https://mathpreprints.org/u/davegoel/) all 200 selected manuscripts gave text evidence, including 39 for which I had to follow an alternate publication link and seven whose disclosures I recovered by extending the page limit. I joined their Hexagon and DOI appearances when identified. In [World Research State](https://worldresearchstate.com/research/browse/2026-12/) I checked 507 eligible texts, 212 from 28 December and 295 from 30 December. I found no affirmative assistance statement in these. The January browse URL returned 404. I did not infer authorship from publication speed.

**CHECKED · Other archives.** The [AIRR catalogue](https://airr.science/catalog.json) had 1,156 in-window research records, 821 first versions and 335 revisions, each with the assistance flag set. Some statements emphasize screening and some describe production in detail. I used the explicit assistance field, with the extent of work open to review. The [aiXiv public export](https://aixiv.online/api/v1/corpus.jsonl) gave 2,805 date hits after the initial scope check. The [crosswalk](work/ax-links.tsv) joins 2,190 of these to arXiv, Hexagon and Zenodo source IDs. Sixteen more pointed to the OpenAI collection already listed. A second subject filter set aside five entries. I screened 590 eligible native records and four Figshare pointers, checking individual records for missing role labels. The [Is It Solved journal](https://isitsolved.com/journal?kind=paper) supplied 85 dated entries marked as papers. A revision link may point to its older series ID.

**CHECKED · Formal proofs and physical problems.** The [Palomar 2026 index](https://data.palomar-registry.org/browse/2026.json) returned no record dated 28–31 December in this snapshot. The [January index](https://data.palomar-registry.org/browse/2027.json) gave 289 entries for 1 January. In each of the 288 eligible projects I found an agent method in the pinned [formalization metadata](work/formal-evidence.json). A registry review alone would have been insufficient. I include formalizations of older results as new contributions when so registered. On [Physics Commons](https://github.com/OpenRSI-Foundation/physics-commons), the 4,664 selected catalogue records were supplemented from 7,823 distinct issue records including reviews. I added 453 otherwise missing submissions before the subject and paper filters. The [crosswalk](work/commons-coverage.tsv) gives both the discussion and the reported paper source where available. I used author-side fields for credit. Review comments and a positive verdict do not establish that a submission is correct.

**CHECKED · Rollover.** On the late recheck after midnight Eastern, I followed eight more Hexagon result pages into the overlap with the saved set. The later items I saw were dated 2 January. Rechecking AIRR and World Research State also added no in-window entry. Late indexing can still change these results.

**CHECKED · Registrations.** I searched [DataCite](https://api.datacite.org/dois) in UTC registration windows. [602 responses](work/dc-pages.tsv) gave 125,866 distinct registrations. I subdivided intervals where the service timed out, returned 503 or gave inconsistent counts, down to half hours in the recovery pass. The [recovery log](work/dcgap.log) gives expected and observed sizes. Independent queries can overlap and the index changes. Of 21,741 candidates after initial filtering, taking the latest in-window member by explicit parent DOI gave 17,795 records, 16,544 at Zenodo. A DOI for a collection can point to several separate papers. I split identifiable bundles, kept author and series metadata, and preferred direct paper links for split records.

**CHECKED · Further text.** The [supplemental retrievals](work/sources/extra-reads.jsonl) included 139 alphaXiv and 137 Figshare records, some with multiple documents. I obtained 266 texts and had one scope exclusion. One further document initially failed retrieval. The larger download succeeded but gave no extractable text. Some records had no PDF link. The sample of ResearchGate links gave HTTP 403, as did the Humanities Commons and Valency checks. I retained usable metadata. These checks do not guarantee coverage within those portals.

**CHECKED · Repository coverage.** I combined author and organization lookups, previous reading lists, links from current catalogues and public repository searches, including broad terms for mathematics, AI-assisted proofs, Lean, named problems and Yang–Mills. [Discovery list](work/all-repos.tsv) and [project snapshots](work/projects.tsv). I attempted histories of 11,245 projects. I recovered 10,257 heads with in-window commits. Sixty-four project rows retained an error, including 28 without a usable head. A revision date, a push and a publication can differ. Search indexing, forks, renamed projects, changed defaults and private branches limit coverage.

**CHECKED · File coverage.** The short history and comparison interfaces can stop at 80 commits and 300 paths. I tried [longer comparisons](work/long-histories.tsv) for 371 projects, obtaining 299, finding no earlier head for 39 and failing on 33. For large first snapshots I added recursive trees and read the name indexes of public archives. Of 361 [archive indexes](work/initial-index.tsv) tried, 268 were within the download limit and supplied another 3,705 paths. Five alternative CDN lookups failed. The [directory pass](work/web-names.tsv) covered all 93 oversized projects. I later obtained recursive listings for all 93. Of 314 recursive listings overall, four were truncated. I used [root-level indexes](work/toprecover.log) and [selected subdirectories](work/subdirs.log) to supplement them. Parts of these trees and other comparisons may still be missing.

**CHECKED · Text versus paths.** Of 220,161 inspected paths, including project descriptions, source files and supplements, 187,784 returned usable text. I set aside 30,466 fragments, with 1,162 fetch failures, 572 scope exclusions and 177 empty extractions. Of 16,937 PDF paths I got text from 16,632. The usual PDF disclosure pass inspected up to 200 pages here and 240 in the deposit survey. [A larger GitHub pass](work/ghrepair.log) recovered 31 additional PDFs and extended 105 long texts. These counts include support material, duplicate formats and projects subsequently set aside. Only candidate papers enter the table.

**CHECKED · Examples of judgment calls.** I screened 150 PDFs in the [Boundless Research snapshot](https://github.com/BoundlessResearch/OpenProblems/tree/f18d4452e584b13d663cf01d41b7eb6197bc8065/preprints) for eligibility, including 142 with in-window dates in the folder names. I did not count the invitation to use agents as proof of assistance. I removed a repository-wide attribution where the [README](https://github.com/eliottcassidy2000/proven-conjectures/blob/1b7eaca34068d8ff22bba4422a506298b9951ce4/README.md) was crediting an external collection. In [Oak's notebook](https://github.com/btw-research/yang-mills/blob/1146726b8dac81f48c8be7b226c6ad8696e7d2a7/NOTICE.md) the credit covers research, checks and writing. I inspected all 1,503 research note texts in that public snapshot, distinguishing the [chronology](https://github.com/btw-research/yang-mills/blob/1146726b8dac81f48c8be7b226c6ad8696e7d2a7/HISTORY.md) of the work from the date of the release. The [note index](work/oak-notes.tsv) gives the file ID, the corresponding reading ID where retained, path, title and pinned link. The flags do not certify correctness or priority.

**CHECKED · Attribution and missing articles.** I screened the [15 in-window research notes](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/78ee3638fd6da52f8c8688ec61c4dd19a9d06d43/docs/certificate-atlas) numbered 130–144 as manuscripts. Each carries an AI credit. At [Yang-Guang Yang's first Millennium volume](https://github.com/yangyangguang1991-tech/millennium-prize-problems-and-related-studies-01/tree/e20dc812d7951ab7a2b2f21cd45b3be0e8471e07) I used the publication index to supply paths missing from a truncated listing. I recovered text for the 381 article PDFs and all 19 accompanying PDFs, including five extracts. I found apparent disclosures that actually credited earlier papers in articles 44, 153 and 380. I did not transfer the explicit attribution from a different volume to these articles.

**CHECKED · Reading across languages.** The Japanese author descriptions of [this first collection](https://doi.org/10.5281/zenodo.25780623) and [its continuation](https://doi.org/10.5281/zenodo.25780651) credit generative AI for both calculations and writing. I used all 164 indexed filenames, omitting five overview, commentary, index or reference items. I used the deposit's titles even for files beyond the text pass. Two Chinese records on [spherical energies and vortices](https://doi.org/10.5281/zenodo.25716929) and [type-II vortices](https://doi.org/10.5281/zenodo.25836271) explicitly credit AI for derivation, programming, drafting and cross-checking. The container metadata endpoints failed, so I read the public ZIP indexes. The [31 volume links](work/zip-volumes.tsv) give the two downloadable archives. The fragment after the hash identifies the PDF inside each archive. A browser may download the whole ZIP. Two introductions are excluded. Examples with individual disclosures include a [Chinese continued-fraction paper](https://doi.org/10.5281/zenodo.25839233) and [a Spanish series](https://doi.org/10.5281/zenodo.25780580).

**CHECKED · Versions.** I used normalized titles, matching links, explicit IDs, the [companion file crosswalk](work/companions.tsv), duplicate publication paths and [a further title comparison](work/versionlinks.tsv). A title ending in an author name or missing a subtitle is a common failure mode. I checked the [reading lists for 22–27 December](work/prior-matches.tsv) for title overlaps. For [132 comparisons](work/editions.tsv) between GitHub files in comparable formats, I compared multisets of consecutive four-word sequences, with PDFs read to page 250. At least 20 additions or at least 20 losses counted as a revision. This classified 109 as revisions and 22 as near matches. One comparison failed. Changed pagination and typesetting can trigger this heuristic. It supplies no mathematical novelty test. Comparable recent GitHub matches without evidence of change were generally withheld. Dated releases at other venues can still be retained. The lookback does not catch all older versions.

**CHECKED · Reading list order.** The first 57 rows are the OpenAI map additions. Next come the fluids paper, numerical audit and four Glazer manuscripts. The next ten are third-party records whose creator fields mention OpenAI or Anthropic. A model credit in a byline does not establish institutional authorship. Remaining items are grouped by primary venue after joining known duplicates. Some links go to a discussion or public record giving the paper location. The [evidence table](work/ai-evidence.tsv) runs in the same order with ID, source, date, credit basis, flags and link. The [project credits](work/project-credit.tsv) point to the pinned attribution texts.

**ARGUED · Inclusion boundary.** I used the broad meaning of assistance, including exploration, proof writing, computation, checking, exposition, translation and editing. I treated preprints, research submissions, substantial mathematical notes and separately identifiable formalizations as eligible. I excluded work solely about AI and tried to retain mathematics that uses AI to solve a separate problem. Borderline cases include approximation theory and the dynamics of learning. I did not assign credit simply because a work discusses an AI theorem, uses Lean, or has an unusually short production time.

**CHECKED · Evidence strength.** A page number gives a place to check in a document, generally counting from the first PDF page. A metadata field or an author-selected category is evidence of attribution, without a check on the extent of participation. A project README, series README, collection statement or notebook notice is an inference for that individual item. I checked the initially ambiguous bylines and abstract credits separately, including cases where the author expressly reported no disclosed AI tools. The evidence column records this distinction so the next reader can check it. Some archives report assistance at catalogue level. The queue is a discovery list and makes no recommendation about correctness. Disclosure searches can miss other languages, image-only text, unindexed work and unstated assistance. They can misclassify an attribution to a cited paper. Grouping can join distinct works or leave separate versions. **Completeness beyond the observable records is unverified.**

**CHECKED · Zenodo coverage.** I prioritized unclear authorship, gauge theory, other transferable methods and multiple-paper deposits. Among 11,075 selected landing records, 7 were unavailable and 929 yielded no eligible PDF link. Metadata and explicit archive attributions were also used outside that text pass. The [deposit ledger](work/sources/zen-landing.jsonl) lists 12,704 candidate file links after the recovery pass. There were 12,557 usable extractions, 33 unsuccessful fetches, 86 beyond the per-record text limit, 22 with empty text, five scope exclusions and one PDF open failure. Of the 86 over the limit, 80 were indexed from the Japanese collections above and six were in an older deposit with a subsequent release. The usual limit was 42 attachments per record. The [extended pass](work/zen-recovery.log) recovered 78 attachments and extended 130 long reads beyond the ordinary page budget, with a ceiling of 2,100 pages. Its 45 positive file signals include repeated material. All these numbers concern links and documents, before paper grouping.

**CHECKED · How to audit the counts.** [Appearances](work/appearances.tsv) are candidates before final exclusions and merges. Each surviving group in [screened](work/screened.tsv) is charged once to its preferred source. The table has the same order and counts as [totals](work/totals.tsv). [Aliases](work/aliases.tsv) gives the representative ID first and the other ID second. [Unresolved](work/unresolved.tsv) is a review subset of 12,687 items outside the AI queue. It includes relevant records without an affirmative disclosure. No inference of human-only authorship follows. G and M are overlapping search flags for gauge and related topics, and for methods such as mixing, estimates or propagation. They are screening aids. [Retrieval log](work/requests.log) and [count log](work/stats.log).

| Source | Appearances | Screened | AI queue | G | M |
|---|---:|---:|---:|---:|---:|
| OpenAI | 57 | 57 | 57 | 0 | 0 |
| Glazer | 6 | 6 | 4 | 0 | 0 |
| arXiv | 9,739 | 9,728 | 3,188 | 187 | 1,398 |
| Hexagon | 4,822 | 4,789 | 4,714 | 76 | 533 |
| MathPreprints | 200 | 148 | 148 | 3 | 22 |
| AIRR | 1,156 | 1,154 | 1,154 | 33 | 312 |
| Is It Solved | 85 | 85 | 85 | 0 | 3 |
| Zenodo | 16,278 | 14,785 | 9,098 | 449 | 1,534 |
| Zenodo papers | 1,477 | 1,163 | 402 | 44 | 63 |
| DataCite | 1,251 | 1,008 | 99 | 27 | 98 |
| Physics Commons | 4,707 | 4,677 | 4,646 | 143 | 484 |
| aiXiv | 2,784 | 446 | 445 | 2 | 14 |
| GitHub | 31,197 | 22,494 | 18,040 | 912 | 1,901 |
| WRS | 507 | 507 | 0 | 7 | 70 |
| Palomar | 288 | 275 | 275 | 2 | 12 |
| **Total** | **74,554** | **61,322** | **42,355** | **1,885** | **6,444** |

**CHECKED · Five dates.** The [reading list](work/ai-papers.tsv) contains **42,355** rows. Of these, 9,893 carry collection, series or project-level evidence and 32,462 have another attribution basis. The dates below follow the release, registration and repository conventions above. They are unsuitable for measuring daily production.

| 28 Dec | 29 Dec | 30 Dec | 31 Dec | 1 Jan |
|---:|---:|---:|---:|---:|
| 4,983 | 7,535 | 7,248 | 8,913 | 13,676 |

RESULT: 61,322 candidate papers screened, 30 tools taught, 10 I would try on Yang–Mills.

# Phase T · Does the December 7 Alpöge work change the Yang–Mills attack?

**Keep the SU(2) Wilson program. I would rebuild neither its mathematics nor its Lean infrastructure around either release.** The four-sphere paper has a genuine mechanism for exponential decay. It pins a spinor whose coupling already controls the connection. The missing Yang–Mills estimate must explain how a positive mass scale arises in the pure gauge measure with no such field. The arithmetic release specifies precise targets but supplies neither the proofs nor an arithmetic representation of a Wilson quantity. I would borrow one working habit from the topology paper and spend no new proof or check slot on these releases. [Full four-sphere account, §§20.1–20.3][pinned] · [Arithmetic statements][abc]

## What the monopole argument can carry

The proposed topological contradiction compares two computations of a signed degree under the hypothesis that a constructed homotopy sphere is diffeomorphic to the standard sphere. It counts perturbed solutions modulo gauge on prescribed bundles. Its group is $Sp(1)^2\times U(1)^2$, with two choices of spinor representation. The quartic bound on the moment map in Proposition 3.3 feeds a maximum principle for the spinor and the self-dual curvature. Passing from the degree to a quantum expectation would require weights for the configurations away from those solutions as well. [Outline, §§3–6, especially Remark 6.6][outline]

**Annular decay.** Section 8 allows bounded jets of the residuals $F^+-t\mu(\Phi)$ and $D^*D\Phi$ at a specified background scale. Lemma 8.4 is more portable still. It applies to a smooth connection with small curvature on the collars, without a monopole equation. It bounds the distance of a signed Chern–Weil integral from $8\pi^2\mathbb Z$ for each $Sp(1)$ factor. In Proposition 8.6(c), small energy forces the nearby integer to be zero. The identity $|F|^2=2|F^+|^2-\mathrm{cw}$ then bounds the interior energy **because the background controls $F^+$**. Iteration gives a power of the ratio of annular radii. Proposition 8.8 uses this control for compactness modulo gauge and quantized bubble loss. [Full account, §§8.1–8.3, pp. 62–68][annuli]

Here is a direct test of dropping the residual hypothesis. In a flat four-dimensional annulus put a smooth connection in one Cartan direction $H$ of $\mathfrak{su}(2)$. In a ball inside the annulus take

$$
A_{\rho}(x)=\varepsilon H\,\rho^{-1} f((x-x_0)/\rho)\,dx^1 ,
$$

with $f$ smooth, compactly supported, and varying in a direction transverse to $x^1$. Its curvature is $dA_\rho$. Every term contains $dx^1$, so $F_\rho\wedge F_\rho=0$, and the connection vanishes on both collars. Its energy is $c_f\varepsilon^2>0$, independent of $\rho$ by four-dimensional scaling, and can be put below any positive threshold. Yet $\|F_\rho^+\|_\infty$ grows as $\varepsilon\rho^{-2}$. With $\Phi=0$ this is precisely the uncontrolled residual. On the lattice, changing a single interior link from $1$ to $\operatorname{diag}(e^{i\alpha},e^{-i\alpha})$ likewise keeps the collars flat and costs $6\beta(1-\cos\alpha)$ in Wilson action, from its six incident plaquettes. These examples isolate the missing hypothesis. Their weight as the cutoff is removed is a separate question.

**Exponential decay near the seed.** Lemma 20.2 gives $|\mathrm{cl}(a)\Phi_0|\ge |a|$ on the chosen slice. Definition 20.3 introduces a pinning profile $\lambda\ge1$. Lemmas 20.8–20.9 turn the resulting coercive quadratic terms into decay in the geometric depth of a solution close to the seed. To test a global parallel framing on a flat periodic Wilson lattice of side $D$, use a trivial spin background. Set all links to the identity except in one direction, where they equal $u=\operatorname{diag}(e^{i\pi/(2D)},e^{-i\pi/(2D)})$. Every plaquette is the identity. The holonomy $u^D=\operatorname{diag}(i,-i)$ in one $Sp(1)$ factor is noncentral. A parallel spinor with the paper’s central stabilizer would require this holonomy to fix it. Thus such a framing would miss even zero-action configurations. An auxiliary-field method would have to integrate its framing choices and fluctuations back to the original Wilson law with quantitative control. [Full account, pp. 169–175][pinned]

One can test a proposed restriction on the quantity the team needs. At the same coupling on periodic tori of lattice sides $D$ and $2D$, its pressure observable is $\Phi_2=16\log Z(D^4)-\log Z((2D)^4)$. Let $p_X>0$ be the Wilson probability of a proposed good event on torus $X$. Its restricted integral is $Z_G(X)=p_X Z(X)$. Writing $\Phi_G$ for the same pressure difference with $Z_G$ gives

$$
\Phi_2=\Phi_G-16\log p_{D^4}+\log p_{(2D)^4}.
$$

For instance, $\Phi_G\le 1/100-\eta$ and $p_{D^4}\ge e^{-\eta/16}$ would suffice, since $\log p_{(2D)^4}\le0$. A sharper argument could exploit cancellation between the two probabilities. The paper supplies no estimate of either kind. I agree with Luna’s transfer verdict, with the qualification that Lemma 8.4 itself applies off shell and §8 treats bounded residuals. The lane already has a flat lattice hole-filling estimate and a comparison with a different monopole construction. [Luna’s reading][luna] · [Flat lattice response, §§1–3][flat] · [Row 2222 reading][earlier]

## Arithmetic, Lean and division of work

I checked the theorem declarations in all 41 arithmetic files. Each has one theorem, exactly `theorem statement : Statement := sorry`. There is substantive specification work. For example, the number-field abc file defines the normalized height and radical, the Roth file states an explicit approximation threshold, and the Skolem positivity file includes a decision statement for simple integer linear recurrences. Even granting those statements, one would need an identified Wilson quantity in their domain and an error bound for the physical trace. A Chern number or a representation label can be integral while an entire neutral sector at that label has continuously varying weights. The released files supply no construction of the announced absolute shtukas. The earlier RH review’s trigger R7 still calls for an integral model of a relevant quantity **and** an independently derived archimedean size bound. [Number-field abc][abcfields] · [Effective Roth][roth] · [Skolem positivity][skolem] · [Rows 1481, 1482, 1486 and the check in 1487][rh]

For the exotic sphere I inspected the clean source checkout at `5845c7a2c1838138f1b73a862cb7225736977f77`. The public theorem concludes the smooth four-manifold existence statement via `Fact.out`. A `Fact P` instance contains a proof of $P$. What matters is which proof the elaborator selected and what it depends on. In `ThinTubeGaugeDegree.lean` the instance has four explicit inputs covering vanishing on the sphere, reduction to geometry and degree, existence of a thin-tube family, and nonvanishing there. The final assembly file requests those instances by typeclass search. A traversal of the written imports from `ExoticFourSphere.lean` reached all 6,421 project Lean files. A whole-word source scan found zero occurrences of `sorry`, `admit`, `sorryAx`, `axiom` or `native_decide` in those files. **The transitive axiom set of the elaborated theorem is unverified here.** I did no pinned build or `#print axioms` replay. The checkout specifies Lean 4.33.1 and mathlib `0df444a360ea`. The posting topologists explicitly reserve judgment about the documents. The routing decision would be the same even if the topology theorem were fully certified. [Public theorem][top] · [Four inputs][four] · [Instance assembly][assembly] · [Posters’ account][posters]

One small Lean lemma has a field-independent statement. `HoleFillingIteration.le_pow_mul_of_le_mul_add_sq` takes a one-step bound $I(\theta r)\le\kappa I(r)+Br^2$ and iterates it under explicit coefficient hypotheses. Its proof is ordinary induction. Its decisive argument for a Wilson application would be the hypothesis named `hstep`. I would reuse this proof once there is a Wilson estimate of that form. Porting the geometric library or checking the sphere headline now would consume a machine without testing that hypothesis. [Lean iteration][iteration]

The habit I would borrow is visible in outline §7. It lists what each representation must do and tests smaller choices against those jobs. For Yang–Mills, the team can design an observable, block map or test inequality that way. The Wilson action and gauge group are fixed inputs. For each proposed inequality, name the term in the action that produces its sign, and exhibit a comparison model in which that step breaks. The released sources document the resulting proof structure. They provide little evidence about the private model’s discovery procedure or its cost. [Outline, §7][requirements] · [Existing team gate, Q5][q5]

## The attack I would keep

**Aim for one nontrivial pure SU(2) theory on $\mathbb R^4$ and its physical Hamiltonian.** Jaffe and Witten ask for every compact simple gauge group. They specify local operators corresponding to gauge-invariant curvature polynomials and covariant derivatives, with the short-distance Yang–Mills behavior. The team’s Euclidean target also requires a common hierarchy with reflection positivity, full Euclidean covariance including $O(4)$, permutation symmetry, growth sufficient for reconstruction, and clustering. The reconstructed vacuum must be simple, and the excited spectrum nonempty with positive distance from zero. An existence proof for one such phase suffices for the SU(2) milestone. SU(2) earns priority because it already has a conditional route to the gap on a hierarchy of registered fields. Vacuum cancellation in the untwisted pressure uses the positive transfer trace and works without a center projection. After SU(2), carry that part to other groups and isolate the inequality that uses the particular Wilson weight. Clay allows a different positive mass bound for each group. A neutral-sector proof would also need a replacement wherever it uses the SU(2) center in a group with trivial center. [Jaffe–Witten, §4][clay] · [October construction, stated scope][october]

The weak-coupling ultraviolet construction and the infrared estimate must refer to the same theory in the same units. If one time step has width $a$, a transfer eigenvalue ratio $s$ represents physical energy $-a^{-1}\log s$. A correlation length fixed in lattice units shrinks to zero physical length. The missing range is where the running interaction becomes of order one. The available weak-coupling estimates stop before that crossover, and the strong-coupling expansion has quantitative entrance conditions. Use the October construction’s nonzero short-distance stress-trace correlation to retain an excitation, and its rotation law on separated fields as the starting point for $O(4)$. Hypercubic symmetry alone allows a direction-dependent continuum correlation. [October hierarchy and non-freeness test][october] · [Rotation and field domain, §7][selected] · [Crossover comparison, §9][kp]

**First choice — the untwisted pressure on the October family.** On a periodic torus let $Z_\beta$ use product Haar probability and one factor $\exp[-\beta(1-\operatorname{Re}\operatorname{tr}U_p/2)]$ per plaquette. The target $E(r)$ asks for

$$
\Phi_2(D;\beta)=16\log Z_\beta(D^4)-\log Z_\beta((2D)^4)\le 1/100 .
$$

Fix one October witness and refinement. The physical $r$ may depend on that witness and must be independent of the cutoff. At each of cofinally many periods $P$, require an admissible $3\le D\le r/a_N$ on arbitrarily fine good meshes at **that period’s** $\beta_{N,P}$. At fixed $\beta\ge0$ the team’s checked contraction gives $\Phi_2(2D)\le70\Phi_2(D)^2$ once the threshold is met. Its October application takes mesh limits before volume limits, controls mixed separated words, and gives a simple vacuum and a gap at least $\log(10/7)/(2r)$ for the selected Wightman theory, conditional on the cited construction. The first unknown is entering the threshold. [Wilson family and order of limits][wilson] · [Contraction, row 2206][contraction] · [Conditional gap, row 2260][consumer] · [Field domain, row 2274][selected]

**Why that first unknown is hard.** Set $B_j=(2D)^jD^{3-j}$ for the four spatial shapes and let $\theta_j(t)=\operatorname{Tr}[(T_j/\lambda_{0,j})^t]-1$ for their positive Wilson transfer operators. Doubling one periodic direction gives a contribution

$$
\ell_j=2\log(1+\theta_j(D))-\log(1+\theta_j(2D)),\qquad
\Phi_2=\sum_{j=0}^3 2^{3-j}\ell_j .
$$

The leading vacuum eigenvalue cancels. Since $\theta_j(2D)\le\theta_j(D)$ and every $\ell_j$ is nonnegative, the cube alone requires $\theta_0(D)\le e^{1/800}-1$. This sum counts every sector and multiplicity. The bulk free energy cancels too, which is why an excellent bound per unit volume can miss the entire signal. The physical difficulty is to suppress the collective, low-energy weight at a fixed physical size as $a\to0$. A mass from the classical Hessian, a uniform bound on the high-energy tail, or asymptotic freedom at short distance supplies a different estimate. On the Sussman–Alpöge family the team can already bound the high-energy part. It can also subtract the contribution of the identity background on a common parameter choice. The remaining difference of logarithms of integrals over coarse fields still needs an upper bound. [Spectral estimates, row 2334][low] · [Identity-background subtraction, row 2338][subtraction]

**Neutral sector and scalar alternatives.** The neutral estimate $N(r)$ on October uses $n=r/a_N$, $4\mid n$, $n\ge2^{70}$, $u=\lfloor n/512\rfloor$, and $\operatorname{Tr}(P_{\rm el0}T^u)/\lambda_0^u-1\le1/2$, where $P_{\rm el0}$ projects to zero electric flux. With the recorded corrections it selects one gapped phase of weight at least $1/8$. Its identification with the publicly selected phase is open. On the Sussman–Alpöge family the pressure estimate needs aligned $D=rL^k$ at its own `betaAt` on an infinite common set of cutoffs. The resulting conditional gap covers the selected centered plaquette-energy scalar hierarchy. Agreement of one-loop slopes gives no way to combine the two families’ premises. [Neutral propagation][neutral] · [Phase identification][phase] · [Fixed-observable Lean statement][offset]

For the full Euclidean target, keep the test domain explicit as the gap argument progresses. Row 2304 checked a written all-arity growth bound for words in the trace and one traceless stress component on joint Schwartz tests vanishing to all orders on coincidence diagonals. For a claim on unrestricted tests, one must also control the chosen extensions at coincident points and identify overlapping Wilson smearings. Row 2316 reports an as-yet unchecked fixed-length subtraction for its contact family and identifies the outstanding arity-uniform remainder. On the usual diagonal-flat OS domain, first finish the mixed hierarchy, covariance and reconstruction there. A stronger contact prescription and uniqueness over every possible refinement need not be made conditions for the narrower theorem. [Growth check][growth] · [Contact terms, row 2316][contacts] · [Field and symmetry scope, §7][selected]

## First calculations and stopping decisions

1. **For a new physical mechanism, calculate one contribution to the ordinary time-$D$ trace or its pressure difference.** Fix the family, the measure including normalization, the allowed sides, and the sign and size of the missing contribution before computing. A useful partial result bounds a specified set of previously uncontrolled states on those cutoffs and states what is left. Use the laptop for a counterexample or a small exact instance. Use the second machine and Lean for a finite inequality once the argument explains why it is uniform. Have another provider try a different derivation of the decisive estimate.
2. **For a proposed blocking argument, compare the actual integrated density to the strong-coupling theorem’s hypotheses.** At the checked Wilson head $7/10$ even the single-cell allowance is of order $10^{-137}$ at best, in a norm on the full group. Carry the scalar normalization through the block transformation as well. Multiplying $Z$ by $c$ per connected torus preserves normalized readings and shifts $\Phi_2$ by $15\log c$. A different attack would use a Wilson bound $\langle v,e^{-tH}v\rangle\le C_v e^{-mt}$ for a dense set of centered, mixed-field vectors, with the same $m>0$ for all of them. Any spectral weight below $m$ would violate the bound at large $t$. A calculation for one stress vector leaves the rest of the physical Hilbert space untested. [Strong-coupling hypotheses, row 2197 §9][kp] · [Owner dispositions, Q2–Q5][q5]
3. **Try to break the proposed inference before extending it.** On Maxwell and weak four-dimensional compact $U(1)$, a method predicting a gap has lost the nonabelian input. A coexistence example tests whether even that input distinguishes the Wilson weight. A neutral spectator gives an exact test of a twist-only argument. A decoupled two-state transfer with eigenvalues $1,q$, $0<q<1$, cancels from every normalized electric twist ratio but adds $\log[(1+q^D)^2/(1+q^{2D})]$ to a time-doubling contribution. One small physical box failing $E(r)$ rejects that box. Refuting the October entrance for a fixed witness requires failure for **every** allowable $r$, with no cofinal set of periods retaining arbitrarily fine passing meshes. On the aligned family each allowable fixed $r$ must have only finitely many passing cutoffs. [Fröhlich–Spencer][abelian] · [Coexistence tests][twins] · [Electric and neutral parts, row 2336 §3][twists]

**Dispatch.** I recommend keeping rows 2337 and 2340. The releases supply neither a new Wilson mechanism meeting G1′ nor a weak-to-strong handover. Grok’s proposed upper bound on $Z^v/Z$ gives a lower bound on the charged fraction, while the pressure target requires an upper bound and control of the neutral trace. A signed monopole count supplies neither. Keep the existing literature watch and the single reserved first run for a newly available top model. A paper giving a Wilson-law estimate for the residual and the cost of its complement, or a blocking identity with a controlled full-density remainder, would warrant a fresh screen. I would pass on a topology-only replay, an arithmetic formalization campaign, a physical-size calibration study and repeat runs of the existing crux. [Probe index](index.md) · [Owner’s pause and triggers][pause] · [Grok’s ratio][grok] · [Phase S screens][screen1] · [Second screen][screen2]

This is one reader’s transfer assessment. I used the cited portions of the two topology texts, the indicated Lean declarations, source-wide import and token scans, and the arithmetic statements. The continuum implications above use the linked release statements and team checks. I did not replay either continuum construction.

[pinned]: ../../papers/alpoge-2026-12-07/exotic/repo/exotic4sphere.pdf#page=169
[annuli]: ../../papers/alpoge-2026-12-07/exotic/repo/exotic4sphere.pdf#page=62
[outline]: ../../papers/alpoge-2026-12-07/exotic/repo/outline.pdf
[requirements]: ../../papers/alpoge-2026-12-07/exotic/repo/outline.pdf#page=29
[abc]: ../../papers/alpoge-2026-12-07/abc/x/statements_only
[abcfields]: ../../papers/alpoge-2026-12-07/abc/x/statements_only/AbcInequalityFields.lean
[roth]: ../../papers/alpoge-2026-12-07/abc/x/statements_only/EffectiveRoth.lean
[skolem]: ../../papers/alpoge-2026-12-07/abc/x/statements_only/SkolemPositivity.lean
[top]: ../../papers/alpoge-2026-12-07/exotic/repo/ExoticFourSphere.lean
[four]: ../../papers/alpoge-2026-12-07/exotic/repo/MonopoleEquations/ExoticFourSphere/ThinTubeGaugeDegree.lean
[assembly]: ../../papers/alpoge-2026-12-07/exotic/repo/MonopoleEquations/SectionSpacesAndFibreAlgebras/NeckAndEndConditionInstances.lean
[iteration]: ../../papers/alpoge-2026-12-07/exotic/repo/MonopoleEquations/BubblingCompactness/HoleFillingDecay.lean
[posters]: https://github.com/manolesc/ExoticFourSphere/blob/5845c7a2c1838138f1b73a862cb7225736977f77/README.md
[clay]: https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6
[october]: https://raw.githubusercontent.com/yang-mills-group/OpenAI-YM-20261028/3456e5e75cf8d4cd558955a5c7638fba2d68f464/README.md
[wilson]: https://raw.githubusercontent.com/yang-mills-group/OpenAI-YM-20261028/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean
[abelian]: https://doi.org/10.1007/BF01213610
[luna]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/prior/alpoge-2026-12-07-luna.md
[flat]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/a3-response.md
[earlier]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-s4-lit-luna.md
[rh]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-rh-tools-transfer-check-opus.md
[contraction]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-contraction-opus.md
[consumer]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkthermalport-opus.md
[selected]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-selectedfields-opus.md
[low]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtep-check-crux-carbon.md
[subtraction]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-check-flat-flow.md
[neutral]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-checkneutralprop-astra62.md
[phase]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-checkoneneutralphase.md
[offset]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Offset.lean
[growth]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkmixedgrowth.md
[contacts]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-contact-radius.md
[kp]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-effkp-check-opus.md
[twins]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-select-astra62.md
[twists]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteq-low-energy-complement.md
[q5]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteq-owner-decisions-neon.md
[pause]: ../../clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtes-owner-decisions-neon.md
[grok]: ../grok2/B-grok.md
[screen1]: ../S-opus/screen-grok.md
[screen2]: ../codex-S/screen-grok.md

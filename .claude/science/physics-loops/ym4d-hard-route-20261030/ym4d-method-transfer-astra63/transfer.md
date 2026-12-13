OpenAI gpt-6.3-astra (launch label supplied by the lead) · persistent (Codex persistent mode) · FINISH 2456 · not an audit

# What might move four-dimensional Yang–Mills

**CITED** The task is the full Jaffe–Witten problem (brief, “The problem we want to solve”). Any claim below about the release papers is provisional. They are unrefereed.

## Start here

**ARGUED.** The best import I found is a way of doing the search. Give a possible failure of the theorem a price, in units that survive the operation you plan to repeat. See what the price does in a model that still has the obstruction. Try to earn more per copy than it costs to compare copies. In the tensor and number-theory papers the hard discovery is often the *object on which the two prices can even be compared*. Alpöge and Claude's change from an individual CM lift to a chain, and the later replacement of much of the machinery by a different test, are instructive in different ways. The authors' accounts and my mathematical inferences are separated in `reading.md`. There is no demonstrated direct use for abc, GRH, point-counting or the theory of periods as a mass-gap estimate.

**PROVED here, subject to the qualifications below.** My most useful change of object is to ask **how much entropy sixteen copies of the same cube have to give up to form one doubled cube with the same local statistics**. The reader who wants a single experiment can go to **XXV, equations (316)–(327)**. Make the trials by conditional sampling from one ordinary periodic probability. Preserve both half laws on every join. For each trial, measure how well one cut can predict its opposite cut. Entropy counts the **whole state**, even information that never changes sign on a center flip. The sum in (317) bounds the pressure defect without requiring a trial transfer to be positive. On the original fine lattice this needs no RG assumption. Under the additional hypotheses in XVII, even one fixed grid of finitely many symbols per link works, with local neighborhoods only logarithmically wide. There the best entropy extension gives an equivalent test. I have **not** proved the required entropy lower bound on large physical cubes.

**PROVED under the additional hypotheses in XXVI.** The explicit trials themselves admit a stronger criterion, **(329), (338)**. It suffices to measure total variation, with no rate, on these same successive trials with a little extra width. Both directions hold. The intermediate result (334) reconstructs the full original sample from symbols and independent randomness with logarithmic spatial reach and small total error. It works even if the criterion fails. That distinction matters for trying other tests.

**ARGUED.** A useful independent target is the unexpanded slab calculation in **XXI–XXIII**. It takes a lesson from the \(O(3)\) result and uses it on the actual compact measure with boundary fields. A tentative flow of an inverse coupling has to pay a signed decrement even on a very wide box. Equations (263), (264), (299)–(301) and (307) isolate what I could prove. Extending the height range and composing the estimate after a real join are open. This is a different experiment from XXV.

**CHECKED by this reader, scope.** Throughout, PROVED designates my written hand argument, unreviewed, inheriting every hypothesis at the start of its section and of the statements it uses. The Lean checks reported at the ends of experiments cover only the specified elementary subcalculations. SA below means the one choice in VI.1, with additional common inputs where identified, from unrefereed source statements that I take as hypotheses. Equations are numbered consecutively for lookup. Symbols such as \(h,D,t\) have local meanings in each experiment.

| If the question is … | Read | What remains outside the result |
|---|---|---|
| What can the team take from each paper? | The two method sections immediately below the target, and `reading.md` by source code | The analogy column is a research suggestion, never an input theorem. |
| What is lost at a single seam operation? | I (1)–(7), II (8)–(17), XXIV (308)–(314) | The simple erasure estimate buys only the beginning of a long sequence. The transmission of a neutral state matters. |
| Can tensor optimization help? | III–IV, especially the boundary lower bound and the common truncations | Even a sharp boundary count can have too many states to settle the final trace. |
| Can one just run to a small box? | V–XI, particularly (65), (66), (109), (155) | The obstruction is large on shrinking physical cubes. The spectral statements for the tuned family need the specific SA inputs. |
| Does a fixed-volume gap suffice? | XII (172), XIII (183), XIV (197), XV | It can go to zero with the volume. Keep the full spectrum and the order of limits. |
| Can one discard ultraviolet information? | XVI–XVII (214), (223)–(227), XX (248)–(262), XXV (321)–(327) | Even two very coarse strips have a joint distribution over exponentially many words. |
| Can one integrate the actual Haar measures? | XVIII (228)–(243), XIX (245)–(247) | The proof still needs short paths of pins. Removing them is a physical change. |

**CITED, credit throughout.** I follow the lane's attribution record `library/prior/outside-credit-2026-12-12.md` 3–72, 85–96 and FINISH 2551–2555. For the pressure criterion and doubling see OpenAI, *Sharp mass bounds*, Prop. 2.2, Grover §III (13)–(14), Sessford v0.3.0 Thms. 5.1–5.8, 7.6, and Rayn-McLean v1.3. For the fold and one-cube ascent see also Bhattacharjee, Bhattacharya, Lockwood, Romanov, Sessford and Singha Roy, *One Bound* v5 Prop. 7.34 and 4Y-M P3 Thms. 11.2–11.3, 12.1. For the sector split, twists and weak-box bounds see the same record 33–53, 60–72 including 't Hooft, Sessford, the six authors and Rayn-McLean. For the October action and gap implications see 54–56 including Zeng. These are citations via the lane's record. The team results are cited at their particular scopes below. I make no priority judgments.

## What would count

**CITED** Jaffe and Witten, *Quantum Yang–Mills Theory*, pp. 5–7, 11–12 (local extraction §3–4 and notes, §6.6, `scratch/jw.txt` 209–287, 515–525, 549–592). For each compact simple gauge group we need a nontrivial pure theory on \(\mathbb R^4\). The joint local curvature and covariant-derivative fields must have the stated axiomatic properties and the predicted short-distance behaviour, with stress tensor and OPE. On the *same* physical Hilbert space, positive energy, a vacuum, some spectrum above it and no spectrum in \((0,\Delta)\) for a \(\Delta>0\). A gap does not require an isolated particle. Bare compactness does not supply the properties of the limit.

**CITED** I follow `LANE/GOAL.md` 22–25 and `library/cmtev-contract-r8.md` 32–59, 61–115, 119–165, 170–190. GOAL supersedes §0 of `library/cmtev-skeleton-r1.md` while retaining its numbered statements. The lane takes connected compact groups with simple nonabelian Lie algebra, including central quotients, and asks for textbook agreement through *every* finite order for closure. Jaffe–Witten do not name that order. A phase extracted from a mixture can suffice. A sector bound, an estimate at a cutoff, or an implication with an open replacement hypothesis gets its own scope. No adverse lane ruling or claimed endpoint change here. `LANE` denotes the read-only folder in the brief. `library/` references below are relative to it.

**CITED** A concrete way in, among several, is S1a (skeleton lines 89–95). Fix one October SU(2) witness and refinement. Find one physical \(r>0\) so that on cofinally many refined periods \(P\), at arbitrarily fine good meshes \(a_N\) for each, for that construction's positive \(\beta_{N,P}\), some integer \(3\le D\le\min(r/a_N,P/a_N)\) satisfies
\[
 \Phi_2(D)=16\log Z_\beta(D^4)-\log Z_\beta((2D)^4)\le 1/100 .
\]
Both partition functions use that same coupling, periodic untwisted Wilson action and probability Haar per link. Keep the order of quantifiers. For S1b the sides are \(rL^k\) for a single integer \(r\) and infinitely many \(k\) on the actual Sussman–Alpöge family. Its stated consumer is scalar. The October construction, the transfer to the full field space, the other groups and the short-distance test are separate obligations (skeleton 96–105, contract 127–146).

**CITED** The latest slice calculation exposes a design issue (FINISH.md 2554–2558, `library/cmtex-codex-member-after4.md` 7–58). A modified join can make the two-period trace defect tiny while erasing charged states and missing neutral ones. Even proving the remaining Wilson slice bound at \(b=s=17/20\) would leave the fine comparison. The member asks what is lost at a *single* removal before smoothing. This is one test of any proposed new object.


## How the problems are giving way

**ARGUED** My answer to the owner is that the strongest repeatable move is to design a **measurement of a hypothetical failure**. Demand that it can be made twice. In one description it has to be large if the obstruction is real. In the other it has to be cheap because the system composes. The work in between is a new theory of exactly which changes of presentation preserve that measurement and with what loss. Several papers solve their core problem for networks, auxiliary fields, cut surfaces, tagged maps or detectors that would seem unlikely choices if one started from the name of the conjecture. Often the off-target result is far stronger than one application needs.

**CITED** The accompanying `reading.md` gives primary file and line references for each code below. These are reports on unrefereed work. OpenAI itself points to complexity as a source for the number theory (`history.md` 5–30). Alpöge describes looking for analogies, attacking combinations and models with Claude, and credits Claude with chaining the lifts (`remark` 42–153). His December 7 announcement 1–15 mentions a decisive definition but does not give the proof. The public edited accounts from other OpenAI tasks give more evidence about *search* (`reading.md`, “Other primary evidence”, especially `scratch/Hferro.txt` 32–123, `MP` 156–197). The two Rubinstein accounts are evidence about proof structure and its subsequent redesign. They are conditional reconstructions. The shortened formal result is by a different team.

**ARGUED** I would separate five moves a researcher can try from any claim about how a particular model was trained or how many attempts it took.

1. **Work backwards from a one-sided inequality.** Include the denominator, scale range and sign. The long GRH proof wants a valuation-shaped, centered statistic on sparse intervals. The short one changes the statistic so each auxiliary modulus can be held fixed and exceptional twists only have to be avoided in a fixed box. The \(O(3)\) proof uses one successful physical size that works thereafter. Both changes reduce what has to be uniform. In four dimensions the last periodic fold already has this virtue.
2. **Make a cheap model fail in a known way.** Keep the lost term visible. A single CM integer gets the wrong constant. A single flattening misses sums with different cheap cuts. The support of a jet at zero misses order. An extra spinor dimension destroys a coercive moment bound. In the present problem a center flip sees nothing at all of an extra independent neutral state. Each example tells us what the replacement object must remember.
3. **Build the rules for gluing before optimizing a bound.** A normalized loss useful for one map may be disastrous under products. A product of labels pays for a shared choice once. A chain of lifts can pay an endpoint error once. Joining prisms should pay for a face through a norm on the data it transmits, instead of independently for every change inside. The tests are whether the next object is still in the class and whether the errors have genuinely changed their growth rates.
4. **Give an unknown adversary its choices late.** Examples include all circuit cuts at one placement, a polynomial subspace chosen after the marking, the same value for alternative representatives, coverage after arbitrary removal of small source subspaces and reliable signs at the worst coordinates of an unknown circuit. A statement that works for each fixed list of Wilson loops at its own cutoff does not yet do this for a cutoff-dependent light vector.
5. **Find a strict inequality between the two costs.** Write down how many copies, modes, twists or scales one needs. Powering a defective bound multiplies its defect. A successful procedure has a cost that is either shared, paid on a smaller dimension, calibrated away in a common subtraction, or strictly lower order in a parameter that remains free. If the two leading coefficients tie, the next term and its sign can decide the problem.

**ARGUED** The formalization lesson is quite specific. Freeze the challenged statement and a second statement connecting it to its intended meaning. Factor the proof at comparisons that have precise independent inputs and outputs. Keep the witness, order of limits and normalization *in the types or explicit data*. Check that the final argument consumes the strong fields of a record. A numerical surrogate, a statement file, a proof in source, a kernel replay, a comparator check and a correct mathematical interpretation are six different kinds of evidence. The release supports a dependency graph. It does not show that prose came first, that formalization found the construction, or that all the named problems independently succumbed to more search. I see no evidence for a universal mathematical technique that converts a hard conjecture into a short search.

## Where the tools could enter

**ARGUED** This is my judgment, using the evidence in the corresponding sections of `reading.md`. “Direct” means an applicable calculation or inequality. “Analogy” means I have changed the object or need a new theorem. No result from an unrefereed arithmetic paper is a premise of my Wilson estimates. An analogical suggestion does not license the corresponding inference.

| Source and idea | Place in the Yang–Mills argument | Limitation or reason for no transfer |
|---|---|---|
| E, A. Distinguish a shared label from independent wires. Charge a sum locally before composition. | Analogy. Try both the ordinary link split and one shared frame on a spatial interface. Compare wavefunctions by trace loss in the unmodified slab. See (2), (10), (20), (34), (44). | In the restriction order any nonzero scalar is free. The transfers \(\operatorname{diag}(1,x)\) for \(0<x<1\) are all equivalent by an invertible one-leg scaling. Their gaps \(-\log x\) fill the positive axis. Even an exact tensor price cannot distinguish them. |
| A. Divisibility plus small error, random signs, displacement and low-rank corrections, Gaussian cut price. | Analogy. Use a random mask in a squared norm, so only intersections have to be paid. Keep rare states and small entries in different error accounts. | Dyadic denominators, reduction and trace are missing for the actual Wilson couplings. A low-rank correction can be the entire excited state. Neither the subgroup code nor the determinant price formula applies to the interacting Haar integral. |
| H. The entire shifted profile, kernel and quotient, conditional volume and heat flow. | Direct elementary counterpart. Use \(G(s)=\operatorname{Tr}(\rho-sI)_+\) for a reduced density \(\rho\). It measures mass above each threshold. Use conditional projections of square roots in I. Use (39)–(43) to control both position and frequency. | Degree cancellation, global places, the two Hodge directions, exact replica rotations, holomorphic annuli and logarithmic capacity in two dimensions have no supplied counterpart for a 4D Wilson obstruction. Four-dimensional capacity has a different scaling. |
| M. A common orbit, conditioning before restriction, a full window of jets. | Analogy. Ask if the translates and products of a small family of boundary probes detect **every** vector in a fixed physical energy window with a quantitative lower bound. Use all boundary data before a common projection. | The local fields may be dense yet the constants for individual probes may go to zero at the cutoff. There is no comparison with a dyadic monodromy orbit or uniform bound on vanishing order. |
| S. Shortest dependence among chain-rule discrepancies. | Analogy. A composition defect to minimize here is the log trace cost of doubling. Resolve it into monotone changes of two positive masses before comparing them, as in (3). A surviving direction is a counterexample candidate with a specified witness. | The analytic derivative along a true exponential is identically compatible with the chain rule. No independent field derivations, algebraic height bound or residue theorem turn this into a contradiction for Wilson weights. |
| T. Test an entire operator algebra at once. Restore a missing Hessian component by a commutator. | Analogy. Put all low-state matrix elements under the same gauge and translation actions. A commutator argument would need a second physical direction restoring the singlet component of a response. | A commutant calculation alone gives no eigenvalue estimates. Gauge generators annihilate physical states. The Hodge-circle separator and its Levi inequality are specific inputs. |
| Z. Realize paths including winding. Detect missing unipotent directions in a small quotient. | Analogy. Preserve the center sectors and all the neutral contractible data through each join. Spin networks give a dense algebra at a cutoff by harmonic expansion and averaging. | A simple nonabelian Lie algebra equals its commutator. Abelianization loses everything there. The proof for a prounipotent completion and the motivic basis give no lower bound on matrix elements of a light state. |
| L. Probe all determinant minors. Keep rank errors in a common span. Interpolate after taking powers. | Analogy. Use a common boundary subspace for both temperatures and positions of a defect. Get the estimate before any ill-conditioned basis change, as in (16), (25), IV. | Unit logarithms, Kummer translations, Fourier interpolation of division points, regulators and substitution preserving all relations have no physical supplier. Full structural rank gives no smallest singular value. |
| pS. Two thresholds for a middle band, subtract forgotten witnesses, pay separately for tests chosen after conditioning. | Direct principle. In (1) work with the actual orthogonal complement. In (7) use an independently chosen mask. A mask selected by the mode itself would need a new likelihood estimate. | No \(p\)-adic exponential disk, denominator repair or prime-to-\(p\) marking is available. A generic dimension theorem does not give uniform analytic control as the cutoff changes. |
| B. Simultaneous corrections, robust decoder, many positions with one detected increment. | Analogy. Form a common low-energy map, vary one position of a residual at a time. Compare its horizontal and vertical contractions on the *same* array. See IV. A common annihilator would help to iterate I. | Witt weights, vertical derivatives mod \(p\), Hermite transport and radical savings have no direct match. No exact error-correcting subspace of the Wilson law has been identified. |
| V. Charge a repeated contact once. Use wedges when the error has one image. Lift the ambient jets before restricting. | Direct exterior-algebra counterpart. Test \(P^t\) on two antisymmetric copies to detect a second direction regardless of charge. Retain constraints and coordinates before projection. | The common rank-one direction that would pay only once has to be proved. Finite search for algebraic cuts, blowups and Noetherian descent do not decide bounds uniform over all refinements. |
| P. Repeated fibres over the same parameter, loss under projection, both directions of a norm comparison. | Analogy. A common vacuum error can be removed by taking a quotient with the *same* transfer and using it at both periods. If changing variables, prove a lower singular bound on the subspace being kept. | Comparing just an upper norm permits a Jordan direction or a whole state to disappear. Lie kernels of a period orbit have no demonstrated dimension law here. The input promise for the effectivity result matters. |
| R. Separate the local resource from the repetition. Subtract everything free. Force tags for every splitting. | Analogy. Examine the excess from a second vacuum-normalized state after subtracting the vacuum. Use \(\wedge^2\), both period readings of a gluing, and all channels including zero momentum. Test the effect of approximate inputs on the actual common contraction. | No Frobenius-fixed register, residue pressure, Dwork slope or prime surplus. A Wilson spectral multiplier need not be a commuting idempotent. Flat polynomials for bits cannot select arbitrary near-unit eigenvalues. Nonzero at a cutoff would in any case be too weak. |

**ARGUED** The other sources suggest different tests of a proposed construction.

| Source and idea | Place in the Yang–Mills argument | Limitation or reason for no transfer |
|---|---|---|
| Alpöge and Claude, long GRH. Stepanov multiplicity, chains of different lifts, sparse nuisance twists. | Analogy. Build an operation with an end error paid once and a gain on every step. Use orthogonal expansions or a second moment for a *family* of detectors. I.4 pays for two masks by their overlap. | A repeated transfer is just a power. It also powers any relative error per step. There is no usable prime divisor, height-two formal group, period formula, Behrend orbit or independent family of CM twists on the physical singlet. |
| Rubinstein's long reconstruction. Overcomplete maps, trace of the squared Gram sum, integrate all cuts of a filtration. | Direct linear algebra. Apply the Hilbert–Schmidt comparison to a collection of slab maps on both sides of each cut. The high tail and all omitted vectors have to be costed. | The trace formula and common target that make the frame nearly tight are missing. Relative dimension is a poor test in the full link space. One missed vector can carry order-one thermal mass. |
| Sernau and collaborators with Claude. Use one determinant and a fixed auxiliary parameter, exchange the order of integration. | Direct analogy. Contracting in two directions yields (18), (21) and (47)–(49). A two-by-two minor with integrals over *all* tests exposes the desired cancellation. Choose a single successful physical box before going farther out in cutoff. | A favorable sign for a common bulk term is available. The lower bound from a product formula, arithmetic twist and special values is unavailable. Positivity here gives a lower bound on a bad contribution. We still need an upper bound. |
| December 7 statements. Include existence, normalization, comparison and computability as separate predicates. | Direct methodological use. Formalize the relation between the actual continuum family, permitted couplings and every finite torus used for a proposed test. State estimates on a chosen representative and a proof that it exists. | No proof for the new Stepanov method or definition of absolute shtuki is supplied there. The extra named conjectures have no demonstrated tool to borrow beyond their formulations. |
| LP. Change prices to force visibility of a bad witness. | Analogy. Test a suspected low mode by the most favorable conditional experiment among many and ask for a uniform price of doing so. | There is no Farkas alternative between a finite list of loops and the orthogonal modes, and no proof that a missed state forces a large answer on that list. A contraction solver assumes a contraction rate. |
| C and MM. Contradict a uniform lower bound for another problem. Allow either expansion or failure. | Analogy. On coarse boundary classes try either an expansion estimate for the ground-state chain or an observable distinguishing components with low communication. A proof would have to exclude the latter with the real action. | Poincaré in all the paper's metric spaces is not a Poincaré inequality for the physical kernel. Their algebraic cost model does not preserve Wilson positivity, densities or units. |
| D. Marginal purity identities, stabilizer data, conjugate before evaluating. | Direct identity of complementary purities and the idea of carrying frames through a cut. III.7–9 isolate the effect of such data. | The sharp moment uses a particular real spinor and representation. The sign count is for different equations on closed manifolds. No lower bound on a positive-energy quantum excitation follows. |
| On, O3, S4. Noncommuting gradient tests, rough scale plus accurate matching, total periodic traces. | Direct use of the crossed-trace structure and the quantitative overlap test below. Conditional resampling, collective tests and a comparison with full weights are useful in I and IV. | A spin at a vertex and a link acted on at both ends transform differently. Neutral control uses ferromagnetic inequalities. A gauge twist on a contractible gradient is removable. The two-dimensional annular logarithm and the drift constants cannot be carried over. |
| O4. Show which symmetry detects the gap, add a solvable spectator and remove it with an explicit error. | Analogy. Demand either a theorem on the neutral channel or a larger spectrum with a sign-preserving comparison in *every* channel. | The \(U(2)\) circle changes the one-dimensional rotor rule. There is no Bethe description here. Center-odd states alone are a bad candidate for detecting the physical glueball spectrum. |
| Earlier edited accounts in `reading.md`. Loop splicing, conditioning in a fixed background, change shape when a test fails. | Analogy. Use the same periodic marginal for all erasures and measure the change of the *unconditioned* masses too. Turn a potential wall or a hidden label into an explicit adversary. | The stability polynomial, sparse interpolation and special tree laws have no supplied version for a nonabelian gauge integral. There is no inference about the models' internal research habits beyond the reported examples. |

**PROVED, two elementary checks on this table.** A positive trace class \(\rho\) has \(G(s)=\sum_i(\lambda_i-s)_+\) for \(s>0\), hence right derivative minus the number of eigenvalues strictly above \(s\), with multiplicity. Only finitely many terms can enter in a neighborhood of a fixed positive \(s\). This explains why an entire profile carries more information than the trace. For two-link matrix states the invariance claimed in the first row follows by multiplying the second row by \(y/x\), with inverse \(x/y\). Interpreted instead as transfers the time powers have second eigenvalues \(x^t,y^t\). In a spatial dilation by factor \(s\), the scalar Dirichlet integral of \(u(\cdot/s)\) in dimension \(d\) scales by \(s^{d-2}\) by substitution. The scale invariance of that test in two dimensions is lost in four.

### Two short tests of the analogy

**PROVED.** For a trace-class positive transfer in vacuum units \(P\) let \(N_t=\operatorname{Tr} P^t\) for integer \(t\ge1\). The mass carried by a second independent direction, tested on the full antisymmetric product of two copies, is
\[
  \frac{2\operatorname{Tr}\big(\bigwedge^2(P^t)\big)}{N_t^2}
       =1-\frac{N_{2t}}{N_t^2}.
\]
Indeed the numerator counts the two possible orders of two distinct eigenvector labels with their weights. It gives precisely one minus the exponential of minus the one-direction fold. This is a case where excluding a common rank-one image is exact. For a positive two-state transfer with both states neutral the test is positive if both eigenvalues are positive, while every center insertion is identical to the original. An exterior product of just the observed charged channels misses this example.

**PROVED, overlap arithmetic.** Measure a reference bare length in fine spacings. Suppose its upper bound is \(\exp(c\beta_K+o(K))\), where \(\beta_K=\gamma K\log L+o(K)\) and \(L>1\). Suppose further that we can compare to all required finer cutoffs on physical side \(M\) with absolute log cost at most \(C M^p L^{-sK+o(K)}\), \(p,s>0\), in the **actual** fold after bulk cancellation. At \(M\asymp L^{\alpha K}\) the reference side in fine spacings is \(ML^K\). A strict exponential margin on the length and a vanishing comparison bound require
\[
            c\gamma-1<\alpha<s/p .
\]
More precisely these are the requirements for strict margins from the given exponents alone, by taking logarithms and dividing by \(K\log L\). Thus an \(\alpha>0\) with both margins exists exactly when \(c\gamma<1+s/p\). A preliminary estimate reaching a small fold for all sufficiently large multiples of its length would now need only one sufficiently large fixed \(K\). A bound at a single unknown side in that range would require an extra shape argument.

**CITED and ARGUED.** Compare `reading.md`, O3, especially `O3.trace` 26–108 and 163–260. In the lane a closely related exponent budget is already explicit in S1d, `library/cmtev-skeleton-r1.md` 93. With \(p=4\), \(\kappa=\gamma\log L\), \(s=\log(1/q)/\log L\), the strict inequality is exactly A3 there. I would try to improve **the dimension charged in the comparison**, while retaining both masses. For example, a genuine estimate with a face cost can tolerate a worse preliminary exponent than a volume cost at equal \(s\). A small tensor rank or a formal cancellation of local diagrams is insufficient evidence of either cost. The signed wall comparison in XXIII gives a decrement on its specified scales. It supplies neither a preliminary all-channel length nor a comparison running through the crossover. On the other route, (327) completely removes the growing ultraviolet resolution from a probability test but still requires a large-volume argument.

## Experiment I · preserve the states while removing links

**ARGUED** A lesson from `A`, `H`, `B` and the smaller public investigations in `reading.md` is to change what is transported. Pick a normalization on which both comparisons act before taking a ratio. Retain the whole family of directions that can certify a failure. Here I will transport **unit vectors of square roots of conditional probabilities**. Their norm never has a tail. Their weight is precisely the thermal marginal. The estimate of their change in one time step costs a *difference of partition functions at adjacent periods*, in vacuum units. It is small on the aligned Sussman–Alpöge (SA) boxes under already identified inputs, even if the gap is zero.

**CITED, credit and scope.** The ingredients have substantial prior art here. See `library/cmtew-crux-fable-5-2.md` 24–33, 61–77 for the antipodal affinity and single last fold, `library/gap-seed3-astra62.md` 17–61 for prefix affinities of **marginalized** densities in a projected circle, `library/gap-solve34-astra62.md` 264–312 for random erasure with good staples and a bounded observable on a vacuum path, 353–394 for the distinct, field-dependent resampling experiment and `library/cmtew-crux-gpt-6.3-astra.md` 30–64 for SA pressure. I combine related ingredients below. The changes include projecting the original square root, using the periodic law at the target time, handling cancelling staples, and paying the change of both actual trace masses. No claim of priority.

### I.1 · The observation and the two masses

**PROVED** Work first on any finite periodic untwisted SU(2) Wilson rectangle with spatial sides at least three. Write \(T\) for the physical transfer, \(\lambda=\|T\|\), \(P=T/\lambda\), \(N_u=\operatorname{Tr}P^u\). These \(N_u\) are in vacuum units. The corresponding Wilson masses are \(\lambda^u N_u\). Work on all spatial links with probability Haar \(dx\), extending the gauge-projected transfer by zero on the orthogonal complement. The one-link temporal kernel is proportional to \(\exp(\beta x\cdot y)\) on unit quaternions. Its exponential series is a sum of positive Gram kernels with summable diagonal integrals. Tensor them, insert the commuting Haar projection over vertex gauges and sandwich by half the spatial weights. This gives a positive trace class operator with a strictly positive continuous kernel. Integrating the temporal links gives exactly \(\operatorname{Tr}T^u=Z(u,B)\) for spatial box \(B\) by multiplication of kernels. Every ordinary centre cut commutes with it, by invariance of spatial plaquettes and simultaneous flips of paired links.

For even \(t\ge4\), set
\[
 A=P^{t/2},\qquad g(x)=\|A(x,\cdot)\|_2,\qquad
 v_x=A(x,\cdot)/g(x),\qquad \mu(dx)=g(x)^2dx/N_t .
\]
Here \(\mu\) is the periodic slice law. \(v_x^2\) is the conditional Haar density at time \(t/2\) given \(x\), since there are two equal arcs. For a set \(M\) of links erase just those coordinates. Write \(z=x_{M^c}\), \(g_M(z)^2=\int g(x)^2 dx_M\). The map
\[
 C_M b(x)=\frac{g(x)}{g_M(z)}b(z),\quad Q_M=C_M C_M^*,\quad B_M=C_M^* A C_M
\]
is an isometry followed in the definitions by its range projection and the compressed slab. Under multiplication by \(g/\sqrt{N_t}\) from \(L^2(\mu)\), \(Q_M\) is conditional expectation given \(z\). Thus
\[
 L(M)=\frac{\|(1-Q_M)A\|_{\rm HS}^2}{N_t}
   =\mathbb E_\mu\|v_X-\mathbb E_\mu(v_X\mid z)\|^2. \tag{1}
\]
The single weight \(g\) is used for **both** powers. It uses the actual fine model. There is no assumption that a local formula for it is available.

**PROVED** For \(j=2,4\) put \(b_j(M)=\operatorname{Tr}B_M^j\). These quantities decrease weakly along any sequence of removals and
\[
 0\le N_{jt/2}-b_j(M)\le j\operatorname{Tr}[(1-Q_M)A^j]
                  \le jN_t L(M).                                   \tag{2}
\]
Indeed \(B_M\) and \(A^{1/2}Q_M A^{1/2}\) have the same nonzero eigenvalues with multiplicity, by the two products of an operator and its adjoint. The projections are nested and min–max gives monotonicity. For the lower bound on the compressed mass use an eigenbasis \(e_i\) of \(A\) with values \(a_i\). Jensen in each vector state gives \(b_j\ge\sum_i a_i^j\langle e_i,Q_M e_i\rangle^j\). Now \(1-u^j\le j(1-u)\) and \(A^j\le A^2\). The proof works in each electric parity sector since the range of \(Q_M\) is invariant under the cuts. The same argument applies to the gauge group. No bound on a *relative* error inside a sector of tiny mass is asserted. A mask need not commute with translations. In the first trace on the right of (2) one can sum the individual diagonal losses over any collection of joint eigenvectors, including momentum zero, with each partial sum bounded by the full sum.

**PROVED** At a step from \(M\) to \(M'=M\cup\{e\}\) the requested signed change is
\[
 h(B_M)-h(B_{M'})=\log\frac{b_4(M')}{b_4(M)}
                       -2\log\frac{b_2(M')}{b_2(M)},\qquad
 h(B)=2\log\operatorname{Tr}B^2-\log\operatorname{Tr}B^4.             \tag{3}
\]
The factors of \(\lambda^{jt/2}\) cancel within each quotient. In a chain from the identity to \(M_*\) the sum of the **absolute** changes is bounded by
\[
 2\log[N_t/b_2(M_*)]+\log[N_{2t}/b_4(M_*)],
\]
by monotonicity and the triangle inequality. In particular it is \(O(N_t L(M_*))\) when \(N_t L(M_*)=o(1)\), since both \(N\)'s are at least one. The cost in (1) also telescopes positively. The increment is the mean squared norm of the difference of the two conditional predictions, by orthogonal projection. These facts hold before any final smoothing. They do not force a sign for (3).

### I.2 · One time step sees the full family

**PROVED** For adjacent \(U,X\) of the length-\(t\) periodic Wilson path,
\[
 d_t:=\mathbb E\|v_X-v_U\|^2
       \le 2(N_{t-1}-N_{t+1})/N_t.                              \tag{4}
\]
Indeed the pair density is \(P(x,u)P^{t-1}(x,u)/N_t\). Write \(k(x,u)=\langle v_x,v_u\rangle\in[0,1]\). By positivity as an operator, \(P^{t-1}(x,u)\le g_-(x)g_-(u)\) with \(g_-^2(x)=P^{t-1}(x,x)\ge g(x)^2\). The latter inequality follows from \(0\le P\le1\), or by sandwiching \(P-P^2\) by the rows of \(P^{(t-2)/2}\). For continuous positive kernels the pointwise Gram inequalities follow by approximating point masses with normalized ball averages. Integrate \(P(x,u)g_-(x)g_-(u)(1-k(x,u))\). The first term is at most \(\|g_-\|^2=N_{t-1}\). The subtracted term is at least \(\int P(x,u)g(x)g(u) k(x,u)\,dx\,du=N_{t+1}\). Multiplication by \(2/N_t\) proves (4).

**PROVED** If \(N_{\lfloor t/2\rfloor}\le C\), then \(N_t\le C\) and \(d_t=O(C/t)\). For \(0\le w\le1\) and \(h=t-1-\lfloor t/2\rfloor\), \((1-w^2)w^h\le2/(h+1)\) by summing the geometric progression. Apply this to every eigenvalue with the remaining weight \(w^{\lfloor t/2\rfloor}\). This estimate allows a bounded number of almost stationary mutually orthogonal states.


### I.3 · A refill that needs no good-link flag

**PROVED** Fix a sufficiently large integer tile side \(b\) once and for all. Require an even number of tiles along every axis, including time. In a single middle slice \(X\), select one link strictly inside each of the spatial tiles in one time strip. Choose the same orientation and offsets, leaving its unit cubes strictly interior in four dimensions. Translate the tiling if necessary. A subset \(I\) of these \(m_0\) links can also be used. Put \(m=|I|\). Let \(\mathcal F\) contain every link of the torus except \(X_e,\ e\in I\), including the temporal links. Given \(\mathcal F\), these \(m\) links have independent densities
\[
 q_e(x)=e^{\beta p\cdot x}/\Psi(\beta p),\quad p=h+w,\quad
 \Psi(y)=\int_{S^3} e^{y\cdot x}\,dx .
\]
Here \(h\) is the sum of the four spatial staples, \(w\) the sum of the two temporal staples. A staple is the unit quaternion for the other three edges transported in the direction of the missing link. The factorization follows by collecting the incident plaquettes, none shared. **Only** \(h\) is used for the refill. There is a density \(\rho_e\), a function of \(h,\beta\), for which
\[
 K_e=\int \rho_e^2/q_e-1,\qquad
 \mathbb E\prod_{e\in J}(1+K_e)\le C_b^{|J|}\quad(J\subseteq I) .      \tag{5}
\]
The expectation is under the actual periodic law. The constant is independent of the size, aspect, and \(\beta\ge0\).

**PROVED, local part.** Put \(H=|h|,\ r=|p|\). Choose \(\rho_e=e^{\beta y\cdot x}/\Psi(\beta y)\) with \(y=h\) for \(H\le2\) and \(y=c\,h/H\) otherwise, for a sufficiently large fixed \(c\). Then
\[
 1+K_e=\Psi(\beta p)\Psi(\beta(2y-p))/\Psi(\beta y)^2 .
\]
The exponential rate is \(F=r+|2y-p|-2|y|\). Write \(S\) for the sum of \(1-\operatorname{Re}U_f\) on all strictly interior faces of this link's tile. The incident six contribute \(6-p\cdot X_e\ge6-r\).

* If \(H\le2\), concavity of the square root gives \(F\le2\sqrt{H^2+4}-2H\le4-H\le6-r\). The middle inequality follows on squaring from \(3H^2\le8H\). **There is strictly more action in the tile.** If every nonincident face in the cubes at \(e\) were flat, the two staples in any one such cube would be equal. In fact the two three-edge paths differ by the other four faces, forming a disk. Flat parallel transport across that disk preserves the path product, including for noncommuting links. Any perpendicular pair of spatial staples is so related, and opposite ones are both related to a third. This would give \(H=4\). Thus for \(H\le2\) the nonincident sum is bounded below by a fixed positive number, by compactness of the finite patch. This argument includes \(h=0\).
* If \(H>2\), set \(z=h/H,\ d=r-p\cdot z\). Direct expansion gives
\[
 d=\frac{(H+|w|-r)(r+|w|-H)}{2H}
    \le\frac{2}{H}(H+2-r)
    \le\frac{H+2}{3H}(6-r)\le\tfrac23(6-r).
\]
For the penultimate step use \(H+2\le6\) and \(r\ge0\). The perpendicular component has square \(d(r+p\cdot z)\le12d\). Rationalizing the square root gives \(|2c z-p|-(2c-p\cdot z)\le12d/[2(2c-6)]\) for \(c>3\). Hence \(F\le\alpha_0(6-r)\) with fixed \(\alpha_0<1\) by taking \(c\) large.

In both cases \(F\le\alpha_1 S\) for some fixed \(\alpha_1<1\) since the tile sum is bounded. Also \(\Psi(u)\asymp e^{|u|}(1+|u|)^{-3/2}\) by integrating with density proportional to \(\sqrt{1-s^2}\) on \([-1,1]\) and comparing \(1-s\) with \(1/(1+|u|)\) near the maximum. The ratios of polynomial factors cost at most \(C(1+\beta)^3\). For \(H>2,r\ge1\) they cost a constant, since all three vector lengths are bounded above and away from zero. In the other cases \(S\) is bounded below away from zero. Thus for a fixed \(\alpha\in(\alpha_1,1)\),
\[
                 1+K_e\le C\exp(\alpha\beta S).                     \tag{6}
\]
One may use the actual unconditioned spins on the right, since the inequality holds for every filling.

**PROVED, dissemination.** For \(V\) sites let \(S_{\rm all}\) denote the total deficit. First, \(\beta\mathbb E_\beta S_{\rm all}\le C V\). Here are details of the input from `library/gap-solve4-astra62.md` 216–222 and `library/gap-solve7-astra62.md` 130–134. Mark just one face and take one direction in it as time. Inserting \(e^{\beta(1-\operatorname{Re}U_f)/2}\) halves that electric coupling. The normalized one-link convolution decreases in operator order. Indeed its multipliers on the SU(2) representations of dimension \(j\ge1\) are \(I_j(s)/I_1(s)\) at coupling \(s>0\). This follows by integrating the character \(\sin(j\theta)/\sin\theta\) with Haar factor \(\sin^2\theta\), integrating by parts and dividing by \(j\) and the scalar normalizer. Each successive ratio \(I_{\ell+1}/I_\ell\), \(\ell\ge1\), is increasing. It is the logarithmic derivative of \(\int_{-1}^1 e^{s u}(1-u^2)^{\ell-1/2}du\), as follows by termwise integration of the exponential (the integral is proportional to \(s^{-\ell}I_\ell(s)\)). Its derivative is a variance. Projection and the spatial sandwich preserve the order. The remaining scalar ratio \(z_{\beta/2}/z_\beta\), \(z_s=e^{-s}\Psi(s\mathbf e_1)\), is bounded by the same polar estimate. The rest of the trace is a positive homogeneous power. This bounds the marked expectation uniformly. Sum Jensen's inequality over faces. Integrating \(-\partial_s\log Z_s=\mathbb E_s S_{\rm all}\) now gives
\[
 Z_{(1-\alpha)\beta}/Z_\beta\le \exp(C V\log(1/(1-\alpha))) ,
\]
where the subscripts here are **couplings**. Zero coupling is immediate.

For clarity, the chessboard inequality needed here follows directly by trace Hölder. Place \(e^{\alpha\beta S}\) in each marked tile and \(1\) elsewhere. Cut along site planes at tile boundaries perpendicular to one axis, with an even number \(n\) of strips. The integral is the trace of the product of their kernels, on links tangent to the cutting planes. Split weights of faces lying in the cutting planes in halves, and integrate all other links within their strips. Each inserted function is interior. The kernels are bounded on spaces of finite measure. Hölder with exponent \(n\) replaces the integral by at most the geometric mean of the \(n\) integrals with one strip alternately reflected and repeated. Indeed the \(n\)-th power of its Schatten norm is \(\operatorname{Tr}(K^*K)^{n/2}\), and reflection reverses normal links and preserves the real Wilson weight. Divide by the unchanged ordinary partition function. Iterate along the other axes. Each original tile contributes a factor with exponent \(1/\#\mathrm{tiles}\). An unmarked tile gives one. A disseminated marked tile is bounded by the ratio above because its interior sums are disjoint. As \(V/\#\mathrm{tiles}=b^4\), this and (6) prove (5). This use of the surrounding faces is important when the four spatial staples cancel. Paying exactly the entire incident action would leave a zero-coupling normalizer with a power of \(\beta\) per mark.


### I.4 · Removing links chosen independently of the field

**PROVED** For a uniform \(s\)-subset \(M\subseteq I\), chosen independently of the field, \(0\le s\le m\), \(m\ge1\),
\[
 \mathbb E_M L(M)
 \le 4d_t+4\sqrt{d_t}\,[\exp(C_b s^2/m)-1]^{1/2}.                   \tag{7}
\]
Refill the missing links by independent \(\rho_e\)'s and write \(X'\) for the result. Every spatial staple used in this rule belongs to the observation \(X_{M^c}\). Thus \(v_{X'}\) is a randomized predictor independent of the missing true spins given the observation and \(M\). Its mean squared error bounds (1) from above. Split \(v_X-v_{X'}\) through \(v_U\), \(U\) the previous slice. Given \(\mathcal F\), with the mask **averaged out**, the likelihood of the new filling relative to the old one is
\[
 R=\mathbb E_M\prod_{e\in M}\rho_e(X_e)/q_e(X_e).
\]
It has conditional mean one. Two independent masks \(M,M'\) give
\[
 \mathbb E R^2
  =\mathbb E_{M,M'}\mathbb E\prod_{e\in M\cap M'}(1+K_e)
  \le\sum_{J\subseteq I} C_b^{|J|}\Pr(J\subseteq M)^2
  \le (1+C_b s^2/m^2)^m .
\]
For the last step sample without replacement, so the inclusion probability is at most \((s/m)^{|J|}\). With \(D=\|v_X-v_U\|^2\le4\), the second leg of the split has mean square \(\mathbb E[R D]\le d_t+2\sqrt{d_t}\sqrt{\mathbb E R^2-1}\) by Cauchy–Schwarz. The squared triangle inequality proves (7). In particular the intersection of two masks, rather than their union, is what we have to pay for.

**PROVED** On a cubic spatial box of side \(2t\), \(m=m_0\asymp_b t^3\), assume \(N_{t/2}\) bounded independently of \(t\). For \(s=\lfloor c_b\sqrt{m\log t}\rfloor\) with a sufficiently small positive fixed \(c_b\), (7) tends to zero by a power of \(t\). A uniformly random ordering to that depth therefore has \(L(M_*)=o(1)\) with probability tending to one, by Markov's inequality. The same event pays for both unnormalized trace ratios, every preceding removal in **any** order of those links and the sum of the absolute signed changes (3). This gives a deterministic existence assertion, with no requirement to recognize which configurations have cancelling staples. At \(s\) of order \(\sqrt m\) the bound on the expected loss is \(O_b(t^{-1/2})\), so the mean increment of (1) over those first removals is \(O_b(t^{-2})\). For any **fixed** single spatial link take \(m=s=1\) and translate the tiling. This gives \(O_b(t^{-1/2})\) loss, also for the absolute value of (3) from the untouched slab by (2). The single-link estimate and the averaged estimate have different quantifiers.

**CITED, applied conditionally.** These trace-size hypotheses hold under the SA inputs at `library/cmtek-checkuvanchor-astra62.md` 38–58, 62–96, `library/cmteu-check-coarse-links.md` 30 and `library/cmtew-crux-gpt-6.3-astra.md` 30–64. They are readings of an unrefereed construction. I have not run that construction. In fact one can use just the terminal two-size estimate here, by choosing \(r\) large enough. Keep one common table, \(L,M,\delta\), one \(0<g_0<\delta\), \(a=L^{-k}\), and the actual positive inverse square of the least root at every late \(k\). Use the floor through \(k\) and terminal \(1\le x_k\le W'\) from the cited inputs. Choose fixed \(r\) a multiple of \(2b\) and \(2L\) so \(n=r/2\) meets the block and \(n_S(W')^{1/100}\) lower bounds. Set \(t=rL^k\). The same coupling is used on the auxiliary cubes of all sizes.

**PROVED given those inputs.** At fixed cutoff the density \(f=\log Z/V\) decreases weakly in each side. Indeed as a function of time it is \((\log\lambda+u^{-1}\log N_u)/|B|\), with \(N_u\ge1\) decreasing. Rotate the lattice to vary other sides. Its infimum \(p_k\) is the growing-cube limit, bounded below by the pointwise action bound. Apply the two-size estimate at \(n,n'\) from the cited L1, divide by \((n'L^k)^4\) and send the admissible \(n'\) to infinity at this cutoff. This gives \(f((t/2)^4)-p_k\le C(1+\log W')a^4\). For the box \((2t)^3\) and time \(t/2\), \(\log\lambda\ge p_k |B|\) by the infinite-time limit. Thus \(\log N_{t/2}\le C(1+\log W')a^4 (2t)^3(t/2)\), uniformly. No smallness of the right side follows. This argument places (7) on one set of admissible SA boxes without inserting an October or a limiting-continuum coupling.

**ARGUED, first failure of iteration.** This is a bound on the beginning of the sequence requested in row 2450. A depth of order \(t^{3/2}\sqrt{\log t}\) is still a vanishing fraction of the spatial slice. Taking \(s\) proportional to \(m\) in (7) gives a useless exponential. Restarting (7) after each batch assumes a fresh six-plaquette conditional and the same observation. The compressed slab has neither established property. Multiplying the number of batches by the single-batch bound would also fail. The next problem is to transport information through many *successive* removals or give a different observation whose unresolved part has provably small total effect.


## Experiment II · cut off the energies of spatial boxes before joining them

**ARGUED** The preceding loss depends on what information an observer keeps. A different definition changes the scaling. Retain a **space of functions** on each box, including the degrees of freedom at its boundary. Use the spectrum of the interacting open box to choose it. Put back the Wilson faces between boxes at full strength. Ask how much a local discarded state can gain upon that restoration. An area cost for that question can be affordable even when the same area cost in the final fold would be disastrous. This is the separation between the price of a comparison and the price of a proof by contradiction that I took especially from `A`, `B` and `R`.

**ARGUED** This is my preferred partial result. Under the SA pressure inputs it gives a product of local spaces of log dimension **sublinear in their lattice volume**, and bounds the loss for both traces at once. The local spaces are chosen from boxes much smaller than the target torus. The small error holds even for a replacement at **every** fine time step. No assumption about an eigenvalue gap enters. Consequently this is a reduction of the variables, with a new question about the retained operator. It cannot by itself select a massive regime.

**CITED** Related cuts in the lane are `library/gap-block-astra.md` 324–407 (spin cutoff for a charged block norm, half kernel and Schur complement) and `library/gap-solve20-astra62.md` 15–85 (positive Taylor cutoff and quadrature on links, also controlling traces). The following uses local **many-link energies** and the same raw interbox action in the numerator and denominator. Its rank bound is on the number retained per box, with multiplicities. The simple \(O(\log n)\) single-link degrees in the cited quadrature by themselves allow log dimension of order \(b^3\log\log n\) on a side-\(b\) box at \(\beta=O(\log n)\). I do not infer that many states are necessary for quadrature. Here and below the symbols for tile sizes are local to each experiment.

### II.1 · A finite-cutoff comparison

**PROVED** Use the previous Wilson conventions, now keeping the unnormalized \(T\). Partition the spatial sites of a cubic torus of side \(n\) into boxes. Assign **every positive spatial link to its starting site**, including links crossing a box boundary. The following definitions make sense for any group of these sites \(B\), including its complement. Let \(E_B\) be its assigned links. Use the actual endpoints for the gauge action. Write
\[
 K_B=M_B\, \Pi_{\mathrm{int},B}\, C_B\,M_B.
\]
Here \(C_B\) is the product of one-link convolutions of kernel \(\exp[-\beta(1-x\cdot y)]\) on \(E_B\). \(M_B\) is half the spatial Boltzmann weight (square root) for the faces with every edge in \(E_B\). \(\Pi_{\mathrm{int},B}\) averages the gauges at vertices with *all* incident spatial links in \(E_B\). No boundary gauge index has been declared trivial. These are positive trace class transfers by the argument in I.1. Each commutes with the action of all vertices on its own factors. In fact the convolution commutes with simultaneous endpoint rotations and the included face weights are invariant. Each \(K_B\) has a simple positive top \(\lambda_B\). The kernel is continuous strictly positive on a compact space. Taking absolute values strictly increases the Rayleigh quotient of a real sign-changing maximizing function, and two positive eigenfunctions cannot be orthogonal. The positive unit top is therefore invariant under *all* endpoint gauges, also at boundary vertices.

Let \(\Pi\) be the full gauge projection and \(D\) the multiplication by the square root of the product of spatial weights on the faces crossing the partition. They commute. With \(c_B\) the number of spatial faces meeting both \(E_B\) and its complement, and \(D_B\) defined using just these faces,
\[
 T=D\,\Pi\Big(\bigotimes_B K_B\Big)\Pi D,\qquad
 T=D_B\,\Pi(K_B\otimes K_{B^c})\Pi D_B,\qquad
 e^{-\beta c_B}\le D_B\le1.                                      \tag{8}
\]
All interior projections are absorbed by \(\Pi\). The electric kernel is a product before gauge integration and every spatial face has been counted once across the two halves. Test the second identity on \(D_B^{-1}(\psi_B\otimes\psi_{B^c})\) using the unit tops just proved invariant. It follows that
\[
          e^{-2\beta c_B}\lambda_B\lambda_{B^c}\le\lambda
                         \le\lambda_B\lambda_{B^c}.                \tag{9}
\]
The denominator in a local comparison involves **only that box's boundary**, regardless of the number of other boxes.

**PROVED** Choose \(s_B>0\). Retain the spectral subspace \(V_B\) of \(K_B\) for eigenvalues at least \(\lambda_B e^{-E_B^*}\), where
\[
 E_B^*=2\beta c_B+s_B .
\]
Use \(K_B^{<}\) for the retained low-energy part and \(K_B^{>}\) for the rest. Both are positive and commute with all endpoint actions. Form \(T_{\cal J}\) by replacing \(K_B\) by \(K_B^{<}\) on a subset \({\cal J}\) of the boxes in (8). For \(B\notin{\cal J}\),
\[
 0\preceq T_{{\cal J}\cup\{B\}}\preceq T_{\cal J}\preceq T,\qquad
 \|T_{\cal J}-T_{{\cal J}\cup\{B\}}\|\le e^{-s_B}\lambda.           \tag{10}
\]
Indeed the positive difference, with \(K_B^{>}\) in the \(B\) slot, increases in positive operator order if all other truncations are undone. With just this slot changed the operator equals \(D_B\Pi(K_B^{>}\otimes K_{B^c})\Pi D_B\). To verify regrouping, move all spatial half weights off \(B\) past the full projection. They act only on the other factors. The additional interior projections of the merged complement can be inserted next to \(\Pi\) and then moved across those invariant weights. The norm is at most \(\lambda_B e^{-E_B^*}\lambda_{B^c}\). Use (9). This order argument avoids a product of all the interface prices.

Every electric flip preserves the included face weights of each \(B\), commutes with the interior vertex projections and acts by simultaneous signs on link pairs of the convolution. Thus the operators respect each electric sector, with no sign assumption on the kernels of the truncated operators. Translation by a single site can be broken. No momentum is dropped from a trace.


**PROVED** Let \(F\) be the identity or an electric-sector projection. Define
\[
 Z_{{\cal J},F}(u)=\operatorname{Tr}F T_{\cal J}^{u}.
\]
For each integer \(u\ge2\) the actual one-removal bound is
\[
 0\le\frac{Z_{{\cal J},F}(u)-Z_{{\cal J}\cup\{B\},F}(u)}{\lambda^u}
          \le u e^{-s_B}\operatorname{Tr}F P^{u-1}.                  \tag{11}
\]
To see it, order eigenvalues in this sector, padding with zeros. Each decrease is between zero and \(e^{-s_B}\lambda\) by (10) and the variational characterization. Apply \(x^u-y^u\le u(x-y)x^{u-1}\) and dominate the ordered list by the original one. Alternatively, differentiate the trace along the positive line segment joining the two operators. Cyclicity pairs the positive difference with \(u\) times the \((u-1)\)-st power on that segment. Bound the difference by its norm times the identity and then use eigenvalue monotonicity for the trace of that power. Both arguments avoid any claim that a power preserves operator order.

**PROVED** Sum the right side of (11) over boxes. Write \(\epsilon_u=u N_{u-1}\sum_B e^{-s_B}\). When \(\epsilon_u<1\), the total decrease of the **ordinary** log mass at \(u\) is at most \(-\log(1-\epsilon_u/N_u)\). For \(u=t,2t\) the sum of absolute changes in (3), now with \(B_{\cal J}=T_{\cal J}^{t/2}\), is bounded by twice this log allowance at \(t\) plus the allowance at \(2t\). Formula (11) gives absolute sector errors in the original units, even if a sector cannot be used as a denominator. Within a single discarded part one may use an increasing sequence of discarded spectral projections commuting with the symmetries. Monotonicity pays for the intermediate changes with the same total endpoints. This observation uses no enumeration of the eigenvalues.

**PROVED** With all boxes truncated, the remaining nonzero spectrum and the power traces are those of a finite positive operator. Let \(J\) include \(\mathcal V=\bigotimes_B V_B\) and \(K\) be \(\bigotimes_B K_B|_{V_B}\). Put
\[
 W=D\Pi J K^{1/2},\qquad
 \mathcal S=W^*W=K^{1/2}J^*\Pi D^2\Pi J K^{1/2}.                      \tag{12}
\]
Then \(T_{\rm all}=WW^*\). Singular vectors give the assertion, also by sector. The matrix involves the exact Haar average and spatial weights between boxes, evaluated between boundary vectors. Neither their positivity as *entries* nor a bound on their correlations has been assumed. This construction uses eigenfunctions and integrals of continuous local models. A finite-dimensional conclusion does not furnish exact evaluated matrix entries.

### II.2 · How many local states are paid for

**PROVED** For a rectangular \(B\) of three sides in \([b,2b]\), \(b\ge3\), embedded without wrap in a larger torus (sides strictly smaller than the corresponding periods), \(c_B=O(b^2)\). Use an auxiliary periodic spatial torus of the same three sides, with the same \(\beta\), transfer \(T_B^{\rm per}\), top \(\lambda_B^{\rm per}\) and \(N_d(B)=\operatorname{Tr}(T_B^{\rm per}/\lambda_B^{\rm per})^d\). For every integer \(d\ge3\),
\[
 \log\dim V_B\le d s_B+C\beta b^2d+\log N_d(B).                    \tag{13}
\]
Indeed the products in \(\operatorname{Tr}K_B^d\) integrate exactly the same number of spatial links as in the periodic comparison, by the start-site convention. Identify outgoing links with wrapping links. The interior temporal links are Haar gauges in both integrals. Insert dummy probability Haar gauges for all remaining sites in \(B\) on the open side. There the corresponding time links and gauges on outside endpoints are fixed to the identity in the integrand. All spatial and temporal terms agree away from a bounded-thickness boundary layer. Only \(O(b^2)\) terms per time can differ or be absent, since each site belongs to a bounded number of faces. Each deficit ranges over \([0,2]\). Thus the absolute log difference of the two traces is at most \(C\beta b^2 d\), by pointwise comparison. Take \(d\)-th roots and let \(d\to\infty\) at fixed box to compare the tops, using the trace class power sums. Consequently \(\operatorname{Tr}(K_B/\lambda_B)^d\le e^{C'\beta b^2d}N_d(B)\). Every retained eigenvalue contributes at least \(e^{-dE_B^*}\). This proves (13).

**CITED and PROVED conditional on the following input.** I use the *all-scale* version of L1 in `library/cmtek-checkuvanchor-astra62.md` 38–48 with the common choice there at 89–96 and the increment bound at `library/cmteu-check-coarse-links.md` 30. Precisely, along that one SA family one has \(1\le x_i\le W'+2B_0(k-i)\) for \(0\le i\le k\), and \(\beta=x_0=O(1+k)\). At each such \(i\) one can apply the two-size estimate to \(qL^i,q'L^i\), \(q'\ge q\), \(q,q'\) multiples of \(L\) at least \(\max(LT.n_0,n_S x_i^{1/100},1)\). All constants are fixed along that family. No use of a flow below its floor. The following is a moving-size consequence of these premises.

Write \(n=2t=2rL^k\) as in I.4. Choose a multiple \(q_k\) of \(L\) covering the preceding maximum for **all** \(i\), of size \(O((1+k)^{1/100})\). For \(q_k\le d\le b\) and \(d\le q_k L^k\), take the largest \(0\le i\le k\) with \(q_k L^i\le d\). Then \(L^{-i}\le L q_k/d\). The argument by increasing \(q'\) at fixed cutoff in I.4 gives
\[
 f((q_k L^i)^4)-p_k\le C(1+\log x_i)L^{-4i}.
\]
The box with time \(d\) and spatial sides those of \(B\) has all periods at least \(q_k L^i\). Monotonicity and the infinite-time lower bound for \(\log\lambda_B^{\rm per}\) give
\[
 \log N_d(B)\le C (1+\log(2+k))\,q_k^4\, b^3/d^3.                   \tag{14}
\]
This step moves from admissible cubes to rectangles **in the direction of the known order**. Neither an infinite-volume rate nor a continuum spectral assertion was used.

**PROVED given the same inputs** Choose \(b\) of order \(n^\gamma\), \(0<\gamma<1\), partitioning each side into comparable integer intervals (take \(\lfloor n/b\rfloor\) and distribute the remainder). Take \(d=\lceil b^{1/4}\rceil\), and \(s_B=(p+6)\log n\) for a fixed \(p>0\). All size hypotheses hold eventually, including \(d\ge q_k\). Since \(q_k^4(1+\log(2+k))=O(1+k)=O(\log n)\), (13)–(14) imply
\[
       \log\dim V_B=O_p(b^{9/4}\log n),\qquad
       \log\dim\mathcal V=O_p(n^3 b^{-3/4}\log n).                 \tag{15}
\]
The same local exponent holds with a fixed number of comparable proper boxes in each direction if \(b\) is of order \(n\). The error allowances in (11) and the summed absolute log changes are \(O_p(n^{-p})\). Indeed the number of boxes is at most \(n^3\), the periods are \(O(n)\), and \(N_{u-1}\le N_{t/2}=O(1)\). The bounds have the same coupling, family and box as the last fold. Equivalently one can achieve exponentially small error in \(b^2\) by adding \(b^2\) to \(s_B\) at these scales. The new \(d b^2\) fits (15).


### II.3 · An actual subspace on one slice

**PROVED** The space \(V_B\) alone need not capture the output of \(T\) in its slot. The left factor \(D_B\) in (8) mixes local energies. Enlarge \(V_B\) to
\[
 U_B=\operatorname{span}\{p\,v:\ v\in V_B,\ p\text{ a polynomial on links of }E_B
         \text{ occurring on crossing faces}\},
\]
with degree at most \(C H\) per such link, for \(H=\lceil C(\beta+s_B+\log(2+c_B))\rceil\) and sufficiently large absolute constants. Let \(Q_B\) be its orthogonal projection extended by the identity off the box. These spaces respect all vertex actions and center cuts since these act linearly on each link. For a side-\(b\) box as in (13),
\[
 \log\dim U_B\le\log\dim V_B+C b^2\log(2+H),\qquad
 \|(I-Q_B)P\|\le 2e^{-s_B}.                                         \tag{16}
\]
For the first inequality count monomials by bounding each of four real coordinate exponents separately. For the second, truncate **only** that box, costing \(e^{-s_B}\) by (10). In the *left* crossing factor replace each square root by
\[
 e^{-\beta}\sum_{j=0}^{H-1}\frac{((\beta/2)(1+x))^j}{j!},
 \qquad x=\operatorname{Re}U_f .
\]
As in `library/gap-solve20-astra62.md` 17–25, this is a relative minorant with error \(\le2^{-H}\) for \(H\ge 2e\beta\). Indeed the relative tail of the exponential of \(u\in[0,\beta]\) is at most \((eu/H)^H\) by tilting the sum by \((H/u)^j\), with zero tail at zero. The product loss is at most \(c_B2^{-H}\le e^{-s_B}\). This replacement is multiplication on the left of the entire truncated transfer by a ratio within \(e^{-s_B}\) of one. Its norm cost in vacuum units is at most that much, by (10). The range before that crossing factor was in \(V_B\) on the box, by invariance under \(\Pi\). After replacement it is in \(U_B\), since each link has bounded incidence. Projection minimizes the remaining norm error. No approximation to the other slots is needed.

**PROVED** For a subcollection take \(Q=\prod Q_B\). In (1)–(3) one can now use this range, with inclusion for \(C\), **on the unmodified slab**. In particular
\[
 \operatorname{Tr}(I-Q)P^t
 \le 4N_{t-2}\sum_B e^{-2s_B}.                                    \tag{17}
\]
Indeed the commuting projections give \(I-Q\preceq\sum_B(I-Q_B)\). Factor off one \(P\) on each side of the trace and apply (16). Take \(t\ge4\). In vacuum units this is the loss \(N_t L\) used in (2), and increases monotonically under successive restrictions, for *any order*. For a unit vector in the spectral subspace \(P\ge r_0>0\), its squared distance from the product range is at most \(4r_0^{-2}\sum_B e^{-2s_B}\), by applying (16) after inversion on that subspace. In (15) the enlargement is lower order for either error choice. The one-slice conclusion is useful for making intermediate tests before any final smoothing. There is no claim that this is conditional expectation on a subset of gauge links.

## Experiment III · reflect two coordinates together

**ARGUED** Can one get all the way down to a surface cost? A one-sided open-box comparison keeps paying for that surface over \(d\) time steps in (13). Instead, change what gets glued. Test *all* correlations of one side of a slice with the other by a contraction. Reflect both ends of a thick slab to get a partition integral with singularities only where **two** planes meet. It can be read in either direction. Decrease the two lengths alternately. This is a use of the change of description in the tensor papers and the crossed-period argument of the spin papers. The observable and the desired bound here are different.

### III.1 · A partition function with two readings

**PROVED** Take spatial sides \(2w,l_2,l_3\), \(w\ge2\), \(l_2,l_3\ge3\), \(A_\perp=l_2l_3\), and a slab of integer time height \(h\ge2\). Use \(T_{2w}\) at these spatial sides. Let \(p\) be the fixed-cutoff pressure infimum from I.4. Define \(F(w,h)\) as follows.

* On the torus with periods \((2w,2h,l_2,l_3)\) require link variables to be invariant under \((x,t)\mapsto(-x,-t)\) with the other coordinates unchanged. Invariance means that a reversed link has inverse value. Integrate **one** normalized Haar variable per unoriented link orbit. Use **half** the total ordinary Wilson action of the doubled torus, including for plaquettes fixed by this half-turn.
* Equivalently, in a spatial slice let \(\sigma_w\) be the measure which identifies links under \(x\mapsto-x\) with the same rule. Use one Haar per orbit, including the free tangent links at \(x=0,w\). Then
\[
 F(w,h)=\iint T_{2w}^{h}(X,Y)\,d\sigma_w(X)d\sigma_w(Y)=F(h,w).
                                                                     \tag{18}
\]

To verify (18), no edge along a reflected direction is its own reverse, since an edge midpoint is a half-integer and the period is even. The intermediate slices \(0<t<h\) and the time links from \(t=0\) up to \(t=h-1\) each supply one free representative per orbit in the corresponding open strips. The end slices have exactly the law \(\sigma_w\). Temporal plaquettes come in pairs represented once inside the slab, as do the strictly interior spatial plaquettes. Each spatial plaquette on an end slice is included at half weight in that slice, also if its entire boundary is fixed. These are precisely the integrated time links and two half weights of \(T_{2w}^h\). Exchange the two directions on the doubled torus to get symmetry. There is no Dirac density relative to unconstrained Haar in this formula.

**PROVED** Write \(\mathcal F(w,h)=\log F(w,h)-2whA_\perp p\) and \(g(w)=\log\|T_{2w}\|-2w A_\perp p\ge0\). For \(h\ge h'\ge2\),
\[
 \mathcal F(w,h)\le\mathcal F(w,h')+(h-h')g(w).                       \tag{19}
\]
In (18) absorb a power on each end into \(T_{2w}\sigma_w\), a bounded continuous vector. The remaining power increases by \(h-h'\). The spectral theorem gives the norm factor in (19). Exchanging \(w,h\) gives its companion. In particular there is **one** smaller integral after each shortening. Taking an independent absolute bound at each point of the folded face would lose this property.


### III.2 · What quantity does (18) see?

**PROVED** Split each slice into the links starting at \(0\le x<w\) and all other links. This gives ordinary tensor factors of link \(L^2\), before imposing gauge invariance. For a vector \(\psi\) write \(\|\psi\|_{\rm Sch,1}\) for the sum of Schmidt coefficients in this split, possibly infinite. Let \(R\) rearrange the kernel of \(T_{2w}^h\) as an operator between the *pairs* of right and left end data, placing the left links at times 0 and \(h\) in one index, the right links at both times in the other. In trace norm,
\[
       \|R(T_{2w}^h)\|_1\le \exp[C A_\perp\log(2+\beta)]\, F(w,h).
                                                                    \tag{20}
\]

Here are the details, including the fixed-plane indices. Use \(a\) for the pair of left end data off the fixed planes, and \(b\) for the *reflected* pair of right data off those planes. These data include all the \(x\)-links of their respective halves. Let \(z=(z_L,z_R)\) be the tangent spatial links at the two end slices on the two fixed planes, assigned by their starting sites. For a fixed \(z\) the kernel in \(a,b\) has the form
\[
        K_z(a,b)=\int H(a,z,y)H(b,z,y)\,dy,\qquad
        F(w,h)=\int F_z\,dz,\quad F_z=\int H(a,z,y)^2\,da\,dy.       \tag{21}
\]
Indeed \(y\) consists of all the remaining links tangent to those planes, including the temporal links there. No plaquette touches both open halves. Put half of each plane contribution in each factor and integrate the interior of its half. The changes of variables on the other half preserve Haar and the Wilson action. This proves the Gram formula and its diagonal integral is exactly the constrained gluing (18). All weights are real, strictly positive and bounded. In particular the Gram operators are trace class, with trace \(F_z\) by the square-integrable factorization. The assigned factors \(z_L,z_R\) remain parts of the two Hilbert spaces in (20). Treating (21) at one fixed \(z\) as the whole rearrangement would be incorrect.

Partition the possible values of each link of \(z\) into cells of diameter \(O((1+\beta)^{-1})\), each of Haar mass at least \(c(1+\beta)^{-3}\). For instance use a maximal separated net at that spacing and break distance ties measurably. Each Voronoi cell contains an open ball of half the spacing, with mass bounded below by the sphere area formula. Take a product cell \(J=J_L\times J_R\), center \(z^*\). There are \(O(A_\perp)\) incident factors in the two unintegrated copies of the half action. The real plaquette trace is multilinear in its quaternion entries, including inverted ones. On changing \(z^*\) to \(z\), its difference expands in a bounded number of products of coordinate differences and other bounded coordinates, with at least one difference in each product. Thus the log ratio of the two half integrands at \(z\) and \(z^*\) is a sum of products
\[
        p_L(z_L)p_R(z_R) f(\text{left data},y)g(\text{right data},y)
\]
whose sum of products of sup norms is at most \(C A_\perp\). The data include all interior integration variables in their own halves. This bound follows face by face from \(\beta/(1+\beta)\le1\), with plane factors depending only on \(z,y\). In particular \(F_{z^*}\le e^{C A_\perp}F_z\) on \(J\).

Expand the exponential of this sum by its series, now with sum of products of sup norms at most \(e^{C A_\perp}\) by the factorial denominators. At fixed \(y\) every term times the original weights at \(z^*\) integrates into a product of a function of \((a,z_L)\) and one of \((b,z_R)\). The first function in absolute value is bounded by \(\|p_L\|_\infty\|f\|_\infty \mathbf1_{J_L}H(a,z^*,y)\), and likewise on the right. The trace norm of the corresponding rank-one operator is the product of their \(L^2\) norms. Integrate in \(y\) and sum the absolutely convergent series. The trace norm cost on \(J\) is at most
\[
 e^{C A_\perp}|J|^{1/2}F_{z^*}
 \le e^{C' A_\perp}|J|^{-1/2}\int_J F_z\,dz .
\]
Here \(|J|\) is its product Haar mass. The inverse square root is \(\le\exp(C A_\perp\log(2+\beta))\). Sum over the cells. Absolute summability in trace norm justifies the construction and the resulting kernel agrees in \(L^2\) by the pointwise expansion. This proves (20).

**PROVED** Put \(\lambda=\|T_{2w}\|\). Every unit vector \(\psi\) in the spectral range \(P\ge r_0>0\), including any superposition in it, satisfies
\[
 \begin{split}
 (\lambda r_0)^h\|\psi\|_{\rm Sch,1}^2 &\le \|R(T_{2w}^h)\|_1,\\
 2\log\|\psi\|_{\rm Sch,1}
   &\le C A_\perp\log(2+\beta)+\mathcal F(w,h)+h\log(1/r_0).        \tag{22}
 \end{split}
\]
Indeed \(T_{2w}^h\succeq(\lambda r_0)^h|\psi\rangle\langle\psi|\). Write a Schmidt expansion \(\sum s_j u_j\otimes v_j\) with orthonormal lists. Test on \(V_m=\sum_{j\le m}u_j\otimes v_j\). In the rearrangement the test becomes the pairing with the tensor product of a partial isometry and its conjugate, of norm at most one. Explicitly the left functions \(\overline{u_j}\otimes u_i\) and the right functions \(\overline{v_j}\otimes v_i\), \(i,j\le m\), are each orthonormal lists. Conjugation or reflection of a whole list preserves this fact. Trace duality bounds the pairing by (20), independently of \(m\). Let \(m\) grow and use \(g(w)\ge0\). No claim that rearranging an arbitrary positive operator preserves its positivity is needed.


### III.3 · A surface estimate on the SA boxes

**PROVED given the all-scale input of II.2** Take \(2w=l_2=l_3=n\), even, \(n=2rL^k\), and \(h=w\). Increase \(q_k\) if necessary to be at least four, with the same order as in II.2. At integer \(q_k\le m\le w\), the proof of (14) with the transfer time sent to infinity gives
\[
 0\le g(m)\le C A_\perp\,q_k^4(1+\log(2+k))/m^3.                    \tag{23}
\]
The periods for this transfer are \(2m,n,n\), and the pressure comparison uses a cube of side at most \(m\). The condition \(m\le q_kL^k\) holds by choosing \(q_k\ge 2r\) once. With \(m'=\lceil m/2\rceil\ge q_k\), (19) twice costs \((m-m')[g(m)+g(m')]\) in going from \((m,m)\) to \((m',m')\). Stop when \(m<2q_k\). The sum of the inverse squares of the successively halved sides is \(O(q_k^{-2})\) by a geometric series. At the last size \(F\le1\), and \(-p\le C\log(2+\beta)\). For this last fact, restrict every link on the ordinary torus to a ball of radius \((1+\beta)^{-1/2}\) about the identity. By the product distance inequality each face then has deficit at most \(C/(1+\beta)\), and each link costs at most \(C\log(2+\beta)\) in log mass. Take the infimum of pressure. It follows from (22) that
\[
       2\log\|\psi\|_{\rm Sch,1}
         \le C n^2(1+k)^{1/50}\log(2+k)+w\log(1/r_0).              \tag{24}
\]
In particular this covers the vacuum and every vector in every fixed bounded physical energy window. Even \(r_0=1/2\) works at the stated surface order. For a vacuum on a single torus no symmetry of the vector was used beyond its membership in the spectral subspace. Entanglement here is computed in the ordinary extended link space. This is a bound up to a small power of a logarithm and a log-log factor, **not** a Wilson loop area law.

**PROVED** The von Neumann entropy of the reduced state of any such unit vector is at most \(2\log\|\psi\|_{\rm Sch,1}\). Indeed apply Jensen with probabilities \(s_j^2\) to \(\log(1/s_j)\), ignoring zeros. For any \(R\ge1\), keeping the largest \(R\) Schmidt values loses squared norm \(\le \|\psi\|_{\rm Sch,1}^2/R\) since all later values are at most \(\|\psi\|_{\rm Sch,1}/R\). Both bounds apply without a spectral gap.

### III.4 · Intersections and a single observation that works for the trace

**PROVED** The following elementary approximation estimate avoids assuming compatible Schmidt bases. Let a unit vector on \(A,B,C,D\) be within distances \(\epsilon_1,\epsilon_2\) of subspaces of dimensions \(R,S\) in slots \(AB,BC\) respectively, tensored with the full other slots. Then for \(0<\delta<1\) its **squared** distance from a space in \(B\) of dimension at most \(R\lceil RS/\delta^2\rceil\), tensored with the other slots, is at most \(\epsilon_1+\epsilon_2+\delta\).

Let \(P_1,P_2\) be the two projections. In each orthonormal basis vector \(u_i\) of the \(AB\) space keep the first \(m=\lceil RS/\delta^2\rceil\) Schmidt directions on \(B\), taking their combined span with projection \(Q\). The contraction with \((1-Q)u_i\), viewed as a map between the \(A\) and \(B\) spaces up to conjugation, has operator norm at most \(1/\sqrt m\) by the tail singular values. For the unit vector \(\xi\), replace the bra and ket **separately** in \(\langle\xi,(I-Q)\xi\rangle\) by \(P_1\xi=\sum_{i\le R}u_i^{AB}y_i^{CD}\) and \(P_2\xi=\sum_{j\le S}v_j^{BC}z_j^{AD}\). This costs at most \(\epsilon_1+\epsilon_2\). Here the \(v_j\) are orthonormal and \(\sum\|y_i\|^2,\sum\|z_j\|^2\le1\). Each remaining summand has modulus at most \(\|y_i\|\|z_j\|/\sqrt m\). Contract on \(B\) first with the above operator and the unit vector \(v_j\), then apply Cauchy–Schwarz on the other slots. Summing gives at most \(\sqrt{RS/m}\le\delta\). This proves the claim. Projecting successively and then taking a tail on the output would give no such estimate automatically.


**PROVED given (24) and I.4's bounded \(N_{t/2}\)** Put \(t=n/2\) even. For any fixed \(p_1>0\), in *any* partition into axis-aligned boxes of sides at most \(n/2\), there are gauge- and cut-invariant local spaces whose product projection \(Q\) satisfies
\[
 \begin{split}
 \log\dim U_B' &\le C n^2(1+k)^{1/50}\log(2+k)+O_{p_1}(\log n),\\
 \operatorname{Tr}(I-Q)P^t&=O_{p_1}(n^{-p_1}).                       \tag{25}
 \end{split}
\]
The bound is per box, in terms of the large side \(n\), so (15)–(17) can be better for small boxes. Choose whichever construction is cheaper for each size.

To prove (25), the half-tori estimate applies after translation and permutation in each direction, since these unitaries commute with the normalized transfer and the estimate allows every vector in the specified range. A circular interval of sites of length at most half the period is the intersection of the two half intervals with its left and right endpoints respectively. Thus every such box of start sites is an intersection of at most six half-tori, with exactly the link assignments in (20). For each unit vector with \(P\ge1/2\), the Schmidt tail estimate following (24) gives accuracy \(n^{-a}\) in norm on a half-torus, with log dimension bounded by the right side of (25) with \(O_a(\log n)\). Iterate the preceding intersection lemma at most five times. For a desired norm error \(\epsilon\in(0,1)\) at each output, ask the two inputs for norm error \(\le\epsilon^2/3\) and take \(\delta=\epsilon^2/3\). A fixed number of such iterations starting from any inverse power of \(n\) as the final tolerance requires only inverse powers at the leaves. The log dimensions increase by at most fixed multiples plus \(O_a(\log n)\).

For a common subspace set \(\eta=n^{-p_1-5}\), and select eigenvectors with eigenvalues \(v_i\) of \(P\) such that \(v_i^{t/2}\ge\eta\). For large \(n\) they all have \(v_i\ge1/2\), and they number at most \(N_{t/2}/\eta\). The omitted sum of \(v_i^t\) is \(\le\eta N_{t/2}\). Take the local span of their approximants of norm error \(\le\eta\) in a fixed box. Its dimension \(R\) obeys the first bound of (25) and it leaves at most \(O(\eta)\) mass in the partial trace of \(P^t/N_t\) on the box. To preserve symmetry, take instead the spectral projection of this partial trace for eigenvalues \(\ge\eta/R\). Its rank is at most \(R/\eta\). Its omitted mass is at most the previous loss plus \(\eta\), by testing the discarded positive operator on the previous span and its orthogonal complement. Indeed on that span its operator norm is at most \(\eta/R\), and off it the operator is bounded above by the full reduced density. The partial trace commutes with each local factor of every global vertex transformation and of every electric cut since these symmetries act as tensor products. Thus the new projection is invariant. Sum the losses over at most \(n^3\) boxes and multiply by \(N_t=O(1)\) to obtain (25). Formulae (2)–(3) again control both original masses and every intermediate restriction. The spaces in (25) can depend on the full state. Recipe (16) has the separate advantage of depending only on open-box data, the coupling and the error allowance.

**ARGUED** These estimates distinguish two tasks often called compression. A time power has small effective rank immediately from a bounded earlier power trace. Its eigenvectors could still require a volume's worth of coordinates across a spatial division. Equations (18)–(25) constrain the latter problem. Neither small rank forces rank one. This remains a statement at a family of finite cutoffs.


### III.5 · The very short sizes independent of the SA input

**ARGUED** The small power \(1/50\) in (24) comes from ending the recursion where the available volume theorem stops. That is a poor place to pay the price of an entire box. At much shorter scales one can afford a direct weak-coupling calculation with a uniform error on the **whole** log partition function. The danger is a torus of almost commuting holonomies. Simply expanding around four identity holonomies, even after fixing a tree, could miss its contribution. The following proof only asks for an error of \(O(\log\beta)\) per torus.

**PROVED** For probability Haar and the action of I.1, let \(m\ge3\) be integral, \(V=m^4\), and define
\[
 \omega(p)=4\sum_{\mu=1}^4\sin^2(p_\mu/2),\qquad
 I=\int_{[-\pi,\pi]^4}\log\omega(p)\,\frac{dp}{(2\pi)^4}.
\]
Let \(c_0\) be the density at zero of normalized Haar in imaginary-quaternion exponential coordinates, with the Euclidean norm of \(\mathbb R^3\). As \(\beta\) increases, uniformly for \(m\le\beta^{1/42}\),
\[
 \log Z_\beta(m^4)
   = V\,\left[3\log c_0+\tfrac92\log(2\pi/\beta)-3I\right]
                        +O(\log\beta).                              \tag{26}
\]
Only the existence of the *same* bulk term at all such sizes will be used. No expansion at \(m\) exponential in \(\beta\) is claimed.

**PROVED, localization.** Use the rooted tree of paths from zero which first take all positive steps in the first coordinate to its representative in \([0,m-1]\), then the second, third and fourth in order. Set tree links to identity by vertex gauges. This preserves the partition function, with independent Haar on the \(3V+1\) remaining links. Conditional on tree links the unique gauges with root fixed transform all other independent Haar variables by fixed left and right translations. The tree variables then integrate to one. The argument concerns the product measure before weighting.

By the small-ball lower bound in III.3, discarding total deficit above \(C V\log\beta/\beta\) loses a relative amount at most \(e^{-V\log\beta}\), for \(C\) large. Every remaining face is at quaternion distance at most \(e_0=C m^2\sqrt{\log\beta/\beta}\) from one, since \(1-\operatorname{Re}q=|1-q|^2/2\). Interchanging adjacent steps in different directions changes parallel transport by at most \(e_0\), by bi-invariance. Let \(H_i\) be transport around the \(i\)-th positive axis cycle at the root. All nonwrapping links in tree gauge are within \(Cm^2 e_0\) of one. Wrapping links in direction \(i\) are within \(Cm^2 e_0\) of \(H_i\). Indeed append the link to the tree path, move its step into coordinate order, and in the wrapping case move the full \(i\)-cycle to the front. The remaining tree transports are identities. All words have length \(O(m)\), so \(O(m^2)\) interchanges suffice. Likewise interchange the two full axis cycles to get \(|H_i H_j-H_j H_i|\le Cm^2 e_0\).

There are commuting \(H_i'\) within \(C(m^2e_0)^{1/2}\) of all four. Write each quaternion as scalar plus vector. Their commutators as differences are twice the vector cross products. If the largest vector length is at most \((m^2e_0)^{1/2}\), round each quaternion to its nearest central sign. Otherwise project the vectors on the longest vector's line. All discarded components have length at most \(C(m^2e_0)^{1/2}\). Keep the scalar parts and normalize the projected quaternions. For large \(\beta\) this changes them by at most another constant times that bound and they lie in one circle. Use a \(1/\beta\)-net of the compact set of commuting quadruples, with centers in that set, of polynomial size in \(\beta\). A grid of ambient cubes meeting the set and one point from each gives such a net. Hence it suffices for an upper bound to consider polynomially many tree-gauge flat backgrounds \(U^0\), equal to one off the wraps and the corresponding commuting elements on the wraps, with
\[
 U_e=\exp(X_e)U_e^0,\quad X_e=0\text{ on the tree},\quad
 \max_e |X_e|\le\rho=Cm^2(\log\beta/\beta)^{1/4}.
\]
Use Euclidean coordinates on the chord space \(W\) of these \(X\)'s. The log density of product Haar on them is \((3V+1)\log c_0+O(V\rho^2)\) by the polar density \(c_0(\sin u/u)^2\). The error is \(o(1)\) throughout the range.


**PROVED, linear variables.** Give every Lie algebra array the ordinary sum-of-squares norm. Put
\[
 (S_i u)(x)=\operatorname{Ad}(U^0_{x,i})u(x+e_i),\qquad
 D_i=S_i-1,\qquad Du=(D_i u)_i,\quad
 (d X)_{ij}=D_i X_j-D_j X_i\quad(i<j).
\]
The flat shifts commute. The derivative at zero of the list of based face logarithms is \(d\), by expanding the four oriented links in order, using flatness for the reversed pair. A change of vertex coordinates has image \(\operatorname{ran}D\) in the linearization, up to the choice of sign. Let \(D_*\) be \(D\) restricted to vertex arrays zero at the root and \(G=\operatorname{ran}D_*\). Write \(J\) for orthogonal projection from \(W\) to \(G^\perp\), using \(W\) as a subspace of all link arrays. This is invertible, and
\[
 d X=d(JX),\qquad |\det J|=(\det D_*^* D_*)^{-1/2},
             \qquad \|J^{-1}\|\le C m^{5/2}.                         \tag{27}
\]
Indeed the map \((u,X)\mapsto D_*u+X\) has absolute determinant one because its tree block is triangular in vertex order with identity diagonal. Orthogonalizing the two blocks gives (27)'s determinant. To invert the projection, add a rooted gradient to kill the tree entries. The vertex value at the end of each path is a sum of at most \(4m\) such entries up to signs, bounded by \(C\sqrt m\) times the original array norm. Sum squares over \(V\) vertices and use the bounded norm of \(D\). Finally \(dD=0\).

For clarity, complexify orthogonally in color, using a common eigenbasis of the commuting adjoint holonomies. For each of the three colors write the four phases as \(\theta\in[-\pi,\pi]^4\), choosing opposite representatives for conjugate weights. One can take the real common axis and two conjugate transverse colors even at a half turn. A constant tuple of central signs just gives zero phases. The eigenfunctions of \(S_i\) are the normalized waves \(e^{i p\cdot x}/\sqrt V\) with \(p=(2\pi j+\theta)/m\), \(j\in(\mathbb Z/m)^4\). Indeed the boundary shift supplies exactly the missing phase. At such a frequency \(D\) has symbol \(z=(e^{ip_i}-1)_i\), with squared norm \(\omega(p)\). The squared curl norm on a vector \(a\) is
\[
 \sum_{i<j}|z_i a_j-z_j a_i|^2=|z|^2 |a|^2-|\langle z,a\rangle|^2.
\]
Let \(E\) be the subspace of transverse modes at \(j\ne0\) in all colors. It is the complexification of a real space because the choices are paired under conjugation. It lies in \(G^\perp\). On \(E\), \(d\) has three singular values \(\sqrt{\omega(p)}\) per frequency and color, all at least \(c/m\). The real dimension is \(9(V-1)\). Set \(K=G^\perp\ominus E\), of dimension \(12\). Then \(dK\perp dE\) since \(E\) is invariant under \(d^*d\). This construction never inverts the modes whose frequencies can approach zero with changing holonomies.

For each color the determinant of the rooted gradient Gram matrix is the principal cofactor of the vertex Laplacian. It is
\[
 \frac1V\sum_j \prod_{i\ne j}\omega((2\pi i+\theta)/m).
\]
For example take the diagonal entry at the root of the adjugate in the wave basis, extending by continuity through zero eigenvalues. Each root component has modulus \(V^{-1/2}\). The \(j=0\) summand has largest product since each coordinate of \(\theta/m\) is nearest zero modulo \(2\pi\). Thus this determinant is between \(1/V\) and one times that largest product. Combining the colors and transverse multiplicities gives
\[
 \log\frac{\sqrt{\det D_*^* D_*}}
             {\sqrt{\det ((d|_E)^*(d|_E))}}
 =-\sum_{\rm colors}\sum_{j\ne0}\log\omega((2\pi j+\theta)/m)
       +O(\log m)=-3V I+O(\log m).                                 \tag{28}
\]

To justify the quadrature error, replace \(\log\omega\) inside distance \(2/m\) of zero on the momentum torus by a smooth cutoff to the constant \(-2\log m\) inside distance \(1/m\), with transition given by a fixed rescaled smooth function. No \(j\ne0\) wave is changed, since one coordinate has distance at least \(\pi/m\). The omitted \(j=0\) value of the smoothed function is \(O(1+\log m)\), and the change in the integral is \(O(m^{-4})\) by rescaling. Each fifth partial derivative in one coordinate has \(L^1\) norm \(O(m)\). Indeed the \(s\)-th derivatives of the original log are \(O(|p|^{-s})\) near zero for \(s\ge1\) from \(\omega\asymp|p|^2\) and the differentiated sine formula. In the transition region \(\log\omega+2\log m\) is bounded. Integrating by parts five times in the coordinate of largest frequency bounds nonconstant Fourier coefficients by \(Cm|j|^{-5}\). The normalized grid average retains only multiples of \(m\) with phases of modulus one. Their nonzero sum is \(O(m^{-4})\), by absolute summability in four dimensions. Multiplying by \(V\) proves the last equality of (28).


**PROVED, nonlinear integral.** Write \(\mathcal U(X)\) for the imaginary-quaternion logarithms of the based plaquettes. Uniformly on the above balls,
\[
 \|\mathcal U'(X)-d\|\le C\max_e |X_e|,\quad
 \|\mathcal U(X)-dX\|\le C\|X\|^2,\quad
 \max_f|\mathcal U_f(X)|\le C\max_e|X_e|.
\]
Each face map is smooth near a flat face, has bounded second derivatives uniformly by compactness, and involves four links. Bounded face and link incidence gives the operator bound by summing squares. Integration on a radial segment gives the second bound. The energy is \(\sum_f(1-\cos|\mathcal U_f|)\).

In the orthogonal coordinates \(JX=e+k'\) of \(E\oplus K\), fix \(k'\), and on the convex section allowed by the chord balls change variables from \(e\) to
\[
 \widetilde e=(d|_E)^{-1}\operatorname{proj}_{dE}\mathcal U(J^{-1}(e+k')).
\]
Its derivative differs from identity in norm by at most \(\nu=C m^{7/2}\rho\), by (27) and the singular value bound. Thus it is injective by integrating the derivative on segments. The volume distortion in log is \(O(V\nu)=o(1)\), since
\(m^{19/2}(\log\beta/\beta)^{1/4}=o(1)\) for \(m\le\beta^{1/42}\). Take the interiors of the balls for change of variables, as their boundaries are null. The action is bounded below by \((1-C\rho^2)\|d\widetilde e\|^2/2\), using the cosine estimate and dropping the orthogonal component. Integrate over the whole Gaussian space in \(\widetilde e\). The slight change of variance costs \(O(V\rho^2)=o(1)\) in log. The allowed \(k'\)'s are in a 12-dimensional ball of radius \(C\sqrt V\rho\), so their volume costs at most \(O(\log\beta)\) in an upper log bound. The coefficient on the upper integral, apart from polynomial factors in \(\beta\), is
\[
 c_0^{\,3V+1}(2\pi/\beta)^{9(V-1)/2}
      \frac{\sqrt{\det D_*^*D_*}}{\sqrt{\det ((d|_E)^*(d|_E))}} .
\]
Use (28), the polynomial net count and the discarded relative error. This proves the upper half of (26). Expanding the action as a single Gaussian over all the balls would not justify this upper bound.

For a lower bound take only the trivial background. Here \(dK=0\). Restrict \(\|k'\|\le\beta^{-1/2}\) and \(\|d e\|\le C\sqrt{V/\beta}\) with a large fixed \(C\). At least half the transverse Gaussian mass is retained, by its second moment \(9(V-1)/\beta\). Now \(\|X\|\le C m^{11/2}/\sqrt\beta\) by (27) and \(\|(d|_E)^{-1}\|\le Cm\). These are valid exponential coordinates. The log Haar correction is \(O(\|X\|^2)=o(1)\). The action multiplied by \(\beta\) is at most
\[
 \tfrac12\beta\|de\|^2+
 C\big(m^{13}/\sqrt\beta+m^{22}/\beta\big)
\]
by the second remainder estimate and \(1-\cos u\le u^2/2\). The added cost tends uniformly to zero. The small \(k'\)-ball costs just \(O(\log\beta)\) in log. The same determinant and Gaussian factors give the lower half of (26). This proof uses finite-dimensional integrals and symbolic estimates, with no enumeration or numerical determinant as a premise.


### III.6 · A nearly sharp spatial count

**PROVED given the all-scale premise of II.2** For \(r\) fixed as there and \(n=2rL^k\), the preceding estimates imply
\[
 2\log\|\psi\|_{\rm Sch,1}\le C n^2\log(2+\beta)+\tfrac n2\log(1/r_0).
                                                                    \tag{29}
\]
In (25) replace its first right side by \(C n^2\log(2+\beta)+O_{p_1}(\log n)\). This is at most \(O_{p_1}(n^2\log(2+\log n))\). The improvement needs no assumption of a *lower* bound on the slope of the bare coupling.

For the proof write \(d(m)=f(m^4)-p\ge0\) at the same cutoff and \(s(m)=2+\beta+\log m\). In applying (14) at scale \(m\le n\), choose instead a multiple \(q(m)\ge 2r\) of \(L\) of size \(O_r(s(m)^{1/100})\) covering the thresholds for every \(i\le k\) with \(L^i\le m\). This works because \(x_i\le\beta+2B_0 i\) by the cited increment bound. The same comparison with the largest \(q(m)L^i\le m\) gives
\[
        d(m)\le C s(m)^{1/25}\log s(m)/m^4\qquad (q(m)\le m\le n).   \tag{30}
\]
For sufficiently large \(\beta\), set \(m_*=\lfloor\beta^{1/42}\rfloor\). It is at most \(n\) eventually by \(\beta=O(1+k)\), and \(q(m)\le m\) for every \(m\ge m_*\), because \(1/42>1/100\). For \(3\le m\le m_*\), subtract (26) at \(m_*\), then use (30) there. This gives
\[
        d(m)\le C\log(2+\beta)/m^4+
             C(2+\beta)^{1/25}\log(2+\beta)/m_*^4 .                  \tag{31}
\]
The additive second term is necessary here. The comparison at \(m_*\) has not been proved to cost only \(O(\log\beta)\) per box.

In (19) bound \(g(m)\le 2m n^2 d(m)\) by monotonicity, and halve down to a constant side at least three. The total cost is at most \(C n^2\sum m^2 d(m)\) over these geometric scales, plus \(O(n^2\log(2+\beta))\) at the endpoint. By (31) the short scales cost in the sum at most
\(C\log(2+\beta)[1+(2+\beta)^{1/25}/m_*^2]\).
At the long scales \(m\asymp 2^j m_*\), (30) costs at most
\(C (2+\beta)^{1/25}\log(2+\beta)(1+j)^2/(4^j m_*^2)\)
per term, using \(s(m)\le C(2+\beta)(1+j)\). There are only boundedly many terms in each dyadic band. Since \(2/42>1/25\), the displayed bounds sum to \(O(\log(2+\beta))\). For \(\beta\) in a bounded interval start (30) at a sufficiently large fixed side and use the small-ball bound below it. This proves (29) by (22). The proof of (25) works unchanged. Only the SA pressure and increment estimates are external to this implication.


### III.7 · A lower bound from the same Wilson law

**PROVED** There is a reason for a surface cost in this tensor factorization which is present even if the theory is massive. For the same start-site halves let \(a=2(A_\perp-1)\). Let \(s_{\max}(\psi)\) be the largest Schmidt coefficient of a unit physical vector, and let \(S(X)\) be the sum of the following \(a\) plaquette deficits on its slice. Across the cut from \(x=w-1\) to \(x=w\), choose a spanning tree of the transverse \(l_2\times l_3\) torus. For each tree edge take the plaquette swept out along \(x\) between the two planes. Do the same across the cut from \(x=2w-1\) to \(x=0\). Then
\[
 \begin{split}
 s_{\max}(\psi)^2
  &\le z_{\beta/4}^{\,a}\int e^{\beta S(X)/4}|\psi(X)|^2\,dX,\\
 z_s&=\int_{SU(2)} e^{-s(1-\operatorname{Re}q)}\,dq
                   \le C(1+s)^{-3/2}.                              \tag{32}
 \end{split}
\]
Write \(X=(b,c)\) in the two halves. For any unit test \(u\) on the first half, Cauchy–Schwarz at fixed \(c\) gives
\[
 \left|\int \overline{u(b)}\psi(b,c)\,db\right|^2
 \le \left(\int |u(b)|^2 e^{-\beta S(b,c)/4}\,db\right) M(c),
 \quad M(c)=\int e^{\beta S(b',c)/4}|\psi(b',c)|^2\,db'.
\]
This *tilted marginal* \(M(c)dc\) is invariant under the second-half factor of each gauge transformation, by change of variables in the first half. This uses physical gauge invariance of the vector. Average the negative exponential on the right over independent gauges on \(c\) at \(x=w,0\) keeping \(b\) fixed. At the first cut the single tangent link in \(c\) on a selected face is changed by the two endpoint rotations. At the other cut the three-link portion in \(c\) is changed by just its two endpoint rotations. In both cases the exponential integrates to \(z_{\beta/4}\) in a leaf rotation independently of its parent and of all link values, by Haar invariance. Peel the trees. The two sets of rotations are disjoint. Thus after integration in \(c\) the result is at most \(z_{\beta/4}^{\,a}\int M\), uniformly in \(u\). The left supremum is \(s_{\max}^2\). The polar estimate of I.3 proves (32).

**PROVED** The integral on the right of (32) is \(\le C^a\) for the vacuum of **every** such finite spatial torus. More generally for every integer \(u\ge3\) and unit vector in \(P\ge r_0>0\), it is \(\le C^a N_u r_0^{-u}\). Indeed, in the ordinary periodic law with time length \(u\), take \(x\) as transfer time. A simultaneous positive insertion of \(\exp(\beta S_{\rm one\ cut}/2)\) on one of the two trees halves the couplings of distinct electric plaquettes of **one** step. The proof of I.3 applies simultaneously to all their link convolutions. Their normalized tensor product decreases in positive order. Projection, spatial sandwich and pairing with the remaining positive power preserve the inequality. The scalar price is at most \((z_{\beta/2}/z_\beta)^{A_\perp-1}\le C^{A_\perp-1}\). Cauchy–Schwarz between the two trees gives the desired \(1/4\) insertion bound in the periodic law. Now use the original time direction. The same expectation equals \(\operatorname{Tr}(P^u e^{\beta S/4})/N_u\), with a multiplication operator. For the vacuum send \(u\to\infty\) at fixed torus and coupling, using simple top, bounded insertion and the summable power spectrum. For the general bound use \(P^u\succeq r_0^u|\psi\rangle\langle\psi|\).

**PROVED** Consequently a projection of rank \(R\) on one half capturing squared norm \(\ge1-\epsilon>0\) of the vacuum must have
\[
        \log R\ \ge\ \tfrac32 a\log(1+\beta)-C a+\log(1-\epsilon).    \tag{33}
\]
Indeed the reduced density has norm \(s_{\max}^2\). Its entropy is at least \(-\log s_{\max}^2\), by averaging the negative logs of its eigenvalues. Also \(1=\sum s_i^2\le s_{\max}\sum s_i\), giving the same lower order for twice the log Schmidt sum. For the more general vector subtract \(\log N_u+u\log(1/r_0)\) from the lower bound. On the SA boxes take \(u=t\) and even \(r_0=1/2\) if desired. The added price is then at most \(O(n)\). For an observation preserving almost all of \(N_t\), the vacuum must itself have small projection loss because its weight is one and every summand in the loss is nonnegative. Thus for \(\beta\to\infty\), (29) and (33) agree in order on a macroscopic plane. This lower bound concerns product spaces of link wavefunctions. There is no lower bound here on the dimension of a variable shared across the seam *after* local singlet contractions have been made.

**ARGUED** A lesson from this pair of bounds is that reducing all the way to a few states by separately rounding each half pays for many ordinary gauge correlations which occur in the vacuum itself. A better experiment would contract the common boundary gauge data first and count the information left **in excess of the vacuum**. Neither (32) nor (33) supplies a light excitation.


### III.8 · Matching the coefficient of the boundary contribution

**PROVED given the all-scale premise of II.2** In fact for a planar half of the cubic slice, \(A_\perp=n^2\), let \(\rho_{\rm half}\) be the reduced state of any unit vector in \(P\ge1/2\), including the vacuum. Uniformly on the above SA sequence,
\[
 \begin{split}
 3 n^2\log(1+\beta)-O(n^2)
 &\le -\log\|\rho_{\rm half}\|\\
 &\le -\operatorname{Tr}\rho_{\rm half}\log\rho_{\rm half}\\
 &\le 2\log\operatorname{Tr}\sqrt{\rho_{\rm half}}
 \le 3 n^2\log(1+\beta)+O(n^2).                                   \tag{34}
 \end{split}
\]
These are the min-entropy, entropy and Rényi entropy of order \(1/2\), with natural logs, in the extended tensor product with **two** planar interfaces. Equations (32)–(33) prove the lower side since \(\log(1+\beta)=O(\log(2+k))\) and \(u=t=n/2\). The middle comparisons were proved after (24) and (33). The rest of this section proves the last inequality. It has three parts.

**PROVED, a summable pressure cost.** The mixed short rectangle with periods \(m,D,D,D\), \(3\le m\le D\le\beta^{1/42}\), satisfies
\[
       \log Z_\beta(m,D,D,D)=mD^3 B(\beta)+O(\log\beta+D^3/m^3),     \tag{35}
\]
where \(B(\beta)\) is the bracket in (26). To see this, repeat its proof with volume \(V=mD^3\). Here are the changes. The tree paths have length \(O(D)\), every interchange budget is \(O(D^2)\), \(e_0\le C D^2\sqrt{\log\beta/\beta}\), \(\rho\le C D^2(\log\beta/\beta)^{1/4}\), and (27) costs \(C\sqrt{VD}\le C D^{5/2}\). The determinant and dimension arguments use the same ranks with this \(V\). The shifted waves divide by the corresponding period in each coordinate. For \(j\ne0\) their singular values on the transverse space are at least \(c/D\). All nonlinear errors are bounded by the same powers as in III.5 with \(D\) as the largest side. A rectangular net of holonomies has the same polynomial size bound.

In the quadrature proof of (28) use the smooth cutoff at \(1/m\) again. The nonconstant frequencies contributing to the mean are \((m i_1,D i_2,D i_3,D i_4)\) for \(i\ne0\), of norm at least \(m|i|\). Thus the truncation of the integral and alias error still cost \(O(V/m^4)\) in the sum. The omitted smoothed wave costs \(O(\log(2+D))\). Now some nonzero waves can also fall inside radius \(2/m\). Their first index must vanish. With \(j'\) the other indices in centered representatives and \(R=D/m\), the length of a nonzero such frequency is at least \(c|j'|/D\), so the total correction is bounded by
\[
 C\sum_{0<|j'|\le C R}\big(1+\log(CR/|j'|)\big)=O(R^3).
\]
The last estimate follows by grouping \(CR\,2^{-i-1}<|j'|\le CR\,2^{-i}\) and summing \((1+i)2^{-3i}\). These changes prove (35), including possible zero adjoint phases.

Use \(D=\lfloor\beta^{1/42}\rfloor\) for large \(\beta\). In (19)–(23) for \(3\le m\le D\) compare \(g(m)\) with the pressure on this rectangle instead of the cube. The infinite time, \(2m,n,n\) periods dominate \(m,D,D,D\) coordinate by coordinate after permutation for late cutoffs. Subtract (26) at \(D\), and use (30) there. This gives
\[
 \frac{g(m)}{2m A_\perp}
 \le C\left(\frac{1}{m^4}
   +\frac{\log(2+\beta)}{m D^3}
   +\frac{(2+\beta)^{1/25}\log(2+\beta)}{D^4}\right).                \tag{36}
\]
At the geometric scales used in (19), the sum of \(m g(m)/A_\perp\) up to \(D\) is consequently bounded by a constant. Indeed the first term sums inverse squares, the second costs \(O(D^{-2}\log(2+\beta))\) and the last costs \(O(D^{-2}(2+\beta)^{1/25}\log(2+\beta))\), bounded since \(2/42>1/25\). Above \(D\) the sum from (30) is bounded by the same last expression up to a constant. For bounded \(\beta\), use (30) above a fixed size and the crude pressure bound below. Thus the entire shortening, down to a bounded side at least three, costs \(O(A_\perp)\), without a factor of \(\log(2+\beta)\).

**PROVED, keeping the corner cost.** Let \(F_\alpha\), \(0<\alpha\le1\), denote (18) with the coupling multiplied by \(\alpha\) on all plaquettes containing a transverse link at a corner \(x=0,w,\ t=0,h\). Do this equivariantly on the doubled torus, with the same half-action convention. It preserves interchange of directions. For \(h\ge h'\ge3\), (19) holds with this modified \(F\) and the **ordinary** \(g\). Indeed the changed terms all lie at an end slice or in a first or last step. Integrating those steps gives identical boundary vectors independent of \(h\), by time reflection, with the ordinary transfer to power \(h-2\) between them. If describing a first step with a half-weight on its inner slice, that slice has no changed terms. The same proof as in (19) applies.

For bounded \(w,h\ge3\), write \(V_0=2wh A_\perp\). The two-dimensional quotient of the \(2w\) by \(2h\) torus by the half-turn has \(2wh+2\) vertices, \(4wh\) edges and \(2wh\) faces. The four corner vertices are fixed and every edge and face has orbit size two. These counts are for arbitrary \(w,h\), by the orbit decomposition. The four-dimensional integral lives on its product with the transverse torus. No link values are constrained except by identifying orbits. Each face has coefficient at least \(\alpha\beta/2\). The following selection gives an upper bound by dropping all other factors, which are at most one.

* Fix a rooted vertex tree on the quotient. For every transverse edge and every nonroot quotient vertex take the mixed face using its parent edge. Integrate the transverse link there from leaves to root. At that stage its only selected occurrence is in this mixed face. There are \(2 A_\perp(2wh+1)\) such integrations.
* At the root take all but one transverse face. A tree in the dual graph rooted at the omitted face lets one integrate the primal edges dual to tree edges, **from the root outward**. Each child face has a free edge into its already removed parent and integrates out. This uses \(A_\perp-1\) faces.
* At every transverse vertex use all but one quotient face by the same dual-tree procedure. The dual graph is connected as the image of the connected torus dual graph. The two faces at any edge are distinct in the quotient since the common coordinate interval along the edge cannot be sent to itself by a half-turn on an even period. Each boundary edge of an individual face occurs once, for the same reason. These are \(A_\perp(2wh-1)\) more integrations.

Each integration is bounded by \(z_{\alpha\beta/2}\) by bi-invariance. This gives \(3V_0+2A_\perp-1\) factors in total. On ordinary large cubes the tree-gauge small ball proof needs only \(3V+1\) link restrictions, by the exact tree change in III.5. Taking their pressure limit gives
\[
 p\ge -\tfrac92\log(1+\beta)-C.
\]
Hence at bounded \(w,h\), using \(\log(1+\beta)=O(A_\perp)\) on the chosen family,
\[
          \log F_\alpha-p V_0
             \le -3A_\perp\log(1+\beta)+O_\alpha(A_\perp).
\]
The just-proved summable cost and (19) give the **same** upper bound at \(w=h=n/2\). It matters that the half-turn has fixed tangential links. Treating them as a free surface error would lose this negative term.


**PROVED, resolving the end variables at their fluctuation scale.** The sharper version of (20) is
\[
 \|R(T_{2w}^h)\|_1
       \le e^{C A_\perp}(1+\beta)^{6A_\perp}\,F_{1/4}(w,h).           \tag{37}
\]
Here \(w,h\ge3\). There are \(8 A_\perp\) links of \(z\) in (21), two transverse directions on each of four corner planes. Use cells of radius \(r=c(1+\beta)^{-1/2}\) for a small fixed \(c>0\), of mass at least \(c'(1+\beta)^{-3/2}\) per link as in III.2. In each cell use the three real exponential coordinates relative to its center, with coordinate magnitudes at most \(r\), taking the net in angular distance. Continue each of these coordinates to the complex disk of radius \(2r\). The real-part-of-quaternion function in the Wilson action has analytic extension by taking the **scalar coefficient** of the product and extending inversion by quaternion conjugation of the vector components, with no conjugation of complex coefficients. Products of quaternion exponentials give this extension.

At a face through the varying links put \(a=1-\operatorname{Re}U_f\) at the center and \(a(\xi)\) for the extension. Uniformly with *all other link variables real*,
\[
 \operatorname{Re}_{\mathbb C}a(\xi)
      \ge a-C\sqrt{a}\,r-Cr^2\ge a/2-C' r^2 .
\]
Indeed the derivative of the scalar coefficient in a unit tangent direction on the three-sphere is bounded by the length of its imaginary part, at most \(\sqrt{2a}\), and all link translations and inversions are isometries. A face contains boundedly many coordinates, with bounded second derivatives throughout this small polydisk by the exponential formula. Taylor's remainder gives the claim. Thus in the polydisk each original product of integrands in (21) is bounded in modulus by \(e^{C A_\perp}\) times its **real** version at the center with couplings on those faces halved. The same estimate for real displacements bounds this halved version at the center by \(e^{C A_\perp}\) times the quarter version at every point in the cell.

For precision in applying trace norm, first expand **each separate half integrand** before integrating its interior at fixed \(y\), assigning plane factors symmetrically as in (21). By Cauchy's formula a coefficient of multi-index \(\nu\) is bounded by \((2r)^{-|\nu|}e^{C A_\perp}\) times that half's halved integrand at the center. The monomial at real \(z\) splits into left and right coordinate monomials. For a pair of multi-indices \(\nu,\mu\) assign the product's \(z_L\) part to the left vector and its \(z_R\) part to the right vector. The combined sup cost of these monomials on the cell is at most \(r^{|\nu|+|\mu|}\). Interior integration and the rank-one norm argument in III.2 give at most
\[
 e^{C A_\perp}2^{-|\nu|-|\mu|}|J|^{1/2} F_{z^*,1/2}
\]
in trace norm after integrating \(y\). The index sums cost at most another \(e^{C A_\perp}\), since there are only \(O(A_\perp)\) coordinates. Bound \(F_{z^*,1/2}\) by the cell average of \(F_{z,1/4}\) times \(e^{C A_\perp}\). The price of \(|J|^{-1/2}\) is at most \(e^{C A_\perp}(1+\beta)^{(3/4)\cdot 8A_\perp}\). This proves (37). The weakened coupling was used only for this auxiliary bound.

Combine (37), the bound on \(F_{1/4}\) and the first part of (22). The volume factors cancel because \(\log\lambda\ge2w A_\perp p\), and \(h\log 2=O(A_\perp)\). Thus \(2\log\|\psi\|_{\rm Sch,1}\le3A_\perp\log(1+\beta)+O(A_\perp)\). The Schmidt values of \(\psi\) are the square roots of the nonzero eigenvalues of \(\rho_{\rm half}\), completing (34).

**PROVED under the same hypotheses** Even the minimal **log rank** on a half that suffices for inverse-power accuracy has this leading term. The lower bound follows from (33) with the low-energy allowance. For the upper bound use the tail estimate of III.3 with (34). For one common half-space capturing all but \(n^{-p_1}\) of the original thermal mass, take the eigenvector span and then the invariant spectral projection as in III.4, paying only \(O_{p_1}(\log n)\) additional log dimension. This last statement is about two half spaces. Intersections in (25) were proved only up to a multiplicative constant on the log dimension.


### III.9 · Share the relative frames instead

**PROVED given the same inputs** There is a different tensor decomposition of the physical vectors on this cut, in which the logarithms of **all three** required dimensions are \(O(n^2)\), including the dimension used for the shared variable. For every fixed \(K>0\) one can take a common space with that bound and squared error \(\le e^{-K n^2}\) on the unnormalized thermal trace in vacuum units at both \(t,2t\). The constants may depend on \(K\), on the family and on the fixed aspect. The two side spaces can use information from the entire torus. No independence of the resulting degrees of freedom is asserted.

**PROVED, the coordinates.** Root the two trees in III.7. At each tree edge the plaquette compares two paths with the same endpoints, one belonging to each half. One is a single transverse link and the other consists of the two normal links and a transverse link in the adjacent plane. Orient both paths from parent to child. In each half define \(b_v\), respectively \(c_v\), as the path product along the tree from its root to a nonroot vertex \(v\), concatenating the paths in that half. The root product is one. Consider the subgroup of simultaneous vertex gauges at the \(a\) nonroot vertices in the two cuts. It acts on either array by independent right multiplications of the entries, in the convention \(U_{xy}\mapsto g_x U_{xy}g_y^{-1}\). Any intermediate gauges cancel in each path product. Put
\[
 G=SU(2)^a,\qquad d_v=b_v c_v^{-1},\qquad
       S(d)=\sum_{v}(1-\operatorname{Re}(d_{\mathrm{parent}(v)}^{-1}d_v)).
                                                                    \tag{38}
\]
This equals the sum of the original selected plaquette deficits by cyclic invariance and reversal of orientation.

Separately in each half use the vertex gauges \(b_v\) or \(c_v\) to set these transports to one. Write \(X',Y'\) for the resulting slice data on the two halves. These are measurable coordinates together with their respective frames since the applying gauge can be undone. For independent product Haar on links the frames are independent Haar, independent also of the remaining data. This follows by integrating the independent vertex rotations on each half, which preserve its measure, leave its new data fixed and act transitively by right multiplication on the frames. Thus a physical wavefunction is isometric to
\[
                  f(X',Y',d)\in \mathcal H'_L\otimes\mathcal H'_R
                                           \otimes L^2(G).
\]
The first two spaces use the pushforwards to the fixed representatives. Indeed invariance removes the common right multiplication of \(b,c\), and the pushforward to \(d\) is Haar. Residual gauge constraints can still hold. This is an embedding, not a claim that every function of the three slots is physical.

**PROVED, simultaneous localization.** In (34) and (32) we can replace \(1/2\) by \(r_0=e^{-b_* n}\) for any fixed \(b_*>0\), paying \(O_{b_*}(n^2)\) in the errors. Indeed the only new log costs are \(h b_* n,u b_* n\). Thus for all these unit vectors and \(A_\perp=n^2\),
\[
 \begin{split}
 \int e^{\beta S(d)/4}|f|^2 &\le e^{C_{b_*}A_\perp},\\
 \|\psi\|_{\rm Sch,1} &\le e^{C_{b_*} A_\perp}(1+\beta)^{3 A_\perp/2}.
 \end{split}                                                       \tag{39}
\]
The second bound still uses the **old** split. With \(J\) any sufficiently large fixed constant, let \(D_J=\{d:\beta S(d)\le J A_\perp\}\). Its omitted squared mass is at most \(e^{(C_{b_*}-J/4)A_\perp}\). Its Haar volume satisfies
\[
                  |D_J|\le e^{J A_\perp/4} z_{\beta/4}^{\,a}
                       \le e^{C_J A_\perp}(1+\beta)^{-3a/2}.         \tag{40}
\]
This uses leaf integration or equivalently independent Haar increments on rooted trees. The physical law on those increments need not be a product.

**PROVED, an angular bandwidth at the same precision.** Let \(P_H\) on \(L^2(G)\) retain all products of matrix coefficients of the \(l_v\)-th symmetric powers of the defining \(SU(2)\) representation with
\[
          \sum_v l_v\le H a\sqrt{1+\beta},\qquad l_v\ge0.
\]
For fixed \(H\) its dimension is at most \(e^{C_H a}(1+\beta)^{3a/2}\). In fact a single \(l\) contributes \((l+1)^2\) matrix coefficients. Multiply the budget indicator by its bound \(\exp(Ha-\sum_v l_v/\sqrt{1+\beta})\), and sum the polynomial times the geometric series in each slot. The diagonal of the projection kernel is constant equal to its dimension by translation invariance. For every \(p_*>0\), \(H\) can be chosen so that
\[
                   \|(I-P_H) f\|^2\le e^{-p_* A_\perp}.             \tag{41}
\]

Here is a proof of (41). Rotate only **the links of the first half** by the vertex gauges of (38). At an imaginary rotation of magnitude \(s\le1\) at each nonroot vertex about arbitrary unit axes, the modulus of the kernel of \(T\) in its first argument is bounded by the original kernel times \(\exp(C\beta a s^2)\). To verify this before integration, analytically continue each real one-parameter rotation \(e^{\theta e_v}\) of quaternions to \(\theta=i s\). The real part of the change in the scalar coefficient of a face is \(O(s^2)\) uniformly, because the first derivative for real angles is real, and at most a bounded number of changes occur on a face. Higher derivatives on a fixed small disk are bounded from the matrix exponential. The estimate for \(s\le1\) follows also by the second-order integral remainder. It applies to temporal faces with all temporal gauges held fixed and to both spatial weights. Only \(O(a)\) faces touch these endpoint rotations. The Wilson integrand at real data is positive. After integration take \(\psi=P\xi\) with \(\|\xi\|\le r_0^{-1}\) on the indicated range. The analytically rotated function is bounded pointwise in modulus by \(e^{C\beta a s^2}P|\xi|\). Its \(L^2\) norm is at most \(e^{C\beta a s^2}r_0^{-1}\). This argument works at any base real rotations by a Haar change of variables.

For explicit harmonic details, the degree \(l\) symmetric power has dimension \(l+1\) and weights \(l,l-2,\ldots,-l\) on a unit quaternion circle, from homogeneous polynomials in two variables. The raising and lowering derivatives connect consecutive one-dimensional weights, so it is irreducible. Multiplication by the defining representation decomposes it into the next symmetric power by symmetrization and the preceding one by insertion of the invariant alternating tensor, as is seen from the kernel and dimensions. The defining representation is equivalent to its conjugate via that tensor. Thus products of entries and their conjugates are in the span of the displayed matrix coefficients. These polynomials separate points and are dense by Stone–Weierstrass. Haar averaging an intertwiner gives orthogonality and the usual squared entry norm \(1/(l+1)\), by irreducibility and trace. Tensor the argument over the vertices.

To relate the norm estimate to these harmonics, write \(F(b,c)=f(bc^{-1})\) with the remaining data implicit. The rotations of the first half are right translations in \(b\). For each degree \(l\), an imaginary circle angle \(i s\) multiplies the weight components by \(e^{-s(l-2j)}\) up to reversing all signs. This follows on each finite coefficient space by the exponential formula, or by integrating the continued function against the coefficients and using analytic continuation from real translations. The latter is valid since the kernel and its derivatives are bounded on compact complex parameter sets at each finite cutoff. Averaging the squared norm over independently conjugated axes acts by a scalar on each translated index. By the preceding orthogonality its factor for \(l\) is
\[
       \frac{1}{l+1}\sum_{j=0}^l e^{2s(l-2j)}
                 \ge \tfrac14 e^{s l}.
\]
The weights at least \(l/2\) have proportion at least \(1/4\). For fixed \(c\), right multiplication by \(c^{-1}\) keeps each degree, so the resulting degree norms are exactly those of \(f\). Summing first any finite collection of orthogonal projections and then taking the supremum gives
\[
 \sum_{\boldsymbol l} e^{s\sum l_v}\|f_{\boldsymbol l}\|^2
                 \le 4^a e^{2C\beta a s^2} r_0^{-2}.
\]
Take \(s=(1+\beta)^{-1/2}\), then \(H\) sufficiently large, proving (41). In particular a separate logarithmic oversampling factor at every vertex is unnecessary for this *collective* bound.


**PROVED, combining the bounds.** On the shared factor form the positive contraction
\[
            L=\mathbf1_{D_J} P_H\mathbf1_{D_J}.
\]
Its trace is \(|D_J|\dim P_H\le e^{C_{J,H}A_\perp}\) by (40) and the constant diagonal. Thus its subspace at eigenvalues at least \(1/2\) has dimension at most \(2e^{C_{J,H}A_\perp}\). With \(J,H\) chosen for squared errors \(\le e^{-p_* A_\perp}\), projecting there loses squared norm at most \(10 e^{-p_* A_\perp}\) on each \(f\). Indeed \(1-\langle f,L f\rangle=\|\mathbf1_{D_J^c} f\|^2+\|(I-P_H)\mathbf1_{D_J} f\|^2\); use (41), the triangle inequality and the spectral cutoff. Write \(h_i\) for an orthonormal basis of this subspace. Each \(h_i\) vanishes off \(D_J\).

We still have to bound the dimensions used **within** the two sides after this projection. For almost every \(d\),
\[
                    \|f(\cdot,\cdot,d)\|_{\rm Sch,1}
                                         \le \|\psi\|_{\rm Sch,1}.   \tag{42}
\]
The left sum is now in \(\mathcal H'_L,\mathcal H'_R\). Use the original Schmidt series of \(F(b,c)\) in the two halves and average \(F(d c,c)\) over \(c\). For each summand of coefficient \(s_i\), its trace norm after averaging is at most
\[
 s_i\int \|u_i(\cdot,d c)\|_2\,\|v_i(\cdot,c)\|_2\,dc\le s_i
\]
by translation invariance and Cauchy–Schwarz. The trace norm series converges absolutely with this bound. The change \((b,c)\leftrightarrow(d,c)\) preserves product measure, so the limit of the averages agrees with \(f\) in \(L^2\). This proves (42) without evaluating a generic \(L^2\) kernel on a fixed null set.

The coefficient of each \(h_i\) in \(f\) consequently has Schmidt sum at most
\[
 \int_{D_J}|h_i(d)|\,\|f(\cdot,\cdot,d)\|_{\rm Sch,1}\,dd
     \le |D_J|^{1/2}\|\psi\|_{\rm Sch,1}
     \le e^{C A_\perp}.                                             \tag{43}
\]
Indeed the power of \(1+\beta\) left by (39)–(40) is \(3A_\perp/2-3a/4=3/2\), absorbed in \(e^{C A_\perp}\). This is where the matching coefficient in (34) is needed. By the Schmidt tail inequality, \(e^{C' A_\perp}\) left and right vectors per coefficient suffice to make the total squared error on the retained coefficients \(\le e^{-p_* A_\perp}\), choosing \(C'\) after their count. For example if that count is \(\le e^{C_1 A_\perp}\) and the last bound in (43) is \(e^{C_2 A_\perp}\), take the ceiling of \(e^{(p_*+C_1+2C_2)A_\perp}\) terms apiece.

The number of eigenvectors of \(P\) with eigenvalue \(\ge e^{-b_* n}\) is at most \(N_{t/2}\exp(b_* n t/2)=e^{O_{b_*}(A_\perp)}\). Take the common spans of all side vectors just chosen for these eigenvectors. Only \(O_{b_*,p_*}(A_\perp)\) log dimension is needed on either side. On eigenvalues below the threshold the entire omitted \(t\)-mass is \(\le N_{t/2}e^{-b_* n t/2}\). On the selected ones weight the individual approximation errors by \(v_i^t\) and sum, costing at most \(11 N_t e^{-p_* A_\perp}\). The \(2t\)-loss is no larger. Take \(b_*,p_*\) sufficiently large for the proposed \(K\), since \(t=n/2\).

Finally map the three-slot product space back isometrically to the links. Project its image by the full vertex Haar projection. This cannot increase the error against any physical eigenvector. Enlarge by all electric flips, at most a fixed factor in dimension. Thus there is a **single** orthogonal projection \(Q\), gauge and electric invariant, with
\[
 \log\operatorname{rank}Q\le C_K n^2,\qquad
 \operatorname{Tr}[(I-Q)P^t]\le e^{-K n^2},\qquad
 \operatorname{Tr}[(I-Q)P^{2t}]\le e^{-K n^2}.                      \tag{44}
\]
It is the span after the specified symmetry operations that has this final error guarantee. The product approximation in the three slots already has that accuracy on the physical vectors with their thermal weights before those operations. By (2)–(3) both unnormalized trace ratios and the sum of the absolute log changes for a nested approach to this space are controlled, taking symmetry-preserving intermediate projections when sector errors are wanted.

**ARGUED, scope of (44).** Without any tensor requirement (44) is elementary from the \(N_{t/2}\) bound alone, by selecting the top eigenvectors. The content here is the *choice of three slots*, the explicit operator \(L\) for their shared coordinate, and the two side-space bounds. In the old slots (33) rules out the same \(O(n^2)\) log dimension even at fixed positive accuracy as \(\beta\) grows. The side spaces in this proof are defined from spectral data. Constructing them without such data, or controlling their residual correlations, is another problem. No gap was assumed or obtained through this change.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** For I–III I isolated the scalar comparisons for the staple margin (one may take \(c=12\)), exponents, degree counts, per-cut factors, angular weight count, tail constants and general quotient-face count. This checks only the arithmetic in the named statements. The analytic derivations, graph interpretation and external inputs remain hand arguments or citations. Files `scratch/CutArithmetic.lean` and `scratch/CutArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 71% free and load averages 2.50 1.88 2.07. Command `~/.elan/bin/lean -j1 -M 4000 CutArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.staple_room' does not depend on any axioms
'R2456.rank_balance' does not depend on any axioms
'R2456.short_scale' does not depend on any axioms
'R2456.short_errors' does not depend on any axioms
'R2456.gauge_degrees' does not depend on any axioms
'R2456.fourier_orders' does not depend on any axioms
'R2456.half_turn' does not depend on any axioms
'R2456.cap_cost' does not depend on any axioms
'R2456.shell_tail' does not depend on any axioms
'R2456.harmonic_fraction' depends on axioms: [propext, Quot.sound]
'R2456.quotient_count' depends on axioms: [propext, Quot.sound]
```


## Experiment IV · construct the side spaces from square slabs

**ARGUED** The obvious criticism of III.9 is circularity as an algorithm. It describes the low eigenfunctions after finding them. Here is another use of the geometry which addresses that criticism. It uses square prisms, starting with a base of fixed side times the full transverse two-torus. It compares both actual unnormalized Wilson integrals to small contractions of boundary tensors constructed **before** solving the last fold. The word “small” here concerns logarithmic growth rates. The promised matrices are far too large for a direct numerical computation.

**CITED** Related ideas are the crossing energy count in `E` (curvature 87–241), the distinction between a local cost and the cost of its repetition in `A` 1908–2354, and the finite diagonal Gram construction in `library/cmtew-crux-gpt-6.3-astra.md` 235–274. `library/gap-constraints-max.md` 198–221 discusses a Klein bottle and the objection to using a corner spectrum as a mass. That objection still applies. I use a corner for a bound on a **singular-value sum** and use the ordinary periodic trace for the mass test.

### IV.1 · Statement and the tensor to keep

**PROVED given the same SA hypotheses as in II.2** Fix the one family and \(n=2rL^k\), with \(r\) even as in I.4, increasing this fixed multiple if necessary so \(r/2\ge3\). For each \(p_1>0\) the two positive integrals at spatial side \(n\), times \(t=n/2,2t\), can be approximated with relative error \(O_{p_1}(n^{-p_1})\) at the **same** coupling by the procedure below. It uses polynomial integration on individual links, subdivision of one square in two coordinates, tensor contractions and singular value truncations. A choice of sizes for the stored tensors, untruncated merge tensors and singular value matrices has
\[
          \log(\text{number of scalar entries})
                     =O_{p_1,L,r}(n^2\log n\log(2+\log n)).           \tag{45}
\]
There are \(O(k+1)\) levels and only a fixed number of different square shapes per level. This is a bound on mathematical matrix sizes with ideal real coefficients. I will give a version where the rank schedule does not need the implicit pressure constants. I do not give floating point conditioning bounds, the values of the implicitly defined SA roots or a proof of passing any seed.

Use the \(x,t\) plane and leave the other two circles of side \(n\) intact. Write \(A_\perp=n^2\). In all faces first change the weight to a fourth power of a positive polynomial in \(z=\operatorname{Re}U_f\),
\[
       w_H(z)=\left[e^{-\beta/2}
          \sum_{j=0}^{H-1}\frac{((\beta/4)(1+z))^j}{j!}\right]^4.  \tag{46}
\]
Choose \(H\ge e\beta\) with \(2^{-H}\le n^{-p_1-6}\), by taking the ceiling of the larger bound, so \(H=O_{p_1}(\log n)\). Equation (16)'s tilt argument gives
\((1-2^{-H})^4 e^{-\beta(1-z)}\le w_H(z)\le e^{-\beta(1-z)}\).
There are at most \(6n^4\) faces in either integral. Thus both ordinary integrals change by relative \(O(n^{-p_1-2})\), without subtracting signed series. The same comparison holds with a center twist on any prescribed faces. The fourth power makes **all** edge and corner weights below polynomial. Across a diagonal plaquette its full weight is positive semidefinite in the two two-edge paths: their dot product in unit quaternion coordinates equals the real part of their relative product, and (46) has nonnegative coefficients in this dot product. The feature expansion into tensor powers is finite.

For positive integers \(u,v\), let \(H_{u,v}\) be the integral in \([0,u]\times[0,v]\) times the transverse torus with boundary links left free, meaning **unintegrated**. Boundary links lie entirely in a boundary side. Count each plaquette with exponent one in the interior, one half if contained in one bounding side, and one quarter if contained in two. A plaquette meeting a boundary transversely has no reduction for that boundary. Thus tiling and identification with the inverse on a reversed link recovers every weight. Use four side indices for links on each side off its two corner planes, and a separate index \(z\) for all transverse links at the corners. The side along its interval includes all its longitudinal links and all interior transverse links. Each index carries product Haar. Given \(z\), the tensor is in a product of four ordinary \(L^2\) spaces. Write \(H_j=H_{j,j}\) in this section. Divide \(H_{u,v}\) by \(e^{p u v A_\perp}\) for the proof only, indicating this by a hat. Here \(p\) is still the **ordinary Wilson** pressure. Tiling multiplies these scalars exactly, and all singular spaces and truncations below are unchanged by positive rescaling.


### IV.2 · Two crossings, including the diagonal

**PROVED** A simple bound on a continuous index will be useful. The space of functions polynomial of degree at most \(d\) on one quaternion has dimension at most \((d+1)^4\) by a coordinate count. Its projection kernel has constant diagonal equal to the dimension, by transitive left multiplication and invariance of the space. Hence the supremum of a function of \(m\) such indices with separate degrees at most \(d\), valued in any Hilbert space, is bounded by \((d+1)^{2m}\) times its product \(L^2\) norm, by orthonormal expansion and Schwarz. All link degrees in (46) with their indicated face fractions are \(O(H)\), since each link has bounded incidence. For the corner indices together this estimate costs at most
\[
             B=\exp(C A_\perp\log(2+\log n)).
\]
Increase the fixed constant in \(B\) where necessary, before starting the inductions below.

**PROVED under (36)** At every needed square size \(j\in[3,n/2]\),
\[
                   \sup_z\|\widehat H_j(z)\|_2\le B.                \tag{47}
\]
By (21), integrating the square over the four sides and \(z\) gives the half-turn integral with weight (46). Indeed in the time slab cut also in space each half of a boundary weight on a fixed plane is split once more just on the corner links' plaquettes. The two recipes agree including on those faces. This integral is at most \(F(j,j)\) for the original Wilson weights. The normalized log of \(F(j,j)\) is bounded above by \(C A_\perp\log(2+\beta)\) using (19) and (36) down to bounded size, uniformly in \(j\le n/2\). There \(F\le1\) and \(-p\le C\log(2+\beta)\) suffice. The corner supremum estimate proves (47).

**PROVED** Denote by \(L_j\) the supremum over compatible fixed corners of the norm on the other two sides when two sides adjacent at one corner of \(\widehat H_j\) are **identified by diagonal reflection and integrated once**. Take both possible diagonal choices and every corner in the supremum. Compatibility just identifies corner values paired by this instruction. Denote by \(G_j\) the analogous supremum of the scalar with the other two sides also identified by the same reflection. This is the diagonal contraction, not the integral of the tensor squared. With \(d_0=r/2\), \(j=d_0 L^i\), \(0\le i\le k\), we have, for \(i\ge1\),
\[
        L_j\le L_{j/L} B^{L^2-1},\qquad
        G_j\le L_{j/L}^2 B^{L^2-2}.                               \tag{48}
\]
For the base side \(L_{d_0},G_{d_0}\le\exp(C_{d_0}A_\perp\log(2+\beta))\) since weights are at most one and by the lower pressure bound.

To verify (48), split into the \(L\times L\) array of smaller squares and temporarily hold every corner plane of this grid fixed, respecting all identifications. Subdivide from the reflected corner with matching intervals on the two reflected sides. A glued pair of open side indices belongs to *the same child* only at the common corner of the two sides being identified. Indeed along the bottom and left edges the matched children are \((i,0)\) and \((0,i)\), equal just at \(i=0\). At the other end the analogous statement holds after reversing both orders. With two identifications the two exceptional children are distinct since \(L>1\). Do those internal identifications first, at cost \(L_{j/L}\) per such child. Each other child has norm at most \(B\). All remaining integrated open-side indices now occur twice and on distinct tensors. The \(L^2\) norm on leftover legs is at most the product of these norms. To see this, merge two tensors by integrating **all** shared indices at once and use Cauchy–Schwarz in those indices. The result has \(L^2\) norm at most the product, by integration in the disjoint remaining variables. No self-pair can develop after this merge because every shared index was consumed. Iterate, using tensor products for disjoint components. Finally integrate the fixed corner variables that are internal, once per orbit under the identifications, by the triangle inequality. For those which occur in the remaining boundary take the outer \(L^2\) norm. All are probability spaces and the bounds are uniform. Each repeated boundary weight therefore keeps its intended fractional exponent without any unpriced delta kernel. This proves (48).

**PROVED** The flattenings of \(\widehat H_j(z)\) which put two adjacent sides against the other two, in **either** such split, have trace norm at most \(G_j\), for every \(z\). Reflect in the diagonal separating the two pairs. The links lying in that diagonal are the transverse links there. Each \(xt\)-plaquette straddling it is a diamond. Its two paths between the diagonal endpoints are on opposite halves, and reflection sends one to the other with those endpoints fixed. Expand by the positive Gram formula following (46). All other plaquettes are on one side or lie in the plane, where their factors can be split equally. Integrate the common transverse links inside the diagonal and pair the Gram indices. For fixed diagonal endpoints and arbitrary data \(v,v'\) at the opposite two corners this expresses the matrix, up to isometric changes of index order and orientation, as \(D_v D_{v'}^*\). The operators are Hilbert–Schmidt by finiteness of the Gram expansions and compactness. The normalization can be split evenly. The squared Hilbert–Schmidt norm of \(D_v\) is the trace of the reflected matrix with the two opposite data both \(v\). Its trace is exactly the simultaneous two-pair identification defining \(G_j\), bounded by that supremum. This is true also for \(D_{v'}\). Trace Hölder gives the assertion, with no requirement that \(v=v'\). The second diagonal follows by a coordinate reflection. Thus for all needed \(j\) the log of each of the two trace norms is at most
\[
              C_{L,r}(k+1) A_\perp\log(2+\log n).                    \tag{49}
\]
Indeed iterating the first inequality in (48) adds at most \((L^2-1)\log B\) per level, and the second inequality uses this accumulated estimate **once**. Iterating a bound with \(G_{j/L}^2\) instead could multiply the log loss at every level.


### IV.3 · Construction and error propagation

**PROVED** Put \(\Gamma=(k+1)A_\perp \log(2+\log n)\). All Hilbert norms here are the product Haar norms on the stated free indices. For every constant \(b>0\), all the *exact* normalized polynomial square tensors just considered have a subspace on each **single side**, independent of all corners, of log dimension \(\le C_b\Gamma\) with projection error in norm \(\le e^{-b\Gamma}\). First expand the corner dependence in an orthonormal basis of the degree-bounded polynomial space on those links. There are at most \(B^{O(1)}\) coefficients, and the trace norm of each coefficient across either adjacent split is at most the bound in (49) after exponentiating. Integrate against a unit \(L^2\) basis function and use its \(L^1\) bound. For each coefficient retain its largest \(R\) singular directions on one pair of sides. Its squared error is at most the squared trace norm divided by \(R\). Take the common pair span and sum the squared errors by orthogonality. In this way for either adjacent pair one gets any requested norm error \(e^{-b'\Gamma}\) for log dimension \(O_{b'}(\Gamma)\). For a chosen side take the two adjacent pairs containing that side and apply the intersection proof in III.4, placing all corner variables in the fourth slot. For an unnormalized vector of norm \(N\), the same proof gives squared error at most \(N(\epsilon_1+\epsilon_2)+N^2\delta\). Here \(N\le B\). Increase \(b'\) and take \(\delta\) equally small to obtain the claimed single-side estimate. This argument uses the two different diagonal reflections of the **same** tensor.

**PROVED** Here is an algorithm which requires neither unknown eigenvectors on the full torus nor the value of \(p\). Choose a positive integer \(m\) for a trial and use rank cap \(R_m=\lceil e^{m\Gamma}\rceil\). In actual use all tensors are **unscaled**.

1. Form \(H_{d_0}\) exactly for (46). Its total number of links is \(O_{d_0}(A_\perp)\). Expansion and multiplication of the bounded-degree polynomials with individual Haar integration uses at most \(\exp(O_{d_0}(A_\perp\log(2+H)))\) coefficients. One may integrate monomials by the circle and radial coordinates in `library/gap-solve20-astra62.md` 42–59. Explicitly write the first row as \((\sqrt s e^{i\alpha},\sqrt{1-s}e^{i\theta})\). The two angles and \(s\in[0,1]\) are independent uniforms by the sphere area element. Terms with nonzero angular frequency vanish and the remaining integer powers \(s^a(1-s)^b\) integrate to \(a!b!/(a+b+1)!\) by integration by parts. Remove null vectors in any polynomial basis using the resulting Gram matrix. All required Hilbert operations are on finite spaces.
2. For \(j=L d_0,\ldots,L^k d_0\) in successive powers, make the untruncated array \(Y_j\) by tiling \(L\times L\) with the preceding approximant. At an interior corner integrate the product of the four polynomials in its transverse links. A junction within a new external side carries products of the two corresponding corner spaces. Keep the four outer corners unprojected. An open side is now in the product of \(L\) retained side spaces and \(L-1\) junction spaces. Orientation reversals are Haar isometries. In particular a side basis can be stored by its coefficients on that product. Inner products of a reversed pair of sides are computed recursively by child inner products in reversed order and the explicit junction integrals. One can equivalently keep a common span on each orientation and its finite reflection images. The fresh corner degrees have not grown because each outer corner was in just one child. A junction of two children becomes a side-interior variable and is never a corner again.
3. In \(Y_j\), for each individual open side against all other variables, take the leading \(R_m\) left singular vectors, or the whole supported space if smaller. Project all four sides by these commuting projections to form \(\widetilde H_j\). Their overlap matrices and the discarded norm are operations in the above finite product spaces. The bases are selected from \(Y_j\), with no oracle for \(H_j\). The matrix and tensor sizes at this step are at most \(\exp(O_{m,L,r}(\Gamma))\). Indeed the join of \(L^2\) tensors and its temporary indices raise the previous rank cap and the corner-space size to only fixed powers. Saving the child basis transformations avoids re-expanding a large side in individual links.
4. At side \(d_0 L^k=n/4\), contract the \(4\times2\) and \(4\times4\) periodic arrays, with ordinary Haar gluing. Even when two neighboring children share two opposite edges the indices belong to distinct children. The resulting integrals before truncations are exactly the polynomial integrals at the required \(t\) and \(2t\). The same error argument applies to an electric insertion: on one time seam flip the links of the prescribed spatial cuts in one copy of the gluing. These substitutions preserve Haar and degrees and the spatial face products. If using a flip through an interior location on a side, compute the new overlap matrix recursively on the links being flipped. No positivity of the truncated tensors is required.

**PROVED, error test.** A fixed, computable corner evaluation factor \(B_0\) suffices for all merges. For instance take \((d+1)^{16 A_\perp}\) with \(d=24H\), since each corner has two transverse links per site and no link is used in more than six faces. For a network with \(q\) children and no self-identification of an open side its norm is bounded by \(B_0^q\) times the product of their full norms. Hold corners fixed, use the contraction proof of (48), then use the corner supremum bound in IV.2. The same argument holds for differences and for any of the isometries just described. For exact base error zero keep an upper bound \(e\) on the preceding absolute norm error. At a merge with computed child norm \(M\), put
\[
          d_{\rm in}=q B_0^q\,e\,(M+e)^{q-1},\qquad
          e_{\rm new}=d_{\rm in}+\|Y_j-\widetilde H_j\|_2 .          \tag{50}
\]
Indeed telescope the replacement of one child at a time. At the final scalar contractions use \(d_{\rm in}\) alone. Check that this allowance is at most \(n^{-p_1-2}\) times the absolute computed ordinary scalar on each of the two geometries, with both scalars positive. If not, increase \(m\) and repeat from the stored base. No test against a vanishing alternating sector sum is necessary. At fixed \(n\) sufficiently high ranks retain all polynomial degrees, so this procedure terminates.

To prove (45) we need a bound with \(m\) independent of \(n\). Work with hats in (50). The recurrence is identical since the normalizing factors multiply on tiling. Choose \(m\) large enough for the preceding exact single-side estimate at \(b\) to be specified. Then the norm discarded by each optimal projection of \(\widehat Y_j\) is at most \(\widehat d_{\rm in}+e^{-b\Gamma}\). For this inequality a good approximating subspace of the true tensor in the ambient Hilbert space suffices, since the optimal singular subspace of the computed tensor is as good and is available inside the stored product. Summing the four losses proves
\[
       \widehat e_{\rm new}\le5\widehat d_{\rm in}+4e^{-b\Gamma}.
\]
While \(\widehat e\le1\), (47) gives \(\widehat M+\widehat e\le B+2\). Also \(\log B_0=O(A_\perp\log(2+\log n))\). Thus each amplification is at most \(\exp(C_{L,r,p_1}\Gamma/(k+1))\). This constant is independent of \(b,m\). Iterating from zero for at most \(k+1\) merges including the final scalar, the sum of the errors is bounded by \(4(k+1)\exp((C'_{L,r,p_1}-b)\Gamma)\), enlarging \(C'\) to absorb fixed factors. Choose \(b>C'+2\); the bound is below one at every step for late cutoffs and proves its own induction hypothesis. The exact normalized ordinary Wilson integrals are \(\ge1\) by definition of \(p\). Their polynomial counterparts are therefore at least \(1-O(n^{-p_1-2})\) in the same units. Both stopping tests pass eventually. For a twisted integral the absolute error in Wilson ordinary units is also \(O(n^{-p_1-2})\): the pointwise comparison is relative on the positive twisted integrand, and its trace is bounded by the ordinary one by unitarity. If testing it separately use the same allowance with the ordinary denominator. This proves (45), including the search for the cap. The exact model in these comparisons is still the original **positive** Wilson model.

**PROVED, link to the fold.** If the two ordinary answers are \(\widetilde Z(t),\widetilde Z(2t)\), the difference between \(2\log\widetilde Z(t)-\log\widetilde Z(2t)\) and the last fold is \(O_{p_1}(n^{-p_1})\) by the relative estimates and the mean value bound for the log near one. A strictly successful upper margin on infinitely many members of this family would suffice by Corollary OF (`library/cmtew-crux-fable-5-2.md` 58–77). The proof does not provide that margin.

**ARGUED** This is a deterministic reduction in the size of intermediate matrices with known propagation of errors through both periods. There is no primitive success check at one coarse coupling. Computing a single very large lattice, even exactly, would still not establish a bound all the way out a sequence. The first missing uniform estimate concerns what the retained contractible and winding states do when the two periods are actually joined.

**CHECKED by this reader, failed draft.** The first kernel invocation for IV (`scratch/MergeArithmetic.lean` and `scratch/MergeArithmetic.log`) failed. A simplification reduced the second goal to True before an equality proof was supplied. Its error recovery inserted a placeholder. **None** of the following output from this draft is used as a check. Verbatim `#print axioms` lines, including the failed declaration, follow.

```text
'R2456.quarter_weights' does not depend on any axioms
'R2456.merge_areas' does not depend on any axioms
'R2456.crossing_count' depends on axioms: [propext]
'R2456.four_sides' depends on axioms: [propext, Quot.sound]
'R2456.base_tile_size' depends on axioms: [propext, sorryAx]
```


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Replacing the last proof by direct associativity corrected the failed submission. This checks only the arithmetic of the face and corner factors, tile counts, and four-side estimate. The graph identities, contraction inequalities and analytic hypotheses are outside these small statements. Files `scratch/MergeArithmetic2.lean` and `scratch/MergeArithmetic2.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.49 1.68 1.86. Command `~/.elan/bin/lean -j1 -M 4000 MergeArithmetic2.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.quarter_weights' does not depend on any axioms
'R2456.merge_areas' does not depend on any axioms
'R2456.crossing_count' depends on axioms: [propext]
'R2456.four_sides' depends on axioms: [propext, Quot.sound]
'R2456.base_tile_size' depends on axioms: [propext]
```


## Experiment V · count the obstruction while the size grows

**ARGUED** Before attempting a subtraction at physical size, find the size of the term to be subtracted in a regime where it can be measured. A good stress test for a proposal about the light spectrum is to ask for its prediction in a simultaneous weak and growing-volume limit. A small local fluctuation can coexist with extremely many almost indistinguishable global states. I want the answer even if all charged states and all nonzero momenta are discarded. The idea I take from the reading is to preserve the full character profile of the measurement, and to adapt the comparison space to the actual near-extremizer.

**CITED, what is already in the lane.** See `library/gap-solve2-astra62.md` 54–79, 140–181 for the fixed-side periodic determinant, the three periods and electric sectors, `library/gap-solve23-astra62.md` 7–65, 266–331 for the transfer, the joint **Perron** estimate and the count obtained by first holding the side fixed, and `library/cmtek-crossover-openai.md` 110–175 for helical tori and the two powers of \(\beta\) with a log error \(O(V\log(2\max(n,t)))\). I use the helical construction. I give a separate proof below of the normalization needed at the spectral step. The point of this experiment is a **relative** asymptotic, also with insertions, in a growing range. The earlier error can be much larger than the signal there.

### V.1 · The two formulas

**PROVED below** Use the normalization of (26). Let \(n,t\ge3,\ V=n^3t,\ \tau=t/n\). Let \(\tau\) vary over a compact subinterval of \((0,\infty)\). Identify the top time edge from \(x\) with the edge landing at \(x+\xi\) on the bottom, \(0\le\xi_i<n\) integral, with spatial coordinates modulo \(n\). Thus the four periods are \(\lambda_i=n\widehat i,\ \lambda_0=t\widehat0-\xi\). Write \(Z_{\eta,\xi}\) for \(\operatorname{Tr}(\tau_\xi C_\eta T^t)\) with \(C_\eta\) the product of the center cuts indicated by \(\eta\in(\mathbb Z/2)^3\). Use the convention on translations given by this landing rule. Each sign is applied to the wrapped spatial link at **arrival**. This is the integral with deficit
\[
 S=\tfrac12\sum_p |U_{\partial p}-z_p|^2,\qquad
 z_{0i}(x,t-1)=(-1)^{\eta_i\mathbf1_{(x_i+\xi_i\bmod n)=n-1}},
\]
and all other signs positive. Indeed the spatial half weights are invariant, the vertex integral projects, and the inserted cuts change just the comparison across the closing time step. Moving a cut by translation differs by a vertex center gauge on the intervening slab. Thus these symmetries commute on physical states.

Let \(\Delta_\chi\) be the scalar nearest-neighbor positive Laplacian on this torus, with signs \((-1)^{\chi_\mu}\) on the **periods** \(\lambda_\mu\). Put \(K=\det{}'\Delta_0\), prime omitting the constant, \(a_\beta=c_0^3(2\pi/\beta)^{9/2}\), and let \(e_0\) denote the temporal character. Embed \(\eta\) with zero time component. As \(\beta\to\infty,\ n\le\beta^{1/32}\), uniformly also in \(\xi\), for one absolute \(C_*>0\),
\[
 \begin{split}
 Z_{0,\xi}&=(1+o(1))\, C_*\,a_\beta^V V^{3/2} K^{-3}\,
                      \beta^{3/2}\log\beta,\\
 Z_{\eta,\xi}&=(1+o(1))\,2 a_\beta^V
           \prod_{\chi=\eta,e_0,\eta+e_0}(\det\Delta_\chi)^{-1}
                    \qquad(\eta\ne0).
 \end{split}                                                       \tag{51}
\]
The relative contribution of a nonidentity insertion for the same \(\xi\) is of order \((\beta^{3/2}\log\beta)^{-1}\), with both comparison constants allowed to depend on the compact interval. The spatial momentum of a center-neutral state can still be nonzero. The computation of the doubly projected measure is in V.8.

### V.2 · Coverage before choosing coordinates

**PROVED** Use probability Haar and chord distance. Set \(h=(\log\beta/\beta)^{1/2}\) here. Use the monotone rooted tree in the open box. Keep the three spatial root wraps and the top edge at \(x=0\) in tree gauge. Their four values are \(H_i,H_0\). For a spatial edge set \(G_e(H)=H_i^{\mathbf1_{x_i=n-1}}\), for an interior time edge use one and for the top time edge use
\[
   G_e(H)=H_1^{d_1}H_2^{d_2}H_3^{d_3}H_0,\qquad
   d_i=\lfloor(x_i+\xi_i)/n\rfloor .
\]
These words have the period displacement of the based edge loop. With commuting spatial \(H_i\) and \(H_0H_i=(-1)^{\eta_i}H_iH_0\), they realize the exact signs. The carries cancel because taking the unit step before or after adding \(\xi\) produces the same total carries. Only moving the arriving spatial wrap past \(H_0\) contributes a sign. There is such a tuple in all cases. For nonzero \(\eta\), choose \(H_0=\mathbf i\), \(H_i=\mathbf j\) for odd indices and one otherwise, in quaternion notation.

Product caps of radius \(\beta^{-1/2}\) around this exact field have probability at least \((c\beta^{-3/2})^{4V}\) and cost at most \(CV\) in the exponent. We may discard \(S>C Vh^2\) at relative cost at most \(\exp(-V\log\beta)\) with a sufficiently large fixed \(C\). On the retained set every face has chord error \(O(n^2h)\). A tree edge loop followed by the inverse of its word of generators closes on the cubical cover. The same holds for commutators of generator loops. Sort the signed unit steps by axis and cancel. There are \(O(n^2)\) interchanges because the lengths are \(O(n)\). Each costs the error of one face, and the product of central signs is fixed by evaluating on the exact field. Consequently, in tree gauge,
\[
 \max_e|U_e-G_e(H)|\le \sigma,\quad
 |H_\mu H_\nu-z_{\mu\nu}^{\rm per}H_\nu H_\mu|\le \sigma,\qquad
 \sigma=Cn^4 h,                                                     \tag{52}
\]
where \(z_{ij}^{\rm per}=1,\ z_{0i}^{\rm per}=(-1)^{\eta_i}\).

For \(\eta\ne0\) choose a fixed odd spatial index \(j\). The pair \(H_0,H_j\) almost anticommutes. Conjugation almost takes each to its negative, so their scalar parts are \(O(\sigma)\). The scalar part of the anticommutator bounds the dot product of their vector parts by \(O(\sigma)\). Normalize and orthogonalize to get an orthogonal imaginary pair within \(O(\sigma)\). The other two spatial vector parts must be within \(O(\sigma)\) of the line of the second, by commutation with \(H_j\). Commutation with \(H_0\) forces an even component to be within \(O(\sigma)\) of \(\pm1\), and anticommutation forces an odd one within \(O(\sigma)\) of \(\pm\) the second unit. A global rotation puts the ordered pair at \(\mathbf i,\mathbf j\). There are four orbits, since the two remaining signs are free and the stabilizer of the ordered pair in SU(2) is precisely the two central elements. Thus up to gauges we have distance \(O(\sqrt V\sigma)\) in product metric to one of the four fixed fields \(U^0\).

For \(\eta=0\) seek a **possibly noncommuting** constant background, times central seam signs \(\zeta\). Use individual signs to choose \(\exp B_i=\zeta_i H_i\) with \(|B_i|\le\pi/2\). The based time generator runs straight up, then back along the reverse of the spatial tree path to \(\xi\). Let \(W\) be the product of \(\exp(B_i/n)\) along that forward spatial path, in its actual order. Choose \(\exp(\tau B_0)=\zeta_0 H_0 W\), with \(\tau|B_0|\le\pi/2\). All pairwise cross products \(B_\mu\times B_\nu\) are \(O(\sigma)\). Indeed the spatial log vectors are bounded multiples of the imaginary parts, which almost commute in the sense of (52). The powers in \(W\) have the same property relative to each \(H_i\) since \(\xi_i/n\le1\). The commutation error of a product is at most the sum of its factors' errors. Taking the signed log on the hemisphere again gives the bound for \(B_0\).

Use the link signs \(\zeta_e=G_e(\zeta)\). The background \(\zeta_e\exp(B_\mu/n)\) has the four exact based transports \(H\) just prescribed. Each face error is \(O(\sigma/n^2)\), by the quaternion cross product identity. Applying the same path sorting to it in tree gauge shows that it also differs from \(G_e(H)\) by at most \(C\sigma\) per edge. Hence the product distance to this background up to gauge is \(O(n^6 h)\). Rounding first to an exactly commuting background can lose a square root at this stage.


### V.3 · Measure and the small singular values

**PROVED** Let \(X\) denote the four moving-edge fields, with the Euclidean sum norm on Lie algebra arrays. In the periodic case use the map
\[
 X_{x,\mu}=\zeta_{x,\mu}\,
          g_x\exp Y_{x,\mu}\exp(B_\mu/n)g_{x+\widehat\mu}^{-1},
 \qquad g_{\rm root}=1 .                                           \tag{53}
\]
Choose \(\pi/2<\vartheta<\pi\) fixed and \(|B_i|,\tau |B_0|<\vartheta\). Use vertices of mean zero and edge fields of mean zero separately in each direction. The infinitesimal gauge map on these spaces is
\[
 (D_B v)_{x,\mu}=v_x-\operatorname{Ad}(\exp(B_\mu/n))v_{x+\widehat\mu}.
\]
Take \(Y\) in \(E_B\), the orthogonal complement of its image **within the mean-zero edges**. On nonzero frequencies \(D_B\) has least singular value at least \(c/n\). In fact the untwisted reciprocal grid is
\[
 p_i=2\pi j_i/n,\qquad p_0=(2\pi j_0+p_s\cdot\xi)/t
\]
modulo \(2\pi\), with \(p_s\) the spatial part. At a nonzero spatial index one nonzero spatial component stays at distance at least \((2\pi-2\vartheta)/n\) from zero modulo \(2\pi\) even after either adjoint shift of that component. At spatial zero the time component works the same way with \(t\). This argument requires no common color basis for noncommuting \(B\). Thus the dimension of \(E_B\) is \(9(V-1)\).

In the twisted case replace \(\zeta_e\exp(B_\mu/n)\) by \(U^0_e\) with the perturbation on its left. Omit \(B\), use **all** vertex gauges and the orthogonal complement on **all** edges. Use \(D v=v_x-\operatorname{Ad}(U^0_e)v_{x+\widehat\mu}\). In the three axes the adjoint seams have characters \(\eta,e_0,\eta+e_0\). Their phases add \(\pi\chi_i\) to the spatial numerators and \(\pi\chi_0\) to the time numerator using the resulting shifted \(p_s\). Each character is nonzero and gives the same lower bound \(c/n\), using a shifted spatial coordinate first if available. Here \(\dim E=9V\).

At \(Y=0\) the volume factors against product probability Haar for the free \(g\)'s, Lebesgue \(dB\) when present, and Euclidean volume \(dY\) in the indicated space, are respectively
\[
 \begin{split}
  &c_0^{\,3V+1}V^{-3/2}
     (\sqrt V/n)^{12}\ \prod_\mu\operatorname{sinc}^2(|B_\mu|/n)\
                      \sqrt{\det(D_B^*D_B)},\\
  &c_0^{\,3V}\sqrt{\det(D^*D)} .
 \end{split}                                                       \tag{54}
\]
Here \(\operatorname{sinc}u=\sin(u)/u\) with value one at zero. To verify, translate the output tangent columns back by the gauges. Replace each rooted infinitesimal gauge by its mean-zero part. The subtracted constant conjugation is in the span of the other columns since \((B,Y)\) rotate together, including the space \(E_B\). This replacement costs the volume of projection from root-zero to mean-zero vertices. In one color the projection is isometric on their intersection and has last singular value \(V^{-1/2}\), the inner product of the unit normals. This gives \(V^{-3/2}\) in three colors. Now the three types of columns are mutually orthogonal in blocks at \(Y=0\). Constant edges from \(B\) have scale \(\sqrt V/n\) and the ordinary exponential on the three-sphere has the two transverse stretches \(\operatorname{sinc}\) and radial stretch one. The other blocks are the gauge map and an isometry. Each edge Haar supplies \(c_0\), each free vertex Haar divides by \(c_0\). These arguments prove (54). The rooted projection factor remains exact away from zero, by the same conjugation argument.

Here are uniform details justifying an actual change of coordinates. Near any \(B\) there are orthonormal identifications of the spaces \(E_{B'}\) with \(E_B\) with first two derivatives bounded in operator norm independently of the box. For example \(D_{B'}(D_B^*D_B)^{-1/2}\) differs from the isometry at \(B\) by \(O(|B'-B|)\) and has first two derivatives \(O(1)\), since those of \(D_{B'}\) are \(O(1/n)\) and the inverse square root costs \(O(n)\). Use its Gram inverse to form the projection on the complement. Restrict this projection to \(E_B\) and normalize by its Gram inverse square root using the convergent series near identity. This also gives
\(\|\Pi_{E_{B'}}-\Pi_{E_B}\|\le C|B'-B|\).
Use \(b=\sqrt V B/n\) as variable in the local map, mean-zero exponential gauges, and these orthonormal coordinates for \(Y\). The map in product geodesic coordinates centered at its value has second differential bounded by an absolute constant depending only on the aspect interval and \(\vartheta\), on a sufficiently small fixed ball. To see the dimension dependence, each product and exponential in one edge has bounded derivatives, a vertex is used a bounded number of times and \(\|u v\|_2\le\|u\|_\infty\|v\|_2\) for pointwise products. A constant increment of \(b\) enters each edge divided by \(\sqrt V\), and the frame derivatives just bounded cost \(O(n/\sqrt V)\) per \(b\) derivative. The same estimates apply to output logs on that ball. For fixed \(U^0\) the frame is constant.

At the origin of each such chart the least singular value is at least \(c/n\), by the orthogonal computation. On a ball of radius \(c'/n\), with \(c'\) small, applying the inverse derivative at zero makes the nonlinear remainder Lipschitz with constant \(\le1/2\). Solving by contraction covers an output ball of radius \(c''/n^2\) and gives an inverse displacement at most \(Cn\) times the target distance. The centers from V.2 have fixed margin to the allowed \(B\) boundary. A mean-zero gauge parametrization is enough here. Any resulting gauges can be rooted by absorbing the constant right factor \(g_{\rm root}\) into conjugation of \(B,Y\), which keeps the constraints. Thus all the retained integral is covered with
\[
             \|Y\|\le\rho=C n^7 h .
\]
Over this entire range the log of the volume factor differs from (54) by at most \(C V n\rho=o(1)\). Indeed after the exact rooted projection, the differential columns in the scaled orthonormal coordinates change by \(O(\|Y\|)\) in operator norm, and each log singular value changes by at most \(Cn\|Y\|\). This uses \(n^{12}h=o(1)\). The derivative calculation uses infinitesimal gauges translated at the actual \(g\) and hence is independent of their distance from identity.


### V.4 · Multiplicity where it matters

**PROVED** On the part \(|B|\le\delta\) for a sufficiently small fixed \(\delta>0\), \(\|Y\|\le\rho\), the periodic parametrization with the sixteen choices of \(\zeta\) is injective for large \(\beta\). Here and below use the Euclidean norm on the tuple. Different signs are distinguished by the four based transports, within \(O(\delta+n\rho)\) of their central values. If two chart fields with the same signs are related by a rooted gauge \(g\), that gauge is within \(C(\delta+n\rho)\) of one everywhere. Propagate from the root along the tree, using that the two representative links on it are within \(C(\delta/n+\rho)\) of one.

Write \(g_x=\exp(v_x)h_0\) with \(\sum v_x=0\) and \(\|v\|_\infty=O(\delta+n\rho)\). For existence take a minimizer of the sum of squared geodesic distances to the \(g_x\)'s on the group. Comparing with identity puts it within twice the maximum distance to identity, and differentiation in this normal neighborhood gives the zero sum of the right-translated logs. Absorb \(h_0\) by conjugating the second tuple. Call the two resulting tuples \((B,Y),(B',Y')\), and put
\[
 a=(\sqrt V/n)|B-B'|,\quad u=\|Y-Y'\|,\quad d=\|D_0v\|.
\]
Removing signs and taking edge logs of the equality gives
\[
 \|(B-B')/n+(Y-Y')-D_0v\|
                  \le C(\delta+n\rho)(a+u+d) .                     \tag{55}
\]
The constant term is replicated over sites. For detail, \(\log(e^Y e^{B/n})-Y-B/n\) has first derivatives bounded per edge by \(C(\delta/n+\rho)\). The gauge change of a log \(R\), less \(v_x-v_{x+\widehat\mu}\), has error at most
\[
 C(\|v\|_\infty+|R|)|v_x-v_{x+\widehat\mu}|+
 C|R||v_x|.
\]
For equal endpoint gauges this follows from exact conjugation. Vary the second endpoint from the first using smoothness and its derivative at zero. Now \(\|R\|_\infty\le C(\delta/n+\rho)\) and \(\|v\|\le Cn d\) by the mean-zero bound. These prove (55), with either choice of direction of the relative gauge fixed accordingly.

The first term is orthogonal to the other two. The projection of \(Y-Y'\) on \(\operatorname{ran}D_0\) has norm at most \(C\delta u+C|B-B'|\rho\), since its projection on \(\operatorname{ran}D_B\) comes only from \(Y'\) and the projections vary as in V.3. Hence the left side of (55) bounds \(c(a+u+d)\) from below for small \(\delta\) and large \(\beta\) by orthogonality and the triangle inequality. Absorb the right side. The gauge is then constant and the root fixes it, proving injectivity.

In a twisted chart the based transports at the root are within \(O(n\rho)\) of the fixed tuple. Different orbits cannot meet, by compactness and separation of the finitely many tuples up to rotation. For two fields in one chart the root gauge must nearly commute with \(\mathbf i,\mathbf j\), so is within \(O(n\rho)\) of a central sign by the cross product formula. Propagation on the tree gives this bound everywhere with the same sign. Remove the sign, take logs \(v\), and use (55) with \(a=0,\ D\) in place of \(D_0\), and error \(Cn\rho(u+d)\). Indeed translate the second endpoint infinitesimal gauge by the fixed adjoint edge before taking the log and use \(\|v\|\le Cn\|Dv\|\). Now \(Y-Y'\perp\operatorname{ran}D\) exactly. Thus there are exactly two representations, differing by this global sign. This explains the coefficient \(4/2\) in (51). Away from \(|B|\le\delta\) in the periodic case we need only an upper bound. Counting multiplicity there is allowed. All these integration assertions follow by ordinary local change of variables with the nonsingular derivatives above, partitioning the parameter space into countably many disjoint measurable pieces of injectivity.


### V.5 · The transverse integral

**PROVED** At a periodic constant background put \(M=\max_{\mu,\nu}|B_\mu\times B_\nu|\). The exact constant deficit is
\[
 S_0(B)=2\tau\sum_{\mu<\nu}
   \operatorname{sinc}^2(|B_\mu|/n)\operatorname{sinc}^2(|B_\nu|/n)
                                |B_\mu\times B_\nu|^2.              \tag{56}
\]
This follows by taking half the square of the commutator chord, twice the length of the cross product of the imaginary parts. In particular \(S_0\asymp M^2\) uniformly since \(n,t\ge3\). In any retained chart \(\sqrt{S_0}\le\sqrt S+C\|Y\|\) by bounded face incidence. Thus \(M=O(n^7 h)=o(1)\) initially. There is a commuting tuple \(C\) with \(\epsilon=|B-C|\le C_1\sqrt M\) and the same bounds on individual lengths. Take all zero for longest vector \(\le\sqrt M\), otherwise project onto the longest axis. If all commute take \(C=B\).

Write \(F(B,Y)\) for the quaternion face array minus the sign array, so \(2S=\|F\|^2\). At \(Y=0\) denote the \(Y\) derivative by \(d_B\), defined first on all edges. Its output on a mean-zero input has mean zero in each orientation. The signs multiply out and the derivative is a constant-coefficient difference operator on the skew torus. Thus \(F(B,0)\perp d_BY\). Smoothness, bounded incidence and the second-order Taylor formula on each face give
\[
 \|F(B,Y)-F(B,0)-d_BY\|_2\le C_1\|Y\|_2^2,\qquad
 \|F(B,Y)-F(B,0)-d_BY\|_1\le C_1\|Y\|_2^2,\qquad
 \|d_B-d_C\|\le C_1\epsilon/n .
\]
The first two estimates use the sum of squared sizes of four inputs on a face. The supremum of \(|F(B,0)|\) is at most \(C_1 M/n^2\).

At \(C\) the derivative is the covariant curl, up to an orthogonal choice of output frame on each face. Indeed the four terms from differentiating an oriented product at a flat background are \(Y_\mu+S_\mu Y_\nu-S_\nu Y_\mu-Y_\nu\), where \(S_\mu\) shifts and applies the adjoint of the forward link. In the twisted case multiply also by the fixed sign. The shifts commute for exact adjoint flats. On each scalar wave they give the wedge calculation of (28), with the shifts of V.3. Thus \(d_C D_C=0\), and \(d_C\) restricted to \(E_C\) has minimum singular value \(\ge c/n\), with three copies of the scalar square-root Laplacian value per color and allowed frequency. Take
\[
 J=\Pi_{E_C}|_{E_B},\qquad d_C Y=d_C JY .
\]
The second equality uses mean zero. The singular values of \(J\) are in \([1-C_1\epsilon^2,1]\) by the projection bound. In particular \(\|d_C JY\|\ge(c'/n)\|Y\|\). Combining the estimates gives
\[
 S(B,Y)=S_0(B)+\tfrac12\|d_C JY\|^2
                      \big(1+O(\epsilon+n\|Y\|+M)\big).             \tag{57}
\]
For example, the cross term with \(F(B,0)\) costs \(O((M/n^2)\|Y\|^2)\) using the \(\ell^1\) bound. In a twisted chart use the fixed \(D,d,E\), \(S_0=M=\epsilon=0,\ J=1\). There is no constant face term.

The error in parentheses tends to zero even with the initial bounds. On the retained domain (57) therefore improves them to
\[
        M=O(n^2h),\qquad \|Y\|=O(n^3h),\qquad
        \epsilon=O(n\sqrt h).
\]
Now \(V(\epsilon+n\|Y\|+M)=o(1)\), since \(n^5\sqrt h+n^8h=o(1)\). One can even multiply these errors by \(\log\beta\). The gauge determinant can be taken at \(C\) with log cost \(O(V\epsilon)\), since \(\|D_B-D_C\|\le C_1\epsilon/n\). The change from \(Y\) to \(JY\) costs \(O(V\epsilon^2)\) in log by the singular values. These are changes in one fibre at a time. No derivatives of a closest commuting tuple are required. A measurable choice is given by the first longest axis rule.

For an upper bound integrate the resulting Gaussian over the whole transverse space. Changing its precision by the common relative error of (57) costs \(o(1)\) in log. The \(B\)-integral can be restricted to \(S_0\le C_2 Vh^2\). For the lower bound use \(|B|\le\delta,\ S_0\le Vh^2\) in the periodic chart, all four divided charts in the twisted case, and \(\|d_C JY\|^2\le Vh^2\) in both. These restrictions ensure the improved bounds directly, and lie in the injective or counted regions. At least \(1-O(1/\log\beta)\) of the transverse Gaussian is kept, by its second moment at most \(C_2 V/\beta\) in these coordinates. Thus, apart from the scalar factors in (54), this integration supplies \((2\pi/\beta)^{\dim E/2}\) times
\[
 \frac{\sqrt{\det(D_C^*D_C)}}
 {\sqrt{\det((d_C|_{E_C})^*(d_C|_{E_C}))}}
       =\prod_{\rm colors}\ \prod_{p\ {\rm allowed}}
                                    \omega(p+\alpha)^{-1}.           \tag{58}
\]
Here \(\omega\) is the four-dimensional symbol of (26). In the twisted formula use all waves with shifted period characters and \(\alpha=0\). In the periodic formula use ordinary waves other than index zero in all three colors. For \(C_\mu=c_\mu e\) collinear the additional shifts \(\alpha\) are \(0,2c/n,-2c/n\) as four-vectors. In (58) one gradient factor cancels one of the three curl factors of each square root. This proves the twisted formula including the Haar normalization.

**PROVED, control near a varying character.** Uniformly,
\[
 \log K=VI+2\log n+O(1),\quad
 \log\det\Delta_\chi=VI+O(1)\quad(\chi\ne0),
\]
and the periodic right side of (58) is \(K^{-3}\exp(O(|C|))\). Here is an extension of the proof after (28) which keeps a bounded error. Smooth the symbol log to the constant \(-2\log n\) inside radius \(a/n\), with transition out to \(2a/n\). Take \(a>0\) so small that no allowed wave is affected, also along the straight line from zero to any shift used in (58). The separation follows from V.3. The integral changes by \(O(n^{-4})\). Fifth and sixth derivatives in any coordinate directions have \(L^1\) norms \(O(n)\) and \(O(n^2)\). The normalized sum over the entire reciprocal grid, including the wave to be omitted, retains precisely the Fourier coefficients indexed by the period lattice, multiplied by phases of modulus one. This follows by finite character orthogonality. A period with coefficient vector \(l\) has length at least \(c n|l|\), by bounded aspect and \(0\le\xi_i/n<1\). The nonconstant terms cost \(O(n^{-4})\) in the normalized sum by five integrations by parts. This works also for characters. The smoothed zero value for the ordinary unshifted grid is exactly \(-2\log n\). For variation in \(c\), a differentiated shifted symbol has zero integral and fifth derivative \(L^1\) norm \(O(n^2/n)\), giving the same error. The shifted omitted term has derivative \(O(1)\) because the smoothed log has gradient \(O(n)\). Thus the change in the **unnormalized** sum is \(O(|C|)\) as claimed.


### V.6 · The central integral and its coefficient

**PROVED** For any fixed small ball about zero in the twelve \(B\) coordinates, putting \(v=\beta\tau\),
\[
 \int_{\rm ball}\exp\left(-2v\sum_{\mu<\nu}|B_\mu\times B_\nu|^2\right)dB
       \sim C_0 v^{-3}\log v,\qquad C_0=\pi^6/8 .                    \tag{59}
\]
Choose the longest vector \(B_q=r e\) as pivot, ignoring ties of measure zero, with \(e\) a unit vector. For the other three write
\[
 B_i=r b_i e+(\sqrt v\, r)^{-1} w_i,\qquad
 w_i\in e^\perp,\qquad b_i^2+|w_i|^2/(vr^4)\le1.
\]
Including the polar volume the Jacobian gives \(v^{-3}(dr/r)d\Omega(e)\prod_i db_i\,d^2 w_i\). The quantity in the exponent with positive sign becomes
\[
 2\sum_i|w_i|^2+2\sum_{i<j,\ i,j\ne q}
     \big(|b_i w_j-b_j w_i|^2+|w_i\times w_j|^2/(v r^4)\big),
\]
by perpendicularity. Below \(v^{-1/4}\) use the ordinary twelve-dimensional volume \(O(v^{-3})\). Above that radius set \(r=v^{-u}\). After dividing by \(\log v\) the integral converges by domination by the first Gaussian and the bounded \(b\) cube. Almost everywhere \(0<u<1/4\) the ball constraint disappears and \(v r^4\) tends to infinity. For fixed \(b\), each of the two perpendicular coordinates has matrix \((1+|b|^2)I-b b^t\) in the quadratic form before the factor two, with determinant \((1+|b|^2)^2\). The joint Gaussian integral is \((\pi/2)^3(1+|b|^2)^{-2}\). Summed over pivots the integrals of the last factor over the cubes equal \(\pi^2\). Indeed integrate \(e^{-|s|^2}\) on \(\mathbb R^4\) by its largest absolute component \(s_q=\pm R,\ s_i=s_q b_i\) and use \(2\int_0^\infty R^3 e^{-R^2(1+|b|^2)}dR=(1+|b|^2)^{-2}\). Multiplication by \(4\pi\) from \(e\) and \(1/4\) from \(u\) proves (59). On any bounded domain outside a ball of fixed radius \(\delta>0\) the same pivot estimate is \(O_\delta(v^{-3})\) because \(r\) is bounded below.

Apply this computation to (56). On \(|B|\le\delta\) the change in the coefficient of each term is \(1+O(\delta^2)\). The sinc factors in (54) are also \(1+O(\delta^2)\) and the determinant correction is \(\exp(O(\delta))\). A constraint \(S_0\le Vh^2\) in the lower bound has negligible effect. On its complement bound the integrand by \(\exp(-V\log\beta/2)\) times the one at half coupling and use the upper integral at that coupling. Outside the fixed ball use the uniform lower bound on all the sinc factors and the last estimate after (59). The domain of \(B\) contains a ball of fixed radius for compact aspects and is uniformly bounded. Sum the sixteen central choices, take the limit and then send \(\delta\) down to zero. This gives the periodic formula of (51) since
\[
 V^{-3/2}(\sqrt V/n)^{12}\tau^{-3}=V^{3/2},\quad
 C_*=16c_0 (2\pi)^{-9/2} C_0=\frac{\pi^4}{(2\pi)^{9/2}} .
\]
Here \(c_0=1/(2\pi^2)\) by round three-sphere volume. The powers of \(\beta\) are \(\beta^{9/2}\) from the missing transverse Gaussian and \(\beta^{-3}\) from (59). Finally the log determinant bounds following (58) cancel the size powers in the ratio of the two lines of (51) since \(V\asymp n^4\). This proves all the assertions of V.1.

### V.7 · Checking the vacuum by a long cylinder

**PROVED** Define on the spatial grid \(p=2\pi j/n\)
\[
 f(p)=2\operatorname{arsinh}\sqrt{\sum_{i=1}^3\sin^2(p_i/2)},
 \qquad A=a_\beta^{n^3}\exp\big(-3\sum_p f(p)\big).
\]
The period product at each nonzero spatial wave gives
\[
 K=t^2 e^{t\sum_p f(p)}
        \prod_{p\ne0}|1-e^{-tf(p)+\mathrm i p\cdot\xi}|^2 .         \tag{60}
\]
Indeed the time symbol is \(2(\cosh f-\cos p_0)\). Factor it into \(e^f(1-e^{-f+\mathrm i p_0})(1-e^{-f-\mathrm i p_0})\) and use the roots of unity. At spatial zero the derivative of \(z^t-1\) at one gives the omitted-mode product \(t^2\). In particular \(Z_{0,0}(t)/A^t\) from (51) is \((1+o(1))C_*\beta^{3/2}\log\beta\) times
\[
              \tau^{-9/2}\prod_{p\ne0}(1-e^{-tf(p)})^{-6}.          \tag{61}
\]
For \(\tau\ge1\) the product in this display is between one and an absolute constant. At centered indices \(f(p)\ge c|j|/n\) by the sine and inverse hyperbolic sine bounds on a compact interval, and the exponential series is summable on the infinite spatial grid.

I claim for the actual spectral radius
\[
            n\log(\lambda/A)=o(1) .                                \tag{62}
\]
For the lower bound \(\lambda^t\ge Z_{0,0}(2t)/Z_{0,0}(t)\) by positivity. Use (61) first with \(t=mn\) for any fixed positive integer \(m\), then let \(m\to\infty\). The ratio of the two factors in (61) is bounded below by a positive absolute constant. Thus the lower limit in (62) is nonnegative.

For an upper bound we only need
\[
      Z_{0,0}(t)\le \beta^{C} A^t
      \quad\text{at}\quad t=n\lceil(\log\beta)^2\rceil.              \tag{63}
\]
Here are details of the aspect dependence, since (51) by itself would not justify this use. Repeat only the upper bound of V.2–5 with \(\xi=0\) for \(1\le\tau\le 2+(\log\beta)^2\). All crude smallness estimates there hold with a multiplier \(C(1+\tau)^C\). More explicitly the face error is \(O(\sqrt\tau n^2 h)\), word lengths are \(O(\tau n)\), and the number of swaps is \(O(\tau^2 n^2)\). There is no \(W\) factor to bound. The time log is divided by \(\tau\). The product distance in V.2 is \(O(\tau^3 n^6 h)\). The smallest gauge or flat transverse singular value is bounded below by \(c/(\tau n)\). In the frame construction the first two derivatives of the normalized input columns cost at most \(C\tau\), so the frame derivatives cost at most \(C(1+\tau)^2\) on neighborhoods of radius \(c/\tau\) in \(B\). The constant-edge stretches are uniformly bounded below in \(b\) coordinates. The inverse-function ball can therefore be taken of radius \(c/((1+\tau)^4 n)\) in the parameters, also inside the time margin, and its inverse derivative costs \(C\tau n\). This gives \(\rho=C\tau^4 n^7h\) and the log volume error \(O((1+\tau)^C n^{12}h)\). In (56) the factor \(\tau\) only improves the lower bound, the projection estimates cost \(C\tau\), and the relative errors in (57) are bounded by \(C(\tau\epsilon+\tau n\|Y\|+\tau^2 M)\). As before first use \(\sqrt{S_0}\le\sqrt S+C\|Y\|\), then (57) itself. Thus after Gaussian integration all errors in log are bounded by a polynomial in \(1+\tau\) times \(O(n^{12}h+n^5\sqrt h+n^8 h)=o(1)\) even with that polynomial. The only remaining issue in an upper bound is (58). A bound \(\exp(C\tau)\) in that comparison would be too costly.

For a real spatial shift \(\alpha_s\), one has
\[
                  \sum_p f(p+\alpha_s)\ \ge\ \sum_p f(p).
\]
To see this, first for \(m>0\) compare
\(\sum_p\log(m+2\sum_i(1-\cos(p_i+\alpha_i)))\)
with the unshifted sum. Expand the log after factoring out \(m+6\). Each power of \(2\sum_i\cos\) has nonnegative Fourier coefficients and the grid average is maximized at zero shift, by orthogonality. Those powers occur with negative coefficients. Now average in an additional angle with \(m=2-2\cos u\). The logarithmic singularity at zero is integrable and the average of \(\log[2(\cosh f-\cos u)]\) is \(f\) by the same factorization as in (60) and the log series for a radius less than one, extended to one by the integrable log bound.

Apply this to one shifted color of (58). At the nonzero spatial indices \(p\), \(f(p+\alpha_s)\ge c_\vartheta |j|/n\) by separation from the shifted center. The product of the modulus factors in (60), including a temporal shift, is bounded below by a positive constant by summability. At spatial index zero put \(u=f(\alpha_s)\), \(v=\alpha_0\) so \(|tv|\le2\vartheta\). The product omitting the single time index zero is
\[
 e^{tu}\,\frac{|1-e^{-tu+\mathrm i tv}|^2}{2(\cosh u-\cos v)}
 \ \ge\ c_\vartheta\, e^{tu}\,\frac{t^2}{(1+\tau)^2}.
\]
At the origin take the continuous value. For \(tu\le1\) the numerator is at least \(c_\vartheta t^2(u^2+v^2)\) by the cosine bound with \(2\vartheta<2\pi\). For \(tu\ge1\) it is bounded below and \(t^2(u^2+v^2)\le C(1+\tau)^2\). The denominator is at most \(C(u^2+v^2)\). Thus the product in each color before inversion is at least
\(c_\vartheta t^2(1+\tau)^{-2}\exp(t\sum_p f(p))\).
Use this in (58), bound the \(B\) volume by a constant and discard \(e^{-\beta S_0}\). The remaining factors of (54) and of the missing Gaussian are powers of \(n,\tau,\beta\) times absolute constants. This proves (63). Since \(\lambda^t\le Z_{0,0}(t)\), it gives \(n\log(\lambda/A)\le C\log\beta/\tau=o(1)\) at the specified long period. This completes the independent cylinder derivation of (62).


### V.8 · The joint counting measure

**PROVED** Take \(n\to\infty,\ \beta\ge n^{32}\). For fixed \(q\in\mathbb Z^3\) use the momentum character \(e^{2\pi\mathrm i q\cdot\xi/n}\). For any electric character \(e\in(\mathbb Z/2)^3\) let \(E_j=-\log(\lambda_j/\lambda)\) in this joint sector, including multiplicities and omitting kernel. Then, vaguely on \([0,\infty)\),
\[
 \boxed{\displaystyle
  \frac{\sum_j\delta_{nE_j}}{\beta^{3/2}\log\beta}
   \ \longrightarrow\
   \frac{C_*}{8\Gamma(9/2)}
    \sum_{\substack{l\ge0\\\sum_{a,s} a\, l_{a,s}=q}}
          \left(x-\sum_{a,s}2\pi|a|\,l_{a,s}\right)_+^{7/2}\,dx .}   \tag{64}
\]
Here \(a\in\mathbb Z^3\setminus\{0\},\ 1\le s\le6\) and \(l\) is an array of finitely supported nonnegative integers. The sum is locally finite. In particular for \(q=0,\ 0<x<2\pi\), the number of levels through \(x/n\) is asymptotic to
\[
            \frac{C_* x^{9/2}}{8\Gamma(11/2)}\,\beta^{3/2}\log\beta .
\]
This includes the trivial center and momentum sector.

Indeed take \(t=mn\) for fixed integral \(m\ge1\). After division by \(\lambda^t\beta^{3/2}\log\beta\), the ordinary shifted trace tends uniformly on the grid \(z=\xi/n\) to
\[
 C_* m^{-9/2}\prod_{a\ne0}
              |1-\exp(-2\pi m|a|+2\pi\mathrm i a\cdot z)|^{-6}.
\]
This follows from (51), (60), (62), \(nf(2\pi a/n)\to2\pi|a|\) and the uniform summable bound after (61). Every twisted trace goes to zero uniformly in that normalization. Take the electric character average and the spatial Fourier coefficient. The latter becomes the integral on the unit torus by uniform convergence and Riemann sums. In the absolute product, conjugation just reindexes \(a\mapsto-a\). Thus there are six factors of \((1-\exp(-2\pi m|a|+2\pi\mathrm i a\cdot z))^{-1}\) for each \(a\) in the full product. The absolutely convergent geometric series impose the momentum constraint and give the Laplace integrals of the right side of (64) by translation of the gamma integral. To pass from the integer Laplace transforms to measures, weight by \(e^{-x}\) and push to \([0,1]\) by \(e^{-x}\). Every moment, including total mass, converges to that of the proposed finite weighted measure. Polynomial approximation of continuous functions implies weak convergence there and hence the claimed vague convergence. Intervals at continuity points follow by continuous majorants and minorants. For \(x<2\pi\) only the empty array contributes. The Perron state itself, present at zero in the trivial sector, has vanishing rescaled mass.

**PROVED, check against the fold.** In this same regime (51) on cubes gives
\[
 16\log Z_\beta(n^4)-\log Z_\beta((2n)^4)
        =15\big(\tfrac32\log\beta+\log\log\beta\big)+O(1).           \tag{65}
\]
For the larger cube the estimates are unchanged by allowing \(2\beta^{1/32}\) as size bound, since each small error has a strict power margin. The determinant remainder is bounded by V.5 and the volume terms cancel. At \(t=mn\), the full trace and each fixed \(q=0\) center trace in vacuum units grow as a positive constant times \(\beta^{3/2}\log\beta\). Thus their log ratios \(2\log Z(t)-\log Z(2t)\) have the same divergent leading term \(\tfrac32\log\beta+\log\log\beta\) with coefficient one. This follows either by the Laplace proof or directly from (61) and the projected version. A mask or surrogate that makes either of these defects small throughout this range cannot be uniformly close for both masses.

**ARGUED** The joint count does not identify the first excited eigenvalue at physical size. Varying \(n\) below \(\beta^{1/32}\) on the bare theory and increasing the coupling on a much coarser effective theory are different operations. In particular (65) cannot be used with \(\beta\) of order \(\log n\). This distinction matters even in deciding the sign of the proposed comparison.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Only the integer counts, power margins and scalar arithmetic in V went to Lean. The change of variables, estimates, determinants and limiting arguments are hand proofs. Files `scratch/WeakArithmetic.lean` and `scratch/WeakArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.32 1.52 1.64. Command `~/.elan/bin/lean -j1 -M 4000 WeakArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.orbitCounts' does not depend on any axioms
'R2456.dimensions' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2456.multiplicities' does not depend on any axioms
'R2456.margins' does not depend on any axioms
'R2456.powers' does not depend on any axioms
'R2456.pivotConstants' does not depend on any axioms
```


## Experiment VI · can the ultraviolet obstruction reach the physical family?

**ARGUED** The naive extrapolation would be to replace \(\beta\) in (51) by a running parameter. Two separate things can spoil it. A change in the action at each of a growing number of modes can accumulate, and a field-independent multiplier of the partition function can depend on the torus. The proposed cure is to determine the **non-extensive** part of the determinant of the actual minimizing action. For the remaining unknown pressure compare the same fine torus at two possible stopping times. This is an application of the common-subtraction idea in the reading. It also uses the distinction in the comparison papers between changing a presentation and proving that the measured quantity agrees.

**PROVED below, conditional on the cited release statements.** Fix the SA choice specified in VI.1. Put
\[
 p_k=\inf_{\mathbf m\ge3}\frac{\log Z_{\beta_k}(\mathbf m)}{\prod m_i},
 \quad R_k(D)=\log Z_{\beta_k}(D^4)-p_k D^4,\quad
 \gamma=\frac{11}{3\pi^2},\qquad u=\log(L^k/D).
\]
The infimum is over integer periods at the given cutoff. For **any** joint sequence with \(D\to\infty,\ D/L^k\to0\),
\[
 \boxed{\displaystyle
 R_k(D)=\tfrac32\log(\gamma u)+\log\log(\gamma u)
                     +\log C_*-3\kappa_\Delta+o(1).}               \tag{66}
\]
Here \(\kappa_\Delta=\lim_{m\to\infty}(\log\det{}'\Delta_m-m^4 I-2\log m)\) on ordinary four-cubes. In particular \(\Phi_2(D)\) is fifteen times the displayed main term up to \(o(1)\). Even allowing bounded \(D\ge3\), the defect diverges on every sequence with \(D/L^k\to0\). Consequently a successful sequence with \(\Phi_2(D)\le 1/100\) and \(D/L^k\) bounded above must be bounded *away* from zero in physical units. For a sufficiently small fixed physical upper size the test fails at **every** smaller allowed side at all sufficiently late cutoffs. The proof does not locate the first successful size or imply that one exists.

### VI.1 · Which SA inputs and which family

**CHECKED by this reader, source only.** In VI, file basenames followed by lines refer to the data copies `dl/sa-NAME/NAME.lean`. Each `.lean.src` gives the full upstream URL and blob id at [Sussman–Alpöge with Claude and Codex, commit 3932084a9b82](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/tree/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean). I retrieved the files as data and checked each Git blob id. This is unrefereed work. I did not build that project or replay its proof terms. I use the following statements as hypotheses. The derivations labelled PROVED in VI are hand proofs given those hypotheses, including the existence of the input table. No other assertion in the release about physical scales or twists is assumed.

**CITED and PROVED, choice of data.** Follow the choice in `library/cmter-check-flat-flow.md` 58–98, retaining the additional interval information below. Use the common parameter predicate for all four free-energy statements
`GrowthOfTheFreeEnergy` 6–15, `StepsOfTheFlowExist` 6–8, `ValueOfTheFlowAtTheFlatField` 6–15 and `ValuesOnTwoTori` 6–15. See `FromSimilarityCarriesTheInfiniteLatticeProof` 107–133 for the declarations. In `FreeEnergyDefs` 15–23 each statement takes an upper bound on the rate as a positive function of chain parameters and, later, a lower bound on the floor. Take the pointwise minimum of the former and the maximum of the latter. In `TowerAtTheParameters` 14–20 we may set the extra side and derivative floors to zero, since the additional assumptions can be ignored and the last two inputs form `ExpansionHolds`. Apply `TheParametersAreDrawnParameters` 7–9, `FromTheParametersAreDrawnParametersProof` 58–59. This gives an admissible predicate. Intersect it with the no-escape and refined predicates of `FixedReferenceLevelBound` 79–87 and `RecordCutoffs` 14–22. This is the same conjunction operation as `FixedObservableContinuum` 84. In `FirstExitPathDefs` 12–36 take maxima of the lower constraints, minima of positive ceilings, conjunction of the eventual properties and maximum of the final floors. The eventual conjunction is used also in `TheParametersAreDrawnParametersProof` 21–35.

Take the data of `ReferenceRoots` 9–22 with that common predicate. First fix \(L\) sufficiently large odd and the run table \(T,y,\ldots\), then \(H\) as in `FixedObservableContinuum` 86–100, then \(M_{\rm ref},\delta_{\rm ref}\) from the roots, then \(0<g_0<\delta_{\rm ref}\). All late \(k\) have the indicated least root, \(\beta_k\) its inverse square, in the run domain, tuned at the total level and with the same positive reference value. This is the choice inside the fixed-observable argument, with extra predicates inserted before choosing the table. No assertion about an arbitrary earlier choice of witnesses. See `FixedObservableContinuum` 101–151, 156–171 for where the subsequent extraction occurs.

Use \(x_j=x_j(\beta_k)\), the first coordinate of `couplingFlow`, and \(\mathcal D_{j,n}\) its second, evaluated on side \(n\). See `FlowOfTheExpansion` 7–12, `TheFlowIsTheLawOfTheChain` 9–13 and `TowerAtTheParameters` 21. In particular \(x_0=\beta_k\). The floor holds through **and including** \(k\) by `RunAboveTheFloor` 16–36, 43–44, 176–199. The flow agrees with the total level through \(k\) by lines 114–153 and `FromConcentrationInOneBoxProof` 150–154. Thus \(x_k\) is bounded above for fixed \(g_0\). Otherwise extract strictly increasing cutoffs on which \(x_k\to\infty\), contradicting `FixedReferenceLevelBound` 13–18 at the common reference level. Use `RunAboveTheFloor` 98–112, `RunningCouplingSlope` 8–12 and `ExpansionAlongTheFlow` 6–9. For \(0\le h\le k\),
\[
 |x_{j+1}-x_j|\le 2T.B\quad(j<k),\quad
 x_{k-h}\ge\max(y,x_k+\lambda_{\rm run} h-c_{\rm run}),
 \quad \lambda_{\rm run}>0 .
\]
In fact, uniformly,
\[
              x_{k-h}=\gamma h\log L+O(1+\log(1+h)).                \tag{67}
\]
To verify, `FlowOfTheNumbers` 10–16 and the refined step estimate instantiated in `RecordCutoffs` 59–66, 74–85 give
\[
 x_j-x_{j+1}=b_j+d_j/x_j+O(x_j^{-5/4}),\qquad
 |d_j|\le C,\quad
 \left|\sum_{i\le j<l} b_j-(l-i)\gamma\log L\right|\le 2c .
\]
The step input in that proof at lines 75–79 needs only the floor through \(j\), available for every \(j<k\). The record-cutoff condition used **later** there is unnecessary for this sum. Sum from \(k-h\) to \(k-1\), using the linear lower bound for \(x_j\) to bound the inverse sum by \(O(1+\log(1+h))\). This proves (67) without approximating any single step by the average.

**CITED and PROVED, mass and constant term.** Set \(t=k-h,\ x=x_t\); in VI \(t\) denotes blocking depth. For \(L\mid n,\ n\ge L T.n_0\), let \(F_{t,n}=\mathcal D_{t,n}(1)>0\). Probability Haar is understood in
\[
 Z_{\beta_k}((nL^t)^4)=F_{t,n}\,J_{t,n},\qquad
 J_{t,n}=\int\mathcal D_{t,n}(U)/F_{t,n}\,dU .
\]
This follows from `MassOfTheFlow` 7–12, `FreeEnergyDefs` 11–14, `WeightsOfAnExpansion` 7–13, `FieldsOnATorus` 32–49, 78–90 and `TheFlowIsTheLawOfTheChain` 13. See also `library/cmter-check-flat-flow.md` 45–57. For \(n'\ge n\) with both block sides and \(n\ge n_S x^{1/100}\), the last three of the four common statements give
\[
 \left|n^{-4}\log F_{t,n}-(n')^{-4}\log F_{t,n'}\right|
 \le 2\sum_{j<t} L^{4j}e^{-a_* L^j n}\le C e^{-a_* n},\qquad
 a_*=T.\mathrm{rt}/2^{10}>0 .                                      \tag{68}
\]
Use the same step list for both, and \(j=t-1-u'\) for step \(u'\). The sum is bounded by factoring out \(e^{-a_* n}\) and using \(n\ge1\). This is the subtraction in row 2338, here with arbitrary larger admissible side. In particular for some \(b^F_{k,t}\) independent of \(n\), \(\log F_{t,n}=n^4 b^F_{k,t}+O(n^4 e^{-a_* n})\). Take the limit over block sides at fixed \(k,t\) using the Cauchy bound. It is essential that (68) uses \(n\) in the exponential.


### VI.2 · Reduction to a cold integral

**CITED** The expansion along the run gives `HasExpansion` at \((t,x,\mathcal D_t)\). Use `EffectiveDensityOfAStep` 10–51, 85–94, 133–160, 197–239, abbreviated ED. Write \(\sigma=T.\mathrm{threshold}\), \(a=T.\mathrm{coupling}\) (block fit coefficient, not mesh), \(\mathcal A_t\) for `actionAtLevel` on all sites. All constants may depend on the fixed table. In this section take
\[
        x\longrightarrow\infty,\qquad
        n_S x^{1/100}\le n\le C_0' x^{1/32},\qquad
        L\mid n,\quad n\ge L T.n_0 ,                                 \tag{69}
\]
with \(C_0'\) fixed and \(n_S\ge1\) large enough for VI.1. All bounds are uniform in \(t\), including \(t=0\). On cold fields (all plaquette chords \(<\sigma\)) the log density relative to identity is
\[
     -x\mathcal A_t(U)+\sum_z [f_z(U)-f_z(1)] .                      \tag{70}
\]
The following bounds use `ThreeFactsOfAnExpansion` 7–22, the basic bounds used in `FromSimilarityCarriesTheInfiniteLatticeProof` 110–117 and `FreeEnergyFromAboveProof` 16–23. They apply eventually since \(\lceil x^{1/100}\rceil\ge4T.n_0+2^{16}\). The constants are positive as required by `ParametersOfARenormalizationStep` 64–88, 90–126, ED 211–229. In particular \(|f_z(U)-f_z(1)|\le E\) on cold fields, and the far terms of a hull expansion are at most \(2E\) in absolute value when the component factors are nonzero.

**PROVED** The entire hot integral in \(J_{t,n}\) is bounded by
\[
                  2^{n^4}\exp(2 E n^4-x\kappa\sigma^2).             \tag{71}
\]
Here \(\kappa=T.\kappa>0\). Any noncold field creates at least one hot lump. Indeed the torus at the bottom of the one-step frame has period \((n/L)L=n\). The plaquette with chord \(\ge\sigma\) is in the filter and each corner is in its assigned box by the interval rule (`LumpsOnATorus` 29–48, `CutsLumpsBasesAndContours` 29–55). Each hull \(Y\) includes all such lumps. In ED 197–210 choose **all** chain components for the subset being priced. Their union is \(Y\) by reflexivity. The glued variables are all the labels, and the price bounds the product integrated with exactly the exponential of the near terms, distances strictly less than the cluster radius divided by four. For a vanishing factor the product is zero anyway. For other labels bound the remaining terms by \(2E n^4\) as above. The cut action is nonnegative, since the plaquette costs and each block fit \(\|W\|-\operatorname{Re}(W V^{-1})\), \(V\) unit, are nonnegative, and all lower-level minima preserve this. The sum over at most \(2^{n^4}\) hulls now gives the asserted pointwise bound by ED's sum and form, hence the integral bound. No normalization of a signed expansion by a small difference was used.

For \(t=0\) the action is Wilson. For \(t\ge1\) use `FieldsOnATorus` 91–101, `LevelsAndFields` 36–49, 61–82, 87–103, `ChartsChainsAndShares` 48–52 and `CutsLumpsBasesAndContours` 10–26. On the full torus \(\mathcal A_t\) is the minimum with the top fixed of
\[
   S(W_0)+a\sum_{j<t}\sum_c
    \big(\|\overline W_j(c)\|
             -\operatorname{Re}(\overline W_j(c) W_{j+1}(c)^{-1})\big).
                                                                        \tag{72}
\]
Here \(W_t=U\), the fine side at level \(j\) is \(nL^{t-j}\), \(S\) is the bare action, and \(\overline W_j\) is the quaternion mean of the paths from a refined site to its neighbor a distance \(L\) away. They run out by the centered offset along a permutation of the axes, straight for \(L\) steps, then back by the reverse offset. Every offset in the centered \(L\)-cube and every order have equal weight. Centered blocks cover all sites since \(L\) is odd. Thus all the sums are full, and successive infima equal the minimum on the product of compact spaces by continuity. This is also the full-region cut effective action. In particular by `ParametersOfARenormalizationStep` 12–17, 91–94,
\[
 c_K\sum_p\min(|U_{\partial p}-1|^2,L^{-4})
                 \le \mathcal A_t(U)                                \tag{73}
\]
for \(t\ge1\), with \(c_K>0\). Reduce \(c_K\) to at most \(1/2\) to include depth zero.

We will also use the actual smoothness statement. On a cold torus \(\mathcal A_t\) is analytic in exponential link coordinates and its derivatives of each fixed order \(r\ge2\), on specified unit link insertions at the center of the chart, are bounded by \(N_r e^{-\delta_1 d}\), where \(d\) is the diameter of the insertion sites. A first derivative is bounded by a constant. Here and below constants can be enlarged at \(t=0\) directly by Wilson locality. For \(t\ge1\) use `ParametersOfARenormalizationStep` 95–114, `ConstantsOfTheColdChain` 9–22, `PropertiesOfTheColdChainForm` 45–59 and `ChartsChainsAndShares` 9–17, 53–82. The entire cell set is orthant regular at any radius, \(n\ge4096\) is admissible, and the cold hypothesis applies at \(s=\sigma\le\sigma_A\). To see the first-derivative bound, sum the stated first-derivative bounds on the shares. The shares sum to the minimum since any minimizing chain has those shares, each plaquette contributes at its four corners and each fit at its two endpoints. This also bounds \(\mathcal A_t(U)\le C s^2 n^4\) on a field with all chords \(<s\le\sigma\) (or see `ActionOfAColdFieldProof` 22–83).

Local derivative bounds have two consequences used below. The Taylor error after degree two along perturbations \(Y\) is \(O(\|Y\|_2^3)\). Hessians in the left exponential coordinates at two backgrounds on a short cold path differ in operator norm by \(O(\int\|\dot U\|_\infty)\) along the path. Indeed sums over the remaining insertion sites at one fixed site are bounded by exponential summability against polynomial ball counts. A local chart transition at one link acts separately on that link. Its derivatives through any fixed order are bounded on small charts by compactness and smoothness. When two or more differentiations hit a transition at that link the repeated site is the same, and the lower-order bound has the same diameter of distinct sites. This proves the corresponding entry bounds in a fixed nearby chart by the chain rule. Summing one site of the third differential controls the matrix row and column sums of the Hessian variation by the maximum edge speed. Integrating on a radial segment gives the Taylor bound. The same summation with one site fixed shows that derivatives through order five of the action **per site** on constant links \(\exp b_\mu\) near identity are bounded independently of volume and depth.

Product caps of radius \(c x^{-1/2}\) about one, the action bound and the cold remainder bound show \(J_{t,n}\ge\exp(-C n^4\log x)\). Thus (71) is negligible in relative terms. On cold fields discard \(\mathcal A_t>K n^4\log x/x\) at vanishing relative cost by (70) with \(K\) sufficiently large. By (73), since \(n^4\log x/x=o(1)\), the retained fields satisfy
\[
   S(U)\le C n^4\log x/x,\qquad
   \max_p|U_{\partial p}-1|\le Cn^2 h_x,\qquad
   h_x=\sqrt{\log x/x}.                                             \tag{74}
\]
In particular V.2–4 apply to the coordinates and volume with \(h_x\) in place of \(h\) and \(\tau=1\).

**PROVED, discarding the local correction with a relative error.** On any fields satisfying (74), even with the constant enlarged, the sum of centered \(f_z\)'s in (70) is \(o(1)\). For each \(z\) separately choose a tree gauge inside its cube of radius \(m=\lceil C_3\log x\rceil\), extending the vertex gauge arbitrarily. This cube is embedded by (69). All links with both ends in the cube are within \(C m^2 n^2 h_x\) of one by path sorting within the cube. Replace all other links by one. The result and the paths resetting the remaining links individually along short arcs are cold, since every link is that close to one. By gauge invariance and ED 41–51 at derivative order zero the centered density at \(z\) changes by at most \(E e^{-c m}\) under the replacement. The first derivative bound at every step then costs \(C E m^6 n^2 h_x\) to reset the box. Multiply by \(n^4\), choose \(C_3\) sufficiently large and use \(n^6 h_x\log^6 x=o(1)\). This argument handles nontrivial flat holonomies without trying to gauge them away on the whole torus.


### VI.3 · A flat calculation with the actual block paths

**PROVED** For the action (72) on the whole cube one may remove the central seam factors of (53). Lift the signs to each finer torus by putting the same signs on the wraps. Each block path then has the sign of its coarse bond by its displacement. Ordinary gauges lift by extending from the subgrid to the finer vertices. The full action is also invariant under translations of the top grid, lifted by the corresponding multiples. All these facts follow directly from (72). In this subsection \(t,n\) are first held fixed to identify derivatives exactly.

At the constant commuting field \(U_\mu=\exp(C_\mu/n),\ C_\mu=c_\mu e,\ |c_\mu|<\vartheta\), a minimizing chain uses \(\exp(C_\mu/(nL^{t-j}))\) at level \(j\). It has zero cost. Every zero-cost chain has flat bottom and each successive field equals the restriction by straight transport, because all the path transports at a flat field agree and the fit vanishes only at this common unit quaternion. Two such fine flats with the same top differ by a vertex gauge equal to one on the top vertices. In fact their based periods coincide, so comparing transports along paths from the root defines a gauge independently of path. At the top vertices choose paths in the straight subdivision of the top grid to see that the gauge is one there. It transports the intermediate restrictions too.

In left Lie coordinates \(u_j\) along this chain the quadratic part of the cost is
\[
       \tfrac12\|d u_0\|^2+
              \tfrac a2\sum_{j<t}\|u_{j+1}-Q u_j\|^2 .              \tag{75}
\]
Here \(d\) is the covariant curl on the bottom and \(Q\), with the level understood, is the average of first variations of the path transports at that flat background, in the same left convention. Indeed the fit is one half the norm of the quaternion mean times the squared chord between its normalized direction and the next field. At the flat field the mean has norm one and the first variation is imaginary in the translated frame. No variance of the individual paths enters this quadratic fit.

The Hessian of \(\mathcal A_t\) is the minimum quadratic form (75) with the top variation prescribed, in the convention that the quadratic part is half the Hessian. Here is a justification through the degeneracy of gauge directions. At zero top variation the nullspace of (75) consists precisely of the compatible infinitesimal gauges vanishing on the top. The bottom variation has zero curl. By the wave computation in V.5 it is a gradient plus a constant one-form in the parallel colors. A parallel color here has trivial adjoint periods and is fixed by all link adjoints: the allowed \(c_\mu\)'s rule out wrapping a nonzero shift through \(2\pi\). Each gradient passes through \(Q\) to the gradient of the restricted vertex field by endpoint cancellation. Each constant parallel form is multiplied by \(L\). At the top its constant component cannot be cancelled by a gradient, so that component was zero. The restricted gauge parameter is now parallel on the top, and subtracting its parallel extension makes it zero there without changing any variations. This proves the nullspace assertion.

For completeness, use a local slice in the lower fields orthogonal at the flat chain to those infinitesimal gauges. Their action is free, since a stabilizing gauge is propagated everywhere from the root and fixes the root. Exponentiate the orthogonal complement in product normal coordinates. The product of the slice with gauge coordinates maps with invertible derivative onto a neighborhood in lower fields by the direct sum just proved. The cost is analytic there since every mean is nonzero. On that slice the Hessian in the lower variables is positive definite. The implicit function theorem solves the lower critical equations uniquely near the base for nearby top fields. All global minimizers approach the zero-cost orbit as the top tends to the base, by compactness and continuity and a trial chain converging to the flat one. Transport by a compatible gauge to the local slice. This justifies computing the quadratic minimum by differentiation of the critical equations, or equivalently by ordinary completion of squares on the complement. This argument needs no uniform inverse bound for the entire fine chain. Uniform derivative bounds in the **top** coordinates come separately from VI.2.

**PROVED, the constant quartic term.** For all bounded \(B\) in the allowed cube, including noncommuting tuples, uniformly as \(n\to\infty\),
\[
  \mathcal A_t\big((\exp(B_\mu/n))_\mu\big)
       =2\sum_{\mu<\nu}|B_\mu\times B_\nu|^2
                                  \big(1+O(|B|/n)\big).             \tag{76}
\]
We first identify the Taylor polynomial through degree four in the per-link variable \(b=B/n\) for fixed \(n,t\). Use the trial chain with per-link logs \(b/L^{t-j}\). For a block whose coarser log is \(v\), each contour gives
\(P_h\exp(v_\mu)P_h^{-1}\), with \(P_h\) the offset transport using \(v/L\) (the permutation is implicit). Its difference from \(\exp(v_\mu)\) through degree two is the commutator of \(\sum h_i v_i/L\) with \(v_\mu\), by multiplying the exponential series. This averages to zero by the symmetric offsets. The mean differs from the target by \(O(|v|^3)\); the fit is \(O(|v|^6)\), with derivative in arbitrary nearby field directions at this trial point \(O(|v|^3)\) for fixed chain. At the constant bottom the Wilson gradient is \(O(|b|^3)\) for fixed chain: all entries in one direction are equal by translation and their sum is the derivative of the constant-field action, which starts at degree four by (56). Thus the lower-variable gradient of the trial chain is \(O_{n,t}(|b|^3)\). Move the trial to the smooth slice at identity as above. Its gradient there has the same order by gauge invariance and bounded local derivatives. Inverting the positive lower Hessian on a small convex slice neighborhood bounds the distance to the true minimizer there by \(O_{n,t}(|b|^3)\). The cost difference is \(O_{n,t}(|b|^6)\) by the second derivative bound and stationarity. The bottom Wilson quartic is \(2(nL^t)^4\sum |(b_\mu/L^t)\times(b_\nu/L^t)|^2\). This proves the exact polynomial claimed for \(\mathcal A_t/n^4\). The depth-zero case follows directly.

An absolute Taylor error \(O(|b|^5)\) per site would not suffice near commuting tuples. Let \(R(b)\) be the per-site remainder. Its Hessian is \(O(|b|^3)\) by the **uniform** fifth derivative bound of VI.2. Both \(R\) and its first derivative vanish on collinear tuples since both the action and the quartic are nonnegative there and zero. Project all vectors onto the line of the longest \(b_q\) and call the result \(b'\). Then
\[
 |b-b'|^2=\sum_i|b_q\times b_i|^2/|b_q|^2
                 \le 4\sum_{\mu<\nu}|b_\mu\times b_\nu|^2/|b|^2
\]
when \(b\ne0\). Integrating the Hessian on this segment gives
\(|R(b)|\le C |b|\sum|b_\mu\times b_\nu|^2\).
This proves (76), also exactly at zero. The quartic coefficient and the relative estimate use different arguments.


### VI.4 · The determinant correction is extensive up to a vanishing error

**PROVED** Work at a constant commuting background of VI.3, on one adjoint color. Use \(p\) for the top wave **including** its shift \(0,\pm 2c/n\). All angles are modulo \(2\pi\). Put \(z_\mu(p)=e^{\mathrm i p_\mu}-1,\ \omega(p)=|z(p)|^2\) and \(P(p)=I-zz^*/\omega\) for \(p\ne0\). Here \(I\) denotes the identity matrix when used inside a matrix expression. Define for odd \(N\)
\[
 d_N(q)=\frac1N\sum_{|j|\le(N-1)/2}e^{\mathrm i j q},\quad
 D_N(q)=\prod_{\mu=1}^4 d_N(q_\mu),\quad
 \ell_N(v)=\sum_{j=0}^{N-1}e^{\mathrm i jv},\quad
 w_{N,i}(q)=N^{-4}|D_N(q)|^2|\ell_N(q_i)|^2 .
\]
In the product \(D_N\) the argument is a vector. For \(N=L^t\) and \(N_r=L^r\) set
\[
 \begin{split}
 s_{t,i}(p)&=\sum_{Nq=p}\frac{w_{N,i}(q)}{\omega(q)}
       +a^{-1}\sum_{r=0}^{t-1}\ \sum_{N_rq=p} w_{N_r,i}(q),\\
 \mathcal C_t(p)&=P(p)\operatorname{diag}(s_{t,i}(p))P(p)
                            \big|_{\operatorname{ran}P(p)} .
 \end{split}                                                        \tag{77}
\]
The inverse of the transverse Hessian is \(\mathcal C_t(p)\) for every nonzero \(p\). In particular this gives it on the waves of \(E_C\), all with **ordinary** index different from zero.

To prove (77), a left perturbation on a forward step contributes its value transported by the preceding adjoint links. A backward step contributes the negative of the forward perturbation transported to its initial vertex in the forward orientation. On a mode \(q\) these transports with the spatial wave give the ordinary phase \(e^{\mathrm i q\cdot h}\) at displacement \(h\) including the adjoint shift. The offset legs of a path and its reversed translate therefore give \(1-e^{\mathrm i L q_i}\) times the offset integral, independent of the bond direction except for this factor. This is a coarse gradient. The straight leg contributes \(D_L(q)\ell_L(q_i)\) after averaging. These diagonal multipliers also carry gradients to gradients, by \(\ell_L(q_i) z_i(q)=z_i(Lq)\). Thus gradients can be omitted at intermediate levels when computing a transverse top value. Iterating the centered averages gives \(D_N(q)\), since the centered base-\(L\) digits give each centered offset exactly once. Iterating straight integrals gives \(\ell_N(q_i)\) by concatenating segments. With orthonormal waves the ratio of square roots of site counts contributes \(N^{-2}\). The top wave receives exactly the fine waves with \(Nq=p\), because the background shifts scale by \(N\) too.

For a prescribed top transverse value, use as free inputs the bottom transverse field and the residuals \(u_{j+1}-Qu_j\). They have cost matrices \(\omega(q)I\) on the bottom transverse spaces and \(aI\) on the residuals. A final longitudinal discrepancy can be corrected at zero cost by a bottom gradient, by extending the top vertex function. The bottom projection can be omitted in the pushed inverse because gradients map to gradients. Waves with \(p=0\) decouple from the prescribed band. For a surjective linear map \(B\) from inputs with strictly positive quadratic cost matrix \(G\), the minimum at \(Bu=y\) has matrix \((BG^{-1}B^*)^{-1}\), by taking the solution \(G^{-1}B^*(BG^{-1}B^*)^{-1}y\) orthogonal in cost to the kernel. Here surjectivity follows from the last residual or the identity at depth zero. Squaring the multipliers of each input gives precisely (77). Complexifying a real symmetric form does not square its determinant: include all conjugate waves and colors with their ordinary multiplicities.

**PROVED, estimates uniform in depth.** For \(p\ne0\) set
\[
 H_t(p)=\log\det\!\left(I-P(p)+
                  P(p)\operatorname{diag}(\omega(p)s_{t,i}(p))P(p)\right),
                       \qquad H_t(0)=0 .
\]
All eigenvalues of the matrix inside are in \([c_1,C_1]\) for fixed positive constants, and for \(0\le l\le5\) and \(0<|p|\le1\),
\[
             |\partial^l H_t(p)|\le C_l |p|^{2-l}.                \tag{78}
\]
All the indicated partial derivatives are uniformly bounded away from zero frequency. To verify these estimates, in a cube around the origin write \(q=(p+2\pi m)/N\) with centered residue representatives. Use \(d_N(v)=\sin(Nv/2)/(N\sin(v/2))\) and \(|\ell_N(v)|=N|d_N(v)|\). For each coordinate with \(m_j\ne0\), \(d_N((p_j+2\pi m_j)/N)\) and its first five \(p_j\) derivatives have size \(\le C/(1+|m_j|)\). Indeed the denominator has size at least \(c|m_j|\) and its positive-order derivatives are bounded. At \(m_j=0\) use the removable sinc quotient with uniformly bounded derivatives. These estimates hold up to \(|p_j|=\pi\) and locally on slightly enlarged coordinate charts by the same bounds (or by relabelling at a seam). Thus \(w_{N,i}\) and its derivatives are bounded by
\(C N^{-2}\prod_j(1+|m_j|)^{-2}\).
If the vector \(m\ne0\), the inverse symbol and its derivatives in \(p\) are at most \(C N^2/|m|^2\). This follows from \(\omega(q)\asymp |q|^2\), the usual inverse derivative rule and the \(1/N\) from differentiation. Therefore all noncentral terms in the first sum in (77) have uniformly bounded sums of derivatives through order five. All the residual terms together do too, by \(\sum_{r\ge0}L^{-2r}<\infty\).

At \(m=0\), the first summand multiplied by \(\omega(p)\) is
\[
       \frac{\omega(p)}{N^2\omega(p/N)} |D_N(p/N)|^2
                                           |d_N(p_i/N)|^2 .
\]
This is uniformly bounded above and below by positive constants on the centered cube. It is \(1+O(|p|^2)\) near zero, with the remainder's derivatives \(O(|p|^{2-l})\). Indeed both symbols after the indicated rescaling are \(|p|^2+O(|p|^4)\) with differentiated bounds through the needed orders by Taylor's theorem, and the sinc products are smooth even factors equal to one at zero. Inverting the denominator costs \(O(|p|^{-2-l})\) at order \(l\). Combining with the other sums proves the bounds for \(\omega s_{t,i}-1\). The projection has derivatives \(O(|p|^{-l})\). Subtract the identity inside the log determinant before applying these derivative bounds, and use the positive lower eigenvalue bound. This gives (78).

In four dimensions (78) makes the fifth derivatives integrable, uniformly. Integration by parts across the puncture gives no boundary term: derivatives through fourth order times the surface area \(O(r^3)\) are \(O(r)\) or smaller on radius \(r\). Hence \(|\widehat H_t(l)|\le C |l|^{-5}\) for \(l\ne0\). The ordinary sum on an \(n\)-grid with **any** shift differs from \(n^4\int H_t\) by \(O(1/n)\) by Fourier orthogonality, with normalized angular measure. Omitting the zero-index shifted term costs \(O(n^{-2})\) for the bounded holonomies here. The log of the ratio of the Gaussian integral on \(E_C\) to that for the Wilson curl is therefore
\[
    \tfrac12\sum_{{\rm colors},\,j\ne0} H_t(2\pi j/n+\alpha)
          = n^4 b^H_t+O(n^{-1}),\qquad
          b^H_t=\tfrac32\int H_t(p)\,\frac{dp}{(2\pi)^4}.           \tag{79}
\]
This follows because the Wilson inverse is \(I/\omega\) on the three-dimensional transverse space. No product over omitted, nearly singular constant modes appears. In particular an \(O(1)\) unknown *per torus* from each depth has not been allowed to accumulate.


### VI.5 · Matching a stopped integral

**PROVED** Write \(V=n^4\) here. At retained points (74) already allows the *Wilson* estimate (57) to control the coordinates, even though Wilson is no longer the action in the exponential. Thus \(M=O(n^2 h_x),\ \epsilon=O(n\sqrt{h_x}),\ \|Y\|=O(n^3 h_x)\) in the notation of V.5. Write \(K_C^t\) for the Hessian of the minimizing action at the commuting background. On \(E_C\) it is comparable as a form to \(d_C^*d_C\) by (77)–(78). At a constant, possibly noncommuting, background the linear term in \(Y\) vanishes by translation invariance and mean zero. In comparing the Hessian there with \(K_C^t\) the path through constant links has speed \(O(\epsilon/n)\). This path and the perturbation segments stay cold for large \(x\), by bounded \(B,C\), (69) and small \(\|Y\|\). The Taylor bounds of VI.2 give
\[
  \mathcal A_t(B,Y)=\mathcal A_t(B,0)+
   \tfrac12\langle JY,K_C^t JY\rangle
                  \big(1+O(n\epsilon+n^2\|Y\|)\big) .               \tag{80}
\]
Indeed \(Y-JY\) is a gradient at \(C\) annihilated by the Hessian, and the quadratic term dominates \(c\|Y\|^2/n^2\). The relative error times \(V\) is \(O(n^6\sqrt{h_x}+n^9 h_x)=o(1)\). Thus replacing this precision matrix in the Gaussian integral costs \(o(1)\) in log. The Jacobian estimates and multiplicities in V.3–5 are unchanged. For a lower bound use the same injective central region as V.5 with \(S_0\le Vh_x^2\) and \(\|d_C JY\|^2\le Vh_x^2\). The latter retains \(1-O(1/\log x)\) by the form comparison. These constraints give (74) with a fixed constant by (57), so the centered correction is negligible there too. It is unnecessary to require this lower set to fill out the retained domain.

Insert (76), (79) into the proof of (59)–(51). The quartic distortion \(O(1/n)\) on bounded tuples changes the central integral by relative \(o(1)\) by squeezing between the two rescaled integrals. The regular part outside any fixed central ball is again lower by a logarithm. The resulting formula on the actual effective law is
\[
 \log J_{t,n}= V\big[3\log c_0+\tfrac92\log(2\pi/x)+b^H_t\big]
       +\tfrac32\log V-3\log\det{}'\Delta_n
       +\tfrac32\log x+\log\log x+\log C_*+o(1).                    \tag{81}
\]
Every \(o(1)\) in (81) is for (69), without a bound on the number of blocking steps. This uniformity uses only the top-derivative estimates after the derivative *identities* were obtained at fixed depth.

**PROVED, the lattice constant.** In (60), set \(\xi=0,\ t=n\) (temporarily a time length). Since \(I=\int f(p)\,dp/(2\pi)^3\) by the angular log identity of V.7,
\[
 \kappa_\Delta
   =-\frac1{\pi^2}\sum_{l\in\mathbb Z^3\setminus0}|l|^{-4}
       +2\sum_{l\in\mathbb Z^3\setminus0}\log(1-e^{-2\pi|l|}).       \tag{82}
\]
To see the first term, subtract a smooth radial cutoff of \(|p|\) supported inside the momentum cube and equal to \(|p|\) near zero from \(f\). The difference has derivatives of orders \(j\le5\) of size \(O(|p|^{3-j})\) near zero. This follows by factoring \(|p|^2\) from \(4\sum\sin^2(p_i/2)\), using the differentiated Taylor remainder as in (78), then the expansion of inverse hyperbolic sine. The fifth derivatives are integrable and integration by parts gives Fourier coefficients \(O(|l|^{-5})\) for the difference. For the radial part with cutoff \(\chi\), polar integration gives
\[
 \frac{1}{2\pi^2|l|}\int_0^\infty r^2\chi(r)\sin(|l|r)\,dr
                      =-\frac1{\pi^2 |l|^4}+O(|l|^{-5})
\]
by integrations by parts, since the second derivative at the origin is two. Absolute Fourier summability and the grid identity now give the first term as the limit of \(n\sum_p f(p)-n^4 I\). The remaining product in (60) converges in log to the second term by the bound following (61). This proves existence of the limit and (82).

Combining (68), (81) and (82), define
\[
 \begin{split}
 B_{k,t}&=b^F_{k,t}+3\log c_0+\tfrac92\log(2\pi/x_t)+b^H_t-3I,\\
 c(x)&=\tfrac32\log x+\log\log x+\log C_*-3\kappa_\Delta .
 \end{split}
\]
Then on (69)
\[
           \log Z_{\beta_k}((nL^t)^4)=n^4 B_{k,t}+c(x_t)+o(1).       \tag{83}
\]
The cancellation of \(\tfrac32\log V\) against \(6\log n\) is exact. This already gives \(\Phi_2(nL^t)=15 c(x_t)+o(1)\) there by using two sides. Extending to arbitrary integer sides needs an extra argument.


### VI.6 · Subtracting the pressure without knowing it

**PROVED** At fixed \(k\) the per-site log is nonincreasing in each side. In a transfer direction this is the monotonicity of \(u^{-1}\log\operatorname{Tr}(T/\|T\|)^u\), with nonnegative decreasing numerator. All spatial sections are actual rectangular Wilson sections. Thus \(p_k\) is the limit over any sequence of cubes growing to infinity at that cutoff. The volume comparison of VI.1 gives, on its block range,
\[
   0\le n^{-4} R_k(nL^t)\le C(1+\log x_t)                          \tag{84}
\]
by sending the second block side to infinity. The same letter \(C\) need not denote the same value throughout.

Set \(b_{k,h}=B_{k,k-h}-L^{4(k-h)}p_k\). For \(h\) sufficiently large, compare
\[
       m_h=L^2\Big\lceil h^{1/32}/L^2\Big\rceil
       \quad\text{at depth }t=k-h,
       \qquad m_h/L\quad\text{at depth }t+1.
\]
Both are admissible in (69) by (67) and \(1/100<1/32\). They give exactly the **same** fine torus. Since \(|x_t-x_{t+1}|\) is bounded and \(x_t\asymp h\), the difference of their two \(c\)'s tends to zero. Equation (83) gives
\[
       b_{k,h}-L^{-4}b_{k,h-1}=o(h^{-1/8})
                 \qquad (k\ge h\to\infty).                          \tag{85}
\]
The \(o\) is uniform, since each term used was uniform. Fix a sufficiently large starting \(h_0\). At that offset \(b_{k,h_0}\) is bounded uniformly on the late tail: use (84) and (83) at \(m_{h_0}\), choosing \(h_0\) beyond a uniform error bound of one in (83). Iterating (85) gives \(b_{k,h}=o(h^{-1/8})\). Indeed terms older than \(h/2\) have exponentially small total by the geometric weights and boundedness of all innovations; for the others bound the rescaled innovations by their supremum on indices at least \(h/2\). Consequently
\[
               R_k(nL^t)=c(x_t)+o(1)                               \tag{86}
\]
throughout (69), even at \(n\asymp h^{1/32}\). At \(t=0\), \(F_{0,n}=1\) and \(H_0=0\) as a symbol, so (85) also identifies the difference between the bare pressure of (26) and \(p_k\) as \(o(k^{-1/8})\). Thus the same conclusion (86) holds directly from (51), (82) at depth zero for *all* \(n\to\infty,\ n\le C k^{1/32}\), without the block conditions.

Now let \(v=\log_L(L^k/D)\to\infty\) and choose
\[
          h=\min\big(k,\lceil v+\tfrac1{50}\log_L v\rceil\big).
\]
If \(h<k\), the real coarse side \(d=D/L^{k-h}\) lies in \([v^{1/50}, L v^{1/50}]\). With \(h/v\to1\), both adjacent multiples \(d_-,d_+\) of \(L\) bracketing \(d\) eventually meet (69). Per-site monotonicity gives
\[
 (d/d_+)^4 R_k(d_+L^{k-h})\le R_k(D)\le
                  (d/d_-)^4 R_k(d_-L^{k-h}).
\]
The two scaling errors contribute \(O((\log h)/d)=o(1)\) by (86). If \(h=k\), then \(D\le L v^{1/50}\) and we use depth zero as just proved for growing \(D\). In either case \(h=v+O(1+\log v)\) since \(D\ge3\). Thus \(x_{k-h}=\gamma u+O(1+\log u)\) by (67). Substitution in \(c\) proves (66).

For \(2D\) the variable \(u\) decreases by \(\log 2\), which changes the main term by \(o(1)\). The extensive pressures cancel exactly, giving the doubling assertion. For bounded sides use (65). For general sequences, if the defect does not diverge, a bounded-defect subsequence has either a constant-side or a growing-side further subsequence, contradicting one of these two cases. Finally if the small fixed physical exclusion were false, for each integer \(j\) one could choose a cutoff \(k_j\ge j\) and \(3\le D_j\le L^{k_j}/j\) with \(\Phi_2(D_j)\le 1/100\). This contradicts divergence. The bound is for the SA family just specified. Nothing in this implication changes the quantifiers of the separate October problem.

**ARGUED** In physical terms, write the side as \(r\) and take the mesh much finer. The bulk-subtracted log partition grows at small \(r\) as \(\tfrac32\log\log(1/r)+\log\log\log(1/r)+O(1)\), in the uniform sense of (66). Only the slow holonomy integral supplies the multiplying logarithm. A small Wilson plaquette, return to a cold step, or an extensive pressure comparison is compatible with a **large** final fold. An attempt to import the \(O(3)\) overlap argument must reach the other end of this behavior. Neither (66) nor (81) asserts that the effective transfer on an arbitrary rectangle equals a Wilson transfer at the running parameter.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** This checks only integer counts, the side identities and rational exponent margins in VI. The release assumptions and the analytic argument have not been machine-checked here. Files `scratch/StoppedArithmetic.lean` and `scratch/StoppedArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.88 1.74 1.68. Command `~/.elan/bin/lean -j1 -M 4000 StoppedArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.coarsePowers' does not depend on any axioms
'R2456.coldMargins' does not depend on any axioms
'R2456.sideConditions' does not depend on any axioms
'R2456.meshScaling' does not depend on any axioms
'R2456.pairedSizes' depends on axioms: [propext]
'R2456.fourthPower' depends on axioms: [propext]
```


## Experiment VII · see the states through the blocking

**ARGUED** Equation (66) still allows the entire term on the right to be an effect of the finite-volume vacuum. Even if it comes from the trace, simply inspecting an effective action on a cube does not show how many **fine** states there are. The trick here is to combine two comparisons. One is an operator inequality using four measurements in the *same cube*. The other matches the volume of an orbit of the measured variables to the cost of integrating out the **unmeasured** time component. A single estimate with the worst possible orbit dimension would lose a power or a logarithm.

**PROVED below given VI.1.** Keep \(D\to\infty,\ D/L^k\to0,\ u=\log(L^k/D)\). Set
\[
 {\cal H}=(\gamma u)^{3/2}\log(\gamma u),\qquad
 W(B,s)=e^{-|B|s p_k}Z_{\beta_k}(B,s),\qquad
 \Lambda(B)=e^{-|B|p_k}\lambda(B),\qquad
 N_s(B)=W(B,s)\Lambda(B)^{-s}.
\]
Here \(B\) as a box is an ordinary spatial three-torus, \(|B|\) its number of sites, \(s\) an integer time length and \(\lambda(B)\) the norm of the fine Wilson transfer. In charts \(B_\mu\) will still denote Lie algebra vectors. Take all four lengths in \([bD,b'D]\) for any fixed \(0<b<b'<\infty\). Then uniformly,
\[
 \boxed{\quad 0\le D\log\Lambda(B)\le C,\qquad
             W(B,s)\asymp N_s(B)\asymp {\cal H} .\quad}           \tag{87}
\]
In particular for some fixed \(R<\infty\), there are \(\asymp{\cal H}\) fine electric-neutral states with
\(D E_i\le R,\ E_i=-\log(\lambda_i/\lambda)\),
counting multiplicities. The same upper bound holds without the neutrality restriction, at every fixed energy ceiling (with its own constant). The statement concerns the spectrum costing finite energy in *box* units. Mass-gap questions concern a different comparison as physical side grows.

### VII.1 · A measurement inequality

**PROVED** Let \(D\) be a multiple of eight, initially with all four sides \(D\). Suppose we have a finite-valued measurement at the middle of a slab of thickness \(D/4\), depending on variables in its interior, possibly randomized. Use the same rule in four consecutive slabs, with independent randomization given the field. Assume time reflection in the middle of the slab preserves the probabilities of the outcomes. Put \(p_{ijji}\) equal to the probability of labels \(i,j,j,i\), in that order in the periodic Wilson integral. Then
\[
             N_D^{-1/4}\ \le\ \max_i\sum_j p_{ijji}^{1/4}.          \tag{88}
\]
In fact weight the slab integral with its spatial end half-weights by the conditional probability of label \(i\). Integrate the interior including temporal links. The resulting real operator \(B_i\) is Hilbert–Schmidt by boundedness at fixed volume, and self-adjoint by reflection and Haar inversion. Their sum is \(T^{D/4}\). This also works on the entire slice space with the null part of \(T\) left in. Direct gluing gives
\[
       p_{ijji} Z_{\beta_k}(D^4)
          =\operatorname{Tr}B_i B_j B_j B_i=\|B_i B_j\|_2^2 ,
\]
where the 2-norm here is Hilbert–Schmidt. No positivity of each operator as a quadratic form is needed.

For completeness write \(a_{ij}=\|B_iB_j\|_{\rm op}^{1/2}\), a symmetric array. In the expansion of the \(2m\)-th power of the sum, take the geometric mean of two operator norm bounds on each word. Pair positions \(1,2\), then \(3,4\), and so on in one bound. In the other pair \(2,3\), then \(4,5\), and so on, bounding the unpaired ends separately. The result is at most \(\max_i\|B_i\|_{\rm op}\) times the product of the \(2m-1\) successive \(a\)'s. Sum from one end, at cost at most the maximum row sum at each step and the number of labels at the last. Take \(2m\)-th roots and let \(m\) tend to infinity at fixed cutoff. The sum is self-adjoint, giving the usual almost orthogonality bound by the maximum row sum. Use \(\|B_iB_j\|_{\rm op}\le\|B_iB_j\|_2\) and divide by \(Z^{1/4}\) to prove (88).

**CITED and PROVED, locality of the measurement.** Take \(D=nL^t\) with \(n\) a multiple of \(8L\) in (69). We can use *any* Borel measurement on the spatial links in a single time layer of \(\mathcal D_{t,n}\), repeated at coarse temporal spacing \(n/4\). Probabilities in (88) can then be evaluated **exactly** in that law after normalization. This assertion needs the kernel that creates the law, not the action that describes it.

To see it use `FlowOfTheExpansion` 9–12, `LumpsOnATorus` 29–33, 40–46, 52–78, `CutsLumpsBasesAndContours` 10–18, 27–107 and `LevelsAndFields` 53–66, 77–88. At each step from fine field \(W\), conditionally draw each coarser base uniformly at its own allowed sites, independently. The finite set of whole assignments in `baseChoices` is the Cartesian product by the universal site predicate `IsBaseChoice`. Then draw each output bond independently using `bondKernel`. Its denominator is the Haar integral by a rotation taking the mean to its norm, also for zero mean. If one of the allowed sets is empty the original whole kernel has mass zero. Otherwise its mass is one. By equality of the two total masses at every step (VI.1 and `MassOfTheFlow` 7–12 on the two sides) the zero case has input probability zero. Use the cell centre as a local fallback at an empty site. This modification makes the product description valid everywhere and does not alter the joint law. Everything used for a transition is measurable by finite tests of continuous functions and integration against these kernels.

The only field-dependent list needed to choose a base at \(y\) is `nearbyLumps`. Its members lie within the blocks below the radius-two cell ball. Membership of a lump in the hot list uses only plaquettes with a corner in it. All excluded boxes at \(y\) are functions just of these nearby lumps and the geometry. There is no ambiguity from the choice of a least separated cover. Two such covers refine each other, and their members are nonempty and pairwise disjoint in each cover, forcing equality by following inclusions in both directions. If nonexistent the specified output is empty. Contour tests for a bond use the two endpoint lists, their bases and paths of length \(O(L)\) inside this region enlarged by \(O(L)\). In particular to sample a layer's spatial links only a time band of radius \(C L\) below it, including the independent draws in that band, is needed at one step. Iterating uses radius at most \(C\sum_{j=1}^t L^j=O(L^t)\) in the fine units. This is eventually smaller than \(D/8\). Conditioning on all fine links, the four bands use disjoint independent draws at every level. One can equivalently integrate the local kernels for each separately.

Translation by a whole cell and reflection through a cell-centre time plane respect these rules. The lump intervals reflect by `lower_neg` and reflection preserves the plaquette chords and the cover tests. Signed offsets have no half-period tie on these paths, since both points of each offset lie within one block and the periods contain many blocks. Reflect offsets, keep the axis order and reflect every axis step. On a reversed temporal bond the new forward path is the reverse of the reflected old one, with the same reflected offset on the two ends. The mean is conjugated as a quaternion in that case, preserving the bond density when the bond is inverted. These facts also cover the fallback on all contours in `usedContours`. Hence the composed kernels have the requisite reflection symmetry on a spatial layer. Use the fine planes \(D/8+j D/4\), \(0\le j<4\). This proves the assertion. At \(t=0\) it holds directly for an ordinary fine layer with \(8\mid D\).


### VII.2 · Recover the spatial holonomy tuple at the noise scale

**PROVED** Write \(\delta=x^{-1/2}\) in VII, \(H=x^{3/2}\log x\). We will also use the depth-zero case \(x=\beta_k,\ 8\mid n,\ n\to\infty,\ n\le C x^{1/32}\) without the other restrictions in (69). Here V applies directly. For four spatial slices in the upper field, an event \(\mathcal E\) invariant under vertex gauges has probability bounded by
\[
 e^{-c n^4\log x}+
 \frac{C}{\delta^6\log x}
 \sum_\zeta\int_{\mathcal B} e^{-c M^2/\delta^2}
   {\mathbb P}_{G_B}\big(\mathcal E,\ \|Y\|\le C n^3 h_x\big)\,dB .  \tag{89}
\]
Use the fields \(\zeta_e\exp Y_e\exp(B_\mu/n)\) in the probability. Here \(\mathcal B\) is the region \(|B_\mu|<\vartheta,\ M\le C n^2 h_x\) of V.3, V.5. The Gaussian on \(E_B\) has precision \(c_x x J^*K_C^t J\), with \(0<c_x\le1,\ n^4(1-c_x)=o(1)\). This follows by the **upper** integral in VI.2–5, retaining the event. The errors outside (74) are exponentially small on increasing its fixed threshold, by (71), (70) and the product cap bound. On (74) multiply by the chart Jacobian. The covering gives an upper bound even if different charts see an event several times. Use (76) to retain the exponential in \(M\), (80) to take the common lower precision and the uniform bounds in (54), (58), (79) to integrate the scalar factors. On dividing by (81) only the inverse size of the quartic integral remains, of order \(1/(\delta^6\log x)\) by V.6. At depth zero the same bound follows by V.2–6 alone. In particular (89) uses no presumption of a gauge for the observed data.

Let \(\mathcal Q=(S^3)^3/SO(3)\), triples of unit quaternions modulo joint conjugation, with distance \(d_{\mathcal Q}\) from the minimum Euclidean chord distance of representatives. Write
\[
           Q(B,\zeta)=[(\zeta_i\exp B_i)_{1\le i\le3}].
\]
Take a maximal \(\delta\)-separated net in this space. It has at most \(C(1+r/\delta)^{12}\) points in any ball of radius \(r\). Indeed rotate representatives toward one representative at the centre. They are still separated in an ordinary twelve-dimensional ball, where the estimate follows by packing disjoint balls. In particular the total cardinal is \(O(\delta^{-12})\).

For a spatial slice \(V\), fit a constant connection with three possible seam flips by minimizing
\[
  \sum_{z,i}|V_i(z)g_{z+\widehat i}-g_z\eta_i^{\,\mathbf1_{z_i=n-1}}
                                       A'_i|^2,
 \qquad  A'_i=\exp(B'_i/n),\quad |B'_i|\le\vartheta ,
                                                                    \tag{90}
\]
over the sign tuple, the three logs and periodic unit vertex quaternions. Minimize exactly in the gauges for each candidate. The resulting function is continuous in the other continuous variables and is gauge invariant by substitution. Choose the first candidate from a fixed countable dense set with value within \(x^{-2}\) of the infimum. The output is the nearest net point to \([(\eta_i\exp B'_i)]\), breaking ties by order. This is a Borel rule. The following estimate holds for **every** such approximate fit. Conditional in the Gaussian of (89), for each of the four slices, with \(\mathcal R=\{\|Y\|\le Cn^3h_x\}\),
\[
 {\mathbb P}_{G_B}
 \{\mathcal R,\ d_{\mathcal Q}(\text{label},Q(B,\zeta))>a\delta\}
                     \le C e^{-c a^2}\qquad(a\ge0).              \tag{91}
\]
The reason for fitting the whole slice is that the noise along a thin winding loop alone need not have this size.

We prove (91). Use \(\ell^2\) sums and orthonormal Fourier modes. On a four-dimensional ordinary wave of index \(j\ne0\) represented in the centred cube, the covariance is bounded above by
\[
                         C n^2\delta^2/|j|^2 .
\]
Indeed \(E_B,E_C,J\) preserve waves by translation invariance, the singular values of \(J\) are bounded away from zero by V.5, and (77)–(78) give the bound for the commuting Hessian. The shifted scalar frequency has size at least \(c|j|/n\) by the same coordinate separation as in V.3. At any fixed spatial wave with all three indices of absolute value \(\le4\), a time restriction takes \(n^{-1/2}\) times the sum of the time waves with phases. Its covariance is at most \(C n\delta^2\), since the sum of \(1/|j|^2\) over the allowed time indices is bounded with \(j=0\) omitted. There is no assumption of independence between time layers.

On one slice discard the gauge of (53). Up to the seam signs the links are \(\exp Y_i(z) A_i\) with \(A_i=\exp(B_i/n)\). Use a spatial gauge \(\exp w\) with mean-zero log such that
\[
              Z=Y_{\rm sp}+D^{\rm sp}_B w
                      \perp D^{\rm sp}_B(\text{mean-zero vertices}).
\]
Here the differential is that of V.3 in the three spatial directions and \(Y_{\rm sp}\) is the spatial restriction. The singular value bound of V.3 gives \(\|w\|\le Cn\|Y\|\). This orthogonal projection preserves ordinary spatial waves, including the constant wave. Consequently the norm of the low part \(Z_{\rm low}\) on the fixed index cube just used has tail \(\le C e^{-c a^2}\) beyond \(a\sqrt n\,\delta\), by the one-dimensional Gaussian tail on finitely many real components. On \(\mathcal R\), after this gauge change, the unsigned links are
\[
            A_i+ Z_i(z) A_i+R_i(z),\qquad
    \|R\|\le C n^2\|Y\|^2\le C n^8 h_x^2=o(\sqrt n\,\delta) .
\]
Indeed the pointwise quadratic error is bounded by a constant times the sum of the squared sizes of the three Lie inputs, all uniformly small. Also \(n\|Z\|_\infty=o(1)\).

Take minimizing gauges for the chosen candidate in this new gauge. Extend them with boundary signs \(g_{z+n\widehat i}=\zeta_i\eta_i g_z\) to absorb both seams. Set
\[
 \nu_i(g)(z)=A_i g_{z+\widehat i}-g_z A'_i,\qquad d=\|\nu(g)\| .
\]
Compare the squared cost with the admissible true candidate \(A,\zeta,g=1\). The squared noise cancels by isometry of unit multiplication. The cross term with \(R\) costs at most \(2d\|R\|\). In the term with \(Z\) only the imaginary part of \(\nu_i(g)\bar g_{z+\widehat i}\bar A_i\) occurs. This equals that of \(\nu_i(g)\bar A'_i\bar g_z\), since these are \(1-\bar F\) and \(F-1\) with \(F=A_i g_{z+\widehat i}\bar A'_i\bar g_z\). Hence
\[
 d^2\le x^{-2}+2d\|R\|+
           2\big|\langle Z,\ (\nu_i(g)\bar A'_i\bar g_z)_{z,i}\rangle\big|.
                                                                    \tag{92}
\]
The bracket is real Euclidean, with \(Z\) imaginary.

Split \(g=l+h\) by the signed spatial Fourier modes, using the modes of component indices \(\le 2\) in absolute value for \(l\). The signed indices can be half-integers. Orthogonality gives \(\|l\|_\infty\le C\), \(\|\nu(l)\|,\|\nu(h)\|\le d\) since the maps have constant real coefficients. For a high mode some multiplier of the ordinary scalar difference has modulus at least \(2\sin(2\pi/n)\) for large \(n\). The two link multipliers perturb it by at most \(2\vartheta/n\). Therefore \(\|h\|\le C n d\). The term with \(\bar h_z\) in (92) is bounded in absolute value by \(C n\|Z\|_\infty d^2\). The \(l,l\) term uses only ordinary spatial indices \(\le4\) in modulus in each direction, and costs at most \(C\|Z_{\rm low}\|d\). For the remaining term use the exact product rule
\[
 \nu_i(h)\bar A'_i\bar l_z
   =\operatorname{Ad}_{A_i}(h_{z+\widehat i}\bar l_{z+\widehat i})
                 -h_z\bar l_z-A_i h_{z+\widehat i}\overline{\nu_i(l)} .
\]
The imaginary part of the first difference is a negative gauge derivative of a periodic mean-zero vertex function. The mean vanishes componentwise by disjoint Fourier bands. This part drops out against \(Z\). The last term again costs at most \(C n\|Z\|_\infty d^2\). Absorbing in (92) gives
\[
                d\le C(x^{-1}+\|R\|+\|Z_{\rm low}\|).
\]

Finally for each root \(z\) telescope \(\nu_i(g)\) along the \(n\)-step line in each direction. The errors of the three holonomies with **one common** conjugation \(g_z\), including the seam signs by the extension of \(g\), are at most the sums of the chords on those lines. Square, add over directions and average over roots. Each edge is passed \(n\) times and Schwarz costs another \(n\), giving \(d_{\mathcal Q}^2\le d^2/n\) for the fitted and true tuples. Add at most \(\delta\) for rounding. The Gaussian estimate on \(Z_{\rm low}\) proves (91).


### VII.3 · The price of a label, including stabilizers

**PROVED** Let \(X=(B_1,B_2,B_3)\) be the matrix of the three measured log vectors, and put
\[
    I_X=\operatorname{Tr}(XX^*)1_3-XX^*,\qquad
    v^* I_X v=\sum_i|v\times B_i|^2 .
\]
For any centre \(q\in\mathcal Q\) and \(a\ge1\), the integral on the right in (89), restricted to \(d_{\mathcal Q}(q,Q(B,\zeta))\le a\delta\) and with the Gaussian probability replaced by one, including the prefactor, is bounded by
\[
     \frac{C a^9}{H}\,
        \exp\big(-c\,[(m(q)/\delta-Ca)_+]^2\big),\qquad
 m(q)=\max_{i,j}|\operatorname{Im}q_i\times\operatorname{Im}q_j| .     \tag{93}
\]
The expression defining \(m\) is well defined on orbits and Lipschitz by the product bound for cross products and joint rotations. Also \(m(Q(B,\zeta))\le M\). Thus half the decay in (89) can supply the exponential of (93).

For the other half use \(3M^2\ge B_0^* I_X B_0\). Integration of \(B_0\) costs at most
\[
                  C\delta^3/\sqrt{\det(I_X+\delta^2 1_3)}.
\]
Indeed one may insert \(\exp(-c'|B_0|^2)\) at bounded cost since \(B_0\) was bounded, then integrate over the whole space. For a given sign choice, if the spatial set is nonempty, pick any one point \(X_*\) in it. The entire set lies at Euclidean distance \(\le r=C_0 a\delta\) from the rotation orbit of \(X_*\), with \(C_0\ge1\). The log on the closed exponential ball \(|B_i|\le\vartheta<\pi\) is Lipschitz for chord distance and commutes with rotations. The Lipschitz bound follows from smoothness on a neighborhood by compactness, separating pairs a fixed distance apart.

The volume of this tube in nine dimensions is bounded by
\[
                    C r^6\sqrt{\det(I_{X_*}+r^2 1_3)} .
\]
To prove this even at a singular orbit, consider rotations \(\exp(v\times\,\cdot\,)\) with \(v^*(I_{X_*}+r^2 1_3)v\le c' r^2\). They move \(X_*\) by at most \(r\) by integration of the derivative, and stay in an injective chart of Haar density bounded below for small fixed \(c'>0\). Their probability is at least \(c r^3/\sqrt{\det(I_{X_*}+r^2 1_3)}\) by Euclidean ellipsoid volume. Every point in the tube lies in a radius \(2r\) ball about the rotated centre for at least this fraction of rotations, by invariance. Average the ordinary volume of these balls to get the bound.

On the tube, after rotating \(X_*\), the quadratic form \(I_{X_*}+r^2 1_3\) is at most \(C a^2(I_X+\delta^2 1_3)\), by the triangle inequality on cross products. Thus the tube volume times the worst temporal price is at most \(C a^9\delta^9\). Division by \(\delta^6\log x\) proves (93), including finitely many sign choices. This argument does not require selecting a generic axis or ignoring the points fixed by rotations.

For labels \(i,j\) denoting their net points, (89), (91), (93) now give
\[
 p_{ijji}\le e^{-c n^4\log x}
       +\frac C H\exp\left(
            -c\frac{d_{\mathcal Q}(i,j)^2+m(i)^2+m(j)^2}{\delta^2}\right).
                                                                    \tag{94}
\]
In fact group the event by the largest distance of a label from the true tuple, between \(l\delta\) and \((l+1)\delta\), \(l\) a nonnegative integer, including ties in one bin. The conditional probabilities cost \(C e^{-c l^2}\) by a union bound. The integral of the true tuples in a ball of radius \((l+1)\delta\) about \(i\) costs (93), and \(d_{\mathcal Q}(i,j)\le2(l+1)\delta\). Thus the sum over \(l\) is bounded by the indicated exponential after reducing \(c\), since \(m(j)\le m(i)+C\,d_{\mathcal Q}(i,j)\). The polynomial factor in \(l\) is summable against the remaining Gaussian.

Apply (88) and the packing estimate in VII.2. The rows of the fourth roots of the second term sum to at most \(C H^{-1/4}\), by summing successive shells of width \(\delta\). Even over all labels the fourth roots of the discarded term sum to \(o(H^{-1/4})\) as \(n\to\infty\). We have proved \(N_D\ge cH\) on the aligned cubes, including the depth-zero case. Equations (86), (51) and the pressure comparison at depth zero give \(W(D^4)\le CH\). Since \(\Lambda\ge1\) by the time limit, this proves
\[
                 0\le D\log\Lambda(D^3)\le C                      \tag{95}
\]
on those cubes.

### VII.4 · No alignment or shape restriction within a compact aspect range

**PROVED** For \(B\) as in (87), choose \(d\le bD\), \(d\asymp D\) to be an aligned length in (95). Use the rounding at the end of VI.6 on \(bD\), now rounding the coarse side **down** to a multiple of \(8L\), or to a multiple of eight in the bare case. It still tends to infinity. We have \(H\asymp{\cal H}\). The function \(|B|^{-1}\log\Lambda(B)\) is nonincreasing in each spatial length by the per-site comparison of VI.6 at arbitrarily long time, taking the limit. Thus
\[
         0\le \log\Lambda(B)\le |B|d^{-3}\log\Lambda(d^3)\le C/D .
\]
For any one of the four directions and any nonnegative increase \(h\) in its period,
\[
                 W(B,s+h)\le e^{h\log\Lambda(B)}W(B,s) .
\]
Increase from a smaller cube to the given rectangle, and from the rectangle to a larger cube, one side at a time. All intermediate sides stay in some fixed compact range in units of \(D\), so the total factors are bounded above by a constant. The two cubes have \(W\asymp{\cal H}\) by (66). This gives the two-sided bound for the rectangle, and dividing by \(\Lambda^s\) proves (87).

For each centre cut the inserted trace is nonnegative because it glues with positive weights. The electric-neutral trace averages the eight insertions including the identity, so is at least \(N_s/8\) in vacuum units. At time \(s=D\) the contribution of **all** states with \(DE_i>R\) is at most \(e^{-R/2}N_{\lfloor D/2\rfloor}\). Choose \(R\) so large that this leaves at least \(c{\cal H}\) in the neutral trace. Each slot contributes at most one. Conversely each slot below \(R\) contributes at least \(e^{-R}\), so the unprojected upper bound gives the claimed count. This proves the spectral assertion without a bound on an individual state's amplitude.

**ARGUED** The factor \(\log(\gamma u)\) survives vacuum normalization. Even subtracting all non-neutral states cannot give a bounded trace on this range. This obstructs extrapolating a transfer argument that needs few states at a scale tending to zero. The states could still have very large physical energies. Nothing in (87) contradicts a positive gap on \(\mathbb R^4\).


### VII.5 · A twist in the closing slab

**PROVED given VI.1** For **every nonzero** mod-two central twist \(b\) on the fine four-cube,
\[
              W_b(D^4)=O(1) .                                      \tag{96}
\]
Here the period conditions are those of (87), with no divisibility condition. The subscript \(b\) on \(W\) changes the signs on the plaquettes crossing both seams in pairs with \(b_{\mu\nu}=1\). It does not change \(p_k\). On all rectangles of (87), uniformly for each such twist,
\[
 W_b=o({\cal H}),\qquad
 N_s^{\,\chi}(B)=\big(\tfrac18+o(1)\big)N_s(B)
                      \quad\text{for every electric character }\chi . \tag{97}
\]
In particular every character has the two-sided count of VII.4 with some common \(R\). This gives an upper bound on twisted partition functions in the ultraviolet. A lower bound of order one in (96) for even one single-edge twist would have a different use.

**Proof, localizing the insertion.** First use the cubes of VII.1, including the allowed bare ones. Let \(C\) denote a nonidentity electric flip with bits \(b_{0i}\), and \(c\) its action on \(\mathcal Q\) by multiplying the indicated entries by \(-1\). It is an isometry. Write \(\widetilde B_i=C B_i C\). In a periodic product along the time circle a slab with this operator has label \(i\) observed on the **flipped** spatial field. Indeed change the spatial links by the same centre cut through the entire slab. This leaves all ordinary weights and measures invariant. The reversed endpoint change is the same involution. No sign remains on the interior faces. In this description the labels on such slabs obey (91) with \(c Q(B,\zeta)\) in place of \(Q(B,\zeta)\).

To verify the last fact through the actual kernels, a flat sign field on the input does not affect any hot test, hence does not change the laws of the bases. Conditional on the bases, all contours for a given bond have the same sign transport. Their endpoint displacements on the cover agree, using short minimal offsets. The transport is the coarse seam sign times the coboundary of the sign transports from the cell centres to the two bases, by concatenating with those paths. Thus the coarse draw can be multiplied by precisely those signs, by the formula of `bondKernel` and Haar invariance. Iteration sends the same seam class to the top up to vertex signs, which drop out of (90). This is a coupling of conditional laws and can be used separately on disjoint bands. On a fitted slice multiplying by the seam just changes \(\zeta\) in the reference connection. The fit need not itself commute exactly with the flip, as (91) covers any approximate minimizer.

Thus \(\|B_l C B_i\|_2^2/Z\) obeys (94) with \(d_{\mathcal Q}(l,c i)\) replacing \(d_{\mathcal Q}(l,i)\). Indeed it equals \(\operatorname{Tr} B_l\widetilde B_i\widetilde B_i B_l/Z\); \(m(c i)=m(i)\). For the expansion of the twisted trace, bound each
\[
                |\operatorname{Tr} B_i B_j B_k B_l C|/Z
\]
by two Hilbert–Schmidt products divided by \(Z\). One uses the pairs \(ij,kl\), leaving the unitary on the second. The other uses \(jk,l C i\) after cyclic rotation. Take their geometric mean. Terms involving the discarded exponential in (94) cost \(o(H^{-1})\) even summed over all four indices, by the polynomial label count. The remaining bound per tuple is
\[
 \frac{C}{H}
 \exp\left[-\frac{c'}{\delta^2}
    \left\{m(i)^2+d_{\mathcal Q}(i,j)^2+d_{\mathcal Q}(j,k)^2+
                 d_{\mathcal Q}(k,l)^2+d_{\mathcal Q}(l,c i)^2\right\}\right].
                                                                    \tag{98}
\]
Reserve half the distance decay and sum the other half over \(j,k,l\) using packing. The reserved portion bounds a positive constant times \(d_{\mathcal Q}(i,c i)^2\) in the braces by the triangle inequality.

There is a **finite** set of orbits within distance
\[
                       C\{m(i)+d_{\mathcal Q}(i,c i)\}
\]
of which \(i\) must lie. More precisely the distance to that set has this bound. Choose one flipped component. When the displayed sum without \(C\) is small, say \(e\), the component has scalar part of size \(O(e)\) and hence vector length at least \(1/2\). Take its unit vector \(v\). Every imaginary part is within \(O(e)\) of the line of \(v\) by the cross products. A realizing rotation of the near coincidence with \(c i\) takes \(v\) to within \(O(e)\) of \(-v\). Every unflipped imaginary part is therefore \(O(e)\) and its quaternion is within \(O(e)\) of a central sign. Every flipped entry has scalar part \(O(e)\) and is within \(O(e)\) of either \(v\) or \(-v\). Modulo joint rotations these possibilities give finitely many orbits. Enlarge the constant for \(e\) bounded below by any fixed positive threshold. Packing around this finite set shows the remaining Gaussian sum over \(i\) is bounded. Thus the twisted-to-periodic ratio is \(O(H^{-1})\), proving (96) on these cubes for temporal stars.

**CITED and PROVED** For the static transfer and propagation argument see `library/cmtew-crux-gpt-6.3-astra.md` §4, especially (6)–(7). Given any nonzero \(b\), select one pair set to one and take the two **other** directions successively as time. In each frame remove the temporal star by bounding the absolute trace with its unitary insertion by the positive static trace. In fact static signs simply replace the spatial half-weights by other positive functions. The product convolution, gauge average, sandwich and resulting positivity of the transfer are unchanged. The temporal flip commutes with this transfer since spatial plaquettes are unchanged. Thus \(0<W_b\le W_{\rm pair}\) after the two removals. Reading the pair as a temporal bit proves the bound on every aligned cube.

**PROVED, restoring all integer sides in (96).** Rounding just once with an error of order \(H/n\) would be inadequate. We can interpolate to arbitrarily high fixed order even though we have a transfer in only **one** direction at a time. Holding all other sides fixed, use the complex interpolation
\[
                f(z)=\sum_i\varepsilon_i \alpha_i^{D z},
\]
where \(\alpha_i>0\) are the nonzero eigenvalues of the static transfer in bulk units, \(\varepsilon_i=\pm1\) the temporal signs in its eigenbasis. This gives \(W_b\) at the integer lengths divided by \(D\). By (87) and star removal, the absolute sum is \(O({\cal H})\) on each fixed closed strip with positive finite real endpoints, uniformly for comparable integer values of the other sides. Bound it by the two static traces at the integer lengths bracketing the scaled endpoints, splitting at \(\alpha_i=1\). Normal convergence on compact subsets follows the same way. Hence every fixed pure derivative on a smaller real interval has magnitude \(O_m({\cal H})\) by Cauchy's estimate.

Use the depth and coarse scale from VI.6, with \(q=8L\cdot L^t\) at a positive depth and \(q=8\) at depth zero. Set \(m=200\), \(J_*=4(m-1)+1\). Start at \(q\lfloor D/q\rfloor\), and take \(J_*\) consecutive multiples of \(q\). All these nodes are aligned lengths as in VII.1 for large \(D,u\), with the indicated common depth. Interpolate \(W_b\) by the tensor product of the univariate degree-\((m-1)\) polynomial operators at the first \(m\) nodes in each variable. **At every integer tuple** in the resulting full \(J_*\)-node range (including points between nodes), the error is \(O_m({\cal H}(q/D)^m)\). For one coordinate this is the ordinary interpolation remainder, by successive Rolle applications to the difference minus a multiple of the product of the \(m\) linear factors. For four, telescope the identity minus the product of the four interpolants. All previous interpolants use integer nodes, and their sums of absolute weights on this interval are bounded by a constant depending only on \(m\) by scaling the equally spaced nodes to unit spacing. Thus no simultaneous analytic extension is needed. For positive depth the error is \(o(1)\) by (69) and \(H\asymp{\cal H}\). At depth zero, if \(n=D\) grows too slowly for that error, (51) and the depth-zero pressure bound after (86) already give (96) directly for the single pair at every such side. Indeed \(\log\det\Delta_\chi=VI+O(1)\) for a nontrivial period character. Apply star removal for the other twists.

On the diagonal the polynomial has degree at most \(4(m-1)\) and values \(O(1)\) at all \(J_*\) nodes by the aligned estimate. Its value between the first two is \(O(1)\) by the one-dimensional interpolation formula on these nodes, with bounded weights after rescaling. The error bound proves (96) at \(D\). This inexpensive use of high order removes the grid-size restriction without assuming a twist estimate for SA kernels on nontrivial bundles.


**PROVED, extending the vanishing ratio.** In any one direction write \(A\) for the static magnetic transfer in bulk units, \(C\) for the temporal centre flip including the identity, \(X(s)=\operatorname{Tr}(C A^s)\). At positive even integer \(s>d>0\) one has
\[
             X(s)^2\le \operatorname{Tr}(A^{s-d})\, X(s+d).        \tag{99}
\]
For completeness, let \(b_x\) be the row of \(A^{s/2}\) at \(x\), \(a_x\) that of \(A^{(s-d)/2}\), and \(w_x=(b_x b_{Cx})^{1/2}\) pointwise. The kernel is real symmetric and nonnegative. The integral over \(x\) of \(\langle w_x,A^d w_x\rangle\) is at most \(X(s+d)\), by averaging the product \(b_x(y)b_{Cx}(z)\) with that at \(z,y\) and using arithmetic-geometric mean. Also \(X(s)=\int\|w_x\|^2dx\) is at most the integral of \(\langle(a_x+a_{Cx})/2,A^{d/2}w_x\rangle\) by the same mean inequality. Cauchy–Schwarz and the invariance of the measure give (99). Keeping the averaged rows improves the first factor as in row 2437.

Divide the interpolations \(f(z)\) above by \({\cal H}\), which remains fixed when varying one length. They are locally uniformly bounded on the open right half-plane. Every sequence has a subsequence converging uniformly on compacta to a holomorphic function, by Cauchy estimates, diagonal extraction and the integral formula. If \(X(s_k)/{\cal H}\to0\) at one sequence \(s_k/D\to r>0\), (99) forces every such limit to be zero on \(r/2<z<r\) real. Use even lengths with \((s+d)/D\to r,\ s/D\to z\). Convergence on compacta takes care of parity. The first factor divided by \({\cal H}\) is bounded by (87). The identity theorem gives zero throughout. Thus the ratio tends to zero at every comparable length, on the original sequence by subsequence contradiction. Start at (96) and change the four lengths one at a time, taking convergent subsubsequences of the scaled lengths if necessary. This proves the first part of (97). For electric projectors, Fourier inversion averages the eight inserted traces with signs. By (87) only the identity contributes at leading order, giving the second part. The tail argument of VII.4 applies to each of the eight traces.

**ARGUED** The direction of (96) matters. Even if the bulk-normalized cost of a single periodic twist stays bounded above, its weight might go to zero absolutely in these units. At fixed small physical side we need a lower bound uniform in the cutoff to disallow the extreme alternative of row 2437 (§10). The operator comparison leading to (98) only bounds an overlap from above. An unmeasured binary label exchanged by the flip would preserve every periodic label test in VII.1 while making the overlap small. This is a real issue about which direction of comparison is being paid for.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Integer factors and the choice of interpolation order in VII only. This is not a verification of the analytic estimates. Files `scratch/ObservationArithmetic.lean` and `scratch/ObservationArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.88 1.81 1.73. Command `~/.elan/bin/lean -j1 -M 4000 ObservationArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.bandCuts' does not depend on any axioms
'R2456.fitMargins' does not depend on any axioms
'R2456.tubeFactors' does not depend on any axioms
'R2456.fourProducts' does not depend on any axioms
'R2456.interpolationOrder' does not depend on any axioms
```


## Experiment VIII · recovering other temperatures from a thermal circle

**ARGUED** The open issue after VII is the possibility of an extra state label that none of the tests see. Here is a different use for the *constant* in the cube pressure, and for multiplication in the tensor papers. Try to discover a family of local matrix units acting on the **actual** fine states, using the law at just one temperature. Their multiplication can be tested by a norm square on the available circle. Hidden copies may remain. Their number and weights now enter an entropy inequality whose two sides can be measured independently.

### VIII.1 · An abstract calculation

**PROVED in VIII.1–3** Consider a sequence with the following properties. We suppress sequence subscripts.
   
* \(G=A^D\), \(D\to\infty\), where \(A\) is positive trace class with real symmetric nonnegative integral kernels for the positive integer powers used. Work in bulk units, \(\|G\|\le C\). It is enough that positive powers of \(G\) have finite trace for each fixed exponent eventually. Write \(G^0=I\), including on the null space.
* Let \(w>0\) tend to zero, \(wD\) integral. A measurement in a time band of width \(w\) gives a linear map \(f\mapsto B(f)\), a kernel obtained from \(G^w\) by including \(f\) of a random observation. Pointwise the kernel is the integral of \(f\) against a positive measure of mass \(G^w(x,y)\) at \(x,y\). Thus \(B(1)=G^w\). The kernels are symmetric for real \(f\), so \(B(f)^*=B(\bar f)\). Allow an outcome outside the indicated chart at which compactly supported tests are taken to be zero.
* In a chart \(z\in\mathbb R^d\), for every compact set \(K\) and each \(v>0\), assume
\[
 \sup_{\operatorname{supp} f\subset K,\,\|f\|_\infty\le1}
                     \|B(f)G^{v/2}\|_2^2=O_{K,v}(1) .             \tag{100}
\]
Subscripts on operator norms in VIII are Schatten indices. In fact it suffices to have the bound for a nonnegative continuous compact cutoff at least one on \(K\) and a sequence of exponents tending to zero on the integer time grid. Indeed at those exponents use entrywise domination in the squared norm trace with the nonnegative integer kernel. For larger exponents use the operator norm of the extra power.
* Let \(K_t(z,z')>0\) be a real symmetric smooth heat kernel on \(\mathbb R^d\) for \(t>0\). Here we need only the ordinary free kernel in some coordinates times finitely many oscillator kernels in the others, with any constant energy shift. They have the semigroup law and give an approximate identity as \(t\downarrow0\). At distinct times on the circle suppose, for smooth compactly supported \(f_j\), any fixed \(m\ge1\), positive limiting gaps \(t_j\) with \(\sum t_j=1\), that
\[
 \operatorname{Tr}\prod_{j=1}^m B(f_j)G^{t_{j,D}}
 \ \longrightarrow\ c\int \prod_{j=1}^m
         f_j(z_j)K_{t_j}(z_j,z_{j+1})\,dz_1\cdots dz_m,\qquad z_{m+1}=z_1 ,
                                                                    \tag{101}
\]
where \(0<c<\infty\). On the left \(t_{j,D}\to t_j,\ \sum_j(t_{j,D}+w)=1\). One can use just gaps allowing (101) on a refining subgrid, provided every fixed positive gap tuple can be approximated with the indicated total. We use unnormalized traces on both sides. A multiplicative factor in (101) is part of the data.

Then after subsequence extraction there are \(b_j\ge0\), a finite or countable list, with
\[
 \boxed{\quad
     \sum_j b_j=c,\qquad
 \lim \operatorname{Tr}B(f)^* B(f)G^v
       =\left(\sum_j b_j^v\right)\int |f(z)|^2 K_v(z,z)\,dz
                   \quad(0<v\le1).\quad}                           \tag{102}
\]
The sums for these \(v\)'s are finite. In particular the lower bound with \(c^v\) holds at \(v<1\) without any extraction. If there are two positive weights it is strict for a nonzero test. No differentiability or identification of microscopic eigenvectors is required.

### VIII.2 · What can be multiplied

**PROVED** First \(\|B(f)\|_{\rm op}\le \|G\|^w\|f\|_\infty\) by applying the pointwise bound to the modulus of an input. On compact positive exponents \(G^t\) changes Lipschitz continuously in operator norm uniformly in the sequence, by the scalar bound for \(x^t\log x\) on \([0,C]\). Gaps bounded below can thus be changed by \(o(1)\) in (101) using (100). Split off a fixed small power on each side of the changed gap, giving two bounded Hilbert–Schmidt factors next to the two tests, and bound the other factors in operator norm. For one test use (101) at its given exponent without changing it. Below the one-test case needed separately is precisely \(1-w\).

For real \(f\) let \(\alpha_f(v)=\|B(f)G^{v/2}\|_2^2\). It is uniformly Lipschitz on compact positive subintervals by (100) with a smaller exponent and scalar functional calculus. At total time one we have
\[
 \operatorname{Tr} B(f)G^h B(f)G^{1-2w-h}
       \ \le\ \alpha_f(1-2w)\
       \le\ \operatorname{Tr}B(f^2)G^{1-w}                         \tag{103}
\]
for \(0<h<1-2w\). For the first bound diagonalize \(G\), pair the two orders of the indices of \(|B(f)_{ij}|^2\) and use weighted arithmetic-geometric mean. For the second use the product of the two observations in consecutive bands and \(ab\le(a^2+b^2)/2\) in the nonnegative kernel integral. The bracket ends in (103) have the same limiting value as first the sequence goes to infinity and then \(h\downarrow0\), by (101), the semigroup and approximate identity. On compact support this last convergence follows directly by the local Gaussian approximate identity and smoothness of the other kernel for times near one. Thus \(\alpha_f(1)\to c\int f^2 K_1(z,z)\,dz\).

A useful consequence is
\[
 \lim_{\epsilon\downarrow0}\limsup
        \|(I-G^\epsilon)B(f)G^a\|_2=0\qquad(a>0).                  \tag{104}
\]
At \(a=1/2\), square and expand. The terms containing \(G^\epsilon,G^{2\epsilon}\) between the tests differ by \(O(\epsilon)+o(1)\) from the left traces in (103) at \(h=\epsilon,2\epsilon\). Only the long gap is adjusted, with bounds as above. Both tend in the successive limits to the value just computed. For smaller \(a>0\) interpolate the sum of squares in a spectral basis on the right between \(a/2\) and \(1/2\) by Hölder, using (100) at the smaller exponent. For larger \(a\) multiply by the bounded extra power. This also proves (104) for complex tests by linearity.

In (101) we may consequently allow zero gaps **between pairs**, with a positive gap separating any two such pairs and no run of three coincident observations. The value at a pair is the product of the two tests. Indeed replace each zero gap by \(\epsilon\). In the error trace use (104) at its next neighbor, with half of the following positive gap, and use (100) for a second Hilbert–Schmidt factor at the previous neighbor. If those positive gaps are the same one, split that gap. The other factors are bounded. Adjust the total at a long gap and let \(\epsilon\downarrow0\) after the sequence limit. The usual approximate identity on the right merges each pair. This justification avoids assuming that a measurement in a band is already a multiplication operator on the fine slice.

For a smooth compact kernel \(F(z,z')\), denote by \(X_t(F)\) the operator obtained by expanding
\[
       F(z,z')/K_t(z,z')=\sum_l f_l(z)g_l(z'),\qquad
       X_t(F)=\sum_l B(f_l)G^t B(g_l) .                             \tag{105}
\]
Use fixed compact supports and summable products of uniform norms. For example enclose the support in an open cube, continue by zero and then periodically, use the Fourier series in both sets of coordinates and multiply by smooth cutoffs supported inside the cube and one on the projections of the support. The coefficients are absolutely summable by repeated integration by parts. For fixed \(t\), this construction is continuous in sufficiently many uniform derivatives at fixed support. The operator series is uniformly bounded in trace norm by (100) on the two sides of \(G^t\), and in operator norm as well. Adjoint choices can be made by reversing the expansion and conjugating the functions. For a Hermitian kernel take the Hermitian average of the two expansions.

The key identity is
\[
       \|X_t(F) X_s(J)-X_{t+s}(FJ)\|_2\ \longrightarrow 0,
         \qquad t,s>0,\quad t+s\le1/2 ,                             \tag{106}
\]
where \(FJ\) is ordinary kernel composition with Lebesgue measure. Two allowed expansions for the same kernel also have difference tending to zero in this norm for \(0<t\le1/2\). To prove this put \(R\) equal to the relevant difference, and \(a=t+s\) or \(a=t\), respectively. The squared Hilbert–Schmidt norm of \(G^{(1-2a)/2}R\) tends to zero by expanding the square, using (101) with coincident pairs and summing the series. The right side is the norm square of the corresponding **zero** kernel with the same extra heat propagation. In using (101) adjust a positive gap for the widths of the finitely many bands. Each word has its own adjustment tending to zero. The trace norm estimates on (105) justify truncation before these limits.

If \(a<1/2\), the extra power can be removed. For any \(\epsilon>0\) smaller than \((1-2a)/2\), Hölder on the spectral sum of squared norms gives \(\|G^\epsilon R\|_2\to0\), since \(\|R\|_2\) is bounded. On the other hand \(\|(I-G^\epsilon)R\|_2\) tends to zero in the successive limits by (104) on each first test in (105), with half the adjacent positive gap, and by truncation. This proves (106). It is important to have both the measured norm square and (104). Smallness after adding an arbitrary length of imaginary time would not by itself imply (106).


### VIII.3 · The multiplicities in (102)

**PROVED** Fix a smooth compactly supported unit vector \(\phi\). For \(0<t\le1/2\) put \(H_t=X_t(|\phi\rangle\langle\phi|)\) with the Hermitian expansion. All these operators are self-adjoint and uniformly bounded in trace norm at each fixed \(t\). By (101) with pairs, \(\|H_{1/2}\|_2^2\to c\). Extract limits \(b_j\) of the squared singular values of \(H_{1/2}\) in decreasing order, padding by zeros. The squared tails are uniformly small since the \(j\)-th singular value is at most the trace norm divided by \(j\). Thus \(\sum b_j=c\).

For \(t=l/(2m)\) with integers \(1\le l\le m\), (106) gives
\[
             H_t=H_{1/(2m)}^l+o_2(1),\qquad
             H_{1/2}=H_{1/(2m)}^m+o_2(1) .
\]
Here \(o_2(1)\) denotes convergence to zero in Hilbert–Schmidt norm. Singular values at each fixed index change by at most the operator norm of the difference by the variational characterization. Since powers of a self-adjoint operator have singular values equal to the corresponding powers, the squared singular values of \(H_t\) tend to \(b_j^{2t}\). The same tail argument gives
\[
                         \lim\|H_t\|_2^2=\sum_j b_j^{2t}.           \tag{107}
\]

For any smooth compact kernels \(F,J\) and such \(t\),
\[
  \lim\operatorname{Tr} X_t(F)^*X_t(J)
        =\operatorname{Tr}(F^*J)\sum_j b_j^{2t}.                   \tag{108}
\]
For rank-one kernels \(|a\rangle\langle b|\), \(|d\rangle\langle e|\), factor each through \(\phi\) using two \(t/2\) factors in (106). Cyclically rotate the resulting four operators to pair the \(a,d\) and the \(e,b\) terms. A second use of (106) gives \(\langle a,d\rangle\langle e,b\rangle\operatorname{Tr}H_t^2+o(1)\). All replacements are valid in the trace by a bounded Hilbert–Schmidt norm on the other side. This proves the identity for finite sums. Approximate arbitrary smooth kernels with their support in a fixed larger compact set by such sums in as many derivatives as needed, using the same cutoff Fourier series argument as in (105). Division by \(K_t>0\) on the compact set is continuous in these seminorms. This proves (108).

Take a smooth cutoff \(0\le g\le1\) tending to one on expanding balls. Equation (108) applied to \(F(z,z')=f(z)K_t(z,z')g(z')\) gives the squared norm of \(B(f)G^t B(g)\) in the limit. It remains to show there is no mass at the other end lost by this restriction. Put
\[
                     R_g=B(f)G^t(G^w-B(g)).
\]
At \(0<t<1/2\) the squared norm of \(G^{(1-2t)/2}R_g\) has limit
\[
 c\int \bar f(z) f(y) K_{1-2t}(z,y)
                  K_t(y,q)(1-g(q))^2K_t(q,z)\,dz\,dy\,dq .
\]
Expand the square. The two \(B(g)\)'s are a coincident pair, the terms with one \(G^w\) only lengthen positive gaps, and the term with no \(B(g)\) merges the two short heat kernels. At \(t=1/2\) identify \(y=z\) instead, using the pair rule at the \(f\) end. All adjustments cost \(o(1)\) at positive gaps. By domination and the semigroup identity these limits tend to zero as the cutoff expands. Also \(\|R_g\|_2\) is bounded independently of the cutoff, by (100) at \(f\) and the operator bounds for \(B(g)\). Remove the extra power as in (106), now in successive limits. The estimate (104) at \(f\) is uniform in \(g\) because the last factor has bounded operator norm. Finally \(G^{t+w}\) can be replaced by \(G^t\) after \(B(f)\) in Hilbert–Schmidt norm, using (100) and the scalar power estimate. Letting \(g\) tend to one in (108) and using the semigroup law proves (102) for rational \(v=2t\). Uniform Lipschitz continuity on compact positive ranges and summability at each smaller rational exponent give it for real \(v\) as well.

**ARGUED** In particular, if the observed kernel has one copy, the prediction at another temperature is forced. The possibility of more than one is *quantified*. This is more information than a rank bound. Even a representation of an abstract algebra need not count dimensions in the same units. Here the \(b_j\)'s were obtained from actual singular values with a trace norm bound before the limit, so each summand really costs at least one spectral slot.


### VIII.4 · Another prediction on the tuned family

**PROVED below given VI.1** In (87), let the three spatial lengths all equal \(D\), and set \(G=e^{-D^4 p_k}T^D\) on that spatial box. For \(u=\log(L^k/D)\to\infty,\ D\to\infty\), write
\[
 \begin{split}
   e_c&=\frac3{\pi^2}\sum_{l\in\mathbb Z^3\setminus0}|l|^{-4},
   &{\cal Z}(v)&=\prod_{a\in\mathbb Z^3\setminus0}
                                  (1-e^{-2\pi v|a|})^{-6},\\
   {\cal F}(v)&=C_* v^{-9/2} e^{e_c v}{\cal Z}(v).
 \end{split}
\]
Then locally uniformly for positive \(v\),
\[
               \frac{\operatorname{Tr}G^v}{{\cal H}}
                         \ \longrightarrow\ {\cal F}(v).           \tag{109}
\]
Real powers of the **positive transfer** are meant. One can round the time \(vD\) to integers. In particular (109) is an assertion about rectangles of the **fine** theory. The SA hypotheses used here give the effective action on cubes only. No effective rectangular action, Markov property of the observed layers, matching of the fine and coarse transfer norms or identification of one-particle energies is assumed.

**PROVED, the independent slope constraint.** By (87) all the left sides are locally bounded holomorphic functions on \(\Re v>0\) with all derivatives bounded on smaller compact sets. Use the bracketing argument of VII.5. Their limits \(F\) have
\[
               F(1)={\cal F}(1),\qquad F'(1)=0={\cal F}'(1).       \tag{110}
\]
The first equality follows by (66), (82). Here are details of the derivative claim. On rescaled integer periods near the unit four-cube \(W/{\cal H}\) has bounded pure second derivatives in each direction in the separate interpolations of VII.5, by (87). First derivatives on the grid taken in one direction are uniformly equicontinuous in the other three variables. In fact uniformly approximate by a forward difference with fixed small scaled step \(h\) rounded to the mesh. The error is \(O(h+D^{-1})\); for that difference a change by scaled distance \(s\) in a second side costs \(O(s/h)\) by the pure first derivative bounds when \(D\) is large. The same direction is handled by the second derivative. Thus changing the four sides successively by \(h\) rounded to the grid changes the normalized function by \(4h\) times its first derivative in the time direction at the cube, plus \(o(h)\) in the successive limits. Use symmetry at the cube. By (66) the total change tends to zero for every fixed sufficiently small \(h\). This proves \(F'(1)=0\).

For \({\cal F}'(1)\) apply the same argument to the **bare** case \(k\to\infty,\ D\to\infty,\ D=o(k^{1/32})\). In this case the whole left side tends to \({\cal F}\) already, from (51), (60), (82), (85) at \(t=0\) and \(x_0\sim\gamma u\). Indeed \(D\sum_p f(p)-D^4 I\) tends to the first term in (82), the volume-scaled error of the pressure is \(o(1)\), and the product in (61) converges by exponential summability. This also works at \(D\le C k^{1/32}\). The argument proves (110) without numerical values of the lattice sums. In entropy language, the eigenvalues of \(G/\operatorname{Tr}G\) on any of these cubes have entropy \(\log{\cal H}+\log{\cal F}(1)+o(1)\), since their entropy is \(\log\operatorname{Tr}G-(\operatorname{Tr}G\log G)/\operatorname{Tr}G\). Finiteness follows from a smaller positive trace power.

It remains to use cubes \(D=nL^t\) of (69), \(8L\mid n\). We use \(H=x^{3/2}\log x,\ \delta=x^{-1/2}\) as in VII. On these sequences \(H/{\cal H}\to1\). Use \(H\) throughout until the rounding at the end.

### VIII.5 · The local volume parameter

**PROVED** Use real \(3\times3\) log matrices \(X=(B_1,B_2,B_3)\), Frobenius norm, divided by left \(SO(3)\). Take the regular part \({\cal M}\) of rank at least two, with quotient metric on tangent vectors, and let \(s_2\) denote the second singular value. Write \(d\operatorname{vol}\) for its Riemannian quotient volume, \(r=|X|\), and
\[
       V(X)=2\delta^{-2}\sum_{i<j}|B_i\times B_j|^2,\qquad
       d\omega(X)=\delta^{-6}\,d\operatorname{vol}(X) .
\]
In this part \(V(X)\) is a potential. There are eight copies, one for each spatial sign. At a represented point put
\(\mathcal N_X=(\{v\times X:v\in\mathbb R^3\})^\perp\)
in the nine-dimensional space. It has dimension six. Centers of local patches will be in
\[
  \Omega_J=\left\{x^{-1/4+1/J}\le r\le x^{-1/J},\
                            J^{-1}\le r s_2/\delta\le J\right\}    \tag{111}
\]
on all eight copies, for integers \(J>8\) held fixed first. Here \(r\to0,\ s_2/\delta\to\infty,\ V(X)\le C_J\). For the last estimate use singular value coordinates, where the sum of squared cross products is the sum of pairwise products of squared singular values (expand the second elementary symmetric function of \(X^*X\) by principal minors).

Here are the needed coordinate facts. The orbit differential \(v\mapsto v\times X\) has Gram matrix \(I_X\) of VII.3, with least singular stretch \(\ge s_2\). Haar probability on rotations in the angle coordinates \(v\mapsto \exp(v\times\,\cdot\,)\) has density \(1/(8\pi^2)\) at zero. Indeed the unit quaternions cover twice and rotation angle is twice the quaternion log length, giving \(2 c_0/2^3\). Thus
\[
                  dX=8\pi^2\sqrt{\det I_X}\,dR\,d\operatorname{vol}(X)
                                                                    \tag{112}
\]
for Euclidean log volume on the left, with probability \(dR\). This is ordinary change of variables at a normal slice: the tangent along the slice projected to the orthogonal complement gives precisely the quotient volume columns, and the three orbit columns give the stated determinant. Rank at least two makes the rotation unique. For a direct justification of the local slice, any tuple within quotient distance \(d\le c s_2\) has a minimizing rotation to put it at \(X+Z,\ Z\in\mathcal N_X,\ |Z|=d\), by stationarity. Conversely for such \(Z\) the closest representative is unique. For a rotation of angle \(\theta\) about \(v\) unit, the increase of the squared distance on rotating \(X+Z\) is
\[
     2(1-\cos\theta)\big(\|v\times X\|^2+
                                 \langle v\times X,v\times Z\rangle\big).
\]
The sine term vanishes by normality. The bracket is strictly positive for \(c<1\). In these coordinates the volume element is \((1+O(d/s_2))\,dZ\). Indeed normal projection of the slice differential changes by \(O(d/s_2)\) because the orbit map changes by \(O(d)\) and its least stretch is \(\ge s_2\). Normalize its columns by the inverse square root of the original Gram matrix to see this. These local charts give (112) by partitioning the regular set. Use Borel representatives and orthonormal frames throughout, for example choose the first independent pair of columns to fix the rotation, and orthogonalize coordinate vectors successively for a basis of the normal space.

For a fixed radius and bounded \(z\in\mathcal N_X\) the potential at \(X+\delta z\) differs from \(V(X)\) by \(o(1)\) uniformly on (111). Each cross product changes by \(O(\delta r+\delta^2)\) and its initial size is \(O_J(\delta)\). We will use the integral
\[
    \lim_{J\to\infty}\lim_{k\to\infty}
       \frac1H\int_{\Omega_J} e^{-vV(X)}\,d\omega(X)
                 =(2\pi)^3 C_*\,v^{-3/2}\qquad(v>0).              \tag{113}
\]
Here and below along subsequences \(k\to\infty\) stands for the joint sequence in question. The same result holds using lower and upper limits in the inner limit.

To verify, integrate out the fourth vector \(B_0\) from the quartic integral (59), now with \(x v\) in place of its parameter, on a fixed small ball. At \(X\) in (111), the time integral can be extended to all of \(\mathbb R^3\) with uniform relative \(o(1)\), since its smallest quadratic coefficient is at least \(2v s_2^2/\delta^2\to\infty\) and \(r\to0\). Its value after extension is
\[
           (\pi/(2v))^{3/2}\delta^3/\sqrt{\det I_X}.
\]
This cancels the orbit factor in (112). In the four-vector pivot integral of V.6 the neglected fraction tends to zero as \(J\to\infty\). In detail, at almost every limiting pivot proportion \(0<l<1/4\) with pivot length \((xv)^{-l}\), the spatial part has length asymptotic to a nonzero constant times the pivot length. This holds also for temporal pivot since the three real longitudinal coefficients are then not all zero almost everywhere. After projecting off that longitudinal row the rescaled perpendicular rows have a nonzero component almost everywhere. Each is given by the perpendicular coordinates of V.6 (zero on the pivot if spatial) projected off the spatial longitudinal row. The excluded condition that both projections vanish is a proper linear subspace for almost every longitudinal row. To see the singular value limit, use the two perpendicular rows of size \((xv)^{-1/2}\) divided by the pivot length, and the longitudinal row of pivot size. The smaller singular values divided by the perpendicular scale converge to those of the perpendicular rows projected off the longitudinal row, with the scale removed. Subtract their longitudinal multiples by a row operation differing from identity by \(o(1)\), which changes each singular value by a relative \(o(1)\) by the min-max formula. Thus \(r s_2/\delta\) has a finite positive limit. The boundary values \(1/J,J\) have measure zero by radial scaling of the perpendicular variables. The bounds on \(r\) exclude only two end intervals shrinking to zero. Dominated convergence uses the integrable pivot majorant of V.6. This proves the negligible fraction and existence for fixed \(J\). Combining the remaining factors for eight spatial signs gives
\[
 \frac{8 C_0}{8\pi^2(\pi/2)^{3/2}}\,v^{-3/2}
                 =(2\pi)^3 C_*\,v^{-3/2}
\]
as in (113). In particular \(\omega(\Omega_J)/H\) stays bounded for each \(J\), since \(V\) is bounded there.


### VIII.6 · A set of tests with a known thermal law

**PROVED** Keep \(J\) fixed. Fix a finite cutoff \(P\) on nonzero spatial Fourier indices, taking \(0<|a|\le P\), \(a\in\mathbb Z^3\). Use one of each pair \(\pm a\), both real sine and cosine modes normalized in \(\ell^2\), two orthonormal spatial polarizations perpendicular to \(a\) and three Lie coordinates. Thus there are six real oscillators per index when counting **both** signs. Their frequencies are \(2\pi |a|\). Put \({\cal Z}_P\) equal to the corresponding partial product of \({\cal Z}\).

The measurement is the following one at a fixed patch centre \(X\in\Omega_J\).

1. On the spatial slice of the top field use the spatial version of (53), with sign choice, \(|B^{\rm sp}|\) less than a fixed sufficiently small constant and \(\|Y^{\rm sp}\|\le C n^7 h_x\). Require a representation. If there is none, return the outside outcome. The gauge is rooted. Quotient the resulting \((B^{\rm sp},Y^{\rm sp})\) by joint constant rotation.
2. Require the prescribed sign copy. Choose the unique closest representative \(B^{\rm sp}\) to \(X\) in the slice of (112), returning outside if the distance is \(\ge s_2(X)/4\). Rotate \(Y^{\rm sp}\) with it. Observe \(z=(B^{\rm sp}-X)/\delta\) in the six-dimensional normal frame.
3. In addition observe \(y\), the indicated real spatial coefficients of \(Y^{\rm sp}\), divided by \(\sqrt n\,\delta\). No time transform is made in this measurement.

On compactly supported smooth tests \(f(z,y)\) the band operators satisfy the moment assertion (101), with a uniform \(o(1)\) in place of convergence and
\[
 \begin{split}
     K_v &=K_v^{\rm free,6}\otimes \bigotimes_{\text{retained modes}} K_v^{2\pi|a|},\\
     c&=c_P(X)=e^{e_c-V(X)}\,{\cal Z}(1)/{\cal Z}_P(1),\\
 K_v^{\rm free,6}(z,z')&=(2\pi v)^{-3}\exp(-|z-z'|^2/(2v)),\\
 K_v^\lambda(y,y')&=
 \sqrt{\frac{\lambda}{\pi(1-q^2)}}
 \exp\left[-\frac{\lambda}{2(1-q^2)}
        \big((1+q^2)(y^2+(y')^2)-4q y y'\big)\right],\quad q=e^{-\lambda v}.
 \end{split}                                                       \tag{114}
\]
More precisely take any sequence of centres in (111) and pass to a subsequence where \(V(X)\) converges to obtain (101). Band widths can be chosen the same independently of \(X\). This is a local assertion about traces of order one at fixed centres. An \(o(1)\) error in the **probability** of the event would not suffice.

**Proof of the slice construction.** Use only the three spatial directions and \(n^3\) sites in V.3–4. The spatial differential has the same lower singular bound \(c/n\) off the constant mode. Scale the constants using \(\sqrt n B_i^{\rm sp}\). The same second derivative bound holds because the frame derivative in the scaled variable now costs \(O(1/\sqrt n)\). The injectivity argument (55) is unchanged, with \(\sqrt n\) for the scaling there. Both the size bound and the small bound on \(B^{\rm sp}\) can be closed inequalities strictly within that argument. This makes the inverse Borel by compactness and uniqueness on the image. Root changes or ordinary gauge changes act only by joint rotation on the extracted data, by absorbing the gauge at the root. Thus the observation depends only on the actual spatial links and is Borel. At the fine level use VII.1, with a band of even width \(wD\) a fixed sufficiently large even multiple of \(L^t\), so \(w=O(1/n)\). Place finitely many centres at distinct times on the coarse grid, with scaled gaps tending to any given positive gaps. The construction of VII.1 applies verbatim since the bands become disjoint. Use \(A=e^{-D^3p_k}T\) for the slab normalization. The trace in (101) is the joint expectation in the top law times \(W(D^4)\), by the kernel identity there.

On the retained four-dimensional chart write \(X'=(B_1,B_2,B_3)\) for the true spatial tuple before observation. If a compact test is nonzero, then necessarily the spatial signs agree and \(X'=o(1)\). Indeed compare based straight holonomies at each slice. In the four-dimensional chart they differ from \(\zeta_i e^{B_i}\) up to common rotation by at most \(C n\|Y\|\), and in the chosen spatial chart from the observed tuple with its signs by at most \(C n\|Y^{\rm sp}\|\). Both errors tend to zero and the observed tuple tends to the indicated central signs, while \(|B_i|<\vartheta<\pi\). Consequently the small spatial chart can be analyzed by expanding at \(X'\), even if the temporal log has not been restricted yet.

After discarding the gauge of (53), invert the spatial parametrization near \((X',0)\) in mean-zero gauge coordinates as in V.3. With \(Y_*\) the spatial links of \(Y\) on this slice, its left coordinates centered at the constant connection are exactly \(Y_*\). The inverse linear term is given by the orthogonal decomposition
\[
 \begin{split}
 \sqrt n\,(B^{\rm sp}_i-B_i)
      &= J_i^{-1}\widehat{Y_*}_i(0)+\mathrm{err}_i,\\
 Y^{\rm sp} &= \Pi^{\rm sp}_{E_{X'}}Y_*+\mathrm{err}' .
 \end{split}                                                       \tag{115}
\]
Here \(\widehat{Y_*}_i(0)\) is the orthonormal constant coefficient, \(J_i\) is the left-trivialized derivative taking a log increment at \(B_i/n\) to an edge increment in left coordinates, \(J_i=1+O(|B_i|/n)\), and the orthogonal projection first drops the spatial constant modes. The notation in the second line uses ambient edge coordinates. A common rotation from rooting is still allowed. To verify the error, the inverse displacement in the scaled chart is at most \(C n\|Y_*\|\), and the inverse of the derivative costs \(C n\) on the quadratic remainder of the forward map. The extra change of the orthonormal frame for the output edges is at most a constant times the squared displacement. Thus the combined error in sum norm is
\[
              O(n^3\|Y_*\|^2)=O(n^9 h_x^2)=o(\sqrt n\,\delta).
\]
These estimates ensure existence with the specified radius whenever the true spatial tuple tends to zero on the retained region, since \(C n\|Y_*\|\le C' n^4 h_x\). In particular (115) both identifies the observations near \(X\) and controls how far the true tuple can be from \(X\).

**PROVED, localization of the integral.** The exponentially small discarded probability in (89) times \(W=O(H)\) tends to zero. For a fixed compact support the Gaussian bound on the constant modes in VII.2 and (115) give \(C e^{-c l^2}\) for seeing the support from a tuple at distance between \(l\delta\) and \((l+1)\delta\) from \(X\), with \(C\) depending on the support. Here the distance is the quotient chord in logs, equivalent locally to the group metric in (93). For tuples outside the fixed small spatial chart the event is eventually impossible as just shown. Multiply (93) by \(W\). The portion \(l\ge R\) is consequently at most \(C\sum_{l\ge R}(l+1)^9 e^{-c l^2}+o(1)\) **in bulk units**. This permits restriction to \(X'=X+\delta a_0,\ a_0\in\mathcal N_X,\ |a_0|\le R\), up to common rotation. The quotient volume is \((1+o(1))\delta^6 da_0\). The temporal log satisfies a Gaussian bound from \(B_0^* I_{X'} B_0/\delta^2\) with \(s_2(X')\gg\delta\). We can further truncate this quadratic form at \(R_0^2\), the error tending uniformly to zero as \(R_0\to\infty\) for fixed \(R\), by the Gaussian tail and (112). Thus \(B_0=o(1)\) on the truncated set. All the remaining charts lie in the central injective region.

Here are details of the use of a Gaussian with **relative** precision. On this region the constant potential is bounded for fixed \(R,R_0,J\). For \(B\) fixed the Gaussian in \(Y\) with precision \(x J^* K_C^t J\) from (80) has the spectral estimates used in VII.2. Its mass outside \(\|d_C JY\|^2\le n^4 h_x^2\) is \(o(1)\) by the form comparison and a second moment. Inside that bound the constraints of (74) hold with enlarged constants by (57). The log errors from (80) times \(n^4\log x\) still tend to zero by the strict powers in (69). The Jacobian, (76), (79), (58) and the estimate after (74) therefore allow replacement by the centered Gaussian with relative \(1+o(1)\) on this set. The remaining part of the retained integral costs \(o(1)\) on a fixed patch by the same tail estimate for the slightly reduced precision of (89). One can choose the retained threshold large enough from the start. This proves convergence against bounded tests in the truncated region, with no need for pointwise convergence as the number of waves grows.

Inserting the scalar factors as in (81)–(86) gives on this spatial patch the following bulk measure to relative \(1+o(1)\), before the observation of the Gaussian:
\[
    (2\pi)^{-3}\exp\{e_c-V(X)\}\,{\cal Z}(1)\,da_0 .               \tag{116}
\]
To verify the coefficient directly, before integrating \(B_0\), the factor of \(dX'\,dB_0\) per sign choice apart from the quartic exponential is
\[
 c_0(2\pi)^{-9/2}\delta^{-9}
                      \exp(-3\kappa_\Delta)(1+o(1)).
\]
Indeed the missing nine powers in the Gaussian dimension, the rooted Jacobian (54) and the determinant \(K^{-3}\) give this after the extensive subtraction \(n^4 b_{k,h}=o(1)\) of (85). The residual \(V^{3/2}\) for the site count cancels \(n^{-6}\). All holonomy shifts tend to zero. There are two temporal sign choices. Multiply by (112), \(\delta^6 da_0\) and \((\pi/2)^{3/2}\delta^3/\sqrt{\det I_{X'}}\) for the time integral, letting its truncation rise. The constant is \((2\pi)^{-3}\) since \(c_0=1/(2\pi^2)\). Use (82) for the exponential and the uniform continuity of the potential across this patch. This proves (116).


**PROVED, the time process.** At fixed spatial wave \(a\), on dividing the restricted Fourier coefficient by \(\sqrt n\,\delta\), the four-dimensional wave \(j=(a,l)\ne0\) contributes a covariance bounded by \(C/|j|^2\) by the estimate following (91). In the limit each fixed \(j\) contributes
\[
     \frac{1}{4\pi^2 |j|^2}\left(1-\frac{j j^*}{|j|^2}\right)
                           \otimes 1_{\rm color}
\]
restricted to the components used, with the phase of its time wave. In fact the temporal restriction and the normalization together divide the wave by \(n\delta\). The covariant gradients on fixed waves times \(n\) converge to the ordinary continuum symbols up to sign, since all \(B_\mu=o(1)\). Their projections converge and \(J\) tends to the identity between the subspaces. In (77) the factors \(\omega s_{t,i}=1+O(|p|^2)\) uniformly by the proof of (78), and \(n^2\omega\to4\pi^2|j|^2\) for each shifted color. This proves the limit without choosing a convergent global color axis. The tail in \(l\) is summable, so the limiting covariances hold jointly at any fixed number of times. They apply to real modes with the usual sine and cosine normalization, since pairing \(a,-a\) and summing over \(l,-l\) gives equal sine and cosine variances with zero cross covariance.

For \(a=0\) the three spatial components in every color have scalar covariance
\[
             C_0(s)=\sum_{l\ne0}e^{2\pi\mathrm i ls}/(2\pi l)^2 .   \tag{117}
\]
For a spatial nonzero wave, restriction to the two spatial polarizations perpendicular to \(a\) removes the longitudinal term and the limiting spatial projection in (115) acts as the identity there. Thus each retained real coordinate has scalar covariance
\[
             C_\lambda(s)=\sum_{l\in\mathbb Z}
              \frac{e^{2\pi\mathrm i ls}}{\lambda^2+(2\pi l)^2},
                    \qquad\lambda=2\pi|a|.                         \tag{118}
\]
Distinct indicated real coordinates are independent in the Gaussian limit, including the spatially constant and nonconstant groups. The \(C_0\) here denotes a covariance, distinct from the constant in (59).

In taking the nearest representative for (115), at bounded displacement in \(\delta\) units from \(X\) the adjustment by rotation has angle \(O(\delta/s_2)=o(1)\). Indeed the optimal rotation moves \(X\) by at most twice the original error, and the exact norm of that motion is \(2|\sin(\theta/2)|\,\|v\times X\|\) for its unit axis \(v\). Projecting the motion onto \(\mathcal N_X\) kills its term linear in the sine, leaving size \(O(\delta^2/s_2)\). The rotation of a displacement of size \(O(\delta)\) changes it by the same error. Thus the measured \(z\) is \(a_0\) plus the orthogonal projection of (117) to six coordinates, up to \(o(1)\) at bounded fluctuations. The resulting covariance is still (117) independently in each coordinate. The rotation of each rescaled nonzero spatial coefficient makes an \(o(1)\) change. Gaussian tightness at these finitely many coordinates removes the bounded-fluctuation restriction. The statements do not require that frames chosen at different patch centres vary continuously.

We spell out the conversion to heat kernels. For \(\lambda>0\) use the Gaussian transition of mean \(q y\) and variance \((1-q^2)/(2\lambda)\), \(q=e^{-\lambda v}\). Its kernel times \(\exp(\lambda((y')^2-y^2)/2)\) is exactly \(K_v^\lambda\). Thus the semigroup follows by Gaussian convolution and the endpoint exponentials cancel in a cycle. The trace at \(v\) is \(1/(1-q)\) by integrating the transition density on its diagonal. In a cycle of total length one with gaps \(t_j\), normalized product density is the law of the periodic solution
\[
 y_{j+1}=e^{-\lambda t_j}y_j+\epsilon_j,\qquad
  \epsilon_j\text{ independent centered normal of variance }
                      (1-e^{-2\lambda t_j})/(2\lambda).
\]
The Jacobian is constant and the periodic solution is unique by the contraction around the cycle. Composing two arcs of lengths \(s,1-s\), the independent noises on the arcs have the same stated variance formula by telescoping. Solving the two linear equations gives the covariance
\[
              \frac{e^{-\lambda s}+e^{-\lambda(1-s)}}
                         {2\lambda(1-e^{-\lambda})}
                 \quad (0\le s\le1),
\]
whose Fourier coefficients by integration are exactly (118). This proves the oscillator product rule and the requisite kernel properties, including the small-time approximate identity by the same Gaussian formula on compact sets.

For one coordinate of (117), integrate the common shift \(a_0\) with Lebesgue measure. This yields the product of free kernels on the cycle times \((2\pi)^{1/2}\). To see it, the increments around the ordered times have covariance \(\operatorname{diag}(t_j)-(t_i t_j)_{ij}\), by (117) and Parseval applied to the arc indicators with their means removed. This is the covariance of independent normals of variances \(t_j\) conditioned to have sum zero, by orthogonal projection before rescaling. Integrating the additive shift makes the first value Lebesgue independently of these increments. The density for the remaining increments is the product of the free kernels divided by the density \((2\pi)^{-1/2}\) of their sum at zero. The statement for a single time also follows directly. In six coordinates this cancels \((2\pi)^{-3}\) in (116). The oscillator factors cost the reciprocal of \({\cal Z}_P(1)\) for normalization. These computations establish (114) and (101), including the coefficient, by the truncation and tail bounds above.


### VIII.7 · Counting every copy

**PROVED** Fix \(P,J\). Choose \(f(z,y)=f_0(z)h(y)\), with \(f_0\) smooth radial of compact support and \(\int f_0^2=1\), and \(0\le h\le1\) smooth, compactly supported and not identically zero. Write \(B_X(f)\) for this measurement, \(d\nu=d\omega/H\) on \(\Omega_J\), and
\[
  \alpha_X(v)=\|B_X(f)G^{v/2}\|_2^2,\quad
  L_v=\int |f|^2 K_v(z,y;z,y)\,dz\,dy,\quad
  m_X(v)=c_P(X)^v L_v,\quad
  F_k(v)=\operatorname{Tr}G^v/H .
\]
Here \(K_v(z,y;z,y)\) means its diagonal at \((z,y)\). We first show
\[
 \int_{\Omega_J} B_X(f)^*B_X(f)\,d\omega(X)
                         \ \le\ (1+o(1)) I .                       \tag{119}
\]
For any outcome of the spatial slice, at most one sign copy applies, and
\(\int |f|^2d\omega\le1+o(1)\) pointwise. Indeed all contributing centres are at quotient distance \(O(\delta)\) from that same output, which is regular with \(s_2\gg\delta\) if there is any such centre. Use the normal chart at the output, (112) and radiality. The rescaled radius is precisely the Euclidean normal radius in these coordinates. Integrating over all displacements in the support of \(f_0\) only enlarges the bound. This is uniform for fixed \(J,f\). For each input vector \(u\), take the \(L^2(d\omega)\) norm of the output of the kernels at a fixed end slice. The triangle inequality under integration against the common nonnegative slab measure bounds it by \((1+o(1))(G^w |u|)\) at that slice. Its squared norm costs \(\|G\|^{2w}=1+o(1)\) by (87). This proves (119). It holds with a fixed upper bound in place of one for any fixed compact cutoff on these coordinates, by enclosing its support in a ball and integrating the supremum there.

Consequently, for fixed \(v>0\),
\[
 \int\alpha_X(v)\,d\nu(X)\le(1+o(1)) F_k(v),\qquad
 \sup_{\Omega_J}|\alpha_X(1)-m_X(1)|\to0 .                         \tag{120}
\]
For the second assertion first use (103) at \(1-2w\) without (100), with the actual positive gaps and the uniform limit in VIII.6. To replace \(1-2w\) by one use the spectral expansion of \(\alpha_X\). Terms with eigenvalue of \(G\) at most \(H^{-5}\) cost at most
\(C H^{-5(1/2-2w)}\operatorname{Tr}G^{1/2}=o(1)\)
by (87) and the uniform operator bound on \(B_X(f)\). On the remaining terms the two powers are within a factor \(1+o(1)\) by \(w\log H=o(1)\). This proves (120).


For any fixed \(0<r_0<v<u_0<1,\ R>0\), the following integrated inequalities hold. Put \(\Delta_X(v)=\alpha_X(v)-m_X(v)\). Then
\[
 \begin{split}
  \int (-\Delta_X(v))_+\,d\nu&=o(1),\\
  \int\frac{\Delta_X(v)}{L_v}\,d\nu
  &\le e^{-(v-r_0)R}\int\frac{\alpha_X(r_0)}{L_{r_0}}\,d\nu+
       e^{(u_0-v)R}\frac{1-v}{1-u_0}
                         \int\frac{\Delta_X(u_0)}{L_{u_0}}\,d\nu+o(1).
 \end{split}                                                       \tag{121}
\]
At any sequence of patches satisfying (100), take a subsequence with \(V(X)\) convergent. Apply (102) with (114). The first inequality for the limits is \(\sum b_j^v\ge c^v\). For the second write
\[
       \sum b_j^v-c^v
          =\sum_{b_j>0} b_j^v\big[1-(b_j/c)^{1-v}\big].
\]
Bound \(b_j<e^{-R}\) by \(e^{-(v-r_0)R}b_j^{r_0}\). For larger \(b_j\), use \(b_j^v\le e^{(u_0-v)R}b_j^{u_0}\) and
\(1-z^{1-v}\le\frac{1-v}{1-u_0}(1-z^{1-u_0})\)
for \(0\le z\le1\) by concavity of \(1-e^{-t}\). These are the desired pointwise limiting inequalities.

Here is the passage to the varying patch spaces. Use smooth nonnegative compact cutoffs dominating the successive integer balls and integer-power grid exponents tending, for instance, to \(1/l\) for each integer \(l\ge1\). The integrals of the squared norms in (100) for each of these countably many tests are bounded by the extension of (119) and (87) for all sufficiently large \(k\) for that test. For any fixed positive measure tolerance impose large upper bounds with summable Markov costs smaller than that tolerance, imposing just the first \(j(k)\) conditions, where \(j(k)\to\infty\) sufficiently slowly that their bounds hold. Any sequence selected in the retained sets satisfies (100) eventually for each fixed test, and therefore for all tests by the domination after (100). Thus positive violations of the pointwise inequalities with any fixed slack tend to zero in measure. Otherwise choose the tolerance less than a positive lower bound for the measure of violations on a subsequence, and extract a violating sequence. This would contradict (102).

The \(m_X\)'s and \(\nu(\Omega_J)\) are bounded for fixed choices. For every \(v\in(0,1)\) the integrals of \(\alpha_X(v)\) are uniformly absolutely continuous in \(\nu\). In fact its spectral sum is log convex, so interpolate between the integrated bound at \(v/2\) and the uniform bound at one by (120) and Hölder. This gives a positive power of the measure of any subset. Thus convergence of violations in measure gives (121) after integration. This proof does not apply (100) at an exceptional centre by assumption.

The residual outside (119) matters too. Let \(c_k\ge1,\ c_k\to1\) bound its operator norm and set
\[
                R_k(v)=c_k F_k(v)-\int\alpha_X(v)\,d\nu .
\]
This \(R_k\) is a function of time in VIII.7, distinct from the cube remainder of VI. It is nonnegative **and log convex** since in a spectral basis of \(G\) the diagonal entries of \(c_k I-\int B_X(f)^*B_X(f)d\omega\) are nonnegative. From (120), \(R_k(1)=F_k(1)-\int m_X(1)d\nu+o(1)\). For \(0<v<1\), \(R_k(v)\) is bounded by a constant times a positive power of \(R_k(1)\) by interpolation with \(v/2\) and (87). This prevents discarding a region of small one-temperature mass but large shorter-time mass in the limiting argument.

**PROVED, saturation.** Pass along any locally uniformly convergent subsequence of \(F_k\), with limit \(F\). In the integrals first send \(k\to\infty\), then expand \(h\) monotonically to one, then \(J\to\infty\), then \(P\to\infty\). Limits of the model terms are explicit. At finite \(P\), \(L_v\) tends to \((2\pi v)^{-3}{\cal Z}_P(v)\) on removing the cutoff, by (114). Equation (113) now gives
\[
 \lim\int m_X(v)\,d\nu =
   C_* v^{-9/2} e^{v e_c}\, {\cal Z}_P(v)
                         \left(\frac{{\cal Z}(1)}{{\cal Z}_P(1)}\right)^v
\]
before \(P\to\infty\), and \({\cal F}(v)\) afterwards. At one the answer is \({\cal F}(1)\) even at finite \(P\). Consequently the residual tends to zero in these limits, also at \(v<1\) by the interpolation bound. Its smaller-time constants can be taken independent of \(P,J,h\) after taking the first upper limit, since \(c_k\to1\) for each fixed set of choices. These observations justify taking upper and lower limits in (121) if needed. With \(L_v^\infty=(2\pi v)^{-3}{\cal Z}(v)\), (121) gives
\[
 0\le\frac{F(v)-{\cal F}(v)}{L_v^\infty}
 \le e^{-(v-r_0)R}\frac{F(r_0)}{L_{r_0}^\infty}
    +e^{(u_0-v)R}\frac{1-v}{1-u_0}
                  \frac{F(u_0)-{\cal F}(u_0)}{L_{u_0}^\infty}.
\]
At fixed \(R\), let \(u_0\uparrow1\). The last term tends to zero **by the measured slope** (110). Then let \(R\to\infty\). This proves equality on the open interval and hence throughout the right half-plane by holomorphic uniqueness, using the convergent product on compact subsets and the real branch on the positive axis for the power. This proves (109) for the aligned cubes.

Finally for an arbitrary side as in VIII.4, if the depth in VI.6 is zero, use the bare calculation in the proof of (110). Otherwise choose the adjacent lower multiple of \(8L\) on the coarse grid. This changes the three spatial sides by \(o(D)\) each. At integer times the change in \(W/{\cal H}\) is \(o(1)\) by the pure derivative estimates used in (110) for (87). The normalizations agree to relative \(1+o(1)\) since the logarithmic radii differ by \(o(1)\). Rounding in time is harmless by the same derivative estimate. Subsequence compactness gives (109) with the stated uniformity.

**ARGUED** The choice of scale in this calculation came from the method question. A single observed matrix could be repeated in many hidden copies. The pressure of a cube alone could be changed by a vacuum energy invisible in a normalized measurement. A **derivative** of that same pressure, together with a multiplication test at one temperature, removes both ambiguities for the leading counting density. Neither argument discards a whole state on the basis of a relative rank error. Conversely, at this precision a bounded number of exceptional states is still invisible to (109).


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Only scalar counts and exponent relations for VIII. Neither the transfer comparison nor the Gaussian limiting argument was machine-checked. Files `scratch/CircleArithmetic.lean` and `scratch/CircleArithmeticReplay.log` (recovered source and repeat log, see XXV.3). The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.41 1.61 1.69. Command `~/.elan/bin/lean -j1 -M 4000 CircleArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.patchCounts' does not depend on any axioms
'R2456.measurePowers' does not depend on any axioms
'R2456.patchMargins' does not depend on any axioms
'R2456.halfProducts' depends on axioms: [propext]
```


## Experiment IX · the edge of the spectrum

**PROVED below given VI.1** Keep the family and cube of VIII.4. Then
\[
             \boxed{\ D\log\Lambda(D^3)= e_c+o(1).\ }              \tag{122}
\]
Here the vacuum energy is measured relative to \(p_k\) as in (87). The lower bound follows from (109), since
\(\|G\|^v\ge\operatorname{Tr}G^{2v}/\operatorname{Tr}G^v\).
Take the lower limit then let \(v\to\infty\), using \({\cal Z}(v)\to1\). An individual state of higher bulk weight would not violate (109), so the upper bound needs another test. We will prove that upper bound using only VI–VII and the local coordinates of VIII. No bound on the dimension of a hypothetical exceptional eigenspace is used.

### IX.1 · Testing a rare vacuum event in a periodic cube

**PROVED** Use first the aligned cubes of VIII.6. Write \(G=A^D\), \(g=\|G\|\in[1,C]\), and choose the unit positive Perron vector \(\psi\) of \(A\). A slab of scaled length \(s\), meaning \(sD\) integer steps, with an observation in it has vacuum probabilities given by \(\langle\psi,B\psi\rangle/g^s\) for the kernel \(B\) including the observation. These are consistent on extending the interval at either end since \(A\psi=g^{1/D}\psi\). They are ordinary positive probabilities, joint laws obtained with independent band draws given the fine field. Random observations refer to the sampled upper spatial slices of VII.1. We use the same normalized band width \(w\) as in VIII.6. Our first label \(i\) on such a slice is the fit (90), rounded as in VII.2. Let \(\mathbb E_{\rm vac}\) denote this vacuum law and \(\mathbb E_\circ\) the periodic cube law. The following two conclusions will be useful.

1. At normalized separation \(1/8\), the vacuum second moment of \(d_{\mathcal Q}(i,j)/\delta\) is bounded.
2. Let a score \(0\le e\le1\) depend on the data in two successive width-\(w\) bands with centres separated by \(w\), including \(i\) on the first. If
\[
       \sup_i W(D^4)\,\mathbb E_\circ
                  [\mathbf1_{\{\text{first label}=i\}} e]\to0,      \tag{123}
\]
then \(\mathbb E_{\rm vac}e\to0\).

Here all placements in the periodic estimates are on the same coarse time grid. For the second conclusion the two disjoint band interiors can share a boundary plane, by the radius slack in VII.1.

To prove the claims, put the two observations inside a slab of length \(1/4\) with the required separation, with centres on the coarse grid and strictly interior data. For each \(i\) let \(C_i\) be its kernel including the first-label indicator and the score. For claim 1 use for score the indicator of \(d_{\mathcal Q}(i,j)>a\delta\), \(a\ge1\). Replace \(C_i\) by \(D_i=(C_i+C_i^*)/2\), which leaves the vacuum expectation unchanged. In \(\|D_iD_l\|_2^2\) expand the four factors. Each term is an ordinary periodic integral of four scored slabs, in their indicated orientations. The phases of the observation planes are still on the grid under these reflections. Reflection reverses a band and preserves its observation probabilities. No requirement that a score be symmetric under exchange of its observations is needed. By the proof of (94) each term is bounded by
\[
       C e^{-c d_{\mathcal Q}(i,l)^2/\delta^2}
                 +C H e^{-c n^4\log x}.                            \tag{124}
\]
The same argument bounds it with the first term multiplied by \(e^{-c a^2}\) for claim 1, since a distant pair forces an error \(\ge a\delta/2\) somewhere. One can sum shells as in (94) over a fixed larger set of slices, with no independence between Gaussian coordinates. For claim 2 each term is in addition at most the supremum in (123), by dropping all scores except one and using translation or reflection. Applying the almost orthogonality bound of (88) to \(\sum D_i\), packing in \(l\) and \(g\ge1\) give the two claims. Specifically for claim 1 the tail is at most \(C e^{-c'a^2}\) plus a term polynomial in \(x\) times \(e^{-c'n^4\log x}\), which can be integrated to the diameter \(O(1/\delta)\). For claim 2 take a geometric mean with the bound (123) before summation. Thus we can compare vacuum probabilities even at patches of thermal probability of order \(1/H\).

### IX.2 · A local operator test sufficient for the upper edge

**PROVED** Fix \(R\ge1\). Cover the first label space by patches indexed by \(\ell\), centred at a maximal \(R\delta\)-separated set of its labels. Choose nonnegative cutoffs \(h_\ell\), supported within \(2R\delta\) of the centre, with \(\sum_\ell h_\ell(i)^2=1\) and
\[
            \sum_\ell|h_\ell(i)-h_\ell(j)|^2
                     \le C d_{\mathcal Q}(i,j)^2/(R\delta)^2 .
\]
Use the functions \((2-d_{\mathcal Q}(\cdot,\ell)/(R\delta))_+\) divided by their joint Euclidean norm. This norm is at least one, and only boundedly many functions are nonzero at either point by packing.

Suppose for every patch one can choose a finite collection of nonnegative Borel tests \(f_{\ell,a}\) on a spatial slice with \(\sum_a f_{\ell,a}^2\le1\). Write \(B(f)\) for the same band kernel as in VIII. Define the finite nonnegative symmetric matrix
\[
       M^\ell_{ab}=
           \|B(f_{\ell,a})\,G^{\,1/2-2w}\,B(f_{\ell,b})\|_2 .       \tag{125}
\]
Require the following two upper limits, uniformly in \(\ell\) at fixed \(R\), with \(U,U'\) successive observed slices at separation \(w\):
\[
 \begin{split}
     \|M^\ell\|_{\rm op}&\le e^{e_c/2}+o(1),\\
 W(D^4)\mathbb E_\circ\!\left[
   \mathbf1_{\{d_{\mathcal Q}(i,\ell)\le2R\delta\}}
       (1-\sum_a f_{\ell,a}(U) f_{\ell,a}(U'))\right]&=o(1).
 \end{split}                                                       \tag{126}
\]
The indicator uses the first label of \(U\). Then \(\limsup g\le e^{e_c}\).

Indeed at separation \(1/2+w\) the vacuum expectation of the scalar product of the two vectors \(h\) is at least \(1-C/R^2-o(1)\). At separation \(1/2\) this follows by the first claim in IX.1 applied to four successive increments and the triangle inequality. For the change by \(w\) one may use the same argument for a separation \(1/8+w\) on the final increment. The proof of claim 1 applies with exactly the same bound there, since the separations stay interior and on the grid. The four exterior and interior bands in the next step are at \(0,w,1/2,1/2+w\) in centre coordinates. In the term for \(\ell\) multiply by the dot products of the two \(f_\ell\) vectors at each end, going inwards. Each is between zero and one. The total loss in vacuum expectation is \(o(1)\). For detail, at the left end it is at most the expectation of
\[
          \sum_{\ell:\,d_{\mathcal Q}(i,\ell)\le2R\delta}
                  \big(1-\sum_a f_{\ell,a}(U) f_{\ell,a}(U')\big).
\]
This is bounded by a fixed packing constant. Restrict to any one first label, apply (126) for only the boundedly many patches in the sum, then apply (123) after rescaling. Reflection gives the same bound at the other end.

In bulk units the resulting expression is the sum over \(\ell,a,b\) of
\[
  \langle v_{\ell,a},
    B(f_{\ell,a})G^{1/2-2w}B(f_{\ell,b})\,v_{\ell,b}\rangle ,
 \qquad v_{\ell,a}=B(h_\ell f_{\ell,a})\psi ,
\]
divided by \(g^{1/2+2w}\) for the vacuum expectation. The function \(h_\ell\) here is applied to the first label. By the pointwise squared partition bound as in (119), \(\sum_{\ell,a}\|v_{\ell,a}\|^2\le g^{2w}\). The operator norm of each middle element is bounded by its Hilbert–Schmidt norm. Thus
\[
       g^{1/2+2w}\big(1-C/R^2-o(1)\big)
                     \le g^{2w}\sup_\ell\|M^\ell\|_{\rm op}.
\]
Each squared entry in (125) uses total time \(2(1/2-2w)+4w=1\) exactly. Send \(R\) to infinity after the sequence limit to prove the assertion. In particular no normalization of an operator by the probability of a rare event has entered this comparison.


### IX.3 · Preparing asymptotics uniform over patches

**PROVED** It suffices to show that on any sequence of patches there is a subsequence on which tests meet (126) with arbitrarily small fixed tolerance in the upper limits. Indeed minimize the sum of the second cost and the positive part of the first excess over all finite test collections, using an infimum, and take a worst patch at each stage. If that infimum tends to zero uniformly, choose tests within a further vanishing tolerance. The collections need not have bounded cardinality as the tolerance tends to zero.

If \(m(\ell)/\delta\to\infty\), the entire thermal cost in the second line of (126) tends to zero, by (93), (91) and the shell argument of (94). Use zero tests. Otherwise pass to \(m(\ell)=O(\delta)\). Choose signs and a log representative \(X_*\) for this centre with each column length at most \(\pi/2\). Thus the maximum column cross product is \(O(\delta)\), since the log vectors are uniformly bounded multiples of the signed imaginary parts. In particular for \(r_*=|X_*|\) we have \(r_* s_2(X_*)=O(\delta)\) by the singular value identity after (111). Extract subsequences where each of the two ratios \(r_*/\delta,\ s_2(X_*)/\delta\) has a limit in the extended nonnegative reals.

Here are some uniform facts needed to use the log chart away from the origin.

**Injectivity with fixed signs.** On an ordinary cube, or a spatial slice, fix the signs. We may use all logs of lengths \(\le\vartheta<\pi\) with the small radii for \(Y\) in V.3, VIII.6, respectively. Suppose there are two rooted representations. The based straight periods differ from their constant signed exponentials by \(O(n\rho)\), \(\rho=C n^7 h_x\). Thus the two log tuples differ by \(O(n\rho)\) by uniform Lipschitz continuity on the closed log ball. Propagating the rooted gauge along paths of length \(O(n)\) shows that it is within \(O(n\rho)\) of one at every vertex. At each step the two ungauged links differ by \(O(\rho)\), and conjugation by an individual unit link preserves the distance to one. Factor out the constant right multiplier as in V.4. The mean-zero gauge has sum norm \(O(n^3\rho)\), and rotating the tuple by that multiplier changes its logs by \(O(n\rho)\). In the scaled coordinates of V.3 both representations now lie within \(O(n^3\rho)=o(1/n)\) of the first constant chart centre. They are identical by the inverse-function ball there, and rooting fixes the constant. The spatial case uses smaller volume. For a fixed sign region with positive margin to \(\vartheta\), (115) holds by the identical derivative argument even for logs not tending to zero.

**Which signs to integrate.** Use the chosen spatial signs of the patch throughout. On retained fields contributing to the first-label event of (126), the true spatial periods are within \(o(1)\) of the patch's group tuple up to joint conjugation. This follows even deterministically from the last bound on \(d\) in VII.2 with \(\|Z_{\rm low}\|\le Cn^3 h_x\), and the straight-period error on the four-dimensional chart. The same holds on fields contributing to compactly supported tests below, by (115) or the straight periods in a spatial chart. Thus V.2–3 recover the four-dimensional chart with the selected spatial signs, with fixed margin to \(\vartheta\). In detail the signed spatial logs at the root have lengths at most \(\pi/2+o(1)\), and the proof of (52) and the subsequent averaging into constant links uses only Lipschitz bounds inside that margin. For time choose the sign putting the based temporal holonomy on the positive hemisphere, breaking ties arbitrarily. This partitions the integral. In coordinates the two domains on \(B_0\) each give \(|B_0|\le\pi/2\) up to a boundary strip of width \(O(n\rho)\). Its error vanishes in the patch integrals as justified below. No assumption about the measure of the spatial sign boundaries is needed.

**Tightness at the noise scale.** For the event in the second line of (126), the four-dimensional spatial constants \(X'\) are within \(O(\delta)\) of the orbit of \(X_*\), with tails tending uniformly to zero in bulk measure as the implied constant increases. Use the last shell argument for (94) and the fixed log charts, since signs can now be held fixed. For a compactly supported test below the same follows from (115), as in VIII.6: the spatial log output lies within a fixed number of units of \(\delta\) of the orbit by definition, the Gaussian constant mode has bounded variance after rescaling, and (93) pays for each shell. On a fixed such enlarged patch we may truncate
\(B_0^* I_{X'} B_0\le R_0^2\delta^2\)
with uniformly small tails, by reserving half the exponential in (89) and using the proof of (93). The spatial potential \(V(X')\) stays bounded. The Gaussian replacement argument of VIII.6 applies, with the determinant shift now retained. The ratio bound after (58) is uniform with the fixed margin. In particular all indicated normalized low coefficients are tight on these patches in bulk measure. The same estimates apply to several slices, including when two times coalesce.

**Scalar factor at a commuting limit.** Use \(C_i=c_i e,\ C_0=b e\) for a limiting commuting four-tuple with a unit color axis \(e\), and \(r=|c|\). If the spatial tuple is zero choose the time axis, with arbitrary axis when both vanish. All component lengths are \(\le\pi/2\). In the following product \(\alpha=0,1,-1\) denotes the three color shifts, and \(a\) ranges over the nonzero integer spatial vectors. Put
\[
 \begin{split}
 E(c)&=\frac1{\pi^2}\sum_{l\ne0}
                         \frac{1+2\cos(2l\cdot c)}{|l|^4}\le e_c,\\
 Z_{\ne0}(c,b)&=\prod_{a\ne0,\,\alpha}
               \left|1-e^{-|2\pi a+2\alpha c|+2\mathrm i\alpha b}\right|^{-2},\\
 D_0(r,b)&=\prod_{\alpha=\pm1}
              \frac{(2r)^2+(2b)^2}{2(\cosh(2r)-\cos(2\alpha b))}.
 \end{split}                                                       \tag{127}
\]
Take the value one for the removable ratio at \(r=b=0\). Before integrating \(B_0\), per sign choice, the unnormalized bulk density in \(dX'\,dB_0\), apart from the Gaussian probability of the observations, is asymptotic to
\[
  c_0(2\pi)^{-9/2}\delta^{-9}
   \exp\{E(c)+4r-V(X')-2 B_0^* I_{X'}B_0/\delta^2\}
                      Z_{\ne0}(c,b)D_0(r,b).                       \tag{128}
\]
The potential in this formula uses the actual variables. Continuous bounded factors are written at the limiting tuple, meaning convergence along every convergent choice of the truncated variables.

Indeed use the computation before (116) with the three shifted determinants (58). Convergence of a commuting approximation in V.5 to the displayed tuple is enough, by the Lipschitz estimate in the last paragraph of V.5. Factor the shifted determinants by (60). Including all spatial frequencies in the sum of \(f\)'s, the extensive subtraction gives \(E(c)\) by the absolutely summable Fourier coefficients in the proof of (82), now multiplied by phases \(e^{2\mathrm i\alpha l\cdot c}\). Excluding the spatial zero from that sum adds \(\sum_\alpha |2\alpha c|=4r\) in the limit. The remaining nonzero spatial product is \(Z_{\ne0}\) by the separation and exponential summability of V.7. At spatial zero the product over temporal frequencies **except** zero, divided by \(n^2\), tends in a charged color to
\(2(\cosh(2r)-\cos(2\alpha b))/((2r)^2+(2b)^2)\).
This is the factorization of V.7 with the omitted denominator and the indicated scaling. The limit is continuous at the origin by the quadratic Taylor terms. Neutral color gives one. Inverting gives \(D_0\). This proves (128) including its absolute scalar.


### IX.4 · Rotation insertions and three local spaces

**PROVED, a Gaussian identity.** For one real coordinate write
\(\widehat K_v^\lambda=e^{-\lambda v/2}K_v^\lambda\)
with (114) at \(\lambda>0\), and use the free kernel at zero. This is the oscillator with its ordinary ground energy. Use products on equal-frequency real subspaces. Let \(\Omega\) be skew, with eigenvalues \(\mathrm i\theta_j,\ |\theta_j|\le\pi\), acting on such a subspace of dimension \(m\). In a cycle of length one put rotation \(R=\exp\Omega\) at closing. After going to a periodic frame, tests invariant under the one-parameter rotations have the following integral. Use the mean \(a_0\in\mathbb R^m\) with measure
\[
 (2\pi)^{-m/2}
     e^{-(\lambda^2|a_0|^2+|\Omega a_0|^2)/2}\,da_0
   \prod_{j=1}^m
      \left(\frac{\lambda^2+\theta_j^2}
       {2(\cosh\lambda-\cos\theta_j)}\right)^{1/2}.                \tag{129}
\]
Add independent centered Gaussian waves at temporal frequencies \(l\ne0\), with covariance eigenvalues
\((\lambda^2+(2\pi l+\theta_j)^2)^{-1}\)
in the complexified frame, using the real conjugation rule. This means that covariance between different observation times is the sum of these matrices times the corresponding time phases. There is no integration over zero frequencies a second time. For \(\lambda>0\), equivalently use all waves including zero in the normalized Gaussian and multiply by
\[
               e^{-m\lambda/2}/|\det(I-e^{-\lambda}R)| .
\]
With the shifted kernels \(K_v^\lambda\) omit \(e^{-m\lambda/2}\).

Here is a proof. For \(\lambda>0\) integrate the diagonal with the rotation by Gaussian convolution as after (118). The determinant comes from the transition density evaluated at the rotated point, by the linear substitution \(Rx-e^{-\lambda}x\). The negative log quadratic of the product density, before the rotation back to periodic coordinates, is the minimum of
\[
              \tfrac12\int_0^1 (|\dot y|^2+\lambda^2|y|^2)\,dt
\]
with the prescribed values at the observations and boundary rule \(y(t+1)=Ry(t)\). Indeed on each interval of length \(s\) the solution with ends \(a,b\) is the linear combination of \(\sinh(\lambda(s-t)),\sinh(\lambda t)\) with coefficients \(a,b\) divided by \(\sinh(\lambda s)\). Integration by parts gives the exponent in \(\widehat K_s^\lambda\), with zero cross term against variations vanishing at the ends. After \(y(t)=e^{t\Omega}z(t)\) the energy is diagonal in ordinary Fourier coefficients of \(z\), with the claimed precisions. To check that the inverse form really gives the covariance of the values, evaluation is bounded in this energy norm by Cauchy–Schwarz and summability of the inverse precisions. The minimum for a fixed list of evaluations is the inverse Gram form of their representing vectors as in (77), since the evaluations are independent by piecewise interpolation at distinct times. This proves the covariance assertion. Taking out the zero coefficients from the normalized Gaussian gives (129), since \(|1-e^{-\lambda+\mathrm i\theta}|^2=e^{-\lambda}2(\cosh\lambda-\cos\theta)\). Send \(\lambda\downarrow0\) for the free case, using at least one compactly supported position test in free variables. The kernels are dominated on a fixed time cycle by free kernels, by the interval minimum and \(\sinh(\lambda s)\ge\lambda s\) in the prefactor. In the mean description the nonzero modes have bounded variance, giving integrable Gaussian tails in the mean when a bounded position is required. The removable ratio in (129) is taken continuously. This proves the identity also there.

**PROVED, the common nonzero spatial modes.** In all three cases below retain \(0<|a|\le P\) and now use the **shifted** spatial transverse spaces. At each \(a\), for color \(\alpha\) use the two-dimensional complex subspace perpendicular to \(2\pi a+2\alpha c\), with frequency \(\lambda=|2\pi a+2\alpha c|\). Use real fields by pairing \((a,\alpha)\) with \((-a,-\alpha)\). This notation corresponds to a real Euclidean space with complexification the indicated wave spaces. The spatial projection of (115) tends to this projection, by the convergence of the spatial gradients on nonzero waves. The inverse-four-dimensional calculation of VIII.6 gives covariance on these components at temporal frequency \(l\) equal to
\[
                (|2\pi a+2\alpha c|^2+(2\pi l+2\alpha b)^2)^{-1}.
\]
Indeed a purely spatial polarization perpendicular to the shifted wave is automatically four-dimensionally transverse. There is no ordinary frequency omission here. When \(c=0\) one may keep the color axes fixed and diagonalize only for computing the covariance. The real rotation is the adjoint rotation through angle \(2b\) about \(e\), up to reversing the sign convention simultaneously on all components. By (129) and the full Gaussian normalization these are shifted oscillator kernels \(K_v^\lambda\) with the indicated closing rotation. Their trace product is exactly the retained part of \(Z_{\ne0}(c,b)\). There are two polarizations per complex wave and the conjugate pair contributes the determinant on its real plane. This accounts for the power two in (127). The part with \(|a|>P\) tends uniformly to one as \(P\to\infty\) by exponential summability.

The observed nonzero modes are the indicated projections of the coefficients in (115), after the same frame changes as for the constant tuple. Frames at finite cutoff can be taken from the chosen limiting axes and frequencies along the subsequence. In the case with one preferred axis use axes following the chosen central line of the patch, with its limiting spatial direction and length, or any converging such choices. The polarization vectors with fixed \(a\ne0\) can be taken continuously along the sequence by projecting and orthonormalizing a basis at the limit. All fluctuations of the scaled nonzero coefficients at the retained modes are tight. Mean and nonzero spatial coefficients have independent limiting Gaussian noise before frame choice, since the spatial Fourier blocks are distinct.

**PROVED, the spatial constants.** The following lists describe the remaining position coordinates, the allowed simultaneous rotations of **all** observed modes, and the scalar outside their heat kernels. Tests will be functions invariant under those rotations. Only the spatial slice is used to define them. Unless stated otherwise use compactly supported continuous tests of the indicated coordinates. We record the full case analysis because replacing a stabilizer by its generic value would not give an upper bound.

*Regular at resolution \(\delta\).* Suppose \(s_2(X_*)/\delta\to\infty\). Then \(r_*\to0\) by \(r_* s_2=O(\delta)\). Use the six normal coordinates and the observation of VIII.6. The scalar is \(e^{e_c-V_*}\), \(V_*=\lim V(X_*)\) after extraction. There is no residual rotation. Indeed the proof of (116) used only \(r_*\to0,\ s_2/\delta\to\infty,\ V(X_*)=O(1)\), all true here. The time log concentrates at zero and the six positions use the free kernel. Nonzero spatial modes have \(c=b=0\). Include the tail of \(Z_{\ne0}\) if only finitely many modes are observed.

*All spatial periods central to resolution \(\delta\).* Suppose \(r_*/\delta\) is bounded. Take the nine spatial log entries divided by \(\delta\) from the observed spatial chart, modulo the simultaneous \(SO(3)\) of colors. The nonzero spatial modes transform with them. The scalar outside the kernels is \(e^{e_c}\). To verify, write \(X'=\delta Y_0\) in (128). The spatial potential tends to zero on bounded sets. Take \(B_0=b e\) without restriction on direction, \(|B_0|\le\pi/2\). The time potential is \(2\sum_i|B_0\times(Y_0)_i|^2\). The shift \(c=0\) gives \(D_0(0,b)=\operatorname{sinc}^{-4} b\). The two temporal signs, \(c_0\) and \(dB_0\) in (128) combine to give rotation probability
\[
                dR=2c_0\operatorname{sinc}^2 b\,dB_0
\]
times \(\operatorname{sinc}^{-2} b\). This Haar formula follows from the hemisphere parametrization of unit quaternions. The remaining power \(\operatorname{sinc}^{-6} b\), the time potential and \((2\pi)^{-9/2}dY_0\) are precisely (129) for three color vectors with \(\lambda=0\) and generator \(2B_0\times\,\cdot\,\). On the nonzero temporal waves at spatial zero the spatial components are all transverse in the limit, giving the covariance of (129). The observed spatial log increment in (115) has this covariance since \(J_i\to I\). Thus the remaining nine positions use free kernels with the same closing rotation, integrated with Haar. The temporal sign boundary strip has vanishing integral since all these factors are bounded on bounded means and on the closed hemisphere. This case includes the vicinity of an exactly central configuration.

*One spatial color axis at resolution \(\delta\).* Suppose \(r_*/\delta\to\infty\) and \(s_2(X_*)/\delta\) stays bounded. By singular value decomposition write the rank-one part of \(X_*\) as \(e_* c_*^T\) with \(|e_*|=1,\ r_1=|c_*|\asymp r_*\), remainder \(O(\delta)\). After a rotation and subsequence take \(e_*\) fixed, \(c_*/r_1\to u\) unit, \(c_*\to c,\ r=|c|\), allowing \(r=0\). Put \(u_*=c_*/r_1\). Near this orbit use the exact coordinates
\[
       X'= e(c_*+\delta z)^T+\delta Y_1,\qquad
       e=X'u_*/|X'u_*|,\quad e^T Y_1=0,\quad Y_1u_*=0 .            \tag{130}
\]
The measurement uses the same expression for the observed spatial log. These are three longitudinal coordinates \(z\) and four coordinates of \(Y_1\) in \(e^\perp\otimes u_*^\perp\). Align \(e\) with the chosen axis by a rotation, keeping simultaneous rotations about the axis as the residual \(SO(2)\). Fix bases in \(u_*^\perp\) converging to one in \(u^\perp\). The formulas define Borel tests on the slice, set to zero when the chart fails or the denominator is zero. On bounded positions the latter denominator is at least \(r_1/2\) eventually.

The law of (130) has scalar \(e^{E(c)+4r}\) multiplying the free kernels of \(z\), the **unshifted** kernels \(\widehat K_v^{2r}\) on \(Y_1\), and the common shifted kernels of the nonzero spatial modes, with a closing \(SO(2)\) rotation integrated in Haar probability. To prove this, ordinary polar coordinates of \(X'u_*\), then the other two columns in that spatial frame, give
\[
       dX'=(r_1+\delta z\cdot u_*)^2\delta^7
                                         d\Omega(e)\,dz\,dY_1 .
\]
Write \(B_0=b e+(\delta/r_1)\eta,\ \eta\in e^\perp\). Then
\(dB_0=(\delta/r_1)^2 db\,d^2\eta\).
The truncations after (126) on a bounded position set give bounded \(\eta\) up to Gaussian tails, since the column \(X'u_*\) alone controls this component. The two potentials in (128) converge to
\[
            2r^2|Y_1|^2,\qquad 2 b^2|Y_1|^2+2|\eta|^2 .
\]
For the first, the leading cross products are the exterior products of the longitudinal spatial row with the perpendicular rows. The latter are perpendicular to \(u_*\), so the squared norm sum divided by \(\delta^2\) tends to \(r^2|Y_1|^2\). The remaining products are \(O(\delta)\) after division by \(\delta\). For the second the two leading terms in \(B_0\times X'/\delta\) involve \(Y_1\) and \(u_*\) respectively and are orthogonal. The errors are \(O(\delta/r_1)\) on bounded sets.

The spatial rotation integral over \(e\) costs \(4\pi\) since the tests rotate with the frame. Integration over \(\eta\) costs \(\pi/2\). Both time signs contribute, with the boundary strip harmless by the \(db\) integral and the Gaussian tails. The scalar in the measure on \(db\,dz\,dY_1\) left from these operations is
\[
            2c_0(2\pi)^{-9/2}4\pi(\pi/2)
                         =(2\pi)^{-7/2}/\pi .
\]
Thus \(b\) gives the uniform probability \(db/\pi\) for the rotations by \(2b\) about the axis. The factor \(D_0(r,b)\) is exactly (129)'s correction for two real rotation planes of frequency \(2r\), with trivial rotation on the three free coordinates. Their mean precision is given by the displayed potentials. At spatial frequency zero and nonzero temporal index, the components in the \(e\) direction are spatially transverse, and in the two charged colors the components with spatial polarization in \(u^\perp\) are transverse. Thus the covariance is (129)'s covariance by the same symbol limit as in VIII.6, including the case \(r=0\). The projection removing the two other spatial components here comes from (130), not from dropping two oscillators. In fact a perturbation \(\delta D\) of \(X'\) of bounded scaled size changes the observed longitudinal coordinates by \(e^T D+o(1)\) and the four transverse coordinates by \(\Pi_{e^\perp}D\Pi_{u_*^\perp}+o(1)\) in the aligned frame. Normalize the first column in (130): its change of axis is \((\delta/r_1)\Pi_{e^\perp}D u_*+O((\delta/r_1)^2)\). Rotating back subtracts exactly this tilt times the large longitudinal row to first order, and rotates bounded transverse coordinates by \(o(1)\). This also shows that the retained nonzero modes only undergo a vanishing additional rotation up to the residual \(SO(2)\). This proves the last case.

In these calculations a compact position support maps to distance \(O(\delta)\) from the selected orbit. Conversely on the first-label event in (126) the measured coordinates in the appropriate chart are tight in bulk measure, by the localization preceding (127), (115), and either the regular slice, division by \(\delta\) or (130). For two adjacent observations the distance of the two coordinate lists modulo the stated rotations tends to zero in this same restricted measure. Indeed the covariance sums for the fixed spatial modes have uniformly summable \(O(1/l^2)\) tails, so their differences at separation \(w\to0\) tend to zero in second moment in a common four-dimensional frame. The chart errors tend to zero on bounded scaled sets, by (115) and the alignment arguments above. The constants of the two slices before these fluctuations are the same. These statements justify using compactly supported tests and also limits of anti-podal pairs of observation times coalescing within each pair. They concern the **same** upper law in a periodic cube.


### IX.5 · Recovering the operator bound from the thermal test

**PROVED** For each of the three limits let \({\cal U}\) be its real Euclidean position space with the finitely many additional nonzero modes, and \(\mathcal K\) the residual compact group acting on it (possibly trivial). Denote the product kernel specified there by \(Q_s\), without its outside scalar \(c_*\) (in this paragraph \(c_*\) denotes that positive scalar). Kernels commute with the group. The averaged kernel
\[
              L(y,y')=\int_{\mathcal K} Q_{1/2}(y,Ry')\,dR
\]
is nonnegative, symmetric, and continuous and descends to the orbit variables separately. On \(L^2({\cal U})\), the group average is an orthogonal projection by Haar invariance and the triangle inequality. The free convolution is a contraction by integration of translates. The shifted oscillator kernel is unitarily equivalent to the Gaussian transition on its invariant probability with density proportional to \(e^{-\lambda y^2}\), by the endpoint transformation following (118). This transition is a contraction by Jensen and invariance (variance \(1/(2\lambda)\) is preserved). Thus in all three cases
\[
                 \sqrt{c_*}\,\|L\|_{\rm op}\le e^{e_c/2}.           \tag{131}
\]
In the third case the four unshifted oscillators contribute \(e^{-2r}\) at time \(1/2\), cancelling the \(e^{2r}\) in the square root of the scalar. Then use \(E(c)\le e_c\). This is where the normalization at spatial zero is necessary.

For any fixed finite collection of nonnegative compact invariant tests with sum of squares at most one, realize them using the slice rule of the applicable case. Each squared entry in (125) is a bulk trace of four bands with labels \(a,b,b,a\), with the two occurrences of each label adjacent cyclically. The two gaps between distinct pairs tend to \(1/2\). In the limit the observations at each pair coincide. The preceding computation therefore bounds its upper limit by
\[
 (1+\epsilon_P)c_*\int_{{\cal U}^2}
            f_a(y)^2 f_b(y')^2 L(y,y')^2\,dy\,dy',
                  \qquad \epsilon_P\to0 .                         \tag{132}
\]
To check the square, before integration the product is
\(Q_{1/2}(y,y')Q_{1/2}(y',R y)\)
with the closing rotation. Rotations accumulated at intermediate times are removed simultaneously on all coordinates by test invariance. Bound the tail product in (127) by \(1+\epsilon_P\) and use positivity. Averaging the closing rotation makes the second factor \(L(y',y)\); averaging also a rotation of the integration variable \(y'\) makes the first \(L(y,y')\), since all other factors are invariant. This gives (132), including in a singular orbit case.

Choose a ball so large that, on the first-label event of (126), the limiting upper bulk cost of either adjacent observation outside that ball or its chart is arbitrarily small, using IX.4. Cover the ball in the orbit metric by finitely many balls of radius \(\epsilon\), and take nonnegative continuous invariant functions supported within twice these radii, with squared sum one on the ball and at most one elsewhere. For example normalize the radial tents by the maximum of their joint norm and a positive lower bound on the ball. The second line of (126) now follows to arbitrarily small tolerance for fixed such functions by the adjacent observation estimate. This construction also works if the limiting restriction has zero measure.

For clarity, the matrix with entries equal to the square roots of the integrals in (132) (before the common factor) has norm at most \(\|L\|_{\rm op}+o_\epsilon(1)\) for this fixed ball and fixed mode list. Write \(d_a^2=\int f_a^2\), dropping zero tests. The functions \(\psi_a=f_a^2/d_a\) define a contraction from Euclidean coefficient space into \(L^2({\cal U})\), since pointwise Schwarz with weights \(f_a^2\) gives
\[
     \int|\sum_a t_a\psi_a|^{{2}}\le\sum_a |t_a|^2 .
\]
The entry of the compression by these functions is \(d_a d_b\) times a weighted mean of \(L\), whereas the square root in question is \(d_a d_b\) times the root mean square. Both means are between the minimum and maximum of \(L\) on the two supports. Separate invariance and uniform continuity on the fixed enlarged ball bound their difference by a modulus tending to zero. The resulting error matrix has norm at most that modulus times \(\sum d_a^2\), bounded by the modulus times the volume of the enlarged ball. This proves the claim. Entrywise domination of nonnegative matrices bounds their operator norms, by testing on absolute values.

Take \(P\) large first, then the ball, then small \(\epsilon\), all fixed before taking the upper limit along the extracted sequence. This proves (126) to arbitrary tolerance by (131)–(132). The selection argument at the start of IX.3 and IX.2 complete the proof of (122) at the aligned sides. For general sides the upper bound follows by per-site monotonicity on the adjacent smaller aligned cube as in VII.4, since its side is \(D(1-o(1))\). At depth zero use (62), (82) and (85) directly. This completes (122).

### IX.6 · A fine counting consequence

**PROVED** For every electric character \(\chi\) on this same sequence of fine cubes, taking spatial momenta together, the following is vague convergence on \([0,\infty)\):
\[
 \frac1{{\cal H}}\sum_{j\ {\rm in}\ \chi}\delta_{D E_j}
 \ \longrightarrow\
 \frac{C_*}{8\,\Gamma(9/2)}
  \sum_{\{l_{a,s}\}}
  \left(y-\sum_{a\ne0,\,1\le s\le6} 2\pi|a|\,l_{a,s}\right)_+^{7/2}
                   dy .                                           \tag{133}
\]
Use finitely supported occupation arrays as in (64), this time without a momentum constraint. For any \(v>0\), (97), (109) and (122) give the Laplace limit \(C_* v^{-9/2}{\cal Z}(v)/8\). Rounding costs \(o(1)\) after division by \({\cal H}\) by the smaller trace powers and the scalar power estimate, also for a sector by positivity. Expand the convergent product and apply the moment argument of V.8. This proves (133), including convergence of the rescaled count on bounded intervals. For **every** \(\eta>0\) the limit mass on \([0,\eta]\) is positive. Thus on each sequence of these shrinking physical sides there are diverging numbers of neutral and charged fine states of energy \(o(1/D)\) in lattice units, in the sense that one can choose a decreasing positive ceiling for \(DE_j\) tending to zero and still have counts tending to infinity. To choose it, apply the fixed-ceiling assertion at \(1/m\) with lower count \(m\) successively and use increasing starting indices.

**ARGUED** This is a much stricter small-size test than the pressure obstruction. The position of the actual vacuum is now fixed to \(o(1)\) in box units and every bounded band has a prediction including multiplicities to leading order. A purported uniform physical-box estimate that always removes the neutral population in this range would fail. The result does not say where the first charged or neutral level is on a growing physical torus, nor that any of the states in (133) have energies tending to zero in physical units. Division by a physical side tending to zero can reverse that conclusion.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Integer scale, band placement and dimension checks for IX only. In twoGaps, n denotes the half-period in steps. Files `scratch/EdgeArithmetic.lean` and `scratch/EdgeArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.35 1.61 1.68. Command `~/.elan/bin/lean -j1 -M 4000 EdgeArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.edgeScales' does not depend on any axioms
'R2456.edgeDims' does not depend on any axioms
'R2456.edgeCoeffs' does not depend on any axioms
'R2456.twoGaps' depends on axioms: [propext]
```


## Experiment X · recover a twist from a periodic probability

**ARGUED** The arithmetic papers repeatedly build a presentation in which the desired number can be read in two incompatible-looking ways, and pay for the comparison. Here we have a plausible value for a twisted integral from V, and good access only to an **untwisted** integral in VI. A way to stay in the latter is to take two copies of one positive square root. This uses the signs of kernels as well as their spectra.

### X.1 · Which direction of comparison?

**PROVED** Assume \(D\) even. Let \(\mu\) be the joint law of the two spatial slices at time zero and \(D/2\) in the periodic fine cube, and let \(J\) flip the second by one nontrivial centre seam \(C\). Denote the Hellinger affinity of two finite measures by
\({\sf A}(p,q)=\int\sqrt{dp\,dq}\), using densities against any common dominating measure. Then
\[
                   W_{01}/W={\sf A}(\mu,J\mu) .                    \tag{134}
\]
Use the seam normal to spatial axis one. In bulk units the density of \(\mu\) against the two Haar measures is \(G^{1/2}(s,t)^2/W\). The kernel of \(G^{1/2}\) is pointwise positive by the Wilson formula at integer time \(D/2\). Multiplying its values at \((s,t)\) and \((s,Ct)\) and integrating gives \(\operatorname{Tr}(G C)\), proving (134). One can independently randomize vertex gauges on the two slices without changing this formula, by separate invariance of the kernel.

Let \(\nu\) be the law of two whole bands of a blocked field in this **same periodic cube**, and let \(j\) mean the same flip on the second band, on every time layer. Suppose \(K_1,K_2\) are probability kernels, one per band, with \(K_2\) intertwining the flip on its band and slice. If
\[
       \|\,\mu-\nu (K_1\otimes K_2)\,\|_1\le\epsilon ,
\]
where the norm is total mass of the variation, then
\[
      W_{01}/W\ \ge\ {\sf A}(\nu,j\nu)-2\sqrt\epsilon .             \tag{135}
\]
Indeed a common probability kernel can only increase affinity. In the joint input-output law with input \(p+q\), condition on the output and use Cauchy–Schwarz on the two square roots. Then \(\|\sqrt p-\sqrt q\|_2\le\sqrt{\|p-q\|_1}\) and the triangle inequality for the inner product of two unit vectors give the error. The affinity on the right can be bounded below using any **submeasure** of \(\nu\) and its image.

**PROVED, target size.** It would suffice to obtain \(\epsilon=o(H^{-2})\) and an affinity \(\ge c/H\) on aligned cubes \(D=nL^{k-h}\) with \(h\to\infty,\ k\ge h\), for even \(n\) a multiple of \(L\) comparable to \(h^{1/32}\). Indeed (67), (87) give \(W\asymp H\). If the rank-two vanishing alternative of row 2437 holds along a cutoff subsequence, then in particular \(W_{01}\to0\) on that subsequence on every fixed physical cube (`library/cmtew-crux-gpt-6.3-astra.md` 169–182, 225 ff.). Fix one such \(n=n(h)\) for each integer \(h\). For each \(h\) separately take a cutoff in that subsequence so late that \(k\ge h\) and \(W_{01}<1/h\) at physical side \(n(h)/L^h>0\). This contradicts (135) on the resulting sequence. There is no exchange of an uncontrolled fixed-side error with the small-side limit. This is why even a lower bound with a small absolute constant at one special shape would matter.


### X.2 · The conditional laws actually available

**CITED, extra inputs.** Continue to use the unrefereed SA code at VI.1's revision as hypotheses, with the following additions for X. These are important. The estimate `FarObservablesSplitOverAStep` 9–19 is for specified responses and would not itself justify even one arbitrary slice test. Here is a route from other statements. I use the propositions in the cited files, including those written as definitions of the assertion to be proved, without certifying their proofs.

* Impose `ScoredTowerOfTheFlow` 8–15 and `StatesAlongTheFlowAreGrounds` 8–19 with `MomentsOfTheFlow` 10–15, 24–33, `FreeEnergyDefs` 15–19, 24–29. Take maxima of side and derivative floors, minima of the positive rate ceilings and, for fixed table, first the tower's response parameters, **then** the maximum of the floor for the tower and the floor for the second assertion at those parameters. This gives the joint predicate of `TowerAtTheParameters` 14–20 with the same expansion hypotheses. Include `MeansGivenAStateAreMeansOverItsCases` 10–31 (quantifiers also seen at `MeansGivenAStateAreMeansOverItsCasesProof` 371–392). For the individual step inputs below use the additional small-rate ceilings and large floors together in the same fashion. Conjoin as in VI.1 **before** the least-root construction. Thus the resulting family satisfies VI–IX as well. These arguments do not require changing the family as a function of band width or accuracy.
* Run the tower up to \(t=k-h\), at \(n\) as in X.1. At step \(j<t\) write \(m=nL^{t-j-1},\ X=x_j,\ R=\lceil X^{1/100}\rceil\), using \(R\) for a radius, not Lean's step setup. The input side is \(Lm\), output \(m\). The setup is on the parameters with both couplings as specified, is well posed and satisfies \(x_{j+1}\le1.01X\) for \(h\) sufficiently large. Use (67) with the bounded step estimate, `StepAtFixedParameters` 8–13, `FactorsOfAStep` 115–129, `StatesAlongTheFlowAreGroundsProof` 65–88. In particular \(R\) and the next range differ by at most one. The side hypotheses apply at every step because \(L\mid n,\ n\to\infty\).
* Use `StatesAlongTheChain` 28–54, 57–75, 82–106. The state at a level is a field, a set of sites and a label at each of those sites. We call these **marked states**. From one such state the forward draw is that of VII, with a further set of bad bonds picked by the product of the mark probabilities and their complements (`StatesOfAStep` 12–17, 26–31, 84–96). Omitting the marks sums to one at fixed fields and bases. Record by `StatesOfAStep` 35–73, `ClusterDefs` 11–27. The attached components use the fine support, bad-bond origins and sites in blocks over the coarse hot cut. Nearby labels, base choices and links are stored in the coarse state. This map can use connectivity over long distances. We do **not** assume it local. The new state depends only on the previous state and the new draw, hence the states are Markov. Measurability is as in `StatesAlongTheChainAreBorel` 8–9. They are standard Borel spaces (`EffectiveDensityOfAStep` 54–77, `ActionOfAStep` 46–81). The top field has the law of VI by dropping marks. By `StatesAlongTheFlowAreGrounds` 14–19, `ExpansionOfTheResponse` 101–104, almost surely the state has the hull property and strictly positive weight, and defines an admissible `hotCaseGround` for the previous step. In particular on a cold top the marked state is just the field with no support, by `EffectiveDensityOfAStep` 80–87. This last fact is needed only at the very top.

**CITED and PROVED, reversing one step.** Denote the upper marked state by \(v\). The conditional expectation given \(v\) of a bounded measurable function of the lower state is `caseMean`. This is exactly the bounded-test specialization of `MeansGivenAStateAreMeansOverItsCases` above, with \(s=j\), since `IsTowerAtParameters` holds at every required depth. The formula in `ResponseOfAStep` 25–55 inserts stored links and labels, integrates the others and divides by the total case weight. The denominator is positive and finite on the live states in use by `FactorsOfAStep` 90–94 and `StatesOfAStep` 98–107. Indeed a strictly positive real conversion from the extended nonnegative number implies the latter is finite. Hence every bounded test satisfies `CaseIntegrable` by domination by the same nonnegative integrand. This identifies regular conditional probabilities simultaneously outside one null set, by taking a countable generating algebra.

For **gauge-invariant** functions of the lower state this law also has the following representation.

1. Given the ground \(G_v\) determined by \(v\), draw a configuration of occupied supports from `gibbsLaw ∅`.
2. In its resulting chart setting \(s\), draw the free coordinates with density proportional to
\[
                \prod_b p_{\rm cut}(|\eta_b|)\,\exp[-s.{\rm potential}(\eta)] .
                                                                      \tag{136}
\]
3. Read the field, support and labels of that setting. For general tests on which one first averages **all** lower vertex gauges, apply that average to the readout.

This follows from `CaseMeanIsAMeanOfTheGas` 9–25, `FunctionsOfTheCases` 10–23, `ResponseInASetting` 10–11, 26 and `FromSimilarityCarriesTheInfiniteLatticeProof` 204–207. In particular an invariant test independent of the auxiliary bad set and bases satisfies the stated invariance even under the larger group of all vertex changes. Positive finite chart normalization and admissibility are specified in `ConfigurationsOfTheGasAreSettings` 9–13 and `MassOfASetting` 9–15. The use of (136) here is on states of positive case weight. We need no value of a conditional probability on an inadmissible top.

**PROVED, passing to averaged tests at every step.** Let \(P_j\) average independent vertex gauges, including their action on labels, and \(B_j\) denote the conditional kernel from level \(j+1\) to \(j\). Then
\[
                         P_{j+1} B_j P_j=B_j P_j                  \tag{137}
\]
almost surely. To check, the law at the bottom is invariant. If the lower law is invariant, lift any upper gauge to the block-constant lower gauge. In the forward draw the base choices are unchanged, path endpoints transform by the appropriate block gauges, and the bond mark probabilities are unchanged. The latter is the content of `ImageStateKeepsTheGaugeProof` 237–242 with `FramesUnderGaugesAndTranslations` 10–18 and the frame bound used there (take these covariance inputs, as well as the kernel covariance, as SA hypotheses). Its `ColdChainFits` is the cold-chain parameter condition used in VI.2, `FramesOfAStep` 8–11. The hot sites are unchanged by conjugation. The records transform by the upper label action, `ImageStateKeepsTheGaugeProof` 40–88, `ActionOfAStep` 27–43. In particular a lower label in a stored block is on an attached component, since it is within \(4R+O(L)<10R\) of such a component. Every other lower label within one site of it is also stored. This is why the action using the stored label set agrees there with the full action. Thus the joint law is invariant under that simultaneous transformation. This proves upper invariance and the induction. For a test averaged by \(P_j\), the joint identity gives invariance of the conditional mean under each fixed upper gauge almost surely. Integrate over those gauges to get (137). All the label actions use only data and gauges within one site by `EffectiveDensityOfAStep` 66–76. They can be coupled identically on coincident data and independently on separated bands.

Consequently in the conditional law of the two bottom slices given the marked top we may use the successive kernels \(B_j P_j\), finishing with ordinary gauge-averaged slice readout. The state marginals along the way are unchanged, so all null-set qualifications remain valid. In fact insert (137) successively starting at the bottom, using that averaging all bottom vertices induces just the two independent slice averages. This leaves the unconditional fine law in (134) unchanged. This argument avoids identifying the unaveraged tree coordinates with a Haar sample.


### X.3 · A one-step comparison for arbitrary measurable sets

**PROVED given X.2 and the SA statements cited below.** Use sup distance between sites on the upper torus and write \(U^{+s}\) for its closed \(s\)-neighborhood. Lower data over \(U\) consist of all links based in its centered blocks, and all support indicators and any labels there. Upper data at a site include all outgoing links, support indicator and any label. Let \(w=\lfloor\sqrt m\rfloor\). Consider one or two sets \(U_i\) of upper sites with mutual distance \(>10w\) for two. Let \(v,v_i\) be live admissible upper states as in X.2 for this same step and side, agreeing pairwise \(v=v_i\) on \(U_i^{+w}\). Then the law on the indicated lower sets from **one** draw of \(B_jP_j\) at \(v\) differs in variation norm from that obtained from **independent** draws at the \(v_i\) by at most
\[
                           C\exp[-c(\log m)^2].                    \tag{138}
\]
Here and in this proof kernels can be restricted to a common full-measure set of upper states. In particular this is not a correlation bound just for two specified observables. One test of the joint outcome is allowed. Constants may depend on the fixed table. No lower bound on the probability of the agreeing data is required.

**Proof, scales.** From (67), \(X\asymp h+t-j,\ \log m\le C X,\ m\ge c X^{1/32}\). Take
\[
               l=\lceil X^{1/80}+(\log m)^2\rceil .
\]
Then \(R=o(l),\ l=O(X^2),\ l\le C m^{2/5}\), and \(w/l\) exceeds any fixed multiple of \((\log m)^2\) eventually. These comparisons are uniform in the step. A fixed polynomial in \(m,X\) times \(e^{-c l}\) is bounded by \(C'e^{-c'(\log m)^2}\). The use of two different widths is convenient when \(m\) is exponentially large in \(X\).

**CITED, the discrete part with continuous marks.** The following are the precise ingredients used for the first draw of X.2.

* A coordinate \(i\) of the gas is a possible free support (a nonempty connected combination of bad bonds and label sites) with nonempty upper core \(D_i\). The core consists of blocks meeting the lower \(4R\)-neighborhood of its sites. Its value is vacant or a record of internal links, labels and bases, restricted to allowed values and with its activity in the reference measure. Distinct occupancies require site separation \(>10R\) on the lower lattice, ensuring disjoint cores since \(L=o(R)\). See `ClusterDefs` 19–20, `FreeClassesOfAStep` 14–30 and `GasOfASetting` 83–103, 160–221. The weight for a compatible list is the setting mass in (136). It is positive and finite by X.2. For fixed ground all the spaces and weights here are measurable by the definitions and `AllowedStatesAreBorel` 8–11, `WeightOfTheGasIsBorel` 9–12.
* By `ColumnsOfTheGas` 16–23, 39–45, the single-coordinate conditional law has occupied probability at most \(z_i\), the `clusterWeight` of `FreeClassesOfAStep` 20–24 at \(T.{\rm gasRate}\), also when any specified other coordinates are required to be vacant. By `ClassesAreCountedAtTheParameters` 9–16 (`FromSimilarityCarriesTheInfiniteLatticeProof` 180–181),
\[
              \sum_{i:\,p\in D_i} z_i |D_i|^4
                          e^{2a\,\operatorname{diam}D_i}\le e^{-bX},
           \qquad a=T.{\rm rt}>0,\quad b=8T.{\rm gasRate}>0 .       \tag{139}
\]
Indeed the gas supports are a subset of those counted, without multiplicity. These inputs use the whole ground, including records at arbitrarily large attached components.
* At a site \(p\) where the upper states agree in a box of radius \(N+O(R+1)\), \(N=o(m),\ R=o(N)\), the grounds agree in the sense of `GasOfASetting` 280–286. Take the implicit collar large enough. The mark at \(p\) is read directly, and the cut is the \(2R_{\rm next}\)-neighborhood of the hot set, whose plaquette tests and lump blocks have fixed range at fixed table (`StatesOfAStep` 12–13, `LumpsOnATorus` 29–48). Equivalently use `GroundsOfAgreeingStates` 9–19 and `AZeroFactorKillsTheState` 8–12. Then every spin with core in the box of radius \(N-R.{\rm frameReach}-1\) in the notation of `TwoGroundsShareAGas` 9–18 is shared, including its **reference measure**. Here the subtracted reach is \(\lfloor R/2^{11}\rfloor\). Use empty held sets and `SharedGasOfTwoGrounds` 10–37. On the same grid at the same center the identifications are literally by equal supports and records. Indeed `ClassesOfTwoGrounds` 15–30 equates all bad and label sites in the box, which contains the parent of every such site on either side. The core is then identical and all entries of both records are in it. Thus overlapping boxes induce consistent identifications. This step pays for the dependence of the allowed spin space itself on the field.
* On admissible configurations, log weight is a sum of block activities by `MassOfASetting` 9–15 and `SumOfTheDensities` 10–14. Each activity changes by \(O(e^{-cs})\) between settings agreeing in a box of radius \(s\gg R,\ s=o(m)\) away from their frames, by `LocalityOfTheDensities` 11–31, 35–47. That agreement means equality of upper fields, free-bond indicators, nonfree link values, support and labels, and base offsets there. By `GasOfASetting` 24–47, 117–158, 194–199, it holds when the upper data and the occupied cores meeting a slightly enlarged box agree. A core stores links with both endpoints over that core. At other nonfree links one uses the stored upper-state record or the trivial field. The last substitution of `field 0` changes only free links. Thus this assertion does not presume that inserting a spin leaves the **density** unchanged away from it.

**PROVED, coupling the gas.** First condition all spins of core diameter \(>l\) vacant, in each law. The variation error is at most \(2m^4 e^{-bX-2al}\) in each by (139), the occupancy bound and a union bound. This conditioned law exists since all-vacant has positive weight and the vacant reference atoms have positive mass. It is exactly the gas with those spins held vacant, by the product reference measure. Only the remaining spins occur below.

Give every core a distinguished site \(p_i\in D_i\) by a common deterministic order. Pair all coordinates with \(p_i\in U_\alpha^{+3w/4}\) to the corresponding coordinates of the copy at \(v_\alpha\). This is a bijection there by the shared gas assertion applied with \(N\), for example, \(\lfloor w/8\rfloor\). The two paired lists are disjoint. Couple the whole gas and the product of the copy gases, starting with their prescribed marginals. Repeatedly pick a uniform paired index and update it in both by a maximal coupling of the two conditional distributions. When no indices are paired there is nothing to update. Marginals are preserved, including independence **within** the product law. The coupling uses the common density minimum and independent residuals, so can be made measurable. No mixing-time claim for this sampler is needed.

For a paired spin with \(p_i\) at least \(20l\) inside its pairing region, the mismatch probability on updating it is bounded by
\[
 2 z_i\,{\bf1}_{\{\text{some other mismatch with }
                                  d(p_i,p_{i'})\le 12l\}}
                        + C z_i m^4 e^{-c l}.                      \tag{140}
\]
The crude bound \(2z_i\) always holds. Without such a mismatch, compatibility upon insertion is identical, since all conflicting cores have centers within \(2l+O(R+1)\). For an allowed occupied value compare the ratio of its weight to that of the vacant value in the two systems. In the sum of block activities within \(4l\) of \(p_i\), compare separately the two systems before and after insertion. In each comparison the data agree out to radius at least \(l\) around the block. Outside that ball compare before and after **within** each system. Since the core is within \(l\) of \(p_i\), the same locality bound applies there. Thus the log ratios differ by at most \(\eta=Cm^4 e^{-cl}\), uniformly in the value and external configurations. Reference measures agree. To normalize, both conditional laws have a vacant atom of reference mass one and an occupied part given by those ratios. After normalization occupied densities are within factors \(e^{\pm 2\eta}\), and the discrepancy of the vacant masses is bounded by the integrated absolute difference of the occupied parts. This proves (140).

Average the coupling over its first \(s\) update times, then take a subsequence as \(s\to\infty\) along which all mismatch probabilities have limits \(d_i\), finitely many for fixed lattice. Since only the selected coordinate changes, the time average of each mismatch equals the time average of its conditional mismatch on updating it up to the number of pairs divided by \(s\), by telescoping. Thus \(d_i/z_i\le2\) everywhere and (140) gives in the interior
\[
 \frac{d_i}{z_i}\le C m^4 e^{-cl}
       + C(1+l)^4 e^{-bX}
                   \sup_{d(p_i,p_{i'})\le12l} \frac{d_{i'}}{z_{i'}} .
\]
Use (139) at all possible distinguished sites. The coefficient is eventually at most \(1/2\) since \(l=O(X^2)\). Iteration into the collar for \(p_i\in U_\alpha^{+w/2}\) gives \(d_i\le C z_i(m^4 e^{-cl}+e^{-cw/l})\). Sum using (139) again. For arbitrarily small additional error an actual finite average coupling therefore matches all those spins except with probability bounded by (138). This argument does not take weak limits of equality events. On a match the chart settings agree away from frames in \(U_\alpha^{+w/3}\), by the diameter bound. Their frames agree there as well by `FrameReadsItsBox` 9–18, since the frame reads only the upper field within the stated reach.


**CITED and PROVED, coupling the continuous variables.** Use `ConvexityOfASetting` 9–13, 22–33, `SettingsOfAStep` 103–120, 125–127, `ConvexMeasureOfASetting` 9–27, `ConvexMeasuresOnBalls` 32–44. For the potential of (136), equivalently the part potential at one, take its smooth extension on the coordinate product as provided there. On the open product of balls its one-bond gradients are bounded by \(CX\), the convexity parameter in those statements is \(m_*=X T.{\rm lam}/8>0\), and the kernel of second derivative bounds has off-diagonal row sums with weight \(e^{a d}\) at most \(C m_*\). Here \(d\) is sup distance of parent blocks. The gradient bound in each unit direction is exactly the partial differential bound since the extension agrees locally. The same assertions hold for the independent product with the sum of the two potentials, setting cross kernels to zero. On the union of the two index lists still use the distance of parent blocks on the same torus. This is a pseudometric, which is all that is required. In particular the extra cross terms in the standing constraint of `ConvexMeasuresOnBalls` 40 are zero.

Apply `TwoLawsOnACommonPart` 7–31 to these two systems, on the successful matching event, with common indices the free bonds over the union of \(U_\alpha^{+w/5}\), mapped into the corresponding copy. Use \(Z\) the free bonds over \(U_\alpha^{+3}\) for all \(\alpha\) together. Only the original system and the list of common indices are used to define these sets, and the embeddings preserve all the relevant distances. Test any measurable function of these coordinates bounded in absolute value by one. In the comparison take \(c_{\rm aux}=2m_*\), \(C_1=C X\), oscillation at most two. For the common-gradient difference after extending coordinates by zero use \(B=C X\) everywhere, improved to \(e^{-c w}\) within \(w/10\) of the indicated sets \(U_\alpha\), by `GradientsOfTwoSettings` 13–31. Indeed there is a box of radius \(\lfloor w/30\rfloor\) at each such bond where the settings agree in the full sense of `DensitiesOfASetting` 60–82, and the coordinates agree there after extension. This radius is much larger than \(R\). The gradient in the common variables of a potential extended by zero is exactly its corresponding partial gradient. Cross-copy potentials add zero derivative there.

The last sum in `TwoLawsOnACommonPart` 31 is therefore bounded by \({\rm poly}(m,X)e^{-cw}\). In its first two sums, `restrictedGradBound` is \(C_1+c_{\rm aux}\rho\) off the common image and \(\rho\) times the sum of the second derivative kernel to sites outside it on the image (`LawsOnProductsOfBalls` 241–243), \(\rho=T.{\rm threshold}/64\). For indices in a given copy only the kernel **within** that copy contributes to the latter sum. For the former, an outside index in a *different* copy can have zero distance to \(Z\) in the pseudometric just described. Thus, for this application make the following adjustment to the product pseudometric. Use the path metric of the disjoint tori joined by edges of length zero between all pairs of **common-image locations in different copies at the same location only if both are common**, and by edges of length equal to torus distance between every pair of common-image sites in different copies. In other words take the complete graph within each copy with the original distances and allow passage between copies exactly via the two common subsets, at the projected distance. This dominates projected distance by the triangle inequality and equals it within each copy and between common indices. If just one copy has common indices, drop the other copy altogether. The adjustment preserves the standing and row conditions. Every outside bond in a different copy from a test bond is now at distance at least \(w/5-O(1)\) from it, by the separation. In the same copy and in the single system the same bound holds by the common collar. For a term on the image, the sum of the distance from a test bond and the distance to a missing bond is at least \(w/5-O(1)\). Use the weighted row bound. Both sums are again bounded by \({\rm poly}(m,X)e^{-cw}\). The assertion also holds with no common free indices, since then the readout on the required sites is already determined and equal.

By `SettingsOfAStep` 41–58, with matching fixed data the lower field on the target sets uses just these free coordinates. Indeed the axial gauges in a block use tree bonds, which are outside the free chart bonds. Alternatively use equality of fields from equal near coordinates (`FromSimilarityCarriesTheInfiniteLatticeProof` 208). The additional local gauge average in (137) uses only the one-site enlargement and independent gauges, and hence also preserves the comparison. Thus for each matched pair of spin configurations and any measurable joint test we have the needed bound. Integrate it against the coupling, paying twice the failure probability and the cost of conditioning out the large cores. This proves (138).

### X.4 · Two channels through arbitrarily many levels

**PROVED given X.2–3.** In (135) one can take the two bands to be all upper links based within time distance \(C\sqrt n\) of \(0,n/2\), respectively, and
\[
                         \epsilon\le C'e^{-c(\log n)^2}.           \tag{141}
\]
Start with two fine spatial slices. At each step project their current bands to parent blocks, then take the \(w\)-neighborhood, rounding outwards. The times remain centered since \(n\) is even. If the incoming width is \(b\), the outgoing width is at most \(b/L+2+w\). Induction gives widths at most \(C\sqrt m\) at every upper side \(m\), with \(C\) fixed since \(L^{-1/2}<1\). Thus all separations exceed \(10w\) eventually. For \(t=0\) read the slices directly.

For clarity, the two stochastic maps at a single step can be made as follows. At the specified band of the upper marked state, draw a full upper state from its actual conditional law given this restricted state. Then use \(B_jP_j\) and restrict the output to the desired lower band. Such conditional laws exist on these finite products and sums of standard Borel spaces. Under the true upper law the completions agree on their respective data and stay in the full-measure set in (138) almost surely. Draw the two completions separately. Equation (138) compares the joint projected output at almost every original full state with the product of the two maps. The bound also applies after integrating over any conditional distribution occurring in the true reversed chain almost surely. Compose the maps. To see the error add, telescope by replacing the **lowest** step first, then the one just above it, and so on. Below a replaced step only the projected bands are needed, and the kernels already composed contract variation. Above that step the true chain is still used. Thus the error, integrated over the top, is at most
\(\sum_{i\ge0} C e^{-c(\log(nL^i))^2}\le C'e^{-c'(\log n)^2}\).
This also proves comparison of the joint law **including** the whole marked top, by (137).

On cold top fields the projected marks can simply be filled in as empty. For the others pay twice the probability, exponentially small in \(x=x_t\) by (71) and the lower bound below (73). Thus, including the unmarked top, the true law with bottom gauges averaged is within the displayed error of the law using a product of two probability maps of the field bands. In particular each individual conditional law of an averaged bottom slice **given just its own top field band** has integrated variation distance at most this error from the corresponding map. Replace both maps by those actual individual conditional laws, multiplying the error by at most three. The integrated-variation statement follows by disintegration, or by taking the supremum over a countable algebra of tests on the output space and choosing an approximately maximizing index measurably.

These last kernels can be made equivariant under a flat spatial seam flip. Choose the seam between centered upper blocks and recursively use its pullback to the boundaries between their child blocks, down to the bottom. Every path used for a bond has the corresponding sign. The transport from block center to chosen base within the block has sign one in this convention. Thus the conditional coupling of VII.5 gives simultaneous invariance under those flips of the unmarked top and bottom, also after bottom gauge averaging. Any change of the bottom seam location is a vertex gauge in this law. Conditional distributions then intertwine almost surely. Averaging each kernel with its simultaneous transform gives an everywhere equivariant version without changing the integrated bound. Integrate out the top and use the unchanged bottom marginal to obtain (141). In particular \(\sqrt\epsilon=o(1/H)\). No twisted version of the flow was used.


### X.5 · A submeasure on the stopped torus

**PROVED given VI.1.** On (69) let \(\mu_t\) denote the actual law of the stopped field. We construct probability laws \(Q_b\) on the **entire field**, indexed by \(-1\le b\le1\), such that for every sufficiently small fixed \(\varepsilon>0\) there are submeasures \(Q_b^*\le Q_b\) with \(Q_b^*(1)\ge1-\varepsilon\) and
\[
                 \int_{-1}^{1} Q_b^*\,\frac{db}{2}
                              \ \le\ C_\varepsilon H\mu_t .        \tag{142}
\]
Here \(Q_b^*(1)\) denotes total mass and \(H=x^{3/2}\log x\). The choice of \(b\) will let a periodic Gaussian law have order-one overlap with its partially flipped version. It is essential to integrate \(b\) or to pack many separated choices.

Use a unit imaginary quaternion \({\bf i}\), the flat background \(A_b\) with constant links
\[
   (A_b)_0=\exp({\bf i} b/n),\quad
   (A_b)_1=\exp({\bf i}\pi/(2n)),\quad (A_b)_2=(A_b)_3=1 .
\]
Put \(\delta=x^{-1/2},\ V=n^4\). Take a real centered Gaussian \(Y\) on **all** Lie algebra links with covariance \(\delta^2 S_b\), where in covariant Fourier waves the four diagonal entries of \(S_b\) are precisely \(s_{t,i}(p)\) of (77). Use the ordinary neutral waves and the two conjugate charged shifts by \(\pm(2b,\pi,0,0)/n\), with the real pairing convention. At the neutral zero only use \(n^2 I\). Then apply an independent Haar vertex gauge to \(\exp(Y) A_b\) linkwise to get \(Q_b\). The inclusion of longitudinal noise is deliberate. Projection onto the complement of the infinitesimal gauges gives the required transverse covariance, and the unprojected law has no divergence constraint across a cut.

Use the submeasure retaining just
\[
         \|Y\|\le \rho=n^3\delta\sqrt{\log x},\qquad
         |\langle Y,h_0\rangle|\le M n\delta ,                     \tag{143}
\]
where \(h_0\) is the unit array of constant temporal links in color \({\bf i}\). By (78) and its proof, \(c I\le S_b\le C n^2 I\), uniformly. Thus the expected squared norm is \(O(V n^2\delta^2)\) and the last scalar has variance \(n^2\delta^2\). Choose \(M\) fixed large enough, then \(x\) large enough to have the required mass, without renormalizing. Every such field is cold up to its gauge and obeys (74) with an enlarged constant **if** \(\|d_{A_b}Y\|^2\le C V\delta^2\log x\). Include this last condition in (143). It costs \(o(1)\) since \(\omega(p)s_{t,i}(p)\le C\). Indeed the linear curl approximation has error \(O(\rho^2)\) in norm and \(O(\rho)\) bounds each face error. The summed smooth correction of (70) is then \(o(1)\) by VI.2. With \(K_b\) the Hessian of (72) at \(A_b\),
\[
       x{\cal A}_t(\exp(Y)A_b)
                =\tfrac x2 \langle Y,K_bY\rangle+o(1)              \tag{144}
\]
uniformly by VI.2, since \(x\rho^3=o(1)\). The transverse Hessian is as in (77), with zero cost on the four remaining neutral constants by (75).

Here are details of the density comparison including the stabilizer. Let \(D_b v=v_x-\operatorname{Ad}((A_b)_i)v_{x+\widehat i}\) on imaginary vertex fields. Its kernel is the constant \({\bf i}\)-line. Denote by \(\Delta_b=D_b^*D_b\) the three-color Laplacian. All nonzero singular values of \(D_b\) are at least \(c/n\) by the shifts. Use \(E_b=(\operatorname{ran}D_b)^\perp\) on all links, \(P_b\) its orthogonal projection. Its dimension is \(9V+1\).

Suppose a field has representations, after removing the first gauge, of the form
\[
                  e^{Y'}A_{b'}=g\cdot(e^Y A_b)
\]
with both (143). Then
\[
     g_x=\exp(v_x)h,\quad h\in\{\exp({\bf i}s)\},\quad
     v\perp{\rm const}\,{\bf i},\qquad
         \|v\|\le C n\rho,\qquad n|b-b'|\le C\rho.                \tag{145}
\]
In fact view \(g_x\) as a real quaternion and apply the linear difference
\(g_x-(A_{b'})_i g_{x+\widehat i}(A_b)_i^{-1}\).
Its norm in the sum metric is at most \(2\rho\). On the complex plane of \(1,{\bf i}\) the shift is \((b'-b)/n\) in time. On the other plane there is a spatial shift \(\pi/n\). All waves except the constant on the first plane therefore have singular values at least \(c/n\), since \(|b-b'|\le2\). The constant projection has norm \((1-o(1))\sqrt V\), which gives the last bound. Normalizing its mean to unit length changes the sum distance by at most another \(C n\rho\) (use the reverse triangle inequality). Choose \(h\) on the unit circle minimizing total squared geodesic distance. The chord bounds put it and all entries in the small normal neighborhood, and differentiation along the circle gives the stated perpendicularity of the translated logs.

Taking logs of links after removing \(A_{b'}\) on the right gives
\[
      Y'=\operatorname{Ad}h\,Y+D_b v+
                      (b-b') n h_0+O_2(n^2\rho^2).               \tag{146}
\]
Indeed the constant link quotient has temporal log \({\bf i}(b-b')/n\), hence sum norm \(n|b-b'|\). The remaining linear terms are those of the product. A quadratic error in sum norm is bounded by a constant times the squared sum norm by bounded incidence. Projecting on \(h_0\) gives \(|b-b'|\le (2M+o(1))\delta\), since \(n^2\rho^2=o(n\delta)\). In particular at any point of the field space the set of contributing \(b\)'s has length \(O_M(\delta)\).

For fixed \(b\), evaluate the density at a field in the image of (143), and by invariance use representative \(e^Y A_b\). For a Haar vertex rotation in the density integral use (145) with \(b'=b\). One may use forward rotations since inverses have the same law. The Haar volume element on this tube is bounded for integration from above by
\[
                 C c_0^V \sqrt V\,ds\,dv,\quad h=e^{{\bf i}s}
\]
on \(0\le s\le 2\pi,\ \|v\|\le Cn\rho\), using Euclidean volume on the perpendicular space. Indeed at zero the angular column has length \(\sqrt V\) and is orthogonal to the remaining isometric columns. After scaling that column to unit length the operator change is \(O(n\rho)\) by smoothness at each vertex. Thus the log Jacobian change is \(O(Vn\rho)=o(1)\). These charts cover by (145) and overcounting is harmless. Each log link Jacobian in the density is the inverse of \(c_0\operatorname{sinc}^2(|Y'_e|)\), giving \(c_0^{-4V}e^{O(\rho^2)}\) overall. On the contributing set we can replace \(Y'\) in the Gaussian by \(\operatorname{Ad}h\,Y+D_bv\) with exponent error \(O(x n^2\rho^3)=o(1)\), since both norms are \(O(\rho)\) by (146) and \(S_b^{-1}\) is bounded. Extend this last Gaussian integral in \(v\) to the entire perpendicular space. Constant \(h\) commutes with the background and preserves the Gaussian. Integrating a normalized Gaussian along the gauge image gives the marginal on \(E_b\), with the change of variables factor \((\det{}'\Delta_b)^{-1/2}\).

Writing \(S_E=P_b S_b P_b|_{E_b}\), we have therefore proved
\[
 \frac{dQ_b^*}{dU}\le
    C c_0^{-3V}\sqrt V\,(\det{}'\Delta_b)^{-1/2}
      (2\pi/x)^{-(9V+1)/2}(\det S_E)^{-1/2}
                             e^{-x{\cal A}_t(U)} .                 \tag{147}
\]
Here \(dU\) is probability Haar on links. The inverse on the nonconstant transverse waves is \(K_b\) by (77), including charged waves at ordinary index zero, as their shifted wave is nonzero. On the four neutral constants the added exponent is nonpositive and can be dropped. We used (144) and the null gauge directions. All determinants are real determinants with the complexified multiplicities.

By (78)–(79) on all shifted waves, including neutral zero via \(H_t(0)=0\),
\[
 (\det S_E)^{1/2}=n^4(\det{}'\Delta_b)^{-3/2}
                        \exp(V b_t^H+O(1/n)),\qquad
       \log\det{}'\Delta_b=3VI+2\log n+O(1).
\]
The last identity follows by the smoothing proof after (58), since both charged shifts have a spatial half-period. Hence the factor \(\sqrt V n^{-4}\) in (147) cancels the \(n^2\) in this determinant. By (70), (81)–(82), the bound is \(C\delta^{-1}H\,d\mu_t/dU\). The length bound following (146) proves (142). In particular the continuous choice of a temporal holonomy gives back exactly the missing order of magnitude even though the spatial holonomy is constrained.


### X.6 · Flipping just one of the two bands

**PROVED** Write \(R_*\) for restriction to the two bands of X.4. Uniformly in \(b,n,t\) in X.5 as \(x\to\infty\),
\[
                 {\sf A}(R_*Q_b,j R_*Q_b)\ \ge c_*>0 .             \tag{148}
\]
It is crucial to compare the marginals. Performing a sharp, piecewise color rotation on all links and bounding the energy cost at the new interfaces would charge an area of ultraviolet modes.

**Proof, the linear operation to compare.** By a deterministic vertex gauge put the spatial background on the seam of axis one with value \({\bf i}\), and the time background on a seam outside both bands, say a quarter period before the first band. This uses parallel transport in the cut box. The subsequent independent Haar gauges absorb this change, with \(Y\) rotated by the adjoint at each link origin. In these frames neutral noise is periodic. Charged noise, in the real plane perpendicular to \({\bf i}\), is antiperiodic in space coordinate one and has a rotation by \(2b\) around the time circle. This is just the shifted Fourier expansion of X.5 in the new frames, by multiplying the ordinary waves by the background transport. Choose the center seam for \(j\) in the same place. In the second band the negative of its spatial seam value can be taken back to \({\bf i}\) by constant conjugation by a unit imaginary \({\bf j}\perp{\bf i}\). All other background links there are one. The endpoint gauges can absorb this constant on the entire vertex set incident to the second band, disjoint from that incident to the first. Thus \(j R_*Q_b\) is obtained by the **same** map and independent Haar randomization as \(R_*Q_b\) after the linear transformation \(J_*\) which conjugates noise by \({\bf j}\) on the second band only. This changes the neutral sign and reflects the charged plane there. By the contraction used in (135), it suffices to compare the two Gaussian restrictions, with the scalar \(\delta\) dropped.

**PROVED, a covariance estimate.** Work in one link direction and one spatial frequency \(\xi\), on either the neutral or charged sector just specified. The function \(s_{t,i}\) is even separately in every argument by (77), so one may use real spatial wave pairs, or complexify without changing squared Hilbert–Schmidt norms. In the charged plane the common antiperiodic spatial basis can be kept fixed. Reflection reverses the sign of the temporal rotation. Define
\[
    d_\xi=\left(n^{-2}+4\sum_{i=1}^3\sin^2(\xi_i/2)\right)^{1/2},
                 \qquad N_\xi=n d_\xi .
\]
Use the time coordinate in the cut box. Let \(C\) be the covariance on the two time intervals \(I_1,I_2\) from this spatial wave and direction, and \(C'=J_* C J_*^*\). These are positive definite. We claim, with uniform constants,
\[
    C'\asymp C,\qquad
     \| C^{-1/2}(C'-C) C^{-1/2}\|_{\rm HS}
                                  \ \le C_1 N_\xi^{-4}.            \tag{149}
\]

By (77)–(78), the inverse of the full time covariance is comparable in quadratic form to
\[
         {\cal E}(u)=\sum_s\big(|\nabla u(s)|^2+d_\xi^2|u(s)|^2\big),
\]
with the proper rotation at the time seam. This includes neutral spatial zero by our prescription at joint zero. The inverse of a covariance restricted to a set is the minimum of the full inverse form over extensions, by completing the square. Multiply an extension by smooth cutoffs that are one on the respective \(I_i\), supported in disjoint neighborhoods of the centers of fixed small fractional width, away from the seam, with differences \(O(1/n)\). Apply the constant transformations on the respective pieces and add. This extends \(J_*\) on the restrictions and increases the energy by at most a constant factor by \(d_\xi\ge1/n\). Applying the same argument twice proves the form comparison.

For the norm bound let \(D=C'-C\). Use on each pair of the two enlarged intervals the **formula** for this difference on the corresponding pair of bands. These enlarged intervals can have radius \(n/16\), with a roundoff of one site. For \(r_1,r_2\in\{0,1\},\ r=r_1+r_2\), we have there
\[
          |\nabla_s^{r_1}\nabla_{s'}^{r_2} D(s,s')|
                       \le C n^{1-r} N_\xi^{\,r-6}.                \tag{150}
\]
Here use these formulas also one step beyond the cutoff supports. The first diagonal block is zero. For the mixed blocks the time separation modulo \(n\) is at least \(c n\). In the second diagonal block the **zero-winding kernel cancels**, as follows.

For \(\xi\ne0\), put \(S(\theta)=s_{t,i}(\xi,\theta)\) in temporal notation. Its derivatives through order five are bounded by \(C(d_\xi+|\theta|)^{-2-j}\) at order \(j\) on the centered circle by the estimates in the proof of (78). The Fourier coefficients at \(q\ne0\) of
\((e^{\mathrm i\theta}-1)^{r_1}(e^{-\mathrm i\theta}-1)^{r_2} S(\theta)\)
are at most \(C |q|^{-5}d_\xi^{r-6}\), by integrating the fifth derivative bound. Indeed a differentiated finite difference factor costs at most one lost power per derivative, and integrate \((d_\xi+|\theta|)^{r-7}\). On the shifted time grid the covariance with those differences is the sum of these coefficients at \(q=s-s'+ln\), \(l\in\mathbb Z\), with phase determined by \(l\) and the rotation, by absolute Fourier summability. The \(l=0\) term is scalar on the charged plane and independent of \(b\), so unchanged by simultaneous reflection at both ends. On neutral terms both signs cancel there too. All surviving terms have \(|q|\ge c n(1+|l|)\) in the respective blocks. Summation gives (150).

For \(\xi=0\) only the neutral mixed case needs attention. On the ordinary cyclic time index \(j\), set \(S_0=n^2\) at zero and use (77) otherwise, including the same \(r\) difference factors (so at zero take zero when \(r>0\)). The sum of absolute **fifth index differences** of this weighted sequence is at most \(C n^{2-r}\). Within a bounded distance of zero use the bound for the entries directly. Farther away integrate the fifth derivative over five mesh intervals, using \(C n^{2-r}(1+|j|)^{r-7}\) for each difference by the same derivative estimate. Use distance modulo \(n\) and periodicity near the opposite seam. In the discrete Fourier sum at \(|s-s'|\bmod n\) separated from zero by \(c n\) this costs only a bounded factor from the divisor \(|1-e^{2\pi\mathrm i(s-s')/n}|^5\). With the \(1/n\) in the sum this proves (150) since \(N_0=1\).

Multiply the extended entries by the corresponding two cutoffs to get a matrix \(\widetilde D\) on the full time circle. The cutoff factors preserve (150) by \(N_\xi\ge1\). If \(C_{\rm full}\) denotes the full covariance and \(R_I\) restriction, then \(C^{-1/2}R_I C_{\rm full}^{1/2}\) has orthonormal rows. Thus the norm in (149) is at most the Hilbert–Schmidt norm of \(C_{\rm full}^{-1/2}\widetilde D C_{\rm full}^{-1/2}\). Squaring, use the energy bound in each variable. Explicitly this costs at most a constant times the sum for the four derivative choices of
\[
       \sum_{s,s'} d_\xi^{\,4-2r}
             |\nabla_s^{r_1}\nabla_{s'}^{r_2}\widetilde D(s,s')|^2 .
\]
This follows from the tensor product of the two form bounds, or applying the first to columns and then the second to the rows of each difference array. Substitution of (150) gives \(C N_\xi^{-8}\). This proves (149).

Finally the eigenvalues \(\lambda\) of the full relative band covariance lie in a fixed compact subinterval of \((0,\infty)\), with
\[
                  \sum(\lambda-1)^2\le C \sum_\xi N_\xi^{-8}\le C'.
\]
The last sum includes all spatial waves with bounded multiplicities. Compare each centered spatial grid with \((1+|a|)^{-8}\) on the ordinary or half-shifted three-dimensional integer grid. Diagonalizing after whitening, the negative logarithm of Gaussian affinity is
\(\frac12\sum\log((1+\lambda)/(2\sqrt\lambda))\),
by the one-variable centered Gaussian integral. Its summands are bounded by a constant times \((\lambda-1)^2\) on the compact interval by Taylor expansion. This proves (148), uniformly even as the number of links in the two bands diverges.

**PROVED, combining.** Choose \(\varepsilon\) in (142) with \(2\sqrt\varepsilon<c_*/2\). The affinity of the restricted submeasures is still at least \(c_*/2\) by the square-root bound of X.1. For mixtures with the same mixing law the affinity is at least the mean affinity, by the common-kernel argument applied to forgetting the mixing variable. Projecting (142) and using monotonicity in each measure now give
\[
                    {\sf A}(\nu,j\nu)\ge \frac{c_*}{2 C_\varepsilon H}.
\]
In particular for the single electric bit, on the aligned cubes of X.1,
\[
                          \boxed{\quad W_{01}\asymp1 .\quad}        \tag{151}
\]
Use (141), (135), (87) for the lower bound and (96) for the upper. There was no inference from a small **relative** error in the leading trace to a positive lower bound for a subleading twisted trace.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Checked the indicated small integer comparisons for widths, dimensions and powers in X. These checks do not cover the probabilistic, gauge or analytic assertions. Files `scratch/BandArithmetic.lean` and `scratch/BandArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.87 1.67 1.60. Command `~/.elan/bin/lean -j1 -M 4000 BandArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.widthExponents' does not depend on any axioms
'R2456.gaugePower' does not depend on any axioms
'R2456.wavePower' does not depend on any axioms
'R2456.seamWindows' does not depend on any axioms
```


### X.7 · A decision at fixed physical sizes

**PROVED given VI.1 and X.2–3.** For the common family chosen there and \(a=L^{-k}\), on the **whole late tail**, for every \(0<\rho<R<\infty\) there is \(c(\rho,R)>0\) such that
\[
             W_B(\mathbf n)/W(\mathbf n)\ \ge c(\rho,R)
  \qquad \big(\rho\le a n_i\le R,\quad
          \operatorname{rank}_{\mathbb F_2}B=2\big).                \tag{152}
\]
Thus for these choices the second branch of row 2437 §10 holds, with the subsequence qualification removed. This gives no floor uniform as \(\rho\downarrow0\), no large-size rate tending to one, and makes no assertion of (152) for rank four.

**CITED and PROVED.** The needed implication from one disappearing rank-two twist to one disappearing edge is due to the lane, `library/cmtew-crux-gpt-6.3-astra.md` 30–64, 139–233, 530–541. I give a proof to specify which hypotheses have to be shared. First \(1\le W\le C_{\rho,R}\) on the compact range. Indeed choose a single sufficiently large fixed \(h\), a multiple \(n\) of \(8L\) comparable to \(h^{1/32}\), and \(r=nL^{-h}\le\rho\). Uniformly on all sufficiently late \(k\ge h\), \(W((r/a)^4)\le C h^{3/2}\log h\) by (66) for such choices. Otherwise a diagonal sequence with \(h\to\infty\) would violate (66), since \(\log(1/r)\sim h\log L\). Use the per-site monotonicity of VI.6 and \(W\ge1\). By star removal the absolute sums in the holomorphic interpolation after (98) are now bounded on compacta with \(D=1/a\). Formula (99) and the argument following it, without the division by \({\cal H}\), show that if \(W_B\to0\) at any sequence in a positive compact range along a cutoff subsequence then along **that subsequence** it vanishes uniformly on all such ranges. Pure first derivative bounds also allow changing a bounded number of sites in any lengths at cost \(O(a)\). All these bounds apply with stars deleted as well.

Suppose (152) fails. Pass to a subsequence and a fixed \(B\) with the vanishing just described. Keep any one nonzero edge. Take as time one of the other axes. Write \(B=(M,e)\), the spatial form and temporal star. Since \(M\ne0\) and the total rank is two, \(e\in\operatorname{im}M\). For example choose a basis of two vectors paired to one and a radical vector in space. If time pairs to one with the radical vector, it can first be made orthogonal to the paired plane and the total rank would be four. Thus \(e\cdot q=1\) implies \(Mq\ne0\) for the electric character \(q\).

We claim \(W_M\) vanishes too. Otherwise on a further subsequence let \(W_M(B_*,u)\ge c_0>0\), \(B_*\) a spatial box, \(u\) a time length, all in a positive compact range. In bulk units write \(A_M\) for the static transfer and \(b=\|A_M\|^u\). Then \(b\ge c_1>0\) uniformly since
\[
       W_M(B_*,u)\le \|A_M\|^{u-\lfloor u/2\rfloor}
                            W_M(B_*,\lfloor u/2\rfloor)
\]
and the latter trace is bounded. If the norm exceeds one the claim about \(b\) is immediate. Thus the trace at \(u\) in its own vacuum units is bounded above by some \(A<\infty\). Take the same bounds allowing \(c_0/2\) and a slightly enlarged range of physical sides. Choose an integer \(H'>2A\). Round the spatial periods **up** to multiples of a fixed power of two larger than \(H'\). The derivative observation keeps \(W_M\ge c_0/2\) eventually. It suffices to contradict vanishing of \(W_B\) on these rounded boxes.

For \(Mq\ne0\) choose \((Mq)_i=1\). The compensated unit shift along \(i\) translates the field one site and flips the \(j\)-links at \(x_i=0,\ x_j=n_j-1\) when \(M_{ij}=1\). This moves the displaced plaquette stacks back, preserves Haar, commutes with the transfer and electric flips on gauge-invariant states and preserves the positive vacuum. The last assertion follows by simplicity, and parallel flip planes agree on invariant states by a slab gauge. After \(n_i\) shifts the compensations comprise the full corresponding flip planes, hence give \(-1\) on \(q\). Any phase on this space has order greater than \(H'\), since its \(n_i\)-th power is \(-1\).

Conjugate \(A_M^u/b\) by multiplication by its normalized positive vacuum to a reversible Markov operator in the vacuum probability. Diagonalize the shift on a nonzero eigenvalue space of character \(q\). For a normalized complex eigenfunction \(z\) with Markov eigenvalue \(v\), the functions \(|z|\exp(i l\arg z)\), zero at zero, \(1\le l\le H'\), are orthonormal by their different phases. Each radial map is \(l\)-Lipschitz by the polar distance formula and \(|w^l-1|\le l|w-1|\) on the unit circle. The Dirichlet form is half the mean squared difference on a Markov pair. Therefore their Rayleigh quotients are at least \(1-l^2(1-v)\). The trace bound gives \(v\le1-\eta\), where \(\eta=(H'-A)/\sum_{l=1}^{H'}l^2>0\). This argument is uniform over all odd slots.

Consequently
\[
       W_B(B_*,mu)\ge b^m[1-2A(1-\eta)^{m-1}]
\]
on the rounded boxes, by keeping the vacuum and subtracting twice the odd weight. A sufficiently large **fixed** integer \(m\) contradicts vanishing. This proves the claim about \(M\). It still contains the retained edge and is of rank two. Delete the star at the remaining outside vertex in the same way. Thus the single-edge trace vanishes on every positive compact range on the original subsequence. Permute axes, then take the diagonal of X.1. This contradicts (151) and proves (152).

**ARGUED** On shrinking sides the electric sectors can agree to leading order because the trace diverges. On *any* fixed physical range the mechanism in which the whole electric spectrum, including the neutral vacuum, is exactly repeated in every character in a limit would cost a vanishing twist. That particular obstruction is now excluded under the cited hypotheses. Identical repetitions of a **neutral** state alone would survive this test.


## Experiment XI · make a light state pay to cross the box

**ARGUED** In X the observation was chosen by a symmetry. The problem with using this as a template for finding a gap is that a missed light vector can have *all* the symmetries of the vacuum. Here I let the vector choose two events of its own. I measure the square root of a **joint probability**, with no choice of a preferred observable on the fine field. Then I try to move from one event to the other through a sequence of intermediate probability laws. One can use positive affinities in place of pointwise lower bounds on the kernels. Even a comparison good only on large subsets of each intermediate law will do.

**PROVED below, conditional on VI.1 and X.2–3.** On the actual Wilson cubes
\[
   D=nL^{k-h},\qquad 16L\mid n,\quad n\asymp h^{1/32},\qquad
   k\ge h\longrightarrow\infty ,
\]
put \(x=x_{k-h}\), \(\delta=x^{-1/2}\) and \(r=aD=nL^{-h}\). Let \(E_1\) be the first strictly positive energy of the full transfer in lattice units, and \(E_\chi\) the lowest energy in a nontrivial electric character \(\chi\). Then, with constants independent of \(h,k\) for fixed comparison constants on \(n\),
\[
       \boxed{\displaystyle
        e^{-C\sqrt x}\ \le\ D E_1\ \le\ D E_\chi\
                                   \le e^{-c\sqrt x}.}              \tag{153}
\]
The upper bound makes use of the local thermal norms in IX. The lower bound uses the two-band comparison but does not require VIII or IX. By (67) the exponent scale is \(\sqrt{\log(1/r)}\). Thus in physical units the lower bound **diverges** as the sides shrink along this family. The very small box gap in units of the inverse side and the very large gap in physical units are compatible.

### XI.1 · A positive-kernel test

**PROVED** Use probability Haar on the fine spatial slice. Put \(K=(T/\lambda)^{D/2}\), \(N=\operatorname{Tr}K^2=N_D\). These are vacuum units, \(\|K\|=1\). The opposite-slice law of (134) is \(K(y,z)^2\,dy\,dz/N\). Its marginal has density \(r_0(y)^2/N\), where \(r_0(y)=\|K(y,\cdot)\|_2\). Write \(R(y)=\|K^{1/2}(y,\cdot)\|_2\). We have
\[
   r_0\le R,\qquad K(y,z)\le R(y)R(z),\qquad
     \int R^2=N_{D/2}\asymp H,\qquad N\asymp H,\quad H=x^{3/2}\log x .
\]
The first two follow by contraction and Schwarz on the half kernel. Use (87) for the last assertions. Kernels are real and positive at the integer times used.

Let \(v\) be the largest subleading eigenvalue of \(K\). Suppose \(1-v\le 1/16\), since otherwise the lower bound in (153) is immediate. Take a real eigenfunction, orthogonal to the strictly positive top, and let \(f_+,f_-\) be its positive and negative parts **each separately normalized to norm one**. Both are nonzero. Then
\[
   \langle f_\pm,K f_\pm\rangle\ge v,\qquad
   \|f_\pm-K f_\pm\|\le\sqrt{1-v},\qquad
   \langle f_+,K^s f_-\rangle\le s\sqrt{1-v}
                       \quad(s\text{ a positive integer}).        \tag{154}
\]
Pair the eigenequation with the unnormalized parts and use pointwise positivity of \(K\) for the cross term. For the norm use \((1-z)^2\le1-z\) on the unit interval and operator positivity. Telescope and use disjoint support for the last assertion. This costs nothing depending on the imbalance of the two parts.

Define \(a_0=1/(4\sqrt{N_{D/2}})\) and \(E_\pm=\{f_\pm\ge a_0 R\}\). The \(L^2\) norm of \(f_\pm\) off its set is at most \(1/4\), so on the set it is at least \(3/4\). Thus \(\|1_{E_\pm}K f_\pm\|\ge1/2\). Pointwise \(|K f_\pm|\le r_0\), and consequently
\[
          \mu_1(E_\pm)\ge 1/(4N),                                 \tag{155}
\]
where \(\mu_1\) denotes the common marginal of \(\mu\). These are Borel tests after choice of representatives. The positive-eigenvalue functions and the sets are gauge invariant, or one can work with the independently averaged bottom gauges of X.2.

**PROVED, how much comparison suffices.** Use a chain of slice probabilities \(\nu_0,\ldots,\nu_s\), absolutely continuous with respect to Haar, and let \(g_i=\sqrt{d\nu_i/dy}\). Suppose \(f_+\ge b_0 g_0\) on a set of \(\nu_0\)-probability at least \(3/4\), and \(f_-\ge b_s g_s\) on a set of \(\nu_s\)-probability at least \(3/4\). Suppose adjacent members satisfy
\[
      \langle 1_A g_i,K 1_B g_{i+1}\rangle\ge d_i
 \quad \text{whenever }\nu_i(A),\nu_{i+1}(B)\ge 1/4 .             \tag{156}
\]
We can take \(0<d_i\le1\). If \(u\ge b g_i\) on a set with mass at least \(3/4\), then \(Ku\ge(b d_i/2)g_{i+1}\) except on a set of \(\nu_{i+1}\)-mass less than \(1/4\), provided \(u\ge0\). Otherwise integrate against \(g_{i+1}\) on the exception and contradict (156). Induction and the endpoint overlap give
\[
          s\sqrt{1-v}\ \ge\ \langle f_-,K^s f_+\rangle
                    \ \ge\ \tfrac12 b_0 b_s\prod_{i<s}(d_i/2).     \tag{157}
\]
A bound \(s+\sum_i|\log d_i|+|\log b_0|+|\log b_s|\le C\sqrt x\) suffices for the lower bound since \(D E_1=-2\log v\). In particular one can afford a few expensive steps.

**ARGUED** The use of square roots in (156) matters. A lower bound on \(\int_{A\times B}K^2\) does not by itself give a comparable lower bound against \(g_i g_{i+1}\). The kernel could have spikes where the latter is tiny. The following construction controls this with a comparison of measures.


### XI.2 · Where to charge a rare event

**PROVED given X.2–4.** Keep the two band maps on **marked** top data as originally constructed in X.4, before replacing them by conditional laws given only the fields. Write them as \(P_0,P_1\), with inputs the respective bands. They have two useful properties. Write \(\vartheta_t\) for the law of the whole marked top, \(R_i\) for its restriction to band \(i\).

* \( (R_i\vartheta_t) P_i=\mu_1\) exactly. In a single map the completion of a true marginal has the true upper law, followed by \(B_jP_j\) in the notation of X.2, with true lower marginal by invariance. Iterate. For \(t=0\) use direct slice readout with the final gauge average.
* With the fine gauges averaged, write \(\mu^v\) for the conditional joint law of the bottom slices given the entire marked top \(v\). Then
\[
       \|\mu^v-P_0(R_0 v)\otimes P_1(R_1 v)\|_1
                      \le C e^{-c(\log n)^2}=:\epsilon_n
                    \quad(\vartheta_t\text{-almost every }v).      \tag{158}
\]
Indeed (138) holds with its bound **uniform** on a full-measure set. At each stage of the telescoping in X.4 the true reversed chain above that stage has the correct marginal when started from \(\vartheta_t\). Thus even given almost every initial \(v\) it avoids that stage's exceptional set almost surely. There are finitely many stages at each cutoff. Integrate the one-stage bound with that initial condition, then sum. Equality of the reversed law after the inserted averages holds conditional on \(v\) by (137). This proves the assertion, including for tests chosen after specifying the top. For almost-everywhere statements about measures use a countable generating algebra as in X.2.

Use alternating band types along the chain. To make (156), let \(\alpha,\beta\) be two laws on the corresponding marked bands, absolutely continuous with respect to their true marginal laws. Set \(\nu_i=\alpha P_0,\ \nu_{i+1}=\beta P_1\) for an edge of types \(0,1\). Reverse the argument using symmetry of \(K\) for types \(1,0\). We need no translation covariance of the individual maps. All \(\nu_i\) have densities by the first property. Use \(\theta=(R_0,R_1)\vartheta_t\). Suppose there exists \(m>0\) and a measure \(q\) such that
\[
        q\le\alpha\otimes\beta,\quad \|q\|_1\ge 1-\tau,\quad
        m q\le \theta,\qquad \tau\le 1/64 .                        \tag{159}
\]
Lift \(m q\) by the conditional law of the full top given the two bands. This is a submeasure of the top. Apply the actual conditional bottom law, then divide by \(m\), to get \(p\le\mu/m\). By (158),
\[
                   \|p-\nu_i\otimes\nu_{i+1}\|_1
                              \le\epsilon_n+\tau .
\]
The error \(\epsilon_n\) is paid on the mass we have selected. On a rectangle of the sizes in (156), the affinity between \(p\) and \(\nu_i\otimes\nu_{i+1}\), restricted to that rectangle, is at least \(1/16-\epsilon_n-\tau\), since pointwise the square root product dominates the minimum. By the kernel formula for \(\mu\), (156) follows with
\[
                         d_i=\min(1,\sqrt{Nm}/32) .                \tag{160}
\]
There is no factor \(1/m\) on the error. In particular \(m\) may be much smaller than \(\epsilon_n\). It is enough throughout to work on cold top fields, where marks are empty.

**PROVED, the endpoint laws.** At either end choose its band type \(i\). By the exact marginal identity and (155), the top states where \(P_i(R_i v)(E_\pm)\ge 1/(8N)\) have mass at least \(1/(8N)\). We can impose (74), a chart of V with \(\|Y\|\le C n^3 h_x\), and
\[
           M=\max_{\mu,\nu}|B_\mu\times B_\nu|
                           \le C \delta\sqrt{\log x}.              \tag{161}
\]
This loses \(o(1/N)\) for sufficiently large constants. For (74) and the chart use VI.2, VI.5. In (89) or its four-dimensional derivation reserve half the exponential outside (161) and bound the remaining integral by bounded domain volume times the polynomial prefactor. This bound applies to the failure of **all** such representations. The good image can be taken compact with closed chart bounds, enlarging the log margin to a fixed \(\vartheta<\pi\) if necessary.

Take the spatial signs and a \(\delta\)-mesh representative \(X\) of the nine spatial log entries, with error \(O(\delta)\). Among polynomially many choices some single one covers a subset of the event of mass at least \(x^{-C}\). Use this subset, and its top law normalized, to induce the band probability \(\alpha_E\). The image \(\nu=\alpha_E P_i\) has \(\nu(E_\pm)\ge1/(8N)\) and \(\nu\le x^C\mu_1\). For use as an **endpoint** of the chain replace \(\alpha_E\) and \(\nu\) as follows. Keep \(\alpha_E\) for the first comparison (159), then at the fine output condition \(\nu\) on \(E_\pm\) to give the endpoint \(\nu_E\). We spell out the possible loss in this operation. If \(q=\alpha_E\otimes\beta\) in (159), the affinity bound before (160) on a set of \(\nu_E\)-mass \(1/4\) and other mass \(1/4\) is at least
\[
                      \nu(E_\pm)/16-\epsilon_n .
\]
Here intersect the first set with \(E_\pm\) before using the bound. It is valid since \(\epsilon_n=o(x^{-p})\) for every fixed \(p\) in the range of XI. The new square root on \(E_\pm\) is larger by \(1/\sqrt{\nu(E_\pm)}\). Thus one may use \(d_i\ge x^{-C}\min(1,\sqrt{Nm})\) at this first or last edge. Also \(g_E\le x^C r_0\) by domination. On \(E_\pm\) we have \(f_\pm\ge a_0 R\), \(r_0\le R\), and \(a_0\ge x^{-C}\). Hence each endpoint condition in (157) holds with \(b\ge x^{-C}\) on its entire probability. The endpoint edges below use \(\tau=0\).


### XI.3 · Steps along commuting spatial holonomies

**PROVED** Use any bounded real spatial angles \(c=(c_1,c_2,c_3)\), say \(|c_i|\le2\pi\), with the fixed color \({\bf i}\). Use the X.5 field with spatial links \(\exp({\bf i}c_i/n)\), time link \(\exp({\bf i}b/n)\), now \(1/2\le b\le1\). Call the law \(Q_{c,b}\). It uses the corresponding shifted waves, including the neutral prescription at zero. Uniformly in \(c\), for any fixed \(\eta>0\) there are cold submeasures \(Q^*_{c,b}\) of mass at least \(1-\eta\) with
\[
                    2\int_{1/2}^{1} Q^*_{c,b}\,db\le C_\eta H\mu_t .
                                                                    \tag{162}
\]
This is the proof of (142) with the following changes. The charged determinant and inverse bounds are uniform now by the time shift, at distance at least \(1/n\) from zero modulo the frequency grid. In (145) the second quaternion plane has the **sum** \(b+b'\) in time, in \([1,2]\), and the first has the difference. This gives exactly the same separation and constant projection. The full shifted determinant estimate in (147) uses all waves, so relabeling at a spatial period is immaterial. The maximum cold derivative bounds were independent of the position on the flat family. These facts prove (162) even when all spatial holonomies are central.

For band type \(i\) choose \(\alpha_i(c)\) by restricting \(Q_{c,b_*}\) for \(b_*=3/4\), with \(\|Y\|\le\rho=n^3\delta\sqrt{\log x}\) imposed and normalized before restriction. Fill in empty marks. This law is carried by cold top fields with a smooth link chart, and has density at most \(e^{C n^4\log x}\) with respect to product Haar on the band. Indeed the full link Gaussian density is bounded by this factor using \(S_b\ge c_1 I\) before exponentiation, the link Jacobians on this ball cost at most \(e^{C n^4}\), and the truncation has probability tending uniformly to one. Average gauges and project. Absolute continuity relative to the true top follows from the strictly positive cold density (70). These laws will also be used at the end of each short path of XI.4.

For \(c,c'\) with \(|c'-c|\le\delta\), (159) holds for \(\alpha_0(c),\alpha_1(c')\) with \(m\ge c_1/H\) for a fixed \(c_1>0\). Consequently (160) costs only a constant at each such step. We prove the assertion in detail.

**PROVED, comparison of the two noises.** Work before the independent Haar gauges, after moving the constant time link to one time seam outside the bands as in X.6. Keep the constant spatial links in their original frame. The rotations moving the time seam commute with them. First keep spatial angle \(c\) fixed. Compare the **joint** Gaussian noise on the two bands at \(b\) with the product of its two separate marginals at \(b_*\). After division of the fields by \(\delta\), their covariances \(C,C'\) satisfy
\[
        C'\asymp C,\qquad
                  \|C^{-1/2}(C'-C)C^{-1/2}\|_{\rm HS}\le C_2 .      \tag{163}
\]
For a charged color use complex multiplication on its real plane and take ordinary spatial Fourier waves with shift \(2c/n\) added to their symbol argument. Complex conjugation gives the opposite shift with the same real multiplicity convention as in X.6. Temporal frequencies have the twist \(2b\). In the extension argument for (149), the product form corresponds to two separate minimal extensions. Cut them off and add or cut one extension in the two neighborhoods. The energy bounds with \(d_\xi\) hold uniformly even for a shifted spatial frequency \(\xi\) arbitrarily close to zero since the charged temporal grid avoids zero by at least \(1/n\). The same cutoffs therefore prove form equivalence.

For the difference, on mixed blocks there is just the original covariance with negative sign. On each diagonal block the zero winding cancels between \(b\) and \(b_*\). To justify the continuous Fourier estimate (150) even for tiny \(\xi\), when its distance to zero is less than \(1/n\) multiply \(s_{t,i}(\xi,\theta)\) by a smooth periodic cutoff zero on \(|\theta|\le 1/(4n)\) and one on \(|\theta|\ge 1/(2n)\) in centered angles. This leaves both charged grids exactly unchanged. By (77)–(78) and their derivative proof, the resulting symbol still has order-\(j\) bound \(C(d_\xi+|\theta|)^{-2-j}\) through order five. Use the same modified symbol in both grids. For neutral spatial zero use the discrete argument of X.6, the diagonal blocks now agreeing identically. Thus (150) holds for each block difference. The two energy sums, cutoff multiplication and summation over shifted spatial waves as in (149) prove (163).

Now change the second target band from \(c\) to \(c'\). In the fixed spatial frame the full input covariances at \(b_*\) for \(c,c'\) have relative form difference \(O(\delta)\). Indeed in ordinary waves only the charged arguments change by \(O(\delta/n)\), with logarithmic derivative of the symbol bounded by \(Cn\) all along by the temporal shift and (77). Restricting a form preserves these inequalities. Thus the extra relative Hilbert–Schmidt error is \(O(n^2\delta)=o(1)\) by the total dimension, also relative to \(C\) by comparability. On each spatial link of that band add the deterministic log shift \({\bf i}(c'_j-c_j)/n\) to the second noise and keep the original background \(c\). This costs \(O(1)\) in the inverse form of \(C\) on the rescaled fields. Extend the constant unscaled shift to all times in the second separate copy, with norm at most \(n\delta\) and neutral zero variance \(n^2\delta^2\). Use minimal extension and form comparison.

Adding the shift in the log before exponentiation differs from multiplying by its exponential on the right. The resulting probability laws agree to \(o(1)\) in variation, which suffices here. To check, on the ball \(\|Y\|\le\rho\) the difference of the log arrays is bounded by \(C(\delta/n)\|Y\|\) by the smooth product rule vanishing at either zero input. The map from \(Y\) to the log of the product followed by subtraction of the shift is injective there, with log Jacobian \(O(n^4\delta/n)\) by the per-link derivative estimate. The centered Gaussian inverse covariance on the restricted variables has norm \(O(x)\), since the full covariance dominates \(c_1\delta^2 I\). Thus the change in log Gaussian density is \(O(x\rho^2\delta/n)=o(1)\). On the ball the transformed density compared at its image has factor \(1+o(1)\), and the ball carries \(1-o(1)\) probability. Integrating the smaller density proves the assertion, also with the truncation in \(\alpha_i(c)\). Time links have zero shift. The time seam gauges have already been absorbed in the independent final Haar gauges.

**PROVED, obtaining the large common part.** For Gaussian laws \(p,q\) with the two rescaled covariances of (163), including the changed second covariance, and with this mean cost, \(p\) the product with shift and \(q\) the joint, one has \(\int\log(dp/dq)\,dp\le C\). Diagonalize after whitening. Twice this integral is the mean cost plus \(\sum(\lambda-1-\log\lambda)\) on the relative eigenvalues, by integrating the two quadratic densities. The latter sum is bounded by (163) and Taylor's formula on a fixed compact interval. The integral of the negative part costs at most one by \(\log y\le y\). Hence for any fixed small \(\tau'>0\) there is \(A<\infty\), uniform, such that the mass of \((p-Aq)_+\) is less than \(\tau'\), by Markov on the positive log. The same bound holds after the common link and gauge map, by the supremum-over-sets description of this mass. The variation errors just proved add \(o(1)\). Here the independent gauges on the two bands indeed have product law, as the incident vertices are disjoint.

Thus the positive excess of \(\alpha_0(c)\otimes\alpha_1(c')\) over \(A\) times the projected \(Q_{c,b}\) is at most \(\tau'+o(1)\), uniformly in \(b\). Project with empty marks, ignoring any noncold mass for the untruncated Gaussian at a further \(o(1)\) cost. Average over \(b\) and use (162) with \(\eta\) so small that \(A\eta\le\tau'\). Choose \(\tau'\) first so the total loss is at most \(1/64\) eventually. The common minimum with \(A C_\eta H\theta\) gives (159). No conditioning of either fine event on a prescribed value of a continuous holonomy has been used.


### XI.4 · Reaching the commuting path

**PROVED** For this part we can afford to use Haar volume, but only near the ends. Fix the signs and log representative \(X\) of one endpoint as in XI.2, with the three vectors taken as columns of a matrix. Then \(m_X=\max_{i,j}|X_i\times X_j|\le C\delta\sqrt{\log x}\). Choose a unit color axis along a longest column (arbitrary if zero), and let \(X^0\) be the projection of \(X\) onto it, columnwise. Then
\[
                   |X-X^0|^2\le C m_X .                           \tag{164}
\]
Indeed if the longest length is at most \(\sqrt{m_X}\) this follows directly. Otherwise each perpendicular part is at most \(m_X\) divided by that length. For \(X(\theta)=X^0+\theta(X-X^0)\), \(0\le\theta\le1\), all column cross products stay bounded by \(C m_X\). The parts involving one perpendicular vector are at most the longest length times its perpendicular bound and the remaining products are bounded by (164).

Take \(J=\lceil\log x\rceil\), and the \(J+1\) equally spaced values along this segment from \(X\) to \(X^0\), one per node, alternating the band type. Retain the law \(\alpha_E\) at the start. At the interior nodes use product Haar conditioned on caps of radius \(\delta\) on each band link about the spatial links \(\zeta_e\exp(X_i(\theta)/n)\) and unit time links, with empty marks. At the last node use the law of XI.3 for a \(c\) representing the same signed commuting holonomies. To obtain it, rotate the axis to \({\bf i}\) and add \(\pi\) to each signed angle for a negative seam. These angles have absolute value \(\le 2\pi\) eventually. In this band the commuting connection with seam signs and the constant one are equivalent by a periodic vertex gauge. This follows by tree propagation, since they are flat with identical based transports up to the indicated rotation. The time background can be gauged to one on the band without moving the constant spatial links.

Each of these band laws has density at most \(\exp(C n^4\log x)\) against ordinary product Haar with the empty record. For \(\alpha_E\) use its conditioning cost \(x^C\), (70) with nonnegative action and the lower bound on \(J_{t,n}\) following (73). For the cap laws use the volume bound and for the last endpoint XI.3. The cap laws are absolutely continuous with respect to the true band laws since they extend to a globally cold field with open choices on the missing links, as also follows from the next construction.

For each pair of successive nodes, every pair of fields in their stated good sets, in suitable separate vertex gauges, lies linkwise within \(C n^3 h_x\) of the two indicated noiseless spatial connections with unit time links. This is immediate at the interior nodes and at \(X^0\) by the norm cut just used. At \(X\) apply the chart chosen at (161). Remove the time background throughout the band using time powers, including any time seam sign. The spatial log rotation from this change, relative to the central layer, has size \(O(M)\): the commutator is \(O(M/n)\) per layer by (161) and there are at most \(n\) layers. Fix the gauge to give the chosen orientation at the central layer. The spatial sign seams may be kept fixed. Division by \(n\) on the links, mesh error and the noise bound give the stated estimate. Each gauge can be taken on the incident vertices, including the layer just beyond each band. They can therefore be extended simultaneously over the missing region.

Fill the remaining links in this gauge. Use spatial logs constant through the two bands including their adjacent layers, interpolating linearly on both intervening intervals of length at least \(c n\), with the same signs. Use unit time links. For a pair with log difference \(\Delta X\) the maximum face chord of this noiseless interpolation is at most
\[
                    C(m_X+|\Delta X|)/n^2 .
\]
Spatial faces use the commutator bound along the segment, and temporal faces use the step difference of the spatial links. Insert the actual two bands. Allow all remaining links to vary in caps of radius \(\delta\) at the proposed fill. Each plaquette meets only four factors, so the maximum face chord is now bounded by
\[
           C\{(m_X+|\Delta X|)/n^2+n^3 h_x\}=o(1).
\]
All resulting fields are cold. The uniform action bound following (73), (70) and the matching upper bound \(J_{t,n}\le e^{C n^4}\) from (70)–(71) show that the true top density there is at least
\[
              \exp\{-C[x m_X^2+x|\Delta X|^2+n^{10}\log x]\}.
\]
This bound is invariant under the gauges used. The remaining caps cost at most \(C n^4\log x\) in negative log Haar volume. It is a pointwise lower bound on the integral for each pair of band data, so even an arbitrary choice of the filling gauges at that pair suffices. All records are empty. Comparing with the two upper band densities proves (159) with \(q\) the full product, at cost
\[
                  -\log m\le C[x m_X^2+x|\Delta X|^2+n^{10}\log x] .
                                                                    \tag{165}
\]

Use one such short path at each end. The total of these costs is at most
\[
          C[J n^{10}\log x+x\delta\sqrt{\log x}/J]=o(\sqrt x),
\]
by (164), (161) and \(n\asymp x^{1/32}\). The polynomial endpoint losses do not change this order. Connect the two commuting endpoints in their bounded angle cube by steps at most \(\delta\), at most \(C/\delta\) steps, allowing a repeated node to match either parity of the band types. By XI.3 and \(N\asymp H\), each such comparison admits \(d_i\ge c>0\). The number of steps and total log loss of the entire chain are \(O(\sqrt x)\). Equations (154)–(157) prove the **lower** bound of (153). It holds for every subleading vector irrespective of center or translation character.

**ARGUED** There are two separate uses of a small box. To justify (158) to better than any polynomial accuracy we needed the two upper bands far apart in lattice steps. To be allowed to pay for the full Haar caps in (165) we needed the number of links there small compared to \(\sqrt x\). Paying for all those links on the long commuting path too would lose the obtained scale.


### XI.5 · A barrier visible to every near-top vector

**PROVED** We turn to the upper bound. In this and the next section we again use **forward** observations, only at single spatial layers of the upper field as in VII.1. Let \(u(V)\in[-1,1]^3\) have \(j\)-th entry the average over all spatial roots of the real part of the straight \(j\)-period of the observed layer \(V\). Set \(l(V)=\min_j|u_j(V)|\). These are gauge-invariant Borel observations. Write \(P(s)=(T/\lambda)^{sD}\) for integer \(sD\), and \(P_s(F)\) for this slab with a bounded score \(F\) on an interior observation, at the center unless indicated otherwise. These are now in vacuum units. We claim, uniformly eventually,
\[
            \left\|P_{1/8}(\mathbf 1_{l\le 3/4})\right\|_{\rm op}
                                            \le 1-\eta              \tag{166}
\]
for some fixed \(\eta>0\). This is stronger than a bound on the probability of this event in the vacuum.

Suppose otherwise along a sequence. By reflection and positivity of the **entries**, take nonnegative real unit vectors \(f\) with quadratic forms tending to one, since taking the modulus of a vector dominates the absolute value of its form. The unscored \(P(1/8)\) is a positive contraction and has \(\langle f,P(1/8) f\rangle\to1\). Therefore
\[
                 \sup_{0\le s\le3}\|P(s)f-f\|=o(1)
\]
over the grid. Use spectral monotonicity of the nonnegative powers up to \(P(3)\), the factorization of \(1-z^{24}\) and (154)'s norm argument. Consider the positive slab integrals with \(f\) at each boundary. At any of these bounded lengths the mass is \(1-o(1)\). Inserting bounded unscored lengths on the sides changes the integral of a test bounded by one by \(o(1)\), since the tested operator has norm at most one by entrywise domination. In particular on a width-\(w\) band of VIII.6 the event \(l\le3/4\) has integral \(1-o(1)\), by removing the two unscored margins of (166). The same holds at that band inside any interval here.

We record two further facts about these slab integrals to justify use of the local test of IX.

1. The probability of \(d_{\mathcal Q}(i,j)>A\delta\) between labels a scaled \(1/8\) or \(1/8+w\) apart is at most \(C e^{-c A^2}+o(1)\) for fixed \(A\), and the integral of any score satisfying (123) is \(o(1)\). Use the argument of IX.1. The almost orthogonality bound there controls the **operator norm** of the symmetrized scored \(1/4\)-slab for each tail indicator and for (123). Pair with \(f\) instead of \(\psi\) and divide the bulk factors by \(g^{1/4}\). Add or remove margins as above. Margins can always be added around a pair first, then removed, since we use finitely many bounded scores at fixed \(A\). Reflection of a score works as there.
2. For the label \(i\) of (90), write \(\bar u(i)\) for the three scalar parts of its orbit. The difference \(u(V)-\bar u(i)\) tends to zero in these slab integrals. In the periodic upper law the event of a fixed positive error costs \(o(1)\) even in bulk units, by (91), (89), (74) and the chart norm bound. Indeed on that chart each straight period has error \(O(n\|Y\|)=o(1)\) from the constant tuple, and (91) costs a Gaussian tail at a fixed positive distance. The polynomial volume prefactor in (89) is harmless. Apply (123).

Fix \(R\) of IX.2. In that argument retain **only** patches with \(\min_j|\bar u_j(\ell)|\le 7/8\). On the first observed slice in the \(f\)-integral they include every nonzero \(h_\ell\) except on an event of mass \(o(1)\), by fact 2, the bound \(3/4\) and \(R\delta\to0\). On these retained patches (126) holds with the improved first line
\[
                       \|M^\ell\|_{\rm op}
                                  \le e^{(e_c-\eta')/2}+o(1)        \tag{167}
\]
for some \(\eta'>0\) independent of \(R\). Indeed in IX.3–5 a nonvanishing contribution requires \(m(\ell)=O(\delta)\) after extraction. The regular and central limits there require all three spatial periods to tend to central signs, impossible here. In the last case the limit \(c\) has some \(|\cos c_j|\le 7/8\). In \(e_c-E(c)\) of (127) all terms are nonnegative and the term at that unit vector alone is bounded below by a fixed strictly positive number, since \(1-\cos(2c_j)=2(1-\cos^2 c_j)\). Use this decrease in (131) after cancellation of the four oscillator factors. The selection and the second line of (126) are unchanged.

For completeness apply the argument between (126) and IX.3 with \(f\) at the ends of the slab of scaled length \(1/2+2w\). The dot product of the two exterior \(h\)-vectors, restricted to the retained patches, has integral at least \(1-C/R^2-o(1)\). For this, the difference bound of IX.2 and fact 1 on four increments give a bounded second moment in the limit **up to truncation**. Explicitly bound the loss by \(\min(2,C d(i,j)^2/(R\delta)^2)\), then integrate the four-increment tail up to a constant times \(R\) using bounded convergence for upper limits. The intermediate observation bands can be inserted with score one, since their interiors are disjoint. The discarded patches cost \(o(1)\) as just shown. The boundedly overlapping errors of the adjacent test products are \(o(1)\) by fact 1 and the second line of (126). For the upper bound replace \(\psi\) by \(f\) in \(v_{\ell,a}\). The squared norm sum still costs at most \(g^{2w}\) by contraction and the pointwise squared partition bound. Hence
\[
             g^{1/2}\big(1-C/R^2-o(1)\big)
                             \le e^{(e_c-\eta')/2}+o(1).
\]
Take the sequence limit using (122), then \(R\to\infty\). This is impossible, proving (166). In particular there is no need to estimate how rapidly the approximation by the oscillators improves.


### XI.6 · Paying for the entire displacement

**PROVED** In a slab of length \(1/4\) use the centers of its two eighths and measure \(u,u'\). For each fixed \(s>0\) let \(D_s\) be its vacuum-unit operator with the score \(\exp(s|u-u'|/\delta)\). Then
\[
                            \|D_s\|_{\rm op}\le C_s.               \tag{168}
\]
This estimate needs to cover the complement of the charts as well. A small polynomial error per step would be insufficient.

First, on **any** periodic upper field \(U\) the difference of two such \(u\)'s is at most \(C\sqrt{S(U)}\), with \(S\) the ordinary Wilson action. For a specified root, compare straight loops one time step apart by temporal transport of the root. The difference in scalar parts is bounded by the sum of the \(n\) plaquette chords on the intervening strip, by multiplying the successive comparisons using unit links. Telescope over time. In the spatial average each plaquette in the chosen direction on those layers occurs \(n\) times, so the factor on the sum of all those chords is \(1/n^2\). The number of terms is at most \(n^4\), giving the bound by Schwarz. Also each difference is bounded by \(2\sqrt3\).

Consider the product of up to four of the scores in the periodic upper cube. On hot fields it costs at most \(e^{C_s\sqrt x}\), harmless by (71) even after normalization and multiplication by \(W(D^4)\). On cold fields \(S\le C\mathcal A_t\) by (73), with a table-dependent constant since the chord is bounded. The product thus costs at most \(e^{x\mathcal A_t/2+C_s}\) by the preceding inequality. Hence the discarded part of (74), with a sufficiently large fixed threshold, again costs \(O(H e^{-c n^4\log x})\) in bulk measure. This does not apply the small-field estimates outside their domain.

On the remaining chart,
\[
              u_j(V)=\zeta_j\operatorname{Re} e^{B_j}
                                      + L_j(Y)+O(n^2\|Y\|^2),      \tag{169}
\]
where \(L_j\) is a linear function of the spatial zero mode on that layer of operator norm at most \(C/\sqrt n\). For each insertion in a straight loop use cyclic invariance of the real part to bring that insertion to the front. The product of the other constant links then gives the same coefficient everywhere including the seam sign. After averaging, the multiplier on the sum over sites is \(n^{-2}\). The bound on the linear form follows by orthonormalization. The error follows by differentiating a product of \(n\) unit factors twice along the field perturbation. Thus on \(\|Y\|\le C n^3 h_x\) the error is \(o(\delta)\). By VII.2 the Gaussian variance of \(L_j\) in (89) is \(O(\delta^2)\). Products of the scores have all fixed moments bounded uniformly in that Gaussian on the retained chart, by the elementary exponential moments of the finitely many linear terms. These bounds are conditional on the chart constants.

Subdivide \(D_s\) by the first label \(i\) from (90), symmetrizing each piece. Their sum is \(D_s\) by reflection. Repeat the proof of (124). Each of the four-slab traces has the indicated scores at the eight separated planes, all on the grid by \(16L\mid n\). In the shell argument for (94) use Schwarz **inside** the Gaussian at each chart point, between the product of scores and the event of the specified labels. By (169) only a constant and a reduction in the Gaussian tail exponent are lost. The tube and temporal integral (93) are unchanged. For the omitted fields use the preceding hot and cold estimates. Thus the bound (124) holds with constants depending on \(s\). Sum fourth roots over the second label by packing as in (88) to obtain (168). All scores are bounded at fixed cutoff even though the bound before integration grows with \(x\).

**PROVED, an exponential tail in the vacuum.** In the vacuum slab law from IX.1 use \(p\) consecutive eighths, with \(u_i\) denoting these observations (the subscript here indexes time). Group adjacent pairs first with even and then with odd starting position. By Schwarz between these two groups and (168) at \(2s\),
\[
       \mathbb E_{\rm vac}
       \exp\left(\frac{s}{\delta}\sum_{i=1}^{p-1}|u_{i+1}-u_i|\right)
                                                     \le C_s'{}^p .
                                                                    \tag{170}
\]
Each of the two integrals uses a product of disjoint scored pairs and possibly unscored end slabs, so the product bound follows by operator norms. Constants can be enlarged to be at least one. Meanwhile (166) bounds the probability of \(l\le 3/4\) on every one of the \(p\) observations by \((1-\eta)^p\). If \(l\le 1/2\) at the first observation, either this happens or the sum of displacements is at least \(1/4\), by the Lipschitz property of \(l\). Take \(p=\lfloor\epsilon/\delta\rfloor\) with \(\epsilon>0\) sufficiently small at \(s=1\). Equation (170) gives
\[
              \mathbb P_{\rm vac}(l\le1/2)\le C e^{-c/\delta}.     \tag{171}
\]
The vacuum law is consistent under the addition of arbitrarily many unscored slabs at each cutoff by the top eigenvector. We used the crossed **one-cube** bounds and paid for a much longer path.

**PROVED, the electric test.** For a given nontrivial character with bits \(\chi_j\), multiply the signs of \(u_j\) with \(\chi_j=1\), taking sign zero at zero. Call the result \(F\). Let \(b=P_{1/8}(F)\psi\). The vector transforms in the indicated electric character on the physical slice. To check, change variables by the fine flip throughout the slab and use the sign coupling of VII.5 for each affected upper winding. Vertex signs make no change to \(u\). If the insertion produces a vector outside the gauge-invariant subspace, project onto that subspace, which commutes with the flips. Its squared norm can only decrease, and the positive time matrix element below is unchanged because \(P(1/2)\) includes that projection. Before projection \(\|b\|\le1\) by the pointwise bound and \(\|\psi\|=1\).

The matrix element \(\langle b,P(1/2)b\rangle\) is the vacuum expectation of two such scores at the centers of the first and last of **six** eighths. Except at probability \(O(e^{-c/\delta})\), both have \(l>1/2\) by (171) and their signs agree by (170) with \(p=6\), since a sign change would require displacement of at least one. Thus the matrix element is at least \(1-C e^{-c/\delta}\). The projected vector is nonzero. Its Rayleigh quotient gives \(e^{-D E_\chi/2}\ge1-C e^{-c/\delta}\), proving the upper bound in (153) after reducing \(c\). This also proves its middle inequality because the unique positive vacuum is invariant and \(\chi\) is not.

**PROVED, what is uniform.** All constants of (153) can be chosen after fixing a range of \(n/h^{1/32}\) inside \((0,\infty)\). Otherwise take a violating sequence. In particular one can fix **one** sufficiently large \(h\), any such \(n\) at that \(h\) obeying the divisibility, and take arbitrarily late \(k\). This gives a positive lower bound on \(E_1/a\) at that fixed physical size, for the full fine transfer. Also on any such fixed cube the excited trace in vacuum units decays exponentially at large multiples of its time, uniformly in the cutoff, by
\[
            N_{mD}-1\le (N_D-1)\exp(-(m-1)D E_1)
                       \quad(m=1,2,\ldots).
\]
Here \(N_D\le C H\) uniformly under those quantifiers by (87). There is no use of existence of a limit of the spectra. In the shrinking regime \(E_1/a\ge r^{-1}e^{-C\sqrt{\log(1/r)}}\to\infty\), while the upper estimate makes the electric ratios at one box time approach the top. The former is a lower bound on all the slots counted by (133). Neither says what happens when **space** also becomes large.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Scalar powers and threshold checks from X.7–XI.6 only. No estimate in real analysis is being credited to these checks. Files `scratch/TravelArithmetic.lean` and `scratch/TravelArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.62 1.75 1.67. Command `~/.elan/bin/lean -j1 -M 4000 TravelArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.travelScales' does not depend on any axioms
'R2456.travelMass' does not depend on any axioms
'R2456.travelCuts' does not depend on any axioms
'R2456.travelDims' does not depend on any axioms
```


## Experiment XII · can a vacuum split at a fixed spatial size?

**ARGUED** In XI we could afford to pay for a field on the entire stopped torus with inverse coupling much larger than the number of links. At an arbitrary **fixed** physical size this option is gone. A favourable upper field on a band can now contain records from arbitrarily many earlier steps. Replacing those records by an unmarked field could erase the very distinction detected by (155).

**PROVED below given the inputs in XII.1.** A further result on the same construction with one more input. For every fixed physical side
\(r=2m L^{-d}\) with positive integer \(m\) and integer \(d\ge0\), the full fine periodic spatial cube of side \(D=rL^k\) satisfies
\[
       \liminf_{k\to\infty} D E_1(D^3)>0 .                          \tag{172}
\]
More precisely the result will follow from
\[
  \inf_{\substack{A,B:\ \mu_1(A),\mu_1(B)\ge\alpha}}
                \mu(A\times B) \ \ge c(\alpha,r)>0                 \tag{173}
\]
for all late cutoffs and each fixed \(0<\alpha\le1\). Here \(\mu,\mu_1\) are the opposite-slice probability and its marginal of XI, on **this** cube. The infimum includes cutoff-dependent Borel sets. The constant obtained will be extremely small and will depend on \(r\). A gap that is positive at each one of arbitrarily large fixed sizes can still tend to zero with size.

### XII.1 · What changes when the box grows

**CITED and PROVED** Add the stage-density assertion `DensityOfTheStateAlongTheFlow` 10–20 at the revision of VI.1. Use it as an unrefereed hypothesis for the parameters, as in X.2, conjoining its `HoldsAtAdmissibleParameters` before choice. We need precisely that the marked law at any stopped level has density `labelWeight` on hull states against link Haar and the label product measure, divided by the original Wilson mass. The setup includes the hull expansion even at the stop. Indeed `MomentsOfTheFlow` 24–30 gives the flow step up to and including that level and measurability of the marks. Use `StepAtFixedParameters` 8–13, `StepOfAnExpansion` 7–8, `SettingsOfAStep` 121–124. The additional coupling equality in `TowerAtTheParameters` 39–43 is the last next-coupling equality, as in `StatesAlongTheFlowAreGroundsProof` 81–95. The law is invariant under the vertex gauges already used in X. No control of the total mass of the **reference** measures on labels is assumed. We will avoid bounds involving such masses.

Take \(h>d\) large, \(t=k-h\), \(n=rL^h\). For earlier index \(0\le j\le t\), write
\[
    n_j=nL^{t-j},\qquad X_j=x_j\asymp h+t-j,\qquad
                       R_j=\lceil X_j^{1/100}\rceil .
\]
Except where made explicit all asymptotic statements in XII first allow choosing \(h\) sufficiently large depending on \(r,\alpha\), and then all sufficiently late \(k\), **keeping \(h\) fixed**. The table and \(g_0\) are fixed throughout. The arguments of X.2–3, the marked-band part of X.4 and (158) require \(L\mid n\), \(n\) even, sufficient side floors, \(n_j\ge c X_j^{1/32}\) and \(\log n_j\le C X_j\). Indeed (69) was used there only for the scale comparisons before (139), for summing the errors, and later to drop all top records, which we do not do. All those scale comparisons hold here by (67). Use the exact single marginal and (158) with bands of width \(O(\sqrt n)\). Their error tends to zero as \(h\to\infty\). The actual marginal and joint laws on the fine end after slice gauge averaging are unchanged.

**CITED and PROVED, a deterministic mark check.** We give the details used for both the frequency estimate and the construction of a vacant region. See `SharesAndCostsOfAStep` 28–48, `CutsLumpsBasesAndContours` 76–85, 94–117, `StatesOfAStep` 12–31, `IntegrandOfTheColdStep` 18–23. Put \(\sigma=T.{\rm threshold}\), \(b_*= \sigma/64\). Normalized so a mark here means a **bad** bond, it has probability zero whenever the difference of the axial log coordinate and the frame coordinate has norm at most \(5b_*/8\).

For a bond going from level \(j-1\) data to a level \(j\) parent, the frame coordinate has norm at most \(T.N(0)s\) if the upper field has face chords \(<s\le\sigma\) throughout the radius \(R_{j-1}/2^{11}+3\) box about that parent. Indeed by `MirrorTorusAndFrames` 13–34 the coordinate is that of the minimizing chart on the reflected torus of side \(4\lfloor R_{j-1}/2^{11}\rfloor\). This side eventually exceeds 64 and the box rule applies since \(n_j\) is much larger. Reflection maps each plaquette to a plaquette in the given box up to inversion and conjugation. This follows coordinate by coordinate from the reflected steps of length one, including at the joined ends. At a joining coordinate of a mirror of period \(4m\) the values at \(-2m\) and \(2m\) are both zero and the next value in the positive direction is \(-1\) from either presentation. Use `ConstantsOfTheColdChain` 9–22 and `PropertiesOfTheColdChainForm` 20–25 on the full reflected torus. They give a minimizing chart of radius \(\min(\rho_A,T.N(0)s)\). The chart chosen in `ChartsChainsAndShares` 35–47 may use radius \(\rho_A\), but it must agree. Both minimizing fields are gauge equivalent by the stated uniqueness up to gauges fixed at cell centers. The axial tree links are identity in both, forcing equality throughout. The exponential is injective at these radii \(\le1\). All these assertions include arbitrary depth.

Choose a fixed small \(\epsilon>0\), to be decreased again below. No bond under the parent can be bad if
* upper face chords in that frame box are \(<\epsilon\),
* all lower face chords in the blocks within a sufficiently large fixed parent distance of that block are \(<\epsilon\),
* the fits on the crossing directions there are \(<\epsilon^2\).

Indeed the base is the cell center at both ends when there are no nearby lower hot lumps. Each path in the mean between them and the path used to compute the axial coordinate of a crossing differ by a loop of bounded length on the cover, in a box of size \(O(L)\). By sorting steps as in V.2 the two transports differ by \(O_L(\epsilon)\). The mean has norm at least \(1-O_L(\epsilon)\). The fit is half that norm times the squared chord from its unit direction to the upper link. Hence the crossing coordinate before taking the log has chord \(O_L(\epsilon)\) from identity. Interior axial loops directly have this bound. The minimal log has the same order, by the quaternion exponential on a neighborhood of one. Use the frame bound and choose \(\epsilon\) sufficiently small. We have proved this implication for the actual rule, including the cutoff probability. At the bottom the hull is simply the \(2R_0\)-thickened hot set.


### XII.2 · A probability bound independent of the total side

**PROVED** Here is a direct argument for the sides we need. The idea of a tree of separated sites is also in `HullDefs` 71–116. Its input `HullChainAtLevel` 29–53 has different crossing and period hypotheses. Likewise `ACellIsRare` 9–30 specifies \(2L^e\). We do not extend those statements by assumption.

Call \(z\) a failure at level \(j\) if in the upper box of radius \(16R_j\) about it there is a plaquette chord at least \(\epsilon\), a fit of the preceding step at least \(\epsilon^2\), or in the lower blocks over that box a lower chord at least \(\epsilon\). For the plaquettes include those with origin in the indicated set. At \(j=0\) use just the first test. Write \(B_j\) in this section for the least power of \(L\) at least \(10^3 R_j\). For \(h\) large uniformly over \(j\),
\[
               2B_j\mid n_j,\qquad
               B_j^4\log X_j=o(X_j).
\]
Indeed \(B_j\le 10^3 L R_j\) and \(n_j=2m L^{h-d+t-j}\). For every prescribed set \(S\) at mutual sup distances at least \(100R_j\),
\[
      \Pr(\text{failure at every point of }S)
                                           \le e^{-c X_j |S|}.      \tag{174}
\]

**Proof, cost if copied.** Consider disjoint boxes of side \(B_j\) centered on the grid, with tests in the middle, in each of at least a fixed fraction of the \((n_j/B_j)^4\) boxes. The centers and offsets may also be chosen so the tests occupy anywhere in the middle half of each box. The cost for failure somewhere there in **every** selected box is at most
\[
                 \exp(C n_j^4\log X_j-c' X_j(n_j/B_j)^4).           \tag{175}
\]
To see this group the failures by the three possible types. At least one type occurs in a fixed positive fraction, with places separated by at least \(B_j/4\). It suffices to bound the probability that so many such separated defects exist. For upper plaquette chords use the proof of (71) retaining the ED price for **all** hot lumps and retaining the negative cut action. In detail, each separated plaquette either has a corner in the `lumpRange` neighborhood of the hot set, or belongs to the cut. In the first case charge a hot lump, all of which lie in the hull by ED 85–87. These charges are distinct for \(h\) sufficiently large by the fixed diameter bound on a lump and the fixed neighborhood size (`CutsLumpsBasesAndContours` 33–54). In the second case use the coercivity of the cut action, `ParametersOfARenormalizationStep` 12–17, with a decrease at least \(c_K\min(\epsilon^2,L^{-4})\) per such face, or the bare action for level zero. The negative log at a point thus contains \(c X_j\) times the number. The \(2^{n_j^4}\) choices of support and \(2E n_j^4\) bound on far terms are allowed, and the integral for normalization is at least \(\exp(-C n_j^4\log X_j)\) by the product caps of VI.2, valid without its side upper bound. This proves (175) for the first type.

The lower chords use the same bound on side \(L n_j\), with \(X_{j-1}\asymp X_j\) and \(L\) fixed. A previous step marginal in the forward chain indeed has its own normalized law, since all further transitions integrate to one almost surely. For the fits condition on the previous field and the bases. The log density of all upper links is bounded above by
\[
                    C n_j^4 \log X_j
                      - T.{\rm coupling}\,X_{j-1}\sum_c {\rm fit}_c .
\]
This follows from `LumpsOnATorus` 52–67 by a Haar cap of radius \(1/\sqrt{X_{j-1}}\) in the direction of each mean of norm at most one, with any direction at zero. That costs only \(O(\log X_{j-1})\) per bond. This proves (175) after enlarging constants. The \(n_j^4\log X_j\) in (175) would be fatal if applied to just one rare set.

**Proof, copying.** We recall a reflection inequality to avoid assumptions about periodic powers of two. In the fine Wilson cube split into cells of side \(B_j L^j\) in each direction, with faces on vertex planes. Place one nonnegative bounded function of the interior links in one cell, and determine its image in every other cell by reflecting successively across cell faces. They are consistent since the number of cells per direction is even. For a subset \(S'\) of cells, let \(I(S')\) be the expectation of the corresponding product. Then with \(M\) the total number of cells,
\[
                   I(S')\le I({\rm all})^{|S'|/M}.                \tag{176}
\]
In a coordinate direction reflect across opposite cell-boundary planes half a period apart. Conditional on the tangential links on the planes, the two open halves, including links normal to the planes, are independent reflected copies. This follows by splitting the Wilson action, since no face uses both interiors and the boundary weights are invariant. Schwarz bounds \(I(S')^2\) by the two expectations with either half reflected onto the other. The two new numbers of occupied cells sum to \(2|S'|\). For a strictly positive function maximize \(I(S')/I({\rm all})^{|S'|/M}\), then among maximizers the number of neighboring cell pairs of like occupancy. Both reflected copies must again be maximizers. Their average number of like neighbors is strictly larger if a pair crossing a reflection plane had different occupancy, since all interior pair counts average back to their original counts and boundary pairs now agree. This holds also counting both faces on a two-cell cycle. Any adjacent mismatch would allow such a reflection. Thus a maximizing pattern of the selected kind is constant, proving (176). Add a positive constant and send it to zero for the general case.

Conditionally on the fine links the event of at least one failure in the middle half of a cell has probability a function of its interior links. The dependence at one step before the projection, including the bases and fit test, uses boundedly many surrounding parent layers, by VII.1 and the definitions just cited. The preceding fields use geometrically fewer coarse layers at the scale in question, since the descended radius is bounded by \(C\sum_{i\le j}L^i\le C' L^j\) in fine units. The event expanded by \(16R_j\) still has this interior support for large \(h\). The same estimate applies to the independent random draws needed. Thus the conditional probabilities multiply on distinct cells. The laws and these probabilities translate at cell spacings, since the block grids and lump intervals do, with cell spacing a multiple of \(L\) at level \(j\). This uses only the **unmarked** draws, so there is no assumption about a nonlocal attached component. Null fallback choices can use the equivariant cell centers as in VII.1.

In (176) take that conditional probability as the one function. Discard from \(I({\rm all})\) all factors except the translates with even offsets in all four axes. These are translated copies of the original function whatever the reflection rule would have produced for the other cells. The integral of this subproduct is the occurrence probability in the indicated fraction of cells by conditional independence, hence bounded by (175). Thus \(I({\rm all})\le e^{-c X_j M}\) by the side comparison. To cover the prescribed sites \(S\), use a bounded number of grid offsets to place each in a middle half, for instance four quarter-period offsets rounded to sites in each coordinate. At most \(C_L\) prescribed sites can lie in any one cell by separation and the upper bound on \(B_j/R_j\). For some grid and a single parity class we therefore have at least \(c_L |S|\) distinct occupied cells with prescribed sites in their middle halves. Use an original function on that parity class and (176) on this subset. This proves (174).

**PROVED, the inherited records.** Let \(Y_j\) be the actual hull. Enlarge it by the origins of all plaquettes with chord at least \(\epsilon\), obtaining \(Z_j\). Then for the same separation as in (174),
\[
                    \Pr(S\subset Z_j)\le e^{-c_0 X_j |S|}.         \tag{177}
\]
At zero every such site is a failure since \(R_0\) is large compared to the lump diameter. For the induction suppose \(z\in Z_j\) is not a failure. It is then in \(Y_j\). There are no sites of the upper cut \(C\) or bad-bond parents within \(4R_j\) by XII.1, the frame reach and the definition of the hot core. By `ClusterDefs` 11–27 and `StatesOfAStep` 48–55, within parent distance \(R_j/2+4R_{j-1}/L+2<R_j\) there must be an attached lower site. Follow its attaching chain to a block over \(C\). Until the chain leaves the parent \(3R_j\)-box its sites belong to \(Y_{j-1}\), since the other sources are absent. Each step in lower distance is at most \(10R_{j-1}\). One can select at least **four** such sites with mutual lower distances at least \(100R_{j-1}\). Indeed before exiting, the lower displacement from the start must reach at least \(L R_j\), using centered blocks, \(R_{j-1}\le R_j+1\) and the large \(L\) of VI.1. Use first crossings of displacement \(0,200R_{j-1},400R_{j-1},600R_{j-1}\), with overshoot at most \(10R_{j-1}\). Selections from different parents in \(S\) are also mutually separated by the parent separation.

For \(S\ne\varnothing\), if at least half the sites fail, use a union bound and (174) giving \(2^{|S|} e^{-c X_j |S|/2}\). Otherwise select at least half the parents with these four children each. Each selection is among at most \(\exp(C_L |S|\log X_j)\) choices including the parent list. Induction bounds the cost for each by \(e^{-2c_0 X_{j-1}|S|}\). Choose \(c_0<c/4\). Since \(X_{j-1}\ge(1-o(1))X_j\) uniformly and \(\log X_j=o(X_j)\), the sum of these bounds is at most the right side of (177) for sufficiently large \(h\). There is no independence requirement between failures and inherited records.

For every fixed \(K_0\ge100\), with probability tending to one uniformly as \(h\to\infty\), **every** component of \(Z_t\) under steps of length at most \(K_0R_t\) has diameter less than \(n/100\). Indeed any violating component has a maximal \(100R_t\)-separated subset connected by steps at most \((K_0+200)R_t\) and with diameter at least \(n/100-200R_t\), by projecting paths to the subset. It contains a simple path with at least \(c_{K_0}n/R_t\) sites. Count ordered paths of that length from all roots at cost \(n^4(C_{K_0} R_t^4)^{\lceil c_{K_0} n/R_t\rceil}\), decreasing the constant for rounding. Apply (177). Its exponential gain dominates since \(\log n=O(X_t)\) and \(n/R_t\to\infty\). This argument permits any fixed small \(\epsilon\), without changing the SA table.


### XII.3 · A vacant collar with positive density

**ARGUED** A typical state has a place to make the cut by XII.2. That is only half of what is needed. After copying the fields in two separate regions the **new** field may have no typical history at all. A positive unmarked density there would be insufficient if all its marks crossed the proposed cut. The following construction goes a finite number of levels back and gives the necessary uniform lower bound. It does not assume a lower bound on any individual cluster factor.

**PROVED** Let \(R=R_t\) for this subsection and let \(S\) be any set of sites of the stopped torus. There are a fixed constant \(K_1\) and sufficiently small fixed \(\epsilon>0\) such that if \(U\) has all plaquette chords \(<\epsilon\) within \(K_1 R\) of \(S\), then, as a density in \(U\) against product Haar,
\[
       \frac{\Pr(U_t\in dU,\ Y_t\cap S=\varnothing)}{dU}
                                             \ge c(h,r)>0 .        \tag{178}
\]
This holds almost everywhere on that set uniformly for late \(k\). There is also an upper bound \(C(h,r)\) on the **unrestricted** density. Only the lower bound uses a collar. There is no assumption of a torus-wide gauge making all the original links close to one.

**Proof, a refinement of the prescribed connections.** Work in the flat metric coordinates of \((\mathbb R/n\mathbb Z)^4\) with edges of length one. Use fine grids of step \(L^{-q}\), \(q=0,1,\ldots\), with the integer sites at successive block centers. We construct fields \(U^{(q)}\), starting with \(U^{(0)}=U\), with the following features on the middle half of the wide collar, in units of the original grid.
* Every refined face there has chord at most \(C_L\epsilon\).
* The axial log coordinates of \(U^{(q+1)}\) with respect to \(U^{(q)}\) are bounded there by \(C_L\epsilon\).
* On the **entire** grid after some finite \(p\ge1\), the field \(U^{(p)}\) has all face chords \(<\sigma/2\). The number \(p\) can be chosen independent of the original field and cutoff at this fixed \(n\).

Here are details to supply the last extension, including the possibility of nontrivial topology. A unit quaternion acts on the left of \(\mathbb H\). Use column vectors in \(\mathbb H^N\) with right scalar multiplication, initially one coordinate per original site. We may add unused quaternionic coordinates as needed. We construct a Lipschitz field of orthogonal projections \(P(y)\) onto quaternionic **lines**. At vertices \(z\) use the coordinate line of \(z\), with vector \(e_z\). On the subcomplex of closed unit cubes and all their faces within the outer three quarters of the collar, use the following formula.

For each vertex \(z\) of a cube use nonnegative weights \(w_z(y)\), products over coordinates of \(\cos(\pi s/2)\) or \(\sin(\pi s/2)\) according to the lower or upper endpoint at local coordinate \(s\). They have sum of squares one and agree on common faces after setting absent weights to zero. Let \(U_{zz'}\) be the transport along a fixed shortest coordinate path between any two vertices of a common cube. Choose by the unordered pair, using inverse on reversal and one on the diagonal. All such paths stay inside any cube containing that pair. Set
\[
                 M(y)_{zz'}=w_z(y)w_{z'}(y)U_{zz'} .
\]
This is quaternionic Hermitian, consistent on faces. In any box of a bounded number of original sites here, choose unit numbers \(a_z\) with \(U_{zz'}=a_z a_{z'}^{-1}+O(\epsilon)\) for all needed pairs by tree transport and sorting loops in the slightly larger collar. The implicit constant depends only on the chosen bounded box size. In particular \(M(y)\) is within \(C\epsilon\) in operator norm of the projection onto the unit vector \(p(y)=(w_z(y)a_z)_z\).

Take for \(P(y)\) the spectral projection of \(M(y)\) above \(1/2\). To check this as real linear algebra, a self-adjoint operator within distance \(<1/4\) of a real rank-four projection has four eigenvalues in \([3/4,5/4]\), all others in \([-1/4,1/4]\), by the variational principle. Its selected projection commutes with right quaternion multiplication, so has quaternionic rank one. It is within \(C'\epsilon\) of \(p(y)p(y)^*\) and uniformly Lipschitz in each cell. Indeed integrate the complexified real resolvent around the circle of radius \(1/2\) about one, dividing by \(2\pi i\). Diagonalization gives the projection, the two resolvents of any pair are bounded by four there, and the difference is their product with the matrix difference between them. The cell matrix has bounded derivatives and only boundedly many nonzero coordinates. These assertions include the original vertices.

Extend \(P\) to the missing cells in increasing dimension, keeping all already defined faces. For a cell of dimension at most four whose boundary has a Lipschitz field of line projections, one can find a fixed quaternionic vector \(v\) such that \(\|P(y)v\|\) stays bounded below on the boundary. Indeed take \(\|v\|\le1\) uniformly in the real ball of the finite current space. At any point the probability of \(\|P(y)v\|\le 2b\) is at most \(C_N b^4\) by integrating on the four-dimensional range and orthogonal complement. A boundary net at a sufficiently small constant times \(b\) divided by one plus the Lipschitz bound has size \(O(b^{-3})\) with constant depending on the Lipschitz bound. This uses just the faces of dimension at most three. Choose \(b>0\) small and apply the union bound and Lipschitz continuity, also for the two-point boundary in dimension one. Then \(s(y)=P(y)v/\|P(y)v\|\) is a Lipschitz unit section there. From the cell center toward boundary point \(y\) at fractional radius \(u\in[0,1]\) use the line of
\[
                      \cos(\pi u/2)e_{\rm new}
                              +\sin(\pi u/2)s(y)
\]
with a fresh orthogonal coordinate. This is Lipschitz: radial changes are bounded by a constant times their size, and the angular change is multiplied by \(O(u)\), compensating the factor \(1/u\) for radial projection to a cube boundary using the sup norm. Precisely, compare first at the smaller radial parameter, then change radially, using \(u|y-y'|\le C\) times the distance of the original points at radii \(u\le u'\). Adjacent faces with common values have a finite uniform Lipschitz bound on the boundary by joining points through their intersection, or by separation on opposite faces. Thus extensions agree and the resulting field is Lipschitz on the whole torus by segment subdivision. Its bound may depend on \(n\) but is uniform in the input since the number and dimension of cells are bounded there. This construction needs no global section on the four-torus.

At all grid points in the union of the refinements choose one unit column \(s_y\) in the line, the same at all resolutions, using \(e_z\) at the original sites. On the refined grids \(q\ge1\) define a link from \(y\) to \(y'\) as
\[
                    \frac{s_y^*s_{y'}}{|s_y^*s_{y'}|}
\]
with arbitrary unit value at zero, where \(*\) denotes conjugate transpose. In a bounded box of the middle collar, a unit section \(P(y)p(y)/\|P(y)p(y)\|\) differs from \(p(y)\) by \(O(\epsilon)\). Write the chosen columns as this section times right phases \(g_y\). Consecutive refined points have \(p(y)^*p(y')\) real and bounded below by a positive constant, since the weights are nonnegative and vary by \(O(1/L)\) between these points. Along a grid bond the weights lie on one original closed cube, giving in fact the cosine of half pi times its length. Thus the refined links in this box equal \(g_y^{-1}g_{y'}+O(\epsilon)\), uniformly in the refinement. At original sites \(g_z=a_z^{-1}\), so the given original links have the same estimate. On each axial path to and from a bond between two successive grids the phase products telescope. For an interior chord the ideal product is one, and for a crossing the ideal product is the upper link up to \(O(\epsilon)\). The paths have length \(O(L)\). This proves the first two features, using also the local minimal-log estimate. Only bounded original boxes with a fixed extra margin were needed here.

Finally, on any very fine plaquette globally, use the projection of one unit vector at its first vertex, normalized, as the section at all four corners. Its variations are \(O(\operatorname{Lip}(P)L^{-q})\) by the uniform Lipschitz bound, so each link up to phases is this close to one. This proves the last feature at some uniform \(p\). One can take the worst bound over all \(S\) and the finitely many \(R\)'s for fixed \(h,r\). This is an existence and positive-volume construction. The volume bound below is pointwise and does not require a measurable selection of all these gauges.


**PROVED, realizing the collar in the forward law.** In the preceding construction choose \(\epsilon\) so small that the first two bounds with an extra factor of two, and the frame bound of XII.1 applied to the first bound, put the upper chords strictly below \(\sigma\) and the mark deviations strictly below \(5b_*/8\), with fixed slack. The argument permits every finer link at the \(p\) grids to vary within a fixed cap about the proposed value. Indeed the finite products of \(O(L)\) links in an axial coordinate and of four in a curvature have Lipschitz bounds in the maximum link distance, and near identity the log is Lipschitz. The frame only needs its upper bound at the perturbed curvature. Choose a sufficiently small cap to retain all bounds, including global coldness at level \(t-p\). Keep \(U\) itself fixed. The construction only used its local small chords.

We justify that a constant \(K_1\) in **original** units of \(R\) suffices regardless of \(p\). Across step \(t-q-1\) to \(t-q\), represent finer sites by their positions in the original grid. The distance from a site to its parent is at most \(L^{-q}\). By (67) we have \(R_{t-q}\le C(1+q)R\) with a uniform constant for \(0\le q\le t\). Hence
\[
               \sum_{q=0}^{p-1} L^{-q}(R_{t-q}+R_{t-q-1}+1)
                                                 \le C_3 R .       \tag{179}
\]
In particular all the frame boxes in the inner quarter of the collar stay in its middle half for \(K_1\) large. There are no upper hot cores there, and there are no bad parents there, almost surely under the mark choices for the fields just constructed. In checking hot lumps allow the fixed lump diameter and a plaquette neighbor, absorbed in \(R_j\) for large \(h\).

To trace the remaining possibility, a hull site at step \(t-q\) is within \(R_{t-q}/2\) of a stored block. This block belongs to the cut or is within lower distance \(4R_{t-q-1}\) of a site of an attached component, by `ClusterDefs` 11–27. Each such site is either in a cut block, a bad origin or a previous hull site. Thus starting at \(S\), unless one encounters a cut or a bad bond, one reaches the prior hull within original distance at most \(10L^{-q}(R_{t-q}+R_{t-q-1}+1)\) per step. Choose \(K_1\) so that even the sum with the local testing margins remains inside the indicated collars. The trace reaches the empty hull at \(t-p\) since the field there is cold. This proves the required absence of marks. This backwards trace does not need to decide the connectivity of the attached component.

For \(k>h+p\), each selected grid field, including the finest of these \(p+1\) fields, has a forward transition into it. Given previous data, each link density is between \(e^{-2T.{\rm coupling} X_j}\) and \(e^{2T.{\rm coupling} X_j}\) at the transition from level \(j\), by the mean norm bound one and the normalizing integral. This holds for almost every previous state, averaging the admissible bases. For any null exception one may take the local fallback described in VII.1 to compute the unmarked path density. The path therefore has a lower bound against product Haar independent of \(k\) for these fixed finitely many grids, by (67). The marks do not affect those unmarked transitions, and all contributing marks obey the forced vacancies. In particular the lower bound applies to the integral over the product of the link caps constructed for each such \(U\). The cap volumes are positive at the fixed sides and uniform. Formally first use the Borel event of the local strict inequalities on the fields and global coldness at the finest selected grid. For each \(U\) its section contains the indicated product caps. Fubini then proves (178). The one final forward transition alone gives its stated unconditional upper bound. This proves (178) without requiring any lower bound on a history whose length tends to infinity.


### XII.4 · Cutting the records and retaining the two tests

**PROVED** We work at the stopped level with \(R=R_t\) and use \(\epsilon,K_1\) from XII.3. All constants of the rest of XII may depend on \(h,r\). There are finitely many choices of regions at the fixed upper side \(n\), however large. We will not have to count a set of possible labels uniformly in \(k\).

Use the graph with sup-distance-one neighbors. For a region \(A\) let \(\partial A\) include both endpoints of every edge crossing out of \(A\). Denote the wall \((\partial A)^{+8R}\) by \(H_A\) and put \(M_A=A^{+(K_1+20)R}\). A valid cut will have the following two properties.
* In distance \((K_1+10)R\) of \(\partial A\) all face chords are \(<\epsilon\). This is a condition on links based in \(M_A\).
* \(Y_t\cap H_A=\varnothing\).

Each band of (158) is contained in a region \(A\) admitting this cut with probability tending to one as \(h\to\infty\), and we may require \(M_A\) to lie within time \(n/8\) of its band center. To see this put \(K'=K_1+100\) and use the last conclusion of XII.2 with \(K_0>5K'\). Enlarge the band first to the time interval of radius \(n/32\). Include the \(2K'R\)-neighborhoods of all \(Z_t\)-components coming within \(2K'R\) of that interval. These are the only additions to \(A\). Every included site of \(Z_t\) has its \(2K'R\)-ball contained in \(A\), and every other site of \(Z_t\) has distance greater than \(2K'R\) from \(A\) by component separation. Since \(R=o(n)\), the diameter bound \(n/100\) gives the time restriction on \(M_A\). This proves the assertion and the separation of \(M_A\)'s for opposite choices.

**PROVED, conditional comparison at a valid cut.** Fix such a candidate \(A\), its field data \(u_A\) on links based in \(M_A\) satisfying the first property, and require its wall vacant. A test \(F\) of the band data takes values in \([0,1]\). Conditional on \(u_A\) and the vacancy, its mean is within a factor \(e^{4n^4}\) of its conditional mean after also fixing **all** the remaining links and all records outside \(A\), for almost every contributing choice. This very coarse estimate is sufficient. It has no dependence on the types of the label spaces.

Here is the verification using ED. Given \(u_A\), separate the remaining variables into the inside choice \(i\) of support and labels in \(A\), and the exterior choice \(e\) of all links not already fixed and the outside support and labels. The reference measure on the two choices is a product, summing over the two support sets and taking the label product measures. The domain of nonzero density is a product as well. Indeed the wall contains no support. All hot lumps and their required thickenings stay on their respective sides, since they come from a hot plaquette, have fixed diameter, and we have the small-face condition with a wider collar. The \(R\)-components in the hull are separate. Thus ED 85–87 splits, and by ED 168–172 each nonzero-factor condition uses just the links with both ends in its component and its own labels. This also shows that the positivity of any inside choice is unchanged by the admissible outside choice. Products over no components are one.

Write \(D(i,e)\) for the marked density there. For two choices on each side its cross ratio satisfies
\[
 e^{-4 n^4}\le
          \frac{D(i,e) D(i',e')}{D(i',e) D(i,e')}\le e^{4 n^4}.     \tag{180}
\]
The cut action and all link-only factors cancel because \(u_A\) is fixed and the other links are exterior. The component factors cancel by the same reading property. For \(y\in A\) compare the log terms \(\phi_y\) holding the interior fixed and varying the exterior. The fields agree out to radius \(R\) and the support and labels there agree by the vacancy. Thus each difference is at most one by ED 118–124, 175–182, with \(n\) much larger than \(2R+2\). For \(y\notin A\) compare with exterior fixed instead, using the wall again. This bounds the sum of log differences as claimed. The small change here is a bound for a difference of nearby site terms even if their separate values at a record are large.

For the conditional conclusion, multiply (180) in cross-multiplied form by \(F(i)\), integrate \(i,i'\) against their reference probabilities or measures, then integrate one of the exterior choices and divide by the corresponding total masses. This yields the asserted factor. The measures are sigma-finite by ED 56–61 and the finite lattice. All contributing conditional total masses are positive finite almost everywhere by normalization. This reasoning also applies to two valid cuts simultaneously. For fixed \(u_{A_0},u_{A_1}\) and both vacancies, an extra requirement on the other band is an exterior condition when making the comparison for either one. Thus the conditional expectation of a product \(F_0 F_1\) is at least
\[
        e^{-8 n^4}\, p_0(u_{A_0})\,p_1(u_{A_1}),                    \tag{181}
\]
where \(p_i\) is the original conditional mean given only its own link data and vacancy. First condition on everything exterior to \(A_0\), keeping \(F_1\) fixed, then do the same with \(A_1\) for its mean. One can test these inequalities against nonnegative functions of the exterior data, so no simultaneous choice at exceptional exterior points is needed.


**PROVED, combining.** In (173) use \(E_0,E_1'\) for the two fine events to avoid confusing them with the upper regions. Take \(F_i\) to be the indicator that its band map in (158) assigns at least \(\alpha/2\) probability to its corresponding fine event. Each has top probability at least \(\alpha/2\), by the single marginal identity. Choose \(h\) large enough that the probability of no cut of the prescribed kind for a given band is \(\le\alpha/4\), and \(\epsilon_n\le\alpha^2/8\). Make this single choice before \(k\to\infty\). For each event one can then choose a particular region \(A_i\) with probability at least \(b=b(h,r,\alpha)>0\) for \(F_i=1\) together with both cut requirements, by the finite union bound. These regions may be chosen separately, after the events and cutoff, since their allowed time strips ensure mutual separation.

Integrate \(p_i\) over its valid link data \(u_{A_i}\) against product Haar. By the upper bound following (178) the integral is at least \(b/C(h,r)\). Assign zero elsewhere. For **every** pair of valid link data the chord condition for \(S=H_{A_0}\cup H_{A_1}\) in (178) is satisfied for any filling of the remaining links. Thus the joint link marginal for those data with both vacancies has density at least \(c(h,r)\) against their product Haar law almost everywhere. This also ensures that conditional versions of the \(p_i\)'s can be used on this product. Apply (181) and integrate to get probability at least
\[
                    c(h,r)e^{-8 n^4}(b/C(h,r))^2
\]
for both tests to succeed together. Now use (158) on this subset of the full marked top. Conditional probability of the fine pair of events is at least \(\alpha^2/4-\epsilon_n\ge\alpha^2/8\) there. This proves (173). Subtracting \(\epsilon_n\) **after** multiplying by the displayed probability would not have worked.

Finally \(N_D,N_{D/2}\) on the fixed physical cube are bounded by a constant depending on \(r\), by the compact bound in X.7 and \(\Lambda\ge1\). If \(D E_1\to0\) on a subsequence, apply (154)–(155) on this cube, with the same \(K,R(y),a_0\) as XI.1. Both slice sets have marginal probabilities bounded below by a fixed \(\alpha>0\), and \(a_0\) has a positive lower bound. But
\[
 \sqrt{1-v}\ \ge\ \langle f_+,K f_-\rangle
   \ \ge\ a_0^2\!\int_{E_+\times E_-} K(y,z)^2\,dy\,dz
   \ =\ a_0^2 N_D\,\mu(E_+\times E_-).
\]
Use \(K(y,z)\le R(y)R(z)\) and the definition of \(E_\pm\). For \(D/2\) odd, \(K^{1/2}\) here is defined by spectral calculus. Its kernel exists in \(L^2\) by \(\operatorname{Tr}K<\infty\). The norm and Schwarz bounds used in (155) hold almost everywhere by composition, with no pointwise positivity requirement on the half kernel. This contradicts (173) and proves (172).

**ARGUED** The result concerns the same couplings at each larger size. It does not infer an estimate at a target length by approximating that length on a mesh whose gap constant decays faster than its spacing. We have a dense set of physical sizes, including every positive even integer, with a cutoff-uniform bound at each. This alone is insufficient to pass to other lengths. It is even further from a lower bound on \(E_1/a\) **uniform in** \(r\) as \(r\to\infty\). The cost of copying a whole box was allowed precisely because \(r\) stayed fixed.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Only the elementary constants in XII. Files `scratch/CollarArithmetic.lean` and `scratch/CollarArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.61 1.61 1.64. Command `~/.elan/bin/lean -j1 -M 4000 CollarArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.mirrorRadii' does not depend on any axioms
'R2456.separatedTests' does not depend on any axioms
'R2456.collarExtension' does not depend on any axioms
```


## Experiment XIII · retain the spectrum using only ordinary link probabilities

**ARGUED** Here is the result I would use to change the problem given to a solver. XII still had records whose definition used arbitrarily many levels. A finite list of correlation functions might miss even a single light singlet. A norm of a density at a resolution fixed *before* the fine cutoff would be more useful. It matters which norm, and which density. Square root **pointwise** first, then regard the result as a matrix. On a joint distribution of discrete observations this means taking the square root of every probability in a table, including the very small ones.

### XIII.1 · What the observation measures

**PROVED below, given VI.1, X.2–3 and XII.1.** Fix \(r=2m L^{-d}\) as in XII and \(D=r L^k\). Everything in XIII is on a single periodic Wilson cube at a time. No sources or twists are used to define the probabilities. Use \(H\) in XIII for a **resolution index**, \(d<H\le k\), and put \(n_H=rL^H\). Run the ordinary unmarked kernel of VII.1 to level \(k-H\). Take the links based in each of two time intervals on that torus of side \(n_H\), with centers \(0,n_H/2\) and radius
\[
                          \lfloor n_H H^{-1/12}\rfloor .             \tag{182}
\]
Take \(H\) sufficiently large that the intervals are disjoint. Use time translation by half the period to identify their spaces. Let \(\nu=\nu_{k,H,r}\) be their joint law, \(\pi\) the common marginal. Let \(A_\nu\) be the operator on \(L^2(\pi)\) with kernel
\[
                         \sqrt{d\nu/d(\pi\otimes\pi)}.
\]
Equivalently use square roots of joint densities against product Haar on the two bands. Changing the two underlying measures this way is isometric by multiplication by the marginal square roots. Densities are strictly positive almost everywhere by the last step or the bare Wilson density. The operator is real symmetric and Hilbert–Schmidt of squared norm one. It need not be positive as a quadratic form.

Write \(\sigma_i\) for its singular values in decreasing order, starting at zero, with multiplicities. Put \(p_i=(\lambda_i/\lambda)^D/N_D\) in the same order on the fine periodic spatial cube. There are a common probability space and isometric embeddings of both single spaces into its real \(L^2\) such that, extending by zero on the orthogonal complements,
\[
 \left\| A_\nu-
       \frac{(T/\lambda)^{D/2}}{\sqrt{N_D}}\right\|_{\rm HS}
             \le C_r H^{-1/192},\qquad
 \left(\sum_i|\sigma_i-\sqrt{p_i}|^2\right)^{1/2}
             \le C_r H^{-1/192}.                                  \tag{183}
\]
Here \(H\) is sufficiently large depending on \(r\), uniformly for \(k\ge H\). Statements about \(H\to\infty\) always include this uniformity. The embeddings respect electric flips and spatial translations by a whole number of blocks of side \(L^{k-H}\) in fine units, with vertex gauges averaged as specified below. Fine translations are thus compared modulo the coarser periods. In particular there is no mixing of distinct electric characters in the error estimate. The theorem also gives, for example,
\[
 \begin{split}
       \sigma_0^2&=N_D^{-1}+O_r(H^{-1/192}),\\
       \operatorname{Tr}(A_\nu^4)&=N_{2D}/N_D^2+O_r(H^{-1/192}).
 \end{split}                                                       \tag{184}
\]
Here both \(N\)'s use the same spatial cube. The second expression is the exponential of minus the defect for doubling **just time**. The density in (183) uses no knowledge of the vacuum eigenfunction. A lower bound on the first expression gives an *upper* bound on the excited trace.

**ARGUED** The two directions in (183) matter. A stochastic observation can erase a state. Observing a whole interval can also add correlations which would be absent on the central slice. These have opposite effects on some proposed tests. We prove estimates separately for both. The slow power in (183) is for definiteness. Neither it nor the unspecified constant is a practical numerical prescription.

### XIII.2 · A short enlargement of a slice

**PROVED, an abstract estimate.** In vacuum units write \(P=T/\lambda\), \(b=D/2\), \(K=P^b\), \(N=N_D\), \(r_l(x)=\|P^l(x,\cdot)\|_2\) with Haar as reference. Assume \(N_{\lfloor D/4\rfloor}\le C_r\), true here by X.7. For small enough \(s/D\) and positive integer \(s\), enlarge each slice to a full window of radius \(s\), including all links between its two spatial end slices. Given the two central slices under the actual periodic probability, its law on the windows, **including** the central slices, differs from independent draws of each window given just its own center by at most
\[
                       C_r\sqrt{s/D}                               \tag{185}
\]
in mass of variation. Conditional independence is only approximate. The draws in this statement can use the exact one-window conditional law, so marginals including the center are exact.

**Proof.** For \(l=b,b-s\), our preliminary simulation of one arc of length \(s\) starting at \(x\) uses endpoint probability
\[
              Q_l(x,du)=P^s(x,u)r_{l-s}(u)\,du/a_l(x),
                  \qquad a_l=P^s r_{l-s}.
\]
Everything divided out is positive. Use the actual Wilson bridge for the interior given endpoints. The conditional interior law follows by factoring the nearest-neighbor action and includes the temporal links. Let
\[
 B_l(x,y)=\int\left|
       P^s(x,u)P^{l-s}(u,y)\,du - Q_l(x,du) P^l(x,y)\right|,
\]
the norm of the difference as measures in \(u\). Then
\[
              \|B_l\|_2^2\le N_{2(l-s)}-N_{2l}\le C_r s/D .         \tag{186}
\]
Indeed at fixed \(x\), set \(h_u=P^{l-s}(u,\cdot)/r_{l-s}(u)\), a unit vector. Its \(Q_l\)-mean is \(P^l(x,\cdot)/a_l(x)\). Jensen bounds the row integral of \(B_l^2\) by \(a_l(x)^2\) times the mean squared distance to that mean, equal after multiplication to \(a_l(x)^2-r_l(x)^2\). Integrate and use contraction. For the last inequality, \(2(l-s)\ge D/2\) when \(s/D\) is sufficiently small. For a ratio \(e^{-E}\le1\), use \(1-e^{-2s E}\le 2sE\) and \(\sup_{E\ge0} E e^{-D E/4}\le C/D\), then sum at time \(\lfloor D/4\rfloor\). Zero eigenvalues have no contribution.

On the arc of length \(b\) from \(x\) to \(y\), sample the two short pieces independently using \(Q_b(x,\cdot)\) and \(Q_{b-s}(y,\cdot)\). The mass of variation in the two short endpoints, with the conditional laws multiplied first by \(K(x,y)\), is bounded by
\[
                   B_b(x,y)+\int P^s(x,u) B_{b-s}(y,u)\,du .
\]
To check, in \(P^s(x,u)P^{b-2s}(u,v)P^s(v,y)\) replace the last split first, then the first split, using the triangle inequality and that the new last law has mass one. The displayed error has \(L^2(dx\,dy)\) norm \(O_r(\sqrt{s/D})\) by (186) and contraction. Multiply by \(K(x,y)/N\) and integrate, using \(\|K\|_2=\sqrt N,\ N\ge1\). This pays for replacing the arc under the opposite-slice probability. Repeat on the reflected arc. Given the centers the two arcs are independent, so the costs add. Interiors of the short pieces are obtained by the same bridge laws in both descriptions.

The resulting simulation is independent at the two centers. Its integrated error bounds the error for either single window, jointly with its center, by restriction. Thus replacing both preliminary kernels by the actual one-window conditional kernels costs at most twice the error again. This proves (185), without using any vacuum lower bound. The same argument works with independently randomized local readouts of the windows.

**PROVED, forward comparison.** Write \(\mu\) for the opposite-slice law and \(\rho=\mu_1\). There is a probability kernel \(F\) taking a fine center to a band of (182), with \(\rho F=\pi\), such that
\[
       \|\nu-\mu(F\otimes F)\|_1\le C_r H^{-1/24}.                  \tag{187}
\]
In fact use the actual joint experiment of unmarked blocking from the fine law. By VII.1, each readout uses its own fine window of radius \(s\le D(H^{-1/12}+C/n_H)+2\) and independent local randomization. Apply (185) with the conditional readout given only its own center. The two conditional laws agree after translation by half a period since the grids align. One may also average each fine center by an independent Haar vertex gauge after recording the band. The original fine \(\mu\) is invariant under these two averages. If using the averaged version of \(F\), first average the input gauge independently in (187), which leaves the product output there unchanged.

We take this latter version. The resulting single joint law \(\rho(dx)F(x,du)\) is invariant under simultaneous center flips, using the aligned seams of X.4, and translations by any integral number of final blocks in space. Indeed every earlier grid and lump partition is then translated by a multiple of its period, and the final output links are simply translated. Here the term period for a lump partition means its repeating block size. The Wilson law and the independent input averaging respect these operations. A translate of the chosen seam can differ by vertex gauges. On the gauge-invariant subspaces the translated and original actions agree.


### XIII.3 · Forgetting the early history

**CITED and PROVED.** We give the reverse comparison. For the \(h,t,n,n_j,X_j\) of XII choose
\[
 h=\lfloor(\log_L H)/5\rfloor,\qquad j_*=k-H,\qquad q=t-j_*=H-h.
\]
Thus \(n\asymp_r H^{1/5}\) and \(n_H=nL^q\). In this argument the law of the stopped field on side \(n\) can be very far from globally cold. No global approximation by a weak Gaussian field is made.

The extra information we use from the **same scored tower** is in `MomentsOfTheFlow` 24–48, `ResponseOfAStep` 19–24, 75–77 and `ExpansionOfTheResponse` 10–55. At each positive level the score of a label is a fixed \(s_1>0\) plus the sum of the scores of its recorded lower labels, with empty padding scoring \(s_1\). At the bottom the score is zero. The constant \(s_1\) is fixed by the response parameters chosen before the floor. The total score \(S_t\) at the stop satisfies
\[
                 \mathbb E e^{S_t}\le
                        \exp(C n^4\log X_t).                       \tag{188}
\]
To see this, repeat the calculation of (71) for the stage density of XII.1 with the exponential of the total score inserted. Use the `price` of `ExpansionOfTheResponse` 20–34 in place of ED 197–210 with all components selected. It inserts exactly that exponential. Drop the savings for the lumps and excess length, retain the far-term bound and sum over all supports. The empty support has score zero. Divide by the same lower bound on \(J_{t,n}\) used in (175). This proves (188) including on the indicated non-power sides. The estimate `MomentOfTheMajorant` 8–17 has a related purpose and specific periods. Its use is unnecessary here.

Call an ancestry of length \(q\) a sequence starting at a site of \(Y_t\) and following actual stored labels down by one level each time to a site of \(Y_{j_*}\). It costs at least \(q s_1\), even if \(j_*=0\). Thus
\[
       \Pr(\text{an ancestry of length }q)
           \le \exp(C n^4\log X_t-q s_1)\le e^{-cH}               \tag{189}
\]
eventually, since \(n^4\log X_t=o(H)\).

**PROVED, what deletion does.** Given the unmarked field at \(j_*\), use the actual forward draws of bases, links and bad bonds from that level through \(t\), but start the support at \(j_*\) empty. This does not change any of those draws. In the absence of a length \(q\) ancestry, the **entire marked state** at \(t\) is unchanged.

Here is a point about this assertion. It is insufficient to follow only the direct parent of a stored link. The decisions to attach a component and retain adjacent labels may have been made far along a chain. Fix the draws. The recursion of `ClusterDefs` 11–27, `StatesOfAStep` 35–55 is monotone in the input support and in the bad and cut sets as far as sets are concerned. Consider a full \(R_j\)-component of \(Y_j\). All stored blocks whose padding contributes to it belong to it, since the padding radius is at most \(R_j\). Any attached lower chain contributing to one such block has **all** its site parents stored in the same component. Indeed parents of consecutive sites have distance at most \(10R_{j-1}/L+2<R_j\), and a stored block reaching a chain site has distance at most \(4R_{j-1}/L+2<R_j\) from its parent. A stored block coming from the cut already has a direct source. Moreover if any lower support site has parent in these stored blocks, its entire \(R_{j-1}\)-component has parents there. The site is either over the cut or within \(4R_{j-1}+O(L)<10R_{j-1}\) of the attached set. Its component is then attached, and the same chain argument applies.

Consequently the lower components needed to generate the chosen full component, and every lower label used in its records, are among the labels **stored by that component**. The property also holds for the indicator of storage and the presence of a stored neighboring link, since any adjacent stored blocks belong to one component. Follow this assertion down, starting with all components at \(t\). Every visited site of a needed component has an ancestry to it from the top, because all sites of each such component are stored. Without a length \(q\) ancestry no component is needed at \(j_*\). Working back up, the needed full components are therefore reproduced, including the padding, link indicators, bases, bad sets and labels. Monotonicity excludes any new sites. This proves the assertion. It is a deterministic deletion argument on the sampled supports. No density with an artificially empty support is used as a conditional law.

**PROVED, spatial reach of the truncated history.** It suffices for (158) to simulate the restriction of that top state to its two bands of radius \(C\sqrt n\). Except on a set of probability \(\le C_r e^{-c_r\sqrt n}\) one can do this from the two unmarked bands of (182), by independent stochastic maps. We justify the reach and the error in detail.

For \(j_*<j\le t\) put \(d_j=\sqrt{n_j}\). Except with probability \(\le C\exp(-c\sqrt n)\), every \(R_j\)-component of \(Y_j\) has diameter less than \(d_j\) at every such level. Indeed use (177) and the separated path argument after it with target \(d_j\), with \(Y_j\) in place of \(Z_j\). A connected subset of \(Y_j\) with this diameter yields a path of at least \(c d_j/R_j\) separated sites with step at most \(201 R_j\). The count is at most \(n_j^4(C R_j^4)^{\lceil c d_j/R_j\rceil}\). This gives \(\exp(-c' X_j d_j/R_j)\) after reducing constants, since \(d_j/R_j\to\infty\), \(\log n_j=O_r(X_j)\) and \(R_j\) is of order \(X_j^{1/100}\). Sum over \(j\) using \(n_j=n L^{t-j}\). This holds on the true full draws before any deletion.

To be explicit about local generation, suppose the desired restriction at level \(j\) has time radius \(w_j\) in that grid. For its marked data it is enough on this event to retain parent sites out to \(w_j+C d_j\) and the corresponding lower sites, with a fixed multiple of \(R_j+1\) additional parent layers for computing the draws. Consider any stored block or padding at a requested site. Everything used to certify its attachment, including entire attaching paths, has parents in the same component by the preceding paragraph. The component stays in the enlarged strip. For a link indicator one also needs the adjacent stored status. To determine absence of storage one may simply restrict the sets in the recursion, discarding sources outside the enlargement. This can only shrink the sets. All required positive witnesses remain, which proves equality in both directions. The labels of requested stored blocks are filled with the exact lower data over those blocks. Use exact draws only where their entire local neighborhoods are present. This can be implemented by taking cuts, bad bonds and lower support only in the enlarged interior and applying the set formula to them, filling the required records by `blockConfigAt`. The same argument works in the recursion begun empty since its sets are subsets of the true ones. An attaching path there lies inside an actual full component at this level.

The unmarked forward draws use bounded parent neighborhoods as in VII.1, even for the base choices. The additional bad-bond draws are independent given the adjacent fields, with locations tested by the hot core and the mirror frame. In particular the mirror frame need only read a box of radius \(O(R_j+1)\) even though the minimizing problem **inside** that box may be expensive. These local tests use their full input, so we never extend an unknown exterior to guess whether a given site is hot. The radius requirement going down one step is covered by
\[
                       w_{j-1}=L(w_j+C' d_j)
\]
with outward rounding and large fixed \(C'\). First use this recursion to determine the needed regions, then generate the draws upwards in them. Starting with \(w_t=C\sqrt n\), all fractional radii are bounded by \(C''/\sqrt n\) by summing \(\sum_{u\ge0}L^{-u/2}\). The two sets of draws stay disjoint throughout, and \(C''/\sqrt n=o_r(H^{-1/12})\). Bad-bond probabilities are measurable there, either by the tower measurability or by factoring the full following draw locally. For the latter, marginalize the finite bad set to the bond, and extend a specified local field outside its reading region by identities. This gives a measurable function independent of that extension.

Couple these maps to the true experiment by using the same local randomness. Given the unmarked initial field at \(j_*\), the full draws above it can indeed be sampled without its histories. When a local base set is empty use the same fallback as VII.1. Optional arbitrary completions of a failed synthetic record are immaterial, and the countable finite-grid operations just described are measurable. On the intersection of the two high-probability events the simulated top restrictions agree with the true ones. This proves the asserted comparison in joint variation with an extra factor of two.

**PROVED, reverse comparison.** Compose the two simulations with the two marked-band maps of (158). They yield probability kernels \(J_0,J_1\) such that
\[
           \|\mu-\nu(J_0\otimes J_1)\|_1
                            \le C_r e^{-c_r(\log H)^2}.             \tag{190}
\]
Indeed the cost of the simulations is bounded above, (158) applies to the true top restrictions and unconditional gauge averaging preserves \(\mu\). The error in (158) is superpolynomial in \(n\asymp_r H^{1/5}\), with the indicated exponential in the squared log. Values of its kernels on exceptional inputs may be taken arbitrarily. Importantly, (190) has **ordinary, unmarked, stopped Wilson data** on its right. The auxiliary marked measures, including their conditional maps, need not be evaluated to perform the test in (183).


### XIII.4 · A common space, with a bound on the missing states

**PROVED.** On the single joint space \((x,u)\sim\rho(dx) F(x,du)\), embed \(L^2(\rho)\) by reading \(x\), and \(L^2(\pi)\) by reading \(u\). First identify the fine Haar space isometrically with \(L^2(\rho)\) by dividing by \(\sqrt{d\rho/dx}\). Take two independent copies \((x,u),(y,v)\) of this joint space for the kernels. Write
\[
   g(x,y)=\sqrt{\frac{d\mu}{d(\rho\otimes\rho)}}(x,y)
          =\frac{\sqrt N K(x,y)}{r_b(x)r_b(y)},\quad
   f(u,v)=\sqrt{\frac{d\nu}{d(\pi\otimes\pi)}}(u,v),\quad
   Y(u,v)=\sqrt{\mathbb E[g^2\mid u,v]} .
\]
The fine operator in (183) after both isometries and extension by zero has kernel \(g\). This follows by changing both integration weights, and using conditional expectation for the adjoint of the embedding. Likewise the observed operator has kernel \(f\). The numerator for \(Y^2\) is \(\mu(F\otimes F)\). Thus by (187)
\[
       \|Y-f\|_2\le C_r H^{-1/48}.
\]
We claim
\[
        0\le\int (Y-\mathbb E[g\mid u,v])\le C_r H^{-1/48}.         \tag{191}
\]
Nonnegativity holds pointwise by Schwarz. The integral of \(f\) is the affinity of \(\nu\) with the product of its marginals. Apply (190) to both the joint and the product, with an error at most twice as large for the latter by marginalization and telescoping. The affinity of their images is at least the original affinity by (135)'s proof and differs from \(\int g\) by at most the sum of the square roots of these errors. Combine with the bound on \(\|Y-f\|_2\) to obtain (191).

The passage from this small **unweighted** loss to a spectral estimate needs a tail bound. Unit Hilbert–Schmidt norm alone would allow a disappearing spike. Here we have
\[
              \int Y^3\le\int g^3\le N_{D/2}/\sqrt{N}.             \tag{192}
\]
The first inequality is conditional Jensen. For the second use \(K(x,y)\le R(x)R(y)\) as in XI.1, with \(R\) also defined for odd \(b\) as at the end of XII. Thus \(\int g^3=\int g\,d\mu\) is at most \(\sqrt{N}\) times the \(\mu\)-average of \((R/r_b)(x)(R/r_b)(y)\). By Schwarz that average is bounded by its one-variable second moment in \(\rho\), namely \(N_{D/2}/N\).

Now write \(d=Y-\mathbb E[g\mid u,v]\), so \(0\le d\le Y\). We have
\[
   \|g-Y\|_2^2=2\int Yd
       \le 2\left(\int d\right)^{1/2}\left(\int Y^3\right)^{1/2}.
\]
Use (191)–(192) and the compact bounds. The triangle inequality gives the first estimate of (183). For the second, the squared sum of singular-value differences is bounded by the squared Hilbert–Schmidt distance. To recall a proof, in the inner product of the two singular expansions bound the product of the left-vector and right-vector inner products in absolute value by half the sum of their squares. This gives a nonnegative matrix of row and column sums at most one by Bessel. Against the two decreasing sequences its sum is at most their scalar product. Indeed for two initial segments the rectangular sum is at most the smaller length, then integrate over the height of both sequences. Use finite truncations and Hilbert–Schmidt convergence. Expanding the square proves the assertion. For (184) the squared singular lists have \(\ell^1\)-distance at most twice the \(\ell^2\)-distance of the original lists by Schwarz. Their entries are at most one. The fourth-power sum for the fine operator is the stated ratio.

Under the joint symmetry operations of XIII.2 both embeddings intertwine the corresponding actions. The observed operator has range on gauge-invariant functions because its joint distribution is invariant under independent vertex gauges on either band. The lifts of these gauges can be taken block-constant through the earlier grids by the base and endpoint rule of VII.1. Averaging the fine center independently ensures that the single coupling is invariant even under an output vertex change alone, since its lift on the center is removed by the input gauge average. The isometries and their adjoints therefore apply on the invariant spaces, and aligned center and translation restrictions commute there. Projecting a Hilbert–Schmidt difference to character spaces cannot increase its norm. This proves the sector assertion. The argument also controls eigenspaces separated by a gap in the normalized operator. For example, projecting a normalized eigenvector of the fine operator at eigenvalue \(z\) to observed spectral values at distance \(\ge\eta>0\) from \(z\), including the zero part, gives norm at most \(C_r H^{-1/192}/\eta\), by applying the operator difference to that vector.

**ARGUED** This use of (192) is one place where the research method in the adelic comparison paper is particularly helpful. First place both objects over a common probability. The estimate afforded by comparison is in a weak norm, so identify exactly which direction could evade it. The additional bound needed here is an ordinary trace at half time. No arithmetic comparison theorem has been invoked.


### XIII.5 · A finite probability table equivalent to the SA entrance

**PROVED.** For each \(r,H\) partition the single-link group into Borel sets of diameter at most
\[
                   (1+H)^{-1} n_H^{-5}
\]
in the unit three-sphere metric. Use the product bins on the specified bands. Any such finite partition works, for instance nearest members of a finite net of half this mesh with ties broken by their order. Use **the same partition for all \(k\ge H\)**. Let \(a_0\ge a_1\ge\cdots\) be the singular values, padded with zeros, of the real matrix
\[
             \left(\sqrt{\Pr(\text{bin }i,\text{bin }j)}\right)_{ij}.
\]
The second inequality of (183) holds also for \(a_i\), with an enlarged constant. Indeed the last unmarked transition to level \(k-H\) is, given its bases and previous field, a product of the bond densities of VII.1. Each log changes by at most \(C(1+H)\) times the angular change of that link by (67) and the unit norm bound on the mean. This remains true with the resulting multiplicative bounds for marginals and mixtures. For \(k=H\) use the bare Wilson plaquette product and \(\beta_k\le C(1+H)\). Thus the joint density varies by factors \(e^{\pm C/n_H}\) within a product cell. Replacing it by its Haar average there costs \(O(n_H^{-1})\) in variation, hence \(O(n_H^{-1/2})\) in the root kernel. The latter, now constant on cells, has exactly the stated matrix on the normalized cell indicators with null cells omitted, and vanishes on their orthogonal complement. This argument requires no choice of a coordinate chart on the whole group. A general partition need not preserve the symmetry decomposition.

Take
\[
       J=\lfloor H^{1/192}\rfloor,\qquad
       {\cal B}_{k,H}(r)=\sum_{i=1}^{J} a_i/a_0 .                  \tag{193}
\]
Then uniformly as above,
\[
      \left|{\cal B}_{k,H}(r)-
              [N_{D/2}(D^3)-1]\right|\le C_r H^{-1/384}.           \tag{194}
\]
Indeed \(a_0\) is bounded away from zero at fixed \(r\) by (183) and the upper bound on \(N_D\). For the first \(J\) entries use Schwarz with cost \(\sqrt J\) on the \(\ell^2\)-error, and use the upper bound on \(N_{D/2}\) for the change of denominator. For the remaining fine entries put \(b_i=(\lambda_i/\lambda)^{D/2}\). Then \(\sum_i\sqrt{b_i}\le N_{\lfloor D/4\rfloor}\le C_r\), giving \(b_i\le C_r^2/(i+1)^2\). The omitted sum is \(O_r(1/J)\). This proves (194). Summing the **entire** nuclear norm of the observed matrix would not follow from (183).

**PROVED, physical quantifiers.** For the common construction of XII, S1b at *some* integer side is equivalent to
\[
       \exists r\in 2\mathbb N_{>0}:\qquad
        \lim_{H\to\infty}\liminf_{k\to\infty}{\cal B}_{k,H}(r)
                                                 < 1/2000 .         \tag{195}
\]
The outer limit exists by (194) and equals \(\liminf_k (N_{D/2}-1)\). In particular there is no diagonal choice of an increasingly detailed observation as a function of the fine cutoff inside the criterion. Strictness allows one sufficiently fine **fixed** resolution if one can pay for its error.

Here are the two implications. Write \(g(t;B)=\log N_t(B)\) and \(F=\log Z\). The spatial estimate needed is the one of `library/gap-seed-shape.md` 50–79. For clarity, fix two periods and let the other two be \(x,y\). By interchanging the time axis,
\[
 F(x,y)=x(\ell y+\kappa(y))+g(x;y)
       =y(\ell x+\kappa(x))+g(y;x),
\]
where \(\ell=\inf F(x,y)/(xy)\) and \(\ell y+\kappa(y)\) is the log vacuum eigenvalue at width \(y\). Then \(\kappa\ge0\) and \(\kappa\) is nonincreasing. For the latter, \(g(y;x)\) is nonincreasing in \(y\), and
\[
 \kappa(y)=\lim_{x\to\infty} g(y;x)/x
\]
since \(F(x,y)/x\) tends to the corresponding log vacuum eigenvalue, and the log vacuum eigenvalue at width \(x\), divided by \(x\), tends to \(\ell\) by per-site monotonicity in each axis. Thus \((y-x)\kappa(y)\le g(x;y)\) for \(y>x\). The bound \(F(x,2y)\le2F(x,y)\) gives \(g(x;2y)\le[2y/(y-x)]g(x;y)\).

Take \(x=D/2,\ y=D\). If \(N_{D/2}(D^3)-1\le1/2000\), then at the spatial box \(B_j=((2D)^j,D^{3-j})\), with exponents here denoting repetition of sides, \(g(D/2;B_j)\le4^j/2000\). By summing the squared excited weights, \(g(D;B_j)\le(e^{4^j/2000}-1)^2\). The loss for doubling time from \(D\) at that box is \(2g(D;B_j)-g(2D;B_j)\), between \(g(D;B_j)\) and twice it. Telescope the four doublings in order. This gives
\[
   0\le\Phi_2(D)\le
       \sum_{j=0}^3 2^{4-j}\left(\frac{4^j}{2000-64}\right)^2
                       <1/100,                                    \tag{196}
\]
using \(e^u\le1/(1-u)\) for \(0\le u<1\). This proves sufficiency on infinitely many cutoffs.

**CITED and PROVED, converse.** Use row 2080's dyadic contraction `library/gap-phi-engine-astra62.md` 35–74, check `library/cmte-contraction-opus.md` 17–37, 154–178, and kernel report `library/cmteu-kernel-seed.md` 150–154. If \(\Phi_2(D_0)\le1/100\) on an infinite set of cutoffs then \(\Phi_2(2^j D_0)\le(7/10)^{2^j}/70\) on that same set with finitely many initial cutoffs removed. The cited result is at equal coupling and allows odd \(D_0\). In the four-direction telescope with initial side \(2^j D_0\), put time last. The last unweighted loss dominates \(g(D/2;D^3)\) at \(D=2^{j+1}D_0\). Choose one fixed sufficiently large \(j\) for a strict margin in (195), giving a positive even physical side. Use (194) again. This proves necessity. In particular, varying the output side by one fixed dyadic factor permits replacing the strict threshold in (195) by any smaller positive one.

**ARGUED** The unknown input is now the law of ordinary links after finitely specified physical coarse graining, at one physical size. The number of entries at fixed resolution can be enormous. Their probabilities are still evaluated on the true fine law, and the estimates do not give an effective \(H\) at a proposed \(r\). The reduction neither substitutes a bare Wilson action at the coarse scale nor gives permission to inspect a few low-degree loops in the matrix. No inequality of the form (195) has been established.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Elementary fixed comparisons in XIII, including the last strict inequality of (196). The comparisons of probability laws and spectra are hand arguments. Files `scratch/RecordArithmetic.lean` and `scratch/RecordArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.81 1.80 1.69. Command `~/.elan/bin/lean -j1 -M 4000 RecordArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.recordSizes' does not depend on any axioms
'R2456.squaredLossPowers' does not depend on any axioms
'R2456.recordThreshold' does not depend on any axioms
```


## Experiment XIV · a test without diagonalizing any matrices

**ARGUED** It would be easier to prove qualitative independence at long range than to compute a particular excited-state sum with a very small relative error. But the one-time answer in (184) is at time \(D\), and the seed in (194) costs time \(D/2\). Interpolation at **one size** can lose an exponentially large factor. We use a change of the physical side and the entropy of the whole thermal spectrum to get around this. The test below still includes arbitrary joint observations. Dropping that last requirement would need an additional argument.

### XIV.1 · The limiting curves

**PROVED given the compact trace bounds of X.7.** From any cutoff sequence one can pass to a subsequence on which the following limits at every physical side \(r>0\) exist, locally uniformly. Use the integer \(D\) nearest \(rL^k\), or any choice whose scaled side tends to \(r\). Write
\[
 u(r)=\lim\log W(D^4),\qquad g(r)=\lim\log N_D(D^3),\qquad
 m(r)=1-e^{-g(r)},\qquad
 S(r)=\lim\sum_i-p_i\log p_i .
\]
Here \(m\) is the total thermal probability off the vacuum, and zero probabilities contribute zero. The variable \(u\) is used afresh. The limits are continuous, \(u\) is continuously differentiable and
\[
 \begin{split}
   &0\le g(r)\le u(r),\qquad
     u(r)-\tfrac r4 u'(r)=S(r),\\
   &0\le u(r)\le C(1+r^3)\qquad(r\ge1),\\
   &u(r)=4\int_1^\infty S(ra)\,\frac{da}{a^5},\qquad
     \lim\Phi_2(D)=4\cdot16\int_1^2 S(ra)\,\frac{da}{a^5}.        \tag{197}
 \end{split}
\]
All limits use the same subsequence. In particular a constant thermal entropy would cost fifteen times that constant in the doubled cube.

**Proof of the limit and derivative.** On compact positive ranges the separate complex interpolations of VII.5 for \(W\) have uniformly bounded derivatives through order two in each one period in physical units, by X.7. The logarithm on the real mesh also has this property locally along each axis since \(W\ge1\) there and by the first derivative bound on adjacent intervals. Thus by a diagonal subsequence on dense grids and the Lipschitz bounds, \(\log W\) has a continuous limit on rectangles, locally uniformly in the scaled periods. The partial derivatives on the grid converge to the continuous partial derivatives of that limit. Indeed approximate them uniformly by difference quotients as in the proof of (110), with error \(O(h+L^{-k})\) at fixed positive step \(h\), rounded before taking the quotient. The quotients of the limit are therefore uniformly Cauchy as \(h\downarrow0\), and the backward versions have the same limits. Separate differentiability with these continuous partials gives the asserted differentiability. Axis permutation makes all four derivatives equal on the diagonal.

At fixed spatial shape the log of the bulk vacuum eigenvalue per unit physical time is the limit as physical time tends to infinity of log bulk trace divided by that time. This convergence is uniform in the cutoff on compact spatial ranges, allowing time to be rounded. Indeed for time at least one, the remainder in log trace is between zero and \(\log N_{\lfloor L^k\rfloor}\), bounded on those ranges by monotonicity and X.7. Thus the vacuum term in the decomposition of \(\log W\), and hence \(g\), converge continuously as asserted. The finite entropy is
\(\log W-D\partial_D\log W\) with only the time period differentiated, using the interpolating powers of the transfer. Termwise differentiation follows by the same bound at half time as in (186). This gives the first line of (197).

**Proof of growth and integration.** The bound on \(u\) needs slightly more than a per-site bound. At each cutoff take a reference width \(b=L^k\), time \(x=\lfloor b/2\rfloor\). At every larger cube \(D\ge b\), the calculation before (196) with a spatial enlargement from \(b\) to \(D\) gives
\[
           g(x;D^3)\le (D/(b-x))^3 g(x;b^3)\le C(D/b)^3 .
\]
Indeed replace \(2F(x,b)\) there by \((D/b)F(x,b)\), keep \(\kappa(D)\ge0\), and use the same two-direction estimate for \(\kappa(b)\). This applies with the other two sides held at any required intermediate lengths. For any spatial box with all three widths \(\ge D\) up to \(2D\), the same argument gives an upper bound \(C'(D/b)^3\). Since \(g\) decreases with time, the four doubling telescope gives \(\Phi_2(D)\le C''(D/b)^3\). Now
\[
           \log W(D^4)=\sum_{j\ge0}16^{-j-1}\Phi_2(2^jD),
\]
because the per-site log approaches the pressure infimum along dyadic enlargements at each fixed cutoff. Sum the resulting geometric bound. This proves the growth assertion before and after the limit. Integrating the derivative of \(u(r)/r^4\) now proves both integral formulas, with zero boundary term at infinity.

### XIV.2 · How much independence suffices?

**PROVED.** On any limiting curves of (197),
\[
        S(r)\le B(m(r))+16 m(r)\,u(r/2),\qquad
        B(z)=z+2z\log(1/z),\quad B(0)=0.                            \tag{198}
\]
In fact at the fine cutoff condition the canonical distribution on being off the vacuum and put \(m=1-p_0\). For the resulting probability \(w_i=p_i/m,\ i>0\), Jensen on \(\log w_i^{-1/2}\) gives entropy at most \(2\log\sum\sqrt{w_i}\). Add the entropy of the binary choice, at most \(m+m\log(1/m)\). Since \(\sum\sqrt{p_i}=N_{D/2}/\sqrt{N_D}\), this gives the bound \(B(m)+2m\log N_{D/2}\). The log of the last trace is at most \(8\log W((D/2)^4)\) by per-site monotonicity and \(\Lambda\ge1\), first taking even \(D\), which we can always use in the limiting curves. This proves (198). Both (197) and (198) count multiplicities including charged sectors.

**PROVED, a sufficient condition.** Suppose on this subsequence that for all sufficiently large real \(s\),
\[
                    \int_s^{2s}m(b)\,\frac{db}{b}\le 2^{-22}.
                                                                    \tag{199}
\]
Then S1b holds. Indeed let \(U(R)=\sup_{r\ge R} u(r)(R/r)^3\), finite for \(R\ge1\). For \(r\ge 2R\) large, (199) implies
\[
  \int_1^\infty m(ra)\frac{da}{a^2}\le 2\cdot2^{-22},
      \qquad
  4\int_1^\infty m(ra)\frac{da}{a^5}\le 8\cdot2^{-22}.
\]
Split into dyadic intervals, using \(1/a\le 2^{-j}\) on interval \(j\). The second bound also follows by comparison with the first. Use Jensen for \(B\), concave and increasing near zero, with the probability density \(4a^{-5}\). Since \(8\cdot2^{-22}=2^{-19}\) and \(\log 2<1\), this term is at most \(39\cdot2^{-19}\). In the other term bound \(u(ra/2)\le (ra/(2R))^3 U(R)\). Combining (197)–(198) gives
\[
                  U(2R)\le39\cdot2^{-19}+128\cdot2^{-22}U(R).      \tag{200}
\]
Iterating shows \(U(2^jR)<1/3200\) eventually. For example use the weaker coefficient \(1/2\) and \(78\cdot2^{-19}<1/3200\). Choose a fixed integer \(r\) between such a radius and \(5/4\) times that radius. Then \(u(r)<1/1600\), since \((5/4)^3<2\). Hence \(\lim\Phi_2(r L^k)\le16u(r)<1/100\) along the subsequence. This is the required strict margin at one fixed side.

**ARGUED** The gain in (200) is that there is **no** \(r\)-dependent rate in (199), and no initial bound on the number of potentially light states beyond (197). The term that could make entropy much larger than the off-vacuum mass is paid with a smaller cube, and its coefficient is that mass itself.


### XIV.3 · A test on the probability of two sets of ordinary measurements

**PROVED given XIII.** Write
\[
     \mathcal R=\{2mL^{-d}:m\ge1,\ d\ge0\text{ integers}\}.
\]
On a further subsequence the joint laws of **any finite list** of ordinary unmarked levels on each \(r\in\mathcal R\) converge in total variation. Here levels are indexed by their physical mesh \(L^{-H}\), so the field is at the \(k-H\) step. For each fixed largest \(H\) the law there has an equicontinuous density bounded above and below by positive constants depending on \(r,H\), by the last-transition calculation of XIII.5. Take a uniformly convergent subsequence. The transition to any coarser level is a fixed rule for the bases and means, with exponent depending only on the flow number \(x_{k-H}\) at that level. Along a further subsequence these numbers converge for every fixed \(H\), by (67). Conditional on the lower field the bond law converges uniformly in variation, by its bounded log variation with respect to the coefficient, using the fallback everywhere. The locations of hot tests do not depend on these numbers. Finite iteration and diagonal extraction prove the assertion for all the levels needed, say \(H\) above a fixed floor at each \(r\). All laws here are ordinary positive laws. Denote their consistent limit by \(\mathbb P_r\), on a countable product of compact field spaces. One can construct it by extending the positive integral of continuous cylinder functions by uniform approximation. We do not require uniqueness across extractions.

In \(\mathbb P_r\), use time bands with centers zero and \(r/2\), each of **fixed fractional radius** \(1/16\) of the period. At each observed level take the links based in those bands. Set
\[
 \Delta(r)=\lim_{M\to\infty}\ \sup_{H\ge M}
       \|\,{\cal L}(\text{first list, second list})-
            {\cal L}(\text{first list})\otimes{\cal L}(\text{second list})\,\|_1 ,
                                                                    \tag{201}
\]
where the lists are those at **all levels from \(M\) to \(H\)** in the respective bands. The outer limit is monotone. We use the full variation convention, so the upper bound is two. Equivalently one may bin every link and take the supremum over finite partitions. This is because finite unions of rectangles from generating algebras approximate measurable sets in the sum of the two probabilities, by the monotone class theorem. One may test an arbitrary event of the *pair*, for example whether a decision rule can distinguish a genuine pair from a mismatched pair. This is stronger than bounding the correlation of one given pair of functions.

The following are equivalent for the chosen SA family.
1. S1b holds at some positive integer side.
2. There exists one simultaneous extraction as above on which \(\Delta(r)\to0\) for \(r\to\infty,\ r\in\mathcal R\).
3. There exists one such extraction on which \(\Delta(r)\le2^{-22}\) at all sufficiently large \(r\in\mathcal R\).

**Proof of sufficiency.** For each \(r\in\mathcal R\), \(m(r)\le\Delta(r)\). Indeed by (190) the variation distance of the fine joint law from the product of its marginals is bounded by the distance for the bands (182) plus three times the error there. And
\[
  1-1/N_D\le 1-{\sf A}(\mu,\rho\otimes\rho)^2
                        \le \|\mu-\rho\otimes\rho\|_1 .
\]
The first inequality uses the Rayleigh test of the constant one on \(g(x,y)\) of XIII.4, with operator norm \(N_D^{-1/2}\). The second uses the integral of the minimum. At fixed \(H\) pass to the extraction. For sufficiently large \(H\) the bands of (182) are contained in those of (201), so the limiting upper bound as \(H\to\infty\) is at most \(\Delta(r)\). By density and continuity the hypothesis of item 3 gives \(m(r)\le2^{-22}\) at all sufficiently large real radii. Thus (199) holds and (200) proves item 1.

**Proof of necessity.** Take the infinite passing set at side \(r_0\). On it, for every \(r\ge r_0\), \(\log W(D^4)\) tends uniformly to zero as \(r\to\infty\) along the mesh sides \(D\sim rL^k\), in the sense of a bound on the cutoff limsup. Indeed take \(2^j r_0L^k\le D<2^{j+1}r_0L^k\). Per-site monotonicity and the dyadic telescope in XIV.1 bound it by \(16\Phi_2(2^j r_0L^k)/15\), which decreases to zero by the contraction cited after (196). In particular \(N_\ell(D^3)\to1\) in this sense at any \(\ell\) at least a fixed positive fraction of \(D\), by comparison of the per-site pressure with a smaller cube.

Before the limit, any two lists as in (201) can be generated from two fine windows of radii \(\le D/8\) for \(M\) sufficiently large depending only on \(r\), via independent local kernels. This uses the same reach \(C L^{k-M}\) as in VII.1 with the coarsest grid of the list, including all intermediate draws. Each separating gap then has at least \(D/4\) steps. Use equal windows and call the gap \(\ell\). In vacuum units replace \(P^\ell\) on each gap by the kernel of projection onto its positive unit top vector. The error in a single replacement, integrated absolutely in the unnormalized law, is at most
\[
                 \sqrt{N_{2\ell}-1}\ \sqrt{N_{2(D-\ell)}} .
\]
Indeed use Schwarz for the two gap endpoints after integrating the positive complement. With one gap already replaced the complement is just the projection, so the second factor can be replaced by one. The resulting law factors as two identical probabilities since the projections separate the windows, \(P\) preserves the vacuum and its squared norm is one. The original total mass \(N_D\) approaches one. Thus the variation from product, including adjustment to the original marginals, tends to zero uniformly over list lengths and resolutions as \(r\to\infty\) after the cutoff limsup. Extract the common limits on the passing set. This proves item 2, hence item 3.

**PROVED, a consequence of failure.** If S1b fails on this family, then on **every** such limiting system at arbitrarily large scales \(s\), the open subset of \([s,2s]\) where \(m>2^{-23}\) has \(db/b\)-measure greater than \(2^{-23}\). Otherwise use \(m\le1\) and \(\log2<1\) to obtain (199). At every \(r\in\mathcal R\) in those open sets, some finite ordinary observation of the two separated bands distinguishes true pairs from independently drawn pairs with variation \(>2^{-23}\), even if an arbitrarily fine starting resolution is prescribed. This conclusion does not put a bound uniform in \(r\) on the number of links in the distinguishing rule.

**ARGUED** This is a route to the seed by ordinary probability. What remains is a **large-volume** estimate, including the rate at which the number of tests grows if one approximates the probability by finitely many functions. Existence of clustering of fixed local polynomials in each component of an infinite-volume limit does not give item 3. A rare phase, a winding observable or many weakly correlated channels can matter to this test. Section XII, in particular, only excludes an exact split of the vacuum at fixed size.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Small fixed constants in XIV. Files `scratch/EntropyArithmetic.lean` and `scratch/EntropyArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.86 1.84 1.73. Command `~/.elan/bin/lean -j1 -M 4000 EntropyArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.entropyWeights' does not depend on any axioms
'R2456.entropyBands' does not depend on any axioms
```


## Experiment XV · what is a state in the limiting probability law?

**ARGUED** A list of thermal eigenvalues can belong to the wrong state space. To test for that loss I ask which physical variables carry the eigenvectors themselves. At first it looks necessary to define a continuum gauge connection on a sharp time slice. The alternative below uses just the ordinary fields of XIV at successively finer resolutions. There is a distinction between data measurable in arbitrarily thin bands and data transmitted across a positive distance.

### XV.1 · Statement and preparation

**PROVED below given the hypotheses of XIII.** Fix \(r\in\mathcal R\). Allow further subsequence extraction simultaneously at these countably many sides. Time is on the circle of circumference \(r\). In \(\mathbb P_r\) define
\[
 \mathcal G_s=\bigcap_{M}\sigma\big\{U_H(z,i):
              H\ge M,\quad |z_0 L^{-H}-s|_{\rm per}<r/M\big\}.      \tag{202}
\]
Here \(U_H\) is the field at mesh \(L^{-H}\), and we take completed sigma fields. We call this the germ at \(s\), meaning all variables measurable at arbitrarily fine resolutions and in arbitrarily small time neighborhoods. For an open interval \(I\) write \(\mathcal T(I)\) for the corresponding intersection with the fixed time restriction \(z_0 L^{-H}\in I\). The same definitions can use links with both ends in the interval for (202), by going to a smaller neighborhood first.

There exist a probability \(\rho_*\) on a countable product of bounded intervals and a process \(X(s)\) in this space, measurable at each \(s\) in \(\mathcal G_s\), with these properties.

* The surviving energies \(a_i=\lim D E_i\) with \(a_i<\infty\), including \(a_0=0\), count with their exact multiplicities. The coordinate functions \(x_i\) on \(L^2(\rho_*)\) form an orthonormal **basis** and
\[
             P_\tau(x,y)=\sum_i e^{-\tau a_i}x_i y_i
                      \quad(\tau>0)                                \tag{203}
\]
defines a positivity-preserving, self-adjoint, strongly continuous transfer semigroup, trace class for every positive time. Its kernels are strictly positive almost everywhere. The ground vector \(x_0\) is strictly positive and simple. In physical units the generator has energies \(a_i/r\). No claim is made here that a positive \(a_i\) has to survive at every \(r\).
* Put \(N_*=\sum_i e^{-a_i}\). The single-time law is \(\rho_*\). For two or more cyclically ordered distinct times the joint law has density
\[
                      N_*^{-1}\prod_l P_{\tau_l}(x^l,x^{l+1})
                      \quad\text{against }\ \prod_l \rho_*(dx^l), \tag{204}
\]
where the last point is joined back to the first and \(\tau_l\) are the intervening lengths divided by \(r\). The process is continuous in probability in the product topology. In particular the UV limit on this box has an ordinary thermal description with all low states on a single probability space.
* Separate open time intervals between specified cuts are conditionally independent given the \(X\)'s at the cuts, in the precise sense in XV.4. Any remaining part of \(L^2(\mathcal G_s)\) orthogonal to \(L^2(X(s))\) is orthogonal to observations supported a positive time distance from \(s\). At all but countably many times there is **no** such part. At a pair of opposite times the pointwise square root of the density for the two germs, against the product of the germ probabilities, represents \(P_{1/2}/\sqrt{N_*}\) extended by zero on any extra directions.

**ARGUED** This is a fixed-volume statement on the auxiliary law. The variables \(X\) are constructed from the cutoffs and may depend on the extraction. They are not asserted to be local polynomials in a continuum curvature. The dangerous change in the mass-gap problem is still from this compact spatial torus to unbounded space.

**PROVED, preparation.** In this section use \(P_k=T/\lambda\) for the one-step vacuum-normalized transfer at side \(D\). Denote by \(b_{i,k}=(\lambda_i/\lambda)^D\) the ordered list, padded by zeros if needed. At all fixed \(\tau>0\) we have
\[
            \sum_i b_{i,k}^{\tau}\le C_{\tau,r}
\]
for all late cutoffs by X.7 and rounding time down. Extract convergence of each entry, putting \(a_i=-\log\lim b_{i,k}\), infinite at zero, and index (203) only by the finite ones. The sums at any such \(\tau\) converge. Indeed use the bound at \(\tau/2\), obtaining \(b_{i,k}^\tau\le C_{\tau/2,r}^2/(i+1)^2\). This also gives uniform tails on compact positive time ranges. There is no finite accumulation of the \(a_i\). By XII the only energy tending to zero in box units is that of the vacuum.

Choose real orthonormal fine eigenfunctions \(\psi_{i,k}\) in Haar, with the first strictly positive, using arbitrary orthonormal choices within degeneracies. For each surviving index it suffices to use late cutoffs. Let \(\rho_k\) be the actual single-slice marginal. Use the functions
\[
       f_{i,k}=\psi_{i,k}/\sqrt{d\rho_k/dx},\qquad
       \sum_i b_{i,k} f_{i,k}^2=N_D,\qquad
       |f_{i,k}|\le\sqrt{N_D/b_{i,k}}.                              \tag{205}
\]
The sum uses all positive entries at the given cutoff. The identity is the squared row norm of the half transfer by Parseval. The \(f_{i,k}\) are orthonormal in \(\rho_k\) and invariant under spatial vertex gauges by the physical projection. The pointwise bounds are uniform in \(k\) for each surviving index. Fix finite upper bounds \(B_i\) for these functions, enlarging as necessary by discarding finite prefixes separately for each finite list. Use the compact product of \([-B_i,B_i]\) over the surviving indices.

### XV.2 · Constructing the measurable variables

**PROVED.** Use the actual single joint space of a fine slice and a band from (187). The independent gauge average there leaves (205) unchanged. By applying (183) to \(f_{i,k}\) there are functions \(b_{i,k,H}^{\rm obs}\) of the ordinary band (182) for which
\[
 \|f_{i,k}-b_{i,k,H}^{\rm obs}\|_{L^2(\text{actual joint law})}
                            \le C_{i,r} H^{-1/192}.                \tag{206}
\]
In fact use \(A_\nu\) on that vector divided by \(\sqrt{b_{i,k}/N_D}\) and truncate the result to \([-B_i,B_i]\). At fixed \(H\) these functions can be taken continuous and equicontinuous. The kernel in the \(\pi\)-space is a square-root ratio of densities with uniform bounds above and away from zero and a common modulus of continuity, by XIII.5 at this fixed \(H\). Integrating against the conditional expectation of a function bounded by \(B_i\) preserves a modulus. This yields the assertion even if the eigenvectors were chosen differently at each cutoff.

By further extraction the functions converge uniformly for every fixed \(i,H,r\) in use. At any time \(s\) in the dense group \(\mathcal D=\mathbb Z[1/L]\bmod r\), use the translated function at levels with \(sL^H\) integral. This is the same experiment by the whole-block translation argument for (187), now also in time. In the limiting tower the functions so obtained are Cauchy in \(L^2\) as \(H\to\infty\). Indeed the norm of the difference for two resolutions is bounded by the sum of their errors in (206) at finite cutoff. Then pass to the common limit of the joint fields, keeping the two resolutions fixed. Write \(X_i(s)\) for the limit. It belongs to \(\mathcal G_s\) since the radii in (182) shrink in physical units. The single-time law \(\rho_*\) of this list is independent of \(s\in\mathcal D\).

More generally, all joint expectations of bounded continuous functions of finitely many such coordinates at finitely many aligned times and bounded measurable functions of a fixed finite list of the fields converge to the corresponding expectations in \(\mathbb P_r\), using \(f_{i,k}\) on the fine slices. To verify, use polynomial approximation on the bounded coordinate ranges, then telescope with (206) and the bounds there. Pass first at the fixed observation resolutions by uniform convergence of the functions and variation convergence of the fields, then send the resolutions to infinity. This proves orthonormality of the coordinates in \(\rho_*\). Moreover
\[
                         \sum_i e^{-a_i} x_i^2=N_*
                  \quad(\rho_*\text{-almost surely}).              \tag{207}
\]
Every finite partial sum is at most \(N_*\) by passage from (205), and the integral of the increasing limit is \(N_*\) by orthonormality.

**PROVED, the limiting operator.** The series (203) converges in Hilbert–Schmidt norm and gives a self-adjoint semigroup by orthogonality. Its kernels are nonnegative almost everywhere. Indeed the corresponding fine kernels after change from Haar to \(\rho_k\) are
\(\sum_i b_{i,k}^{l/D} f_{i,k}(x) f_{i,k}(y)\)
for integer \(l\) approaching \(\tau D\) within bounded error. Test positivity against products of bounded nonnegative continuous functions of finitely many coordinates, with \(x,y\) independent in \(\rho_k\). Pass to the limit by the uniform Hilbert–Schmidt tails and the single-time convergence. Such products determine positivity, by approximating rectangles and then all events in the finite measure with density the absolute value of the limit plus one.

Here is why the coordinates are complete. As \(\tau\downarrow0\) the operators converge strongly to the orthogonal projection \(Q\) onto their closed span, by the coefficient expansion. This projection preserves nonnegativity. For real \(h\) in its range, \(Q|h|\ge |Qh|=|h|\) and contraction forces equality. Thus the closed span is stable under absolute values, maxima and minima. It contains \((\sum_{i\le j} e^{-a_i} x_i^2)^{1/2}\) by taking suprema of a countable dense subset of the finite Euclidean unit ball of coefficients, starting with zero, and passing in \(L^2\) by domination. By (207) it contains the constant one. For each coordinate it then contains indicators of open half intervals, by bounded piecewise linear ramps built from maxima and minima and \(L^2\) convergence. Finite intersections and the generating algebra give all of \(L^2(\rho_*)\). Thus \(Q=1\), proving strong continuity at zero.

The joint law assertion (204) for aligned times follows by multiplying consecutive fine kernels relative to \(\rho_k\) and dividing by \(N_D\). Indeed this is the exact transformed Wilson trace formula, since the factors from the two adjacent kernels remove the change of each single integration measure. For a bounded product of coordinate tests, truncate each kernel to finitely many modes. The error in trace tends to zero uniformly as the truncation increases using the trace norm tails and the other operator norms, with a bound on the test functions. Each finite sum converges by single-time convergence. The limit has the displayed kernel product, by Hilbert–Schmidt composition or monotone integration for the nonnegative kernels. The law from XV.2 therefore has (204).

**PROVED, strict positivity.** The ground coordinate \(x_0\) is nonnegative and of norm one. If it vanished on a set of positive \(\rho_*\)-probability, then \(P_{1/2}\) from that set to its complement would be zero almost everywhere by \(P_{1/2}x_0=x_0\) and nonnegativity. This is impossible by (173) and (204). In detail (173) passes to arbitrary rectangles of coordinate events with positive single-time probabilities. Approximate the two sets by finite-coordinate continuity sets for \(\rho_*\) with boundaries null, e.g. use intervals with endpoints outside the atoms. Choose the approximation errors smaller than the lower bound of (173) for half the smaller original probability, as well as smaller than a quarter of that probability. Use convergence of the joint and marginal laws on these sets by XV.2 and then the marginal error bound. This proves the contradiction.

For positive-measure \(A,B\) the function \(\langle1_A,P_\tau 1_B\rangle\) is analytic at positive times by the series. It tends to a strictly positive value at infinity by the simple positive ground state. Once it is positive at time \(v\) it is positive at every \(v+w,\ w>0\). Indeed on some positive-measure \(C\subset A\) the function \(P_v1_B\) has a positive lower bound. Use positivity and \(\langle1_C,P_w1_C\rangle>0\), the latter by completeness and positive eigenvalues. Analyticity now implies positivity at all positive times. Thus \(P_\tau\) takes every nonzero nonnegative function to one positive almost everywhere. To pass to the kernel assertion apply \(P_{\tau/2}\) to almost every row of its own kernel. These rows are nonnegative, square integrable and nonzero by the ground-state equation. Composition and Fubini prove the assertion for \(P_\tau\).


### XV.3 · Time continuity and ordinary cuts

**PROVED.** For bounded real continuous cylinder \(b\) on the coordinate space, with multiplication operator \(M_b\), the two-point formula gives
\[
  \mathbb E[b(X(s))b(X(s+\tau r))]
          =N_*^{-1}\operatorname{Tr}(M_bP_\tau M_bP_{1-\tau}).
\]
As \(\tau\downarrow0\), \(P_\tau\to1\) strongly and \(P_{1-\tau}\to P_1\) in trace norm by the spectral sums, so the right side tends to \(\int b^2\,d\rho_*\) by (207). The strong and trace limit here follows by first approximating the fixed trace class factor by a finite rank one. Apply this to each bounded coordinate. The \(X_i(s)\) extend by \(L^2\) continuity from \(\mathcal D\) to all times. They have versions in the compact coordinate ranges at each time, are continuous in probability as a list, and belong to (202) by approaching \(s\) inside each of its neighborhoods. For (204) at any distinct times use continuity and the trace norms at the positive gaps.

The fine convergence with other fixed observations in XV.2 holds also if the selected fine times just tend in physical units to the indicated real times. To see this, for any real bounded \(f_{i,k}\) the autocorrelation as a function of integer gap \(d'\) is nonincreasing for \(0\le d'\le D/2\). In the spectral trace expression, pair the two orders of each pair of slots. The coefficient is the absolute square of the matrix element of multiplication, and the sum of the two exponential products is nonincreasing up to the midpoint by symmetry and convexity. Zero eigenvalues contribute only possible additional terms at the endpoint. The sums have nonnegative summands. Consequently the \(L^2\) difference at any gap up to \(\eta D\) is at most the difference at the first larger fixed aligned gap, for any small fixed \(\eta>0\). Choose such aligned gaps tending to zero in units of \(D\) after passage to the limit. Continuity just proved and stationarity then give the uniform small-gap approximation by aligned times. Boundedness handles products. This proves the claimed convergence at moving cuts.

### XV.4 · What two cuts determine

**PROVED.** Let \(s_1,\dots,s_p\) be distinct cyclically ordered cuts, \(p\ge2\), and \(I_l=(s_l,s_{l+1})\) the open arcs, of fractional lengths \(\tau_l\). For each \(l\) let \(A_l\) be a bounded observation in \(\mathcal T(J_l)\) for an open subinterval \(J_l\) with closure inside \(I_l\). This positive margin convention allows arbitrary further approximation inside the arcs. Write \(X_l=X(s_l)\). Then
\[
 \mathbb E\!\left[\prod_l A_l\,\middle|\,X_1,\ldots,X_p\right]
           =\prod_l\mathbb E[A_l\mid X_l,X_{l+1}].                \tag{208}
\]
This includes the sigma fields generated by all such strictly interior observations in the respective arcs, by bounded approximation. Put
\[
          K_{A_l}(x,y)= P_{\tau_l}(x,y)
                   \mathbb E[A_l\mid X_l=x,X_{l+1}=y] .            \tag{209}
\]
The joint expectation with single-time tests at the cuts is then given by (204) with the kernels \(P_{\tau_l}\) replaced by \(K_{A_l}\), and with those tests inserted. Bounds on \(A_l\) give the same bounds as multipliers of the kernel pointwise and in particular bound operator norms by \(\|A_l\|_\infty\). Versions are unambiguous almost everywhere for the product of \(\rho_*\) by strict positivity.

**Proof.** First use a bounded measurable function \(A\), of norm at most one, of a finite list of levels inside \(J\), all sufficiently fine relative to the fixed margin. In the fine experiment this is a localized readout by VII.1 with no assumption of independence among its levels. Given the fine field, integrate the auxiliary randomness for this readout. It stays a fixed positive physical distance from the two cuts, and disjoint such readouts can be made independently conditional on the fine field. This is true for different coarsest levels in the different arcs, by tracing each required set of draws back to the bottom. Denote the resulting operator on the fine arc in vacuum units by \(K_{A,k}\). Its kernel is bounded in absolute value by the ordinary transfer over that arc. We have
\[
                  K_{A,k}=P_k^{d_1} B_{A,k} P_k^{d_2},
           \qquad \|B_{A,k}\|\le1,\quad d_1,d_2\ge cD             \tag{210}
\]
for some fixed \(c>0\) and late cutoffs. Indeed take margins of untested steps and bound the middle kernel by its untested positive counterpart, using \(|B f|\le P_k^{d_{\rm mid}}|f|\). No positivity as a quadratic form of the tested operator is required.

Use the fine eigenbases to identify matrix indices. Along a further subsequence the tested matrix entries on every finite set of surviving indices converge. All other entries together have arbitrarily small Hilbert–Schmidt norm after a sufficiently large finite truncation and passage to the limit, by (210) and the bounds on \(\sum b_{i,k}^{\tau}\). More explicitly remove rows after the first \(J\) at cost at most \((\sum_{i>J} b_{i,k}^{2c})^{1/2}\), and similarly for columns, with fixed initial indices whose limit vanishes costing \(o(1)\). Vanishing modes can therefore be extended by zero in the limiting description. This gives a Hilbert–Schmidt limit \(K_A\) in the basis of (203).

To identify it, close the complementary arc with no insertions. Use arbitrary bounded continuous cylinder tests \(b,b'\) of the endpoint lists (205). Then the fine trace formula, XV.2–3 and (210) yield
\[
        N_*\mathbb E[b(X(s)) A b'(X(s'))]
          =\int b(x) K_A(x,y)b'(y) P_{1-\tau}(y,x)
                                    \,d\rho_*(x)d\rho_*(y).         \tag{211}
\]
For this passage truncate each of the two arc matrices on both ends in Hilbert–Schmidt norm. Multiplication by endpoint tests is bounded, and its matrix entries on surviving slots converge by (205)–(206). The errors in the trace are bounded by the two Hilbert–Schmidt norms in the product. Thus the right side is valid also if the chosen eigenbasis has degeneracies. Compare with (204). Since \(P_{1-\tau}>0\) almost everywhere, the identity for a generating set of tests determines \(K_A\) and gives exactly (209). Thus no additional subsequence choice is needed for this conclusion.

Now repeat with all tested arcs. The trace of a product of at least two Hilbert–Schmidt operators interleaved with bounded operators is continuous under these truncations by the same argument. Hence the joint identity for (208) holds for these finite lists, including endpoint tests. Approximate each bounded \(\mathcal T(J)\)-observation in \(L^1\) by such bounded functions, using only levels finer than the required margin permits. This is possible by the generating cylinder algebra at any starting level in the definition of \(\mathcal T\). Joint and conditional products pass to the limit by telescoping and \(L^1\) contraction, since the marginal law of each endpoint pair is the one used for conditioning. Products and sums of strictly interior tests are again supported with a strictly positive margin. This proves the extension stated after (208). Formula (209) also yields convergence in Hilbert–Schmidt norm for these bounded approximations. The conditional means converge in measure under the endpoint law, hence under the equivalent product law, and the squared kernel is dominated by a constant times \(P_\tau^2\).

**PROVED, unused margins.** If one enlarges an arc carrying \(A\) by empty margins of fractional lengths \(v,w\), keeping the total length below one, the kernel at the new cuts is \(P_v K_A P_w\), with zero length interpreted as identity. This follows from (208) by integrating out the former cuts in (211) and again dividing out the nonzero complementary kernel. The arc can be any cyclic arc, including one crossing time zero.


### XV.5 · Taking a margin to zero

**PROVED.** Let \(Y\) be bounded in \(\mathcal G_s\). At cuts \(s-vr,s+vr\), \(v>0\) small, put it inside the short arc of length \(2vr\), with room to spare. Denote (209) there by \(B_v\). Then
\[
        B_v\longrightarrow M_{\mathbb E[Y\mid X(s)=\,\cdot\,]}
                      \quad\text{in the weak operator topology}.   \tag{212}
\]
To prove this take any subsequential weak operator limit along \(v\to0\). Such further subsequences exist since the operators are uniformly bounded on a separable Hilbert space, by diagonal extraction on a countable dense set. For disjoint sets \(C,D\),
\[
      |\langle 1_C,B_v1_D\rangle|
           \le \|Y\|_\infty\langle 1_C,P_{2v}1_D\rangle\to0 .
\]
Thus the limit is a multiplier. Indeed all cross terms between a set and its complement vanish also on simple functions there, hence the limit commutes with their projections. Apply it to the constant one and then to indicators. The multiplier so obtained is bounded by the operator norm by testing on its level sets. To identify it insert \(b(X(s-vr))\) at the first cut, for bounded continuous cylinder \(b\), and close the circle. In (211) the complementary operator \(P_{1-2v}\to P_1\) in trace norm, while the tested operator converges weakly. The trace passes by finite rank approximation. The left side becomes \(N_*\mathbb E[b(X(s))Y]\) by continuity in probability. The trace of the two limit multipliers against \(P_1\) is \(N_*\) times their integral by (207). This identifies the limit and proves (212).

Take now a bounded \(A\) supported a positive distance from \(s\), in the sense of XV.4 on the complementary arc. For some \(v_0>0\) it remains strictly interior at \(s\pm v_0r\). Its complementary operator at \(s\pm vr,\ 0<v<v_0\) is \(P_{v_0-v} K_{A,v_0} P_{v_0-v}\). This converges in trace norm as \(v\to0\) by the positive margins. Apply the two-arc trace formula to this operator and \(B_v\). Replacing \(Y\) by \(\mathbb E[Y\mid X(s)]\) gives the same weak limit (212), hence
\[
             \mathbb E[YA]=\mathbb E[\mathbb E[Y\mid X(s)]A].       \tag{213}
\]
Bounded truncation gives the corresponding orthogonality in \(L^2\). A product of observations at any finite set of other times has the required margin. In particular for two distinct germs one can apply (213) twice. Their joint law on rectangles is therefore obtained by the kernel in (204) on the two \(X\)'s against the product of the two germ probabilities. This can be read as a measure on the product of two copies of the original probability space with the specified sub-sigma fields, using the same-sample law on the left. Equality on rectangles suffices. At opposite times the square root of that density is exactly \(P_{1/2}/\sqrt{N_*}\) pulled back by \(X\) in both slots.

For distinct \(s\) the subspaces \(L^2(\mathcal G_s)\ominus L^2(X(s))\) are pairwise orthogonal by (213). The entire space is separable by countable generation modulo null sets. Thus at most countably many of those subspaces are nonzero. This argument does not rule out exceptional times. It proves all the assertions of XV.1.

**PROVED, a second reading of the singlet.** One can use a physical state description without even mentioning the limiting energies in the test. For \(r\in\mathcal R\) replace \(\Delta(r)\) of (201) by the variation between the joint law of two opposite germs of (202) and the product, on the same extraction. The equivalence in XIV.3 remains true. Necessity follows by inclusion in the lists in (201) via increasing finite-list approximation for each sufficiently large \(M\), starting with a smaller time radius. Sufficiency follows by the last assertion of XV.1, the operator norm \(N_*^{-1/2}\) and the same affinity bound as in XIV.3. No control of a logarithm at a zero density is needed.

**ARGUED** This is also an answer to the question of building a theory first in a different setting. A first object to try is a consistent family of **probabilities of ordinary links at all fixed physical resolutions**. Construct its measured states by conditioning and taking the pointwise square root of a two-region law. Test that the putative hidden multiplicities are really visible on these variables and that cuts compose for bounded interior insertions. Under the given SA inputs the preceding argument performs these steps at fixed volume. It does not identify the local algebras of the Jaffe–Witten problem or show positivity of an infinite-volume gap. The distinction between an absence of extra propagating data and an absence of all possible contact data matters here.


## Experiment XVI · sufficient information at a single fixed mesh

**ARGUED** In XIV an observation could be chosen at arbitrarily fine resolution after the volume was chosen. That still leaves much of a field theory in the open estimate. To use a method from ordinary lattice statistical mechanics one would rather have a **single lattice spacing**, the same local variables, and a limit in the number of sites. We can get this with a price in the rate required. The difficulty is to dispose of all histories at this one mesh, including those correlated with the event being tested. The solution below switches histories between two samples. An auxiliary random distance pays for the long tails of the interactions in this operation.

### XVI.1 · The assertion and the first change in the proof

**PROVED below given the hypotheses of XIII.** Choose one sufficiently large fixed integer \(h\). We can use *any* such \(h\). For \(r\) a positive even integer, \(k\ge h,\ t=k-h,\ D=r L^k,\ n=r L^h\), take \(\nu^{h}_{k,r}\) to be the law of the ordinary unmarked links on side \(n\) in the two time bands of radius \(\lfloor n/16\rfloor\) about zero and \(n/2\). Let \(\pi^{h}_{k,r}\) be one marginal and put
\[
      \delta_{k,h}(r)=
          \|\nu^{h}_{k,r}-\pi^{h}_{k,r}\otimes\pi^{h}_{k,r}\|_1.
\]
There are constants \(c_h,C_h>0\), independent of \(r,k\), such that for all large \(r\) and late \(k\), with the fine opposite-slice law and marginal denoted by \(\mu,\rho\), we have
\[
 \boxed{\displaystyle
          1-1/N_D\ \le\ \|\mu-\rho\otimes\rho\|_1
                    \ \le\ \delta_{k,h}(r)+ C_h e^{-c_h r}.}        \tag{214}
\]
More precisely the fine joint law can be obtained with this exponential error by **independent kernels** on those two unmarked bands. There is no premise of decay for the unmarked field in this assertion.

For this family S1b at some integer side is equivalent to
\[
        \liminf_{\substack{r\to\infty\\ r\in2\mathbb N}}
               r^9\liminf_{k\to\infty}\delta_{k,h}(r)=0 .           \tag{215}
\]
It is also equivalent to the existence of a common cutoff subsequence on which the limsup in \(k\) of \(\delta_{k,h}(r)\) decays exponentially in \(r\). The right-hand side of (214) concerns **one** law on a fixed physical grid, evaluated separately at each size, with the order of cutoff and volume limits in (215). The law itself must come from the tuned family.

**PROVED, improving (138).** At fixed \(h\) there is no uniform bound \(\log n\le C X_t\) as \(r\to\infty\). We first prove the following version of (158). Use two bands on the **marked** top of radius \(\lfloor n/128\rfloor\). The conditional error in (158) is now bounded by \(C e^{-c n}\).

At the step of X.3 with \(m=nL^i,\ i=t-j-1\), take \(w=\lfloor\zeta nL^{i/2}\rfloor\) with a small fixed \(\zeta>0\), and \(l=\lfloor w/1000\rfloor\). We have \(R=o(l)\) uniformly in \(i\) as \(r\to\infty\), since \(X\asymp h+i+1\), and polynomial losses in \(m,X\) are harmless against \(e^{-c l}\). Take \(h\) large to ensure that all step and rate hypotheses and all small-activity requirements hold for every \(X\) here. The continuous estimate of X.3 gives \(C e^{-c w}\) after the successful coupling of the gas spins, with the same adjusted pseudometric. Neither that estimate nor the matching of frames requires the former upper bound on \(m\).

In the discrete part keep the conditioning out of cores of diameter \(>l\), at cost \(2m^4 e^{-bX-2al}\) per law as before. Use the same pairs of spins. The coefficient \(C(1+l)^4 e^{-bX}\) in the earlier iteration need no longer be small. Instead use **also** the two assertions `kernel_le` and `column_le` of `ColumnsOfTheGas` 27–35, under exactly the `HasSmallColumns` hypothesis used at (139). In the convention of mismatch probability, changing spin \(j'\ne i'\) in an admissible exterior changes the conditional law at \(i'\) by at most \(A_{i'j'}/2\), where \(A\) is the nonnegative influence matrix. For every upper site \(Y\),
\[
       b_{i'}(Y)=|D_{i'}|\exp[-(a/2^6)d(Y,D_{i'})],\qquad
       \sum_{i'} b_{i'}(Y) A_{i'j'}\le b_{j'}(Y)e^{-6c_*X},
                     \quad c_*=T.{\rm gasRate}.                   \tag{216}
\]
See `ColumnsOfCores` 8–10, `ColumnsOfTheGas` 11–16 and `ColumnsOfAWeightWithCores` 11–13. On either list of paired indices these weights are the same in the corresponding copy. The matrix for the independent copies is block diagonal. We can use (216) separately on each side and restrict to the paired indices.

To verify the update bound, at an interior pair as in (140), first erase in each system all other mismatched paired spins within \(12l\) of the chosen center. Changing an occupancy to the vacant value preserves admissibility. Pay the indicated influences one change at a time on each side. For a vacancy already present there is no cost. After deletion the local external configurations match and the proof of the small term of (140) applies. We obtain, for the limiting time-averaged mismatch probabilities of that proof,
\[
 d_{i'}\le \tfrac12\sum_{j'\ {\rm paired}}
               (A_{i'j'}+A'_{i'j'})d_{j'}
                     +C z_{i'}m^4 e^{-c l} .
\]
At all other pairs use \(d_{i'}\le2z_{i'}\). Normalization of occupied densities in the small term uses the bound on \(m^4e^{-c l}\), which still tends to zero. Take \(Y\) within \(w/3\) of one of the target sets. For the noninterior pairs the distance to \(Y\) of their entire cores is at least \(c w\), because their centers are within \(20l+O(1)\) of the boundary of the \(3w/4\) pairing region or in the other region. Multiply by \(b_{i'}(Y)\), sum and use (216). The coefficient \(e^{-6c_* X}\) is at most \(1/2\), and the inhomogeneous terms are \(O(\mathrm{poly}(m)e^{-c' w})\) by (139). Thus the sum of weighted mismatches is \(O(e^{-c''w})\). This controls all mismatches of cores touching \(Y\) since their weights are at least one. Sum over all such sites \(Y\), and take an actual time-average coupling as in X.3. We get exact equality of the nearby occupied cores with failure probability at most \(C e^{-c w}\). This suffices for the settings on the \(w/5\) and smaller collars of the continuous argument, with room inside \(w/3\) for rounding. This proves the improved one-step estimate. The column proof also works in X.3 itself in the limit \(X\to\infty\).

Now apply the telescoping of X.4 with these widths. The total fractional radius needed at the top is at most \(\zeta\sum_{i\ge0}L^{-i/2}+C/n\). Choose \(\zeta\) small enough that the bands specified after (215) suffice and that the separations always exceed \(10w\). The errors sum to \(C e^{-c n}\). At \(t=0\) use direct readout. This proves the new conditional bound on **marked** data, including the exact single marginal property.


### XVI.2 · Swapping just the records

**PROVED.** We use (177) at the fixed \(h\) and all large even \(r\), with \(R=R_t\), \(X=X_t\). The proof of that bound needs only the divisibility \(2B_j\mid n_j\), the size of \(R_j\) relative to the fixed geometry, and small \(B_j^4\log X_j/X_j\). They hold uniformly for \(h\) sufficiently large since \(n_j=rL^{h+t-j}\). In particular (175) need not be summed over a choice of *one* defect in a large box. The use of \(\log n=O(X)\) in XII was after (177). Here the long-path count below will allow \(n\) arbitrarily large. All marked laws refer to the true stage probability of XII.1. We do not assume a mixing estimate conditional on every unmarked field.

**Proof, a positive expansion of local factors.** Write \(v=(U,Y,\omega)\) for a marked state. At each site \(y\), its factor \(G_y=e^{\phi_y}\) in ED 153–158 is positive finite on live states. It can be split into a sum of nonnegative functions \(b_{y,l}\) with radii
\[
       R\le l\le l_{\max}=\lfloor(n-3)/2\rfloor,
                   \quad\text{and one final radius } n .
\]
Each is a measurable function of the data within radius \(l+1\) of \(y\), using links based there, support and any labels there. Almost surely,
\[
       \sum_l b_{y,l}=G_y,\qquad
       \sum_{j>l} b_{y,j}\le C e^{-c l}G_y\quad(l\ge R).            \tag{217}
\]
To construct them take the conditional essential infimum of \(G_y\) given the indicated data, at each radius through \(l_{\max}\). This can be defined using the vanishing of conditional probabilities of \(G_y<a\) at positive rational \(a\). Choose Borel functions of the data. Conditional states are live and agree on that data almost surely. Thus their log values differ by at most \(e^{-T'.{\rm decayRate}\,l}\), with \(T'=T.{\rm stepParameters}(y_{\rm floor})\), by ED 118–124 and 175–182. In particular the conditional infimum is between \(G_y \exp[-e^{-T'.{\rm decayRate}\,l}]\) and \(G_y\) almost surely. The infima increase with the radius almost surely, which follows also by conditioning the lower bound at one radius on the data at a larger radius. End with \(G_y\) and take successive differences starting at zero. Nonnegative parts can be used everywhere. This proves (217) including the range between \(l_{\max}\) and the last radius by decreasing \(c>0\).

Independently at each site given the marked state draw a radius with probabilities \(b_{y,l}/G_y\). By XII.1 and ED the density of this enlarged law, with counting measure on the new choices, is a factor depending just on \(U\), times
\[
  {\bf1}_{\rm live}\,
        \prod_{C\ \text{component of }Y}\Phi_C
               \prod_y b_{y,l_y}.                                  \tag{218}
\]
The reference on support and labels is as in XII.4. On hull states liveness is exactly nonvanishing of all component factors, since the flat value is positive. The positive expansion is needed because changing a factor of a very large product by a small relative amount everywhere could cost volume. In (218) a term reading a very distant label is used with a small **probability**, without any truncation error.

**Proof, three samples.** Give the two smaller bands of XVI.1 the names \(S_0,S_1\), and the larger bands of radius \(\lfloor n/16\rfloor\) the names \(A_0,A_1\). We use the same letters for their sites. Draw the actual unmarked top \(U\). Complete each of its restrictions to \(A_i\) by an independent sample \(U^i\) from the conditional unmarked law given that restriction. Given the three full fields draw independently the three sets of marks, labels and auxiliary radii with their correct conditional probabilities. Each full sample has the true marginal law (218). Their fields need not be independent. We will compare the two restrictions of the original marked state to \(S_i\) with the restrictions from the two separate samples.

Let \(Z\) be the union of the three supports and \(l_y^*\) the maximum of the three radii at \(y\). Form a graph of intersecting sup balls on the torus. Use a ball of radius \(12R\) about each \(z\in Z\), and one of radius \(l_y^*+1\) at each \(y\) with \(l_y^*>R\). A component refers also to the union of its balls. There exist \(c,C>0\) such that
\[
       \Pr(\text{some component has diameter }\ge n/100)
                                     \le C e^{-cn}.                \tag{219}
\]
Indeed a prescribed list of \(p\) sites separated by at least \(100R\) belongs to \(Z\) with probability at most \(3^p e^{-c_0 X p/3}\), since some assignment to the samples puts at least a third of the sites in one of them. Use (177). Also, given all three marked samples before the radii, the probabilities of prescribed large radii at distinct sites have product upper bound \(\prod_i C e^{-c l_i}\) by (217). These two bounds can be multiplied by conditioning. No independence of the three supports is needed.

For the count, take a maximal \(100R\)-separated subset of the support union and replace its balls by balls of radius \(120R\). They cover the original support balls individually, each original one inside some new one. Leave the large random balls as they were. A violating component therefore gives a simple path of balls in this enlarged graph, possibly of length one, with sum of radii at least \(n/200\). Join balls containing the two distant sites and use the triangle inequality. The distinct support centers along the path are separated, the distinct large-radius centers are all different from one another, and the two lists may overlap. Count the first center by \(n^4\), and each subsequent one by \(C(b+b')^4\le C' b^4(b')^4\) for successive radii \(b,b'\ge1\). Sum over the types and ordered radii. For a small fixed \(\gamma'>0\), the sum per ball with exponential weight \(e^{\gamma' b}\) is bounded by
\[
 C(120R)^8 e^{120\gamma' R-c_0 X/3}
                 +C\sum_{l>R}(l+1)^8 e^{\gamma'(l+1)-c l}.
\]
The constants absorb the assignment factor. This is at most \(1/2\) for all sufficiently large \(h\), since \(R=\lceil X^{1/100}\rceil\) and \(X\) is large uniformly in that choice. Summing over path lengths gives \(C n^4 e^{-\gamma' n/200}\), proving (219). This count uses the enlarged graph only to bound a probability. Switch on the original graph.

**Proof, the involution.** On failure of the diameter bound do nothing. Otherwise select for each \(i\) every component containing a center \(z\in Z\cap S_i\). These selections are disjoint. Each selected component lies well inside \(A_i\), with more than \(10R\) of margin for \(n\) sufficiently large. Interchange support and any label at all selected support-union sites between the original and sample \(i\). Also interchange their two radii at each \(y\) for which the ball of radius \(l_y^*+1\) sees a selected support-union site. This ball cannot see sites from two different components. For \(l_y^*>R\) it was included in the graph. For \(l_y^*=R\) all the touched support balls intersect, and the whole reading ball lies within a touched \(12R\)-ball. Thus all involved unmarked data agree between the two relevant samples, including data for every affected site term. The union \(Z\) and all the maxima are unchanged. Hence the choice of switches is unchanged and the operation is an involution.

The product of the three conditional laws is preserved for almost every triple of fields. To verify this in (218), hull components cannot straddle a switch, since their steps have length at most \(R\). Required thickenings of hot sites and the hot lumps witnessing membership of each component are the same on the switched regions. Indeed the unmarked fields coincide in the large margin about them, lump diameters are bounded, and the required thickenings extend at most \(2R\) beyond a hot site. Elsewhere the records are untouched. Thus ED 85–87 is preserved. The component factors are exchanged exactly by ED 168–172. All site factors which could read a changed support or label are exchanged with their entire reading data, and the others are untouched. This proves preservation of the density and liveness. The field-only factors and conditional normalizations stay fixed. The reference measure is preserved on each piece of this finite partition by a permutation of the label factors and counting variables. More formally, choose the fields from the full marginal set where (218) holds for almost all other variables against their product references. Any reference-null exceptions on the live set remain null under the finitely many permutations in use, by sigma-finiteness and the product rule. This justifies using the local versions in (217) even though two fields may be coupled to agree on a whole region.

On the successful event the operation exchanges **every** record of the original in \(S_i\) with that of sample \(i\), since sites outside \(Z\) have none. All three fields remain fixed. Thus the two original marked restrictions jointly with the three fields differ in law from the two sample restrictions with those fields by at most twice (219) in mass of variation. Given the original field the latter samples are independent, using only their respective unmarked \(A_i\) inputs. This is the desired comparison.

**PROVED, conclusion for (214).** Compose the separate stochastic maps with those after (215), and apply the conditional error there in the true marked law. This gives independent kernels taking \(\nu^{h}_{k,r}\) to within \(C e^{-c n}\) of \(\mu\). Their separate outputs have exactly the correct marginals, by the true single-sample laws and the single-band identity of (158). Variation contracts under the product kernel, giving the second inequality in (214). The first was proved in XIV.3. Constants may depend strongly on the fixed table and \(h\). The proof did not force the stopped law on the growing torus to be globally cold.


### XVI.3 · Paying a polynomial for the unknown early return

**PROVED.** Suppose (215) holds. Along a sequence of candidate \(r\)'s tending to infinity choose infinitely many arbitrarily late \(k\) at each \(r\) realizing an upper envelope \(\delta_{k,h}(r)\le o(r^{-9})\). For example add \(r^{-10}\) to the inner liminf at those \(r\)'s. By (214), \(s=N_D-1=o(r^{-9})\) there. We can require \(D\ge r^3\) at each \(r\). Put
\[
       l=D-\lceil D/r^3\rceil,\qquad
       \theta=2(D-l)/D\le4/r^3 .
\]
Use the bound \(N_{D/2}\le e^{C r^3}\) from the proof of (197) at the fine cutoff. Hölder on just the excited terms gives
\[
 N_l-1\le s^{1-\theta}N_{D/2}^{\theta}
                        \le C' s^{\,1-4/r^3}.                     \tag{220}
\]
This still satisfies \(r^9(N_l-1)\to0\), since \(r^{36/r^3}\to1\) and the remaining factor \((r^9 s)^{1-4/r^3}\) tends to zero.

At time \(l\) each spatial enlargement from \(D\) to \(2D\) in the proof of (197) costs at most \(2D/(D-l)\le2r^3\) in log trace. We need at most three enlargements. Time may then increase back to \(D\) for free. Thus by the four-step telescope
\[
                 \Phi_2(D)\le C r^9(N_l-1)\to0 .
\]
Now choose **one** member of the sequence of physical \(r\)'s with this last upper bound strictly less than \(1/100\). Infinitely many cutoffs pass at that one side, proving S1b. This explains why a comparison at the original time \(D\) was sufficient even though a direct enlargement at time \(D\) has a zero denominator.

Conversely on a passing set at physical side \(r_0\) the estimates in the necessity proof of XIV.3 actually decay exponentially in \(r\). Indeed \(2^j\) in that proof is at least a fixed positive multiple of \(r/r_0\) for large \(r\), including the smaller cubes used to bound the traces at any prescribed positive fraction of the side. The observed unmarked bands at the **fixed** \(h\) are read by the same independent local rules in fine windows of radius \(\le D/8\) for all large \(r\), since the added radius is only \(C L^{k-h}\). Thus \(\limsup_k\delta_{k,h}(r)\) on that set is at most \(C e^{-c r}\). This implies (215) and proves both equivalences.

**ARGUED** This result changes the kind of estimate one could try to prove. Use the marginal of the positive unmarked law at mesh \(L^{-h}\). On a torus of side \(rL^h\) bound the ability to tell whether two strips separated by a distance of order the diameter came from one sample or two. It is enough to beat a particular power of that diameter on an unbounded sequence, after the specified cutoff liminf. The local estimate off the retained data costs exponentially little in the diameter. The *law of the retained data* is still unknown at the needed precision. In particular it is not the toy seam or a bare theory at the coupling of row 2450. Equation (214) quantifies what part of changing the observation can be certified without that precision.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Elementary constants in the cuts, graph and rate calculation. The limiting state space, conditional probabilities and switching proof are analytic arguments. Files `scratch/SwitchArithmetic.lean` and `scratch/SwitchArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.71 1.75 1.75. Command `~/.elan/bin/lean -j1 -M 4000 SwitchArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.switchWindows' does not depend on any axioms
'R2456.switchExponent' does not depend on any axioms
```


## Experiment XVII · finitely many symbols per link, including the pressure

**ARGUED** Rounding an observed link to a small cell in the group everywhere would cost an error proportional to the number of links. For (215) even a small fixed error is too much. We first keep the exact values, but arrange that their residual influence inside the bins uses a sparse set of sites. These sites must include the locations where the rule for a hot plaquette might change. Then we sum over **whole connected components** of the residual interactions. This gives a second comparison, on partition functions themselves with a common extensive term. It does not require approximating each partition function by independently fitting its normalization.

### XVII.1 · Local factors for the action with holes

**PROVED given the cold-chain hypotheses of VI.** We will use the following locality statement at the stopped level of XVI, with \(X=X_t,\ R=R_t,\ t\ge1\). For brevity call the cut region
\[
              S(U)=\Lambda_n\setminus
                  (\text{hot sites})^{+2^{12}}
\]
where \(\Lambda_n\) denotes the torus of sites. The action of ED 156–157 is a sum \(\sum_y A_y(U)\) with \(0\le A_y\le N_{\rm c}(0)\sigma^2\), where \(N_{\rm c}\) is the constant function of derivative order in the cold-chain inputs. For \(l\ge R/4,\ 2l+2<n,n'\), equality of link data in the corresponding boxes of radius \(l\), at centers congruent modulo \(L\), implies
\[
                    |A_y(U)-A_{y'}(U')|\le C e^{-c l}.            \tag{221}
\]
Use the same step depth and parameters across volumes. See `SharesOfHoledFieldsForget` 10–23, `SharesOfHoledFieldsForgetProofForm` 276–292, 343–373 for the related SA assertion. The argument here uses the cold-chain statements directly.

**Proof.** Use the minimal shares of `SharesAndCostsOfAStep` 15–21, `ChartsChainsAndShares` 49–63 and `FieldsOnATorus` 94–101. We verify regularity of the domain since replacing it by a whole cold torus without checking holes could give the wrong local terms. The intervals of the lump grid partition each coordinate into lengths at least \(2^{14}\), by `CutsLumpsBasesAndContours` 37–49. A removed lump is a product of these intervals enlarged by \(2^{12}\) on each side, in the periodic coordinates. Across any one coordinate the possible change edges of membership in *any* enlarged interval are the original partition boundaries shifted by \(+2^{12}\) and \(-2^{12}\). Distinct such edges are separated by at least \(2^{13}\). In a box of radius \(2\cdot1024\) there is at most one such edge per coordinate. All intervals changing there change in the same sense. Choose the sign of each coordinate so that membership in each interval is nonincreasing under motion in that direction in the box. Then membership in a removed product, and in their union, is nonincreasing. Thus any retained site within radius \(1024\) stays retained under the signed offsets of that radius. This is `IsOrthantRegular` of `ChartsChainsAndShares` 10–13. The top plaquettes contained in the retained region are cold since every hot plaquette loses its corners.

The minimum exists on the finite product of compact groups. The shares are independent of minimizer by `ConstantsOfTheColdChain` 9–22 and `PropertiesOfTheColdChainForm` 45–59. Summing gives the minimum because every plaquette in the action contributes exactly four quarter shares, and each fit two half shares. This applies also if only some cells remain, by `LevelsAndFields` 61–82. The bounds on a share are part of the same hypotheses. Its measurability follows even without selecting a minimizer measurably. On a fixed region, convergence of boundary fields has convergent subsequences of minimizers by compactness. Every such limit minimizes for the limiting field by continuity with the boundary held as the top variable. Uniqueness of the shares gives continuity relative to the cold regular inputs. There are finitely many choices of region, with Borel membership.

For (221) the retained regions agree in radius \(\lfloor l/2\rfloor\) since the distances needed to test hot lumps and thicken them are fixed and eventually smaller than \(R/8\). Congruence ensures the same lump intervals. Use `HasComparableCellShares` of `PropertiesOfTheColdChainForm` 61–68 at derivative order zero with \(s=\sigma\). This proves (221). The proof also compares to a regular whole cold torus with matching links if the region here contains the matching inner box. In that case the congruence condition for the lump grid is unnecessary.

### XVII.2 · One finite partition for every size and cutoff

**PROVED.** Fix \(h\) sufficiently large as in XVI, increasing its minimum once more if needed. Choose a finite Borel partition \(\mathcal P\) of the single-link group, with representatives and small geodesic diameter \(\delta>0\), the same for all links, sizes and cutoffs. The choice of \(\delta\) is given below. Write \(\xi\) for the array of symbols. Null bins can be omitted. Let \(P(\xi)\) consist of the origins of faces whose representative plaquette has chord \(\ge\sigma/2\). With \(4\delta<\sigma/8\), every possible hot face has origin in \(P(\xi)\), and every such origin has an actual plaquette of chord at least \(\sigma/4\). This follows by the bi-invariant distance and the chord bound by arc length. Thus (177) applies to
\[
                             Z=Y\cup P(\xi)
\]
using \(\epsilon\le\sigma/4\). The letter \(P\) with argument \(\xi\) denotes this possibility set, not the transfer. Work with all late \(k\) and all large \(n=rL^h\) under consideration. The values of \(X\asymp h,\ R\asymp h^{1/100}\) are bounded at fixed \(h\) independently of \(k,r\).

Use the **whole** exponential at \(y\) in ED's density
\[
                         G_y=\exp[-X A_y+\phi_y].
\]
Its log has oscillation \(\le C e^{-c l}\) on live states agreeing on full local data within \(l+2\), \(R\le l\le n/3\), including across sizes when both have this room and the centers agree modulo \(L\). Indeed use (221) and ED 175–182. The factor \(X\le R^{100}\) is absorbed by decreasing the exponent. We call \(y\) clean if \(Z\) misses its radius \(R\) box. There is the following strengthening.
\[
 \begin{gathered}
     y,y'\text{ clean, congruent, with matching symbols out to }R+2\\
            \Longrightarrow\quad
               |\log G_y-\log G_{y'}|\le C e^{-cR}.               \tag{222}
 \end{gathered}
\]
The link values in the bins, the support and the labels outside those neighborhoods are arbitrary live choices.

To see this, in the box of radius \(m=\lfloor R/2\rfloor\) make a reflected torus of side \(4m\) exactly as in XII.1. Inside it use either the actual links or the representatives. The entire reflected torus, including the paths interpolating each link to its representative one link at a time, is cold by the margin in the plaquette test. One can interpolate on the original box and reflect the intermediate field. Alternatively every reflected link stays within \(\delta\) of its corresponding representative, with orientation adjusted on reversal. Through radius \(\lfloor R/4\rfloor\) the actual reflection matches the input, with no nearby hot lumps, holes or support. The side exceeds the ambient floors for \(h\) large. Thus (221)'s proof compares \(A_y\) to the reflected whole-torus share and ED 183–189 compares \(\phi_y\) to the reflected centered cold density at cost \(C e^{-cR}\) in log \(G_y\). The first-derivative bounds of `PropertiesOfTheColdChainForm` 54–59 and ED 41–51 show that changing the reflected field to its representatives costs at most \(C(1+X)R^4\delta\). Indeed vary along geodesics, sum the individual derivative bounds, allowing even the whole reflected volume. At the representatives the reflected answers agree exactly. Choose \(\delta\) small enough to absorb this cost into \(e^{-cR}\) for the bounded range of \(X,R\) at the fixed \(h\). This proves (222), with \(|\log G_y|\le C(1+X)\) on clean sites as well.

**PROVED, consistent auxiliary choices.** Repeat (217) for these \(G_y\)'s with the following refinements. At the first radius \(R\), read full data within \(R+2\) at unclean sites, but only the clean indicator and the symbols there at clean sites. At subsequent radii \(l\le\lfloor n/3\rfloor\) read full data in radius \(l+2\), and at the final radius \(n\) read everything. The full data include the earlier readings since testing \(P(\xi)\) needs at most one extra lattice layer. By (222) the first log oscillation still has the required exponential bound. The later ones follow from (221) and ED. At each \(l\) short of the final radius we can choose **the same function** \(b_{y,l}\) of those readings for every size on which it is used and position of the specified residue class. To do so, for fixed cutoff take the conditional infimum in the countable mixture over all allowed sizes and positions of that class permitting this radius, with strictly positive mixing weights. Include relative positions in the local data, not the size or the absolute center. The step table, depth and labels are the same. The oscillation estimates hold across the mixture. A lower bound at the preceding radius still holds almost surely in this submixture and is measurable in the next data. Thus the successive essential infima are still nondecreasing almost surely on every size in use. As before take nonnegative differences and complete with the exact factor at the last radius. On clean first readings write the value as \(w_y(\xi)>0\), bounded between \(\exp(\pm C(1+X))\), using a bounded positive default for unused patterns. These versions on null data do not change the integral on the live set. Formula (218) now holds **with the action already included** in the \(b\)'s. The omitted global factor in ED is just the flat value \(F_{t,n}\).


### XVII.3 · The finite-alphabet test

**PROVED.** In (214) and (215) one can replace \(\delta_{k,h}(r)\) by
\[
    \delta^{\mathcal P}_{k,h}(r)
       =\|{\cal L}(\xi|_{A_0},\xi|_{A_1})
             -{\cal L}(\xi|_{A_0})\otimes{\cal L}(\xi|_{A_1})\|_1   \tag{223}
\]
with one fixed partition as in XVII.2. In fact the upper comparison of the marked outputs still holds when the data agreed on in the completions are just symbols.

Repeat the three samples of XVI.2 with the two completions now conditional on the respective **symbols** in \(A_i\). Given all the symbols in all three samples the conditional laws are products across samples, with the true enlarged laws conditional on their own symbols. The reference for the remaining links is product Haar restricted to their bins. Use the graph of (219) with support union replaced by the union of the three \(Z\)'s and the auxiliary balls of radius \(l_y^*+2\) for \(l_y^*>R\). The proof of (219) is unchanged, using (177), the modified (217) and \((l+2)^8\) in the per-ball count.

On success select **all** graph components intersecting \(S_i\), not only those with support centers there. In the union of the selected components and \(S_i\), interchange between the corresponding pair of samples the links based at each site, support indicators with any labels, and the auxiliary radii. These switches are disjoint and inside \(A_i\). The bin arrays do not change. The union of the supports and the maximum radii do not change either, so this is an involution.

Here are the extra checks in the density. Every plaquette that could be hot is centered at a possibility site. At a switched such site, the links determining hotness are switched together and the possibilities are common to the pair, by the agreeing bins with ample margin. At an unswitched such site the links determining hotness have not been switched. Thus all changes in hot lumps, required thickenings and component membership stay inside the corresponding components, since their radii including \(2R\) are less than \(12R\) for large \(h\). In particular there is no new unpaired hot face at a fractional-bin boundary. Each affected factor \(\Phi_C\) reads internal links and labels only. A site factor on the first radius at an unclean site reads radius \(R+2\), contained in the \(12R\)-ball of a nearby union site. If the clean status can change, there is such a union site too. On the clean branch with no such site, the first factor reads only unchanged symbols. A higher-radius factor has its entire reading box in its graph component. These facts check every term, including a site at which the auxiliary choices in the two samples differ. Thus the product of all factors is preserved. The reference measure is again preserved piecewise by permutations, now including swaps of whole link variables with identical bin restrictions. Use the full-measure argument following (219). This proves the claimed comparison by composition with XVI.1. Necessity in (215) still holds by data processing. This proves (223).

**PROVED, the thickness needed.** There is a fixed \(C_h'<\infty\) such that the test (215) with (223) is unchanged in force if the two symbol bands have radius only
\[
                            \lceil C_h'\log n\rceil .              \tag{224}
\]
More exactly, choose any fixed \(b>9\); for sufficiently large \(C_h'\) the additive error in (214) with this version is \(O_h(n^{-b})\). To check, replace \(w\) in XVI.1 by \(\lfloor B\log(n)L^{i/2}\rfloor\) and keep \(l=\lfloor w/1000\rfloor\). The polynomial prefactors from (216), the activity comparison and the continuous estimate can be retained, giving a bound \(C(mX)^C e^{-c w}\) before summing. Indeed the truncation uses \(m^4\) and the sum of the weighted errors is bounded by a fixed power of \(m\) by (139). In the continuous comparison there are at most a fixed power of \(m\) bonds and pairs and polynomial gradient factors in \(X\). The ratio \(R/w\) tends to zero uniformly in \(i\), and \(\log(mX)\le C_h(1+i+\log n)\). Thus \(B\) sufficiently large makes the sum \(O_h(n^{-b})\). The total radius on the marked top is at most \(C B\log n\) by the same geometric series. In (219), ask for diameter smaller than \(B'\log n\) with \(B'\) sufficiently large. The path count is at most \(C n^4\exp(-\gamma' B'\log n/2)\). Choose \(C_h'\) larger than the combined radius and this diameter with room for the fixed margins. The switch then gives exactly the new error assertion. Necessity follows by inclusion in the old bands.

**ARGUED** The open estimate is now on two lists with \(O_h(r^3\log r)\) entries, from a finite alphabet independent of \(r,k\). The number of different lists is exponential in that count. The replacement uses all their joint probabilities. In particular bounds of order \(o(r^{-9})\) on each entry of a matrix of pair correlations of single symbols would be insufficient as a direct proof of this estimate.


### XVII.4 · A partition sum with common weights

**PROVED under the same hypotheses.** Fix \(h\) and the partition in XVII.2. Use only \(k>h\) sufficiently late. There is a nonnegative finite sum \(\mathscr P_{k,h}(n)\) at each sufficiently large \(n=r L^h,\ r\in2\mathbb N\), with the following properties.

* Its inputs are the symbols, two further discrete choices at each site and a **common table** of weights of finite patterns, periodic in position modulo \(L\). A weight need only be stored once for all sizes in which it occurs. The full table is countable.
* One of the additional choices is a bit, the other a positive integer. At each \(n\) only integers \(\le n\) are used. There are constants independent of \(k,n\) such that
\[
 \begin{split}
  e^{-C_h n^4}&\le\mathscr P_{k,h}(n)\le e^{C_h n^4},\\
   0&\le 1-\mathscr P_{k,h}(n)/J_{t,n}\le C_h e^{-c_h n},\\
   \Phi_2(D)&=16\log\mathscr P_{k,h}(n)-\log\mathscr P_{k,h}(2n)
                                         +O_h(e^{-c_h n}).       \tag{225}
 \end{split}
\]
The normalized sum also gives the ordinary symbol law with error \(O_h(e^{-c_h n})\) in mass of variation. The last line is at the common actual fine coupling of VI.1.
* Instead one can use only patterns of diameter at most \(B_h\log n\) in addition to the fixed local windows. For any fixed \(b>0\), with \(B_h\) sufficiently large, the same estimates hold with error \(O_h(n^{-b})\).
* Each fixed pattern has weights bounded uniformly in \(k\). Subsequence limits therefore give a **single** model of this type for all large sizes, with the same estimates on limits.

**Construction.** Use one sample of the last expansion in XVII.2. The two choices are membership in \(Y\) and \(l_y\). Form the graph of XVII.3 with this one sample, so \(Z=Y\cup P(\xi)\). Discard a term if any graph component has diameter \(\ge n/100\), including if any radius is final. By (219) this discards at most \(C_h e^{-c_h n}\) of the mass. The final radii see the whole torus and are used only in this estimate. Every remaining graph component \(Q\), identified with its union of balls, lifts without ambiguity up to translation into a box of radius \(n/100\) on \(\mathbb Z^4\). Indeed take a point of the union and lift all offsets by their unique short representatives. All differences now have norm at most \(2n/100\), hence are the short differences on the torus. The attached balls lift in full. The same argument works with the logarithmic cutoff.

Take as base product
\[
          \prod_{e} \operatorname{Haar}(\xi_e)\ \prod_y w_y(\xi).
\]
Here \(\operatorname{Haar}(\xi_e)\) denotes the probability of the indicated bin. Use the positive default of XVII.2 whenever necessary, including patterns that never occur clean. In each \(Q\) put all the following corrections.

1. Evaluate every actual hot-face test with origin in \(P(\xi)\cap Q\), compute the resulting hot lumps and check ED 85–87 there. Include the indicator of success. Indeed every required thickening is contained in the corresponding \(12R\)-ball by the fixed lump diameter. All \(R\)-components of \(Y\) and all possible witnesses for their hull condition are local to the same \(Q\) by that margin.
2. Multiply by \(\Phi_C\) for each \(R\)-component \(C\) of \(Y\) in \(Q\), requiring it to be nonzero. Include all ratios \(b_{y,l_y}/w_y(\xi)\) for \(y\) unclean or \(l_y>R\) in \(Q\). At an unclean first reading the box of radius \(R+2\) is contained in a nearby \(12R\)-ball. Higher readings are contained in their own balls. If a higher term uses the earlier clean indicator it reads that too. At all other sites the base already gives exactly the needed factor.
3. Integrate these corrections over links based in \(Q\) with independent Haar laws normalized in their bins, and over labels on \(Y\cap Q\) with their product reference measure. This is the weight of the pattern. Record all necessary symbols, allowing an added boundary of width \(R+3\) for symbol checks. The extra symbols can be shared by several patterns. They are fixed before these integrations.

The terms just used are indeed common across sizes. For \(\Phi_C\) take any lifted box containing the set with one unit of room. ED 161–172 applies since the placement is fixed modulo \(L\) and the box fits strictly in half of each torus. The same class of label spaces and measures is used at the stop. The local functions \(b\) were constructed across sizes. The hull checks use the common lump grid. To sum, enumerate \(\xi,Y,(l_y)_y\), discard the long terms and multiply the base product by all the pattern weights. There is no additional placement or ordering multiplier. The graph and its components are determined by these choices. Outside the corrections all remaining integrations are against normalized bin probabilities. Thus by positive integration this prescription gives just the retained part of \(J_{t,n}\).

**Finiteness and uniform bounds.** To remove any ambiguity in the prescription, set the weight of a pattern to zero if there is no surviving full discrete assignment of positive integrated mass containing it on *any* of these tori. This convention does not remove any positive mass. A possible bound on a weight in use is
\[
                               \exp(C_h |Q|).                      \tag{226}
\]
In fact choose a full assignment of positive mass witnessing its use. Keep data outside \(Q\) satisfying the outside tests with all needed factors positive. Such data form a set of positive reference measure. For each internal choice with positive local corrections we have a live full state, by the separation just proved. On almost every such state \(b_{y,l_y}\le G_y\). Here the reference null-set assertion follows from positivity of the *unsplit* density on live states. Use Fubini to choose the outside data so that this holds for almost every internal choice. The label measures are sigma-finite by ED 56–77. Within \(Q\), the inverse base factors cost at most \(\exp(C_h |Q|)\). Drop the nonpositive action terms. The sites at distance strictly less than \(R/4\) from \(Y\cap Q\) all occur in the corrections. All remaining corrected sites in \(Q\) are at distance at least \(R/4\) from every mark, including marks of other components, so their log terms cost at most \(2E\) each by `ThreeFactsOfAnExpansion` 16–19. For fixed internal links use ED 197–210 with the subset of **all** classes of \(Y\) belonging to \(Q\). Their union is \(Y\cap Q\). Other class factors are nonzero independently of internal data by ED 168–172. This bounds the remaining integral of factors and near exponentials over internal labels by one. It also covers an empty subset, with unit empty product. Integrate over the normalized bin laws. This proves (226) without using the total mass of a label space as a constant.

The resulting finite sum gives the desired restriction by product integration, including on zero assignments, since zero factors or a zero local integral then give zero. The upper and lower bounds follow from VI.2, using its product-cap lower bound without the upper restriction on side, the upper bound in `ThreeFactsOfAnExpansion` 20–22 and the small discarded mass. Equivalently at fixed \(h\) a product of sufficiently small fixed caps in (70) already gives the stated lower bound by the share bound and the centered bound. The log of the flat factor cancels to exponential accuracy by (68), proving (225). Conditioning on the retained terms changes a law by at most twice the discarded probability. This proves the symbol assertion too. For the shorter truncation, (219)'s proof gives \(C n^4 e^{-c B_h\log n}\). The same full table can be used, retaining only the shorter components. This proves the claimed precision adjustment.


### XVII.5 · Letting the real weights settle

**PROVED.** From any sequence of late cutoffs tending to infinity choose a subsequence with \(R\) constant, then one on which all the \(w\)'s and all finite pattern weights converge. Use their common bounds, countability and diagonal selection. For each fixed size the sum and all its marginals converge, since there are finitely many terms and the partition sum is bounded below. Write \(\mathscr P_*(n)\) for the limiting sum. If needed extract further so all \(\Phi_2(rL^k)\) converge, using (225) separately at each \(r\). We do not assert uniqueness of any of these limits.

With the cited dyadic contraction in XIII.5, S1b is equivalent to **some** such extracted table satisfying
\[
    \liminf_{r\in 2\mathbb N,\ r\to\infty}
       \big(16\log\mathscr P_*(rL^h)-\log\mathscr P_*(2rL^h)\big)
                                      <1/100 .                     \tag{227}
\]
Equivalently that liminf is zero for some extracted table. It is always nonnegative by positivity of the fine defect and (225). If it is strictly below threshold, take a fixed sufficiently large \(r\) with a fixed margin and use the vanishing error of (225), then convergence at that \(r\). Conversely extract on the passing set in S1b. Every fixed dyadic enlargement passes with the quadratic improvement of XIII.5, so the same extraction gives liminf zero. Either truncation of XVII.4 works here. This also explains why the order of extraction is harmless even though no continuity of a phase transition in the infinite list of weights was used.

**ARGUED** A single finite pattern now has a price independent of the final volume. This addresses the fine comparison defect in using a different model at each size. The price includes an integral with **all** internal choices and the extraction is not effective. Strong-coupling estimates on a guessed array of prices would need a stability theorem and a way of placing the actual table within its hypotheses. The existence and boundedness of the table give neither.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Scale margins and elementary powers in XVII. No claim of Lean verification of the comparison. Files `scratch/SymbolArithmetic.lean` and `scratch/SymbolArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.53 1.80 1.78. Command `~/.elan/bin/lean -j1 -M 4000 SymbolArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.symbolMargins' does not depend on any axioms
'R2456.symbolDoubling' does not depend on any axioms
```


## Experiment XVIII · integrating full Haar with a thin set of pins

**CITED** Rows 2346, 2349 and 2351 lead to a useful test of this approach. See `library/cmteu-sparse-haar.md` 5–9, 19–37, 97–113, 137–154, 207–215, `library/cmteu-cut-hulls.md` 5–13, 120–161, 219–264, 276–329 and FINISH.md 2442. The desired bound (14) there concerns a pair of newly integrated bonds **after** an arbitrary subset of grid bonds has already been integrated. A cold arc, a bound on one joined hull or a proof with a rate depending on the number of previous integrations would all miss the point. The last of those rows reports a way the floor difficulty in (O) could be avoided by choosing the table again. I make the simultaneous choice explicit. I will use the erasure idea of row 2349, with a new test for what has to be erased.

**ARGUED** The cost of the largest offending region should include the energy of ordinary links, including small ones, in a collar chosen *after* seeing them. Then the price of erasing that collar can be charged to the inside. Away from those regions use the actual Hessian on the links still to be integrated. This permits substantially more Haar integration than the grid in row 2346. A restriction will remain on how far one has to go to find an alternative path of pinned links.

### XVIII.1 · Statement and scope of the pins

**PROVED below under explicit hypotheses.** Use VI.1–2, the cut-share argument of XVII.1 and the convex comparison `TwoLawsOnACommonPart` 7–31 of X.3, all as unrefereed inputs in the senses specified there. The other claims on recovery of the fine spectrum are **not needed** in XVIII. Let \(X=x_t,\ R=\lceil X^{1/100}\rceil,\ t\ge1\) be at a level in the run. For bonds \(T_0\) of the side-\(n\) block torus define
\[
        W_n(T_0)=\int {\mathcal D_{t,n}(U_{T_0},1)\over F_{t,n}}\,
                       dU_{T_0},\qquad W_n(\varnothing)=1 .
\]
Integrate against independent probability Haar, pinning the complement to identity. No restriction to cold values in this definition. Retain a set \(\Pi\) of obligatory pins. Suppose for every oriented bond outside \(\Pi\) there is a path on the undirected pinned graph joining its endpoints of length at most \(B\), with **the same displacement on the cover**. Assume
\[
           1\le B\le X^{1/1000}.                                   \tag{228}
\]
For negative traversals use inverse links. Take \(X\ge X_0(T)\) sufficiently large depending on the fixed parameters in VI, and restrict \(X\le X_1<\infty\). For all sufficiently large block sides, uniformly in the depth, cutoff, choice of such pins and arbitrary subset \(S\) of other free bonds, and distinct \(e,f\notin S\cup\Pi\),
\[
 \left|\log {W_n(S+e+f)W_n(S)\over W_n(S+e)W_n(S+f)}\right|
                                  \le C e^{-c d(e,f)}.             \tag{229}
\]
Here \(+\) adjoins a bond, \(d\) is source sup distance, and \(C,c>0\) may depend on \(T,X_1\). For every free subset \(S\) and its full inverse image under the twofold cover in each direction we have
\[
       |16\log W_n(S)-\log W_{2n}(\pi^{-1}S)|\le C e^{-c n}.         \tag{230}
\]
The sixteen lifted copies have independent Haar measures. In particular no \(n\)-dependent decrease in free density is needed.

**PROVED, parameter choices.** The lower threshold \(X_0(T)\) used below depends on admissible fixed parameters only, not on \(X_1\), the eventual bound at a stop. In particular the constants of the step parameters in ED are independent of the floor \(y\) except for \(y_1=y\) itself, by `ParametersOfARenormalizationStep` 64–88. The convex comparison is a general implication. The proof below uses \(R\) large compared to all fixed lengths and powers of \(X\) dominating smaller powers times logs. Thus there are two versions.

* On the original joint choice of VI, choose sufficiently large fixed \(h\), then \(t=k-h\) at late cutoffs. By (67) both bounds on \(X\) hold and any prescribed fixed \(B\) is permitted for \(h\) sufficiently large. There is no change to the family.
* To use \(t=k\), run VI.1 with one more lower bound \(y\ge X_0(T)\). For any preassigned finite \(B_0\) include \(y\ge B_0^{1000}\). Specifically, keep the constraints in `FirstExitPathDefs` 12–36 exactly the same and in line 36 increase the existential \(y_0\) to the maximum of its previous value and these bounds after \(T\) is fixed. The eventual assertion is thereby strengthened to include the new lower bounds. Then apply the same common choice, roots and no-escape argument as in VI.1, obtaining the fixed \(X_1\) after \(g_0\). This supplies the two-volume and growth statements in VI.1 at the same time. Any further **fixed** lower requirement on \(X\) depending on \(T\) alone can be included the same way. In particular row 2338's simultaneous selection need not have supplied (228) or the needed threshold on its old final level. No inference for a previously chosen terminal table with an unknown floor margin.

**PROVED, examples.** The sparse grid in row 2346 has \(B=3\) for sufficiently large grid spacing. Replace a direction-four bond by a unit transverse step, a parallel bond and a transverse return. With \(t=k\) as just specified, (229) gives its (14), and (230) handles the entire signed sum, hence also the remaining term (13) using the low-order estimate there. These claims concern the **new simultaneous choice**. The same argument applies to any more restricted mask satisfying (228).

Here is a denser example. Fix any \(s\ge2\) dividing the side. Pin precisely the straight edges of the grid of side \(s\), i.e. all bonds in each direction with all three transverse coordinates multiples of \(s\). The fraction of pinned bonds is \(s^{-3}\). Integrate all other bonds. For this example (230) holds if \(C_0 s\le X^{1/1000}\) with an absolute constant \(C_0\). To see this attach off-grid vertices to grid vertices by a nearest-neighbor forest, for instance in each half-open \(s\)-cube decrease positive coordinate offsets in fixed order, stopping on first hitting a grid line. The path has length at most \(4s\) and there is one grid root per tree. Fix the forest links to identity too. This leaves the integral **unchanged**. For fixed forest values recursively choose gauges identity at the roots and propagating along the trees to make those links one. By ED 230–234 the weight is invariant, and the remaining independent link Haar measures are unchanged for these fixed gauges. The integral is independent of the forest values and their Haar mass is one. In the cover one can use exactly the lifted forest. Every endpoint now has a pinned path of length at most \(5s\) to a grid corner. The two chosen corners for adjacent endpoints have a grid path of length at most \(10s+1\) in the lifted lattice by the path through those endpoints. Use coordinatewise grid steps and reverse the second path. This gives the required bound, for example \(C_0=24\). Here the conclusion before adding the forest concerns the integral with **all** non-grid variables free. Further pins need to respect the path or gauge argument. No arbitrary pin can be moved through a gauge fixing that changes it.


### XVIII.2 · Which variables are exceptional?

**PROVED.** In estimates down to the last use of the large-\(X\) conditions, \(c,C\) can depend on the fixed parameters but are **independent** of \(B,X,X_1,n\), unless marked otherwise. Take \(n\) much larger than \(R^2\), as is possible uniformly at bounded \(X\). Put \(\theta_e=d_{\rm arc}(U_e,1)\le\pi\). For each free bond, the prescribed path and the bond give a loop on the cover. Sorting at most \(B+1\) steps and canceling opposite neighbors shows
\[
       \theta_e^2\le C B^4
          \sum_{p:\ d(p,e)\le C B}\min(|U_{\partial p}-1|^2,L^{-4}).
                                                                    \tag{231}
\]
Each elementary interchange costs the chord of a plaquette by invariance and the triangle inequality. There are at most \((B+1)^2\) such moves in the indicated box. Bound by the largest chord there and use \(\theta\le(\pi/2)|U-1|\) and \(|U_{\partial p}-1|^2\le4L^4\min(|U_{\partial p}-1|^2,L^{-4})\). A face is charged by at most \(C B^4\) bonds. Thus on the entire space of links satisfying the pins the full minimizing action has the lower bound \(c B^{-8}\sum_e\theta_e^2\) by (73). In particular its Hessian at the identity in log coordinates on the free links is at least \(c B^{-8}I\). Any subset of free links has the same lower bound with these pins.

Partition each coordinate of the torus into intervals of length between \(R\) and \(2R\) by distributing the remainder. Call their products cells here, distinct from the cells in the minimization over finer scales. Distances on the cell indices are periodic sup distances. Choose
\[
     \epsilon=\epsilon_0 B^{-8},\qquad
     0<\epsilon_0<\sigma/100,\qquad M=R .
\]
A further, \(X\)-independent smallness requirement on \(\epsilon_0\) is given in XVIII.4. Evaluate the ED expansion for the partially pinned integral pointwise at the pinned values, using its exact `sum` and `form`. Call a cell bad if it contains a site of \(Y\), or some link based there has \(\theta_e>\epsilon\). Connect bad cells at cell-index distance \(\le10M\). An index \(A\) of the resulting gas is any nonempty connected set of cells for this adjacency. It may be vacant or occupied. An occupied index records a whole connected component of the bad cells and **all** fields, support and labels in
\[
       D_A(j)=\bigcup\{\text{cells at index distance at most }j
                              \text{ from }A\},\qquad H_A=D_A(M).
\]
There are finitely many indices in each volume. Distinct occupied sets have index distance \(>10M\). Their \(H_A\)'s are disjoint.

Here and below the record of \(A\) requires the bad cells in \(H_A\) to be exactly \(A\). It includes the local conditions of ED 85–87 and positivity of all class factors there. This is unambiguous. A hot face has a link of angle \(>\epsilon\), all associated lumps and required thickenings are within a fixed number of cell layers, and the links for the test are there too. An \(R\)-chain in \(Y\) cannot jump between different components of bad cells. The witnesses for the hull condition are in the same enlarged region. Each \(\Phi_C\) uses only the record by ED 168–172. On its own record space use the restricted product of Haar or pins for the links, counting for the support, and the label reference. Outside occupied regions we have **independent domains** \(\theta_e\le\epsilon\) on the remaining free links, with empty support. These latter fields are still integrated with the joint density. This describes a bijection on the live states, with the reference products on each piece. Vanishing component factors contribute zero. There is no division by a density at a prescribed hot field.

### XVIII.3 · Paying for a whole component at fixed exterior

**PROVED.** The conditional odds of occupying \(A\), after integrating its record and the ordinary small variables, with the other records fixed, are at most
\[
                 \alpha_A=\exp[-c X B^{-24}|A|].                    \tag{232}
\]
Here \(|A|\) counts cells. The bound holds with **any** subset of additional identity pins. To prove it, for a feasible occupancy keep fixed everything outside \(H_A\), including all the small variables there. The vacant state is possible, with all its new variables in the small domain. Infeasible occupancies cost zero.

Write \(Y_A=Y\cap H_A\). Let \(q\) be the number of hot lumps contained in \(Y_A\) plus the excess length of \(Y_A\) in ED 91–93. It is zero for \(Y_A=\varnothing\). The cover there gives \(q\) balls of radius \(4R\) covering \(Y_A\). Each ball meets \(O(1)\) cells. Conversely \(q\le C R^4|A|\), since the hot lumps are disjoint, and one further ball per site would suffice. Let
\[
        E_j=q+\sum_{e:\ \operatorname{base}(e)\in D_A(j)}\theta_e^2.
\]
For \(0\le j\le M\),
\[
                 c B^{-16}|A|\le E_j\le C R^4 M^4 |A|.             \tag{233}
\]
Indeed every bad cell is paid for either by the cover or by one large link. For any sufficiently small fixed \(\eta>0\), there is a \(j\ge6,\ j+5\le M\) with
\[
                         E_{j+5}\le(1+\eta B^{-8})E_j .
\]
Otherwise stepping by five from six gives exponential growth in \(M B^{-8}\), whereas (233) allows only a polynomial ratio in \(X\). By (228), \(M B^{-8}\ge X^{1/500}\). Choose the first such \(j\) using the field and support only.

Erase \(Y_A\) and replace all free links based in \(D_A(j+2)\) by links of angles \(\le X^{-1}\), keeping the other links fixed. Use a prime for the new state. It is admissible and has the same nonzero exterior class factors, since every changed hot-face test is surrounded by the new small region or by the old small layers, and none remains there. All erased marks were in \(D_A(0)\). The new cap lies in the small domain for \(X\) sufficiently large. We show first that for \(c_0=\sigma^2\min(\kappa,\kappa_1)>0\)
\[
 \begin{split}
    \sum_{z\in D_A(j+1)} A_z+c_0 q&\ge c B^{-8} E_j,\\
    \sum_{z\in D_A(j+3)} A'_z
       &\le C\big[E_{j+5}-E_j+
                    R^4 M^4 |A|(X^{-2}+e^{-cR})\big].              \tag{234}
 \end{split}
\]

For the first bound restrict the original minimizing history to the retained top sites in \(D_A(j+1)\). Its action on this subregion is at most the indicated original share sum. Indeed each finer plaquette and each fit counted in the subregion has **all** its contributing corners or endpoints in cells of that subregion and thus all its shares are counted. Other terms are nonnegative. See `LevelsAndFields` 61–82, 89–103, `ChartsChainsAndShares` 49–63. Minimizing on that subregion can only decrease this action. Coercivity `ParametersOfARenormalizationStep` 12–17, 90–94 applies to every subregion. Use (231) on links in \(D_A(j)\) whose entire box there is retained, since \(C B<R\) eventually. The other links are within \(C B\) plus a fixed distance of a deleted lump. Only lumps of this component can be relevant and they number at most \(q\). This costs at most \(C B^4 q\) in the sum of squared angles, by \(\theta_e\le\pi\). Hence \(E_j\le C B^8(\sum A_z+q)\), as required.

For the second bound compare to the whole cold field equal to the new links based in \(D_A(j+4)\) and identity elsewhere. All these links have angles \(\le\epsilon\). Holes are absent near \(D_A(j+3)\), so (221)'s proof gives \(C e^{-cR}\) per share comparing to this field. Its share sum on the subset is bounded by its full action by nonnegativity. A uniform upper bound for that is \(C\sum\theta_e^2\) on the small field. This follows either by Taylor's formula with the row bounds in VI.2 and vanishing first derivative at the identity or by taking the finer levels flat in (72). The cap contributes \(O(R^4 M^4 |A| X^{-2})\), giving the second line.

Outside \(D_A(j+3)\) compare action shares and site terms with their primed values. The distance \(l\) from the changes is at least \(R\). Use (221) and ED 175–182 at radius \(\lfloor l/2\rfloor\); for the action this may include near holes of other records, as allowed in XVII.1. Bound the sum of the absolute differences in the log factors there by \(C(1+X)R^4 M^4 |A| e^{-cR}\), by summing an exponential from each changed site, reducing the exponent. This holds on every live choice of the labels being integrated. Within \(D_A(j+3)\), the old terms at distance \(<R/4\) from \(Y_A\) are integrated with the product of its class factors. Apply ED 197–210 with those classes, the same outside labels, and the union \(Y_A\). This costs at most \(\exp(-c_0 X q)\), including all possible internal label states. For the empty union the cost is one. All other old terms there and **all** new terms there have absolute log contribution at most \(2E\) per site by `ThreeFactsOfAnExpansion` 16–19. Other records are too far to matter to that bound.

Combining with (234), the integrated density on the original mask relative to **any** such cap replacement has log ratio at most
\[
       -c X B^{-8} E_j + C X\eta B^{-8}E_j
                  + C R^4 M^4 |A|(1+X e^{-cR}).
\]
Choose \(\eta\) small depending on these fixed constants. The common flat value cancels. To pass to actual odds, sum over the choices of \(j\) and support, at most \(M\,2^{C R^4|A|}\). For fixed support and \(j\) retain all links outside \(D_A(j+2)\) and integrate the old links inside against their probability laws, dropping restrictions after using the uniform bound. Average the new links there against their normalized cap laws. The total loss from normalizing is at most \(\exp(C R^4 M^4 |A|\log X)\) by the cubic Haar cap bound. The remaining integration is over part of the allowed vacant domain. No comparison of the number of labels before and after erasure is needed. Finally \(R^4 M^4\log X=O(X^{8/100}\log X)=o(X B^{-24})\). This proves (232) for the fixed exterior and hence for the integrated odds. The proof gives versions at every feasible exterior record, since the vacant small-link integral is positive and finite by continuity on its compact domain as detailed next.


### XVIII.4 · Convexity where integration is still required

**PROVED.** Fix compatible occupied records. Use coordinates \(U_e=\exp v_e\) for the free exterior links with \(|v_e|\le\epsilon\). One may also fix any of these links at any allowed value. Write \(P\) for the negative log of the remaining density in these coordinates, including their Haar Jacobians. Uniformly for the resulting product of balls, with the obvious empty-set interpretation,
\[
 \begin{split}
  |\nabla_e P|&\le C X,\qquad
  |\nabla_e\nabla_f P|\le C X e^{-c d(e,f)},\\
  \nabla^2 P&\ge c X B^{-8} I .                                     \tag{235}
 \end{split}
\]
Although ED gives a smoothness bound far from the records, it **does not** assert (235) on this domain. Here is a derivation.

All the unfixed coordinates have source distance \(\ge M R-O(1)\) from bad cells. Varying these coordinates even up to \(2\epsilon\) cannot change the hot faces, the hull conditions, the positivity of class factors, or the class factors themselves. Thus by ED 190–196 we have a \(C^3\) log weight in this neighborhood. For joint smoothness take all basis directions at all the varying links in the first assertion there. The bounds on entries of derivatives through order three are \(C X^k\) for orders \(k=1,2,3\). Indeed `FieldsOnATorus` 63–71 uses precisely exponential perturbations, with addition at repeated bonds. Passing to the chart centered at one is a smooth change separately at each bond with bounded derivatives on this small set. The log Jacobians are also uniformly smooth. These facts justify the positive finite small-link normalizations used above.

First consider the *shadow* for which all fields at bad cells are set to identity, the other angularly small fields are unchanged, and \(Y=\varnothing\). The potential \(P^0\) is given by (70) with the Jacobians added to the negative log. This is cold throughout. The action Hessian differs from its value at identity in operator norm by \(\le C\epsilon\) by VI.2's derivative argument. This controls submatrices as well. The remaining second derivatives of the potential have row and column sums \(O(1)\) by ED 41–43, `FieldsOnATorus` 72–74 and exponential summation, including the chart changes and Haar derivatives. The matrix entries in the first line of (235) follow for this shadow by the same summation and the derivative bounds on the action. Choose \(\epsilon_0\) sufficiently small in terms of (231)'s Hessian consequence. Since \(X B^{-8}\to\infty\) uniformly, (235) holds for \(P^0\) with a margin.

We give details that allow differentiation of comparisons made only at order zero. At a varying link \(e\) a finite change in \(P-P^0\) has size \(\le C X e^{-cR}\). In fact at sites within \(R\) of \(e\) compare the actual state with the shadow at each value of \(e\), using (221) and ED 175–182 at radius \(R\). The absence of nearby changes of the fixed data follows from \(M=R\). For sites farther from \(e\), compare the two values of \(e\) in each state separately, at radius half that distance rounded down. Sum the resulting exponential estimates. Class factors and Jacobians contribute nothing. Also for two varying links at distance \(l\ge 10 R\), the mixed finite difference of \(P\) alone has size \(\le C X e^{-c l}\). At each site compare the farther change twice at half its distance, as in the argument for (234). That larger distance is at least \(l/2\), and at least the distance to the first link, which gives a summable bound after splitting the exponential. These estimates hold on the enlarged coordinate domain.

For each scalar entry of a second derivative take a second finite difference divided by \(u^2\). The error is \(O(X^3 u)\) by the third derivative bound, also with repeated coordinates. For \(P-P^0\) at \(l<10R\) use \(u=e^{-c' R}\), with \(3c'\) less than the preceding decay rate. For \(P\) at \(l\ge10R\) use \(u=e^{-c' l}\). All the differences fit since \(\epsilon\) decreases at most polynomially. The former entries of the difference of Hessians are \(\le C e^{-c''R}\), the latter entries of \(P\) itself are \(\le C e^{-c'' l}\), decreasing the exponent to absorb powers of \(X\). This gives exponential entry bounds on the whole matrix and an exponentially small error in row and column sums relative to the shadow Hessian. For the gradient use directly the first derivative bound above. This proves (235).

**PROVED, comparing ratios on a common free domain.** In a configuration of fixed records and small variables let a set of data in a region \(U\) be changed. For the next argument, \(U\) can be \(H_A\) with the alternatives an occupied record and arbitrary fixed small data with that record absent, or it can be a single ordinary small bond with two allowed values. Include the whole region in \(U\) even when only part changes. In the occupied case the alternative record must be compatible with every record kept. Hold fixed other such alternatives when specified. On the remaining, common, free domain the change \(f\) of the log weight satisfies
\[
           |\nabla_i f|\le C X^C e^{-c d(i,U)}.                      \tag{236}
\]
The log of a fixed class factor may be large but has no derivative here. For distance \(\ge10R\) the mixed finite difference with the \(i\)-th coordinate satisfies the same exponential bound by the farther-change proof just given, since every changed datum is in \(U\), and the larger distance is also at least the distance to \(i\). Use a first difference with exponentially small step and (235). For distances \(<10R\) when \(U\) is a single small bond, integrate the mixed derivative in (235) on a segment. For a change of record the potentially different **large** data and marks are all in the bad cells of \(A\), far from the common free sites. Reset first the small links of \(H_A\) outside a collar of width \(M/2\) cells about \(A\) to the values of the vacant alternative. During this reset only ordinary angularly small variables far from every bad cell change. The proof of (235) for the enlarged list of variables is identical, since distance \((M/2-2)R\) still suffices throughout it. Integrate that bound and sum over the reset links to get \(C X e^{-c d(i,U)}\) with adjusted exponent. What remains differs only at distance \(\ge (M/2-2)R\) from \(i\); use the large-distance proof. The same estimates apply if the direction of change is reversed. This proves (236) with constants polynomial in \(X\) even on the boundary of a halo.


### XVIII.5 · A mixed difference after the small variables are integrated

**PROVED.** Let \(U,V\) be two of the changes just described, at distance \(\ge10R\), with all four combinations feasible and all their data fixed on \(U,V\). Other occupied records remain fixed. Identify regions with their sites, using the source for a bond. Write \(F_{ab}\), \(a,b=0,1\), for the positive integrals over the identical remaining small-link domain at the four corners. Then
\[
       |\log(F_{11}F_{00}/(F_{10}F_{01}))|
          \le C X^C \sum_{u\in U,v\in V}e^{-c B^{-8}d(u,v)} .        \tag{237}
\]
All bounds are uniform even in the fixed label values with positive class factors.

First work at fixed values of the small variables with log integrands \(l_{ab}\). The same four-term difference before integration is bounded by \(C X\sum_{u,v}e^{-c d(u,v)}\). Indeed class factors cancel, as do the log Jacobians. For each site compare the farther of the two changes twice at half its distance, using (221) and ED 175–182. Here if the two distances are \(a_1,a_2\), use \(\max(a_1,a_2)\ge(a_1+a_2)/2\). Bound each exponential of distance to a set by a sum to its points. Sum over sites using the triangle inequality and exponential summability. This proves the assertion before integration.

Interpolate the log integrands linearly in the first change, i.e. use \(l_{sb}=(1-s)l_{0b}+s l_{1b}\). Convexity and all bounds in (235) for the negative logs persist, as do (236)'s bounds for \(l_{s1}-l_{s0}\) with region \(V\). Differentiate the log integrals in \(s\) and integrate from zero to one. For fixed records this is on a compact domain with continuous weights. Besides the previous mixed-difference bound it remains to compare the expectations of \(f=l_{10}-l_{00}\) under these two interpolated laws. In this difference we can drop a constant of any size.

Here is the precise use of the unrefereed convex comparison already specified in X.3. In `TwoLawsOnACommonPart` 7–31 take both maps identity and all bonds common, pseudometric \(d\) of their sources, \(\rho=\epsilon\), \(m_*=c_1 X B^{-8}\), \(\kappa_*=c_2 B^{-8}\) with positive constants sufficiently small. Use the exponential Hessian kernel of (235) and \(c_{\rm aux}=2m_*\). The constraint in `ConvexMeasuresOnBalls` 32–40 holds because the row sum with multiplier \(e^{2\kappa_*d}-1\) is \(\le C X\kappa_*\). The off-diagonal weighted row bound divided by \(m_*\) is \(O(B^8)\). The first derivative bound is \(C X\). Smooth extensions of the two potentials to \(C^3\) functions on the full coordinate space are obtained by multiplying by smooth cutoffs equal to one near the closed domain and supported in the larger product already used. In the convex comparison we may use the hard balls by a limit. For `IntegrandOfTheColdStep` 18–23 take a nonnegative smooth second derivative on \([0,\epsilon)\), zero up to \(\epsilon-2\delta\) and equal to \((\epsilon-u)^{-4}\) from \(\epsilon-\delta\) on, using a smooth switch. Integrate twice from zero, and take \(\delta\downarrow0\). These are admissible for sufficiently small \(\delta\). The cutoff factors increase to one in the interior for monotone switches, are bounded by one and vanish outside. The boundary is Lebesgue null. Dominated convergence applies, and the comparison constants are unchanged.

The first two sums in that comparison vanish, since the whole list is common. With (236), for a bounded test supported on a set of links \(Z_0\) with oscillation \(O_0\) the difference of its expectations is at most
\[
          C X^C O_0\sum_{i\in Z_0,v\in V}
                                e^{-c B^{-8}d(i,v)} .               \tag{238}
\]
Indeed in the third sum take the common gradient bound \(C X^C e^{-c d(i,V)}\); exponential convolution costs at most a polynomial by (228). The comparison uses finite coordinate lists, with no dimension factor outside the indicated sums.

To apply (238) to \(f\), telescope \(f-f(0)\) by setting the coordinates successively to their given values in any fixed order. The increment at \(i\) has sup norm \(\le C X^C e^{-c d(i,U)}\) by (236). In this increment, setting all other values at distance \(>l\) from \(i\) back to zero costs \(C X e^{-c l}\) in sup norm. To see this, telescope the other values and use (235) for the mixed derivatives with \(i\) of each log integrand in the difference. Now telescope the increment itself by growing integer \(l\) from zero, including the initial term. Each piece reads a box of radius \(l\) and has oscillation at most \(C X^C e^{-c' d(i,U)-c'l}\), taking the geometric mean of the two bounds with adjusted constants. Extend tests off the domain by coordinatewise projection to the closed balls. Apply (238) to each piece. Summing over \(l\) costs a constant times the exponential with \(i\) in place of each site of its reading box, by the polynomial box count and decreasing the decay rate. Summing over \(i\) and using the triangle inequality gives the bound in (237). The empty list needs only the pointwise comparison. This proves (237) for the actual integral.

For later use, the multiplicative inequalities from (237) persist on integrating any of the fixed data in \(U,V\) against **separate** positive reference measures for each alternative at each region. Indeed multiply the four measures and integrate the product inequality with the same choices on each side. Restrictions on a record and positivity of its class factors are internal. A vacant halo uses small values throughout. Thus the integrations needed below have this product form. In particular the bound also applies to the odds of an event of positive probability at a small bond against its complement, with the other change distant.


### XVIII.6 · Summing all the records

**PROVED.** Integrate the small variables outside all stored halos. Give each connected index \(A\) the state space of its records and a vacancy. Its conditional law is now vacancy plus a measure of occupied odds, normalized to mass one. This is literally the density integrated with the fixed exterior records and divided by the corresponding integral with \(A\) vacant. Positive denominators hold for every feasible exterior. Bound (232) applies. In this representation changing a site from vacant to occupied also changes which small variables are integrated. In (237) the vacant alternative is implemented by fixing and then integrating *all* the small links in that halo. This handles the change in dimension.

Take \(u_0=c_3/R^2>0\) small enough that \(2u_0\le c B^{-8}\) in (237). For \(U,V\) write \(K(U,V)=\sum_{z\in U,w\in V}e^{-2u_0 d(z,w)}\). At a record update \(A\) changing a single other index \(A'\) between vacancy and a record changes its conditional probability in mismatch distance (half the mass of variation) by at most
\[
       C X^C\, \alpha_A K(H_A,H_{A'}).                              \tag{239}
\]
For a hard conflict or for distances \(<10R\), the crude bound \(2\alpha_A\) suffices. Indeed conflicting bad sets have index distance \(\le10M\) so some pair of their sites have distance \(\le C R^2\). In the absence of a conflict, if an unchanged record precludes \(A\) the distance is zero. Otherwise, apply (237) to the occupied density at \(A\) relative to vacancy and to the two choices at \(A'\). Fixed record factors cancel. Vacant halos are integrated separately as after (238). If the resulting log bound \(T'\) is at most one, the two odds densities differ in \(L^1\) by at most \(\alpha_A(e^{T'}-1)\), and normalizing costs at most twice this. For a larger bound use \(2\alpha_A\) again. This proves (239), with a common reference on occupied choices. For many differences first empty all differing indices and reverse the analogous clearing on the other side. Every intermediate configuration is feasible. This costs at most twice the sum of (239).

If the bond \(f\) is switched from pinned to Haar, the additional source at \(A\) is at most \(C X^C\alpha_A K(H_A,\{f\})\). At short distance this follows directly from (232), even if the prior on \(H_A\) changes. Otherwise, when no other record covers \(f\), use (237) with the two priors **on its small domain**. If a different occupied record covers \(f\), a fixed value there has no further effect from its prior, which cancels from an update at \(A\). To compare domains of differing priors, at each pair of exterior configurations first clear all differing indices. A common record that covers \(f\) is feasible under both priors. Change the prior between the clearing and restoration, so no conditional formula at a forbidden exterior is needed. We use only pin or Haar at each site, avoiding a nonconvex mixture in the comparison of ordinary variables.

We spell out summability. For every fixed \(D_1\), after increasing the fixed lower threshold on \(X\),
\[
   \sup_z \sum_{A:\,z\in H_A}|H_A|\alpha_A
                                e^{u_0\operatorname{diam} H_A}
                                      \le X^{-D_1}.                 \tag{240}
\]
Indeed \(|H_A|\le C R^8 |A|\), \(\operatorname{diam} H_A\le C R^2 |A|\). For size \(j\) choose a cell in \(A\) within \(M\) of the cell of \(z\), then record a tour of a spanning tree. This gives at most \(C M^4 (C M^4)^{2j}\) choices. Torus wrapping can only reduce these upper bounds using fixed offsets. The factor in (232) dominates all these costs since \(X B^{-24}\ge X^{976/1000}\). The estimate follows by summing a geometric series, and remains true with an extra \(e^{c_4 X B^{-24}|A|}\) in the sum for a sufficiently small fixed \(c_4>0\).

Couple single-index heat-bath updates under the two priors at \(f\), from any coupling of the two equilibrium measures. Use a uniformly random common update index and a maximal coupling of the two conditional laws as in X.3. All spaces are standard Borel, by ED 56–77 and finite products and sums. With
\[
         w_A=\alpha_A |H_A| e^{-u_0 d(f,H_A)}
\]
the source divided by \(w_A\) is at most \(C X^C\). The sum over \(A'\ne A\) of (239) times \(2w_{A'}/w_A\) is at most \(1/2\) for \(X\) sufficiently large. Indeed for \(z\in H_A,w\in H_{A'}\),
\[
        d(f,H_A)\le d(z,w)+\operatorname{diam} H_{A'}+d(f,H_{A'}).
\]
Apply (240) with \(D_1\) sufficiently large, and use \(\sum_w e^{-u_0d(z,w)}\le C R^8\). The remaining sum over \(z\) cancels \(|H_A|\). Hence the maximum of mismatch probabilities divided by \(w_A\) after one random update is at most \(1-1/(2N)\) times its old value plus \(C X^C/N\), with \(N\) indices. Since both marginals stay stationary, iteration gives limiting upper bounds \(C X^C w_A\) on the individual mismatch probabilities at each finite volume. No uniform estimate on mixing time in units of index updates is claimed.

Consider the expectation of a test in \([0,1]\) at bond \(e\), with \(e\) free, under the two laws. Conditional on the records, if \(e\) is covered its value is given. Clearing a mismatched record \(A\) can affect such a covered value by at most one if that record covers \(e\), and otherwise cannot affect a value fixed by an unchanged record. When \(e\) is in the small domain throughout the change, (237) with one region \(\{e\}\), or the crude bound at short distance, bounds the effect by \(C X^C K(\{e\},H_A)\). This follows also by odds of level sets and integration over levels. A null set on the small domain stays null. The analogous cost of the direct change at \(f\) is at most \(C X^C K(\{e\},\{f\})\). Clear differing records in the same order as above. Sum these bounds with the coupling probabilities and use (240) and the same triangle inequality. We have proved
\[
 \sup_{0\le g\le1}\left|
       {\mathbb E}_{S+e+f}g(U_e)-{\mathbb E}_{S+e}g(U_e)\right|
                       \le C X^C e^{-u_0 d(e,f)},                  \tag{241}
\]
where the laws are normalized with \(W_n\) and the supremum is over measurable tests. In particular the bound includes configurations where both links are in **one** exceptional component.

**PROVED, from (241) to the insertion ratio.** For either marginal, the Haar density at identity of \(U_e\) equals the ratio of the corresponding \(W\) with \(e\) omitted to that with \(e\) present. Indeed the last-step kernel gives a positive continuous density, at every fixed value. Its log is Lipschitz in \(U_e\) with constant \(a x_{t-1}\le C X\), where \(a\) is the fit coefficient. Use `LumpsOnATorus` 60–78 with the contour mean of norm at most one, comparing pointwise before any positive integration, and (67)'s step bound. Thus the marginal density is at least \(e^{-CX}\) everywhere. Instead of evaluating a continuous density by an unbounded test, use the cap of arc radius \(\delta=e^{-u_0 d(e,f)/4}\). Its mass is \(\ge c e^{-CX}\delta^3\), and the log of the mean density there differs from its log at one by at most \(C X\delta\). By (241) the two log means differ by at most \(C X^C e^{CX}e^{-u_0 d(e,f)}\delta^{-3}\). This proves (229) with \(X\) bounded above. Up to the conversion to a point density, (241) has only a polynomial prefactor in \(X\).


**PROVED, removing even this prefactor.** In fact the \(e^{CX}\) loss can be avoided. In the all-vacant law all free links are integrated in the small balls. The density in log coordinates is log concave there by (235), extended by zero outside, and is invariant under simultaneous conjugation since it is just the restriction of the ED density to this cold region with no records. Its one-bond marginal is radial and log concave. For completeness, the integration property of log concavity used here follows by one-dimensional integration successively. For sections at \(v,w\) with positive finite integrals normalize the two densities \(p,q\) on their interval supports and take the increasing transport \(y=T(x)\) by equal cumulative masses. In their interiors \(q(T(x))T'(x)=p(x)\), by positivity and continuity there. At \((1-s)v+s w\) use log concavity at \((1-s)x+sT(x)\), with Jacobian \(1-s+sT'\ge(T')^s\). Integration bounds the new section integral below by the geometric interpolation of the two original integrals. Zero sections require no proof. Log concavity gives continuity on the interiors of the next one-dimensional supports, so induction applies. Boundary values of the balls can be discarded. Radiality uses the conjugation rotations of imaginary quaternions. Thus the marginal is nonincreasing outward and the probability of an arc cap of radius \(0<\delta\le\epsilon\) is at least \((\delta/\epsilon)^3\).

For a random list of records in either law of (241), the expected value of
\[
              C X^C\sum_{A\ {\rm occupied}} K(\{e\},H_A)
\]
is smaller than any fixed inverse power of \(X\) by (232), (240) and exponential summation. Choose the prefactor large enough for (237) and so that a record within \(10R\) makes the sum greater than one. With probability at least \(1/2\) the sum is at most one. Clear these records one at a time. By (237), including the integration of a fixed small link over the cap versus its whole small domain, the log of its cap probability changes by at most that sum. Consequently the unconditional cap probability is at least \((2\mathrm e)^{-1}(\delta/\epsilon)^3\). In the preceding argument take \(\delta=\epsilon e^{-u_0 d(e,f)/4}\). This proves the quantitative form
\[
       |\Delta_e\Delta_f\log W_n(S)|
                          \le C X^C e^{-c d(e,f)/R^2}.             \tag{242}
\]
No bound on \(X_1\) is needed here if \(n\) exceeds the fixed floors and is sufficiently large compared to \(R^2\).

### XVIII.7 · The lift of the integrated set

**PROVED.** Give each bond in \(S\) an independent uniform rank as in `library/cmteu-sparse-haar.md` 147–154. Sum the log insertions in increasing order and take expectations. For a fixed root \(e\), remove earlier bonds farther than \(n/32\) in computing its log insertion. By (242) telescoping in these removed bonds, the error per root is \(\le C X^C e^{-c n/R^2}\), absorbing an exponential tail sum polynomial in \(R\). The same estimate holds on the large torus using this radius. Every path in (228) lifts to the correct endpoint so the obligatory pins upstairs still work. Couple the ranks just in the rooted boxes. Each pair of corresponding roots now has the same earlier set expressed in relative coordinates. Including or omitting the root we need a comparison of \(W\) for free bonds in this box and **one** lift of them. The following argument also avoids the cost of analytic continuation in the number of free bonds.

In either integral retain only terms for which \(Y\) is contained in the site box of radius \(\lfloor n/8\rfloor\) about the root. Every \(R\)-component of \(Y\) meets a hot lump, and these lumps lie within distance \(O(1)\) of a free bond, because everything else is pinned. Its entire chain belongs to one of our bad components. Thus failure forces some \(H_A\) of diameter \(\ge c n\). By (232), (240) with its extra exponential, and \(\operatorname{diam} H_A\le C R^2 |A|\), the lost probability is \(\le C n^4 e^{-c n/R^2}\). This bound uses the normalizations of the actual partial integrals. It works with the empty set too.

On the retained terms identify the support, labels and free links by their unique short offsets. The hull tests agree exactly since \(L\mid n\) and no hot lump or required thickening reaches the boundary of the central half-period tile. The supports in the two tori lie in corresponding boxes and have identical internal data. Their class factors agree exactly by ED 161–167 at radius \(\lfloor n/4\rfloor\); the reference measures match. Use (221) and ED 175–189 for sites of the side-\(n\) tile centered about the root, at radius \(\lfloor n/16\rfloor\). Even across a tile face the corresponding boxes agree, being free of support and nonidentity links there whenever they cross. On the rest of the large torus compare to the empty identity state at the same radius, since the only lift used is central. Its log terms vanish. Thus the difference of the two log integrands in units of the respective flat factors is at most \(C X n^4 e^{-c n}\) on the live terms. This gives the same log bound after integration of the matched positive terms.

It follows for \(C n^4 e^{-c n/R^2}\) sufficiently small that the log insertion expectations for corresponding roots differ by at most \(C n^4 X^C e^{-c n/R^2}\). There are sixteen lifts and at most \(4n^4\) small roots. Polynomial factors in \(n\) can be absorbed into \(X^C\) after reducing the exponent. If the smallness condition fails, \(e^{c n/R^2}\le C n^4\), hence \(n/R^2\le C(1+\log R)\) by elementary exponential growth. The last-step bound \(|\log W_n(S)|\le C X |S|\) then gives the following result as well by increasing the fixed powers of \(X\):
\[
       |16\log W_n(S)-\log W_{2n}(\pi^{-1}S)|
                            \le C X^C e^{-c n/R^2}.                \tag{243}
\]
This proves (230). In particular, allowing \(X\) to grow, \(n/(R^2\log X)\to\infty\) suffices for the right side to tend to zero. This is an assertion about the integrated pin model at positive blocking depth. It does not use the hypothetical seed.

**ARGUED** The argument removed the dependence on the number of earlier Haar integrations by combining two kinds of control. A rare large region pays for its size on erasure, irrespective of the exterior. A long chain across the ordinary variables is charged through a uniformly positive **pinned** Hessian. The last step is sensitive to what came from the pins. A character of a nontrivial winding made of pinned links can make a multiplier invisible, as in the control of `library/cmteu-sparse-haar.md` 207–213. Even a vanishing upper density of pins as \(X\to\infty\) has to be tested for precisely this loss.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** The integer powers, path counts and window margins in XVIII. The pressure comparison and the admissible-parameter argument remain hand proofs. Files `scratch/PinnedArithmetic.lean` and `scratch/PinnedArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 73% free and load averages 1.42 1.70 1.75. Command `~/.elan/bin/lean -j1 -M 4000 PinnedArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.pinsGeometry' does not depend on any axioms
'R2456.pinsScales' does not depend on any axioms
'R2456.pinsWindows' does not depend on any axioms
```


## Experiment XIX · where the missing pressure goes

**PROVED.** In the ordinary, **fully integrated** stopped law of VI.1 define \(m_{n,s}\) as the density of all the straight grid transports, one product of \(s\) links for each bond on the side-\(n/s\) torus, relative to independent probability Haar. Use the continuous version. Denote by \(G_s\) the bonds making up those grid lines. Then
\[
        m_{n,s}(1)=\frac{W_n(G_s^c)}{J_{t,n}}.                       \tag{244}
\]
Indeed the last-step kernel with \(t\ge1\) gives continuity and positivity by the bounds in XVIII.6. The density on the individual grid links before taking products is invariant under the gauge changes at the internal vertices of each line segment, after integration of the other bonds. Internal vertices are disjoint among the segments. Thus this density depends only on the products, since gauges fixing the endpoints can send all but the last bond to identity on each segment. Independent Haar sends the products to independent Haar. Evaluate at all identities. This proves (244) without introducing a singular conditioning hypothesis.

Consequently for \(s\ge2,\ s\mid n,\ 24s\le X^{1/1000}\) and the other conditions of (243) and (68),
\[
 \boxed{\displaystyle
    \Phi_2(nL^t)=\log m_{2n,s}(1)-16\log m_{n,s}(1)
                                   +O(X^C e^{-c n/R^2}).}          \tag{245}
\]
The sign follows by substituting \(\log J=\log W-\log m(1)\). This compares the unpinned theory with an identity density on only \(4(n/s)^4\) products. At any fixed such spacing and fixed \(h\) as in XVIII.1, the condition in (227) can equivalently be used with the right side of (245) without its error, taking the cutoff liminf before the large-\(r\) liminf and restricting to \(s\mid r\). For sufficiency keep a fixed large \(r\) with margin. For necessity the uniform large-side upper bound on a passing set in XIV.3 works also for multiples of \(s\).

**PROVED, a countertest in the actual family conditional on VI.** Take \(t=k-h\ge1,\ h\to\infty\), \(s=\lfloor X^{1/2000}\rfloor\), and \(n\sim X^{1/40}\) rounded up to a multiple of \(s L\). Then \(24s\le X^{1/1000}\) eventually. We have \(n/(R^2\log X)\to\infty\) and (69) with both sides. By (83), (243) and (245),
\[
 \begin{split}
    &16\log W_n(G_s^c)-\log W_{2n}(G_s^c)\longrightarrow0 ,\\
    &\log m_{2n,s}(1)-16\log m_{n,s}(1)
       =15\left(\tfrac32\log X+\log\log X
                         +\log C_*-3\kappa_\Delta\right)+o(1).
                                                                    \tag{246}
 \end{split}
\]
Thus even pinning a **vanishing fraction** of links while integrating all others independently against Haar can remove an unbounded defect. This example has shrinking physical sides. It refutes the inference from the proportion of links integrated or the number of repeated integrations alone, and does not rule out an entrance at large physical size.

**PROVED, another scale for the same products.** There is a simple uniform estimate for the other end of this experiment. At \(t\ge1\) with \(X\) large, for \(s\ge2\) define
\[
             \eta_s=C(1+X)^{3/2} e^{-c s/(1+X)} .
\]
Whenever \(\eta_s\le1/2\),
\[
               \sup_g|\log m_{n,s}(g)|\le 8(n/s)^4\eta_s .          \tag{247}
\]
This holds for arbitrary integral grid spacing dividing \(n\), with no hypothesis (228).

Condition on the preceding field and the **one common** draw of bases. By `LumpsOnATorus` 55–78 the links are independent translates of laws
\[
          k_\lambda(g)\propto e^{\lambda\operatorname{Re}g},
                          \qquad 0\le\lambda\le C X .
\]
The zero mean case has \(\lambda=0\). For \(\delta=(1+\lambda)^{-1/2}\), the normalizer after removing \(e^\lambda\) is comparable to \(\delta^3\) by integrating \(\sin^2\theta\,e^{-\lambda(1-\cos\theta)}\) on \([0,\pi]\), using \(1-\cos\theta\asymp\theta^2\) there and a lower cap. Thus \(\|k_\lambda\|_2\le C\delta^{-3/2}\) and \(k_\lambda\ge c\delta^{-3}\) on the arc ball of radius \(\delta\). Convolution by it is positive semidefinite by expanding the exponential of the real scalar product on the three-sphere into nonnegative multiples of Gram kernels of tensor powers.

On mean-zero functions its operator norm is at most \(1-c\delta^2\). Indeed take \(j=\lceil\pi/\delta\rceil\) and \(g=\exp v,\ |v|\le\pi\). The Haar pushforward under \(g\mapsto\exp(v/j)\) has density \(\le C j^3\) in that ball, by polar coordinates and \(|\sin(jz)|\le j\sin z\) for \(0\le jz\le\pi\). The possible axis choice at the antipode is null. Use
\(\|\tau_g f-f\|_2\le j\|\tau_{\exp(v/j)} f-f\|_2\)
for translation \(\tau\), square and integrate. The left squared integrates to \(2\|f\|_2^2\). The right is bounded by \(C j^2\) times the squared difference averaged against \(k_\lambda\), proving the norm bound by positivity. Translates have the same singular norm on mean-zero functions. For a product of \(s\) such variables use the first and last \(L^2\) estimates, Schwarz and \(s-2\) mean-zero contractions. Its density differs from one in sup norm by at most \(\eta_s\). The disjoint products are conditionally independent. Multiply their pointwise bounds, then average over the common conditioning and take logs, proving (247).

**ARGUED** For example \(s\) of order \((1+X)\log(n(1+X))\) with a large constant, when allowed by divisibility and size, makes the right side of (247) small. In this regime a bound like (230) would be decisive. At that spacing the positive Hessian and erasure estimates proved here are unavailable. Using (247) in (245) without checking the two hypotheses would amount to assuming the central missing inequality. On the other hand (246) explicitly locates information surviving at short spacings. The question is how it is lost, if it is lost, as physical size grows.


## Experiment XX · classical information that pays for spectral entropy

**ARGUED** In XIV the contribution of many light states to the entrance is a von Neumann entropy. An ordinary transfer measurement has a classical relative entropy. The latter could miss directions in a basis optimized for the former. There is a way to charge the **whole** spectral entropy to a classical measurement at a shorter separation. The second temperature in the argument is used to control approximation errors only. The exact inequality has no dimension factor. It uses the same idea as an overcomplete frame or a threshold profile in the reading, but the positive expansion of a trace is essential.

### XX.1 · The inequality on a circle

**PROVED.** Let \(A\) be a symmetric nonnegative integral kernel on a probability space \((\Omega,\rho)\), positive semidefinite as an operator, with \(\operatorname{Tr} A^4=1\). For simplicity assume a bounded kernel, which suffices at each Wilson cutoff. Let
\[
     d\mu(x,y)= A(x,y) A^3(x,y)\,d\rho(x)d\rho(y)
\]
with ordinary operator powers. Assume the two marginals are \(\rho\). Let \(p_i\) be the eigenvalues of \(A^4\) in decreasing order, \(m=1-p_0,\ S=-\sum p_i\log p_i\), and \(I=D_{\rm KL}(\mu\Vert\rho^{\otimes2})\), with natural logs and the zero convention. Then
\[
 \begin{split}
          -\log p_0&\le I,\\
          S&\le 4m\log(1/m)+81m+64I .                             \tag{248}
 \end{split}
\]
In particular no control of individual eigenvectors and no bound on the size of the space occur on the right.

**Proof.** By Schwarz the affinity of \(\mu\) with the product is at most
\((\langle1,A1\rangle\langle1,A^3 1\rangle)^{1/2}\le\sqrt{p_0}\).
Jensen on the square root of the reciprocal likelihood under \(\mu\) bounds relative entropy below by minus twice log affinity. This proves the first line.

For \(L_0\ge0\) put \(w(L_0)=\sum_{0<p_i\le e^{-L_0}}p_i\). The important bound is
\[
       w(L_0)\le 4 e^{-L_0/4}
                  +16\mu\{\log A>L_0/4\}.                         \tag{249}
\]
In fact write \(A=B+C\) entrywise with \(B=\min(A,e^{L_0/4})\). Since \(\int A\le1\), \(\|B\|_{\rm HS}\le e^{L_0/8}\). And
\[
              \operatorname{Tr} C^4\le
                         \mu\{A>e^{L_0/4}\}.
\]
To see this expand the four-cycle integral, requiring just one factor to have exceeded the threshold and increasing every factor to \(A\). Here **entrywise** positivity, including of the powers as kernels, is used. For the spectral projection \(E\) of \(A^4\) onto the indicated tail, \(w=\operatorname{Tr} E A^3(B+C)\). The \(B\) term has absolute value at most \(e^{-L_0/4}\sqrt{w}\,e^{L_0/8}\) by Schwarz, since \(\sum_{i\in E}p_i^{3/2}\le e^{-L_0/2}w\). The \(C\) term has absolute value at most \(w^{3/4}(\operatorname{Tr} C^4)^{1/4}\), by Hölder in the eigenbasis of \(A\) and \(|\langle z,Cz\rangle|^4\le\langle z,C^4z\rangle\) for unit vectors. One of these two bounds must reach \(w/2\). This proves (249). The truncation \(C\) need not be positive semidefinite.

Integrate (249) above \(L_*=4\log(1/m)\) when \(m>0\). Below that point use \(m L_*\) for all but the largest eigenvalue, whose full entropy contribution is at most \(m\). The tail integral costs
\[
           16 e^{-L_*/4}+64\,{\mathbb E}_{\mu}(\log A-L_*/4)_+
              \le 16m+64(I+m).
\]
For the inequality, Jensen against the likelihood gives
\({\mathbb E}_{\mu}F\le I+\log{\mathbb E}_{\rho^2}e^F\).
For \(F=(\log A-L_*/4)_+\) the last log is at most \(\log(1+m\int A)\le m\). This proves (248), including the trivial case \(m=0\). The entropy identity used is \(\int_0^\infty w(L)\,dL=S\), by positive integration.

### XX.2 · Allowing errors in the observations

**PROVED.** Suppose a probability \(\mu'\) with marginals \(\rho\) has mass-of-variation difference at most \(\varepsilon\) from \(\mu\), and is obtained by independent kernels on the two parts of a law with mutual information \(I'\). Let \(H=\operatorname{Tr} A^2<\infty\). Then
\[
 \begin{split}
      m&\le I'+2\sqrt\varepsilon,\\
      S&\le (1+b)m+80 e^{-b/4}+64 I'
                    +16 M\varepsilon+2 H e^{-M/2},
                                  \qquad 0\le b\le M.              \tag{250}
 \end{split}
\]
For the first line, \(D_{\rm KL}(\mu'\Vert\rho^2)\le I'\) by conditional Jensen on the input likelihood under its product law. If \(I'=\infty\) there is nothing to prove. The affinities change by at most \(\sqrt\varepsilon\) by the inequality for square roots in X.1. Hence \(\sqrt{p_0}\ge e^{-I'/2}-\sqrt\varepsilon\), giving the first line. For the second, split the entropy integral at \(b,M\). Use the same bottom bound as before. In (249) on the middle interval replace each event probability by its probability under \(\mu'\) plus \(\varepsilon\) and use exactly the preceding entropy estimate under \(\mu'\), with \(e^{-b/4}\) replacing \(m\) there. At the top use \(w(L)\le H e^{-L/2}\). This proves (250). This transfer of a **truncated** information estimate is needed because small total variation by itself gives no dimension-free continuity of entropy.


### XX.3 · Use one grid of symbols

**PROVED, conditional as in XVII.** On a cube with \(4\mid D\), use the fine slice Hilbert space before gauge reduction (zero eigenvalues are harmless), the transfer \(T\), and the normalized slice marginal \(\rho\). On \(L^2(\rho)\) take the unitary conjugate of \(T^{D/4}/Z(D^4)^{1/4}\), using the same coupling throughout. That is, divide the kernel in the original Haar space by the two square roots of the marginal densities. The kernel is bounded for each finite cutoff by positivity and compactness. This is the \(A\) of XX.1. The product \(A A^3\) **pointwise** is the joint density relative to \(\rho^2\) at separation \(D/4\), by integration of the two open time intervals on the periodic cube. The \(p_i\) are the thermal probabilities at time \(D\) and \(H=N_{D/2}/\sqrt{N_D}\).

Take \(r\in4\mathbb N\), \(k\) late, the same \(h\) and \(\mathcal P\) as in XVII, and two symbol bands now centered at 0 and \(n/4\). Use width as in (224), with a sufficiently large fixed constant. Denote their classical mutual information by \(I_{k,h}^{\mathcal P}(r;1/4)\). At finite cutoff we obtain
\[
 \begin{split}
  m_k(r)&\le I_{k,h}^{\mathcal P}(r;1/4)+O_h(r^{-5}),\\
  S_k(r)&\le (1+b)m_k(r)+80e^{-b/4}
                 +64 I_{k,h}^{\mathcal P}(r;1/4)+O_h(r^{-5})
                       \qquad(0\le b\le C' r^3).                  \tag{251}
 \end{split}
\]
In fact use (224) with exponent larger than ten and centers \(n/4\) apart. Only fixed fractional separation was needed in the coupling, switching and channel argument, and here the widths are logarithmic. Use \(4\mid n\) so the centers on all the finer levels are exact. The two kernels give \(\mu'\) in (250), with exact marginals and error \(O_h(r^{-b'})\) for any fixed \(b'>10\) by choice of width. The half-time bound before (220) gives \(\log H\le C r^3\). Thus \(M=C' r^3\) for \(C'\) sufficiently large proves (251).

**PROVED, the scope of this test.** For example vanishing classical mutual information on these fixed-resolution measurements along a sequence tending to infinity forces *vanishing entropy of the full thermal spectrum* there. In (251) first fix \(b\) and then let it tend to infinity. There is also an equivalence with S1b using the dense set \(\mathcal R_4=\{4m L^{-d}:m\ge1,\ d\ge0\}\). For each \(r\in\mathcal R_4\), take the supremum of the quarter-separation mutual informations under \(\mathbb P_r\) of XIV.3 over finite partitions of the two lists of all levels \(H\ge H_0\) of fractional radius \(1/32\), then let \(H_0\to\infty\). Call the resulting decreasing limit \(I_{\rm germ}(r;1/4)\); it can be infinite. Then
\[
                    S(r)\le 4m(r)\log(1/m(r))+81m(r)
                                      +64 I_{\rm germ}(r;1/4).      \tag{252}
\]
To see this at fixed \(r\), approximate the two fine slices by channels as in XVI–XVII, stopping at \(H\to\infty\) in place of the fixed \(h\), \(n=rL^H\). Indeed the proof works with strips of radius \(n/32\), using smaller constants for the inner strip and diameter bound if needed. The bounds in (216)–(219) tend to zero uniformly for \(H\to\infty\) at fixed \(r\), since \(X\asymp H\), the path sum is eventually below \(1/2\), and \(\zeta,\gamma'\) can be fixed. Alternatively use the joint estimate of XIII with a quarter separation. At each fixed \(H\), choose its finite alphabet, take the cutoff limit first and use continuity of finite-alphabet entropy. The symbol lists are measurable in the indicated germ lists for all \(H\ge H_0\). Use (250), with \(M\) arbitrarily large **after** sending \(H\to\infty\) at this fixed \(r\), and \(b=4\log(1/m(r))\) when \(m(r)>0\). This gives (252), taking \(H_0\to\infty\). In the zero case let \(b\to\infty\). This proof needs an upper bound on \(I'\), with no assumption of mutual information continuity under variation on a growing alphabet.

In the other direction, entropy of the classical observations is also controllable by the quantum transfer. The next argument supplies the needed uniformity over all finite partitions.


**PROVED, product domination.** For a joint law \(\nu\) use
\[
           Q(\nu)=\inf\{q:\ \nu\le q\,\alpha\otimes\beta,\
                                   \alpha,\beta\text{ probabilities}\}.
\]
The two probabilities are free and need not be the marginals. The infimum can be infinite. Then \(I(\nu)\le\log Q(\nu)\) by expanding relative entropy against the product into the mutual information and two marginal relative entropies. More strongly for \(0<z\le1/2\),
\[
  \int \left(\frac{d\nu}{d(\nu_1\otimes\nu_2)}\right)^z d\nu
                                                \le Q(\nu)^z.     \tag{253}
\]
Indeed \(\nu\le q\,\alpha\otimes\beta\) gives a likelihood bound \(q a(x)b(y)\) for \(a,b\) the densities of the absolutely continuous parts against the marginals, after dropping the two marginal null sets carrying their singular parts. Apply Schwarz under \(\nu\) and Jensen to the two powers \(2z\le1\). Now take the infimum. Domination is preserved under a pair of independent kernels.

Take two disjoint fine windows on the periodic cube with separating gaps of lengths \(\ell,j\) in lattice steps. For any local observations made with independent randomness in the two windows,
\[
                        Q(\nu)\le N_\ell N_j/N_D .                 \tag{254}
\]
To prove this use the positive kernel \(P=T/\lambda\) in vacuum units. Keep the path measures of both window interiors, including boundary slices, with the correct transfer factors on the steps inside each window. For the intervening gaps use
\[
            P^\ell(x,y)\le \sqrt{P^\ell(x,x)P^\ell(y,y)}
\]
by positivity as an operator, and the same inequality for \(j\). One may work directly with continuous finite-cutoff kernels at positive integer powers, testing on approximate deltas, or using their diagonal square roots as vectors. Each window now has one factor at each end. Its unnormalized mass is at most \(\sqrt{N_\ell N_j}\) by Schwarz and the norm bound on the interior transfer power, also for a zero-length window. Divide the product by the original normalization \(N_D\). The argument permits access to links between time planes, since these were integrated out only in computing the two separate upper masses. This proves (254).

For the separated lists in (252), the fine windows of XIV.3 may have radii \(D/16\) for \(H_0\) large, so both gaps can be taken at least \(D/10\) for large \(D\). Use the same forward locality and independent draws as in XIV.3. On a passing set these traces approach one exponentially in \(r\) in the limsup of the cutoff. The bound on mutual information passes to arbitrary finite partitions of finite-level lists by their convergence in variation. It passes to finite partitions of countable lists by approximation of each event in the marginal probabilities by cylinder events and continuity on the finite output alphabets. The supremum and the limit in (252) therefore obey the same bound. This proves the equivalence
\[
   \text{S1b}\quad\Longleftrightarrow\quad
        \text{some extraction has }I_{\rm germ}(r;1/4)\to0
                       \quad(r\in\mathcal R_4,\ r\to\infty).       \tag{255}
\]
Indeed for the converse (250) gives \(m(r)\le I_{\rm germ}(r;1/4)\) by the same limiting argument, then use (199) and continuity on real radii. Equivalently use (252) and (197) directly. A bound by a sufficiently small absolute constant on this dense set eventually would suffice too. The assertion (251) on a **single fixed mesh** is a separate pointwise estimate. Concluding an interval bound at unsampled real radii from small classical entropy only on integer radii would need an argument.


### XX.4 · The three losses from extending a box

**PROVED for the fine lattice, no SA assumption.** For \(0\le j\le4\) define \(F_j\) of \(4-j\) integer periods to be \(\log Z\) with \(j\) other widths sent to infinity and divided by the product of those \(j\) widths. Here \(F_0=\log Z,\ F_4=p_k\) on our family. The definitions exist independently of relative rates by separate per-site monotonicity and the finite lower bound per site. They work at any common positive Wilson coupling. For a fixed \(D\) write
\[
   g_j(x)=D^j\big(F_j(x,D^{3-j})-x F_{j+1}(D^{3-j})\big)
                    \qquad (0\le j\le3).
\]
Then \(g_0(x)=\log N_x(D^3)\), the \(g_j(x)\) are nonnegative and nonincreasing in \(x\), and
\[
 \begin{split}
          R_k(D)&=\sum_{j=0}^3 g_j(D),\\
          g_j(x)&\ge g_{j+1}(x)-(x/D)g_{j+1}(D)
                   \ge (1-x/D)g_{j+1}(x),\qquad
                                3\le x<D,\quad j<3 .               \tag{256}
 \end{split}
\]
The first relation telescopes. The functions are limits of the finite time-direction log vacuum-normalized traces divided by the infinite-volume factors and multiplied by \(D^j\). Indeed the vacuum exponent per unit product of growing periods is the infimum over one more time width and these infima commute. Thus monotonicity survives. For the first inequality of the second line the difference is precisely \(D^j(F_j(x,D,\ldots)-D F_{j+1}(x,\ldots))\ge0\), by sending a \(D\)-width to infinity. This also proves the statements when some of the vacuum remainders vanish.

Consequently for \(x=(1-\theta)D\) integral, \(3\le x<D\),
\[
                    R_k(D)\le 4\theta^{-3}\log N_x(D^3).          \tag{257}
\]
The gain over just using the spatial growth factor in (220) is that we also know **where to charge the earlier trace** at the next use of (257). In fact per-site monotonicity at half time and the nonnegative vacuum contribution give
\[
                \log N_{D/2}(D^3)\le 8 R_k(D/2)                  \tag{258}
\]
for even \(D\). The following are useful changes to the quantifiers of (215).

### XX.5 · Trading numbers of measurements for rates of decay

**PROVED given the same SA hypotheses.** Fix a positive integer \(r_0\) divisible by four and use \(r_i=2^i r_0\) for \(i\to\infty\). Take **one common infinite cutoff sequence** along which the curves of XIV exist, writing \(\limsup_k\) along this sequence. Use \(D=r_i L^k\). The following three tests are each equivalent to S1b on the family, with existence of the common sequence understood. In all three tests use the actual finite symbol arrays, and the distance to the product of their marginals in mass of variation. Any fixed \(r_0\) as above suffices.
 
1. Use the fixed \(h\) of XVII and the opposite strips (224). Require \(\limsup_k\delta_{k,h}^{\mathcal P}(r_i)=o(r_i^{-6})\).
2. Use the same \(h\), quarter separation and fixed fractional radius \(1/32\). Require \(\limsup_k\delta_{k,h}^{\mathcal P}(r_i;1/4)=o(r_i^{-3})\), and \(\limsup_k Q\) of these two lists bounded as \(i\to\infty\).
3. Use \(h=h_0+\lceil\log_L r_i\rceil\) for fixed sufficiently large \(h_0\), with the partition chosen at this \(h\) in XVII.2. Use the quarter separation and fractional radius of test 2. Require **only**
\[
                         \limsup_k Q\longrightarrow 1 .             \tag{259}
\]
Equivalently in test 3 one may require bounded \(\limsup_k Q\) and vanishing \(\limsup_k\delta\). In tests 2 and 3 one can replace bounded \(Q\) by a bounded \(3/2\) moment \(\int (d\nu/d(\nu_1\otimes\nu_2))^{1/2}\,d\nu\) with the vanishing variation condition indicated in each. No uniform bound over *conditional values* of a whole band is requested in this moment version.

**Proof of necessity.** Use the passing set as in XIV.3. The forward readout enlarges each window by at most \(C L^{k-h}\), so (254) gives \(1+O(e^{-c r_i})\) as a cutoff-limsup bound on \(Q\), independently of alphabet size. Domination \(\nu\le q\alpha\otimes\beta\) implies variation from this product at most \(2(1-1/q)\), by subtracting \(\nu/q\) from both probabilities. Passing to the product of the true marginals costs at most three times that bound in all. Use (253) for the moment assertion. This proves necessity and the implication from (259) to the other hypotheses of test 3.

**Proof of sufficiency, trace estimates.** Write \(r=r_i,\ U=1+R_k(D/2)\). At a fixed physical \(r\) all the quantities that involve integer times below can be used at arbitrarily late \(k\). At the end take \(k\) to infinity first. In particular for a proposed \(0<\theta_0\le1/4\) choose \(\theta\in[\theta_0/2,\theta_0]\) with \((1-\theta)D\) integral, using the bound on \(U\) for that \(r\). All constants in the argument may be chosen independently of large \(r\). By (214), or by the affinity argument at (248) for quarter separation and the estimate \({\sf A}^2\ge1-\|\mu-\rho^2\|_1\), the off-vacuum mass \(m\) is at most the variation in the relevant test plus the channel error. Thus the hypotheses in tests 1 and 2 give the indicated little-oh bounds on \(\limsup_k m\), and in test 3 they give \(\limsup_k m\to0\).

For test 1 use \(\theta_0=c/\max(U,\log r)\) with \(c>0\) small. By Hölder and (258),
\[
     N_{(1-\theta)D}-1
       \le (N_D-1)^{1-2\theta}\exp(16\theta U)
       \le C(m+r^{-10}).                                           \tag{260}
\]
Indeed \(m<1/2\) eventually, and on replacing \(m\) by \(m+r^{-10}\) the power loss is bounded by \(r^{20\theta}\). This proves the estimate along the required tail.

For tests 2 and 3 use the fine \(\mu\) of XX.3. There is a law \(\mu'\) from the two observed lists via independent channels with
\[
               \|\mu-\mu'\|_1\le C e^{-c_5 n},
                          \qquad n=rL^h .
\]
In fact this is the fixed-fraction version of (214), (223) as in (251). Take smaller inner widths to allow the prescribed fraction \(1/32\). The constants are uniform for all sufficiently large \(h\) here. In (216) the polynomial \(X\) is absorbed since \(n\ge L^h\); in (217), (222) choose the bin diameter for each \(h\) so the same exponential rate holds, and the path estimate (219) improves for increasing \(h\). The width factor in the one-step telescoping can stay fixed. These arguments do not require the number of links observed to be bounded.

By (253) or by the moment hypothesis the likelihood of \(\mu'\) against \(\rho^2\) has \(3/2\) moment bounded by a constant. Conditional Jensen under the input product law again gives this for the outputs. Consequently \(\mu'\{A>e^{L/4}\}\le C e^{-L/12}\) by Hölder and \(\int A\le1\). By (249),
\[
               w(L)\le C e^{-L/12}+C e^{-c_5 n}.
\]
Also \(w(L)\le \exp(8U-L/2)\) by (258). Use
\[
 \theta_0=
 \begin{cases}
    c_6\min(1/\log r,n/U)&\text{in test 2},\\
    c_6\min(1,n/U)&\text{in test 3}
 \end{cases}
\]
with \(c_6\le1/48\) sufficiently small. To bound \(N_{(1-\theta)D}-1\) it suffices for \(m<1/2\) to bound
\[
  2\sum_{j>0}p_j^{1-\theta}
    =2m+2\theta\int_0^\infty e^{\theta L}
                         \sum_{j>0:\,0<p_j\le e^{-L}}p_j\,dL .      \tag{261}
\]
Up to \(L_1\) use \(m\), then the bound of (249) just obtained up to \(M=C_7 U+C_7 n\), then the half-time bound. Choose \(C_7\) a sufficiently large constant and \(c_6\) sufficiently small afterwards. Then \(\theta M\le c_5 n/2\) while \(8U-(1/2-\theta)M\le-c n\). The two exponential errors contribute \(O(e^{-c n})\). Use \(L_1=C_8\log r\) in test 2, so \(m e^{\theta L_1}\le C m\) and the \(L>L_1\) contribution of \(C e^{-L/12}\) is \(O(r^{-10})\) for large enough \(C_8\). In test 3 first take \(L_1\) large fixed, then take \(r\to\infty\) and then \(L_1\to\infty\). Thus the cutoff limsup of the earlier excited trace is \(o(r^{-3})\) in test 2, \(o(1)\) in test 3.


**Proof, end of the iteration.** Put \(u_i=u(r_i)\) in (197). By (257), (260) and (261) we have, with some \(\eta_i\to0\),
\[
 \begin{array}{ll}
   u_i\le\eta_i r_i^{-6}[(1+u_{i-1})^3+\log^3 r_i] &\text{in test 1},\\
   u_i\le\eta_i r_i^{-3}[(1+u_{i-1})^3/r_i^3+\log^3 r_i]
                                                    &\text{in test 2},\\
   u_i\le\eta_i [1+(1+u_{i-1})^3/r_i^6]             &\text{in test 3}.
 \end{array}                                                        \tag{262}
\]
In the last line use \(n\ge r_i^2\). By (197), \(u_{i-1}\le C r_i^3\). Consequently the cubic term \(\eta_i r_i^{-6}(1+u_{i-1})^3\) is at most \(C'\eta_i(1+u_{i-1})\). All three recurrences give \(u_i\le u_{i-1}/2+o(1)\) eventually, hence \(u_i\to0\). For a fixed large \(i\) the limit of the defect on this sequence is \(\le16u_i<1/100\). This proves S1b, with no size varying inside the final cutoff test.

**ARGUED** Test 1 improves the rate in (215) at the expense of controlling an entire sequence of dyadic sizes on common cutoffs. Test 2 uses an extra moment and one fixed alphabet. Test 3 asks for no rate but pays with \(O(r^8)\) symbols per pair of bands and a changing alphabet. The product bound (254) makes this a necessary as well as sufficient condition. These are alternative precise estimates on the unmodified laws. Their proofs do not yet supply decay for any of the three.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Arithmetic of XIX–XX, including elementary powers and fixed exponents. The spectral and probability inequalities are hand arguments. Files `scratch/InformationArithmetic.lean` and `scratch/InformationArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 73% free and load averages 1.43 1.62 1.68. Command `~/.elan/bin/lean -j1 -M 4000 InformationArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.pathsExponents' does not depend on any axioms
'R2456.entropyProfile' does not depend on any axioms
'R2456.informationPowers' does not depend on any axioms
'R2456.informationWindows' does not depend on any axioms
```


## Experiment XXI · a wall inequality in the actual Wilson measure

**CITED.** This returns to an earlier pressure test with a different choice of positive object. Write W for `library/cmtei-widestiffness-astra62.md` (14–45, 155–183, 223–240, 294–310), J for `library/cmtej-signed-stiffness.md` (66–83, 85–126, 154–165), K for `library/cmtek-wall-tail.md` (7–48, 81–144, 157–170). All are unrefereed. W gets a one-sided stiffness estimate with a soft current left over. J identifies the missing wall chart and why even a perfect chart probability does not justify comparison of the full Hessians. K has since obtained that chart at height **two**, with a better constant there than I will get. I use K's spatial reflections and its Haar projection. The bilinear map K (2) is replaced by a multilinear map, a matching polynomial and a completion at high degrees.

**PROVED (hand proof below).** Take the actual \(SU(2)\) Wilson slab with flat identity spatial walls at times \(0,h\), \(1\le h<\infty\), zero twist, spatial three-torus of side \(n\ge3\), \(V=n^3\). Write \(w_x\) for the product of the \(h\) time links at \(x\), using the inverse product if following K. Let \(\Delta=\nabla^*\nabla\) be the positive spatial graph Laplacian and \(G\) its inverse off constants, zero on constants. For some \(C_h<\infty,\ c_h>0,\ \beta_h<\infty\) the following hold, **with no upper bound on \(n\)**. For a unit real quaternion test direction \(a\), \(F_x=a\cdot w_x\), \(\beta\ge\beta_h\), real \(f\) of sum zero,
\[
 \log {\mathbb E}\exp\!\left(\sum_x f_x F_x\right)
 \le \frac{C_h}{\beta}\langle f,G f\rangle
 \qquad\text{if }\|\nabla G f\|_\infty\le c_h\beta.                 \tag{263}
\]
In particular
\[
 {\mathbb P}\{d(w_x,w_y)>\eta\}\le 8e^{-c'_h\beta\eta^2},
 \quad 0\le\eta\le\pi .
                                                                    \tag{264}
\]
The constants need not be good as functions of \(h\). This includes \(h=128\). Differentiating at zero also gives the infrared covariance bound \(2C_h G/\beta\) off constants in every direction without any restriction on the test function.

### XXI.1 · The kernel problem

**PROVED.** At a spatial crossing bond put the interior crossing transports temporarily equal to one. Up to a constant, the column kernel on \(p=(p_1,\ldots,p_h)\), \(q=(q_1,\ldots,q_h)\) of unit quaternions is
\[
 K(p,q)=\exp(\beta\sum_i p_i\cdot q_i).
\]
Each scalar product is the real part of the corresponding electric plaquette. Use \(F(p)=a\cdot (p_1\cdots p_h)\) or the same expression with conjugation of the product. It is a multilinear form of norm at most one on unit inputs. We will construct a real positive semidefinite kernel on data \((p,u),(q,v)\) for real external site values \(u,v\), depending on them through \(s=u-v\), invariant under simultaneous interior gauges. With \(D=F(p)-F(q)\) it will satisfy
\[
 K_{s=0}=K,\qquad
 K_s\ge K\exp\big[\tfrac12\beta sD-C_h\beta s^2\big]\quad (|s|\le1). \tag{265}
\]
The first equality will be exact. Errors per bond even of order \(e^{-M\beta}\) without an \(s^2\) factor would limit the available volume.

For a multi-index \(m=(m_i)\) put
\[
 {\cal H}_m=\bigotimes_i(\mathbb R^4)^{\otimes m_i},\quad
 V_m(p)=b_m\bigotimes_i p_i^{\otimes m_i},\quad
 b_m^2=\prod_i\beta^{m_i}/m_i! .
\]
Thus \(K=\sum_m\langle V_m(p),V_m(q)\rangle\). Let \(P_N\) truncate a power series separately to degrees \(\le N\) in each of the \(2h\) vector variables \(p_i,q_i\), **before** evaluating on unit spheres. Choose \(N=\lceil L_h\beta\rceil,\ \beta\ge1\), with \(L_h\) large, then a small positive \(\rho=\rho_h\). Consider first
\[
 B_s=P_N\!\left[K(p,q)
           \exp\{\beta sD-\beta s^2/(2\rho)\}\right].             \tag{266}
\]
Power-series truncation of a kernel depending on parameters does not guarantee positivity. We need it here on the joint column and parameter space.

### XXI.2 · A positive operator from disjoint matchings

**PROVED.** Write \(L\) for the linear functional on \((\mathbb R^4)^{\otimes h}\) representing \(F\). Its norm squared is at most \(4^h\), by evaluating on product basis elements. Expand
\(K\exp[-\rho\beta F(p)F(q)]\).
Only equal multidegrees \(m\) occur on the two sides. The coefficient at \(m\), including its monomials, is
\[
 \left\langle V_m(p), D_S V_m(q)\right\rangle,\qquad
 D_S=\sum_{\mathcal M}
       (-\rho\beta^{1-h})^{|\mathcal M|}
       \prod_{e\in\mathcal M} H_e.                                \tag{267}
\]
Here \(S\) is the set of slots with \(m_i\) in layer \(i\), \(e\) takes one slot in every layer, \(H_e\) is \(L^*L\) on these slots, extended by identities. A matching \(\mathcal M\) uses disjoint edges. The product is thus unambiguous. With \(j\) edges the number of matchings is \(\prod_i(m_i)_j/j!\) for falling factorials, by ordering the \(j\) selected slots in each layer and forgetting the common order. Every contraction then gives \(F(p)^j F(q)^j\prod_i(p_i\cdot q_i)^{m_i-j}\) times \(b_m^2\). This proves (267).

For every subset \(S\) of the slots with layer sizes at most \(N\), and any \(z\in S\), one has
\[
 D_S\succeq\tfrac12 D_{S\setminus z}
 \quad\text{if}\quad
 \rho\, 2^{h-1}4^h (L_h+1)^{h-1}\le\tfrac12.                    \tag{268}
\]
All comparisons extend by identities. Induct on the number of slots, starting from \(D_\varnothing=1\). Separating the matching according to the edge through \(z\) gives
\(D_S=D_{S\setminus z}-\rho\beta^{1-h}\sum_{e\ni z}H_e D_{S\setminus e}\).
The factors in each summand act on disjoint sets, and the induction hypothesis used \(h-1\) times gives
\(0\preceq H_e D_{S\setminus e}\preceq4^h2^{h-1}D_{S\setminus z}\).
There are at most \(N^{h-1}\) choices. This proves (268) without commuting operators on overlapping edges.

To put back the extracted factor use the Gram kernel
\[
 e^{\rho\beta F(p)^2/2}e^{\rho\beta F(q)^2/2}
 \exp\!\left[-\tfrac{\rho\beta}2
        (F(p)-u/\rho-F(q)+v/\rho)^2\right]
 =
 e^{\rho\beta F(p)F(q)+\beta sD-\beta s^2/(2\rho)} .
\]
It has entire features in the separate real variables by expanding the cross exponential of the shifted scalars after separating the two Gaussian factors. These feature series and all their fixed-order derivatives converge in Hilbert norm on compact sets, by the factorial bound. Multiply them in a tensor product by the features from (267) for \(m_i\le N\). Truncate each feature separately in \(p_i\), respectively \(q_i\), before pairing. This is still a Gram kernel. Terms of (267) outside the retained range cannot contribute by nonnegative degrees. The product inside the truncations is exactly the kernel in (266) through all retained degrees. Thus \(B_s\) has the required positivity. Notice \(B_0=P_N K\).


### XXI.3 · Return the exact zero source and its tangent

**PROVED.** Keep half the compressed kernel \(B_s\), with the other diagonal weight \(1/2\) for each low level and \(1\) for each high level of \(K\). A level is low if \(\max_i m_i\le N\). For \(m\) with \(\max_i m_i\ge N\) join levels \(m,m^+\), \(m^+=m+\mathbf1\). Define \(E_m:{\cal H}_m\to{\cal H}_{m^+}\) by inserting \(L^*\) in the new slots. In the order \(m,m^+\) use the skew matrix
\[
 A_m=2\beta(b_m/b_{m^+})
       \begin{pmatrix}0&-E_m^*\\ E_m&0\end{pmatrix}.
\]
Give this pair weight \(1/4\) from each of its endpoints. With \(U_m=V_m\oplus V_{m^+}\) replace the pair's diagonal kernel by
\(\frac14\langle U_m(p),e^{sA_m}U_m(q)\rangle\).
It is Gram by orthogonality. A level participates in at most two pairs, so all unassigned diagonal weights are nonnegative and are kept. Explicitly,
\[
 K_s=K+\tfrac12(B_s-B_0)
   +\tfrac14\sum_{\max m_i\ge N}
        \langle U_m(p),(e^{sA_m}-I)U_m(q)\rangle.                 \tag{269}
\]
This series converges absolutely. The derivative at zero of each weighted pair is \(\beta D\langle V_m(p),V_m(q)\rangle/2\). The derivative of \(B_s/2\) supplies precisely the other indices, since multiplication by \(F\) raises every degree on one side by one. The uncharged weights and these rotations give the exact original \(K\) at zero and the derivative \(\beta D K/2\). They also preserve the simultaneous action of \(SU(2)^{h-1}\) at the interior vertices. Indeed the actions \(p_i\mapsto k_{i-1}p_i k_i^{-1}\) with \(k_0=k_h=1\) are orthogonal in each layer, \(L\) is invariant, \(E_m\) intertwines, and truncation by degrees respects the actions.

Here are error estimates including the second derivative. Write
\[
 K_s=\tfrac12 K(1+e^{\beta sD-\beta s^2/(2\rho)})+\mathcal E_s.
\]
For any preassigned \(M>0\) the choice \(L_h\) can ensure
\[
 |\mathcal E_s|\le e^{-M\beta}s^2K,\qquad |s|\le1                 \tag{270}
\]
for sufficiently large \(\beta\). To see this, weight absolute multihomogeneous terms by two to their **total** degree. For \(K\exp(\beta sD)\) evaluated at unit inputs their sum is at most
\(\exp[(4h+2^{h+1})\beta]\), by the scalar exponential series and the bounds on the input dot products and on \(F\). Up to two \(s\)-derivatives cost at most a polynomial in \(\beta\) with coefficients depending on \(h\). The separate factor \(e^{-\beta s^2/(2\rho)}\) and its two derivatives on the real interval cost only another polynomial for fixed \(\rho\). Every discarded multidegree has total degree \(>N\). Hence the error and derivatives for this compression cost at most
\(C_{h,\rho}(1+\beta)^{C_h} 2^{-N}\exp[(4h+2^{h+1})\beta]\).
For the high pairs use
\[
 \|A_m\|^2\le 4^{h+1}\beta^{2-h}\prod_i(m_i+1),\qquad
 \|U_m\|^2=b_m^2+b_{m^+}^2 .
\]
On the real axis \(\|(d/ds)^2 e^{sA_m}\|\le\|A_m\|^2\). Weight the sum by \(2^{\sum m_i}\) and bound \(b_{m^+}^2\le\beta^h b_m^2\). The resulting exponential sum with polynomial factors costs at most \(C_h(1+\beta)^{C_h}\exp(2h\beta)\), by differentiating the ordinary exponential series. The unweighted high part gains \(2^{-N}\) again. These estimates justify the differentiations. Choose \(L_h\log 2>4h+2^{h+1}+h+M+1\) before fixing \(\rho\). Use \(K\ge e^{-h\beta}\) and \(\mathcal E_0=\mathcal E'_0=0\) to get (270).

The leading term in (270)'s comparison is at least \(K/2\) and, by arithmetic-geometric means, at least \(K\exp[\beta sD/2-\beta s^2/(4\rho)]\). Taking the relative error against the first lower bound and using the second now proves (265). This step removes the volume error even for profiles with very many tiny gradients.

### XXI.4 · Reflection, arbitrary periods and tails

**PROVED.** Insert \(K_{u_x-u_y}(p_x,kp_y)\) on every spatial bond \(xy\) in place of its electric factor, with \(k_i\) the interior spatial links along that bond and \((kp_y)_i=k_{i-1}p_{y,i}k_i^{-1}\). Keep the magnetic factors. This reproduces the plaquette order at \(u=0\). At all \(u\) it is independent of the choice of orientation by symmetry of the joint kernel and simultaneous gauge invariance. The function \(F(kp_y)=F(p_y)\) is unchanged. Allow signed kernels outside the interval in (265).

For each spatial coordinate, group into slices normal to it. Between successive slices the transition with normal links set to one is the product of our Gram kernels and the magnetic crossing kernels \(\exp(\beta A\cdot B)\) on tangent spatial links. The latter are Gram by tensor powers. The resulting Gram representation carries the simultaneous interior gauge action on a slice by isometries, either by the explicit constructions or by sending kernel vectors to kernel vectors and using invariance of all pairings. It is continuous on the closed span by continuity on the vectors and their bounded norms on compact data. The true crossing kernel integrates this action on one side against Haar probability on the product group, since the normal links enter exactly as the gauge action on the second slice. The Haar average is an orthogonal projection by invariance and inversion. Thus the true transition is Gram, with the **external numbers included** in the slice data.

Let \(Z(u)\) denote the resulting unnormalized integral with source-independent constants dropped. Reflect in a chosen bond cut. For even periods the opposite cut is also a bond cut. Retain one feature at each cut on each half and integrate the scalar products internal to the half, including all in-slice weights. The product of the two half amplitudes paired in the boundary tensor space gives \(Z(u)\). For odd periods the opposite cut is a site plane. Hold its variables fixed, split its in-plane weight equally between the halves and integrate that common plane after pairing. Throughout the reflection proof use profiles with \(\|\nabla u\|_\infty\le 1\), so the common weight is positive by (265). Schwarz gives
\[
 |Z(u)|^2\le Z(u^+) Z(u^-)
\]
where \(u^\pm\) mirror either half. The geometry and sewing with the common plane are as in K 94–106.


For a given such \(u\), maximize \(Z\) on the finite set of profiles taking values among its entries **and** satisfying this bond bound. Mirroring preserves the bound, since the crossing endpoints become equal and the other bonds are copied or unchanged. Among maximizers take one with most equal-neighbor bonds. If there is an unequal pair, reflect at its bond. Both reflected profiles are maximizers, and their average agreement count is strictly larger, since every crossing pair agrees and the noncrossing counts average back to the original (including any fixed plane). This contradiction proves \(Z(u)\le Z(0)\), as constant external values leave all weights unchanged.

Apply (265) pointwise in the *untouched* compact integral. It gives
\[
 {\mathbb E}\exp\!\left(\tfrac12\beta\langle\nabla u,\nabla F\rangle\right)
       \le e^{C_h\beta\|\nabla u\|^2}.
\]
Taking \(u=2G f/\beta\) proves (263) after adjusting constants. For a difference of two evaluations, the resistance \(\|\nabla G(\delta_x-\delta_y)\|^2\) is bounded by \(4V^{-1}\sum_{p\ne0}1/(4\sum_i\sin^2(p_i/2))\), uniformly bounded since the shell \(\max_i |k_i|=j\) in centered Fourier indices contributes \(O(j^2)n^2/j^2\) before division by \(V\). This also bounds the maximum individual gradient by a constant. A chord at angle \(>\eta\) has some real component larger in absolute value than \(\sin(\eta/2)\ge\eta/\pi\). Take \(f=\pm c\beta\eta(\delta_x-\delta_y)\) in (263), with \(c>0\) sufficiently small depending only on \(h\), using \(\eta\le\pi\). Exponential Markov and a union over the eight signed components prove (264).

**PROVED (consequence).** For any desired \(A<\infty\), the probability that any \(w_x\) is farther than \(C_{A,h}\sqrt{(\log n+\log\beta)/\beta}\) from a chosen \(w_o\) is at most \((n\beta)^{-A}\), by (264) and a union bound. At \(n=\lceil e^{\sqrt\beta}\rceil\) this uses radius \(O_{A,h}(\beta^{-1/4})\) and pays the full variance cost J 104–106. The unmodified plaquette bound W 294–310 and telescoping down each electric column give the same assertion for all interior \(b\)'s with another constant. This proves the chart input J 114 at both heights. It does not address J 116–126 on its own.

**ARGUED (source of the move).** The analogy to the tensor papers is the choice of ambient positive comparison before specializing to product vectors. The two operations that matter here are to remember every tensor slot so intersections become a disjointness recursion, and to return the tangent exactly using neighboring degrees. Neither an asymptotic tensor-rank theorem nor an adelic comparison inequality implies (265). Even for \(h=2\) our argument and K give distinct checks through different kernels. For \(h>2\) this proof has poor height dependence and is only a fixed-height assertion.


## Experiment XXII · the signed stiffness on a subexponential range

**PROVED (hand proof, not independently reviewed).** With W's normalization of \(H_h,F_h\), for each **fixed** integer \(h\ge1\),
\[
 H_h(n;\beta)-\beta-F_h(n)\longrightarrow 0
 \quad\text{along every sequence }\quad
 \beta\to\infty,\quad n\ge3,\quad \log n=o(\beta).                \tag{271}
\]
In particular \(|(H_2-H_{128})-(F_2-F_{128})|\le1/50\) eventually at \(n=\lceil e^{\sqrt\beta}\rceil\). The meaning of fixed height is literal. The estimates below do not control a number of running steps that tends to infinity.

**ARGUED (why try this).** A Hessian comparison in one set of logarithms sees the Haar curvature in J 116–122. Instead, after integrating the massive modes, change just one *circle angle*, holding the orthogonal components fixed. The Haar measure in that angle is flat. Its Hessian has exact zero row sums even on a background. A current with two unequal color indices has two available sign changes. One conditional Poincaré inequality puts an inverse Laplacian on its derivative. A second one produces two Green functions. The derivative where both Green functions land at the same site has a sign under spatial reflection. Only a logarithm on transverse planes then remains. There are also derivatives with no available sign change. They are spatial divergences and must be estimated differently.

### XXII.1 · Variables, tails and conventions

**PROVED or CITED as indicated.** Use the temporal frame of W 16–27. The variables are \(w_x\in S^3\), with common right multiplier integrated, and the interior \(b_i(x,t)\in SU(2)\), \(1\le t<h\). At time zero put \(b_i(x,0)=w_x w_{x+e_i}^{-1}\), at time \(h\) put \(b_i(x,h)=1\). In this frame the untwisted action is a sum of electric half squared chords between successive \(b\)'s in each column, and the spatial Wilson action at the interior times. The substitution follows by changing temporal links to successive products from the moving end and translating both endpoints of the interior spatial links. All discarded Haar integrals have mass one. Denote the true probability by \(\mu\), using the same letter for its wall marginal. Common left and right multiplication of \(w\), with matching conjugation of the \(b\)'s on the left, realizes \(SO(4)\). Indeed left and right imaginary generators give six independent skew matrices, since a left multiplication equal to a right multiplication has central multiplier. Inversion \(w\mapsto\bar w\) is a symmetry of the *wall marginal* by reversing time in the original slab. Together these give \(O(4)\).

Use \(\mathbb E\) for the true untwisted law unless another is specified. Below all small errors are along the sequences in (271). For any fixed positive chart threshold, a factor \(C V^k\beta^k e^{-c\beta}\) is negligible for every fixed \(k\). From (264), and the plaquette tail W 294–303 followed by the column path W 59–63, for fixed \(h\)
\[
 \begin{split}
 \Pr\{|w_x-w_y|>r\}+\Pr\{|1-b_i(x,t)|>r\}
          &\le C_h e^{-c_h\beta r^2},\\
 \mathbb E|w_x-w_y|^p+\mathbb E|1-b_i(x,t)|^p
          &\le C_{h,p}\beta^{-p/2}\qquad(p>0).
 \end{split}                                                       \tag{272}
\]
For the column bound at a fixed time use at most \(h\) electric plaquettes, one of which must have chord \(>r/h\). W states the plaquette argument for \(n\ge4\). For any omitted bounded widths the same bounds follow by the following fixed-dimensional argument. Root \(w_o=1\) by common right translation. The electric columns give a unique minimum, quadratic and nondegenerate by following every column and paths to the root. In a small chart compare above and below with positive multiples of the squared coordinate norm, with bounded Haar density bounded below. Outside use compactness and the positive minimum there. A Gaussian integral in the chart pays the normalizer in the numerator and denominator, leaving (272). All probabilities of leaving any fixed joint small chart, after allowing the common rotation, therefore pay arbitrary polynomial costs in \(V,\beta\).

Write \(a=\log b,\ \phi=\log w\) in local coordinates at the identity. At zero twist let \(A\) be the action Hessian in these slots. Constants of \(\phi\) are quotiented out orthogonally. Use \(A^+\) for the inverse there, extended by zero. With \(d\) denoting the spatial curl on one-forms and \(D_i=1-T_i\) the forward difference with this sign, its quadratic form is
\[
 q^TAq=\sum_{t=0}^{h-1}\|a(t+1)-a(t)\|^2+\sum_{0<t<h}\|d a(t)\|^2,\quad
 a(0)=D\phi,\quad a(h)=0 .                                        \tag{273}
\]
Thus \(A\) is bounded above and below by fixed positive multiples of \(I_a\oplus\Delta_\phi\) as forms. For the lower estimate sum differences up each column. Writing \(a(t)=v(t)+(1-t/h)D\phi\) splits the form into a uniformly gapped \(v\) block and \(\Delta/h\), by telescoping and \(dD=0\). In particular \(\operatorname{Tr} A^+/V\le C_h\), by the shell count after (270), and the tangent extension map
\[
 P\phi=((1-t/h)D\phi,\phi)
\]
has \(P^T A P=\Delta/h\). All statements about small-field derivatives below use the unrooted coordinates, evaluating forms on this quotient as needed. The wall inverse \(G\) still refers to \(\Delta\), independently in each color.

### XXII.2 · A local limit with no rate needed

**PROVED.** We will use an elementary consequence of (272). Take a translation-summed, fixed-range smooth observable invariant under a common wall right translation. Use bounded derivatives through third order, uniform in \(n,\beta\). Suppose each local term vanishes to first order inclusive on the flat orbit. Its expectation times \(\beta/V\) differs by \(o(1)\) from its unit Gaussian quadratic expectation divided by \(V\). The same assertion holds for a family periodized from fixed stencils. We include the proof so that the local part of the stiffness argument need not assume a uniform perturbation expansion.

Set \(u_x=w_xw_o^{-1}\), and form the real vector \(q=(\operatorname{Im} b,\operatorname{Im}u)\), projecting the wall block off its mean. Let \(C=\beta\mathbb E[qq^T]\). Its normalized trace is bounded by (272). Let \(D_i^{\rm L}\) run over the unrooted left rotations on each group variable in an orthonormal imaginary basis. Haar integration by parts gives, entrywise,
\[
 (AC)_{ij}=\Pi_{ij}+O_h(\beta^{-1/2}),                            \tag{274}
\]
where \(\Pi\) is the projection off wall constants. Indeed
\(\beta\mathbb E[(D_i^{\rm L} S)q_j]=\mathbb E[D_i^{\rm L}q_j]\).
At a flat point the right derivative matrix is \(\Pi\), because differentiating the root subtracts the same displacement everywhere, removed by projection. Its mean error is \(O_h(\beta^{-1/2})\) by (272), including the mean subtractions. The derivative of the action is \((Aq)_i\) plus local quadratic errors of \(L^2\) norm \(O_h(\beta^{-1})\), by Taylor expansion in the unprojected rooted variables, using that \(A\) kills constants. The complement of a fixed chart contributes an exponentially small error by (272). This proves (274).

For the Hessian \(L\) of the sum of local terms, invariance and the vanishing first derivative give \(L\Pi=L=\Pi L\). Its bounded coefficients, finite range and zero wall row sums on the input side give
\(\|L z\|\le C(\|z_a\|+\|\nabla z_\phi\|)\), by paths of bounded length. For \(b_0>\|A\|\) a uniform constant use \(R_k=(I-A/b_0)^k,\ T_k=b_0^{-1}\sum_{j<k}(I-A/b_0)^j\). Then \(\|LR_k\|\le C_h C\sup_{0\le t\le b_0}\sqrt t (1-t/b_0)^k\to0\) uniformly. For fixed \(k\), (274) implies
\(\operatorname{Tr}(LT_k A(C-A^+))/V=o(1)\) by finite range and bounded row sums in absolute value. Bound the remaining trace with \(LR_k\) by the two normalized positive traces, then let \(k\to\infty\). This proves \(\operatorname{Tr}(L(C-A^+))/V=o(1)\). Taylor expansion before the mean projection is valid because \(L\) kills constants. The cubic remainders cost \(O(\beta^{-1/2})\) after scaling by \(\beta\), proving the assertion.

**PROVED (a useful variant).** It suffices that the *sum* have zero differential at flat points, with a constant value subtracted there. The pointwise Taylor linear terms then sum to zero. If some coefficients are larger but fixed as the sequence tends to its limit, the same proof applies with constants depending on those coefficients. We always take that limit before enlarging a stencil.


### XXII.3 · The current estimate to be proved

**PROVED below.** Consider a three-vector
\[
 R(a,w)=\sum_x r_x(a,w)
\]
written in the group variables before taking any coordinates. The \(r_x\)'s are translates of smooth, fixed-range, uniformly smooth bounded functions, possibly depending on \(\beta\), with a smooth limit at rate \(O(1/\beta)\) through any of the finitely many derivatives used below. Spatial reflection in the plane through \(x\) normal to direction one makes \(r_x\) odd, with the usual inversion of reversed links. Under \(w\mapsto l w r^{-1}\), \(b\mapsto l b l^{-1}\), each \(r_x\) transforms by \(\operatorname{Ad}_l\). Let \(R^0\) be the limiting sum. Assume \(R^0\) has zero differential at flat points. For each color \(j\) let \(B_j\) be the Hessian of \(R_j^0\) at the identity in the coordinates of (273). Set
\[
 {\cal N}(B)=\frac1V\sum_j
   \|(A^+)^{1/2} B_j (A^+)^{1/2}\|_{\rm HS}^2.
\]
Then
\[
 \frac{\beta^2}V\mathbb E|R|^2\le C_h{\cal N}(B)+o(1).             \tag{275}
\]
The constant multiplying the displayed quadratic norm is **independent of the stencil**. The little-oh may depend on it. The expectation is centered by symmetry. The comparison is one-sided. It will be used after the Gaussian part of a current has been made small.

For the proof, constants with a subscript \(R\) can depend on the entire fixed stencil and on \(h\). All exponential locality estimates in what follows are uniform in the volume for fixed \(h,R\). We detail them because even small nonlocal errors in the differentiated mean can be amplified by \(n^2\).

### XXII.4 · Integrate the massive variables with derivative control

**PROVED.** We may use a smooth extension in the interior logarithms \(a\in\mathbb R^{3\#b}\), with action \(S_\beta^*(a,w)\), globally invariant under simultaneous left conjugation of \(b\) and left multiplication of \(w\), common right multiplication of \(w\), and spatial lattice symmetries. It has the following properties.

1. On a fixed small joint chart it agrees with \(S-\beta^{-1}\sum\log j(a_i)\), where \(j\) is the Haar coordinate density divided by its value at zero. It is a sum of finite-range functions. In \(a\) its Hessian lies in \([c_h I,C_h I]\) for all \(a,w\) and large enough \(\beta\). All derivatives of order at least two in \(a\) are bounded locally, uniformly in the volume, meaning a bound on each contributing local coefficient. Mixed derivatives with the wall used below are bounded too, or at most linear in the local \(a\)'s for pure wall derivatives.
2. Write \(\langle\cdot\rangle_w\) for the normalized integral in \(a\) against \(e^{-\beta S_\beta^*}\), \(a_*(w)\) for the minimizer of \(S_\infty^*\). For a fixed-range smooth local \(f_x(a,w)\) with bounded derivatives, or with derivatives of fixed polynomial growth, the function \(\langle f_x\rangle_w\) has bounded derivatives through any fixed order, with the following estimate for at least one derivative. Using wall derivatives at \(y_1,\ldots,y_k\),
\[
 \left|\partial_{y_1}\cdots\partial_{y_k}\langle f_x\rangle_w\right|
 \le C_{k,f,h}e^{-c_{k,f,h}\max_j d(x,y_j)}.                      \tag{276}
\]
The distance here is spatial torus distance. Up to changing the constants, the difference from the derivatives of \(f_x(a_*(w),w)\) satisfies the same bound times \(\beta^{-1/2}\), including the order zero estimate without a distance. One may take any fixed smooth unit rotation fields or bounded local chart derivatives. The same statements apply when \(f_x\) has an \(O(\beta^{-1})\) smooth correction as in §3, using the limit at the minimizer.
3. On a chart where all \(w_x\) lie sufficiently close to a common spin, the extended interior integral, with Haar constants restored and divided by the true full partition mass, can replace the true joint measure in bounded tests at total absolute cost \(O_h(V^k e^{-c_h\beta})\) for some fixed \(k\). This is an integrated assertion over that set of wall values. It implies the same bound on the difference of the wall marginals there. No uniform assumption on a true conditional probability at an exceptional \(w\) is needed.

To construct the extension use as boundary inputs \(z_i(x)\) smooth bounded versions of \(\log(w_xw_{x+i}^{-1})\), equal to it on a small chart, cut radially to zero before the cut locus. In each electric or magnetic term take the quadratic Taylor polynomial in the local \(a,z\) and add the higher order remainder multiplied by a smooth radial cutoff supported in a ball of radius \(2r\), equal to one up to \(r\). Outside the interaction chart the quadratic polynomial defines the term. Use the same convention for inversions and permutations of the oriented plaquette. The local changes to the second \(a\)-derivatives from the quadratic are \(O_h(r)\), including derivatives of the cutoff by the third-order vanishing. Bounded incidence and (273) on the \(a\) block give the uniform lower bound for small fixed \(r\). Cut off the one-variable Haar correction similarly, costing \(O_h(1/\beta)\) in the Hessian. The construction gives the derivative bounds and symmetries above. Use \(b=\exp a\) to evaluate globally smooth local tests from the group. Their derivatives are bounded by the integral formula for derivatives of a matrix exponential of skew matrices, obtained by differentiating its differential equation.

Here is a proof of (276), also specifying the concentration and Poincaré facts used in this experiment. Work at first in a fixed finite dimension. For a smooth energy \(U\) with \(cI\le U''\le CI\) use
\[
 dX=-\nabla U(X)\,dt+\sqrt{2/\beta}\,dW_t .                       \tag{277}
\]
Only the ordinary finite-dimensional additive Brownian equation is needed. The integral equation after subtracting the Brownian path has a unique solution by the Lipschitz bound. Its flow in initial conditions contracts at rate \(c\), by differentiating squared distances with the same noise. The invariant probability is proportional to \(e^{-\beta U}\). For clarity, for a smooth bounded test with bounded derivatives, the generator on the solution semigroup \(P_t\) is \(\mathcal L=\beta^{-1}\sum_i\partial_i^2-\nabla U\cdot\nabla\), by the Gaussian increment Taylor formula (or Itô's formula). Applying this at time zero to \(P_t f\) gives \(\partial_tP_t f=\mathcal L P_t f\) by the semigroup identity. Differentiation in initial conditions is justified by the pathwise derivative equations with bounded coefficients on finite times. Integration against \(e^{-\beta U}\) gives zero derivative of the integral by integration by parts and Gaussian tails. This proves invariance. Contraction against a stationary initial variable gives convergence to its mean in \(L^2\) for Lipschitz tests. Moreover \(|\nabla P_t f|^2\le e^{-2ct}P_t|\nabla f|^2\) by the flow derivative and Schwarz. Integrating the derivative of \(\int(P_t f)^2\) gives
\[
 \operatorname{Var} f\le(\beta c)^{-1}\mathbb E|\nabla f|^2 .
                                                                    \tag{278}
\]
Truncation gives the polynomial cases. Applied after a linear tilt, which leaves the Hessian unchanged, (278) bounds the second derivative of the log moment of every linear functional about its mean. Integration yields Gaussian tails with variance proxy \((\beta c)^{-1}\) for a unit linear functional.

We will also use the following finite-dimensional form. A density \(e^{-U}\) on a bounded convex polytope in a Euclidean space or affine subspace with \(\nabla^2 U\ge M>0\) there has
\(\operatorname{Var}f\le\mathbb E[\nabla f^T M^{-1}\nabla f]\).
Assume \(U,f\) smooth on a neighborhood as in our uses. Change coordinates to \(M=I\). Extend \(U-|x|^2/2\) by the supremum of its supporting planes from the polytope. The extension is convex, Lipschitz and agrees on the polytope. Add \(k\) times squared distance to the polytope, convex with Lipschitz gradient (nearest projection is firmly nonexpansive by the two minimizing inequalities). Smooth the convex part by compact convolution and restore \(|x|^2/2\). For each \(k\) and smoothing radius the resulting smooth energy has bounded Hessian and lower bound \(I\) on the Hessian. Use (278), then let the radius go to zero and \(k\) to infinity by dominated convergence with the common quadratic lower bound up to an affine error. Extend the test smoothly and boundedly before taking the limits. This proves the form used below, including a restriction to the mean-zero hyperplane.

Now use \(U=S_\beta^*(\cdot,w)\). A time-dependent symmetric Hessian \(H(t)\) with the above spectral bounds and spatial range has propagator \(J(t,s)\) of \(\dot J=-H J\) satisfying
\[
 |J_{ij}(t,s)|\le C e^{-c(t-s)} e^{-\kappa d(i,j)},\qquad t\ge s. \tag{279}
\]
Indeed conjugate by the diagonal \(e^{\kappa d(i,j_0)}\) for each source \(j_0\). The perturbation in operator norm is \(O_h(\kappa)\) by row and column sums and bounded range. Differentiate the squared norm in these coordinates, using \(\kappa\) small compared with the lower bound. The same argument by integration gives exponential entries for the inverse of a fixed such Hessian. The row sums of these bounds stay finite because a spatial ball has polynomial volume with constants depending on \(h\).

The minimizer of \(U\) is bounded sitewise by a constant times the maximum local force at zero, by inversion of the averaged Hessian. This force is \(O_h(\max |z|)\). The minimizers for \(U\) and \(S_\infty^*\) differ by \(O_h(1/\beta)\) uniformly, by the same argument for the Haar force. At stationarity each coordinate fluctuates about its mean with \(L^p\) norm \(O_{h,p}(\beta^{-1/2})\) by (278) and the tilt argument. Taylor expansion of the local force around that mean, bounded third derivatives and the identity \(\mathbb E\nabla U=0\) bound the force at the mean by \(O_h(\beta^{-1})\) per component. Invert again. Thus the same moment bounds hold about \(a_*\). On the small wall chart these facts and the linear tails give exponentially small probability per interior variable of leaving the chart of equality in part 1, shrinking the wall threshold first.

For explicit derivative control, start (277) at zero at time \(-T\) with common noises for all wall inputs. Derivative in \(w_y\) at time \(t\) is the integral from \(-T\) of \(J(t,s)\) times \(-\partial_y\nabla_a U\) at the trajectory. This forcing has bounded size and fixed range about \(y\). Higher derivatives are obtained by differentiating the differential equation. After moving the highest derivative times \(-H\) into the propagator, each term of the forcing is a local higher derivative of the force times lower trajectory derivatives. A wall label is either at that local interaction or in one of those lower derivatives. Since every derivative of positive order of the force that occurs here is bounded, induction and (279) give the bound in (276) for the path derivatives, with \(x\) the trajectory site. In detail, for a label farthest from \(x\), the distance to it is bounded by the distance to the forcing site plus the bounded interaction radius plus its distance from a slot of the forcing. Retain half the smaller exponential rate for this distance, and sum the remaining exponential in the propagator and integrate its time decay. This works for every fixed order, without a dimension factor.

The stationary versions are obtained by sending \(T\) to infinity. For fixed finite volume, contraction comparing to stationary data at \(-T\) gives convergence in all finite moments, using a two-sided noise or coupling successive starting times. Equivalently, the solutions started at \(-T'\) for \(T'>T\) have moments at \(-T\) bounded at fixed volume by the same coupling to stationarity, hence are Cauchy at each fixed later time. The derivative integrals converge in moments by cutting off the distant past using (279) and inducting in derivative order on the remaining bounded interval. The pathwise bounds and fixed-volume moment control permit differentiation of stationary expectations, for instance by integrating along wall-coordinate segments before passing to the limit. To compare to the derivatives of \(a_*\), use its constant trajectory for \(S_\infty^*\). Subtract the two derivative equations with the random Hessian on the left. In addition to differences of lower derivatives one obtains differences of local coefficients times a deterministic derivative, including the difference of Hessians. These coefficient differences are \(O_{h,p}(\beta^{-1/2})\) in each fixed \(L^p\) by the stationary coordinate estimates and the Haar correction. The same induction using (279) gives the extra \(\beta^{-1/2}\) with exponential locality. Composition with \(f_x\) and Hölder's inequality prove (276) and its stated approximation.

Finally normalize the extended integral on the small wall chart by the original full mass. On the joint good chart the two integrands are identical including the Haar constants. The true omitted part has probability \(O_h(Ve^{-c_h\beta})\) by (272). The extended conditional omitted fraction on each allowed wall is at most \(O_h(Ve^{-c_h\beta})\) by the just-proved concentration. The mass of its good part is bounded by one, hence the extended bad mass has the same order after true normalization. This proves part 3. If \(h=1\) there are no interior variables, and the assertions about their integration are interpreted by evaluation.


### XXII.5 · Conditional angle convexity and the cost of the interior variance

**PROVED.** Use the unnormalized wall weight \(m(w)\) obtained in §4, restoring constants and dividing by the true full mass, relative to product wall Haar probability. Put
\[
 d\nu=\sqrt{m(w)m(\bar w)}\,dw,\qquad
 {\cal F}_\beta(w)=-\beta^{-1}\log(d\nu/dw).
\]
Here \(\bar w\) denotes componentwise quaternion conjugation, applied at all sites. This measure need not be normalized. It is \(O(4)\)-invariant, since each factor has the proper rotations and conjugation exchanges them. On the small wall chart, \(\nu\) and the true wall law differ in total variation by at most \(O_h(Ve^{-c_h\beta})\). Indeed the true law is invariant under conjugation, and the geometric mean is between the two factors. The chart may be any subset of the invariant domain where the spins lie close to a common direction.

Fix \(i\in\{1,2,3\}\) and let \(e_0\) denote the real quaternion direction. In the plane \((0,i)\) write the two coordinates as \((r_x\cos\theta_x,r_x\sin\theta_x)\), holding the other two coordinates \(u_x\) fixed, \(r_x=(1-|u_x|^2)^{1/2}\). Haar surface measure is constant times \(d^2u_x\,d\theta_x\), since the metric block for \(u\) has determinant \(1/r_x^2\), the angular entry is \(r_x^2\), and the cross block vanishes. Let \(\mathcal D_x^{0i}\) denote differentiation in \(\theta_x\). On a sufficiently small fixed chart about \(e_0\), for large \(\beta\),
\[
 \nabla_\theta^2{\cal F}_\beta \succeq (2h)^{-1}\Delta.           \tag{280}
\]
For one factor the first derivative of its negative scaled log is the conditional expectation of the derivative of \(S_\beta^*\), a local function. Thus (276) applies to this force and all its fixed-order derivatives. At the flat configuration its Hessian differs by \(O_h(\beta^{-1/2})\), with exponential off-diagonal decay, from that of the minimized deterministic energy. The latter is the Schur complement \(\Delta/h\) by (273), since the minimizing tangent extension is \(P\). Conjugation gives the same answer. By integrating the third derivatives along the chart, the discrepancy at radius \(\delta\) is \(O_h(\delta+\beta^{-1/2}) e^{-c_h d(x,y)}\) entrywise, using the summable third-label bound from (276). The difference has exactly zero row sums by common angle invariance. For a symmetric such matrix \(M\), \(v^TMv=-\tfrac12\sum M_{xy}(v_x-v_y)^2\). For each displacement \(l\), \(\sum_x(v_{x+l}-v_x)^2\le |l|_1^2\|\nabla v\|^2\) by shortest paths. These facts prove (280). In particular the second derivative error has no factor \(n^2\).

Next split the second moment of \(R\) on the small wall chart using the extended interior law. The cost of the replacement and of omitted true configurations is negligible after \(\beta^2/V\) by (272) and §4, since \(R\) is bounded by \(C_R V\). The conditional variance part is bounded, by (278), by
\[
 \frac{C_h\beta}{V}\mathbb E\sum_{j,k\in a\ {\rm slots}}
                   |\partial_{a_k}R_j|^2
 \ \le\ C_h {\cal N}(B)+o(1).                                    \tag{281}
\]
In this notation \(j\) runs over the three components and \(k\) over interior coordinates. For the first expression return the local squares to the true law, extending the chart derivatives smoothly with bounded coefficients outside a smaller interior chart, or using the principal logarithm there with any bounded definition at its cut. Both choices agree near the identity. The incurred error is negligible by total variation and (272). The leading derivatives are zero at flat points by hypothesis, and their linearizations are the interior rows of \(B_j\). The \(O(1/\beta)\) correction contributes \(o(1)\) by (272) and Schwarz. Thus §2 bounds this expression by \(C_h V^{-1}\sum_j\|\Pi_a B_j(A^+)^{1/2}\|_{\rm HS}^2+o(1)\), where \(\Pi_a\) selects the interior rows. Use \(B_j\Pi=B_j=\Pi B_j\) by common right invariance and stationarity, and \(\|A\|\le C_h\), proving (281).

It remains to estimate the mean part. Write \(c_x(w)=\langle r_x\rangle_w\). All these functions are globally defined by the extension and obey (276). The mean part can be bounded using \(\mathbb E|\sum c_x|^2\) under the true wall law, up to a negligible error as above. The next step takes advantage of the second wall even though only the first is being twisted.

### XXII.6 · Two-form currents and their first derivative

**PROVED.** Package \(c_x(w),c_x(\bar w)\) into a skew matrix \(C_x(w)\) on \(\mathbb R^4\). Specifically, take the sum of left multiplication by the first imaginary vector and **negative** right multiplication by the second. The two spaces are orthogonal for the Hilbert–Schmidt inner product. For example the trace of left multiplication by \(u\) followed by right multiplication by \(v\) is \(4\operatorname{Re}u\operatorname{Re}v\), by summing the quaternion conjugations by the coordinate basis, which cancel the imaginary components. Conjugation by quaternion inversion interchanges these two copies with the indicated sign. Proper rotations \(w\mapsto l w r^{-1}\) transform the two components by \(\operatorname{Ad}_l,\operatorname{Ad}_r\) respectively. Hence
\[
 C_x(Tw)=T C_x(w)T^{-1},\qquad T\in O(4).
\]
The sum \(C=\sum_x C_x\) controls \(|\sum c_x|\) pointwise. Each \(C_x\) is odd under spatial reflection normal to direction one through \(x\), and vanishes at every constant wall. This uses the spatial symmetries of the extension.

Let \(A',B'\) range over the six elementary coordinate-plane rotations, written \(ab\), \(0\le a<b\le3\), with velocity taking \(e_a\) to \(e_b\). These labels will always have primes to distinguish them from the precision and Hessians. Take coefficients in this basis and write
\[
 H_z^{A'B'}=\mathcal D_z^{A'} C^{B'},\qquad
 g_{xz}^{A'B'}=\mathcal D_z^{A'} C_x^{B'},\qquad
 H_z^{A'B'}=\sum_x g_{xz}^{A'B'}.                                \tag{282}
\]
Thus \(H_z\) transforms by the tensor product of two two-form representations. It is odd under the same spatial reflection through \(z\), by the sum over \(x\). In particular it vanishes on all constant configurations. It and its derivatives are exponentially local by (276), summing over \(x\) and reducing the decay rate. The \(g_{xz}\)'s and their derivatives have the additional weight \(e^{-c_R d(x,z)}\).

For later use define the linear term at \(e_0\) by
\[
 (\mathcal B w)_z^{A'B'}=
       \sum_{y,j=1,2,3} L_{z,yj}^{A'B'} w_y^j,\qquad
 L_{z,yj}^{A'B'}=(\mathcal D_y^{0j} H_z^{A'B'})(e_0).            \tag{283}
\]
The sum means all sites \(y\) and the three indicated transverse colors \(j\). Each scalar filter \(L\) is translation invariant with exponential decay and sum zero, and is odd in spatial coordinate one. Define \(B_j^{\rm red}=P^T B_j P\). The limiting filters with \(A'=0i\) are exactly rows, up to fixed linear combinations and signs, of \(B_j^{\rm red}\). To verify this, (276) compares through two derivatives to the deterministic functions at \(a_*(w)\), with errors \(O_R(\beta^{-1/2})e^{-c_R d(z,y)}\) after summing the centers. The differential of the minimizer at \(e_0\) is the interior part of \(P\). The first differential of the limiting sum vanishes, so derivatives of the rotation vector field and second derivatives of the minimizing map have no contribution. The inverted wall in the second copy changes both tangent signs. When \(A'\) fixes \(e_0\), its vector field vanishes there and the limiting derivative of the sum again vanishes, so the limiting filter is zero. The following estimate results:
\[
 \frac1V\sum_{A',B',j}
       \|G^{1/2} L_{\cdot,\cdot j}^{A'B'} G^{1/2}\|_{\rm HS}^2
       \le C_h {\cal N}(B)+o(1).                                  \tag{284}
\]
Indeed \(A^{1/2}P G^{1/2}\) has norm \(1/\sqrt h\) on the nonconstant modes by (273), and both factors of the limiting Hessian can be whitened there. For the filter errors, zero sum and the first absolute spatial moment give Fourier symbol \(O_R(\beta^{-1/2})\sqrt{u(p)}\), \(u(p)=4\sum_i\sin^2(p_i/2)\). Their squared cost is \(O_R(\beta^{-1})V^{-1}\sum_{p\ne0}u(p)^{-1}\), uniformly small.


### XXII.7 · Two Green functions against the true unconditioned law

**PROVED.** Put \(P_n=(\Delta+n^{-2}I)^{-1}\) on the spatial torus. Off constants, \(P_n\le G\le C P_n\) by the sine bound. On the whole space \(0\le G\le C P_n\). For positive semidefinite \(Q\) write
\[
 [f]_Q^2=\frac1V\sum_{x,y}Q_{xy}\, f_x\cdot f_y,
 \qquad [f]_1^2=[f]_{P_n}^2,\qquad
 [f]_2^2=[f]_{P_n\circ P_n}^2 ,
\]
where \(\circ\) is entrywise product. The latter matrix is positive by tensoring Gram vectors. The symbol \(1\) here counts Green functions, not the identity. For the linear filters of (283) use the rotation-invariant majorant
\[
 {\cal L}(w)=\sum_{A',B',j}\sum_{k=0}^3
            [L_{\cdot,\cdot j}^{A'B'} w^k]_1^2 .
\]
By (263) at zero, each zero-sum linear test has variance bounded by \(C_h G/\beta\) as a quadratic form and has mean zero by symmetry. Thus (284) gives
\[
 \beta\mathbb E{\cal L}\le C_h {\cal N}(B)+o(1).                  \tag{285}
\]
Here the factors of \(P_n\) act on zero-sum filter outputs.

We need the following estimate under the original law. Suppose \(T_x(w)\) is translation covariant, odd under spatial reflection normal to direction one through \(x\), and smooth with first derivatives bounded by \(C_T e^{-c_T d(x,y)}\) in a spin at \(y\). Then
\[
 \mathbb E[T]_2^2\le C_{T,h}\frac{1+\log n}{\beta}.              \tag{286}
\]
All constants may be taken uniform for families with the displayed uniform bounds. In particular this holds for all components of \(H_z\), of its derivatives under common rotations (finite linear combinations of those components), and the scalar filters in (283) applied to any component of \(w\).

To prove it, first let \(T_x\) be supported in a radius \(b\). For normal separation \(d\) with circular distance \(>2b+2\), the matrix over transverse positions \(a,a'\),
\[
 M_{aa'}=\mathbb E[T_{(0,a)}T_{(d,a')}],
\]
is negative semidefinite. Reflect in the plane midway, so the two supports lie strictly in opposite halves, using the shorter normal interval. For any real linear combination on the first slice the reflected combination picks up a minus sign. Positivity of the reflected bilinear form follows by conditioning on any common site planes and using the Gram transitions at any opposite bond cuts as in XXI.4, here at zero source. For two site cuts both halves integrate independently at the common data. This argument works for a bond or site midpoint and either parity of the period. Only the wall variables occur in the tests. The transverse matrix \(P_n((0,a),(d,a'))\) is positive semidefinite even for this nonzero separation. Fourier transformation in the two transverse variables gives the entries at displacement \(d\) of the one-dimensional inverse \((\Delta_1+n^{-2}+u_\perp)^{-1}\), nonnegative by the geometric series in the forward and backward shifts. Its entrywise square matrix is positive as well. Pairing with \(M\) therefore gives a nonpositive contribution from every such \(d\).

For the remaining normal separations use Schwarz and
\[
 \sum_a P_n((0,0),(d,a))^2\le C(1+\log n).
\]
Indeed, by transverse Parseval, the left side is at most the average over transverse momentum of the square of
\(n^{-1}\sum_{p_1}(n^{-2}+u_\perp+4\sin^2(p_1/2))^{-1}\).
Writing \(m^2=n^{-2}+u_\perp\), the zero term is \(\le1/m\), and comparison of the remaining sum with the integral of \((m^2+c t^2)^{-1}\) gives \(C/m\). The transverse average of \(1/m^2\) is \(O(1+\log n)\) by centered square shells, with \(O(j)\) points at index \(j>0\). Consequently
\[
 \mathbb E[T]_2^2\le C(1+b)(1+\log n)\sup_x\mathbb E|T_x|^2 .
\]

For a general \(T_x\), set spins outside the ball of radius \(b\) equal to \(w_x\) and telescope these evaluations with increasing integer \(b\). The radius zero term vanishes by oddness. Each increment is spatially odd and supported in that ball. Its \(L^2\) norm is at most \(C_{T,h} e^{-c'_T b}/\sqrt\beta\), by the first derivative bounds, the path distance between the changed spins bounded by a constant times the chord, (272), and polynomial shell size. Sum in the square-root norm, proving (286). The sign argument was applied only to the unconditioned compact probability. Rooting, conditioning on a total spin, or imposing a nonlinear constraint across the reflection plane in that argument would require additional justification.

**PROVED (where differences help).** For a derivative matrix \(D_{xz}\) of scalar fields on sites, take \(\xi\) an auxiliary centered Gaussian of covariance \(P_n\) and form
\[
 (D\xi)_x=\sum_z D_{xz}(\xi_z-\xi_x)+T_x\xi_x,\qquad
 T_x=\sum_z D_{xz}.
\]
If \(|D_{xz}|\le k e^{-c d(x,z)}\), then
\[
 \mathbb E_\xi[D\xi]_1^2\le C_c k^2+2[T]_2^2 .                  \tag{287}
\]
For each displacement \(l\), the covariance of \(\xi_{x+l}-\xi_x\) has operator norm at most \(|l|_1^2\) by the path or Fourier bound. Multiplying by the diagonal entries \(D_{x,x+l}\) costs at most \(k^2e^{-2c|l|_1}\) in that norm, using shortest representatives. Its pairing with \(P_n/V\) costs a bounded further factor since \(P_n(0,0)\le C\). Sum these square-root bounds over \(l\). The other term gives \([T]_2^2\) exactly. This proves (287), by the squared triangle inequality.


### XXII.8 · Removing the common angle without a mass term

**PROVED.** Use small \(\delta>0\) fixed during each limit, and the cap event \(E_\delta=\{\max_x |w_x-e_0|\le\delta\}\). All cap enlargement constants in the proof are fixed independently of \(\delta\). Use \(\delta\) small enough that every needed enlargement is in the neighborhoods in §§4–5. For a nonnegative rotation-invariant quantity \(Y\) bounded by a fixed polynomial in \(V,\beta\),
\[
 c\,\delta^3\mathbb E Y-\mathrm{negl}
 \le \mathbb E[1_{E_\delta}Y]\le C\,\delta^3\mathbb E Y.           \tag{288}
\]
Here \(\mathrm{negl}\) means a term smaller than every fixed inverse polynomial in \(V,\beta\) for fixed \(\delta\) along (271). Average over a common rotation. The upper bound uses just one spin. For the lower bound require all spins within \(\delta/2\) of one fixed spin, paying for the complement by (272), and rotate that spin into radius \(\delta/2\). The cap areas are comparable to \(\delta^3\) by local coordinates. For vector or matrix fields, norms summed over an orthogonal representation are invariant. All the quantities to which we apply (288) satisfy its size condition, since the Green matrices have polynomial norms, fields are bounded or bounded sums, and \(\beta\) is large. At a fixed enlarged cap one may also replace the true law by \(\nu\), at negligible absolute cost by §5.

We give the conditional calculation once. Suppose \(f\) is a scalar or a site vector, odd under the flip of coordinate \(i>0\) with all others fixed. On \(E_\delta\) choose small angular coordinates in the plane \((0,i)\). Write \(t=V^{-1}\sum\theta_x,\ \psi_x=\theta_x-t\). Enlarge the domain to
\[
 |u_x|\le C_0\delta,\quad |t|\le C_0\delta,\quad
 \sum\psi_x=0,\quad |\psi_x|\le C_0\delta,                         \tag{289}
\]
which lies in \(E_{C_1\delta}\) for absolute \(C_0,C_1\). At fixed orthogonal components and \(t\), the density of \(\psi\) under \(\nu\) in (289) is independent of \(t\), even in \(\psi\), and has precision bounded below by \(\beta\Delta/(2h)\) on the mean-zero subspace by (280). The change of variables has constant Jacobian. Write \(w'=R_{0i}(-t)w\), where \(R_{0i}\) rotates the indicated plane simultaneously at every site. Then \(f(w')\) has zero conditional mean on this symmetric polytope. For a positive form \(Q\) on its output space, denoting its squared norm by \(\|\cdot\|_Q^2\), we have
\[
 \begin{split}
 \mathbb E 1_{E_\delta}\|f(w)\|_Q^2
 &\le 2\mathbb E 1_{E_\delta}\|f(w)-f(w')\|_Q^2\\
 &\quad +\frac{C_h}{\beta}\mathbb E 1_{\text{(289)}}
       \mathbb E_\xi \left\|\sum_z \xi_z(\mathcal D_z^{0i}f)(w')\right\|_Q^2
       +\mathrm{negl}.
 \end{split}                                                       \tag{290}
\]
Use this for the bounded polynomial-size tests and derivatives below. Indeed, for the term with \(f(w')\) replace by \(\nu\), enlarge the integration before applying (278)'s polytope version to each linear combination in a square root of \(Q\), and return to the true law after applying it. The projected derivatives pair with \(G\), which is bounded by \(C P_n\), giving the Gaussian notation of (287). The projection is automatic since \(G\) kills constants. No conditional law with an artificial small positive mass on the common angle has been used.

### XXII.9 · The first derivative in the Green norm

**PROVED.** We claim
\[
 \beta\mathbb E[H]_1^2\le C_h{\cal N}(B)+o(1),                    \tag{291}
\]
where a matrix norm sums over both plane labels. We prove this for every fixed stencil. All the estimates of remainders before taking \(\delta\downarrow0\) retain their stencil dependence.

First take equal labels \(A'=B'\). The common generator \(\mathcal D^{A'}\) applied to the same component of \(C_x\) is zero by conjugation equivariance, so \(\sum_z g_{xz}^{A'A'}=0\). Consequently \(H^{A'A'}\) sums to zero. For any real site test \(v\), on \(E_\delta\), with \(w^o\) the constant field equal to \(w_o\),
\[
 \sum_z v_z H_z^{A'A'}(w)
   =\sum_{x,z}(v_z-v_x)
       (g_{xz}^{A'A'}(w)-g_{xz}^{A'A'}(w^o)).
\]
This also used \(H_z(w^o)=0\). Every \(g_{xz}^{A'A'}\) is even under each coordinate sign flip since the two plane labels coincide. Its first derivatives in the transverse coordinates at the all-\(e_0\) field are therefore zero. Exponential locality through two derivatives and integration along short chart segments give
\[
 |g_{xz}^{A'A'}(w)-g_{xz}^{A'A'}(w^o)|
   \le C_R\delta\, e^{-c_R d(x,z)}
       \sum_y e^{-c_R d(x,y)} |w_y-w_o|.
\]
Here the derivative at an intermediate chart point is bounded by the sum of the second derivatives times \(C\delta\), with the exponent reduced after summation. Schwarz in \(x\), the path bound for \(v_{x+l}-v_x\), and summation in \(l=z-x\) give the dual estimate
\[
 [H^{A'A'}]_1^2
 \le \frac{C_R\delta^2}V\sum_y |w_y-w_o|^2\qquad\text{on }E_\delta. \tag{292}
\]
Indeed the dual of the gradient norm on zero-sum data uses \(G\), which dominates \(P_n\) there. The expectation restricted to the cap is at most \(C_R\delta^5/\beta\) by (288) and (272). Simply treating this derivative as odd in a spin color would be incorrect.

For distinct labels take \(f_z=H_z^{A'B'}-(\mathcal B w)_z^{A'B'}\). At least one transverse index \(i>0\) lies in exactly one of the two planes. Flipping it makes \(H^{A'B'}\) odd. The linear term has the same property since the flip fixes \(e_0\), so (290) applies with \(Q=P_n/V\). The common-angle error has the bound
\[
 [f(w)-f(w')]_1^2\le C\delta^2\big([H(w)]_1^2+\mathcal L(w)\big). \tag{293}
\]
In fact \(H\) transforms by fixed orthogonal matrices depending smoothly on \(t\), and the linear term changes by a linear combination of the scalar filter outputs in \(\mathcal L\) with coefficients \(O(\delta)\). Coefficients are common across sites even when \(t\) depends on the configuration. The constant here is independent of the stencil.

In the derivative term of (290) set \(D_{xz}=(\mathcal D_z^{0i} f_x)(w')\). At the flat \(e_0\) configuration every such derivative vanishes by (283). Thus \(|D_{xz}|\le C_R\delta e^{-c_R d(x,z)}\) throughout (289), by the summable next derivatives. Apply (287). The difference part costs \(C_R\delta^2\) times the probability of the enlarged cap. For the other part \(T_x=\sum_zD_{xz}\) is a *common* angular derivative. At \(w'\) it is a linear combination of the entries of \(H(w)\) and the scalar filter outputs from (285), with bounded coefficients common across sites. This follows by differentiating the two representation actions and using \(w'=R_{0i}(-t)w\). Squaring in \([\ ]_2\) is therefore bounded by a constant times the sum of the squared norms of those entries. Now drop the cap because each squared norm is nonnegative, and apply (286) under the original law. This is where the sign of the distant plane contribution matters.

Sum the inequalities, using \([H^{A'B'}]_1^2\le2[f]_1^2+2[(\mathcal B w)^{A'B'}]_1^2\) for distinct labels. Use (288) on the full \(H\) norm, on \(\mathcal L\), and on the probability of the enlarged cap. Equations (290)–(293) yield, after multiplying by \(\beta/\delta^3\) and adjusting constants,
\[
 c\beta\mathbb E[H]_1^2
 \le C\beta\mathbb E{\cal L}
  + C\delta^2\beta\mathbb E[H]_1^2
  + C_R\delta^2
  + C_R\delta^{-3}\frac{1+\log n}{\beta}+\mathrm{negl}.           \tag{294}
\]
Only the last two displayed remainders need stencil-dependent constants. Absorb the second term for small \(\delta\), apply (285), pass to the sequence limit for fixed \(\delta\), and then let \(\delta\downarrow0\). More precisely the limsup of the left side after subtracting a fixed multiple of \({\cal N}(B)\) is at most \(C_R\delta^2\) for every sufficiently small \(\delta\). This proves (291).


### XXII.10 · Recover the sum and the actual curvature

**PROVED.** For each component \(C^{B'}\) of the *sum* choose a transverse index in its plane. It is odd for that sign flip. Apply (290) with \(Q=1/V\). The common-angle error is at most \(C\delta^2 |C|^2/V\) by the orthogonal representation. The derivative term inside the outer expectation is bounded by \(C[H(w)]_1^2\) by that representation on the derivatives. Sum over \(B'\), use (288) on \(|C|^2/V\) and \([H]_1^2\), and absorb the common-angle error. This gives
\[
 \frac{\beta^2}V\mathbb E|C|^2
       \le C_h\beta\mathbb E[H]_1^2+\mathrm{negl}.
\]
Together with (291) and (281) this proves (275).

We now apply it. Give the moving wall spatial links in direction one the twist \(e^{\theta X}\) for a unit imaginary quaternion \(X\). In the interior use the **symmetric lift**
\[
 b_1(x,t)\ \mapsto\ e^{t\theta X/(2h)} b_1(x,t)e^{t\theta X/(2h)} .
\]
All changes preserve Haar measure. Under spatial reflection in direction one the lift changes \(\theta\) to \(-\theta\) because the reversed link is inverted. Let \(S_\theta\) be the lifted action, \(B=\partial_\theta A_\theta|_0,\ D_2=\partial_\theta^2 A_\theta|_0\) for the Hessian \(A_\theta\) at flat. These symbols in the curvature calculation refer to the twist. Flat is stationary for every sufficiently small \(\theta\). The interior electric forces cancel between adjacent time bonds, the magnetic plaquettes are at identity, and the endpoint wall force pairs with a telescoping spatial gradient. The flat action is \(hV(1-\cos(\theta/h))\). Thus
\[
 H_h=-\frac hV(\log Z_h)''(0)
    =\frac hV(\beta\mathbb E S''_0-\operatorname{Var}J),
 \quad J=-\beta S'_0,\qquad
 F_h=\frac h{2V}\operatorname{Tr}(A^+D_2-A^+BA^+B).             \tag{295}
\]
The last formula is W's (2). Indeed the asymmetric lift there and this lift differ by conjugation of the interior variables depending on \(\theta,t\), orthogonal in their tangent spaces and preserving the flat configuration. The determinant of the quotient Hessian is identical at every small \(\theta\), so its second log derivative agrees by the matrix inverse rule. The first formula follows by differentiation of the compact integral and \(\mathbb E J=0\).

Here is a direct verification of the needed Gaussian approximation, following W 155–183. The precision \(A\) and insertion \(B\) are finite-range matrices bounded uniformly in \(n\) at fixed \(h\), killing constant wall inputs. In momentum space \(A(p)\succeq c_h\min(1,u(p))I\) for \(p\ne0\) by (273). The wall-wall block of \(B\) vanishes at zero momentum and is \(O_h(\sqrt{u(p)})\) by finite range. The comparison (273) with \(I\oplus\Delta\), with the inverse on the quotient, gives the fiber bound
\[
 \|\widehat B(p)\|_{\rm HS}^2\le C_h(1+1/u(p)),\qquad
 \widehat B=(A^+)^{1/2}B(A^+)^{1/2}.
\]
Indeed insert \(I\oplus\sqrt{u}\) on each side of the whitened insertion and use the bounded inverse comparison on the exterior factors. The mixed block needs at worst one inverse square root, and the interior block none. At zero momentum only the gapped interior part remains. It follows that for \(R_m,T_m\) from §2 and \(M_m=-T_m B/2\),
\[
 \begin{split}
 L_m&=B+A M_m+M_m^T A,\\
 \widehat L_m&=(R_m\widehat B+\widehat B R_m)/2,\\
 e_m(n)&=\frac h{2V}\|\widehat L_m\|_{\rm HS}^2,\qquad
 \sup_{n\ge3}e_m(n)\longrightarrow0.                            \tag{296}
 \end{split}
\]
On nonzero momenta of magnitude at most \(q\le1\), the normalized sum of \(1/u\) is \(O(q)\) by the shell bound. On the other fibers \(R_m\) on the relevant space costs \(e^{-c_h m q^2}\), including the physical zero fiber. First take \(q\) small, then \(m\) large.

Realize the linear map \(M_m\) at flat as the derivative of a smooth local vector field \(Y\), linear in \(X\). Use left velocities with inputs \(\operatorname{Im}b\) and \(\operatorname{Im}(w_yw_x^{-1})\) in place of the wall displacement at \(y\) for an output at \(x\). Constant inputs are killed, so these substitutions give the correct differential. The outputs are equivariant in \(X\) and under the proper wall rotations since \(A\) is invariant and \(B\) covariant. For the spatial reflection \(s\) normal to direction one, average \(Y\) with \(-s_*Y\). This preserves locality and translation covariance (conjugation by a reflection permutes translations). It preserves the derivative since \(A\) is even and \(B\) is odd under that reflection on tangent slots. It ensures exact spatial oddness of the field, even away from flat. It vanishes at all flat points.

Write \(\delta_\beta Y=\operatorname{div}Y-\beta YS\) for Haar divergence with the density. Integration by parts gives \(\mathbb E f\delta_\beta Y=-\mathbb E Yf\), so
\[
 \begin{split}
 U(Y)&=H_h+\frac hV\mathbb E(J+\delta_\beta Y)^2\\
 &=\frac hV\mathbb E\{\beta(S''_0+2Y S'_0+Y^2S)-Y\operatorname{div}Y\}.
 \end{split}                                                       \tag{297}
\]
This formula keeps the Jacobian of the change of variables. For fixed \(m,h\), §2 gives
\[
 U(Y)=\beta+F_h+e_m(n)+o(1).
\]
To check, all terms are translation sums of fixed-range smooth functions. The term multiplying \(\beta\), after subtracting its flat value, has zero differential since \(Y=0,\ S'_0\) is stationary and \(S\) is stationary at flat points. The last term in (297) vanishes at flat points and contributes \(o(1)\) by (272). The Hessian of \(S''_0\) is \(D_2\). The additional quadratic expressions in a tangent vector \(q\) are \(2(M_m q)\cdot B q+(M_m q)^TA M_m q+(M_m^2 q)\cdot A q\), from the two differentiations. Taking the Gaussian trace with covariance \(A^+\) gives
\[
 \frac12\operatorname{Tr}(A^+ D_2)
 +2\operatorname{Tr}(M_m^T B A^+)
 +\operatorname{Tr}(M_m^T A M_m A^+)
 +\operatorname{Tr}(\Pi M_m^2).
\]
By expanding the square in (296), this equals \(V(F_h+e_m(n))/h\). The trace uses the quotient, and \(M_m\) kills constant wall inputs and maps into that quotient.

Finally take all three axes \(X\) as components of
\(R=(J+\delta_\beta Y)/\beta\).
Its limiting differential vanishes at flat, and the Hessian there is \(-L_m\) for each axis by the quadratic term of \(-S'_0-YS\). The divergence is precisely a local \(1/\beta\) correction. The spatially odd sum admits spatially odd translates by centering a density at zero and antisymmetrizing there, which leaves the total unchanged. To ensure color covariance termwise one may likewise average the density over common rotations with the inverse output rotation. This does not enlarge its spatial range. Hence (275) applies. Color symmetry gives the same norm in (296) for every axis. We conclude
\[
 0\le\frac hV\mathbb E(J+\delta_\beta Y)^2
       \le C_h e_m(n)+o_m(1).                                    \tag{298}
\]
For each fixed \(m\) first let \(\beta\) tend to infinity under (271)'s size condition. Then use (296) as \(m\to\infty\) in (297)–(298). This proves (271) and in particular the signed two-height test. It proves small variance of the signed sum for suitably chosen stencils. It does not claim absolute summability of the individual covariances in J 154–160.

**ARGUED (remaining distance).** Large fixed \(h\) is affordable only by taking \(\beta\) sufficiently large after fixing it. In (268) the admitted \(\rho\) already deteriorates very fast. Repeating the two-height test on the output of a blocking step would require identifying that output law and its response with controlled errors. No such closure follows from (271). The twist here is on homogeneous pinned spatial walls. No large-volume claim for an unpinned periodic four-dimensional box follows by removing them.


**CITED (comparison with the spin literature).** [Giuliani and Ott, *Low temperature asymptotic expansion for classical \(O(N)\) vector models*](https://arxiv.org/pdf/2302.07299#page=3), pp. 3–4, lines 139–171, 188–219 and 220–258 of the web text, give the infrared bound in their selected infinite-volume state and the expansion of spin products of bounded total degree with uniform absolute remainder. **ARGUED.** Even at height one, an absolute remainder for a pair of local currents would be multiplied by the number of sites if used directly in (295). Equations (286)–(294) instead use signs and derivative norms for the summed observable. No result of that paper is required in (271).

## Experiment XXIII · make the cost of a column grow only linearly in height

**PROVED below.** There are absolute constants \(c,C>0\) such that if \(\beta/h\) is sufficiently large, at **any** width \(n\ge3\), for \(f\) of sum zero,
\[
 \operatorname{Var}\sum f_x F_x
      \le \frac{C h}{\beta}\langle f,G f\rangle.                    \tag{299}
\]
For \(n\ge4\), \(h^2(h\log(2h)+\log(n\beta))=o(\beta)\), the corresponding wall tail (264) holds in the form
\[
 \Pr(d(w_x,w_y)>\eta)
   \le C e^{-c\beta\eta^2/h}+
       C h V \exp(C h\log(2h)-c\beta/h^2).                        \tag{300}
\]
There is also a growing-height version of the signed theorem. For every \(0<\epsilon<1\) there is \(\gamma>0\) such that
\[
 \sup_{1\le h\le\beta^\gamma,\ 4\le n\le\exp(\beta^{1-\epsilon})}
      |H_h(n;\beta)-\beta-F_h(n)|\longrightarrow0 .               \tag{301}
\]
This is an assertion with an existential small power. It permits polynomial heights on a very wide base. It does not cover a cube of side \(\exp(\sqrt\beta)\).

### XXIII.1 · An independent kernel for the same comparison

**PROVED.** This argument uses an exponential of a skew operator, but only on finite-dimensional spaces. A formal exponential of an arbitrarily high-degree differential operator on an infinite tensor space need not converge. The truncation order and the norm of the exact unitary remainder matter.

Use a real symmetric Fock space in each layer with four coordinates. Explicitly, take an orthonormal basis indexed by all nonnegative integer occupation numbers \(m_{ia}\) for layer \(i\) and component \(a\). The lowering operator \(a_{ia}\) sends \(m\) to \(m-e_{ia}\) with coefficient \(\sqrt{m_{ia}}\), zero for an empty slot. Its transpose \(a_{ia}^*\) raises with coefficient \(\sqrt{m_{ia}+1}\). Direct substitution gives
\([a_{ia},a^*_{jb}]=\delta_{ij}\delta_{ab}\), and operators of the same type commute. Write \(v(p)\) for the vector of coefficients
\(\prod_{ia}(\sqrt b\,p_{ia})^{m_{ia}}/\sqrt{m_{ia}!}\), with \(b>0\).
Thus \(a_{ia}v(p)=\sqrt b\,p_{ia}v(p)\) and
\(\langle v(p),v(q)\rangle=K_b(p,q)=e^{b\sum p_i\cdot q_i}\).
The space equals the symmetric subspace in the tensor description of XXI by grouping equal basis labels and normalizing. Orthogonal changes in a layer act by tensor powers and preserve total degrees. For the multilinear scalar \(F\) from XXI put, on finite levels,
\[
 A=b^{1-h/2}\{F(a_1^*,\ldots,a_h^*)-F(a_1,\ldots,a_h)\}.
\]
It is skew and invariant under simultaneous interior gauges. Use its compression \(A_M\) to layer degrees \(\le M\), acting as zero on the rest. The kernels \(K_{b,M}(s)=\langle v(p),e^{sA_M}v(q)\rangle\) are Gram on the extended data and have exact value \(K_b\) at zero. For each fixed order \(k\), \(A_M^k v(p)\to A^k v(p)\) in norm uniformly on unit inputs. Indeed each word changes each degree by at most \(k\) and the polynomial growth of its coefficients is absorbed by the factorial tails. This assertion is for fixed \(b,h,k\) before the compression limit. In particular all moment identities below can be computed by the displayed commutation rules.

Let
\[
 m_k(p,q)=\langle v(p),A^k v(q)\rangle/K_b(p,q).
\]
The first is \(b(F(p)-F(q))\). To see all the moments, write one vertex for each of the \(k\) ordered factors, choosing creation or annihilation and the corresponding sign at each vertex. Commute lowering operators to the right. Each term now chooses partial pairings in each layer, matching a lowering slot at an earlier factor to a raising slot at a later one, with equal component. Each admissible choice has coefficient one. This follows also by moving one lowering slot at a time, which either passes all remaining raising slots or uses exactly one of the commutators with a still free slot. Every unpaired slot evaluates on \(p_i\) for raising and \(q_i\) for lowering, with a factor \(\sqrt b\). For a pairing of \(j\) pairs the scalar weight before vertex signs has absolute value at most
\[
                         b^k (4/b)^j .                             \tag{302}
\]
In fact after fixing a basis coordinate for every paired slot the remaining contraction at each vertex is an evaluation of \(F\) on unit real vectors, bounded by one, and each pair has four coordinate choices. The factor \(b^{-j}\) accounts for the two missing coherent entries. This estimate uses the multilinear product only on real vectors. It avoids a norm loss exponential in \(h\) per vertex.

The pairing graph joins the vertices carrying the matched slots. The weight including signs factors over connected components, with each component using the order inherited from the vertex labels. Hence with \(d_k\) the sum of the connected weights on \(k\) ordered labels,
\[
        \sum_{k\ge0}m_k s^k/k!
           =\exp\left(\sum_{k\ge1} d_k s^k/k!\right)              \tag{303}
\]
as a **formal** identity, by partitioning the labels into components. In particular \(d_1=bD\). For \(2\le k\le b/h\) one has
\[
                   |d_k|/k!\le C b(C h)^{k-1}.                    \tag{304}
\]
Indeed choose the signs in \(2^k\) ways and a spanning tree in at most \(k^{k-1}\) ways, by choosing parents from a fixed root. For each tree edge there are at most \(h\) choices of layer and a weight \(4/b\). All additional pairs have total cost at most
\((1+4/b)^{hk^2}\le e^{4k}\), even discarding matching and ordering restrictions. The bound follows from \(k!\ge(k/e)^k\) and (302). For the second order the estimate holds even at arbitrary unit inputs. It is important that every additional connected vertex spent one contraction.


### XXIII.2 · Use the second derivative everywhere and the whole tilt on a good set

**PROVED.** Take \(b=\beta/2\), square \(K_{b,M}(s)\) pointwise and use it as the electric kernel. This ensures nonnegativity even for rough inputs, retains positivity as a kernel and has the exact Wilson value at zero. The proof of XXI.4 now gives the partition comparison for any real profile. A fixed-plane weight may vanish, in which case its nonnegative square root still gives the sewing. At finite volume differentiate twice at zero along \(s_e=t\nabla_e u\). The derivative limits are uniform in the compact inputs for fixed \(\beta,h\). In the limit the first log derivative on each bond is \(\beta(F_x-F_y)\nabla_e u\) and the second is \(2d_2(\nabla_e u)^2\). The partition has a maximum at zero. Thus
\[
 \mathbb E\big(\beta\langle \nabla u,\nabla F\rangle\big)^2
      \le C\beta h\|\nabla u\|^2
\]
by (304), proving (299). This argument does not use a bound on the number of bonds.

To keep enough Taylor orders for (300), let \(l=\lfloor b/(3h)\rfloor\), \(b/h\) large, \(r=c_0/h\) for a sufficiently small absolute \(c_0\). For every \(j\le 2l\) equation (304) and \(|D|\le2\) give
\[
 \sum_{k\le j,\ k\ge1}|d_k|r^k/k!\le C b/h,\qquad
 \sum_{k\le j,\ k\ge2}|d_k||s|^k/k!\le C b h |s|^2 \quad(|s|\le r).
\]
Consequently \(|m_{2l}(p,p)|\le(2l)!\,r^{-2l}e^{C b/h}\) by (303). The norm of \(A^l v(p)\) squared is \(K_b(p,p)(-1)^l m_{2l}(p,p)\) by skewness. The ordinary Taylor formula with integral remainder for the *orthogonal* flow on the compressed space, followed by \(M\to\infty\), shows
\[
 \limsup_M\left|
   \frac{K_{b,M}(s)}{K_b(p,q)}-
       \sum_{k<l}m_k(p,q)s^k/k!\right|
 \le
 \exp\!\left[b\sum_i(1-p_i\cdot q_i)+C b/h\right](2|s|/r)^l .    \tag{305}
\]
Indeed the absolute remainder before division costs
\(\|v(p)\|\|A_M^l v(q)\||s|^l/l!\).
Use \(\sqrt{(2l)!}/l!\le2^l\). The Taylor polynomial of degree \(l-1\) is also the truncation of \(\exp(\sum_{k<l,\ k\ge1}d_k s^k/k!)\). Its omitted terms at \(|s|\le r\) cost at most \(e^{C b/h}(|s|/r)^l\), by taking absolute coefficients at \(r\).

Suppose that each electric plaquette across the spatial bond has \(1-p_i\cdot q_i\le h^{-2}\) in the gauge of this comparison. In the true variables this means the same bound after transporting \(q\) across the bond. The extra exponent in (305) is at most \(b/h\). Choose a sufficiently small absolute \(c_2>0\) and use \(|s|\le c_2/h\). Both absolute errors combined can be made at most \(e^{-A b/h}\) with \(A\) a fixed arbitrarily large constant by choosing \(c_2\) accordingly, since \(l\ge c b/h\). One can retain the additional factor \((h|s|/c_2)^2\) by using \(l-2\) powers for the exponential bound. The untruncated finite exponential just compared is positive and at least \(e^{-C b/h}\), with \(C\) independent of \(c_2\le c_0\). Applying the second displayed cumulant bound and absorbing the relative error, since \(h^2\le b h\), gives
\[
 \liminf_M K_{b,M}(s)^2/K_b(p,q)^2
     \ge\exp(\beta sD-C\beta h s^2)
\]
on this good bond. There is no assertion about convergence of the infinite skew flow. The limit inferior suffices by nonnegativity and Fatou at each fixed finite volume. Apply the partition comparison to obtain the bound
\[
 \mathbb E\left[1_{\mathcal G}
            e^{\beta\langle\nabla u,\nabla F\rangle}\right]
   \le e^{C\beta h\|\nabla u\|^2},\qquad
 \|\nabla u\|_\infty\le c_2/h ,
\]
where \(\mathcal G\) requires all electric plaquettes to satisfy the threshold above. Its complement costs the second term in (300) by W 294–303. Use the same resistance test as after (270), with \(u=\pm c\,\eta G(\delta_x-\delta_y)/h\) and \(c\) sufficiently small. This proves (300). When \(h\) is fixed, the argument gives another proof of the needed chart on the subexponential range, independent of the degree-by-degree matching argument for the general tail.

### XXIII.3 · Uniformity bookkeeping for the signed response

**PROVED.** Here are details ensuring that (301) is a power window. In the proof keep all fixed differentiation orders bounded by an absolute integer. Write \(\operatorname{poly}(h,m)\) for a bound \(C(1+h+m)^C\) with an absolute finite \(C\), allowed to change at each use. Bounds on a decay length mean that the *inverse* exponent in a spatial exponential is so bounded. Errors polynomial in \(V,\beta,h,m\) times an exponential will be discarded only when the latter beats these polynomials. For \(m\) large we use the stencil from (296).

1. **Point estimates.** For \(\log n\le\beta^{1-\epsilon}\), \(h\le\beta^\gamma\) with sufficiently small \(\gamma\), (300) gives the fixed moments (272) with polynomial prefactors, plus errors beating all polynomial volume costs. By the same plaquette bound and following an electric column, the chord of any interior \(b\) has tail at threshold \(r\) at most \(C h\exp(C h\log(2h)-c\beta r^2/h^2)\). Integration, splitting where the exponent first becomes negative, gives the required moment powers with polynomial prefactors. These estimates also pay for discarding all configurations outside a chart of radius \(r\) if
\(\beta r^2/h^2\gg h\log(2h)+\log(n\beta)\).
In (285) one may use (299) with a polynomial constant and no discarded set.
2. **Massive estimates.** The comparison of (273) with \(I\oplus\Delta\) has inverse lower bound \(O((1+h)^2)\), by summing the column paths. Its upper bound is absolute by incidence. In §4 a cutoff radius a sufficiently small inverse polynomial gives convexity with inverse lower bound polynomial, since the local Hessian changes by \(O(r)\) with bounded incidence. Each derivative at a fixed order of the extension costs a polynomial. In (279) take \(\kappa\) a sufficiently small inverse polynomial, with temporal labels summed at cost \(O(h)\). The integrals in time and the weighted row sums cost only polynomials since \(\sum_{j\ge0}(1+j)^a e^{-\kappa j}=O_a(1+\kappa^{-a-1})\) for fixed integer \(a\). The induction for (276) has fixed depth, and uses boundedly many such operations per step and local coefficient bounds. In particular the minimizer bound, coordinate variances and the inverse chart thresholds in §§4–5 are polynomially bounded. In (280) the limit \(\Delta/h\) needs errors smaller than \(1/(2h)\), achieved for \(\delta\) sufficiently small inverse polynomial and \(\beta\) sufficiently large polynomial in \(h\). The discarded interior probability in the extension is bounded by \(\operatorname{poly}(h)V\exp(-\beta/\operatorname{poly}(h))\) on that chart.
3. **Stencils.** The Hessian \(B\) in (295), and all finitely many local derivatives needed before applying a stencil, are bounded by polynomials in \(h\) by bounded incidence, bounded \(t/h\) and at most \(h\) terms per spatial site for each type. A row of \(M_m\) has range \(O(m+1)\) and operator norm at most \(\operatorname{poly}(h)(1+m)\), since \(R_m\) is a contraction and \(T_m\) is a sum of contractions times a fixed factor. It has at most \(C(1+h)(1+m)^3\) spatial and internal input slots including colors up to a constant. Thus the smooth equivariant fields and the current densities have norms through any needed fixed order bounded by \(\operatorname{poly}(h,m)\). Smooth group derivatives, a sum over the output positions in a divergence and periodization cost at most further polynomials. In (276) for stencils of radius \(O(m+1)\), use a decay rate also bounded above by \(1/(1+m)\), so moving the center across a stencil never introduces \(e^{C m}\). This keeps all prefactors and decay lengths polynomial.
4. **Local quadratic comparisons.** In §2 before (274), the moment and derivative estimates give a polynomial times \(\beta^{-1/2}\) in (274), entrywise. The test Hessians \(L\) for (281), (297) have polynomial norm, range and coefficients and kill constant walls. The auxiliary \(T_k\) in §2 has norm \(O(1+k)\), range \(O(1+k)\). Hence the fixed-\(k\) error in that comparison is \(\operatorname{poly}(h,m,k)\beta^{-1/2}\), and the remaining trace is bounded by \(\operatorname{poly}(h,m)/\sqrt{k}\), including the two normalized traces and the comparison in (273). Taylor errors through the stated orders obey the same bound plus the already specified chart losses, since the number of entries in each fixed derivative grows polynomially. The term \(Y\operatorname{div}Y\) needs only first moment control. This gives quantitative local estimates without a convergence threshold left implicit.
5. **Two conditional inequalities.** In (284) the approximation before squaring costs a polynomial times \(\beta^{-1/2}\) in the weighted filter norm by the first-moment argument there. Its leading multiplier needs only \(h\) by (273). The constants of (286) and (287) cost a polynomial, from the weighted shell sums and the \(L^2\) estimate of (272). In (288)–(294) the geometric constants, representation sizes and angle-error factors for absorption are absolute. The coefficient \(C_h\) of the derivative term of (290) costs \(O(h)\). Thus after one absorption in (294) and the other in §10, the leading multiplier of the Gaussian residual in (298) is bounded by a polynomial in \(h\) **alone**. The errors, including from (281) and (297), are bounded by a finite sum of terms of the types
\[
 \frac{\operatorname{poly}(h,m)}{\sqrt k},\quad
 \frac{\operatorname{poly}(h,m,k)}{\sqrt\beta},\quad
 \operatorname{poly}(h,m)\delta^2,\quad
 \operatorname{poly}(h,m)\delta^{-3}(1+\log n)/\beta,              \tag{306}
\]
and the exponentially small chart errors multiplied by polynomials in \(V,\beta,h,m,k,\delta^{-1}\). All uses of (288) for leading terms supply a factor \(\delta^3\) before division. The sole displayed loss \(\delta^{-3}\) comes from dropping the cap in (286). The cap complement errors at the chosen radius follow from item 1 and the extended errors of item 2.
6. **The choices.** Put \(H=\beta^\gamma\). In (296) the fiber bound costs a polynomial in \(h\), the damping exponent is at least \(c m q^2/\operatorname{poly}(h)\), and the low-band sum costs at most \(\operatorname{poly}(h) q\). Take \(q=H^{-a}\) for a sufficiently large fixed \(a\) so the low term after all leading multipliers is \(O(H^{-1})\). Choose \(m=\lceil H^b\rceil\) with \(b\) large enough to dominate all polynomial factors in the damping exponent and \(2a\). Next take \(k=\lceil H^d\rceil\) to make the first error in (306) \(O(H^{-1})\), and \(\delta=H^{-e}\) for fixed \(e\) large enough for the small charts, the absorptions and the third error. All these exponents are chosen before \(\gamma\). The remaining powers to pay are finite, while \(\beta^{-1/2}\) and \(\beta^{-\epsilon}\) are available in (306). Reduce \(\gamma>0\) so these errors vanish and so the smallest chart exponent \(\beta/\operatorname{poly}(H)\) dominates \(\beta^{1-\epsilon}+\log\beta+H\log(2H)\). These choices are simultaneous for all \(h\le H\), including bounded \(h\), and give (301).


### XXIII.4 · A number actually paid by a large-width doubling

**CITED and PROVED consequence.** For the Gaussian determinant use `library/cmtem-slab-logarithm.md` 83–154, 163–272, 281–396 and `library/cmte-slabkernel-astra62.md` 225–254. These are unrefereed hand results. The former gives the uniform \(O(1)\) remainder for \(n\ge h\) including the zero momentum term. The latter gives the joint limit
\[
 F_h(n)=-\gamma_1\log h+C_\infty+\Phi(n/h\text{ limit})+o(1),
 \qquad\gamma_1=11/(3\pi^2),\quad \Phi(\infty)=0
\]
as \(h\to\infty\) with \(n/h\to\rho\in(0,\infty]\), where the shape term means \(\Phi(\rho)\). The singular annulus contributes \(-2\cdot4(1-1/12)\log h/(2\pi^2)\). One must retain the charged zero mode and finite-grid derivative at fixed aspect. By (301), if \(h_1,h_2\to\infty\) in its window with the same limiting aspect, even at a fixed ratio,
\[
 H_{h_1}(n_1;\beta)-H_{h_2}(n_2;\beta)
       =\gamma_1\log(h_2/h_1)+o(1).                                \tag{307}
\]
For example take the same \(n=\lceil e^{\sqrt\beta}\rceil\) and \(h_2=2h_1\le\beta^\gamma\), reducing the exponent by using any \(\epsilon<1/2\) in (301). This pays the individual step at the physical Wilson weight with no Gaussian offset left in the difference. For the same widths and the fixed pair \(2,128\) the comparison is to the actual finite \(F_2-F_{128}\) of (295), with no large-height substitution.

**ARGUED (comparison).** `library/cmtel-wallrunning.md` 178–216, 233–239 identifies a different goal, a one-sided inequality on a *cube* reaching \(q=\lceil e^{\sqrt\beta}\rceil\). An individual bare step on an increasingly wide slab does not prove that goal. A typical column at height \(q\) is outside the small-wall regime. The variance proxy in (299) exceeds one there. Changing the definition to a response of the *blocked* probability is possible, but one must then show what it measures.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Finite coordinate trace checks for the two quaternion actions in XXII.6, weights and coefficient arithmetic for XXI–XXIII. The analytic estimates are hand proofs. Files `scratch/WallArithmetic.lean` and `scratch/WallArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.64 1.73 1.67. Command `~/.elan/bin/lean -j1 -M 4000 WallArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.mixedTraces' does not depend on any axioms
'R2456.diagonalTraces' does not depend on any axioms
'R2456.wallWeights' does not depend on any axioms
'R2456.logarithmCoefficient' does not depend on any axioms
```


## Experiment XXIV · charge the entropy to one classical observation with coefficient two

**PROVED.** The profile estimate in XX has a sharper replacement for an exact observation. On the four-cycle of XX.1 with \(A>0\) pointwise bounded above and away from zero (constants can depend on cutoff), use
\(D_4=D_{\rm KL}(\mathbb P_{0123}\Vert\rho^4)\)
for the classical total correlation. The joint law has density the product of \(A\) around the cycle. Let \(I=I(X_0;X_1)\), \(S=S(A^4)\), \(p_0=\|A\|^4\). Then
\[
 \boxed{\quad S\le D_4-2 I
   = I((X_0,X_1);(X_2,X_3))
    \le 2 I+\log p_0\le 2 I .\quad}                                \tag{308}
\]
The middle equality subtracts the correlations internal to the two pairs. All three entropies use their own proper normalizations. In particular one does not pay a term proportional to the number of fine links. Both forms of positivity, entrywise and spectral, are used.

### XXIV.1 · Proof by an operator tangent comparison

Write \(C=A^2,\ \phi_y(x)=A(x,y)\), so that
\(\int|\phi_y\rangle\langle\phi_y|\,d\rho(y)=C\).
Let \(D_y\) be multiplication by \((C\phi_y)(x)/\phi_y(x)\). It is bounded above and bounded below away from zero. We have
\[
                   C\le D_y,\qquad C\phi_y=D_y\phi_y.
\]
Indeed the quadratic form of \(D_y-C\) on \(f\) is
\[
 \frac12\int C(x,x')\phi_y(x)\phi_y(x')
       |f(x)/\phi_y(x)-f(x')/\phi_y(x')|^2\,d\rho(x)d\rho(x').
\]
Set \(W=D_y^{-1/2}C^{1/2},\ \psi=C^{1/2}\phi_y\). Then \(W\) is a contraction since \(W W^*\le I_{\rm op}\), \(W^* D_y W=C\), \(W^*W\psi=\psi\). Also
\[
 |W\psi(x)|^2=A(x,y)A^3(x,y),\qquad \|\psi\|^2=1
\]
for almost every \(y\), by the marginal condition.

For \(z>0\) use the isometry with rows \(W,(I_{\rm op}-W^*W)^{1/2}\) to compress \(D_y\oplus zI_{\rm op}\). The log of a compression dominates the compression of the log. For completeness, compression of the inverse dominates the inverse of the compression by the variational formula
\(\langle b,T^{-1}b\rangle=\sup_v(2\operatorname{Re}\langle b,v\rangle-\langle v,Tv\rangle)\),
restricting to the isometric image. Apply this also with positive shifts and use
\(\log t=\int_0^\infty((1+s)^{-1}-(t+s)^{-1})\,ds\).
In the state \(\psi\) this proves
\[
 \langle\psi,\log(C+z(I_{\rm op}-W^*W))\psi\rangle
       \ \ge\ \langle W\psi,(\log D_y) W\psi\rangle .
\]
The operator in the log is strictly positive for each \(z>0\) by the isometry formula. Increase it to \(C+zI_{\rm op}\), using log monotonicity by the same inverse formula. Let \(z\downarrow0\) in that last spectral integral. The bounded right-hand side also bounds the negative tail in this state. Integrate over \(y\). The averaged projector on \(\psi\) is \(C^2\), and \(\operatorname{Tr} C^2\log C=-S/2\). Thus, writing \(\mu\) for the adjacent pair as in XX,
\[
 S/2\ \le\ \mathbb E_\mu\log\frac{A(x,y)}{A^3(x,y)}
          =2\mathbb E_\mu\log A-I .
\]
This gives the first inequality since \(D_4=4\mathbb E_\mu\log A\). Jensen under the pair law gives
\(\mathbb E_\mu\log A\le I+\log\int A\,d\rho^2
 \le I+\frac14\log p_0\),
which finishes (308). The variational step is exact on the vector chosen *after* specifying the observation. Replacing \(D_y\) by a common scalar loses this property.

**PROVED (a consistency test and a second proof ingredient).** If \(A\) has eigenvalues \(p_j^{1/4}\) on disjoint one-dimensional classical blocks with probabilities \(p_j\), its normalized kernel is \(p_j^{-3/4}\) on equal blocks and zero elsewhere. Direct substitution gives \(D_4=3S,\ I=S\) and equality on the left of (308), with zero entries interpreted by continuity. For a complementary check of the entropy comparison, the same inverse-compression proof before taking the logarithm gives for \(0<z\le1\)
\[
                 \sum_j p_j^{\,1-z/2}
                    \le \mathbb E_\mu (A/A^3)^z.                  \tag{309}
\]
Indeed use the inverse variational inequality directly for \(z=1\), and for \(0<z<1\) integrate the shifted inverse inequality against \(s^{-z}ds\) divided by \(\int_0^\infty s^{-z}/(1+s)\,ds\), using rescaling. Here the auxiliary direct-sum regularizer tends to zero independently of the exponent \(z\). The second isometry component vanishes on \(\psi\). As above one can use \(C+\text{regularizer}\cdot I_{\rm op}\) before the limit, by the reversed order for inverses. The spectral expression after averaging is \(\operatorname{Tr} C^{2-z}\). Taking the right derivative at zero gives the first inequality of (308).

### XXIV.2 · Measure the losses separately

**PROVED.** On any actual Wilson rectangle of time \(D\) divisible by four let \(X_j\) be the spatial links at \(jD/4\), \(B\) the spatial box. Use \(A\) as in XX.3. Then
\[
 \begin{split}
  h_D(B)&=2\log Z(D,B)-\log Z(2D,B)
        =-\log\operatorname{Tr}[(A^4)^2]\ \le\ S(A^4),\\
  \log N_D(B)&\le I(X_0;X_1),\\
  S(A^4)&\le2I(X_0;X_1)-\log N_D(B).
 \end{split}                                                        \tag{310}
\]
The first line is Jensen in the thermal probabilities, the second is (248), and the last is (308). The normalized density matrices here are all constructed with the actual partition mass, \(p_0=1/N_D\).

Take any two sequences of erasures, coarse maps or noisy observations from \(X_0,X_1\), with fresh randomness independently on each side and with each step using only the previous output on its side. Process one side at a time. For a step \(V\to V'\) on one side with current opposite observation \(W\), put
\[
                    c_j=I(V;W\mid V')\ge0 .
\]
Then exactly
\[
                 I(X_0;X_1)=I(V_{\rm last};W_{\rm last})
                                          +\sum_j c_j.             \tag{311}
\]
The chain rule follows by splitting the log conditional likelihood and using \(I(V';W\mid V)=0\). For removing a single link \(V=(V',e)\), the cost is the mean relative entropy of the posterior of \(e\) given \(V',W\) relative to its law given \(V'\). This tests an actual individual removal before a final smoothing. It is different from (3)'s signed change and has a sign even if (3) changes sign.

In particular for \(B=(2D)^3\), if the right side of (311) is at most \(1/200\), then \(h_D(B)\le1/100\). Invoke the one-fold implication `library/cmtew-crux-fable-5-2.md` 51–96, 159–162 to get \(\Phi_2(2D)\le1/100\). **CITED.** This implication is from row 2431 with the scope checked in row 2434. See also the attribution note below. **ARGUED.** The principal obstacle is the sum of conditional informations. Even a vanishing coarse answer cannot pay for it. The inequality in (310) concerns the spectral entropy rather than just the largest eigenvalue.


### XXIV.3 · Stability without a resolution-dependent entropy constant

**PROVED.** As in (250) let \(\mu'\) be produced by separate channels with input mutual information \(I'\), exact output marginals \(\rho\) and \(\|\mu'-\mu\|_1\le 2e\), \(0\le e\le1\). Write \(H=\operatorname{Tr} A^2\ge1\). Then
\[
                  S\le 2 I'+4e+2 e\log(H/e^2)                      \tag{312}
\]
with the last term zero at \(e=0\). Keep the positivity conditions of (308). Write \(\sigma\) for the common part of \(\mu,\mu'\), with mass \(p=1-l,\ 0\le l\le e\), and use \(d\rho^2\) as base throughout. Take \(I'<\infty\), else there is nothing to prove. For \(L=\log(A/A^3)\), the argument in (308) gives \(S/2\le\int L\,d\mu\). On the missing part use \(\int e^L d\mu=\int A^2\,d\rho^2=H\), so Jensen gives an upper cost \(l\log(H/l)\). On the common part use \(d\mu\ge d\sigma\) to obtain
\[
 \int L\,d\sigma
  \le 2\int\log A\,d\sigma-\int\log(d\sigma/d\rho^2)d\sigma
  \le \int\log(d\sigma/d\rho^2)d\sigma-2p\log p
                                     +2p\log\int A\,d\rho^2 .
\]
The second inequality is Jensen after normalization. The first term on the right is at most \(I'-l\log l\), since the entropy integral of \(\mu'\) is at most \(I'\) by data processing and dominates the sum of those of \(\sigma,\mu'-\sigma\). Since \(\int A\,d\rho^2\le1\), this proves the more precise inequality
\[
 S\le 2 I' -4p\log p+2 l\log(H/l^2)+p\log p_0 .                 \tag{313}
\]
Indeed \(\int A\,d\rho^2\le p_0^{1/4}\). Now \(-p\log p\le l\), and \(2l+l\log(H/l^2)\) is nondecreasing up to one, proving (312).


**PROVED given XVII.** In (251) we may now use simply
\[
                   S_k(r)\le 2 I_{k,h}^{\mathcal P}(r;1/4)
                                              +O_h(r^{-5}).         \tag{314}
\]
The chosen channel error and the \(O(r^3)\) log bound on \(H\) suffice by (312). Likewise \(S(r)\le2 I_{\rm germ}(r;1/4)\) in (252). The use of the directly observed information in (310) and the use of two simulated outputs here are different. In particular a pair of *extended* windows need not be obtained from the two central slices by separate local channels, as would be required to apply (311) in that direction.


### XXIV.4 · Changing the separation

**PROVED.** Let \(k_0\ge3\) equal time steps form a circle. Use the normalization of XX.3 with \(A\) now the normalized one-step kernel, \(\operatorname{Tr}A^{k_0}=1\), and \(\mu\) at one-step separation. Write \(f=d\mu/d\rho^2=A(x,y)A^{k_0-1}(x,y)\). With the same positivity and boundedness, putting \(p_i\) equal to the eigenvalues of \(A^{k_0}\), one has
\[
   S\le \frac{k_0 I+2\log p_0}{k_0-2},
   \qquad
   \sum_i p_i^{1-(1-2/k_0)z}
       \le p_0^{2z/k_0}
           \left(\int f^{1+z/(1-2z)}d\rho^2\right)^{1-2z}
                           \quad (0<z<1/2).                       \tag{315}
\]
Indeed repeat (309) with \(C=A^{k_0-2}\), still using the column of \(A\) as \(\phi\). The averaged projector on \(\psi\) is \(A^{k_0}\). The right hand side of the power comparison becomes \(\int A(x,y)^{2z} f^{1-z}d\rho^2\). Apply Hölder with exponents \(1/(2z)\) and \(1/(1-2z)\), and use \(\int A\le p_0^{1/k_0}\). Differentiate at zero as in (309). For Wilson let \(D\) be a multiple of \(k_0\). A small excess over one of this classical likelihood moment gives a small earlier trace \(N_{D[1-(1-2/k_0)z]}\), using real powers, with no bulk or Hilbert space dimension in the bound. Indeed divide by \(p_0^{1-(1-2/k_0)z}\) and use \(-\log p_0\le I\) as in (248) with the two complementary powers. A small moment excess implies small \(I\) by Jensen. Taking an approximate observation with an additive variation error straight into this argument would be unjustified. An arbitrarily small mass can have an arbitrarily large likelihood moment.

## Experiment XXV · pay for copying a cube in bits of information

**ARGUED.** Another way to avoid both the denominator in (257) and a rate assumption in (262) is to change the task at the *next* fold. The input then needed is the law on the **original** cube only. One can try to construct a distribution with prescribed local marginals and high entropy on the cover. Each local pattern earns the same log weight as before. A proof by this route could use another field first, for example an entropy extension theorem for periodic arrays. The arithmetic analogies are the common labels in E and A, the price of a subspace after restrictions in H, the ordered lifts in the long GRH argument, and the single determinant in the shorter one. No arithmetic result is needed. Information will still be in natural logarithms.

**PROVED below, scope.** There are two versions.

* On the **fine** Wilson lattice a concrete test uses only four ordinary mutual informations on successively sampled laws. This version has a converse. The new laws are constructed by resampling the old one, using no unknown partition ratios in the construction.
* On a **fixed physical grid with a fixed finite alphabet**, use the same four resamplings on the single ordinary unmarked symbol distribution. Small information in these experiments suffices with **no rate in the size**. Only logarithmically thick strips are needed. There is an equivalence if the trial on the cover is optimized, with a small tolerance on its local marginals. No assumption of reflection positivity, or even knowledge of the actual transfer on intermediate rectangular coarse tori, enters the sufficient estimate.

### XXV.1 · An entropy lemma on a circle

**PROVED.** On a unit-period circle of arrays choose two congruent opposite strips \(A,B\), and let \(C,D'\) be the ordered open pieces in between, so that a sample reads \(A,C,B,D'\) cyclically. Write \(M\) for its given law. Its copies have spacings as on the original circle. We will put a law \(M^+\) on a circle of twice the period. The two copies will be at their usual positions, but dependent. Use the following disintegrations of \(M\).

1. Draw \(B_1\). Draw \(A_1,A_2\) independently from the conditional given \(B_1\). Draw \(B_2\) from the conditional law of \(B_1\) given \(A_1,A_2\) in that experiment, freshly.
2. In the cyclic list \(A_1,B_1,A_2,B_2\) fill all four intervening pieces independently given the list. Use \(C\) given \(A,B\) in the forward gaps \(A_i,B_i\) and \(D'\) given \(B,A\) in the gaps \(B_i,A_{i+1}\), with indices taken cyclically.

Every neighboring pair \(A_i,B_j\) has the original law of \(A,B\), including with \(j=2\) by the last conditional draw in step 1. Every filled arc *including both its end strips* therefore has precisely its old marginal. In particular each local reading whose span in this direction fits inside the width of one strip has the desired law at its base position, in both copies. A small window meeting a gap and a strip fits the corresponding arc, and it cannot meet both gaps.

Use Shannon entropy \(H\) on finite alphabets or entropy relative to product reference measure for compact continuous variables with densities bounded above and below away from zero. These hypotheses are enough here, with bounds allowed to depend on the cutoff. The estimates also hold for a finite collection of columns with many internal coordinates. Then
\[
 \begin{split}
      2H(M)-H(M^+)
        &= I(B_1;A_1,A_2)-2 I(C;D'\mid A,B)\\
        &\le 2 I_M(A;B) .                                         \tag{316}
 \end{split}
\]
Indeed the entropy of the four cuts is
\(H(B)+2 H(A\mid B)+H(B_1\mid A_1,A_2)\).
The interiors contribute twice the sum of the two conditional entropies. This proves the identity. Conditional independence of \(A_1,A_2\) given \(B_1\) gives \(I(B_1;A_1,A_2)=2I_M(A;B)-I(A_1;A_2)\). These chain rules follow by splitting log densities, and the informations are nonnegative by Jensen. In particular the estimate works if \(M\) has hidden memory. Conditional tables at combinations of zero probability may be completed arbitrarily.

For a four-dimensional cube double in any fixed coordinate order, writing \(M_0=M,\ M_{j+1}=M_j^+\), \(I_j=I_{M_j}(A;B)\) in the next direction. Take the same strip positions modulo the original periods. The following estimates are directly observable in the initial probability law, in the sense of specified conditional sampling experiments:
\[
       16H(M_0)-H(M_4)\le
                 {\cal B}(M):=2\sum_{j=0}^3 2^{3-j} I_j .           \tag{317}
\]
This is (316) telescoped. Moreover every box of spans at most the strip widths has exactly its old marginal at each lift. To verify, restrict it at the last join to one filled arc, then at the preceding join and so on. The \(I_j\) for \(j>0\) are **not** just mutual informations on the original torus.

**PROVED, the direct fine test.** Take the product Haar reference and include at a site all four outgoing links, including temporal links. Use the true fine periodic law for \(M_0\) and strips at least two layers thick so every face weight fits. Let \(\rho_j\) be the true law of the rectangle after the first \(j\) doublings at the same coupling, and \(Z_j\) its mass. Then
\[
  0\le D_{\rm KL}(M_j\Vert\rho_j)
       =2^j H(M_0)-H(M_j)-
                   (2^j\log Z_0-\log Z_j).
                                                                    \tag{318}
\]
Indeed the expected log unnormalized densities agree locally and hence scale exactly by \(2^j\). Use
\(H(\rho_0)=\log Z_0-\mathbb E_{\rho_0}\log(\text{weight})\).
Strict positivity and compactness give the initial density bounds and they propagate for the finitely many operations. The bracket is nonnegative by the Wilson transfer in each direction. Thus
\[
                     0\le\Phi_2(D)\le{\cal B}(M).                  \tag{319}
\]
The same argument applies to any positive finite-range array weight for the **upper** bound, with no symmetry of the transfer required. In particular \({\cal B}<1/100\) suffices at the actual cutoff. In a continuous setting all the entropies in the *test* have already combined into relative entropies independent of the choice of reference.

**PROVED, necessity on passing sets.** Use fine strips of widths between two and \(D/8\), \(D\) even. On the passing sequence in XIV take the physical size \(r\) to infinity. The laws of the two strips under each \(\rho_j\) have product domination (254) with log price \(O(e^{-c r})\) in the cutoff limsup. The two intervening gaps are at least a fixed fraction of \(D\), even allowing a layer for a normal outgoing link. All transverse sizes are between \(D\) and \(2D\). Compare the vacuum-normalized traces to a smaller passing cube by per-site monotonicity exactly as after (201). For any trial law of finite relative entropy,
\[
        I_{M_j}(A;B)
           \le D_{\rm KL}(M_j\Vert\rho_j)+\log Q(\rho_j|_{A,B}).
                                                                    \tag{320}
\]
Indeed use any dominating product as trial reference for the strip entropy, then the likelihood bound and data processing for the marginal. Apply (318), (316) inductively, starting at zero relative entropy. This proves \(\limsup_k{\cal B}=O(e^{-c r})\) there. In particular the existence of arbitrarily large such integer \(r\)'s with \(\liminf_k{\cal B}<1/100\) is equivalent to S1b. Only the forward estimate in (319) is needed to test S1a. No SA premise occurs in that estimate.


### XXV.2 · A local extension inequality on ordinary symbols

**PROVED below, conditional on XVII.** Fix \(h\) and the alphabet of (223). Let \(n=rL^h\), \(r\) even, and use \(M=M_{k,h,n}\), the law of the **whole** array of ordinary symbols on the \(n\)-cube, from the true unmarked forward draw on the fine cube of side \(D=rL^k\). Group the four outgoing symbols at each site. Write \(\pi\) for reduction modulo \(n\). There is a constant \(B_h\), independent of \(r,k\), such that for sufficiently large \(r\) and all sufficiently late \(k\) at that \(r\), any probability \(V\) on symbols on the \(2n\)-cube satisfying
\[
  \left\|V|_{W}- M|_{\pi W}\right\|_1\le n^{-30}
   \quad\text{for each translated box }W
            \text{ of radius }\lceil B_h\log n\rceil                 \tag{321}
\]
obeys
\[
           \boxed{\displaystyle
              0\le\Phi_2(D)\le 16 H(M)-H(V)+o_h(1).}               \tag{322}
\]
The errors tend to zero as \(r\to\infty\), uniformly over these laws and cutoffs. All radii in (321) are in **symbol** units. Translated boxes can wrap. In particular (317) on just the symbols, starting with the original cube, gives
\[
               \Phi_2(D)\le{\cal B}(M)+o_h(1)                       \tag{323}
\]
with widths \(2\lceil B_h\log n\rceil+3\) in the four joins. These are experiments on ordinary finite probability tables of a *single* size, though their cost as algorithms could be formidable. They need no sampling at a different temperature.

**Proof, the residual information.** Treat the bit and radius of XVII.4 as an array \(Z\) of hidden discrete data, and denote the given symbol array by \(\xi\). We will use the true extended probability before long terms are discarded. The hidden variables are the site indicators of \(Y\) and the auxiliary radii \(l_y\). The internal links and labels have already been integrated in obtaining this joint probability. We can still use those variables in a proof about its marginals. At the base there is a sampling rule \(K_n\) from \(\xi\) to \(Z\) with
\[
 \begin{split}
    \|{\cal L}(\xi,Z)-M K_n\|_1&\le n^{-80},\\
    \text{each output uses only symbols and fresh coins within }&
                           C a,\qquad a=\lceil b_h\log n\rceil ,
 \end{split}                                                       \tag{324}
\]
for sufficiently large fixed \(b_h\), with independent coins at the different blocks below. \(M K_n\) includes its input. The rule repeats on the cover. In addition its conditional entropy given the input is a sum of expectations of bounded functions of inputs on boxes of radius \(C a\), one per block. A bound on such a function is the log size of that block's hidden alphabet. These conclusions are for this particular distribution, with no assumption of uniform dependence estimates for conditional probabilities at every possible input.

Partition each coordinate circle of the base into an even number of consecutive intervals of lengths between \(10a\) and \(20a\), possible for large \(n\) by choosing an even count and distributing the remainder. Give their Cartesian blocks colors by the four parities of the interval indices. Distinct blocks of one color are more than \(8a\) apart. Process the finitely many colors in a fixed order. For each block \(S\) of a color use the true conditional law of \(Z_S\) given the symbols within \(S^{+4a}\) and the previous colors' hidden data there. Sample independently for that color. Complete undefined entries with any fixed probability vector. Repeating these rules with their positions reduced modulo \(n\) defines a rule \(K_n^\uparrow\) on the cover. A chain of dependencies has at most the number of colors in it and travels at most \(24a\) per block. This proves the locality assertion. By the entropy chain rule and the within-color independent draws, the conditional entropy is the sum of the expected conditional table entropies, each depending after averaging the coins only on the claimed neighborhood. The statement holds for **arbitrary** input law, including on the cover.

To prove the error estimate, order even the blocks of a single color for the purpose of comparison. In the original joint law the desired replacement at one block drops conditioning on all farther symbols and earlier hidden data, including the whole earlier part of this color. Start a second sample conditionally independent of the first given their common local data. Its full marginal is again the original joint law, and its hidden values on the block have exactly the proposed distribution given the first sample. Use full records and links to perform the two-sample switch of XVII.3. The union graph has probability at most \(C_h n^4 e^{-c_h a}\) of any component of diameter exceeding \(a\), by the proof of (219) with two samples. This argument uses marginal laws for each sample. For the radii it is important here that they may be coupled by the prescribed common values. For any list of \(p\) prescribed large readings with thresholds \(l_i>R\) on the maximum of the two radii, sum over assignments of each reading to one of the samples. Within one sample, conditional on its full marked state the bounds multiply by (217) as refined in XVII.2. For lists with both supports and radii assigned, apply Cauchy–Schwarz to the two *events*, one for each sample. This takes square roots of both one-sample bounds, still allowing the path estimate by decreasing \(c_h\) and using sufficiently large \(h\). More explicitly each separated support site has cost at most \(2e^{-c_0X/2}\) summed over assignments, and every specified distinct large site costs at most \(2\sqrt C e^{-c l_i/2}\). No conditional independence of radii after matching is being asserted.

On success exchange on \(S\) and all components meeting it, as in XVII.3. The exchange with the requisite small margin is within \(S^{+4a}\), since \(R\) is bounded at fixed \(h\). Earlier colors' hidden values in that collar were prescribed equal, so the exchange keeps them fixed, including all prescribed radii. No earlier block of the current color is reached. All symbols of both samples stay fixed. As before (218) with the action included and the product reference are preserved. Conditioning on the common data imposes just discrete restrictions invariant under the switch. Thus the first sample's hidden values at \(S\) have been replaced by the second's, retaining the first sample's symbols and earlier hidden values, except at the indicated failure cost. This bounds the joint variation error for that block by twice the failure probability. Use the chain rule for sampling laws, replacing **last** blocks first, so the prefixes always have the original law. With at most \(n^4\) blocks, choosing \(b_h\) large gives (324).

**Proof, make the energy genuinely local.** Use the same \(a\) in XVII.4 on the base and cover, dropping every component of diameter greater than \(a\). Increase \(b_h\) as needed so the mass cost is at most \(n^{-80}\) in both. The common term of (68) has exponentially small log error in the pressure comparison. The remaining sum is a finite local model in \((\xi,Z)\), using the same allowed radii up to the common cutoff. When assigning its weights we use the same bounded defaults and zero convention as in XVII.4. Here are details that handle hard exclusions and arbitrarily small positive weights.

* First forbid single balls of diameter greater than \(a\), including global readings, locally by their specified radius. In testing other patterns treat these balls as absent. Starting at any ball, explore the intersecting component until either all its balls are included or there is a pair of sites at distance greater than \(a\). Until the first violation the entire current union is in the \(a\)-box about the starting center. Its possible next balls all lie in the \(4a\)-box. Thus all the tests are local. Give each allowed component its single weight at its least center in lexicographic order in the lifted box, with a fixed rule for ties. Short lifts are consistent and lexicographic order is unchanged by common translations. Include the added symbol boundary of XVII.4. In particular no test of winding around a long torus is needed. Every factor and exclusion so defined has reading radius \(C a\).
* Forbid positive component weights less than \(\exp(-n^6)\) as well. This has mass cost \(o(n^{-80})\) on either size. Indeed there are \(\exp(O_h(n^4\log n))\) assignments, all other factors together are at most \(\exp(C_h n^4)\) by (226), disjointness and the base bound, and the total before this extra deletion is at least \(\exp(-C'_h n^4)\) by (225). This cutoff uses the **base** \(n\) at both sizes. It avoids any positive lower bound on a fixed pattern in a sequence of tables.
* On the surviving configurations the log unnormalized density against counting measure is a sum \(U\) of at most a fixed multiple of the number of sites in local terms. Extend those terms boundedly to illegal inputs, for example by zero at a rejected local factor or failed exploration. Each absolute value is \(O_h(n^6)\), including the log base factors since the bins in use have positive probability in a fixed finite alphabet. The allowed configurations are recognized by taking all the local tests. All tests and terms repeat from base to cover, with the site correspondence modulo \(n\).

Write \(\mathcal Z_n,\mathcal Z_{2n}\) for the new masses. At the base \(M K_n\) is within \(O_h(n^{-80})\) in variation of the new Gibbs distribution. This follows by (324) and conditioning the true extended probability on survival. We have
\[
 \begin{split}
  \Phi_2(D)&=16\log\mathcal Z_n-\log\mathcal Z_{2n}+o_h(1),\\
  \log\mathcal Z_n&=H(M)+H_{M K_n}(Z\mid\xi)+
                                     {\mathbb E}_{M K_n} U+o_h(1).
 \end{split}                                                       \tag{325}
\]
Indeed the first line uses (225), and for the second use the equality for the normalized surviving law and continuity. The total energy bound is \(O_h(n^{10})\). For entropy on a finite space of cardinality \(N\) at variation \(\le 2e\) with \(e\le1/2\), a bound is \(-e\log e-(1-e)\log(1-e)+e\log N\). Couple using the common mass, and reveal the mismatch bit to bound each conditional entropy. Here \(\log N=O_h(n^4\log n)\).

**Proof, the trial on the cover.** Choose \(B_h\) large enough that all neighborhoods needed for one local test, term or conditional entropy, *including all dependencies of the block sampler*, fit (321). The coloring repeats because the interval counts were even. Use \(\widehat V=V K_n^\uparrow\), giving the same local expectations as at the base up to the sup norms times \(n^{-30}\) by (321). Its total expected \(U\) and conditional entropy therefore agree with sixteen times the corresponding base quantities up to \(o_h(1)\). Each local test fails with probability \(O_h(n^{-80})+n^{-30}\). Hence conditioning \(\widehat V\) on survival changes its law by \(O_h(n^{-26})\) in variation. The total energy and entropy bounds above make the two corresponding errors \(o_h(1)\). Use this conditional law as a trial distribution in the Gibbs inequality on the cover, obtained by nonnegativity of relative entropy. It gives
\[
 \log\mathcal Z_{2n}\ge
     H(V)+16 H_{M K_n}(Z\mid\xi)+16{\mathbb E}_{M K_n} U-o_h(1).
\]
Subtract this bound in (325). This proves (322). The exact local copying of XXV.1 proves (323). Neither estimate treats the hidden variables as free symbols or supposes that summing over them preserves a finite-range interaction.


### XXV.3 · What an optimal extension measures

**PROVED.** Maintain the hypotheses of (322), allowing an increase in the fixed \(B_h\). Put \(M'=M_{k,h,2n}\) at the **same cutoff**. If \(M'\) satisfies (321), then
\[
     \Phi_2(D)=16H(M)-H(M')+o_h(1)
       =16H(M)-\max_{V\ \rm satisfying\ (321)}H(V)+o_h(1).
                                                                    \tag{326}
\]
In particular the maximum is an ordinary finite concave optimization given just the one-cube probabilities. In the second equality use (322) and feasibility of \(M'\). The issue for the first equality is that the algorithm of (324) constructed at \(n\) might produce *too little* hidden entropy if used on \(2n\).

**Proof, local comparison across the two sizes.** Use the two **surviving** discrete Gibbs laws of (325). On any prescribed box \(E\) of radius at most \(C_1 a\) for fixed \(C_1\), including wrapped boxes centered at corresponding positions, the two joint marginals of \((\xi,Z)\) are within \(O_h(n^{-30})\) provided (321) holds with enough extra margin. Couple the symbol data on \(E^{+10a}\) by a maximal coupling. Failure costs \(O_h(n^{-30})\) by (321) and the deletion bounds. Given these two lists draw the full configurations, each from its respective conditional law. With the local data matched, interchange **all** hidden values on \(E\) and on the union graph components meeting \(E\), in a common lifted neighborhood. As always the graph uses the union of support and possibility sites, and the maximum of the two radii. Perform the switch only if every touched component stays inside \(E^{+3a}\). The decision is made locally by exploration since all individual balls in the surviving configurations have diameter at most \(a\). It is unchanged under the switch.

Every individual component at a touched site is wholly in a switched union component. In each matched symbol neighborhood a possibility site is the same in the two configurations, and the individual balls are exchanged with all the hidden data specifying them. Untouched components keep their data. A site in \(E\) without any graph ball at its center has only the default radius and empty support in both copies. Thus all the individual component checks, including the common lower weight cutoff, are preserved. The joint weight is preserved exactly by the lifted common pattern rule of XVII.4. This is a permutation of the discrete reference values. It also preserves the conditional sampling experiment since the symbols were left fixed and the chosen joint law, given the matched lists, is a product of the two conditional laws.

The probability of a touched component reaching the indicated margin is \(O_h(n^{-80})\) for the chosen sufficiently large \(b_h\). To see this use the same two-sample path count as in (324) in the lifted window. Each single-sample marginal is now the true law conditioned on survival, costing at most a factor two on its **whole** assigned event in that count. This holds unconditionally in the coupling, whether the match succeeds or fails. The two slightly different ambient tori therefore have the same path bound. Using a larger \(b_h\) for all the preceding constructions simultaneously is harmless. This proves the joint comparison since the swap replaces every hidden datum on \(E\).

Now use (325) at both sizes. The local energy sums agree to \(o_h(1)\) after scaling by the copy number, by the comparison just proved. Conditional hidden entropy in either surviving law is the sum of the entropies of the hidden blocks given the symbols and all preceding hidden blocks in the chosen order. Replacing each conditioning by that within \(S^{+4a}\) and earlier colors alone costs in total \(o_h(1)\). Indeed the one-block argument of (324) bounds in variation the change in the joint law with the entire prefix if that single conditional is replaced. Apply entropy continuity, first in the true extended law then on conditioning on survival. There are at most \((2n)^4\) blocks, the log size is \(O_h(n^4\log n)\), and the variation bounds can be taken \(O_h(n^{-80})\) per block. Use the repeated partition on the cover in this argument, which has the same separation and sizes. Each shortened conditional entropy is a difference of two local entropies and hence agrees across the volumes by the local comparison. The block errors of \(O_h(n^{-30})\) in variation are again more than adequate after summation. Finally replace the surviving symbol marginals by the true ones in entropy, at \(o_h(1)\) cost. This proves (326).

**PROVED, an equivalence without observing the cover.** Define
\[
 \mathcal E_{k,h}(r)
     =16H(M)-\max_{V\ \rm satisfying\ (321)} H(V)
\]
with value \(+\infty\) in case of infeasibility. The maximum is attained when feasible by compactness and continuity. Then
\[
 \text{S1b}\quad\Longleftrightarrow\quad
   \liminf_{r\to\infty,\ r\ {\rm even}}\,
          \liminf_{k\to\infty}\mathcal E_{k,h}(r)<1/100.           \tag{327}
\]
Equivalently the iterated lower limit is zero. Feasibility in fact follows from (317) at all large sizes. The numerical margin in (327) is a constant, not a rate. Sufficiency follows from (322) at one fixed sufficiently large \(r\) with infinitely many fine cutoffs and a strict margin. The lower limit is always nonnegative by (322).

For necessity, on the passing sequence all fine rectangles with periods between \(D\) and \(2D\) give almost the same marginal on each box of widths \(\le D/4\), with cutoff-limsup error \(O(e^{-c r})\), at corresponding positions. To verify, change one length at a time using it as time. On an observed arc of length \(l\le D/3\) use the identical Wilson path weight on both tori in vacuum units. For time length \(t\ge D\) replace the closing power \(P^{t-l}\) by its vacuum projection. With the path variables kept, the unnormalized variation error is at most
\[
             \sqrt{N_{2(t-l)}-1}\sqrt{N_{2l}}
\]
by Schwarz on the endpoints and positivity of the retained arc. We may pad to \(D/4\le l\le D/3\) so both traces use macroscopic times. The vacuum replacement has mass one and is common to the two lengths. The error and the normalizing log errors are \(O(e^{-cr})\) in the cutoff limsup by the same trace bound as in (320). The observation can include outgoing links by taking a margin. Translation chooses the position, and the transverse shape is unchanged during each comparison. This proves the assertion by at most four replacements.

The local forward drawing rules of VII.1 for the *unmarked* links have matching grids at corresponding positions and add at most \(C L^{k-h}\) in fine radius. This is a comparison of observations on the two end cubes only. No rectangular renormalization theorem is used. Consequently (321) holds for \(M'\) on the passing sequence eventually at each sufficiently large \(r\), since \(B_h\log n=o(n)\) and \(e^{-c r}=o_h(n^{-30})\). The convergence of \(\Phi_2\) to zero in the same double-limit sense follows as after (201). Apply (326). This proves necessity.

**ARGUED.** There are two different uses of (327). For a positive proof, give *any* high-entropy extension. For a failure witness, dualize local marginal matching. The small boxes are now the constraints, and the rest of the array can be chosen as favorably as possible. An entropy bound for every feasible extension would make an obstruction robust to all proposed choices of interpolation. The explicit repeated joins of (323) use little machinery, but the proof of necessity in (320) involved the signs on **fine rectangles**. A converse for those particular joins of the ordinary symbols does not follow from (327).


**CHECKED by this reader.** My first proposed filename for the XXIV–XXV arithmetic collided with that of VIII. The remote guard stopped the attempt before uploading or running it (`scratch/ExtensionArithmetic-name-collision.log`). I had already overwritten my VIII local scratch copy and log. I recovered the VIII source from my assigned Mini directory and replayed it under a fresh name. The first log is no longer available separately. The axiom lines reproduced in VIII from that log agree with the new replay, including `propext`. No source corpus was changed.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Recovery replay for VIII. Files `scratch/CircleArithmeticReplay.lean` and `scratch/CircleArithmeticReplay.log`. The remote and local SHA-256 agreed. Preflight reported 73% free and load averages 2.39 2.08 1.77. Command `~/.elan/bin/lean -j1 -M 4000 CircleArithmeticReplay.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.patchCounts' does not depend on any axioms
'R2456.measurePowers' does not depend on any axioms
'R2456.patchMargins' does not depend on any axioms
'R2456.halfProducts' depends on axioms: [propext]
```


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Elementary counts and exponent margins of XXIV–XXV. The information, locality and sampling arguments are by hand. Files `scratch/ExtensionArithmetic.lean` and `scratch/ExtensionArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 2.39 2.08 1.77. Command `~/.elan/bin/lean -j1 -M 4000 ExtensionArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.circleEntropies' does not depend on any axioms
'R2456.doubledCube' does not depend on any axioms
'R2456.extensionCounts' does not depend on any axioms
'R2456.extensionErrors' does not depend on any axioms
```


## Experiment XXVI · lifting through a change in geometry

**ARGUED.** The four trials in (323) refer to resampled laws and charge relative entropy. A stronger result would use only ability to distinguish probabilities, make it an equivalence even for these *particular* trials, and never require sampling from a changed geometry. There are two different changes of geometry in such an argument. One replaces two circles by their connected cover. The other changes what is observed on every slice. Moving in the first direction on observed data must remain close to moving in that direction on the true data, even after three earlier changes. I will use a local encoding with independent spare randomness to make the two operations agree in distribution to controlled error.

### XXVI.1 · A statement for two arrays, before any gauge theory

**PROVED.** The following sufficient hypotheses will be verified separately for the application. Index sites on a base \(n^4\) torus, with \(n\) even, and its four successive doublings as in XXV. A site may contain a large number of continuous or discrete entries. Write \(S\) for the source array, \(Y\) for a sitewise observation (a coordinate or a function of it). Assume the source laws \(\rho_j\) on the five shapes have densities given by the same product reference and local nonnegative weights of range at most \(l\), periodically lifted from the base. We mean by range that each weight reads a box of radius at most \(l\) about its anchor. References, rules, probabilities and alphabet sizes may depend on \(n\) and an additional cutoff. Assume \(1\le l,\ l=o(n)\). Write \(Z_j>0\) for the finite masses, and require only
\[
            Z_{j+1}\le Z_j^2 \quad(0\le j<4).
\]
The product references here may be taken to be probabilities. Standard Borel state spaces suffice.

On the base only, suppose we have a random encoder of range \(l\) with output \((Y,U)\). The random coins for its different \(U\) entries are independent given the source. A deterministic local decoder of range \(l\) from \((Y,U)\) recovers **all the source** with probability at least \(1-\epsilon\). Moreover
\[
              \|{\cal L}(Y,U)-{\cal L}(Y)\otimes\Pi_U\|_1
                                      \le\epsilon                   \tag{328}
\]
for a product probability \(\Pi_U\). Group any entries at the same site together. The maps, with arbitrary defaults outside their domains of interest, are everywhere defined and can be repeated unchanged by periodic lifting. The positions and order used in their construction may be fixed, independent of the data.

Let \(v\) be an integer, \(100l<v=o(n)\). The width constants just give room, and in the proof the widths used are \(v,2v\) and an intermediate width. Let \(M_0=\rho_0|_Y\), form \(M_{j+1}\) by (316)'s rule on the observations with strips of width \(v\), and let
\[
  d_j=\|{\cal L}_{M_j}(Y_{A^+},Y_{B^+})
       -{\cal L}_{M_j}(Y_{A^+})\otimes{\cal L}_{M_j}(Y_{B^+})\|_1
                        \quad (0\le j<4).                          \tag{329}
\]
Here \(A^+,B^+\) are the strips used at this step widened to \(2v\), as evenly on both sides as possible. Include the analogous variation at the displaced placement \(\lfloor n/4\rfloor\) as a second summand in \(d_j\) unless the current source law has that translation symmetry. The trial itself always uses just the first placement. Each doubled direction is one that has not yet been touched. There exists a size and dimension-of-state independent function \(\omega(t)\) tending to zero at zero such that for all sufficiently small \(t=\epsilon+\sum_j d_j\),
\[
  0\le 16\log Z_0-\log Z_4\le\omega(t),\qquad
       \max_{0\le j\le4}\|M_j-\rho_j|_Y\|_1\le\omega(t).             \tag{330}
\]
One may take a fixed constant times a positive power of \(t\). All our comparison estimates below are in mass of variation. The function can be chosen independently of \(l,v\) subject to the margins above and \(v/n\) sufficiently small.

### XXVI.2 · Three facts proving the assertion

**PROVED, fact one.** If at some stage every source marginal in a box of radius \(\lfloor n/10\rfloor\) differs by at most \(\delta\) from the base marginal at the reduced position, then the repeated encoder and decoder satisfy both assertions at that stage with error \(C(\epsilon+\delta)\). This does **not** require multiplying \(\delta\) by the number of sites.

First cover the torus by a bounded number of disjoint blocks \(E\) of side at most \(n/100\) and comparable to \(n/100\), with rounding. Failure of decoding anywhere in a block can be tested on its \(2l\)-enlargement with the local coins. This costs at most \(\epsilon+\delta\). Next put a wall of **source data** around \(E\), for example the closed annulus of sup distances between \(12l\) and \(24l\) from \(E\). Call these data \(W\). Let \(O\) consist of all other encoder outputs at distance at most \(30l\) from \(E\), **including \(Y_E\)**, but excluding \(U_E\). On the base
\[
     \|{\cal L}(U_E,O,W)-\Pi_E\otimes{\cal L}(O,W)\|_1
                                  \le C\epsilon,                  \tag{331}
\]
where \(\Pi_E\) is the corresponding part of \(\Pi_U\). In fact the wall can be decoded using \(O\) alone, up to the base failure probability. For a function of \(O\) use (328) and its marginal. Transfer (331) to the new geometry by local comparison at cost \(2\delta\).

Conditional on \(O,W\), \(U_E\) is independent of the remaining more distant outputs. To verify this without a positivity assumption on the factors, split the source product on the two sides of the wall conditional on its values. No term reaches across the wall. After the split each encoder entry uses at most one side as well as wall data. Its coins are separate. Thus the outputs split into two independent lists given \(W\). Wall-only observations can be assigned to either list. The list on the inner side is included in \(O,U_E\), and conditioning on the indicated parts of the lists preserves conditional independence of the remainders. These statements follow by product integration on almost every conditioning value. Consequently one can append all the distant outputs to (331) by a common kernel, then drop \(W\). This gives the estimate for \(U_E\) against *all* other entries and all \(Y\). Take marginals and telescope over the bounded number of blocks \(E\). This proves the claim. The wall uses the inverse as well as the forward radius. Simulating just the observation from the source gives no version of (331).

**PROVED, fact two.** Consider one doubling, and now cuts \(A_*,B_*\) in the **source** of width \(\lfloor3v/2\rfloor\), containing \(A,B\) and contained in \(A^+,B^+\) with more than \(l\) margin. If their joint law \(p\) differs by \(e\) from product, then
\[
 \begin{split}
 0&\le 2\log Z_j-\log Z_{j+1}\le C\sqrt e,\\
 {\cal L}_{\rho_{j+1}}(A_1^*,B_1^*,A_2^*,B_2^*)
       &= (\rho_{j,A_*}\otimes\rho_{j,B_*})^{\otimes2}
                                               +O_{\rm TV}(e^{1/4})
 \end{split}                                                       \tag{332}
\]
when \(e\) is sufficiently small. Also each intervening piece including its two end strips has the old source marginal to \(O_{\rm TV}(e^{1/4})\).

Write \(p(a,b)=K(a,b)L(b,a)/Z_j\) in product reference densities by integrating the two arcs separately. Attach each term supported wholly within a cut to the next arc in cyclic order. No term can see both open interiors. On the cover the density \(P\) of the four cuts is
\(K_{11}L_{12}K_{22}L_{21}/Z_{j+1}\),
where \(K_{ij}=K(a_i,b_j)\) and \(L_{ji}=L(b_j,a_i)\). Let \(P'\) interchange the two \(a\)'s. Thus
\[
               \sqrt{PP'}=\frac{Z_j^2}{Z_{j+1}}
                               \prod_{i,j=1}^2\sqrt{p(a_i,b_j)}.   \tag{333}
\]
The product on the right without its prefactor differs in \(L^1\) from the independent four-cut law by at most \(4\sqrt e\). Indeed replace one edge at a time. The changed square root has \(L^2\) norm of the difference at most \(\sqrt e\). The other edges have norm one. In a four-cycle the integral of the absolute product is at most the product of these norms by Schwarz grouping opposite edges. Integrate (333) and use that the left integral is at most one and the prefactor at least one. This proves the log bound, and the affinity on the left is at least \(1-4\sqrt e\). Thus \(\|P-\sqrt{PP'}\|_1\le\sqrt{8\sqrt e}\) by Schwarz. This proves the second line. Conditional on adjoining cuts each piece on the cover has the same normalized kernel as on the base of this join where the pair has positive density there. Even if the reverse arc had zero weight, the total error of those exceptional pairs is bounded by the cut comparison. This proves the marginal assertion. Any small box of radius \(\lfloor n/10\rfloor\) also has the old marginal to this precision if it fits in such a piece. For a box crossing a cut, condition instead on the cuts and sample the two neighboring interiors as follows.

**PROVED, completing the small-box assertion.** A box need not fit an arc. The following extra device avoids a possible error here. On a short torus both interiors are independent given the two cuts. On the long torus they see *different copies* of the opposite cut. To compare a box meeting an end, one needs to rule out dependence of the near parts on the opposite cut after conditioning on the common one. One way, used below, is to **test (329) also at a second placement** displaced by \(\lfloor n/4\rfloor\) in the joining direction. Then each box fits an arc in at least one placement, since its span is at most \(n/5+1\), and (332) applies twice. When the old **source** law is invariant under this translation, the second source estimate is automatic and no additional measurement is needed. Accordingly in the abstract assertion (330) assume this translation symmetry in the joining direction at each stage, or include the second measurement in \(d_j\). In the application one can choose \(4\mid n\) and a displacement divisible by the period of the source rules. For periods dividing \(n\) with an available displacement \(n/4+O(1)\), the same proof works.


**PROVED, fact three.** Suppose the source on a circle with either two or four cuts of width \(v\) has the encoding and decoding properties at error \(b\). Conditional on the observed cuts, the interior *observations* can be sampled independently using only their two adjacent observed cuts with an error \(O(b)\) in joint variation. One can use the **actual** conditional distribution of each corresponding observed interior given its adjacent observations.

Indeed keep a narrower source wall of width \(4l+1\) in the center of each cut. Given the observed cuts and the source walls the observed interiors are independent. Each has a kernel depending only on the adjacent observed cuts and their walls. This follows by the same product integration as for (331), since the observed entries are sitewise. Observations in the two halves of any cut lie on the corresponding sides of its central wall or on the wall itself. By decoding, the joint distribution of the walls and the **entire** observation differs by \(O(b)\) from appending to that observation independent simulated walls, each using just the corresponding observed cut and independent product coins. This follows by coupling exact decoding first and then using (328). In the latter experiment the walls give no further information given the cuts.

Here are details about sharing a wall. The integrated variation of the conditional law of the observed interiors given all cuts and walls from their law given cuts alone is \(O(b)\). In fact replace the wall kernel by the indicated cut-only simulator, then change the cut-wall marginal back, using the triangle inequality. Thus for each interior its conditional kernel with the walls is within that mean error of its conditional law given all cuts. Averaging just this interior kernel against the simulated walls costs another \(O(b)\) by the wall-marginal comparison. The resulting kernel sees only the two adjacent cuts. It differs in integrated variation by \(O(b)\) also from the actual kernel given those two cuts, by averaging once more over the other cuts. Use the product conditionally on all walls and cuts and telescope the changes of the at most four kernels. This proves the assertion. Simply integrating a product against the shared walls without this estimate could preserve a spurious correlation.

**PROVED, combination.** Start with the base encoder. Suppose the local comparisons in fact one and the variation errors in (330) up to stage \(j\) are at most \(u\), initially zero. Under \(\rho_j\) the observed widened cuts have variation from product at most \(d_j+3u\). Decode the intermediate source cuts from those widened cuts and independent randomness using fact one. Their variation from product is at most \(C(\epsilon+u)+d_j\), by contraction and adjusting the marginals. For the displaced cuts use the second measurement or symmetry as stipulated above. Thus fact two gives the next log estimate and all new local comparisons to the original base with error \(O(u+(\epsilon+u+d_j)^{1/4})\), comparing also to the preceding stage. Apply fact one to the new source.

It remains to identify the next trial. The observed cuts on the long circle are close to four independent draws by (332). They are also close to the cut law of (316) used at \(M_j\). To see this last point, \(A_1,B_1,A_2\) in (316) are within \(2d_j\) of the corresponding product by replacing the two conditionals. Adding \(B_2\) costs \(O(d_j)\) more since the just obtained triple controls the integrated distance of its conditional law given the two \(A\)'s from the marginal. Marginal changes from \(M_j\) to \(\rho_j|_Y\) cost \(O(u)\). Finally the joint law of each observed interior with its adjacent cuts on the cover is close to the input \(M_j\) marginal by (332) and the guard between the two widths. For two joint probabilities differing by \(a\), the conditional kernels differ by at most \(2a\) after integration against the first marginal, by adding and subtracting the second kernel with that first marginal. Apply this to each arc. Now use fact three on the cover and the trial's explicit independent filling. This proves the same order of bound on \(\|M_{j+1}-\rho_{j+1}|_Y\|_1\). Iterate four times and telescope the log bounds with multiplicities. This proves (330). The exponents in this proof are deliberately loose.


### XXVI.3 · One step including the raw variables

**ARGUED.** For the application the source will be the fine field plus *all actual random draw outcomes* up to the stop. We need to go back and forth between the raw variables and the variables in the conditional sampler. The gauge-averaged observation identity (137) is insufficient here. The remedy is to use a fixed occupied family before the last integration in the case calculation. Throughout XXVI the SA inputs are at the revision in VI.1, cited by file stem and lines in the same convention.

**CITED.** Include the following unrefereed statements as hypotheses in addition to those of XVII, with the same joint choice before taking the roots. `CasesOfAGroundAreFamilies` 7–21, `InnerIntegralOfAFamily` 8–21 and `GaugeOfACase` 10–20 have the required eventual floor form. Use also `ImageStateIsAGas` 11–25, `FamiliesOfSpins` 12–69, 88–136, `ZonesOfAFamily` 17–47, 58–89, 116–213, 443–448 and the retained zone in `InnerIntegralOfAFamilyProof` 275–318. These are intermediate statements, not additional conditions on a family at the end of the run. They can be included with the rate ceilings and floors of X.2 as in VI.1. In particular \(64L\le R\) for the steps in use by taking \(h\) large. For the frame norm use the same `FrameNearMinimizer` hypothesis as in X.2, with the specialization `ImageStateKeepsTheGaugeProof` 237–262. All references to “given” below are to almost-everywhere conditional laws.

**PROVED given these inputs.** At a live upper ground \(G\) at a step as in X.2, the entire reverse draw of the marked lower state, bad bonds and base choices has the following coordinates, with deterministic recovery in both directions almost surely.

* The gas spins and then the chart coordinates \(\eta\) of (136), with exactly the laws there.
* Independent Haar values for the axial tree bonds of the free blocks, conditional on the preceding data. These blocks are the ones off the retained zone and off all occupied cores.

The forward state process is Markov with the extra step outcomes, by `StatesAlongTheChain` 57–104. For a single reverse step `MeansGivenAStateAreMeansOverItsCases` 10–31 actually allows all the outcome entries in this assertion. Its value is the normalized case integral of `ResponseOfAStep` 25–55 with the upper links and state fixed, so it gives their joint conditional law by the same reasoning as in X.2.

First classify the case by its uniquely determined separated family \(\Gamma\), using `CasesOfAGroundAreFamilies`. The bad bonds are exactly the recorded ones and the first parts of the family supports. The lower label sites are exactly the recorded ones and the second parts. These supports are recovered by \(10R\)-connectivity on the remaining bad origins and label sites, by `FreeClassesOfAStep` 10–26 and `GasOfASetting` 93–104, 160–163. The remaining origins and sites are separated from the recorded ones by the anchor condition. Each \(i\) in the family specifies its own core, disjoint from the others and from the recorded zone. Read \(c_i\) from the raw links with both ends over that core, labels at that support's label sites and base offsets of its blocks. These are exactly the three entries of the family state in `GasOfASetting` 102–106. The prescribed family bases use those offsets and use the ground bases elsewhere, i.e. the stored choices on the retained zone and centers on free blocks.

Here is why restricting to those prescribed bases costs nothing. In the nonnegative raw case sum retain only those choices for the moment. Integrate first with the core links fixed, as in `InnerIntegralOfAFamily` 12–21. The raw reference then has dummy independent Haar integrals of mass one at the overwritten links. Indeed the cores are disjoint, no such link is recorded, and the remaining free label variables are exactly the labels on these supports by `ZonesOfAFamily` 299–317, 443–448. The base sums on the cores count their offset choices once each, by the injectivity and enclosing-cell formulas there at 368–385, 416–435. Thus the outer integration over the \(c_i\)'s is the product of support state references, including counting the offsets. The fixed-family identity with the test one gives on the right the flat and coarse factors of `ImageStateIsAGas` 18–21, the product of allowed activities, and the chart integral. Integrating and summing the separated families is exactly the gas partition function times those factors. To see this expand the product spin reference of `GasOfASetting` 189–225 by vacant or occupied entry, noting that the indicator sets incompatible families to zero and the occupied measure includes the allowed activity. This equals the **whole** case mass by `ImageStateIsAGas`. It is finite and positive. Every discarded contribution was nonnegative, proving the assertion about bases.

In the same fixed-family identity keep a test of the coordinates of the free bonds. On a raw field take the axial product at each endpoint, conjugating the link by its two path products, and remove the prescribed upper link on the right on a crossing bond. Use any bounded nonnegative measurable test of the resulting array. It is invariant under all required changes of gauge, since the path origins at the block centers are fixed, as required by `ImageAtAGroundIsTheSumOverTheGas` 16–28. On the chart fields the array is exactly
\(\exp(\operatorname{frame}_b+\eta_b)\),
by `SettingsOfAStep` 41–61, `CutsLumpsBasesAndContours` 112–117 and `TreesOfABlock` 544–584. Free entries are not on the tree, so the axial paths are unchanged by chart insertion. The frame norm is at most one by the cited bound on marked chart bonds, and \(|\eta_b|\le\sigma/64\). On this ball the exponential is injective by the formula in real and imaginary parts. Thus these tests recover the actual joint law of \(\eta\). In this reasoning one may multiply **after** the fixed-family identity by any nonnegative function of \(c\). We have not assumed that a reading of the raw tree fields inside an occupied core is invariant under the gauges of a case test. This gives the full assertion for \((\Gamma,c,\eta)\).

Finally the raw links still to specify are exactly those on the axial trees of the free blocks and the free chart links. This is `FreeBondsInCoordinates` 13–37 and `ZonesOfAFamily` 116–154. At fixed \(c\) the density against these Haar variables is invariant under block gauges equal to identity off the free blocks and at their centers. Indeed `InnerIntegralOfAFamilyProof` 306–314 splits the density into the rest and cutoff factors. Use `GaugeOfACase` with test one on the rest. The cutoff factors depend just on the axial readings, unchanged. Product Haar is invariant. The axial readings and the tree values determine the remaining links by multiplication. On each free block arbitrary tree values can be changed to any others by propagating a gauge from the center along the tree. Averaging over independent Haar gauges at the noncentral vertices produces independent Haar tree values, by ordering vertices outward and using left and right invariance at each newly reached vertex. The other coordinates stay fixed under this operation. This proves the stated conditional law and gives the inverse map on the **unaltered** raw sample.


### XXVI.4 · A pair of local maps for Wilson blocking

**PROVED below given the stated SA inputs.** Under XXVI.3, XVII and the preceding hypotheses used there, fix \(h\) sufficiently large and \(\mathcal P\) as in (223). Put \(n=rL^h\) with \(r\) even and \(D=rL^k\). At all large \(r\) and late \(k\) the source below and its ordinary symbols \(\xi\) satisfy the hypotheses of (328), with
\[
          l=\lceil C_{h,p}\log n\rceil,\qquad
          \epsilon\le n^{-p},\qquad p>0\text{ any fixed number}.  \tag{334}
\]
The maps are measurable. The assertion does not bound their computational cost or assert continuity with respect to the data.

**Proof, which probability to lift.** Use as source \(S\) the fine field, followed by exactly the raw outcomes of `StatesAlongTheChain` 57–76, 82–104. Thus its entries at one step are the bases as offsets, the upper links and the bad-bond indicators. In particular a bad indicator off the marked list is zero. The bad set enlarged for a *setting* in `GasOfASetting` 154–155 is different. Do **not** include auxiliary radii or the derived supports or labels in the source. Group everything at the final parent site of its origin, by successive centered blocks, taking a base at its block. The ordinary symbols of the last field, grouped by origin, are sitewise observations \(Y=\xi\). Use \(Y_j\) as before with a subscript for level supports.

The fine Wilson weights and the conditional draw weights of VII.1, X.2 are local factors against product reference. In particular `StatesOfAStep` 12–17 and 26–31, `CutsLumpsBasesAndContours` 112–117 and `FrameReadsItsBox` 9–18 give a radius \(C(R_j+1)\) in upper sites for the additional bad-indicator draw. Use the local normalized rules including fallback in VII.1 and the measurable local probability versions described in XIII.3, restricting to \([0,1]\) off the law if necessary. These implement the true raw sample on the cube. If counting measures are normalized to probabilities, include their cardinality factors in the corresponding local densities. At step \(j<t=k-h\), put \(i=t-j-1,\ m=nL^i\) and \(X=X_j\). Parent projection reduces distances with bounded rounding cost at each stage, and
\[
       X\asymp h+i+1,\qquad
       \sum_{i\ge0}L^{-i}\big(1+(h+i+1)^{1/100}\big)<\infty .
\]
Thus the local factor radii in final sites are bounded in terms of \(h\). Use the same rules repeated on each successive cover. All the added conditional draws have mass one for every input by construction. The normalizers are precisely the **fine Wilson** masses on the five shapes. The required inequalities of XXVI.1 follow from the nonnegative transfer spectrum, since \(\sum\lambda^{2D}\le(\sum\lambda^D)^2\) in the direction being doubled. Neither a marked density nor any renormalization theorem on a nonsquare torus is needed.

**Proof, coordinates and scales.** We construct local conditional sampling rules on the original cube. They will also give a local randomized map *from* the sample. In addition to \(\xi\), use the following ordered list of variables.
   
1. Take the whole marked state at the stop, including the exact unmarked links in their bins.
2. In reverse order of the steps, take the three lists of XXVI.3, namely the gas spins, the chart coordinates and the axial tree values. After each step reconstruct the next lower state and the raw outcomes of that step.

By the Markov property and XXVI.3 these variables can be read deterministically from the source and permit deterministic recovery of the source, almost surely, for now without any locality restriction. At each step fix the integer scale
\[
                    a_i=\lceil B\log(n)L^{i/2}\rceil .              \tag{335}
\]
Use \(a_0\) also in list 1. We use the color construction in (324), on each respective \(m\)-grid with scale \(a_i\), separately for each list. Each block has linear sizes between \(10a_i\) and \(20a_i\). A shortened conditional uses the earlier lists relevant at that stage, and earlier colors in its list, restricted to the \(4a_i\) collar including the block. Two different blocks of the current color are separated by more than \(8a_i\). Give a variable at a lower bond the location of the parent of its origin. For spins use one slot at a distinguished core site per possible support, with vacant placeholders for absent or unavailable spins. The list of candidates is fixed by geometry, including both the bad bonds and the label sites of each possible support. It can be enormous. Use a common order on sites for choosing the distinguished member of a core. Give nonfree chart coordinates and unused tree values fixed absent symbols. Thus the positions and color schedules never depend on the random outcomes.

For all \(i\), \(a_i/m=o(1)\) and \(R_j/a_i=o(1)\) uniformly as \(n\to\infty\). Each error below is bounded, per list, by
\[
                 C_h(mX)^{C_h} e^{-c_h a_i}.                       \tag{336}
\]
Here and below a power of \(m\) may include the number of sites or blocks, **never** the number of candidate spins or of values of labels. For the top take \(m=n,\ X=X_t\). The sum of the bounds can be made \(o(n^{-p})\) by choosing \(B\) large, since \(\log(mX)\le C_h(\log n+1+i)\) and \(L>1\). These are bounds in variation, with no factor for the information content of one site.

**Proof, list 1.** Use the shortened conditional distribution of the whole marked data on a block, given the nearby \(\xi\) and earlier marked blocks as above. This has (336) by the proof of (324), with two clarifications.

* To compare to the full prefix draw two copies conditional on their common shortened data. In the proof include the auxiliary radii from XVII.2 in both copies, without prescribing them in the prefix. The path bound there still applies by the two-event Schwarz argument in (324), since each full marginal is the true one. On success switch all links, support and label entries and auxiliary choices on the block and on all components meeting it. The switched set misses the earlier part of the current color. All earlier marked data within reach of the switch were prescribed equal, including the links, so both prefixes of earlier marked blocks stay fixed. All symbols stay fixed as in XVII.3.
* Prescribing earlier continuous data requires an actual conditional argument. Use the product reference of (218), with a disjoint union at each site for absence or presence of the label, and Haar restricted by the given bins. This reference is sigma-finite. Fix symbols and earlier prescribed entries, and use the density with those arguments fixed against the remaining product reference. Fubini gives the conditional laws in this form for almost every prescribed value with positive finite marginal density. The product of the two such densities is preserved by the switch, including its two normalizations. At prescribed slots it acts as the identity on fixed values. At free slots it permutes equal references piecewise as in XVII.3. Radii are counted variables even on prescribed sites. One can condition in this argument on the symbols of both full samples, with the two sets of bins agreeing on the collar. Null exceptions in a density identity can be discarded by first using the original marginal of each copy and then the piecewise product permutation on the remaining variables. Equivalently define the densities by the explicit versions of (218) including the local functions on their entire domains, with zero on excluded configurations. The switch checks the factors on these versions.

As in (324) this controls the variation of the joint law with the full prefix when one block conditional is shortened. Sum over at most \(n^4\) blocks, using exact prefixes in the comparison. This proves (336) for list 1.


**Proof, the spins.** At a step let \(a=a_i,\ l'=\lfloor a/1000\rfloor\). At each true upper state \(v\) first replace the gas law by its conditioning on no occupied core of diameter greater than \(l'\). This costs at most \(2m^4 e^{-bX-2a_*l'}\) by (139), with \(a_*=T.{\rm rt}\) and \(b=8T.{\rm gasRate}\). The long slots are fixed vacant in the comparison. In all the shortened rules at this step take conditional distributions in the experiment with the *true* \(v\)-marginal and this truncated one-step law. The rules can ignore all earlier levels above \(v\). For arbitrary inputs give undefined values fixed measurable defaults in the space of entries of their block.

For a block \(S_0\), shorten the conditioning on \(v\) and on earlier spin blocks. Take two possible full prefixes agreeing on the shortened data. In the region within \(3a/4\) of \(S_0\) all short slots correspond, with identical support records and references for the actual gas coordinates, by the shared-gas assertion in X.3. Within this pairing region all prescribed earlier spins have identical values. Almost surely the conditional laws of the remaining spins are the same specifications with the prescribed values held fixed. In fact the configuration density is the product reference times the compatible weight. Condition on the sublist by integration. The single-site kernels on the remaining coordinates are unchanged functions of the full exterior. This uses the conditional law under the truncated experiment. Equivalently use the specification in `ColumnsOfTheGas` 18–20 for the long slots held vacant, then disintegrate. The pointwise bounds in that file at 21–23 and 27–35 apply to admissible exteriors even when **occupied** slots have been prescribed.

Run the comparison leading to (216) with \(w=a\) and \(l=l'\), pairing only remaining indices. The prescribed nearby values never need erasing. In the estimate (140) after erasing mismatched nearby unprescribed spins, all short cores intersecting the comparison boxes agree, including any prescribed ones. Thus compatibility for an insertion and the activity ratio bound hold as there. Different remote prescriptions are allowed by the same density locality. The weighted columns on the free sublist are bounded by the full columns by nonnegativity. At the pairing boundary the estimate \(2z_{i'}\) applies on updating each remaining spin. The time-average proof in XVI.1 now gives
\[
     \Pr(\text{some mismatch of spins centered on }S_0)
                              \le C(mX)^C e^{-c a}
\]
up to arbitrarily small extra error. Indeed sum (216)'s conclusion over sites of \(S_0\) and use (139) for the source and boundary terms as there. If there are no unprescribed paired spins the conclusion holds directly. The same proof covers vacant placeholders because at all paired sites availability of each short slot is the same. There is no sum of the error bound over all prescriptions. Average the pair comparison over the two full prefixes conditional on the shared local one, and then over that local prefix. This bounds the integrated variation for replacing the conditional by its shortening. Summing over blocks gives (336).

**Proof, chart and tree.** Now the full prefix at the step consists of \(v\), the spins and earlier chart blocks. For two prefixes agreeing in the indicated collar the chart settings agree within distance \(a\) of \(S_0\). Indeed the only occupied cores have diameter \(\le l'\), and each site of an occupied support lies over its own core. The recipe `GasOfASetting` 141–157 and the local frame rule give the agreement of `DensitiesOfASetting` 60–82 on the smaller boxes used in X.3. The earlier chart coordinates there also coincide. Apply the continuous comparison at the end of X.3 on the **unprescribed** coordinates, with \(w=a\), using only one target block and one copy. More explicitly, fixed coordinates are almost surely in the open cutoff balls by absolute continuity. Restrict the smooth potentials to their values and use the principal submatrices of the second derivative kernels. The floor, standing constraint, gradient and row bounds remain true by restriction and nonnegativity. The cutoffs on the other coordinates do not change. For the common-coordinate comparison extend by zero in the *remaining* coordinates, then insert the prescribed ones. On each agreed inner neighborhood these two full arrays still agree, so `GradientsOfTwoSettings` 13–31 applies with the same radius as in X.3 and the same exponentially small gradient difference. It allows arbitrary agreeing arrays in the balls. Missing indices in `TwoLawsOnACommonPart` 7–31 are counted in the remaining lists only. Outside the common region they are again far, and the same weighted row estimate applies. The test can use every new coordinate over \(S_0\) at once. Thus the integrated shortening error after summing the blocks satisfies (336).

The tree variables have independent Haar laws in the used slots by XXVI.3. Which slots to use is determined locally from the upper records and occupied short spins, with unused entries set to the absent symbol. There is no shortening cost. At all three stages, taking true local conditional probabilities as the rules just amounts to selecting Borel probability kernels of a fixed law on standard Borel spaces. We do not require an algorithm for evaluating them.

**Proof, locality in both directions.** From the prefix sampled in reverse, reconstruct the raw outcomes and lower marked state. Use the records, the small cores with their spin values, the free tree values and the chart formula of XXVI.3. The block trees give the two endpoint gauges even on links crossing into a core or retained block, using the stored internal links there. The upper field and the frame use their actual bounded neighborhoods. This reads radius \(O(a_i)\) in the \(m\)-grid at the step. Short-slot indexing needs only the distinguished member of a short core to find all its data. On malformed inputs ignore long slots, pad missing data, and use local defaults for inconsistent or overlapping specifications at the site in question. No validity test of the whole array, or even a test of the whole ground for admitting a spin, is part of this reconstruction. The instructions on correct data use just the displayed link, support, base and label formulas.

Conversely, to recover these lists *from* the raw sample, first compute the actual supports and labels moving upward. At the bottom the initial support is determined by the hot set and its prescribed neighborhood, with the constant initial label (`StatesAlongTheChain` 82–104 and the initial expansion of XII.1). Use the local restriction of the recursion in XIII.3. Its proof shows that all the witnesses to a stored block or its padding have parents in one \(R_{j+1}\)-component of \(Y_{j+1}\), allowing a bounded margin for neighboring stored links. Except with probability (336), all these components have diameter at most \(a_i\). This follows from (177) at the upper level by the path count of XIII.3 with this diameter, retaining the polynomial prefactor in the side. Indeed the bound before absorbing it is \(C m^4\exp(-c X_{j+1}a_i/R_{j+1})\). Thus restricting the witness search to the indicated neighborhoods loses no true witness and cannot create new ones. After this computation, at each step the residual bad origins and sites of XXVI.3 are read off, and a short support is recognized by checking the connected component and its boundary. Each such core, its labels, links, bases, and the subtraction of the frame after axial reading all use radius \(O(a_i)\) in parent sites. Long occupied cores are again exceptional at the summed cost (336). In this direction one can test each short-support slot by its own neighborhood, setting long slots vacant. Localized rules use padded data on failure. They agree with the deterministic extraction on the simultaneous good event.

Use the color order of (324) at each list. A path of dependencies within a list passes through at most one block per color. In particular the earlier part of a single color need never be read in the shortened rules. Reading a whole block and its collar, going to the next variable list, and doing the deterministic field calculations therefore adds at most \(C a_i\) at that step in either direction. Assign the randomness or encoded value of each block to a fixed site in it and then its final parent. Passing between steps or back to the stop costs in final-grid radius at most
\[
             C\sum_{i\ge0}(a_i+1)L^{-i}=O_{h,p}(\log n).
\]
This also covers the extraction path going up to compute labels and then reading earlier extracted variables to apply a local conditional. Each part uses the indicated sum, with only a bounded number of such parts. The constants can include a complete \(L\)-block. In particular deterministic maps computed by these rules can be applied on the other shapes by periodic repetition of local functions.

**Proof, simultaneous sampling error.** Begin with the actual law of \(\xi\) and generate the lists by their shortened rules and the local deterministic reconstructions. Their **whole joint law** differs by \(o(n^{-p})\) from the true inverse lists with \(\xi\). To see this, compare list 1 by its integrated prefix estimate. At a true \(v\), one step first incurs the probability cost of truncation. For the truncated step, averaged over the true \(v\), telescope its block replacements using the original truncated prefixes. This gives the asserted error summed over the step's lists. Couple sequentially until the first discrepancy, declaring a true long occupied core a failure there. Prior to failure the locally reconstructed \(v\) is exact. The mass of the paths reaching the step without failure, projected to \(v\), is dominated by its true marginal. Thus the probability of first failure is bounded by the integrated estimate for that step, even though conditioning on no previous failure could change its law. Sum (336). This avoids charging a rare top error separately at every one of an unbounded number of lower steps.


**Proof, independent spare randomness.** For each shortened conditional law \(Q\) on a block, embed its value space by a fixed Borel isomorphism with a Borel subset of \([0,1]\). Use the same embedding at that position for every prefix, including the unused entries. Write \(F\) for the distribution function under \(Q\). For value \(z\) in the embedding and one fresh uniform \(w\), output
\[
                       U=F(z-)+w(F(z)-F(z-)).                    \tag{337}
\]
Decode by the generalized inverse \(\inf\{z:F(z)\ge U\}\), inverting the embedding with a default off its image. These are Borel maps, using rational levels and one-sided limits. If \(z\) has distribution \(Q\), \(U\) is uniform and the inverse recovers \(z\) almost surely. Indeed for any threshold the mass below its quantile contributes the left limit and the atom there contributes the fraction needed to reach that threshold. At a continuity point recovery can fail only on an interval of constancy of \(F\) or an endpoint of such an interval carrying no atom. The union of these exceptions is null by using the countably many open gaps of the support and their endpoints. At atoms the assertion follows also by the uniform draw in the jump interval.

Apply (337) in the shortened sampling law, including at deterministic entries. Conditional on \(\xi\) all outputs are independent uniforms by successive conditioning, and the decoder using \(\xi\) and those uniforms recovers the whole sampled list almost surely. The encoding needs only the actual variables entering the short conditional and a fresh coin per block. It never needs a uniform from an earlier block. In applying this to true lists use the local reconstruction of earlier data when evaluating those same kernels. By the simultaneous sampling bound, the joint law with the uniforms, and hence the recovery probability, change by \(o(n^{-p})\). Finally use the localized extraction from the raw sample, paying the summed exceptional events already bounded. With true short lists and successful extraction, deterministic reconstruction returns exactly \(S\). All encoder coins are independent conditional on \(S\). This proves (328) and (334).

**ARGUED.** This construction has a converse use absent from a conditional sampler alone. Every site of the new array contains symbols and independent uniforms. The uniforms can be stripped from the observation when bounding dependence, while a surrounding wall of **raw data** can be reconstructed from them. Both directions apply at the original law. The passage to the other shapes used (331), without assuming the same conditional sampling theorem there.


### XXVI.5 · Four explicit variations, with no rate

**PROVED given the SA inputs above.** Use (334), for example with \(p=2\). Fix any sufficiently large constant \(C_h^*\) and take \(v=\lceil C_h^*\log n\rceil\), with \(v>100l\). Use the trials of (316) on the **ordinary finite symbols** of the single cube, with strips of width \(v\), and measure (329) on width \(2v\), including both placements for definiteness. Put \(\mathcal T_{k,h}(r)=\sum_{j=0}^3 d_j\). Then
\[
   \boxed{\quad\text{S1b}\quad\Longleftrightarrow\quad
            \liminf_{r\to\infty,\ r\ {\rm even}}\,
              \liminf_{k\to\infty}\mathcal T_{k,h}(r)=0 .\quad}   \tag{338}
\]
One can require just a sufficiently small **constant** in place of convergence to zero, or on the necessary side one gets a power rate on a common passing set of cutoffs. There is no auxiliary shape law or optimized extension in the *test*. The probabilities \(M_j\) after the first step are specified by the input \(M_0\), including the prescriptions at zero-probability combinations in XXV.1, which do not affect the output law. The same test works if the widened measurements also include larger nested strips up to, say, width \(n/8\). This last assertion follows by marginalization for sufficiency, and the argument below for necessity.

**Proof.** The assertion (330) gives sufficiency, including the constant version by first fixing a strict margin below \(1/100\) for the log bound, then choosing a single large \(r\) and taking infinitely many \(k\). Every direction there was doubled once, so the log bound is precisely for \(\Phi_2(D)\).

For necessity, on a passing set use (254) on each of the **true** rectangles with the periodic lift of the raw draw rules. Indeed each strip of the entire source is obtained from a fine strip with at most \(C_h L^{k-h}\) additional width and independent local draws. This follows by composing the forward step radii, using the summability at the start of XXVI.4. The two enlarged strips still leave gaps bounded below by a fixed fraction of \(D\), in any of the placements. Thus under each true source law the observed pair differs from product by \(O(e^{-c r})\) in cutoff limsup, by the argument of (320) and the product-domination estimate following (259).

Use now the induction in the proof of (330). At stage zero the trial is exact. At any later stage at which the error of the trial from the observed true law is \(u\), the measured variation at either placement is at most the true bound plus \(3u\), by the triangle inequality and marginalization. In the induction this gives the same positive-power error control for the next stage and for its local comparisons. There are only four stages. With (334) we obtain a bound \(O_h(r^{-c'})\) on \(\limsup_k\mathcal T_{k,h}(r)\) on this set for some \(c'>0\). This proves necessity. One can use any prescribed \(p\) when initially choosing \(C_h^*\), if a better power is wanted.

**ARGUED, exact remaining task on this route.** (338) asks how well an observer can distinguish two lists from independent copies of those lists. Each list is a whole transverse section with logarithmic thickness, with exponentially many possible values. The four measurements are on laws generated successively from **one** table. In particular one cannot discard the last three tests because the original cube has axis symmetry. After a join, two parts of an observation in a transverse direction can depend on opposite copies of a common conditioning strip. No estimate at a single fixed lattice coupling, including the signed stiffness in XXII, proves any of these tests in the required large-size regime.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** Fixed counts and spare margins for XXVI only. Files `scratch/GeometryArithmetic.lean` and `scratch/GeometryArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.44 1.53 1.59. Command `~/.elan/bin/lean -j1 -M 4000 GeometryArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.guardRadii' does not depend on any axioms
'R2456.placementRoom' does not depend on any axioms
'R2456.localConditions' does not depend on any axioms
```


## Experiment XXVII · descending an untwisted law to a twisted one

**ARGUED.** A different use of the local maps is to get a lower bound even on the last class of twists left out of (152). A magnetic and an electric change on disjoint pairs of axes can give a nontrivial obstruction on **both** pairs at once. One cannot find four constant SU(2) holonomies with these commutators for a rank-four form. Indeed after making one anticommuting pair, the common centralizer is just the center. In an alternating basis a disjoint second such pair must lie in that centralizer. The method of X for constructing cheap overlapping flat fields is ill suited to this case.

Here is the other construction. Go to a cover where the signs can be removed. Prescribe a *nonflat* cold field at fixed resolution there. If the remaining variables can be generated and read locally using independent uniforms, quotient the sampler back to a smaller torus. It need no longer be the correct sampler there. To get a lower bound it is enough that a submeasure of the true weight be as large as it predicts. In particular we do not need to show that there are no other phases on the smaller torus. The idea of the proof below is to turn one alleged shortage on the quotient into four simultaneous shortages, and then reassemble them into two failures upstairs. This is a direct use of the strategy of forcing a common witness under many tests in `reading.md`, especially B, P and R.

### XXVII.1 · A one-sided comparison with arbitrary additional mass

**PROVED.** Let \(\sigma\) be a finite nonnegative measure, not necessarily a probability, defined by periodically repeated local factors against product references on a short torus. Let \(\sigma^\uparrow\) be its weight on the double cover in one direction. There is no assumption on which of their masses is larger after taking the appropriate powers. One can multiply the short measure by a positive scalar provided the long one is multiplied by its square. Such a scalar can be assigned to a single local factor and repeated. Assume the relevant densities are finite almost everywhere, as will hold in the application. Use the two cuts \(A,B\) and the four lifted cuts as in (333), with width sufficient that no factor sees two open arcs. Call the ordered intervening open arcs \(C,D'\) on the short shape.

Suppose there is a trial law \(R\) with the following rules. Draw the two cuts independently, with probability laws \(\alpha,\beta\). Draw the interiors independently given these cuts, using kernels \(c(a,b)\) for \(C\) and \(d(b,a)\) for \(D'\). The trial law \(R^\uparrow\) on the cover draws all four cuts independently, repeating their respective laws, then all four interiors independently with these same adjacent kernels. Neither these rules nor their analogues on different shapes need have densities.

Define a one-sided deficit
\[
   \Delta(R,\sigma)=\int(dR-d\sigma)_+
            =\sup_{E}(R(E)-\sigma(E)).
\]
If \(\Delta(R^\uparrow,\sigma^\uparrow)\le e\), then for any \(0<\theta<1\)
\[
           \Delta(R,\sigma)\le
                    \theta+(2e/\theta)^{1/4}.                      \tag{339}
\]
In particular there is a bound by \(C e^{1/5}\) at small \(e\).

**Proof.** Split the short density between its two arcs, attaching cut-only weights to the next arc. For each of the two cut laws take the density of the absolutely continuous part of the corresponding site-product reference against that law. For each arc, at given end values, take the density of the absolutely continuous part of its reference against that arc's conditional trial. These densities can be chosen measurably. For example use the derivative on the joint space with common cut marginal \(\alpha\otimes\beta\), using the sum of the two conditional measures as a dominating kernel and taking ratios where the trial density is positive. This gives the claimed conditional derivatives almost surely by disintegration, first testing on a countable generating algebra. Product references can be taken finite, or normalized to equivalent probabilities and the density changes absorbed in the local factors.

Multiply these four derivatives with the short weight, calling the resulting nonnegative function \(g\). Then \(g\) is the density of the absolutely continuous part of \(\sigma\) relative to \(R\). Indeed expand the reference separately on its cuts and conditionally on the cuts on each interior. Any remaining term has a trial-null restriction on a cut or a trial-conditionally-null restriction in an interior. The same prescription with *the very same factors* used at the four cuts and interiors gives the density \(G\) for \(\sigma^\uparrow\) relative to \(R^\uparrow\). One may use finite local weight versions throughout in our application. Changes on reference-null sets do not affect the resulting derivatives. The integrals of \((1-g)_+\) and \((1-G)_+\) are the two respective deficits.

Draw \(a_1,a_2,b_1,b_2\) independently as indicated. For **each** of the four pairs \((i,j)\) draw an independent \(C_{ij},D'_{ji}\) conditional on the cuts, with the two indicated kernels. This gives four short samples with density readings \(g_{ij}\). Make one long sample using
\[
       C_{11},D'_{12},C_{22},D'_{21}
\]
in that cyclic order. Make another using the other four interiors, \(C_{12},D'_{22},C_{21},D'_{11}\), starting at \(a_1\) in both. Each is distributed as \(R^\uparrow\). Write \(G_1,G_2\) for the readings. We have almost surely
\[
                 \prod_{i,j} g_{ij}= G_1 G_2.                      \tag{340}
\]
Indeed every arc with its ordered ends occurs exactly once, and every individual cut with its reference derivative occurs twice on each side. No division by a potentially vanishing transition is necessary.

Let \(f(a,b)\) be the conditional probability of \(g<1-\theta\). All four shortages occur with probability at least \((\mathbb E f)^4\). In fact, integrating out the \(b\)'s gives the expectation over \(a_1,a_2\) of \((\mathbb E_b f(a_1,b)f(a_2,b))^2\). Apply Jensen, then use \(\mathbb E_b(\mathbb E_a f(a,b))^2\ge(\mathbb E f)^2\). By (340) at least one of the two long readings is then less than \(1-\theta\). Their union probability is at most \(2e/\theta\). This bounds the mass of the short bad event, proving (339) by splitting the deficit at the threshold. A separate comparison of the total mass by (333) alone would not allow the iteration of this argument.


### XXVII.2 · Local sampling on the largest shape suffices

**PROVED.** Take a cube of side \(n\) and the four successive doublings, as in XXVI, with weights \(\sigma_j\) repeated from the cube. Include any auxiliary sitewise independent uniforms in the reference if desired. The following hypotheses on the largest shape imply
\[
 \sigma_4(\mathbf1)=1,\qquad
 \sigma_0(\mathbf1)\ge 1-o(1).                                    \tag{341}
\]
Here the first equality is a normalization in the hypotheses. The hypotheses are as follows, uniformly as \(n\to\infty\).

* The largest weight is normalized. The factor range is \(o(n)\). An array of independent uniforms \(U\) and a local map \(F\) give a trial law \(T_4={\cal L}(F(U))\) with variation from \(\sigma_4\) tending to zero. The map repeats with period \(n\) in each direction, respecting the sitewise identifications of variables.
* There is a deterministic local inverse \(G_*\) giving \(G_*(F(U))=U\) with probability \(1-o(1)\), for the **whole** array. Its rules have the same periods. Both radii are \(o(n)\). A way of taking the inverse when a conditional has atoms will be specified below.

No relative-error approximation is assumed. The conclusion is one-sided, even if the input approximation is two-sided.

**Proof.** On each intermediate and small shape use \(T_j\) defined by the very same decoder \(F\) on independent uniforms. In any region whose enlargement by both radii embeds in the comparison shape with the same positions modulo \(n\), the sampling experiments agree exactly in distribution. In particular the inverse succeeds with probability \(1-o(1)\) on every shape by covering it with a bounded number of boxes as in (331). This includes all entries jointly. Now take one of the short-to-long pairs, and draw the cuts of XXVII.1 at spacing \(n/2\), with width \(v=o(n)\) much larger than the map and weight ranges. The cuts are independent under each sampler since their inputs are disjoint. The joint law of each arc and its two end cuts is identical on the two shapes at corresponding placements, since its enlarged span in this direction is strictly less than \(n\). In the transverse directions use the whole identical periods.

Under each \(T_j\) the joint law differs by \(o(1)\) from independently filling the interiors conditional on the adjacent observed cuts, with their actual kernels. Here one needs an inverse. To prove the assertion, place a wall of **input uniforms** centrally within each cut, of width at least four times the radius of \(F\) plus one. Conditional on the walls, the inputs on the different sides are independent and all outputs are local functions of one side with the adjacent walls. After prescribing the whole observed cuts, the same product disintegration as in fact three of XXVI.2 applies. Given the observed cuts the walls themselves can be reproduced from their respective cuts by \(G_*\) except with probability \(o(1)\). In detail replace each wall by this function of its cut in the joint law, at variation cost \(o(1)\), so that the remaining interiors gain no information from its value. Each interior kernel given all cuts and walls was a function of its two adjacent cuts and walls. Replacing the latter arguments by the inverse values costs \(o(1)\) on average, using arbitrary versions at exceptional inputs. The product telescopes over at most four kernels and averaging each kernel at fixed adjacent observations costs at most the same order again. This proves the assertion. No density or Markov assumption on \(T_j\) is needed.

Consequently for this joining direction there are trial laws \(R,R^\uparrow\) of XXVII.1 within \(o(1)\) of the two \(T\)'s, using the common adjacent conditionals. Start with \(\Delta(T_4,\sigma_4)=o(1)\). Since the deficit changes by at most the variation under changing its first argument, (339) gives \(\Delta(T_j,\sigma_j)=o(1)\) by downward induction through all four pairs. The trial laws can change at every step, always comparing them with the same \(T_j\) at that shape. Taking the whole event proves (341). Every error bound is uniform if the two errors in the hypotheses are uniform. In particular this proof does not multiply even one of the errors by a bound on a density or the number of possible outcomes.


### XXVII.3 · The periods and the cold conditioning

**PROVED given XXVI.3–4's inputs.** Use \(D=rL^k,\ n=rL^h\) as in XXVI for arbitrarily large even \(r\), fixing \(h\) sufficiently large. In this section \(B_{\mu\nu}\) denotes an arbitrary alternating form over \(\mathbb F_2\), with entries taken as zero or one. On the fine quotient use the signs \((-1)^{B_{\mu\nu}}\) on the \(\mu\nu\) faces crossing both specified seams in that pair. Take the seams at successive centered block boundaries over the top seams, so all levels are aligned. These give the same integral as the usual choice of locations. Indeed moving the \(\mu\) seam for the \(\mu\nu\) stack uses a sign change on the crossing \(\nu\) links in the intervening \(\mu\) strip, affecting only the two locations of this stack. Multiply such changes for different pairs.

Start with the ordinary **untwisted** Wilson source of XXVI.4 at fine side \(2D\) and stopped side \(2n\). At the stop index the sites by \(0,\ldots,2n-1\) on each axis. For a positive \(\nu\)-link at \(x\) define the sign
\[
 s_\nu(x)=(-1)^{
    {\bf1}_{x_\nu\equiv n-1\bmod n}
                  \sum_{\mu<\nu} B_{\mu\nu}\lfloor x_\mu/n\rfloor}.
                                                                    \tag{342}
\]
Use sign one on the internal links of each child block and the parent's sign on the links crossing to the next block, recursively to the fine grid. Multiply every raw link variable by its own sign and keep all other raw choices unchanged. This just changes integration variables. The product of signs around a plaquette at the stop is the prescribed twist on each copy. Indeed the parity of the \(\mu\) quotient changes exactly at the two seams, and in a \(\mu\nu\)-face with \(\mu<\nu\) only the exponent of the \(\nu\)-link uses the other coordinate. At a child level a plaquette not crossing two boundaries has sign one, and one crossing both has the parent plaquette sign. This proves the same statement on the fine grid.

**Proof, the lifted factors.** Use these changed coordinates on the cover. The translated draw rules repeat with periods \(n\) in the final grid. To check this, translating by \(n\) in one direction changes the sign convention by a **flat** field, minus signs on selected full seams repeated at the two positions in each affected direction. At lower levels it is the same block lift. The lump geometry translates by whole cells at each grid where it is tested, including the uppermost as \(L\mid n\), by `CutsLumpsBasesAndContours` 37–54. Hot chords are unchanged. The contour and base rules therefore transform as in VII.1 and VII.5. All paths between the chosen adjoining bases see the same flat sign, precisely that of the upper link since every path inside a single block has sign one. Thus the upper conditional density with Haar included agrees.

For a marked bond the central sign cancels in the axial coordinate, including the upper removal on a crossing. Its frame is unchanged as well. Use `FramesUnderGaugesAndTranslations` 10–20, `FrameReadsItsBox` 9–18 and `ImageStateKeepsTheGaugeProof` 237–262 as in X.2. Locally a flat sign is obtained from vertex signs by multiplying along paths in a lifted box, since interchanging steps does not change the product. Extend the vertex signs arbitrarily outside a slightly larger box. The frame reads the smaller box and transforms there by conjugation, which is trivial for a central element. The hypothesis off the hot core is precisely the one in the definition of the marked list. On the rest of the bonds use the required deterministic bad indicator zero. Thus the raw probabilities repeat, including the fallback choices of XXVI.4. In particular the upper factors after this change are still **normalized** conditional draws. Repetition on each intermediate or quotient torus means using these local formulas with the corresponding relative offsets. Their normalization is unchanged because the ranges fit. The total on the final quotient, before restricting the top field, is exactly \(Z_B(D^4)\). It is not necessary to identify the masks or label law there with an independently run twisted renormalization.

**Proof, rare conditioning.** Take a product \(E\) of Borel bins of positive Haar measure, one per link of the quotient stop, and repeat it independently on all copies in the changed coordinates. Write \(E^\uparrow\) for this product on the full cover. Suppose every member of \(E^\uparrow\), changed **back** by (342), is cold with all chords strictly below \(\sigma\). Also suppose the continuous marginal density of the final links on the cover oscillates by a ratio at most \(1+\eta\) on \(E^\uparrow\). Such products will be constructed below. This density against product Haar in the changed coordinates is indeed strictly positive and continuous. At \(t=k-h\ge1\) fix the input links and bases of the last step. The transition on the new field is continuous and strictly positive, with uniform bounds at fixed \(k,n\) by `LumpsOnATorus` 60–67. Average over the earlier fields and bases. The bad draws sum to one. At depth zero this is the Wilson density itself. Thus the conditional distribution of the top links is within \(O(\eta)\) in variation of independent Haar restricted to the individual bins. Use \(\eta\le n^{-2}\).

We claim that the whole normalized raw weight on the cover given \(E^\uparrow\) has the two maps of XXVII.2 after including independent uniform entries in the raw space. The error is \(O_h(n^{-2})\) uniformly in \(E\), even if \(E^\uparrow\) has arbitrarily small probability. Here and below the necessary floors on \(r,k\) are independent of the bins.

At the top, the support is empty almost surely by the hull property since the field is cold in the original coordinates. Use the restricted Haar product just described to sample its links. The remaining lists use the rules of XXVI.4 at the true **conditioned** law. The pointwise upper-state spin truncation (139), the prescribed-coordinate bounds, the shared local spin comparison, and the chart comparison hold with the same errors. In applying a shortened rule average the two agreeing full prefixes in the conditioned experiment, with the one-step truncation as in XXVI.4. The Markov law given the upper state looking toward finer grids does not change on conditioning the stop. Indeed the condition is measurable in the terminal state of the forward process. All full-measure qualifications still hold. Thus the construction costs (336) plus the error for the top. The number and positions of the uniforms are deterministic. The comparison for list 1 of XXVI.4, which used unconditional estimates on the support law, is **not** needed here.

There is a further issue with extraction from the raw data. The tail (177) for attached sets deep in this new experiment cannot just be conditioned at the price of a constant. Use the following alternative deterministic rule. The components of
\[
   \{\text{bad origins}\}\ \cup\ Y_j\ \cup\
                         \{\text{sites over the hot core}\}
\]
at connection distance \(10R_j\) either hit the last set or have exactly the support sites of one of the occupied gas slots of XXVI.3. This follows from `ClusterDefs` 11–27, `FreeClassesOfAStep` 11–26 and the family separation in XXVI.3. In particular every parent of a site of a nonattached component belongs to its core. Explore the component of a requested site only until reaching a hot-core block, exhausting it, or finding a parent farther than \(l'=\lfloor a_i/1000\rfloor\) from its initial parent. In the last case declare it **attached**. On the event of no large occupied cores this is necessarily correct, even for a component reaching all the way across the torus. One can see the exit by testing a collar of the one-step connection length. From these decisions the formulas for the stored blocks, the padding and all records are local, using \(O(a_i)\) upper radius as before. The true error of this simultaneous rule is bounded by (139) summed over the steps with their true upper marginals, without a reciprocal event probability. The decoding direction was already local in XXVI.4. This explains why we may take the top conditioning before the cutoff limit.


**Proof, making the maps repeat and inverting the uniforms.** The partition into colored blocks at step \(j\) can be made on side \(m=nL^i\) with an even interval count, and repeated to \(2m\). Long occupied slots are a failure in extraction and are not sampled. The distinguished site of a short core can be chosen by ordinary lexicographic order after lifting the core into a box of width less than \(m/4\). Such lifts differ only by a translation, hence induce the same choice. Index the short slots at their sites by relative offsets. The chart, tree and block positions also repeat. When a link is read from a record, including any recursively stored link, identify its coordinate by (342) at its own level and origin. This is a deterministic coordinate convention and uses no other random data. The change by a deck translation of length \(n\) at the stop is the lifted flat sign just used. The selected sets do not change except for translation. The chart differences \(\eta\) do not change, since free bonds are among the marked bonds (`GasOfASetting` 40–41, 153). The records and tree values are just translated in the changed coordinates. All these assertions follow directly by extracting the variables from the raw sample, using `StatesOfAStep` 35–55 for the records.

In these identifications, the true law of prefixes repeats. The truncated experiment also repeats since it conditions at each \(v\) on the same invariant diameter test. Conditional kernels given corresponding sublists can therefore be chosen identical on each translation orbit. Choose one version and transport it, since the **joint** distributions with their respective conditioning data agree. Use this procedure for the approximate sampling decisions, the deterministic local calculations and the inverse. For the deterministic formulas off valid inputs one can transport a local default from the same representative. No independent random choice of an absolute origin is needed. All the nonexceptional calculations commute with these translations. The two maps have range \(O_h(\log n)\) by (335)–(336).

Augment the raw product reference by a spare independent uniform for every sampling decision (a whole block counts as one, and a top bin can be a decision). Give the extra variables no weight factors. When decoding one decision of law \(Q\), use a single uniform and a Borel isomorphism of its embedded value together with a spare uniform, using the probability \(Q\otimes{\rm Leb}_{[0,1]}\). The embedded distribution has **no atoms**, including when \(Q\) is a point mass. Thus the inverse distribution function gives the pair, and its distribution function returns the original input uniform almost surely. This follows from continuity and the quantile identity in (337). All spare entries are independent of the sampled lists and one another, since they are ignored by subsequent rules. Use fixed identical embeddings in corresponding positions. The decoder outputs all raw entries together with the spares. The inverse extracts the lists as just proved, uses the spares, and applies the distribution functions of their local kernels. Under the sampled law it recovers the whole array of uniforms except with the summed variation and extraction errors. To see this couple the sampled lists to the true ones as at the end of XXVI.4. On equality and absence of long cores the extracted lists coincide with the sampled lists, and the quantile identity holds almost surely under the sampled marginal. This gives the hypotheses of XXVII.2. The additional uniforms integrate out on every shape.

**PROVED, useful inequality.** Let \(J_4(E^\uparrow)\) be the *unnormalized* mass with this restriction on the cover and \(J_0(E)\) the corresponding restricted mass on the quotient, using all lifted draws. Normalize by multiplying the quotient by \(J_4(E^\uparrow)^{-1/16}\) and the intermediate shapes by the corresponding powers. By (341)
\[
                J_0(E)\ge(1-o(1)) J_4(E^\uparrow)^{1/16}.          \tag{343}
\]
The error tends to zero with \(r\to\infty\) for the given \(h\), uniformly for the late \(k\) and all bins in the preceding argument. There is no dependence on the smallness of \(J_4\) in the error, which is **relative in this direction**.


### XXVII.4 · All twists at physical size

**PROVED given the hypotheses of XXVII.3 and X.7.** Strengthen (152) to **all** the twists. Namely, for any \(0<\rho<R<\infty\) there exists \(c(\rho,R)>0\) such that throughout the late cutoff tail
\[
          W_B(\mathbf n)/W(\mathbf n)\ge c(\rho,R)
       \qquad (\rho\le L^{-k} n_\mu\le R,\quad B\ {\rm arbitrary}). \tag{344}
\]
The constant may depend on the selected family. There is no change to the contraction, gap or full-field assertions. This proof uses a second mechanism for the rank-two case as well.

**Proof.** On the quotient stop put \(\varphi=\pi/n^2\) and use a fixed circle subgroup of the unit quaternions. For each pair \(\mu<\nu\) with bit one, give the \(\nu\)-links angle \(\varphi x_\mu\) and the \(\mu\)-links angle \(-n\varphi x_\nu\) at \(x_\mu=n-1\) only, with all other angles of this pair zero. Add all the assignments in the same circle. For one pair the forward curl is \(\varphi\) except at the corner crossing both seams, where it is \(\varphi-\pi\). Indeed on crossing only the \(\mu\) seam the contribution \(-(n-1)\varphi\) from the two \(\nu\)-links gains \(n\varphi\) from the other two links. At the simultaneous crossing this gain changes by \(-n^2\varphi\). There is no curl on the other pairs from this assignment. Thus (342) makes the pullback cold, with face chords at most \(\varphi\), for all sufficiently large \(n\). This is an explicit nonflat test field, even with two disjoint pairs of nonzero bits.

Choose a product \(E_0\) of small link balls about this field with positive Haar volume such that the full independent lift remains cold on its closure. For example take the sum of four link radii below \(\sigma/4\) and \(\varphi<\sigma/4\). The endpoints from different copies can vary independently. On the cover the top density against product Haar has a lower bound \(c(h,r)>0\) **uniform in the cutoff**. In fact the final step alone gives this bound on every field, since \(x_{t-1}\asymp h+1\), each mean has norm at most one and the normalized exponential is bounded below by the ratio of its minimum to maximum. Multiply over the \(4(2n)^4\) bonds. Use \(k>h\). We need no estimate on the mass of a particular assignment of labels.

At each cutoff subdivide the balls of \(E_0\) into finitely many Borel pieces of small enough diameter that every resulting product \(E\) has the density oscillation on \(E^\uparrow\) required in XXVII.3. This is possible by uniform continuity and strict positivity at that cutoff on the compact field space. Discard null pieces. Write \(\lambda\) for product Haar at the quotient stop. Then
\[
         J_4(E^\uparrow)\ \ge\ Z((2D)^4)c(h,r)\lambda(E)^{16}.
\]
Use (343) and sum over the **disjoint quotient** products \(E\), whose volumes add to \(\lambda(E_0)\). The uniform relative bound permits an arbitrarily fine subdivision. In particular fix one even \(r\) sufficiently large that (343) gives a factor at least \(1/2\) for all late cutoffs. For this \(r\)
\[
      Z_B(D^4)\ \ge\
        \tfrac12\, c(h,r)^{1/16}\lambda(E_0)\, Z((2D)^4)^{1/16}.
                                                                    \tag{345}
\]
All the restricted draws on the left are from the same quotient rules, independent of the binning. The *samplers* used to prove their lower bounds can be different. There is no claim that the union of the lifted product events covers a positive fraction of the long probability as the partitions become finer.

In the bulk units of VI the volume terms cancel exactly, and \(W((2D)^4)\ge1\). This proves a positive lower bound on the single fixed cube. If (344) failed, take a sequence and a fixed \(B\) with ratios tending to zero. The compact upper bound on \(W\) in X.7 implies \(W_B\to0\) there. The propagation of zeros used in X.7, from `library/cmtew-crux-gpt-6.3-astra.md` 139–182, applies **before** the argument using the rank and transports this zero to our fixed cube, a contradiction. Finitely many forms suffice. This proves (344).

**ARGUED.** This is a fixed-physical-volume exclusion. A finite-energy magnetic background can no longer be assigned an identically vanishing partition weight on an entire cutoff subsequence under these hypotheses. The lower bound obtained in (345) can be exponentially small in the number of **stopped** links. It gives no large-volume asymptotic of a twisted ratio and by itself no information about whether neutral states become light. Its use for comparing the proposed mechanisms is that a nontrivial composition of sign changes did not require a twisted version of the renormalization theorem.


**CHECKED by the Lean 4.36.0 kernel on the designated Mini.** The finite counts, assignments and parity check used for XXVII only. Files `scratch/DescentArithmetic.lean` and `scratch/DescentArithmetic.log`. The remote and local SHA-256 agreed. Preflight reported 72% free and load averages 1.82 1.70 1.65. Command `~/.elan/bin/lean -j1 -M 4000 DescentArithmetic.lean` in the assigned row directory. Verbatim `#print axioms` output follows.

```text
'R2456.descentCounts' does not depend on any axioms
'R2456.arcAssignments' does not depend on any axioms
'R2456.signParity' does not depend on any axioms
```


## Experiment XXVIII · a converse comparison on shrinking boxes

**ARGUED.** The mere floor of (344) does not say how much of a given state is present. To take a quotient in the other direction, condition on a whole **unmarked** upper field and go back upstairs. If the conditional law on the quotient itself admits local reversible sampling, one can pay for the comparison in the direction missing from (343). The complication is that one has no twisted version of the input statements. To deal with this I use local tests for the validity of an encoding, with errors *weighted by the twisted mass*. They will be made under the original untwisted law.

### XXVIII.1 · When four cuts work both ways

**PROVED.** In the notation of XXVII.2 suppose the normalization and the two map hypotheses are instead on the **smallest** shape, with the rules lifted from there. Then
\[
                       \sigma_4(\mathbf1)\ge 1-o(1).               \tag{346}
\]
Here the comparison again allows additional mass in the other geometries. If the map errors are \(\le\delta\), take the final error to be \(O(\delta^c)\) with \(c>0\) independent of the laws, provided the collars fit with fixed spare margins.

**Proof.** Retain a stronger property on the trial law \(T\) than small deficit. For the density of the absolutely continuous part define
\[
       g_T=\frac{d\sigma_{\rm ac}}{dT},\qquad
                        g_T=1+o_{\Pr_T}(1).                       \tag{347}
\]
This is true at the start by the variation comparison. If \(R\) is within \(o(1)\) of \(T\) in variation, (347) also holds with trial \(R\). Indeed on the common positive-density region for \(T,R\) one multiplies by \(dT/dR\), which tends to one in \(R\)-probability. The \(R\)-mass of the remaining region is small. These assertions follow by taking derivatives against \(\sigma+T+R\) and applying Markov's inequality to the absolute differences of the probability densities. The mass of \(\sigma\) off the common region can be unbounded in the sequence.

Use the lifted trial \(T\) of XXVII.2 on each shape. The local inverse succeeds there by the same bounded-box argument, this time going up. In one doubling use **four** strips in the short direction and eight on the longer one, with spacings \(\lfloor n/4\rfloor\) or \(\lceil n/4\rceil\) repeated after \(n\). The same proof gives trial laws \(R,R^\uparrow\) with independent cuts and independent arc fillings using just their ends, within \(o(1)\) variation of the respective \(T\)'s. Their arc conditionals are identical in corresponding positions. Thus it suffices to propagate (347) for these trials. Make the reference-derivative decomposition used for (340). If \(X_i\) denote independent cut values and \(U_i'\) independent uniforms used to sample each arc from its conditional, independent of the \(X_i\), the density readings have the form
\[
   g_R=\prod_{i=1}^4 f_i(X_i,X_{i+1},U_i'),\qquad
   g_{R^\uparrow}=\prod_{i=1}^8 f_{i\bmod4}(X_i,X_{i+1},U_i')       \tag{348}
\]
with the final \(X\) cyclic in each product and residue zero interpreted as four. Assign the cut derivative to its outgoing arc. Measurable sampling follows from the same Borel embedding and quantile as in (337). The readings are finite almost surely, using the finite weight versions and finite reference derivatives.

Here is a proof by replacing one independent argument at a time. If \(g_R\to1\) in probability, every individual factor is positive with probability tending to one. Set its log to zero on exceptions. The sum of these modified logs tends to zero in probability on the short circle. In two independent short experiments, making one crosswise exchange of the successors of the fourth cuts produces the long circle. We need to check only the change of the two fourth log factors. In the short experiment independently resample \(X_4,U'_4\) together and \(X_1\) separately. The mixed difference of the *sum* of logs under these two replacements tends to zero in probability, since all four inputs have the correct joint law. No term except the fourth involves both groups. The mixed difference of that remaining term is precisely, up to sign, the change on the crosswise exchange when the replacements are taken from the independent second experiment. This proves (347) on the cover, including the negligible zero events. It is here that two cuts would have given a second term in the mixed difference. Only one changed orientation would have been controlled by its symmetrization.

Transfer back to \(T\) and repeat in the next direction. Finally (347) implies (346) by restricting to \(g_T\ge1-o(1)\) with probability tending to one. For the power assertion, a probability and a tolerance both bounded by \(u\) for failure of (347) become \(O(u)\) under the sum-of-logs argument, by the union bound and the local equivalence of log and relative error near one. Each change of trial within variation \(\delta'\) costs \(O(\sqrt{\delta'})\) in probability and tolerance by Markov. The inverse and arc-law comparisons cost a fixed multiple of the initial errors. There are only finitely many changes. This proves the stated uniformity.

**ARGUED.** The stronger property in the argument is useful. A large surplus on one orientation can hide a shortage on the other even when the two enter one product. The argument does not infer the converse of (339) from a small one-sided deficit.


### XXVIII.2 · A conditional-law test that can be transported locally

**PROVED.** Use a source \(S\) with local weights, as in XXVI. Include independent spare variables in it. Take a sitewise observation \(Y\), a deterministic encoder \(G_*:S\mapsto U\), and a decoder \(F:(Y,U)\mapsto S\). All radii are small compared with the side. Suppose the two maps are approximately inverse in both directions, in the following sense for a reference probability \(P\):
\[
 \begin{split}
 \|{\cal L}_{P}(Y,U)-{\cal L}_{P}(Y)\otimes\Pi\|_1&\le e,\\
 P\{F(Y,U)\ne S\}&\le e .
 \end{split}                                                       \tag{349}
\]
Here \(\Pi\) is the product law of the uniforms. The identity \(G_*F(Y,U)=U\) holds except at an event of probability at most \(e\) under the actual joint sampling, hence also with error \(2e\) at independent \(\Pi\) input.

Consider another finite measure \(\tau\) of mass at most one with the same local structure. Suppose on each small box, say radius \(n/10\), one can identify coordinates separately at each site so that the following hold.

* All interior weights, acting on variables that can vary in a smaller box with their surrounding wall prescribed, are the same as for \(P\) in the identification. More precisely all factors touching this inner set read within the identification and are identical, up to factors of fixed exterior data. Product reference there agrees.
* The observation and the two maps within their reading margins are the same in this identification, including which variables an entry uses. The uniforms need no change.
* In each such local comparison
\[
              \int f\,d\tau\le C\left(\int f\,dP\right)^\alpha
               \qquad(0\le f\le1),\quad 0<\alpha\le1,             \tag{350}
\]
in identified coordinates, for all tests of these local data.

Then (349) holds for \(\tau\) with error \(C' e^\alpha\), including its first line with the **unnormalized** marginal \(\tau_Y\). The constants are uniform if the map and factor radii are at most a sufficiently small fixed fraction of the side.

**Proof.** Cover by the disjoint small blocks of (331), and take the wall \(W\) of \(S\) there, now with radius parameter \(l\) an upper bound on all the radii. Use \(O\) as there, the other nearby observed and encoded data including all the local \(Y\). The decoding failure anywhere on a block is transported directly by (350). Under \(P\), (331) gives
\[
   {\mathbb E}_P\|
       {\cal L}_P(U_E\mid W,O)-\Pi_E\|_1\le C_1 e                \tag{351}
\]
for each block \(E\). The crucial point is that the conditional in (351) is **unchanged** for \(\tau\) at corresponding local inputs, almost everywhere for \(\tau\). Indeed given \(W\), the conditional law of the source inside the wall uses only the interior product reference and the factors touching the inside. These coincide by hypothesis. Outer data appearing in \(O\) that involve no interior variable are conditionally independent of the inside list, since no reading crosses the wall. The remaining conditioning in \(O\) uses the same local maps. Thus disintegration gives the same conditional. This proof works with zeros of the local weights, since local exceptional conditioning data under \(P\) are null under \(\tau\) by (350). The assertion uses the wall **inside** the identification box with a sufficient margin for the reading of every relevant factor and map.

The integrand in (351) divided by two is now a common local test. It is measurable, for instance using a countable generating algebra on the standard Borel space to compute variation. Apply (350) to this test. Append the distant outputs by the conditional independence argument of (331) in the new measure and sum over the bounded number of blocks. This proves the first line as well. In particular for \(\tau_Y\)-almost every \(y\) there are conditional errors \(e_y\in[0,4]\) with
\[
 \begin{split}
    \int e_y\,d\tau_Y(y)&\le C'e^\alpha,\\
    \|{\cal L}_\Pi(F(y,U))-\tau(\cdot\mid y)\|_1+
             \Pi\{G_*F(y,U)\ne U\}&\le C e_y .                   \tag{352}
 \end{split}
\]
Take \(e_y\) the sum of the conditional decoder failure and the variation of the conditional encoded uniforms from product. The bound follows by applying \(F\) to the latter comparison and using exact recovery off the failure event. When \(Y\) is itself a coordinate of \(S\), in (352) the sampled coordinate can be set to \(y\) throughout, also in evaluating the inverse after sampling. This is projection onto the correct fiber, preserving the recovery event under correct inputs.


### XXVIII.3 · The raw twisted measures

**PROVED given XXVI.3's inputs.** We now use shrinking cubes. Let \(k\ge h\to\infty,\ t=k-h,\ x=x_t\), and take \(n\asymp h^{1/32}\) even and divisible by \(L\). Put \(D=nL^t\). This is (69) with a lower bound of the same order as its upper one. Take \(P\) the original periodic source probability on the cube and \(\tau_B\) the quotient measure of XXVII.3, divided by **the periodic** \(Z(D^4)\). Its mass is at most one by star removal. Let \(Y\) be the actual unmarked field at the stop. We claim the conditions of XXVIII.2 with
\[
                       e=C e^{-c n},\qquad \alpha=1/8 .            \tag{353}
\]
All constants here may depend on the fixed comparison range for \(n/h^{1/32}\).

**Proof of (349).** For \(t\ge1\) use XXVII.3's conditional rules from the stop downwards. Use the ordinary experiment on \(n\), with the **true** \(Y\) as input. On cold \(Y\) start with empty support. Give other inputs the same empty initialization, charging the whole noncold event by (71) and the lower bound on \(J_{t,n}\), at cost \(O(e^{-c x})\). Use scales \(a_i=\lceil\zeta n L^{i/2}\rceil\), for an arbitrarily small fixed \(\zeta>0\), and even partitions repeated only when later lifting the rules. For large \(h\) these scales dominate the local ranges uniformly in \(i\), since \(X_j\asymp h+i+1\). The summed polynomial losses in (336) are absorbed by the exponential. The small-ratio arguments for \(a_i/m\) only need the ratio bounded by a sufficiently small constant, as in XVI.1. The total radii in final sites are bounded by \(C\zeta n+o(n)\), so take \(\zeta\) sufficiently small throughout. Use the large-component decision of XXVII.3 in extraction.

The regular conditional kernels within steps may use the original law at each upper level with the one-step truncation. For the comparison with a real full input, the actual finer law given the marked upper input is the reverse kernel even with all higher levels present. The integrated errors suffice. On discarding a set of top inputs, the unnormalized mass reaching any stage is bounded by the true marginal, as in XXVI.4. Augment by the spares of XXVII.3. The joint law of \(Y\) and the full list of inverse variables with the spares is within \(O(e^{-cn})\) of the corresponding law obtained by the shortened rules. Under the latter list law, reading its variables by the conditional distribution functions with the spares gives exactly independent uniforms independent of \(Y\). Under the true list law, they therefore have the claimed error and the quantile inverse recovers the variables with this error. Extracting the list locally changes them only at the summed exceptional cost, and local reconstruction gives \(S\). This proves (349). At \(t=0\) use \(Y=S\) without additional uniforms or errors.

**Proof of local identifications.** Over a small box on the quotient, lift the sites to the double cover and undo the signs (342), at every step. This identifies the local raw weights with the ordinary ones on side \(n\). Here the forward masks and draws in the larger calculation must give the same local rules as on the smaller ordinary torus. The lump tests and contour paths agree by the proof of VII.1, the frame on these boxes by `FrameReadsItsBox` 9–18. For the least separated cover, the input is the set of nearby lumps. Every box of a least cover in use lies in the bounded neighborhood of the inputs. Indeed any superfluous box can be removed, contradicting leastness for a nonempty box, and each box meeting a seed has width \(<L\). To check leastness against arbitrary covers it suffices to keep boxes that contain at least one seed, with the same bounded reach. Empty seed lists have empty least cover. This also proves locality across these sizes for that choice. All relevant box neighborhoods fit, including those of the bad draws. The identification of the otherwise arbitrary spare variables is the identity. Two such identifications differ on their overlap by a flat central change coming from the top and lifted constantly through blocks. On a smaller box it suffices to use a vertex sign on the top sites and its lifts, since the flat sign can be integrated along paths in the box.

Here are details ensuring that the maps themselves admit these local identifications. Independent choices of conditional samplers in unrelated gauges could obstruct this step.

* The ordinary experiment is invariant under all top vertex signs, acting at every lower level by lifting constantly through the blocks. This follows by the path and frame arguments of XXVII.3. The variables read from the sample transform by the corresponding sign changes on each raw link, including each stored link in a label or core, leaving the other discrete decisions, the tree links internal to a block and the free chart differences unchanged. The laws at a truncated inverse step with the given upper marginal have this simultaneous symmetry as well, by disintegration and the invariant diameter test. Every block conditional can thus be chosen exactly equivariant under this finite group, by averaging over it after transporting the inputs and outputs. This does not change the integrated errors because the changes are on null inputs only. Absent entries are fixed. Use local equivariant formulas for deterministic record calculations. For example keep the set tests and transport the raw links as just described, with a separate default on ill-formed local data as explained next.
* To turn an equivariant probability into a rule with the **same uniform** after a sign change, put the local top field in a common sign convention. Use a fixed spanning tree of a surrounding top box and choose vertex signs recursively so that the first nonzero real coordinate of each oriented tree link in the quaternion basis is positive. The transformed tree links then determine a unique convention up to a constant vertex sign, acting trivially on all internal data. Make the quantile choice, or read the distribution function with the spare, in this convention and undo the signs for the output entries. The tree box needs to contain the projections of all inputs and outputs of this local calculation with a margin for link endpoints. A lower label can contain nested records, but all their origins lie in successive child blocks and an outgoing link can reach at most the next one. The short core condition gives the corresponding bound for a spin. Thus a box of radius \(O(1+a_i L^{-i})\) at the stop about the projected block suffices. Access to \(Y\) for this convention is direct, so it does not cause a repeated backward search. Applying the convention to the deterministic formulas also makes defaults equivariant on every input. On valid inputs the original formulas are unchanged after undoing the signs. One may give arbitrary fixed versions in the chosen convention. In the sampling-law argument the distribution of the next decision given its full prefix is still exactly its shortened conditional, since for **each** choice of convention the conditional measure transforms equivariantly.
* Hence the whole encoder to uniforms is locally invariant under top vertex signs, the decoder equivariant with the same uniforms. Their extra reading radii can be included by taking \(\zeta\) smaller initially. To define the twisted maps, apply them in any lifted local identification and undo that identification for a field output. At a given output the choice of lift is immaterial by this equivariance, using the margin for the reading neighborhood. Thus the maps on every box with the stipulated margin agree with the original ones in the **single** identification of that box. There is no demand for one sign convention on the entire twisted torus.


**Proof of (350).** In identified coordinates integrate out the draws and extra uniforms for a local test. The result is a function \(f_0\in[0,1]\) of ordinary fine links on a box of span less than \(D/3\) in every direction. Indeed the readings for forward draws add \(O(\sum_{i\ge0}(1+(h+i+1)^{1/100})L^{-i})=o(n)\) layers in final sites. Unused draws integrate to one. The same function applies under both measures with the corresponding change on fine variables. Move each fine sign stack away from the box. Inside the box the resulting identification agrees with any chosen local removal of the signs up to a vertex gauge there. Extend that gauge to the whole fine torus, which preserves every Wilson weight including the twists and the integration measure. We can therefore compare using the identical function \(f_0\) with all stacks placed away.

Remove the temporal star in one direction, leaving a static form \(B'\). Use two equal half-period arcs, the first containing the support of \(f_0\) in its interior. Move the temporal insertion to the other side of the circle outside this support, also preserving the test, or choose the endpoint there initially. Denote the static transfer power on a half by \(K\), and the first integral with \(f_0\) inserted by \(K_f\). Pointwise \(0\le K_f\le K\). The flip \(C\) is unitary. Thus the unnormalized twisted integral satisfies
\[
  |\operatorname{Tr} K_f K C|
       \le \|K_f\|_2\|K\|_2
       \le (\operatorname{Tr} K_f K)^{1/2}
                                      (\operatorname{Tr} K^2)^{1/2}.
\]
Here \(\int K_f^2\le\int K_f K\) uses entrywise positivity and symmetry of \(K\). The two traces on the right are the static weights with and without the test. Divide by the periodic mass. The static ratio is at most one. In the next axis we are again free to place the remaining seams outside the box, keeping the test unchanged, using shifts of the stacks in the exterior or a compensating vertex gauge on the box. After at most three star removals there are no signs. This proves (350) with \(C=1,\ \alpha=1/8\). It includes tests of all local raw data, which is important for (351).


### XXVIII.4 · An untwisted formula for the twisted mass

**PROVED given the same inputs.** Denote the unnormalized marginal density in \(Y=v\) under the short twisted rules by \(J_B(v)\), before division by \(Z=Z(D^4)\). Write \(v^\uparrow\) for periodic repetition to \(2n\) followed by (342). Use \(\mathcal C_B=\{v:v^\uparrow\text{ cold}\}\), meaning all plaquette chords strictly below \(\sigma\). Set
\[
          G_B(v)=\mathcal D_{t,2n}(v^\uparrow)^{1/16}.
\]
The value used on the larger torus is the actual unnormalized functional, with its continuous version given by the unmarked flow. Then
\[
 \boxed{\displaystyle
  \frac1Z\left(\int_{\mathcal C_B}|J_B(v)-G_B(v)|\,dv
              +\int_{\mathcal C_B^c}J_B(v)\,dv\right)
                           \le C e^{-c n}.}                         \tag{354}
\]
The second integral does not require testing a putative density of a twisted expansion. Haar measures are probabilities. The exponent may decrease at each comparison. At \(t=0\) the density identity is exact by the product of the signs, and the tail estimate follows by the same hot bound below.

**Proof, from above.** At almost every \(v\) relative to \(J_B(v)\,dv\), the conditional raw law has maps with combined error bounded by \(C e_v\), with
\(\int e_v J_B(v)\,dv/Z\le C e^{-c n}\)
by (352)–(353). In (346) use the raw fiber **excluding** the fixed top entries, with \(v\) inserted as parameters in the local factors. The density of that fiber is the local product divided by \(J_B(v)\), by disintegration with product Haar. Lift those same factors and the deterministic rules with that fixed \(v\) up all four doublings. The neighborhoods can be chosen a sufficiently small fraction of \(n\), so the margin version of (346) applies. The largest mass after normalization is exactly
\[
                       \mathcal D_{t,2n}(v^\uparrow)/J_B(v)^{16}.
\]
Indeed the changes of variables (342) identify the weights at the top with the ordinary product of conditional draw densities including the prescribed final field density, and the bad choices integrate to one. This equality holds for the continuous version even though repeated \(v\)'s themselves have zero Haar measure upstairs. To see it, before fixing the last field sum out all bad choices for each given pair of unmarked fields and use the bounded continuous last-link density of XXVII.3. The local base fallback affects only earlier fields in a null set independent of the last field. This gives the ordinary unmarked functional at every specified last field. The same argument on the short shape supplies a version of \(J_B\). There is no conditioning on a repeated null event in a stochastic estimate.

Outside a set of \(J_B\,dv/Z\)-mass at most \(C e^{-c' n}\), the bound on \(e_v\) is exponentially small by Markov. Consequently (346) gives
\[
                    G_B(v)\ge (1-C e^{-c'' n})J_B(v)
\]
off that set, by taking the sixteenth root. This bounds the integrated positive part of \(J_B-G_B\) on any set by the right hand scale in (354). The quantity \(J_B\) has total mass at most \(Z\).

**Proof, from below.** For every product of bins as in XXVII.3 with cold pullback and oscillation ratio at most \(1+e^{-n}\), the same proof of (343) now gives that inequality with error at most \(C e^{-c n}\), uniformly in the bins. Indeed \(a_i=\lceil\zeta nL^{i/2}\rceil\) works there too, with the summed (336) exponentially small uniformly in \(h\) in the current range. To check uniformity, the contraction, gradient and cluster exponents in X.3 and (216) are fixed by the table. In the local weight comparison \(m^4e^{-c l'}\) is small since \(\log(mX_j)=O(1+\log h+i)\). The deterministic reach costs \(R_j=O((h+i+1)^{1/100})=o(a_i)\) uniformly. There is no level-dependent size of a record alphabet in the estimate. The number of factors in (339) is fixed. Thus taking positive powers of the errors still gives the assertion.

On such a product \(E\), the sixteenth root of the long restricted mass differs from \(\int_E G_B(v)\,dv\) by at most a factor \(1+e^{-n}\), using the oscillation and \({\rm vol}(E^\uparrow)={\rm vol}(E)^{16}\). For each fixed cutoff one may shrink products about any \(v\in\mathcal C_B\) while keeping independent lifted entries cold. The continuity of the two unmarked densities, or differentiation on these products, gives
\[
                J_B(v)\ge (1-C e^{-c n}) G_B(v)
                                         \quad(v\in\mathcal C_B).
\]
In particular \(\int_{\mathcal C_B}G_B/Z\) is bounded independently of the cutoff. This proves the other integrated inequality.

**Proof, the hot tail.** Being noncold after the lift is a union of single-face tests in local identifications. In the untwisted probability a given such test has probability \(O(e^{-c x})\) by (71) divided by the cap lower bound for the full integral. Use (350) and a union bound over the faces of the quotient. This costs \(O(n^4 e^{-c' x})\), proving (354). In particular one can read \(W_B\) to absolute error \(o(1)\) by integrating only the sixteenth root on cold pullbacks and using the known pressure subtraction in VI. No relative conclusion at very small \(W_B\) follows from that error alone.


## Experiment XXIX · the absolute ultraviolet mass of a nonzero twist

**ARGUED.** A trace with a magnetic twist has a useful feature for spectroscopy. If its mass in bulk units stays bounded instead of diverging like a power of the running parameter, the multiplicity of **one** state can be visible even at very high energy scales. We need other times, so we first extend (354) to some rectangular grids. A high-order scalar interpolation will take care of all the missing lattice periods. The purpose is to determine which near-vacuum degeneracy actually survives changing the bundle.

### XXIX.1 · Periods of a common cover

**PROVED.** In (341) and (346) the same conclusions hold when the comparison is between a rectangle and any rectangular cover obtained by multiplying each period by a positive integer. For the following version assume the smallest period is at least \(b\to\infty\), the largest and the total number of sheets are bounded by fixed powers of \(b\), the radii are at most a sufficiently small fraction of \(b\), and the two initial errors are \(O(e^{-c b})\). The final errors are \(O(e^{-c'b})\) for some \(c'>0\). In the downward application normalize with the power equal to the total number of sheets. In the upward one the initial mass is one. The laws on the larger shape must be the periodic lifts of the smaller raw weights, and the sampling rules and inverse must repeat from the small periods.

**Proof.** Do one direction at a time, just once per direction, with four cuts per short period, lifting to \(4q\) cuts if the multiplier is \(q\). The number of local boxes for the inverse test and the number of arc kernels are at most polynomial in \(b\). The conditional product argument in XXVII.2 therefore still has exponentially small error. As in (347)–(348) transfer the property that the log reading is exponentially close to zero with exponentially high trial probability, including vanishing factors as failures.

In the upward step consider changing two successors of the fourth cut in two copies. The mixed difference argument applies to any two independent sets of short arguments. Alternatively the change in joining all \(q\) short copies into one cyclic list is the sum of \(q\) changes of fourth terms. With \(\xi=(X_4,U'_4)\), \(\eta=X_1\), write \(f\) for the fourth log term with zero default. For each pair of independent arguments,
\[
             f(\xi,\eta)=f(\xi,\eta')+f(\xi',\eta)
                                -f(\xi',\eta')+O(e^{-c'b})
\]
except with exponentially small probability, using the same independent primed arguments in every application. This applies both to the original pairs and to the pairs with successors cyclically shifted. On summing, the terms with primes cancel. Union and sum bounds cost at most a polynomial. This proves the upward conclusion.

For a downward step start with the \(4q\) independent cut values and arc-sampling uniforms of the long trial. Replace the four cuts and four arc uniforms in every later short period, **one argument at a time**, by the corresponding ones in the first period. A one-argument replacement changes the sum of local log readings by at most \(O(e^{-c'b})\) with exponentially high probability. Indeed with independent old and new arguments at the changed position the assertion follows by comparing the two full independent-input experiments before and after replacement, each with the trial law. The difference sees only the changed argument and its neighbors in (348). In the progressive copying, the joint law on just those inputs, including the old and the new value, is the same as in the one-replacement comparison. The old value has not been copied yet and the neighboring positions are different residues modulo the four cuts, with fresh or copied independent inputs of their own. Arc uniforms and cuts are different arguments even at the same index. Every individual factor on a copied list also has its original law, so the zero exceptions cost at most a polynomial times the exponential. When copying is finished the log sum equals \(q\) times the short log reading under its trial. This proves the downward conclusion and, by the same comparison of trials as in (347), the induction in either direction. This proof uses the local structure of the log on the *auxiliary independent arguments*. It does not take expectations of unbounded logs.

### XXIX.2 · A rectangular root formula

**PROVED given the same hypotheses.** Take \(t=k-h\ge1,\ h\to\infty\), and
\[
  b=2L\lceil h^{1/36}/(2L)\rceil,\qquad
  b\mid n_\mu,\quad n_\mu\asymp h^{1/32},\qquad
  d=2\,{\rm lcm}(n_0,n_1,n_2,n_3),\qquad
  V=\prod_\mu n_\mu,\quad Q=d^4/V .                               \tag{355}
\]
Here \(\mathbf n\) are the four stopped periods and the fine ones are \(L^t\mathbf n\). Use the source made by local descent from side \(d\) in place of \(2n\) and the signs (342) with \(n_\nu\) for the seam in direction \(\nu\) and \(n_\mu\) in the floor for direction \(\mu\). Every multiplier is even, so the sign product calculation applies at the last wrap as well. Use \(v^\uparrow\) on the \(d\)-cube, \(G_B(v)=\mathcal D_{t,d}(v^\uparrow)^{1/Q}\), and otherwise the conventions of (354) for this rectangle. Then
\[
 \frac1Z\left(\int_{\mathcal C_B}|J_B-G_B|\,dv+
                    \int_{\mathcal C_B^c}J_B\,dv\right)
                                       \le C e^{-c b}.            \tag{356}
\]
The extra poles of a rectangular transfer and any multiplicities are included in this comparison. Only the cube expansion is used.

**Proof, from below.** The count \(Q\) and \(d\) are polynomial in \(b\), since the least common multiple is bounded by the product. Use the downward proof with scales \(a_i=\lceil\zeta b L^{i/2}\rceil\). Every diameter, range, summation and error estimate used in the cold-bin proof remains valid. In particular the power of the side before absorbing the exponential in (336) is now a fixed power of \(d L^i\), and \(\log(d X_j L^i)=O(1+\log h+i)\). Choose the even partitions on the quotient periods and repeat them to the \(d\)-cube. The spin references and translation symmetries under each of the four deck generators are just as before, since only their local agreement and a fixed-point-free action on block positions for each nonidentity translation are required. Use bin density oscillation ratio \(1+e^{-b}\). Now XXIX.1 and shrinking bins give \(J_B\ge(1-Ce^{-c b})G_B\) on \(\mathcal C_B\). No assumption about a lower bound for an individual bin is needed.

**Proof, an ordinary comparison cube.** For (349) use the untwisted cube of stopped side \(b\) at the same depth. The proof of (353) on this cube works unchanged with \(b\) in place of \(n\), since \(1/100<1/36<1/32\). Repeat **its** encoder and decoder on every quotient period, then apply the local sign identifications. The quotient periods are multiples of this cube side. The local unmarked and raw factors from the two reference cubes agree wherever used, by XXVIII.3. So the procedure needs no rectangular version of the gas hypotheses. The argument of (351) holds with a polynomial number of test boxes.

Here are bounds for the extra normalization cost in (350). In bulk units every intermediate static or periodic mass with periods between \(b L^t\) and \(2(\max n_\mu)L^t\) is at most
\[
             \exp\big[O((\max n_\mu/b)^4\log h)\big]
                           =\exp(o(b)).                            \tag{357}
\]
Use star removal, per-site monotonicity and (66) on the smallest cube. The power in the exponent is \(4(1/32-1/36)=1/72<1/36\). The periodic normalizer on the quotient in these units is at least one.

For a local test after integrating the raw draws, keep a first arc of length \(bL^t/2\) containing its support in the current direction of length \(s=n_\mu L^t\). Place the temporal star on the other arc. Use \(K_f\le K\) as before for the short first arc, and the static transfer \(A\) of the current spatial periods in bulk units. Then
\[
  |\operatorname{Tr} K_f A^{s-bL^t/2} C|
       \le (\operatorname{Tr} K_f K)^{1/2}
                               (\operatorname{Tr} A^{2s-bL^t})^{1/2}.
\]
The first trace is the tested integral with this direction shortened to \(bL^t\) and the star removed. The last trace is bounded by (357). Choose the identifications at the same position of the query box, retaining its transverse coordinates, moving seams outside it as in (350). Periodic repetition and the margin keep the local test identical under every subsequent change. Perform all four changes, even if some stars are empty. Divide by the original periodic mass and multiply back by the reference normalizations. We obtain (350) with \(\alpha=1/16\) and prefactor \(\exp(o(b))\). Thus (352) still has exponentially small integrated error in \(b\). The same test for a hot face and the cap estimate at \(b\) bound the second integral in (356). Apply XXIX.1 upward from the quotient at good \(v\), lifting its rules with \(v\) fixed to the \(d\)-cube. This gives the upper comparison in (356) by the proof of (354). Note also that \(W=Z\exp(-p_k L^{4t} V)\) satisfies (357). Thus the additive error in (356) remains exponentially small in \(b\) in **bulk** units.

RESULT: Proved the two-way comparison (354) conditional on the unrefereed input statements and the compact floor (344). It expresses the small-box twisted marginal using the untwisted functional on a cover, with error exponentially small in the stopped side in periodic units. No long-distance untwisted entrance or JW proof.

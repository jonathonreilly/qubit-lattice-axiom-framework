> **Expert prompt · David Brydges** (my formulation, not a quotation)  
> Build a two-scale comparison for the full noisy experiment. Price the information lost at each scale conditional on everything already read. Marginal bounds miss shared randomness, compactness loses the rate, and a uniform bound on every history can spend the budget on rare events. Test a hidden bit first. Then fix the coarse experiment, prove what survives the ordered limits, and isolate the first unpaid term.

# X · row 2587

**Completed author return · X remains open.** The continuation is §§16–23. On the named construction inputs the actual projected fourth-order insertion and clean tangent test now cost at most \(\exp(-H^\gamma)\) for each fixed \(0<\gamma<2\), with \(H=\exp((\log\log b)^2)\) and \(b\asymp\log d\). Equation (111) gives the corresponding per-site comparison on the supplied cube. Equations (110),(114),(116) show a genuine large-field loss in either posterior taken separately. The signed price (96) and its exceptional-output counterpart (118) remain unpaid at mesh-power accuracy. Equations (120)–(122) give the budget and the surviving square case. There is no proved positive \(\alpha\) for the observed bands. The results are author proofs for check C, conditional on the inputs detailed below.

**First pass · X remains open.** On the named construction inputs, §§6–8 prove a power for the principal link derivatives through order four and the loop Hessian. The real action bound (52) still loses to growing volume. The calibrated log-density comparison (61) uses one common kernel at each step. The first unpaid term tested here is the conditional cumulant (65) in (67). For the full joint comparison the sufficient quantity is (45), including its exceptional backgrounds. No positive \(\alpha\) or improvement in (O) follows yet.

**ARGUED — choice of question.** I see no reason to replace the Clay goal. Its short formulation in the brief needs a specification of the theory and of the observables that detect its spectrum. A comparison between cutoffs would be an input to a route to that goal. It would not by itself construct the theory or establish its gap. I would ask how much of the *joint experiment* the allowed local readers can simulate before demanding control of the underlying fields. I take SU(2) first because this is a concrete quantitative question with a proposed use for the answer. No purchase, account or public action is needed for this approach.

## 1. First test, before estimating an error

**CITED.** PLAN means LANE/library/next-plan-2583-astra63.md, C0 its -check.md, LANE the staged .claude/science/physics-loops/ym4d-hard-route-20261030. I use PLAN:71–99,232–246,475–561 with C0:49–57,86–92,106–112 and the scope in the footer. BUILD means LANE/ym4d-fresh-attack-astra63/build.md. Statements below marked PROVED about the matched construction are implications on the named inputs throughout. No base replay.

**ARGUED — preregistration.** Test the inference from small changes of local conditionals after seeing all the other readings to small forward KL. Use a hidden sign shared by many noisy plaquettes on both sides. Let only the *correlation of the signs* vary with cutoff. Reject the inference if the full conditionals have exponentially small mean square change while a prediction on the second side given the first still changes at first order in the correlation. Test also whether deleting earlier outputs from (19) loses a first-order displacement after enough weak observations.

**PROVED — analytic falsifier, including gauge averaging.** In either band make \(r\) disjoint squares. In band one put central holonomy \(S\) on every square, in band two put \(T\), for signs with law \((1+\theta ST)/4\), \(|\theta|\le1/2\). Realize this by placing the sign on one link per square and identities elsewhere on the square, and applying independent Haar vertex gauges. On additional links one can put independent Haar predictors. Use PLAN:511–515 with a fixed positive coefficient on every link. A signed square produces a normalized real trace \(V\in[-1,1]\) with mean \(a S\) or \(a T\), \(a>0\). Indeed the conditional mean quaternion on each link is the unit predictor times a positive scalar by rotation invariance and pairing opposite hemispheres. The trace of the ordered product, reversing links as necessary, then has that mean with \(a\) the fourth power of the scalar, by multilinearity and independent noises. The square readings are independent given the signs because the squares use disjoint vertex sets.

All one-band laws agree. In the order first band then second, the prediction of the first second-band trace is \(a\theta\,\mathbb E[S\mid\text{first band}]\). Its change has squared mean at least \(a^4(\theta-\theta')^2\), by testing the posterior mean against one first-band trace and using Cauchy–Schwarz. The corresponding joint KL is at least half this amount by tilting the bounded trace (log moment has second derivative at most one). In link order this KL is charged somewhere among the first square's four links. Taking independent groups adds the costs.

In contrast, with any one link omitted, the other intact squares on each side still identify both signs with error at most \(2\exp(-(r-1)a^2/2)\), by taking signs of the sums. The bound follows by applying the same log-moment estimate to independent traces. Under the first prior the expected posterior mass off the true sign pair is at most twice the decision error, by drawing from the posterior and comparing both draws to the decision. Under the second prior evaluated on the very same data the posterior masses increase by at most a constant, by the bounded prior ratios. Conditional on the sign pair the link prediction kernel given the other observations is identical in the two laws and bounded in density. Thus even the sum over the squares of the mean squared density differences for the full one-link conditionals is \(O(r e^{-c r})\). This eliminates an unpriced change from past to full conditioning. It is a channel test only.

For (19) take instead a fixed reference predictor and a displacement \(\delta S v\) repeated on both sides, \(v\) a fixed unit vector, with reference zero. The fine predictors have length \(\delta>0\). The reading along \(v\) has mean \(b(\delta) S\) with \(b(\delta)/\delta\) tending to the strictly positive Haar variance by differentiation. After \(r\) earlier outputs the same decision error bound with \(b(\delta)\) applies. Hence the squared conditional mean in (19) has expectation \(\delta^2(1-o(1))\) when \(r\delta^2\to\infty\), whereas deleting the past gives zero. Here the last reference noise is Haar. Both tests are symbolic for arbitrary parameters. They use no numerical enumeration and imply no failure for Wilson fields.

## 2. Data and proposed attack

**CITED — scope.** I take the *same* supplied November choice and reselected histories as in PLAN:73, including the common thermal/field refinement and the recovery hypotheses (C0:129–142). November paths below are relative to _releases/OpenAI-YM-20261104/lean/YM. My citations to further estimates in BUILD state explicitly where I need those construction inputs. They have not been independently checked here. In particular, a use of screening is within one history. I do not take any between-horizon estimate as supplied.

**PROVED — schedule and calibration.** Use the Wilson energy, normalization and \(\kappa\) of PLAN:31–35. Write \(d_i\) for calendar denominators in this section, reserving \(d=d_n\) for the finite reference. For horizon \(n\) and tuning index \(p_0\) take the actual Wilson \(\beta_n(n,p_0)\) tuned on the supplied period \(P(p_0)\). At that bare value use the *auxiliary* history on a single sufficiently large fixed supplied cube \(Q\) throughout, writing \(\beta_l^{n,p_0}\) for its scalar at level \(l\). Fix the choices of the histories once, for countably many pairs. Use them also as forward kernels on rectangles. In particular there is no retuning on the measuring rectangle. The input here is BUILD:8085–8114,8412–8425,8729–8754,8812–8829,8866–8892,8935–8937. Choose \(Q\) also large enough relative to a smaller fixed supplied side for BUILD:12116–12124,12169–12191. All cubes and the sides below are from or aligned with this one calendar. The bounded spread and bounded shift results concern the *same horizon*, which suffices here.

For all tuning indices the selected bare coefficient obeys
\[
  \beta_n(n,p_0)=\bar\beta+\kappa\log d_n+o(\log d_n).
\]
Indeed sum the drift bound from level zero. For each fixed lower stage \(J_0\), the portion where stage is smaller costs a fixed constant by divergence of the stage. The rest costs at most \(J_0^{-2}\log d_n\). Now let \(J_0\) grow. See RG/History.lean:70–78,88–109,199–231 and the slope identification of PLAN:35 and C0:36. The bounded auxiliary shift leaves this upper slope unchanged. Also \(d_{i+1}\ge3d_i\) and \(\log d_{i+1}/\log d_i\to1\), since the factor is eventually at most \(\log\log b_i\) by BUILD:8418–8425, where \(b_i=\bar\beta+\kappa\log d_i\). This is the full schedule, before extracting any subsequence. For a candidate \(\alpha>0\) take \(t_*\) a sufficiently large dyadic multiple of \(Q\), \(t=2^j t_*\), \(L=2t\) and \(n=\max\{i:d_i\le t^{1/\alpha}\}\). Thus \(d=t^{1/\alpha+o(1)}\) from below. Reuse of a denominator at consecutive times is harmless. The comparison below will require estimates at all these horizons even if the fine refinement is sparse.

Fix the observation level \(m\) and the logarithmic bands as in PLAN:75. Fix \(0<\sigma<1\), set \(k=\max\{i:d_i\le d^\sigma\}\), and write \(s=d_k=d^{\sigma+o(1)}\). Take one further common refinement, first in the fine mesh at each tuning period, then in period. Retain the ordered limits of the scalars at every fixed level above \(m\) of the auxiliary histories. This is possible simultaneously by countability and the compact bands. Retain the ordered limits of the observed laws on all the stated rectangles, as in PLAN:546–550. Use the same refinement for the entire argument.

My reference on the measurement torus starts with ordinary Wilson bonds at horizon \(n\). It uses its actual auxiliary history down to \(k\). From \(k\) down to \(m\) it uses the calendar kernels with the **ordered limiting scalars** just selected, frozen before measuring. These are deterministic parameters only. The remaining choice of the finite tuning index is specified below. Nothing in a reading uses a target marginal. At each step sample independent frame tags according to the actual patch probabilities, bond tags conditionally independently given frames and input according to that step, and independent Haar-based link noises with density proportional to the exponential of minus the coefficient times the price about the tagged prediction, using that step's scalar and the common penalty. Use fresh randomness throughout. See RG/History.lean:79–82,111–125 and BUILD:8108,12201. This is a translation-covariant rule on the corresponding block grids. Compute only the backward cones of the requested bonds. By BUILD:8225–8230,16157–16174 their physical thickening is bounded for fixed high \(m\), independently of the horizons. Both intervening gaps are at least \(t/4\) in physical units eventually. The two computations then use disjoint slabs and independent seeds given the reference field.

At fixed \(t\) the fine experiment can use the same frozen lower kernels at vanishing cost in its ordered limits. For a fixed input and tags the log density of any one noise changes by at most twice the price bound times the coefficient change, including normalization. The tag law is unchanged. Sum over the finite lists of lower steps (even the entire rectangle), integrate, and use convergence of the scalars in the prescribed order. This gives a multiplicative \(e^{\pm o(1)}\) comparison, with no claim of a rate uniform in \(t\). This is why a separate convergence rate for the low-level calibrations is unnecessary. The original fine data and the recovery statement still refer to the actual histories.

## 3. Two folds that retain cancellations

**PROVED — deterministic lemma.** On a rectangular torus in dimension four let \(S\) be the sum of all translates of a site rule, invariant under the coordinate reflections about the site. It uses only vertices and bonds within radius \(R\), in the maximum metric. Take a smaller cube of side \(q\) divisible by four, \(q/4>2R+2\). All lengths here are in the same grid units. A bond traversed backwards is inverted. Denote spatial averages (including the time direction) by an overbar.

On each axis map the circle of \(q\) steps to an interval in the original circle by either one return trip of outward length \(q/2\) or two return trips of outward length \(q/4\). Use the product map on vertices and pull back bonds. Average the resulting \(\bar S\) on the small torus over all starting translations of the map on the large one. Denote the answer by \(A(h_1,\ldots,h_4)\), where \(h_i=2,4\) counts turns. Then
\[
  \bar S_{\rm large}
   =\sum_{h\in\{2,4\}^4}\left(\prod_i c(h_i)\right)A(h),
                 \qquad c(2)=2,\quad c(4)=-1.                  \tag{F}
\]
To see it, fix all folds on the other axes. At a centre away from a turn, translation averaging in the axis being folded gives the original axial average with those other folds fixed, by reflection. Within distance \(R\) of a turn it instead gives a number depending on signed distance to the turn and on whether it is a maximum or minimum. Averaging over starts removes the location, and no window sees two turns. There are equally many turns of both kinds. Thus the answer is the old average plus \(h_i\) times one common seam contribution, with the other axes fixed. Apply \(2A(2)-A(4)\) successively. This argument includes junctions at intersections of seams. The absolute coefficient sum is \(3^4=81\). The rule may first be symmetrized over reflections if the sum is invariant.

For later use let \(b=b_k\), \(H=\exp((\log\log b)^2)\), and mark the vertices touching faces of chord above \(\eta=b^{-1/2}H^{1/2}\). This is BUILD:8154–8159. Take connection distance \(D_1=\lceil b^{1000h_0}\rceil\) for fixed \(h_0=40\), cap \(u=\lceil b^{h_0}\rceil\), and \(q=Qs\). If components on the large torus have size at most \(u\), those of the pullback have size at most \(16u\). Each pulled-back plaquette maps to one genuine plaquette with possible changes of orientation or base corner. The map is distance nonincreasing, so each component maps inside a component. A vertex has at most four preimages per axis for the two-trip map in general, but within a connected lifted component it can lie near at most one turn per axis. Indeed the image lies in a cyclic box of radius \(D_1u\), much smaller than \(q/4\). Its preimage in an axis consists of short intervals, possibly joined across a turn. Intervals separated by the excursion to the opposite end cannot be joined by steps \(\le D_1\), as that end is at distance at least \(q/4-2D_1u\) from the near end. Equivalently, a path of steps \(\le D_1\) going past two consecutive turns visits images within \(D_1\) of both extremes, contradicting the diameter bound. Thus at most two branches per axis occur in that component. This proves the count for all sufficiently large \(s\). The same argument works at any fixed multiple of the cap.

**CHECKED by this author with the Lean 4.36.0 kernel.** The finite binary guide in ym4d-X-2587/Folds.lean uses crossover probability \(1/4\) and entries in units of \(1/64\). The test after an earlier positive observation distinguishes \(20/32\) from \(16/32\). The other terms check integer seam cancellation, the corresponding interval arithmetic and finite constants. The geometric and analytic arguments are written proofs. Log ym4d-X-2587/X01.log, exit zero. Verbatim axiom output

~~~text
'hidden' does not depend on any axioms
'cancelTurns' depends on axioms: [propext, Quot.sound]
'oneAxisCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'fourAxes' does not depend on any axioms
~~~

**CHECKED — operational limitation.** The local run used the specified toolchain override, -j1 and -M 4000. Memory pressure gave 82 percent free. The preliminary count showed zero. In the immediate guard the process query failed and the pipeline still returned zero. Follow-up checks found pgrep status 3 and ps and top unavailable in the sandbox. I cannot certify exclusion of another Lean process during X01. I do not treat a failed count as clearance for any further run.

## 4. Which finite error I am trying to pay

Let \(A,B\) stand for two actual horizons and tunings, both above \(k\), with the same fixed \(Q\) and calendar. Write \(\rho_{E}^{a}\), \(a=A,B\), for the density on **all** level-\(k\) links from that experiment on geometry \(E\), using its own auxiliary kernels. \(E=Q\) means the supplied cube, \(E=D\) the measuring rectangle. Unless explicitly indexed otherwise all four laws in this comparison stop at \(k\). They are continuous strictly positive densities, by their final noise. Put
\[
 \begin{split}
 {\cal G}&=\{U\text{ on } Q:\ \text{all }D_1\text{-components of vertices touching a face}\\
 &\hspace{43mm}\text{of chord }> b^{-1/2} H^{3/4}
                         \text{ have size }\le 16u\},\\
 \omega_k(A,B)&=\operatorname{osc}_{{\cal G}}\log(\rho_Q^A/\rho_Q^B).
                                                               \tag{1}
 \end{split}
\]
Oscillation is supremum minus infimum. No pressure constant has to be matched in (1). The empty marked set is allowed, as are a macroscopic number of small components. In particular flags at the clipping threshold are allowed. This is a stronger uniform test than most of the typical histories in X require.

**PROVED below, conditional on the specified within-horizon construction estimates.** There is a fixed \(c_X>0\) from those estimates such that whenever \(t\le s^{c_X}\), \(t\) sufficiently large, \(81(tL^3/Q^4)\omega_k(A,B)\le1\), there is a set of \(D\)-fields carrying probability \(1-O_M(s^{-M})\) under **both** laws, for every fixed \(M\), on which
\[
       \left|\log(\rho_D^A/\rho_D^B)-C_{AB,D}\right|
             \le 81\,\frac{tL^3}{Q^4}\,\omega_k(A,B)
                         +O_M(s^{-M}).                            \tag{2}
\]
Here \(C_{AB,D}\) is independent of the field. The exceptional estimates are uniform even for arbitrarily large finite fine horizons. This is a transfer of a power if one can obtain it in (1). There is no assertion yet that (1) tends to zero. For the distinction between this and a cruder transfer from total variation alone, a tiny exceptional probability of an erroneous log on \(Q\) must remain tiny even after changing *both* law and geometry.

### 4.1 Imports and their status

**CITED, conditional.** Here are the particular construction estimates used for the transfer. I state the dependencies apart from the cleared implications of PLAN. In particular the following more detailed estimates from the staged BUILD are hypotheses of this reduction to the extent they are not already in the admitted base. I do not assign them a new verification status.

* The one-history patch law, bare transfer and bounded spread of §2, the pressure bound (542) of BUILD:9025–9040, and the resulting transfer (545) of BUILD:9067–9081 for a local event. Thus an event fitting strictly inside a half-\(Q\) box, including the original forward cones, of probability \(\epsilon\) on \(Q\) costs at most \(C_Q\epsilon^{1/16}\) on \(D\), in the same experiment. This is for either actual bare parameter separately.
* BUILD:12132–12191, especially (745), for a sum of translates of a common microscopic rule with independent seeds at an aligned centre grid \(d_i\), radius \(<Q/500\), reflected law given the bare field as in (744). Use the version averaged per centre. A failure probability \(\epsilon\) at threshold \(\delta\) on \(Q\) gives at most
\[
       \exp(C t^C)\{\epsilon^{t^{-C}}+\exp(-d_i t^{-C})\}
                                                        \tag{3}
\]
  at threshold \(C t^C\delta\) on \(D\). Enlarge \(C\ge1\) for the fixed data. The largest side is \(2t\le t^2\). The transfer uses only a positive self-adjoint transfer, reversal of the bare paths, (542) with room on the small starting cube, and the stated symmetries and local supports. In particular it may carry a finite real statistic of arbitrarily large size. It is *not* applied to a polynomial error in probability.
* The marked-site tail of BUILD:8212–8216 on the supplied cube, and the thin erasure for simply connected groups of BUILD:8434–8450 including the \(O_G(\eta)\) bound for newly filled faces in its proof. The same estimates apply with the permitted shifts by the trajectory hypotheses in BUILD:8866–8882. For the log approximation I use the supplied-cube part only of BUILD:15196–15225, (920) with its safe set, and the record estimate (832) at BUILD:13679–13687. Take the physical reference size there fixed and the large parameter of §191 fixed, so its lower threshold on \(b\) is harmless. Equivalently the input is the stated bounded local sum approximating the true normalized log outside a null set on safe configurations. I use neither a bound on a signed label divided by a full gas nor a rectangular action representation.
* For posterior locality I use the one-step comparison with pins in the proof of (925), BUILD:15263–15265, from (833) at BUILD:13696–13703,13727–13734 and the pin and collar arguments of BUILD:8916–8933,12219–12230,16174–16180. Only a single site's conditional, given the outputs and any fixed earlier pins of that step, is needed. I spell out the scale below. The final recovery in the consumer uses exactly PLAN:477–483, independently of this use of posterior estimates.

### 4.2 Paying the tail for changing the measure

**PROVED.** On \(Q\), even with either \(a\) chosen, the total number \(W\) of \(\eta\)-marked sites in components larger than \(u\) (joining at \(D_1\)) satisfies
\[
                   \Pr_a(W\ge x)\le C e^{-x},\qquad x\ge1       \tag{4}
\]
for all sufficiently late levels. Indeed, an ordered list of disjoint such components with total \(w\) uses at most \(w/u\) roots at \((Qs)^4\) choices each, at most \(2^w\) compositions, and walks of total length at most \(2w\) with \(O(D_1^4)\) choices per step. The log count is \(O(w\log b+w b/u)\). Each record naming \(w\) distinct sites has probability at most \(\exp(-H^{1/6}w)\) by the cited marked-site bound. Sum over \(w\ge x\). The same counting with one root and \(u+1\) sites, with (545) and a union over roots, shows that on \(D\) the components at the **smaller** threshold \(\eta/2\) have size \(\le u\) except with probability \(O_M(s^{-M})\) for every \(M\). Their witnesses use radius polynomial in \(b\) in grid units plus the forward cone, hence fit the comparison. The count on \(D\) uses \(t\le s^{c_X}\). The inequality \(\eta/2>b^{-1/2}H^{1/8}\) holds eventually. On \(Q\) the same component conclusion needs no change of side.

Assume (1) is at most one. On \({\cal G}\), \(|\log(\rho_Q^A/\rho_Q^B)|\le 2\) eventually, since both probabilities of \({\cal G}\) tend to one and the ratio of those probabilities lies between the extreme density ratios on that set. For arbitrary \(U\), erase the components counted in \(W\). In the thin erasure take \(D_0\) all the \(\eta\)-marked sites, and erase precisely the holes of step \(\lceil b^4\rceil\) that lie in the selected larger components. Every such hole is wholly inside one selected component. At most \(b^3 W\) links change. The new faces have chord \(O_G(\eta)<b^{-1/2}H^{3/4}\) eventually, and the original large faces in the selected holes were in their interiors. Thus the changed field is in \({\cal G}\). The two log densities each change by at most \(C b\) per link, by the last noise bound BUILD:8110–8114. This proves
\[
          |\log(\rho_Q^A/\rho_Q^B)|\le 2+C b^4 W.               \tag{5}
\]
In particular if an event involving the stopped field and *any common kernel on it* has probability \(\le e^{-s^\nu}\) for one law, \(\nu>0\), it has probability \(\le e^{-s^{\nu'}}\) for any \(0<\nu'<\nu\) eventually for the other. Split at \(W=s^\nu/(2Cb^4)\) and use (4) under the receiving law. The use of the higher threshold in (1) is deliberate. Erasure need not put every new face below \(\eta\).

### 4.3 A sum which also works on the folded fields

**PROVED on the cited log input.** Use \(L_a\), the local sum of (920) at \(k\) for experiment \(a\), with its normalized constant from \(Q\), on either grid. We may convolve it with independent small central rotations of the links, meaning conjugation-invariant probability densities supported in a sufficiently small ball about the identity, invariant also under inversion. Convolve the **log sum**, performing the integration, not keeping samples. Use the same radius on both grids. This preserves locality and reflection symmetry and only the local summands have to be integrated. For two reasons the following version can be used:
\[
 \begin{split}
 \Pr_{Q,a}\{|L_a-\log\rho_Q^a|>e^{-s^\nu}\}&\le e^{-s^\nu},\\
 |L_a(V)-\log\rho_Q^a(V)|&\le e^{-s^\nu}
 \quad\text{if the }\eta/2\text{-components of }V\text{ have size }\le16u .
                                                               \tag{6}
 \end{split}
\]
Here and below a fixed positive exponent can decrease. To check the second line, in BUILD:15205 take \(r=\lfloor s^{1/12}\rfloor\). Safety prohibits a witness (830), BUILD:13651–13656, at scale \(r/100\). For any connected set of \(n'\ge r/400\) sites containing whole primary components, the total of the fourth powers of their sizes is at most
\[
                   (16u)^4(1+2n'/D_1).
\]
Indeed within a \(D_1\)-component the fourth powers sum to at most the fourth power of its size. First visits of distinct \(D_1\)-components in a doubled tree cost \(>D_1\) steps between visits. The bound is \(<n'/b^{80}\) eventually. This works for every sufficiently small perturbation, since its \(\eta\)-marked sites lie among the original \(\eta/2\)-marked ones. The safe-set estimate before convolution is pointwise up to Haar null sets, by BUILD:15205–15225. The convolution removes those sets even when a folded field lies in one. Choose support so the change of \(\log\rho_Q^a\) is smaller than the tolerance, possible by continuity on the finite compact space. For the first line one only needs the absence of the same heavy witness for the sites at threshold \(\eta/2\). They satisfy (515) by the marked-site bound. Sum (832) over roots and \(n'\ge r/400\) to get \(e^{-s^\nu}\) for some \(\nu>0\), decreasing it also for the error of (920). All exponent choices are independent of both horizons.

Apply (F) to \(L_A-L_B\) on any \(D\)-field with the smaller-threshold component bound \(u\). Subtract the midpoint of the extreme log ratios in (1) from the cube sum by a constant site assignment. Every fold satisfies the second line of (6) and belongs to \({\cal G}\). Thus for a constant \(c_{AB}\) on the cube,
\[
  \left|(L_A-L_B)_D-\frac{tL^3}{Q^4}c_{AB}\right|
       \le 81\frac{tL^3}{Q^4}\left(\omega_k(A,B)/2+2e^{-s^\nu}\right).
                                                               \tag{7}
\]
This comparison does not evaluate a typical-posterior estimate on any of the folds.

### 4.4 A local reverse experiment and its likelihood

**PROVED on the stated one-step input.** This step prevents an error probability at \(k\) being multiplied by the number of microscopic bonds of an unbounded finer horizon. Write \(N_a\) for that horizon. Use step \(l\) for \(l\to l-1\) in the original forward direction. Retain the variables \(D_l\) of BUILD:8900–8910 (tree field coordinates, separated gauges and the tags of that step). They restore ordinary links locally and their field reference is product Haar. Use uniform tag bases. Write \(K_l^{\rm aug}\) for the localized density of the tags and noisy outputs against these bases.

Use the following precise one-step bound in the reverse direction. With \(r_l=\lceil d_{l-1}^{1/2}\rceil/d_{l-1}\) the true conditional of a coordinate of \(D_l\) given the entire \(U_{l-1}\) and a fixed earlier subset of \(D_l\) differs in mean TV by at most \(\exp(-d_{l-1}^{\nu_0})\) from the \(Q\)-conditional given those data within \(C r_l\), for a fixed \(\nu_0>0\). This is used on \(Q\) and \(D\) separately, within model \(a\). More explicitly, on \(Q\) use \(w_l=\lceil d_{l-1}^{1/2}\rceil\) in the cited comparison with common pins. The factor in (833) has exponent \(w_l^{1/5}/b_l^{210}\), which dominates a positive power of \(d_{l-1}\) after absorbing counts at that level. The tag pins use the clean-branch argument of BUILD:12228,15263,16176. Giving the *entire finer annulus* costs the sum over finer levels by the synthesis at BUILD:8931–8933. This sum still has that form since \(d_{l+i}\ge3^i d_l\). Thus the mean comparison holds also if given the separating annulus between \(120r_l\) and \(130r_l\) in addition to the local outputs and pins. On \(D\), the conditional of the interior with this annulus is the same integral by the unintegrated product specification, since the ranges of all factors inside it are \(o(r_l)\). Its TV distance from the \(Q\)-conditional using just the local outputs and pins is a bounded local test. Transfer by (545), then project away the annulus using convexity. The other data outside it do not change the separated conditional. This is the argument of BUILD:12230 with (545), avoiding a bound on the physical diameter by a power of \(b_l\). It retains arbitrary prescribed earlier tags and variables, without a supremum over their values.

Construct \(R^a_E(dW\mid o)\), a trial law for the full finer history given \(o=U_k\), for \(E=Q,D\). It is used only to prove the comparison. Reveal levels \(l=k+1,\ldots,N_a\) in that order. Let \(i(l)\) be the largest index with \(d_{i(l)}\le d_{l-1}^{1/4}\). Tile by cells of physical width \(1/d_{i(l)}\) and use the \(2^4\) colors given by parity of the four cell indices. The number of cells is even on every axis. Within a color visit the cells in parallel, using fixed relative coordinate orders inside each cell. At each draw use the just described \(Q\)-conditional given the nearby outputs and earlier pins, with a probability-density default on null input data. It is permissible to choose finite measurable versions and sample them by independent uniform seeds. Indeed the laws have densities on the finite products, and we can complete a zero denominator by a uniform draw. For an equivalent serial order the previous cells of that same color have no coordinates in the query, since \(C r_l\ll 1/d_{i(l)}\). All earlier-cell choices are deterministic.

Let \(R^a_E(W\mid o)\) also denote the resulting product density. If \({\cal P}_E^a\) is the true joint law, then
\[
 d_{\rm TV}(\rho^a_E R^a_E,{\cal P}^a_E)
     \le C tL^3\sum_{l>k} d_l^4\exp(-d_{l-1}^{\nu_0})
     \le e^{-s^{\nu_1}}.                                        \tag{8}
\]
Replace conditionals from last to first, so every mean is taken in the true experiment. The earlier levels beyond the immediate output provide no further data for the true reverse draw by the forward Markov property. The last estimate uses \(d_l=d_{l-1}^{1+o(1)}\), geometric growth and polynomial \(t\) in \(s\). In particular no factor \(d_{N_a}^4\) multiplies an error at level \(k\).

For fixed seeds the **draw itself** up to level \(l\) depends only on \(o\) and seeds within distance \(C'\sum_{v=k+1}^l 1/d_{i(v)}=o(1)\). Within a color a dependence can travel the width of one cell plus the query distance. Reconstruction between levels uses a bounded number of blocks. The series is bounded by a constant times \(s^{-1/5}\) eventually by the spacing estimate. Use a common grid \(d_i\) with \(i=i(k+1)\) for grouping local terms and the independent seeds. Because all calendar ratios are odd, the coloring can be kept periodic under translations by **two** such grid spacings. For the use below we arrange invariance under **one** spacing as follows. Use a common independent array of seeds and also run the translated algorithms for all parity shifts of this first grid, translating the seeds and measured inputs together and translating back. Translation by one spacing permutes these versions, since the period on every finer cell grid divides two first-grid spacings. We will average their *log statistics*. This avoids any global random choice of a grid origin.

Write \(H_a\) for the bare Wilson cost including its coefficient and \(Z^a_E\) for the bare partition function. For \(o\) and a trial draw from the seeds take
\[
 J^a_E=-H_a(U_{N_a})-\frac{v_E}{Q^4}\log Z^a_Q
       +\sum_{l>k}\log K_l^{\rm aug} -\log R^a_E(W\mid o),
 \qquad v_Q=Q^4,\quad v_D=tL^3 .                                \tag{9}
\]
Products here and below stop at \(N_a\). Use a large finite negative value for a zero *local numerator* log, giving an additive real statistic on every input. Values off the sampled support of a trial factor can be assigned finite defaults. There is a small qualification about zeros, addressed just below. This statistic is a sum of local terms with the same rule on both grids, because each conditional density is evaluated at the generated local history. Retain the log of the full normalizing constant **per physical volume** as a site assignment. Average (9) over the parity shifts and coordinate sign changes, acting on inputs and seed cells. Call the average \(\bar J^a_E\) (here the bar averages versions, with no division by volume). Conditional on the stopped field, reflection of the field preserves the law of this averaged statistic by permutation of independent seed cells. It has an additive rule on the aligned \(d_i\) grid, with radius \(o(1)\). Conditional on the bare input of either model producing \(o\), the needed reflected-law identity follows from covariance of that model's integrated forward kernel, BUILD:12193–12201. The \(L_a\)'s have the same covariance. Each forward randomization can be included as independent seed arrays on the same grid, with forward scope \(o(1)\). Thus (744) concerns a *law* of the whole sum, with no need for a pointwise reflection rule for tags.

Here are both directions of control. Put \(c^a_E=\log Z_E^a-(v_E/Q^4)\log Z_Q^a\). For the numerator with its true zeros,
\[
         \mathbb E_{\rm seeds}\exp(\bar J^a_E(o))
                         \le \exp(c_E^a)\rho_E^a(o).              \tag{10}
\]
For one version cancel the trial density on its support, integrate the unnormalized joint and then use covariance under translations and reflections for the other versions. Jensen gives (10) for the average. For the finite-log convention, one can instead use (10) with an additive \(e^{-s}\) on the **log** right side. Indeed replace every zero numerator factor by a common \(\epsilon>0\). On each of the two finite tori the product integrals change by at most \(C_{\rm finite}\epsilon\), uniformly in \(o\), by telescoping products of bounded factors on probability bases. The true right side has positive minimum. Take a single sufficiently small \(\epsilon\) for the two tori and all versions. This choice affects no range and no exponent. One may choose it using the uniform trivial lower bound from the bare action and last noise. No normalization of the altered numerator is made.

On the own law \(\rho_E^a\) and the independent trial seeds, with probability at least \(1-e^{-s^{\nu_2}}\),
\[
              |\bar J_E^a-\log\rho_E^a-c_E^a|\le e^{-s^{\nu_2}}. \tag{11}
\]
For one version, prior to the change of zeros, the exponential of the difference is the ratio of the true joint density to the trial joint density on the sampled support. Its deviation from one has first absolute moment at most twice (8). Markov's inequality at the square root tolerance also excludes sampling a zero numerator except on the exceptional set. Take logs on the remaining event and union over the fixed versions. No sup bound on (9) entered.

### 4.5 Crossing the two models without assuming overlap on the large box

**PROVED.** On \(Q\) in model \(a\), (6) and (11) imply that \(|\bar J^a_Q-L_a|\le e^{-s^{\nu_3}}\) except with probability \(\le e^{-s^{\nu_3}}\). The law of the seeds for this test given \(o\) is the same when \(o\) is obtained in model \(b'\ne a\). By (5) the failure estimate therefore also holds on \(Q\) with the **other** model's field, decreasing \(\nu_3>0\). Apply (3) to this statistic, under the bare law generating the field in each case. Group all assignments by \(d_i\)-centres and divide by their number for the test on \(Q\). The number on \(D\) is just \(v_D/Q^4\) times as large. Thus for some \(\nu_4>0\), with either true field on \(D\),
\[
           \Pr\{|\bar J_D^a-L_a|> e^{-s^{\nu_4}}\}\le e^{-s^{\nu_4}}.
                                                               \tag{12}
\]
For example take any \(c_X>0\) with \(3 C c_X<\min(\nu_3,1/5)\), using (3) with the enlarged constant and \(d_i\ge s^{1/5}\). Both powers in its negative exponent then dominate \(t^C\) by a positive power of \(s\), and its threshold factor and volume ratio cost only powers. This restriction on \(\alpha/\sigma\) is real for this proof.

Integrate the failure probability of (12) over the fields and discard those with conditional failure bigger than its square root. On every field left, (10) implies
\[
          \log\rho_D^a+c_D^a \ge L_a-O(e^{-s^{\nu_5}})
                                                               \tag{13}
\]
for a fixed \(\nu_5>0\), under **either** field law. Under its *own* law equality within that error follows directly from (11)–(12), by projecting the successful event. In particular no assumption about the mass under a trial exponential is necessary.

For clarity, the immediate conclusions have different exceptional sets. Write \(r=\log(\rho_D^A/\rho_D^B)\), \(c=(v_D/Q^4)c_{AB}-c_D^A+c_D^B\), and
\(\Delta=81(v_D/Q^4)\omega_k/2+O(e^{-s^{\nu_6}})\), with the error chosen positive. By (7) and (13),
\[
         r\le c+\Delta\quad\text{off an }A\text{-exception},\qquad
         r\ge c-\Delta\quad\text{off a }B\text{-exception}.       \tag{14}
\]
Both exception probabilities are \(\le\epsilon=O_M(s^{-M})\) for all \(M\). Integrating the first inequality under \(A\) after exponentiating \(-r\), and the second under \(B\) after exponentiating \(r\), yields \(|c|\le\Delta-\log(1-\epsilon)\). If \(\Delta\le1\), the intersection of the good sets has both probabilities at least \(1-O(\epsilon)\), since on the first set \(dA/dB\le e^{2\Delta}/(1-\epsilon)\) and conversely on the second. This proves (2) in the small-error range needed below. **Qualification to (2) for large errors.** For unbounded \(\Delta\) what this argument gives is (14) and an intersection loss at most \((1+e^{2\Delta}/(1-\epsilon))\epsilon\). In that range use (14) alone. There is no claim of a two-sided common set with superpolynomial accuracy for arbitrary large \(\Delta\).

## 5. Fixing the remaining scalar for the actual reference

**PROVED, using the same-history sensitivity input below.** I take the reference tuning period to be \(Q\), with a deterministic correction of its Wilson coefficient. This is an alternative calibration under PLAN:77. Write \(x_k\) for the chosen fine ordered limit of \(\beta_k^{N,p_0}\). All the ordered limits here and in §2 are chosen on one refinement, before the comparisons. By Running and the bounded shifts, \(x_k=b_k+o(b_k)\), and the central trajectory at \(n,Q\) has the same asymptotic. Set
\[
               e_k=x_k-\beta_k^{n,Q}=o(b_k).
\]
Change the *top* Wilson parameter at \(n,Q\) by the unique \(z\) in \([-2|e_k|,2|e_k|]\) which gives \(x_k\) at \(k\) under the same partial-history recipe. Use zero when \(e_k=0\). The reference bare parameter is now \(\beta_j=\beta_n(n,Q)+z>0\), and on both slabs it uses this corrected history down to \(k\), then the frozen rule of §2. All claims about that choice are for sufficiently large \(j\), as allowed by starting later. Its scalar at \(k\) is matched exactly. No extrapolation of this history as a selected one to level zero is required.

Here is why the correction exists. **CITED input** is BUILD:8835–8864 (532),8866–8882,10919–10930, for two trials of one Campaign at common horizon and period. The coordinates used there are also visible in FullVolume/Gain/Motion.lean:40–67, FullVolume/Table/Vola.lean:20–37 and FullVolume/Gain/Rate.lean:78–103. The top shifts in that interval are \(o(b_k)\), so the entire strip above \(k\) stays in (531) by the downward induction of (533), as in BUILD:10930. For any two shifts \(z,z'\) let \(h_l\) be the difference of their level scalars and \(H_l^*=\max_{i\ge l}|h_i|\) up to the top. By (532) and increasing \(b_i\), the normalized activity distances are at most \(H_l^*/b_l^{31/32}\) throughout that suffix. Hence
\[
 |h_l-(z-z')|\le C H_l^*\sum_{i\ge l} b_i^{-1/10-31/32}
                 \le C' b_l^{-11/160}H_l^* .
\]
Here \(b_{i+1}-b_i\ge\kappa\log 3\). Taking the maximum shows \(H_l^*\le2|z-z'|\) eventually. Thus the scalar map at \(k\) is continuous, strictly increasing with secants \(1+O(b_k^{-11/160})\). Its range covers the target by the intermediate value theorem. In particular \(z=e_k+O(b_k^{-11/160}|e_k|)\). Since \(z=o(\log d)\), the required limsup of the bare slope is \(\kappa\). The top change is in the reference only. The tuning periods of the fine run still go to infinity *after* the inner limits.

### 5.1 Shift costs in §4

**PROVED conditionally.** Here the shift might grow. There are three places to check.

1. On \(Q\), the same representation, support, marking, erasure and reverse comparisons apply through \(k\), by (531) and the construction estimates in §4.1. For (920) one may take the parameter window of BUILD:15185–15196 with size parameter \(\exp(1+|z|)\) times a fixed sufficiently large constant, because \(b_k/(1+|z|)\to\infty\). The resulting power of \(s\) in the error is fixed. The proof of (920) at the single parameter uses just the late-level bounds, in particular no derivative in the bare shift.
2. Use (669) of BUILD:10919–10930 for the shifted *bare* law. The multiplier on the thermal-log bound and the pressure-difference bound is \(e^{O(1+|z|)}=s^{o(1)}\). Choose the fixed supplied \(Q\) large enough relative to the starting side of (669) too. This changes the prefactor in the local transfer (545) to \(\exp(s^{o(1)})\), which preserves the stretched exponential estimates in §4.4. In (3) replace the prefactor by \(\exp(C t^C s^{o(1)})\). Indeed the one-doubling estimate (742) at BUILD:12132–12167 costs a fixed power of \(M\), with an absolute probability exponent. At the shortest time of that estimate \(\log M\le C t^3 s^{o(1)}\) by (669). The same number \(O(1+\log t)\) of doublings, and the seed comparisons of BUILD:12187–12191, therefore have this new prefactor, with the power losses unchanged up to enlarging \(C\). This is absorbed by the strict margin used for (12).
3. For moderate components on \(D\) the preceding prefactor alone could destroy the estimate. Here is a more local calculation. Test a specified connected list of \(u+1\) sites at threshold \(\eta/2\) with its forward cones, in a cell of physical side \(a=1/d_r\), \(r\) the last level with \(d_r\le s^{1/2}\). The test fits strictly inside since its level-\(k\) width is polynomial in \(b\), and we can translate the cell by \(k\)-grid sites. Apply the site-reflection inequality on the original torus to repeat the test in all cells with alternating reflections. The parity in each direction is even. With \(n_E=v_E/a^4\) cells this bounds its probability to power \(n_D\) by the full reflected product expectation on \(D\). One proof is the maximizing-pattern argument of BUILD:8232–8240, allowing the mark in each cell to be the predetermined reflection of the original one. Reflecting across a cell cut then always gives the prescribed mark. Different cells use disjoint seed cones. Compress the *unnormalized* array along each axis to \(Q\), using the right side of (544), BUILD:9053–9065, with half side \(Q/2\) and remainder zero. Indeed \(Q/(2a)\) is even so the second half is the adjoint of the first. This gives
\[
   \Pr_D(\text{test}) \le
       \exp\!\big(a^4(f_Q-f_D)\big)
       \Pr_Q(\text{all reflected tests})^{1/n_Q}.
\]
The first exponent is \(s^{-2+o(1)}\). The last probability is at most \(\exp[-H^{1/6}(u+1)n_Q]\) by the distinct sites on \(Q\). Union over roots and walks as in (4) now pays every power. This avoids claiming uniformity under growing offsets of the constant in (545).

### 5.2 Direct return to the observations

**PROVED.** Define \(\Omega(n,k)\) by (1) between this calibrated reference and the ordered fine limiting level-\(k\) density **on \(Q\)**. The latter exists on our common refinement, which we take also for these countably many laws. At fixed \(k\) the last noises imply a common lower bound and a common modulus of continuity for the densities, by the bounded parameters and compactness. Finite nets and extraction therefore give uniform density convergence, first at each period, then in the outer limit. Consequently the log oscillations converge in that order. The input in (1) can equivalently be estimated uniformly on the corresponding finite tails.

If \(t\le s^{c_X}\) and \((tL^3/Q^4)\Omega(n,k)\to0\), then
\[
 {\cal L}\,D_{\rm KL}(P_{N,t}\Vert Q_{j,t})
       \le C (tL^3/Q^4)^2\Omega(n,k)^2+O_M(s^{-M})                \tag{15}
\]
for all \(M\). In fact, apply (14) in the ordered tails at fixed \(t\). On the common set of (2), with the probabilities normalized there, the log ratio is bounded in modulus by \(2\Delta\) since its oscillation is at most \(2\Delta\). Its divergence is \(\le(e^{2\Delta}-1)^2\) by the chi-squared bound. Splitting off the complement in the original integral costs \(O(\epsilon)\) for renormalization and \(O(\epsilon b v_D s^4)\) for that integral, since each full stopped log density has that absolute bound by (496) or final noise normalization. This proves the same estimate for the stopped laws. Push through the *common* frozen kernel for both complete bands and use data processing. Restore the fine lower kernels by §2, taking the ordered limits at fixed geometry. For instance the bounded positive last densities at this fixed geometry make the KL continuous under the multiplicative perturbation there. The argument bounds fine-to-reference divergence, with no use of reverse KL to infer (17).

Thus a power \(\Omega\le d^{-r+o(1)}\) would give
\[
   0<\alpha<\min(\sigma c_X,r/4).
\]
At \(L=2t\) the scaled loss is \(O(t^8 d^{-2r+o(1)})\), equivalently an observed KL upper cost per listed bond of \(d^{-p+o(1)}\) with \(p=2r-5\alpha\), since the number is of order \(L^3(1+\log t)\). The logarithm is in this count. The division by \(t^3/L^3\) in converting the scaled budget back to total KL is a constant here. In particular \(p>3\alpha\) on that range. The fourth physical power before squaring in (15) is the price of my stronger full-torus comparison. There is no extra factor for the number of observed histories. By contrast (X1) would pay the three-dimensional count directly. To implement (O), if the displayed positive range were proved, one could use any strict interior value with \(\kappa K_e\log2/\log\gamma<1+\alpha\), including all tails in \(K_e\). This section assumes neither R nor H.

## 6. An actual power for the kinetic quadratic form

**PROVED on the finite quadratic identities identified below.** There is a power for a specific part of (1). Use the Hessian \(P_k^N\) at the identity of the **unclipped principal action divided by its scalar**, omitting the loop array without that scalar and all activities. In other words use the Hessian of PCalc/Chart.lean:22–30, mainTerm. The cubic and quartic channels do not enter that Hessian. The norm here is the counting \(\ell^2\) operator norm on the entire \(Q\) grid at level \(k\). For \(N'>n>k\),
\[
          \|P_k^{N'}-P_k^n\|
             \le C (1+J(n+1)) (d_k/d_n)^2 .                      \tag{16}
\]
The constant is independent of volume, the extent of the finer continuation and both tuning indices. In particular this pays a power for the change of a quadratic coefficient in an **actual representation**. It is not a bound on the Hessian of the entire log density.

**CITED — quadratic identities used.** The path is fixed at given \(N,l\) also for the displaced histories, by Shoot/Criteria.lean:65–78,88–106, FullVolume/Table/Vola.lean:35–37 and the prescription of BUILD:8851–8859. For the identifications of the principal action use BUILD:8766–8773 and the following November paths.

* Gauge/Colors.lean:45–74, Gauge/MatrixGroup.lean:116–119 and Gauge/Curvature.lean:53–76 give the Euclidean color metric, quadratic price \(|a|^2/2\) in exponential coordinates, and first variation of projected curvature. See RG/PathActions.lean:145–166,174–177,208–229 for the distinction between the actual channels and mainTerm.
* Integration/WilsonConditionalTaylorKineticHead.lean:18–32,49–67, Integration/WilsonConditionalTaylorBulkHistory.lean:21–43,53–76 and Next/FREE_KERNELS/Rack.lean:64–78 identify the principal quadratic with the degree-zero-in-coupling recursion, starting with Wilson, unchanged by the scalar rebooking at that order. In FormalBulk08/Reef/Mouth.lean:48–89 the ordinary quadratic plus predictor penalty in free tree coordinates is completed to a square with remaining quadratic the next kernel. FormalBulk08/Reef/Mount.lean:17–43 gives the positive definite free precision and the same completion. I use this algebraic identity as supplied, without an estimate on a positive-order Taylor error.
* The predictor derivative follows from RG/Block.lean:31–48 and RG/Patch.lean:44–55,77–91,102–116,142–179. Near identity both strict minimizing branches apply. The rooted frame Hessian is positive definite since the sum of squares of all pair differences vanishes only for a constant, pinned at the root. The predictor Hessian in its center is the identity by the sum of weights. Thus the minima near identity are smooth by the implicit function theorem and compactness (the identity minima are unique). Differentiating the squared-distance minimum for the predictor gives the weighted sum of connector differentials. The two frame terms are the same weighted site function at the initial and terminal centers with opposite signs, hence a coarse gradient. The remaining map, in coordinate \(\mu\), takes the straight sum along \(\ell\) fine links averaged over offsets with weight the \(J\)-fold convolution of a centered uniform \(\ell^4\) block. Here \(\ell=d_{i+1}/d_i,\ J=J(i+1)\) at step \(i+1\to i\).

**Proof of (16).** Suppress the identity on colors. At each scale quotient by the link gradients and the constant one-forms, using orthogonal complements for representatives. Write \(\Pi_i\) for this projection. In the quadratic minimization, dropping the tree gauge does not change the infimum. A gradient with zero potentials at the retained roots puts the fine field on the tree slice and leaves the prediction unchanged. Arbitrary fine gradients realize every coarse gradient in the predictor by gauge equivariance, and constant fine fields give every coarse constant modulo gradients by the straight sum. These are precisely the free input directions, initially by the Fourier curl formula and then inductively by the minimization. Thus the longitudinal and constant output errors can be made zero at no extra cost. In particular the zero frequency must be omitted, also from any alias calculation there.

Let \(B_i\) be the straight average just described between the transverse spaces, with projection at output. Let \(C_i^N\) denote the inverse of \(P_i^N\) on the quotient. The completion of the square gives
\[
   C_i^N=c_p^{-1}I+B_i C_{i+1}^N B_i^*,\qquad
   C_N^N=C_N^0,\qquad C_i^0(q)=I/\lambda(q),\quad
   \lambda(q)=\sum_\mu 4\sin^2(q_\mu/2).                         \tag{17}
\]
The superscript \(0\) denotes the Wilson comparison on that grid. Here \(c_p>0\) is the common kernel penalty. Indeed the minimum over \(y\) of \(y^*P y+c_p|x-By|^2\) has matrix \((c_p^{-1}I+B P^{-1}B^*)^{-1}\) by substitution of the normal equation. The Wilson Hessian is curl squared, with multiplier \(\lambda\) on the transverse subspace. This derivation concerns the regular classical quadratic, independently of which bare value is used in the same recipe.

First, \(\|B_i\|\le 1/\ell\). For each step of the straight sum, average over one of the uniform blocks. The translated blocks at different output sites partition the fine torus. Jensen gives norm at most \(\ell^{-2}\) for this average in counting norms. Additional averages and projection do not enlarge it, and there are \(\ell\) steps. Second,
\[
    \|c_p^{-1}I+B_i C_{i+1}^0 B_i^*-C_i^0\|\le C(1+J).           \tag{18}
\]
To see this, use orthonormal Fourier modes, with phases at link midpoints. At coarse frequency \(q\ne0\) in the centered zone the fine frequencies are \(\xi\) with \(\ell\xi=q\bmod 2\pi\). They form a separate input block. Except for the principal \(\xi=q/\ell\), \(\lambda(\xi)\ge c/\ell^2\) in centered representatives. Their *combined* contribution is \(O(1)\) by the norm just proved. For the principal one the unprojected map has diagonal
\[
     \ell^{-1}\,\mathbb E\exp(i\,\xi\cdot Z)\,
       \frac1\ell\sum_{v=0}^{\ell-1}
                  \exp(i\,\xi_\mu(v-(\ell-1)/2)),
\]
where \(Z\) is the sum of \(J\) independent centered block offsets. The factor \(\ell^{-1}\) includes the ratio \(\ell^{-2}\) of mode normalizations and the straight length. The diagonal differs from \(\ell^{-1} I\) by at most \(C\ell^{-1}(1+J)|q|^2\), by the second moment of the centered displacement and \(1-\cos x\le x^2/2\). The fine gradient projection can be omitted in this covariance calculation after multiplying on the left by the coarse projection since the straight average sends gradients to gradients. This follows also by telescoping the straight sum. Now \(\ell^{-2}/\lambda(q/\ell)=1/\lambda(q)+O(1)\) uniformly, by the sine remainder and \(\lambda(q)\ge c|q|^2\). Both diagonal factors have norm at most \(\ell^{-1}\), so multiplying out proves (18), including the fixed penalty variance.

Iterate (18) from \(n\) to the finer horizon. Since \(J(i+1)\le J(n+1)+i-n\) and the squared contraction per step is at most \(1/9\), one obtains \(\|C_n^{N'}-C_n^0\|\le C'(1+J(n+1))\). In the common lower steps the variances added in (17) cancel *exactly*. Consequently the difference at \(k\) costs at most the last bound times \((d_k/d_n)^2\). The inverse covariances at \(k\) have norm at most \(c_p\) by (17). Multiply the difference on both sides by the appropriate inverses and restore the common null space. This proves (16).

**ARGUED — why there is still work to do.** In (1) we need action values, not just derivatives at identity. Two different curvature arrays may even give the very same link Hessian, because linearized plaquettes are closed two-forms. Simply replacing the link Hessian estimate by a bound on a difference of arrays would omit this kernel. I next deal with it in the Wilson action itself.

## 7. From the Hessian to an estimate on fields

### 7.1 Removing the linear Bianchi ambiguity

**PROVED — algebra.** Write \(z=(z_1,\ldots,z_4)\) for formal lattice shifts, \(a_i=z_i-1\), and \(\partial\) for contraction by \(a\) on exterior powers. On two separate exterior factors write \(\partial_1,\partial_2\). They commute. The coefficient norm is the sum of absolute Laurent coefficients over entries. Suppose a matrix \(R\) of bidegree \((2,2)\) has range \(m_0\) (exponents of absolute value \(\le m_0\) in each variable), coefficient norm \(\le B_0\), and
\[
             R(1)=0,\qquad \|\partial_1\partial_2 R\|_1\le e .
\]
Then
\[
          R=\partial_1 A+\partial_2 B+E,\qquad
          \|E\|_1\le C(1+m_0)^C e,                              \tag{19}
\]
with \(\|A\|_1+\|B\|_1\le C(1+m_0)^C B_0\) and range \(O(1+m_0)\). The letters \(A,B\) in this lemma stand for arrays.

Here is a bounded homotopy, so no small Fourier denominators are needed. In one axis project to evaluation at \(z_i=1\) in degree zero of that axis and to zero in degree one. Call this \(\pi_i\). Use \(h_i\) given by exterior multiplication on the left by the \(i\)-th vector times \((f-f|_{z_i=1})/(z_i-1)\) on coefficients. Then \(\partial h_i+h_i\partial=1-\pi_i\), since the different-axis terms cancel by exterior signs and the same-axis identity on a coefficient containing the vector divides \((z_i-1)f\) back to \(f\). Each \(\pi_i\) commutes with \(\partial\). The sum \(h=\sum_i\pi_1\cdots\pi_{i-1}h_i\) gives \(1-\prod\pi_i\) in this identity, i.e. the identity except for evaluation at one in exterior degree zero. Its cost is \(O(1+m_0)\) by the finite geometric series for positive and negative powers. It lowers order of vanishing at one by at most one. Use \(h^{(1)},h^{(2)}\) on the indicated factors. No commutation between a homotopy on one factor and the other differential is assumed.

Set \(W=\partial_2 R,\ U=h^{(1)}W\). Then \(W=\partial_1 U+O_1(\mathrm{poly}(1+m_0)e)\), where \(O_1\) uses coefficient norm. Hence \(\partial_1\partial_2 U\) has this error bound. With \(V=h^{(1)}\partial_2 U\), similarly \(\partial_2 U=\partial_1 V\) up to such error. The bidegree of \(V\) is \((4,0)\). Because \(R(1)=0\), \(W\) vanishes to order at least two, \(U\) to order at least one, and \(V(1)=0\). Thus \(V=\partial_2 h^{(2)}V\) exactly. Replace \(U\) by \(U'=U-\partial_1 h^{(2)} V\). Now \(\partial_1 U'=\partial_1 U\) and \(\partial_2 U'\) is small. Therefore \(U'=\partial_2 h^{(2)}U'\) up to the same type of error. Subtract \(\partial_1 h^{(2)}U'\) from \(R\). What remains has small \(\partial_2\) and is therefore \(\partial_2\)-exact up to the stated error by one more homotopy. This proves (19), with a fixed number of operations. The vanishing at one removed a potential four-form obstruction.

### 7.2 Application to transported curvature rows

**PROVED.** In the following estimates \(b^{o(1)}\) may absorb fixed powers of \(H\), all fixed polylogarithms of \(b\), and the stage and array costs in the supplied schedule. Put \(\tau=H/\sqrt b\). At the common scalar \(x_k\) the difference of the actual signed-channel sums of row squares, including the kept tests and the scalar, divided by \(V=(Qs)^4\), is bounded on \({\cal G}\) by
\[
               b^{o(1)}(s/d)^2+b^{-1/2+o(1)}.                   \tag{20}
\]
This does not need a global small-link chart. For a finite fine member use first its row array multiplied by \(x_k\) and add separately the scalar difference cost below.

*The flattened coefficient.* Truncate each row at slot length \(m_0=\lceil(\log b)^4\rceil\). The per-site loss is \(O_A(b^{-A})\) for every fixed \(A\), including the scalar, since the reciprocal width is eventually at most \(\log\log b\) by BUILD:8418–8425, row norms obey the same slow bounds, and projected curvatures are bounded. The flat Hessian similarly changes in **operator norm** by \(O_A(b^{-A})\): displacements are isometries, the curl difference is bounded and differentiation of a transporter multiplies the zero constant curvature. Expand these truncated squared rows as bilinears of two curvature slots. Forget the transports for now, and record the translation from the first plaquette base to the second by a monomial \(z^v\). Include all signed-coordinate channels, with their orientation signs and shifts of the positive face representatives. Inverses change the sign of projected curvature exactly, and cyclic rebasings conjugate. Thus the coefficient matrix \(R_{\rm face}\) of the difference is real Laurent, Hermitian under transpose and \(z\mapsto z^{-1}\), with range \(O(m_0+1)\), absolute sum \(b^{o(1)}\), diagonal in colors. Use the convention of the quadratic form with factor \(1/2\). By metric_zero, RG/PathActions.lean:145–149,167–172, the full, untruncated row metrics at one both equal \((1-c_{\rm direct})I\), unchanged by the signed averaging. Subtract the tiny constant \(R_{\rm face}(1)=O_A(b^{-A})\) for the truncated difference. It costs \(O_A(b^{-A})\) also on bounded actual fields.

On link variables the multiplier is contraction on the first factor by \(z^{-1}-1\) and on the second by \(z-1\), since the forward curl is exterior multiplication by \(z-1\). The direct terms have canceled. The result is bounded by (16) plus the truncation error. Multiplying a first-factor exterior basis element \(e_I\) by \(\prod_{i\in I}(-z_i^{-1})\) changes the first contraction to the convention of (19), up to the corresponding unit shifts on its output. Indeed removing the \(i\)-th factor gives exactly the factor \(-z_i^{-1}\) for \(z_i^{-1}-1\). The coefficient norm of this double contraction is at most
\[
         C(1+m_0)^4\left[(1+J(n+1))(s/d)^2+O_A(b^{-A})\right].
\]
Each coefficient is bounded by the operator norm using the finite Fourier inverse on the level-\(k\) torus. No exponents alias for large \(k\). Here \(J(n+1)=b^{o(1)}\) because \(\sigma\) is fixed, \(b\sim\sigma\kappa\log d\) and (509) controls the stage. Undoing the unit shifts after (19) gives a sum of a left and a right Bianchi term (adjoint multipliers of the two-form curl on the respective side) and a remainder of norm \(b^{o(1)}(s/d)^2+O_A(b^{-A})\). Each Bianchi coefficient norm is \(b^{o(1)}\).

*Restoring transport.* For a face field \(F_p=G.\mathrm{curvature}(U_p)\) in the positive orientation use one canonical transport for each relative displacement, along coordinate steps in fixed order. The translation sum of pairings of \(F_p\) with the transported \(F_{p'}\) is linear in the Laurent coefficients. In particular two expressions for the **same** Laurent array give identical totals with this convention. A path between the same two nearby bases of length \(O(m_0+1)\) differs from this one by a loop fillable by \(O((m_0+1)^2)\) plaquettes, by commuting steps into order and cancelling backtracks. This also covers rebasing and the two original row paths via their anchor. Where all such nearby faces have chord \(\le\tau\), bi-invariance and the triangle inequality bound the loop chord by \(O((m_0+1)^2\tau)\). Adjoint transport changes by at most a constant times this chord in norm, by unitary multiplication. Each bilinear hence changes by \(O((m_0+1)^2\tau^3)\). On this part the kept tests equal one, taking the neighborhood large enough to include the radius \(O(1+r_c\log(2/\tau))\). The same argument works with all signed orientations.

For a right Bianchi term at each translate one can take the canonical path to the cube base followed by the one extra step when required by the forward difference. The cost of this change is as just estimated. The alternating sum of the resulting six transported curvatures is \(O(\tau^2)\). Indeed in an axial gauge on that elementary cube every edge is within \(C\tau\) of identity by the bounded face fillings. The first-order plaquette circulations sum to zero by cancellation of edges, project linearly to the Lie algebra, and the exponential-coordinate remainders and the variation of the one-step transports are \(O(\tau^2)\). Multiply by the other curvature, of size at most \(\tau\). For a left term interchange the slots, inverting the paths and shifting the summation base, with the same bound. The remainder array costs its coefficient norm times \(\tau^2\). These are estimates on the totals with the canonical convention, so no artificial boundary is introduced by integrating a difference by parts only within a healthy region.

For specificity, terms encountering the exceptional region in any of these replacements can all be bounded separately. The density of sites with a marked vertex of (1) in a fixed \(O(m_0+1+r_c\log(2/\tau))\) neighborhood is at most
\[
               C(1+m_0+r_c\log(2/\tau))^4\,16u / D_1^4.
\]
Pack one center from each component with disjoint radius-\(D_1/3\) boxes, then allow \(16u\) sites per component. Include a larger fixed constant in the radius if a translate was reanchored. All terms have absolute cost at most \(b^{1+o(1)}\) per base after the scalar, by the coefficient bounds and the norm bound two for curvature. Thus this part is \(O(b^{-10})\) with much room. To make the preceding bookkeeping explicit, first replace the original paths and tests on the entire torus, paying the exceptional bound for bad neighborhoods. Use the exact Laurent identity on the entire canonical sum. Only then separate good and bad neighborhoods of the new summands. On good neighborhoods the errors after the scalar are \(b^{1+o(1)}\tau^3\) and \(b^{1+o(1)}\tau^2(s/d)^2\). This proves (20).

### 7.3 Other real terms of the cube error

**PROVED on the construction budgets.** In BUILD:8096–8107 notation the density is proportional to \(\exp(-F)g\). The log difference on the cube modulo constants has the following remaining costs, still divided by \(V\).

* The direct clipped term cancels at the matched scalar. With the finite fine member the two scalar-weighted channels cost in addition at most \(b^{o(1)}|\beta_k^{N,p_0}-x_k|\), tending to zero in the ordered limits at fixed \(k\). This follows from bounded chords and the absolute row and atom budgets. No interchange of \(k\) and the ordered limits is used.
* For the actual cubic and quartic arrays the bounds are respectively \(b^{1+o(1)}\tau^3\) and \(b^{1+o(1)}\tau^4\), by the mask on every footprint. The two-curvature loop array costs \(b^{o(1)}\tau^2\). The regular sum costs \(O(b^{-11/10})\). These are absolute bounds for both laws, from RG/PathActions.lean:71–96,160–172,223–229 and BUILD:8099–8107.
* For the gas erase **all** holes of the higher marked set in (1), using a variant of the thin construction. A technical point is that (1) bounds only the sites over the higher threshold. For the cost of this particular erasure, use the higher threshold \(b^{-1/2}H^{3/4}\) in place of \(\eta\) in the geometric construction of BUILD:8440–8450. The proof there uses a subdivision at \(R=\lfloor\eta^{-1/2}\rfloor\) and only requires boundary chords \(\le R^{-2}\), \(C_G/R^2<\tau\), and the count and range bounds on the new cells. These remain true with this substitution since \(H^{3/4}=o(H)\), and the cells get smaller. Thus only holes of the higher marked set need be erased. This kills every flag and creates none. The resulting \(g\) is one. By (497) at BUILD:8116–8125 the log cost per changed link is at most \(b^2\). With at most \(b^3\) changes per marked vertex and the packing bound, the divided cost is \(O(b^5 u/D_1^4)\). This estimate never takes logs of individual signed labels.

It follows, after taking oscillations and the ordered limits, that
\[
 \boxed{\displaystyle
   \frac{\Omega(n,k)}{(Qs)^4}
       \ \le\ b^{o(1)}(s/d)^2 + b^{-1/2+o(1)} .}                  \tag{21X}
\]
In the last bullet the erasure used for (21X) is the higher-threshold version, whereas (5) uses the original version to get into \({\cal G}\). Confusing the thresholds would fail to control the number of changes.

**ARGUED — size.** For \(d_k=d^{\sigma+o(1)}\) the first cost in (21X) earns \(r=2-6\sigma\) at the level of \(\Omega\). It fits (15) for \(4\alpha<2-6\sigma\), subject also to \(\alpha<\sigma c_X\). The second upper bound, after restoring the volume, grows like \(d^{4\sigma+o(1)}\) on the scale of powers. This is already too big to invoke (5) with small oscillation. In particular (21X) does **not** give (2) for the chosen references. The bound in (20) on reordering the transported rows and using the nonlinear Bianchi identity is the first unpaid contribution, at the same size as the actual cubic term. Even omitting those would still leave logarithmic rather than power estimates for the next orders. Nothing here is a lower bound on the discrepancy.

## 8. Going past the \(b^{-1/2}\) term

**PROVED below on additional finite identities from the same trajectory.** The order of estimating terms in §7 loses a cancellation. I obtain, in place of (21X),
\[
 \boxed{\displaystyle
       \frac{\Omega(n,k)}{(Qs)^4}
          \le C_\sigma d^{-g_\sigma}+ C b^{-11/10},
             \qquad g_\sigma>0.}                                 \tag{22}
\]
The \(d\)-power is for the principal Taylor coefficients through fourth order and the loop Hessian, converted to values **up to a remainder**. The second term still prevents a power in X. I give the details because the result depends both on which derivatives the actual recipe matches and on what happens to the other terms under a change of gauge chart.

**CITED — finite inputs for this improvement.** Integration/RunFormalChain.lean:16–31,40–43 identifies the actual path, stationary maps and planned receipt. The same path for the trial with changed top parameter follows from the Lives clause already used. PCalc/Loop.lean:93–117 gives on *each supplied period* the Wilson initial jets through four, positive free Hessian, stationary map, classical match and the wave inequality with common scalar \(\alpha(N,i)\), common paths and positive exponential width at fixed step. See PCalc/Chart.lean:78–109 for Critical and ClassicalMatch, PCalc/Loop.lean:23–73 for the actual determinant formula and its finite error. This \(\alpha(N,i)\) is a scalar in the recipe, unrelated to the mesh-budget \(\alpha\). I use these as construction identities, with no assertion of agreement between two chosen paths at different horizons. In particular I do **not** assume a comparison between their cubic or quartic arrays.

### 8.1 The algebra for three and four slots

**PROVED.** For a translation sum on \(r\) two-form slots use Laurent variables \(z^{(1)},\ldots,z^{(r)}\), each a four-tuple, with componentwise product one. Recording the positions relative to the last slot amounts to eliminating its variable. Use \(\delta_j\) for contraction in slot \(j\) by \(z^{(j)}-1\), with no exterior sign from other slots. These are the operations on coefficients on substituting the linear curl for the corresponding plaquette. For \(r=3,4\), a coefficient \(T\) of exterior degrees \((2,\ldots,2)\), range \(m_0\), admits
\[
             T=\sum_j\delta_j A_j+E,\qquad
             \|E\|_1\le C(1+m_0)^C\|\delta_1\cdots\delta_r T\|_1. \tag{23}
\]
The arrays have range \(\le C(1+m_0)\) and the \(A_j\)'s cost at most \(C(1+m_0)^C\|T\|_1\). Additional finite color indices are spectators. There is no assumption at zero frequency in (23).

*Proof.* Use the following complexes. For each slot take degrees \(0,1,2\) represented by exterior powers \(2,3,4\), respectively. The boundary is contraction, zero out of degree zero. Tensor the complexes using the alternating total sign (sum of preceding complex degrees). The augmentation at total degree zero is the product of contractions, now into one-forms in each slot. For slots with independent variables the complex contracts to its augmented image by §7.1. Explicitly the bottom projection in one slot is \(h\delta\) and in positive degrees the projection is zero. The homotopy is \(h\). In the tensor product use the sum of the one-slot homotopies with the preceding projections, with total signs. The other-variable operators commute before signs, so the boundary times homotopy plus homotopy times boundary is one minus the product projection. That last projection on degree zero is obtained by applying all the independent \(h\)'s to the augmentation. All these constructions have the polynomial bounds in the statement. They work with extra free coefficient variables.

We need an auxiliary fact about a product constraint on \(m\ge2\) slots. In its complex every cycle of **positive total degree** is a boundary, with a polynomially bounded filling. To prove it, treat the first \(m-1\) variables as independent. Call their complex horizontal, with boundary \(d_H\) and augmentation \(a_H\). Filter a cycle of degree \(j>0\) by the last slot degree, highest first. A highest component of positive horizontal degree is horizontally closed, so subtract a boundary obtained by the horizontal homotopy. This reduces the highest last degree. If the highest component \(Y\) has horizontal degree zero it is at last degree \(j=1\) or \(2\). The cycle condition gives \(\delta_m a_H Y=0\), since the other contribution is a horizontal boundary. For \(j=2\) contraction at exterior degree four is injective (use \(h\delta=1\) there). For \(j=1\) write \(a_H Y=\delta_m Z\) with \(Z\) at exterior degree four by the single-slot homotopy. One may use \(z^{(m)}\) as independent by eliminating a different variable. Now \(\delta_l Z=0\) for \(l<m\), by commutation and the same injectivity of \(\delta_m\). Returning to independent horizontal variables, those identities imply \(Z=a_H Z'\) by applying the horizontal slot homotopies to the closed one-forms. Subtract the total boundary of \(Z'\) to kill the augmentation of \(Y\). In either case what remains at that highest degree has zero horizontal augmentation and so is a horizontal boundary. Subtract the corresponding total boundary and proceed downwards. At positive degree there are no other cases.

For (23) put \(a_H=\prod_{l<r}\delta_l\). Write \(P\) for the horizontal projection at its bottom. Then \(W=\delta_r T\) has \(P W\) bounded by a polynomial times the right-hand error, and
\[
             W=d_H U+P W,\quad U=h_H W
\]
with \(U\) of horizontal degree one and last exterior degree one. Thus \(d_H\delta_r U=-\delta_r P W\) is small. Use the horizontal homotopy at degree one to obtain \(\delta_r U=d_H V+O_1(\mathrm{poly}(1+m_0)e)\), \(e=\|a_H W\|_1\), with \(V\) of horizontal degree two and last exterior degree zero. Restrict \(V\) to \(z^{(r)}=1\). There the horizontal variables have product one and \(d_H V\) is small. The preceding positive-degree fact with \(m=r-1\ge2\) gives \(V|_{z^{(r)}=1}=d_H Y+O_1(\mathrm{poly}(1+m_0)e)\).

For precision on this last use with an error, the positive-degree elimination just given works modulo arrays bounded in coefficient norm by a fixed polynomial in \(1+m_0\) times \(e\). At an approximately closed positive-degree component the homotopy leaves \(h_H d_H\) applied to that component as error. At last degree two use \(h\delta=1\), and at degree one use \(1-\delta h=h\delta\) on exterior degree three. The resulting \(\delta_l Z\)'s are small by applying \(h\) to their \(\delta_m\)'s. The reconstruction \(a_H Z'\) then has the same type of error by one-slot homotopies in the independent variables. Each elimination is linear and their count depends only on \(r\). Substitution of a product constraint merely changes monomial exponents by bounded integer linear combinations and does not increase absolute coefficient sum. Thus this argument does not assume a uniformly bounded inverse of a finite Fourier matrix.

Extend \(Y\) by using independent coordinates on the restriction and making it constant in \(z^{(r)}\). Subtract \(d_H Y\) from \(V\). Its new restriction is small, so \(V=\delta_r V'+O_1(\mathrm{poly}(1+m_0)e)\) by the degree-zero homotopy in the last variable. Consequently \(U-d_H V'\) is approximately \(\delta_r\)-closed, hence equals \(\delta_r U'\) up to the same error type. Here the horizontal differential commutes with the unsigned last contraction. Now \(\delta_r(T-d_H U')\) is small. Apply the last homotopy once more. This proves (23). All fillings and subtractions used finitely many bounded-range linear operations. For two slots the auxiliary fact would reach a single slot with variable fixed at one. That is the reason for handling the four-form in (19).

### 8.2 Lifting the identities to local field polynomials

**PROVED.** The following two uses of the same algebra will be needed. Work with principal differences, before multiplying by the common scalar, with the direct term canceled. Write \(T_r\) for the symmetrized Taylor coefficient of degree \(r\) in **link logs**, using the convention that its diagonal polynomial is the degree \(r\) term. The norm of such a translation sum is the absolute coefficient sum per base with one leg anchored, after collecting equal relative displacements. In the formulas involving curls use \({\rm d}\) for the forward exterior derivative.

* If the link coefficients below order \(r\), \(r=3\) or \(4\), are small, the homogeneous difference of order \(r\) is a translation sum of products of \(r\) linear curls plus an error bounded by those small norms times a polynomial in the truncation range, and the truncation tails.
* Through order four, if all the link coefficients are small, the difference on a region of small plaquettes can be estimated by their costs and the fifth-order curvature remainder. For the two-slot loop array the corresponding remainder is of third order.

Here is the detailed construction. First truncate paths at length \(m_0\). In fixed derivatives through order four the omitted anchored norms are bounded by \(C b^C \exp(-c\,{\rm width}\,m_0)\), including sums of row products, by differentiating the paths at zero. Each differentiation gives at most a polynomial in path length, with exponential moments from RG/PathActions.lean:160–172. The full fields also have this tail in value before masks, using bounded curvatures and transports. The truncated expression is a sum of scalar contractions of curvatures parallel transported to a common point, with invariant color tensors. Keep all generated tensors invariant by real linear combinations, contractions and Lie algebra operations, or by averaging over simultaneous constant gauge rotations. Scalar multiplication by \(x_k\) will be restored only at the end.

For an array on \(l\) curvature slots, symmetrize slots with the base shifted along with them, collect relative displacements, and implement one fixed canonical family of paths to the common point. This changes the expression first at degree \(l+1\) in curvature. More precisely each path change inserts a product of at most \(C(1+m_0)^C\) conjugated elementary plaquettes or inverses in an adjoint action. This follows by commuting steps and cancelling inverse pairs as in §7.2. Moving the common point costs only the simultaneous transport, which drops out by invariance, followed by such path changes. Each based plaquette is analytic in its own projected curvature near identity, by the derivative identity in Gauge/Curvature.lean:75–83 and the inverse function theorem. Its inverse coordinate map is equivariant under conjugation by uniqueness. Expand these extra adjoint actions through the remaining order, retaining the transports of the inserted curvatures exactly. Thus the corrections are again transported curvature products with one or more additional slots. The remainders at order \(q\) on a good neighborhood are \(O((1+m_0)^C\tau^{q+1})\) times the original coefficient sum when keeping terms through degree \(q\). To see the polynomial constant, scale all inserted curvature arguments on the real segment from zero to their given values. Undifferentiated adjoint factors are isometries, differentiated factors through fixed order are uniformly bounded times the corresponding powers of \(\tau\), and there are at most polynomially many choices of differentiated factors. All paths and new displacements have length polynomial in \(1+m_0\) (one can use coordinate paths and fillings inside the original enlarged box). At the identity the same expansion is an identity through order \(q\) in link logs, since every curvature vanishes there. It is legitimate for that identity to use larger \(m_0\) than for the estimate on configurations.

The leading link coefficient of the collected \(l\)-slot array is obtained by applying the \(l\) contractions of (23), with the invariant color tensors still present. Indeed the leading curvature is the linear curl, and all transports have constant term identity. Polarization on the entire translation sum symmetrizes exactly the collected anchored coefficient. There is no volume factor in this identification. Use (19) for \(l=2\), since the metric difference at one vanishes up to the truncated tail. In the loop case use loop_jets, RG/PathActions.lean:151–156,169–172, which gives zero constant and zero first moments in the relative displacement. For \(l\ge3\) use (23). An error array of the size furnished by those lemmas is set aside. All its fixed higher link derivatives have only polynomial losses. Each exact boundary in coefficient space is implemented by taking the six faces of the indicated elementary cube in one slot. The paths may be changed to a common path to that cube and the appropriate short edge transports, at the higher-order costs just proved.

For this last slot there is a curvature expansion beginning at **two**. Order the six faces as the based boundary word of a cube with paths to their base corners, so that the product, with the required signs, is one. Such a word follows by starting with one face, attaching the four side faces in cyclic order to the disk and closing with the remaining face. Each time use the path along the current boundary to the start of the common edge string, which cancels with its reversed copy. Different paths to the same corner have already been accounted for. Equivalently put a tree gauge on this fixed cube and express its non-tree edge loops as products of conjugated faces by the same step-commutation procedure. In the word proof the linear term of the projected curvature of the product is exactly the signed sum of the six parallel transported curvatures. The product being identity, that sum equals the negative of terms starting at degree two. This gives the claimed expansion with bounded constants. It applies in any slot, since the other slots have been transported to the common point. Thus a boundary at order \(l\) can be removed in favor of new terms starting at \(l+1\). No use of a linear Bianchi equation on the actual fields is made.

Starting at two, repeat until the desired degree. At each stage the new leading link coefficient is the original coefficient of that order less contributions of the already set-aside errors and truncations. Polynomial bounds persist because the number of stages is fixed. This proves the two assertions. On fields in (1) the good-neighborhood argument for values uses \(m_0=\lceil(\log b)^4\rceil\). All exceptional neighborhoods in the successive identities are then of polylogarithmic radius. One performs exact reindexings on the whole torus with canonical paths, always bounding each failed local Taylor replacement separately by the coefficient bounds and bounded curvature on exceptional neighborhoods. The packing bound in §7.2 absorbs these. This also justifies using unmasked arrays in the calculation before restoring the kept tests and masks. For the **coefficient** applications below one can instead take \(m_0=\lceil b^2\rceil\) and work on the cover with polynomial losses in \(b\) and tails smaller than any inverse power of \(d\), since \(b\asymp\log d\).


### 8.3 Uniform one-step estimates for the stationary maps

**PROVED on the cited identities.** Let the two horizons be \(A=N'>n\), \(B=n\). Work on an interval
\[
                d_k\le d_i\le d^\lambda,\qquad \sigma<\lambda<1.
\]
Any fixed slightly larger \(\lambda<1\) is also available. The \(b_i\)'s here are comparable to \(b\), with constants allowed to depend on \(\sigma\). At step \(i+1\to i\) put \(\ell=d_{i+1}/d_i\). All estimates \(C\ell^C\) below have fixed exponents, independent of the interval length. This matters when multiplying many one-step bounds. In particular a bound \(b^C\) at *every* step would be inadequate.

Take the same block tree in every cell, rooted at the center, using coordinate paths in a fixed order. Use a fine link log on each free link as in PCalc/Chart.lean:34–61, so the corresponding group variable is the exponential of that log times the crossed copy of the coarse link, with copy one internally. Write \(x\) for the coarse log and \(y\) for these relative fine variables. Denote the tested function by \(S(x,y)\), its stationary \(y\) by \(f(x)\), and the linear stationary map to **ordinary fine logs** by \(M\). Thus \(M\) includes the linear copy. It sends the coarse variable to a minimizer of the quadratic problem of §6.

Use these norms on kernels. With any one leg fixed, sum absolute values over all others with weight \((1+\operatorname{diam})^a\) for a fixed nonnegative integer \(a\), then take the supremum over that leg and the maximum over choices of leg. A site or cell distance is used, and colors and internal indices are summed as well. Changing from cell to fine distances costs at most \(C_a\ell^a\) for this step. On a translation sum on a single lattice this is equivalent up to fixed constants to the anchored coefficient norm with the indicated moment. A connected contraction of a fixed number of kernels obeys a product bound. Root the contraction at the fixed leg, and sum along a spanning tree of overlaps. An extra identification restricts the absolute sum. The diameter weight is bounded by the product of the individual weights because of connectivity. This argument also works for a trace with an external leg fixed. For a density with the point of summation fixed one can equivalently retain that point as an extra leg. All bounds below hold for every fixed moment, with constants depending on it.

The following estimates use no controlled constants from the abstract positive gap in PCalc/Loop.lean:105–106.

1. The principal input jets of orders two through four, and the jets of \(S\) of those orders, have norm \(\le C_a\ell^{C_a}\). For the principal terms differentiate as in §8.2. Use RG/History.lean:88–109 for the paths and widths of the **input** stage, also \(J(i+1)^2\log 2\le\log\ell\). The direct coefficient is at most one by metric_zero. For the noise the frame Hessian at zero is bounded below on the pinned space by a constant times the reciprocal square of the number of patch sites, by just retaining pairs to the root. Derivatives of any fixed order of a single route cost only a polynomial in its length. The number of sites and the lengths are polynomial in \(\ell\), by RG/Patch.lean:44–55,96–116. Differentiating the minimizing equations successively costs polynomial factors since each solve uses this same Hessian. The second minimization has identity Hessian at zero, and its weights have sum one, RG/Patch.lean:79–91,153–169. In particular no count of roll sequences has to be paid. The branch is common by the strictly positive cuts. Periodic translates meeting a fixed input link cost only a further polynomial. The copy and log coordinates have fixed derivatives per link at the identity.
2. For \(K=S_{yy}(0,0)\), the inverse has norm \(\le C_a\ell^{C_a}\). Here are details of the gap and of locality of this inverse. By (17)–(18) at \(i+1\), the covariance there is bounded by \(C(1+J(i+2))/\lambda(q)\) off its null space, also when that level is the top. Thus the input quadratic dominates \(c\ell^{-C}\|{\rm d}y\|_2^2\) on links, with zero tree links understood. We used \(J(i+2)\le J(i+1)+1\). The penalty adds \(c_p\|\mathcal P y\|_2^2\), where \(\mathcal P\) is the actual predictor derivative including frames. For each link follow its tree from the initial center, take the link and return on the tree to the terminal center. Its sum on this slice is the link value. For an internal link this is a cycle. For a crossing subtract the corresponding \(\mathcal P\) chain. It too is now a cycle since both chains agree on gradients by gauge covariance. All these chains are supported in a box of polynomial diameter with polynomial absolute coefficient sum. A real cycle there is a linear combination of plaquette boundaries with polynomial cost. Add a fixed coordinate path from a box root to each edge's start and the reverse path from its end. The added terms cancel in the cycle, and each resulting word fills by commuting steps. Cauchy–Schwarz and polynomial overlap of the boxes give
\[
              \|y\|_2^2\le C\ell^C(\|{\rm d}y\|_2^2+\|\mathcal P y\|_2^2).
\]
These arguments apply on all sufficiently large supplied periods at this step. In cell Fourier coordinates \(K\) has a matrix symbol of dimension \(O(\ell^4)\) with derivatives of each fixed order bounded by a polynomial by item 1. The periodic symbol is its restriction, since differentiation at zero of the absolute path sums simply periodizes the kernels. The uniform lower bound therefore holds on the frequency torus by density of the supplied grids. Inverting the matrix and differentiating the inverse gives polynomial bounds on derivatives through order \(a+6\). Integration by parts in a largest frequency-dual displacement gives inverse Fourier coefficients bounded by \(C_a\ell^{C_a}(1+|x|)^{-a-6}\) in cell displacement \(x\). Summing proves the claim. Periodization gives the finite inverse. The fixed moments also justify each use of connected contraction on the cover.
3. Write \(T_{r,i}^a\) for the principal homogeneous coefficients for horizon \(a=A,B\), and \(\Delta\) for their difference or the corresponding difference of maps. Implicit differentiation now gives polynomial bounds for \(f'(0)=-K^{-1}S_{yx}\), \(M\) and \(f''(0)\). Explicitly \(f''(0)\) is \(-K^{-1}\) times the third derivative of \(S\) with one free \(y\)-slot and the other two slots filled by \((I,f'(0))\). For differences in the same moment norm the bounds have the extra factor \(\|\Delta T_{2,i+1}\|_a\) for the linear maps, and \(\sum_{j=2}^3\|\Delta T_{j,i+1}\|_a\) for the second derivative. Indeed the copy, chart and noise are common, and the difference of inverses inserts the difference of \(K\)'s between the inverses, with sign. The index \(a\) in a norm denotes a moment only.

For \(r=3,4\), writing the composition in all slots, the following is consequently an identity with error bound
\[
 \begin{split}
        \Delta T_{r,i}
            &=\Delta T_{r,i+1}\circ (M_i^A)^{\otimes r}+E_{r,i},\\
        \|E_{r,i}\|_a
            &\le C_a\ell^{C_a}\sum_{j=2}^{r-1}\|\Delta T_{j,i+1}\|_a .
                                                               \tag{24}
 \end{split}
\]
Indeed in the value of \(S(x,f(x))\) one needs \(f\) only through degree two. Replacing it by its quadratic Taylor polynomial changes the value starting at degree six by stationarity. In the cubic term the possible quadratic correction to the stationary input pairs with the zero linearized \(y\)-gradient. Thus the only use of an input jet of order \(r\) is its pure evaluation at \(M_i x\). All other terms and the change of \(M_i\) in the second evaluation are controlled by the preceding estimates. The classical match gives exactly the output in (24). To read this as an identity on the cover, first use finite tori. The finite contractions of the stationary derivatives are periodizations for the trees of kernels just used, or converge locally with their moments by the bounds above. More explicitly, on truncating every kernel at radius \(D'\), connected contractions with a fixed number of factors lift uniquely around a marked leg on sufficiently large tori. The omitted sums go to zero with \(D'\) by one higher moment. Take supplied periods arbitrarily large at **fixed** step and horizons. This argument identifies the coefficients of the common path data. It is unrelated to taking the ordered limits in the observations.


### 8.4 A long product of stationary maps on plane waves

**PROVED.** Use the maps of one horizon only for this calculation. For \(i<h\) in the interval put \(R=d_h/d_i\), \({\cal M}=M_{h-1}\cdots M_i\) and \({\cal B}=B_i\cdots B_{h-1}\). Then
\[
        \Pi_h {\cal M}=C_h{\cal B}^* P_i,\qquad
        \|{\rm d}{\cal M}v_q\|_\infty\le C b^C R^{-2}             \tag{25}
\]
for any unit-amplitude plane wave \(v_q\) in link variables. Here \({\rm d}\) takes the ordinary linearized plaquette sum at level \(h\). We also have \(\|{\cal M}\|_{\infty\to\infty}\le R^{C_0}\) for a fixed \(C_0\), by §8.3 and \(\ell\ge3\).

In fact the single-step minimizing solution on the transverse space is \(C_{i+1}B_i^* P_i\) by (17). The full map sends the null space to the next null space since there the total minimum is zero. This proves the telescoped identity. In the forward product intermediate transverse projections can be omitted since each straight map takes gradients and constants into that subspace of null directions. Its matrix on a normalized Fourier mode from the fine alias \(\xi\), \(R\xi=q\bmod 2\pi\), has norm bounded by
\[
       R^{-1} w(\xi),\qquad
       w(\xi)=\prod_{\mu=1}^4
       \left|\frac{\sin(q_\mu/2)}{R\sin(\xi_\mu/2)}\right|^4 .    \tag{26}
\]
Indeed the straight averages have modulus at most one after extracting the length and mode normalization. Each step has at least four uniform rolls. Keep four of them and telescope the geometric series along each coordinate, taking removable values by continuity. Every other roll has modulus at most one. Centered alias representatives have \(R\xi_\mu=q_\mu+2\pi m_\mu\). Each ratio is bounded by \(C/(1+|m_\mu|)\), so \(\sum_\xi w(\xi)\le C\), uniformly. This uses the full block average in the predictor derivative.

On unit-*site*-amplitude input each output alias of the adjoint also picks up \(R^{-2}\) for the ratio of mode amplitudes. By the path bounds and the linear curl, \(\|P_i(q)\|\le C b^C|q|^2\). By (18), \(\|C_h(\xi)\|\le C b^C/|\xi|^2\) at nonzero frequencies. Thus the linear curl of that alias has amplitude at most \(C b^C R^{-3}w(\xi)|q|^2/|\xi|\). Since \(R|\xi|\ge|q|\), summation proves (25). A zero coarse frequency contributes zero to this curl, including all its aliases. The crude bound on the ordinary map in (25) is reserved for errors. Using it for the leading terms could lose every power.

### 8.5 A power for the cubic and quartic coefficients

**PROVED.** For each fixed \(\sigma<\lambda<1\) there are \(g_2,g_3,g_4>0\) such that for \(d_k\le d_i\le d^\lambda\), uniformly in \(N'>n\), for every fixed moment \(a\),
\[
                 \|\Delta T_{r,i}\|_a\le C_{a,\sigma,\lambda} d^{-g_r},
                   \qquad 2\le r\le4 .                            \tag{27}
\]
The exponents can be chosen independently of \(\sigma\) for \(0<\sigma<\lambda\) at fixed \(\lambda\). Constants and thresholds need not be uniform as \(\sigma\downarrow0\).

First a conversion that will be used repeatedly. Test a translation sum at unit site amplitude on \(r\) arbitrary plane waves with total momentum zero and divide by the number of sites. This gives its collected tensor symbol in \(r-1\) variables. The finite grids of supplied periods are dense, also with that momentum constraint. Real derivatives are complexified by multilinearity, separating real and imaginary parts if necessary. The coefficient at each fixed displacement is bounded by the symbol supremum by Fourier inversion. For a uniform power estimate on the symbol, this gives a power on the moment norm. Indeed the number of relative displacements through radius \(C b^2\) and their moment weights are polynomial in \(b\). Outside this radius use the exponential path tails of §8.2, with the width bound also at the levels \(i\) in the interval. Any fixed loss \(b^{C_a}\) can be paid by arbitrarily small fixed slack in a \(d\)-power, independently of which fixed \(a\) is used. This proves the conversion. Apply it first to (16) with \(k=i\), using arbitrary periods, to get (27) for \(r=2\), for example with \(g_2=1-\lambda\).

Proceed by induction. Apply the lower-order assertion on \([\sigma,\lambda']\) with \(\lambda'=(1+\lambda)/2\), and let \(g\) be the minimum of its lower-order exponents there. Starting at \(i\), stop at the last \(h\) with \(d_h\le d_i d^\theta\), where \(0<\theta<\lambda'-\lambda\) is fixed below. Then \(R=d^{\theta+o(1)}\) uniformly by (509). Telescope (24), evaluating on plane waves divided by the number of sites at \(i\). The summed errors cost at most
\[
                            C b^{C} R^{C_1} d^{-g}.
\]
In detail, passing to a lattice of relative size \(R'\le R\) costs \((R')^4\) per original site. The inputs are bounded by \((R')^{C_0}\) each. Each step error has the factor \(d^{-g}\) by (24), with at most one polynomial in \(\ell\) outside these product bounds. There are \(O(\log d)\) steps. Constants may be increased by fixed amounts from now on.

At \(h\), apply the **first** assertion of §8.2 to the difference, with cutoff \(\lceil b^2\rceil\). It gives a translation sum of products of \(r\) linear curls of coefficient norm at most \(C b^C\) plus a residual of anchored norm \(C b^C d^{-g}\). The residual again costs at most \(C b^C R^{C_1}d^{-g}\), enlarging \(C_1\) if necessary. The curl product, on the propagated waves, costs at most
\[
                            C b^C R^{4-2r}
\]
by (25), **including** the change in number of sites. This is the strict gain for \(r>2\). For example take \(C_1\ge 4+4C_0\), absorbing any one-step \(\ell\)-polynomial and the step count into \(b^C\), and
\[
         \theta=\min\{(\lambda'-\lambda)/2,\ g/[2(C_1+1)]\}.
\]
The symbol estimate and conversion prove (27) with \(g_r=\tfrac12\min(g/2,(2r-4)\theta)\). The calculation uses lower jets at the intermediate horizon, where estimating the unsimplified higher link polynomial by a product of *link* suprema instead would have lost the gain. All choices are independent of the fine extent and can use exponents independent of \(\sigma\) as asserted.


### 8.6 The loop Hessian and the scalar it produces

**PROVED.** Let \(L_i^a\) be the link Hessian of the *unmasked* loop of PCalc/Chart.lean:32 for either horizon \(a\). Here \(L_i^a\) is a matrix, unrelated to \(L_a\) of §4.3. Let \(F_i^a\) be the Hessian of the last two terms in PCalc/Loop.lean:50–51. It is defined on the cover by connected contraction as follows. Put \(K(x)=S_{yy}(x,f(x))\). For directions \(u,v\) the determinant contribution is
\[
     \tfrac12\,{\rm Tr}
       \left[K^{-1}K''[u,v]-K^{-1}K'[u]K^{-1}K'[v]\right]_{x=0}.
\]
Use the translation kernel of the two external legs, so no infinite vacuum trace is taken. This formula follows by differentiating the determinant using the cofactor formula on finite tori, then the inverse identity. The other contribution is the Hessian of \(-\sum_e\log J_{\rm Haar}(f(x)_e)\) over free links with the chart ratio of PCalc/Loop.lean:25–40. Its derivatives at zero use the same fixed group data. The formulas involve only the principal jets through four and the stationary derivatives in §8.3. In particular for any fixed \(a_0\ge0\),
\[
 \|\Delta F_i\|_{a_0}
   \le C_{a_0}\ell^{C_{a_0}}
                      \sum_{j=2}^4\|\Delta T_{j,i+1}\|_{a_0}.      \tag{28}
\]
This follows by differencing the connected products, including inverses, one factor at a time. The same bounds without differences give finite absolute moments. In a traced product winding terms can occur at finite period. The truncation and lifting argument at the end of §8.3 applies with a marked external leg and bounds their vanishing in the period limit.

Writing \(a_i^{\rm kin}\) for the recipe scalar \(\alpha(N,i)\) of the horizon in question, one has on the cover
\[
    L_i=M_i^* L_{i+1} M_i+ F_i-a_i^{\rm kin}P_i .                 \tag{29}
\]
Indeed the fine loop has vanishing first derivative, and secondTerm has Hessian \(P_i\). Use wave_price of PCalc/Loop.lean:69–73, dividing by the coarse number of sites. For fixed step and horizons the supplied bound then tends to zero as the supplied period tends to infinity. Its constants need no uniform estimate in \(i\). The kernel limits above and ordinary Fourier polarization give (29), by testing opposite waves and taking dense frequencies. All paths, the chart and \(a_i^{\rm kin}\) are fixed for this passage. The operation does not retune the reference or change its period.

The scalar difference in (29) has a power too. First,
\[
                   \|L_i(q)\|\le C b^C |q|^4 .
\]
In an individual channel the curvature-pair coefficient has zero constant and linear moments by loop_jets. Its multiplier is \(O(b^C |q|^2)\) by the second moment. Each side has one linear curl. Translations of the face representatives under signed coordinate changes preserve this estimate, and so does averaging. Next \(M_i^* L_{i+1} M_i\) is \(O_i(|q|^4)\) at \(q=0\), where for this statement any finite step-dependent constant suffices. In the transverse formula (25) the principal alias has \(|\xi|=|q|/\ell\) and the \(P_i(q)\) factor offsets the singularity of the fine covariance. Every other alias is away from zero at fixed \(\ell\) and has amplitude \(O_i(|q|^2)\). The null components drop out of the loop exactly. Finally the coefficient of \(q_1^2\) in the transverse entry of \(P_i\) along the first frequency axis is one, for a unit color on the second link direction. This follows from metric_zero and the linear curl as in §7.2. Thus \(a_i^{\rm kin}\) equals the corresponding quadratic coefficient of \(F_i\). Its difference is bounded by \(C\|\Delta F_i\|_2\) with the **moment** norm of order two. In particular arbitrary variation of the recipe's subtracted scalar is not an error in the comparison.

For completeness, take (27) on the slightly larger interval as in §8.5 and let \(g\) now be the least of those three exponents. Use (29) for the difference. What remains after the pure transport of \(\Delta L_{i+1}\) by \(M_i^A\) costs \(C b^C d^{-g}\) per site on unit inputs. This uses (28), the scalar estimate just established, the kinetic bound PCalc/Loop.lean:112, the loop cap, and the difference estimate for \(M\) in §8.3. Telescope to \(h\) as before. The errors cost \(C b^C R^{C_1}d^{-g}\). For the remaining quadratic form use **normalized counting modes** in (25)–(26). At nonzero \(q\) its symbol is bounded by
\[
 C b^C \sum_{\xi:R\xi=q}
        |\xi|^4\left(\frac{|q|^2 w(\xi)}{R|\xi|^2}\right)^2
      \le C' b^C R^{-2}.                                        \tag{30}
\]
The alias equality is modulo \(2\pi\). The zero mode gives zero. Normalized counting modes already give the quadratic symbol per initial site, with the relative volume included. This proves a link-coefficient power for \(\Delta L_i\) by the same choice of \(\theta\) and conversion as before with gain exponent \(2\theta\).

### 8.7 What survives for the real actions

**PROVED on these inputs.** Take \(\lambda=1/2\) and \(0<\sigma<1/2\) for definiteness (any fixed \(\lambda>\sigma\) also works). Let \(g_*>0\) be less than the minimum of the powers just proved on that interval. Restoring the common scalar at \(k\) and the actual masks, §8.2 gives per site
\[
 \begin{array}{ll}
 \text{principal signed channels together}
    & C_\sigma d^{-g_*}+ b^{1+o(1)}\tau^5+O(b^{-10}),\\
 \text{loop channels}
    & C_\sigma d^{-g_*}+ b^{o(1)}\tau^3+O(b^{-10}).
 \end{array}                                                     \tag{31}
\]
For the powers in this display one uses the link estimates before truncating at \(\lceil(\log b)^4\rceil\). The new truncation tails are included in \(O(b^{-10})\), not charged to a \(d\)-power. The two residual curvature costs are \(b^{-3/2+o(1)}\). The direct clipped term is identical at the matched scalar. The signed gas is covered by §7.3. The scalar error of a finite member again tends to zero in the ordered limits at fixed geometry. The real masked regular sum in (494) costs at most \(b^{-11/10}\) per anchor for **each** history. Thus (22) holds, for example with the second constant 5 for all sufficiently late levels, including the factor two in taking oscillation. These estimates are pointwise on (1).

The first unpaid term by size in this bound is now quite specific. With \(R^a_z(U)\) the sum of masked regular terms at anchor \(z\), it is
\[
       \operatorname{osc}_{\cal G}
          \sum_z \big[R_z^{N',p_0}(U)-R_z^{n,Q,z_{\rm top}}(U)\big]
               \ \le\ 4(Qs)^4 b^{-11/10}.                        \tag{32}
\]
Here \(z_{\rm top}\) denotes the shift of §5. One may use the limsup of the left side, with the prescribed ordered limits. There is no claim of termwise convergence of labels. Also the two remainders of (31), path tails, exceptional neighborhoods and gas in §7.3 would still have to be improved or canceled if (32) alone were paid. The gauge-invariant object for that work is the **sum** of these errors modulo constants. A kinetic part can move between a regular sum and a redefinition of the running coefficient.

For the contribution actually paid in (31), choosing \(\sigma<g_*/4\) makes \(r=g_*-4\sigma>0\) available for that contribution to \(\Omega\). This choice is consistent since the exponents at fixed \(\lambda=1/2\) were uniform in \(\sigma\). In isolation it would give \(p=2(g_*-4\sigma)-5\alpha\), with the spacing of §2 and the two upper bounds on \(\alpha\) in §5.2. The other costs are **inside** the oscillation, before squaring. There is no deduction of such a \(p\) for the two observed laws from (22). In particular (22) alone does not even put us in the small-error regime of (15).


## 9. Transporting the full remaining action

The distinction in this section is between the transport of an already existing interaction, even one of the size in (32), and the production of a new one on doing an integral. All evaluations below are on the supplied \(Q\) torus. In particular an intermediate conditional is an actual probability in that experiment.

### 9.1 An estimate for arbitrary bounded link data

**PROVED.** Let \(x\) be any level-\(k\) Lie algebra link array of site supremum at most a fixed constant. Use the **reference** stationary derivatives. For \(k<i\) let \(x_i\) be their product applied to \(x\), projected transversely with the constant removed at \(i\), as in (25). Equivalently project at every intermediate output. Put \(x_k=x\) in this subsection only, where the variable denotes an array, distinct from the matched scalar of §5. Write \(\nabla\) for any forward lattice difference on a given link component. For \(s\le d_i\le d^\lambda,\ R=d_i/s\),
\[
               \|\nabla^j x_i\|_\infty\le C b^C R^{-1-j},
                      \qquad j=0,1,2 .                           \tag{33}
\]
The constants do not include a power of the **number of input sites**. One can use this estimate on a bounded choice of logs of every group field, including those with flags.

*Proof.* Use tail-based rather than midpoint link phases in this proof, so the symbols are periodic. On the frequency torus away from zero, through each fixed derivative order \(a\),
\[
     |\partial^a P_k(q)|\le C_a b^{C_a}|q|^{2-a},\qquad
     |\partial^a C_i(\xi)|\le C_a b^{C_a}|\xi|^{-2-a}.
\]
Use norms on the finite color and direction spaces. The first estimate follows from the moment bounds and the two curl factors, as does the analogous estimate for \(P_i\). For the second, extend \(C_i\) by zero on the longitudinal space. Invert \(P_i+g g^*\), \(g_\mu=e^{i\xi_\mu}-1\), and subtract \(g g^*/|g|^4\) there. The inverse has norm \(\le Cb^C|\xi|^{-2}\) by (18). Differentiate the inverse identity, or induct using the product rule and the first estimate. Bounds on the full punctured torus follow by continuity and arbitrarily large supplied periods.

Fix a residue within an \(R\)-cell. The symbol from input at \(k\) to this residue on the coarse grid is the sum of the alias matrices of (25) with phases of that residue. We use the following derivative bound for its version \(D_j(q)\) with \(j\) output differences:
\[
          |\partial^a D_j(q)|\le C b^C R^{-1-j}|q|^{-a},
                            \qquad 0\le a\le 6.                    \tag{34}
\]
Here and below \(\partial^a\) stands for any mixed derivative of total order \(a\). To verify it, the unprojected straight product is a length-\(R\) sum and an average over the sum of the block offsets at their respective spacings in fine units. This follows by expanding the sums, using mixed-radix indexing of the straight links. Extract \(R^{-3}\) as in (25)–(26) for length and mode factors in the adjoint on site amplitudes. Keep four telescoping uniform rolls. Each of these is a centered uniform \(R\)-block average. For one coordinate its Fourier factor and its derivatives in \(q\) have bound \(C_a/(1+|m_\mu|)\) at the alias \((q_\mu+2\pi m_\mu)/R\). Indeed differentiating multiplies the summands by powers of the centered offset divided by \(R\), bounded with bounded total variation over the interval. The finite summation by parts bound is \(C_a/(R|\sin(\xi_\mu/2)|)\), in addition to the constant bound. The aggregate of the other rolls has displacement at most \(C R\max J\), so derivatives cost at most \(C_a b^{C_a}\). The straight average and residue phase have bounded derivatives in \(q\). Intermediate projections are dropped as in (25). Thus these factors after extracting \(R^{-3}\) cost at most \(C b^C\prod_\mu(1+|m_\mu|)^{-4}\) through the stated derivatives.

Each differentiated fine difference multiplier or fine inverse covariance costs at most an extra \(C b^C/(R|\xi|)\) per derivative relative to its size bound, and \(R|\xi|\ge|q|\). For the undifferentiated powers use
\[
            R^{-3}|\xi|^{j-2}|q|^2
                    \le R^{-1-j}|q|^j,\qquad j\le2 .
\]
Together these give (34) after summation. At the frequency seams one simply permutes the aliases, using the periodic tail-based symbols. The zero input frequency is assigned zero.

Here is the summation to physical links. On the coarse frequency grid of side \(Qs\) use a smooth dyadic partition about zero down to radii of order \(1/(Qs)\). For an annulus of radius \(r\) the number of frequencies is \(O((Qsr)^4)\), and the cut symbol has derivatives through order six bounded by \(C b^C R^{-1-j}r^{-a}\). Its discrete inverse Fourier coefficients at centered displacement \(z\) are bounded by
\[
              C b^C R^{-1-j} r^4 (1+r|z|)^{-6}.
\]
For \(r|z|\le1\) sum directly. Otherwise sum by parts six times in a largest coordinate, using the forward grid differences bounded by \(C b^C R^{-1-j}(Qsr)^{-6}\) by repeated integration of derivatives. The shifted supports still have the stated count. A bounded number of innermost modes can instead be summed separately with total coefficient norm \(O(b^C R^{-1-j})\). Thus each annulus costs \(O(b^C R^{-1-j})\) in absolute sum. The \(O(1+\log(Qs))\) annuli cost at most a further polynomial in \(b\), proving (33).

### 9.2 An actual regular term after a long transport

**CITED.** The extra regularity here is RG/Activities.lean:28–38,62–75,98–111,129–132, RG/Masks.lean:113–167 and Lattice/Support.lean:49–78. The budget order is at least six. Every unmasked regular label is gauge invariant, zero at the identity, local on its support, and has zero log Hessian on every pair of affine directions about its anchor when the support is nonwrapping. The absolute derivative estimates hold on the healthy set also for constant component-size directions \(\le\tau_i\). In particular the affine condition is on the label, not just on its sum after averaging.

**PROVED.** Put \(Y_i=\exp x_i\) link by link. For each fixed \(\epsilon>0\) and \(d^\epsilon\le R\le d^{\lambda}/s\), in **both** actual histories,
\[
             \frac1{(Qs)^4}\left|\sum_z R_z^a(Y_i)\right|
                      \le C b^C R^{-1}+O_M(d^{-M}) .              \tag{35}
\]
Here \(R_z^a\) is taken at level \(i\). Also both gases equal one at this argument. There is no condition on the field at level \(k\) beyond the bound on its chosen logs.

*Proof.* Equation (33) implies that all links are within \(C b^C/R\) of one, hence no flags. Discard labels with cover number greater than \(b^2\) at cost \(R^4 b_i^{-11/10}e^{-c b^2}\) per initial site by the budget. Every remaining support lies within radius \(C b^2(1+\lceil(\log b_i)^2\rceil)\) of its anchor by connectedness of the cover. This is nonwrapping. On this box write \(u\) for displacement from the anchor. For each direction \(\mu\),
\[
       x_{i,\mu}(u)=a_\mu+\sum_\nu u_\nu A_{\mu\nu}
                     +O(b^C R^{-3}), \qquad
       |a_\mu|\le C b^C/R,\quad |A_{\mu\nu}|\le C b^C/R^2 .
\]
This follows by summing second differences on the box. Apply the vertex gauge \(\exp(\sum_\nu u_\nu a_\nu)\) there, with the sign chosen to cancel the constant link log. The resulting log equals an affine function of \(u\), of size \(C b^C R^{-2}\) on this box, plus \(O(b^C R^{-3})\). Indeed the linear terms give \(\sum u_\nu A_{\mu\nu}\). The quadratic terms of the three exponentials use only \(a_\mu\) and \(\sum u_\nu a_\nu\), since the slopes already have order two. The commutator of the latter with itself vanishes, leaving at most linear dependence on \(u\). Taylor's formula on a fixed neighborhood of zero bounds the rest as asserted. This argument requires no global gauge choice.

Extend the new logs by zero off the label's links, using locality, and call the result \(v\). The segment \(\exp(tv)\), \(0\le t\le1\), stays healthy since all links are that small. For its affine approximation \(w\) one may likewise use just the restriction, extended by zero for norm estimates. In the identity of zero Hessian use the unrestricted affine function, which agrees on every read link. The first derivative at zero is zero by constant color conjugation, since SU(2) has no invariant linear form in its adjoint representation. This also follows by averaging each link direction over conjugations. Let \(a_l\) denote the derivative budget of the label. The diagonal Hessian vanishes on \(w\). Its mixed coefficients can be bounded by \(C a_l/\tau_i^2\) on unit component-size directions by polarization of the diagonal directional derivative bound. Thus its value on \((v,v)\) costs at most \(C a_l b^C R^{-5}\). The third-order remainder costs \(C a_l b^C R^{-6}\), by the derivatives along the one-parameter subgroup. Powers of \(\tau_i^{-1}\) are included in \(b^C\). Sum at each anchor, then multiply by \(R^4\) for the number of anchors per initial site. This proves (35). In particular this is a bound on the real functions, even when their Taylor expansions beyond the available orders are unknown.


### 9.3 A conditional integral with no outer action left to match

**PROVED.** At level \(i\) write \(S_i^B\) for the reference's actual scalar-weighted channels **with scalar set to one and the loop omitted**, including the kept and clipped tests. Put \(z_i=\beta_i^A-\beta_i^B\), at finite fine horizon and tuning as before. Use the following function of a real group field:
\[
 D_i(Y)= -\left[\log \rho_i^A(Y)-\log \rho_i^B(Y)\right]_{1}^{Y}
                       -z_i S_i^B(Y),\qquad
 [f]_{1}^{Y}=f(Y)-f(1).                                         \tag{36}
\]
In (36) the bracket acts on the log-density functions of the displayed argument. Only \(z_k\) tends to zero by calibration. No rate or vanishing is assumed for any other \(z_i\).

For the lifts of §9.2 one has uniformly
\[
       (Qs)^{-4}|D_i(Y_i)|
                  \le C_\sigma d^{-g_*}+ C b^C/R + O_M(d^{-M}) ,
                 \qquad R\ge d^\epsilon.                        \tag{37}
\]
Indeed the remaining principal difference is \(\beta_i^A(S_i^A-S_i^B)\), by exact subtraction. All masks are inactive in the sense that the terms pass their tests. The curvatures are \(O(b^C/R^2)\), by the first difference bound and the quadratic error of multiplying the links. Use the same lifting proof §8.2 with cutoff \(b^2\), paying arbitrary inverse powers of \(d\) for the path tails. Applied to these fields the error arrays in degrees two to four cost \(b^C d^{-g'}R^{-4}\) per **fine** site for an exponent \(g'>g_*\) by the strict choice in §8.7. The principal remainder costs \(b^C R^{-10}\) and the loop remainder \(b^C R^{-6}\). Multiplication by \(R^4\) preserves the displayed power for the errors. Use (35) for the rest. At identity every regular term vanishes, each gas is one and all path terms vanish. This proves (37).

Take \(\lambda=1/2,\ h=\max\{i:d_i\le d^\lambda\}\) and \(Y_k=U\). Use a measurable bounded log of every input link, zero on the identity, possible for SU(2) by the axis-angle representation with a fixed axis at the antipode. Use (33) for the rest of the lift, **without** taking new principal logarithms between levels. For \(i=k,\ldots,h-1\) write \(K_i^a(Y\mid W)\) for the actual integrated forward density from \(i+1\) to \(i\), and \(\pi_i^a(W\mid Y)\) for the corresponding reverse density against product Haar on ordinary fine links. Here the step is indexed by its **output**. Take the pointwise version
\[
 \pi_i^a(W\mid Y)=
 \frac{\rho_{i+1}^a(W) K_i^a(Y\mid W)}
      {\int \rho_{i+1}^a(W')K_i^a(Y\mid W')\,dW'} .
\]
The forward density sums every tag with its own true mass and noise. The denominator is the continuous positive density of \(Y\) even if the chosen kernel version is discontinuous as a function of \(W\). All numerators in this formula are positive. Define the explicit real number depending on \(U\)
\[
 \begin{split}
 B_i(U)={}&
  \left[\log\frac{\pi_i^A(W\mid Y)}{\pi_i^B(W\mid Y)}
        -\log\frac{K_i^A(Y\mid W)}{K_i^B(Y\mid W)}\right]_{(1,1)}^{(Y_{i+1},Y_i)}
       + z_{i+1} S_{i+1}^B(Y_{i+1})-z_i S_i^B(Y_i).
 \end{split}                                                     \tag{38}
\]
Here \(B_i(U)\) is a scalar error, distinct from the linear straight map in §6. It satisfies
\[
       B_i(U)=D_i(Y_i)-D_{i+1}(Y_{i+1})
\]
by substitution. The signs can also be checked by writing the cost at the output as the input cost plus negative log of the forward kernel plus log of the reverse conditional, with constants subtracted. Thus with the actual ordered upper limits at fixed \(t\),
\[
 \boxed{\displaystyle
  \Omega(n,k)\le {\cal L}\operatorname{osc}_{U\in{\cal G}}
                       \sum_{i=k}^{h-1} B_i(U)
      + C_\sigma (Qs)^4
          \big(d^{-g_*}+d^{-(1/2-\sigma)+o(1)}\big).}             \tag{39}
\]
The reverse inequality up to the same additive error holds as well, by oscillation subadditivity in the other direction. Here (37) is uniform, and \(z_k\) times the bounded action tends to zero at fixed \(k\). Choose \(0<\sigma<\min(g_*/4,1/10)\). Then the last summand in (39) pays a positive power on the whole cube. This includes the full original regular term at the far endpoint, and **all** flags there have been dealt with at the actual lifted argument. For any fixed \(\epsilon>0\), all summands with \(d_{i}/s\ge d^\epsilon\) in the range of (39) cost in total at most
\[
            C_\sigma (Qs)^4\big(d^{-g_*}+b^C d^{-\epsilon}\big)
\]
by telescoping from the first such \(i\). Even their separate absolute bounds cost only an extra \(O(\log d)\). For a whole-cube gain via this last estimate take \(\epsilon>4\sigma\).

There is an integral form of the unpaid part which removes the arbitrary evaluation of a reverse density at \(W\). For any pair \((W,Y)\) in the bracket of (38), define
\[
 \begin{split}
 H_i(V,Y)={}&D_{i+1}(V)+z_{i+1} S_{i+1}^B(V)
                               -\log(K_i^A(Y\mid V)/K_i^B(Y\mid V)),\\
 I_i(W,Y)={}&-\log\int \exp\{-H_i(V,Y)+H_i(W,Y)\}\,
                                            \pi_i^B(dV\mid Y).
 \end{split}
\]
Direct cancellation with the denominator gives
\[
 B_i(U)=
 \left[I_i(W,Y)-\log(K_i^A(Y\mid W)/K_i^B(Y\mid W))\right]_{(1,1)}^{(Y_{i+1},Y_i)}
                 + z_{i+1} S_{i+1}^B(Y_{i+1})-z_i S_i^B(Y_i).     \tag{40}
\]
Indeed \(I_i=\log(\pi_i^A/\pi_i^B)\) at the marked input. In particular \(I_i\) vanishes if \(H_i\) is constant in its first argument. In general, with \(\pi_\theta\) the normalized tilt of \(\pi_i^B(\cdot\mid Y)\) by \(e^{-\theta H_i}\),
\[
 I_i(W,Y)= \mathbb E_{\pi_i^B(\cdot\mid Y)} H_i - H_i(W,Y)
            -\int_0^1(1-\theta)\operatorname{Var}_{\pi_\theta}(H_i)\,d\theta .
                                                                    \tag{41}
\]
Differentiate the finite log integral twice. Boundedness for every fixed finite step follows from the positive noise bounds and bounded costs. In (41) the first expectation uses the *actual* conditional of the reference. The intermediate tilts are a calculus device only. The sign of the variance is fixed, but it does not order the differences between \(Y\) and identity.

**ARGUED — scope of the gain.** The cost \(R^4\) in (35)–(37) was already paid. A surrogate that transported all errors by the stationary derivative would now predict an affirmative answer. The integral (40) shows exactly what that omits. In particular (39) is an equivalent estimate up to the paid endpoint, not evidence that the integral is small. The construction of \(Y_i\) is for bounding that endpoint. It is not a proposal to generate the two readings from one shared trial field. All estimates above §9 continue to use the original probabilistic readings.


## 10. A discriminating test on the real stopped measure

### 10.1 Size allowed in the regular norm

**PROVED conditionally.** One useful stage bound, for the actual regular order \(o\) and power \(P\) at level \(k\), is
\[
                            Po\le C\log \ell,\qquad \ell=d_{k+1}/d_k .
                                                                    \tag{42}
\]
For clarity, the particular pre-block inequality I need is \(8\le {\rm credit}(G,\mathrm{params}_k)\ell\). Here is the source trail, in addition to the common recipe of §5. Use the published Campaign's Lyrics with a step above \(k\) (BUILD:8851–8853). FullVolume/C/Songbook.lean:62–74 and FullVolume/C/Ribbon.lean:28–36 give the corresponding Chord and its earns. Under PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP, Roof/Income.lean:20–29 and Venue.lean:41–50 give conducts and hearing. In PhysicalNext/V9_JOINT_ENDPOINT_LOAD, Psalm/Madrigal.lean:38–44, Heir/Hiring.lean:37–41, Heir/Choirs.lean:23–27 give early, pre, and \(E_{ji}\ge1\). For this step \(j=J(k+1), i=J(k)\). The inequality is exactly the weakening of \(8E_{ji}\le{\rm credit}\cdot\ell\) in Heir/Afford.lean:39–55, using AnalyticBridge/VERIFIED_RESET_STEP/Inherited.lean:20. This uses the actual receipts of a chosen construction, without enlarging any of its \(\ell\)'s or delaying its calendar.

Indeed by AnalyticBridge/VERIFIED_RESET_STEP/Tables.lean:18–48, Quotes.lean:25–26, Residual.lean:32–36, Clover.lean:45,87, Calculus.lean:56, and UVNext/PRICED_KERNELS/MaskE.lean:68, the reciprocal of the credit is at least a fixed positive multiple of
\[
                      2^o(1+c_G 5^P)^{2o}
\]
for fixed \(c_G>0\). We retained only the nonnegative reset term and within it the pairing cost with colorBill at length four. The color space is nonzero, so the inner-product operator norm is positive. The logarithm of \(1+c_G5^P\) is at least a positive constant times \(P\) for \(P\ge2\). This proves (42). Thus ordinary fixed-size word estimates with loss \(\exp(CPo)\) are \(b^{o(1)}\), even after paying the cost of signed versions.

Now consider the actual level-\(k\) statistic
\[
   T(U)=\frac{b^{-11/10}}{C_k \tau^4}
        \sum_p {\bf1}_{\{\mathrm{Healthy}(\tau,\mathrm{vertices}(p),U)\}}\,
                      {\rm chord}(U_p)^4,\qquad
                    C_k=\exp(C(1+Po)).                           \tag{43}
\]
Here the sum is over positive elementary faces, with the face's four corners as support and a symmetric split over those anchors. It can equivalently be formed by summing over signed copies at each base with a fixed normalizing factor. Use \(C\) sufficiently large depending only on the fixed data. This is a legitimate **regular** sum in the level budget, with room for any fixed additional small factor. For this assertion use RG/Activities.lean:62–75,86–100 and the definitions in §9.2. The unmasked function is a fixed gauge-invariant smooth polynomial in link entries and their conjugates, zero through third order at the identity. All derivatives required in the affine test vanish. To see the derivative bound write the fourth power as a product contraction of four factors \(U_p-1\) or adjoints, with the fixed normalized metric. Each undifferentiated factor on the support costs \(C\tau\). Each derivative of a link in a left increment contributes a matrix of norm \(\le C\tau\,3^P\). Indeed all read positive links have tails at distance at most two from the anchor. On a word, iterated derivatives are sums of insertions, with at most a fixed number of choices per differentiation since the same fixed list of link factors is differentiated, leaving the previous inserted directions fixed. The bound through order \(o\) is \(C'\tau^4 \exp(C'Po)\), as at least four factors of \(\tau\) are always present. The cover number of the support is one eventually and the support exponent is fixed by BUILD:8418. The bounded multiplicity per anchor and all support weights therefore fit by increasing \(C\). This is an admissibility test for a possible term, not a modification to either action.

### 10.2 This fluctuation is present even after removing atypical fields

**PROVED.** Under **either actual stopped law** on \(Q\), for any sequence of events of probability tending to one,
\[
         \operatorname{osc}_{\rm event} T
             \ \ge\ c\,\sqrt{(Qs)^4}\ b^{-11/10} C_k^{-1} H^{-4} .
                                                                    \tag{44}
\]
The lower bound uses fresh independent noises inside the actual field law. No independence of distant gauge plaquettes is needed. It applies to \({\cal G}\), and to a further deletion of any sets of vanishing mass. Constants are uniform in the fine horizon on the tails.

*Proof.* Select a deterministic positive fraction of edges with disjoint enlarged neighborhoods such that no summand of (43), including its entire flag test, can depend on two of them. This is possible by greedy packing since the footprints have fixed radius. Condition on the entire input and tags of the final step to \(k\), and the remaining output edges. At the selected edges the independent left increments about their predictors have the central noise laws with coefficients comparable to \(b\). In the ball \(|u|\le1\) of scaled logs \(u=\sqrt b\,\log(\text{increment})\), the laws have a density bounded above and below by positive constants, and the probability of chord \(>\tau/20\) tends to zero uniformly. Indeed in a fixed exponential chart the price is comparable to squared radius and Haar volume has a smooth strictly positive density. Outside that chart the price has a positive minimum if the chart is taken about the unique minimum. Integration gives normalization comparable to \(b^{-3/2}\) and a Gaussian tail at \(H\) within the chart. For SU(2) these facts also follow directly from writing a unit quaternion as \((\cos r,\sin r\,\omega)\) with volume proportional to \(\sin^2 r\,dr\,d\omega\).

Call a selected site of this test clean if, replacing that one link by its predictor, every face used in its affected summands or their flag tests has chord at most \(\tau/3\). The expected fraction failing tends to zero. Use (515) or the site bound of BUILD:8212–8216 on the finitely many original faces, and then the single noise tail just proved. The clean set is known from the conditioning. With high probability a positive fraction remain clean. At each such edge disclose whether \(|u|\le1\). Independently there is a fixed positive chance of this event. By the variance bound for sums of independent indicators, with high probability at least a fixed positive fraction of all selected edges succeed. Disclose also the values of failures and all other still unspecified edges. The successes are independent with their truncated laws. On varying these remaining increments no mask in their affected summands can switch, since the chord change is at most \(C/\sqrt b\ll\tau\). All such masks pass. Changes to other terms are absent.

In units before the prefactor in (43), and multiplying by \(b^2\), the varying part from one success is uniformly within \(o(1)\) of a polynomial
\[
                         \sum_{p\ni e} |a_p+O_p u|^4 ,
\]
where \(O_p\) is orthogonal and \(|a_p|\le C H\). The sum only needs faces actually containing the edge. Others in its flag neighborhood are constant. To verify this, base each loop at the link insertion, reversing if necessary. The perturbation is a left multiplication up to isometry of the direction. The original holonomy with the predictor has a log bounded by \(C\tau\). Multiplication and chord expansion about identity have errors in the displayed fourth-power expression bounded by \(C(1+H)^5/\sqrt b=o(1)\), by Taylor's formula. The leading quartic coefficient is a fixed positive multiple of \(|u|^4\). Its distance in squared Lebesgue \(L^2\) on the unit ball from the polynomials of degree at most three is strictly positive. This follows by finite dimensional closedness and the polynomial identity on the open ball. The uniform density lower bound therefore gives variance at least \(c>0\) for the scaled varying part, independent even of the lower-order coefficients. Its centered fourth moment is at most \(C(1+H)^{16}\).

Take two independent copies given the last disclosure. Their scaled sum difference has conditional variance \(\ge c V\), \(V=(Qs)^4\), and fourth moment at most a constant times its variance squared. Indeed the fourth moment of a centered independent sum is bounded by three times the variance squared plus the sum of fourth moments, and \(V(1+H)^{16}=o(V^2)\). Splitting the second moment at half its value and using Cauchy–Schwarz on the upper part gives probability at least a fixed positive constant of absolute difference \(\ge c'\sqrt V\). Each copy unconditionally has the actual stopped law, so with probability tending to one both are in the prescribed event. Undo the factors \(b^2\) and \(b^{-11/10}/(C_k\tau^4)\), proving (44).

**ARGUED — relevance and limit.** Equation (44) answers one occurrence question. The stopped measure genuinely samples the fluctuations that can defeat an absolute regular-action estimate, even after rare fields are removed. If a difference such as (43) survives in (36) at \(k\), with all other terms smaller in oscillation than half the scale in (44), (1) cannot have the needed power. This does not show that the coefficient survives. The same calculation cannot lower-bound observed KL, since the lower-level readings can suppress a fine fluctuation. Nor does (44) give a second Wilson history differing by (43). It shows why mere validity of each history in the regular norm, plus concentration at the last noise, is insufficient for my stronger test. A real comparison must exploit the equations relating the histories or avoid using all this information at \(k\).


## 11. A smaller local test for the conditional integral

**PROVED on the same log and erasure inputs.** The remaining integral need not be bounded by comparing whole lists of forced labels, nor must one compare broad changes of the observed field one history at a time. There is a test using one **ordinary posterior first moment** per link, evaluated on inputs with polynomial period in \(b\) in lattice units. It is sufficient to do this test on fields with at most one sparse exceptional region per such period. The price before squaring is the full four-dimensional volume. The reduction uses additivity on safe fields, followed by exact likelihood derivatives of positive laws. It does not use a general implication from full conditionals to joint KL, which §1 disproves.

### 11.1 The input class and derivative

Use
\[
   \xi=b^{-1/2}H^{3/8},\qquad \zeta=b^{-1/2}H^{1/4},
      \qquad r=\lceil b^{400}\rceil .
\]
Let \(\Omega_-\) have the definition (1) with marking threshold \(\xi\) in place of \(b^{-1/2}H^{3/4}\), and the same \(D_1,u\). This smaller set still suffices in (15). To see it, in (4)–(5) use \(\zeta\)-marking instead of \(\eta\) and erase the corresponding holes with subdivision \(\lfloor\zeta^{-1/2}\rfloor\). The proof at BUILD:8440–8448 applies because this radius is still \(b^{1/4+o(1)}\) and \(O_G(\zeta)<\xi<\tau\). On \(D\) use the component bound at \(\zeta/2\), also in §5.1. The site prices apply since \(\zeta/2>b^{-1/2}H^{1/8}\) eventually. The folds now meet the smaller marking test, and (6) holds without changing its original threshold since \(\zeta/2<\eta/2\). No change to the actual kernels or tunings occurs.

Let \(q\) now be a *lattice* side divisible by four and dividing \(Qs\), constructed by taking \(q=4d_k/d_l\) with \(l\) the largest index for which \(d_k/d_l\ge b^{41000}\). Thus \(4b^{41000}\le q\le b^{41002}\) eventually by (509). This \(q\) is not a new physical measuring side or a tuning period. A \(q\)-field \(Y\) is repeated on the entire \(Q\)-cube at level \(k\), denoted by \(\widetilde Y\). In each \(q\)-cell require every face chord \(\le\eta/4\) except for at most \(b^{50}\) faces, whose bases all lie in one cyclic ball of radius \(b^{1300}\). Call this class \({\cal A}_q\). The exceptional list may be empty.

For a level-\(k\) edge \(e\), let \(Z_e^a\) be the actual noisy-link natural parameter in the last step to \(k\), that is the tagged predicted unit quaternion times \(c_p\beta_{k+1}^a\). Let \(P^\perp_y\) denote orthogonal projection onto the tangent space of the unit sphere at \(y\). Test
\[
 J(n,k)={\cal L}\ \sup_{Y\in{\cal A}_q,\,e}
  \left|P^\perp_{\widetilde Y_e}
       \left\{\mathbb E_A[Z_e^A\mid U_k=\widetilde Y]
                  -\mathbb E_B[Z_e^B\mid U_k=\widetilde Y]\right\}\right| .
                                                                    \tag{45}
\]
Use the full Bayes formula with the **entire** likelihood at that field, including every tag, as in (38). At fixed geometry it defines the expectation pointwise. It is the single-link gradient of \(\Phi=\log\rho_Q^A-\log\rho_Q^B\), since differentiation of the last noise exponential in a unit tangent direction inserts just the scalar product with \(Z_e^a\). The normalizer is independent of the output. This is the derivative of an actual stopped likelihood after all earlier steps. It is not the unconditional mean of either predictor.

I claim
\[
                \Omega_-(n,k)\le C (Qs)^4 q\,J(n,k)+O_M(d^{-M})
                              \qquad\text{for every fixed }M.     \tag{46}
\]
The \(q\) in front is only \(d^{o(1)}\). Both occurrences of \(s^4\), in the number of true sites here and in (22), are important. No product of the two is needed.

### 11.2 Localizing the likelihood at this accuracy

Use on \(Q\) the following consequence of the proof of (920), now with polynomial \(r\). For fields with all \(D_1\)-components of sites over \(\eta/2\) of size at most \(b^{60}\), \(\Phi\) has a translation and reflection invariant local sum approximation \(\Phi_{\rm loc}\) of radius at most \(10r\) with uniform error \(O_M(d^{-M})\). This version only concerns individual fields. It does not assert the high-probability estimate needed for (3).

Here are the changes to (6). In BUILD:15205–15221 the heavy set test applied at \(r/100\) is ruled out by
\[
                    b^{240}(1+2n'/D_1)< n'/b^{80}
\]
for every \(n'\ge r/400\) eventually. A radius \(b^{300}\) would fail this sufficient inequality at the lower endpoint. The chosen \(b^{400}\) leaves room and is still far smaller than the separation used below. As in §4.3 the bound passes to all sufficiently small perturbations with threshold \(\eta\). The proof of (921) uses just this safety, the search margins and the connected length estimate in BUILD:15217–15221. It yields per-root error \(e^{-r/b^{10}}\) here too. The count of sites is \(\exp(O(b))\). Truncate the other terms at path length and cover number \(b^{100}\), of radius \(o(r)\) with total error smaller than any power of \(d^{-1}\). The local completion and averaging in BUILD:15223–15225, then convolution as in §4.3, yield the assertion at these arguments. Use this local sum only for rectangular identities **inside \(Q\)**. It never replaces the much more accurate likelihood used in (12).

For \(U\) in the smaller set of (1), use the \(q\)-folds of (F) on this local sum. The pullbacks can be repeated to \(Qs\). Every \(D_1\)-component at threshold \(\xi\) in a repetition has size \(\le 16^2 u\), by the proof of §3. In detail the image in one axis lies within diameter \(16D_1 u\ll q/4\), so a lifted component sees at most one turn even with infinitely many copies. The same branch count applies. All endpoints therefore meet the hypothesis for \(\Phi_{\rm loc}\). Since \(q\) divides \(Qs\), the repeated total on \(Q\) is precisely \((Qs/q)^4\) times the \(q\)-total of the local rule. Subtract its value at the identity in (F). We obtain
\[
 |\Phi(U)-\Phi(1)|\le 81 \max_W |\Phi(\widetilde W)-\Phi(1)|
                                   + O_M(d^{-M}),                 \tag{47}
\]
where \(W\) ranges over the small pullbacks. Maxima over an arbitrary class can be read as suprema. The \(Q\)-normalization cancels. In particular there is no change of a bare partition function at this step.

### 11.3 Isolating the marks

In \(W\) group the vertices marked at \(\xi\) with connection distance \(\lceil b^{1200}\rceil\). Each group has at most \(16^2u\) vertices, of diameter at most \(C b^{1240}\). Erase the \(b^4\)-holes of these vertices using the subdivision with \(\xi\) in place of \(\eta\), as in §7.3. Apply the geometric construction on the \(q\)-torus, large enough for that subdivision, then repeat. Write \(W^0\) for all erased and \(W^j\) for restoring just the original changed links of group \(j\) in \(W^0\). Thus \(W^0\) has every chord \(\le C_G\xi\), and \(W^j\) has that bound off the one group and its \(O(b)\) neighborhood. The hypotheses of the local approximation hold at all endpoints on \(Q\), since the new faces are below \(\eta/2\) eventually and the remaining sites marked above \(\eta/2\) are a subset of the original \(\xi\)-marked sites. Each summand of \(\Phi_{\rm loc}\) can touch the changed links of at most one group, by the \(b^{1200}\) separation. Therefore
\[
   \Phi(\widetilde W)-\Phi(\widetilde W^0)
    = \sum_j\{\Phi(\widetilde W^j)-\Phi(\widetilde W^0)\}
                                         + O_M(d^{-M}).           \tag{48}
\]
There are at most \(q^4\) terms, absorbed by the available error. For each difference separately change the at most \(b^3\) links per marked vertex along bounded length group arcs, one cell link and all its copies at a time. Only faces incident to those changes can violate the \(\eta/4\) test, at most \(C b^3 16^2 u< b^{50}\) faces in a ball of radius \(b^{1300}\). Thus these paths lie in \({\cal A}_q\). The total number of cell links changed over all groups is at most \(q^4\) times a fixed constant, since the changed sets are disjoint. Multiplying by \((Qs/q)^4\) for copies gives a bound \(C(Qs)^4\) times the finite version of (45) for the first part of (47).

### 11.4 Contracting the clean field

A global logarithm small in every link of \(W^0\) is unnecessary. Apply (F) a second time, now from the repeated \(W^0\) to the same cell size \(q\). All folds remain clean with bound \(C_G\xi\) on the chords. By (47) with this input, it suffices to contract any resulting folded field to the identity at path length \(Cq^5\) per cell, measuring length by summing over links and allowing gauge changes at no cost.

Such a field is the pullback from a box by walks in each axis. Keep the other axes fixed, and decrease the maximum in the first coordinate walk by one, replacing every visit to the last layer by the preceding layer. An edge may now map to a stationary step, which is assigned the identity. On the box make the parallel links between these two layers identity by a vertex gauge. This is possible independently on every such pair. Pull the gauge back. The links parallel to the changed axis require no change, since at the steps becoming stationary their original values in this gauge are identity. The transverse links on the outer layer are within \(C_G\xi\) of those on the preceding layer by the rectangular face between them, including reversed edges. Move them along shortest arcs. All intermediate plaquette chords stay at most \(C'_G\xi\) by the product triangle inequality. The endpoint is again an exact pullback, with plaquette bound \(C_G\xi\), so the error in this bound **does not accumulate** when many layers are changed. The argument includes repeated visits to the shortened layer and stationary steps. After at most \(4q\) operations the walk is constant in every coordinate. The resulting field is identity up to gauge. Both log densities are separately gauge invariant under the retained vertex gauges by the forward gauge covariance and bare invariance. All intermediate fields are in \({\cal A}_q\) since \(C'_G\xi<\eta/4\) eventually.

Each operation uses at most \(C q^4\) bounded arcs per cell. Pay the copies as above, then the absolute sum \(81\) of the second fold and the first one in (47). Taking oscillation and the ordered upper limits proves (46).

**PROVED — rate demanded by this test.** If \(J(n,k)\le d^{-a+o(1)}\), \(a>4\sigma\), then (46) and (15) give
\[
   p=2(a-4\sigma)-5\alpha,\qquad
   0<\alpha<\min\{\sigma c_X,\ (a-4\sigma)/4\}.                  \tag{49}
\]
This pays the two jointly observed lists, including their joint fluctuations and the direction in X. It is sufficient to have the one-link test at the same cutoff \(k\) on the specified repeated backgrounds. In contrast, the mean under the true field of a squared difference of full one-link predictions need not bound even an unchanging two-band sign signal with a changed prior, as §1 showed. Here the uniform tests along complete paths, the two folds and the support estimates supply the missing connection.


## 12. Testing the first unresolved response

### 12.1 A converse for the strong comparison, and a bound without flags

**PROVED.** Write \(\Omega_+\) for (1) with cap \(b^{60}\) and threshold \(\eta/2\). For the endpoints in §11 one can further enlarge this cap or decrease the threshold, but this particular definition suffices. Then
\[
         J(n,k)\le d^{o(1)}(Qs)^{-4}\Omega_+ +O_M(d^{-M}).          \tag{50}
\]
The same estimate holds for the difference of any fixed positive-order directional derivatives along a single-link great circle, uniformly on the test set. This statement is about the strong comparison on \(Q\). Its converse direction does not follow from X alone.

Fix a periodic background in \({\cal A}_q\), one edge, a unit tangent, and the corresponding great circle of variations. Varying this link arbitrarily adds at most a bounded number of marked vertices per cell. Repeating the changes in every cell, or changing in only one, leaves all components at threshold \(\eta/2\) below cap \(b^{60}\). Indeed in a cell the exceptional ball has diameter \(O(b^{1300})\ll D_1\) and the possible added marks are near one translated edge. Neither links two copies of the ball, since \(q\gg D_1\), even when a ball meets cell boundaries. Now the local approximation of §11.2 shows that the change of \(\Phi\) for all copies equals \((Qs/q)^4\) times its change for one copy up to \(O_M(d^{-M})\), since a single local term meets at most one change and all copies are translates on this background. This is an identity of **values**. No regularity of the approximating sum is used. The oscillation bound therefore controls the change for one copy at every angle by
\[
                     (q/(Qs))^4\Omega_{+,{\rm finite}}+O_M(d^{-M}).
\]

To pass to derivatives without a fractional loss in the power, in either actual experiment the normalized one-copy likelihood on this circle is a positive mixture of exponentials with exponent \(X\cos v+Y\sin v\) apart from constants, with \(|X|,|Y|\le C b\). This follows by absorbing the other observations in the positive measure on predictors. In a strip of width \(c/b\), \(c\) sufficiently small, each integrand has argument of absolute value \(<\pi/4\), so the analytic logarithm exists and, after subtracting the value at angle zero, is bounded by \(C' b\). Indeed the real exponents are bounded and the real part of the integral is at least the integral of the moduli divided by two. The Fourier coefficients of that log are bounded by \(C'b e^{-c'|l|/b}\) by shifting the contour. Through frequency \(b^3\) use instead the real supremum bound above for the log **difference** minus its base value. Summing the differentiated series costs a fixed polynomial in \(b\) at any fixed derivative order and \(O_M(d^{-M})\) for the tail. This gives (50) on taking the ordered limits. The operation only requires the last noises at level \(k\).

**PROVED — actual uniform estimate for the clean component of (45).** On the subclass with *every* chord \(\le\eta/4\), the bound I obtain for that first moment difference, after projection, is
\[
                   C_\sigma d^{-g_*}
                      + b^{-3/5} H^{-3/2+o(1)} .                 \tag{51}
\]
The \(o(1)\) in an exponent of \(H\) allows powers of \(\log b\), not arbitrary \(b^{o(1)}\). Here are details.

At a given output edge, sum the derivative budgets of regular supports reading it. A support of cover number \(l\) has anchor within \(C(1+B)l\), \(B=\lceil(\log b)^2\rceil\). Summing over all these anchors and \(l\) gives at most \(C(1+B)^4 b^{-11/10}\), using \(e^{-c l}\). Truncate at \(l=\lceil(\log b)^2\rceil\) at cost \(O_A(b^{-A})\) for every \(A\) in the derivative estimate. For the remaining supports use an axial gauge on a box of radius \(C(1+B)^2\) about the link. All links in the box cost at most \((1+\log b)^C\eta\) in log norm, by commuting paths on the box and bounding chords of the small plaquettes. They may be extended by zero logs off the box for the label. Along the straight path of these logs from zero, all links have size \(o(\tau)\), so the segment is healthy. By gauge invariance the differentiated direction only rotates. The first derivative at flat vanishes. Integrate the second derivative along this path with one unit link direction and one direction of size at most \((1+\log b)^C\eta\). By the definition of left derivatives the link direction can be held fixed in left coordinates. The regular contribution is thus bounded by
\[
          C(1+\log b)^C\, b^{-11/10}\eta/\tau^2
                     = b^{-3/5} H^{-3/2+o(1)} .
\]
There are no gas or mask derivatives on this open healthy set.

For the remaining path terms the proof of (31) works with one differentiated link. More explicitly, at truncation \((\log b)^4\) the number of possible bases affected by that link and the number of insertions per word are polylogarithmic. In the real Taylor expansions of §8.2 the derivative of a transported curvature costs a polynomial in the cutoff, using unitary transport and bounded group derivatives. A derivative of an order-\(j\) remainder loses at most one power of the curvature bound. This follows by writing the remainder in integral form in the curvature arguments. The next fixed derivative of the analytic local word has cost polynomial in length by the same product estimate, including differentiation of transports kept as parameters. Truncation errors in first derivatives are smaller than every power of \(b^{-1}\) by the extra path moment. Thus the scalar-weighted fifth-order and loop third-order remainders cost at most \(b^{1+o(1)}\tau^4 + b^{o(1)}\tau^2=b^{-1+o(1)}\), strictly smaller than the second term in (51). Small coefficient errors cost \(C_\sigma d^{-g_*}\) with the slack of §8.7. The finite scalar mismatch disappears in the prescribed order. This proves (51). For the exceptional region in (45) the direct general score bound is still \(C b\), since the predicted quaternion has unit length. Even (51) by itself is much too large.

There is a corresponding improvement in (22) without differentiation:
\[
             \Omega(n,k)/(Qs)^4
                \le C_\sigma d^{-g_*}
                      + b^{-11/10} H^{-1/2+o(1)} .                \tag{52}
\]
Indeed for all anchors away from the marked vertices of (1) the same axial argument costs \((1+\log b)^C (b^{-1/2}H^{3/4})^2/\tau^2\) times the regular budget, using two integrations from zero. All needed boxes have polylogarithmic radius after the cover cutoff. The other anchors and the long supports cost \(O(b^{-10})\) by the packing and tail arguments of §7. The remainder estimates of (31) and §7.3 are smaller than the displayed second term. The same argument gives \(H^{-5/4+o(1)}\) in place of \(H^{-1/2+o(1)}\) for \(\Omega_-\), using its own threshold \(\xi\).

### 12.2 A one-link fourth derivative in the real posterior

**PROVED.** At the all-identity background take the posterior of \(Z_e^a\) of (45) in either experiment. Put \(X=\langle 1,Z_e^a\rangle\), \(Y=\langle v,Z_e^a\rangle\) for an imaginary unit quaternion \(v\). Let \({\rm cum}\) denote joint cumulants, defined by mixed derivatives at zero of the log moment generating function. Define the following number using that posterior:
\[
       {\cal D}^a=
       3\operatorname{Var}X-3\operatorname{Var}Y
          -6\,{\rm cum}(X,Y,Y)+{\rm cum}(Y,Y,Y,Y).                \tag{53}
\]
It is exactly \((\partial_\theta^4+\partial_\theta^2)\log\rho_Q^a\) at zero on varying this one link along \(\cos\theta+v\sin\theta\). Indeed the change is
\(\log\mathbb E\exp((\cos\theta-1)X+\sin\theta\,Y)\). Its second derivative is \(-\mathbb EX+\operatorname{Var}Y\), and its fourth is \(\mathbb EX+3\operatorname{Var}X-4\operatorname{Var}Y-6{\rm cum}(X,Y,Y)+{\rm cum}(Y,Y,Y,Y)\), by the chain rule. In particular a scalar times the direct Wilson one-link cost makes zero contribution to this combination.

The uniform strong comparison requires
\[
   {\cal L}\,|{\cal D}^A-{\cal D}^B|
                \le d^{o(1)}(Qs)^{-4}\Omega_-+O_M(d^{-M}).        \tag{54}
\]
This follows by the proof of (50) with identity background. Single changes and their \(q\)-periodic copies all meet even the smaller set's component bound. The same test with (43) in the log would give a nonzero fixed multiple of \(b^{-11/10}/(C_k\tau^4)\), since each incident plaquette has chord squared \(2(1-\cos\theta)\) and the masks are identically one near zero. Identity is used as a likelihood evaluation, not as a claimed likely field.

At this particular test the actual decomposition gives
\[
 \begin{split}
 b^{-2}({\cal D}^A-{\cal D}^B)
  &=- b^{-2}(\partial_\theta^4+\partial_\theta^2)
                       (R^A-R^B)(1)
            + O_\sigma(d^{-g_*})+O(b^{-2+o(1)})+o_{\cal L}(1),\\
 {\cal L}\,b^{-2}|{\cal D}^A-{\cal D}^B|
  &\le C_\sigma d^{-g_*}+ b^{-11/10} H^{-4+o(1)} .               \tag{55}
 \end{split}
\]
Here \(R^a=\sum_z R_z^a\) at \(k\), and the first line uses \(o_{\cal L}(1)\) for a term going to zero at fixed \(k\) in the ordered limits. The direct term drops out, principal jets through four and the loop Hessian have a power by §8, and the full loop quartic is bounded by its path moments by \(b^{o(1)}\). The gas is one near identity. Regular derivatives of order \(j=2,4\) are bounded by \(C(1+B)^4 b^{-11/10}/\tau^j\) by the same support sum as in (51). Uniform sums of these derivatives in a healthy neighborhood justify differentiation. Dividing by \(b^2\) proves (55).

**ARGUED.** This is a concrete first missing *actual* cumulant cancellation. To close (46) it would not suffice to pay it only at identity. But a non-power change here would already defeat (1) with the smaller set. Equations (43)–(44) make the size in (55) relevant even on typical fields. No computation in this section establishes such a change between Wilson horizons. The bounds so far permit it.


## 13. The scalar and one-step estimates on these histories

### 13.1 Size and location of the scalar error

**PROVED.** For the two histories in (36) in the interval \(k\le i<h\) the scalar differences obey
\[
 |z_{i+1}-z_i|
       \le C_\sigma d^{-g_*}
        + 2v\,{\rm credit}(G,\mathrm{params}_i)\,b_i^{-1/10}H_i^{-2},
                \qquad H_i=\exp((\log\log b_i)^2).               \tag{56}
\]
Here \(v\) is the common Campaign pay parameter. Use BUILD:8851–8864 for the home representatives of the actual and shifted histories. In the November source FullVolume/Stage/Crests.lean:20–27, Gain/Motion.lean:49–66 and Gain/Rate.lean:78–80, the scalar output drum is bounded in absolute value by fn, without any difference hypothesis. This is \(v\,{\rm credit}\, b_i^{-11/10}/\tau_i^2\) by FullVolume/Table/Mirth.lean:39 and FullVolume/Sym/Purse.lean:26. It is the scalar increment less \(a_i^{\rm kin}\). The latter's difference has a power by (27)–(29), with the strict slack of \(g_*\) and a slightly larger interval. Take the two absolute drum bounds separately. This proves (56). In particular on the ordered tails
\[
       |z_{k+1}|\le |z_k|+C_\sigma d^{-g_*}
                        +(v/32)b^{-1/10}H^{-2}.
\]
At \(h\) the crude sum is \(O_\sigma(b^{9/10}H^{-2})+o_{\cal L}(1)\), using \(h-k=O_\sigma(b)\). This controls the strip but does not pay a power for the last-noise calibration. In (45) those different last-noise coefficients must remain *inside* the posterior. The smaller estimate (51) is obtained after their combination with the rest of the action, and illustrates the loss from pricing a kernel change separately.

### 13.2 What the available contraction leaves

**CITED and ARGUED.** A tempting step is to start two inputs at \(h\), attach each to the **same** recipe on \([k,h]\) and shoot so that \(z_k=0\). I examined both the small factor in the regular term and the identification of the inputs.

* The one-step estimate in FullVolume/Gain/Rate.lean:93–103 acts on representatives of a common pair of spaces for a **single** Chord. Its factor is \(8\,{\rm glint}=1/16\), FullVolume/Amp/Shelf.lean:18. Even in the optimistic case of unchanged scalars the rate furnished by multiplying that factor is \(16^{-(h-k)}=d^{-o(1)}\). Indeed the logarithmic mesh increments \(\log\ell\) tend to infinity by RG/History.lean:88–109, so \(h-k=o(\log d)\). This computation concerns the strength of the estimate, not a lower bound on the actual error.
* There is a more informative earlier bound. In PhysicalNext/V9_JOINT_ENDPOINT_LOAD/Heir/Choirs.lean:23–29,31–55, the real regular part named there costs \(E_{ji}/\ell\) times the incoming regular budget, from a per-input \(\ell^{-5}\) and a multiplicity \(\ell^4\). In PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Brim/Level.lean:49–79 the principal part of Houses has that factor and the second part has a price decaying at fixed stage as the coupling parameter grows. See Roof/Gates.lean:39–68 for the conversion to fixed budgets, and FullVolume/C/Paint.lean:49–78, C/Songbook.lean:30–42, Sym/Purse.lean:25–46, Sym/Shorn.lean:73–105 for combining those budgets with other terms. The inequality used in (42) retains \(E_{ji}/\ell\le {\rm credit}/8\). This alone gives no fixed inverse power of \(\ell\) after conversion to the output budget. An eventual estimate at **each fixed stage** cannot just be inserted at a moving stage with the existing delays. No enlargement of the published factors has been made here.
* FullVolume/Table/Vola.lean:29–43 allows general admissible representatives in the prescribed spaces, but register uses the path **at that horizon**. It does not say that another horizon's density has such a representative. On flag-free fields (31) is favorable to a change of representation in value. The actual input condition also charges derivatives through the stage order in its weighted directions, affine cancellation of each nonwrapping label, and all forced supports and tests, RG/Activities.lean:70–111. In particular converting an unmasked cancellation of row terms to a cancellation of the clipped and kept expressions across a flag can have a new boundary contribution. The small *absolute* budget for signed labels is not a small *relative* error on the gas with mandatory inventories. The crude erasure argument at (5) permits a log cost \(C b^4 w\) on a component of \(w\) marks. Dividing a power-small absolute error by the resulting lower bound can lose even that power. The step remains unproved also on the cleaner case tested by (53).

Thus I have no justification for applying (532) across horizons. Even if one obtains a common input representation at \(h\), the recipe determines the scalar of each next forward kernel. Replacing a fine scalar along this interval changes the actual fine law. One possible direction is to represent the **reference** input in the fine recipe, preserving the fine path exactly. The reference's new calibration would then have to be fixed from the limiting data, and its resulting law and slope proved again. I have not used such a change anywhere in (1)–(56).


## 14. Removing the scalar mismatch from the one-step comparison

**PROVED below.** There is a way to run a difference equation in **actual log densities** with a common forward kernel at every comparison step, paying the scalar change by a measured projection of that same difference. This bypasses the requirement to write one input in the other horizon's system of labels. It does not assert contraction of that equation.

### 14.1 Extracting the scalar directly from a density

For a translation-invariant, gauge-invariant cost \(F\) smooth near identity on grid side \(l_i=Qd_i\), let \(H_{x,y}\) be its log-coordinate Hessian on direction-two edges at sites \(x,y\), with the same fixed unit color. Use the real linear functional
\[
       {\cal K}_i F=-\frac12\sum_y {\rm lift}(y)_1^2\,H_{0,y}.
                                                                    \tag{57}
\]
Here \({\rm lift}\) uses centered torus representatives. This functional on a normalized cost is designed to return one on the Wilson energy. Put \(F_i^a(Y)=-\log \rho_i^a(Y)+\log\rho_i^a(1)\). For every history used here, including the trial shifts staying in (531) down to \(i\),
\[
              |{\cal K}_i F_i^a-\beta_i^a|
                    \le C \exp(-d_i^{1/2})                       \tag{58}
\]
eventually, uniformly for \(k\le i\le h\).

*Proof.* For the unmasked principal Hessian the second moment is the coefficient of \(q_1^2\) in its Fourier symbol on the direction-two entry along axis one, equal to one by §8.6. For the loop it is zero. Truncating either underlying path expression at \(l_i/100\) before periodization changes the value in (57) by at most \(C l_i^C b^C\exp(-c\,{\rm width}_i l_i)\), including the scalar and the cover moment error. All shorter displacements are represented exactly. At identity all masks pass on an open set and the gas there is identically one.

For the regular term use the average of (57) over choices of first site, changing \(y\) to relative position. For a label of nonwrapping support take the lift about its own anchor. Differences of the two lifted positions have no wrap. Its Hessian on these edges annihilates constant directions **paired with arbitrary directions**. Indeed a constant color on all direction-two links in this support and zero in the other directions is a gradient there, using the second lifted coordinate for the potential with the appropriate sign. Extend the vertex potential arbitrarily outside the support. Differentiate gauge invariance, then differentiate again in the arbitrary direction. The term from varying the gauge tangent vanishes by the zero first derivative at identity, proved in §9.2. Locality gives the stated annihilation. Consequently the two square terms in \((u_1-u'_1)^2\) vanish on summation against the Hessian. The cross term vanishes by RG/Activities.lean:70–75, taking the two affine directions proportional to \(u_1\) on direction-two links. Thus each nonwrapping label contributes zero to the averaged expression. A wrapping label has cover number at least \(c l_i/(1+B_i)\), here \(B_i=\lceil(\log b_i)^2\rceil\). Its second derivatives cost at most its budget divided by \(\tau_i^2\). Even bounding all pairs by a polynomial in \(l_i\), the summed tail is at most \(C l_i^C b^C e^{-c l_i/(1+B_i)}\). The estimates on \(b_i\) and the width prove (58). This proof uses no formal expansion in the inverse coupling.

### 14.2 A comparison along one reference curve

Write \(B(u)\) for the trial at the reference horizon \(n\) and period \(Q\) displaced at the top by \(u\), using exactly the recipe in §5. Let \(A\) be a finite member on the ordered fine tails. For **proof only**, at every \(i\in[k,h]\) choose the unique small top shift \(u_i\) of this curve such that
\[
                         \beta_i^{B(u_i)}=\beta_i^A .
\]
They exist simultaneously. Uniformly through this interval the two original central values differ by \(o(b_k)\), by Running with the early stages separated off as in §2, \(b_i/b_k=O_\sigma(1)\), and the bounded tuning shifts. Apply the secant argument of §5 on a common top interval with endpoints twice the maximum absolute discrepancy, all \(o(b_k)\). All these trials stay mild down to \(k\). They are evaluations of **one** deterministic family of histories, not alternative choices of fine histories. The fixed reference shift of §5 is the ordered limit of \(u_k\) at fixed \(k,n\), by the lower secant bound. Its stopped densities converge uniformly to this fixed reference in that comparison. For instance on the fixed finite cube the bare and forward noise log changes are bounded by the finite counts times the scalar changes, with unchanged conditional tag rules, and the latter changes go to zero by (532). The same reasoning applies on any fixed rectangle. The measurement rule never needs access to \(u_i\) of the currently sampled fine member.

Set
\[
             E_i= F_i^A-F_i^{B(u_i)},\quad
             \delta_i=\beta_i^A-\beta_i^{B(u_{i+1})},\qquad
             C_i=\frac{F_i^{B(u_i)}-F_i^{B(u_{i+1})}}{\delta_i}.
                                                                    \tag{59}
\]
If \(\delta_i=0\) take \(C_i=S_i^B\). The numerator then vanishes by uniqueness. In §14 only, \(C_i\) denotes this scalar secant function, distinct from the inverse matrix of §6. The operator
\[
   ({\cal T}_i f)(Y)
       =\int_0^1
          [\,{\mathbb E}_{i,\theta,Y} f(V)\,]_{1}^{Y}\,d\theta,
 \qquad
  d\mu_{i,\theta,Y}(V)\ \propto\
      e^{-F_{i+1}^{B(u_{i+1})}(V)-\theta E_{i+1}(V)}
           K_i^{\beta_{i+1}^A}(Y\mid V)\,dV                       \tag{60}
\]
uses a single common kernel, with the tags integrated in the specified way. The bracket subtracts the same expectation with output identity. Here the probability measure includes its own normalization at each output and \(\theta\). The operator is linear in the test \(f\) at the fixed actual endpoints. The dependence on those endpoints is retained in all products of operators.

The exact comparison and its projected form are
\[
 \begin{split}
     E_i &= {\cal T}_i E_{i+1}-\delta_i C_i,\\
         &= (I-C_i{\cal K}_i){\cal T}_i E_{i+1}+\epsilon_i C_i,
           \qquad |\epsilon_i|\le 2C e^{-d_i^{1/2}} .              \tag{61}
 \end{split}
\]
Indeed, both \(A\) and \(B(u_{i+1})\) transfer with precisely that kernel. The derivative of the negative log output integral in \(\theta\) is the expectation in (60). The integrated difference is \(F_i^A-F_i^{B(u_{i+1})}\). Subtract the genuine reference secant for the first identity. Apply (58) to the two output densities in that integrated difference. Their scalar difference is \(\delta_i\), proving the second identity. The small scalar in (61) is an additive estimate. It is not divided by a possibly tiny \(\delta_i\).

**PROVED — prices of these operations.** For fixed data,
\[
       \|C_i\|_\infty\le C_Q d^4,\qquad
       \|{\cal K}_i{\cal T}_i f\|\le C_Q d_i^6 b_i^2\|f\|_\infty .
                                                                    \tag{62}
\]
The first inequality follows from \(|u_i-u_{i+1}|\le2|\delta_i|\) for the two shifts and the uniform lower-level secants of §5. Sum the bare Wilson price change and the changes of all noise log densities down to \(i\), using \(\sum_{v\le n}d_v^4\le C d^4\), then center at identity. The result holds also in the zero case by the path budgets. For the second bound differentiate (60) twice in two single output links. The first derivative of the conditional expectation is a covariance with a score of norm \(O(b_i)\). The second is a third joint cumulant with two such scores plus a covariance with a second log derivative of size \(O(b_i)\), by the exponential noise formula with tags retained. This gives \(C b_i^2\|f\|_\infty\) per entry. Sum in (57). No derivative of the integrand with respect to an input link is needed.

Thus the total sup norm contribution of the scalar errors in the iterated (61) is \(O_M(d^{-M})\) for every \(M\). The argument is valid even under multiplication by the crude per-step \(C_Q d^{C}\) operator bounds, since there are only \(O_\sigma(\log d)\) steps and \(s=d^{\sigma+o(1)}\). All operations with \({\cal K}_i\) are on smooth outputs, since the last noise is smooth, also for bounded measurable \(f\).

For small fields the measured secant in (59) is considerably better than the first crude bound. On the set without flags the difference between \(C_i\) and \(S_i^B\), per site in total value, is at most \(C b_i^{-11/10-31/32}\). Indeed the loop and path are common to \(B(u_i)\) and \(B(u_{i+1})\). The gas is one. The common norm estimate (532) bounds the difference of their activities by \(C|\delta_i| b_i^{-31/32}\) in the normalized budget, using the uniform secant estimate throughout that suffix. For this use of the norm see BUILD:8853–8859 and the budget identities of FullVolume/Table/Vola.lean:35–44 and FullVolume/Gain/Motion.lean:94–97. Applied to a difference in the common linear home space, the regular coordinate has the same per-anchor bound scaled by its norm, by homogeneity of supBounds and the weighted absolute sum. This argument concerns two points of the **reference** curve only. It makes no common-label assumption for \(E_i\).

### 14.3 A remaining product on the same data

**PROVED.** Define \({\cal P}_i=(I-C_i{\cal K}_i){\cal T}_i\). On the original class (1), and equally for the smaller class of §11,
\[
       \Omega(n,k)= {\cal L}\operatorname{osc}_{\cal G}
                    ({\cal P}_k\cdots{\cal P}_{h-1} E_h)
                                  +O_M(d^{-M}) .                  \tag{63}
\]
This follows by (61)–(62) and convergence of the \(u_k\) trial described above. The signs of the normalized costs do not change oscillation. Every tested \(E_i\) has \(|{\cal K}_i E_i|\le 2C e^{-d_i^{1/2}}\), by (58). The regular, path and gas bounds (31)–(32),(52) apply to these particular differences at their respective levels by matching the scalars there. One must keep the polynomial \(d_i^4\) on the full cube. The power for the stationary transport (37) also applies to \(E_h\) at those smooth arguments, now with no scalar subtraction. These facts do not show that the conditional expectations in (60) stay on the smooth arguments.

In particular in the single-link test of §12.2 with \(i=k\), up to the superpolynomial scalar error one can now compute its left side by applying \(-(\partial_\theta^4+\partial_\theta^2)\) to
\[
                       (I-C_k{\cal K}_k){\cal T}_k E_{k+1}.       \tag{64}
\]
For the error here one needs the corresponding derivative bound on \(C_k\). On a neighborhood of identity use the common-label estimate just given with four directional derivatives, paying at most \(C(1+B)^4\tau^{-4}\) times the per-anchor budget and the path derivative bounds. This is polynomial in \(b\). Alternatively the exact first line of (61) has no error at all. In (64) \(C_k\) denotes the secant of (59), not the constant used only to normalize the test function (43).

**ARGUED.** This removes two difficulties of the proposed common-representation calculation. The change of scalar is accounted for on the same witness and the operator acts on functions, without needing a map between arbitrary label lists. The price is a conditional expectation under the *actual interpolated posterior*. Its covariance with the input cost difference, even for a small fixed set of output links, has yet to be bounded by a gain that iterates. The four-form cancellation in §7, the strong bounds on the stationary product in §9 and the common-horizon Lipschitz estimate alone do not bound that covariance.


### 14.4 The first real insertion to estimate

**PROVED.** Here is the resulting single-insertion test, with the multiplicative constants. In (60) retain the last tags with their common conditional likelihood given \(V\) and the output, and work at output identity. Write \(X=\langle 1,Z_e\rangle,\ Y=\langle v,Z_e\rangle\) with the **common** coefficient. For \(f=E_{i+1}\) set
\[
 \begin{split}
 W_i(f)=\int_0^1\big\{&
 3\,{\rm cum}_\theta(f,X,X)-3\,{\rm cum}_\theta(f,Y,Y)\\
 &-6\,{\rm cum}_\theta(f,X,Y,Y)+{\rm cum}_\theta(f,Y,Y,Y,Y)
                                  \big\}\,d\theta .              \tag{65}
 \end{split}
\]
This is exactly \((\partial_v^4+\partial_v^2){\cal T}_i f\) at identity in the one-edge circle notation. To see it, tilt at fixed \(\theta\) by \(\exp(u f)\). Apply (53) and differentiate in \(u\) at zero, which adds one \(f\)-slot to each cumulant by the definition. Subtracting the identity value when defining \({\cal T}_i\) adds no angular derivatives. Similarly
\[
        {\cal K}_i{\cal T}_i f
        =-\frac12\sum_y {\rm lift}(y)_1^2
                    \int_0^1 {\rm cum}_\theta(f,Y_0,Y_y)\,d\theta, \tag{66}
\]
where the \(Y_y\)'s refer to direction-two edges and the same fixed color. The same-link second derivative of the noise log has zero weight in (57). All integrals are finite at every stage and no truncation of the interpolation is used.

In particular, for the two actual laws of §12.2,
\[
 {\cal D}^A-{\cal D}^B
          = - W_k(E_{k+1})+\delta_k (\partial_v^4+\partial_v^2)C_k(1)
                          +o_{\cal L}(1) .                       \tag{67}
\]
The \(o_{\cal L}(1)\) is just the use of \(B(u_k)\) before its ordered limit. At fixed \(n,k\) one may take the angular derivatives in that limit by last-noise differentiation, since the scalar and input laws converge in the reference curve. The correction in (67) costs at most \(b^{-1/10+o(1)}\) **before** division by \(b^2\). In fact use (56) at step \(k\) with \(B(u_{k+1})\), where the input scalar discrepancy is zero. This gives \(|\delta_k|\le C_\sigma d^{-g_*}+(v/32)b^{-1/10}H^{-2}\), with \(v\) here the pay parameter. For \(C_k\) the principal one-link derivatives are \(b^{o(1)}\), the loop cancels, and the regular secant derivative costs at worst \(C(1+B)^4 b^{-11/10-31/32}\tau^{-4}=b^{-11/160+o(1)}\). Thus the first unresolved term by size in this test is exactly
\[
                  b^{-2} W_k(E_{k+1}).
\]
Its current upper price is \(b^{-11/10}H^{-4+o(1)}+C_\sigma d^{-g_*}\) by (55) and (67). For a genuine power comparison one must subsequently keep the signed subtraction in (67), even though its cost is smaller by a power of \(b\). The analogous first moment for one tangent direction on any background of (45) is the integral of the conditional covariance of \(E_{k+1}\) with that tangent component of \(Z_e\), minus the secant slope times \(\delta_k\), by (61). This is the same insertion problem on all the needed backgrounds.


## 15. First-pass decision and continuation

**PROVED — a scale for the next calculation.** Use the \(E_i\) of (59), at finite fine indices, and write
\[
      M_i=(Qd_i)^{-4}\operatorname{osc}_{{\cal G}_i^-} E_i ,
\]
where the smaller class of §11 uses the parameters of that level. Start at \(k\), take \(j\) the first index above \(i\) with \(d_j/d_i\ge b_i^A\) for a proposed fixed \(A>0\), and repeat while \(j\le h\). If on this trajectory the calibrated product in (61) gives
\[
        M_i \le (d_j/d_i)^{-\delta} M_j + e^{-b_i^2},
                    \qquad \delta>0,                              \tag{68}
\]
then a per-site power \(a=\delta(1/2-\sigma)\) follows up to \(o(1)\) in the exponent. Indeed the last endpoint has denominator \(d^{1/2+o(1)}\) by the stopping rule and (509). The per-site error there is bounded by (52) with matching at that endpoint. Multiply the gains to telescope the mesh ratios, and bound all additive errors by \(O(\log d)e^{-b_k^2}\). The same calculation works with a fixed multiplicative constant per such interval since the number is \(O_\sigma(\log d/\log b)\). Thus \(r=a-4\sigma\) is the resulting whole-cube power, sufficient in (15) if positive, with exactly the range of (49). No claim of (68) is being made. In particular any price of converting a local test to a sum must be covered on each interval where the conversion is made. Bounds polynomial in \(b\) cannot be multiplied over individual calendar steps without a new calculation.

**ARGUED — first assignment for the reserved continuation.** Determine what happens to the homogeneous fourth-order fluctuation (43) in the *actual* difference in (65)–(67), then to its analogues in the tangent tests on the backgrounds of (45). The real noise samples that size of fluctuation by (44). The principal, loop-Hessian and kinetic estimates do not identify its coefficient in the regular remainder. The test of (68) is to separate the action of the linear stationary lift, for which (33)–(37) give a gain over long intervals, from the variation under the actual tilted conditional in (60), with the projected subtraction of (61). For example one can first expand the conditional insertion at identity against the massive Gaussian in §8.3 and estimate the error **relative to the incoming difference**, including the high-curvature part. An absolute power of \(b^{-1}\) left over at every step would be insufficient. This test must account for the new cumulants in the tilted measure and cannot use a Gaussian computation as the asserted rate. If a worst-background test fails, its failure alone would not refute X on the noisy lists. The available comparison on the lists would still have to address the earlier observations in (19), including shared signals as in §1.

**ARGUED — standing of the result.** No positive power \(p\) for the observed laws has been proved. No literal counterexample at the requested Wilson scope has been found. The present rate on the actual actions, (52), is slower than every inverse mesh power and pays nothing in (O). The dyadic spacing and bare slope are paid for the proposed reference, the direction and volume losses are in (15), and the remaining conditional rate is open. No conclusion on R, H, the phase or the mass gap follows. The calculation uses the staged estimates as conditional inputs without verification or replay of the base. Only the finite guide of §3 was run in Lean, with the process-exclusion limitation recorded there. The analytic proofs are for review. The files accompanying this pass are under ym4d-X-2587/. No changes to the record, external publication, network fetch, new account or expenditure were made.

**Historical handoff after the first pass.** X was open. Conditional on the cited construction inputs, the principal derivatives through four, loop Hessian and long stationary transport had power estimates. The actual projected conditional insertion in (65)–(67) still had only a logarithmic bound. The following continuation replaces that estimate.

## 16. Continuation on the insertion in (65)

**CITED and CHECKED by this author.** This is the reserved continuation, FINISHED-SESSIONS = 1. The six staged sources match ym4d-X-2587/sources.sha256. I use the same scope as §§1–5, in particular PLAN:73–99,232–242,509–561 and C0:49–57,86–92,106–112,378–395. The first-pass stop line above records the handoff only. I retain the one reference curve, the shift of §5, and the comparison points (59). The authorized extra R inputs are not needed.

**PROVED on the stated construction inputs, as detailed below.** The charge in (55) for the quartic regular direction can in fact be driven below **every fixed inverse power of \(b\)** in the actual difference. The same holds for the integrated insertion in (65), including the terms of both signs, and for (45) on its completely clean part. My error scale below is
\[
              \varepsilon=\exp(-H^{1/1000}),\qquad
              H=\exp((\log\log b)^2),\quad b=b_k.                 \tag{69}
\]
I allow fixed powers of \(H\) in front. This still loses to every fixed power of \(d^{-1}\). In particular a nonzero fluctuation in (44) is **not** a price one can simply charge to the difference at its full allowed coefficient. I derive the estimate on the actual pushed costs, first controlling the integral in value. This avoids claiming a tail bound in an individual posterior at identity by conditioning a mean probability estimate on a zero-probability event.

### 16.1 Scale, norms and accuracy

**PROVED — bookkeeping.** Use \(k\le i\le h\) of §9.3 with \(\sigma\) fixed as there. Use the **same** \(b,H\) in all charts of this calculation. Thus \(b_i\asymp_\sigma b,\ H_i/H\to1\) uniformly. Use scaled logs \(x\) so that the actual link is \(\exp(x_e/\sqrt b)\), and write
\[
       f_i(x)= E_i(\exp(x/\sqrt b)),\quad
       V_i=(Qd_i)^4,\quad U=H^{2/3},\quad T=H^{5/6},\quad
       m_i=\sup_{\|x\|_\infty\le U}|f_i(x)|/V_i .                  \tag{70}
\]
A link norm here is the Euclidean color norm. These are product balls. In particular this \(m_i\) is **not** \(M_i\) of (68). Work first on the finite ordered tails. Constants throughout the continuation can depend on \(\sigma\) and fixed construction data, never on the fine horizon in those tails. I write \(H^C\) for a fixed power which can increase a fixed number of times. In particular \(H^C=b^{o(1)}\), while \(e^{-H^\gamma}\) for any fixed \(\gamma>0\) beats every inverse power of \(b\). I keep track of the factors multiplied a growing number of times separately.

The costs near (70) have especially useful locality. On the box of radius \(4T\), all tests pass, there are no flags and the gas is one. Truncate at path length and cover number \(H^{2/1000}\), rounding up. Including the fixed moments for up to six derivatives, the tail in value per site, and in absolute row sum for derivatives with one leg fixed, is at most
\[
                     e^{-H^{3/2000}}.                             \tag{71}
\]
The retained terms have radius at most \(H^{3/1000}\), also allowing the patches and a bounded number of margins. In (71) use (493)–(495), (509) of BUILD:8087–8108,8418–8425, RG/PathActions.lean:71–96,140–172,174–229, RG/Masks.lean:113–167 and RG/Activities.lean:62–75,98–111. Each fixed derivative of a path sum costs polynomial length moments. For regular supports the count of reading sites and possible anchors costs a fixed polynomial in \((2B_i+1)\nu\) by BUILD:8116–8121. In scaled coordinates fixed derivatives use bounded linear combinations of the left derivatives with factors from the chart and \(1/\sqrt b\) per differentiation, and \(1/(\sqrt b\,\tau_i)\) is bounded. The order is at least six. The inverse widths and \(B_i\) are \(H^{o(1)}\). The same truncation works in **value** for the action apart from the gas at arbitrary fields, keeping masks and whole kept tests, since the latter have radius \(O(1+r_c\log(2/\tau_i))\) and paths have bounded factors. For rows truncate inside the square. In particular the whole-cube factor is already divided out in a per-site use of (71). No volume times (71) is being treated as small.

Here are useful norm conversions. They hold also with the unmatched output cost difference \(F_i^A-F_i^{B(u_{i+1})}\) in the same chart. Let \(g\) denote one of these differences and let \(m\) be its supremum per site on the box of radius \(U\).
For \(1\le l\le5\), at every point in this box,
\[
 \sup_{e_1}\sum_{e_2,\ldots,e_l}
              \|\partial_{e_1}\cdots\partial_{e_l}g(x)\|
                    \le H^C(m+\varepsilon).                       \tag{72}
\]
The same argument at zero controls the absolute coefficient norm with any fixed displacement moment. Each jet has the tail (71) up to an inessential fixed factor. In particular the kinetic reading in scaled coordinates costs at most \(H^C(m+\varepsilon)\).

*Proof.* Vary a bounded number of links in a ball of radius \(O(H^{3/1000})\). The change in \(g\) is at most \(H^C(m+\varepsilon)\). Indeed copy the entire local before-and-after pair, including a double buffer for the truncation, by translations into disjoint boxes on the torus, filling remaining links by identity. There are at least \(cV_i/H^C\) copies separated by more than twice the range. The truncated difference is exactly the number of copies times the single truncated difference. Translation invariance follows by translating the entire labels, or symmetrizing the truncation. Use (71) for the two totals and the row or local tail estimate for the single change. For the latter one may integrate the first derivative along segments. This proves the assertion about values.

To obtain (72) with no fractional power of \(m\), consider either **individual** log density on a fixed number of these links. Its scaled Hessian on the slightly larger real box of radius \(2U\) is bounded by \(H^{o(1)}\) per entry. This follows from the same budgets, using two derivatives and the factor \(b^{-1}\) for the scalar-weighted terms. There is also a quantitative complex neighborhood for derivatives, from the last genuine noise. In detail, at real \(x\), varying those links by a real vector \(z\) of length at most one changes the log of the likelihood at fixed predictors by
\[
                         S\cdot z+O(|z|^2).
\]
The same Taylor bound holds for complex \(z\) of that size in the analytic quaternion chart, since each predictor parameter has length \(O(b)\) and two scaled derivatives supply \(b^{-1}\). Here \(S\) is the random real score under the posterior at \(x\), including tags. Integrating for real \(z\) and using the Hessian bound for the true log density gives
\(\mathbb E e^{(S-\mathbb ES)\cdot z}\le e^{H^{o(1)}|z|^2}\).
The expectation is conditional on **all** outputs at \(x\). In particular all coordinate exponential moments of the centered score at a sufficiently small radius \(H^{-o(1)}\) are bounded by a fixed constant, using both signs and, for the norm, Hölder in this fixed dimension. Decreasing that radius by a fixed factor, the complex integral after removing the linear factor \(\exp(\mathbb ES\cdot z)\) differs from one by at most \(1/2\). Use \(|e^w-1|\le |w|e^{|w|}\) and the Taylor remainder bound. Its log is then bounded. Restoring the linear factor costs at most \(O(\sqrt b)\) for the local log change. Thus on a polydisk of radius at least \(H^{-1/1000}\) the analytic changes in \(g\) are bounded by \(C b\) eventually. This argument uses no analyticity assumption on the individual labels.

For precision about the edge of a product ball, take lines from the tested point along unit directions pointing into a fixed interior cone on every varied link for which the boundary is close. Such directions contain a fixed open ball of directions of bounded length, after rotating the axes for each link (one can use disks about a short inward radial vector). The whole segment of length \(H^{-2/1000}\) lies inside the box. Taylor truncate the log change on that segment to degree \(\lceil H^{2/1000}\rceil\). Cauchy's integral formula and the disk bound put the real tail below (71), and the derivatives at the initial point through order five are unchanged. Fixed derivatives of this polynomial at the endpoint cost only a fixed power of its degree and of the inverse segment length times its real supremum. For example expand on a rescaled \([-1,1]\) in \(\cos(j\arccos x)\). Coefficients are bounded by twice the supremum by cosine orthogonality. The endpoint derivatives through order \(l\) are \(O_l((1+j)^{2l})\), by differentiating \((1-x^2)y''-xy'+j^2 y=0\) at the endpoint. The diagonal derivatives bound all components by fixed-dimensional polynomial norm equivalence on the open ball of directions, uniformly by the rotations. Sum over the retained tuples and use the direct derivative tails for the others. This proves (72). In particular fifth derivatives along any bounded global direction are bounded by \(V_i H^C(m+\varepsilon)\).

We shall also use a polynomial version. Suppose on the box \(g\) differs from a polynomial of degree at most \(r\le4\) by at most \(V_i \Delta\), and the derivative bound of order \(r+1\) in global directions of size \(U\) is \(V_i D\). For \(0<h_0<1/(r+1)\), Taylor on \(tx\) at \(t=0\), at the \(r+1\) points \(0,h_0,\ldots,r h_0\), gives
\[
 \sup_{\|x\|\le U} |g(x)-{\rm Tay}_{\le r}g(x)|/V_i
                \le C_r(\Delta h_0^{-r}+D h_0).                  \tag{73}
\]
Indeed interpolate the two polynomials at these points and evaluate at 1. The absolute coefficients of evaluation cost \(O_r(h_0^{-r})\). Also each homogeneous part of a polynomial bounded by \(V_i\Delta\) on the box has this bound times \(C_r\) there, by interpolation at fixed points. If that homogeneous part is a translation-invariant jet or a difference of such forms with negligible tails beyond \(H^C\), its anchored norm is \(\le H^C(\Delta+\varepsilon)\). Use the disjoint-copy argument above on the sparse arrays needed for polarization of each coefficient, then sum the retained tuples. For an application to a non-polynomial error only (73) will be used.


### 16.2 The real pinned integral in pressure per site

**PROVED.** I give the large-field estimate explicitly. In this section a pressure is just the log of a positive integral divided by the number of sites. Fix a step \(i+1\to i\), write \(\ell=d_{i+1}/d_i\) and use the tree of §8.3. Use the common scalar \(\beta=\beta^A_{i+1}\) as in (60). Use ordinary tree-gauged fine logs \(y/\sqrt b\) (zero on trunks), without multiplying by a copy. The root-fixed Haar disintegration is BUILD:8257, the smooth predictor argument is BUILD:8267–8277 and RG/Patch.lean:125–179. The predictor tags may be sampled after this disintegration since the **integrated** law is invariant. In the rest of this proof all formulas for a fixed tag outside the clean region are bounds uniform over tags of nonzero mass.

Use the principal quadratic of \(A\) and the common penalty, scaled by \(\beta/b\). Write the joint quadratic for given \(x\) as
\[
            \tfrac12 |D y-a(x)|^2,\qquad
   K=D^*D,\quad Mx=K^{-1}D^*a(x),\quad G=K^{-1/2}.                 \tag{74}
\]
The rows are the linear curls with the direct weight, the linear row combinations including the signed orientations, and the predictor differentials with the observed \(x\) as target. Keep their square-root weights. There are a bounded number per site, with the slot sums taken **inside** the rows. This is (526) of BUILD:8766–8772 with the scale change. In particular \(M\) is the full tree minimizer of §8.3. Absolute row and column sums of \(D,K,M,G,K^{-1}\) are \(H^{o(1)}\), using the actual dimensions per cell. For \(G\) one proof uses the scalar integral identity
\[
           K^{-1/2}=\frac2\pi\int_0^\infty (K+t^2 I)^{-1}\,dt
\]
by diagonalization. For the symbol in §8.3, the lower eigenvalue is at least \(\ell^{-C}\) up to a fixed factor. Through six frequency derivatives the inverse in this formula has bounds \(C\ell^C/(1+t^2)\) by the inverse identity. Integrate and sum the Fourier coefficients as in §8.3. The other assertions follow there too. In particular \(\|Mx\|_\infty\le H^{2/3+o(1)}\) and \(\|DMx-a(x)\|_\infty\le H^{2/3+o(1)}\).

Interpolate **negative log inputs** at \(i+1\) as in (60), and include the negative log of the noise about its tag prediction, omitting constants independent of \(x,y\). In the clean chart include the negative log Haar Jacobian, with the constant density at zero factored out, also removing the scale change per free link. Subtract (74)'s quadratic. Call the resulting correction \(W_\theta(y,x)\). Extend it to all \(y\) by projecting each color onto the closed ball of radius \(2T\) *in the correction only*. Denote this projection by \(\chi\). On its domain these corrections obey
\[
 \begin{split}
    |W_\theta|/V_{i+1}&\le b^{-1/2}H^C,\\
    {\rm Lip}_{y_e} W_\theta &\le b^{-1/2}H^C,\\
    \partial_\theta W_\theta(y,x)&=f_{i+1}(\chi y).
 \end{split}                                                       \tag{75}
\]
Indeed all plaquettes there have chord \(O(T/\sqrt b)<\tau_{i+1}\), and the patches satisfy the proof of Lemma 180, with the polynomial patch factors times \(T/\sqrt b\) still tending to zero. The principal and noise Taylor errors through quadratic order, including their first derivatives, cost \(O(b^{-1/2}H^C)\) per anchor or fixed differentiated link by the path moments and that lemma. The loop, Jacobian and regular terms satisfy the same bounds by the budgets. For the other endpoint subtract the *same* quadratic, since the input scalar is matched and (16),(27) put the extra Hessian error below every power of \(b^{-1}\) in absolute rows. Projection is nonexpansive. The anchored **values** of the quadratic difference can be collected by relative displacements here. Individual uncollected row squares need not have small differences.

Let \(Z_\theta(x)\) be the true integral over the fine input and tags with the indicated costs, using \(F^a_{i+1}\) centered at identity, with the same omitted constants and division by the zero-chart Haar and scale factors. Let
\[
    Z_\theta^0(x)=\int_{\mathbb R^{\#\mathrm{coordinates}}}
                 e^{-|Dy-a(x)|^2/2-W_\theta(y,x)}\,dy .
\]
For every \(\|x\|_\infty\le U\) and \(0\le\theta\le1\),
\[
         V_{i+1}^{-1}|\log Z_\theta(x)-\log Z_\theta^0(x)|
                               \le \exp(-H^{\, 1/800}).             \tag{76}
\]
In particular (76) is not a replacement of a whole high-dimensional posterior by a Gaussian in total variation.

*Lower bound.* In the second integral use \(y=Mx+Gw\), so the law for \(w\) is standard normal tilted by \(e^{-W_\theta}\). Holding all other coordinates fixed, the log tilt as a function of one real \(w\) coordinate has Lipschitz constant \(\le b^{-1/2}H^C\) by (75) and the column bound. Thus its conditional tail beyond \(H^{4/5}\) is at most \(\exp(-H^{3/2})\), by comparison to \(e^{-z^2/2\pm b^{-1/2}H^C |z|}\) after division by the value at zero. This is true given any earlier coordinates by integration. The probability all are inside is at least the product of the one-coordinate lower bounds. There \(\|y\|_\infty\le T\) by the row bound and the mean bound. On this product the two integrands in \(y\) agree, including the integrated tag law, with no gas contribution. Taking logs gives the required lower bound.

*Upper bound, detecting defects.* Work in principal logs on the whole free-link group, ignoring its null cut locus. Let \(S\) be the set of free links with \(|y_e|>T\). The log-chart density divided by its value at zero is bounded above by a fixed constant globally for SU(2), by the sine formula. Each member requires a fine plaquette chord or a predictor-to-output residual chord exceeding \(H^{4/5}/\sqrt b\) in a neighborhood of \(H^{o(1)}\) sites. In fact if all nearby fine faces pass this test, the tree-gauged links in that patch are within \(H^{4/5+o(1)}/\sqrt b\) of identity in a frame constant on each block, by the axial filling and tree argument of BUILD:8281. Predictions are as small there by the minimizing argument. The residual bound and the actual small observed links imply the two original neighboring block frames differ by at most that same order. Transforming back proves the assertion also on crossings. For an internal link no comparison of neighboring frames is needed. Each witness can serve only \(H^{o(1)}\) members. Therefore the positive direct and noise costs in neighborhoods of \(S\) contribute at least
\[
                             H^{8/5-o(1)} |S|.
\]
For the direct cost use the smaller of the positive clip bounds on both branches, including the downward jump, as in (500) of BUILD:8218–8223. Here \(H^{4/5}/\sqrt b\ll\tau_{i+1}\). The coefficients and multiplicities lost are only \(H^{o(1)}\). The two trials have the same clip, scalar and kernel. The nonnegative row squares may be dropped in these neighborhoods.

*Upper bound, the missing quadratic rows.* Truncate as for (71). Delete the direct, row-square and noise rows within distance a sufficiently large fixed multiple of \(H^{3/1000}\) of \(S\), keeping the just proved penalty for the required witnesses. Call the deleted row indices \(I\), with
\[
                 |I|\le C H^{12/1000}|S|.
\]
All nondeleted rows and their tests and patches now see only good links. For the comparison put arbitrary dummy logs of norm at most one on \(S\), leaving the other logs unchanged. Use the **full** quadratic (74) on this filled array, adding back \(+\tfrac12 |(Dy-a)_I|^2\) in the exponent to cancel its deleted rows. The error of restoring the long tails on the filled array and truncating the physical rows is bounded by \(C V_{i+1}\) times (71). Outside the neighborhoods everything agrees with the clean integral there. Inside, the masked cubic and quartic atoms, loop and regular terms cost \(O(1)\) per base by BUILD:8223, and the gas costs at most \(V_{i+1}e^{-H_{i+1}^{1/5}}\) in log upper bound by (495), also for the geometric tilt. For (495) use the product of \(1+k_l\), absolute values only, and positivity of the complete gas. The deleted corrections between the clean nonlinear squares and the quadratic cost at the dummy field are \(b^{-1/2}H^C\) per base **for each model with its own quadratic**. To justify the common quadratic here, keep the second model's deleted squares with its own linear rows for the moment. Its summed quadratic on the entire filled field differs by \(O(V_{i+1} d^{-g_*}H^C)\) by §8. For the deleted subset one cannot infer this estimate from a bound on the sum.

The following detail avoids that last inference. Prove the upper bound separately at each endpoint with its **own** full quadratic and deleted rows, or, for any \(\theta\), take the stacked rows of both models with respective weights \(\sqrt{1-\theta},\sqrt\theta\), keeping just one copy of the common noise. Use their precise entire quadratic on the dummy field, and their corresponding projected nonlinear correction. This changes the filled integrand by zero on the good domain. Globally the two extended clean integrals with different quadratic choices need comparison. Write the difference of the quadratics as \(q(y)\), independent of \(x\), with absolute row norm \(O(d^{-g_*})\). The log integrands differ by \(\pm(q(y)-q(\chi y))\). Along linear interpolation the Gaussian part still has the bounds of (74), by the inverse identity or an absolutely convergent Neumann series for the inverse in row norm, and the integral formula for the square root. For example the inverse with \(t^2 I\) at the first endpoint has row norm \(H^{o(1)}/(1+t^2)\), so the perturbation converges uniformly in \(t\). The tilt still has (75)'s Lipschitz bound. The conditional comparison in \(w\) gives bounded second moments per coordinate and hence \(O(H^C)\) second moments for \(y_e\). Integrating the derivative of log partition costs \(O(V_{i+1}d^{-g_*}H^C)\). In what follows \(D,a\) and the tilted Gaussian may thus be those for the stacked rows. This point matters even if the two full kinetic matrices agree exactly.

The removed bad variables themselves cost at most \(\exp(C|S|\log b)\) for their volumes in the scaled chart and the bounded Haar density ratio. Integrate the dummy variables over unit balls, paying a fixed inverse volume per link. The nondeleted terms are independent of them up to the truncation tails. The mass for this \(S\), divided by the clean partition with the appropriate quadratic, is consequently bounded above by
\[
 e^{ C V_{i+1}(e^{-H^{3/2000}}+e^{-H_{i+1}^{1/5}})
     + C|S|(\log b+H^{12/1000})-H^{8/5-o(1)} |S|}
 \ \mathbb E_0\left[{\bf1}_{\|y\|_\infty\le T}
                      \exp\{\tfrac12 |(Dy-a)_I|^2\}\right].       \tag{77}
\]
The expectation uses the tilted clean integral. Tag probabilities sum to one on the discarded neighborhoods because the bounds hold for every supported assignment and the other predictions there or outside are respectively dropped or tag independent. No denominator bound on an individual forced term is needed.

On the event in (77) each removed real entry \(z\) is bounded by \(H^{5/6+o(1)}\). Write \(e^{z^2/2}\) as the Gaussian linear exponential integral in \(v\), restricting \(|v|\le H^{5/6+o(1)}+2\) with the first term chosen to dominate that bound, at a constant multiplicative loss by completion of the square. Do this for each entry. In the tilted standard normal translate \(w\) by \(G^* D_I^* v\). The Gaussian exponent gained is \(\tfrac12|G^*D_I^*v|^2\le\tfrac12|v|^2\) because \(D G\) is an isometry. This cancels **at most** the auxiliary Gaussian cost. The translation of the tilt costs \(\le b^{-1/2}H^C\sum |v_\nu|\) by the column sums. The mean term costs \(H^{2/3+o(1)}\sum |v_\nu|\). Hence the expectation costs at most
\[
                     \exp\{|I| H^{3/2+o(1)}\}.
\]
The cutoff on \(v\) is important in a direction with equality of the quadratic terms. Since \(3/2+12/1000<8/5\), summing the sector weights by the binomial formula costs at most \(\exp(C V_{i+1} e^{-H^{3/2}})\) beyond the volume errors in (77) and the change of quadratic just priced. The empty sector needs no deletions. This proves (76).


### 16.3 Choosing a bounded representative of the linear prediction

**PROVED.** In (74), there is a real linear map \(L_i\) to ordinary fine links such that
\[
  Mx-L_i x={\rm d}_0\phi(x),\qquad
  \|\phi(x)\|_\infty\le H^{o(1)}\|x\|_\infty,\qquad
  \|L_i\|_{\infty\to\infty}\le\ell^{-1+o(1)}.                       \tag{78}
\]
Here \({\rm d}_0\) is a vertex gradient. The last \(o(1)\) tends to zero with the stage, also for a very slow stage. For \(i<j\) write \(L_{ji}=L_{j-1}\cdots L_i,\ R=d_j/d_i\). Then
\[
 \|L_{ji}\|_{\infty\to\infty}\le R^{-1+o(1)},\qquad
 \|{\rm d}L_{ji}\|_{\infty\to\infty}\le H^C R^{-2}.              \tag{79}
\]
Here \({\rm d}\) is the link curl. This choice serves two purposes. A crude bound for \(M\) itself does not map the box (70) back inside itself. The transverse projection alone can also cost a logarithm of the side in the first norm.

*Proof.* Use the single-horizon \(A\) quadratic, unscaled. Start with the transverse solution \(C_{i+1}B_i^*P_i\) of (25) at \(q\ne0\), with the notation of §§6,8.4. Use midpoint phases near zero, with real gradient vector \(p(q)=2\sin(q/2)\) componentwise (the gradient multiplier is \(i p(q)\)). At the principal alias \(\xi=q/\ell\) add
\[
                \chi_0(q)\ \frac{p(q/\ell)\,p(q)^t}{|p(q)|^2}
\]
in **site amplitude**, where \(\chi_0\) is a smooth even cutoff, one near zero and supported strictly inside the zone. This adds only a fine gradient. At \(q=0\) use the constant \(x/\ell\), other aliases zero. The tree minimizer for constant data differs from this constant by a periodic gradient. Indeed a constant divided by \(\ell\) gives the desired prediction, by the straight differential and cancellation of translates of the frame correction. Put it on the tree by a root-fixed gradient. It has zero energy and is the unique minimum there. Thus \(M-L_i\) has only gradient outputs at all frequencies, with the Fourier prescription real by conjugation.

Here are bounds giving the stated uniformity. Through any fixed number of moments the fine and coarse principal Hessian coefficients cost \(\ell^{o(1)}\) by RG/History.lean:88–109 (logCost at the two steps and monotonicity of factors) and the path estimates. The nonzero inverse symbols have bounds
\[
 \|\partial^a C_v(\xi)\|\le \ell^{o(1)}|\xi|^{-2-a},\quad v=i,i+1
\]
for fixed \(a\), by (18), \(J(i+2)\le J(i+1)+1\), and the proof of (34). These matrices act as zero on the longitudinal direction. In midpoint coordinates the leading kinetic symbol is \( |q|^2 I-qq^t\), with remainder \(O(\ell^{o(1)}|q|^4)\), by metric_zero, the two curls and invariance under simultaneous axis reversal, which makes the symbol even. The inverse therefore has leading term \((I-\hat q\hat q^t)/|q|^2\), with remainder \(O(\ell^{o(1)})\). These remainder estimates have derivative costs \(|q|^{-a}\) through order six, by Taylor's formula for the first and the inverse identity with the longitudinal term added for the second. Midpoint phases change by smooth multipliers upon returning to tail coordinates.

On site amplitudes the straight adjoint contributes \(\ell^{-3}\) times normalized averages. At the principal alias the averages are \(I+O(\ell^{o(1)}|q|^2)\) by centered symmetry, with the same derivative convention. Thus the solution there with the added gradient is
\[
               \ell^{-1} I+O(\ell^{-1+o(1)}|q|^2)
\]
near zero. At the other aliases the total is \(O(\ell^{-1+o(1)}|q|^2)\) with the same derivative costs. Indeed use the four roll factors of (26),(34), \(1/|\xi|^2\le C\ell^2\) there and \(P_i(q)=O(\ell^{o(1)}|q|^2)\). The four summable factors persist under differentiation as in (34), with constants \(\ell^{o(1)}\) since the extra displacement divided by \(\ell\) is \(O(J+1)\). Away from zero use the same estimates without a small-\(q\) gain. At a fixed residue the alias phases have uniformly bounded derivatives. In periodic tail coordinates subtract the constant and linear Taylor terms near zero times a smooth cutoff. What remains has bounds \(\ell^{-1+o(1)}|q|^{2-a}\). The annulus proof of (34) now sums a convergent geometric series, with **no** side logarithm. The smooth subtractions have the same absolute-sum bound by integration by parts. This proves the last bound in (78).

To bound a potential, sum \(M-L_i\) along the coordinate path between a cell root and its next root in each direction. The resulting multiplier \(v(q)\) has size and six derivative bounds \(H^{o(1)}\) away from zero. Near zero it has a linear Taylor term with remainder \(O(H^{o(1)}|q|^{2-a})\) after \(a\) derivatives, by the preceding computation and the smooth tree map (§8.3). The constant term is zero by the constant-data argument. In tail coordinates each column is parallel to \(g(q)=(e^{iq_\mu}-1)_\mu\) for \(q\ne0\) by the gradient property. Its linear term is therefore a scalar multiple of \(i q\), since a linear map taking every real vector into its complex span is scalar. Dividing by \(g\), using \(g^*/|g|^2\), gives a constant plus \(O(H^{o(1)}|q|^{1-a})\) with derivatives. Prescribe that constant at zero. The same annular summation gives a root potential of norm \(H^{o(1)}\). Extend by path sums inside the cell. The exact gradient property on the finite torus guarantees agreement on the other edges as well. This proves (78).

The first part of (79) follows by multiplication. In the curl all added gradients drop out, even after further maps, by the null-space property of §8.4. For the product use (34) for one fine difference with the **retained** factor \(|q|\) in the bound following (34), so the dyadic sum converges. The constants there can be taken \(H^C\) here. In fact the derivative bounds of the end symbols use only the stage factors, the inverse estimate (18) and fixed moments. The aggregate displacement divided by \(R\) is \(O(\max J)\) by geometric growth. Four complete rolls telescope independently of the number of steps. Constants in the input have zero output curl. This proves (79).


### 16.4 A relative error for the conditional expectation

**PROVED.** Use independent centered normals truncated to \([-H^{1/3},H^{1/3}]\) and renormalized on each real coordinate of \(w\). Put \(\zeta_i=G w\) on the free links and zero on the tree. With this law define the linear operator
\[
 (\mathcal B_i g)(x)=\mathbb E[g(L_i x+\zeta_i)-g(\zeta_i)],\qquad
                 q_i(x)=\tfrac12\langle x,P_i^A x\rangle .
\]
This use of \(\mathcal B_i\) in the continuation is distinct from the product of straight maps in §8.4. Every argument lies strictly inside (70) eventually by (78), since \(\ell\to\infty\). For a function at \(i\) write \(\|g\|_i=\sup_{\|x\|_\infty\le U}|g(x)|/V_i\). With \(\lambda_i=\delta_i/b\) the real recurrence satisfies
\[
 \begin{split}
 |\lambda_i|&\le H^C (m_{i+1}+\varepsilon),\\
 f_i &=\mathcal B_i f_{i+1}-\lambda_i q_i + r_i,\qquad
 \|r_i\|_i \le b^{-1/2} H^C (m_{i+1}+\varepsilon)+\varepsilon .
 \end{split}                                                       \tag{80}
\]
The last summand is an **absolute** error. In contrast the first error vanishes to the indicated relative precision with the input. In particular a quadratic subtraction is retained even when the input has no marginal quadratic coefficient.

*Proof.* For the unmatched output difference \(g_i=F_i^A-F_i^{B(u_{i+1})}\) in scaled logs, take the difference of the two endpoint log integrals, centered at \(x=0\). Use (76) at both endpoints with the common quadratic. In the extended integral differentiate with respect to \(\theta\). By (75) the result for the cost is the expectation of \(f_{i+1}(\chi y)\) under the tilted normal, with \(y=Mx+Gw\). The volume error after centering and division by \(V_i\) is \(O(\ell^4 e^{-H^{1/800}})\). This comparison is for the **integrated** insertion of (60). It needs no differentiation of a small absolute error in a conditional probability.

Couple the tilted \(w\) to the truncated independent normals \(w^0\). In any order, condition on earlier coordinates. The marginal tilt of the next coordinate relative to a standard normal still has log Lipschitz constant \(a\le b^{-1/2}H^C\), by integrating over the remaining coordinates. It lies between the normals shifted by \(-a\) and \(a\) in stochastic order. Indeed its density ratio to the first is increasing and to the second decreasing, by the Lipschitz inequalities. Integrating on a half-line proves the order (or use the sign of the covariance of two monotone functions). Use the same independent uniform for quantiles of this conditional, a fresh untruncated normal, and its truncated version. The displacement from the untruncated normal is at most \(a\). The expected absolute displacement for truncation is at most \(C e^{-H^{1/2}}\), by integrating the Gaussian tails, since the truncation quantile moves toward zero on each half. Thus at any link the mean change after \(G\) is at most \(b^{-1/2}H^C\). Moreover deviations larger than \(b^{-1/2}H^C\) with an enlarged \(C\) have first absolute moment \(O(e^{-H^{\, 1/3}})\) because the non-truncation shift is bounded deterministically by the row sum times \(a\), and the remaining absolute displacement has this small expectation by the same row sum. These are per-link bounds, without a maximum of \(V_{i+1}\) normals.

For \(y^0=Mx+Gw^0\) one has \(\|y^0\|_\infty\le H^{2/3+o(1)}\). Rotate \(\exp(\chi y/\sqrt b)\) and \(\exp(y^0/\sqrt b)\) by the **same** vertex gauge with logs \(\pm\phi(x)/\sqrt b\) of (78), choosing the sign to remove the gradient. In scaled logs the second result differs from \(L_i x+G w^0\) by \(O(b^{-1/2}H^C)\) per link by Taylor's formula. All rotated logs have norm at most \(3T\), and the rotation in these charts has a bounded per-link Lipschitz constant. Both input costs are gauge invariant. The rotated first argument can be projected linkwise onto radius \(U\) at mean per-link cost \(O(e^{-H^{1/3}})\), decreasing the exponent slightly if needed. Indeed the comparator \(L_i x+Gw^0\) has norm \(o(U)\), and only the truncation displacement can exceed the spare radius. Use the absolute first derivative bound \(H^C\) on the larger box for this change. Use (72) on the segment within \(U\) to the comparator. Thus the total error divided by \(V_{i+1}\) is bounded by \(b^{-1/2}H^C(m_{i+1}+\varepsilon)+O(e^{-H^{1/4}})\). This applies also at \(x=0\), uniformly in \(\theta\). Multiplication by \(\ell^4\) and the cost from (76) now give
\[
       \|g_i-\mathcal B_i f_{i+1}\|_i
             \le b^{-1/2}H^C(m_{i+1}+\varepsilon)+o(\varepsilon).
                                                                    \tag{81}
\]
In particular \(\|g_i\|_i\le H^C(m_{i+1}+\varepsilon)\). Apply (72) to this actual unmatched output and (58), accounting for the factor \(1/b\) on its Hessian. This proves the first line of (80).

Finally \(b C_i(\exp(x/\sqrt b))\) differs from \(q_i(x)\) in this norm by at most \(b^{-1/2}H^C\). For the principal term use the scaled Taylor remainder and (16),(27). For the regular secant use the common-curve estimate at the end of §14.2, with cost \(C b\, b_i^{-11/10-31/32}\). Both loops cancel and both gases are one. For zero secant the correction is zero anyway. Use (61) with its actual \(\delta_i\) and (81), proving (80). All these Gaussian variables are estimates of integrals. None are seeds of a new reading.


## 17. Iterating (80) on the same histories

### 17.1 Two estimates on the actual Taylor tensors

**PROVED.** Denote the homogeneous Taylor terms of \(f_i\) at zero by \(p_{r,i}\) for \(r=2,3,4\), with the factorial in the coefficient. The terms of degree zero and one vanish by centering and constant gauges. For \(r=3,4\), on \(x\) in (70) at \(i\), \(j>i,\ R=d_j/d_i\), one has
\[
 \frac{|p_{r,j}(L_{ji}x)|}{V_i}
   \le H^C(m_j+\varepsilon)
        \left(R^{5-2r+o(1)}+b^{-1/2}R^4\right)+R^4 O(e^{-H^{\, 1/800}}).
                                                                    \tag{82}
\]
For the quadratic term,
\[
             \|p_{2,j}\circ L_{ji}\|_i
                  \le H^C (m_j+\varepsilon)R^{-2}
                               + R^4 O(e^{-H^{\, 1/800}}).          \tag{83}
\]
A further fact needed for the projection is that the functional of (57) on the Hessian of \(p_{2,i+1}\circ L_i\) is \(O(e^{-H^{1/800}})\). The composition here is a deterministic polynomial, without averaging a higher degree against the Gaussian.

*Higher degrees.* Truncate the anchored tensors of (72) as in (71), symmetrically in their slots. Gauge invariance implies that substituting a linear gradient in any one slot gives an anchored tensor bounded by
\[
                b^{-1/2}H^C(m_j+\varepsilon)+O(e^{-H^{\,1/800}})
                                                                    \tag{84}
\]
in absolute coefficients. In fact differentiate invariance under a vertex transformation with log \(t\,a_v/\sqrt b\). The infinitesimal variation in scaled logs is the endpoint difference plus terms of degree \(l\ge1\) in the log of that link, linear in its endpoint potentials and with factor \(b^{-l/2}\), by the local chart. Differentiate a further \(r-1\) times at zero. Besides the gradient contraction, every term uses a lower derivative with at least one such factor, and only a bounded number of local index identifications. Use (72). Reading the resulting vertex identity on the torus gives the same bound on the short Laurent coefficients, as their displacements do not alias. Tails are covered by (71).

Use just the first \(r-1\) independent displacement variables relative to the last leg. In each of those one-form legs the contraction by \(z-1\) is (84). The one-slot identity of §7.1 gives \(1=\partial h+h\partial\) in that degree. Apply the \(r-1\) commuting projections \(\partial h\) in the independent variables. The error is at most (84) times \(H^C\) by telescoping. The projected form is a product of **\(r-1\) curls and one ordinary link**, with coefficient sum at most \(H^C(m_j+\varepsilon)\). This needs no last-slot cohomology assertion. Use (79), pay \(R^4\) for volume, and bound the unprojected error crudely. This proves (82). In particular at fourth order this gives \(R^{-3+o(1)}\) for the homogeneous term, after the change of volume.

*Quadratic degree.* Write \(D_j^{(2)}\) for the full symmetric Hessian of \(f_j\) at zero. It annihilates exact gradients by gauge invariance and vanishing first derivative, with no error. Its symbol on the actual grid obeys
\[
 \|D_j^{(2)}(\xi)\|\le H^C(m_j+\varepsilon)|\xi|^4
                                       +O(e^{-H^{\, 1/800}}).     \tag{85}
\]
Here are details about low momentum. Truncate symmetrically at range \(O(H^{3/1000})\), retaining also the hypercubic group, with tail (71) in moments through order four. In midpoint phases each matrix entry is even under total inversion. The color tensor is scalar by constant conjugations, since rotations in three colors commute only with scalar matrices. The contraction with \(p(\xi)\) from (78) vanishes up to the tail in Taylor coefficients at zero through order three. This follows first for the short coefficients in tail coordinates by the exact lattice identity and absence of alias, then by multiplying by the midpoint phases. Thus the constant matrix is negligible. The diagonal quadratic entry for direction \(\mu\) is \(a\,\xi_\mu^2+c\sum_{\nu\ne\mu}\xi_\nu^2\), and the \(\mu,\nu\) off-diagonal entry is \(e\,\xi_\mu\xi_\nu\) by individual reflections and permutations. Contraction gives \(a=0,\ e=-c\) up to the same small errors. The coefficient \(c\) is precisely (57) in scaled coordinates up to the tail, hence negligible by (58) and equality of the scalars at \(j\). Taylor's bound with (72)'s fourth moment gives (85). This proof does not assume exact annihilation of harmonic links by a general finite-volume cost.

For nonzero \(q\), compute the quadratic symbol on the projected product (25)–(26). Since \(D_j^{(2)}\) kills gradients, the added gradients of (78) do not enter. At zero use the constant divided by \(R\). In normalized counting modes the \(|\xi|^4\) term in (85) gives \(H^C(m_j+\varepsilon)R^{-2}\) as in (30), with \(|q|^4\) retained near zero. For the uniform error use
\[
        \frac{|q|^2}{R|\xi|^2}w(\xi)\le R w(\xi)
\]
and sum the squares. The symbol norm bounds the quadratic per initial site on a field of size \(U\) by Parseval. This proves (83), with room in the exponential tails.

For the further kinetic assertion, the finite symbol estimate near zero by itself would not control a continuous derivative of an arbitrary interpolation. Instead compute \(p_{2,i+1}\circ L_i\) with the full \(M\), which is exact by gradient annihilation. Its kernel is short up to exponentially small errors. Indeed the \(yy\) Hessian on the tree has exponential absolute row and column bounds \(H^{o(1)}\) at some rate \(H^{-o(1)}\) in cell distance by the path budgets. For its inverse conjugate by \(\exp(t\,{\rm dist}(\cdot,z))\) for a cell \(z\). The change of the matrix in absolute row and column sums is at most \(t H^{o(1)}\) for \(t\) below half that rate, by the first exponential moment. Take \(t=H^{-o(1)}\) small enough that the Neumann series with the unweighted inverse converges with ratio at most \(1/2\), using §8.3. The column at \(z\) then has the exponential weight, and the row bound follows by symmetry. Multiplying by the mixed Hessian gives the same property for \(M\). With (71), the composed quadratic consequently has tail \(O(e^{-H^{3/2000}})\) beyond a fixed power of \(H\), in every fixed moment needed here, enlarging the range if necessary.

On the \(i\)-grid, the preceding alias bound at \(R=\ell\) along axis one gives the transverse entry bounded by \(H^C |q|^4+O(e^{-H^{\, 1/750}})\), where the stronger tail exponent in this intermediate bound follows from (71),(58) and the one-step factors \(H^C\). Equivalently one may keep \(H^C e^{-H^{3/2000}}\). Take the centered second difference at grid momentum nearest to \(\exp(-H^{\, 1/750}/8)\) on that axis. The spacing is \(O(e^{-c_\sigma b})\). The error relative to the Taylor coefficient from the fourth moment is \(O(H^C |q|^2)\), and the constant tail costs \(O(H^C e^{-H^{3/2000}} |q|^{-2})\) using the latter tail estimate. Both are \(O(e^{-H^{1/800}})\). This proves the assertion for (57). All kinetic estimates here refer to a single fixed color and the direction of (57).

### 17.2 First remove the part above fourth order

**PROVED.** The following envelope avoids multiplying a power of \(H\) at every step. All occurrences of \(\varepsilon\) in the estimates through (85) can equally use
\[
             \varepsilon_0=e^{-H^{1/900}} .
\]
Indeed (71), the analytic truncation in (72), (76), the integrated errors in (81) and the tails used in (82)–(85) have strictly larger exponents. Use this smaller error internally, with the floor (69). Put
\[
       A_i=\max_{i\le v\le h} (d_v/d_i)^{-1/10}(m_v+\varepsilon).
\]
Then \(A_j\le R^{1/10}A_i,\ \varepsilon\le A_i\le H^C\). The upper bound follows directly on the box by the action budgets. For any interval with \(R\le b^c\ell_{\max}\), \(c\) fixed positive, the number of steps is \(o(\log b)\), since \(\min\ell\to\infty\). The product of the \(\mathcal B\)'s is centered at the initial zero, has norm at most \(2R^4\) between per-site spaces, and on \(f_j\) takes the form
\[
                \mathbb E\{ f_j(L_{ji}x+Z)-f_j(Z)\}.             \tag{86}
\]
Here \(Z\) is the propagated sum of the independent truncated noises at the steps, independent of \(x\). The center subtractions telescope, by conditioning from the last step back. All intermediate arguments including \(Z\) remain in the boxes by (78). This use of products is for the linear main terms of (80) only.

Take \(j\) first with \(R\ge b^{c_4}\), \(c_4=1/32\), so \(R=b^{c_4+o(1)}\) when it exists. Telescope (80). All the \(\lambda_v q_v\) terms remain polynomials of degree at most two. The summed errors in \(\|\cdot\|_i\) cost at most
\[
              b^{-1/2+o(1)} R^{4+1/10} A_i
\]
by (80),(86) and \(\varepsilon_0/\varepsilon\) smaller than every inverse power of \(b\). Taylor expand (86) in its shift through four about \(Z\). By (72),(79) the absolute remainder per initial site is at most
\[
              H^C R^{-1+o(1)}(m_j+\varepsilon_0).
\]
The factor here is \(R^4(R^{-1+o(1)})^5\), with \(U^5\) included in \(H^C\). Hence \(f_i\) is within \(b^{-c_4/2} A_i\) per site of some polynomial through degree four. Apply (73) with \(D=H^C A_i\) and \(h_0=b^{-c_4/10}\). It follows that
\[
      \|f_i-p_{2,i}-p_{3,i}-p_{4,i}\|_i\le b^{-s_4} A_i,
                    \qquad s_4=c_4/20 ,                         \tag{87}
\]
whenever the interval fits. No assumption about the high Taylor coefficients of a signed gas or any limiting formal series was used.

### 17.3 Removing the fourth, third and second orders

**PROVED.** Here is explicit slack for the subsequent shorter intervals. If
\[
     \|f_v-\textstyle\sum_{l=2}^r p_{l,v}\|_v\le b^{-s_r}A_v
\]
holds throughout a suffix segment being used, \(r=4\) or \(3\), put \(c_{r-1}=s_r/16,\ s_{r-1}=c_{r-1}/4\). Take \(j\) first with \(R\ge b^{c_{r-1}}\), requiring the preceding estimate at all levels from \(i\) to \(j\). On each single step (80), replace the functions by their degree-\(r\) polynomials. The difference in the two resulting polynomials, including the secant, is bounded by \(b^{-s_r+o(1)}A_v\) per site at \(v\), by the input error times \(2\ell^4\), the output error and (80). Pick its top homogeneous part by fixed-point interpolation in the scalar multiplying the argument as after (73). The highest degree in the Gaussian expectation comes just from deterministic substitution, whatever the covariance. The subtraction is quadratic. Therefore
\[
            \|p_{r,v}-p_{r,v+1}\circ L_v\|_v
                                  \le b^{-s_r+o(1)} A_v .
\]
Telescope by deterministic substitution, which stays in the boxes, paying \(R^{4+1/10}\) for the errors and envelope, and at most \(O(\log b)\) terms. The endpoint is bounded by (82). Its first power is at worst \(R^{-1+1/10+o(1)}\), its second at worst \(b^{-1/2+o(1)}R^{4+1/10}\), both times \(A_i\). Thus removing this order gives the displayed hypothesis at \(r-1\) with the stated \(s_{r-1}\), for every start allowing these nested intervals. This proves in particular (87) through degree two with exponent \(s_2\).

For this final degree put \(c_1=s_2/16,\ s_1=c_1/4\). The corresponding single-step bound now reads
\[
     \|p_{2,v}-p_{2,v+1}\circ L_v+\lambda_v q_v\|_v
                            \le b^{-s_2+o(1)} A_v .               \tag{88}
\]
Translation invariance of this quadratic is with respect to all coarse translations at \(v\). Its coefficient moments through two have the same bound with \(H^C\) loss and negligible tails, by the polynomial norm conversion following (73), using \(M\) for the middle quadratic and §17.1's exponential localization. Apply (57). The first term is negligible by (58), the second by §17.1, and the multiplier on \(\lambda_v\) is \(1+O(e^{-H^{1/800}})\) by the principal part of (58). Consequently
\[
                    |\lambda_v|\le b^{-s_2+o(1)} A_v .
\]
This estimate permits removing the last term of (88) with the same type of error. Transport to the first \(j\) with \(R\ge b^{c_1}\). Use (83) and the same sum for the errors to get
\[
                           m_i\le b^{-s_1}A_i .                   \tag{89}
\]
The total denominator ratio needed for all the nested intervals is bounded by \(b\) eventually, since it is at most \(b^{c_1+c_2+c_3+c_4+o(1)}\). Thus (89) holds whenever \(d_h/d_i\ge b\). This proof exploits cancellation of the measured scalar. Iterating an absolute charge for its unmatched value at every level would not give (89).

For each such \(i\) choose a maximizer \(v\) of \(A_i\). If \(d_h/d_v\ge b\), then \(A_v=m_v+\varepsilon\) by multiplicativity of the weight, and (89) gives \(A_v\le2\varepsilon\). Otherwise \(d_v>d_h/b\). We have proved
\[
     \boxed{\displaystyle
       m_i\le 2\varepsilon+
                   H^C (b\,d_i/d_h)^{1/10}.}                     \tag{90}
\]
This is a relative contraction down to a floor. The second term is a power of \(d^{-1}\) at \(k,k+1\) and throughout every strictly shorter fixed-power interval. In particular (72),(80) give on these levels
\[
   \sup_{\|x\|\le U}\sup_{e_1}
     \sum_{e_2,\ldots,e_l}\|\partial_{e_1}\cdots\partial_{e_l} f_i(x)\|
                  +|\delta_i|/b \le H^C\varepsilon,
                  \qquad 1\le l\le5 .                            \tag{91}
\]
The use of the much longer available interval in (90) has already been made. Increasing its length cannot by this estimate remove the first term.


## 18. What this buys in the requested comparison

### 18.1 The actual quartic and the clean score

**PROVED.** On the same data and ordered tails,
\[
 \begin{split}
  b^{-2}|W_k(E_{k+1})|+
      b^{-2}|\delta_k(\partial_v^4+\partial_v^2)C_k(1)|
                              &\le H^C\varepsilon,\\
  {\cal L}\,b^{-2}|{\cal D}^A-{\cal D}^B|
                              &\le H^C\varepsilon .               \tag{92}
 \end{split}
\]
Indeed (91) gives this for the combination on the left of (67) before passing to the limit, since the circle derivatives in scaled coordinates bring the factors \(b^2,b\). The scaled secant bound follows from \(|\delta_k|\le b H^C\varepsilon\) and the derivative estimate of §14.4. Apply (67), or differentiate the exact first line of (61) at the two finite endpoints. This is a bound on the actual sum of mixed cumulants, not on each absolute cumulant. More precisely, the **net** coefficient of the one-link quartic diagnostic at the allowed size of (43) is absent asymptotically since (92) divided by \(b^{-11/10}C_k^{-1}H^{-4}\) tends to zero by (42). No individual address has been identified with the observable coefficient. A cancellation within the true regular and other terms is allowed. In particular the lower bound (44) for a statistic of one law cannot serve as a lower bound at that scale on the difference in (67).

The clean part of (45) satisfies
\[
                             J_{\rm clean}\le \sqrt b H^C\varepsilon .
                                                                    \tag{93}
\]
In fact there is no period restriction for this bound on the \(Q\)-torus. Use the local derivative tails (71) on flag-free fields, now in scaled **left** directions. They have the same proof whenever the relevant supports are healthy. For a single link put a box of radius \(C H^{3/1000}\) about it in axial gauge. All links there have logs bounded after scaling by \(H^{1/2+6/1000+o(1)}<U\) by the area bound for the path fillings. Extend those logs by zero for testing the short derivatives at that link. Every retained term reading the link is identical in the two evaluations after the local gauge, and the differentiated tangent rotates isometrically. The scaled coordinate and scaled left directions have bounded conversion by the local chart. Thus (91) proves (93), restoring the unscaled derivative and taking the ordered limits as in (67). This also controls the signed tangent insertion of §14.4 with its scalar correction. For an exceptional background this argument applies sufficiently far from any exceptional face **for the non-gas local terms**. One must additionally control the gas if it has mandatory flags elsewhere.

### 18.2 Keeping exceptional faces and paying for volume

**PROVED.** The following variant of the stronger comparison is useful for quantifying the remaining loss. Keep \(\xi,\zeta,u\) of §11 and change only the *test distance* \(D_1\) to
\[
                   D_2=\lceil\exp(H^{1/1000})\rceil.
\]
Write \(\Omega_2\) for the corresponding smaller-set oscillation, threshold \(\xi\), cap \(16u\). There is no change to a member of either experiment. Since \(D_2=s^{o(1)}\) and \(\log D_2=o(H^{1/6})\), (4)–(7),(14),(15) work for this variant. In detail the connected walks now cost \(O(w H^{1/1000})\) in log, still absorbed by the mark tail. A marked test on the rectangle still fits the cell of §5.1 since \(D_2 u=s^{o(1)}\). The folds on \(Qs\) still see at most one turn per axis within a lifted component, and the heavy-witness bound of §4.3 only improves. Use the same erasure thresholds as in §11.1.

Erase all the \(\xi\)-marked holes on the cube. There are at most \(C V_k u/D_2^4\) marked sites by packing. The cost of erasure in either full normalized log is at most \(C b^4\) per such site by (496), even for a signed gas. The repaired field has every chord bounded by \(C_G\xi\). To control the **value** there from (91), use (F) for the truncated difference of the clean actions from (71), with a small fold of side \(q_0\) divisible by four, dividing \(Qs\), of order \(H^{5/1000+o(1)}\). For example take the first four times a product of the last block factors attaining \(4H^{5/1000}\). The overshoot is \(H^{o(1)}\) by (509). All folded fields are pullbacks from boxes of side \(\le q_0\), so they admit a periodic gauge with every scaled link log at most \(C q_0^2 H^{3/8}\) by first taking the axial frame on that box and then pulling it back. This is below \(U\). Repeat the folded field on \(Q\), and use (90) on the full cost there, with the two truncation errors per site paid by (71). The truncated sum can be symmetrized as in §3 and contains no gas on any of these arguments. The coefficient loss is just 81. Center at identity before taking oscillation. This gives
\[
 \boxed{\displaystyle
 \frac{\Omega_2}{V_k}
     \le C\!\left(\varepsilon+H^C(b\,s/d_h)^{1/10}
                                   + b^4u D_2^{-4}\right)
     \le C'\varepsilon .}                                         \tag{94}
\]
For \(\Omega_-\) on the **original** smaller set the same bound holds with \(D_1^{-4}\) instead. This calculation also works with no enlarged distance on a genuinely clean input by omitting the erasure. In (94) the enormous physical repetition of the local errors has not disappeared.

There is a true normalized entropy consequence on the auxiliary cube. The two \(Q\)-probabilities of the good set in (94) are \(1-O_M(d^{-M})\) for every \(M\) by the same walk bound with \(u+1\) sites. Even when its oscillation is large, the log ratio anywhere on that set is bounded by its oscillation plus the absolute log of the ratio of the two set probabilities. Off it use \(C b V_k\) by the last noises. Hence either direction of the stopped KL **on \(Q\)** divided by \(V_k\) is \(O(\varepsilon)\) in the ordered limits. This is not a use of (15) on a large oscillation. In particular the estimate cannot transfer a tiny-exception comparison from one full law to the other in (12) as it stands.

**ARGUED — power accounting.** The second term in (94) alone would give \(a=(1/2-\sigma)/10\), hence \(r=a-4\sigma>0\) for sufficiently small \(\sigma\) and the same \(p=2r-5\alpha\) and restrictions in (49). The first and last upper prices in (94) are \(d^{-o(1)}\) per site. Both exceed the budget after \(V_k=d^{4\sigma+o(1)}\). In fact even a hypothetical improvement of both to \(d^{-a'+o(1)}\) must give \(a'>4\sigma+4\alpha\) for this use of (15), with \(\alpha<\sigma c_X\). The true observed-link count is still of order \(L^3(1+\log t)\). At these fixed \(m\) noises the trivial observed KL bound is \(C_m L^3(1+\log t)\) by the bounded last log densities. No better power per observed bond follows from (94). The controlled slopes, spacing, tuning periods, local reading law, same history, direction and order of limits are those of §§2,4–5.


## 19. Testing the floor on the real law

The calculation of (90) has several absolute cutoffs. In particular increasing its target accuracy to a power of \(d^{-1}\) in (72) would cost powers of \(b\) in the relative estimate. I next remove that loss, test the high-field cost directly, and improve the exponent in (69).

### 19.1 A common restriction and its exact price

**PROVED.** Fix arbitrary exponents
\[
             3/4< a < c <1,\qquad 0<p_0<a.
\]
In §§19–21 use \(U=H^a,\ T=H^c\) in (70),(74),(75). Here \(p_0\) denotes a truncation exponent only. All coordinates still use \(1/\sqrt b\). Let \(\mathcal I_i(x)\) be the set of fine inputs which after rooted tree fixing and principal logarithms satisfy
\[
            y=Mx+Gw,\qquad |w_\nu|\le H^{p_0}
                        \quad\text{for every real coordinate}.     \tag{95}
\]
Take \(M,G\) from the \(A\) quadratic (74) in both integrals. There is no clipping or alteration of the integrand in this set. In (60) at either endpoint let
\[
 h_i^A(x)=-\log\Pr_{A,x}(\mathcal I_i(x)),\qquad
 h_i^B(x)=-\log\Pr_{B(u_{i+1}),x}(\mathcal I_i(x)),\qquad
 t_i(x)=[h_i^A-h_i^B]_0^x.
\]
The conditioning is on the complete output \(\exp(x/\sqrt b)\). These are probabilities in the **original positive** integral. In particular if \(\widehat g_i\) is its centered unmatched cost difference with the integration restricted to (95), then
\[
                            g_i=\widehat g_i-t_i .                 \tag{96}
\]
The sign follows since restricting adds the negative log of the retained probability to each cost. Here and below \(B\) in a one-step posterior always means \(B(u_{i+1})\).

For every \(\epsilon>0\) small enough, uniformly on the box,
\[
 \boxed{\displaystyle
          \exp(-H^{2p_0+\epsilon})
           \ \le\ h_i^A(x)/V_i,\ h_i^B(x)/V_i
           \ \le\ \exp(-H^{2p_0-\epsilon}).}                      \tag{97}
\]
Thus one absolute loss, even in the posterior at identity, is really present. Its leading order on this log scale is the tail of the **discarded variables**, including in the actual non-Gaussian measure. It does not follow that this amount survives the difference and centering in \(t_i\).

*Upper bound, sharpening (76).* Use the extended integral separately for each true endpoint, with its own quadratic and Gaussian square root. Its log tilt satisfies (75) without a quadratic mismatch. On an input with flags, the absolute sum for the forced gas is in fact \(\le1\). Induct on the number of flags still to cover. Choose the first uncovered flag by a fixed order. Every compatible family has a unique label containing that flag in its inventory. The sum of absolute bounds for this choice is at most one by (495). Remove the covered flags, retaining incompatibilities, and apply induction. There are no additional labels with empty inventory. This uses nonnegative majorants even when the values have both signs.

Repeat (77) using a deleted-row neighborhood of radius \(C(\log b)^4\), hence \(H^{o(1)}\) sites per bad link. To avoid an error proportional to volume from truncating, use full squares on the filled field and bound only terms **changed** by filling. For a nondeleted row, the kept test is unchanged (radius \(O(1+r_c\log(2/\tau_{i+1}))\)) and passes. The difference between physical and filled rows uses paths hitting a changed link. For a fixed such link the sum of their absolute contributions over nondeleted bases is \(O_M(b^{-M})\) for every \(M\). Indeed their lengths are at least a constant times \((\log b)^4\), and a path of length \(l\) has at most \(C(1+l)^4\) possible bases for that link. Sum by the exponential budgets, bounding the other factor in the square by \(H^{o(1)}\) and paying the scalar. The same argument works for atomic terms including changes of their masks. For regular terms sum the whole affected supports per changed link using the exponential cover weight, at most \(H^{o(1)}\) in absolute cost. These estimates cost \(H^{o(1)}|S|\), also including the deleted nonlinear corrections and chart factors of (77). Each deleted row comes from the **one endpoint** being estimated. There is no comparison of different deleted subsets.

Choose the scaled witness threshold \(H^{c'}\) with \((a+c)/2<c'<c\) in the defect argument. The positive cost is \(|S|H^{2c'-o(1)}\). The expectation in (77) costs at most \(\exp(|S|H^{a+c+o(1)})\), by exactly the same truncated auxiliary integral, with the mean bounded by \(H^{a+o(1)}\). Hence the log upper error relative to the extended integral, per fine site, is at most \(\exp(-H^{2c'-o(1)})\). The notation here means one may lower the constant exponent \(2c'\) by any fixed positive amount for sufficiently late levels. This bound includes the sum over all sectors.

Inside the extended integral for the endpoint, restrict its own normal coordinates to \(|w_\nu|\le H^{p_0-\epsilon/8}\), taking \(\epsilon< p_0\). This is inside (95) for both models. For \(B\) use \(\|G_A^{-1}\|_{\infty\to\infty}\le H^{o(1)}\) from \(K_A G_A\), the corresponding row bound on \(G_B\), and \(\|M_A-M_B\|_{\infty\to\infty}\le H^C C_\sigma d^{-g_*}\) by §8.3,(27), with the common scalar. On this smaller set the integrand is exact. The conditional normal tail bound of §16.2 gives the product lower bound with log loss per coordinate at most \(\exp(-H^{2p_0-\epsilon/2})\) eventually. Combining with the sector upper error, and paying \(O(\ell^4)\) coordinates per output site, gives the upper bound in (97).

*Lower bound without Gaussian replacement.* Work directly inside the larger rectangle \(|w_\nu|\le 2 H^{p_0}\) of the common chart (95). All links are small, hence this region uses the exact nonlinear integrand with no masks, gas or ambiguous branch. It is a standard Gaussian product times \(e^{-W_\theta}\) and constants, at either endpoint, with one-coordinate log-tilt Lipschitz bound \(b^{-1/2}H^C\) by (75) and (74). The proof works also for intermediate geometric tilts. Holding the other coordinates fixed in this rectangle, the ratio of the integral on \(H^{p_0}< w_\nu< H^{p_0}+1\) to the one on \([-H^{p_0},H^{p_0}]\) is at least \(\exp(-H^{2p_0+\epsilon/2})\) eventually. This follows by bounding the variation of the tilt and the one-dimensional Gaussian exponent. Enlarge the integration interval one coordinate at a time, multiplying by at least one plus this ratio. There is at least a fixed positive number of free coordinates per output site, since the tree omits all crossing links. The full integral includes the enlarged one. Taking logarithms proves the lower bound. In particular no positive mesh power is available by forcing the probability of even this natural bounded-normal chart to be near one **per site** in either model individually.

### 19.2 Which signed comparison could avoid this price

**PROVED below.** Write \(u_i^{\rm out}\) for the following norm of the **difference** \(t_i\), to avoid confusion with the top shifts \(u_i\). For a scalar function on the scaled output box define \(|D^l f|_{m}\) by fixing one real link coordinate, summing over the others, with weight \((1+\operatorname{diam})^m\), taking the supremum of the absolute entry on the box **inside** the sum and the maximum over fixed legs and coordinates. Use \(m=20\) in the rest of the proof, unrelated to the fixed observation level. Use a subscript 0 for no weight. Put
\[
 u_i^{\rm out}=\sum_{l=1}^5 |D^l t_i|_{20}.
\]
The signed tail test will have the following consequence on the *same* witness. Write \(N_i=|D^5 f_i|_{20}+\sum_{l=2}^4 |D^l f_i(0)|_{20}\), using only zero for the last three norms. Then
\[
 \begin{split}
 N_i&\le C\!\left\{d^{-1}+
       \max_{i\le v<h}u_v^{\rm out}\right\} b^{C_3}
      +H^C (b\,d_i/d_h)^{1/10},                                  \tag{98}\\
 u_i^{\rm out}&\le \exp(-H^{2p_0-\epsilon})                       \tag{99}
 \end{split}
\]
for any fixed small \(\epsilon>0\), with the first inequality using a fixed finite exponent \(C_3\). One can use a weighted maximum in (98). The derivative losses in (99) also admit a power if \(\sup|t_i|/V_i\) has a power. In (98) all non-tail errors of comparison are either relative or paid by a mesh power. In particular the analytical extension errors in §16 are not independently necessary on top of this one signed tail test. There will still be an exceptional-output price in passing from a clean estimate to (45) or (15).


## 20. Derivatives of the restricted integral with a relative price

### 20.1 Sampling it with differentiated coordinates

**PROVED.** A convenient way to avoid any constant from a high-dimensional Gaussian probability in the derivative estimate is to realize successive scalar conditional quantiles. This is only a proof of bounds on finite integrals.

In (95) the restricted normal coordinates have density proportional on the rectangle to
\[
                     \exp(-|w|^2/2-\mathcal W_\theta(w,x)),
   \qquad \mathcal W_\theta(w,x)= W_\theta(Mx+Gw,x).
\]
On this entire domain the projection in (75) is inactive. For derivatives of orders one to six in \(w,x\), each anchored absolute sum, including the supremum over the domain before summing and the weight \(\exp(\gamma\,{\rm diam})\) in **cell** distances, costs at most \(b^{-1/2}H^C\) for some \(\gamma=H^{-o(1)}\). Here and in derivative bounds one can decrease \(\gamma\) by fixed factors. Indeed (75) uses the same budgets through order six. For the higher derivatives the scaled remainder of a cubic starts at \(b^{-1/2}\), and each derivative of order at least three of a scalar-weighted smooth term costs at most \(b^{1-l/2}H^C\). The patch derivatives to this fixed order follow by differentiating both minimizing equations as in §8.3 and BUILD:8271–8275, with the same polynomial inverse Hessian bounds in the shrinking neighborhood. The exponential norm follows from the path weights, the support diameter bound and the conjugation argument of §17.1 for \(M\) and for \(G\) (integrate the resolvent with the \(1/(1+t^2)\) bound). For the mismatched quadratic one needs its smallness also with this weight. Use its unweighted anchored power from (27) and Cauchy–Schwarz with the absolute bound at twice the chosen exponential weight, obtaining at worst the square root of that power, still smaller than every power of \(b^{-1}\). To sum a connected derivative product, the union diameter is at most the sum of its constituent diameters. Root at the fixed leg as in §8.3. This works also when a cell holds \(O(\ell^4)\) variables.

Let \(F_\nu(z;\xi)\) be the normalized conditional distribution function for coordinate \(w_\nu\), where \(\xi\) consists of \(x\) and the other \(w\)'s. For each independent uniform \(v\in(0,1)\) update to \(z=F_\nu^{-1}(v;\xi)\). The update derivatives through order five in \(\xi\) have absolute majorants of norm \(\le b^{-1/2}H^C\) with the same type of exponential weight and **any** leg fixed, including the updated index. Here is a proof uniform right out to the endpoints of the rectangle.

* In the exponent subtract \(\mathcal W_\theta\) with that coordinate set to zero. All its parameter derivatives of positive order through five are then integrals over a segment of length \(\le H^{p_0}\) of derivatives with an extra \(\nu\) leg. Thus every factor has a link to \(\nu\) in the weighted sums. The variation in log tilt is \(o(1)\).
* Differentiating the normalized integrals in the parameters gives a bound for each positive-order derivative of \(F_\nu\) by \(\min(F_\nu,1-F_\nu)\) times these small connected majorants and their finite products. Use the smaller of the two tail integrals, since the derivatives of the total mass one vanish. This minimum divided by the density \(F_\nu'\) is bounded by a fixed constant by comparison with the untilted normal on the interval and the bound \(\int_z^\infty e^{-v^2/2}dv\le C e^{-z^2/2}\) for \(z\ge0\), and reflection. Derivatives with at least one \(z\)-derivative, divided by \(F_\nu'\), are bounded by \(H^C\) for pure \(z\) derivatives, and by the small majorants times \(H^C\) when parameter derivatives occur, by differentiating the density.
* Now differentiate \(F_\nu(z;\xi)=v\) successively. The highest derivative of \(z\) is multiplied by \(F_\nu'\). All other terms, after division, contain a small parameter derivative as above or a previously bounded derivative of \(z\). Products join at \(\nu\). This proves the asserted bounds, using no inverse of a small tail probability on its own.

Visit all coordinates in any fixed cyclic order, with fresh uniforms, starting at zero. The derivatives through five of the resulting vector \(w(x)\) are bounded by \(b^{-1/2}H^C\) in the same weighted anchored sums uniformly in the number of sweeps. To see this, take the simultaneous nonnegative arrays of bounds for the scalar update derivatives (the \(\nu\) index is their output leg). The first derivatives of any iterate are dominated entrywise by the series \(\sum_{l\ge0} A^l B\), where \(A\) bounds the derivative in the other \(w\)'s and \(B\) that in \(x\). Indeed the series is an entrywise supersolution even for an update of just one row. Its weighted row and column sums are small by the geometric series. At each higher derivative the unknown array enters under the **same** \(A\). The source is a fixed sum of connected products of the already bounded arrays and update derivatives of orders up to that derivative, by the chain rule. Propagate it by the same series. This proves the bounds for every fixed leg, also for the entrywise supremum over parameters, uniforms and iteration counts.

The finite-dimensional sweeps converge in law to the required restricted measure at each \(x,\theta\). The conditional resamplings preserve it by integration. On the fixed compact rectangle each sweep has a strictly positive density lower bound relative to the uniform product by positivity, continuity and the finite list of conditionals. Splitting off this common part proves convergence in total variation, with **no** uniform rate of convergence needed. A derivative inequality for the expectations of smooth functions can be passed to their smooth limit in the following way. Integrate against a compactly supported smooth test in the interior of the \(x\) box and move the derivatives to the test. Bounded convergence applies for every finite problem. If an entry is uniformly bounded by \(B\), the limiting derivative has the same bound by continuity and tests supported in arbitrarily small balls. The limit is smooth through the required order by the integral formula on the fixed rectangle. The argument extends to boundary points by continuity. It also applies after taking a subsequence of bounds for finitely many entries in a bounded sum, or directly with the simultaneous majorants just established.

**PROVED — from a price in value to (99).** The first six derivative sums of \(h_i^A,h_i^B\) are bounded by \(H^C\) with an exponential weight of the above rate on the coarse grid. For the full output this is the actual action budget on the box, including the regular terms, with no gas. For the restricted one, normal integration separates the deterministic quadratic minimum (74), a constant and the log tilt integral. Its first derivative from the tilt is a conditional mean of \(\partial_x\mathcal W_\theta\) at fixed \(w\). Differentiate that expectation five times using the preceding representation and bounds. The tested index itself anchors the connected products. The quadratic minimum has the requisite exponential moments by (74). Subtract the two results. The argument takes derivatives on the entire box with a little spare neighborhood. For the restricted integral the coordinates of integration are fixed. There are no derivatives of a moving indicator.

Write \(z_i=\|t_i\|_i\) in this paragraph only. For \(0<\rho\le1\) such that \(z_i\le\rho\), truncate derivative dependencies at distance \(D\) with
\[
                   D\ge H^C(1+|\log\rho|),
\]
choosing \(C\) large enough for the exponential norm. Provided this radius is much smaller than the side, the change for a fixed list of at most five links of diameter \(\le D\) is bounded by \(C(1+D)^4\rho+O(\rho^2)\). Use translated copies as in (72). Here the difference between a local change and the same change with arbitrary other links beyond the buffer replaced by zero is \(O(\rho^2)\) by integrating the mixed second derivatives in the link variables and the distant coordinates. Pay \(2U\) per changed coordinate against the row-sum tail, not a factor of the volume. This proves the copy assertion without truncating a value expansion. Translation invariance of the price uses the repeated tree and the translation-invariant matrix functions on cells.

On inward lines as in (72), interpolate the change to order five with spacing \(\rho^{1/6}\) times a small fixed constant. Use the sixth derivative bound for the Taylor remainder. This gives a bound \(H^C(1+D)^C\rho^{1/6}\) for each derivative through five. Sum through diameter \(D\) with the weight 20, paying another fixed polynomial absorbed into the exponent \(C\). Outside \(D\) sum the exponential derivative tail. Thus for the two scales of \(\rho\) used here,
\[
             u_i^{\rm out}\le H^C (1+|\log\rho|)^C \rho^{1/6}.    \tag{100}
\]
For (99) use (97) with smaller \(\epsilon\) and take \(\rho\) the resulting bound with the factor for subtraction and centering. The loss \(1/6\) is absorbed by the exponent slack. For a mesh power \(\rho=d^{-\omega+o(1)}\), \(\omega>0\) fixed, (100) retains \(d^{-\omega/6+o(1)}\). In each use \(D\) fits since the side is exponential in \(b\). This conversion is paid on the **signed price**, not at each application of a linear operator to the propagated error.


### 20.2 Relative bounds before and after projection

**PROVED.** We make one harmless change in the linear gauge of (78) for estimating derivatives with spatial weights. Truncate the **potential**, in cell displacements at \(H^2\), taking \(L_i=M-\mathrm d_0\phi_{\rm cut}\). It still satisfies (78),(79). In fact the summation for the potential in §16.3 bounds the absolute row tail past \(l\) by \(C H^{o(1)}/l\). For the remainder vanishing to first order there, sum the annular bounds \(H^{o(1)} r\,\min(1,(rl)^{-2})\) over dyadic \(r\). The smooth subtractions have faster decay. The innermost modes cost \(H^{o(1)}/(Qd_i)\), and only tails within the torus diameter are relevant. Thus the change of \(L_i\) in row norm is \(H^{-2+o(1)}\ll\ell^{-1}\), and curls of the products are unchanged. Each fixed absolute displacement moment of \(L_i\) in cell units, with either leg fixed, is now at most \(H^C\). The column sum without moments is at most \(C\ell^4\) times the maximum row sum by cell covariance and the number of outputs per cell. The same moment estimates hold for \(\phi_{\rm cut}\). No change in the restriction (95) is made.

By Taylor along a segment and the definition of \(N_i\),
\[
                       \sum_{l=1}^5 |D^l f_i|_{20}\le H^C N_i .    \tag{101}
\]
For derivatives below five use the jets at zero, the vanishing first derivative and the fifth derivative bound, summing extra slots against entries of size at most \(U\). The weight on remaining slots can only decrease. All \(N_i\le H^C\) by the absolute action budgets.

On the restricted integral write the unmatched cost difference as the integrated expectation of \(f_{i+1}(Mx+G w)\), centered at zero, using the tilted law at \(\theta\). This follows by the same differentiation as (60), with fixed \(w\)-rectangle and common quadratic. For a finite sweep sample, apply the gauge of (78) with the cut potential to the argument of this \(f_{i+1}\) and take scaled logarithms. Denote the result by \(Y(x)\). For each realization,
\[
 \|Y(x)\|_\infty<U,\qquad
       D Y=L_i+O_{20}(b^{-1/2}H^C),\qquad
       D^l Y=O_{20}(b^{-1/2}H^C)\quad(2\le l\le5).              \tag{102}
\]
Here \(O_{20}\) bounds the anchored sums including the output leg, with distances converted to cells, also uniformly entrywise before summing. The first bound follows from \(\ell^{-1+o(1)}U+H^{p_0+o(1)}+b^{-1/2}H^C=o(U)\). For the derivatives the chart of the three exponentials gives \(L_i x+Gw\) plus an error with these bounds by ordinary Taylor expansion, since the inputs are \(O(H^C)\) before division by \(\sqrt b\) and the first nonlinear term costs \(1/\sqrt b\) after restoring the scale. Sum the differentiated factors by connectedness, using the quantile bounds and the moments of the cut potential. In particular differentiating a sample of \(w\) costs \(b^{-1/2}H^C\). The large linear dependence of the conditional mean on \(x\) has already been retained in \(L_i\).

For \(1\le l\le5\), the leading derivatives of this expectation are consequently averages of
\[
                 D^l f_{i+1}(Y(x))\circ L_i^{\otimes l}.          \tag{103}
\]
The error has \(|\cdot|_{20}\) bound \(b^{-1/2}H^C N_{i+1}\). Indeed all other terms have a derivative error of (102) and use at most five input derivatives. Equation (101) and the connected-product sum apply. One uses (103) as an estimate under finite sweeps, then passes the inequalities to the limit as in §20.1. No sixth derivative of the *difference* is needed here. Adding (96) costs \(u_i^{\rm out}\).

Put
\[
             \tau_*=\max_{k\le v<h}u_v^{\rm out}+d^{-1},
\]
or start the maximum at the first index of interest. Applying (57) in scaled variables to \(g_i\), by (58) and the order-two estimate just obtained,
\[
             |\lambda_i|\le H^C (N_{i+1}+\tau_*).
\]
On the whole box the positive-order derivatives through five of \(b C_i-q_i\) have \(|\cdot|_{20}\) bound \(b^{-1/2}H^C\). This uses exactly the proof after (81), with the common-curve regular estimate (532) on the derivative budgets, the support weights for their fixed moments, and (27) on the principal Hessian. Hence in going from (103) to \(D^l f_i\) the extra leading term is \(-\lambda_i D^l q_i\) and the total error in that norm is at most
\[
                        H^C(b^{-1/2}N_{i+1}+\tau_*).             \tag{104}
\]
This proves a relative version of the comparison with no absolute log-scale cutoff except the explicitly signed \(t_i\). In particular it does not grant that the two separate probabilities in (97) are the error.

### 20.3 Summing the spatial weights

**PROVED.** For \(R=d_j/d_i\) in the ranges used below, the row of \(L_{ji}\) has absolute moments of any fixed order \(m'\) at most \(H^C R^{-1+o(1)}\), using distance of the input site from the output in initial grid units. The columns cost at most a further \(C R^4\). Indeed along a path of compositions, the total displacement is bounded by the sum of single-step displacements divided by the respective earlier ratios. For an \(m'\)-th power of a sum, use
\[
  \left(\sum \omega_v a_v\right)^{m'}\le
         \left(\sum\omega_v\right)^{m'-1}\sum\omega_v a_v^{m'}
\]
with these reciprocal ratios, of bounded sum. Thus only one factor pays \(H^C\) in a moment, all others pay \(\ell^{-1+o(1)}\) by (78). The single missing \(\ell^{-1}\) costs \(H^{o(1)}\). The column bound follows as for one step. The same summation shows that pulling back any \(r\)-tensor at \(j\) by this product costs at most \(H^C R^{4-r+o(1)}\) in norm with moment 20. Fix one coarse leg, paying its column sum, then the other row sums. Bound the weighted diameter by the input tensor diameter divided by \(R\), plus twice the sum of the \(r\) leg displacements.

We need a gain for the jets at zero in this norm. With \(D_{r,j}\) denoting \(D^r f_j(0)\), \(2\le r\le4\), and \(R\le b^{1/16}\), one has
\[
 \left|D_{r,j}\circ L_{ji}^{\otimes r}\right|_{20}
      \le H^C\left(R^{-1/2+o(1)}+b^{-1/2}R^5\right)N_j
                    +O_M(d^{-M}) .                               \tag{105}
\]
Here and below a jet norm at zero has no field supremum. I include details of upgrading the symbol bound since an arbitrary multiplication of moment losses over the steps would spoil the conclusion.

First, (82) on bounded plane waves holds with \(N_j\) replacing \(H^C(m_j+\varepsilon)\), and with a tail \(O_M(d^{-M})\). Truncate at a small fixed fraction of the fine torus side, preserving the tensor symmetries. The tails in all fixed moments are \(O_M(d^{-M})\) by exponential decay at rate \(H^{-o(1)}\). The gradient contraction at each slot is bounded by \(C b^{-1/2} N_j\) in the first three moments by the same differentiated gauge identity. The homotopies on at most three independent slots each cost just one moment for an unweighted result. Indeed on a monomial of radius \(l\) the division in §7.1 yields at most \(l\) terms of radius \(O(1+l)\). The projections cost no more. Apply to each monomial and sum, using the moment 20. Thus no polynomial in the torus side enters. This gives the same \(R^{5-2r+o(1)}\) term and the error \(b^{-1/2}H^C R^4 N_j\). For \(r=2\), (85) and (83) hold with \(C N_j\) for the fourth moment bound and \(O_M(d^{-M})\) for the tail, by the same truncation, (58) and symmetry. The kinetic assertion at one step also has error \(O_M(d^{-M})\). A second difference at the first grid spacing alone could cost \(O((Qd_i)^{-2} H^C)\), and the fourth-power bound on grid values alone would not justify extrapolating an all-powers coefficient.

Here is the cover argument for that kinetic assertion. Lift the short part of the fine Hessian to the cover and average its orientation symmetries. Its contraction with a gradient is a Laurent polynomial of coefficient norm \(O_M(d^{-M})\) in any fixed number of moments, by the exact finite identity and the long tail. Its Taylor coefficients through two in midpoint phases vanish up to \(O_M(d^{-M})\) by the proof of (85). Use the **cover** tree map \(M\), whose periodization is the finite one by §8.3, to pull it back. Shorten the Hessian initially at less than a tenth of the side so that the weighted lift agrees to all inverse powers. Use nonzero real coarse frequencies \(q\) near zero, and choose the particular radius \(|q|=\exp(-b^2)\) along axis one. The short-tail errors just used are actually \(O(\exp(-d_i^{c_0}))\) for a fixed \(c_0>0\), including (58), by the exponential bounds. On the cover, the transverse calculation (25) holds at real nonzero frequencies by density from the common principal path. The gradient part of the output of \(M\) at a fine alias is a gradient with a potential costing at most \(C H^C\ell/|q|\) on bounded input, using the symbol bound for \(M\) and dividing by the fine gradient length. Contracting that part against the lifted Hessian therefore costs a negligible error even after multiplication by \(|q|^{-2}\). The transverse bound gives \(O(H^C |q|^4)\) plus the same negligible errors. At zero the tree output is constant divided by \(\ell\) plus a cell gradient. The constant Hessian entry and gradient errors are negligible. The second difference on the cover now gives \(O(H^C e^{-2b^2})\) plus negligible errors for the kinetic coefficient by the fourth moment. Periodizing the pulled-back kernel changes that coefficient by at most an exponentially small moment tail, again by the bounds for \(M\). This proves the assertion. No estimate for a *new* action at another period has been used.

For all three orders each collected anchored coefficient of the composed tensor is bounded by its symbol supremum, by finite Fourier inversion in the \(r-1\) relative sites since the maps intertwine translations by one coarse cell. Polarization or evaluation on separate bounded modes gives that symbol as in §8.5. Sum over output diameters at most \(R^{1/100}\), at cost \(C R^{(20+4(r-1))/100}\), which is \(<C R^{1/2}\). For the rest of the norm, either the fine diameter divided by \(R\) or a leg displacement is at least a fixed fraction of the output diameter. In the first case charge the entire weight to the fine diameter divided by \(R\), gaining \(R^{-20}\) times the crude unweighted map factors. In the second case bound by that leg's moment of order \(20+500\), gaining \(C R^{-5}\) times those factors. The moment bounds at the start of this subsection apply, with a fixed larger \(H^C\). This proves (105).


### 20.4 Iteration without the analytical floor

**PROVED.** Fix the initial index of interest and \(\tau_*\) as after (104). Put
\[
         B_i^*=\max_{i\le v\le h}(d_v/d_i)^{-1/10}
                             (N_v+b\tau_*) .
\]
In particular \(\tau_*\le b^{-1} B_i^*\). Let \(n_i^0,n_i^w\) be the unweighted and moment-20 norms of \(D^5 f_i\) on the box. From (103)–(104) one obtains
\[
 \begin{split}
 n_i^0 &\le \ell^{-1+o(1)} n_{i+1}^0
                  +b^{-1/2} H^C B_i^*,\\
 n_i^w &\le \ell^{-21+o(1)} n_{i+1}^w
                  + H^C n_{i+1}^0 + b^{-1/2} H^C B_i^* .
 \end{split}                                                       \tag{106}
\]
Indeed fixing one leg costs the column of \(L_i\), and the other four cost rows. This gives \(C\ell^4(\ell^{-1+o(1)})^5\), absorbing the constant into the exponent since \(\ell\to\infty\). For the second inequality charge the diameter to the fine diameter divided by \(\ell\), or to a single leg displacement including the unit offset. The latter price loses \(H^C\) on the **unweighted** input only. All field arguments are inside (70), and the supremum in the tensor norm is before summing. There is no dependence on the number of sweeps in this bound.

Use \(c_5=1/32,\ s_5=c_5/4\) in this iteration, independently of the names in §17. For \(j\) first with \(R=d_j/d_i\ge b^{c_5}\), (106) gives
\[
                           n_i^w\le b^{-s_5}B_i^* .
\]
For details, a product can cross once from unweighted to weighted, paying at most a single \(H^C\) and missing a factor at most \(\ell_{\max}\). The other factors cost at most the product of the \(\ell^{-1+o(1)}\)'s. There are at most \(O(\log b)\) possible crossings. Thus the incoming price is \(H^C R^{-1+o(1)} B_j^*\), and the errors cost \(b^{-1/2+o(1)} R^{1/10} B_i^*\). These imply the stated slack.

For \(r=4,3,2\) successively set \(c_r=s_{r+1}/32,\ s_r=c_r/8\). Suppose all higher-order norms on the necessary interval are bounded by \(C b^{-s_{r+1}}B_v^*\). For order five use the whole box and for other orders the jets at zero. In (103) at zero replace \(D^r f_{v+1}(Y(0))\) by the jet there at the origin. Taylor along the segment and (101) restricted to the higher derivatives price the error by \(b^{-s_{r+1}}H^C B_{v+1}^*\). The derivative difference at each tuple is bounded by the higher derivative sums with extra slots against entries of magnitude \(\le U\). This does not differentiate the stochastic input again. We get
\[
 \left|D_{r,v}-D_{r,v+1}\circ L_v^{\otimes r}
                      +{\bf1}_{r=2}\lambda_v P_v^A\right|_{20}
                          \le b^{-s_{r+1}+o(1)}B_v^*.             \tag{107}
\]
For \(r=2\), apply (57) and the all-powers kinetic assertion of §20.3, along with (58). This costs just a fixed multiple of the weighted norm, and bounds \(|\lambda_v|\) by the right side with the same slack. The principal Hessian moments cost \(H^{o(1)}\), so in every degree the projection term can now be removed at this precision.

Transport the actual jets to the first \(j\) with \(R\ge b^{c_r}\). The errors of (107) sum to at most \(b^{-s_{r+1}+o(1)}R^{4+1/10} B_i^*\) by §20.3, including all step counts. The endpoint costs (105) with \(N_j\le R^{1/10} B_i^*\). Thus
\[
                         |D_{r,i}|_{20}\le b^{-s_r} B_i^* .
\]
All intervals fit for \(d_h/d_i\ge b\), by the geometric decrease in the \(c_r\)'s and the \(H^{o(1)}\) overshoots. Consequently \(N_i\le 4 b^{-s_2}B_i^*\) there. Apply the maximizer argument of (90). At a maximizing index where the intervals fit, \(B_v^*\le 2 b\tau_*\) eventually. At any remaining index use the absolute budget \(N_v\le H^C\) and \(d_v>d_h/b\). This proves (98), for instance with \(C_3=1\). In particular (99) and (98) together imply, for **every fixed \(0<\gamma<2\)**, at \(i=k,k+1\),
\[
                   N_i+|\delta_i|/b \le \exp(-H^\gamma).         \tag{108}
\]
In this and the following stretched-exponential conclusions choose \(p_0\) with \(\gamma<2p_0<2a\), then \(\epsilon\) small and absorb fixed polynomial factors with strict exponent slack. For \(\delta_i\) use (104)'s preceding bound. Here \(\gamma\) is an exponent of \(H\), independent of the traversal parameter in PLAN.


## 21. Testing whether the remaining price must be paid

### 21.1 Changing the artificial cutoff inside the controlled chart

**PROVED.** There is actual signed cancellation that (97) alone misses. For \(0<p_0<p_1<a\) use the two nested rectangles (95) with the same \(M,G\). Denote quantities for these restrictions by a superscript in parentheses. For every fixed small \(\epsilon>0\),
\[
     \|t_i^{(p_0)}-t_i^{(p_1)}\|_i
          \le N_{i+1}\exp(-H^{2p_0-\epsilon}).                     \tag{109}
\]
The right side has the size of the **incoming difference** as a factor. There is no absolute truncation error in (109).

Indeed by (96) the difference in (109) is the difference of the two restricted unmatched integrals in log cost, each centered. Use the same interpolation in \(\theta\) on the two rectangles. At fixed \(\theta,x\) run the conditional sweeps of §20.1 with common uniforms. At common values of the other coordinates the next scalar law on the smaller interval is exactly the conditional restriction of the larger scalar law. Their mean absolute quantile displacement is at most \(C H^{p_1}\exp(-H^{2p_0-\epsilon/2})\). To see this, the outside probability has that exponential bound by (75). The integral of absolute quantile differences equals the integral of absolute distribution-function differences by integrating the area between their graphs, and the latter functions differ by at most that probability. In this comparison the other inputs may range over the larger box, by the same small-field estimates. A difference of those inputs costs in addition the matrix \(A\) of the first derivatives in §20.1 applied to their absolute displacements. Taking the maximum of the coordinate **means**, its row sum is less than \(1/2\). Thus the same bound with a factor two applies throughout either sweep and to the limiting comparison of expectations. The change after \(G\) costs \(H^{o(1)}\) per coordinate. Apply the same gauge to both arguments as in (102). Both are inside (70). The mean displacements increase by only a fixed factor. Equation (101) times the number of sites now proves (109) after centering, integration and payment of \(\ell^4\). In particular there is no proof that the cutoff losses of (97) are unavoidable as a **signed** price. At the immediately tested levels (108) also makes the right side of (109) much smaller than the lower bound in (97) for \(p_0\), by choosing a larger exponent in (108).

### 21.2 Flags themselves in the actual pinned posterior

**PROVED.** The preceding cancellation does not test only an artificial Gaussian boundary. Let \(\mathcal F\) be the event that the fine input of step \(i+1\to i\) has **no flags at the actual threshold** \(\tau_{i+1}\). Let \(\pi\) be either actual endpoint posterior in (60), or the geometric tilt. At every fixed output, including identity,
\[
                   -V_i^{-1}\log\pi(\mathcal F)
                               \ge \exp(-H^{2+o(1)}).              \tag{110}
\]
On the box of output size \(H^a\), for fixed \(a<1\), the corresponding endpoint upper bound is \(\exp(-H^{2-o(1)})\), in the sense of exponents \(2-\epsilon\) for every fixed \(\epsilon>0\). For that upper bound one can enlarge \(a\) slightly, still below one, and use (97) with \(p_0\) arbitrarily close to one since (95) is inside \(\mathcal F\). The powers in (110) pertain to log probability per output site, not the probability of at least one flag.

Here is the lower bound directly from the real integrand, without a lower bound on any forced inventory. Work before tree fixing with Haar links. Choose at least \(c V_{i+1}\) links and one incident test plaquette for each, so no test plaquette uses another selected link. Use disjoint fixed-size neighborhoods by greedy packing. For any subset \(S\) change each of its links by a left increment of angle \(K_0 \tau_{i+1}\) along one fixed unit color, with either sign. Choose the fixed \(K_0\) so that the increment chord exceeds \(3\tau_{i+1}\) eventually. For an initial field in \(\mathcal F\) the selected test plaquettes above threshold after the change are *exactly* those indexed by \(S\), by the triangle inequality and bi-invariance. The transformed sets for distinct \(S\)'s are disjoint. Each sign choice is a Haar-preserving bijection onto its image.

For the log of the input density the second derivative along the simultaneous path parametrized on \([0,1]\) is bounded below by \(-C b |S| (K_0\tau_{i+1})^2\) for every sign choice. In fact the last independent link noises give this lower bound on each conditional log likelihood, and the second derivative after integration adds a nonnegative variance. Both inputs are strictly below their bare horizons for the intervals in use. The same bound holds for the geometrically interpolated log input. For the log of the **forward** likelihood about the fixed output the lower bound is \(-b H^{o(1)} |S| (K_0\tau_{i+1})^2\). Indeed every face throughout these changes has chord \(O(\tau_{i+1})\). On each patch fix an axial frame of the original field. Its links start within \(H^{o(1)}\tau_{i+1}\) of identity and remain so, since all increments have that order or smaller. The minimizing frame and predictor are unique, smooth, tag independent, with first two derivatives and overlap bounded by \(H^{o(1)}\), by the proof at BUILD:8267–8277. Only small **input** is needed for these branch assertions. The observed link in the noise price can be arbitrary. Each patch meeting a changed link has a second derivative bounded by \(b H^{o(1)}(K_0\tau_{i+1})^2\), and there are at most \(H^{o(1)}|S|\) such patches. Covariance returns the bound to the original frame. In this step differentiating a *masked representation* across a flag would not be justified. The first bound was from the last convolution, the second from the actual patch and noise, with no such derivative.

For a given field, average over the two opposite simultaneous signs. The linear terms in the log cancel. Jensen therefore bounds the average of the two transformed integrands below by the original times \(\exp(-H^{2+o(1)} |S|)\). For each \(S\) integrate on \(\mathcal F\) and use the image with that pattern, which has mass at least the average of the two image masses. Sum over subsets to obtain the binomial factor \((1+\exp(-H^{2+o(1)}))^{c V_{i+1}}\). Taking log and dividing proves (110). This calculation also works for the stopped input alone with the forward factor omitted.

**PROVED — consequence and limitation.** Discarding all flags in either true endpoint separately cannot have log cost per site bounded by \(d^{-r}\) for any fixed \(r>0\), even with the coarser output at identity. In (95) there is an exact decomposition
\[
      h_i^a=-\log\pi^a(\mathcal F)
             -\log\pi^a(\mathcal I_i(x)\mid\mathcal F)
\]
where the superscript denotes either endpoint. Both terms have a plus sign as costs, but (96) differences them across the models and across the two output arguments. Equation (110) provides no lower bound for that signed difference. In particular treating the mandatory part as a probability-zero exception, or charging by the probability that **some** flag occurs, fails here. This lower bound is at the actual posterior of the data used for (65).

### 21.3 Full error including sparse exceptional outputs

**PROVED.** The two terms in the following bound are separated to keep the power loss explicit. For each fixed \(0<\gamma<2\) one can use a test class \(\mathcal G_\gamma\) for (15) for which
\[
 \boxed{\displaystyle
          V_k^{-1}\Omega_\gamma
               \le C\big\{\exp(-H^\gamma)
                           +H^C (b\,s/d_h)^{1/10}\big\}.}          \tag{111}
\]
Here \(\Omega_\gamma\) is the corresponding oscillation. In addition (92),(93) hold with their right sides replaced by \(\exp(-H^\gamma)\) after using strict exponent slack. To see the latter assertion, apply (108),(101) to (67) and (45) on the flag-free clean part by local axial gauge as before. For (93) use truncation for values and derivatives at path length and cover number \(H^{\gamma'}\), \(\gamma<\gamma'<2\), to get the required tail. An axial box as large as this latter cutoff would not in general give links of size \(U\) by a crude area bound. I give below a way to make that conversion **without** paying its area, using the special support and gauge property for the derivatives. The same issue occurs for (111).


*Enlarging the chart.* In fact a large nearly Abelian patch can have small curvature and a substantial accumulated potential. To retain the exponent in (108), repeat **only** the proof from (95)–(108) using the following convex domain of scaled logs:
\[
               \mathcal X=\{x:\ \|x\|_\infty\le H^{20},
                                    \ \|{\rm d}x\|_\infty\le H^a\}.  \tag{112}
\]
Here the first exponent 20 is just a fixed large constant, and the second test is the **linear** curl. It is applied at each level with the same \(H\). The actual chord differs from the norm of the linear circulation divided by \(\sqrt b\) by at most \(C H^{40}/b\). The norm in (101) on this domain still follows by the straight segment, with \(H^{20}\) instead of \(U\). I give the details that change in the proof. They are needed for arbitrary backgrounds rather than waves.

First, for the map of (78) including the cut gauge,
\[
            \|{\rm d} L_i x\|_\infty
                  \le \ell^{-2+o(1)}\|{\rm d}x\|_\infty .         \tag{113}
\]
To prove it use the Fourier calculation of §16.3 for the curl, so the gauge choice drops out. At the principal alias, in midpoint phases, its matrix on links near zero is
\(\ell^{-2}{\rm d}(q)+O(\ell^{-2+o(1)}|q|^3)\), by applying \({\rm d}(q/\ell)\) to the expansion there. At other aliases the **sum of the bounds** is \(O(\ell^{-2+o(1)}|q|^2)\), using \(\ell^{-3}|\xi|^{-1}\le C\ell^{-2}\) there and the same four roll factors. All these estimates have the derivative convention of §16.3. At a residue return to tail coordinates, including the alias phase. The principal leading term is still \(\ell^{-2}{\rm d}(q)\) in tail phases with an \(O(\ell^{-2+o(1)}|q|^2)\) remainder. Subtract that leading term with a smooth cutoff at zero. The remainder kills exact gradients. Multiply it on the right by \({\rm d}(q)^*/\lambda(q)\) to act on curls instead, since \({\rm d}^*{\rm d}/\lambda\) is the transverse projection. This gives a bound \(O(\ell^{-2+o(1)}|q|^{1-l})\) at derivative order \(l\le6\), with ordinary smooth bounds away from zero. Restore the subtracted term by the cutoff times \(\ell^{-2}I\) on two-forms. The annulus sum of §16.3 now gives (113), including zero where both actual curls vanish.

In particular \(Mx\) on the tree has linear curl \(\le H^{a+o(1)}\). The predictor residual \(\mathcal P Mx-x=-c_p^{-1} P_i^A x\) has the same bound by the two-curl form of the Hessian and its path bounds. This identity is the output gradient of the minimized quadratic by stationarity. Thus every row of \(DMx-a(x)\) is bounded by \(H^{a+o(1)}\). Moreover
\[
             \|Mx-{\rm copy}(x)\|_\infty\le H^{a+o(1)} .
\]
Indeed sum along the tree, fine edge and return tree, subtracting the predictor chain for a crossing, exactly as in the cycle filling proof in §8.3. Each difference costs \(H^{o(1)}\) times the maximum curl. Internal links need no predictor chain. These arguments hold for either endpoint's own quadratic too.

For the upper bound in (97), test defects by \(|y_e-(Mx)_e|>T\), using the **own** tree mean for each separate endpoint upper estimate. Project \(y-Mx\) to radius \(2T\), adding \(Mx\) back in the extension of the correction. On that domain all fine links are bounded in scaled logs by \(H^{20+o(1)}\), all faces have scaled chord at most \(O(T)+H^{a+o(1)}+O(H^{41}/\sqrt b)<\sqrt b\,\tau_{i+1}\). The clean Taylor and derivative errors are still \(b^{-1/2}H^C\). Constants in fixed powers of \(H\) can increase. In the witness argument, small fine faces and predictor residual imply that the crossing differs from the **observed link** by \(O(H^{c'+o(1)}/\sqrt b)\), by aligning the two block frames and using the prediction in that frame. Internal links remain small. Taking logs uses a fixed Lipschitz chart since the observed links are close to identity. The copy estimate just proved then rules out a defect. In the deletion argument fill bad coordinates by unit balls about the tree mean. The removed rows on this filled array satisfy
\[
             |(Dy-a)_\nu|\le H^{c+o(1)}
\]
by the residual bound and the row sum on \(y-Mx\). The auxiliary exponential integral therefore has precisely the \(H^{a+c+o(1)}\) price per defect used in §19.1. The truncation in \(w\) for the other endpoint still fits, since \(H^{20}\) times the difference of mean maps is below every inverse \(b\)-power. The lower bound of (97) uses only the actual larger \(w\)-rectangle, also clean. This proves (97) on (112) and on the domain doubling both radii.

For (102) the gauged argument now has sup norm \(o(H^{20})\) by (78), with the nonlinear error \(b^{-1/2}H^C\) as before. Its linear curl is at most
\[
             \ell^{-2+o(1)}H^a+H^{p_0+o(1)}+b^{-1/2}H^C=o(H^a)
\]
by (113), the row bound on \(G\) and the coordinate restriction on \(w\). This puts the argument inside (112). There are no additional differentiation costs. All normal-coordinate derivatives and the weighted argument in §§20.1–20.4 therefore apply. For clarity, the copy argument of (100) needs slack at a cut on this domain. Use (97) on the doubled domain for its value estimate. For any local derivative tuple of diameter \(\le D\) at an input of (112), vary its links by at most one in scaled coordinates. Retain a buffer of at least \(D\), then taper the background linearly to zero over a further width \(C H^{21}\) using a scalar cutoff on link tails with neighbor differences \(\le C^{-1}H^{-21}\). The product rule for the linear circulation bounds the added curl by \(O(H^{-1})\). Copies with disjoint enlarged boxes and the interpolations to compare the distant data lie inside the doubled domain by convexity and the spare margin. The increase in the power of \(H\) in (100) is harmless. This proves (99) on (112), using unrestricted short lines for the interpolation. The result (108) now holds there. For any proposed improvement by (100) on this enlarged domain, a value bound on the doubled domain suffices.

*Using the enlarged estimate.* For every fixed \(a'<a\), the single-link tangent conclusion with right side \(\exp(-H^\gamma)\) holds on every \(Q\)-field with all chords \(\le H^{a'}/\sqrt b\), provided \(2p_0>\gamma\). Choose truncation radius less than \(H^4\) with tails \(o(\exp(-H^{\gamma''}))\) for some \(\gamma<\gamma''<2p_0\), using e.g. path length and cover number \(\lceil H^3\rceil\) for the derivative terms. Put a box of radius \(C H^4\) in axial gauge. All logs there are of scaled size \(O(H^{8+a'})\), and their linear curl is at most \(2H^{a'}\) eventually by the local Taylor estimate. Extend by reflecting the box in each coordinate, with stationary steps if needed so the periods fit the torus. More explicitly, on each circular axis keep the desired interval, walk back along it and use the remaining steps at one endpoint. Pull back the gauged links, inverting on reversed edges. The interior patch is unchanged, and the linear curls are pulled back up to sign or zero since logs of inverses negate. This is in (112). Apply (101),(108) and rotate the tangent back. Restoring unscaled derivatives costs \(\sqrt b\), absorbed in the strict exponent slack. This proves the strengthened (93) including all such backgrounds. The same proof at zero and (67) give the claimed version of (92). For **values**, truncate and fold as in (94) with \(q_0=H^{5+o(1)}\) instead. The box has scaled axial links \(O(H^{10+a'})\) and the linear curl bound just given. Use (101) from zero on the resulting periodic field, with the powered term of (98) retained. One may absorb powers of \(H\) into the slack on the exponential. These estimates allow all smooth fields at this plaquette threshold, without a common global choice of gauge for the original field.

*The two mark tests.* Choose
\[
            \gamma<\gamma_1<2a_0,\qquad
            3/4<a_0<a_1<a'<a<1,\qquad \gamma_1<2p_0 .
\]
Take \(D_3=\lceil\exp(H^{\gamma_1})\rceil\). In \(\mathcal G_\gamma\) require both the original \(\mathcal G^-\) condition with \(D_1,\xi\) and a component cap \(16u\) with \(D_3\) at chord \(H^{a_1}/\sqrt b\). This retains the original safety and log approximation for the folds. Pack and erase **only** the higher marks to bound the oscillation. The cost per site is \(C b^4 u D_3^{-4}\), and every new face has chord \(\le C_G H^{a_1}/\sqrt b < H^{a'}/\sqrt b\) by the thin erasure as in §7.3. Thus the clean value estimate just proved gives (111).

Here is why this really is a sufficient test for (15). Use the lower witnesses \(\zeta/2\) with \(D_1\), and \(H^{a_0}/(2\sqrt b)\) with \(D_3\), in the two marked counts. For the latter the proof of BUILD:8218–8247 gives a specified-site price \(\exp(-H^{2a_0-o(1)})\) per distinct vertex because in (500) the smaller quadratic cost at the threshold is \(H^{2a_0-o(1)}\), and the cell sizes, entropy cost per site and fixed-fraction selection losses are \(H^{o(1)}\). The threshold is below the clip point, and even the lower linear price just above the clip point exceeds this threshold cost eventually. This beats the new walk count \(O(\log D_3)\) per mark. The tests and their cones fit §5.1 as \(D_3 u=s^{o(1)}\). Thus the folds with both caps \(u\) on the rectangle have both required caps on \(Q\), exactly as in §3.

For the change of law in (5), use the same two types of marks with twice these lower thresholds. Count sites in oversized components separately, say \(W_1,W_3\), each with (4)'s tail. Erase whole \(b^4\)-holes of the **lower** type which lie in oversized first components or which meet an oversized second component at a marked site of the latter. Every second-type mark is also a first-type mark. Each such additional hole outside the first oversized components has at most \(u\) first-type sites. The number of changed links is at most \(b^3(W_1+u W_3)\), and new face chords are below both target thresholds. The resulting configuration belongs to \(\mathcal G_\gamma\). Thus (5)'s exceptional transfer still costs at most a fixed polynomial in \(b\) per counted site, absorbed exactly as before. This proves the small-oscillation implication (15) with \(\Omega_\gamma\). It does **not** invoke its conclusion on the large right side of (111). As in §18.2 the true auxiliary-cube KL per site in either direction is bounded by the right side of (111) up to constants. The logarithmic penalty of any rare set outside the two caps is paid by the last noise bound times its probability.


## 22. A non-flat case of (45) in which the posterior leaves the chart

**PROVED.** One can force the failure of a proposed extension of the clean calculation on the **original Wilson data**. Even centering the omitted cost at identity does not make it small at every output. Moreover the failure can require fine curvature, so a different gauge alone will not repair it.

Use \(i=k\) and the period \(q\) of (45), and put \(J_q=V_k/q^4\) for the number of copies. In every cell select the corresponding elementary 12 square. For a fixed unit color \(v\) and small fixed \(0<\varphi<\pi/8\), put \(\exp(\varphi v)\) on each edge as traversed around the square, inverses as necessary on positive links, and identity elsewhere. Call the repeated field \(Y(\varphi)\). The entire path from zero lies in \(\mathcal A_q\). All exceptional faces in one cell touch the square. The square holonomy has the gauge-invariant angle \(4\varphi\). Write \(Z_a(Y)\) for the full last integral in either experiment, and \(Z_{a,0}(Y)\) for the same integral on the **fixed** input region (95) at \(x=0\). To test (45) one may take the actual \(A,B(u_k)\) with their respective last coefficients \(\beta=\beta^a_{k+1}\) and own quadratic chart, or the matched-input pair \(A,B(u_{k+1})\) with the common chart at zero. All estimates below hold for each, with uniform constants. Omit common output-independent kernel normalizers. Put
\[
                           P_\varphi=4c_p\beta(1-\cos\varphi).
\]
For some fixed \(C_4<\infty,\ c_4'>0\), the following bounds hold:
\[
 \begin{split}
  \log\frac{Z_{a,0}(Y(\varphi))}{Z_{a,0}(1)}
                           &=-J_q P_\varphi+O(J_q \sqrt b H^C),\\
  \log\frac{Z_a(Y(\varphi))}{Z_a(1)}
                           &\ge -J_q P_\varphi+c_4' J_q b\,\ell^{-C_4}.
 \end{split}                                                       \tag{114}
\]
Under the true posterior at \(Y(\varphi)\), except with probability at most
\(\exp(-c J_q b\,\ell^{-C_4})\), at least \(c\ell^{-C_4} J_q\) of these squares see a fine plaquette of chord \(>\ell^{-C_5}\) within the enlarged predictor patches, for a fixed finite \(C_5\). Increasing the exponents or decreasing the positive constants is allowed. In particular that threshold is much **larger** than \(\tau_{k+1}\). This is a positive-measure statement about the posterior specified by its density, with the output fixed as in the test. It is not a lower bound on the probability of this particular output in an unconditional sample.

### 22.1 Gain over the clean restriction

On the identity chart the fine links and predictions have logs \(O(H^C/\sqrt b)\) in the tree frame. Thus changing the output pays \(P_\varphi+O(\sqrt b H^C)\) per square pointwise. This proves the first line. To prove the second, use the following variation of the actual integration variables.

On the fine box containing the patches of a square put an infinitesimal field on direction-two links equal to \(v\) times the lifted first coordinate relative to that square divided by \(\ell^2\), taking it zero on the other directions. Include all required straight paths and frame stencils, and then set the field to zero outside an enlarged box. The circulation of its linear prediction on the coarse square is \(v\). Indeed the frame terms are a gradient, and the two direction-two straight sums, averaged with identical weights at offsets differing by \(\ell\) in coordinate one, differ by \(\ell\ell/\ell^2\) times \(v\). The sign is chosen for the stated traversal. Correct by a gradient zero at block roots to make the tree entries zero. This preserves the predicted circulation by the gradient identity of §6. The resulting free-link field \(a\) has polynomially bounded entries, support and number of affected predictions in \(\ell\), by the patch radius and tree paths. Repeat it in the \(J_q\) disjoint boxes. Use the injective Haar-preserving change on free links \(V_e\mapsto\exp(t a_e)V_e\) for a small positive \(t\).

At flat input, the derivative of the log kernel at the new output in this direction is \(J_q c_p\beta\sin\varphi\), by differentiating the quaternion inner product. All the other predictions have zero contribution there. At a point of the identity chart the loss in this derivative is at most \(J_q\sqrt b H^C\) by the uniform patch Hessian estimates. The gradient of the actual input log density along the same direction there costs at most \(J_q\sqrt b H^C\), by the scaled first-derivative estimates on individual clean actions. On \(0\le t\le \ell^{-C'}\), for a sufficiently large fixed \(C'\), the kernel log has second derivative in absolute value at most \(C J_q b\ell^C\) since every required link is still within a sufficiently small inverse polynomial of one, and the minimizing-branch proof of BUILD:8271–8277 applies with the polynomial number and lengths of paths. The output itself need not be near identity. The input log density has second derivative **bounded below** by \(-C J_q b\ell^C\) even after crossing the flags, by the last-convolution argument of (110). For the tree version this is simply the value on ordinary inputs with trunks fixed, since the density is gauge invariant. The transformation is of the free Haar variables, not a translation for Euclidean log Lebesgue measure.

Taking \(t=\ell^{-C_4}\) for a fixed sufficiently large \(C_4\) therefore improves the log integrand by at least \(c J_q b\,\ell^{-C_4}\) throughout the original chart. Integrate on its image. At identity the loss on restricting to that chart is at most \(V_k\exp(-H^\delta)\) for some fixed \(\delta>0\) by (97). This is \(o(J_q b\,\ell^{-C_4})\) because \(q\) is polynomial in \(b\). The error in the first line of (114) is also of that smaller order. This proves (114). The repetitions matter because the extensive estimate (97) could exceed a single-square gain on the full torus.

### 22.2 Testing a gauge-independent restriction

Let \(Z_a^{\rm omit}\) be the last integral at identity with the noise **exponentials** on the selected square edges removed, retaining all tags and using the same omitted normalizers. Then
\[
              \log(Z_a^{\rm omit}/Z_a(1))
                     \le J_q H^C+V_k\exp(-H^\delta)               \tag{115}
\]
with some fixed positive \(\delta\). Here is a direct verification. Use the single endpoint proof of (97) at zero with, for example, the exponents of (70) for the tree defect bound. Add the removed \(4J_q\) noise rows to the missing rows in (77), even in the empty sector. For any tree defect too near a removed prediction, charge away the entire witness cost. There are at most \(J_q H^{o(1)}\) such possible defective links by patch size. All remaining ones have the proof of the positive cost with the remaining rows. Thus the loss in the lower estimate of that cost is at most \(J_q H^C\). The number of added deleted rows costs the same type of term by the auxiliary integral estimate in (77). Nonlinear corrections of removed rows on the filled field are bounded by \(H^C\) each. All other terms including summation over the defect sectors are as in §19.1. Compare the full tilted integral to \(Z_a(1)\) by its bounded-normal subset, using (75) and the product lower bound. These comparisons give (115) since \(\ell^4=H^{o(1)}\).

Suppose on a selected square the four actual predictions, traversed as links, have product of angle \(\le r\), where \(r\) is small. Let \(z_l\) be the geodesic angles between each prediction and its observed edge. By bi-invariance and the triangle inequality, \(\sum_l z_l\ge4\varphi-r\). Hence
\[
          \sum_l(1-\cos z_l)\ge4(1-\cos\varphi)-C r .
\]
Indeed if one angle reaches \(\pi/2\), its own cost exceeds the required bound for the chosen \(\varphi\). Otherwise use convexity on \([0,\pi/2]\) and monotonicity. If all nearby fine face chords are \(\le\ell^{-C_5}\), put the fine box in axial gauge. Every input in the patches is then within a polynomial in \(\ell\) times \(\ell^{-C_5}\) of identity. For sufficiently large \(C_5\) the smooth branches apply for all tags, and \(r\le C\ell^{C-C_5}\) by the predictor bounds. This reasoning concerns holonomy, invariant under the choice of patch frame.

For at most \(\delta_0 J_q\) squares failing this fine-face test, bound the exponential at \(Y(\varphi)\) by the omitted integrand times
\[
          \exp\{-J_q P_\varphi+C J_q b(\delta_0+\ell^{C-C_5})\}.
\]
There is no enumeration of exceptional subsets, since this is a pointwise bound on their union. Divide the integrated result by (114) and use (115). Choose \(\delta_0=c'\ell^{-C_4}\) with \(c'\) sufficiently small and then \(C_5\) large. This proves the posterior assertion. It defeats an extension based on concentration of the *input* in the clean chart at all of (45), even after quotienting by gauge.

**PROVED — tangent implication.** The derivative along the square path of the log of the full integral, less that of the fixed-chart integral, reaches at least \(c J_q b\,\ell^{-C_4}\) at some intermediate angle by (114) and the mean value theorem. Both derivatives are sums of tangent expectations of the natural parameters, since the restriction of the integration domain is now fixed. There are \(4J_q\) varying edges. Thus at least one single tangent comparison with the restricted posterior costs \(\ge c b\ell^{-C_4}\). This is within a factor \(O(\ell^{C_4})\) of the trivial \(O(b)\) upper price. It is a test of the step **within either law**, not a K1 against X. The leading Wilson variation used to get (114) is available in *both* laws. Subtracting two lower bounds of this kind would be invalid.


### 22.3 Do exceptional inputs also occur at the real observations of this step?

**PROVED.** There is a version of the large-cost comparison on typical samples of the true stopped experiment. Use \(\varphi=b^{-1/4}\). With probability tending to one under either actual law on \(Q\), there are at least
\[
                    V_k\,\exp(-C\sqrt b)                           \tag{116}
\]
separated output squares of angle at least \(4\varphi\) with an input face of chord above \(\varphi\ell^{-C_6}\) in the enlarged predictor patch. Moreover given the **entire** realized output, with probability tending to one over that output, the true posterior has conditional probability tending to one of such a count. This includes the uncertainty in the frame and predictor tags. Constants are uniform on the ordered tails. Both \(V_k\) and the lower bound in (116) diverge, although the fraction certified is small.

Here is a separate data path for this estimate. Choose a deterministic packing of \(M_0\ge c V_k/\ell^C\) output squares with disjoint enlarged fine boxes. Use the last noise that produces the **fine input** at \(k+1\) and then the independent noises to \(k\). First condition on the predictors for all those fine links, before their last noises. With probability tending to one at least half the boxes permit an axial frame in which all these predictor links are within \(H^C/\sqrt b\) of identity. Indeed for each box the actual fine plaquettes are all below the threshold of BUILD:8212–8216 with probability tending to one by its size and the uniform bound. The fine increments from the predictors are similarly small by the single-noise tail. The triangle inequality transfers the face bound with a fixed constant to the predictors, and the axial path argument costs only a polynomial in \(\ell\). Markov on the fraction of bad boxes suffices, with no independence of predictors.

In such a frame prescribe the independent fine links within angular distance \(1/b\) of \(\exp(t a_e)\), where \(a\) is the local field of §22.1, now used directly on fine links and
\(t=\varphi\ell^{-C_7}\).
The conditional probability is at least
\[
                 \exp\{-C b\ell^{C} t^2-H^C\}.
\]
Indeed each Haar ball has probability at least a fixed inverse power of \(b\) under the underlying Haar measure, and the noise price is at most a constant times \(b\) times squared angular displacement. The displacement is bounded by \(t |a_e|+H^C/\sqrt b\), and the number of variables is polynomial in \(\ell\). The normalizer of the negative price on Haar probability is at most one. The gauge choices used here are fixed given the predictors and merely rotate the independent noise laws.

These fine inputs have smooth minimizing predictions for the four output links. In the same frames prescribe four output balls of radius \(1/b\) at the oriented target angles \(\varphi+C'/b\), with \(C'\) sufficiently large so that the product angle is at least \(4\varphi\). By the circulation calculation, the log probability for these four noises is at least
\[
             -P_\varphi+c b\varphi t-C b \ell^C t^2-H^C .
\]
This follows by Taylor in \(t\) at identity, with derivative \(c_p\beta\sin\varphi\), charging the \(O(1/b)\) perturbations and volumes by \(H^C\). The frame at each output vertex is the corresponding fine root frame. The angle event is gauge invariant. Choose \(C_7\) larger than the fixed powers in the two quadratic costs. Since \(b\varphi^2\ell^{-C_7}=\sqrt b\,\ell^{-C_7}\) dominates \(H^C\), the combined probability is at least
\[
                p_*=\exp(-P_\varphi+c'\sqrt b\,\ell^{-C_7})
\]
for a fixed \(c'>0\). In particular this is a lower bound for just the output angle event. Over the good boxes the trials use disjoint links and fresh randomness after the conditioning. The conditional variance of their success count is at most its mean. Since \(M_0 p_*\to\infty\), with probability tending to one at least \(M_0 p_*/4\) squares meet the angle test.

Given any realized fine field flat to threshold \(\varphi\ell^{-C_6}\) in a box, the probability of reaching the same output angle there is at most
\[
             \exp(-P_\varphi + C b\varphi^2\ell^{C-C_6}
                                                   +C\log b).
\]
Indeed use the prediction holonomy bound of §22.2 with \(r\le C\varphi\ell^{C-C_6}\). The lower bound for the four noise costs improves its error to \(C\varphi r\) by differentiating \(1-\cos\) on \([0,\varphi]\). The noise normalizers cost \(C\log b\) by integration over small balls. This time the observed square need only have angle at least \(4\varphi\). Take \(C_6\) large after \(C_7\). The result is \(o(p_*)\). Thus the expected count passing the angle test with a flat fine box is \(o(M_0p_*)\). Markov's inequality proves (116), after changing \(C\). Apply one more Markov inequality to the posterior failure probability, whose mean is the just proved unconditional failure probability. This proves the conditional statement. The analogous lower and upper estimates (114)–(115) for the prescribed path also work at this \(\varphi\) since the first error in (114) is \(O(J_q\sqrt b H^C\varphi)\) by the change of the observed link, and the gain in its second line is \(c J_q b\varphi^2\ell^{-C_7}\) by the same choice of \(t\).

**ARGUED — relevance.** The factor \(e^{-C\sqrt b}\) is \(d^{-o(1)}\). These events really occur too often for a proof by deleting all of them at a mesh-power price in a cube. The two-step demonstration uses only the actual link noises, the predictor and the weak-level mark bound. It gives neither the relative probabilities of the two laws nor a lower bound on KL after the subsequent readings. In particular (116) cannot be summed as a positive discrepancy per square.


## 23. The residual at mesh-power precision

### 23.1 Two signed prices and the measured power

**PROVED.** Here is the resulting sufficient test, including the cost of converting a tail estimate in **value** and the separate requirement at the exceptional outputs. It is useful to state it so that no truncation error of size \(e^{-H^C}\), even for very large fixed \(C\), is silently counted as a power of \(d^{-1}\).

Use (95) for fixed \(3/4<p_0<a<c<1\), and the doubled boxes of (112). At the finite comparison points define
\[
 Z_{\rm in}=\max_{k\le i<h}\ \sup_{x\in 2\mathcal X}|t_i(x)|/V_i .
\]
On these probes the current proved bound is \(\exp(-H^{2p_0-\epsilon})\) for every small fixed \(\epsilon>0\) by (97) with slack. One may also use the norm \(u_i^{\rm out}\) directly, avoiding the sixth-root loss. By (98),(100),(104), with \(\rho=\max(Z_{\rm in},d^{-6})\), we obtain
\[
 N_{k+1}+|\delta_k|/b
           \le d^{o(1)} \left( Z_{\rm in}^{1/6}+d^{-1}
                                  +(s/d_h)^{1/10}\right)=:D_* .   \tag{117}
\]
The \(d^{o(1)}\) can be taken to be a fixed polynomial in \(b\) for this bound. Use \(d_{k+1}/s\le\log\log b\). As usual the right hand side denotes an upper envelope with constants, not the value of an unknown error. In particular for an input estimate at \(d^{-\omega}\) no cost \(b^C\) has been multiplied over the individual steps.

For the *last* comparison take \(A\) and \(B(u_k)\), so the scalar at \(k\) is matched. On every output \(Y\) use the same fixed subset \(\mathcal I_k(0)\) of the input for both laws, as in (114), with the \(A\) quadratic. Put
\[
     H_a^0(Y)=-\log\Pr_a\{\mathcal I_k(0)\mid U_k=Y\},
                     \qquad \Psi=H_A^0-H_{B(u_k)}^0 .
\]
This probe has a fixed exclusion even when the output varies. It does not prescribe a reading kernel. For the original \(q\) in §11 define
\[
          Z_{\rm end}=\sup_{W,W'}\frac{1}{J_q}
                         |\Psi(\widetilde W)-\Psi(\widetilde W')|, \tag{118}
\]
where \(W,W'\in\mathcal A_q\) differ on only one link per cell. Both the clean and one exceptional region cases are included. A different free-energy constant at each horizon cancels in this formula. In contrast to (45) it tests just the relative contribution of inputs outside a specified set, as an increment of a log of a positive conditional probability.

For **any** output on \(Q\), the two integrals restricted to this fixed set have log difference modulo a constant bounded by \(V_k d^{o(1)} D_*\). Indeed the centered difference on the entire input set for \(A,B(u_{k+1})\) is at most \(V_{k+1}H^C N_{k+1}\) by (101) and the segment to zero. The input lies inside the box since its ordinary scaled links are \(O(H^{p_0+o(1)})\), and so are the linear curls. On changing \(B(u_{k+1})\) to \(B(u_k)\), the scalar change at \(k+1\) is at most \(C|\delta_k|\) by the common-curve secant estimates. The input cost change per site there is at most \(H^C|\delta_k|\) by the common path and (532) on healthy fields. The two last kernel coefficients have difference \(O(|\delta_k|)\). The tags are common in conditional law given the input. The noise log price difference is bounded by \(C|\delta_k|\) per output, including normalization, uniformly in the value of that output. Integrate the two-sided log inequality and include the volume ratio \(\ell^4\). This proves the assertion. In particular one does not multiply the crude full-field secant bound \(C_Q d^4\) from (62) by \(\delta_k\) on flagged outputs.

Subtract the two restricted log identities as in (96). For a single cell-link change the **actual** difference increment divided by \(J_q\) is bounded by
\[
                       Z_{\rm end}+ q^4 d^{o(1)} D_* .            \tag{119}
\]
The inequality in the other direction with that same additive error also holds for absolute increments. Now use (47)–(48) and §11.4. On restoring each group change one cell link at a time. At each layer contraction in the second fold do the transverse link changes one at a time as well. At every intermediate point each affected face stays within \(C_G'\xi\) by the same product triangle inequality, and a layer ends at the exact pullback. Gauge steps cost zero for the **actual** density differences. No invariance of \(\mathcal I_k(0)\) under output gauge is needed. There are at most \(Cq^5\) changes per folded test in total, and both absolute fold factors are fixed. This gives
\[
 \boxed{\displaystyle
     \Omega_-\le V_k\,d^{o(1)}
             {\cal L}\left( Z_{\rm end}+ Z_{\rm in}^{1/6}
                              +d^{-1}+(s/d_h)^{1/10}\right)
                             +O_M(d^{-M}).}                       \tag{120}
\]
Here \({\cal L}\) acts on the finite comparison values before the outer \(j\) limit. The factor \(J_q q^5=V_k q\) and \(q^4\) of (119) are included in \(d^{o(1)}\). Using the original \(q\) is sufficient. The actual upper prices in (111) are better than taking a supremum of the worst exceptional case in (120). Conversely (120) prices a possible power without having to make the large axial box at length \(b^C\) fit in (112). Simply increasing the fold radius in (111) for this latter purpose would not be justified.

For the clean part of (118), (93) in its strengthened version and (119) in the other direction give \(\exp(-H^\gamma)\) for any fixed \(\gamma<2p_0\) with slack. For the actual one-edge path here the two clean endpoints force the changed link within \(C\eta\) by any incident face, so the intervening shortest arc stays below \(C'\eta\) in face chords. For the exceptional part the available bound on (118) is \(C b\) since both the full and the fixed-domain integrals have log changes at most \(C b\) per changed link, by the last noises. The calculation in (114) applies to the fixed chart in (118) also for \(B(u_k)\), since that chart has small ordinary logs and the two quadratic changes on the common reference curve are absent in the unscaled path. More explicitly the tree mean at zero vanishes and both square roots and their inverses have row bounds \(H^{o(1)}\). Restricting to a slightly smaller normal rectangle of the model itself suffices for (97)'s upper bound there. Thus estimating the increment of each \(H_a^0\) by itself costs at least \(c b\ell^{-C_4}\) somewhere in the test, by going around the four single-link changes from identity to \(Y(\varphi)\). Even at the moving small angle the corresponding lower price is \(c\sqrt b\,\ell^{-C_7}\). It remains unproved that the two such increments cancel to power accuracy.

**PROVED — quantitative consequence.** For example, if the two signed prices in (120) have uniform ordered upper bounds \(d^{-\omega+o(1)}\) and \(d^{-\omega'+o(1)}\) for \(Z_{\rm in}\) and \(Z_{\rm end}\) respectively, the exponent per cube site is
\[
       a_*=\min\{\omega/6,\ \omega',\ 1,\ (1/2-\sigma)/10\}.
\]
With \(r=a_*-4\sigma>0\) the resulting observed bound on these data is
\[
 \begin{split}
   {\cal L}\,\frac{t^3}{L^3} D_{\rm KL}(P_{N,t}\Vert Q_{j,t})
                  &\le C\,t^8 d^{-2r+o(1)}+O_M(s^{-M}),\\
   p&=2r-5\alpha,\qquad
   0<\alpha<\min\{\sigma c_X,\ r/4\}.                              \tag{121}
 \end{split}
\]
Use (15) for the smaller class, with \(3C c_X<\min(\nu_3,1/5)\) as in §§4–5, and take \(M\) arbitrarily large. In particular \(3\alpha<p\), with the log band width included as in §5.2. The same implication holds for a derivative-norm power on the signed input price replacing \(\omega/6\) by that power. The calibrated reference is genuinely fixed first, by the common ordered limit in §5. The comparisons \(B(u_i)\) are proof points only. This conclusion needs neither (21) of PLAN nor any replay of the construction. Equation (121) is conditional, and the signed prices have not been paid.


### 23.2 The surviving comparison on the square path

**PROVED.** There is a way of spelling out what cancels on the case in §22 without using the tree restriction. Let \(X_e=\langle1,Z_e\rangle\), \(Y_e=\langle v,Z_e\rangle\) for the full natural parameters in the posterior at identity of each **actual** experiment. In this paragraph \(Y_e\) denotes that random component. Write \(\epsilon_e\) for the traversal sign, and let the sum be over all the varying edges in §22. Define
\[
 G_a(\varphi)=\frac1{J_q}\log\mathbb E_{a,1}
   \exp\!\sum_e\left[(1-\cos\varphi)(c_p\beta^a_{k+1}-X_e)
                                      +\epsilon_e\sin\varphi\,Y_e\right].
\]
The centered log likelihood increment divided by \(J_q\) is \(G_a(\varphi)-P_\varphi^a\). This follows by a ratio of the last product noises before integrating the predictors and tags. The difference of \(P_\varphi^a\)'s costs at most \(C\varphi^2|\delta_k|\) by the secants of §5, since the two input scalars agree at the trial \(B(u_{k+1})\). Thus its actual cost on this path is \(\le \exp(-H^\gamma)\) for every fixed \(\gamma<2\) by (108) with slack. This uses the prescribed ordered limit for \(u_k\). It does not assume that the last noise parameters agree exactly.

Equations (114)–(115) and the fact that each omitted exponential is at most one give, in particular at \(\varphi=b^{-1/4}\),
\[
  c\sqrt b\,\ell^{-C_7}\le G_a(\varphi)
                  \le 4c_p\beta^a_{k+1}(1-\cos\varphi)+H^C
                  \le C\sqrt b .                                \tag{122}
\]
The volume error in (115) divided by \(J_q\) is negligible. The analogous bounds at the prescribed fixed angle have \(b\) in place of \(\sqrt b\) and the exponent of (114). The signed quantity \(G_A-G_B\) consequently costs at most \(C\sqrt b\) on the moving test by these estimates. On much smaller angles \(\varphi\le H^{a'}/(C\sqrt b)\), \(a'<1\) fixed, one can use the clean score in §21.3 and the secant to get \(|G_A-G_B|\le \exp(-H^\gamma)\) for every fixed \(\gamma<2\), by choosing the larger box exponents appropriately and integrating the four-link derivative per copy. The upper and lower bounds in (122) show why truncating the positive exponential moment to near-flat predictions and paying the two discarded pieces separately fails even for the moving test. The common \(P_\varphi\) cancellation has already been taken. This is a joint exponential moment, with the other links observed and no product substitution for its predictors.

**ARGUED — location of the gap.** In order of the projection proof, the first additive term I cannot put below \(d^{-r}\) for some fixed \(r>0\) is the signed conditional price \(t_i\) in (96), or its derivatives in (104), where a non-power error may be inserted at any late step. In particular at \(k\) the angular combination (65) is now controlled to (108)'s accuracy by (92), not to a mesh power. The evidence for cancellation in (109) only compares two restrictions on which \(Y(x)\) stays in the domain. At actual flag angles the suppressed inputs cost (110) individually. The large-field estimates give no uniform comparison of the two **relative** weights there. The second required use at exceptional outputs is (118). It includes the moving square case (122) via four successive increments. In that case even the sign of the net difference of the two positive gains is undetermined by the bounds. For the real samples (116) also prevents interpreting the entire effect as an exceptional set of vanishing probability. These are two uses of a missing signed comparison, with different domains and losses. I do not have a deduction of one from the other at power accuracy.


### 23.3 Decision under PLAN §3

**ARGUED — mathematical stop.** This is a surviving case after the reserved continuation, not a resource stop. The full target remains open. The quartic test that prompted the continuation has been evaluated to superpolynomial accuracy in \(b\), using the actual tilted integral, with the subtraction retained. Its Gaussian transport and the response to the smooth part of the integral have a power mechanism in (98). Moving the cutoff within that domain does give relative cancellation, (109). Pushing the restriction to the actual flag threshold still incurs (110). Continuing the same small-field argument onto the exceptional backgrounds would require control of fine fields that really carry much larger curvature, by (114)–(116). Even after removing the known one-link price the surviving joint gain is (122). The absolute estimates have been tested in the real measure and do not give the signed estimates in (120). I have no further discriminating calculation that would price these relative weights or the full earlier-output histories of PLAN (19) from the available bounds. This is the stop of PLAN:237, with the other proof and refutation alternatives unmet.

**PROVED — effect on the original rates.** Here \(b\sim\sigma\kappa\log d\) and \(H^\gamma=\exp(\gamma(\log\log b)^2)=o(\log d)\) for every fixed \(\gamma\). Thus the first upper price in (111), though smaller than every inverse power of \(\log d\), gives no fixed positive power of \(d^{-1}\). With the actual \(L=2t,\ d=t^{1/\alpha+o(1)}\) from below and \(s=d^{\sigma+o(1)}\), the volume times this price already diverges on the cube. It does not meet the small-error hypothesis for (15). The bound on the observed laws with these finite references supplies at most \(p=0\) in power counting. The separate admitted no-rate comparison of PLAN:546–550 has no upper mesh bound. Neither conclusion adds anything to the right side of (O). The candidate gain (121) is unpaid. Neither entropy direction can be substituted for the specified direction in PLAN (17), and no result about conditional independence of the actual bands has been used. The hidden signal of §1 would still be visible in the full law used in (15).

**CITED and ARGUED — standing for review.** PLAN:236–242 and C0:254–266,276–284,378–395 charge W first and this cumulative X second. No further ordinary X job is authorized here. The relevant possible method failure is confined to discarding the large-input contribution separately or extending concentration on the bounded chart through all of (45). There is no K1 against X, no claimed strict weakening on the Wilson family, and no allocation or independent verdict on K2–K4. The results at the stated calibrated and fine parameters, including the adverse tests, require C before use. I identify no single authorized repair that would already join the estimates. R remains open by plan-2583-R-astra63-check.md:413–416,485. No H or repair is inferred. Nothing here verifies the supplied construction, changes the gap yardstick of PLAN:23 or establishes a pressure limit, a mass gap, or the Clay obligations.

**CHECKED by this author — record.** This continuation added analytic arguments to plan-2583-X.md and updated ym4d-X-2587/checkpoint.md in place. The opening sections and the finite guide are part of the same return. The only finite kernel job in it is Folds.lean with X01.log and the verbatim axiom output and process-exclusion limitation of §3. No new proof uses a machine evaluation of a finite case. No additional Lean job, simulation, base replay, independent review, outside fetch, spending, publication or record edit was made.

RESULT: X remains open after its reserved continuation. On the cited inputs I proved a bound smaller than every inverse power of log d for the actual projected quartic insertion, the clean score and the per-site cube comparison (111). Separate deletion of large fields fails in the true posterior. The first unpaid step is a mesh power for the signed price (96) in (104), with (118) still required at exceptional outputs including (122). No positive observed power, alpha, refutation of X or credit in (O) follows.

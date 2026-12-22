> **Expert prompt | David Brydges** (my reconstruction, not a quotation)
>
> Win by computing the first correction inside the same cutoff expansion that constructs the observable. A continuum shear graph leaves the matching unpaid, a Ward identity alone misses transverse data, and a finite fit cannot fix the sign. First try to break the proposed reading with free Maxwell theory and a finite stress redefinition. Then isolate the separated, normalized coefficient, bound the remainder in the selected phase, and extract a finite inequality without differentiating the error.

# Row 2539 · J · The first physical decrease

**ARGUED | Choice of question.** Keep the Clay existence and spectral-gap aim. Specify the continuum construction, normalization, phase and nontriviality tests when using that aim. A UV decrease alone would leave the infrared estimate open. I would ask which part of the first separated coefficient can be computed in a regulator that the November hypotheses actually identify. The strict physical inequality earns its place as a test of that identification. No purchase, account or publication is needed for this investigation.

**CITED | Goal.** [Jaffe and Witten, §4, p. 6 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), local ym4d-J-2539/clay/yangmills.pdf. The axiomatic requirement, filtered field correspondence with mixing, stress and short-distance tests make the problem more specific than the one-line paraphrase. I see no contradiction in requiring a nontrivial pure theory for each compact simple group and a positive finite lower edge above its vacuum in the same representation.

**CHECKED | Falsification criteria fixed before calculation.** Reject any proposed inference giving a strict change for the scale-invariant free control. Reject it also if a finite change of the bare stress accompanied by the corresponding change of its Ward calibration changes the predicted physical sign. Test both on the very projection used to infer a sign. Numerical comparisons below serve as guides only.

**PROVED conditionally | Author verdict for review.** I obtain \(a=10/33\), hence strict entry and growth throughout a sufficiently short physical interval. The key claim for independent scrutiny is (18). It uses the open-index pole calculation in §4 and a translation test before the dimension limit in §5. Section 7 evaluates the remaining ordinary graph without using a published graph value. Section 8 states the error bounds. This is a proposed written proof on the supplied hypotheses. Only the finite computations have kernel certificates.

## 1. Contract and cheap tests

**CITED | Scope.** LANE means the staged `.claude/science/physics-loops/ym4d-hard-route-20261030` (tip fc70cb538 plus the footer additions), names of notes below mean its library, N means `_releases/OpenAI-YM-20261104/lean/YangMills`. PLAN = next-plan-2533-astra63.md, 0 = next-plan-2533-astra63-check.md. This is ordinary J attempt **two**, the last, by FINISH.md:2644–2647 and 0:391–399. I take only PLAN (5)–(12) and the equivalence of (13) with \(a>0\) as checked J inputs (0:86–123,340–359,407–414), with **all their hypotheses**. This includes the ordinary Wick prescription (W), (P) and literal lift hypotheses *as premises* used in PLAN:354–399, not certification of their proofs. No replay. See plan-2514-S-plus-astra63.md (below S+):29–71,287–310,316–324,405–418, its check:64–73,263–267,376–382 and N/PerturbativeMatching/GraphCoefficients.lean:15–33,41–49. I use no independent new claim from check 0. I work on exactly one matched run, period sequence, returned refinement, character and Ward action as in PLAN:29,33–42,286–331. No mixing phases, interchanging the mesh and period limits, or shrinking the physical time before selection. The defining SU(2) case is included. The argument will use only simple-algebra color data.

**PROVED under those inputs.** Take \(S_{ab}=-\sum_l F_{al}\cdot F_{bl}\) off diagonal, \(P=\sum_{a<b}F_{ab}\cdot F_{ab}\), both over four axes. Use N/StressTensor.lean:41–50,57–87 and PLAN:302–329 for the traceless symmetric gradient flux \(F\) with scalar spectators, \(V\) for the derivative of the scalar pair, \(U\) for the negative sum of curl pairs at unit separation, with derivatives taken before setting the spatial separation to zero. With \(p=D_g/\pi^4\),
\[
  U_0=72p,\qquad V_0=F_0=96p,\qquad
  \eta=U_2/U_0+2(V_2-F_2)/V_0,\qquad a=-\eta/(2b_0).
\]
Maxwell gives \(C(t)=72p/t^{10}\), hence exactly constant \(Y\) and \(d=\log(C(t)/C(2t))=10\log2\). At each frozen frame \(S\mapsto zS,\ P\mapsto wP\) multiplies \((U,V,F)\) by \((z^2,w^2,zw^2)\). Thus \(U(V/F)^2\) is unchanged, even for varying units. In particular shifts of the three normalized quadratic rows by \((2s,2w,s+2w)\) cancel. A coupling substitution with unit linear term changes \(x^2\) only by \(O(x^3)\). These controls use the same projection as the claim.

**CHECKED | Author, floating guide only.** [guide.py](ym4d-J-2539/guide.py) and [guide.log](ym4d-J-2539/guide.log). Use \(Y/Y_0=1-a/L\), \(L=\log(1/t)\), with \(z=1+0.85/L,\ w=1-0.64/L\). At \(L=96,\ a=10/33\), the guide gives \(d-d_*=+2.3030\,10^{-5}\), \(d(2t)-d(t)=+3.3798\,10^{-7}\). Omitting calibration gives \(-1.0462\,10^{-4}\) for the first excess. The negative example reverses both calibrated signs. Over the free example both calibrated differences are below \(10^{-13}\) in magnitude. This is synthetic, including the input 10/33 from rows 2537–38. No Wilson measurement. The shell denied a process-list priority query. The script checked inherited niceness 10, single-thread settings and peak RSS itself.

**CITED | Target for comparison only.** opus56-exercise-2537.md:26–52 and opus56-exercise-2537-check-astra63.md:13–88 predict \(10/33\) and give the sufficient shift test at 76–84. [Schröder et al.](https://arxiv.org/pdf/1109.6548#page=4), (2.1)–(2.4), (2.8)–(2.10), (4.9)–(4.10), use a dimensionally summed stress. Local PDF in ym4d-J-2539/references, SHA-256 13007e2fa1be25d08e935fc3764e24635cb8eb46ee1a3a0e6b8fd96dc9769d1e. No equality between this paper and a raw entry is an input.


## 2. What will be computed

**PROVED below, conditional on §1, author claim for checking.** I get
\[
 \boxed{\,2U_2+3(V_2-F_2)=-20D_g C_A/\pi^6,\qquad a=10/33\,}.
 \tag{J}
\]
My calculation uses the **sum over all components** \(2\langle T_{\mu\nu}T_{\mu\nu}\rangle\) in continued dimension and the bare Gaussian expansion. It does not use a paper's value for a graph. I get double and simple poles \(0,-20/9\), in units given below. The free simple pole in those units at one loop is 2. An extra factor of two relates the two-loop pole to a logarithm. A standalone use of that logarithm in (9) would be unjustified. The comparison in §§3–6 addresses this issue. In particular the subtraction used for an index pair **left open** and then traced can leave a finite term.

**Notation and hypotheses.** Write \(D=4-2\epsilon\), so \(z=-\epsilon\) in S+. Use the coupling \(x\) of the ordinary series, with an orthonormal color basis for PLAN's real metric. Strip the harmless factor \(\rho=e^{-2zy}\), \(y=(\gamma_E-\log(4\pi))/2\), from each independent integration when writing bare formulas. A bare position graph on \(n\) curvature-pair marks at order \(j\) has \(n+j/2\) such integrals, since this is the number of edges minus the number of bulk vertices. A two-leg subtraction at order two leaves \(n\) integrations. Thus the stripped bare order-two graph must be multiplied by \(\rho\) **relative** to an inserted counterterm. I retain this factor in the comparison. Set
\[
 O_{ab,cd}=F_{ab}\cdot F_{cd},\quad
 T^D_{ab}=\delta_{ab}F^2/4-F_{ai}\cdot F_{bi},\qquad P^D=F^2/2 ,
 \quad F=dA+x[A,A].
\]
Here \(F^2\) counts ordered pairs, repeated indices in a D-formula are fully contracted. Use \({\cal B}_j\) for stripped, bare, dimensionally integrated coefficients with the indicated marks, \({\cal R}_j\) for the subtracted coefficients with the common \(\rho^n\) removed. We use the raw labels of PLAN:371–386, so an individual open \(O\) has fixed external indices. All statements about Laurent series are coefficient statements at this one order.

**CITED as premises and PROVED unpacking.** S+:31–47,51–62,66–71,318–324,409–418 give the following rules. The weight has Yang–Mills interaction \(-x\,dA\cdot[A,A]/2-x^2[A,A]^2/4\). Put \(K=-\partial\bar c\) on the paired slots. This gives the ghost interaction \(-x\,\partial\bar c\cdot[A,c]\) with the derivative on the antighost, and the two odd orientations have opposite signs under reversal. There is no \(c^*\) contraction. With \(u=r^2\) the gauge line is \(u(q^2\delta-qq^t)e^{-u q^2}\,du\), the \(cK\) line \(u\,i q q^2 e^{-u q^2}\,du\). On removing both ends by continuation these give the Landau propagator and \(i q/q^2\). In particular this is the gauge with transverse gauge propagator and scalar \(c\bar c\) propagator \(1/q^2\), not a second scalar matter field. Use \(d^Dq/(2\pi)^D\) with its Gaussian meaning in S+ (A). At the marks the incoming phase is (Q). The factorials are exactly those of a normalized Wick expectation. Contracting at fixed axes commutes with the linear sums. All correlations used here have two or three marks. Disconnected terms have a positive-height singleton and vanish by (P). At order zero the off-diagonal element of \(T^4\) is \(S\), with the sign of PLAN.


## 3. The dimensional integral used here

**PROVED | Removing the upper heat cutoff at this order.** The following details matter because (W) takes a finite part before removing the upper cutoff. I use a direct low-order argument. Suppress bivalent marks in a connected pairing. At order two the excess of degrees over two totals two. Thus there is one four-valent vertex, or two trivalent vertices. A bridge between the latter with only a loop on each side vanishes by the bracket contracted with a symmetric color delta. Equivalently a one-leg color invariant is zero. The remaining possibilities are two circuits at a common vertex or three paths joining two vertices. At order zero there is a circuit. A pure part (at most one mark) of a connected separated diagram with a loop has boundary rank \(2+j-2l\) if it has order \(j\) and \(l\) loops. Rank zero disconnects it, rank one vanishes by color, so only \(j=2,l=1\) and rank two matter. This count includes subgraphs specified by edges with both ends of an omitted edge exposed. The order-one zero persists if its other slots are later joined. There is no pair of nonzero simultaneous or nested subtractions. Tadpole integrals with polynomial numerator have no pole here, as seen by integrating the single heat length to unit length (powers of momentum only improve the nonzero degree of the divergence). At infinite upper length their scaleless value is zero.

Here and below open-index statements are coefficientwise in delta tensors with named external indices, before specialization of those indices to the first four. This means ordinary formal Gaussian contraction with each closed internal circuit assigned \(D\). It can also be tested by using arbitrary finite external index sets in the Gaussian moment polynomial. It does not identify a trace on those test sets with a loop trace.

Here is the parameter justification. Use lengths \(r_i=\sqrt{u_i}\), measure \(dr_i/r_i\). After momentum Gaussian integration a short set of edges can produce a singularity only when it has a free cycle or joins fixed positions. To see this, route the flows by a basis extending a basis of the flows supported on the short set, imposing conservation just at bulk vertices. On an ordered sector these subspaces are nested. The quadratic determinant, after factoring the product of the squared lengths at which the successive basis vectors enter, is a positive unit on the closed ratio cube. Indeed Cauchy–Binet gives a sum of squared minors, one greedy minor giving a constant and the others nonnegative monomials after division. Equivalently, divide each column of the weighted flow matrix by the largest length in its support, choosing the adapted basis by triangular elimination. All entries are bounded monomials times constants and a maximal minor stays nonzero. With a phase, the exponent is minus a squared dual norm divided by four. A short path between distinct fixed positions costs at least their squared distance divided by four times the sum of squared lengths on the path, by testing on its unit flow. Such suppression beats every power. In the other sectors, the phase has zero coefficient on short cycles. This argument works with the common translation removed.

More explicitly, the normalized column Gram matrix and its inverse then have bounded derivatives in ratios of every fixed order. Each nonzero phase coordinate is a fixed linear displacement divided by its column length. Products of inverse short lengths in differentiated exponentials are absorbed by the exponential on the first path joining distinct marks. One can choose the new vectors at each step to be cycles or paths between two marks. For a connected component with several marks, take paths to one of them. For the separated compacta used here all nonzero such displacements are bounded below. These facts give smooth Taylor remainders after extracting the length powers, also for fixed position derivatives. For a short set without such a path, independent internal momenta scale inversely with length, the other momenta stay unscaled. Thus a tree causes no UV subtraction. For a loop with just one or no marks Taylor expand in the exterior momenta on its external lines. Each power lowers the superficial degree by one, since the loop momenta were scaled by inverse length. The radial integration of a monomial of relative degree \(j'\) has exponent \(j'-\omega+2l\epsilon\), with \(\omega=4-\sum d_{\rm ext}\), by counting propagators and vertex derivatives. Only \(j'=\omega\) gives a pole at zero. This is a local homogeneous polynomial. For the two gauge slots here it has degree two. A one-loop 1PI part is a circuit. Smaller edge sets on that circuit have no cycles. Consequently this pole is simple, independent of the upper cutoff. Grouping the order sectors of the circuit by their largest length gives precisely the pole of the open one-loop integral. The complement at zero length of that circuit is the quotient with that polynomial inserted, by Gaussian completion of squares in the circuit variable first. Trees attached to a circuit do not add subtractions. After subtracting its Taylor terms the extra small tree lengths have their ordinary integrable powers. Equivalently integrate the Taylor terms of the circuit against the exterior graph with its lengths fixed first, then continue their powers. A degree-two numerator on a bivalent bulk replacement is bounded at high momentum by a constant times the inverse propagator, and a two-leg mark replacement still leaves a circuit with separated marks. These quotients have no further pure UV loop. This gives the single-subtraction rule of S+:66–71 directly at this order.

Here is a more precise way to separate the tree and circuit limits, to avoid assigning a residue to a spurious boundary of one order sector. Ties in lengths can be ignored. For each pure simple circuit \(\gamma\), contract it and let \(R\) be the smaller of 1 and the minimum over paths between distinct marks in the quotient of the largest length on that path. Keep the region \(r=\max_{\gamma}r_i<R\). This bound is independent of the lengths **inside** \(\gamma\). There can be only one such circuit because the union of two distinct cycles in the nonzero order-two topologies contains a path joining marks (the union is the whole graph). The larger maximum would violate its own bound. Outside these regions no circuit is completed strictly before the first marked path and below 1. Indeed if it were, a path at or below that maximum in the quotient would lift to one at or below it in the original graph. A completed mixed circuit already contains such a path. Hence outside the regions all small factors before that path are tree factors, and any inverse power at or after it is suppressed. A one-leg zero may simply be deleted, since in the stated nonzero topologies the only pure cycles with boundary have two legs.

Inside a region the quotient has no cycle below \(R\). Route a circuit momentum first. It has no phase if there is at most one mark on the circuit. With \(r_i=r\,v_i\) there, the loop Gaussian has normalized quadratic coefficient \(\sum v_i^2\ge1\) and shifts linear in the exterior momenta. The resulting polynomial times a Gaussian can be Taylor expanded in \(r\) at zero under the exterior integrations. To check the bound, normalized exterior columns have lengths at least \(R\), since both a free cycle and a path below \(R\) are excluded. Tree edges shorter than \(R\) therefore have bounded momentum coefficients after multiplication by \(R\). The additional exterior quadratic form from the circuit is positive and bounded by a constant times \((r/R)^2\) in those variables. Its derivatives in \(r/R\) are bounded too. Thus inverse Gram matrices stay bounded, and where \(R<1\) a path realized at \(R\) retains a cost at least a constant times \(R^{-2}\), even when the loop length varies from zero to \(r\). Derivatives in \(r\) cost fixed inverse powers of \(R\), absorbed by this exponential. Long-edge momenta still carry their individual inverse lengths. At \(v_i=0\) for individual edges the original positive heat powers remain, since the normalized circuit covariance is bounded. Thus the Taylor remainder through degree two gains three powers of \(r\), with integrable exterior estimates as below. In the Taylor terms the radial integral to \(R\) gives \(R^{j'-2+2\epsilon}/(j'-2+2\epsilon)\). Only the degree-two pole survives and its numerator there has \(R^0=1\). This integrates over **all** exterior lengths, including those of trees shorter than the loop. The same reasoning works with a common finite upper length at least 1. It proves the required pole and regularity assertions without using a separate forest theorem.

For clarity, the large-length bound can be checked on **each** long suffix in a sector. If it has \(k>0\) lines, let \(b\) count components without a mark after deleting those lines, including isolated bulk vertices. The dimension of the projected flow space there is \(k-b\). There is one independent constraint per such component, by summing the divergences and solving the remaining equations on trees. Hence the exponent under length increase at \(D=4\) is at most
\[
                     2k-4(k-b)=4b-2k
\]
before counting vertex derivatives on long lines. This uses \(r^2\) per line, since each momentum on that line costs at least \(1/r\) in the normalized Gaussian. The latter bound follows from the same weighted flow columns, also for the shifted mean with the exponential retained. A scalar ghost line can be counted with its derivative at the vertex. If \(b=0\) the exponent is negative. For \(b=1\) a single long line cannot isolate bulk, since the nonzero graphs have no bridge. In the borderline case \(k=2\), the two external ends at the marked component land on quadratic marks when the isolated component uses both cubic vertices or the quartic. They give derivative savings. If the isolated component is one trivalent vertex, all three incident ends must be long, so two lines require a self-loop, zero by color. For \(b=2\) there are two isolated bulk trivalents. They need at least four long lines since some ends must reach marks. At equality the ends there are differentiated. The same argument for a bivalent bulk subtraction uses its two momentum powers. A mark subtraction alone has \(b=0\). This proves strict decay on every long suffix, still on a small complex circle about zero. It also covers a tadpole at the quartic.

For simultaneous short and long limits, split the ordered lengths at 1. Use the successive short ratios and the inverse long ratios, including the two ratios to 1. The normalized matrices above are smooth jointly, and short Taylor differentiation of the bounded factors cannot worsen a long power. For example the scaled momentum on a long edge is a row of the normalized matrix applied to the normalized Gaussian variables. Means from a short path have the exponential bound above. Integrating a short Taylor term uses \(\int_0^1 r^\lambda dr/r=1/\lambda\) by continuation. Subtract sufficiently many Taylor terms with integral remainder in each short ratio in turn. The strict long powers give integrable majorants uniformly on the circle for these operations and for any fixed number of shape derivatives. This proves convergence of the meromorphic expressions there as the upper cutoff goes to infinity. Cauchy's formula for Laurent coefficients now gives the same finite parts as the specified order of limits. No interchange for arbitrary off-shell words or for a general multiloop forest is required.


### Algebra allowed on bare graphs

**PROVED | Rules for the remainder of the calculation.** I give some detail on dimensional identities to specify in what sense a change of variables or a Ward calculation below is valid. There is no appeal to an infinite-dimensional measure in fractional dimension.

* The uncut rule above is Schwinger integration of inverse quadratic forms. A power \(a\) uses \(u^{a-1}/\Gamma(a)\). A numerator is generated by linear sources before the parameter integrations. Multiplication by a squared line momentum reduces its denominator power by one. For \(a=1\) this contracts the line, conserving the remaining momenta, including the delta if it joins insertion points. A free scaleless polynomial loop, or a tadpole with no scale, is zero. Unimodular routings, reversing a line, and Gaussian integration in stages are allowed. All traces on integrated indices have value \(D\).
* Here is a proof of these rules with continuation. For positive Schwinger parameters the square-completion identities follow by differentiating the Gaussian, with inverse matrix divided by two for a centered pair. The identities of contractions after common Gaussian scalar factors are polynomial in \(D\) and hold already in all sufficiently large integral dimensions. For the denominator rule use \(-\partial_u\) on the heat exponential. At zero the boundary is exactly the Gaussian with that edge contracted. If a whole momentum variable is freed from all damping there, it is an independent polynomial loop, handled by the scaleless rule. For the latter, integrate a radial power on the two sides of 1 by continuation, obtaining opposite numbers (also after differentiation). An undamped Fourier variable gives a delta or its derivative, as follows by pairing the heat approximation with a Gaussian. At infinity the boundary vanishes initially for sufficiently large real \(D\) for a variable line, or by the nonzero fixed momentum exponential. A line forced to zero into a bulk-only component is omitted by the one-leg color zero, before assigning a propagator to it.
* One way to justify doing this one parameter at a time is to split **the other** parameters at 1 and give their small and large halves separate auxiliary powers damping the corresponding ends. For sufficiently large damping all boundary operations just described for the chosen line are ordinary integrals, taking \(D\) large for its far end. The bounds are polynomial in other lengths and their inverses by the determinant argument. Near zero for a non-self line there is still a full-rank Gaussian on the remaining independent variables, unless a delta is being tested. Use the Gaussian test in that case. Continue the auxiliary powers back by ordered ratios as above. For fixed external momenta use the additional minimum quadratic cost of routing the fixed momenta. The same elimination gives a sum of squared residuals with the corresponding scale factors, with exponential damping for any forced large length. Equivalently complete squares successively on the nested flow spaces. A suffix unable to carry zero flow for given external momentum has a forced path cost by Cauchy–Schwarz on the cut. In all uses here the nonzero external scale can be fixed to one. A ratio giving an endpoint pole from integrated momenta has a nonconstant affine \(D\) exponent. A short tree with no free integration there has strictly positive length powers, and a long set of independent rank zero is forced or belongs to the scaleless/one-leg cases above. Thus at generic \(D\) the auxiliary powers can be set to zero. The same device permits integrating a bubble first. This proves the identities meromorphically, including for integrals produced by numerator cancellations. It avoids inferring equality of continued integrals just by agreement at integer dimensions.
* For a position test with two fixed points \(0,e\) and a third \(y\), one may first smear in \(y\) with polynomials times \(\exp(-\alpha |y|^2+\beta e\cdot y)\), \(\alpha>0\). This adds one Gaussian, or in momentum space damps the net momentum into that mark. The same argument works with this fixed extra scale and with contacts at either point. In particular a differentiated delta acts by the usual integration by parts. The resulting Ward identity can be tested with smooth compact axial functions, polynomials in \(y,e\) times \(f(s,u)\), \(s=e\cdot y,\ u=|y-se|^2\). To spell out the extension, Fourier invert a smooth compact function of \(s,|y|^2\) after multiplication by \(\exp(|y|^2)\), taking \(\alpha=1-i\tau,\ \beta=i\sigma\). Extend the scalar test smoothly across the boundary \(u=0\), with compact support, using here tests already smooth in \(s,|y|^2\). The continued Gaussian tests grow at most polynomially in \(\sigma,\tau\) on a sufficiently small pole-free circle. In fact integrating out the graph with \(y\) fixed leaves a polynomial times a Gaussian in \(y\) with real quadratic coefficient \(a\ge0\), center on the axis (minimization of a quadratic form). The last integral replaces \(1+a\) by \(1+a-i\tau\). Its inverse is bounded by \((1+a)^{-1}\), and the pure imaginary phase cannot increase the real Gaussian maximum after completion. Its prefactor relative to the real test is bounded by a power of \(1+|\tau|\). Derivatives in sector ratios for the endpoint Taylor subtractions obey the same polynomial bound. More explicitly, normalize the last variable by its real Gaussian width and center. Its mean lies between the two fixed points by the scalar network maximum principle (each free vertex is a positive weighted mean of its neighbors, with a tether to zero for the test). The width and mean are bounded ratios of minors, smooth in the ordered length ratios after factoring dominant monomials, by elimination with that tether at scale 1. The extra imaginary quadratic and linear coefficients in this variable and each fixed number of their ratio derivatives cost only polynomials in \(\sigma,\tau\). The remaining real exponential for the fixed points absorbs inverse powers on paths joining them. This is also a proof by first pinning the test point with a unit Gaussian and using the preceding column argument with the extra edge. Fourier inversion now converges against the rapidly decreasing transform. On a separated shell the resulting integral is just the ordinary continued angular integral, with transverse radial weight
\[
 \frac{\pi^{(D-1)/2}}{\Gamma((D-1)/2)}\,u^{(D-3)/2}\,ds\,du.
\]
This last assertion follows at positive lengths by the one-variable Gaussian integral with this weight, then by continuation (or the same cutoff Taylor subtractions). For tests supported off collisions the contact distributions have zero pairing. In particular the limit of a regular integrand on the compact shell is the four-dimensional integral. For a two-point function one may instead do the last inverse Fourier Gaussian integral in \(D\) dimensions. The same proof by Schwinger parameters gives this transform, up to terms at coincidence, including after differentiation. 


## 4. Which one-loop insertion survives?

**PROVED | Open two-leg lemma.** For the order-two one-mark counterterm on \(O_{ab,cd}\), join both external legs to differentiated free curvatures at other points, with the remaining endpoints distinct from the counterterm. Its pole tensor, in this use, can be represented by a linear combination of two undifferentiated *linearized* curvatures, with invariant color contraction and delta tensors. The statement holds before doing any traces of the four open indices, and with the remaining propagators still continued. In particular one needs more than a list of gauge-invariant polynomials at dimension four. Here is a proof of why that list applies to this use.

Use the local polynomial of the pole in two external potentials \(A\), temporarily classical variables. Compute it in the ordinary linear gauge \(L A=\partial\cdot A\) with parameter \(\xi>0\), and take \(\xi\to0\). Each internal free gauge propagator is \((\delta-(1-\xi)qq^t/q^2)/q^2\). The answer is polynomial in \(\xi\) at fixed order. Put \(I=\int F^2/4\), \(Y=I''(A)\), \(R_A\lambda=\partial\lambda+x[A,\lambda]\) and
\[
         G=(Y+L^t L/\xi)^{-1},\qquad B=(L R_A)^{-1}.
\]
All inverses here are finite formal expansions about their free symbols to the order in use. A superscript \(t\) includes integration by parts. With a test source for the mark if desired, the one-loop 1PI insertion before taking the pole is
\[
                      \frac12\,\mathrm{Tr}\big(O''(A)G\big).       \tag{14}
\]
Indeed there are exactly two circuit legs at each vertex, with every other leg external. Expanding the inverse lists the bulk vertices in order from the mark, the minus signs are from the weight, and the two orientations give the half including the self-pair case. This is also obtained by differentiating the quadratic fluctuation determinant once in the source. No ghost cycle can pass through \(O\) on a purely gauge external word. This proof uses the one-loop **1PI** pole only. Self-energy on an external line is counted separately.

Here is a direct variation test on (14). Under \(\delta A=R_A\lambda\) the two Hessians \(Y,O''\) transform by the same orthogonal conjugation, since a gauge transformation on the potential is affine, the invariant functionals being unchanged. Conjugate it out of the trace. The only variation is \(L\mapsto L+\delta L\), where the term proportional to \([L\,\cdot,\lambda]\) cancels in \(L^tL\). The rest is
\[
          M\,a=x[a_\mu,\partial_\mu\lambda].
\]
Thus the variation is \(-\mathrm{Tr}(O''G L^t M G)/\xi\), the two transpose terms being equal. Cyclic relabeling here is a rerouting of the circuit with all external momenta retained. The two exact classical identities, for \(J=I,O\), are
\[
 J''(a,R_A\phi)=-x J'([a,\phi]),\qquad
 G L^t/\xi=R_A B-G\, Y R_A B.                                   \tag{15}
\]
The first follows by differentiating \(J'R_A=0\), the second by multiplying the inverse. They are polynomial or inverse-line identities, so §3 applies.

Take the term \(x^2 A\lambda\) in the variation. In the last term in (15) the factor \(Y R_A\) supplies \(x I'_0(A)\) up to the indicated bracket and sign. It vanishes on an external solution of the free Maxwell equation. More precisely the pole from this term is local with this external factor or its derivatives. This can be seen by expanding the large circuit momentum in the external ones. For a single circuit, after retaining the overall inverse fourth power in four dimensions the remainder has no UV pole. One can split at a large radius, number all propagator shifts and Taylor expand the high part. Integrals on the unit sphere are Gaussian pair moments divided by their radial moments, so their coefficients use metric contractions, regular at \(D=4\). The bounded part for generic nonexceptional shifts has no pole from a simple propagator. Equivalently use just the short heat end for the pole. In this term the two gauge inverses and one scalar inverse have distinct shifts for generic momenta. The longitudinal numerator in a gauge inverse has the same degree bound as the transverse one. This explains locality even in the representation (15). There is no inverse on an external leg.

In the first term \(O'' R_A B\), (15) gives \(x O'_0(A)\) acting on a bracket at one point, with \(M\) supplying the other \(x\). In that bracket the loop is just a free \(G\) and a free \(B\) from the common point to the insertion of \(\partial\lambda\). It is logarithmic **before** \(O'_0\) acts. Its pole is therefore a constant tensor on \(\partial\lambda\), with no external momentum dependence. The derivatives in \(O'_0\) act on the product, hence on its *total* outgoing momentum, also for a nonconstant mark source. The tensor is proportional to the identity on vector indices by the angular average, and on color by the two bracket contraction. The pole is consequently proportional to \(O'_0(A)[\partial\lambda]\), identically zero. This argument avoids dropping derivatives of the mark source by assuming zero momentum at it.

The order-zero loop in (14) is independent of \(A\), the order-one term linear in \(A\) is color zero. Thus the pole of the quadratic part has zero variation under addition of a free gradient in one argument when the other obeys \(I'_0(A)=0\). This tests exactly the two-leg coefficient. To see the external solutions in its stated use, a propagator ending in a remote linear curvature loses its longitudinal part even in the Landau gauge. It is a derivative of the scalar Green function with antisymmetric indices, coclosed and harmonic away from that end in the **continued** dimension. Equivalently \(q^2\) cancellation in the Maxwell operator leaves a contact there. At the mark subtract a gradient in each argument setting the value and the symmetric first derivative to zero, using a linear and a quadratic scalar polynomial centered there. Gradients preserve the Maxwell equation. Terms of derivative distribution \(0+2\) or \(2+0\) then vanish. The surviving \(1+1\) terms use only the two antisymmetric derivatives. This is an equality modulo free equations on the indicated legs.

There is a possible trap about dimension in this argument. In (15) a closed loop trace in the *residue* takes value four, while a derivative contracted into a remaining leg still uses \(D\). The variation proof used only free equations factored **before** doing the circuit contractions, and a scalar identity multiplying the free gradient. It proves the assertion in the open tensor calculus by keeping all external momentum and potential indices named in the angular moments, with closed internal traces evaluated at four. There is no use of an antisymmetrization identity specific to four independent vectors or of replacing a trace on an external leg by four. In the subsequent jet subtraction a gradient was unrestricted, so even the trace of its symmetric derivative need not be projected out in a specified dimension. In particular a factor \(D-4\) on a remaining equation-of-motion term has not been assumed harmless. The term vanishes at separation before the dimension limit. This proves the lemma also at \(\xi=0\).

**PROVED | Bulk pole.** On the two gauge slots the bulk counterterm is a color scalar times \(c q^2\delta_{ij}+c' q_i q_j\), with the pole factor suppressed, simply by degree two, rotations and color. The second term has zero contraction with the free curvatures. The first replaces the line by a constant times the original line. In a quotient with only bivalent marks there are as many lines as marks. Charge half the line correction to each end, hence one common correction per mark. Counterterms with ghost boundary do not occur against only these free marks. All statements include the Wick multiplicity. Distinguishing the inserted circuit and the quotient pairing is exactly distinguishing an insertion on a labeled line or at a named mark. Cutting the two open slots gives both orders, canceled by the \(2!\) in the quadratic vertex. Alternatively expand the Wick functional with the corresponding quadratic polynomial in its exponent or at the mark. Distributing labeled bulk vertices among the circuit and quotient cancels the binomial coefficient against the original factorial. This counts also when the two lines have the same endpoints.


## 5. The finite change from continuing the index sum

**PROVED.** First subtract with the two pairs of indices of each \(O\) **open**. Call the regular tensor so obtained \({\cal R}\), as in §2. The pole of each short circuit was subtracted at fixed open slots in §3, before any new trace. Consequently regularity holds as a delta-tensor expression also for the open mark indices. More explicitly the pole is the Taylor polynomial on the two external slots with coefficients obtained by the internal Gaussian pairings at \(D=4\). Subtract that very expression, with the slots still exposed, from its circuit. The quotient can trace any of its indices in \(D\). The subtracted circuit has no negative Laurent power before that operation. This supplies a regular extension for arbitrary named external axes. Restricting all names to the first four gives (W), since the loop prescription and the external polynomials agree term by term. Tracing the regular expression in \(D\) and then setting \(D=4\) therefore gives the fixed-axis sum in the raw prescription. This reasoning would fail for the unprepared graph.

After this open subtraction, contract the marks as \(P^D\) or as \(T^D\) against symmetric traceless tensors. Denote the latter choice by \(S^D\), including every off-diagonal. By §4 the traced local insertions are multiples of those same free marks. Indeed with two antisymmetric forms and deltas the scalar is their full contraction. On a symmetric traceless test the two uncontracted indices must come one from each form and the others must be joined. There is no orientation tensor. The multipliers can depend on \(D\) through new contractions, and are regular at four. In particular they are the same on the flux shell and at a curl slot. Write \(r_S(D),r_P(D)\) for them including the bulk allocation and subtraction sign, with \(1/\epsilon\) factored out. For a list with \(m\) stress and \(n-m\) scalar marks this proves
\[
 {\cal R}_2=\rho\,{\cal B}_2+
 \frac{m r_S(D)+(n-m)r_P(D)}{\epsilon}\,{\cal B}_0 .
 \tag{16}
\]
Here the notation on the left means contraction **after** open subtraction. The pole rule is the full polar part, not a subtraction of its first finite derivative. The \(1/\epsilon\) is simple because there is only one circuit to subtract. No values for the two multipliers have been assumed. For individual scalar marks \({\cal B}_2\) need not be regular. Formula (16) neither drops evanescent terms nor asserts a general change-of-scheme theorem.

### Bare gauge and translation identities

**PROVED for the bare rules of §3.** It is useful to give the change-of-gauge and translation arguments explicitly. All fields below are formal Wick variables. Introduce an auxiliary \(b\) and use the odd derivation
\[
 sA=R_A c,\quad sc=-x[c,c]/2,\quad s\bar c=b,\quad sb=0,\qquad
 \Psi=\int\bar c\cdot(LA-\xi b/2).
\]
Then \(s^2=0\) by the bracket Jacobi identity with odd coefficients. The action is \(I+s\Psi\). Completing the square in \(b\) (algebraic Gaussian, covariance \(-1/\xi\) for the shifted variable) gives \(+(LA)^2/(2\xi)+\partial\bar c\cdot R_A c\) in addition to \(I\). The linear transformation of \(A\) in \(sA\) and the ghost Jacobian have zero trace by antisymmetry of the structure constants. The gauge-invariant polynomials in use are \(s\)-closed.

For precision the integration-by-parts assertion used here is the following Wick identity. For any polynomial change \(h\) of the variables and any polynomial insertion \(X\), expand the interaction exponential, apply a free inverse covariance to a contraction of the variable in the free action derivative with a slot of \(h,X\) or the exponential. These exhaust the pairings, with the odd derivative sign from moving that slot next to the differentiated variable. They give respectively the superdivergence of \(h\), \(hX\) and minus the interaction derivative. In symbols,
\[
       \langle hX+(\mathrm{sdiv}\,h)X\rangle
         = \langle (h I_{\rm tot}) X\rangle
\]
with left actions and the change placed first, \(I_{\rm tot}=I+s\Psi\). One can multiply an odd change by an auxiliary odd constant and extract its coefficient. In each graph the inverse-covariance identity is ordinary matrix multiplication followed by the cancellation of a scalar denominator of §3. Local polynomial loops from a coincident Jacobian are scaleless. This proof is order by order on normalized Wick expectations, with vacuum components canceling, and uses no invariant functional integration measure. In the auxiliary formulation the mixed inverse also contracts by the block matrix identity before continuation. It follows that \(\langle sX\rangle=0\). Differentiating in \(\xi\) inserts an \(s\)-variation and its vacuum subtraction. It gives zero on these marks, whose ordinary propagator expression is polynomial in \(\xi\) at each order. Hence one can use Feynman gauge for the **bare** calculation and Landau gauge in (16). This does not change the counterterms in (16).

For the local translation change use the Lie derivative of the one-form \(A\) by \(v\) and of scalars \(c,\bar c,b\), so in components \(\delta A_i=v_j\partial_j A_i+\partial_i v_j A_j\). It commutes with \(s\), by the Leibniz rule and commutation of pullback with the exterior derivative. Its field Jacobian is a trace of a differential operator with polynomial loop momentum, zero by the preceding rule. The variation of \(s\Psi\) decouples. Since \(\delta F\) is the Lie derivative of a two-form, integrating the translation part of \(\delta I\) by parts gives
\[
               \delta I=-\int (\partial_a v_b)T^D_{ab}.
\]
Thus for \(v=e\) near 0, zero near \(e\), varying the two scalar marks gives the derivative at 0, with no variation of their indices there. Choose the radial cutoff version of PLAN's probe,
\[
 v_b=(D-1)^{-1}\partial_a[(y_a e_b-y_b e_a)\chi(|y|^2)],
\]
with support inside the specified half ball. It is divergence-free, constant where required, with symmetric gradient supported in a separated annulus. Write \(F_D\) for minus the integrated contraction with this gradient, \(V_D\) for the derivative on the pair. Tracelessness means only \(S^D\) is needed. Section 3 justifies precisely this smeared identity, including continuation of the angular measure and the two contact tests. It gives
\[
              F_D({\cal B}_j)=V_D({\cal B}_j),\qquad j=0,2.       \tag{17}
\]
Here \(\rho\) was stripped, so the bare variation has no extra loop weight. At \(D=4\) this is PLAN's flux on rotation-covariant tensor expressions because expanding the gradient into the rotated off-diagonals gives exactly the pullbacks in PLAN:307–321. Covariance of the limiting open expressions follows from their delta and position formulas. In particular no assumed continuous rotation law for a finite bare lattice frame is needed.

The same Ward identity on the pair of full \(T^D\)'s gives transversality at separation. The contact on varying the second stress consists of derivatives of its one-point functions and of expectations of local quadratic curvature contractions. They vanish as scaleless integrals (or are polynomial contacts if local Fourier extensions are used). One may use the unextended bare momentum Ward identity directly, with the Lie derivative of a plane wave as test and a nonzero external momentum. The cancellation of inverse lines then leaves only the same one-point terms. Thus for generic \(D\) the homogeneous bare nonlocal two-point tensor is transverse. The trace is \((D-4)F^2/4\) at each slot, an identity of the bare mark.


## 6. Matching without a numerical stress renormalization

**PROVED.** Apply (16) to \(F_D\) and \(V_D\) **before** evaluating at four. The common \(\rho\) and both scalar subtractions cancel by (17). The exact relation is
\[
      F_D({\cal R}_2)-V_D({\cal R}_2)
                    =\frac{r_S(D)}{\epsilon}V_D({\cal B}_0).
\]
The left side is regular by open subtraction and compact separation. The multiplier of \(r_S/\epsilon\) tends to \(96p\ne0\). Consequently \(r_S(4)=0\), but one is **not** entitled to set
\(s_*=\lim_{\epsilon\to0} r_S(D)/\epsilon\) to zero. Applying (16) to the two shears now proves regularity of their bare separated reading and
\[
    \boxed{\quad F_2-V_2=s_* V_0,\qquad
           U_2=U^{\rm bare}_2+2s_* U_0,\qquad
           \eta=U^{\rm bare}_2/U_0.\quad}                       \tag{18}
\]
In the last use take the same three physical curl pairs, differentiating in the four named directions, after using (16) with the indicated components. Differentiation is on compact subsets away from coincidence. In particular no derivative of a coupling or of a frame occurs. Restoring \(\rho^n\) gives no change at the regular limit, and \(\rho(0)=1\) also in the remaining bare pair. The compact Ward identity is important here even though the numerical graph computation below will use only two-point graphs.

**PROVED | Recovering the tensor from the summed answer.** For \(Q\ne0\) put \(\pi_{ab}=\delta_{ab}-Q_aQ_b/Q^2\). By symmetry and transversality the bare two-point tensor is a combination of
\[
 \pi_{ac}\pi_{bd}+\pi_{ad}\pi_{bc}-2\pi_{ab}\pi_{cd}/(D-1),
 \qquad \pi_{ab}\pi_{cd}.
\]
Indeed in the transverse space the metric pairings exhaust the rank-four invariants, also directly from the Gaussian rule. The double trace isolates the second coefficient, with multiplier \((D-1)^2\). The full contraction of the first structure is \((D-1)D-2\). Both multipliers are nonzero at four. At orders zero and two the double trace has no surviving nonlocal part at four. One proof uses (16) on \(P^D,P^D\), showing at most a simple separated pole, multiplied by \((D-4)^2\). In momentum variables an extra overall pole is possible, but at worst double in total. To see this, with \(Q^2=1\) the one-loop graph has just a radial UV pole, and at two loops a UV sector can have at most two independent loop closings. The one-loop proper subtraction leaves an overall radial pole, or use the scalar reductions in §7, which apply to \(F^2\) as well with other polynomial numerators. The homogeneous momentum powers are \((Q^2)^{2-\epsilon}\) and \((Q^2)^{2-2\epsilon}\). Thus any finite double-trace remainder multiplied back by the transverse tensors gives only a polynomial since the two denominators in \(\pi\pi\) are cleared by \((Q^2)^2\). The same holds for constant terms in the spin-two coefficient. No angular rational remainder survives as a nonlocal term. It follows that the **ratio of the logarithm coefficients** in twice the summed contraction multiplies the whole separated free spin-two tensor, provided the summed double pole vanishes as verified below. Derivatives and the minus sign of the Euclidean curl then multiply both readings alike. This passage keeps arbitrary spatial momentum through the projection. It does not read a curl from a zero-spatial-momentum correlation.


## 7. Independent graph calculation

**PROVED | Vertices, weights and routings.** I now compute the number in (18). This section is independent of the values in rows 2537–38. Use Feynman gauge for the bare diagrams. Work at external \(P_{\rm mom}=P'\), \(P'^2=1\). In this section \(P'\) always denotes momentum, never the scalar field. Put
\[
 M=P'-K,\quad N=P'-L,\quad R=K-L,\quad
 A=K^2,\quad B=M^2,\quad C=L^2,\quad H=N^2,\quad E=R^2 .
\]
The letter \(H\) in this calculation is just a denominator, written f in Lean and D in the scratch Python monomials. The dimension is always \(D\) in the proof. Suppress \(D_g\) at leading order and \(D_gC_A\) at order two. All momenta in the following vertex formulas are directed out along a chosen orientation, with opposite signs at joined ends (equivalently use the opposite convention everywhere).

Represent the two polarizations by symmetric \(h,j\), paired by the rule
\[
 h_{ab} j_{cd}\rightsquigarrow
 \delta_{ac}\delta_{bd}+\delta_{ad}\delta_{bc}+(D/8-1)\delta_{ab}\delta_{cd}.
 \tag{19}
\]
This follows by expanding twice the norm contraction of \(-F_{ai}F_{bi}+\delta_{ab}F^2/4\), with (19) acting on the \(-FF\) pieces. Write \(a,b,c\) for vector polarizations on lines. A repeated line sums over a full vector basis. Juxtaposition within parentheses means scalar product, and \(phq\) means \(p^t hq\). Define
\[
\begin{split}
 L_h(a,b;p,q)&=(ab)(phq)-(aq)(phb)-(pb)(ahq)+(pq)(ahb),\\
 b_3(a,b,c;p,q,r)&=(ab)(c,q-p)+(bc)(a,r-q)+(ca)(b,p-r),\\
 t_h(a,b,c;p,q,r)&=L_h(a,c;p,b)+L_h(b,a;q,c)+L_h(c,b;r,a).
\end{split}
\]
The stress quadratic vertex is \(2L_h\), its trivalent vertex \(-2i t_h\) times \(x f^{123}\). Indeed they come from contracting \(ip\wedge a\) against \(iq\wedge b\) and against \(b\wedge c\) respectively, including both assignments. The cubic log weight is \(-i b_3\) times \(x f^{123}\), by summing the three differentiated slots in \(-\partial_i A_j\cdot[A_i,A_j]\). For the bulk quartic, group the differentiated commutators into the three partitions of four slots in pairs. The \(2!\) exchanges of pairs and the two antisymmetrizations convert \(-[A,A]^2/4\) to minus the sum of bracket products times the corresponding difference of metric pairings. With the first stress joining slots 0,2 and the second 1,3, the pairing \(02|13\) vanishes by color. The other two give minus
\[
 Q_4=2(02)(13)-(03)(12)-(01)(23)
\]
after suppressing the color factor. Here \((02)\) means the metric on polarizations 0 and 2. Both trivalent orientations in each product below use the same ordering of the three colors. Thus the remaining structure tensors contract to the positive \(\sum_{ab}\|[E_a,E_b]\|^2\). Changing their order changes the Lorentz sign with the color sign.

Here is a complete contraction recipe. Use the integers 0 to 4 as polarization names only. Set
\[
 X_0=L_h(0,2;K,M),\quad X_1=L_j(1,3;L,N),\quad
 Z_h=t_h(0,1,2;L,R,M).
\]
Brackets below sum repeated polarizations and use (19). The free integrand is \(2T/(AB)\), \(T=[X_0 L_j(0,2;K,M)]\). Apart from self-energy, the order-two integrand is the sum
\[
\begin{array}{ll}
 \displaystyle \frac{2}{ABCHE}
 [X_0 X_1 b_3(0,1,4;-K,L,R)b_3(2,3,4;M,-N,R)] & (X)\\[3pt]
 \displaystyle -\frac{1}{ABCH}[X_0 X_1 Q_4] & (Q)\\[3pt]
 \displaystyle -\frac{4}{ABCE}[Z_h b_3(0,1,3;L,R,-K)L_j(2,3;M,-K)] & (M')\\[3pt]
 \displaystyle \frac{2}{3BCE}[Z_h Z_j] & (Z).
\end{array}                                                       \tag{20}
\]
In the last line \(Z_j\) uses the same momenta and polarizations as \(Z_h\). Signs incorporate reversing the momenta of the second trivalent when appropriate.

For completeness, the free two parallel edges give \(2^2/2!\). With two bulk cubics the two bivalent marks sit on different paths (X) or on one path (self-energy). In X exchanging the bulk vertices divides by two. The right cubic has outgoing momenta \((-M,N,-R)\), so the two factors of \(-i\) and the reversal give plus. In Q the two double edges give \(1/(2!2!)\). For \(M'\) either mark can be the trivalent and two lines run directly between the trivalents. These factors cancel. The quadratic mark actually has \((-M,-K)\) on slots 2,3, giving a minus relative to the displayed \(L_j\). The bulk has \((-L,-R,K)\), giving a plus after multiplying the two imaginary factors. In Z the three parallel lines divide by \(3!\). With a quartic mark, or a bulk quartic and both other marks on one circuit, a self-loop is scaleless. These exhaust the circuit classification of §3. A ghost loop needs both bulk vertices and can only enter the self-energy.

**PROVED | Self-energy and a sign test.** Put \(k+l+q=0\) at a cubic with external polarization on \(q\). In a bubble numerator one may set \(k^2=l^2=0\), meaning reduction modulo terms canceling a denominator and giving a scaleless integral. The vector trace of two \(b_3\)'s is
\[
 (D-1)\{(k-l)^2+(l-q)^2+(q-k)^2\}=3(D-1)q^2
\]
after reduction, since the three difference vectors sum to zero. Its symmetry factor is \(1/2\). The ghost contributes \(+k_i l_j\) up to transposition. With outgoing antighost momenta \(k,-l\) the derivative factors give plus, and the negative color interchange cancels the odd cycle sign. Its trace is \(q^2/2\). As a separate sign test, contracting the cubic on the external momentum gives \((k^2-l^2)\delta_{ab}+l_a l_b-k_a k_b\). Its squared contraction divided by two reduces to \(-(k\cdot l)^2\), canceled by the ghost \( (q\cdot k)(q\cdot l)\). Thus the bubble is transverse and its dimensionless multiplier is
\[
                   \Pi=\frac{3D-2}{2(D-1)}.
\]
The self-energy may sit on either free line. The longitudinal projector is annihilated by \(L_h\). Its contribution after one integration is \(4\Pi\, T\,G(1,1)/(A^{1+\epsilon}B)\) in the loop units below, taking \(K\) on the corrected line. The factor \(q^2\) above has canceled one propagator. These steps also test the choice of the derivative in the odd contraction.


### The numerator certificate

**PROVED with finite identities CHECKED by Lean 4.36.0.** Put (20) over \(ABCHE\), with numerator \({\cal N}\). It has degree at most three in the five squared momenta when \(P'^2=1\). The term with no cancellation is UV and IR finite at \(D=4\). With one momentum large and the other bounded there are three large denominators, with both large the overall degree is \(8-10<0\), and with bounded difference there are four large denominators. Near \(K,L=0\) or \(P'\) together there are at most three small denominators in eight variables, and an individual diagonal singularity has degree two in four. These statements can also be integrated by splitting the two distances and their difference into ordered shells. For example on a nested short pair with smaller radius \(r\) and larger \(s\) the worst powers per logarithmic shell are \(r^2 s^0\), summable first in \(r\). The strict bounds persist in a neighborhood. This term cannot contribute a logarithm.

After canceling \(E\), any further distinct denominator canceled gives a scaleless integral. After canceling two distinct outer denominators, only opposite choices \(AH,BC\) can survive. Cancellation in the same loop leaves a single shifted denominator there, and cancellation on the same side leaves no scale after a common shift. Polynomials in a loop momentum do not restore a scale in such a subintegration. Thus only restrictions to \((A,H),(B,C),E\) with the other variables zero are needed. Collect equal integrals by \(K\leftrightarrow L\) and \((K,L)\leftrightarrow(P'-K,P'-L)\). The full orbit sum for a monomial, excluding the constant, is the following. The columns are value and coefficient of \(\epsilon\), **before** integration.

|representative|value|linear|
|---|---:|---:|
|\(A\)|12|−30|
|\(A^2\)|−8|20|
|\(AH\)|22|−53|
|\(A^2H\)|−22|89|
|\(E\)|−31/2|101/4|
|\(E^2\)|−19|69/2|
|\(E^3\)|−4|8|

Also \(T|_{B=0}=t_0(1-A)^2,\ t_0=(64-56D+12D^2)/32=1-5\epsilon/2+O(\epsilon^2)\). In the free bubble one can further set \(A=0\).

Here is how to audit the finite calculation in [Tensor.lean](ym4d-J-2539/Tensor.lean). Each term is a list of metric edges between index pins or momenta. Gluing a repeated dummy pin substitutes its neighbor. A loop of a single pin contributes \(D\). With two momenta it returns twice the dot, using the Gram matrix of \(P',K,L\), for example \(2K\cdot L=A+C-E\). Thus the number of factors of two is the number of pairs of momentum endpoints, independent of the path of contraction. The polarization rule is \(8\) times (19). The fuel of 12 bounds the longest list, two quadratic vertices, two cubic bulk vertices and the two polarization edges. The graph weights on these scaled answers for \(192{\cal N}\) are \(6,-6E,-24H,8AH\), respectively. The check on the \(E\) axis includes X and Q. The two opposite faces check X and the only remaining additions there, \(M'\) and Z on \(A,H\). The base graph has scale 32. The file gives the integer polynomials for all these restrictions, including their constant terms. For instance with \(c=64-56D+12D^2\), the scaled X contraction on either opposite face with coordinates \(a,f\) is
\[
 c[-4+6(a+f)-2(a^2+f^2)]+(-1920+944D-128D^2)af
       +(1344-472D+40D^2)af(a+f).
\]
The additional contribution on \(A,H\) to \(192{\cal N}\) is
\[
 -24H[192-168D+36D^2+(-224+252D-72D^2)A+(32-84D+36D^2)A^2]
 +8AH(-64+104D-40D^2).
\]
The kernel's polynomial for the central axis is entered as central. The independent regrouping in [Residue.lean](ym4d-J-2539/Residue.lean) takes the four copies of a single outer power in X, two copies of the mixed square-free pair and four of its cubic, then just the indicated extra terms once.

The integer checks use Kronecker substitution to certify polynomial identities. Put \(b=2^{64}\), use \(a=b,f=b^4,D=b^{16}\) (on the central axis use \(E=b\)). Exponents \(i+4j+16l\) are distinct for \(0\le i,j\le3\) and arbitrary \(l\ge0\). Every coefficient of the difference is strictly smaller in absolute value than \(b\). Indeed each vertex product has at most 650 summands (at most \(4\cdot4\cdot3\cdot3\cdot3\) for X, \(12\cdot12\cdot3\) for Z or \(12\cdot3\cdot4\cdot3\) for \(M'\)). Each doubled dot has coefficient norm at most 144 since the momentum vectors have three coordinates bounded by two, and each doubled Gram entry has norm at most four. There are at most three dots. The polarization coefficient and any quartic multiplicity cost at most 25 in the product (at most \(2\cdot9\)). The largest outside weight is 24. The bound in theorem coding allows six groups and another factor two, also covering the displayed small right sides. Taking the least differing digit modulo \(b\) proves polynomial equality. No floating arithmetic or compiled decision procedure is used for these identities.


### Scalar integrals and the first logarithm

**PROVED.** Factor out \((4\pi)^{-D/2} e^{-\gamma_E\epsilon}\) per loop. In those units a bubble of external squared momentum \(p^2\) and powers \(a,b\) gives \((p^2)^{D/2-a-b}G(a,b)\), where
\[
 G(a,b)= e^{\gamma_E\epsilon}
 \frac{\Gamma(a+b-D/2)\Gamma(D/2-a)\Gamma(D/2-b)}
      {\Gamma(a)\Gamma(b)\Gamma(D-a-b)} .
\]
Indeed take the two heat times to be \(vt,v(1-t)\), integrate the shifted Gaussian, then the \(v\) power with exponential \(\exp(-vt(1-t)p^2)\) and the remaining beta density. The convergence region \(a,b<D/2<a+b\) for positive parameters suffices, then continue. Put \(G=G(1,1)\) and \(I_n=G G(1,1+\epsilon-n)\). From \(\Gamma(1+y)=1-\gamma_E y+O(y^2)\) and the shift recursion,
\[
 G=1/\epsilon+2+O(\epsilon),\quad
 G(1,1+\epsilon)=1/(2\epsilon)+3/2+O(\epsilon),\quad
 I_1/I_0=-\epsilon/(2-3\epsilon),\quad I_2/I_1=1/3 .
\]
For the second bubble the gamma factors above the bar are \(\Gamma(2\epsilon),\Gamma(1-\epsilon),\Gamma(1-2\epsilon)\), those below apart from unity are \(\Gamma(1+\epsilon),\Gamma(2-3\epsilon)\). The shift ratios follow by decreasing \(b\) by one, multiplying by \((D/2-b)(b-1)/[(b-D/2)(D-1-b)]\) at \(a=1\).

Here are the integral weights of the rows of the table, with the indicated common denominator understood. They are in the same order as the table:
\[
 I_0,\qquad (I_0-I_1)/2,\qquad I_1,\qquad I_2,\qquad
 G^2,\qquad -G^2/2,\qquad G^2D/[4(D-1)].                       \tag{21}
\]
To verify them, cancel \(A\), put \(u=P'-K\), and integrate the \(B,E\) bubble of momentum \(N\). Its mean is \(N/2\) by exchange. In a numerator \(A=(P'-u)^2\) the \(u^2\) term cancels a denominator and vanishes. Thus the mean of \(A\) is \(1-P'\cdot N=(1+C-H)/2\), where \(C\) again cancels to a scaleless integral. The remaining powers are \(1/(C H^{1+\epsilon})\). For \(AH\) or \(A^2H\) use the same reduction, now with an extra \(H\). In the second case it gives \((I_1-I_2)/2=I_2\). For the central rows the two identical bubbles are independent. The surviving numerator is \(E=-2K\cdot L\), since squares cancel. Each vector has mean \(P'/2\), and the second moment divided by the scalar bubble is
\[
 \frac{P'P'^t}{4}-
 \frac{1-P'P'^t}{4(D-1)}.
\]
Its trace vanishes by cancellation and its longitudinal component is \(1/4\) by \(2P'\cdot K=1+A-B\), determining it. This proves the sign of the linear moment and gives the last entry of (21) by contraction. For the self-energy \(B\) still cancels, leaving \(4\Pi t_0(I_0-2I_1+I_2)\).

**CHECKED and PROVED arithmetic.** [Residue.lean](ym4d-J-2539/Residue.lean) multiplies the two-term series after extraction of the possible double pole. The residue pairs \((\epsilon^{-2},\epsilon^{-1})\) are

|terms|double|simple|
|---|---:|---:|
|central|−22/3|−170/9|
|single outer|4|9|
|opposite pair|0|−11/3|
|self-energy|10/3|34/3|
|sum|0|−20/9|

This is a calculation of the ordinary graph value. The vanishing double pole is an internal test. To restore momentum dependence, put \(Q^2=P'^2\). With the free factor \(D_g/(4\pi)^2\) and the order-two factor \(D_g C_A/(4\pi)^4\) respectively, the polar terms, apart from analytic unit factors equal to one at zero, are
\[
           2(Q^2)^{2-\epsilon}/\epsilon,\qquad
           -20(Q^2)^{2-2\epsilon}/(9\epsilon).
\]
Thus the ratio of the separated order-two coefficient to the free coefficient, including the relative loop and color factors, is
\[
               \frac{-20}{9}\frac{C_A}{(4\pi)^2}
                          =-\frac{5 C_A}{36\pi^2}.              \tag{22}
\]
In particular the factor two from the second exponent is needed. Changing the reference in \(\log Q^2\) adds only a polynomial after tensor reconstruction. This result agrees with the vacuum direction and magnitude in [Schröder et al., (4.9)–(4.10)](https://arxiv.org/pdf/1109.6548#page=9) after matching the product of squared coupling and adjoint Casimir. I used the bracket of the actual measured color frame in (20). No conversion of a numerical \(N_c\) into that Casimir without its metric has been made.


## 8. The physical sign and what it buys

**PROVED under §1.** Equations (18) and (22) give \(\eta=-5C_A/(36\pi^2)\). Thus \(144p\eta=-20D_g C_A/\pi^6\), yielding (J). This uses the same positive \(C_A\) in the two bracket contraction and \(b_0=11C_A/(48\pi^2)\). The result holds for every simple group **with the stipulated matched witness and the common label hypotheses**. It does not infer existence for another group or another global form from SU(2).

For that one physical phase, write \(L=\log(1/t)\) in fixed units, \(h=\log 2\), and \(d_*=10h\). By PLAN (8),(9) with the matched shape error (N/PerturbativeMatching/Correlations.lean:39–55, Measurement.lean:18–34 in the same directory, N/../FormalConversion.lean:13–20,38–64,79–86),
\[
 \frac{Y(t)}{Y_0}
  =1-\frac{5C_A}{36\pi^2}\,g_t^2+O(g_t^3)
  =1-\frac{10}{33L}+o(L^{-1}).
\]
For the difference at scale two, subtracting these two little-oh estimates would not suffice. Use the separate limits in the confirmed PLAN (10)–(11), PLAN:402–435, 0:113,351–353. They use shape derivatives with the frame fixed, and tail integration. For \(a=10/33\) they imply
\[
 \begin{split}
 d(t)-d_*&=ah/L^2+o(L^{-2}),\\
 t d'(t)&=2ah/L^3+o(L^{-3}),\\
 d(2t)-d(t)&=2ah^2/L^3+o(L^{-3}).
 \end{split}
\]
For example there is a physical \(\tau>0\) such that simultaneously for **every** \(0<t<\tau\),
\[
 \boxed{\;\frac{Y(2t)}{Y(t)}\le\exp[-ah/(2L^2)]<1,\qquad
      t d'(t)\ge ah/L^3,\qquad d(2t)-d(t)\ge ah^2/L^3.\;}
\]
Indeed take each scaled error smaller than half its positive limit, intersect the three eventual intervals and use \(Y(2t)/Y(t)=\exp[-(d-d_*)]\). This bounds the errors strictly below the changes asserted by the leading terms. It is an existence bound, with no numerical onset time or uniformity over witnesses. For \(t<\tau/2\) the log ratio increases strictly throughout the subsequent interval \([t,2t]\). A fixed change of time unit translates \(L\) by a constant, leaving these leading coefficients intact. No particular volume or intermediate length was picked.

**PROVED scope, ARGUED use.** This supplies the entry consumed by PLAN §1.2, lines 54–66, and gives short-time growth on the same witness. It supplies no rule for late visits to any strip. The equivalence in play on the actual class is (13) in both directions with \(a>0\) by PLAN (9). Equation (18) proves equality of the normalized coefficients, hence either sign test implies the other. The signed asymptotic implies at least one entry. I make no claim that a single entry by itself recovers a sign at order two, or of any strict weakening on this class. No unpaid replacement for J is being proposed. Upstream, construction and identification of the matched witness and the named Wick premises remain imports. Downstream the first unpaid step in the proposed order is H (the summable overlap cost). M still needs escape from bounded attenuation or the finite crossing with H. Neither is proved by the ultraviolet estimate. No conclusion on a gap or on a band endpoint. This is an author result awaiting a non-author check.


## 9. Verification record

**CHECKED by this author.** All files I created or changed are this answer and the contents of [ym4d-J-2539](ym4d-J-2539/). The staged record and release are untouched. No remote write, account, payment, commit, push or dispatch. The two downloaded public PDFs are data only. No Lean replay of the base, no evaluation of the continuum limit from a finite simulation, and no independent reviewer in this session. The first process-priority query failed as noted above. A text-edit attempt with a mismatched context failed and the introduction was reapplied separately. The first wording pass found two unmatched strings and made no changes until those text selections were corrected. No failed kernel job or numerical control.

**CHECKED | Reproduction.** From the support folder run the two jobs separately with [job.zsh](ym4d-J-2539/job.zsh), which checks the free percentage before each invocation. Commands used for the final versions were

~~~sh
zsh job.zsh Tensor.lean tensor
zsh job.zsh Residue.lean res2
~~~

The wrapper uses the requested invocation

~~~sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 "$file"
~~~

Both exit statuses were zero. The version query confirmed 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. The two final preflight logs [tensor.pre](ym4d-J-2539/tensor.pre) and [res2.pre](ym4d-J-2539/res2.pre) both reported 68% free and respectively recorded SHA-256

~~~text
fffa1f33611908a191bbd9c379a6be65254aad8be2970c785b562ad385e43725  Tensor.lean
eb5dc0ba2bfa616a7a727251e8eba8d4b8caed1a867b382943d95f8e1fff9c57  Residue.lean
~~~

The kernel checks contractions encoded in (19)–(20), polynomial evaluations, rational and ring identities, the pole sum, normalization arithmetic and unit cancellation. The proofs that these are the graphs, that the integer encoding suffices, that the integrals and dimensional identities are legitimate and that the measured result follows are written mathematics. The kernel has no theorem asserting a field-theory identification, inequality at positive time or existence. Scratch [graphs.py](ym4d-J-2539/graphs.py) and [residue.py](ym4d-J-2539/residue.py), [graphs.log](ym4d-J-2539/graphs.log) and [residue.log](ym4d-J-2539/residue.log) developed the coefficient table by sparse expansion. They are outside the proof. Python used inherited positive niceness and both thread variables set to one, with peak resident bytes in each log. The agreement with the published shear calculation concerns (22). Neither that agreement nor the scratch implementation checks (18).

**CHECKED | Verbatim final axiom outputs.** [tensor.log](ym4d-J-2539/tensor.log) followed by [res2.log](ym4d-J-2539/res2.log).


~~~text
'Curl2539.treeD' depends on axioms: [propext]
'Curl2539.crossedAD' depends on axioms: [propext]
'Curl2539.crossedBC' depends on axioms: [propext]
'Curl2539.centralFace' depends on axioms: [propext]
'Curl2539.lastFace' depends on axioms: [propext]
'Curl2539.coding' does not depend on any axioms
~~~

~~~text
'Ward2539.counting' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.traces' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.longitudinal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.angle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.gamma' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.dimensions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.regroup' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.poles' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.conversion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.units' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**CHECKED | Verbatim preliminary outputs.** The short Tensor test [test1.log](ym4d-J-2539/test1.log) and initial residue pass [res1.log](ym4d-J-2539/res1.log) preceded the complete versions above. The latter was expanded to check more of the trace and longitudinal arithmetic.

~~~text
'Curl2539.treeD' depends on axioms: [propext]
'Curl2539.crossedAD' depends on axioms: [propext]
~~~

~~~text
'Ward2539.counting' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.traces' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.angle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.gamma' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.regroup' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.poles' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.conversion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ward2539.units' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**CHECKED | Delivery.** [audit.py](ym4d-J-2539/audit.py) checks the links, kernel source hashes, memory gates, axiom output and math delimiters. Its first run [audit.log](ym4d-J-2539/audit.log) miscounted the three array row spacings in (20) as display openings. Excluding an already escaped backslash fixed the test. See [audit2.log](ym4d-J-2539/audit2.log) for the corrected check and [audit3.log](ym4d-J-2539/audit3.log) for the final file hash.

RESULT: PROVED in writing conditional on the fixed November witness, Wick and label premises and checked PLAN inputs, pending non-author review, the shift cancellation (18), the ordinary graph value (22), \(2U_2+3(V_2-F_2)=-20D_gC_A/\pi^6\), \(a=10/33\), strict \(Y(2t)<Y(t)\) and strictly increasing \(d\) for all sufficiently short positive physical times. Lean 4.36.0 checked finite calculations only. No effective onset, late-time estimate or gap obtained. First unproved step downstream is H, then M. The base and existence remain unverified imports.

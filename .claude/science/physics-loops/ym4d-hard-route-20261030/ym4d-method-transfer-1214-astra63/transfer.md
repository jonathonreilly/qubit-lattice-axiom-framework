OpenAI gpt-6.3-astra | reasoning effort persistent (Codex persistent mode), as launched per row 2463 brief | not an audit

# What survives the change to four-dimensional Yang–Mills · FINISH 2463

## What the argument would have to deliver

**CITED.** [Jaffe and Witten, *Quantum Yang–Mills Theory*](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), pp. 5–6, 11–12, especially §4 and both footnotes. Local copy SHA-256 `3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09`. Page extracts in `scratch/pdf-J/`, lines 21–51 of 005, 9–27 and 43–51 of 006, 23–33 of 011, 6–17 and 50–52 of 012. I use LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`. See `GOAL.md` 10–24 and `library/cmtev-contract-r8.md` 38–59, 63–115. B, E, S, A and the older paper codes refer to the unrefereed manuscripts and line convention in [the reading](reading.md).

**CITED.** For each compact simple gauge group, obtain a nontrivial pure theory on \(\mathbb R^4\). The lane reads this as compact connected with simple Lie algebra, including central quotients. In **one phase**, establish the full axioms or a reconstruction implying them, the joint renormalized local curvature and covariant derivative fields, and short-distance agreement, including the stress tensor and operator product expansion. The lane’s positive test uses every finite perturbative order. This order convention and the group interpretation come from the lane, as qualified in `GOAL.md` 24. Demand \(0<\inf(\sigma(H)\cap(0,\infty))<\infty\) for time translations on the entire physical Hilbert space. In particular there must be positive spectrum. No isolated particle pole, all-group common gap or confinement theorem is required. A cutoff bound needs passage to this theory. A subsequence is enough if the resulting theory has all the properties.

**CHECKED by this reader** denotes a source or bookkeeping check, never a second-provider check of the mathematics. **PROVED** denotes a written proof here, possibly under displayed assumptions. **ARGUED** and **GUESSED** mark judgments and unproved proposals. No adverse decision on any lane route is requested.


**CITED.** To keep a definite test, I use the Sussman–Alpöge family, abbreviated SA, for the new argument below. See §S1b, S9, S13–S16 of `library/cmtev-skeleton-r1.md` 89–110. On a periodic four-dimensional lattice use one face weight \(\exp[-\beta(1-\operatorname{Re}\operatorname{tr}U_p/2)]\) per geometric plaquette of \(SU(2)\), product probability Haar on links and the **unnormalized** integral \(Z\). Write \(Z(D^4)\) for a cube. Choose the construction data together as specified below, then \(g_0\) and one integer \(r\ge1\), before the cutoff \(k\). Put \(N=L^k,\ a=1/N,\ D=rN,\ \beta=\mathrm{betaAt}(L,M,k,g_0)\). An open sufficient input for the selected scalar hierarchy is
\[
  \Phi_2(D)=16\log Z(D^4)-\log Z((2D)^4)\le 1/100
  \qquad\text{for infinitely many } k.                                  \tag{1}
\]
For the transfer \(T_C\) with spatial box \(C\), top eigenvalue \(\lambda_C\), the one-cube bound
\[
   \theta(D;(2D)^3)=\operatorname{Tr}(T_{(2D)^3}/\lambda_{(2D)^3})^D-1
          \ \le\ 1/200                                                     \tag{2}
\]
suffices for (1) with \(r\) doubled. See `library/cmtew-crux-fable-5-2.md` 51–96, 158–178. All multiplicities, momenta and electric sectors are included.

**CITED.** The October route of S1a has a different order of choices. Fix a witness and refinement, one \(r>0\), then cofinally many refined periods and arbitrarily fine jointly good meshes at each. Seek (1) at a \(D\ge3\) no larger than the minimum of \(r/a_N\) and the permitted period in mesh units at that coupling. That route has a consumer for the selected mixed fields, subject to its own construction and transfer inputs. An SA result alone leaves the field and phase bridge open. See the same skeleton 90–105, 114–116. The direct alternative S1f needs a common \(q<1\) at some physical time \(\tau>0\) on a dense linear domain in the full \(\Omega^\perp\) of one nontrivial phase.

## From simultaneous tests to an actual momentum bound

**ARGUED.** My most useful transfer came from a conjunction. In S a constraint must survive many readings of one object, with the choice of test allowed to follow the object. In B changing the cover rotates which apparently very cheap local exception has to pay. In A one retains the whole family of frequencies in a comparison before estimating a critical error. Here there are already two exact readings of the same partition function. The move is to enlarge the tests **as the cutoff changes**, glue their discrete data on each separated part of the spectrum and use the second reading to contradict any escaping frequency. The algebra that makes this work here is different from all three papers. It uses ordinary rational shear, including inversion on the projective line. It does not require any Diophantine conjecture.

**CITED for the starting point.** In this section ZR means the row 2437 manuscript `library/cmtew-crux-gpt-6.3-astra.md`. ZR 458–526 proves a bound independent of each *fixed* denominator \(q\), with a starting index allowed to depend on \(q\), for the residues of momentum modulo \(q\) on \(q\)-divisible sides. That is a genuine restriction. It still permits, at the level of that conclusion alone, \(m=r L^{\lfloor k/2\rfloor}\) on \(n=r L^k\). It evades every fixed divisor test that recurs, even though both distances to the ends of the residue interval grow. ZR 28, 453, 526 flags this issue. Its §§6–7 already bound nonzero momenta away from zero *energy* by a small side-dependent constant and force a tower of states. I address the size of the **momentum** at any bounded energy.

### Theorem 1. Compactness in physical momentum

**PROVED here by hand, given the cited SA inputs below.** In the untwisted \(SU(2)\) Wilson transfer on every rectangular three-torus whose spatial sides divided by \(N\) lie in a fixed compact subinterval of \((0,\infty)\), write
\[
 T f=\lambda_i f,\quad T_{\rm top}=\lambda,\qquad
 \tau_\alpha f=\exp(2\pi i m_{i,\alpha}/n_\alpha)f
\]
for simultaneous spatial translation labels on nonzero slots. Use the representatives of least absolute value. For each finite \(E\), there exist \(P<\infty\) and \(k_0\) such that
\[
 k\ge k_0,\quad -N\log(\lambda_i/\lambda)\le E
       \quad\Longrightarrow\quad \max_\alpha |m_{i,\alpha}|\le P.           \tag{3}
\]
No divisibility or parity hypothesis on any side. No electric restriction. Equivalently the physical momenta \(2\pi m_{i,\alpha}/(a n_\alpha)\) are uniformly bounded at bounded physical energy on these boxes. Constants can depend on the compact interval, \(E\) and the construction. This gives no positive lower bound on the energy at momentum zero. It gives no rate in \(E\) or in spatial volume.

**ARGUED, guide to the proof.** A crude comparison of differently cut traces costs an exponential of a power of \(q\). We only need continuity between *adjacent* allowed lengths to freeze integer multiplicities. Polynomial interpolation makes the cost polynomial in \(q\). If unbounded residues then survived at denominators of subpower growth, one obtains two absolutely convergent character sums on a field of varying rationals, one read in \(y\) and one in \(1/y\). Approximate periods of these two sums generate arbitrarily many almost symmetries that would replicate a nonzero Fourier coefficient too often. This controls a small power of \(N\) worth of denominators. Tests on products of two factors then control the true labels on sides factored into many pieces. An elementary simultaneous recurrence argument gets back to **every** side. None of these implications uses a count of lattice momenta as a substitute for a count of states.

### Inputs and normalization

**CITED.** I use the following SA input as reported in the lane, with the corresponding mathematical work treated as unrefereed. The simultaneous choice matters. Take sufficiently large odd \(L\), then the table with the two-volume and no-escape clauses, \(M,\delta\) from the continuum proof’s own choice with \(8\le2L^M\), and fix \(0<g_0<\delta\). Eventually the same least roots are positive and the floor holds through \(k\), with running inverse couplings
\[
  1\le y_*\le x_j,\quad x_k\le W_*,\qquad |x_{j+1}-x_j|\le2B\quad(j<k).
\]
For \(0\le j\le k\), \(L\mid d,d'\), \(d'\ge d\ge\max\{1,L n_0,n_S x_j^{1/100}\}\),
\[
 \left|\log Z((d'L^j)^4)-(d'/d)^4\log Z((dL^j)^4)\right|
      \le C(1+\log x_j)(d')^4.                                           \tag{4}
\]
All constants fixed along this tail. See `library/cmtek-checkuvanchor-astra62.md` 38–48, 52–72, 85–96 (especially 89–94 for the common choice), `library/cmteu-check-coarse-links.md` 30, 120 and ZR 32–35. The cited release is Sussman and Alpöge with Claude and Codex, revision `3932084a9b82fc79466b4a2faad9ec032b637445`. I make no inference about an independently chosen witness to an existential statement.

**CITED.** I use ZR 37–70, 84–89, 243–285, 464–475 for the transfer constructions and changes of basis. Here are the precise facts and the needed estimates, including what changes for growing denominators. Put \(p=\inf V^{-1}\log Z\) over integer rectangles of periods at least three at this cutoff, \(V\) the volume. Write \(W=e^{-pV} Z\), with the same bulk factor on sheared lattices. The ordinary transfer is positive trace class by the quaternion Gram expansion, Haar projection and spatial half-weights. Its bulk-scaled version is \(e^{-p|C|}T_C\) with eigenvalues \(A_i\ge0\). For time \(s\) the rectangular \(W\) is \(\sum A_i^s\). A spatial translation gives the trace with that insertion. In a chosen spatial direction of circumference \(n\), keep the other two periods \(b,c\) implicit, write \(e(x)=\exp(2\pi i x)\), and set \(u_i=A_i^N\). For the lattice in the \(x,t\) plane generated by \((n,0),(s,s)\) write \(F(n,s)\) for its \(W\). Then
\[
  F(n,s)=\sum_i u_i(n)^{s/N} e(m_i(n)s/n)
        =\sum_j \xi_j(s)^n .                                               \tag{5}
\]
Here \(\xi_j\) are the eigenvalues of a compact normal, bulk-scaled transfer in the height \(x-t\). Its adjoint equals its product with the unit shift around the length-\(s\) diagonal. In particular
\(\xi_j^2=|\xi_j|^2 e(\nu_j/s)\) for nonzero slots. Write \(d_j=|\xi_j|^{2N}\). For **even** \(n\) the right side is
\[
       \sum_j d_j(s)^{n/(2N)} e(\nu_j(s)n/(2s)).                             \tag{6}
\]
The positive diagonal trace \(W_\Delta(l,s)=\sum|\xi_j(s)|^{2l}\) has generators \((l,-l),(s,s)\). A shift along the second generator by \(v\) diagonal steps inserts \(e(\pm\nu_j v/s)\). Either consistent sign gives the residue tests below. ZR 245–272 obtains normality by splitting each crossing diamond into the same two Gram features and reflecting \(x,t\). At odd \(n\) we will use (5) directly.

**PROVED from these inputs.** The per-site log of \(Z\) decreases weakly in each period, by monotonicity of the counting \(\ell^s\) norm of a positive spectrum. Its limit on growing cubes is \(p\). Thus \(W\ge1\) on rectangles and \(\max A_i\ge1\) by sending the time to infinity. If every period is at least \(c_0N/Q\), \(c_0>0\) fixed, \(Q\ge1,\ Q=N^{o(1)}\), then
\[
             \log W\le C_0(1+Q)^{C_1} V/N^4 .                              \tag{7}
\]
Indeed take \(h=\lceil 2\log_L Q\rceil+h_0\), \(j=k-h\), and round \(\max(1,Ln_0,n_S(W_*+2Bh)^{1/100})\) up to a multiple \(d\) of \(L\). A fixed sufficiently large \(h_0\) ensures \(d\le c_0 L^h/Q\) for all \(Q\) by the exponential domination of the indicated power of \(h\). Eventually \(j\ge0\). Apply (4) and let \(d'\to\infty\) along multiples of \(L\) at this **same cutoff**. The excess of per-site log at side \(dL^j\) is at most \(C(1+\log(W_*+2Bh)) L^{-4j}\). Monotonicity gives (7). Throughout, \(N^{o(1)}\) for numbers \(\ge1\) means logarithm divided by \(\log N\) tending to zero, including fixed numbers.

**PROVED.** Reflection exchanges \(l,s\) for \(W_\Delta\). If \(m=\min(l,s)\), counting norm monotonicity and the half-shift expression at \(l=s=m\) give
\[
    W_\Delta(l,s)\le W(2m,m,b,c)^{\max(l,s)/m}.                              \tag{8}
\]
Thus both traces are \(O(1)\) on compact physical ranges. Even with lengths between \(c_0 N/Q\) and \(C_0 QN\), their logs are bounded above by a fixed power of \(1+Q\) times a constant. On compact physical spatial ranges, \(\sum u_i^t,\sum d_j^t\) are uniformly bounded for every fixed \(t>0\), by bracketing real powers with adjoining integer powers. Series of these positive powers have uniformly small tails in decreasing order. For instance a bound on the \(t/2\) sum gives a bound \(O(i^{-2})\) on the \(i\)-th term of the \(t\) sum. The statements apply uniformly on compact positive time ranges by bracketing their endpoints.

**PROVED.** On compact ranges, changing one length by \(o(N)\) changes either ordinary or diagonal unshifted \(W\) by \(o(1)\). Read in that direction. For a real exponent \(t\) in physical units the derivative of \(x^t\) is bounded in absolute value by \(C(x^{t_{\min}/2}+x^{2t_{\max}})\) for \(0<t_{\min}\le t\le t_{\max}\) and \(x>0\), by bounding \(|\log x|\) separately above and below one. Sum and use (7)–(8). For changes in a diagonal period use exchange of \(l,s\). Changes of a spectator of a diagonal trace also admit the ordinary positive transfer in that spectator, with the diagonal plane as a fixed spatial torus. The same derivative bound applies. Only changes of the indicated period at fixed spectators are needed for (3).


### Verification of the SA input at source level

**CHECKED by this reader, static source comparison.** I fetched the relevant declarations from the [SA revision](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/tree/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean), using the returned Git blob IDs to check the local files. Paths with base name `X` below mean `dl/sa-X/X.lean`. See `scratch/sa-source-objects.tsv`, `scratch/verify-sa.sh` and `scratch/verify-sa.log`. These are declarations and interfaces, with parts of the arguments checked against the text. I take the source theorems as cited. I did not check their dependency proofs or run Lean.

* **CITED.** `FreeEnergyDefs` 11–23, `GrowthOfTheFreeEnergy` 6–15, `ExpansionAlongTheFlow` 6–9, `FromSimilarityCarriesTheInfiniteLatticeProof` 103–133 give precisely the two-side statement and step bound above. Compare `EffectiveDensityOfAStep` 94, `ParametersOfARenormalizationStep` 71–88, `WeightsOfAnExpansion` 7–17, `TheFlowIsTheLawOfTheChain` 9–13, `WilsonWeightHasAnExpansion` 7–10, `FieldsOnATorus` 32–44, 78–90. They give both divisibilities, the inclusive floor, \(d L^j\) and the product Haar integral of the quaternion Wilson action. The unit quaternion scalar part is half the fundamental trace. There is no free factor per torus.
* **CITED.** `TowerAtTheParameters` 14–21, `TheParametersAreDrawnParameters` 7–9, `FromTheParametersAreDrawnParametersProof` 58–59, `GlueAtDrawnParameters` 8–41, `FixedReferenceLevelBound` 13–24, 79–87 and `CovarianceAtTheStoppingLevel` 43–49 supply admissible conjunction with no escape. Indeed the volume property beginning at \(\exists C,n_S\) meets the family predicate by choosing its positive rate function, the two lower thresholds zero and supplying the two fields of `ExpansionHolds`. No universal choice of \(C\) over all tables is made.
* **CITED.** `ReferenceRoots` 9–27, `ReferenceCoupling` 13–19, 80–82, 162–163, `PeriodicLattices` 6–8 and `FixedObservableContinuum` 20–52, 71–119, 142–171 locate the data. Use the conjunction in place of `Q` before `hQ.and refined_tables`. Retain `hroots` for the chosen \(H=\max(X,B_s+(\gamma^{-1})^2+1)\) at lines 99–101 of the last file. `RunAboveTheFloor` 16–36, 43–44, 108–153, 176–199, `FirstPassageOfATunedPair` 13–15 and `FromConcentrationInOneBoxProof` 150–154 identify the couplings and terminal floor. For the fixed positive calibration, an unbounded terminal coupling would have a subsequence tending to infinity at that same calibration, forbidden by `NoEscapingLevel`. Hence a tail bound. This is the choice indicated in row 2306.


### Step 1. Keeping a whole cluster fixed while the test changes

**PROVED.** Let \(q\mid n,\ q=N^{o(1)}\). In ordinary transfer resolve the list \(u_i(n)\) by each \(m_i(n)\bmod q\). Do the same with \(q\mid s\) and \((d_j(s),\nu_j(s))\) in diagonal transfer. For **every fixed positive integer** power the change of its sum in **any single residue**, between adjacent allowed lengths \(n,n+q\) or \(s,s+q\), is \(o(1)\), uniformly on compact physical ranges and in the residue. It matters that this is an unnormalized power sum, after bulk subtraction.

For an insertion of translation by fraction \(v/q=p'/Q\) in lowest terms, set the original spatial period \(n=Qd\) and fix the time \(l\) equal to that integer power times \(N\). For an ordinary trace the basis
\[
                (Qd,0),(p'd,l)
\]
can be changed to
\[
                (0,Ql),(d,h l),\qquad hp'\equiv1\bmod Q.
\]
The determinant magnitudes agree and the new vectors are integral combinations of the old. Take \(Q=1,h=0\) for no shift. Thus as \(d\) varies the trace is a power of **one fixed positive** crossed transfer at spatial length \(Ql\), with a fixed unitary insertion. This includes the volume correction since the volume is unchanged. Exactly the same basis change in directions \((1,1),(1,-1)\), then reflection, gives the assertion with \(s=Qd\) for a shifted positive diagonal trace. The exponents there are powers of the two-step operator. Compare ZR 85–89, 471–475.

Write \(d_0\asymp N/Q\) for the starting value. In a complex disk \(|z-d_0|\le d_0/2\) the crossed trace is holomorphic and bounded by \(\exp(C(1+Q)^C)\), enlarging \(C\) if needed. Expand in nonzero positive eigenvalues with real logs, coefficients of magnitude at most one. Use (7)–(8) on the crossed traces at integer real powers just outside this range to bound the absolute sum. At **integer** \(d\) throughout the real diameter the original trace with the shift is bounded by a constant independent of \(Q\), by the unshifted trace in the original frame. A bound on the crossed absolute sum alone would give a poor modulus of continuity.

Truncate the Taylor series at \(d_0\) to degree \(H=O((1+Q)^C+\log N)=N^{o(1)}\) with the constant large enough for error at most \(N^{-3}\) on the concentric disk of half the radius. This follows by summing the Cauchy geometric tail. On the real interval of that smaller disk the polynomial \(P\) has
\[
                 \sup |P'|\le C H^3 \sup |P| / d_0 .
\]
Indeed rescale to \([-1,1]\), write \(P(\cos t)\) as a cosine sum with coefficients bounded by twice the supremum by integration, and use \(|\sin jt|\le j|\sin t|\) on each differentiated term. Each point of the interval is within one of an integer inside it. Thus \(\sup|P|\le O(1)+o(1)\sup|P|\), giving a bounded supremum. The change through \(q/Q\) integer steps is \(O(H^3 q/N+N^{-3})=o(1)\). The estimates are uniform for \(Q\le q\). Fourier inversion, an average of \(q\) such tests with unit phases, proves the assertion.

**PROVED, consequence for counts.** Consider a sequence of cutoffs and spectators. At lengths tending after division by \(N\) to a fixed \(X>0\), pass to a subsequence of decreasing full lists with coordinatewise limits, padding with zeros. All choices of nearby lengths at the same cutoff have the same limiting list, since all positive integer power sums agree in the limit by unshifted continuity and the tails just proved. A summable nonnegative list in decreasing order is recovered by taking the limiting \(j\)-th roots of the \(j\)-th sums to get the top, dividing by that top to the \(j\)-th power to get its multiplicity in the limit, then removing it and continuing. The zero list is detected by its first sum. Apply this reasoning to both frames.

Take a cluster around a **positive** distinct limiting value, cut out by two positive endpoints in gaps, containing no other limiting value. Its counts by residues modulo \(q\) are the same at any two \(q\)-divisible lengths tending in physical units to \(X\), eventually along this sequence. If not, there is an adjacent change somewhere between them and a residue exhibiting the change. Along a subsequence both lists in that residue have limits, which agree by the adjacent power sums of Step 1 and the tail bound. Neither endpoint can belong to either limit by the full lists. Counts must then agree, a contradiction. This proof uses actual integer multiplicities and requires no tracking of eigenvectors through crossings. The assertion is sequential and does not sum \(o(1)\) over the number of steps.

For any **finite** set of sequences of such denominators, the least common multiple is still \(N^{o(1)}\). There are nearby lengths divisible by it, so the count data are compatible under reduction. This includes the joint multiplicities on any such list, by using the least common multiple itself as a test. In particular if two lengths realize one denominator, we can compare cluster sums of phases depending only on that residue, with no canonical identification of bases.

### Step 2. An elementary rigidity fact about two readings

**PROVED.** Here is the algebra used to exclude residues that grow even very slowly. Let \(K\) be a field of sequences of rationals modulo eventual equality, containing the ordinary rationals. Suppose every element has an extended real limit. Let \(I\) be its additive group of elements tending to zero. Assume that for any nonzero \(w\in I\) of interest there is a nonzero \(t\in I\) with \(w/t^2\in I\). On the ball \(1+I\) suppose
\[
       f(y)=\sum_i c_i\alpha_i(y)=\sum_j b_j\gamma_j(1/y),                 \tag{9}
\]
where \(\alpha_i,\gamma_j\) are additive characters of \(K\) with values on the unit circle. The sums are absolutely summable in coefficients. Suppose \(c_i>0,\ \alpha_i(1)=1\). Then \(\alpha_i(w)=1\) for every \(i\) and every such \(w\). No positivity or continuity of the second family of characters is needed. In particular we need the hypothesis about \(t\) only for a proposed witness \(w\).

To prove this, suppose \(\alpha_*(w)\ne1\) with coefficient \(c_*>0\). Regard \(f(1+x)\) as a series on \(I\), combining identical restrictions to \(I\). The coefficient of \(\chi=\alpha_*|_I\) has magnitude at least \(c_*\). Coefficients are unique and a change by at most \(\epsilon\) in supremum norm changes each coefficient by at most \(\epsilon\). Indeed, multiply the difference by the conjugate test character. For each of finitely many unwanted distinct nonconstant characters choose a group element where it differs from one, and average over sums of independent integer multiples from \(0\) to \(J-1\) of these elements. The geometric sums remove those terms as \(J\to\infty\). Absolute summability lets us then remove the tail error. This also proves the assertion for a character absent in one expansion.

For any sufficiently small \(\epsilon>0\), uniform errors below \(\epsilon\) in \(f\) are therefore available for the two changes
\[
          T_h y=y+h,\qquad S_k y=y/(1+k y),\qquad h,k\in I
\]
whenever finitely many \(\alpha_i(h)\), respectively \(\gamma_j(k)\), are sufficiently close to one. This follows by dropping small absolute tails in (9). Each change is a bijection of \(1+I\), and \(1/(S_k y)=1/y+k\).

Take \(t\) as in the hypothesis. For any arbitrarily large **finite** list of distinct positive integers \(i\), make
\[
                     k_i=D(t+i t^3)
\]
simultaneously good for \(S_{\pm k_i}\) with one positive ordinary integer \(D\). Indeed among sufficiently many multiples of the finite phase vector for the unscaled \(k_i\)'s two lie in the same cell of a fixed fine partition of the product of circles. Subtract. The differences \(1/k_j-1/k_i\) are in \(I\), since they equal \((i-j)t/[D(1+i t^2)(1+j t^2)]\). Partition the phase vectors of the \(1/k_i\)'s for the finite first family into a fixed number of cells. We have an arbitrarily large sublist on which all \(h=1/k_j-1/k_i\) are good for \(T_h\).

Fix \(j\) in that sublist. For each \(i\) in it the composition
\[
       S_{-k_j} T_h S_{k_i}
\]
is affine, of slope \(A_i=(k_i/k_j)^2\). Indeed its denominator before cancellation is \(1-k_j h+(k_i-k_j(1+h k_i))y\), with zero linear coefficient. Its numerator has slope \(1+h k_i=k_i/k_j\). In \(x=y-1\) coordinates it is \(x\mapsto A_i x+B_i\) with \(B_i\in I\). It changes \(f\) by at most \(3\epsilon\). Multiplication by \(A_i\) preserves \(I\) bijectively. For \(i\ne i'\), \(A_i-A_{i'}\) is \(t^2\) times an element tending to a nonzero finite constant. Hence \((A_i-A_{i'})I=t^2 I\) contains \(w\). The pullbacks \(\chi(A_i\,\cdot)\) are all distinct. Each has coefficient of magnitude at least \(c_*\) in its corresponding affine pullback of \(f\), since the common translation contributes only a phase. Choose \(3\epsilon<c_*/2\). The original series then has arbitrarily many distinct coefficients of magnitude at least \(c_*/2\), impossible. This proves (9)'s rigidity.


### Step 3. Residue tests with growing denominators

**PROVED.** Fix compact physical ranges for the sides and a threshold \(u_*>0\). There exist \(\delta_*>0\) and a finite \(P\) such that eventually
\[
       u_i(n)\ge u_*,\quad q\mid n,\quad q\le N^{\delta_*}
       \quad\Longrightarrow\quad |m_i(n)\bmod q|_{\rm least}\le P .          \tag{10}
\]
Otherwise for successive integers \(l\to\infty\) take \(P=l,\ \delta_*=1/l\) and counterexamples at increasing cutoffs. Thus \(q=N^{o(1)}\) and a chosen least signed residue \(m\) tends in magnitude to infinity. Choose \(H\) nearest to \(q/(2|m|)\). Then \(w=H/q\to0\) and
\[
                |m|w\in[1/4,3/4]
\]
since \(|m|\le q/2\). The proposed character on \(w\) stays away from one. Take \(t=1/\lceil w^{-1/4}\rceil\), so \(w/t^2\to0\). These rational sequences have numerators and denominators bounded in magnitude by \(N^{o(1)}\). The same holds for every fixed field expression in them wherever defined, by clearing denominators.

Pass to a subsequence with \(n/N\to X>0\), and extract the full ordinary and diagonal lists at \(X\) as in Step 1. The chosen slot has a positive limiting value, after extraction. To obtain the field in Step 2, consider the countable collection of rational polynomials in \(w,t\). Pass diagonally to a subsequence on which each is eventually zero or eventually nonzero. The quotient by eventual equality has no zero divisors and fractions with nonzero denominator are represented by sequences, ignoring finitely many entries. Extract further to get extended real limits for all fractions. Eventual nonvanishing is preserved. This gives \(K\) and \(I\). It suffices to use this countable field.

Here are details on making a **single** set of characters, important because the alternative would allow a different relabeling for every test. Enumerate \(K\), including \(w\) at the start. For the first \(l\) elements take the least common multiple of their denominators and twice those denominators, also including \(q\). For each fixed \(l\) it has subpower growth. Near \(X N\) choose lengths divisible by this number in both frames. In each separated positive cluster use the actual list of labels there. For the first \(l\) clusters in each frame, the multiset reduced to any of the first \(l\) tests agrees with that on any specified other nearby lengths admitting the test, eventually for each fixed specification, by Step 1. On the ordinary side mark one slot with the chosen residue modulo \(q\) in the chosen cluster. This is possible by the same count assertion.

One can now let \(l\) grow sufficiently slowly along a further subsequence. More explicitly, at stage \(l\) use a cutoff so late that lengths for this least common multiple are within \(N/l\) of \(XN\), the first \(l\) cluster counts have stabilized and the mark can be made. Also require the first \(l\) cluster intervals to be disjoint, with the slots within \(1/l\) of the limiting values, after allowing smaller intervals when needed for separation. Include the marked cluster at the start. If either list has only finitely many positive clusters take all that are available. These choices exist for each fixed \(l\) by the preceding convergence. Order slots arbitrarily inside each cluster with the mark first where relevant. Take a final diagonal subsequence with convergent phases for each slot and field element \(v\), using
\[
        \alpha_i(v)=\lim e(m_i v),\qquad
        \gamma_j(v)=\lim e(\nu_j v/2).
\]
Here the \(m_i,\nu_j\) on the right are those chosen at that stage. Each expression is well-defined for all late stages. These limits are additive characters of \(K\) by pointwise multiplication. We have \(\alpha_i(1)=1\), and for the mark \(\alpha_*(w)\ne1\). Any single test at any other nearby admissible length has the same limiting **cluster sum** of phases by Step 1, applied to the actual pair of sequences of lengths and the test's denominator. We do not transport individual vectors.

For every \(y\in1+I\) take \(s'/n'=y\) exactly with **even** \(n'\), \(n'/N,s'/N\to X\). Indeed \(y\) eventually has positive numerator and denominator of subpower size, so we can take an appropriate even multiple of the pair. Then the denominator of \(y\) divides \(n'\) and that of \(1/(2y)\) divides \(s'\). Apply (5)–(6) on this torus. Within each retained cluster the weights converge to ordinary \(u^X\) and diagonal \(d^{X/2}\) respectively. The tails vanish uniformly on increasing the truncation by (7)–(8), also for slots with zero limiting value. The phase sums are those just constructed. This gives (9) for all \(y\) in its indicated domain with positive coefficients. Step 2 contradicts the mark. This proves (10).

**PROVED, what a pair of tests buys.** Fix an integer \(m_0\ge2\) with \(2/m_0<\delta_*\). Suppose \(n'\) is a product of \(m_0\) pairwise coprime integers \(v_i\asymp N^{1/m_0}\) and lies in the prescribed physical range. For each \(u\ge u_*\) its label has a representative of size at most \(P\) modulo each \(v_i\) and each \(v_i v_j\) by (10). Since each \(v_i>2P\) eventually, reduction of the pair representative forces both single representatives to agree. Hence one small integer represents the label modulo the entire product. Using only the separate moduli would allow incompatible small integers to glue to a very large one.

### Step 4. Finding such products while preserving a finite list of phases

**PROVED.** Let \(m_0\ge2\) be fixed, \(n/N\to X>0\), and let \(\vartheta_N\in(\mathbb R/\mathbb Z)^J\) be **any** vectors with \(J\) fixed. There are products as above, on a subsequence, with
\[
           (n'-n)/N\longrightarrow0,\qquad
           (n'-n)\vartheta_N\longrightarrow0\quad\bmod1.                    \tag{11}
\]
The factors can all be taken in \([n^{1/m_0},2n^{1/m_0}]\). We give the exponential-sum argument so that no distribution result about smooth numbers is needed.

First, an inverse estimate. Put \(M=N^{1/m_0}\), and let \(z_1,\ldots,z_d\) range over independent integer intervals of lengths comparable to \(M\), with fixed comparison constants. If the average of \(e(P(z))\) has magnitude at least \(\epsilon>0\), where \(P\) is separately affine with coefficient \(\omega\) on \(z_1\cdots z_d\), then
\[
   \|q'\omega\|_{\mathbb R/\mathbb Z}\le C M^{-d}\quad
        \text{for some integer }1\le q'\le C.                              \tag{12}
\]
Constants can depend on the interval comparisons, \(d,\epsilon\). For \(d=1\) this is the geometric sum bound. For \(d\ge2\) use Cauchy–Schwarz in the first \(d-1\) variables to bound the squared average by the average over those variables of the squared last-variable average. Expand the square. A positive fraction of \(O(M)\) last-variable differences \(h\) must give a \((d-1)\)-variable average of magnitude at least \(\epsilon^2/2\), since each difference has weight \(O(1/M)\) and the individual bounds are one. Its leading coefficient is \(h\omega\). Induction and pigeonholing give one bounded positive \(q'\) such that
\[
                \|h q'\omega\|\le C M^{-(d-1)}
\]
on at least \(cM\) distinct \(h\) in an interval of length \(O(M)\). Two have a bounded positive difference \(b\). Thus \(b q'\omega\) has representative \(\rho\) with \(|\rho|\le 2C M^{-(d-1)}\). On those \(h\), \(\|h\rho\|\le b C M^{-(d-1)}\). There are only boundedly many possible nearest integers to \(h\rho\) since \(h=O(M)\) and \(d\ge2\). Two \(h\)'s separated by at least \(c'M\) have the same nearest integer. Subtraction gives \(|\rho|=O(M^{-d})\), proving (12) with \(bq'\).

Fix a desired positive phase tolerance \(\eta<1/2\). On the \(J\)-torus use the nonnegative trigonometric polynomial
\[
                  P(z)=\prod_{\ell=1}^J
                 \left((1+\cos(2\pi z_\ell))/2\right)^h
\]
with \(h\) a sufficiently large fixed integer. Its Fourier coefficients are nonnegative with sum one and constant coefficient \(c>0\) at least \((2h+1)^{-J}\), by the central binomial coefficient being largest in each expanded factor. Outside the \(\eta\)-neighborhood of zero in maximum circle distance it is bounded by a fixed number less than one raised to \(h\). Arrange that this is less than \(c/4\).

For its finite list of frequencies \(b\in\mathbb Z^J\), pass to a subsequence so that \(\alpha=b\cdot\vartheta_N\) either has an approximation by a fixed rational modulo one within \(O(1/N)\), or satisfies \(N\|q'\alpha\|\to\infty\) for every fixed positive \(q'\). Indeed extract extended limits for the latter expressions and in the bounded case fix the numerator by subselection. Take a fixed integer \(H\) divisible by all the first denominators and by every prime up to a large fixed \(P_1\). Let \(v_1\equiv n\bmod H\) and \(v_i\equiv1\bmod H\) for \(i>1\), independently and uniformly on the progressions in
\[
                 [n^{1/m_0},(1+\eta') n^{1/m_0}].
\]
Take the fixed \(\eta'>0\) small enough that the real part of \(e(\alpha(\prod v_i-n))\) for every approximated frequency is at least \(1/2\) throughout. The rational part is integral and the remainder is \(O(\eta')\). For the other frequencies the averages tend to zero by (12) with \(d=m_0\) and leading coefficient \(H^{m_0}\alpha\) in progression indices. Constants are allowed to depend on the fixed \(H,\eta'\). Thus the average of \(P((\prod v_i-n)\vartheta_N)\) is at least \(c-o(1)\), retaining the constant term.

No prime up to \(P_1\) divides two factors. For any prime above \(P_1\) dividing \(H\) the same is true. For all other primes the probability of dividing a given factor is at most \(1/p+O_{H,\eta'}(1/M)\) by counting progression indices. Sum the squared bound over \(P_1<p\le O(M)\) and all factor pairs. The result is \(O_{m_0}(1/P_1)+o(1)\), with the first constant independent of \(H,\eta'\). Choose \(P_1\) large enough to make this less than \(c/4\) eventually. Since \(P\le1\), there are pairwise coprime products meeting the phase tolerance. We can make \(\eta'\) arbitrarily small as well. Taking successively smaller tolerances by subselection proves (11).


### Step 5. Return to arbitrary sides

**PROVED.** Suppose some \(|m_i(n)|\to\infty\) for \(u_i(n)\ge u_0>0\), with \(n/N\to X>0\). Set \(s=n+H\) for \(H\) nearest to \(n/(2|m_i|)\). Then \(H=o(N)\), and the deficit
\[
           W(n,s,b,c)-\operatorname{Re} F(n,s)
       = \sum_i u_i(n)^{s/N}\,[1-\cos(2\pi m_i(n)s/n)]                      \tag{13}
\]
is bounded below by a fixed \(\epsilon>0\), by the same rounding as in Step 3 and nonnegativity of all terms. We will keep this \(s\) while varying \(n\).

First choose a sufficiently small fixed \(u_*>0\) that on a slightly enlarged compact range the terms \(u_i<u_*\) cost in total less than \(\epsilon/4\) in (13), uniformly, by the smaller power sum in (7). Use (10) at this threshold, fixing \(P,\delta_*,m_0\). In (5) take \(\vartheta_N\) to be the arguments in turns of a fixed number \(J\) of largest \(|\xi_j(s)|\), padding if needed. By (8) choose \(J\) so the omitted absolute sum is below \(\epsilon/8\) throughout the same range of powers \(n'\) near \(n\). Apply (11) to get the product sides \(n'\). On the first \(J\) terms the magnitude changes are \(o(1)\) in total by the real power derivative bound applied to \(d_j^{n/(2N)}\), and the phase changes are \(o(1)\) by (11). Zero eigenvalues contribute zero. Thus
\[
                 |F(n',s)-F(n,s)|\le \epsilon/4+o(1).
\]
The unshifted difference is \(o(1)\). But at \(n'\) every retained ordinary slot has \(|m_i|\le P\) by the pair argument of Step 3, while \(s/n'\to1\). Hence the corresponding part of (13) is \(o(1)\) by the full ordinary sum bound, and the rest costs at most \(\epsilon/4\). Contradiction. Finally \((\lambda_i/\lambda)^N=u_i/(\max u_i)\le u_i\), so \(u_0=e^{-E}\) covers the claimed band. There are only three directions. This proves (3).

**PROVED, two checks on the argument.** If the residues were controlled only at each fixed \(q\), Step 3's product argument would not follow. The growing hidden label given before (3) witnesses this failure. If only the single factors in Step 3 were tested, choose two large coprime factors and solve for a label congruent to zero on one and one on the other. It cannot stay bounded as both factors grow. This checks the use of simultaneity. Also, using (6) at an odd \(n'\) would be an error. The recurrence in Step 5 acts on \(\arg\xi_j\), including either sign of each square root.


### Corollary 1. No missing zero modes from rounding a side

**PROVED under the same inputs.** In the setting of Theorem 1 the full joint counting spectra at positive weights, resolved by **exact** integer momentum in all three directions and by the three electric signs, agree in the limit between two sequences of rectangles at the same cutoffs with corresponding lengths differing by \(o(N)\). More precisely, for each fixed label and charge the corresponding power sums at positive physical times in compact ranges differ by \(o(1)\), and so do the sorted weights in each fixed slot. Either bulk or vacuum units may be used. This includes exactly zero momentum. There is also continuity of the traces with arbitrary simultaneous spatial translations if the respective shift fractions differ by \(o(1)\) modulo one. No global uniqueness of a cutoff limit is asserted.

Here are details addressing the simultaneous projections. Theorem 1 and the smaller moment bound give, uniformly for \(\ell/N\) in compact positive ranges, \(h=o(N)\),
\[
   \|(\tau_x^h-1)(e^{-p|C|}T_C)^\ell\|_1=o(1).                               \tag{14}
\]
Indeed cut at \(u_i\ge u_*>0\), use (3) there (the top in bulk units is bounded at physical time one), then send \(u_*\) down to zero. Analogous angle comparisons for a sum with ideal real shift fraction follow by bounding the difference of phases directly in this basis. Inserting any other unitary costs no more. We must still compare different periods, since (14) alone is a comparison on **one** box.

**PROVED, geometry with spectator insertions.** Change one spatial period \(n\), keeping the spectator periods \(b,c\) fixed. Package any translations of these two circles and either of their electric flips into one transformation \(\sigma\) of the spectator fields. Concretely, it translates the spectator coordinates of all links, with an optional sign on spectator links given by a closed two-dimensional link cochain (one wrapping cut per chosen flip, transported with the translation). It acts identically at every \(x,t\) in the sense of using the same rule there. It is an invertible measure-preserving symmetry of every patch extended across both spectator circles. Spectator plaquettes see a closed cochain, mixed faces see two copies of the same sign, and \(xt\) faces see none. Composition and inversion keep this description. Let \(\epsilon\in\{0,1\}\) specify the additional electric flip in \(x\).

Consider the trace with shift \(p'n/Q\) at time \(s\), \(\sigma\) at closure and bit \(\epsilon\). The change by \(o(N)\) of \(n\) through multiples of a **fixed** \(Q\) costs \(o(1)\) in bulk units. For clarity, work on the \(x,t\) cover with a spectator torus at each vertex. The two period identifications act on spectator data by \(1,\sigma\). Under the basis change in Step 1 they act by \(\sigma^Q,\sigma^h\), fixed as \(d=n/Q\) varies. A choice of opposite identification convention inverts both consistently. The extra bit can be put on one \(xt\) face of the plane repeated over every spectator position. It represents odd total parity of modified \(xt\) faces when \(\epsilon=1\). Moving it is a change of signs of \(x,t\) links uniformly over the spectators, sliding the face across one edge at a time, also across seams. Thus in the crossed frame it is a flip at closure on a cut of the \(Qs\) circle. The positive transfer in \(x\) uses the spatial circle with boundary transformation \(\sigma^Q\). The fixed closing transformation is the shift by \(hs\) on this circle with its boundary rule, combined with \(\sigma^h\) in the chosen identification convention and the optional cut. These are unitary relabelings and link sign changes. Neither the transfer nor this insertion depends on \(d\). Its uninserted positive trace is bounded by the ordinary rectangle at lengths \(d,Qs,b,c\), by reading in direction \(t\) with just the closing \(\sigma^Q\). The derivative bound of Step 1 for compact ranges proves the claim. This is the spectator version of ZR 89–93, 601. The positive transfer assertion follows from the ordinary convolution and gauge projection on the finite spatial graph with the specified boundary rule. The rule changes which vertices are adjacent and may put fixed signs on spatial plaquettes. It leaves the temporal one-link Gram kernel unchanged, with the vertex identifications used in gauge averaging.

For the special shear \(F(n,s)\) in (5), now include \(\sigma,\epsilon\) and call it \(F_{\sigma,\epsilon}\). There is a normal diagonal transfer \(K_\sigma\), in bulk units, with
\[
 F_{\sigma,\epsilon}(n,s)=\operatorname{Tr}(G^\epsilon K_\sigma^n)
     =\sum_j c_{\epsilon j}\xi_j^n,\qquad
 c_{0j}=1,\quad |c_{1j}|\le1,\quad
          \sum_j|\xi_j|^{2l}\le W_\Delta(l,s).                             \tag{15}
\]
All data on the right apart from the power are independent of \(n\). To see it, use height \(x-t\) and index \(j'=t\) as in ZR 245–272. Take equivariant arrays in \(j'\) whose data at \(j'+s\) are those at \(j'\) transformed by \(\sigma\). An array is specified by one period of spectator links and Gram indices. The latter are merely permuted in the spectator coordinates because the two paths of each split diamond use only \(x,t\) links. The links between heights obey the same boundary rule. The slab integral is precisely the product of spectator half-face weights on the two levels, full mixed weights and the two sets of half-diamond features, integrated over the between-level links. The bound proving it Hilbert–Schmidt is unchanged by these relabelings. In detail the face kernel on unit quaternions is \(e^{-\beta}\exp(\beta P\cdot Q)\). Its monomial split has a finite sum of squared feature suprema by the exponential series with four coordinates. There are only finitely many diamonds per level at each cutoff. All other weights are bounded by one.

The unit shift on the equivariant arrays preserves the measure. Reflection interchanging \(x,t\) adds the old height to \(j'\) and reverses the height. It leaves the boundary rule unchanged and preserves the order of both diamond endpoints. Thus just as on periodic arrays \(K_\sigma^*=U K_\sigma=K_\sigma U\) for that shift \(U\). Gluing \(n\) heights gives exactly the trace with the indicated \(\sigma\). Modifying the \(xt\) diamonds at a single chosen position in the plane over all spectator sites inserts the unitary \(G\) multiplying each corresponding feature by \((-1)^{\text{degree}}\). This gives the bit \(\epsilon\) without altering \(K_\sigma\). No commutation of \(G\) with \(K_\sigma\) is needed. In \(\operatorname{Tr}(K_\sigma^* K_\sigma)^l\) the closing shift gives period \((l,-l)\) with trivial spectator action, and \((s,s)\) carries \(\sigma\). In fact on the cover the shift includes the actual relabeling on crossing a \(j'\)-seam, so the gluing identifies \(j'\) with \(j'-l\) without any further seam twist. Reflect \(t\mapsto-t\) and read the other diagonal as time. Now the spatial period is untwisted and \(\sigma\) acts as a unitary at closure on spectator links and indices. The absolute trace is bounded by its positive uninserted trace. This gives the last inequality of (15). These arguments include a spatial shift in either spectator by any integer, without a denominator condition.

**PROVED, eliminating fast diagonal phases.** Initially put \(\epsilon=0\). I claim that if \(|\xi_j|^s\) stays bounded below by a positive constant on a sequence of slots, then for **every** sequence of integers \(d=o(N)\)
\[
                        (\xi_j/|\xi_j|)^d\longrightarrow1.                 \tag{16}
\]
A comparison just for increments divisible by all small integers could lose torsion here.

Suppose there is a countersequence. Order by magnitude, and pass to limits for the magnitudes \(|\xi_j|^s\) and, on positive limiting slots, for the unit phases to powers \(s,1,d\). Denote the latter three limits by \(z_j,\tau_j,\psi_j\) respectively. By (15) the offending slot can be kept at a fixed index. Every positive limiting magnitude occurs only finitely often. Fix one such shell of common magnitude \(R\), including the offending index.

For any fixed positive integers \(a',p',q\), choose integers \(h=s/p'+O(1)\). Then
\[
  F_{\sigma,0}(q a'(h+d),s)-F_{\sigma,0}(q a'h,s)=o(1).
\]
Indeed the shift \(s\) differs from the shift of **fixed** fraction \(p'/(q a')\) on either length by \(o(N)\). Use (14) on each and the fixed-fraction comparison between them. The assertion also holds with any fixed multiple of \(d\), or with any fixed integer in its place. Fractions larger than one simply reduce modulo one.

By (15) these are comparisons of **all** positive integer power sums in \(q\) of the two lists \(\xi_j^{a'(h+d)}\) and \(\xi_j^{a'h}\). The limiting complex multisets away from zero agree whenever phases have been extracted. The absolute tails at all needed powers follow from (15). For uniqueness, take two summable complex lists, cancel common entries and isolate the largest remaining modulus. Divide the differences of power sums by that modulus to the corresponding power. The smaller moduli give \(o(1)\) by summability. The mean square over the first \(Q'\) powers of the finite sum on the outer circle tends as \(Q'\to\infty\) to the sum of the squared multiplicity differences, by geometric summation. It cannot vanish. This proves uniqueness, including at a multiple level. The shells for powers at \(h\) correspond bijectively to those at \(s\) since \(R\mapsto R^{a'/p'}\) is strictly increasing.

With \(a'=p'=1,\ h=s\), the multisets on our shell of \(z_j\psi_j^l\) and of \(z_j\tau_j^l\) therefore both equal the multiset of \(z_j\), for every positive integer \(l\). This forces every \(\tau_j,\psi_j\) there to be a root of unity. Let \(H\ge2\) be a common multiple of their orders. For every fixed \(p'\), choose \(h_{p'}\) nearest to \(s/p'\) among multiples of \(H\). Extract limits \(v_{p'}\) of the shell vectors of phases to power \(h_{p'}\) simultaneously. The earlier moment comparison applies by extracting any additional slots as needed. Since \(p'' h_{p'p''}-h_{p'}\) is a bounded multiple of \(H\), we have \(v_{p'p''}^{p''}=v_{p'}\) coordinatewise. The moment comparison gives equality as multisets on the shell of
\[
                  (v_{p',j}^{\,a'}\psi_j^{a'})_j
                  \quad\text{and}\quad (v_{p',j}^{\,a'})_j.
\]
We can make every \(v_{p',j}^{\,a'}\) as close to one as desired while \(a'\equiv1\bmod H\). Indeed for \(p'=H^m\) the closed subgroups generated by \(v_{H^m}\) increase. In the closure of their union, the \((m-1)\)-st subgroup is eventually arbitrarily dense by compactness. Approximate \(v_{H^m}^{-1}\) by a nonnegative power \(b'\) of \(v_{H^{m-1}}\). Nonnegative powers are dense in the same subgroup by recurrence of powers near one, obtained by pigeonholing on the torus. Now use \(a'=1+H b'\). Thus the multiset equality forces every \(\psi_j=1\), a contradiction. All comparisons used each \(a',p',q\) fixed before taking the cutoff limit. This proves (16).

In particular under \(o(N)\) changes of \(n\) the change of \(F_{\sigma,\epsilon}(n,s)\) is \(o(1)\) for **both** bits. Use (16) for the finitely many terms with magnitude above any fixed cutoff in (15) and the real power continuity bound for magnitudes. The remaining absolute sums can be made arbitrarily small by (15). The bit modifies only the coefficients. Trying to recover complex multiplicities directly with signed coefficients in the first part of this proof would have been invalid.

**PROVED, return to joint labels.** For fixed spectator transformations as above and any \(n,n'\) differing by \(o(N)\), (5) and (15) now compare a shift by \(s\) in time \(s\). This also compares **any prescribed shift fraction** in an arbitrary prescribed positive physical time, in the following precise sense. Extract limiting lists of ordinary positive slots including their \(x\)-labels and eigenphases of \(\sigma\) and the bit on both boxes. This is possible by (3), compactness of the circle and a common eigenbasis of the commuting symmetries on each nonzero eigenspace. A choice of signs of the spectator cut after translation is immaterial on the physical space since homologous cuts differ by a vertex gauge change. Put \(X=\lim n/N>0\) on this subsequence. For any \(t>0\) choose \(s/N\to t\). The just-proved identities give equality on the two boxes of
\[
                       \sum_j c_j u_j^t e(m_j t/X)
\]
at all \(t>0\), with \(c_j\) the limiting joint phase of the spectator transformation and the chosen bit. Here \(u_j,m_j\) denote limits and the summation is over positive limiting slots. To identify the sums at a given \(u\) and integer \(m\), start at the largest magnitude on which there is a discrepancy. Divide by its \(t\)-th power and let \(t\to\infty\). The lower part tends to zero uniformly on the tail by summability at \(t=1\). A finite periodic trigonometric polynomial in \(t/X\) remains. Its convergence to zero forces all its coefficients to vanish, by evaluating at all fixed fractions modulo one and integrating. Hence the sums of \(c_j\) agree at every \((u,m)\). We may substitute any desired shift fraction in place of \(t/X\) in the phase. This argument covers a prescribed pair of times differing by \(o(N)\), after extracting their common physical limit.

Change the three lengths one after another with the corresponding translation fractions fixed up to rounding, using (14) to allow \(o(N)\) changes of shifts. Thus the traces agree to \(o(1)\) for every limiting vector of fractions and each electric insertion. At every fixed positive physical time, extract all integer labels on positive slots by (3) and dominate the tails as before. Integrate the resulting absolutely convergent character sums over the three real fractions and average over the eight signs to select any joint label. The real positive power sums recover its sorted weights. The full top agrees by unprojected continuity, and is at least one in bulk units, so vacuum normalization is allowed. This proves Corollary 1. The one vacuum is in the trivial joint sector by positivity, simplicity and invariance of the positive eigenvector (ZR 47). It can therefore be subtracted on both sides.


## A second comparison, in the continuum

**ARGUED.** Here is the most direct payoff for the full-space gap. In E the same defect is measured in two frames. One frame can lose the entire desired saving, even with sharp estimates of the pieces. In B one lift can be exceptionally cheap at just the place responsible for the obstruction. For the following problem only the transverse frame sees the desired small factor, while only the original frame puts the stress tensor where the Ward identity needs it. The question suggested by the papers is how to make the two readings constrain **the very same quantity** including the exceptional region. Here the compatibility is holomorphic, and the replacement for an arithmetic lower bound is an exact translation charge with a positive diagonal matrix element. The proof below uses no result from number theory and no SA input.

### Theorem 2. A single stress correlation detects the whole gap, to a sharp factor of two

**PROVED under the following hypotheses.** Work in a four-dimensional positive-metric relativistic vacuum theory. Use \(3\) for the Euclidean time index, \(0,1,2\) for space. Write \(J\) for the Euclidean stress and \(T\) for the Wick-normalized Minkowski stress. It is enough to have the following data.

1. Separated, smooth, symmetric, translation- and \(O(4)\)-covariant Schwinger functions. Each of the finitely many labels in any one argument rotates in a finite-dimensional continuous representation. The positive-time Osterwalder–Schrader (OS) point words, with the reflected adjoint in the first slot, span densely after taking the quotient and completing. Positive time shifts act by \(e^{-sH}\), \(H\ge0\), and this space and evolution agree unitarily with the full physical ones. The zero space is the vacuum line.
2. Tempered Wightman functions for these words with the forward-cone spectrum condition, Poincaré covariance, and ordered imaginary-time continuation giving the Schwinger functions. Strictly ordered complex times with real spatial positions and the distributional boundary condition suffice. The spatial continuation needed below will follow. The stress is a symmetric conserved Hermitian Lorentz tensor, with its Euclidean real tensor law and Wick factors (spatial-spatial components have one common sign).
3. The following **separated** translation identity for any one point \(x_j\) of a word \(W\) and any real smooth compact \(\chi\) equal to one near that point and supported away from the others. Write \(S(W)\) for the expectation and \(S(J_{ab}(y),W)\) for the extra insertion. Then
\[
  -\sum_a\int \partial_a\chi(y)\,S(J_{ab}(y),W)\,d^4y
      =\partial_{x_j^b}S(W).                                                \tag{17}
\]
Use also conservation of \(J\) off the points. In fact taking differences of two permitted windows gives the needed zero flux for every smooth compact test vanishing near all the points. Thus no contact-term prescription on the diagonals is required.

Let \(X=J_{11}-J_{22}\) and \(v\) be the OS vector of this **one** field at \((\mathbf 0,s_0)\) for any \(s_0>0\). One can instead use exactly the fixed smear of row 2322 below. Define
\[
 \begin{split}
  C(t)&=\langle v,e^{-tH}v\rangle,\qquad
  D(t)=C(t)-2C(t+1)+C(t+2),\\
  \mu_X&=\lim_{t\to\infty}-t^{-1}\log D(t),\qquad
  m=\inf(\sigma(H)\cap(0,\infty)).
 \end{split}                                                               \tag{18}
\]
Use \(+\infty\) for the empty infimum and for the rate of the identically zero function. For the point version \(C(t)=S(X(0),X((t+2s_0)e_3))\). Then
\[
                          \boxed{\,m\le\mu_X\le 2m\,}.                     \tag{19}
\]
In particular, exponential suppression on **any unbounded sequence** of separations for this single nonnegative difference implies a common exponential bound on the whole vacuum complement, with half the rate. To get the nontriviality clause one must know \(m<\infty\), for example \(D(0)>0\). There is no hypothesis that \(X\) interpolates a lightest particle, generates the local algebra, or has a cyclic orbit under translations. A common stress for all fields in (17) is essential.

### Which October declarations would supply the hypotheses

**CHECKED by this reader, statements only. CITED for existence and reconstruction, unrefereed.** Throughout this section take one fixed witness, refinement, table and character in [the October source](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464) at `3456e5e75cf8d4cd558955a5c7638fba2d68f464`. The paths below are relative to its root, with `.lean` understood. Copies are indexed in `scratch/oct-source-objects.tsv`. I condition on the advertised witness and these declarations. I have neither replayed that project nor inferred the Clay identification from a declaration name.

* `YM/Spec/Closed` 28–54, 63–76 and `YM/Independent/Core` 18–23 put the stress, choice of phase, and reconstruction on the same data. `YM/Phase/Mixture` 127–148 gives `states`, `sym`, `retains`, `calculus` and **`flux` at every character**. `YM/Euclid/Stress` 29–48, 57–82, 88–96 and `YM/Euclid/Differential` 46–64 give exactly (17) with spectator labels, tensor law and divergence. `YM/Euclid/Union` 26–48 covers the common union by the finite levels. `PublicTheory` 49–64 fixes axes.
* `YM/Euclid/Words` 56–80, 119–148, `YM/OS/Schwinger` 80–85, `YM/Hilbert/Kolmogorov` 34–38, 97–102, `YM/OS/Dynamics` 57–69, 73–80 give the point Gram space and shifts. `YM/EveryPhase/Pack` 108–132, `YM/EveryPhase/Extension` 51–79 and `YM/EveryPhase/Projection` 30–50, 91–109 give the attachment, surjectivity, uniqueness and diagonal heat identity. At \(s=0\) the identity gives isometry. Polarization gives the full heat intertwining, with energy \(p_3\). The selected point keeps the original fields and contour.
* `YM/Fields/System` 22–48, 60–70, 111–135 gives the common domain, moments, covariance, spectral and vacuum data. `YM/Spectral/Frequencies` 65–69 uses radians. `YM/Next/BOUNDARY/Stage` 190–193 and `YM/Boundary/Contour` 54–78, 87–110, 115–121 supply ordered time holomorphy, imaginary-time values and tempered boundary limits. `YM/EveryPhase/Implement` 81–95, 111–116 and `YM/EveryPhase/Tensor` 19–33, 206–237 give the Lorentz action and conservation with \(T_{ab}\) represented by \(-\zeta_a\zeta_b J_{ab}\), \(\zeta_3=-i,\ \zeta_j=1\) in space. In particular \(T_{11}-T_{22}\) has the opposite sign to \(X\), immaterial for the positive test.


### Proof of (19)

**PROVED, ordered tube and polynomial control.** I spell out the continuation to avoid assuming a complex spatial estimate in the October hypotheses. In a vacuum \(n\)-point distribution use the \(n-1\) increments \(x_{j+1}-x_j\). Translation invariance removes the first point (testing against any smooth compact density of integral one in that coordinate gives the same reduced tempered distribution). With the convention in which a positive-frequency wave on a time increment is \(e^{iEt}\), the Fourier coefficients in the increments are a tempered distribution \(U\) supported in a product of closed forward cones. Indeed, translating all letters strictly after a cut by \(h\) changes only that increment. With each letter smeared, this is a matrix coefficient of a translation between two fixed vectors, after moving the left letters to the bra with their adjoints. Testing in \(h\) outside the cone in frequency gives zero. Tensor tests are total here. For example, localize a compact smooth test in a product box, use its rapidly converging periodic Fourier series in a slightly larger box and multiply by separate cutoffs. Compact tests approximate Schwartz tests by dilation of cutoffs. This proves the support assertion separately at every cut and hence jointly.

At ordered imaginary time differences \(d_j>0\) and imaginary spatial differences \(\mathbf b_j\) with \(d_j-|\mathbf b_j|\ge c>0\), pair \(U\) with the plane waves. On its support the modulus is at most \(\exp(-c\sum E_j)\) since \(|\mathbf p_j|\le E_j\). If all real and imaginary increments have norm at most \(R\ge1\), the result is bounded by \(K_c(1+R)^k\). Indeed multiply by a smooth cutoff one near the support and zero beyond distance \(3/(1+R)\) from the product cone. Convolve the indicator of its \(2/(1+R)\)-neighborhood with a unit-mass smooth bump of radius \(1/(1+R)\). This costs only powers of \(1+R\) in the finitely many Schwartz seminorms required by \(U\). Moving to the neighborhood loses a bounded exponential factor, and \(E_j\) controls the full norm on each cone. The value is independent of the cutoff. A common cutoff works locally, also after any number of derivatives, giving holomorphy in the open tube. Along a fixed strictly ordered imaginary-time profile scaled by \(\epsilon\downarrow0\) and with real space, the boundary is the given distribution. For the boundary test one can use a fixed width cutoff, as the exponent on its support is bounded above uniformly for \(0<\epsilon\le1\). The multipliers times a Schwartz test converge in Schwartz space by compact convergence and rapid tails.

To see agreement with the given time continuation, take the difference for real positions with times shifted by \(z h_j\), \(h_1<\cdots<h_n\) fixed, \(\Im z>0\). Integrate over **all** real positions and times against a smooth compact joint test. This is holomorphic by local continuity and holomorphy. As \(z\) approaches the real line the limit is continuously zero. Indeed the real part just translates the test, and convergence in distributions along the chosen imaginary profile is uniform on compact sets of translates. The latter follows from uniform boundedness on the Fréchet space of tests on a fixed compact set, then a finite net. Reflection across a real interval and the identity theorem give zero throughout. Varying the test, and using continuity, gives pointwise agreement. Taking the profile to be the Euclidean times gives the needed values.

In particular all real Euclidean configurations of fixed arity, bounded labels in fixed levels, mutual distances at least \(c_0>0\) and diameter at most \(R\) have at most polynomial growth in \(R\). Rotate to a common time axis whose projections separate each pair by at least \(c_1 c_0\). Such an axis exists with \(c_1>0\) depending only on arity. On the unit sphere the relative measure of directions having dot product of absolute value \(<c_1\) with a given unit vector tends to zero uniformly in that vector, and there are only finitely many pairs. Reorder the points, use the tube estimate and compactness of the label rotations. This also covers equal-time points at distinct spatial locations.

**PROVED, what the single test sees.** Let \(d\sigma_X(E,\mathbf p)\) be the positive vacuum two-point measure on \(E\ge|\mathbf p|\) of \(T_{11}-T_{22}\). In the two-point case positivity of the Fourier distribution on squares follows by taking norms of smeared vacuum vectors. It implies positivity on nonnegative compact smooth tests \(g\) by approximating with \((\eta\sqrt{g+\epsilon})^2\), \(\eta=1\) on the support, \(\eta\) smooth compact. Thus it is a positive tempered measure. Polarization and uniqueness of Fourier transforms identify the joint spectral measure of each real-time vacuum smear with this measure times the squared modulus of its Fourier multiplier. The same reasoning applies to each component and linear combination.

By the ordered continuation just proved,
\[
 D(t)=\int e^{-tE}(1-e^{-E})^2\,w(E,\mathbf p)\,d\sigma_X(E,\mathbf p),        \tag{20}
\]
where for the point \(w=e^{-2s_0 E}\). For the row-2322 smear use the following version of (20).


**CITED for the test choice.** `library/cmten-infrared-stress.md` 13–34, 42–47. Use \(f(\mathbf x,s)=\psi(\mathbf x)\phi(s)\) with \(\phi\) a nonnegative unit smooth bump supported strictly in positive time. With \(\rho\) a nonnegative unit smooth compact spatial bump, \(\rho_b(\mathbf x)=b^{-3}\rho(\mathbf x/b)\), take \(\psi=\int_1^2\rho_b*\check\rho_b\,db\), where the check reverses space. This includes the precise bumps there.

**PROVED.** Here
\[
 w=\left|\int_1^2|\widehat\rho(b\mathbf p)|^2\,db\right|^2
       \left|\int\phi(s)e^{-sE}\,ds\right|^2.
\]
Integration in (20) is justified by the positive time padding and tempered growth. The spatial factor cannot vanish at real \(\mathbf p\), since the entire function of \(b\) would vanish on an interval but takes value one at zero. Thus both choices of \(w\) are strictly positive on the entire cone. For a finite positive measure the minus logarithmic rate of its Laplace transform is the infimum of its support. The total mass gives one inequality. Restricting to any bounded interval of positive mass as close to the infimum as desired gives the reverse. Hence \(\mu_X\) is precisely the lower edge in energy of the support of the **positive-energy part** of \(\sigma_X\), including edge zero if it accumulates there. This proves \(m\le\mu_X\) by the joint translation spectral theorem. No point-mass or density assumption on the spectrum entered.

Fix any \(0<\mu<\mu_X\) (there is nothing left to prove if \(\mu_X=0\)). All centered stress components acting on the vacuum have spectral support in \(E\ge\mu\). To prove it, first work in \(0<E<\mu\). Spatial rotations of the difference span all spatial traceless components. Differences along two orthogonal axes rotated through a quarter of a right angle give the off-diagonals. Small boosts of rapidities \(\pm h\) in the \(j\)-direction preserve the vanishing on this smaller interval, since both a boost and its inverse multiply cone energies by at most \(e^{|h|}\), and \(e^{|h|}\mu<\mu_X\) can be arranged. Smear with arbitrary tests, transforming the test along with the field. On \(T_{jj}-T_{kk}\), \(j\ne k\) spatial, the odd part in \(h\) gives \(2\sinh h\cosh h\,T_{3j}\) up to sign. The even part less the original gives \(\sinh^2 h\,(T_{33}+T_{jj})\). All these combinations therefore vanish on the band as vacuum vectors. Conservation in column \(3\) leaves \(E T_{33}=0\) there, so \(T_{33}\) vanishes there as well. Equivalently test locally in frequency and divide by \(E\) on compact subintervals, then exhaust the band. This kills the last diagonal, even in a theory with nonzero trace. At zero energy remove the vacuum expectation from each component, using uniqueness. The subtracted constant tensor is covariant and contributes zero to (17).

For an OS point insertion of any such centered component a fixed positive distance from the reflecting plane, the same lower bound on the energy support follows by comparing its reflected two-point function for all further separations with the Wick continuation. The reflection and Wick signs may mix components, which does not enlarge support. Equivalently use polarization of the component measures and uniqueness of finite Laplace transforms after padding. For that uniqueness push forward by \(u=e^{-E}\) to \([0,1]\) and approximate continuous functions by polynomials. Rotating coordinates and tensor indices gives the same conclusion with **any** direction of Euclidean time.

**PROVED, getting between the other insertions.** Write \(\mathcal J\) for the centered Euclidean tensor. Take two fixed nonempty point words \(A,B\) with distinct internal times in each, all coordinates bounded. Move \(A\) by \(-L e_3\) and \(B\) by \(L e_3\), writing the joint word as \(W_L\). For any spatial unit \(\mathbf e\) and \(|s|\le1\) consider on the real line
\[
               F_L(x)=S(\mathcal J_{33}((x\mathbf e,s)),W_L).
\]
Constants in what follows may depend on the words, the phase and \(\mu\), uniformly in \(\mathbf e,s\). Two readings matter.

* The ordered tube gives holomorphy on a strip containing \(|\Im z|\le D_L=L-c\) for an absolute-in-\(L\) constant \(c>0\) large enough depending on the words. There is a polynomial bound in \(1+L+|z|\) there. Indeed only the two increments adjacent to the stress take an imaginary spatial displacement, and both time gaps are \(L-O(1)\).
* For \(x>b\) read along \(\mathbf e\) as Euclidean time. Choose a fixed reflecting plane beyond the spatial projections of **both** words by at least one, and put the centered stress one further unit away when \(x=b\). Take \(b\) fixed large enough for all directions, placing the plane at \(b-1\). This gives a matrix element \(\langle u_L,e^{-(x-b)H}v_s\rangle\). The stress vector \(v_s\) has support in energy at least \(\mu\), with bounded norm. The bra is the reflected adjoint of the joint word on the other side. Its squared norm is a Schwinger function at points of diameter \(O(1+L)\), with a fixed positive minimum separation, including between either word and the reflected copies. Hence \(\|u_L\|\le K(1+L)^k\), by the real-configuration estimate. Equal projections within the joint word do not cause collisions. The spectral theorem now gives a holomorphic function on the right half-plane. Use \(-\mathbf e\) in the same way for the left. In both,
\[
       |F_L(z)|\le K(1+L)^k e^{-\mu(|\Re z|-b)},\qquad |\Re z|>b.           \tag{21}
\]
Agreement on the real overlaps glues these readings to the strip. Bounds on the real half-lines alone would not justify the next step.


Apply the maximum modulus principle to
\[
         F_L(z)\exp\{\mu\sqrt{z^2+D_L^2}\}                                  \tag{22}
\]
on the part of \(|z|<L^2\) where either \(|\Im z|<D_L\) or \(|\Re z|>b+1\). Take the square root positive on the real line, with cuts on the imaginary rays from \(\pm iD_L\) outwards. The root extends continuously to the branch points as zero. Here are the boundary estimates.

* On the inner horizontal edges \(z=x\pm iD_L\), \(|x|\le b+1\), the modulus of the root is \(O(\sqrt L)\). On the inner vertical edges \(|x|=b+1,\ |y|\ge D_L\), its real part is also \(O(\sqrt L)\). In fact twice its squared real part is
\[
        x^2+D_L^2-y^2+\sqrt{(x^2+D_L^2-y^2)^2+4x^2y^2}.
\]
For fixed \(x\ne0\) this decreases in \(y^2\), since the expression under the radical exceeds \((y^2+x^2-D_L^2)^2\) by \(4x^2D_L^2\). Use the strip bound on the first edges and (21) on the second.
* All remaining arcs of \(|z|=L^2\) are in the half-planes for large \(L\). The real part of the root is at most \(|\Re z|+O(1)\), by \(\min_\pm|\sqrt{z^2+D_L^2}\pm z|\le D_L^2/|z|\) from the product. Use (21) again.

Consequently
\[
 |F_L(x)|\le K'(1+L)^{k'}\exp\{K'\sqrt L-\mu\sqrt{x^2+(L-c)^2}\},
                      \qquad |x|\le 2L .                                  \tag{23}
\]
In the outside tail use (21). Integrating in the three spatial directions gives, uniformly for \(|s|\le1\),
\[
      \int_{\mathbb R^3}|S(\mathcal J_{33}((\mathbf x,s)),W_L)|\,d^3x
                         \ \le\ e^{-\mu L+o(L)}.                           \tag{24}
\]
This is the crucial step. One cannot simply put a plane between the middle stress and the other two words at distance \(L\).

**PROVED, recovery of every energy.** Take \(\chi(y)=\eta(y_3)\kappa(y/R)\), with \(\eta=1\) to the left of \(-1\), zero to the right of \(1\), smooth, and \(\kappa\) smooth compact equal to one on a ball about zero. For large \(L\) then \(R\) it equals one near every point of the left word and vanishes near every point of the right. Sum (17) over the left points using small disjoint windows, then subtract their sum from \(\chi\). The remainder vanishes near all points and contributes zero. With \(L\) fixed let \(R\to\infty\). Every cutoff derivative term on the remote annulus vanishes in the integral limit. For \(y\) on it read again in Euclidean time along \(y/|y|\), against the **whole** fixed word. A plane at radius \(\max_{w\in W_L}|x_w|+1\) along that direction gives (21) with constants depending on \(L\), uniformly in direction and for every tensor component. This beats any power of \(R\). The remaining derivative \(\eta'\) uses (24). Thus the derivative of \(S(W_L)\) under time translation of its left word has absolute value at most \(e^{-\mu L+o(L)}\).

Take \(B\) to be any strictly positive-time point word with distinct times and \(A\) its reflected adjoint. If \(w\) is its OS vector and \(\nu_w\) its positive energy spectral measure (including any atom at zero), that derivative, evaluated at the indicated configuration, is precisely
\[
       -\left.\frac{d}{dt}\langle w,e^{-tH}w\rangle\right|_{t=2L}
                  =\int E e^{-2LE}\,d\nu_w(E).                              \tag{25}
\]
A positive mass on any compact subinterval of \((0,\mu/2)\) contradicts (24)–(25) by restriction to that interval. Hence the spectral projection of this open band kills every such word. Those words and the vacuum are total. Indeed a positive-time word with coincident time coordinates at different points is approximated in norm by ones with distinct times, by continuity of all four reflected Gram terms away from coincidences. A bounded projection vanishing on the spanning set vanishes everywhere. Let \(\mu\uparrow\mu_X\), also when \(\mu_X=\infty\). This proves (19).

**PROVED, sharpness and a failed simplification.** In a real free massive scalar theory with its canonical translation stress, \(m\) is the one-particle mass. The Minkowski spatial difference is \(:(\partial_1\varphi)^2-(\partial_2\varphi)^2:\). Acting on the vacuum it creates a pair with multiplier proportional to \(p_1q_1-p_2q_2\), nonzero on open sets arbitrarily close to both spatial momenta zero. The positive on-shell measures give these sets positive weight. Thus \(\mu_X=2m\). Take the elementary field as spectator alphabet for the dense words. With the sign in (17) the Euclidean stress is the Wick-ordered \(-\partial_a\varphi\partial_b\varphi+\delta_{ab}((\partial\varphi)^2+m^2\varphi^2)/2\). Its divergence contracts \((-\Delta+m^2)\varphi\) into each spectator by the Green equation, leaving exactly the derivative on that slot in Wick's rule. A trace-only replacement fails for the free Maxwell theory, with ordinary trace zero, nontrivial massless photons and nonzero tensor difference. The classical algebraic trace cancellation survives Wick ordering in flat space. See also the controls in `library/cmten-infrared-stress.md` 58–70. These are controls on (19), not models of the desired group.


### Corollary 2. One periodic test covers even a measure-zero choice of phase

**CITED.** At the same pin, `ChallengeSpec` 24–42, 117–144, 145–149, 168–188, `HierarchyBridge` 27–56, 79–133, `YM/Phase/Mixture` 65–92, 113–118, 136–148, `YM/EveryPhase/Extension` 51–88. The character measure \(\lambda\) has full support on a compact metric space, and the periodic limiting separated readings are its averages of continuous phase readings. The public trace test is for the selected character.

**PROVED.** Use the point version or the fixed smear, with the same time unit and labels for all characters. Write \(D_{\rm per}\) for (18) read on the periodic limiting table, and \(\mu_{\rm per}\) for the corresponding rate. Then
\[
   \inf_i m_i\ \le\ \mu_{\rm per}=\inf_i\mu_{X,i}\ \le\ 2\inf_i m_i.         \tag{26}
\]
In fact \(D_{\rm per}(t)=\int D_i(t)\,d\lambda(i)\). For the smear use reflection Cauchy–Schwarz and contraction. At each point of the fixed support the padded one-point vector has norm bounded by its norm at the minimum padding, independent of spatial translate and bounded uniformly on the compact character space by continuity of the separated pair. This dominates the integral and gives continuity in \(i\) also after smearing.

For clarity, the spectral measures \(\gamma_i\) of the differenced vectors, pushed to \(u=e^{-E}\), vary weakly continuously on \([0,1]\). Their integer moments \(D_i(n)\) are continuous, and \(D_i(0)\) is bounded. Use polynomial approximation. Every open interval of positive mass for **one** character therefore has positive mass in the averaged measure, by testing with a continuous nonnegative minorant and using full support. The average has no mass on an open interval absent for all. Taking the upper endpoint in \(u\) and using (20) proves (26), including the empty case. No uniformity of the constants in (23) over phases is needed. The selected character has positive spectrum if the cited positive trace short-distance amplitude holds. Otherwise \(H=0\) there, so every ordered two-point function on the time axis would be constant in positive separation, impossible for that amplitude. This also proves \(D_{\rm per}(0)>0\) by (19) and continuity. A gap in just the selected phase could hold with \(\mu_{\rm per}=0\).

**ARGUED.** This changes what would be enough to prove. In the October setting an estimate on this one lattice stress response could do the gap part of S1f without a pressure threshold, without a trace bound in growing spatial volume, and without proving overlap with a particular state. In contrast, for one arbitrary plaquette, one scalar channel or one Wilson loop I find no analogue of (17) forcing (25). Even the positive trace amplitude used above only supplies nontriviality.


### Corollary 3. A test of sign at four separations on finite tori

**CITED for the starting data.** At the same pin, `PublicTheory` 16–46, `PublicWilson` 20–57 and 73–90, `ChallengeSpec` 11–22, `WilsonBridge` 20–45, `HierarchyBridge` 16–55, `YM/Lattice/Scale` 28–41, 60–76, `YM/Extraction/Orders` 20–47, `YM/Source/Construction` 24–44, 64–98, `YM/Extraction/Pairs` 17–19, `YM/Euclid/Null` 80–91, 138–168. Compare row 2322, `library/cmten-infrared-stress.md` 72–125, for the two arcs in \(SU(2)\). I use the literal section and keep ordered pairs, so the following version works for the Wilson action using any of the stated unitary matrix representations.

**PROVED.** Fix the whole October family and a full-mesh, refined-period witness as above. Denote the physical integer period by \(P\), the mesh by \(a=1/h\), the number of time sites by \(n=Ph\), and take the actual \(\beta=\beta(N,p)\), nonnegative on the fine tail by the cited running law. At each anchor use the grade-four token \((4,S.\mathrm{representative}\ 4\ X)\) with the family's own calibrated insertion. Let \(W\) be its sum with \(a^4 f\) on the mesh, for the real smear of row 2322. In that row \(7/16\le s\le9/16,\ |\mathbf x|\le1/32\) on the support. Let \(\Theta\) conjugate and reflect at time zero, reversing every reflected time link. Apply this also to the token. Write \(\tau_k\) for translation forward by \(k\) sites and
\[
  C_{N,p}(t)=\mathbb E_{N,p}[(\Theta W)\,\tau_{ht}W],\qquad
  D_{N,p}(t)=C_{N,p}(t)-2C_{N,p}(t+1)+C_{N,p}(t+2)
\]
for nonnegative integers \(t\) in the separated range. The following criterion is equivalent to \(\mu_{\rm per}>0\) under these hypotheses.

There exists a **fixed** \(0<q<1\) such that for arbitrarily large integers \(j\) there are arbitrarily late refined periods \(P\), and at each such period arbitrarily fine meshes, with an integer \(t\ge j\), \(t+4<P/2\), for which
\[
 \boxed{\quad C_{N,p}(t+3)-(2+q)C_{N,p}(t+2)
                 +(1+2q)C_{N,p}(t+1)-q C_{N,p}(t)\ \le\ 0.\quad}             \tag{27}
\]
The same witness and \(q\) are used throughout. The late \(t\) can depend on both lattice parameters. Then every \(m_i\ge-\tfrac12\log q\). The bound on \(t\) is for convenience of fitting the compact tests. For sufficiency one can allow \(t\) past it while the forward and return arcs remain strictly open through \(t+3\), defining the large shifts directly by translation.

**Proof.** On the spatial-link slice use product Haar. A layer has half the spatial Boltzmann factors at either end, with independent time links integrated. Its transfer \(T\) is positive. Indeed the temporal plaquette weight
\[
 b(g)=e^{-\beta}\exp\{(\beta/d)\operatorname{ReTr}g\}
\]
for a \(d\)-dimensional unitary representation is a uniformly convergent nonnegative combination of characters of tensor powers of that representation plus its conjugate, since twice the real trace is the character of the direct sum. Character kernels of \(g g'^{-1}\) are Gram kernels. Product convolution is therefore positive, and the time links insert the orthogonal projection averaging site gauge transformations. It commutes with convolution by bi-invariance of the comparison kernel under simultaneous endpoint gauge changes. The two half-factors preserve positivity by congruence. The kernel is continuous on compact slices, hence Hilbert–Schmidt. Gluing counts every plaquette once and \(Z=\operatorname{Tr}T^n>0\).

Use slab endpoints \(\ell,u\) with \(0<\ell<u<h\) enclosing the full fixed stencil around the support, possible for every fine mesh. Take the insertion kernel \(B\) by integrating the \(u-\ell\) layers with \(W\), leaving the endpoint slices. It is bounded in modulus by \(\|W\|_\infty T^{u-\ell}\) in kernel notation. Reversing layer order, reversing time links and conjugating gives \(B^*\). For the unsigned pair glue \(B^*T^{2\ell+ht}B T^{n-2u-ht}\) and take the trace. Consequently, for the signed pair,
\[
  D_{N,p}(t)=Z^{-1}\!\!\sum_{\lambda_i,\lambda_b>0}
     |B_{ib}|^2\lambda_i^{2\ell}\lambda_b^{n-2u}
       (1-r_{ib})^2 r_{ib}^{\,t},\qquad
      r_{ib}=(\lambda_i/\lambda_b)^h .                                     \tag{28}
\]
Both empty arcs have positive length at all shifts used. Thus zero eigenvalues drop out, and the sums converge by the original unsigned traces. There is no need for \(B=B^*\) or a ground-state approximation. In particular \(r_{ib}>1\) is **allowed**.

Cauchy–Schwarz gives \(D_{N,p}(s+1)^2\le D_{N,p}(s)D_{N,p}(s+2)\) throughout. Either all these readings vanish or all are positive. Thus (27), which is \(D_{N,p}(t+1)\le qD_{N,p}(t)\), propagates **backwards** to every \(0\le s\le t\). For each fixed \(s\), first take the mesh limit on the permitted meshes, then the refined period limit with \(j\ge s\). The finite list of terms consists of exactly the public separated tests, because \(h\) is integral, the site reflection uses the conjugate mirrored raw label, and every fixed translation fits eventually in the coordinate chart. The reflected label projects to \(X\). This gives \(D_{\rm per}(s+1)\le qD_{\rm per}(s)\). Iteration and (26) prove sufficiency. This argument requires **no** convergence theorem at moving separations.

Conversely choose \(e^{-\mu_{\rm per}}<q<1\). By (20) and (26), \(D_{\rm per}(j+1)\le e^{-\mu_{\rm per}}D_{\rm per}(j)<qD_{\rm per}(j)\) for every fixed \(j\), using the positive spectrum in the selected phase to ensure the average is nonzero. Take the ordered limits in reverse as a choice of thresholds, first periods and then meshes, and use \(t=j\). This proves equivalence. The left hand side can equally be tested in **unnormalized** integrals, since the same positive \(Z\) divides all four.


## A third comparison, with no marked field left in the hypothesis

**ARGUED.** E's independent reserve and A's management of rank suggest asking what a near-resonance can actually cost, subject to both ends of a reading being available. Counting *all pairs* of levels can pay many times for the same state. In a thermal correlation the fourth moment at one end constrains how often it can serve as the other end. This turns out to permit an ordinary matching of two copies of the counting spectrum. The arguments are elementary matrix analysis. The arithmetic insight used here is to charge a scarce direction once and to keep a second reading that enforces this rule. I do not equate the arithmetic length with the entropy or the free energy of the gauge field.

**CITED for related work.** Compare `library/gap-solve21-astra62.md` 11–32, 142–158, 216–223 (a local spatial difference and a relativistic norm test), `library/cmteh-thermalport-astra62.md` 78–114, 118–153, 155–185 (two and four copies for the **full** thermal tail), ZR 37–70 (shifted partition functions). I use a spatial difference, but ask which whole **unmarked spectra** could carry even a single one of its low-energy transitions. The result below is separate from Theorem 2.

### Theorem 3. A matching criterion for every character

**PROVED with the same October hypotheses.** Fix one full-mesh witness as in Corollary 3. On the actual target tori \(n=Ph\) at their own couplings, take a simultaneous eigenbasis of the positive transfer \(T\) and the unitary \(U\) translating the spatial slice by \(h\) sites along axis 1. Thus the shift is one fixed **physical** unit. Alternatively take \(U\) to exchange spatial axes 1 and 2. For positive eigenvalues use
\[
 r_i=(\lambda_i/Z^{1/n})^h,\qquad w_i=r_i^P,\qquad E_i=-\log r_i,\qquad
 Ue_i=z_i e_i,\qquad \sum_i w_i=1,\quad Z=\operatorname{Tr}T^n.
\]
The reference shift of energy is irrelevant. Every repeated eigenvector counts, and \(|z_i|=1\). For a fixed \(\delta>0\) put
\[
  \mathcal M_\delta=
   \sup_{\mathcal P}\ \sum_{(i,j)\in\mathcal P}w_j |z_i-z_j|^2,
       \qquad |E_i-E_j|\le\delta.                                          \tag{29}
\]
Here \(\mathcal P\) is a finite matching from the list of initial slots \(j\) to a second copy of the list, with no repeats on either side. A slot can be used once in each role. The band in (29) is in physical energy units. One may also delete forbidden edges as specified below.

If for arbitrarily late refined periods, on arbitrarily fine meshes at each, \(\mathcal M_\delta\le\epsilon_P\) with \(\epsilon_P\to0\), then **every character has full gap at least \(\delta\)**, with positive spectrum at least in the selected character under the cited trace test. Equivalently for sufficiency use \(\liminf_{\text{refined periods}}\liminf_{N\to\infty}\mathcal M_\delta=0\). No exponential rate on this matching weight is required. No assumption is made that the most probable thermal state carries a specified fraction of the trace.

### Proof

**PROVED, finite inequality.** Use any fixed positive-time word, mollified near each point with separate smooth compact supports which miss each other. For now take all supports at physical times in \((1,b-1)\) for an integer \(b\), with a strict margin. Include its finite Wilson coefficients and all site sums in \(W\). Write \(W^U\) for the transformed cylinder, including the transformation of labels for the exchange. The spatial symmetry acts by conjugation on the slab operator by the Wilson change of variables. Choose \(U\) or its inverse according to the action on functions, which does not affect (29).

Normalize every layer by \(Z^{1/n}\). The marked slab from 0 to \(bh\) steps, padded within these endpoints, gives an operator \(V\). The fixed stencil fits for every sufficiently fine mesh. Write \(R=(T/Z^{1/n})^h\). Then at integer physical time separation \(t\ge0\) the reflected reading for \(W-W^U\) is
\[
 \begin{split}
   F(t)
    &=\operatorname{Tr}\big[(V-UVU^*)^* R^t (V-UVU^*)R^{P-2b-t}\big]\\
    &=\sum_{i,j} |V_{ij}|^2 |z_i-z_j|^2\, w_j r_j^{-2b}(r_i/r_j)^t .        \tag{30}
 \end{split}
\]
Here \(P>4b+1,\ t<P-2b\). The padding gives at least one empty layer at each boundary of \(V\), killing any null slots even at \(t=0\). The two short-distance controls we need, for the **untransformed** \(V\), are
\[
 \begin{split}
  \widetilde C_0&=\operatorname{Tr}(VV^*R^{P-2b}),\qquad Q=V^*V,\\
  C_4&=\operatorname{Tr}(Q R Q R^{P-4b-1})
      =\sum_{j,k} w_j r_j^{-4b-1}r_k |Q_{jk}|^2 .                            \tag{31}
 \end{split}
\]
They are positive two- and four-copy readings. The first uses the slab read backwards with conjugation, i.e. the reflected word translated by \(b\). The second repeats the pair after \(2b+1\) units. The strict interior padding separates even the neighboring slabs. All cyclic identities follow by the same finite Haar gluing as (28). Fixed integer shifts make every copy an exact public test for sufficiently large periods, with no limit needed for moving supports.

In (30), \(E_i-E_j>\delta\) contributes at most \(e^{-\delta t}F(0)\). For \(E_i-E_j<-\delta\) rewrite the weight as \(w_i r_i^{-2b}(r_j/r_i)^{P-2b-t}\). This part costs at most \(4 e^{-\delta(P-2b-t)}\widetilde C_0\). This treats the other thermal path even when there is a large population of excited states on it.

For the remaining terms split the columns \(j\) into bins \(J_l\) with \(l\delta\le E_j<(l+1)\delta\), \(l\ge0\). Write \(d_l=e^{-l\delta}\), let \(\Pi_l\) project to the bin and set \(B_l=d_l^{-b} V\Pi_l\). Each bin is finite because the transfer is compact at positive eigenvalues. The resonant part of (30) is bounded by \(e^{(2b+t)\delta}\) times
\[
        \sum_l\sum_{\substack{j\in J_l,\ i\\ |E_i-E_j|\le\delta}}
                 w_j |z_i-z_j|^2 |(B_l)_{ij}|^2 .                           \tag{32}
\]
We must not suppose the \(w_j\)'s in one bin are comparable. Their ratios can be exponential in \(P\).

Split \(B_l=B_l^{\rm lo}+B_l^{\rm hi}\) by singular values at \(K>0\), retaining the values at most \(K\) in the first part. Use \(|x+y|^2\le2(|x|^2+|y|^2)\). For the high part the positive matrix inequality
\[
          (B_l^{\rm hi})^* B_l^{\rm hi}\le K^{-2}(B_l^*B_l)^2
\]
gives, **with the weight still on each individual column**,
\[
 \begin{split}
 \sum_l\sum_{j\in J_l} w_j \|B_l^{\rm hi}e_j\|^2
   &\le K^{-2}\sum_l\sum_{j,k\in J_l}
                         w_j d_l^{-4b}|Q_{jk}|^2\\
   &\le e^\delta K^{-2} C_4 .                                               \tag{33}
 \end{split}
\]
Indeed \(r_j\le d_l\), \(r_k/r_j\ge e^{-\delta}\) in the same bin. No individual entry estimate of \(V\) would pay for the sum this way.


For the low part restrict the entries to the displayed pairs in (32). The nonnegative matrix of squared moduli has each column sum at most \(K^2\), by the operator norm. A given row can receive columns from at most three bins, so its sum is at most \(3K^2\). Divide by \(3K^2\). On any finite submatrix a nonnegative matrix with row and column sums at most one has cost at most the largest matching cost, with the same permitted edges and edge prices \(w_j|z_i-z_j|^2\). To see this, use a cycle of fractional entries if there is one, or a maximal path between leaves in a nontrivial tree of fractional entries. Internal sums are unchanged by alternating plus and minus perturbations. The endpoints in the tree have slack since an incident entry equal to one precludes any fractional neighbor. Move in a direction not decreasing cost until an entry becomes zero or one. In the tree the end sum can reach one only when its sole fractional entry does. Repetition yields an integral matching. Take increasing finite submatrices to cover infinite lists. Thus the low contribution before the factor two is at most \(3K^2\mathcal M_\delta\).

Combining the estimates yields the completely finite-torus inequality
\[
 \begin{split}
 F(t)\le{}& e^{-\delta t} F(0)
       +4 e^{-\delta(P-2b-t)}\widetilde C_0\\
     &+ e^{(2b+t)\delta}
          (6K^2\mathcal M_\delta+8 e^\delta K^{-2} C_4).                     \tag{34}
 \end{split}
\]
One may restrict (29) to any edges known to include the support of \(V\) for the required tests. Indeed if \(V_{ij}=0\) use zero for the original entry in (32) **before** estimating with the two split matrices. The split itself need not retain the zero. For example for the translation reading in \(SU(2)\) take simultaneous eigenbases also for the three electric cuts. The unitary shifts commute with the cuts on physical vectors since translating a cut changes it by a vertex gauge transformation. A cut can be placed away from the spatial support of every fixed nonwrapping test and its stencil on sufficiently large tori. Apply that cut through the slab, preserving the weight and the test, and use gauge invariance at both boundaries to move it back. Thus \(V\) preserves the electric label and it suffices to allow same-label pairs. The unpruned theorem does not require a nontrivial center.

**PROVED, passage to the phase.** Keep the word, \(b,t,K\) fixed. First take the full mesh limits along each good subset for the given period, then the cofinal refined-period limits. For (30)–(31) only the two finite lists of shifted marks and the fixed four-copy list occur, so their limiting readings exist by the cited separated-test clauses. In particular \(C_4\) and \(\widetilde C_0\) have finite iterated limits. Let \(K\to\infty\) **after** these limits. Then in the periodic table
\[
                 F_{\rm per}(t)\le e^{-\delta t}F_{\rm per}(0)
                 \quad(t=0,1,2,\ldots).
\]
By shrinking the individual test supports afterwards, the same holds for each positive-time point word at times above one, using smoothness on the separated configurations. In a pairing the points in a transformed copy need not avoid points of the original copy before reflection. In each expanded term one copy lies on either side of the plane. A linear combination of labels or a product word of mixed degrees causes no problem.

For one such point word apply the full-support argument of (26) to the nonnegative heat measures of the difference vectors \(v-Uv\). Here \(U\) is the corresponding continuum spatial operation on each OS space. The cited symmetries and the Gram law make it unitary and commuting with heat. The bound on the averaged integer moments excludes support at \(u>e^{-\delta}\) for every character. Hence on the spectral subspace \(0\le H<\delta\), \(U\) acts as the identity. Indeed the projection of \((1-U)v\) vanishes for all the above words. Their span is dense, since time translation by two acts by the injective self-adjoint \(e^{-2H}\) with dense range and sends the original dense point domain into this span. The vacuum can also be included separately.

For the exchange reading this forces invariance there under all spatial shifts in the \(e_1-e_2\) direction. Conjugating translation along the first axis by that exchange gives translation along the second, and the subspace is translation invariant. Thus in either version the subspace is fixed by at least one nonzero translation \(\mathbf a\). On the physical space it follows that joint support at \(0<E<\delta\) is confined to \(\mathbf p\cdot\mathbf a\in 2\pi\mathbb Z\). The joint attachment is explicit in `YM/Next/BOUNDARY/Core` 154–161, 198–213, with `YM/OS/Dynamics` 57–61 and the earlier citations. A support point in that open band stays there under sufficiently small boosts parallel to \(\mathbf a\). Its projection on \(\mathbf a\) has nonzero rapidity derivative of absolute value \(|\mathbf a| E\) at zero. This contradicts the discrete set, since joint support is Lorentz invariant by covariance of translations. Hence the band is empty. This proves Theorem 3.

### What one can measure without any marked insertion

**PROVED.** On either choice of \(U\), write \(Z_U=\operatorname{Tr}(UT^n)\), the same Wilson partition function with the top slice glued by that spatial symmetry. It is real and positive by the kernel integral, at most \(Z\) by the trace expansion. Then
\[
 \Theta_U=\sum_i w_i|1-z_i|^2=2(1-Z_U/Z),\qquad
 \mathcal M_\delta\le 2(1+e^{\delta P})\Theta_U .                            \tag{35}
\]
Use \(|z_i-z_j|^2\le2(|1-z_i|^2+|1-z_j|^2)\), \(w_j\le e^{\delta P}w_i\) on a permitted pair and charge each endpoint at most once. Thus \(\Theta_U\le e^{-\nu P+o(P)}\) in the same cofinal order implies \(m_i\ge\nu\), by taking \(\delta<\nu\) and then letting it increase. Neither equality of limits on different tori nor a continuum stress normalization is needed for this step. In (35), inside any class preserved by all insertions, one may replace 1 by a separately chosen unit phase for that class and sum the weighted errors. The classes may carry different static translations.

**PROVED, a sign-free count for the exchange.** Partition physical energy into bins of width \(d\). Let \(N_+,N_-\) be the exchange multiplicities in a bin. Add the \(k=\min(N_+,N_-)\) largest \(w\)'s in **each** sign list. Sum these costs over all bins, calling the result \(B(d)\). Four times this is exactly (29) restricted to pairs within bins, since the phases have squared difference four between signs and either orientation can be matched independently. It is at most \(\mathcal M_d\). Conversely take \(d>2\delta\), and a second partition displaced by \(d/2\) (allow a partial initial bin at zero). Every pair at distance at most \(\delta\) lies together in at least one partition. Hence \(\mathcal M_\delta\le4[B(d)+B_{\rm displaced}(d)]\). These bounds can use a common arbitrary energy origin. They turn the sign version into a question about two ordinary counting functions with their multiplicities, preserving the physical energy scale.


**PROVED, strength and limitations of the input.** The matching test can be strictly cheaper than an exponential thermal estimate on abstract transfers. Take \(P+1\) sites in the configuration space of a finite-state model, \(U\) transposing two of them and \(T=sI+(1-s)\Pi_{\rm const}\) with \(s=\exp(-1/(hP^2))\), where \(\Pi_{\rm const}\) projects onto the uniform unit vector. The kernel is strictly positive, the top simple, and \(s^{Ph}=e^{-1/P}\). Only one vector is odd. The maximal weight of a slot is \(1/(1+P e^{-1/P})\), so \( \mathcal M_\delta\le 8/(1+P e^{-1/P})\) for every \(\delta\). Yet \(\Theta_U=4e^{-1/P}/(1+P e^{-1/P})\) is not exponentially small, the physical transfer gap vanishes, and the full excited trace grows. This is a test of the finite sufficient hypotheses. It does not have the nontrivial relativistic limit assumed in the conclusion. Conversely if there is a single near-resonant odd state with positive thermal fraction and a nearby even state, it is dangerous even if the latter has tiny individual thermal probability. The edge is oriented.

The bound is sharp qualitatively for the information used about \(V\). For any finite matching in (29) put \(V_{ij}=r_j^b\) on it and zero elsewhere. The ordinary untransformed forward reading is at most one, \(\widetilde C_0\le e^{2b\delta}\), and \(C_4\le1\) since \(Q\) is diagonal with entries \(r_j^{2b}\) on the initial slots. The resonant part at zero in (30) realizes the full matching cost. An improvement in this class would need information on actual local \(V\)'s. This partial isometry with weights is not asserted to be a Wilson insertion.

### Theorem 4. It suffices to exclude one open patch away from the origin

**PROVED.** Use the translation version. Fix an energy \(E_0\in(0,\pi)\) in the units above and \(0<\eta<\min(E_0,\pi-E_0)\). Use the following much smaller set of edges:
\[
    |E_i-E_j-E_0|<\eta,\qquad
    E_0-\eta< |\arg(z_i\bar z_j)| < E_0+\eta .                               \tag{36}
\]
Use principal absolute angle. Ask that the supremum over matchings of just \(\sum w_j\) on these edges tend to zero with the quantifiers of Theorem 3. Then the full gap in every phase is at least
\[
                         \sqrt{E_0^2-(E_0-\eta)^2}.                         \tag{37}
\]
The same physical shift and direction are used at every cutoff. The energy here is an **increment** between levels. In particular it is permissible to leave every transfer at very small energy difference uncontrolled. No statement that (36) is unlikely follows just from the relativistic bound \(E\ge|\mathbf p|\). The rectangle contains points strictly inside the allowed cone.

**Proof.** With \(W,V\) as above take the finite positive measure with entries
\[
       w_j r_j^{-2b}|V_{ij}|^2
       \quad\hbox{at}\quad
       (u,z)=(r_i/r_j,\ z_i\bar z_j).
\]
Its mass on (36) tends to zero in the indicated iterated sense. Indeed the bound (32)–(33) and its low singular value argument apply with bin width \(E_0+\eta\), factor \(|z_i-z_j|^2\) replaced by one, and \(t=0\). The matching proof takes any restriction of the rows and columns to allowed edges. Its error is bounded by a constant times \(K^2\) times the hypothesized matching weight plus a constant times \(K^{-2} C_4\).

For nonnegative integers \(t\) and all integers \(k\), the moment \(u^t z^k\) is the unsigned pair with the second word translated in time by \(t\) and in space by \(k\) units, up to a consistent reversal of the spatial axis. Use the same trace calculation as (30) on the two distinct words. For each fixed \(t,k\) these are convergent separated tests. The real-time spectrum of the finite-temperature expression can have \(u>1\), so it would be wrong to assume a priori a compact moment problem. Push \(u\) to \(\min(1,u)\). The change of any such moment tends to zero. On \(u>e^\epsilon\) the reverse estimate in (34) without the factor four bounds even the \(u^t\) integral by \(e^{-\epsilon(P-2b-t)}\widetilde C_0\). On \(1<u\le e^\epsilon\) use \((e^{\epsilon t}-1)\) times the original total mass, bounded in the ordered limit by the ordinary reflected norm. Send \(\epsilon\) down to zero.

The resulting compact measures thus give, against each continuous function on \([0,1]\times\mathbb T\), the periodic OS matrix element of that function of \(e^{-H}\) and the one-unit translation. Indeed polynomials in \(u,z,\bar z\) are uniformly dense by the Stone–Weierstrass theorem, and each error is bounded by the uniform error times a bounded mass. Equivalently one can first pass all polynomial moments and the mass, without defining any joint limit of measures on a moving torus. Testing by nonnegative continuous functions supported inside (36) gives zero in the limit. The replacement of \(u\) by its minimum with one never changes this patch.

As in (34), mollify down to a point word **after** the limits, using convergence of every fixed polynomial and of the total mass. For each such word these same moments on the periodic space are the averages of the corresponding moments in the characters, continuous in the character. Uniform approximation and full support show that each positive phase measure also vanishes on the patch. By density and the joint attachment, there is no joint physical support point projecting to it. Any nonzero forward Lorentz orbit of invariant mass \(m'<\sqrt{E_0^2-(E_0-\eta)^2}\) contains a point with energy \(E_0\) and momentum entirely along the chosen axis of magnitude \(\sqrt{E_0^2-(m')^2}>E_0-\eta\). Rotate and boost to it, using a longitudinal rescaling for the null case. It is in the open patch, with no folding at \(\pi\). This contradiction excludes every such orbit. All positive energies are at least as large as their invariant masses, proving (37).

**PROVED, two easy upper bounds on the required matching.** Put \(\theta_i=|\arg z_i|\) and choose \(0<d<E_0-\eta\). Write \(\mathbb P_P\) for individual-slot probabilities \(w_i\). The required supremum is at most
\[
 \mathbb P_P(\theta>d)
     + e^{(E_0+\eta)P}\,
       \mathbb P_P(\theta>E_0-\eta-d).                                      \tag{38}
\]
Indeed either the start angle exceeds \(d\), or the endpoint exceeds \(E_0-\eta-d\) by the circle triangle inequality. Each endpoint is used at most once. Thus typical momenta need only concentrate in a small arc without a rate, but using the second bound costs a strict exponential excess in the far tail. The probabilities can be obtained by finite character inversion from the shifted partition functions. With \(Z_{U^k}=\operatorname{Tr}(U^kT^n)\) the probability of \(z=e^{2\pi i l/P}\) is \(P^{-1}\sum_{k=0}^{P-1}e^{-2\pi i lk/P}Z_{U^k}/Z\), by the geometric sum. This version does not require knowing individual transfer eigenvalues.


### Relation to the older one-cube entrance, including groups with trivial center

**CITED.** `library/gap-phi-engine-astra62.md` 35–74 gives the positive counting-trace contraction, in particular the stated \(1/100,70\) constants. `library/cmtew-crux-fable-5-2.md` 51–96 gives the last-direction alternative (2). `library/cmteh-thermalport-astra62.md` 11–54 gives the non-dyadic comparison. These are earlier work. The following is a hand route from that pressure hypothesis through (35) and (34) to the gap for any of the unitary groups of `PublicTheory` 16–46, on the concrete October declarations above. The arithmetic constants of the old contraction can be dispensed with by allowing a sufficiently small universal threshold.

**PROVED.** At one fixed coupling, rectangular positivity in each direction follows by exactly the layer proof of (28), using the real trace in the given representation. For the log integral \(F\) and the doubling \(D_i\) of a side let \(d_i(x)=2F(x)-F(D_i x)\) and \(A(x)=16F(x)-F(2x)\). Then \(d_i\ge0\) and \(A\) is the sum of successive \(d_i\)'s with decreasing powers of two as coefficients. A direction used last therefore has its pre-doubling loss at most \(A\). For completeness, \(e^{-d_i}=\sum p_j^2\) with individual thermal probabilities \(p_j\) at that time length. A further doubling replaces them by \(p_j^2/\sum p_j^2\). Squaring the sum of products over unordered pairs bounds the sum of their squares. Thus
\[
  1-\exp(-d_i(D_i x))\le (e^{d_i(x)}-1)^2/2.
\]
For small \(A(x)\) this gives \(d_i(2x)=O(A(x)^2)\) by taking \(i\) last. The exact identity \(A(D_i x)=2A(x)-16d_i(x)+d_i(2x)\) keeps \(A=O(A(x))\) through the finitely many intermediate shapes, and expanding \(A(2x)\) along them gives \(A(2x)\le C A(x)^2\) with a universal \(C\) on a universal sublevel. This argument uses actual multiplicities.

Write \(s=A(D^4)\), with \(D\ge3,\ D\le r h\), and assume \(Cs\le q<1\) uniformly in the invariant sublevel. Then \(A((2^kD)^4)\le C^{-1}q^{2^k}\). At the target \(n=Ph\) put \(Y=2^kD\le n<2Y\) for large periods. The per-site pressure \(p_x=F(x^4)/x^4\) is decreasing by the counting-norm argument for (7). Thus
\[
 A(n^4)=16n^4(p_n-p_{2n})\le16n^4(p_Y-p_{4Y})
         =O(q^{2^k}).
\]
For the target time fold \(d\le A(n^4)\), the largest individual probability is at least \(\sum w_j^2=e^{-d}\). Its vector is unique for large \(P\), and invariant under spatial symmetries by positivity. Indeed taking absolute value can only increase the top Rayleigh quotient of the positive kernel. The nonnegative maximizer on this line is fixed. Consequently \(\Theta_U\le 4(1-e^{-d})=O(\exp(-P\log(1/q)/(2r)))\). By (35) all phase gaps are at least \(\log(1/q)/(2r)\). With the cited explicit contraction take \(q=7/10\) at the threshold (1). There is no reliance on changing the coupling when changing boxes.

In this stronger pressure case even the phase readings agree. To see it directly, for any fixed \(W\) as in (30), center by its finite periodic mean, including the matching empty-slab subtraction in \(V\). Then \(\operatorname{Tr} V R^{P-b}=0\). For the pair with \(V\) in place of the difference, the wrap \(j\ne0\) contribution is at most \((\sum_{j\ne0}w_j)^{1/2}\) times the square root of its four-copy reading at that fixed \(t\). In fact set \(Q_t=V^*R^t V\), use Cauchy–Schwarz on \(\sum_{j\ne0}r_j^{P-2b-t}(Q_t)_{jj}\), and keep the diagonal in \(\operatorname{Tr}(Q_t R Q_t R^{P-4b-2t-1})\). The four copies again have fixed separated supports. The diagonal \(i=j=0\) contribution also vanishes, since
\[
 |V_{00} r_0^{P-b}|^2\le
 \Big(\sum_{j\ne0}w_j\Big)\sum_{j\ne0}r_j^{P-2b}|V_{jj}|^2
\]
and \(w_0\to1\). The \(j=0,\ i\ne0\) terms decay relative to the initial reading by \(\max_{i\ne0}(w_i/w_0)^{t/P}\). In the ordered limits the centered periodic pairing therefore tends to zero as \(t\to\infty\). Approximate point words as before, then take large time. The limit dominates the phase variance of the point expectation by the phase vacuum projections, so every such variance is zero. Full support and continuity give equality for all characters. Translate arbitrary fixed separated words into the allowed time window. This supplies the pressure-to-spectrum implication at the group scope of S5, conditional on the cited construction, for **each** group with its own entrance. It neither verifies all the construction proofs nor proves an entrance for any of the groups.


## A quantitative consequence of changing frames

**ARGUED.** The pole in the reciprocal argument of Theorem 1 suggests trying actual oscillatory cancellation at high frequency, instead of only a compactness contradiction. Two obstacles are that we know no smooth dependence of the individual energy levels on the side, and that Fourier separation into many residues looks very expensive in the crossed frame. A determinant keeps all residues on one object. The expense of accessing an individual factor then drops out. This uses ordinary complex analysis, a different application of the simultaneous comparison idea.

### Theorem 5. A bound as the energy ceiling rises

**PROVED from the same SA inputs as Theorem 1.** Fix a compact physical range of spatial sides. For every \(\epsilon>0\) a constant \(C_\epsilon\) exists such that, for every fixed \(E\ge0\) and all sufficiently late cutoffs depending on \(E,\epsilon\), all the slots of (3) obey
\[
             \log(2+|m_{i,\alpha}|)\le C_\epsilon(1+E)^{3/4+\epsilon}.
                                                                                \tag{39}
\]
In every subsequential limiting counting spectrum on these boxes this holds at **all** energies with the same constant. Thus at every positive physical time all moments in integer momentum of the limiting heat trace are finite, uniformly on compact positive ranges of sides and time. This last conclusion is for the limiting lists. I do not pass a growing unbounded insertion through the cutoff limit. No assertion of a linear dispersion bound is made.

**PROVED, preparation.** Keep the two spectator sides in a compact physical range and let \(x,y>0\) denote the variable space and time lengths in physical units. On any subsequence we may extract further to take limits of the ordinary bulk traces with translation by a fraction \(\alpha\) of the variable space side, locally uniformly in \(x,y,\alpha\), writing
\[
 H(x,y,\alpha)=\sum_i u_i(x)^y e(m_i(x)\alpha),\qquad
 S_m(x,y)=\sum_{i:m_i(x)=m}u_i(x)^y .                                       \tag{40}
\]
Here and below \(e(a)=\exp(2\pi i a)\). Use rounding of the lengths and of the displacement on the original lattice. The compact bounds, Theorem 1 and Corollary 1 give sequential equicontinuity, hence the extraction by a countable dense set and finite nets. At each \(x\) the lists follow by taking decreasing positive slots with their labels as before. The positive power sums with Fourier inversion identify the same lists for any choice of approximating sides. No labeling through a crossing in \(x\) is assumed. Only one varying spatial direction is needed.

A useful refinement of (7) is, for each \(\rho>0\),
\[
                   \log W\le C_\rho Q^{4+\rho}\, V/N^4                       \tag{41}
\]
when the minimum side is at least \(cN/Q,\ Q\ge1\) fixed before the cutoff. Indeed in that proof take \(h=\lceil(1+\rho/8)\log_L Q\rceil+h_0\). The extra \(Q^{\rho/8}\) absorbs the rounding and the \(1/100\) power, and the factor \(1+\log(W_*+2Bh)\) costs at most a constant times \(Q^{\rho/2}\). This also bounds diagonal traces up to constants with the corresponding minimum and physical volume, by (8). All estimates below with constants depending on \(\rho\) are uniform in the extracted limit and in the choice of spectators in the compact range.

### Keeping a complex bound after exact Fourier separation

**PROVED.** Let \(q\ge1\) be an integer and \(t\) in a fixed compact positive range times \(1/q\). Then on a fixed compact positive \(x\) interval,
\[
      |S_m(x,t)|\le e^{C_\rho q^{3+\rho}},\qquad
      {\rm Lip}_x S_m(\cdot,t)\le e^{C_\rho q^{3+\rho}}
                 \qquad \text{for every }m.                              \tag{42}
\]
The actual argument gives holomorphy on a complex neighborhood. The first bound alone follows from (41).

For a residue modulus \(Q\), and an integer \(j\ge1\), take \(H(x,jt,p/Q)\). This function of \(x\) extends holomorphically to \(\Re x>0\). Reduce \(p/Q\) and apply the change of basis of Step 1 on divisible approximants. With reduced denominator \(Q'\) it is \(H(Q'jt,x/Q',h'/Q')\) there, with \(h'\) the inverse numerator, or zero at denominator one. The latter series in (40) converges absolutely on compact subsets since all positive real powers are summable. Its absolute value on any fixed compact subset is at most \(\exp(C_{\rho,Q} q^{3+\rho}j)\), by (41) on the crossed shape. Its physical volume is \(O(j/q)\), with a minimum length bounded below by a constant depending on \(Q\) times \(1/q\). In the **unshifted** case \(Q=1\) the constant has no dependence on the residue modulus.

Let \(a_{l,j}(x)\) be the Fourier average over these fractions selecting \(m_i\equiv l\bmod Q\), and use \(a_{*,j}\) for the unshifted total. For any such index form the series
\[
  D_l(x,z)=\exp\left(-\sum_{j\ge1}a_{l,j}(x)z^j/j\right)
              =\sum_{n\ge0}c_{l,n}(x)z^n .                                  \tag{43}
\]
It is initially valid on a small disk depending on the bounds. The coefficients are holomorphic in \(x\), with \(|c_{l,n}|\le\exp(C_{\rho,Q} q^{3+\rho}n)\) on compact sets for \(n\ge1\), by Cauchy on a circle of half the guaranteed radius. The same holds for \(l=*\) with constant independent of \(Q\). On the positive real axis these are products \(\prod_i(1-z u_i(x)^t)\) over the indicated slots. Hence for \(0<\alpha\le1\)
\[
 |c_{l,n}(x)|^\alpha
       \le \frac{\left(\sum_i u_i(x)^{t\alpha}\right)^n}{n!}
       \le \frac{\exp(C_{\rho,\alpha} q^{3+\rho} n)}{n!}                       \tag{44}
\]
uniformly for real \(x\) in the compact range. Expand the elementary symmetric functions and use subadditivity of the \(\alpha\)-power. The sum in (44) can include all slots.


Apply the maximum principle for \(\log|c_{l,n}|\) on upper and lower half-disks with real diameters slightly inside the positive real axis. In a concentric disk of half the radius the harmonic weight of the diameter is bounded below by an absolute \(c>0\). For instance, after putting the endpoints at \(\pm1\), \(w=(1+z)/(1-z)\) maps the upper half-disk to the first quadrant and that weight is \(1-2\arg w/\pi\). One can use the two constant boundary bounds ignoring the endpoints by first adding arbitrarily small positive multiples of \(\log(2/|z\pm1|)\) to the harmonic majorant on the unit half-disk. Use (44) on the diameter and the previous complex bound elsewhere. Taking \(\alpha\) small enough gives throughout the smaller disks
\[
  |c_{l,n}(x)|\le \frac{\exp(C_{\rho,Q} q^{3+\rho} n)}{(n!)^4}.               \tag{45}
\]
Again \(Q\) is unnecessary for \(*\). This gives entire functions in \(z\), with
\(\log\max_{|z|=R}|D_l(x,z)|\le A_l R^{1/4}\), \(A_l=\exp(C_{\rho,Q} q^{3+\rho})\), by bounding the series by the fourth power of an exponential series. The identity \(D_*=\prod_{l\bmod Q}D_l\) holds first near zero by (43), hence everywhere.

Here is why the constant in (42) has **no \(Q\)**. For fixed complex \(x\) in these disks the number \(n_*(r)\) of zeros of \(D_*\) in \(|z|\le r\), with multiplicity, is at most \(C A_* r^{1/4}\). Indeed the mean of \(\log |D_*|\) at radius \(R\) avoiding zeros is \(\sum_{|\zeta|<R}\log(R/|\zeta|)\), by removing these zeros with disk Blaschke factors and using the harmonic mean property and \(D_*(0)=1\). Take \(2r\le R\le3r\). There are thus no zeros below \(c' A_*^{-4}\), and integration of \(n_*(r)/r^2\) gives
\[
                         \sum_{\zeta\text{ of }D_*}|\zeta|^{-1}
                              \le C' A_*^4 .
\]
Each \(D_l\) has a submultiset of these zeros. Its logarithmic derivative at zero is exactly \(-\sum_{\zeta\text{ of }D_l}1/\zeta\). For detail, remove the zeros inside radius \(R\) as above. Each factor contributes \(-1/\zeta+\bar\zeta/R^2\) to that derivative. The zero-free remainder has a holomorphic log with real part at most \(A_lR^{1/4}\) on the boundary and nonnegative mean there. The first Fourier coefficient bounds its derivative at zero by \(O(A_l R^{-3/4})\) since the mean absolute value is at most twice that upper bound on the real part. The sum of the \(\bar\zeta/R^2\) terms tends to zero as well. Send \(R\) to infinity at **fixed** modulus. Thus \(|a_{l,1}(x)|\le C' A_*^4\). Finally take \(l=m\bmod Q\) and let \(Q\to\infty\). On real \(x\) summability in (40) gives pointwise convergence to \(S_m(x,t)\). Uniform complex bounds imply the asserted derivative bound on real subintervals by Cauchy and give holomorphic subsequential limits there, identified on the real interval. This proves (42). The intermediate constants depending on \(Q\) can be extremely large.


### A moving shear, with one stationary phase estimate

**PROVED.** Fix a nonnegative smooth cutoff \(\chi\) of compact support in \(x>0\), identically one on a neighborhood of the desired interval. Let \(\kappa\) be a real, even, nonnegative smooth bump supported in \([-1,1]\), with integral one and nonnegative Fourier transform. Take the autocorrelation of a nonnegative smooth unit bump supported strictly inside \([-1/2,1/2]\). For \(M=|m|\ge1,\ 0<\sigma\le1/(4q)\) put
\[
 I_m=\Re\int\chi(x)\int
    \sigma^{-1}\kappa((r-1/q)/\sigma)e(-m(r-1/q))
         H(x,xr,r-1/q)\,dr\,dx .
\]
At \(r=1/q\) the shift vanishes. Freeze just the heat factors there, keeping the phases. The real part of the linear term integrates to zero because each cosine and the bump are even. The second derivative of each \(u_i^{xr}\) is \(x^2(\log u_i)^2u_i^{xr}\). Its sum is at most \(\exp(C_\rho q^{3+\rho})\) on the support, by splitting at \(u_i=1\) and absorbing log powers by a smaller or larger positive time of comparable size in (41). In the frozen expression every frequency contributes nonnegatively, including all the weight of label \(m\). Thus
\[
 I_m\ge\int\chi(x)S_m(x,x/q)\,dx
                   -\sigma^2\exp(C_\rho q^{3+\rho}).                         \tag{46}
\]

For the upper bound return to **integer** geometry before passing to the limit. Put \(x=2ql/N,\ y=s/N,\ r=y/x\), with integer \(l,s\). The generators of the very same sheared lattice in (46) can be taken as
\[
   (2ql,0),(s-2l,s)
     \quad\text{or}\quad
   (qs,qs),(2l-s,-s).
\]
The second pair is obtained by adding \(q\) times the old second generator to the first and negating the second. The last vector is \(l(1,-1)+(l-s)(1,1)\). So the diagonal expression (6) has positive powers \(d_j(qs)^{l/N}\) and phases \(e(\pm\nu_j(l-s)/(qs))\). There is no sign from an odd normal step here.

Use the sum with weight \(2q/N^2\) for \(dx\,dy\), including \(1/x\) for \(dr=dy/x\) at fixed \(x\). The ordinary readings converge to the integral by (40). On the diagonal side hold \(s\) fixed. For each \(j\) the oscillatory factor in \(l\), apart from a constant phase, is
\[
                e\!\left(-\frac{m s}{2q l}\ \pm\
                                        \frac{\nu_j l}{qs}\right).
\]
On \(l\asymp N/q,\ s\asymp N/q\), the absolute second derivative of the phase in turns is comparable to \(M q/N^2\). The potentially uncontrolled diagonal momentum has dropped out. For fixed \(q,M\) and all sufficiently large \(N\), every partial sum over an interval here has modulus \(O(N/\sqrt{Mq}+1)\), uniformly in \(\nu_j\).

Here is the elementary estimate. First differences of the phase are monotone, with increments in absolute value comparable to \(M q/N^2\) and total range \(O(M/N)<1\) eventually. Remove differences within \(\sqrt{M q}/N\) of an integer. This costs \(O(1+N/\sqrt{M q})\) terms in a bounded number of intervals. On each remaining interval use
\(e(f(l))=(e(f(l+1))-e(f(l)))/(e(f(l+1)-f(l))-1)\).
The reciprocal denominator has sup norm and total variation \(O(N/\sqrt{M q})\), by monotonicity on a unit period with those endpoints excluded and the formula in terms of the cotangent. Summation by parts gives the assertion, including after shortening the interval.

The smooth scalar weight at fixed \(s\), including \(1/x\) and the rescaled bump, has supremum and total variation \(O(1/\sigma)\) since \(y/x\) is monotone in \(x\). Each heat factor \(d_j(qs)^{l/N}\) is monotone in \(l\), so it costs at most a constant times its two endpoint values after partial summation. Use a fixed enclosing compact interval in \(x\) with positive lower endpoint. The endpoint sums are bounded by \(\exp(C_\rho q^{3+\rho})\) from (8), (41), rounding the endpoints outwards if needed. The physical diagonal lengths are comparable to \(1/q,1\) and volume to \(1/q\). There are \(O(N/q)\) possible \(s\). Multiply by \(2q/N^2\) and send \(N\to\infty\) at fixed parameters to obtain
\[
               |I_m|\le \frac{\exp(C_\rho q^{3+\rho})}{\sigma\sqrt M}.
\]
In particular no continuum bound for diagonal momentum was used. Taking \(\sigma=M^{-1/6}/(4q)\) in (46) gives
\[
             \int\chi(x) S_m(x,x/q)\,dx
                      \le \exp(C_\rho q^{3+\rho}) M^{-1/3}.                 \tag{47}
\]
Take \(t=c_*/q\) with \(c_*\) larger than the upper endpoint of the support. Then \(S_m(x,t)\le C S_m(x,x/q)\) there since the full top \(u_1\) is bounded on that compact range. A nonnegative function bounded by \(B\) with Lipschitz constant \(B\) and value \(v\) at an interior point stays at least \(v/2\) on an interval of length \(c v/B\) in the neighborhood where \(\chi=1\), with \(c>0\) fixed by the margin. Apply (42) and (47). Thus for every \(x\) in the desired interval,
\[
                S_m(x,c_*/q)\le \exp(C_\rho q^{3+\rho}) M^{-1/6}.
\]
A slot at physical energy at most \(E\) in vacuum units contributes at least \(e^{-c_* E/q}\), since the full bulk top is at least one. We obtain
\[
                 \log M\le C_\rho( q^{3+\rho}+ E/q).
\]
Take an integer \(q\) comparable to \((1+E)^{1/(4+\rho)}\), then use \((3+\rho)/(4+\rho)\downarrow3/4\) as \(\rho\downarrow0\). This proves (39) on every limiting list.

If (39) with a slightly enlarged constant failed at arbitrarily late cutoffs for a fixed \(E\), pass to a subsequence with the proposed offending slot of fixed index, limiting lengths, positive limiting weight and, by Theorem 1, fixed integer momentum. It would contradict the just-proved bound. For moments on the limit choose \(\epsilon<1/4\) and absorb any fixed power of momentum into half the positive time in the summable heat trace. This finishes the proof.

**ARGUED.** This is a regularity gain for finite physical boxes. It gives no estimate of the form (38) uniform as the box grows. Even an exactly relativistic branch with \(E=|\mathbf p|\) meets the large-energy restriction (39) at fixed side. The additional strict cost at order-one physical energy is precisely where the high-frequency argument stops.

## Which methods transfer, and which fail

**ARGUED throughout this section except where marked.** The numbered pointers are to [reading.md](reading.md), including its primary **CITED** sources. I distinguish using a theorem with its actual hypotheses, borrowing a proof operation and giving an obstruction to a particular operation. I found no derivation of a positive mass from a height theorem. Here are more specific verdicts.

### What a literal arithmetic application could see

**PROVED, a limited point of contact.** Even the \(SU(2)\) Wilson lattice has an algebraic part. Expand the nonconstant exponential of the scalar quaternion coordinate on each face, stopping at any finite degree. The integrated coefficients are rational. Indeed multiplication and inversion of unit quaternions are polynomial with integer coefficients in the real coordinates. For uniform measure on the unit three-sphere, odd moments in any coordinate vanish by reflection. For even exponents \(2a_i\) their joint moment is
\[
              \frac{\prod_i(1/2)_{a_i}}{(2)_{\sum a_i}}
\]
with rising factorials. Integrate the same monomial against \(e^{-|x|^2}\) by polar coordinates and by separating coordinates, and integrate by parts for the gamma ratios. Product Haar and the factorials in the series prove the assertion. Cutting the lattice instead leaves rational tensors of monomial coefficients. This is one place where an arithmetic size or divisibility question would be literal.

**ARGUED · 128–137, 240–259, 391–431.** To get (1), (27) or (36) one needs a sign, suppression relative to a partition function, or exclusion in **physical units** for the full weights at the running coupling. Coefficient height is a different quantity. Even at the polynomial level a single nonzero integer after clearing denominators gives a lower bound on a modulus, compatible with either sign. A common denominator per cell gives a log cost proportional to the number of cells. In (1) the entire common bulk term has already canceled and one needs a small absolute error. No uniform arithmetic comparison for the remainder follows from the coefficient observation. I have no warrant for treating the actual coupling, full integral or renormalized stress coefficients as algebraic or giving them compatible good reductions.

**PROVED, obstruction to a proposed substitution.** Over a nonabelian simple connected compact Lie group, taking the \(p\)-th power for \(p>1\) is not a group homomorphism. Its derivative at the identity is \(pI\) and preservation of the bracket would require \(p[X,Y]=p^2[X,Y]\) for all \(X,Y\). Moreover scalar mixed binomial coefficients of positive degree have their ordinary size in the Wilson real norm. Divisibility by \(p\) gives no smallness there.

**ARGUED · 179–197, 227–238, 287–303, 454–466.** This blocks an attractive proposed shortcut from S's repeated bands or E's two ghost steps to iterating holonomy blocking. Even if one first works in the algebra of class functions, there is no identified specialization ideal with the Witt lengths, finite-order contact thresholds and compatible real cost. Ordinary derivatives of a loop do satisfy a product rule. They have none of the asserted costs for deleting a whole subset of inputs, and a coincident product requires its own renormalization. A's different corrections explain invariance under **field extension**. A continuum limit with changing number of links and changing action is not such an extension.

### Simultaneous comparison and composition

**ARGUED · 128–157.** T's equilateral example is a warning against inferring a joint four-dimensional statement from all two-way ranks. Its plane is auxiliary. H gives laws on a fixed field, R can give a separate extremum for each tensor. S's common law and common scale are the useful design change. In (5) and (13) I keep the *same* bulk-normalized integral in both cuts, construct the characters for all rational tests together and only then choose a bad frequency. The analogous cancellation for (27) uses one \(Z\), one stress normalization and one pair of empty arcs. In (43) every residue gets a different factor but all divide the same determinant. There is no inference from differences of optimized upper bounds, or from one favorable draw to all tests. The derivative bound on S's nonnegative loss uses a special perspective and a height bound. Neither a pressure derivative in the gauge coupling nor a derivative in physical size inherits it.

**ARGUED · 151–178.** S takes powers with a *fixed* number of variables so that its coefficient overhead is sublinear in the power. This is useful as a rule about quantifiers. In (12) and (16) the finite tests are allowed to be large but fixed before passage to a limit. In (32) a restriction on entries is imposed on the whole matrix before a singular-value decomposition which need not preserve its zeros. This is an instance of keeping cancellations intact when discarding terms, like the Newton cuts. S's actual Gauss weights, generic residue interpolation, Chinese remainder correction and denominator allocation have no counterpart that bounds the Wilson error. Polynomial overhead at fixed arity does not license a simultaneous limit with the number of sites.

**PROVED, limits on the lattice-of-readings analogy.** For linear observations of a finite-dimensional variable, the increment in row dimension obeys S's join and meet identity by the dimension formula. Reversing two additions is safe for their total. Replacing dimension by log volume requires the angle too. For two unit rows with absolute inner product \(\cos\alpha,\ 0<\alpha\le\pi/2\), the joint area is \(\sin\alpha\) by orthogonal projection, arbitrarily small even at fixed ranks. For closed spans on an infinite Hilbert space even modularity can fail. Let \(D\) on \(\ell^2\) multiply coordinate \(n\ge1\) by \(1/n\). Its range contains the finite sequences, and misses \(v=(1/n)_n\). In two copies let \(A=\ell^2\oplus0\), \(B=\operatorname{graph}D\), \(C=A+(0\oplus\mathbb C v)\). Then \(A\subset C\), \(B\cap C=0\) by injectivity and the missing vector, and \(\overline{A+B}\) is the whole space. So \(A\vee (B\wedge C)=A\) while \((A\vee B)\wedge C=C\). This obstructs importing the modular interval argument into arbitrary closed OS subspaces. The finite multiplicity in the separated clusters of Theorem 1 and the quantitative row and column bounds of (33)–(34) replace these missing facts.

**ARGUED · 158–178, 198–226, 261–286.** Distant copies force uniformity in a designed extremizing type. A fresh input can pay a penalty moved to it by integral transformations. A small sector representative can pay its carry through *all* later uses. These are three distinct hypotheses. Adding an independent gauge field literally would change the Gibbs law, and conditioning on a shared boundary need not give fresh Haar data there. Even S's path factor becomes expensive at growing depth. The usable replacement in (33) is a real fourth-moment reading on the **same** ensemble which pays for large singular values without assuming their distribution. The shift \(K\to\infty\) takes place after the two physical limits.

**PROVED, why an entropy remainder alone is dangerous.** In a reversible positive Markov model let \(\pi(A)=p\) and \(\pi(A^c)=1-p\), \(0<p<1\), on two states. Use the transition operator \(rI+(1-r)\mathbf1\pi\) for \(0<r<1\). All entries are strictly positive. The entropy of any one observation of the state is at most \(-p\log p-(1-p)\log(1-p)\). The centered indicator divided by \(\sqrt{p(1-p)}\) has norm one and eigenvalue \(r\). Thus the entropy and the unnormalized covariance amplitude can go to zero while \(r\) goes to one. This calculation is about what a conditional error estimate must control. It is not a Wilson example.

### Windows, products and calibration

**ARGUED · 179–226.** The Mellin inversion in S is a good model for *identifying* a measure from many positive tests without postulating symmetry term by term. Here the substitutes are uniqueness of summable power lists, compact heat moments times circle characters in Theorem 4, and projection of the whole stress orbit in (20). The Bose factor in S comes from occupation of powers of a formal variable. It supplies no temperature law for a gauge theory. A tent and its baseline or the rectangle with a lid suggest designing readings that remove a common term *before* taking limits. The two time differences in (18) do exactly that for a zero-energy atom. At small positive \(E\) the multiplier only vanishes quadratically. It cannot by itself open a hole in the support.

**PROVED, the product issue.** Energy-momentum transfers compose by addition where spectral decompositions and products are legitimate. For a discrete translation decomposition with projections \(P_j\), insert \(\sum_j P_j\) in \(P_i A B P_k\) for bounded operators. Any nonzero term has transfer \(p_i-p_k=(p_i-p_j)+(p_j-p_k)\). In particular a forbidden sum is a useful upper bound. There is no reverse implication, and the difference of two high energies can be small. Even for two nonzero projections with allowed zero transfer the product vanishes if the projections are mutually orthogonal. This rules out the bare inference from spectral cutoffs on factors to saturation on their product. In (28)–(34) it is the **actual difference** of the two energies, with its thermal orientation, that must be tested.

**ARGUED · 211–226, 261–272, 313–329, 467–479.** S's matched hinges, its determinant estimate using cheap matrix units, E's convolution of *all* coefficients and A's marking of a binary multiplication tree give a real lower bound on outputs in their fresh models. There are two hidden costs in a gauge application. Mixing many copies of spacetime link variables is not a volume-preserving symmetry implementing arbitrary matrix units on their degree spaces. A layer of physical observations also need not contain all convolution coefficients with their phases and a uniform lower frame bound. The full-ring versus Teichmüller example and E's pair of transparent readings already show how badly a change in the input model can fail. I get no lower bound on the gap or on the overlap of a chosen glueball field this way. Keeping an entire row space and passing to a matching in (32) does transfer part of the argument, as an upper bound on what a given band can carry.

**ARGUED · 261–312, 313–346.** E's marker introduces a second moment with a calculated additive constant. Its comparison over systems may have only a finitely additive mean. Its archimedean flags need stability, two short rows, Chebotarev on places and a substitute on a split prime. None gives a countably additive probability on physical phases. For (26) the full-support character law and continuity do give exactly the implication needed, including for a null phase. The uniformity over adversaries in E's history selection and A's extension to an entire simplex deserves a separate test.

**PROVED, what that selection would buy.** Suppose at every node of a tree of depth \(G\) a discrepancy \(d\) is defined. Every allowed next move is an edge, there are no early terminal nodes, and on every history \(d_{\rm end}-d_{\rm start}\le B\). Then at some reachable node all next moves have increment \(\le B/G\). Otherwise keep choosing a strictly larger one until the bound is contradicted. If, in addition, a nonnegative shortfall is concave on a fixed simplex and at one interior point is \(\le\epsilon\), its supremum is at most \(\epsilon/\lambda_{\min}\) for the smallest barycentric coordinate there. Write the interior point as \(\lambda_{\min}\) times any specified point plus the remaining weight times another point of the simplex. These facts give no contraction if the best possible shortfall is zero *at a gapless fixed point*, if only preselected histories are controlled or if the dimension grows so that \(\lambda_{\min}\) vanishes faster than the error. For the last assertion, on a simplex with \(n\) vertices one coordinate function has value \(1/n\) at the center and supremum one.

**ARGUED · 313–346, 467–493, 494–528.** An applicable physical version would require a discrepancy controlled along *all* choices of insertion or next block, and an excess in the desired direction when it saturates. The history in E or A is manufactured by the proof. On the physical sequence the length, cutoff and coupling are prescribed together. Even passing to a cofinal set in (27) does not permit changing that sequence. The pure/mixed comparison, reverse triangular tests, prefix telescope and exact collection on a small independent reserve all require lower estimates. Subtracting a pair of upper variance bounds gives no such estimate. A finite-dimensional piece does transfer. The proof of (34) uses both operator and column prices on the same matrix. Its near equality example shows where a further local constraint would have to enter. No source of arbitrary independent digit shifts preserving the interacting weight, or of a compensating determinant term for the physical action, emerged.

### Absolute comparison, changing a cover and finishing

**ARGUED · 391–453.** Computing a pivot on the kernel of the earlier readings, counting contact once, and retaining a metric until *after* adding opposite orientations are valuable principles. The half-mass and density matrix optimizations are legitimate frame estimates for finite-dimensional families of test vectors. In particular balancing cannot recover a missing direction in the span. The interlacing construction prices both Hermitian and conjugate terms, with trace blowup at contact. A covariance matrix of separated fields is a possible Gram input. We do not have the chain of adjustable noises, holomorphic penalty identity and coefficient restoration that would relate its optimized determinant to the Wilson integral at another scale. The signed kernels \(1/|s-s'|,1/(s+s')\) in A implement equality and conjugation of *lines*. Reflection positivity alone does not give these signs or these kernels. The common holomorphic continuation for (22) is my replacement for the shared metric. Both estimates on its boundary are needed.

**ARGUED · 454–466, 494–582.** A's module-length and symmetric-power arguments account for a varying number of layers. Its use of minima and maxima on subquotients avoids three incompatible reversals. Here two copies of a Hilbert space really can be paired by a matching (29), with an explicit integrality proof. Different optimal pairings for several observables need not be jointly realizable. One cannot take each separately sharp rearrangement as an identity for a common measure. Nor would taking large symmetric powers of a gap test automatically amplify only the gap. For example a common scalar loss on a vector becomes its \(n\)-th power on the \(n\)-fold tensor, multiplying its log cost by the same \(n\) as an intended gain. A needed the carry functions precisely because even its centered rank-two amplification left a term of leading size. I find no corresponding conductor, system of zeros or explicit formula here.

**PROVED, the simplest null-profile replacement is impossible.** A time-only finite signed measure \(f\) on a compact positive interval has entire transform \(F(z)=\int e^{-zt}\,df(t)\). If this vanishes on energies with any finite accumulation point, the identity theorem makes it zero everywhere and the moments at zero, then polynomial density, give \(f=0\). For positive \(f\) even a single positive root is impossible unless \(f=0\). If a spectral measure puts weight at energies tending to zero, multiplying it by \(|F|^2\) with nonzero \(f\) cannot open a gap. Even allowing a different nonnegative \(f\) for each test, a fixed positive amount of mass on a fixed bounded time interval gives a strict lower bound on \(|F|\) throughout every fixed bounded energy interval. Thus A's construction of a nonnegative majorant at negligible quadratic cost has no direct version against such a positive low-energy measure. This argument concerns time-only filters. Spacetime derivatives can annihilate a specified mass shell, and equations of motion and Ward identities can give null combinations. Erasing a physical shell from a single test could hide precisely the states one wants to exclude.

**ARGUED · 36–125, 240–259, 348–386.** B's two covers and E's distinguished center versus the two neighbors have the closest useful analogy. In Theorem 2 only the transverse cut sees the isolated stress, only the ordered cut lets the charge sit between the words, and the tube estimate propagates the gain into the missing region. In Theorems 1 and 5 the diagonal cut changes a linear phase into one with curvature. The loss in B on the first derivative can buy back the price of the next slot. The analogous caution in (28) is to keep both arcs and their common ratio, including \(r_{ib}>1\). Taking a separate worst sign on each would lose the backward implication from (27). This is a design analogy. I see no physical version of the exceptional valuations at 2 and 3, the cycle of Eisenstein factors, the local derivative gains for powerful integers, or the auxiliary applications to repunits, signed Catalan or non-Wieferich primes. B's infinite primitive 3-full family and E's arbitrarily many pairs illustrate the need for a statement that survives the actual obstruction. Here a theory with ordinary relativistic massless modes is an obstruction to several otherwise attractive implications.

**ARGUED · 348–386, 585–631.** E's penalty on the enumeration variable, B's factor rotation and the source's single-band compromise suggest spending precision only where an independent last step needs it. This led to (27) and (36). The first requires a *sign* on four readings with no rate of convergence at those moving separations. The second can ignore even an entire neighborhood of the origin in the list of transfer differences. Both still require a genuine physical exclusion. A feasible cone search or signature sieve in the papers rests on a proved finite ceiling and exact coverage. Neither rounding momenta by Theorem 1 nor improving (39) proves a cutoff ceiling on the continuum low-energy problem. Finite tests on selected groups, boxes or local operators therefore do not finish the Clay quantifiers.

## How much of a thermal spectrum must be able to move

**ARGUED.** Returning to E's request for *saturation* changes the answer in Theorem 4. Instead of clipping the incoming columns separately, one can pay for their whole Gram defect once on a common copy. The second reading that determines its price is a widely separated pair of pairs. The following stronger conclusion concerns a shortage of final states, with no insertions in the hypothesis. It distinguishes a gap in some phase from one in the selected phase.

### Theorem 6. A quantitative alternative in terms of the phase measure

**PROVED under the October hypotheses of Theorems 2–4.** In (36) write \(\mathcal O\) for the patch and \(g=\sqrt{E_0^2-(E_0-\eta)^2}\). For **any fixed integer \(k\ge1\)** give each initial slot \(j\) exactly \(k\) tickets, each worth \(w_j\). One ticket can be matched to one final slot \(i\) on the edges (36). The final list occurs **just once**, even across the \(k\) copies. Put
\[
      L_k(\mathcal O)=\frac1k\sup_{\rm finite\ matchings}
                            \sum_{\text{matched tickets }(j,a)}w_j .
\]
This lies in \([0,1]\). Under the same hypotheses that permit electric pruning in (34), one may again require equal electric labels. For \(\lambda\) the probability of characters, using \(\alpha\) for a character to distinguish it from a lattice slot,
\[
 \boxed{\quad
     \lambda\{\alpha:m_\alpha<g\}\ \le\
         \liminf_{P\ {\rm refined}\to\infty}
                  \liminf_{\text{mesh at }P} L_k(\mathcal O).
       \quad}                                                               \tag{48}
\]
The inner limit inferior is as \(N\to\infty\). The inequality holds for each fixed \(k\) with no joint rate asserted. In fact the left side can be replaced by the measure of phases in which the patch has room for \(k\) mutually orthogonal vectors, as detailed below. The displayed version suffices.

* If the right side is below one by any \(\epsilon>0\), a set of characters of probability at least \(\epsilon\) has a **full** gap of at least \(g\). All of those phases have positive spectrum under the cited null-space and trace clauses. This conclusion does not specify the selected point.
* If the right side is zero, full support gives the conclusion in **every** phase, also for \(k>1\). If every phase is gapless, almost all the thermal weight must find arbitrarily many distinct destinations at the prescribed relative energies and angles, in the order of limits just specified. The one copy of the final list is essential.
* Different copies may require different disjoint patches, provided the phases charged on the left meet the simultaneous support test used in the proof. A shortage can therefore concern several readings together.

**PROVED, nontriviality in every phase.** Use the raw representative of the stress difference in Corollary 3. Its one-point value is zero by exchange symmetry. If a phase had no positive energy, its whole Hilbert space would be the vacuum line by uniqueness. Every separated point word would factor into its one-point values. With distinct times, cut between successive groups and use the rank-one OS inner product, then use continuity for equal times. Every separated reading containing that token would therefore vanish. By `YM/Euclid/Null` 22–41, 51–56, 74–75 and `YM/Phase/Mixture` 136–146 (**CITED**, October pin), it belongs to the same null space in the selected phase. This would give \(\mu_{X,*}=\infty\), contradicting (19) and the selected short-distance amplitude. Thus \(m_\alpha<\infty\) in every phase. This argument uses equality of the **field** null spaces, and does not assume equality of the phase spectra.

### A matrix estimate with the right orientation of the thermal weights

**PROVED.** For any finite list of columns \(X\) in a Hilbert space and positive weights \(d_j\), put \(W=\operatorname{diag}d_j\) and \(G=X^*X\). There is a contraction \(K\) from the column index space into the same Hilbert space with
\[
 \sum_j d_j\|(X-K)e_j\|^2
    \ \le\ \frac12\sum_{j,l}
                \frac{d_j d_l}{d_j+d_l}|G_{jl}-\delta_{jl}|^2 .             \tag{49}
\]
Indeed set \(\rho=\sqrt W G\sqrt W\), and \(D_{jl}=(\rho-W)_{jl}/(d_j+d_l)\). Then \(D\) is Hermitian and
\[
      (1+D)W(1+D)=\rho+DWD\succeq \rho .
\]
Consequently the map from the range of \(\sqrt W(1+D)\) that sends its columns to those of \(X\sqrt W\) is well-defined and contractive, by the inequality on squared norms of all linear combinations. Extend it by zero on the orthogonal complement. Then \((X-K)\sqrt W=K\sqrt W D\). Its squared Hilbert–Schmidt norm is at most \(\operatorname{Tr}DWD\), equal to the right side of (49) by symmetrizing the two indices. In particular this is an estimate by squared errors with the smaller weight controlling the cost of each pair. No condition number of \(W\) enters.

Use fixed positive-time test words, or linear combinations as in (30), with a common window \(b\). Allow a finite direct sum of output spaces \(c=0,\ldots,k\). On copy \(a\) of the input let \(V_{ca}\) be the slab for that output. Only the first output \(c=0\) will be used for the matching. The others permit completion of the desired Gram matrix on phases where the patch may be empty. Set
\[
 \begin{split}
  X e_{ja}&=(r_j^{-b} V_{ca}e_j)_c,\quad d_{ja}=w_j,\\
  Q_{ab}&=\sum_c V_{ca}^* V_{cb}-\delta_{ab}R^{2b}.
 \end{split}
\]
Apply (49) to any finite subset of the input. Its Gram error at \((j,a),(l,b')\) is \(r_j^{-b}r_l^{-b}(Q_{ab'})_{jl}\). For any fixed integer \(t\ge1,\ 4b+t<P\), use
\[
  \frac{w_jw_l}{w_j+w_l}\le \min(w_j,w_l)
       \le w_j^{1-\gamma} w_l^\gamma,\qquad \gamma=(2b+t)/P .
\]
The error bound in (49) is therefore at most
\[
    B_t=\frac12\sum_{a,b'}
         \operatorname{Tr}\!\left(Q_{ab'} R^t Q_{ab'}^*
                                            R^{P-4b-t}\right).              \tag{50}
\]
This is the key comparison. It uses \(w_j(r_l/r_j)^{2b+t}\) *before* canceling the two factors \(r^{-2b}\). A crude bound by just the weight of the first column would not work on the reverse arc.

For any fixed edge set \(A\), take the norm of the \(c=0\) entries restricted to \(A\) with squared column weights \(d_{ja}\) in the sense of (49). The squared moduli of those entries of \(K\) are substochastic, **jointly for all copies**, because it is a contraction. Use the finite matching proof under (33), then the triangle inequality. Increasing the finite input and output sets gives
\[
 \left(\sum_{(i,j,a)\in A} w_j r_j^{-2b}|(V_{0a})_{ij}|^2\right)^{1/2}
             \le \sqrt{k L_k(A)}+\sqrt{B_t}.                                \tag{51}
\]
Here \(k L_k(A)\) denotes the corresponding optimum, with edges allowed to depend on \(a\). No infinite matching theorem is required. Countability of nonzero slots and positivity of the summands suffice. For electric pruning only the actual entries of \(V_{0a}\) have to obey the restriction.

**PROVED, what (50) measures.** Let \(v_{ca,\alpha}\) be the OS vectors of the tests and \(G_\alpha\) the \(k\times k\) Gram matrix of \((v_{ca,\alpha})_c\) over the \(k\) choices of \(a\). At fixed \(t\), every term of (50) expands into a separated reading of at most four blocks. There is a gap between their insertion supports even at an immediately adjoining pair, by the padding in \(b\). The identity term is an empty slab of the right length. After the mesh and period limits and passage from mollified tests to fixed point words, sending \(t\to\infty\) gives
\[
                     \frac12\int \|G_\alpha-I\|_{\rm HS}^2\,d\lambda(\alpha). \tag{52}
\]
Indeed a single block \(Q_{ab'}\) has phase expectation \((G_\alpha-I)_{ab'}\), up to consistent conjugation. Its adjoint block is its reflected conjugate. Their separated expectation converges to the squared modulus by the strong limit \(e^{-tH_\alpha}\to P_{\Omega_\alpha}\). Fixed separated norms bound the passage through the phase average, by continuity on the compact character space. For the left of (51) we can first use continuous test factors \(0\le f_a(u,z)\le1\) supported in the open patch, as in Theorem 4, zero near \(u=1\). Take the norm with each entry multiplied by \(f_a\). The left in the limit is then
\[
      \left(\sum_a\int \| f_a(e^{-H_\alpha},U_\alpha)
                                  v_{0a,\alpha}\|^2\,d\lambda(\alpha)\right)^{1/2}.
                                                                            \tag{53}
\]
Use the compact moment argument in the proof of Theorem 4 for each component. The finite penalty \(\sqrt{B_t}\) has a limit at each fixed \(t\). Thus one can take *lower* limits on \(L_k\) in (51). The consequent bound with (52)–(53) holds for every fixed list of point words, without needing a phase limit on an increasing list of marked cylinders.

### Building the comparisons on all characters at once

**PROVED.** Consider sections of the phase Hilbert spaces given by the same finite linear combination of positive-time point words in every character, with times above one. The vacuum is allowed, using the empty slab. Use the norm \(\sup_\alpha\|v_\alpha\|\) and close this linear space. Three operations will suffice.

1. The inner product of two such sections varies continuously, by the separated Gram readings and uniform approximation. All continuous functions of \(e^{-H_\alpha},U_\alpha\), the latter the one-unit translation, act on these sections. For polynomials in \(u,z,\bar z\) this means ordinary time and space translates. Approximate uniformly on \([0,1]\times\mathbb T\), using \(H_\alpha\ge0\).
2. A section can be multiplied by the expectation in \(\alpha\) of a fixed separated word \(B\). Here is the point of this assertion. There is no phase label available as an extra input on the tori. For a point word \(A\), place \(B\) in positive time by translation, translate it a further time \(s\), then move the whole \(B\) a distance \(R'\) in a fixed spatial direction. The product with \(A\) is a legitimate point word for large \(R'\). Its vector differs from \(S_\alpha(B)v_{A,\alpha}\) by a vector whose squared norm as \(R'\to\infty\) tends to
\[
        \|v_{A,\alpha}\|^2
             \|(e^{-sH_\alpha}-P_{\Omega_\alpha})v_{B,\alpha}\|^2 .
\]
Indeed expand the norm by reflection. In each term the translated points and their time reflections form one group. Cluster that group against the original group using the spatial direction as Euclidean time. The convergence is **uniform in the character** at each fixed \(s\). For any fixed word on either side of that cut the squared norm after centered heat evolution is a continuous function of the character decreasing to zero, hence uniformly so by compactness (cover by the open sublevel sets). Use Cauchy–Schwarz. Rotation involves only fixed labels, and noncolliding equal projections are allowed. The same argument makes the last display uniformly small as \(s\to\infty\). Choose \(s\) first and then \(R'\). This proves multiplication for point words, and boundedness of \(S_\alpha(B)\) gives it throughout the closure.
3. In particular we may multiply by any entry of the Gram matrix of any finite list of sections. For actual words those entries are expectations of fixed reflected joint words, and approximation gives the rest. Products and uniform limits are allowed. Hence for any such positive matrix \(D_\alpha\), scalar functional calculus on its bounded spectral interval, by polynomial approximation, allows multiplication by entries of \((D_\alpha+\epsilon I)^{-1/2}\) for fixed \(\epsilon>0\). These operations are carried out **after** establishing (51)–(53) for each fixed list, extending that inequality by uniform continuity in the vectors.

Let \(O\) be (36) written in \(u,z\), so \(0<u<1\) on its closure. Let \(P_{O,\alpha}\) be the joint spectral projection. The sharper bound is
\[
 \frac1k\int\min(k,\dim\operatorname{ran}P_{O,\alpha})\,d\lambda(\alpha)
       \le \liminf_P\liminf_{\rm mesh} L_k(O).                                \tag{54}
\]
Take a continuous scalar \(F\) positive throughout \(O\), zero outside it, for instance distance to its complement. Its operator range is dense in the spectral subspace by the spectral theorem. The positive-time words used here are total at each point as in Theorem 3. For each \(r\le k\), the set where the dimension is at least \(r\) is the union of the open sets where \(r\) such \(F\)-images have strictly positive Gram determinant. Choose countable subcovers using the compact metric topology. Thus these dimensions truncated at \(k\) are measurable, and there is one countable list of words realizing the ranks up to \(k\) at every character.

From its first \(n\) images take \(k\) linear combinations, the same coefficients in all characters, so their rank equals the smaller of \(k\) and the rank of these \(n\) images for almost every character. Indeed at each fixed character of positive rank a suitable minor of the Gram matrix is a nonzero real polynomial in the real and imaginary parts of the coefficients, since one can select independent columns. A nonzero polynomial has a null zero set by induction in the number of variables and one-dimensional root counting. Integrating over a bounded coefficient box and using Fubini gives a single choice. This is an existence argument with no randomized proof step.

Write \(\Psi_\alpha\) for the resulting \(k\) columns and \(D_\alpha=\Psi_\alpha^*\Psi_\alpha\). For output zero take the columns of
\[
               \Psi_\alpha(D_\alpha+\epsilon I)^{-1/2}
\]
and for the \(k\) additional outputs the entries of \(\sqrt\epsilon(D_\alpha+\epsilon I)^{-1/2}\) times the vacuum. They are all sections of the indicated closure. The stacked Gram matrix is \(I\), so the penalty (52) vanishes. These extra outputs only serve to make it vanish. They receive **no** matched tickets. Let the continuous factors in (53) increase to the indicator of \(O\) from within, using for instance \(\min(1,(l F-1)_+)\) as \(l\to\infty\). The entire first output is supported there. Its squared norm summed over the \(k\) columns is \(\operatorname{Tr}D_\alpha(D_\alpha+\epsilon I)^{-1}\), bounded by \(k\). It tends to the rank as \(\epsilon\downarrow0\). Increase \(n\), using the countable list and bounded convergence, to obtain (54).

Any phase with \(m_\alpha<g\) has infinitely many independent vectors in the patch. In the last paragraph of the proof of Theorem 4, the orbit meets the strict interior at energy \(E_0\) with nonzero longitudinal momentum. By small boosts it meets the interior at arbitrarily many distinct energies. Disjoint open neighborhoods in energy give orthogonal nonzero projection ranges. The set \(m_\alpha<g\) is open as well, by the same Gram test on \(0<H_\alpha<g\). This proves (48) and its full-support consequence. For a list of disjoint patches use one column per patch normalized by its own \((\|\psi_\alpha\|^2+\epsilon)^{1/2}\), with its own dummy output. The first outputs are orthogonal by disjointness. The identical argument gives the average of the phase probabilities of meeting the respective patches. In particular it bounds below the probability of meeting all of them. For (36) one can take disjoint energy subintervals above \(E_0\) and below \(E_0+\eta\) with the original angular interval. Every orbit used above meets each of them.

**PROVED, a directly usable shortage test.** Let \(J\) be *any* set of initial slots at a target cutoff, and let \(I(J)\) be the set of all endpoints of permitted edges starting in \(J\). For finite \(J\),
\[
        1-L_k(O)\ \ge\ \sum_{j\in J}w_j
                         -\frac{|I(J)|}{k}\max_{j\in J}w_j .                \tag{55}
\]
Take \(J\) nonempty and count how many of its tickets can be used. One can improve the last numerator by taking the sum of the \(|I(J)|\) largest ticket weights in \(J\), keeping the \(k\) copies. In particular a positive thermal population with a bounded number of available destinations **per initial slot** on a cofinal set suffices for some gapped phases. For that last statement, if each \(j\in J\) has at most \(h_0\) possible destinations, at most \(h_0 w_j\) can be used per \(j\), so take \(k>h_0\). This version has no upper bound on the total density of states, no lower bound on an individual \(w_j\), and no suppression hypothesis at zero spatial momentum. A shortage confined to a set whose total thermal weight vanishes gives no such conclusion.

**ARGUED.** This is the strongest transfer I find of E's calibration step. The extra copies here are empty-field completions in a direct sum, the fourth moment fixes their price, and the cluster limit supplies the equality. The proof uses the same transfer weights for every tested column. Constructing even a small actual shortage on the weak-coupling tori remains open.

## Asking for one phase instead of all

**ARGUED.** One can also remove the possibility that a good phase has zero probability and so escapes detection by a positive average. A finite power and one more separation parameter suffice. This is closer to E's optimization over a common type, but the measure that is being tilted here is the *actual* law of characters. The same choice is used on the two ends of a reflection.

### Theorem 7. An equivalent sign test for the existence of a gapped phase

**PROVED, with the same construction hypotheses.** Use the fixed smooth \(W\) of Corollary 3. Write \(S_d\) for translation by \(d\) physical time units, \(d\) an integer, so that on the lattice \(S_d=\tau_{hd}\). For \(0<q<1\), and integer \(j\ge0\), form the raw cylinder
\[
   A_j=(\Theta W)\,[S_{j+3}W-(2+q)S_{j+2}W+
                              (1+2q)S_{j+1}W-qS_j W] .
\]
Its limiting phase expectation is \(a_j(\alpha)=D_\alpha(j+1)-qD_\alpha(j)\), a real continuous function. For nonnegative integers \(n_0,c\) and an integer \(L>2j+12\) form the cylinder
\[
     Y=W\prod_{l=1}^{n_0}\big[(c+\mathrm i)-S_{lL}A_j\big],
               \qquad \mathrm i^2=-1 .                                       \tag{56}
\]
Each copy is on a different slab. No square of a field at the same point is involved. For any cylinder \(Y\) put \(C_Y(t)=\mathbb E[(\Theta Y)S_t Y]\) on the same finite torus. Use \(b=n_0 L+j+6\) for the outer boundary of the positive slab. The lower margin need only be strictly positive.

There is a phase with \(0<m_\alpha<\infty\) **if and only if** the following holds.

* There exists one \(0<q<1\) and there are arbitrarily large integers \(j\), for each of which some \(c,n_0\) can be chosen.
* For those fixed choices there are arbitrarily large \(L\), then arbitrarily late refined periods, then arbitrarily fine meshes, at which for some \(t\ge j\) with \(2b+t+3<P\) one has
\[
       C_Y(t+3)-(2+q)C_Y(t+2)+(1+2q)C_Y(t+1)-q C_Y(t)\le0 .                  \tag{57}
\]
All the nested choices are on the one family and refinement. The integer \(t\) may again move. The implication to a gap gives \(m_\alpha\ge-\frac12\log q\) for at least one character. The conclusion with this factor is sufficient. Necessity allows changing \(q\).

**CITED for the clustering step.** October `YM/OS/Slabs` 19–32, 79–86, 101–124, 151–156 gives the bounded operators for raw words strictly inside a slab, their composition, heat on an empty slab and the cap for separated words. `YM/Phase/Mixture` 37–41, 136–148 and `YM/EveryPhase/Pack` 94–100, 116–127, 194–205 give their vacuum values and the common bound across characters. See also the earlier phase citations under (19). The norm used here is for a *fixed* finite list of buffered blocks. No volume-uniform lattice operator-norm bound is assumed.

**Proof.** For every \(j\) and every phase \(D_\alpha(j)>0\), by the nontriviality argument under (48), (19) and the positive multiplier in (20). Its consecutive ratios increase weakly by Cauchy–Schwarz, tending to \(e^{-\mu_{X,\alpha}}\). Indeed the ratio limit also equals the limit of \(j\)-th roots by the geometric mean, and (20) identifies that limit. Consequently
\[
                  F_j=\{\alpha:a_j(\alpha)\le0\}
\]
are nested decreasing compact sets. If nonempty for arbitrarily large \(j\), they have a common point. At that point (19) gives the stated conclusion.

On the lattice the reflected slab for (56) is the adjoint slab even with the imaginary constant. The proof of (28) or (30), now with that entire operator, shows that (57) propagates backwards to \(j\). Keep \(j,c,n_0,L\) fixed and take the two limits on the resulting inequality at \(j\). All supports are separated in each expanded term. There is positive end padding even if the first copy lies below time one. The limit is therefore the periodic separated reading for this same list.

Now take \(L\to\infty\). In every term, keep the central reflected pair of \(W\)'s together. The other \(n_0\) groups on either side are separated from it and from each other by intervals tending to infinity. Read in time. Between fixed bounded slab operators the heat converges strongly to the vacuum projection in each phase. Products converge in the indicated matrix element by a finite telescope, since all intervening factors are uniformly bounded for this fixed list. For the smear, expand into point words and apply the cited bound on each fixed-width group, padding it on both sides. The within-group minimal separation and the raw label norms can be bounded uniformly on the compact supports, also for a central separation among \(j,\ldots,j+3\). Products of these bounds dominate the smear integrals and the phase average. Hence each extra group contributes exactly its phase expectation in this limit, conjugated on the other side. We obtain
\[
          \int a_j(\alpha)\big[(c-a_j(\alpha))^2+1\big]^{n_0}
                                                      d\lambda(\alpha)\le0 . \tag{58}
\]
The weight never vanishes. Thus \(F_j\) is nonempty. This proves sufficiency including the possible limiting equality in (58).

Conversely, if some phase has a positive gap, choose \(e^{-\mu_{X,\alpha}}<q<1\) there. At every \(j\), \(a_j<0\) at that phase. A set of positive probability has \(a_j\le-\epsilon_j\) for some \(\epsilon_j>0\), by continuity and full support. Choose an integer \(c>\sup_\alpha |a_j(\alpha)|\). On this set the base in (58) is at least \((c+\epsilon_j)^2+1\), while on \(a_j\ge0\) it is at most \(c^2+1\). The integral is strictly negative for some finite \(n_0\). It follows by the successive limits that (57) holds at \(t=j\) with the required choices. The favorable sets and their probabilities may shrink with \(j\). This is why the power must be chosen again at each \(j\). Compactness of the closed \(F_j\)'s is what yields a single character at the end.

**PROVED, specifying additional properties of the phase.** Suppose the acceptable characters must also make a list of continuous nonnegative penalties \(p_r(\alpha)\) vanish, each a polynomial in separated word expectations and their conjugates. For arbitrarily late \(j\) require that for **every** finite sublist \(I\) and every positive integer \(n'\), some \(c,n_0\) give (58) with both occurrences of \(a_j\) replaced by
\[
        b_{j,I,n'}=a_j+n'\sum_{r\in I}p_r-1/n' .
\]
This is equivalent at each such \(j\) to \(F_j\) meeting the common zero set. In one direction use strict negativity at a common point. In the other, \(b_{j,I,n'}\le0\) somewhere. For fixed \(I\) pass to a cluster point as \(n'\to\infty\), using boundedness of \(a_j\), then use compactness for the family of finite sublists. One more use of compactness across \(j\) gives a single acceptable gapped phase. Each polynomial moment is available by placing the finitely many factors on separate distant slabs in the periodic table, with reflection and conjugation as needed. The same product limit proves this, passing to point words after the Wilson limits if necessary.

For example, to specify a particular \(\alpha_*\) it suffices to know its readings of **short** point words, using \(p_B=|S_\alpha(B)-S_{\alpha_*}(B)|^2\) for words of diameter below any prescribed positive number. Indeed equality on them extends to all separated words by common dilation. Rotate the time projections apart as in the proof of (19). The ordered tube gives real analyticity in the positive dilation factor, so equality on an interval gives equality on the entire ray. Finally the continuous characters agree on all generators and hence on their closed star algebra by `YM/Phase/Mixture` 46–57, 78–91 (**CITED**). Character injectivity identifies the point. Exact short readings are substantial input. Their leading singularities alone do not supply these penalties, and (48) alone does not select this point.

**ARGUED.** The useful comparison is between (27), (48) and (57). The first sees all phases by positivity. The second can certify some phases by a shortage in an unmarked list, at the cost of missing a null favorable set. The last can see a single phase with a test made entirely from the stress, at the cost of an unbounded number of separated copies. The all-orders short-distance clause still has to hold in a phase that passes the gap test.

## A way to convert a small reading at one scale into a gap

**ARGUED.** There is a different use of B's insistence on *which* factors cost extra. In a reflected four-point estimate, two of the pairings already contain a long pair. The square of the short pairing does not. It can be removed **exactly** at an earlier step using a vacuum-orthogonal leg. Treating all three pairings by the same estimate would miss the following quadratic iteration. This section gives a positive criterion and an obstruction to relying on it without a projection. It also makes a concrete connection with the inverse-moment problem of row 2322.

### Theorem 8. A connected fourth-moment criterion

**PROVED under the phase hypotheses of (19).** Work in one character. Center every stress component by *that phase's* mean, writing \(\mathcal J_a\) for the result, where \(a\) lists the ordered pair of indices. Sum over all components, counting both copies in an off-diagonal pair. Define
\[
       F(R)=\sum_a\|\mathcal J_a(\mathbf0,R/2)\|_{\rm OS}^2,\qquad
       A(R)=R^8 F(R),\qquad R>0.                                              \tag{59}
\]
Here the squared norm is the reflected point reading. Put \(r=R/4\). At fixed \(r\), use a two-letter vector with positions
\[
       v_{ab}(\mathbf z)=
          [\,\mathcal J_a(\mathbf0,r)\,\mathcal J_b(\mathbf z,3r)\,] .
\]
Write \(M(r,\mathbf z)=\sum_{a,b}\|(1-P_\Omega)v_{ab}(\mathbf z)\|^2\). In each of the reflected norms before vacuum subtraction take the connected fourth moment, subtracting *all three* pair products of the centered letters, with their reflection factors. Denote their sum by \(U(r,\mathbf z)\). For functions \(G\) of this geometry put
\[
   \mathcal A_R G=
       \frac{1}{R^3}\int_{|\mathbf z|\le 4\sqrt3 R}G(r,\mathbf z)\,d^3z
                      + G(r,(\sqrt3 R/2)\mathbf e_1).                        \tag{60}
\]
The component sums are invariant under spatial rotations. All the stress readings have strict positive separation. The following bound is **unconditional within these hypotheses**, with an absolute constant \(C\) (fixed tensor normalization (17)):
\[
 \begin{split}
     F(R)^2
     &\le C R^8 F(R/2)\,\mathcal A_R M,\\
     \mathcal A_R M
     &\le \mathcal A_R U+C F(R/2)F(R).                                      \tag{61}
 \end{split}
\]
The consequence worth testing on the physical theory is as follows. Suppose at all sufficiently large \(R\), or just along a specified sequence of successive doublings, the **one-sided** bound
\[
          \mathcal A_R U\ \le\ K R^8 F(R/2)^3                               \tag{62}
\]
holds with \(K\ge0\) fixed. Then at those \(R\),
\[
                 A(R)\ \le\ C_1(1+\sqrt K)\, A(R/2)^2 .                    \tag{63}
\]
In particular (62) at \(R=2^j R_0,\ j\ge1\), and
\(C_1(1+\sqrt K) A(R_0)<1\) suffice for a full gap. If (62) holds on a tail, \(\liminf_{R\to\infty} A(R)=0\) suffices. Neither smallness nor (62) for the required physical sequence is claimed. An alternative condition uses only the part of a bilocal visible to a single stress, described below.

### Proof of (61)

**PROVED, controlling a time derivative from below.** Use the Fourier–Laplace argument in (20). Let \(d\Sigma\) be the positive matrix of two-point measures of the centered contravariant Minkowski tensor components, with the time component now written first in four-vectors \((E,\mathbf p)\). The spatial indices still carry the labels \(0,1,2\). Wick factors and reflection make \(F(R)=\int e^{-RE}\operatorname{Tr}d\Sigma\). Indeed a component with one time index picks up both a factor of \(-1\) from reflection and the square of an imaginary Wick factor. Raising indices only changes signs. There is no zero atom. Lorentz covariance acts on the matrix measure by the tensor representation and its adjoint. By conservation, on each density tensor \(V\) in its range,
\[
                    V^{t a}=\sum_{j\ {\rm spatial}}(p_j/E)V^{j a}.
\]
Here \(t\) denotes the time index. More precisely take densities with respect to the trace measure (matrix entry absolute continuity follows by positivity). The Fourier conservation law annihilates each column, so one can use a sum of rank-one positive matrices with vectors in this kernel almost everywhere.

An elementary boost calculation gives
\[
                              -R F'(R)\ge 2 F(R).                          \tag{64}
\]
For a boost \(B\) along spatial \(j\) of rapidity \(h\) with positive off-diagonal \(\sinh h\), let \(\mathcal B V=B V B^{\rm tr}\). For \(f(p)=(p_j/E)e^{-RE}\) the integral of \(f(Bp)\operatorname{Tr}(\mathcal B\,d\Sigma(p)\,\mathcal B^*)\) is independent of \(h\). Differentiate at zero. For \(|h|\le1\), the differentiated integrands are dominated by \(C(1+RE)e^{-e^{-1}RE}\) against the trace measure, since boosted energy stays between \(e^{-1}E\) and \(eE\). There is no singularity from the ratio on the punctured cone. For \(v=\mathbf p/E\), the derivative of \(f(Bp)\) is \((1-v_j^2-REv_j^2)e^{-RE}\). On a rank-one term \(V\), differentiating the squared Euclidean norm of \(\mathcal B V\) gives \(8\Re\sum_a \overline{V^{t a}} V^{j a}\), from symmetry and the two tensor legs. Multiply by \(v_j\) and sum in \(j\), obtaining \(8\sum_a|V^{t a}|^2\) by conservation. Thus
\[
   \int RE |v|^2 e^{-RE}\operatorname{Tr}d\Sigma
       \ \ge\ \int (3-|v|^2)e^{-RE}\operatorname{Tr}d\Sigma
       \ \ge\ 2 F(R).
\]
This proves (64) also with timelike atoms or null-orbit support. In particular \(F\) is decreasing. We need no asymptotic density assumption or UV constant.

**PROVED, geometry of the charge.** Take the two points \(A=-R e_3/2,\ B=R e_3/2\) in (59). Use the translation identity on the left point and the boundary of the region \([-4R,4R]^3\times[-4R,0]\). The boundary version follows from smooth approximations to its indicator, by integrating derivatives on each coordinate interval and using continuity in a neighborhood of the boundary. The two points are strictly inside and outside respectively. Centering the other fields only adds constant or one-point terms with zero derivative. The integrated charge acts on each component separately. Summing with its reflection sign gives \(-F'(R)\). At a given boundary point \(y\), choose a direction of Euclidean time for which the first gap among \(A,y,B\) is at least \(R/2\) and the second gap is **exactly** \(R/2\).
 
* On the top face the ordinary order is \(A,y,B\).
* On a side face take time axis \(e_3/2\) plus a spatial vector of length \(\sqrt3/2\) pointing inwards along that face normal. Then the projection of \(y\) is at most \(-2\sqrt3 R\), and those of \(A,B\) are \(-R/4,R/4\).
* On the bottom take the same time component and the spatial part perpendicular to \(\mathbf y\), giving \(-2R,-R/4,R/4\). Both these orders are \(y,A,B\).

Place the reflecting plane \(r\) before the second point. The single letter on the first side has squared norm at most \(F(2r)\) for each unit component after rotation, and is orthogonal to the vacuum. On the other side is a linear combination of exactly the \(v_{ab}(\mathbf z)\) above, up to a spatial translation. The relative spatial displacement on the top lies in the cube \([-4R,4R]^3\). In the other two cases its magnitude is \(\sqrt3 R/2\), by Pythagoras. Orthogonal rotations and reflections preserve the squared norm on the finite array of tensor components. Thus the absolute value of the contracted integrand is at most a fixed constant times \(\sqrt{F(2r)M(r,\mathbf z)}\) by Cauchy–Schwarz. The vacuum can be deleted before the estimate. Integrate over the boundary and use Cauchy–Schwarz again. The surface measure is a fixed constant times \(R^3\), and enlarging the top integration to the ball is allowed for the **nonnegative** \(M\). Therefore
\[
                    |F'(R)|^2\le C R^6 F(R/2)\mathcal A_R M .
\]
Together with (64) this proves the first inequality of (61).

**PROVED, the pairing that would lose the iteration.** The norm before vacuum subtraction has a pair product \(|\omega(\mathcal J_a(r)\mathcal J_b(3r,\mathbf z))|^2\). It can cost order \(F(2r)^2\). The vacuum projection removes it identically. The remaining pair products are bounded, in sum of absolute values, by \(C[F(2r)F(6r)+F(4r)^2]\). Indeed the reflected times are \(-3r,-r\), and any pair across a time gap \(d\) costs at most \(F(d)\) by reflecting at its midpoint and using Cauchy–Schwarz, regardless of spatial displacement. This proves the second line of (61). The sign of \(U\) is unrestricted. The ball and the extra value in (60) are used *together* even if one term is negative.

**PROVED, iteration.** Put \(x=F(R/2),\ y=F(R)\). We have
\[
        y^2\le C K R^{16} x^4+C^2 R^8 x^2 y .
\]
For \(x>0\) divide by \(R^{16}x^4\) and use the positive root of the resulting quadratic in \(y/(R^8 x^2)\). The case \(x=0\) is immediate. Absorbing the fixed conversion factor \(2^{16}\) proves (63). Put \(B=C_1(1+\sqrt K)\). If \(0<B A(R_0)=\theta<1\), then \(B A(2^j R_0)\le\theta^{2^j}\). The stress difference point function is at most \(2 F\) in absolute value. Its positive Laplace rate is at least \(\log(1/\theta)/R_0\), by restricting any lower-lying mass in (20) or using the subsequence in (19). Thus the full gap is at least \(\log(1/\theta)/(2R_0)\). An identically zero \(F\) is excluded in each of the nontrivial phases here.

### What the earlier inverse moment would supply

**PROVED.** For the fixed local smear in (20), finiteness of its eighth inverse energy moment implies
\[
                                  R^8 F(R)\longrightarrow0 .                 \tag{65}
\]
This only gives the small input in Theorem 8. To see (65), the positive multiplier \(w\) has a positive minimum on the cone with \(0\le E\le1\), by compactness. Thus \(\int_{0<E\le1}E^{-8}d\sigma_X<\infty\). In the proof of (19) the expressions giving all components from rotations, boosts and conservation can be used **quantitatively**, on the entire punctured cone. Take fixed nonzero rapidity and its negative. Spatial differences and their rotations give every traceless component by bounded linear combinations. Boosted differences give the mixed components and \(T^{tt}+T^{jj}\) as there. Conservation gives \(T^{tt}=\sum_j v_j T^{jt}\), with \(|v_j|\le1\). These identities bound the sum of squares of the tensor evaluations by a constant times the sum of squares of a fixed finite set of Lorentz transforms of \(X\). They apply pointwise to the density tensors used in (64). Each transformed measure is a pushforward of \(\sigma_X\), and energies change by bounded factors in both directions. Therefore the same inverse moment is finite near zero for \(\operatorname{Tr}\Sigma\). Use dominated convergence with \(R^8 e^{-RE}\le C E^{-8}\) near zero and a fixed exponential at infinity to prove (65). This also proves the statement in the mean for a finite periodic inverse moment, by the same inequalities and (20), or in almost every phase by Tonelli. Finiteness of a periodic mean need not imply finiteness at the selected point.

**CITED.** Row 2322, `library/cmten-infrared-stress.md` 5–11, 42–70, 145–152, 264–305, 320–322, establishes a cumulative order-six bound and leaves the order-eight inverse moment open. Its example with density \(E^8\) on \((0,1)\) shows the weakness of the latter condition on measures alone. By (61)–(65), if that moment is finite yet a nontrivial phase is gapless, then
\[
               \frac{\mathcal A_R U}{R^8 F(R/2)^3}
\]
must be unbounded **above** on every sufficiently late tail of any doubling sequence. This is a **PROVED** necessary cost in an actual Ward theory. A scalar spectral model need not have a stress four-point function at all.

### A projection and two checks on the fourth moment

**PROVED.** Let \(\mathcal P\) be the closed span of all single centered stress insertions at positive times and arbitrary spatial positions in the chosen frame. In the first line of (61) one may replace \(M\) by
\[
                    M_{\rm vis}(r,\mathbf z)
                       =\sum_{a,b}\|P_{\mathcal P}v_{ab}(\mathbf z)\|^2 .
\]
The first vector in every cut already lies in \(\mathcal P\), and \(\mathcal P\perp\Omega\). The second line then holds with the improved right side obtained by replacing \(U\) by
\[
      U_{\rm vis}=U-\sum_{a,b}
               \|(1-P_\Omega-P_{\mathcal P})v_{ab}\|^2 .                    \tag{66}
\]
Thus a bound on (66) suffices for the same iteration. These quantities can be defined using only separated readings. For each \(v\), \(\|P_{\mathcal P} v\|^2\) is the supremum of \(|\langle w,v\rangle|^2/\|w\|^2\) over nonzero finite linear combinations of the indicated letters, by Cauchy–Schwarz and approximation to the projection. A countable dense list of positions and coefficients suffices, by continuity of the reflected norms. This reduction has a cost. A single four-point estimate has become a uniform estimate for the corresponding Gram matrices.

**PROVED, positive control.** For the canonical stress of the free massive scalar in the normalization under (25), (62) holds at large \(R\). In the free Wick rule a connected contraction of four normal-ordered quadratics is a cycle through all four vertices. Each differentiated propagator between times at distance \(d\ge1\) is bounded by \(C_m d^{-3/2}e^{-md}\), uniformly in the spatial displacement and for the fixed finite derivative orders. Indeed in the mass-shell integral bound the spatial phase by one. For bounded momentum, \(\sqrt{m^2+|p|^2}-m\ge c_m|p|^2\), giving the power by scaling. For \(|p|\ge1\) use a linear bound and absorb the polynomial multipliers. Each edge has \(d\ge2r\), and the cycle has total time variation at least \(12r\). Thus \(|U|\le C_m r^{-6} e^{-12mr}\) for \(r\ge1\). On the other hand \(F(2r)\ge c_m r^{-3}e^{-4mr}\) at large \(r\). A spatial diagonal of the Euclidean stress creates a pair with nonzero multiplier at zero momenta, from the time derivative product and mass term with equal signs. Restrict both three-momenta to balls of radius \(r^{-1/2}\) for this lower bound. The claimed control follows. For a scale-invariant example with a nonzero dimension-four stress two-point function, \(A(R)\) is a positive constant. The recurrence cannot place that constant strictly below its contracting threshold. This agrees with the Maxwell control in row 2322.

**PROVED, a gapped example that fails (62).** In that same massive scalar theory change the stress by a nonzero multiple of
\[
              I_{ab}=(\partial_a\partial_b-\delta_{ab}\Delta)
                                                      :\!\varphi^3\!: .
\]
This is a local conserved improvement. The divergence vanishes identically, also on distributions, so it does not change the flux in (17). Equivalently contract the differential operator with the derivative of the smooth test and integrate by parts, extending the Wick kernels at coincidences as necessary. The test derivatives already vanish there. It adds three-particle weight to the vacuum tensor, leaving the first threshold \(2m\). It is an example for the general Ward argument, with **different** short-distance behavior from the Yang–Mills normalization.

Consider the component \(11\) on both letters of \(v_{ab}\) at the second displacement of (60), of length \(2\sqrt3 r\). To see the obstruction it is better to use the ball part near \(\mathbf z=0\). Project the two-letter vector onto one-particle states. Only the two cross terms of the quadratic and cubic contribute by Wick parity. In each, the vertices have two contractions with one another and a single external line left at the cubic. If the cubic is **nearer** the reflecting plane, its external momentum \(\mathbf p\) has heat factor \(e^{-r E_{\mathbf p}}\). The two internal lines each have time \(2r\). If the cubic is farther, the external factor is \(e^{-3r E_{\mathbf p}}\). The nearer contribution cannot cancel. For detail, at \(\mathbf p\to0\), with both internal momenta tending to zero, the far quadratic has a nonzero multiplier from the two time derivatives and the mass term as above. At the near cubic the total time derivative on its three lines has signed energy limit \(2m-m=m\) up to overall sign. The spatial part vanishes there. Thus \(I_{11}\) has nonzero limiting multiplier \(-m^2\). All permutations of the two contractions give the same product. On \(|\mathbf p|\le r^{-1/2},\ |\mathbf z|\le1\) the internal integral divided by \(r^{-3}e^{-4mr}\) tends uniformly to a nonzero constant. Scale both internal momenta by \(r^{-1/2}\), use the same quadratic and linear bounds as in the positive control for domination, and note that all spatial phases tend uniformly to one on bounded rescaled sets. The reverse term has the same internal upper bound times its smaller external factor. The one-particle norm squared is therefore bounded below by \(c r^{-15/2} e^{-10mr}\), integrating over the indicated external ball in the massive one-particle measure.

The two other pairings in \(M-U\) are \(O(e^{-16mr})\) uniformly, since the single-letter spectrum begins at \(2m\). Vacuum subtraction has already occurred. The ball average costs at worst another factor \(C r^{-3}\) on the lower bound, and \(M\) is nonnegative everywhere. Thus \(\mathcal A_R U\) exceeds any constant times \(R^8 F(R/2)^3=O(R^8 e^{-12mr})\) eventually. The physical spectrum is still gapped. The one-particle contribution just exhibited is orthogonal to \(\mathcal P\) and is removed in (66). This example is a reason for giving both versions of the sufficient hypothesis.

### A dimensionless version allowing logarithmic losses

**PROVED.** There is a second way to use (61). It can be cheaper when \(F(R/2)\) is small. At \(R_n=2^n R_0,\ A_n=A(R_n)\), define the nonnegative ratio
\[
        B_n=\frac{\mathcal A_{R_n} M_{\rm vis}}{F(R_n/2)\,F(R_n)} .
\]
The unprojected ratio also suffices. The denominator has **two** powers of the two-point function at different distances. For example the canonical massive scalar has bounded unprojected ratio on a tail by the estimates above and (61). Since \(F>0\), the first line of (61) gives
\[
                       A_n\le C_2 B_n A_{n-1}^2 .
\]
Let \(b_n=\max(1,C_2 B_n)\). If the phase has no gap, (19) implies \(\log A_n/2^n\to0\). In fact the Laplace rate of \(F\) is zero since it dominates half the stress-difference reading and is bounded on a tail. Iterating the last inequality and taking logarithms backwards from arbitrarily late \(n\) gives
\[
                    A_l\ \ge\
                     \exp\left[-\sum_{j\ge1}2^{-j}\log b_{l+j}\right] .        \tag{67}
\]
An infinite sum on the right in the exponent gives the trivial lower bound zero. On the other hand the eighth inverse moment implies \(\sum_n A_n<\infty\). Sum \(R_n^8 e^{-R_n E}\) first. For \(R_n E\le1\) use geometric growth, for \(R_n E>1\) the exponential, giving a bound \(C E^{-8}\). Above a fixed positive energy use also a reserved factor \(e^{-R_0 E/2}\), for integrability at infinity. Use the component comparison proving (65).

Consequently that moment plus **divergence of the sum over \(l\) of the right side of (67)** suffices for a full gap. For example it is enough that \(B_n\le C'(n+1)\log(n+2)\) on a tail with *any* fixed \(C'\). Indeed the geometric mean in (67) is at most the arithmetic mean of the \(b_{l+j}\) with weights \(2^{-j}\), at most \(C''(l+1)\log(l+2)\) since both \(l+j+1\) and \(\log(l+j+2)\) are bounded by \(1+j\) times their \(j=0\) versions. The reciprocal sum diverges. Losses through \(\log R\log\log R\) in this particular ratio can thus be tolerated.

**ARGUED.** A bound by \(C F(R/2)^2\) for \(M\), the more immediate normalized fourth-moment estimate, gives only \(A_n\le C' A_{n-1}^{3/2}\) from the first line of (61). That recurrence by itself permits a stretched exponential \(A_n=(C')^{-2}\exp[-c(3/2)^n]\) with zero physical rate. A finite inverse moment by itself permits the same. The long pairing in (61), or another way to limit this specific excess, is doing real work.

## Removing the phase means from the doubling test

**ARGUED.** One can improve the last comparison. The pressure problem is posed on the periodic law. Even a correct bound on the fourth cumulant after centering in a particular character can be difficult to feed from that law. A different Ward derivative gives a comparison with **no phase-dependent input** and with only the traceless part of the tensor throughout. This is a second use of the idea of changing the positions at which a cost is collected.

### Theorem 9. A periodic shear criterion using two and four insertions

**PROVED under the same October hypotheses.** Write \(J^\circ=J-\delta\operatorname{Tr}(J)/4\) for the *Euclidean* traceless tensor. In (59)–(61) replace \(\mathcal J\) by \(J^\circ\) and take all readings on the **periodic limiting table**. Use \(F^\circ,A^\circ,U^\circ,M^\circ\) for the resulting quantities. In \(M^\circ\), subtract just the ordinary periodic vacuum product, equivalently the squared modulus of the periodic mean of the two-letter word. Increase the ball radius in (60) to \(5\sqrt3 R\), keeping the second displacement fixed. Denote that operation by \(\mathcal A_R^\circ\). With an absolute constant \(C_3\), the conclusions now read
\[
 \begin{split}
   F^\circ(R)^2
     &\le C_3 R^8 F^\circ(R/2)\,\mathcal A_R^\circ M^\circ,\\
   \mathcal A_R^\circ M^\circ
     &\le \mathcal A_R^\circ U^\circ+C_3 F^\circ(R/2)F^\circ(R).              \tag{68}
 \end{split}
\]
Thus either of the following suffices for the full gap in **every character**, including the selected one.

1. The analogue of (62) on a sequence of successive doublings and the corresponding small-scale entrance of (63). Here this means just one sufficiently small value of \(R^8 F^\circ(R)\) at the starting distance, which can be large.
2. Finiteness of row 2322's **periodic** eighth inverse moment, and, along one doubling sequence \(R_n=2^n R_0,\ n\ge1\),
\[
      \mathcal A_{R_n}^\circ M^\circ
            \ \le\ C_4' (n+1)\log(n+2)\, F^\circ(R_n/2) F^\circ(R_n).         \tag{69}
\]
Here \(C_4'\) may be any fixed finite constant. The more general summation test (67) works as well.

The angles in the second line of (68) and the sign of the reflected components have the same conventions as in Theorem 8. No assumption of a traceless *physical stress tensor* is made. Such an assumption would lose the trace anomaly.

**PROVED, angular derivative.** The expectations of \(J^\circ\) vanish in all characters by orthogonal covariance. Use
\[
              D=J_{11}-J_{33},\qquad B=J_{31}.
\]
For this proof denote by \(F_D,F_B\) their reflected two-point norms at distance \(R\). At separation \(Re_3\) the ordinary \(DD\) reading is \(F_D\) and the ordinary \(BB\) reading is \(-F_B\). Rotate the separation towards \(e_1\). The rotated tensor components in the correlation change at first order by \(D\mapsto D+4\theta B\) and \(B\mapsto B-\theta D\), from multiplying the real tensor by the rotation and its transpose. Therefore
\[
       R\,\partial_{x_1} S(D(0),B(x))\big|_{x=Re_3}
                         =-F_D(R)-4F_B(R).                                  \tag{70}
\]
Changing the endpoint moved changes only the overall sign. In particular there is no loss from cancellations or from a small radial derivative. Spatial permutations give the same norms for each \(J_{jj}-J_{33}\) and for each \(J_{3j}\). All traceless diagonal entries are fixed linear combinations of the former. Spatial off-diagonals are rotations of half a spatial difference. By the triangle inequality,
\[
                    F^\circ(R)\le C(F_D(R)+4F_B(R)).
\]
This derivation works in the mixed table. Each side is a fixed separated reading or derivative there.

**PROVED, a compact tangential translation.** Put the points at \(-R e_3/2,+R e_3/2\). To translate the first point in direction 1, use a smooth cutoff \(\chi\) equal to one on \([-4,4]\) and zero outside \((-5,5)\). Define
\[
 \psi(\mathbf y)=y_2\prod_{l=0}^2 \chi(y_l/R),\qquad
 v(\mathbf y,s)=\mathbf1_{[-4R,0]}(s)
          \big[(\partial_2\psi)e_1-(\partial_1\psi)e_2\big] .
\]
This is divergence-free even across the jumps. It equals \(e_1\) near the first insertion and zero near the second. Smooth the time indicator before applying (17) to its components. The trace contribution to \(\sum_{a,b}\partial_a v_b J_{ab}\) vanishes identically. Take the limit in the compact boundary integrals, which are separated from the insertions. The top and bottom have bounded densities on spatial cubes of half-width \(5R\). The remaining densities are \(O(1/R)\) on the four-dimensional part with \(|\mathbf y|\ge4R,\ -4R\le s\le0\). In particular the total variation is \(O(R^3)\). For the mixture one can either use the Ward law of its own table or average the phase identities. For the latter use (70) at the endpoints and boundedness of separated readings on the compact integration region. A finite cover by rotated buffered slabs and the cited cap under (57) give this boundedness uniformly in the character.

Apply the geometry in (61) to all the resulting terms. For the four-dimensional part take the spatial part of the new time axis antiparallel to \(\mathbf y\). Then the projection of the insertion is at most \(-2\sqrt3 R\). On the bottom use a perpendicular spatial part. On the top take the original time. Thus the same two-letter test works, with just the enlarged top radius. Cauchy–Schwarz can be applied in the periodic OS space itself. The single letter on one side has zero mean, so the ordinary periodic vacuum subtraction suffices. Monotonicity of \(F^\circ\) is immediate by the heat interpretation, also in the mean. This proves (68) using (70) instead of (64). In the cumulant identity the pair products are now products of **periodic** readings. They may include variation between the phases.

**PROVED, transfer to all phases.** Applying the quadratic argument to (68) gives exponential decay for \(F^\circ\) under the first condition. Under the second, \(\sum_n (2^n R_0)^8 F^\circ(2^n R_0)<\infty\) in the periodic law by the component argument for (65), Tonelli and the dyadic estimate after (67). Bounded positive-time norms at any fixed distance control the high-energy tail uniformly after averaging. The proof of (67) now uses the positive Laplace transform \(F^\circ\). If its rate were zero it would contradict divergence of \(\sum_{n\ge1}[(n+1)\log(n+2)]^{-1}\). Either way the periodic point reading of \(X\) is bounded above by \(2F^\circ\), giving a positive \(\mu_{\rm per}\). Apply (26). This step does not infer pointwise finiteness of a moment from finiteness of its mean.

**PROVED, measuring the proposed input.** For each fixed \(R\) the quantities in (68) use only two- and four-letter readings of the original stress multiplet and products of numbers already read. One can take finite Riemann sums for the ball in (60) and replace each point by a smooth bump with sufficiently small support. For the finite list use the section and lattice weights of Corollary 3 componentwise. First take the mesh and period limits, then shrink the bumps and refine the Riemann sums. Smoothness of the limiting periodic table on compact separated configurations gives exactly (68)'s quantities. One can subtract more than the one vacuum if desired. Subtract the squared ground projection by taking a further large-time limit of the same four letters in two groups. This gives \(\int\sum_{a,b}\|(1-P_{\Omega_\alpha})v_{ab,\alpha}\|^2\,d\lambda\) for the bilocal part. The first inequality still holds since the single letters are orthogonal to the ground space by their vanishing phase means. This larger subtraction can help with (69).

**ARGUED, remaining problem.** I do not know (69), or a sign bound implying it, for the calibrated \(J^\circ\) on the Wilson sequence. A normalized fourth moment at separation \(R/2\) alone misses its longer factor. An estimate on elementary plaquettes at fixed coupling would need to survive the insertion coefficients, both limits and the factor \(F^\circ(R)\) in the denominator. The eighth inverse moment also remains open. This is a route to the gap from two different kinds of information, without assuming an exponential input in either of them.


## A volume factor in the number of required momenta

**ARGUED.** There is more information in the two readings than the fixed-\(k\) result (48). On the actual tori it is possible to put a number of tests proportional to the spatial volume on the input list. The issue is the price of calibrating so many tests. It cannot be justified by convergence at fixed separations. The following proof compares the same fourth moment in *three different transfer directions*. It uses exactly known reflection geometry and no hypotheses on the density of states. The conclusion gives another option for the open physical input, stated in (72) and (81) below.

### Theorem 10. A positive fraction of the momentum grid is necessary

**PROVED under the hypotheses for Theorems 3–6.** Keep all three spatial one-unit shifts on the tori of (30). Use joint phases \(z_i\in\Gamma_P=(\mu_P)^3\), with \(\mu_P\) the \(P\)-th roots of unity. There are \(P^3\) bins. These labels can identify momenta differing by \(2\pi\) in physical units. Use **distinct bins** even when each contains many levels. Keep \(w_j,E_j\) as in Theorem 3.

For clarity, fix \(\delta>0\) and, for a slot \(j\), count
\[
  D_j(\delta)=\#\{z_i:0<E_i-E_j<\delta\}.                                   \tag{71}
\]
One may further require any exact selection rule obeyed by all the test insertions below, such as the equal electric labels in Theorem 3. On any cofinal choice of tori in the mesh-first order take sets \(J\) of initial slots. Suppose
\[
     \sum_{j\in J}w_j D_j(\delta)=o(P^3),\qquad
     \limsup\sum_{j\in J}w_j=\alpha .                                       \tag{72}
\]
Here and in the refinements below a cofinal choice means arbitrarily late refined periods, with arbitrarily fine meshes at each. Equivalently one can take an outer subsequence and inner subsequences, using iterated upper limits on them. Then
\[
                     \boxed{\ \lambda\{\xi:m_\xi\ge\delta\}\ \ge\alpha.\ }    \tag{73}
\]
In particular if the whole weighted count is \(o(P^3)\), **every** character has a full gap at least \(\delta\). Conversely if some character has \(m_\xi<\delta\), the full weighted count divided by \(P^3\) has strictly positive iterated lower limit. Positive \(\alpha\) in (72) suffices to obtain some nontrivial gapped phases. The statements are about the physical spectrum in the continuum even though (71) only counts *available* destinations on the unmarked tori.

**PROVED, finer version.** Use any open patch \(\mathcal O\) in positive energy increment and joint relative angle with all three relative phases different from one. Replace (71) by the number of distinct destination bins for which \((E_i-E_j,z_i\bar z_j)\in\mathcal O\). In (73) count the characters whose physical spectral projection onto this patch is zero, using the folded joint phases. This gives (71)–(73) by using
\[
           (0,\delta)\times(\mathbb T\setminus\{1\})^3.
\]
Indeed any orbit meeting \(0<E<\delta\) meets this patch. One may first boost to have nonzero spatial momentum at an energy still below \(\delta\), then rotate to avoid a finite list of small circles and points on the momentum sphere. This works for a null orbit as well. Full support and openness of the set of characters meeting a patch follow as in (54).

### A four-copy estimate uniform in the cutoff and in the translates

**PROVED.** Fix a linear combination of the smeared test words as in (30). Apply the product of the **fourth forward spatial differences** in the three coordinates to the entire word, in physical integer steps. Write \(V\) for this differenced slab, still of temporal width \(b\), and \(\Pi_z\) for the projection to joint phase \(z\). The key estimate is
\[
 \boxed{\quad
   \sum_{z\in\Gamma_P}\ \sum_{j,k:\ z_j=z_k}
      \min(w_j,w_k)\, r_j^{-2b}r_k^{-2b}
              |(V^*\Pi_z V)_{jk}|^2
                        \ \le\ C_V P^{-3} .\quad}                           \tag{74}
\]
The constant depends on the underlying fixed tests. It is valid for all sufficiently late refined periods and all sufficiently fine meshes at each, with mesh threshold allowed to depend on the period. There is no rate in the convergence of any hierarchy in this assertion.

First record two rules for reading the same integral in an axial direction \(x\). The layer proof of (28) works in that direction with exactly the same normalizing volume. The mirrored conjugate of a marked word is again an allowed test, including when \(x\) is spatial. This uses the signed action and conjugation of the actual calibrated section at fine meshes, `YM/Source/Construction` 64–98, in addition to the citations at (28). Every slab below is padded at both ends. A **fixed** separated product of the marks, with any fixed reflected copies and integer offsets, has bounded expectation on this tail by the two ordered limits. All the following bounds will reduce to a finite list of such products.

* For two slabs \(A,B'\) of widths \(L_A,L_B\), separated around the circle by empty arcs \(g,h'\) with \(g+h'=P-L_A-L_B\), the absolute coefficient sum is
\[
                 \sum_{i,j}|A_{ij} B'_{ji}|\,s_i^g s_j^{h'},                 \tag{75}
\]
where \(s_i>0\) are the normalized one-unit transfer eigenvalues along \(x\). Name the arcs to give this order of powers. The sum bounds the absolute reading. It is convex in \(g\) with the total fixed, term by term. At either endpoint with one empty arc zero, Cauchy–Schwarz bounds it by a product of two square roots. These are the readings of each slab paired with its own reflected conjugate, with zero intervening arc on that side and the remaining \(P-2L_A\) or \(P-2L_B\) on the other. Padding separates the actual marks at a zero arc. This works if both widths are less than \(P/2\). In particular, two groups of fixed shape at arbitrary separated positions along one coordinate have uniformly bounded pairing, even with arbitrary transverse offset between groups. Each factor at each endpoint contains only fixed offsets after a common translation. The same endpoint argument works for variable shapes if the four reflected readings can in turn be bounded. Nonnegative sums can always be truncated first.
* More generally one may split each gap in (75) into two nonnegative parts before applying Cauchy–Schwarz, provided **twice** the total parts assigned to each slab add to \(P\) after including twice its width. This is again an ordinary reflected reading for each factor. For example, for
\[
     0<g<P/6,\qquad L_A=O(1),\qquad L_B<P/6
\]
one can take arcs \(2g,P-2L_A-2g\) in the \(A\) reading, and arcs \(0,P-2L_B\) in the \(B'\) reading. The zero arc for the latter lies on the side facing \(A\). These choices keep *both* readings on the original torus.


Let \(U_y\) be translation by \(y\in(\mathbb Z/P)^3\), set \(Q_y=V^*U_y VU_y^*\), and take \(t=1\). Consider
\[
   C(u,y)=\operatorname{Tr}
       \big[Q_y R^t U_u Q_y^* U_u^* R^{P-4b-t}\big].                         \tag{76}
\]
The four blocks have fixed, disjoint, padded time windows. Their spatial centers are the corners \(0,y,u,u+y\), in some order. Each window contains one fixed differenced word or its time adjoint, with a finite sum over word choices understood. First \(|C(u,y)|\le C(0,y)\) by expansion in the time basis. This is bounded uniformly in \(y\) when \(|y_a|\le P/32\) for the signed representatives. In fact at \(u=0\) there are just two spatial positions, each with fixed temporal offsets. For any sufficiently large component of \(y\) use the first rule for the two groups in that direction. For bounded components there are finitely many tests.

Hereafter take also \(|u_a|\le P/32\). We prove
\[
       \sum_{u,y\ \text{in these boxes}} |C(u,y)|=O(P^3).                    \tag{77}
\]
Put \(d=\max_a\min(|y_a|,|u_a|)\) and select an axis \(x\) attaining it. When \(d\) exceeds a fixed constant depending on the tests, the leftmost projected corner is unique and is separated by at least \(d\) from the next. This holds with either sign of either component. Suppose additionally that in a spatial coordinate \(v\ne x\) at least one of \(|y_v|,|u_v|\) exceeds a sufficiently large fixed constant. Under these two conditions we claim \(|C(u,y)|\le C' d^{-4}\).

Expand all differences except the \(x\)-difference of that leftmost word. It is a single slab \(A\) with fixed width and four successive unit shifts in its difference. The remaining three fit in \(B'\) of width at most \(P/16+O(1)\), beginning with fixed padding at the left end of their projection. The short gap \(g\) between them and \(A\) is between \(d-O(1)\) and \(P/16+O(1)\). The long gap \(h'\) is at least \(P/2\). Only the two gaps change as \(A\) moves. In each term of (75) the fourth difference therefore contributes the multiplier \(|1-s_j/s_i|^4\), numbering the gaps so \(g\) shrinks. With \(D=\lfloor d/3\rfloor\) and \(q=s_j/s_i>0\),
\[
             |1-q|^4\le C D^{-4}(q^D+q^{-D}).
\]
For \(q\le1\) use \(1-q\le|\log q|\) and boundedness of \(r^4e^{-r}\) for \(r\ge0\). For \(q>1\) factor out \(q^4\) and use \(D-4\ge D/2\) for large \(d\). It suffices to bound (75) for \(g\pm D,h'\mp D\). Both shifted short gaps are positive and less than \(P/6\) on the indicated tail.

Apply the second rule. The \(A\) factor is bounded by the first rule, being just two fixed shapes at variable separation. For the \(B'\) factor the following is the important geometry.

1. It consists of **three pairs** in the original three time windows. In each pair a word and its \(x\)-mirror have the same time and the same transverse center. Their \(x\)-distance may vary. Their supports are disjoint by the padding at the reflection plane. The \(x\)-span of the whole configuration is at most \(P/8+O(1)\).
2. In coordinate \(v\) the three centers have range at least \(\max(|y_v|,|u_v|)-O(1)\). Any three vertices of the parallelogram contain an edge in each original direction. Thus in **time order** some two consecutive centers differ in \(v\) by at least half that range. The constants in the extra condition on \(v\) are chosen to leave room for the fixed stencils and padding.
3. Read in time with those two windows as one group and the remaining window as the other. Apply the first rule. The time widths are bounded, so each resulting mirror has fixed relative time offsets at the endpoints, after periodic translation if needed. The singleton group and its time mirror now have only two \(x\)-positions, with a fixed shape at each. Its bound follows by reading in \(x\) with the first rule. If two positions are within a fixed distance, use a single fixed separated test from a finite list.
4. The other group and its time mirror still have the two widely separated \(v\)-positions. Read in \(v\) and use the first rule again. Each resulting reflected group has only two \(x\)-positions. At each of them the time offsets and the new \(v\)-offsets are fixed. Again use the first rule in \(x\), or the bounded-distance alternative. Each new reflection is across an end of a padded slab containing all the marks being reflected in that coordinate. Thus no two insertions are made coincident in reducing to the fixed tests. Each translation used here is integral in physical units, and taking the adjoint of a slab leaves the transverse coordinates unchanged.

This proves the claimed decay. If the extra condition on \(v\) fails, **both** \(u,y\) are bounded in the other two axes. There are \(O(P^2)\) such pairs for the three choices of \(x\), covered by the uniform bound on (76). For \(d\le L\) there are \(O((1+L)^3 P^3)\) pairs, since on each axis one of the two components lies in a fixed interval of length \(2L\). Use the uniform bound for small \(d\) and sum the \(d^{-4}\) estimate on dyadic intervals thereafter. This proves (77). The second spatial direction in step 4 permits a fourth power to beat the three-dimensional count without requiring any uniform bound on general moving six-point functions.


To recover a **positive** sum from (77), take \(\nu\) the distribution of the difference of two independent uniform integer vectors in \([0,\lfloor P/32\rfloor]^3\), reduced modulo \(P\). It has mass \(O(P^{-3})\) at any point. Its Fourier coefficients are real nonnegative squared moduli, equal to one at the identity. Average (76) with \(\nu(u)\nu(y)\). Before the \(y\) average, the \(u\) average is the sum of
\[
      r_j^{P-4b-t} r_k^t\,\widehat\nu(z_k\bar z_j)
                 |(Q_y)_{jk}|^2,\qquad
      (Q_y)_{jk}=\sum_z(z\bar z_k)^y(V^*\Pi_z V)_{jk}.
\]
Keep only \(z_j=z_k\). Decrease the weight to \(\min(w_j,w_k)r_j^{-2b}r_k^{-2b}\) as in (50). The decrease **before** averaging in \(y\) is important.

To see why the remaining average dominates (74)'s left side, write the minimum as
\(\int_0^1 \mathbf1_{w_j>s}\mathbf1_{w_k>s}\,ds\). For fixed \(s>0\) and common initial phase \(m\), restrict the columns of \(V\operatorname{diag}(r_j^{-b})\) to these slots, obtaining a finite list \(X\). Write \(G_z=X^*\Pi_z X\). The sum for this block at \(y\) is
\[
                   \Big\|\sum_z(z\bar m)^y G_z\Big\|_{\rm HS}^2 .
\]
Its \(\nu(y)\) average is at least \(\sum_z\operatorname{Tr} G_z^2\). Indeed the cross coefficients are \(\widehat\nu(z\bar z')\operatorname{Tr}(G_zG_{z'})\ge0\), by positivity of both matrices. An individual off-diagonal entry in this argument may have either sign. Integrating and summing gives the asserted domination. By (77) the double average costs \(O(P^{-6} P^3)\). This proves (74), including all multiplicities.

### A matching that charges a destination once within each starting momentum

**PROVED.** There is a strengthening of (72). For each \(s>0,m,z\), form the bipartite graph
\[
      \{j\in J:w_j>s,\ z_j=m\}\longrightarrow \{i:z_i=z\}
\]
with edges in \(\mathcal O\), including any valid pruning. Write \(l_{s,m,z}\) for its maximum matching size and put
\[
                    \mathcal L(J)=\int_0^1\sum_{m,z} l_{s,m,z}\,ds.         \tag{78}
\]
For each \(m,z\) there is a fresh copy of the graph. In particular an endpoint used from two **different** initial momenta need not be charged just once. This restriction on the gain is real in the proof. Clearly \(\mathcal L(J)\le\sum_{j\in J}w_j D_j(\mathcal O)\) by counting possible initial slots. It suffices in (72) to use \(\mathcal L(J)=o(P^3)\).

Indeed use \(X\) as above restricted also to \(J\), and \(Y=\Pi_z X\). At level \(s\) the sum of \(|Y_{ij}|^2\) on the graph is at most
\[
                       2\sqrt{l_{s,m,z}\operatorname{Tr}(Y^*Y)^2},
\]
where the trace means the trace of the square. Take both sets of vertices touched by a maximum matching. They cover every edge, since an uncovered edge could be added. Sum the column norms squared on one set and the row norms squared on the other. Each is at most the displayed bound without the factor two, by Cauchy–Schwarz and the sum of squared diagonal entries bounded by the squared Hilbert–Schmidt norm of the respective Gram matrix. This also works for infinitely many rows, since the matching size is bounded by the finite number of columns. Applying Cauchy–Schwarz over all blocks and levels and using (74) gives
\[
       \sum_{\substack{j\in J,\ i\\ \text{permitted edge}}}
                     w_j r_j^{-2b}|V_{ij}|^2
                \le 2\sqrt{C_V\mathcal L(J)/P^3}.                            \tag{79}
\]
There is no unproved estimate for marked columns in this use of (74). In estimating the integral of the square of the Gram matrix one merely omits nonnegative terms for slots outside \(J\).


**PROVED, passing to a statement about phases.** First keep the fixed words and mollifiers. On the edge set use one input, its first output the differenced word, with any finite list of auxiliary outputs as in (50). Multiply the first output entries by a continuous factor of absolute value at most one supported inside the patch in \((\min(1,r_i/r_j),z_i\bar z_j)\), away from energy zero. The norm from \(J\) vanishes in the ordered limits by (79). On the complement use (51), bounding the matching by \(\sum_{j\notin J}w_j\). Use a cofinal choice realizing \(\alpha\) as a limit. This gives (53) with \(k=1\), bounded above by \(\sqrt{1-\alpha}\) plus the square root of (52), after the same passage to point words and large \(t\) in (50). The \(t\) in (76) stays fixed. Polynomial approximation in Theorem 4 works on the product of three circles by the same argument. Constants in (74) need not be uniform as the supports shrink, since (79) was used first.

In the proof of (54) take a continuous \(F\) positive throughout the patch and zero outside it in the compact variables. Include the operator
\[
                    \prod_{a=1}^3(1-U_a)^4
\]
in the first output. The range of its product with \(F\) is dense in the patch subspace, because the multiplier is nonzero there. All the continuous scalar normalizations of that output can be made **before** the difference. In fact the section construction at (54) approximates the preimage under this bounded operator by finite point words, and then one applies the difference exactly. The extra vacuum output is unrestricted. Let the test factors increase to one on the patch, exhaust the countable list and remove the regularization as there. We obtain
\[
               \lambda\{\xi:P_{\mathcal O,\xi}\ne0\}\le 1-\alpha.             \tag{80}
\]
This proves (73) and its refinements. In particular the constants depending on a word have disappeared. The argument would be invalid if one used (48) for a growing number of words without (74) or another estimate uniform in that number.

### A trace at logarithmic time

**PROVED.** One unmarked sufficient input has a particularly simple form. On each target torus write \(\varepsilon_i=E_i-\min E\) and
\[
          Z_{\rm vac}(s)=\sum_i e^{-s\varepsilon_i}.
\]
This uses the actual spatial box and coupling with the time power changed, normalized by the top. For any \(c>0\), if cofinally
\[
     \limsup\frac{\log Z_{\rm vac}(c\log P)}{\log P}\le a<3,
                  \qquad\text{then}\qquad
                    \inf_\xi m_\xi\ \ge\ \frac{3-a}{c}.                      \tag{81}
\]
Use either iterated upper limits on that choice or an iterated lower limit for existence of such a choice. Equivalently a gapless character requires the lower limit on the left to be at least three **for every** fixed \(c>0\). Rounding the time down to whole mesh steps in the hypothesis suffices by monotonicity.

Indeed for \(\delta<(3-a)/c\) choose \(d>0\) with \(a+c(d+\delta)<3\). The population with \(\varepsilon_j>d\) has total \(w_j\) at most \(e^{-(P-c\log P)d} Z_{\rm vac}(c\log P)\), since the vacuum term in \(Z_{\rm vac}(P)\) is at least one. For the remaining slots the total number of possible endpoints in the band of (71), even with multiplicities, is at most
\[
                 e^{c\log P(d+\delta)} Z_{\rm vac}(c\log P)=o(P^3).
\]
Apply (72) with \(\alpha=1\) and let \(\delta\) increase. More generally the thermal tail condition plus the last count, or just a count of distinct bins in that band, suffices by the same proof. One can take \(d=d_P\) if the tail still vanishes.

**ARGUED.** The logarithm in (81) is a natural time at which to ask the question. Even in a gapped gas a fixed positive temperature in growing volume can cost an exponential in the volume. Conversely a fixed number of extremely soft levels or a growing population sharing a few momenta need not obstruct (72). Unlike (1), the condition allows a polynomial partition sum and does not require a dominant vacuum fraction. Its time length is much shorter than the spatial period. Thus (81) is a different entrance, without a general implication from a small loss at comparable sides established here. I do not have the requisite shortage or trace bound for the October Wilson family.


## Letting the number of insertions grow

**ARGUED.** A's amplification step poses a harder question about (81). Could the price of reading many positions be bounded per position, even when their number goes to infinity? A bound at *each fixed order* would leave this question open. There is an input specifically suited to it inside the October construction. It is a chessboard bound on a whole product before taking roots. I use that bound on different sets of copies in four different directions. This leads to the following stronger result.

### Theorem 11. A lower bound on the unmarked thermal trace from any low continuum energy

**PROVED under the cited October inputs including the replication bound below.** Take the same family and refinement for all tests. Put \(m=\inf_\xi m_\xi\) and retain the vacuum-normalized \(Z_{\rm vac}\) of (81). For every fixed \(c>0\),
\[
  \boxed{\quad
  \liminf_{P\ {\rm refined}\to\infty}\liminf_{\rm mesh}
        \frac{\log(1+\log Z_{\rm vac}(c\log P))}{\log P}
              \ \ge\ \max(0,1-cm/3).\quad}                                 \tag{82}
\]
Consequently, if for some \(0<\sigma\le1\) one has, cofinally in the prescribed order,
\[
                 \log Z_{\rm vac}(c\log P)\le P^{1-\sigma+o(1)},
                 \qquad\text{then}\qquad \inf_\xi m_\xi\ge 3\sigma/c.         \tag{83}
\]
In particular a polynomial bound on the **partition sum itself**, with *any fixed power*, suffices and gives \(3/c\). In the gapless case **even the logarithm** must be at least \(P^{1-o(1)}\) at every such time. There is a further improvement below for the use of this trace bound. The extra input for (82) concerns the cost of local operators. It assumes no pressure bound for any box.

**CITED and CHECKED by this reader at statement and witness level, unrefereed, no kernel replay.** The following paths are at the October pin used for (19). I spell out why the extra input can be taken on the family used there.

* `YM/Independent/ConstructionRun` 12–31 selects `fundedRun`, of type `Run G`. `YM/Nonperturbative/Continuum` 26–48 and `YM/Nonperturbative/Headlines` 17–36 use precisely its family. Read `YM/Nonperturbative/HeadlineSpec` 73–95, 141–155 and `YM/Extraction/Limits` 24–45 for the ordered tests and common table. Use this particular realization with the earlier October hypotheses. There is no inference that a separate existential witness with just the public conclusions has the extra bound.
* `YM/FullVolume/Cross` 30–53, 65–75 gives `R.makes` and `Run.again` for that run, including `Extraction.Wcmain`. `YM/FullVolume/Rent` 16–28, 120–128 gives `Funded` for the calibrated primaries, using the constant row of each required label in `YM/Bid/Drops` 16, 23, 41. See also `YM/FullVolume/Literal` 24–33 for the application including differences. By `YM/FullVolume/Sluggish` 12–19, for each of the finitely many labels and each sufficiently fine fixed level \(l\), at all sufficiently large \(N\) and **all** periods the insertion at zero is interior to the centered \(a_l\) cell and has replication root bounded by a constant \(B_l\). This includes literal Wilson coefficients. One can take the maximum over conjugates and signed images, by `YM/Source/Construction` 71–98.
* `YM/Lattice/Scale` 28–41, 67–92, 99–109, 184–189 makes \(P\) divisible by four and \(a_l\) the reciprocal of a divisor of \(h\) for \(N\ge l\). Use a site tiling at any fixed coarser level \(j\) with origin zero, of physical side \(a_j\). See `YM/Cells/Tiling` 19–46, 220–227, `YM/Cells/Margins` 18–21, `YM/Cells/Packing` 26–46, 81–84. The small centered span divides this tiling's side. `YM/FullVolume/Cohort` 17–31 (`staff`) moves the mark to **any** indicated cell at distance at least \(3a_l\) from its faces, allowing its prescribed orientation, with the same root bound. The citation at `Cohort` 45–66 also shows the use of divisibility and the seam law. `YM/Cells/Embedded` 25–38 (`planted`) bounds the absolute integral of any finite product in distinct cells by the product of these prices. The cardinality restriction is just the injection into the cells. The mesh threshold for the individual prices is independent of this cardinality.

Thus if a pattern always has at most one of these anchors per \(a_j\) cell, each at a prescribed positive margin, its absolute expectation is at most \(B^r\) for \(r\) anchors. Choose \(l\) **after** that margin and before either cutoff limit. For separate bump sums in those cells a constant per anchor still works, by summing absolute coefficients, since \(a^4\sum |f|\) is bounded for a fixed smooth compact bump. This use is stronger than just quoting `YM/FullVolume/Discrete` 48–52 and `Literal` 62 for an unspecified constant at each fixed arity. I have not used a bound uniform as the cell spacing itself goes to zero.

### The proof, first making a complex estimate uniform in arity

**PROVED.** In any axial direction group the marks by slabs of width **one physical unit**, with integer boundaries. The \(a_j\) cells subdivide these slabs. A marked unit slab \(A\) containing \(r\) of the above separated marks has
\[
                         \|A\|_{P}\le B^r,                                 \tag{84}
\]
where the norm is the Schatten norm, \(\|A\|_p=(\operatorname{Tr}|A|^p)^{1/p}\). As in (30) all layers include the normalizing factor. In fact \(\operatorname{Tr}(A^* A)^{P/2}\) is one torus reading with \(P\) unit slabs, alternately reflected and direct. Every reflected mark is still in its own small cell, with the same margin. The root bound thus costs at most \(B^{rP}\). The statement also applies to many marks in one slab if they are in distinct small cells. An empty unit slab has norm one. This is where taking a whole product matters.

Glue any such fixed pattern, with \(D\) occupied unit slabs and with the other gaps replaced by complex lengths \(\zeta_i\) of positive real part, keeping \(\sum\zeta_i=P-D\). Omit gaps of length zero that stay zero. Replace each varying gap by \(R_x^{\zeta_i}\), the normalized unit heat in this direction, zero on null slots. Boundary padding fits for a common sufficiently fine mesh. For \(g_i=\operatorname{Re}\zeta_i\),
\[
                   \|R_x^{\zeta_i}\|_{P/g_i}=1 .
\]
Hence the absolute trace is bounded by \(B^{\sum r}\) throughout this domain. The norm exponents add reciprocally to one. For clarity, the trace inequality used here follows by taking exterior powers in finite dimension. The products of the first \(a\) singular values of a product are bounded by the products for its factors, by submultiplicativity on \(\wedge^a\). Thus the sums of the first \(a\) logarithms obey that same inequality additively. This implies the corresponding inequality for sums of \((\log s-d)_+\) for every real \(d\), by maximizing partial sums minus \(ad\). Integrate against \(e^d\,dd\) to bound the sum of singular values by the sum of the entrywise products of the ordered singular lists. Zeros follow by continuity. Ordinary Hölder now suffices. The argument extends by finite rank approximation, using the bound for differences by telescoping. The traces here are holomorphic in the gap variables subject to the sum constraint. For instance truncate the positive spectra and the marked factors to finite dimensions. The discarded heat tails in the stated norms are \((\sum_{\rm tail}s_i^P)^{g/P}\), uniformly small on compact subsets with \(g>0\), at fixed torus. The same norm argument gives locally uniform convergence.

In particular the positions of arbitrarily many *separate groups* of occupied slabs may be shifted independently into complex discs, provided the real parts leave intervening gaps positive. The displacement of one group adds to one gap and subtracts from the next. For integral displacements this is the actual translated reading because the layer powers are the actual ones. Bounds on individual derivatives follow simultaneously by Cauchy's integral formula in those discs. No convergence of a continuum expansion in a growing number of fields has been assumed.


### Getting a lower bound on exponentially many tests together

**PROVED.** Fix any \(\gamma>m\), and an integer difference order \(p_0>6\), both before limits. There is one positive-time smeared word \(W\), differenced to order \(p_0\) along **each** spatial axis as in (74), with a positive amount of periodic spectral mass strictly below \(\gamma\) and above zero. Indeed, the open patch used at (73) for any intermediate energy between \(m\) and \(\gamma\) is met by some character. Use density, full support and the nonzero difference multiplier on that patch. Approximate by bumps as in Theorem 4. We may translate the original point word slightly so that all coordinates miss the countable set of all cell faces at all levels, and use distinct small cells at a single fixed level \(j\). The reading of a continuous test of the spectrum is stable under this operation, by polynomial approximation and separated continuity, or just by translation and heat on the OS vectors. Then put each separate bump inside its cell with a positive margin. The translated copies in a difference are *summands*, so only the cells in a single choice of each word have to be distinct. Each choice has a fixed spatial radius bounded by \(b_0\), including shifts, and fits in a fixed time interval \((1,b-1)\). The constants in (84) and the total absolute coefficients of all the differences can be covered by constants per word, independent of the later choice of integer time \(s\).

For a positive-time cylinder \(A\) write \(C_s(A)=\mathbb E[(\Theta A)\tau_{hs}A]\). This has the nonnegative expansion (30) with its own slab in place of the difference. By the mass just found, there are \(a_0>0\), \(\gamma_0<\gamma\) with
\[
                     C_s(W)\ \ge\ a_0 e^{-\gamma_0 s}                       \tag{85}
\]
on the ordered tail for **each fixed** nonnegative integer \(s\), by taking half a limiting lower bound. Only one such \(s\) will be needed.

Let \(k\) be any power of two, including one, with \(P/k\) sufficiently large. Set \(L=\lfloor P/(16k)\rfloor\). Choose the disjoint \(x\)-intervals of integer anchors \(4iL+[-\lfloor L/2\rfloor,\lfloor L/2\rfloor]\), \(0\le i<k\). In each take one independent uniform anchor. Take each of its other two coordinates independently uniform on the whole integer circle of length \(P\). A tuple is denoted \(X\), the uniform sample size \(M\). At the anchors place translates of \(W\), possibly with conjugate reflection in \(x\) before translation. Denote the product by \(W_X\), its temporal slab by \(V_X\). For \(L\) large even the expanded words have distinct cells by their \(x\) positions. The following choice of orientations ensures
\[
                      \frac1M\sum_X C_s(W_X)\ \ge\ C_s(W)^k .               \tag{86}
\]
Starting with one orientation, at every doubling take the same construction on the first half, and its conjugate \(x\)-reflection with order reversed on the second half. The reflectors are integer planes at the midpoints between the corresponding interval centers. The positions in the two halves are **independent**, including all transverse positions. To prove (86) let \(A\) be the earlier random product, and average the single cylinder \((\Theta A)\tau_{hs}A\) over its choices. Pair this average by \(x\)-reflection with itself. Temporal reflection with conjugation commutes with conjugate \(x\)-reflection and translation in time commutes with the latter. The pairing is exactly the new average by independence. The first half fits on one side of the plane within less than half a period, with padding. By reflection Cauchy–Schwarz against the constant one, the result is at least the squared modulus of the old average. Equivalently one can keep the diagonal slots of (30) in the \(x\) direction and use Jensen with the individual thermal probabilities. Iteration proves (86). This step imposes no independence on the gauge law.

### Controlling the sum of each row of the Gram matrix

**PROVED.** Fix \(0<\rho<1\). Call a tuple good if in each of the two transverse coordinates at most \(\rho k\) of its entries have another entry of the same tuple within \(4\sqrt L\) in circle distance. The fraction of bad tuples is at most \((C_\rho L^{-1/2})^{\rho k/2}\) up to an absolute factor for the two axes. Indeed connect neighboring entries at this distance. If there are more than \(\rho k\) nonisolated vertices, a forest has at least \(\lceil \rho k/2\rceil\) edges, by taking trees of the nontrivial components. For a specified forest with \(d\) edges the probability of all its constraints is at most \(((8\sqrt L+1)/P)^d\), by successively removing leaves. There are at most \(\binom{k^2}{d}\le(e k^2/d)^d\) choices, by the binomial expansion at \(d/k^2\). This proves the estimate for large \(L\).

Each \(C_s(W_X)\) is at most \(C^k\) for a fixed \(C\) independent of the fixed \(s\) once \(P>2b+s\). The positive and reflected words occupy disjoint temporal slabs, and the copies in each are separated in \(x\). Apply the product bound and the triangle inequality. At time zero the Gram matrix on the **good** tuples is
\[
          H_{XY}=\sum_{i,j} r_j^{P-2b}
                       \overline{(V_X)_{ij}}(V_Y)_{ij}.
\]
Hereafter constants denoted \(C\) or costs \(C^k\) can be enlarged, but are independent of \(P,k\), the mesh, and \(s\). I claim
\[
                    \|H\|_{\rm op}\le C^k M L^{-(3-2\rho)k}.               \tag{87}
\]

Fix \(X\). In any one coordinate \(a\) let \(I_a\) consist of the isolated entries of \(X\) there, using all entries for \(x\). For \(i\in I_a\) let
\[
       d_i=\min\left(\sqrt L,\ \min_{j'}\operatorname{dist}_P
                                      (X_{i,a},Y_{j',a})\right).
\]
In that coordinate alone one has
\[
                      |H_{XY}|\le C^k\prod_{i\in I_a}(1+d_i)^{-p_0}.        \tag{88}
\]
Here is the justification including projected overlaps in the other words. Expand every difference except the \(a\)-differences on the isolated \(X\) entries with \(d_i\) above a sufficiently large fixed constant. Also expand the bumps into their site sums, with absolute coefficient cost at most \(C^k\). The two temporal groups still have distinct small cells, even when a spatial projection coincides. Each retained word sits by itself in an interval of unit slabs of radius at most \(b_0+2\) about its anchor, separated from all remaining words by at least \(d_i-2b_0-O(1)\) in \(a\). This holds at all the difference steps. In reading along \(a\), move those intervals bodily, including their internal gaps. At each of the real intermediate displacement values in the differences one may use simultaneous complex discs of radii \(d_i/8\), after increasing the fixed threshold. The gaps stay positive since the sum of any two radii spends at most a quarter of the distance between the centers. All other marked slabs, even those with many marks, have the bound (84). For a single position the \(p_0\)-th unit difference is the integral of the \(p_0\)-th derivative at displacements which are sums of \(p_0\) numbers in \([0,1]\), with a reversal if appropriate. Iterate this identity for all retained positions. The product Cauchy estimate gives a factor \(p_0!(8/d_i)^{p_0}\) for each. The bounded distances omitted cost only another constant per word. This proves (88).

Take the geometric mean of the three bounds (88). Average over an unrestricted \(Y\), which now separates the three estimates. In \(x\), only the corresponding interval can be close, so each factor averages at most \(C/L\), using \(p_0/3>2\) and the summable powers of integer distance. In either transverse axis, put \(p'=p_0/3\). Each factor is at most
\[
    L^{-p'/2}+
    \sum_{j'=1}^k\mathbf1_{\operatorname{dist}_P(X_{i,a},Y_{j',a})\le\sqrt L}
                (1+\operatorname{dist}_P(X_{i,a},Y_{j',a}))^{-p'} .
\]
Two different \(i\)'s cannot use the same \(j'\) in a nonzero product, by the isolation of \(X\). Expanding, using independent uniforms for the distinct \(j'\)'s, bounds the expectation of this product by
\[
                 (L^{-p'/2}+C k/P)^{|I_a|}\le (C'/L)^{|I_a|}.
\]
Thus the row sum is at most (87)'s right side. Hermitian symmetry gives the same column bound and proves (87) by Cauchy–Schwarz. This use of three estimates needs no holomorphy in displacements along different axes at the same time.


### Comparing the same insertions at a longer time

**PROVED.** With \(M\) still the number *before* discarding bad tuples let
\[
       A(t)=M^{-1}\sum_{X\ {\rm good}} C_t(W_X)
         = M^{-1}\sum_{i,j} r_i^t r_j^{P-2b-t}
                            \sum_{X\ {\rm good}} |(V_X)_{ij}|^2
               \quad(0\le t<P-2b).
\]
At real \(t\) this denotes the spectral expression. By (85), (86) and the bad-tuple estimate,
\[
            A(0)\le C^k,\qquad A(s)\ge (a_0 e^{-\gamma_0 s}/2)^k
\]
for fixed \(s\) with \(L\) sufficiently large depending on \(s,\rho\) and the tests. Choose \(s\) large enough to absorb the constant losses into \(\gamma-\gamma_0\). The moment inequality \(A(s)\le A(0)^{1-s/t}A(t)^{s/t}\) therefore gives
\[
                          A(t)\ge \exp(-\gamma k t)\qquad(t\ge s).           \tag{89}
\]
The choice of \(s\) is fixed once and for all. The use of a growing time is entirely within a positive finite-torus moment bound.

On the other hand, (87) bounds the sum of squared entries in each **row** of the matrix with columns \((r_j^{(P-2b)/2}(V_X)_{ij})_{i,j}\). Each such row norm is at most the operator norm of the matrix, squared for squared norms. Also \(\|V_X\|_{\rm op}\le C^k\) by (84) in time, using \(\|\cdot\|_{\rm op}\le\|\cdot\|_P\) for each unit slab and expanding any sums. Thus
\[
     M^{-1}\sum_{X\ {\rm good}} |(V_X)_{ij}|^2
                  \le C^k\min(1,L^{-(3-2\rho)k} r_j^{-(P-2b)}).
\]
Set \(q=2t/(P-2b)\) for \(s\le t\le (P-2b)/2\). Raise the second entry of this minimum to \(1-q\) to get an upper bound. What remains in \(A(t)\) is precisely \(r_i^t r_j^t\), with \(r_i\le e^{-\varepsilon_i}\). We conclude that
\[
    \boxed{\quad
     2\log Z_{\rm vac}(t)
          \ \ge\ k\big[(3-2\rho)(1-q)\log L-\gamma t-C'\big].\quad}           \tag{90}
\]
For each \(\gamma>m\) and \(0<\rho<1\), this holds for all powers of two \(k\) with \(P/k\) sufficiently large, all such \(t\) and all sufficiently fine meshes at sufficiently late refined periods. In particular the number of tests can diverge **at the same cutoff** as the number of cells, after just (85) at a single fixed time. For \(t=c\log P\) choose \(k\) the largest power of two at most \(P^\nu\) with \(0<\nu<1-cm/3\). Take \(\rho\) small and \(\gamma\) close enough to \(m\) that \((3-2\rho)(1-\nu)>c\gamma\). The bracket in (90) then exceeds a positive multiple of \(\log P\) eventually. This proves (82). In the same way at any sufficiently large *fixed* \(t\), take \(P/k\) of order \(\exp(\kappa t)\) with \(\kappa>m/3\), choosing \(\rho,\gamma\) appropriately. One obtains \(\log Z_{\rm vac}(t)\ge c_\kappa P t e^{-\kappa t}\) on its tail.

**ARGUED, scope.** This is a physical necessity on the actual unmarked Wilson spectra, conditional on the cited construction. It is stronger than a demand for infinitely many low states without a rate. It makes no identification of the low states as particles, assumes no split property and requires no uniform clustering length. Only one spatial axis was used to fit independent reflected copies, so the prefactor at fixed time is proportional to \(P\), not the spatial volume \(P^3\). In a three-dimensional gas one would expect a volume prefactor. The other two axes here buy the logarithmic coefficient in (90). The distinction matters. The result alone does not control that gas or prove (83).


### A version using only two ordinary partition functions

**PROVED.** The top eigenvalue can be eliminated. At the same spatial volume \(P^3\), let \(Z_t\) be the **unnormalized** Wilson integral with time \(t\) in physical units, at the same mesh and the same coupling. At an integer number of layers put
\[
                  D(t)=2\log Z_t-\log Z_{2t}.
\]
Then (82), (83) and the lower bound (90) hold also with \(D(t)\) in place of \(\log Z_{\rm vac}(t)\), including rounding \(t=c\log P\) down to integer layers in the sufficient condition. Indeed \(D(t)=2F(t)-F(2t)\), \(F(t)=\log Z_{\rm vac}(t)\), and \(F(t)\le D(t)\le 2F(t)\) by nonnegativity and monotonicity of \(F\). The top and every additive vacuum energy cancel. On either the integer or real trace powers \(e^{-D(t)}\) is the sum of squares of the thermal probabilities at time \(t\). It increases with \(t\). For example \(F\) is convex by Hölder, so \(D\) is nonincreasing by comparing the two secant slopes, or differentiating at positive \(t\). The prefactor two in (90) can also be kept with the **smaller** quantity
\[
          G(t)=\log Z_t-(t/P)\log Z_P
                    =\log\operatorname{Tr} R^t=F(t)-(t/P)F(P).
\]
For this simply retain the \(r_i^t r_j^t\) sum in its proof. More generally use \(q=(t+v)/(P-2b)\le1\) in that proof. For \(v>0\) with finite trace the left side becomes \(G(t)+G(v)\), the right side retaining \(-\gamma t\) and using this new \(q\). This allows a separate price for the thermal starting list.

**ARGUED.** The content for a Wilson calculation is that **one pair of rectangular partition functions** at times near \(c\log P\) and \(2c\log P\) suffices, with an allowed logarithmic loss as large as \(P^{1-\sigma+o(1)}\). This does not follow by simply applying the small-cube contraction to a box with very unequal sides. The hypothesis and the failure to prove it concern the original measured ensemble.


## A rotation charge with a closed system of three components

**ARGUED.** The preceding proof suggests a different use of the repeated column. Keep its **operator norm**. The time shift in Theorem 2 sees every energy, but a time derivative is small precisely at small energy. A spatial rotation differentiates the label even at the center of rotation. The label and the density that implements the rotation can be chosen from the **same three fields**. This leads to an exact zero test, with no fourth-moment hypothesis and no preliminary inverse moment condition. The new cost is a uniform matrix element bound. The price of intermediate states just above an energy window must still be paid. A sequence of time averages does it, with the window widths chosen to have finite sum.

### Theorem 12. A dimensionless smallness test at one energy scale

**PROVED given the October assumptions of Theorem 11 and the cited rotation law.** Work in any one character. Let \(P_E=\mathbf1_{[0,E]}(H)\). Use Euclidean point insertions \(J_{3i}(0)\), \(i\) spatial, between energy projections. They are defined as bounded matrices below. Multiplication by \(i=\sqrt{-1}\) to pass from a reflection-odd component to a Hermitian one does not change the norm. Set
\[
 \begin{split}
       B(E)&=\max_{0\le i\le2}\|P_E J_{3i}(0)P_E\|_{\rm op},\\
       K(s)&=\sup_{\lambda\ge s}(s/\lambda)^p B(\lambda),\qquad p>5
                   \quad\text{fixed, for example }p=6.
 \end{split}                                                               \tag{91}
\]
There is a constant \(c_p>0\) independent of the phase and the gauge group, with the normalization of (17) and the rotation law below, such that
\[
      \boxed{\quad K(s)\le c_p s^4\quad\Longrightarrow\quad
                             m_\xi\ge s/4 .\quad}                            \tag{92}
\]
Here \(s>0\) is any energy. In particular a gapless phase must have
\[
       K(s)>c_p s^4\quad\text{at every scale},\qquad
       \limsup_{E\downarrow0} B(E)/E^4\ge c_p .                             \tag{93}
\]
Conversely in a gapped phase \(K(s)/s^4\to0\). Another sufficient condition with a phase-dependent constant for \(0<s\le1\) is just
\[
              B(s)\le c_{\xi,p}\,s^4/(1+|\log s|)^4 .                      \tag{94}
\]
The proof makes the dependence in (94) only on an upper bound for the large-energy norms. The test (92) is also sufficient on the periodic OS space for the same lower bound for **all** phases. This is an operator statement about energy-bounded vectors, considerably stronger as input than a small vacuum two-point function. The identity used to prove it does not involve a trace component of \(J\).

### Defining the matrices and bounding the ultraviolet part

**CITED.** Use (84)'s hypotheses and `YM/Extraction/Center` 21–24, 36–40 (`Wcmain`). At every sufficiently fine fixed level \(l\) the primary of degree \(d\) has centered cell price at most \(A_\epsilon a_l^{-d-\epsilon}\). Use `YM/RG/History` 97–101, 131–138 and `YM/Lattice/Scale` 115–144 for \(\log(1/a_{j+1})/\log(1/a_j)\to1\). In particular the same holds over any bounded number of steps.

**PROVED.** Let \(O\) be one given field of degree \(d\), choosing its fixed representative. On the point-word domain let \(S_O(\tau)\) append \(O\) at \((\mathbf0,\tau)\) and move all original points by \(2\tau\) into positive time. This is the sandwiched matrix written formally \(e^{-\tau H} O(0)e^{-\tau H}\). First on the periodic space, then in each character, it satisfies
\[
             \|S_O(\tau)\|\le C_{\epsilon,O}
                             (1+\tau^{-d-\epsilon})\qquad(\epsilon>0).      \tag{95}
\]
The constants can be uniform in the characters. Here is the norm passage, since bounding the expectation of a fixed product without the correct norm on the two sides would not suffice.

Take first \(\tau=a_j\) with \(j\) large. Approximate the point by a nonnegative unit-mass bump of radius less than \(\tau/16\) about that point. For the insertion slab \(C_\tau\) of width \(2\tau\) on the tori,
\[
       \|C_\tau\|_{P/(2\tau)}
                   \le 2 A_{\epsilon'} a_{j+h_0}^{-d-\epsilon'}
                   \le C_{\epsilon,O}\tau^{-d-\epsilon}
\]
eventually for each \(j\), with \(h_0\) a sufficiently large **fixed** integer and \(0<\epsilon'<\epsilon\). Indeed \(P/(2\tau)\) is an even integer. In the alternating replication the centers are at odd multiples of \(\tau\) in time and the same spatial point. Choose a tiling of side \(\tau\) with these centers at the middles of their respective cells up to one mesh step, using the freedom in the base of the tiling. They are separated with room for all bumps, also after reflection. Take \(3a_{j+h_0}<\tau/4\), possible since the block factors are at least three. Apply `staff` and `planted` as above. The sum of absolute bump weights is eventually at most two independently of its eventual width. The comparison of the two powers uses the slow change of logarithms. Every limit in this argument is first taken for a fixed bump.

Let \(V\) be the slab for any test word or fixed linear combination supported in \((0,b)\), \(b\) a fixed integer, approximating a point-word vector \(v\). It satisfies \(\|V\|_{P/b}\le C_v\) for a constant independent of the tori on their tail. To see this, first take distinct centers strictly inside distinct small cells on a fixed grid of spacing \(a_l\), with bumps supported strictly inside, and decompose into \(b/a_l\) time slabs of width \(a_l\). Each has the bound (84) with exponent \(P/a_l\), by replication at that width and the price at a finer level. Use Schatten Hölder and sum the fixed coefficients. Such point words approximate any desired ones by continuity of the Gram matrix. No bound uniform in \(v\), the cell size or the bump sizes is needed.

At fixed mesh put \(\theta=1-4\tau/(P-2b)\). For large \(P\), Hölder and interpolation give
\[
 \begin{split}
   \|C_\tau V R^{(P-2b-4\tau)/2}\|_2
    &\le \|C_\tau\|_{P/(2\tau)}
                         \|V R^{(P-2b-4\tau)/2}\|_{2P/(P-4\tau)}\\
    &\le \|C_\tau\|_{P/(2\tau)}
                    \|V R^{(P-2b)/2}\|_2^{\,\theta} C_v^{\,1-\theta}.        \tag{96}
 \end{split}
\]
For the interpolation use \(V R^{z(P-2b)/2}\) on the strip \(0\le\operatorname{Re}z\le1\), on the positive spectrum. Imaginary powers have norm one there. In finite rank, pair against a dual matrix of norm one at the interpolated conjugate exponent \(q'\), using its singular vectors and raising its positive singular values to \(q'[(1-z)(1-b/P)+z/2]\). The boundary dual norms are one. The three-lines inequality yields the displayed bound by duality at \(z=\theta\). This duality follows from Hölder and using the same singular vectors with the conjugate powers for equality. Truncate the input to finite spectral lists of \(R\), for which the output of \(V\) is finite dimensional, and pass by norm approximation. The multiplication inequality for Schatten norms follows from the same singular-value argument as the trace bound in (84), using powers of the singular values.

The two squared Hilbert–Schmidt norms in (96) are the reflected readings of the test with and without the new insertion. At these fixed shifts the locations lift correctly on all fine meshes since \(h\tau\) is integral. Now take the ordered limits. The exponent \(\theta\) tends to one. Shrink the bumps and extend to arbitrary separated point words by continuity. This proves (95) first at the indicated \(\tau\), including descent through null vectors. For \(\tau'\ge\tau\) use
\[
    S_O(\tau')=e^{-(\tau'-\tau)H} S_O(\tau)e^{-(\tau'-\tau)H}
\]
on the point domain. Interpolating by monotonicity between consecutive grid sizes, using a smaller power slack first, gives (95) for all positive \(\tau\).

**PROVED, the same bound in every phase.** Apply the argument about multiplying sections at (54) simultaneously to \(v\) and its appended word \(S_O(\tau)v\). In approximating multiplication by the expectation of \(D\) by adjoining its distant translate, application of \(S_O(\tau)\) just adds \(2\tau\) to the time of that translate. The same uniform cluster estimate therefore approximates both products. Iterating, and taking uniform limits, permits multiplication by a polynomial or continuous function of any finite list of Gram entries for these words. Thus the periodic squared norm inequality also holds after weighting each phase by \(|f(\xi)|^2\) for any such function. Use as \(f\) the positive part of the difference of the two phase sides of that inequality. Continuity and full support preclude any strict violation. This proves (95) phase by phase. The argument does not presume that the character measure has an atom at the chosen phase.


On a finite energy range define \(P_E O(0)P_E\) by removing both heat factors from \(S_O(\tau)\) there. The sandwich identity makes this independent of \(\tau\) and compatible on nested ranges. For different ranges on the two sides use the larger range first. Spatial translates \(O(\mathbf x)\) are given by unitary conjugation. For \(J\) this gives, in particular,
\[
                         B(E)\le C(1+E)^5                                  \tag{97}
\]
by using \(\tau=(1+E)^{-1}\) in (95). All matrices below with a point symbol refer to these compatible bounded restrictions, or to matrices with sufficient heat on the two sides. This defines the ordered Euclidean products without a point field acting as an everywhere-defined operator. In a chain with strictly positive time gaps one can put small heat sandwiches on each field and leave the remaining positive gaps between them. The defining action on words and the adjoint from reflection give exactly the separated reading. Between heat-damped endpoints these products are holomorphic when the real parts of the time gaps stay positive. With imaginary spatial displacements they are holomorphic so long as each gap still exceeds in real part the norm of the corresponding imaginary spatial increment. Indeed joint spectral calculus makes the leftover heat and complex translations bounded with all derivatives locally bounded, by the physical cone. Take the sandwiches small enough on each compact subregion. This gives another proof of the tube property needed here.

### Deriving the commutator from the Euclidean shell

**CITED.** `YM/Euclid/Stress` 22–47, 57–66, 72–97 and `YM/Phase/Mixture` 139–146. In addition to (17) use the angular identity `shellSpin` at the origin. The vector \(g x\) is the infinitesimal skew rotation of the position, and the right side inserts the infinitesimal rotation of the label at the origin. The sign convention in (17) fixes the orientation. Reversing \(g\) would reverse both sides. Only a spatial skew matrix is needed.

**PROVED.** Fix two distinct spatial indices \(i,j\). Take \(A=J_{3i}(0)\), \(g e_i=e_j,\ g e_j=-e_i\), zero on the rest. By tensor covariance the infinitesimal action on the chosen label is \(J_{3j}(0)\). Write \(D_\ell(\mathbf x)=J_{3\ell}(\mathbf x)\) at Euclidean time zero, and abbreviate
\[
    L_R=\int_{\mathbb R^3} \chi(\mathbf x/R)
              [x_i D_j(\mathbf x)-x_j D_i(\mathbf x)]\,d^3\mathbf x ,
\]
where \(\chi\) is smooth, equal to one on the unit ball and supported inside the ball of radius two. This notation is used only on the bounded ranges or with heat factors just described. Thus
\[
                    \|P_\lambda L_R P_\lambda\|\le C R^4 B(\lambda).         \tag{98}
\]
Norm continuity of the translated matrices on bounded ranges follows from \(|\mathbf p|\le E\).

We will need the following identity for arbitrary vectors of energy at most \(E\) and any smooth \(f\) with support in \((-R/10,R/10)\), \(\int f=1\). With \(\operatorname{ad}H(L)=[H,L]\) the formal content is a commutator of the time-smeared rotation with \(A\). In the ordering where the larger Euclidean time is adjacent to the ket it reads
\[
 \begin{split}
   P_E D_j(0)P_E
      &= P_E \left[A,\int f(t)\,e^{-itH} L_R e^{itH}\,dt\right] P_E .       \tag{99}
 \end{split}
\]
On the right expand the two products with intermediate energy projections and take their convergent sums **after** the time integration. Using the opposite time convention changes the commutator order or \(t\) sign, with no effect on the estimates. We derive (99), including the needed locality in \(t\), instead of assuming an equal-time charge algebra for distributions.

Start with point spectators on the two ends. Take their spatial locations in the open unit ball, their times distinct on each side and outside \([-L,L]\), \(L>20(R+1)\). Denote the spectator bra and ket by \(u,v\), using the reflected adjoint on the negative side. At first let \(z\) be a real Euclidean time near zero, and take the reading of \(L_R\) there with \(A\) at zero. Its two branches are
\[
 \begin{array}{ll}
  F_+(z)=\langle u,A e^{-zH} L_R e^{zH}v\rangle, & 0<\operatorname{Re}z<R/5,\\
  F_-(z)=\langle u,e^{-zH} L_R e^{zH} A v\rangle, & -R/5<\operatorname{Re}z<0 .
 \end{array}                                                                \tag{100}
\]
In the second line the growing outer multiplier is applied on the heat-damped bra. These are holomorphic functions of the indicated complex \(z\), by (95) with positive gaps. There is no assertion that an undamped point insertion on \(v\) is separately a Hilbert vector.

By divergence of the tensor and skew symmetry of \(g\), the derivatives on **both** real half-intervals are the same side expression \(G(z)\). Explicitly replace \(J_{3b}\chi\) in the rotation integral by \(\sum_{a\ {\rm spatial}}J_{ab}\partial_a(\chi(\cdot/R))\), retaining the coefficient \((g x)_b\). The divergence of \(J_{ab}(g x)_b\) has no extra term, since \(J\) is symmetric. The side lies at \(R\le|\mathbf x|\le2R\). For each such point the side reading is holomorphic in \(|z|<R/5\). To see this, choose Euclidean time along a unit vector close to
\[
                  (e_3+\mathbf x/|\mathbf x|)/\sqrt2 .
\]
At \(z=0\) the current has projection at least \(R/2\) beyond \(A\), and is far before the positive spectators, with the negative spectators far before \(A\). Make the choice generic for distinct spectator projections. A complex \(z\) changes the real gap costs by at most \(|z|\) and the imaginary spatial costs by at most \(|z|\) for each affected increment. The tube from (97) applies after rotation and ordering, including the rotated spectator labels. Agreement on real configurations follows from covariance and symmetry. Finitely many such neighborhoods cover the compact side and give local boundedness and holomorphy after integration. The tilt is important at \(z=0\).

The two branches of (100) thus extend into the disk as primitives of \(G\) with possibly different constants. Use the angular identity on \(\chi(\mathbf x/R)\eta(z)\) where \(\eta\) is one near zero and supported inside \((-R/5,R/5)\). Its left side is
\[
             -\int\eta'(z)F_\pm(z)\,dz-\int\eta(z)G(z)\,dz .
\]
Use the appropriate branch on each half. Integration by parts gives the constant \(F_+(0)-F_-(0)\), and the right side is the reading of \(D_j(0)\) between the same spectators. No product at a coincident point has been taken. The **same constant** is therefore the jump between the two continuations at \(z=it\) for \(|t|<R/10\).

Here are details on taking the boundary, which also give the freedom in the endpoints in (99). Write \(u=e^{-LH}u_0,\ v=e^{-LH}v_0\). In the first product in (100) insert projections on unit energy intervals of indices \(a,b,c\ge0\), ordered from the bra to the ket. On \(z=\delta+it\), \(0<\delta<\min(1,R/10)\), the term integrated against \(f\) is bounded in absolute value by
\[
 C_{R,f,N}\|u_0\|\|v_0\|\,
     e^{-(L-1)(a+c)}
     (2+a+b+c)^{10}(1+|b-c|)^{-N}.                                         \tag{101}
\]
Use (97)–(98) for both matrices. Factor the integer frequencies out of the spectral unitaries before integrating in \(t\). The remaining generators have norm at most one on each unit interval, so \(N\) integrations by parts give the indicated factor. The \(e^{-\delta b}\) may be discarded. In the second product use \(1+|a-b|\) and \(z=-\delta+it\). These bounds are summable for \(N\) sufficiently large. The unintegrated expansions are absolutely convergent for \(\delta>0\). This proves the asserted boundary limit and its continuity as a form on \(u_0,v_0\).

The allowed \(u_0,v_0\) are total. For example, in a fixed strict ordering of positive times a point-word vector depends real analytically on the point coordinates. Write it as a product of the sandwiched matrices with positive intervening heat as above, including strictly positive propagation from the first point to the plane. Spatial positions can be put in the gaps by translations, with the last acting on the vacuum. The cone estimate supplies a common complex neighborhood locally. Vanishing against the open set of small spatial coordinates therefore extends to arbitrary ones, and continuity gives equal times at distinct positions. Thus the averaged jump extends by (101) to all \(u_0,v_0\). For \(u,v\) of energy at most \(E\) take \(u_0=e^{LH}u,\ v_0=e^{LH}v\). This proves (99). The convergence bound (101) is used only to justify the identity, **never** to estimate the final constant in terms of \(R\) or \(E\).


### Closing the window without losing the spin

**PROVED.** Fix \(s>0\) and \(s/2\le E<E'\le s\), and put \(d=E'-E\). For any positive integer \(N\) choose the probability density \(f\) in (99) as a convolution of

* \(N\) uniform probability densities on \([-2/d,2/d]\),
* \(M_0\) more on \([-2/s,2/s]\), for a fixed integer \(M_0>2p+1\),
* a smooth compactly supported probability density on \((-1/s,1/s)\).

Take \(R=C_p(N+1)/d\) large enough for the required strict support. The density is smooth. On either side of (99) intermediate energies up to \(E'\) cost at most \(C R^4 B(E')^2\) by (98) and the probability norm. In the remaining part we need the energy difference to the external endpoint of the **rotation** factor only.

For clarity, if self-adjoint bounded generators \(H_1,H_2\) have ordered spectra separated by \(D>0\), averaging \(e^{-itH_1}Qe^{itH_2}\) uniformly on \([-a,a]\) costs at most
\[
                          \min(1,1/(aD))\|Q\| .                             \tag{102}
\]
For the second estimate solve \(H_1 Y-YH_2=Q\) by \(\int_0^\infty e^{-r H_1}Qe^{r H_2}\,dr\) if the first spectrum is higher. This costs \(1/D\), after shifting by a common scalar. Reverse the sign and order of growth in the other case. Differentiate the unitary evolution of \(Y\) and use the two endpoints of the integral. Convolutions compose these operator bounds.

Apply (102) to the interval \((E',2s]\), then to \((2^l s,2^{l+1}s]\), \(l\ge1\), against the external interval \([0,E]\). The first \(N\) averages give \(2^{-N}\) everywhere. The other \(M_0\) give at most \(2^{-lM_0}\) on the latter intervals, since the distance is at least \(2^{l-1}s\). The product cost from \(B^2\) is at most \(2^{2(l+1)p}K(s)^2\) using (91), including \(l=0\) for the first interval. The series converges. Grouping into these intervals is permissible by (101), or by finite projections first and the same bound on the tails. Every desired \(j\) can be obtained by taking \(i\ne j\). We have proved
\[
             B(E)\le C_p\left(\frac{N+1}{d}\right)^4
                              \big[B(E')^2+2^{-N}K(s)^2\big].              \tag{103}
\]
In particular the power four is paid just once, for integrating one angular density in space. Discarding the intermediate spectrum above \(E'\) without a payment would not give (103).

Here is a useful version interpolating (92) and (94). For an integer \(D\ge0\) let
\[
     b_*=\max(B(s),2^{-D/2}K(s)).
\]
There exists a universal \(c_p>0\) such that
\[
            (D+1)^4 b_*\le c_p s^4\quad\Longrightarrow\quad B(s/2)=0.        \tag{104}
\]
Indeed put \(E_n=s(1+2^{-n})/2\). In (103) take \(E'=E_n,\ E=E_{n+1}\), \(N=D+1+2An\) for a fixed integer \(A>8\). Induct on \(B(E_n)\le b_*2^{-An}\). Since \(d=s\,2^{-n-2}\) and \(n+1\le2^n\), the new bound is at most
\[
                C_{p,A}(D+1)^4 s^{-4} b_*^2\,2^{(8-2A)n}.
\]
Choose \(c_p\) so \(C_{p,A}c_p\le 2^{-A}\), and use monotonicity of \(B\) at the end. This is an exact zero at positive energy. With \(D=0\) the entrance is (92)'s. For (94), (97) bounds \(K(s)\) by \(C_\xi'\) for \(s\le1\). Take \(D\) a sufficiently large fixed multiple of \(1+|\log s|\), rounded up, to ensure
\((D+1)^4 2^{-D/2} C_\xi'\le c_p s^4\) for all \(0<s\le1\). Such a multiple exists by exponential domination of every fixed polynomial. Decrease \(c_{\xi,p}\) accordingly. These choices can be made uniformly over the characters if the common bound in (95) is used.

**PROVED, from zero to the full gap.** In particular all three \(D_i\) acting on the vacuum have zero positive-energy measure below \(s/2\), by removing the heat sandwiches on finite ranges or by the reflected Laplace transform. To relate this to (19), their Wick multiples are the \(T_{3i}\). In any strictly smaller open positive band a sufficiently small boost in direction \(i\) shows that \(T_{33}+T_{ii}\) also vanishes on the vacuum, by the odd part of the transformed \(T_{3i}\) in rapidity. This uses exactly the spectral support reasoning below (20). Subtract two such identities. Thus \(\mu_X\ge s/2\). By (19) the full gap is at least \(s/4\), proving (92) and the same conclusion in (94).

In a gapped phase \(P_\lambda\) below the gap is the vacuum projection and each \(D_i\) has zero expectation. Hence \(K(s)=O(s^p)\) as \(s\downarrow0\) by (97). Conversely if the limsup in (93) were strictly below \(c_p\), the low part of (91), \(s\le\lambda\le s_0\), would have \(K_{\rm low}(s)/s^4\) strictly below \(c_p\) for small enough \(s_0\). The remaining part is \(O(s^p)\). This proves (93). For the periodic version, the cone spectral calculus there is the mixture on common sections, by the same argument as at (53). A bound on the periodic \(P_E D_i P_E\) holds separately on each character with both cutoffs **strictly below** \(E\). First replace the projections on the two sides by continuous contractions supported below \(E\), using (95) to define the matrix with those contractions. The multiplication argument after (96) applies to the corresponding forms by polynomial approximation in \(e^{-H}\). Increase the contractions to the desired smaller spectral projections. Taking the periodic bound at \(E+\epsilon\) and then \(\epsilon\downarrow0\) therefore gives the envelope (91) in every phase with the same \(K(s)\). This proves the last assertion about (92).


### Recovering the exact edge from a *matrix* of momentum densities

**PROVED under the same assumptions.** In fact
\[
                \inf\{E:B(E)>0\}=m_\xi .                                   \tag{105}
\]
Thus the conclusions of (92), (94) improve to \(m_\xi\ge s/2\). The factor of two in (19) concerns **vacuum** matrix elements and need not be paid for the full matrices here.

First, (95) also holds for a product \(A\) of a fixed finite list of fields at distinct spatial points and common Euclidean time, using the sum of their degrees and arbitrary positive power slack. Here and below a constant may depend on this configuration. At \(a_j\) small compared with all separations, use the same column as in the proof of (95). Choose the spatial offsets of the small grid to leave all the points at distance at least \(a_j/(4n+4)\) from the grid faces, for \(n\) points, up to one mesh step. In each coordinate the forbidden fraction is less than one, by summing the forbidden intervals. Increase \(h_0\) depending on \(n\), and take the bumps inside the margins. The copies now give the product of \(n\) prices. The remainder of (96) and the transfer to phases are unchanged. Consequently (97) for that simultaneous insertion holds with some finite power. This applies to any fixed derivative labels as well.

Suppose \(B(h)=0\) at \(h>0\). Use the translation version of (99) with \(A\) this simultaneous product and
\[
                         L_R=\int \chi(\mathbf x/R)D_i(\mathbf x)\,d^3\mathbf x .
\]
For large \(R\) the left side of (99) becomes the simultaneous spatial derivative of \(A\) between the indicated projections. Indeed sum (17) over its points, using a partition near those points and conservation away from them. The side term again has the holomorphic disk, since the given spatial positions are fixed while \(R\) can be arbitrarily large. In the tilting argument choose a generic direction also separating their projections. Taking \(R\) sufficiently large compared with the spatial diameter and distance to the origin leaves the required margin \(>2R/5\) between that whole group and the side. The proof of (101) uses just a larger fixed polynomial power. Thus this is an identity for the bounded matrix of the derivative word. The equality of the label derivatives and the slot derivatives uses `YM/Euclid/Differential` 55–64, 118–140 and `YM/Phase/Mixture` 139–146.

For external energies at most \(E<h\) the intermediate states up to \(h\) contribute zero. For higher energies take \(N\) averages as in (102) with \(d=h-E\), and enough additional averages with \(s=h\) to handle that polynomial power. This time (98) has cost \(O(R^3)\) times the energy bound. Let \(N\to\infty\), \(R=C(N+1)/d\). The remaining bound is \(O_{A,E,h}((1+N)^3 2^{-N})\), so the derivative vanishes between these projections.

Use the vacuum on the right and apply a common positive heat on the left. All projected equal-time point-word vectors have zero derivative under simultaneous spatial translations. This includes each word of **arbitrary time derivatives** at the same points. To justify the continuation in those times, the vector of a separated positive-time word depends real analytically on all its coordinates even at distinct points of equal time. Its Gram kernel with a second nearby word is jointly real analytic by rotating the *combined* separated configuration to strict time order and using the tube after (97). For the vector assertion, norm derivatives exist by taking mixed differences of this kernel at the two slots. More explicitly each family of difference quotients of a prescribed multi-order is Cauchy in norm, since the inner products of any two quotients converge to the same mixed derivative as both steps go to zero. The coefficients of the resulting vector series have norms bounded by \(C r^{-|\nu|}\) for multi-index \(\nu\), by applying Cauchy's estimate at both slots and taking a square root. The series converges in a smaller polydisc and gives the vector by expanding its squared error with the same kernel. Derivatives agree with the registered derivatives by testing against arbitrary point words.

It follows that the projected simultaneous translation derivative vanishes also for all nearby times by its power series. Continue in the times while keeping distinct spatial points, then approximate other separated words by continuity. Hence \(P_E\) has range fixed by all spatial translations, by totality. The Lorentz support argument after (34) excludes \(0<H<E\). Vary \(E<h\). The converse implication for \(E<m_\xi\) uses the vacuum expectation as before. This proves (105), including at a continuous lower edge.


### A single column of literal insertions

**PROVED.** Let \(\tau\) be any positive integer. Take a smooth even nonnegative unit-mass bump at the center of a Wilson slab of physical width \(2\tau\), with small radius \(u\). Translate the center to the spatial origin. For \(J_{3i}\) form its corresponding slab \(A\) with the normalization in (30). Write
\[
       q=\lfloor P/(4\tau)\rfloor,\qquad g=P-4q\tau,\qquad
       U_{\tau,i}=\big\{\operatorname{Tr}[(A^*A)^q R^g]\big\}^{1/(2q)} .       \tag{106}
\]
For \(P\) large the trace is nonnegative, and is precisely one alternating column in the Wilson integral with a possibly longer last gap. Take \(R^0=I\). Use only a fixed prescribed sequence of shrinking bumps in what follows. With \(S_{D_i}(\tau)\) as in (95), in the periodic state and in **every** character,
\[
     \|S_{D_i}(\tau)\|\le
     \liminf_{u\downarrow0}\liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
                          U_{\tau,i}.                                      \tag{107}
\]
A cofinal choice of upper bounds of order \(o(\tau^{-4}(1+\log\tau)^{-4})\) as \(\tau\to\infty\) suffices by (94), independently of unknown constants. In fact it suffices to beat a sufficiently small fixed constant times that expression once. Use \(B(1/\tau)\le e^2\max_i\|S_{D_i}(\tau)\|\) and (105), giving \(m_\xi\ge1/(2\tau)\) at any such success. Only one index is necessary because of spatial rotations in the limit.

Here is an interpolation fact used also below. For a slab \(A\) of width \(w\) in this normalization, put \(q=\lfloor P/(2w)\rfloor\), \(g=P-2qw\), \(U=(\operatorname{Tr}[(A^*A)^q R^g])^{1/(2q)}\). If \(\delta>0\), \(2\delta+w<P\) and \(g/(2q)\le\delta\), then
\[
         \|R^\delta A R^\delta\|_{P/(w+2\delta)}\ \le\ U .                  \tag{108}
\]
Indeed apply three lines as in (96) to \(|A|^{qz}R^{gz/2}\) between operator norm at real part zero and Hilbert–Schmidt norm at real part one. The latter is \(U^q\), the former at most one. The point \(z=1/q\) gives
\(\|A R^{g/(2q)}\|_{2q}\le U\) by polar decomposition. With \(g=0\) this holds directly. On kernels take the active subspaces, or truncate the spectral lists of \(|A|\) and \(R\) separately. With \(g>0\) the right side at real part one is controlled by the squared matrix coefficients between these two eigenbases with weights \(s_i(A)^{2q} r_j^g\), so the finite truncations converge there, and at \(1/q\) by compact approximation and lower semicontinuity of the norm. Absorb the two remaining heats of widths \(\delta,\delta-g/(2q)\) by Hölder. Their norm costs are one and \(1/(2q)+(2\delta-g/(2q))/P=(w+2\delta)/P\). This proves (108) for all large periods, including in directions other than time.

In (96) use \(\tau+\delta\) in place of \(\tau\) and \(C_{\tau+\delta}=R^\delta A R^\delta\) with \(\delta=a_j>0\) fixed. The slack condition holds for all large \(P\). This gives (107) first with \(\tau+\delta\) on the left, using (108), then the same limits and phase localization as in (95). Finally let \(\delta\downarrow0\) using continuity on word vectors. In particular the period need not be divisible by the proposed width. No convergence for an array with a growing number of points has been used.


## A single spacing, with no ultraviolet constant in the test

**ARGUED.** This is where the ideas from B, S and A fit together best for me. One can keep the full pattern of copies through a change of direction, with a new choice of direction for **each branch**. A small result in the last, homogeneous configuration pays for an inhomogeneous product. An exact local identity amplifies the saving. The payoff is the following alternative to (27) and (83). It uses more insertions, but has no moving time, no logarithm in the test, no unknown dynamical constant, no filter on light states and no division by a small signal. It is still a serious infrared estimate. All the lattice labels must be the calibrated ones, including their normalization.

### Theorem 13. A one-scale sufficient condition using one repeated stress label

**CITED for inputs.** Same October family as in Theorem 12. In particular use the periodic angular identity, `YM/Spec/Closed` 28–47, `YM/Euclid/Stress` 83–97, and the signed action and conjugation on representatives, `YM/Euclid/Null` 84–91, 114–168 and `YM/Source/Construction` 71–98. All October existence and reconstruction inputs remain conditional here.

**PROVED under those inputs.** For this test choose a grade-four linear section of the field quotient commuting with signed permutations and reality. One obtains it by averaging the section of Corollary 3, conjugating that map by the finite signed group and by the two choices of complex conjugation. Each resulting map is complex linear and still a right inverse, since projection intertwines these actions. Use it for
\[
               F=J_{11}-J_{22}+i J_{12}.                                    \tag{109}
\]
The letter \(i\) in (109) is the imaginary unit. Fix a positive integer \(L\), and write
\[
        q=\lfloor P/(4L)\rfloor,\qquad Q=2q,\qquad g=P-2LQ .
\]
At the \(Q^4\) centers
\[
              y_{\mathbf k}=(L,L,L,L)+2L\mathbf k,\qquad
                     \mathbf k\in\{0,\ldots,Q-1\}^4
\]
use the same smooth nonnegative radial bump of mass one and radius \(u<L/4\), as a sum with weights \(a^4\), and the same Wilson token for \(F\). At each center transform this letter by the product of the **conjugating** coordinate reflections for the odd \(k_j\). These operations commute. In particular this prescribes what happens to \(i\) and to the oriented links. Use translation on the torus. Denote the actual expectation of the product by \(I(P,N,u,L)\). It is nonnegative by gluing along the last axis as in (106), with a possible extra gap \(g\). Define
\[
        \mathcal C(L)=\liminf_{u\downarrow0}
                \liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
                        I(P,N,u,L)^{\,1/Q^4}.                              \tag{110}
\]
One can again use a prescribed sequence of radial bumps. There exists an **absolute** \(c_*>0\) such that
\[
                \boxed{\quad L^4\mathcal C(L)\le c_* \text{ for one }L
                      \quad\Longrightarrow\quad \inf_\xi m_\xi>0 .\quad}    \tag{111}
\]
An explicit choice will be given by geometric constants below. In particular, an instance of arbitrarily small \(\liminf_{L\to\infty} L^4\mathcal C(L)\), in the sense of value zero, would suffice without evaluating any constant. Conversely if the phases have no common positive gap, *every* such reading in (110) exceeds \(c_* L^{-4}\). I have no converse asserting that the reading becomes small in a gapped theory. The price per insertion of a dense four-dimensional pattern can detect unusual states missed by fixed-order vacuum correlations.

### How to pay separately for the two children of each insertion

**PROVED.** All distances in this proof are physical. Use
\[
                      M=256,\qquad r_0=L/2,\qquad r_j=M^j r_0 .
\]
A tree of depth \(j\) rooted at \(x\) consists, for \(j=0\), of one letter at \(x\). At depth \(j\ge1\) place two trees of depth \(j-1\) at \(x\) and \(x+y\), \(r_j\le |y|\le2r_j\). All descendants lie strictly within \(3r_j\) of the root by summing the geometric series. Use leaf letters from
\[
     \mathcal A=\{J_{ab},\,J_{aa}-J_{bb}:\ a\ne b\}.
\]
Consider any finite list of trees, all of depth \(j\), with root times separated by at least \(32r_j\). Allow a fixed spectator word at each end, separated from the nearest root in time by at least \(32r_j\), and separated internally. The bound on the absolute periodic continuum reading is
\[
                 K_{\rm ends}\,\mathcal C(L)^{\,n\,2^j}                     \tag{112}
\]
for \(n\) trees. The constant is independent of \(n\), their spatial positions and all the internal choices. It may depend on the two spectator words and their fixed internal configurations. The bound is intended for finite \(\mathcal C(L)\). It is enough to prove it with strict margins for the times in question. One can take limits from those positions.

Here are details of replication, including when a different coordinate is used at the next branching. They prevent a potential loss exponential in the number of leaves.

1. In any axial direction place finitely many disjoint slabs with nonoverlapping padding \(\delta\) on each side of each slab. All insertions are inside the slabs. Widths \(w\) and paddings may be different for different slabs, and boundaries are mesh planes. For the widths used below \(g_w/(2q_w)\le\delta\) eventually, where \(q_w=\lfloor P/(2w)\rfloor,\ g_w=P-2q_w w\). Write the normalized trace as the product inside the trace of these padded factors and the remaining empty heats. Apply Schatten Hölder with (108) and cost one for the empty gaps. The result is bounded by the **product**, one factor per slab, of the corresponding torus expectations to power \(1/(2q_w)\). Each such expectation has only the indicated slab, copied \(2q_w\) times by alternating reflection, with gap \(g_w\) at the end. This is an upper bound in absolute value. Choosing the first copy direct or reflected as prescribed by \(A^*A\) causes no change in the argument. An ordinary term with no desired replication, such as a spectator slab, can instead be charged its own \(P/w\) norm as in (96).
2. First separate the root groups along time with \(w=16r_j\), \(\delta=2r_j\), centered at the roots. For \(j=0\) the same choices fit the bumps. Fixed spectators cost \(K_{\rm ends}\) by the unit and small slab argument preceding (96). More precisely one can start with their point centers strictly inside small cells, with fixed integer-width enclosing slabs, using the time separation and taking \(j\ge1\) for the eventual application. If needed for small \(j\), use enclosing endpoints on a fixed finer grid instead, subdividing into slabs \(a_l\). The spectator prices are uniform as their bump radii decrease. An offset of a word together with its slab does not change its price. A generic small perturbation or a fixed grid offset gives interior cells. It suffices throughout to use a dense set of such endpoints.
3. A resulting replicated configuration consists of copies of a single tree, translated and reflected independently on the four axes. Their centers form a Cartesian product of lists, with gaps on each used coordinate circle at least \(16r_j\), and singleton lists on unused coordinates. Reflections may conjugate the fields and change signs. The coordinate of every descendant in a copy depends only on that coordinate's index and that same coordinate of the original descendant. This property holds directly for the first replication.
4. At a node of depth \(k\ge1\) take a coordinate with \(|y_a|\ge r_k/2\), which exists in four dimensions. Along this axis the two child center coordinates from one parent are at least \(r_k/2\) apart. Those from different parent planes are at least \(16r_k-4r_k\) apart, using circular distances. Take a separate slab of width \(w=r_k/8\), with padding \(\delta=w/8\), centered at each such child coordinate. Each contains all the needed descendants, since \(3r_{k-1}<w/2\), with room for the small bumps and eventual stencils. They do not meet even with padding. Each slab contains precisely one child type from one parent plane, with **all** its transverse copies. Apply step 1. Each new replicated configuration has just that child, its transverse lists unchanged and its list in direction \(a\) replaced with a new alternating list of spacing \(w\) and final gap \(w+g_w\). Its reflections in the transverse coordinates are still independent of the new index, since axial reflections commute and the cut only depends on the old index in direction \(a\). This applies also when reusing a previously cut direction. All used gaps are now at least \(16r_{k-1}\) since \(w=32r_{k-1}\). Thus the property in step 3 propagates, with independent choices at every split.
5. At the leaves the used spacings are at least \(16r_0=8L\). Recenter once in **each** coordinate at width \(2L\) with padding \(L\), by applying step 1 to every occupied plane of that coordinate. A singleton list is treated in the same way. At each step the other three lists are preserved. This gives exactly the four lists of length \(Q\) in (110), up to translation and the first orientation of the seed. When the initial leaf choice is \(F_{ab}=J_{aa}-J_{bb}+iJ_{ab}\) or its conjugate or negative, all final expectations have the same absolute value \(I\). Indeed permutations just permute entire lists, and changing an initial axial orientation conjugates the label or changes its sign or both. The lists alternate in parity even when \(g>0\). Conjugating the seed conjugates the product, and signs do not affect its absolute value. To use this fact for \(\mathcal A\), **expand every leaf before any replication**. The half-difference of \(F_{ab},F_{ba}\) gives the diagonal difference, and their sum divided by \(2i\) gives \(J_{ab}\). The sums of absolute coefficients equal one. No triangle inequality for the root in (110) has to be assumed.
6. Count powers backwards. If a slab contains \(h'\) leaves, its \(2q_w\) copies contain \(2q_w h'\) leaves. A bound \(b\) per final leaf thus costs exactly \(b^{h'}\) after undoing the power in step 1. The slabs partition the leaves. With \(b=I^{1/Q^4}\) this proves the required bound at finite mesh for any fixed admissible marked configuration.

For the continuum passage one may first take centers on the dense union of the grids \(a_l\mathbb Z^4\). Then they and all the indicated centers and slab boundaries are available on sufficiently fine meshes. All widths and paddings chosen in steps 2, 4 and 5 are integral. For (112) at each fixed configuration the **original** smeared reading has fixed finite arity and converges in the prescribed order. Use the three lower limits on the right one at a time, shrinking bumps last, then continuity on separated configurations. Approximate the displacements and times within the indicated margins, or from inside their allowed radial intervals at an endpoint. This proves (112), with no limit of the replicated arrays asserted beyond the lower limits. The spectator bound needs no uniform control over arity, since the spectators are kept fixed.


### The spin identity on every branch

**PROVED.** Let \(g\) be an infinitesimal rotation in one coordinate plane, of operator norm one. A target \(J_{ab}\), \(a\ne b\), is a rotation derivative of \(J_{ac}\) with \(c\) different from \(a,b\), sending \(e_c\) to \(e_b\). A target \(J_{aa}-J_{bb}\) is the rotation derivative of \(J_{ab}\) with \(e_b\) sent to \(e_a\). In each case use the angular identity at that insertion with a radial window \(\chi(|y|/r)\) about its center, \(\chi\) smooth nonincreasing, one up to 1 and zero from 2 on. This replaces the one insertion by **two**, a letter at the center and the shell letter
\[
             \sum_{a,b} n_a(gn)_b J_{ab},\qquad n=y/|y|,
\]
with measure \(-\chi'(|y|/r)|y|\,d^4y/r\). The diagonal coefficients sum to zero, so that subtracting \(J_{33}\) on the diagonal expresses the shell letter entirely in \(\mathcal A\). The sum of absolute coefficients is at most \(\|n\|_1\|gn\|_1\le4\). The total cost in absolute coefficients and integrals is at most
\[
                       C_0 r^4,\qquad C_0=64\,|\mathbb S^3| .               \tag{113}
\]
This uses \(\int -\chi'=1\) and \(|y|/r\le2\). In particular no trace anomaly or flowed trace formula is needed.

Use \(r_j\) at each original mark, then \(r_{j-1}\) at the two children and so on through \(r_1\). At a given generation the balls used are disjoint. Indeed two nodes descending separately from a split of radius \(r_k\) stay at least \(r_k-6r_{k-1}\) apart down the two branches. Across roots the initial margins suffice. Thus one can apply the identities successively with *all other current insertions as spectators*. Each fixed expansion uses compact integrals of smooth functions on separated sets. The resulting forest has exactly the form in (112). It follows that any original temporal row of \(n\) letters in \(\mathcal A\) with the stated margins costs at most \(K_{\rm ends} b_j^n\), where
\[
    b_0=\mathcal C(L),\qquad b_k=C_0r_k^4 b_{k-1}^2,\qquad
    v_k=C_0 M^8 r_k^4 b_k,\qquad v_k=v_{k-1}^2.                            \tag{114}
\]
One may take \(c_*=(2 C_0 M^8)^{-1}\). With (111)'s hypothesis \(v_0\le1/2\) and \(v_j\le2^{-2^j}\). The numerical constant here is deliberately conservative.

### Why stretched exponential decay suffices in this argument

**PROVED.** Use the row just obtained with \(2n\) letters \(D_i\) and spacing \(2\tau_j\) where \(\tau_j=32r_j\), \(j\ge1\). Let \(v\) be a positive-time point word, first with strict positive internal time gaps, and use it and its reflected adjoint for the endpoints. In the periodic OS space \(iS_{D_i}(\tau_j)\) is bounded self-adjoint by (95) and the reflection sign. Its even moment between these endpoints satisfies
\[
             0\le\langle v,(iS_{D_i}(\tau_j))^{2n}v\rangle
                    \le K_v\, b_j^{2n}.                                   \tag{115}
\]
The positions here follow by appending letters one at a time, so the end words translate as wholes and their distance to the nearest letter is at least \(\tau_j\). The constant need only be independent of \(n\). If the spectral measure for \(v\) gave positive mass on \(|x|>b_j\), restriction to \(|x|\ge b_j+\eta\) for some \(\eta>0\) would contradict (115). The words span densely. This proves the **operator norm** bound by \(b_j\), and (96)'s localization argument gives it in every phase. It would be incorrect to use a stretched exponential two-point estimate alone to infer a positive gap.

By (114), \(\tau_j^4(1+\log\tau_j)^4 b_j\to0\). Apply (94) at \(s=1/\tau_j\) using \(B(s)\le e^2 b_j\) and the uniform ultraviolet bound. Choose a single sufficiently large \(j\). Then (105) gives the common lower bound \(1/(2\tau_j)>0\), proving (111). This proof uses the full energy spectrum twice, once in (99) and once when taking the spectral measure in (115). The dependence on the ultraviolet bound has disappeared from the **entrance**. It still occurs in how large \(j\) must be to read a numerical lower bound on the gap.

**ARGUED.** Neither finite-order asymptotic freedom nor the uniform bound at a fixed microscopic tiling implies (111). The latter pays a constant per letter independent of \(L\), where even \(O(L^{-4})\) with an uncontrolled constant does not suffice. The new target is an upper estimate for a specific normalized signed integral on the actual tori. The alternate reflections ensure positivity of its value. They do not make it a product of independent squares inside the integral.


## Reducing the price of the high energies in the column test

**ARGUED.** In (103) a single set of intervals of length proportional to \(1/d\) suppresses the whole complement. There is a closer analogue of A's use of an entire profile. One can ask how much time each higher frequency actually needs, spending less on the highest ones. This improves the logarithm in (107) to an iterated logarithm. It requires only one **column**, and gives a test with no large-\(L\) four-dimensional array.

**PROVED.** In one phase use (91), and for \(b\ge B(s),\ b>0\), put
\[
      D_s(b)=1+\sum_{\ell\ge0}2^{-\ell}
                         \log^+\frac{B(2^{\ell+1}s)}{b},
                \qquad \log^+0=0 .                                        \tag{116}
\]
It is finite by (97). There is a numerical \(c>0\) with
\[
              \boxed{\quad b D_s(b)^4\le c s^4
                              \ \Longrightarrow\ m_\xi\ge s/2 .\quad}      \tag{117}
\]
In particular, for \(0<s\le1\), set \(h(s)=1+\log(1+|\log s|)\). A sufficient condition is
\[
                    \|S_{D_1}(1/s)\|\le c_1 s^4/h(s)^4 .                   \tag{118}
\]
Here \(c_1>0\) can depend on the common constant of (97). For all sufficiently small \(s\) one can take an **absolute** \(c_1\), with only the starting scale depending on that bound. Thus if
\[
      \liminf_{\tau\in\mathbb N,\ \tau\to\infty}
         \tau^4 (1+\log(1+\log\tau))^4
           \liminf_{u\downarrow0}\liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
                      U_{\tau,1}=0,                                       \tag{119}
\]
there is a common gap, by (107). There is no constant to estimate in (119).

To prove (117), repeat (99) at \(E=E_{n+1}, E'=E_n,\ d=E'-E\) as in (104). Write \(a_\ell=\log_2^+(B(2^{\ell+1}s)/b)\), with base two. To the first interval \((E',2s]\) allot \(\lceil 2a_0+2An+2\rceil\) uniform averages on \([-2/d,2/d]\). To each interval \((2^\ell s,2^{\ell+1}s]\), \(\ell\ge1\), allot \(\lceil 2a_\ell+2An+\ell+2\rceil\) averages on
\[
                   [-4/(2^\ell s),4/(2^\ell s)] .
\]
Convolve **all** of them and one smooth probability bump in \((-1/s,1/s)\). The sum of the support radii is finite and at most \(C_A(D_s(b)+n)/d\). Infinite convolution here requires only uniform continuity. The partial convolutions of the bump and each of its derivatives are Cauchy uniformly, since the remaining translates have size at most the remaining sum of the radii and convolution does not increase a modulus of continuity. This gives a smooth probability density. Take \(R=C'_A(D_s(b)+n)/d\) with room in the support condition.

Each designated average on its own energy interval costs at most \(1/2\) by (102). The others cost at most one. These bounds pass to the infinite convolution on every pair of bounded spectral intervals. Consequently the whole upper part of (99) costs at most \(C R^4 b^2 2^{-2An}\), after summing the geometric series in \(\ell\). The low part costs \(C R^4 B(E_n)^2\). Now use \(D_s(b)+n\le D_s(b)2^n\), and the induction of (104) with \(A>8\), replacing \(b_*\) by \(b\) and \(D+1\) by \(D_s(b)\). This proves exact zero and (105) gives (117).

For (118) take \(b=e^2 c_1 s^4/h(s)^4\), with \(0<c_1\le e^{-2}\). At all \(\lambda\), removing the heat factors as in (97) gives
\[
              B(\lambda)\le e^{2\lambda/s}\|S_{D_1}(1/s)\|.
\]
Use rotations. Up to dyadic index \(\ell\) this bounds the \(\ell\)-th logarithm in (116) by \(2^{\ell+2}\). The other bound (97) gives \(C(1+\ell)+\log(C'/b)\), taking \(C'\ge1\) to cover the ultraviolet constant. Split at \(\lceil\log_2(1+\log(C'/b))\rceil\). Each early term including its weight costs at most four, and the remaining weighted sum is bounded by a numerical constant. Hence \(D_s(b)\le C''[1+\log(1+\log(C'/b))]\) with \(C''\) absolute. For fixed \(C',c_1\) the bracket divided by \(h(s)\) tends to one as \(s\downarrow0\). This proves the assertion for sufficiently small \(s\) by choosing a sufficiently small absolute \(c_1\) first. To cover \(s\le1\), the same ratio is bounded by a constant times \(1+\log(1+\log(C'/c_1))\) throughout, by substituting \(b\) and bounding a sum by a product of one plus the summands. Its fourth power times \(c_1\) tends to zero as \(c_1\downarrow0\). This proves (118).


## A sign test on a band which permits exceptional directions

**ARGUED.** There is a common use of Theorems 6, 10 and 12. Asking that *no* vector in a finite Wilson energy window carry a large matrix element of stress would be expensive. What if it is only a limited number of directions that do? The answer below uses the positive index of a single Hermitian form. An indefinite form is important. A very large eigenvalue on an exceptional space must not be allowed to pay for multiple orthogonal directions. The analogue of E's calibration is now a Gram matrix for a **signed** insertion.

### Theorem 14. The number of independent large responses

**PROVED under the same October inputs as Theorem 12.** Use (30)'s normalization and energies and (74)'s joint translation phases. Fix once and for all a real nonnegative radial smooth test of mass one in a ball of radius \(\rho<1/4\) about the middle of a width-two time slab centered spatially at zero. Take \(\rho\) small enough that \(e^{4\rho}-1<1/2\). Denote by \(A\) the slab for this test of **\(i J_{31}\)**, using the equivariant section of (109). Here \(i\) denotes the imaginary unit. The reflection and conjugation signs cancel, so \(A=A^*\). Let
\[
              C=A-a R^2,\qquad
              C_\xi=S_f-a e^{-2H_\xi},                                      \tag{120}
\]
where \(a>0\) is a threshold, unrelated to the earlier mesh notation. \(S_f\) denotes the corresponding continuum slab, including the pads to both endpoints, in phase \(\xi\). Fix \(0<s\le1\). Use the following prescription on a torus.

* Partition the **initial** slots by \(E_j\in I_l=[ls,(l+1)s)\), \(l\ge0\). In the ordinary version take one list per \(l\). In the version with spatial labels, partition that list further by the common value of \(z_j\in\Gamma_P\).
* Let \(d_l\) be the number of strictly positive eigenvalues, with multiplicity, of \(C\) compressed to **all** slots in
\[
                     J_l=[(l-1)s,(l+3)s).                                 \tag{121}
\]
  These are finite matrices, since \(R\) is compact with positive eigenvalues tending to zero if there are infinitely many. Equivalently count eigenvalues above \(a\) of \(R^{-1} A R^{-1}\) on this band, by congruence. The form uses the one fixed smeared insertion. No shrinking test or large array occurs in its definition.
* Give each initial slot \(k\) copies of its own weight \(w_j\). Keep the largest \(d_l\) of the resulting weights in each list, or all of them if there are fewer. Sum over lists and divide by \(k\). Call the result \(B_k^{\rm all}\) or \(B_k^{\rm mom}\), respectively. In the latter the \(d_l\) directions are available **afresh** for each distinct initial momentum label. In both versions different bins are counted separately. The numbers lie in \([0,1]\), and decrease weakly in \(k\) by fractional interpolation of the decreasing lists.

There is a common \(c>0\) depending only on the uniform upper estimate in (97) and the indicated normalization. Whenever \(0<a\le c s^4/(1+|\log s|)^4\), put \(\mu=\lambda\{\xi:m_\xi<s/8\}\). Then
\[
 \begin{split}
    \mu &\le \liminf_{P\ {\rm refined}}\liminf_{\rm mesh} B_k^{\rm all}
                                   &&\text{for every fixed } k\ge1,\\
    \mu^2 &\le \lim_{\eta\downarrow0}
           \liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
                  B_{\max(1,\lfloor\eta P^3\rfloor)}^{\rm mom}.               \tag{122}
 \end{split}
\]
This is a **volume** factor in copies of the initial list, with the momentum qualification stated above. A bound strictly below one on either right side suffices to obtain nontrivial gapped phases. Zero gives the indicated gap in every character, since the set in \(\mu\) is open. To avoid knowing \(c\), one may test along \(s\downarrow0\) with \(a=o(s^4/(1+|\log s|)^4)\). It suffices to succeed for arbitrarily small fixed \(s\), with the deficit allowed to depend on \(s\).

For example the following condition implies \(\mu=0\) in the second case:
\[
              \sum_{l,z} d_l\max_{j:E_j\in I_l,\ z_j=z} w_j
                                     =o(P^3)                               \tag{123}
\]
cofinally, an empty maximum counting as zero. In the first case the same expression with the sum over \(z\) removed and the maximum taken over **all** initial slots of \(I_l\) need only be bounded by any fixed constant. Use (122) with arbitrarily large fixed \(k\) in that case. These tests are sufficient. The full weighted lists can give a better price when a few weights are large. A common shift of energy can also be used in making the bins provided the whole real line is partitioned and the same shifts are used in (121).

### The signed matrix estimate

**PROVED.** If \(M\) is Hermitian of size \(n\) with positive index at most \(d\), and \(w_j>0\), the sum of the lightest \((n-d)_+\) weights is at most
\[
           \sum_{j,l}\frac{2w_j w_l}{w_j+w_l}
                                      |(M-I)_{jl}|^2 .                     \tag{124}
\]
Here the positive index is the dimension of the positive spectral subspace, equivalently the largest dimension of a strictly positive subspace. In fact we can include an error \(M-M'\) if only \(M'\) has this index bound. Write \(W=\operatorname{diag}(w_j)\) and \(t=\|\sqrt W(M-M')\sqrt W\|_1\). Then the same conclusion holds with \(2t\) **added** to (124).

To see this, let \(P_-\) project onto the nonpositive space of \(M'\), and \(Z\) be the inverse of \(P_- W^{-1}P_-\) there, extended by zero. Then \(W^{-1/2}Z W^{-1/2}\) is a projection, so \(0\le Z\le W\). The trace \(z=\operatorname{Tr}Z\) is at least the claimed sum of the lightest weights. Indeed the successive largest eigenvalues of the compression of \(W^{-1}\) do not exceed the corresponding largest eigenvalues of \(W^{-1}\), by maximizing the minimum Rayleigh quotient over subspaces of the given dimension. Take reciprocals and sum. Since \(Z W^{-1}Z=Z\),
\[
       z\le\operatorname{Tr}Z(I-M')\le \sqrt{z\,D}+t ,
\]
where \(D\) is (124)'s right side. This is Cauchy–Schwarz with the reciprocal weights \((w_j^{-1}+w_l^{-1})/2\) on \(|Z_{jl}|^2\), and trace duality against the indicated projection for the error. Use \(2\sqrt{zD}\le z+D\). This proves both statements even if \(M\) and \(M'\) have arbitrarily negative eigenvalues.

### Applying the estimate to whole lists at once

**PROVED.** Let \(V_x\), \(x\) in a list of length \(k\), be arbitrary test slabs of common width \(b\), with the padding conventions of (30). Use the same list in every bin. Its index \(x\) is a copy label which later will be a position. Within one list of initial slots, use the matrix with blocks
\[
  M_{jx,ly}=r_j^{-b-1}r_l^{-b-1}
                       (V_x^* C V_y)_{jl}.                                 \tag{125}
\]
Here \(j,l\) index the initial **slots**. In \(M'\) project the output of each \(V\) for a given bin onto its enlarged band (121). The positive index of \(M'\) is at most the \(d\) for that bin. Apply (124) with one copy of each weight for each \(x\). On summing over bins, and over initial momenta if used, the left cost is \(k(1-B_k)\). We give separate bounds on (124) and on the error.

Write \(V_x^0\) for the matrix whose column at each slot has the indicated output projection, and \(V_x^{\rm out}=V_x-V_x^0\). These block multipliers have norms at most four and five respectively on every Schatten class used here. Keeping just one fixed difference of bin indices is Fourier projection by conjugating with the diagonal unitaries \(e^{il\theta}\) on bin \(I_l\), then averaging with the corresponding character. There are four kept differences. This reasoning works first for finite lists and then by approximation. Use \(\operatorname{Tr} R^P=1\) throughout.

With \(p'=2P/(P-2)\), write \(Y_x=V_x R^{P/2-b-1}\) and use superscripts also for its two parts. For each choice \(D\) of the whole or a part write \(T_D=(\sum_x\|Y_x^D\|_{p'}^2)^{1/2}\). The sum of all trace errors in (124) before the factor two is bounded by
\[
                       \|C\|_{P/2}\,T_{\rm out}(T_{\rm whole}+T_0).          \tag{126}
\]
Indeed first form the operator on the direct sum of **all** input lists by stacking the columns side by side. Restricting to diagonal blocks on these lists cannot increase the trace norm, by averaging unitary phases for the blocks or trace duality. Subtract the products \(Y^* C Y\) for the whole and the kept parts, use Hölder and use \(\|Y\|_{p'}^2=\|\sum_x Y_xY_x^*\|_{p'/2}\le T_{\rm whole}^2\), and likewise for the parts. This proves (126). Compact positive slot lists can be truncated and the bounds passed by increasing the truncation. The initial null space is irrelevant throughout.

The first factor in (126) is bounded independently of all cutoff parameters by (84), dividing the fixed smeared slab into smaller cells if needed or using the centered replication as for (95). For the other factors the interpolation in (96) gives
\[
     \|Y_x^D\|_{p'}\le
          \|V_x^D R^{P/2-b}\|_2^{\,\theta}
                   \|V_x^D\|_{P/b}^{\,1-\theta},\qquad
                      \theta=1-2/(P-2b).                                   \tag{127}
\]
In particular, for any fixed dictionary of word shapes with a uniform bound on their \(P/b\) norms, the cost per copy in (126) tends to zero if the mean of the squared norms in (127)'s first factor tends to zero for the omitted part and stays bounded for the whole. This follows from the concavity of the \(\theta\)-power and the contraction of the projections on columns. It also holds with successive approximations of the dictionary **after** the cutoff limits. Constants on \(\|V_x\|_{P/b}\) need not stay bounded in these approximations, since their exponents tend to zero first.

To bound the omitted squared norm, it suffices to test for increments \(E_i-E_j\) outside \((-s,2s)\). An increment in this interval guarantees the row lies in the required band. The negative tail below \(-s\) vanishes by the reverse arc as in (34). For the other tail use a continuous function of \(\min(1,r_i/r_j)\), equal to one at increments at least \(2s\) and zero at increments up to \(s\), with values in \([0,1]\). Its integral is determined to arbitrary accuracy by fixed positive-time readings by Theorem 4. These arguments also work with averages over varying words if their forward and reverse masses are uniformly bounded and their averaged fixed moments converge.

Finally, put \(c'=2b+2\) and \(Q_{xy}=V_x^* C V_y-\delta_{xy}R^{c'}\). For a fixed positive integer \(t\), as in (50), use
\[
    \frac{2 w_j w_l}{w_j+w_l}\le\sqrt{w_jw_l}
                \le\tfrac12(w_j^{1-\gamma}w_l^\gamma+
                              w_l^{1-\gamma}w_j^\gamma),\qquad
                     \gamma=(c'+t)/P .
\]
After summing over \(x,y,j,l\) the last two orientations agree by adjunction. Thus an upper bound for the sum of (124), ignoring bins but retaining any same-momentum restriction, is
\[
          \sum_{x,y}\sum_{j,l}^{\rm allowed}
            r_j^{P-2c'-t}r_l^t |(Q_{xy})_{jl}|^2 .                           \tag{128}
\]
Without the restriction on \(j,l\) this is a sum of traces of \(Q_{xy}R^tQ_{xy}^*R^{P-2c'-t}\). The identity term is an **empty slab with exactly the duration of the other term**. This explains the two normalization factors in (125).


### Producing strictly positive directions in the continuum

**PROVED.** At each phase with \(m_\xi<s/8\) the form \(C_\xi\) in (120) has a strictly positive direction of energy at most \(s/2\). In detail, (94) and (105) give
\[
                      B(s/2)> c' s^4/(1+|\log s|)^4
\]
with a common \(c'>0\). Spatial symmetry gives the same norm on \(iJ_{31}\). On this energy subspace remove the two unit heat factors from \(S_f\). This averages the matrix of \(iJ_{31}\) under conjugation by the spatial shifts and a real time heat or inverse heat for the displacement from the middle. By \(|\mathbf p|\le H\), on the subspace the commutator with the generator for each such displacement has norm at most \(4\rho\) as a map on matrices. The exponential series bounds the relative norm change by \(e^{4\rho}-1<1/2\). The averaged matrix is Hermitian, and has symmetric spectrum by reflection of axis 1. Hence its form exceeds \(a\) on some unit vector when \(c\) in (122) is sufficiently small. Restoring the boundedly invertible heat on this subspace proves the assertion for \(C_\xi\).

There is also a nonzero vector of strictly positive energy below \(s/3\) in that phase, obtainable with the factor
\[
                           \mathcal D=\prod_{a=0}^2(1-U_a)^4                \tag{129}
\]
of unit spatial differences. Indeed one can move the spectral point by boosts and rotations into a patch where the multiplier is nonzero, as for (80), and use a continuous cutoff there. These are true continuum vectors. We do not assume that a particular finite test has support inside an energy window.

Let \(\epsilon>0\). The two choices can be made as sections \(v_\xi,w_\xi\) with uniformly bounded norms, with \(w\) of form (129) applied to a section, such that for a common continuous function \(f_0\) of the phase,
\[
 \begin{split}
    &0\le f_0\le1,\qquad \int f_0\,d\lambda\ge\mu-\epsilon,\\
    &\langle v_\xi,C_\xi v_\xi\rangle=f_0(\xi),
           \qquad \|e^{-H_\xi}w_\xi\|^2=f_0(\xi),\\
    &v_\xi\text{ has energies in }[0,7s/12],\qquad
          w_\xi\text{ has energies in }(0,s/3).
 \end{split}                                                               \tag{130}
\]
For \(v\) first put a continuous cutoff equal to one through \(s/2\), zero at and above \(7s/12\). Use density and strictness to take a cutoff word with strictly positive form in an open neighborhood of each required phase. Likewise use (129) and a continuous cutoff compactly inside \((0,s/3)\) for \(w\). We can take the original positive-time words above any prescribed fixed time by density of shifted words. The readings of \(C_\xi\) vary continuously on these sections. For words this follows from separated continuity, (95) and integration of the fixed test. For limits use its uniform norm. These scalar readings can also multiply sections as in (54), by Riemann sums, polynomial approximation and closure.

For precision about localization, take finitely many such pairs covering a subset of measure at least \(\mu-\epsilon/2\) of the indicated open set. Their positivity neighborhoods can be defined by the two positive continuous readings. In the finite-dimensional space of these readings take disjoint compact subsets inside the respective neighborhoods covering measure at least \(\mu-\epsilon\), by assigning overlaps in order and using inner regularity for the pushed-forward probability. Use continuous functions of these readings supported in disjoint smaller neighborhoods of the compact sets and equal to one on them, with values in \([0,1]\). Multiply both local vectors by the same function after normalizing by the square root of their respective positive readings, using bounded continuous extensions on the supports. Sum the results. This gives (130) with \(f_0\) the sum of the squared functions. In particular no assumption that all characters can be distinguished by a chosen finite list of observables is needed.

**PROVED, fixed \(k\).** First approximate these two sections by fixed word combinations \(V,W'\) in the uniform section norm, and put \(W=\mathcal D W'\), with the approximation to the preimage in (129) understood. Place \(W\) at a distant spatial translate \(x\) beside \(V\) in the same time window. Use \(V_x\) for the slab of the **product** of these two tests. For fixed \(k\) take \(k\) distinct translates, sending all of them and all mutual distances to infinity after the cutoff limits, for example by successive limits. We can take offsets integral. For each fixed choice of positions take point limits of bumps first, as in (53). The \(P/b\) norm required in (127) follows by the subdivision argument of (96) with fixed interior cells, or generic approximations to their centers. The negative arc vanishes. For the positive cutoff of increments used after (127), the fixed heat moments converge, after clustering as in (54), to the moments of the product vector \(v_\xi\otimes w_\xi\) with generator \(H_\xi\otimes1+1\otimes H_\xi\), averaged over phases. Indeed each moment is a separated two-block reading with the two distant groups, and factors in each phase. The limiting energy support after approximation is contained below \(s\) by (130). Continuous cutoff approximation now makes (126) negligible per copy.

For (128), take \(t\to\infty\) after the cutoff limits for the fixed words. Exactly as in (52) this gives the integral of the squared errors from the identity of the matrix of \(C_\xi\) on these products. On then separating the translates, each diagonal matrix element tends to
\[
                    \langle v_\xi,C_\xi v_\xi\rangle
                                   \|e^{-H_\xi}w_\xi\|^2 .
\]
The spectator pair has two units between the slabs in **both** terms of (120). Off-diagonal entries tend to zero, since an unpaired spectator word has zero mean in every phase by (129). These formulas mean first the approximating words, then (130), using uniform clustering at each separation of fixed shapes. Thus the limiting cost per copy of (128) is \(\int (1-f_0^2)^2\,d\lambda\). This can be bounded by \(1-\mu+\epsilon\), because \(f_0\) is one on the chosen sets of measure at least \(\mu-\epsilon\). Use the bounds for (124)–(128) and send \(\epsilon\downarrow0\). This proves the first line of (122).


### What can be separated by distances comparable to a period

**PROVED.** The second line needs another argument. Cluster at fixed positions gives no rate at such distances. Here is the substitute, on the actual ordered limits. Let \(X\) be the difference of two independent uniform integer vectors in \([0,\lfloor P/32\rfloor]^3\). For two fixed groups \(D,B\) of smeared tests form the mean of
\[
                              \mathbb E_{N,p}[D\,\tau_X B] .                 \tag{131}
\]
The translation is spatial, in physical units. Omit positions with \(\|X\|_\infty\le\sqrt P\), without renormalizing. They have probability \(o(1)\) since every point has weight at most \(C/P^3\). The two groups can have any fixed internal shapes and coefficients as above, with internal separation. In applications take small bumps strictly within small cells, or integrate over individual uniformly separated positions. The fixed central test in (120) stays fixed.

Any limiting version of (131) is a bilinear form \(\mathcal R(d,b')\) on the phase expectations of its two groups. It has the following properties on the closed algebra generated by such expectations:
\[
 \begin{split}
    |\mathcal R(d,b')|&\le\|d\|_{L^2(\lambda)}\|b'\|_{L^2(\lambda)},\\
       \mathcal R(1,b')&=\int b'\,d\lambda,\qquad
       \mathcal R(d,1)=\int d\,d\lambda,\\
    \mathcal R(d,b')&\ge0\quad(d,b'\ge0),\qquad
        \mathcal R(\bar d,d)\ge\left|\int d\,d\lambda\right|^2.               \tag{132}
 \end{split}
\]
Only a common subsequential limit for a countable dictionary is needed. One can take iterated subsequences including the requisite rational approximations and all fixed moment tests, by boundedness and diagonal extraction. Equivalently, take a cofinal joint sequence on which all ordinary fixed readings in that dictionary have their prescribed limits before extracting the moving ones. If a required lower-limit bound fails, the cofinal joint sequence can be taken within that failure, keeping each next finite list of fixed readings within a vanishing tolerance. The construction below applies to any such sequence. It does not claim that the two phases in (131) coincide.

To prove the first line, split according to a largest coordinate of \(X\) and its sign. Read in that direction. The two blocks are separated by two empty intervals each going to infinity. A fixed integer displacement along that coordinate changes the reading by \(o(1)\) uniformly in these \(X\). Indeed enclose each group in fixed-width slabs. Their \(P/b\) norms are bounded for their own widths by the same argument as (96), now in this direction. Vary the two gaps oppositely in a complex disc of radius one half of the smaller gap and apply (84)'s Hölder argument and Cauchy. The estimates apply equally to sums of fixed shapes. For an individual mark with a bump crossing cell boundaries one may expand the bump into its anchors with bounded total absolute coefficients. In a fixed separated group one can choose the grid offset to leave the anchors in distinct cells with a fixed positive margin as in (105). For a replicated slab, choose a small cell side dividing the slab width, leaving margins also for the finitely many reflected anchor offsets. Only finitely many relative offsets modulo that fixed grid occur across the copies of **any one** choice of anchors, since the slab width is an integer. The same argument works with any bounded number of groups translated by integral offsets. This explains the uniformity required here and below.

Therefore we may arrange the short facing gap to have even integer length, without affecting any limit. Split the trace through this gap, putting half of it next to each group. Divide the other gap to give each group total length \(P/2\), including its slab. This is possible with positive lengths since the short gap is at most \(P/32+O(1)\). Reflection Cauchy–Schwarz gives a product of square roots of reflected readings of the individual groups. On the side of the short gap each such reading has that gap as its separation, on the other side the remaining empty propagation. For any fixed \(T>0\) the gap can be bounded using the two endpoint readings with separations \(T\) and \(P-2b-T\) for a slab of width \(b\). This is convexity of the nonnegative sum (30) in that gap. The endpoints are fixed readings for the group and the opposite orientation. In the ordered limits and then \(T\to\infty\), **both** tend to the squared \(L^2(\lambda)\) norm of its phase expectation, by the vacuum projection in that orientation. Use integral \(T\). Rotation and reflection preserve this norm by the phase laws. This is uniform over the finitely many choices of direction. In fact one can use the convexity bound directly for real gap lengths in transfer units. The resulting first line of (132) shows dependence only on the two scalar expectation functions. The marginals follow by translation.

The \(L^2\)-closed span of these expectations includes their products and complex conjugates. For products use spatial clustering as in (54) on fixed words followed by separation in the continuum. They are also closed under uniform approximation by functions of finitely many real and imaginary parts, in the sense of this span, by polynomial approximation. For positivity first take the two groups in (131) to be \((\Theta D_1)D_1\) and \((\Theta B_1)B_1\). Each included term is nonnegative by time reflection. Their phase expectations can approximate the squared moduli of arbitrary functions in the uniformly closed algebra, by translating ordinary words to late positive time, taking the ground projection and using uniform convergence as at (54). Approximate the square roots of nonnegative functions this way. The norm bound gives the positive product assertion used here. Finally take \(D=\Theta B_1,\ B=B_1\). Restoring the omitted positions costs \(o(1)\) by the ordinary time Gram bound, since the two words are time separated. The **full** average is the squared norm in the reflected form of the spatial average of \(B_1\) over the original uniform box. By Cauchy–Schwarz with the empty word it dominates the squared modulus of its expectation. Pass to the limit and approximate. This proves (132), in particular for \(f_0\) from (130). The last inequality would not follow for a general choice of a distant deterministic translate.


### Using a number of tests proportional to volume

**PROVED.** Take the list of \(k=\max(1,\lfloor\eta P^3\rfloor)\) locations independently with the law of \(X\) just used, now conditioned to omit the near positions. Repetition is allowed. Average the finite inequality (124)–(128) over the lists. Its left side \(k(1-B_k^{\rm mom})\) is deterministic. This averaging is only an integral of finite inequalities.

First consider (126). For the fixed smeared approximants to (130), all \(P/b\) bounds are uniform in the locations by (84), since the translated word is far from the central one and fits the same small cells after integer translation. Time windows can be chosen in the interior of a common integer slab. The averaged masses in (127) have the required bounds by (131)–(132). For a fixed integer \(t\ge0\) their forward moments tend to
\[
            \mathcal R\big(\langle v,e^{-tH}v\rangle,
                                   \langle w,e^{-tH}w\rangle\big),          \tag{133}
\]
with the corresponding approximating vectors first, viewing the inner products as functions of the phase. The reverse mass is bounded by the same reasoning. For the energy estimate, (132) is integration against a probability on pairs as far as these continuous functions are concerned. Here is an explicit justification. Work on the compact image of the phase space in the countable list of continuous real coordinates being used. Take partitions of unity subordinate to finite covers of vanishing diameter there, \(p_i\) with points \(x_i\) in their supports. The positive probabilities of the discrete pairs are \(\mathcal R(p_i,p_j)\), summing to one. On each fixed continuous separable product the integrals converge to \(\mathcal R\) by uniform continuity and (132). Finite sums of products are uniformly dense on the compact square, so the limiting positive probability functional exists and is represented by a probability measure. Alternatively all the following estimates hold for the discrete approximants by taking limits on fixed polynomials. Use (130) in (133) and the sum of the two energies as before. The tail in (127) tends to zero after approximation. Cauchy–Schwarz in the averaging of (126) and concavity in (127) show that the averaged error divided by \(k\) tends to zero too.

For the \(k\) diagonal terms of (128) ignore the momentum restriction. Take the limits with \(t\) fixed first. The four separated groups, and the empty terms from \(Q_{xx}\), have just two spatial centers, and (131) applies to the blocks at those centers. Then take \(t\to\infty\). In each block the two copies factor into their phase expectations by the vacuum projection, with uniform convergence for fixed shapes. The result per diagonal after passage to the vectors in (130) is
\[
             1-2\mathcal R(f_0,f_0)+\mathcal R(f_0^2,f_0^2)
                  \ \le\ 1-\mathcal R(f_0,f_0)
                  \ \le\ 1-\left(\int f_0\,d\lambda\right)^2.              \tag{134}
\]
The first inequality uses positivity on products and \(0\le f_0\le1\). In taking the approximations, all vectors and the slab \(C_\xi\) stay bounded, so at the last step only the norm continuity of their matrix elements is needed.

For **distinct list indices** with positions \(x,y\), the identity term is absent even if \(x=y\). Use once more the distribution of an independent *unconditioned* difference \(u\) of two uniform positions. Its Fourier coefficients are nonnegative and one on the trivial character. Thus the same-momentum sum in (128) is bounded by the average in \(u\) of
\[
            \operatorname{Tr}\big[Q_{xy}R^t U_u Q_{xy}^* U_u^*
                                                R^{P-2c'-t}\big].           \tag{135}
\]
In each trace the possible spatial centers are
\[
                             x,y,0,\quad x+u,y+u,u .
\]
Each spectator comes with differences (129) in **all three** axes. Given a spatial axis \(a\), measure the minimum circular distance of \(x_a\) from the five other listed projections, counting coincidences as distance zero. Let \(d\) be the maximum of these minima over the three axes. For fixed choices of the words and \(t\), the absolute trace is at most \(C'(1+d)^{-4}\). Indeed for bounded \(d\) apply (84), since the blocks and their time reflections are in disjoint padded time windows. Within any one window the spectator is remote from the central word. For large \(d\) the single word at \(x\) has free gaps in the selected direction on both sides of length \(d-O(1)\). Keep its fourth difference in that coordinate, and expand all the rest. Move its slab, including its internal gaps, using the analytic trace estimate in (84) in a disk of radius \(d/8\). Cauchy's estimate and the fourth-difference formula in (88) give the asserted bound. The \(A\) or empty central slab has fixed support and the same replication estimates. The constants can depend on the approximations.

The probability of \(d\le D\) for \(D\ge0\) is at most \(C(1+D)^3/P^3\). For each axis specify which one of the five differences is small. Each is a nonconstant linear form in \(x_a,y_a,u_a\) with a coefficient \(1\) or \(-1\). Hence for any two of the variables leaving that coefficient free there are at most \(2D+1\) admissible residues of the last. There are finitely many choices across the three axes. The joint probability of any one triple of vectors is \(O(P^{-9})\), also after the conditioning. Summing the decay on dyadic intervals gives \(O(P^{-3})\) for the expected cost of (135). Thus the total off-diagonal cost divided by \(k\) is at most \(C'' k/P^3\).

For clarity about orders of choice, the word approximants can be taken from one countable dictionary fixed after (130). For any desired accuracy first choose them sufficiently close in section norm, then \(t\) sufficiently large for the uniform cluster of the fixed shapes in (134). The tail test in (133) uses fixed polynomial approximation chosen to this accuracy as well. The bounds on limiting errors just used depend only on the fixed norms, the chosen accuracy and (132), uniformly in the possible limiting form \(\mathcal R\). The off-diagonal constant is then fixed, so take \(\eta\) sufficiently small. The cofinal subsequence argument at (131) rules out a violation of the corresponding inequality for the iterated lower limits. Finally take the accuracy and \(\epsilon\) to zero. This proves the second line of (122). The cost of counting by initial momentum in this version comes exactly from (135).

**ARGUED.** This gives another way to try the gap problem. The finite input is a count of positive directions of a perturbed transfer in a thermal energy window. It tolerates an exceptional set by *number of directions* with no maximum permitted size of an eigenvalue there. The second version needs control relative to the spatial volume, with a new list for each initial momentum. I cannot bound this count for the actual theory. In particular, in a regime with a very large population of indistinguishable initial energy slots and an even larger population of available final states, estimates of the total energy density alone would miss the sign and index of (120).


## Testing a window that stays away from the vacuum

**ARGUED.** The rotation argument pays to approach zero energy. Changing the window, as in B, gives a different target with **no rate or small constant at all**. There is a distinction between a vacuum form factor and a matrix element with both legs charged. One can test the latter in an arbitrarily thin *fixed open interval above zero*. This also gives a way of asking about a large response that avoids choosing a size for it.

### Theorem 15. The noncompact part of a single local matrix detects the gap

**PROVED under the same October hypotheses as Theorem 12.** Work first in a single character. Denote the joint energy and spatial momentum projection by \(P(U)\), for \(U\) a bounded open subset of \(\mathbb R^4\) in \(E>0\). Write \(D=iJ_{31}(0)\), with the bounded-energy meaning in (95)–(97). Either \(D\) or the **one fixed** Hermitian smear \(S_f\) of (120) works in the following two statements. Use \(T\) for the choice.

1. If \(U\) meets the joint spectrum then
\[
                            P(U)T P(U)\ne0 .                                \tag{136}
\]
2. If \(U\) contains a future timelike \(q\) with
\[
                      \sqrt{(q^0)^2-|\mathbf q|^2}>2m_\xi ,
\]
then
\[
                            P(U)T P(U)\quad\text{is not compact}.           \tag{137}
\]

Thus on a shell \(a<H<b\), \(0<a<b\), compactness of this **one matrix** implies \(m_\xi\ge b/2\), and its vanishing implies \(m_\xi\ge b\). Take the spatial part of the window larger than the energy ceiling and use Lorentz invariance. Either condition for *some* such shell is equivalent to a positive gap, since one can then take the entire shell below the gap. The shell can be tested even if it is not known to be empty. There is a sharpness check below. In particular the same lower and upper factors apply to the first noncompact compression as one increases the upper edge from zero.

### A translation charge localized in energy and momentum

**PROVED.** We first use \(D\). Suppose \(P(U)DP(U)=0\) and take an open \(U'\) with compact closure in \(U\). Write \(P'=P(U')\). Consider the translation version of (99), using the spatial component \(J_{31}\), with
\[
          L_R^f=\int f_R(t)\,e^{-itH}
                   \left(\int\chi(\mathbf x/R)J_{31}(\mathbf x)\,d^3x\right)
                                  e^{itH}dt,\qquad f_R(t)=f_*(t/R)/R.
\]
Use a smooth probability bump \(f_*\) inside \((-1/40,1/40)\). As in (99), matrix conventions fix the sign of the commutator. We need the following strong form of its decay on the chosen band. For all nonnegative integers \(p,n\),
\[
      \|(1+H)^p L_R^f P'\|+\|P' L_R^f(1+H)^p\|=O_{p,n,U',U}(R^{-n}).           \tag{138}
\]
Indeed the part with both legs in \(U\) vanishes, including all translates. At high energy \(\lambda\), say on dyadic intervals above twice a fixed upper ceiling for \(U\) plus two, use the spectral separation from \(P'\) in **energy**. By the integral inverse in (102), integration by parts \(N\) times in the time variable costs at most \(C_N(R\lambda)^{-N}\) in operator norm on this block. Explicitly the inverse Sylvester operator is applied \(N\) times and the \(L^1\) norm of the \(N\)-th derivative of \(f_R\) is \(O_N(R^{-N})\). Use (97) for the polynomial cost and \(O(R^3)\) for the spatial integral. Take \(N\) arbitrarily large to sum these blocks, also with the indicated powers of energy.

At bounded energy the cone puts momenta in a compact set. Partition it together with the energies into finitely many sufficiently small rectangular boxes, restricting the two projections separately to \(U'\) and to the complement of \(U\). For each nonempty pair some coordinate spectra are separated in ordered intervals with a common positive distance, by the positive distance of the two sets. For energy use the same argument. For spatial momentum integrate by parts in that spatial coordinate instead. The cost \(O_N(R^{3-N})\) uses the \(L^1\) norm of the corresponding derivative of the spatial cutoff. The other unitary factors commute with the relevant spectral projections. This proves (138) in both orientations. An energy-only estimate would leave the boundary along the momentum directions uncontrolled.

Here are details justifying the algebra on this window, which need not contain the vacuum. Write \(\mathscr D_\infty=\bigcap_{n\ge0}\operatorname{Dom}(1+H)^n\), with its graph seminorms. For any fixed field \(O\), spatial position \(\mathbf y\) and smooth compactly supported function \(h\) on the real time line define
\[
             O_h(\mathbf y)=\int h(t)e^{-itH}O(\mathbf y)e^{itH}\,dt
\]
by the energy blocks used in (101). With unit energy indices \(a,b\), their norms are at most
\[
               C_{h,N}(1+a+b)^d (1+|a-b|)^{-N}                            \tag{139}
\]
for a fixed sufficiently large \(d\) and every \(N\), by (95) and the integer-frequency integration used there. This includes the adjoint. These matrices act continuously on \(\mathscr D_\infty\). Indeed after inserting \((1+a)^p\) for an output seminorm, use \(1+a+b\le 2(1+b)(1+|a-b|)\), take \(N>d+p+2\), and use summability of the remaining discrete convolution against the input with a sufficiently high power of \(1+b\). Spatial derivatives just cost more powers on the blocks. The same holds for each fixed \(L_R^f\) and its adjoint. No self-adjointness theorem for an unsmeared local field is required.

For each such \(O_h(\mathbf y)\), for all sufficiently large \(R\), the commutator with \(L_R^f\) equals its spatial derivative in direction 1 up to one fixed sign. To see this use the translation proof at (99) and (105) first at the point \(\mathbf y\) at time zero. The point stays a fixed distance from the origin while the side moves out, so the same holomorphic side argument applies. For a real time shift \(t_0\) of that point conjugate the identity, shifting the averaging function accordingly. On the support of \(h\) these shifted functions still have the required strict support for large \(R\). Integrate in \(t_0\) between bounded-energy vectors. The intermediate sums converge uniformly for this compact set of shifts by (101) or (139) on the averaged charge against the polynomial point bound. The identity for the time-smoothed operators now extends to \(\mathscr D_\infty\) by spectral truncation, using (139). By the product rule the same commutator implements the simultaneous spatial derivative on **every finite product** \(Y\) of them, with \(R\) large depending on that fixed product. By (138),
\[
                   [\,p_1,\ P' Y P'\,]=0\quad\text{on }P'\mathcal H          \tag{140}
\]
where \(p_1\) is the first translation generator. Indeed the derivative is, up to the fixed unit factor, this commutator by covariance, and the two terms in the compressed charge commutator tend to zero. The products and their adjoints are bounded on bounded-energy inputs into \(\mathcal H\) by (139).

One may insert \(e^{-itH}\) **between** any two such products in (140). Translate the right product in real time and multiply the entire expression by \(e^{-itH}\) on the right, which commutes with \(P'\) and \(p_1\). The averaging radius used in the preceding proof may depend on \(t\). After (140) has been obtained, average \(t\) on \([-T,T]\) and let \(T\to\infty\). This replaces the middle factor by \(P_\Omega\), by the spectral theorem and bounded convergence for the averaged phases. The limit holds in every required graph seminorm on vectors obtained from bounded-energy inputs. Thus \(p_1\) commutes with all rank-one matrices between vectors \(P'Y\Omega\) of these products, allowing their adjoints as well.

For completeness these vectors span densely in \(P'\mathcal H\). Take the closure in \(\mathscr D_\infty\) of the span before applying \(P'\). It is invariant under every \(O_h\) by (139), and under real time evolution by translation of the functions \(h\). It is consequently invariant under each \(e^{-rH}\) for \(r>0\). For example integrate the real time translates against \(r/(\pi(r^2+t^2))\) by ordinary approximating sums in the graph seminorms. Its Fourier transform is \(e^{-r|E|}\), by closing the contour above or below and using the one enclosed simple pole. With strictly positive heat on both sides of a field, the limit of a time mollifier at zero is the heat-sandwiched point matrix, also in each output seminorm by the two exponential factors in (139)'s unsmoothed polynomial bound. It follows that the closure contains every ordered positive-time point vector with strict time gaps. These are total by (19)'s hypotheses and continuity. Applying the bounded-energy projection gives the asserted density.

Consequently, if \(P'\ne0\), \(p_1\) restricted to \(P'\mathcal H\) is scalar. This follows by commuting with every rank-one matrix on a dense span, then on its closure since \(p_1\) is bounded there. At any support point in \(U'\), however, arbitrarily small boosts along axis 1 remain inside \(U'\) and change that coordinate, with derivative of absolute value \(E>0\). This is impossible. Taking \(U'\) about any supposed support point in \(U\) proves (136).

For \(S_f\) take an arbitrarily narrow subwindow about the point. Its heat factors are invertible there. In the conjugations in the proof of (130), subtract the central frequency of the window from **both** generators, which leaves the conjugations unchanged. The norm of the commutator on matrices then tends uniformly to zero for the displacements in the compact smear support as the window shrinks. The average differs from the identity map in operator norm by less than one on a sufficiently small window. Thus zero compression of \(S_f\) there would imply zero compression of \(D\), proving (136) also for the fixed smear.


### Making a positive amount of the matrix survive modulo compact operators

**PROVED.** Use two strictly positive joint support points \(p_1',p_2'\) with \(p_1'+p_2'=q\). They exist here. Choose a spectral point of positive energy less than half the invariant mass of \(q\). Its orbit has invariant mass \(m'\) strictly below that half. In the rest frame of \(q\) take opposite spatial momenta on this orbit with energies equal to the half. Transform back. This works also for a null orbit. Take open neighborhoods \(U_1,U_2\) with compact closures in positive energy such that their closed sum is inside \(U\). By (136) take a unit vector \(v\) in \(P(U_1)\) with nonzero quadratic form for \(S_f\), and a unit vector \(w\) in \(P(U_2)\), necessarily centered. We prove noncompactness of the compressed \(S_f\).

Approximate \(v,w\) in norm by fixed finite linear combinations of positive-time point words, subtracting the mean of the second combination. At large spatial separations multiply the two words in the Euclidean reading, with the second translated by a spatial vector \(x\). For each fixed approximation these vectors converge weakly to zero as \(|x|\to\infty\). Indeed against a fixed word the distant centered group clusters, and their norms tend to the product of the approximating norms by clustering the two reflected pairs. For each fixed further time shift and spatial translation, the matrix element between a product and its translate tends to the product of the corresponding matrix elements on the two vectors. Likewise the matrix element with the fixed bounded \(S_f\) tends to
\[
                   \langle v,S_f v\rangle\,\langle w,e^{-2H}w\rangle        \tag{141}
\]
with the approximants first. For the last statement put the smeared insertion in the two-unit intervening slab next to the origin. Integrate after clustering using a uniform bound on the compact bump support, available by one transverse reflection cut as in (54). The spectator pair is translated together and hence just has two extra units of time between its two members. The value in (141) is nonzero.

The projection onto \(U\) loses an arbitrarily small norm. More explicitly, take a smooth function supported in \(U\), between zero and one and equal to one on the closed sum of the two support neighborhoods. On the cone it can be approximated uniformly by polynomials in \(e^{-H}\) times spatial translation characters. First cut off at high energy with a continuous function of \(e^{-H}\). On the resulting compact cone region the listed algebra separates points, is conjugation closed and contains constants. Choose the approximating polynomial there and a further energy cutoff supported within that region, equal to one on the desired support. Approximate the latter on \([0,1]\) with the needed accuracy for the now fixed bounded polynomial. Thus the limiting joint reading of that smooth function equals its integral against the convolution of the two approximating spectral measures, by the preceding translation identities. On passing to \(v,w\) this is one. This proves the claim about the norm loss. A diagonal sequence of approximations and separations gives bounded weakly null vectors after \(P(U)\) with quadratic value tending to (141). One may test weak convergence on a countable dense set, using separability from the countable levels, finite-dimensional labels and continuity of the point words. A compact operator sends such a sequence to zero in norm. This proves (137) for \(S_f\). If the compressed \(D\) were compact, bounded heat factors, bounded translations and a norm-continuous integral on this bounded spectral subspace would give compactness for \(S_f\) as well. This proves both statements.

**PROVED, check on the factor of two.** For a free real scalar of mass \(m\), on an energy interval inside \((m,2m)\) there is only the one-particle space. The matrix of the canonical \(T_{01}\) in ordinary time-index notation there has kernel proportional to \(p^0 q_1+q^0 p_1\) in invariant one-particle measure, up to sign, by the two cross terms in the Wick product. On this bounded momentum region it has rank at most two. Smearing gives a compact compression as well. Thus a nonempty open energy window can have a compact matrix, up to arbitrarily near \(2m\). This checks the distinction between (136) and (137).

**ARGUED.** This suggests asking about *one field on an interior band* instead of the total density of states below a ceiling. An application to an open energy window of compact closure in \((0,\infty)\) would require a bound giving finite-dimensional approximation in **operator** norm to arbitrary accuracy. Approximability of each of finitely many local vectors, compactness of a heat operator in a finite box, or compactness in the test-function variable would leave (137) untouched.


### A test of this version directly on Wilson bands

**PROVED.** Fix any \(0<\alpha<\beta\), and any initial bin width \(d>0\). Repeat (120)–(122), with \(I_l=[ld,(l+1)d)\) and now with
\[
                     J_l=[ld+\alpha,(l+1)d+\beta).                         \tag{142}
\]
Only the output band is moved. Denote the resulting numbers by \(B_k(a)\), retaining the superscripts to indicate the list convention. Then
\[
\begin{split}
 \lambda\{m_\xi<\beta\}
      &\le\lim_{a\downarrow0}\liminf_P\liminf_{\rm mesh} B_1^{\rm all}(a),\\
 \lambda\{m_\xi<\beta/2\}
      &\le\lim_{a\downarrow0}\liminf_P\liminf_{\rm mesh} B_k^{\rm all}(a)
                                        \quad(k\ \text{fixed}),\\
 \lambda\{m_\xi<\beta/2\}^2
      &\le\lim_{a\downarrow0}\lim_{\eta\downarrow0}
             \liminf_P\liminf_{\rm mesh}
                           B_{\max(1,\lfloor\eta P^3\rfloor)}^{\rm mom}(a).
\end{split}                                                                \tag{143}
\]
Here and in (122) the period limits use the same refinement throughout. In the second line the bound holds also with the infimum over fixed \(k\) taken **inside** the \(a\)-limit, because the construction of the two sections precedes the choice of \(k\).

For the first line use (136) on the energy interval. Spatial reflection commutes with this projection and reverses \(S_f\), so there is a strictly positive direction. Approximate it by one supported by a continuous cutoff with compact support in that interval, taking \(a>0\) small enough to retain positivity. As \(a\downarrow0\) these open conditions exhaust the phases with \(m_\xi<\beta\). Use the fixed-list proof with one section and no spectator. The tail in (127) is controlled by continuous cutoffs for increments *outside* \((\alpha,\beta)\), since the retained support is compactly inside. In general one can choose a common interior margin for the finitely many neighborhoods in the approximation. The reverse-arc argument still applies at negative increments.

For the other two lines, if \(m_\xi<\beta/2\) choose an energy above \(m_\xi\) inside \((\alpha/2,\beta/2)\). Choose a smaller interval of compact closure there. It meets the spectrum by Lorentz covariance. Use (136) and spatial reflection for the first section, and (129) for a nonzero spectator in that same interval. As before, take \(a\) sufficiently small for strict positivity. Conversely one may require both spectral cutoffs to be supported in \((\alpha/2,\beta/2)\). The sum of the two energy supports is then compactly inside \((\alpha,\beta)\), even when **different** choices of phase in (132) are paired. This proves (143) by exactly the estimates (124)–(135). The small-\(a\) limits exist by monotonicity, and avoid any assumed uniform lower bound on the size of a matrix element over characters. In particular, if for **every** fixed \(a>0\) the enlarged-band count of the first version of (123), with no momentum splitting, stays bounded cofinally by a constant depending arbitrarily on \(a\), all gaps are at least \(\beta/2\). The same conclusion follows from the \(o(P^3)\) version of (123) for each \(a>0\). No estimate on width-\(d\) windows at zero energy increment is then necessary.


## An absolute test on one column

**ARGUED.** There is a way to remove the iterated logarithm in (119). The problem with a compactly supported time average is its high frequency tail. In the proof below a contour shift supplies the heat for that tail. What makes this difficult is the short segment joining the two contours at each end. Estimating that segment by a short-distance bound brings the loss back. I use a second complex variable there. Real boosts provide estimates on two vertical lines in a **complex angle**. They control the space between the lines with no short-distance constant. This is another transfer of the question behind E and A, how to keep the full family of frames or frequencies through a comparison. All the inequalities in the proof are relativistic or analytic.

### Theorem 16. A universal lower bound on a heat-sandwiched momentum density

**PROVED under the hypotheses of Theorem 12.** In a character let
\[
                U(L)=\|e^{-LH}J_{31}(0)e^{-LH}\|,\qquad L>0.
\]
There is a numerical \(c>0\), independent also of the constants in (95), such that
\[
  \boxed{\qquad L^4 U(L)\le c\quad\Longrightarrow\quad
                           m_\xi\ge 1/(2L).\qquad}                          \tag{144}
\]
In particular \(m_\xi=0\) if and only if \(U(L)\ge c' L^{-4}\) for all large \(L\), for some \(c'>0\). The reverse direction follows from the vanishing vacuum expectation and the spectral gap estimate on both heat factors after leaving a fixed amount of heat on the field. The constant \(c\) is for the Ward normalization (17), with `shellSpin` in (99).

**PROVED, Wilson consequence.** For one **integer** \(L\) and a single orientation it therefore suffices that
\[
 L^4\liminf_{u\downarrow0}\liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
                          U_{L,1}\le c                                     \tag{145}
\]
in (106). This gives the same \(1/(2L)\) for **every** character by (107). A zero lower limit of the left side as \(L\) grows suffices without knowing \(c\). The order is important. These are repetitions in **one** direction. Neither a maximum over labels nor any bound on the short-distance normalization of the Wilson correlations occurs in (145). There is also an improved conclusion for (111) below.

### Two properties of the bounded-energy matrices

**PROVED.** Here are details of the use of the Lorentz law, since a boost applied just to a positive-time OS vector need not preserve its energy cutoff. Denote the spatial generator along a unit vector by \(K\), using the convention of a factor \(e^{i xK}\) on an increment \(x\). A real time increment \(t\) corresponds to a Euclidean increment \(z=-it\). For two letters \(A\) at zero and \(B\) at \((z,x)\), write
\[
 \mathcal F_{A,B}(z,x)=
 \begin{cases}
      A e^{-zH+i xK} B e^{zH-i xK} & \Re z>|\Im x|,\\
      e^{-zH+i xK} B e^{zH-i xK}A & -\Re z>|\Im x|.
 \end{cases}                                                               \tag{146}
\]
All these forms are read with both external energies at most \(E\), denoted by a subscript \(E\) when needed. With the opposite convention for the spatial generators replace the sign of \(K\) throughout. They are bounded and holomorphic on their respective tubes by (95). In what follows the letters are stress components and linear combinations of them. Use the sum of absolute coefficients as the size of a label.

1. **Lorentz covariance on both tubes.** A boost of rapidity \(y\) sends the displacement in (146), for a choice of sign of the boost, to
\[
          (z\cosh y-i x\sinh y,\ x\cosh y+i z\sinh y).
\]
It acts on the external vectors by unitaries taking the energy ceiling \(E\) to at most \(e^{|y|}E\), and on each tensor index by a matrix of size at most \(C e^{|y|}\). In particular the angular variable in \((z,x)=(\rho\cos\theta,\rho\sin\theta)\) changes by \(iy\). The traceless subspace of **labels** spanned by \(\mathcal A\) is preserved. In Euclidean indices the boost matrix is complex orthogonal, by the Wick factors at (19).

Here is a justification at the level of the matrices, using the Wightman assumptions of (19). On \(\mathscr D_\infty\) of (139) smear the point matrices in real time and space by smooth compact tests. They and their formal adjoints act continuously there by (139), and give distributions in the tests. Their ordered vacuum moments are the Wightman moments with the indicated Wick factors. Indeed, for a product insert unit energy projections in all gaps. For strictly ordered imaginary times this is the holomorphic continuation in (95)–(97), hence gives the prescribed continuation by agreement on strictly ordered Euclidean configurations and holomorphy. For the boundary integrate the real time **increments** by parts independently as in (101) against a joint test, extracting the integer frequencies in all gaps. Each gap of index \(b\) then gains \((1+b)^{-N}\) for arbitrary \(N\), against a fixed polynomial in the indices, uniformly as the positive imaginary gaps decrease to zero. The imaginary exponentials have norm at most one. Thus the limit is the stated product of the real-time matrices. The moment statement follows by the given boundary condition.

The real-time word vectors are dense by the argument following (140). Using spatial smears as well gives the same density since spatial mollification converges in the graph seminorms by (139). Covariance of the moments and the adjoint law therefore construct the boost unitaries directly on this space, by transforming the smeared words. They intertwine the joint translations on the total set and hence the joint projections, which proves the energy bound by the cone. They act continuously on \(\mathscr D_\infty\) by that same bound. To see covariance of the smeared field there, the word span is dense also in the graph topology. In fact the heat-word density argument after (140) gives inclusion of every strictly ordered positive-time word in its graph closure. For \(v\in\mathscr D_\infty\), first approximate by \(e^{-\epsilon H}v\) in that topology, then approximate \(v\) in norm by a sum of positive-time words before applying this heat. This proves the claimed density. Thus the field law extends by continuity from the word span. Between finite-energy vectors the field and its translates are continuous matrices in the real coordinates. Removing the real smears gives the point law there. To get the law in (146), first truncate the intermediate spectrum, transforming that projection as well. Pass to the limit using the strict tube inequalities and (95) on either side. A transformed high-energy tail is still a high-energy tail up to the fixed factor \(e^{-|y|}\). This proves the assertion without identifying an energy-bounded vector with a bounded-energy vector in *all* frames.

**PROVED, consequence.** For traceless labels \(A\) of size at most one there are absolute \(C_h,C\), with \(C_h\ge1\), such that
\[
           \|e^{-C_h L H} A e^{-C_h L H}\|\le C U(L).                        \tag{147}
\]
Indeed spatial rotations suffice for all \(J_{3i}\). Apply one fixed nonzero boost along \(i\) to \(J_{3i}\) and use the difference at opposite rapidities to obtain \(J_{33}-J_{ii}\) up to a fixed nonzero coefficient. Spatial rotation then spans the other diagonal differences and the spatial off-diagonals. Use a fixed finite list of these transformations. After conjugating back, the transformed heat generator on the cone is at least \(e^{-|y|}H\) and commutes with \(H\). Choose \(C_h\) at least the largest \(e^{|y|}\) used here. The extra heat on each side is a contraction. All these arguments work first on energy projections, then by the norm bound. This is why we will keep the *radial* spatial cutoff in (98).

2. **A crude continuation across spacelike separation.** For an absolute \(\epsilon>0\) and each real \(r>0\), the two formulas (146) continue to one holomorphic form in
\[
            |z|<\epsilon r,\qquad |x-r|<\epsilon r,
      \qquad \|\mathcal F_{A,B}(z,x)_E\|\le C_r e^{C r E}.                   \tag{148}
\]
The constant \(C_r\) can depend on the short-distance bounds. Take labels of size at most one. The direction defining \(K\) is arbitrary. We will use the **order of growth**, never the size of \(C_r\).

First take real \(x\) within \(r/10\) of \(r\). Take heat-damped word spectators as in (100) at distances greater than \(100r\) in time, with spatial coordinates within the ball of radius \(r\). The same generic tilted time direction as in that proof gives a common continuation to \(|z|<r/6\) for these spectators, since the two central points are separated by at least \(9r/10\) at \(z=0\). On the circle of radius \(a=r/10\), sandwich first by \(e^{-100r H}\) on both sides. Away from \(\Re z=0\), (95) gives a bound \(C_r |\Re z|^{-M}\) on the resulting form for a fixed integer \(M\), using a small fraction of the intervening real time on each matrix. Multiply by \((1+z^2/a^2)^M\). On this circle \(|1+z^2/a^2|=2|\Re z|/a\). Apply the maximum modulus principle between the dense spectator vectors **before** the two heats, using continuity at the two crossing points for the given words. On \(|z|\le a/2\) the extra factor can be divided out at bounded cost. Thus the forms extend by density, with a common operator bound. Removing the two outer heats through the energy projections costs \(e^{200rE}\). This proves the required bound for real \(x\) on this smaller disk. The continuation is continuous in real \(x\) there, for example by Cauchy's formula with the same multiplier on the outer circle and dominated convergence on that circle in each matrix element.

Here is an elementary way to obtain the joint neighborhood. Use \(x=r+(r/10)\cos t\) and the Fourier coefficients in \(t\) of the preceding forms on \(|z|\le a/2\). They are holomorphic in \(z\) and bounded by \(C_r e^{C r E}\). On a disk \(|z-z_0|\le z_0/4\), \(z_0=a/10\), (146) allows \(t\) to move vertically by a small absolute amount, since \(|\Im x|<\Re z/2\) for all those translates. The same kind of bound holds by (95). Moving the Fourier contour up or down gives the extra factor \(e^{-c|n|}\) for coefficient \(n\). Apply the three-circles inequality centered at \(z_0\), with radii \(z_0/4,2z_0,3z_0\), to scalar matrix elements. The outer disk is inside \(|z|<a/2\). The middle bound retains \(e^{-c'|n|}\) with \(c'>0\) absolute. This inequality follows by subtracting the affine interpolation in \(\log |z-z_0|\) of the two boundary log bounds from the log modulus and using the maximum principle. The Fourier series now converges in a uniform strip of \(t\) and \(|z|<z_0\). Invert the cosine locally about \(t=\pi/2\) to get (148), reducing \(\epsilon\) if necessary. On real \(x\) the series gives the original continuous forms by Fourier uniqueness. The identity theorem gives agreement in each overlapping tube. The argument applies in scalar matrix elements with uniform bounds, so all subsequent contour estimates also hold in operator norm. 


### The complex angle estimate

**PROVED.** There are absolute \(D,C\) large and \(\kappa>0\) small with the following property. If \(r\ge DL\) and \(A,B\) are traceless of size at most one, then
\[
   |\Re z|\le 2L,\quad |\Im z|\le\kappa r
       \quad\Longrightarrow\quad
   \|\mathcal F_{A,B}(z,r)_E\|\le C e^{C L E} U(L)^2 .                        \tag{149}
\]
The dependence on \(L\) instead of \(r\) in the exponential matters. We will use \(r/L\) arbitrarily large.

First let \(\rho=d+i b\), \(d\) sufficiently large compared with \(L\) and \(|b|\le L\). Put \(a_0=(2 C_h+2)L\). Consider (146) as a function of \(\theta\) with
\[
      z'=\rho\cos\theta,\qquad x'=\rho\sin\theta,\qquad
      |\Re\theta-\pi/2|\le\delta,\qquad \sin\delta=a_0/d,\quad 0<\delta<\pi/8 .
\]
For **real** angles in this interval (148) centered at \(d\) applies, even in a small open neighborhood of the interval. Its hypotheses hold by taking \(d/L\) sufficiently large. This gives a holomorphic function on the whole vertical strip. Indeed for a fixed imaginary shift \(iy\) use the boost rule to transport this neighborhood, transforming endpoints and labels. These local continuations fit together. Near the left edge the point is strictly inside the first tube, which remains so under each real Lorentz boost. Thus the formulas agree on an open part of the overlap and hence throughout it. One can use overlapping horizontal rectangles of the same small height, extending a little past both edges. The right edge likewise agrees with the second tube by the boost rule. By (148) and the bounds on boosts the growth throughout is at most
\[
                     C_d e^{4|y|}\exp(C d E e^{|y|}) .
\]
This is a bound on the entries for unit endpoints. Neither uniformity of \(C_d\) nor control of \(dE\) is assumed.

On either edge at \(y=0\), \(|\Re z'|=a_0\) and \(|\Im x'|\le L\). Give \(C_h L\) of the internal propagation to each matrix. The remaining propagation is a contraction by the cone. The external multipliers, including those needed to remove the other two heats, cost at most \(e^{C L E}\). Thus (147) and a boost give on the **two entire edges**
\[
                C U(L)^2 e^{4|y|}\exp(C L E e^{|y|}) .
\]
Divide the scalar function by \(\exp(C'(1+L E)\cos(\theta-\pi/2))\), for a sufficiently large numerical \(C'\). The real part of the cosine is \(\cos(\Re\theta-\pi/2)\cosh y\), so the quotient is bounded there by \(C U(L)^2\). For the interior multiply the quotient further by
\(\exp(-\eta\cos(2(\theta-\pi/2)))\), \(\eta>0\). This factor has modulus at most one and the crude growth bound makes the product tend to zero uniformly on the horizontal ends, since \(\cos(2\delta)>0\). Use the maximum modulus principle on finite rectangles and then send \(\eta\downarrow0\). In particular for \(|y|\le1\) throughout this strip the original quantity is at most \(C e^{C L E} U(L)^2\). This includes \(U(L)=0\) by the same argument.

For (149) take
\[
          \rho=\sqrt{r^2+z^2},\qquad \theta=\pi/2-\arctan(z/r),
\]
with branches near \(r, \pi/2\). Then \(z'=z,\ x'=r\). To check the strip, \(\rho/d\) tends to one and \(d/r\) tends to one uniformly as \(\kappa+1/D\) tends to zero. The exact identity \(d b=\Re z\,\Im z\) gives \(|b|\le L\) for small enough \(\kappa\). The real part of \(\arctan(i\Im z/r)\) is zero. Integrate the derivative \(1/(1+w^2)\) along the remaining horizontal segment. It gives \(|\Re(\theta-\pi/2)|\le (1+o(1))\,2L/r\), less than \(\delta\), and \(|\Im\theta|\le1\). Take \(D\) large and \(\kappa\) small once and for all. The identified angle value agrees with (148) at \((z,r)\). In detail one can take \(\kappa\) so small that the path from the real part of \(\theta\) to \(\theta\) stays in the **original** neighborhood (148) centered at \(d\). Both neighborhoods at centers \(d\) and \(r\) agree by the tubes and continuation. This proves (149).

### Paying for all intermediate states

**PROVED.** Put \(s=1/L\) and \(s/2\le E<E'\le s\), \(\Delta=E'-E\). For every positive integer \(N\) we claim that
\[
      B(E)\le C (N/\Delta)^4
                 \left(B(E')^2+e^{-c_0 N}U(L)^2\right)                     \tag{150}
\]
with numerical \(C,c_0>0\). In comparison with (103) this uses the heat norm at **one** time in place of a polynomial envelope all the way up the spectrum.

Use (100) with \(A=D_i(0)\) and the spatial angular density \(L_R\). Choose \(\chi\) radial with a fixed smooth profile. Read \(F_\pm\) between arbitrary vectors of energy at most \(E\). For a large numerical \(K_0\) put
\[
         T=K_0 N/\Delta,\qquad R=2T/\kappa,\qquad h=2L .
\]
Increase \(K_0\) and decrease \(\kappa\) as needed for the margins in (100) and (149). On the rectangle \(|\Re z|\le h,\ |\Im z|\le T\), both continuations have derivative \(G(z)\) and their difference is the constant \(P_E D_j P_E\). To justify this directly for these endpoints, first use the heat-damped word endpoints of (100) with times beyond \(100R\). Extend to all such heat-damped endpoints by density before removing the outer heats on \(P_E\). Indeed the values at \(z=\pm h\) are continuous forms there by (95), and the derivative throughout a neighborhood of the rectangle is continuous there by the heat-damped proof of (148), applied on the side \(R\le r\le 2R\). For this last application one may take the outer heats as large fixed multiples of \(R\) from the beginning, for example \(300R\), and the small spatial ball of radius at most \(R\). The strict time and tilt margins still hold. Integrating the derivative gives convergence of the primitives. The same reasoning gives the statement about their constant difference, or use the averaged jump (99).

The side contraction in \(G(z)\) has coefficient matrix proportional to \(n\otimes gn\), \(n=\mathbf x/|\mathbf x|\), with zero trace. Its size is bounded by an absolute constant, since \(|\nabla\chi(\cdot/R)|\le C/R\) and \(|\mathbf x|\le 2R\). It uses only the labels of (147). Thus
\[
                         \|G(z)\|_E\le C R^3 U(L)^2                         \tag{151}
\]
by (149) and \(LE\le1\). At \(\Re z=\pm h\), respectively, the two branches themselves have norm at most \(C R^4 U(L)^2\), simply by (100), giving \(L\) on each side of the intermediate energy and using the two endpoint ceilings. Here \(L_R\) uses only the \(D_i\)'s. Integrating (151) horizontally from the appropriate edge proves that same bound **throughout** the rectangle for each branch separately.

Set \(p_N(z)=(1+z^2/T^2)^N\), \(Z_N=\int_{-T}^T p_N(it)\,dt\). Integrate the constant difference on the imaginary segment against \(p_N(it)/Z_N\). Move the plus integral to \(h+it\) and the minus integral to \(-h+it\). We record the estimates to make clear why compact time support causes no remaining loss here.

* \(Z_N\ge cT/\sqrt N\), by restricting to \(|t|\le T/(2\sqrt N)\) and using \((1-1/(4N))^N\ge 1-1/4\). The shifted weights have \(L^1\) norm at most \(C Z_N\). In fact on either shifted line the base has modulus at most \(1-t^2/T^2+2h/T+h^2/T^2\), so the power is bounded by \(C\exp(-Nt^2/T^2)\) since \(Nh/T\) is bounded.
* On the two end connectors, \(|p_N|\le(3h/T)^N\). Since \(h/T\le 2/(K_0 N)\), the connector contribution after division by \(Z_N\) is at most \(C e^{-c_0 N}R^4 U(L)^2\), by the bound just proved. We do not drop the connectors or invoke a compactly supported function with an exponential Fourier tail.
* On the two shifted lines, intermediate energies at most \(E'\) cost \(C R^4 B(E')^2\) after integration. All residual real exponentials are bounded by \(e^{h E}\) or by one and the rotations have the cost (98).
* For energies above \(E'\) factor off the heats \(L\) on both sides of that intermediate spectrum. For example the plus branch there is
\[
 P_E e^{LH} S_A(L)\,\mathbf1_{(E',\infty)}(H)
       e^{-itH} S_{L_R}(L) e^{3LH} e^{itH}P_E ,
\]
where \(S_{L_R}(L)\) denotes the integral of the corresponding \(S_{D_\ell}(L)\) with the spatial translations and weights of \(L_R\). The matrix outside the time conjugation costs at most \(e U(L)\), with \(e\) Euler's number. The matrix conjugated between these separated spectra costs \(C R^4 U(L)\) including the \(3L\) endpoint heat removal. In the other branch the separated spectra come in the opposite order.

For the last integral the time conjugation with shifted polynomial weight, divided by \(Z_N\), costs at most \(C e^{-c_0 N}\) in operator norm. First truncate the higher spectrum. Apply the integral inverse of (102) \(N\) times and integrate by parts. Each inverse costs \(1/\Delta\). On all points of either shifted segment Cauchy's formula in disks of radius \(T/32\) bounds the \(j\)-th time derivative of the weight by
\[
                j! (32/T)^j C_2^N .
\]
At the two endpoints the same bound holds with \(2^{-N}\) in place of \(C_2^N\), by factoring \(1+z^2/T^2\) near its root and using \(h/T\le2/K_0\). Thus the integral term costs at most \(C\sqrt N(32 C_2 N/(\Delta T))^N\). The boundary terms cost at most
\[
           \frac{2^{1-N}}{\Delta Z_N}
               \sum_{j=0}^{N-1}(32 N/(\Delta T))^j .
\]
Taking \(K_0\) sufficiently large proves the assertion, uniformly in the truncation. Pass to the limit in matrix elements by strong spectral convergence and bounded integration. This proves (150).

**PROVED, conclusion.** Use \(E_n=s(1+2^{-n})/2\), \(E'=E_n\), \(E=E_{n+1}\) and \(N\) a fixed sufficiently large integer multiple of \(n+1\). With \(b=e^2 U(L)\), \(B(s)\le b\). For a fixed \(A_0>8\) arrange \(e^{-c_0N}\le2^{-2A_0 n}\). Induction as at (104) gives \(B(E_n)\le b\,2^{-A_0 n}\) for all \(n\) when \(b\le c_1 s^4\). Indeed the next bound is \(C s^{-4} b^2 2^{(8-2A_0)n}\) with an absolute constant. Choose \(C c_1\le 2^{-A_0}\). Consequently \(B(s/2)=0\), proving (144) by (105). It is the **exact** vanishing, together with the translation identity, that gives the gap. Taking the inverse power four as an ordinary two-point bound would not give this conclusion.

**PROVED, back to the array.** If (111) holds, take one fixed \(j\ge1\) so large that \(\tau_j^4 b_j\le c\) by (114). This choice now depends only on the numerical constants, since \(v_j\le2^{-2^j}\) and \(\tau_j/r_j=32\). By (115) and (144) the gap is at least \(c_2/L\) for a numerical \(c_2>0\) in all phases. Thus the possible dependence mentioned after (115) is also removed.


## How many exceptional directions the column test allows

**ARGUED.** There is a sharper way to combine the preceding result with simultaneous comparison. A long column can be expensive because of a few very large eigenvalues. Those can be removed, in any amount up to a rank specified below. In contrast to a bound on a trace obtained by keeping only its leading eigenvalue, one needs a **lower** bound for what is left. The coefficient in the comparison before using (144) is one.

### Theorem 17. A lower bound after deleting directions from a Wilson column

**PROVED under the assumptions of Theorem 16.** Keep a fixed positive integer \(L\), and use \(q=\lfloor P/(4L)\rfloor,\ g=P-4qL\) as in (106). Use the equivariant choice and the label \(i J_{31}\) with a real radial smooth probability bump of radius \(u<L/4\). This phase factor makes the slab \(A=A^*\) without changing the column in (106). Choose any at most \(d\) positive eigenvectors to remove, orthonormal, and denote by \(A_{\rm rem}\) the positive part on the rest, set equal to zero on the removed subspace. Allow all negative eigenvalues to be dropped. The new statistic is
\[
             T_d=\big(\operatorname{Tr}(A_{\rm rem}^{\,2q} R^g)
                                                   \big)^{1/(2q)} .         \tag{152}
\]
For instance in an orthonormal eigenbasis with eigenvalues \(\lambda_j\), keep the positive terms of \(\lambda_j^{2q}\langle j,R^g j\rangle\) on the positive spectrum after omitting its \(d\) largest contributions. The choice inside a multiple eigenspace need not diagonalize a spatial translation. One can instead keep the entire negative part, since it only increases (152). When \(d=0\), keeping that part gives (106).

For **any** such deletions with \(d=o(P^3)\) in the ordered limits,
\[
   \boxed{\quad
    \liminf_{u\downarrow0}\liminf_{P\ {\rm refined}}\liminf_{\rm mesh} T_d
               \ \ge\ \sup_\xi e^{-2L m_\xi}\,U_\xi(L) .\quad}               \tag{153}
\]
The subscript on \(U\) records the phase. The same assertion holds cofinally if the rank condition holds there. Thus (145) still works with this new left side and the constant \(c/e\) in place of \(c\), giving the **same** \(1/(2L)\) lower bound on all gaps. Indeed any phase with \(m_\xi<1/(2L)\) violates that bound by (144) and (153). One can even allow a sufficiently small *positive* fraction of \(P^3\) when testing a strict deficit from the right of (153) for a specified phase. That fraction need not be uniform in the phase or the deficit.

**PROVED, a useful version of the rank condition.** Use one list for each initial momentum of (74), **without any energy bins**. Make \(k\) copies of each \(w_j\). In each list keep the \(d\) largest weights with those repetitions, or the whole list if smaller. Let \(D_k(d)\) be the sum retained over all lists divided by \(k\). It is at most \(d/k\), since the maxima of the unrepeated lists sum to at most one. It suffices in (153) that for every sufficiently small fixed \(\eta>0\), \(D_{\max(1,\lfloor\eta P^3\rfloor)}(d)\to0\) on the choice under test. This permits even larger deletions if no small part of each list has much weight. The rank \(d\) here is a **single** rank on the whole output space. No momentum restriction on the vectors deleted from \(A\) is imposed.

### Why the lower bound holds

**PROVED.** We give details because the order of positive index and absolute value would give very different tests. Fix a phase \(\xi_0\) of finite gap \(m_0\) (possibly zero). Suppose along some choice the left side is below a number
\(a_*< e^{-2L m_0} U_{\xi_0}(L)\), with \(a_*>0\). Take \(U_0<U_{\xi_0}(L)\) and \(h_0>m_0\) with \(a_*<U_0 e^{-2Lh_0}\). At first retain a fixed padding \(\delta=a_j>0\), putting \(\ell=L+\delta\). Take \(\delta\) small enough and then \(u\) small enough for the following construction, with a strict margin. All cutoff limits are taken for those fixed choices.

On the continuum take the padded slab \(S\) of the smeared letter \(iJ_{31}\). At \(\xi_0\) its upper spectral edge exceeds \(U_0\). Indeed spatial reflection gives symmetric spectrum and the smeared matrices converge on fixed words to the point matrix at \(L\) as both parameters go to zero, by separated continuity. Use a fixed approximating vector for a strict inequality. Take also a nonzero spectator vector in \((0,h_0)\) in that phase with the differences (129), by the orbit argument after (129). By strictness and continuity there is an open neighborhood on which the two choices are possible with continuous sections as in (130). Take \(0\le f\le1\) continuous, supported there and positive near \(\xi_0\), using the strict readings and a continuous scalar cutoff. Normalize the two sections so that
\[
 \begin{split}
       \langle v,Sv\rangle&=f,\qquad \|v\|^2\le f/U_0,\\
       \|e^{-\ell H}w\|^2&=f,\qquad \|w\|^2\le e^{2\ell h_0} f .
 \end{split}                                                               \tag{154}
\]
The second section, including its preimage in (129), is first cut by a continuous energy function supported inside the indicated interval. For the first one may use an arbitrary word combination with strict reading. Full support gives \(\int f\,d\lambda>0\). In particular the **same** strict bound \(a_*<U_0 e^{-2\ell h_0}\) works with the two vectors evaluated in different phases. At each fixed \(\delta,u\) only a single open neighborhood is needed.

Use the finite torus \(S_P=R^\delta A R^\delta\). Split it into the removed positive part, of rank at most \(d\) after padding, the remaining positive part \(C_+=R^\delta A_{\rm rem} R^\delta\), and minus a positive operator. By (108)
\[
                           \|C_+\|_{P/(2\ell)}\le T_d .                      \tag{155}
\]
No estimate of the removed eigenvalues is required. Their magnitudes can be arbitrary.

Use \(k\) test slabs \(V_x\) of width \(b\) as in (131)–(135), from an approximation of (154), with the central word \(v\) and the differenced remote word \(w\). For a scalar \(t_0>0\) apply the proof of (124) to
\[
      M_{jx,ly}=t_0 r_j^{-b-\ell} r_l^{-b-\ell}
                                (V_x^* S_P V_y)_{jl}
\]
on the initial momentum lists above. To get \(M'\), subtract the term due to \(C_+\). The positive index of \(M'\) is at most \(d\) on each list, since adding a negative operator cannot increase it. The trace error in (124), summed over the lists **before** the factor two, is at most
\[
 t_0 T_d\sum_x\|V_x R^{P/2-b-\ell}\|_{2P/(P-2\ell)}^2 .                      \tag{156}
\]
This follows by Hölder and (155) as in (126), or by positivity and summing the diagonal. By (96) with \(2\tau=\ell\), (131)–(133) and approximation, the limiting averaged sum divided by \(k\) is bounded above by
\[
             \mathcal R(\|v\|^2,\|w\|^2)
                        \le (e^{2\ell h_0}/U_0)\mathcal R(f,f).
\]
In using the first inequality here it is (96)'s interpolation of \(V\) which is needed, with exponent \(1-2\ell/(P-2b)\). It tends to one. The comparison (128) for the squared error of the **untruncated** \(M\) uses \(c'=2b+2\ell\) and \(Q_{xy}=t_0 V_x^* S_P V_y-\delta_{xy}R^{c'}\). All these times are on the fine grids. In (134) the diagonal cost now becomes
\[
                1-2t_0\mathcal R(f,f)+t_0^2\mathcal R(f^2,f^2).
\]
Off the diagonal the same estimate (135) applies because it uses only the **original** slab, never a spectral truncation of a local insertion.

Take a cofinal choice with \(T_d\le a_*\), use \(k=\max(1,\lfloor\eta P^3\rfloor)\), and proceed in the accuracy order at the end of (135). The left side of the error inequality per copy is \(1-D_k(d)\). The off-diagonal error vanishes as \(\eta\downarrow0\) after the word and clustering accuracies are fixed. It follows, using \(0\le\mathcal R(f^2,f^2)\le\mathcal R(f,f)\), that
\[
   2t_0(1-a_* e^{2\ell h_0}/U_0)\mathcal R(f,f)
                                  \ \le\ t_0^2\mathcal R(f,f) .              \tag{157}
\]
Equivalently the discrepancy if this fails is bounded below using \(\mathcal R(f,f)\ge(\int f\,d\lambda)^2\) before taking the accuracy limits. This handles any changes of limiting coupling between approximations. Taking a sufficiently small fixed \(t_0>0\) contradicts (157). This proves (153). It also proves the assertion about a positive fraction for a strict deficit. Fix the accuracy, then a sufficiently small fixed \(\eta\). It is enough that \(d/k\) be below the remaining strictly positive discrepancy. For this statement as \(u\downarrow0\) the above choices may be kept uniform. Choose \(\delta\) first, take \(v\) from a fixed finite set of words before scalar multiplication, and use continuity and (95) on the compact bump region for the normalization and scalar cutoff. More explicitly one can fix (154) at \(u=0\) and allow arbitrarily small errors in its first equality for all sufficiently small \(u\). The limiting separated readings and their cluster estimates for fixed approximants are uniform in that compact set of central positions by the uniform slab bounds and continuity as at (54). The constants in (135) only use the bounded sum of absolute bump weights, small fixed cells and fixed shapes. Equivalently one may use the same small \(\eta\) for each \(u\) after the finite-arity limits at that \(u\). The condition \(d=o(P^3)\) itself needs no uniform choice as \(u\) varies.

**ARGUED.** The top of a column probes a matrix in the reconstructed theory. The rest of a column after deletions must still see a matrix accompanied by a remote excitation. The attenuation \(e^{-2L m_\xi}\) is the price of that extra excitation. This is a place where using the actual volume and the sign of a response together buys something beyond a comparison on each fixed test. It neither bounds the remaining positive sum nor guarantees that a small-rank part accounts for most of an actual column.


## An interval of the spectrum, including finite-volume multiplicity

**ARGUED.** It is possible to avoid estimating the exceptional values **and** the sum after their removal. A high-eigenvalue cutoff may be in the wrong place. Instead ask about an arbitrarily narrow interval strictly inside the positive axis, measured relative to an individual unmarked transfer value. The continuum reason for an interval is Lorentz covariance of a distant excitation, whose energy can vary continuously. The finite-volume part uses the cost of the same Gram matrix in two directions.

### Theorem 18. Essential spectrum in a character

**PROVED under the hypotheses of Theorem 16.** Write \(S=iS_{J_{31}}(L)\), which is Hermitian. The essential spectrum here is the spectrum modulo compact operators. Then
\[
   [-e^{-2Lm_\xi} U_\xi(L),\,e^{-2Lm_\xi} U_\xi(L)]
                        \ \subseteq\ \sigma_{\rm ess}(S).                   \tag{158}
\]
In particular in a gapless phase both the essential and the ordinary spectrum are the full interval \([-U_\xi(L),U_\xi(L)]\). For \(P_+=1-P_\Omega\), the following rate is **exact**, with no factor-of-two uncertainty:
\[
           m_\xi=\lim_{L\to\infty}
                     -\frac1{2L}\log\|P_+ S P_+\| .                         \tag{159}
\]
Use (136) in any open energy window \((m_\xi,m_\xi+\epsilon)\), which meets the spectrum by the orbit argument. Removing the two heats there costs at most \(e^{2L(m_\xi+\epsilon)}\) and the compressed \(D\) has a strictly positive norm, proving one bound. For the other leave a fixed positive time on each side of the field and bound both remaining heats on \(P_+\) by the gap. This proves (159), also for \(m_\xi=0\). The projection in (159) deletes both the vacuum-to-field and field-to-vacuum pieces.

**PROVED, simultaneous version of (158).** On the norm-closed unital star algebra generated by all bounded sandwiched letters, the heats and the spatial translations in one phase, consider the substitutions for a joint spectral point \(p=(p^0,\mathbf p)\) of positive energy,
\[
     S_O(t)\mapsto e^{-2t p^0} S_O(t),\qquad
     e^{-tH}U(\mathbf x)\mapsto
                        e^{-t p^0+i\mathbf x\cdot\mathbf p} e^{-tH}U(\mathbf x),
                                                                            \tag{160}
\]
where \(U(\mathbf x)\) is the spatial translation with the indicated phase, \(t>0\) for a letter and \(t\ge0\) otherwise. These give a well-defined unital star homomorphism \(\Phi_p\) on the algebra, satisfying
\[
               \|\Phi_p(B)\|\le \inf_{K\ {\rm compact}}\|B-K\| .             \tag{161}
\]
In particular for a gapless character **every element of this algebra has essential norm equal to its norm**, by taking positive support points tending to zero. In a gapped character the algebra contains *every* compact operator. Indeed \(e^{-tH}\to P_\Omega\) in norm, and by sandwiching this rank-one operator by words we obtain all rank-one matrices between a dense set of vectors, by the strictly ordered heat-word description after (97).

For (161), first do the substitutions formally on a finite polynomial. Test between two unit vectors and adjoin the same distant centered spectator to them as in (141). Choose the spectator of norm one with joint spectral support in successively smaller neighborhoods of \(p\), possible by definition of support. Approximate all vectors by fixed point words first, centering the spectator. For each monomial the two composite vectors have limiting norms given by the products, and converge weakly to zero as there. Its matrix element has central factor the original matrix element and remote factor
\[
                \langle w,e^{-bH} U(\mathbf y) w\rangle ,
\]
where \(b\) is the sum of all heat durations, including those on both sides of each letter, and \(\mathbf y\) the sum of all spatial shifts. Indeed each sandwiched insertion appends its one point in the central group and moves the entire remaining word forward by its duration. Spatial shifts move the whole remaining word. Reflection and clustering give exactly these two factors. Adjoint letters are the reflected conjugates. This works also with empty products and with only spatial translations, since the endpoints retain positive time margins. Any compact term between the two composite vectors contributes zero in the limit. Now take word approximation errors to zero, then shrink the spectator support. The remote factors tend to the corresponding scalars in (160). This proves (161) on the polynomials for every choice of representation, so the substitutions respect equality and extend by continuity. Multiplication and adjunction hold on the generators and polynomials and pass to the closure.

For a direct spectral argument, choose a unit approximate eigenvector of \(S\) for its positive upper edge \(U_\xi(L)\), using reflection for the sign. Use the preceding clustering construction with the square of \(S-e^{-2L p^0} U_\xi(L)I\). The resulting norm of the residual tends to zero on a sequence of weakly null unit vectors by diagonal choice. This puts \(e^{-2L p^0} U_\xi(L)\) in the essential spectrum. Indeed a left inverse modulo compact operators would give a unit vector tending to zero in norm on applying the inverse to the residual. For every \(p^0>m_\xi\) a support point at that energy exists by boosts of a point below it. Reflection gives the negative values and closedness the endpoints and zero. Equivalently take another diagonal sequence of residuals there. This proves (158).

### Theorem 19. Testing just one interval in a finite Wilson transfer

**PROVED under the same assumptions.** Fix an integer \(L>0\), and use the **original single Hermitian marked slab** \(A\) of Theorem 17, without any deletion or repetition. Denote its eigenvalues by \(\alpha_i\), with multiplicities. For \(a>0,\ 0<\delta<a\) set
\[
 \begin{split}
       n_j(a,\delta)&=\#\{i:\ |\alpha_i/r_j^{2L}-a|<\delta\},\\
       H_{P,N,u}(a,\delta)&=\sum_j w_j
                                 \min(1,n_j(a,\delta)/P^3).
 \end{split}                                                               \tag{162}
\]
Here \(r_j,w_j\) are exactly (29)'s unmarked thermal data. There is **no** matching of eigenvectors of \(A\) with those of \(R\). In unnormalized units each ratio is just an eigenvalue of the unnormalized marked slab divided by \(\lambda_j^{2Lh}\), where \(h=1/\text{mesh spacing}\). The count is finite for each \(j\). The cap at one makes the summation over the thermal population convergent. This is an eigenvalue-counting test with no input momentum labels.

If one character satisfies \(a< e^{-2L m_\xi} U_\xi(L)\), then for **every** \(0<\delta<a\),
\[
               \boxed{\quad
                  \liminf_{u\downarrow0}\liminf_{P\ {\rm refined}}
                    \liminf_{\rm mesh} H_{P,N,u}(a,\delta)>0 .\quad}         \tag{163}
\]
The bound can depend on \(a,\delta,L\) and the theory. In particular a zero lower limit in (163) at **one** interval implies
\[
                       \sup_\xi e^{-2L m_\xi} U_\xi(L)\le a .                \tag{164}
\]
For \(a<c/(eL^4)\) with (144)'s constant, this gives \(m_\xi\ge1/(2L)\) for every phase. One way to avoid knowing the constant is to obtain a zero lower limit at arbitrarily large \(L\) and \(a_L=o(L^{-4})\), with *any* fixed positive width \(\delta_L<a_L\) for each \(L\). There is another way at a single \(L\) below. The test can leave the eigenvalues above the interval completely uncontrolled. It can also leave arbitrarily large counts on a vanishing part of the initial population.

### Proof of (163)

**PROVED.** Suppose the strict inequality holds at \(\xi_0\), put \(\Lambda=U_{\xi_0}(L)>0\) and take \(h_0>m_{\xi_0}\) so that \(\Lambda e^{-2Lh_0}=a\). We use (158)'s two factors, without assuming convergence of any finite-torus eigenvectors.

Choose \(\epsilon>0\) sufficiently small compared to \(\delta\). Use an open neighborhood of \(\xi_0\), the same scalar cutoff \(0\le f\le1\) supported there with \(\int f\,d\lambda>0\), and sections \(v,w\) satisfying
\[
 \begin{gathered}
           \|v_\xi\|^2=\|w_\xi\|^2=f(\xi),\\
   \|(S_\xi-\Lambda)v_\xi\|\le\epsilon \|v_\xi\|,\qquad
   \|\Lambda(e^{-2L H_\xi}-e^{-2Lh_0})w_\xi\|
                                              \le\epsilon \|w_\xi\| .       \tag{165}
 \end{gathered}
\]
Here \(S_\xi=iS_{J_{31},\xi}(L)\) at the point. Indeed take a strict approximate eigenvector at the upper edge and approximate it by a fixed word combination by (95). For \(w\), take a small energy interval about \(h_0\) and use (129), moving slightly in energy if necessary to have nonzero spatial momentum. Normalize as in (130) using the positive norm readings. The inequalities persist in an open set by the continuity of the Gram readings, including the two-point insertion needed for the squared error of \(S_\xi\). Approximate by fixed words as before, keeping the differences on \(w\) exactly. The preimage under the differences only needs to be approximated for the chosen section, which was made with this factor. In any two phases, with \(H'\) the second generator and \(w'\) its section,
\[
     \|(S\otimes e^{-2LH'}-a)v\otimes w'\|
                              \le 2\epsilon\|v\|\,\|w'\| .                   \tag{166}
\]
This follows by adding and subtracting \(\Lambda v\otimes e^{-2LH'}w'\). Using the same two phases on each tensor factor here would be an unjustified restriction for the moving positions.


**PROVED, finite estimate.** Choose a small fixed bin width \(d>0\). For all initial energies \(E_j\in I_l=[ld,(l+1)d)\) use the same output interval
\[
       J_l=\left[(a-\delta/2)e^{-2L(l+1)d},
                              (a+\delta/2)e^{-2Lld}\right].
\]
It contains the closed interval \((a+[-\delta/2,\delta/2])r_j^{2L}\) and is inside the open interval counted in (162). For the latter inclusions take \(e^{2Ld}<(a+\delta)/(a+\delta/2)\) and \(e^{-2Ld}>(a-\delta)/(a-\delta/2)\). Write \(\Pi_l=1_{J_l}(A)\), \(d_l=\operatorname{rank}\Pi_l\). Thus \(d_l\le n_j(a,\delta)\) for every such \(j\).

Use \(k\) test slabs \(V_x\) of width \(b\) and the lists of initial slots at fixed energy bin and momentum of (122). Apply (124) with
\[
   M_{jx,iy}=r_j^{-b}r_i^{-b}(V_x^* V_y)_{ji},\qquad
   M'_{jx,iy}=r_j^{-b}r_i^{-b}(V_x^* \Pi_l V_y)_{ji}
\]
on each such list. \(M'\) is positive of rank at most \(d_l\). The retained weight \(B_k^{\rm mom}\) formed as for (122) with these new ranks satisfies
\[
   B_k^{\rm mom}\le\sum_j w_j\min(1,d_{l(j)}/k)
                        \le\max(1,P^3/k)\,H_{P,N,u}(a,\delta).               \tag{167}
\]
Indeed at most \(d_l\) copies of any one slot can be retained. The difference \(M-M'\) is positive. The total trace error **before** the factor two of (124) therefore equals the sum of the diagonal errors, bounded as follows:
\[
 \begin{split}
   \sum_{j,x}w_j r_j^{-2b}\|(1-\Pi_{l(j)}) V_x e_j\|^2
    &\le \frac4{\delta^2}\sum_x
      \left\|(A V_x-a V_x R^{2L})R^{P/2-b-2L}\right\|_2^2 .                 \tag{168}
 \end{split}
\]
This is the spectral inequality on the complement of \(J_{l(j)}\), where
\(|A-a r_j^{2L}|\ge(\delta/2) r_j^{2L}\). It costs no high power of \(A\) and no inverse norm of a transfer. As usual one can truncate the slot lists and pass to the positive sums. The other term (124) is bounded by (128) with \(c'=2b,\ Q_{xy}=V_x^* V_y-\delta_{xy}R^{2b}\), using momentum equality.

**PROVED, passage to the limits.** Use the same random list of remote positions as in (135), the fixed word approximations of \(v,w\) in (165), and \(k=\max(1,\lfloor\eta P^3\rfloor)\) for \(0<\eta<1\). Place the first word centrally and the second at \(x\), both with time margins. Average the finite inequalities. For (168), the two terms inside the norm have exactly the same total duration \(b+2L\). \(A V_x\) puts the marked slab nearest the reflection plane. Its continuum effect on the first group is the smeared \(S_\xi(u)\), on the second it is the empty duration \(2L\) of heat. The empty slab in \(V_x R^{2L}\) is at the far end, which leaves the two word vectors unchanged. This can also be seen simply by expanding the squared norm into four separated, time-reflected readings and collecting their points at the two spatial centers. Consequently the averaged sum of squared norms on the right per copy, after the cutoff limits at fixed \(u\) and then word approximation, is
\[
         \int \left\|(S_\xi(u)\otimes e^{-2L H_{\xi'}}-a)
                         v_\xi\otimes w_{\xi'}\right\|^2
                                  \,d\mathcal R(\xi,\xi') .                 \tag{169}
\]
Here we use (131)–(133) on a common subsequence with the diagonal terms below. Integration means the pair probability on the continuous coordinates in use. Different subsequences can have different such probabilities.

Uniformly over phases \(\|S_\xi(u)-S_\xi\|\to0\). Indeed leave \(L/2\) of heat on each side of the point field before moving its position and use (95) on this inner sandwich. The two remaining heat and spatial translation factors converge in operator norm by the cone, since \(x e^{-Lx/4}\) is bounded for \(x\ge0\). The bump has mass one and support of radius \(u\). Thus (166) bounds (169) by
\((2\epsilon+o_{u\downarrow0}(1))^2\mathcal R(f,f)\).
Approximating its two vectors in section norm costs arbitrarily little uniformly in the pair probability and in small \(u\), by the same bound on the operators.

The diagonal terms of (128) divided by \(k\) cost at most \(1-\mathcal R(f,f)\) in the limits, by (134) with the ordinary Gram matrix and the norms in (165). The off-diagonal terms per copy cost at most \(C\eta\) by (135). Neither term involves \(A\) or its approximation by a point. To be explicit about lower bounds, choose \(\epsilon\) so that \(32\epsilon^2/\delta^2<1/4\), then keep \(u\) sufficiently small for the coefficient including the norm error and the factor \(8/\delta^2\) to be less than \(1/2\). Put \(b_0=(\int f\,d\lambda)^2>0\). Choose the word errors sufficiently small and the fixed \(t\) of (128) sufficiently large to cost in all less than \(b_0/8\), then take \(\eta\) sufficiently small that \(C\eta<b_0/8\). By (132), \(\mathcal R(f,f)\ge b_0\). The left side \(1-B_k^{\rm mom}\) of (124) per copy is therefore at most \(1-b_0/4\) in any offending limit. Together with (167) this gives a lower bound of \(\eta b_0/8\) on the iterated lower limits for all sufficiently small fixed \(u\). This proves (163). The fixed readings with \(A\) were taken to their limits at each \(u\). There is no comparison of lattice values inside balls shrinking with the mesh.


### Calibration by a two-point reading

**PROVED with the same inputs.** An alternative to knowing (144)'s constant is to put
\[
       v_L(\xi)=\|S_\xi\Omega_\xi\|^2,\qquad
       d_{\min}^2=\min_\xi v_L(\xi),\qquad
       d_{\rm rms}^2=\int v_L\,d\lambda .
\]
These are strictly positive for **each** \(L\). Indeed \(v_L\) is a continuous separated point reading. If it vanished in one phase then the point matrix \(iJ_{31}\) would have zero vacuum column against all finite-energy vectors there, by injectivity of heat on each such subspace. The boost and rotation argument of (147), with invariant vacuum, would give the same for \(X\), contradicting (19) and nontriviality as used in (57). Use compactness. Thus a zero lower limit at **any one** \(0<a<d_{\min}\) in (163) gives
\[
                       m_\xi\ge (2L)^{-1}\log(d_{\min}/a)                    \tag{170}
\]
in every character by (164). Just \(0<a<d_{\rm rms}\) gives the bound with \(d_{\rm rms}\) in **some** character, since a maximum dominates the mean. It also works for an individually specified character with \(d=\sqrt{v_L(\xi)}\) in the test and conclusion. This use of a lower bound on a two-point function leaves its decay at large distance entirely open.

The mean uses two reflected marks at separation \(2L\) on the periodic limit. Even the minimum can be specified by periodic readings. For \(b>\max v_L\),
\[
       d_{\min}^2=b-\lim_{n\to\infty}
                \left(\int(b-v_L)^{2n}\,d\lambda\right)^{1/(2n)} .           \tag{171}
\]
This holds by continuity and full support, bounding each root from above by the maximum of \(b-v_L\), and below by any smaller positive number times a fixed positive mass to the \(1/(2n)\) power. One can take \(b\to\infty\) outside the expression to avoid an upper estimate. The moments here are obtained as in the proof of (58) by first taking the ordinary cutoff limits at fixed numbers and spacings of copies, then sending the spacings between copies to infinity. No finite estimate replacing those limits is asserted.

**ARGUED.** I do not know that a shortage in (163) occurs. In particular, (158) concerns the essential continuum spectrum in one phase. Even if that spectrum has a hole, finite tori could supply many states with negligible overlap with every fixed collection of local words, or a different phase could fill the hole. All the tests in (163)–(171) are used in the stated direction only.


## Jointly counting several intervals on the same starting states

**ARGUED.** There is a further gain from using a common comparison in the sense of S. The starting population can be selected **after** looking at several different transfer spectra. An estimate for an average taken separately for each spectrum would lose this feature. To handle the selection I use two ideas. First a restricted thermal reading has a limiting law dominated by the original phase law, even with several groups of marks moving apart with the period. Second, when the starting population is diffuse, each final state can carry only a small part of it. When it is concentrated, many spatial arrangements force different final states. The two estimates use opposite ends of one matrix. They give arbitrarily high polynomial powers in the interval test.

### Theorem 20. A simultaneous lower bound, including the fraction of the population

**PROVED under the inputs of Theorem 19.** Use the notation of (162). For any fixed integer \(q\ge1\), unrelated to the repetition number in (106), let
\[
            G=\{\xi:a< e^{-2Lq m_\xi} U_\xi(L)\}.
\]
Then
\[
    \boxed{\quad
      \lambda(G)\ \le\
       \lim_{\eta\downarrow0}
        \liminf_{u\downarrow0}\liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
          \sum_{j:n_j(a,\delta)\ge\eta P^{3q/2}} w_j .\quad}                 \tag{172}
\]
For a **finite family** of choices \(L,a,\delta,q\), put the intersection of their sets \(G\) on the left. Require **all** their indicated lower bounds with the same initial \(j\) on the right. This still holds. Use the same unmarked transfer and the same running data. One may use a different bump for each marked slab and send their radii to zero together. The hypothesis for Theorem 19 has the better volume power at \(q=1\) for a statement of strict positivity. Here the coefficient of the phase fraction is one.

One can also use any of the following unmarked tests in this family. Fix a bounded open interval \(I\subset(0,\infty)\) with upper endpoint \(\beta\). Take
\[
         n_j=\#\{i:E_i-E_j\in I\},\qquad G=\{\xi:m_\xi<\beta/q\}.             \tag{173}
\]
The same conclusion holds. There is no bump in this test. The count is over *all* final states. In particular a putative light phase has to pay for each of several widely different energy windows on the **same** part of the starting list. The proof will not require any construction of a particle excitation.

**PROVED, consequences for one marked interval.** For each \(q\), take \(a<c/(eL^4)\), using (144)'s constant. Then \(G\) includes \(\{m_\xi<1/(2Lq)\}\). Thus if on a part of the starting population of limiting weight at least \(p>0\) the count in that interval is bounded by \(O(P^d)\), \(d<3q/2\), along cofinal choices in the indicated order, then
\[
                       \lambda\{m_\xi\ge 1/(2Lq)\}\ge p .                  \tag{174}
\]
For example the cofinal condition can be stated as an iterated upper limit of the weight satisfying \(n_j\le C P^d\) at least \(p\). At \(p=1\) **every character** has this gap, by openness and full support. For any fixed polynomial bound one may take a sufficiently large fixed \(q\). If all the phases are gapless, at one such \(a\) the thermal probability that even one of any fixed finite list of the required counts is at most a prescribed power of \(P\) tends to zero in the ordered limits. For (173) no calibration is needed. The numerical lower bound on the gap in (174) then becomes \(\beta/q\).

**PROVED, using (170) in place of (144).** For example a polynomial count cofinally on weight tending to one gives \(G=\varnothing\) for sufficiently large fixed \(q\) in (172), hence
\[
               m_\xi\ge (2Lq)^{-1}\log\big(\sqrt{v_L(\xi)}/a\big).
\]
Use \(a<d_{\min}\) or \(a<d_{\rm rms}\) as there. The openness just used follows from the continuity of fixed word readings, also for \(S\) and for continuous compact energy cutoffs. Indeed \(U_\xi\) is a supremum of continuous Rayleigh quotients on the neighborhoods where the testing vector has positive norm. A strict upper bound on the positive spectral infimum is witnessed by a nonzero cutoff vector inside the corresponding open positive interval. These give the needed one-sided semicontinuities.

### A law for several moving groups, including selection of the starting slots

**PROVED.** We give the details of the limiting law because large separations comparable to the period are involved. Fix an integer \(B>q\), larger than every \(q\) in use. In each of the three spatial coordinates use the \(B\) intervals
\[
         [lP/B,\,lP/B+P/(2B)),\qquad 0\le l<B .
\]
Choose one independent uniform integer position in each of the \(B\) cubes formed by taking **the same interval index in all three coordinates**. Randomly permute the \(B\) positions uniformly. Write them \(X_1,\ldots,X_B\). Any two are separated by at least \(P/(2B)\) in *each* coordinate, in circle distance. All other constants in the proof may depend on \(B\). Empty groups can be used at any unused positions. The purpose of this geometry is to take \(B\) as large as desired **after** obtaining bounds on limiting laws, and still keep \(B\) fixed on taking the physical limits.

Place fixed groups \(D_i\) of separated words at these positions, as in (131). Initially use small smeared words with fixed positive margins, finite linear combinations and the empty word. Write \(d_i(\xi)\) for their limiting *one-group* expectations. We claim any limiting averaged reading is a positive exchangeable probability law \(\mathcal R_B\) on \(B\) phase coordinates evaluated on \(\prod_i d_i(\xi_i)\), with each marginal \(\lambda\) on the coordinates being tested. Exchangeable means invariant under permutation. The following estimate proves the first essential point, dependence only on those expectations.

Read in the first spatial direction, taking a common integer width \(b\) large enough for all the groups and fixed reflected copies in a given test. For an individual block \(D\), also denoting its normalized transfer by \(D\), choose an integer \(n\) sufficiently large compared with \(B\). Absorb \(t\) units of heat on each side where \(2t+b=P/(2n)\). These intervals fit without overlap. In this direction let \(R\) denote the corresponding normalized unmarked heat. The remaining gaps and (84)'s Hölder inequality bound the entire trace by the product of the \(B\) quantities \(\|R^t D R^t\|_{2n}\). Fix a large integer \(T<t\) and put \(D_T=R^T D R^T,\ z=t-T\). We have
\[
   \|R^t D R^t\|_{2n}
    \le
    \big(\operatorname{Tr}|D_T^*|^{2n}R^{4nz}\big)^{1/(4n)}
    \big(\operatorname{Tr}|D_T|^{2n}R^{4nz}\big)^{1/(4n)} .                   \tag{175}
\]
In fact split the polar decomposition of \(D_T\) with half the modulus on each side and the partial isometry between them. Apply Hölder with exponent \(4n\) for each half, then (108)'s interpolation to \(|D_T|^{1/2}R^z\) and to the adjoint version. This also proves the inequality in the presence of a null space. Each trace on the right has the exact total length \(P\). In the ordered cutoff limits it is a fixed reading with \(2n\) alternating blocks, with gaps \(2T\) inside the list. On sending \(T\to\infty\) it becomes \(\int |d|^{2n}d\lambda\) by the vacuum projection in this direction, as in (58). The adjoint orientation has the same limit. The single-block traces are invariant under the transverse translations of the block. Consequently the limiting multilinear form is bounded in modulus by
\[
                            \prod_{i=1}^B\|d_i\|_{L^{2n}(\lambda)} .          \tag{176}
\]
In particular each input can be replaced by its phase expectation, with a continuous extension in the uniform norm. Marginals follow by translation. Positivity on products of nonnegative functions follows as in (132). Approximate each by the expectation of \((\Theta W_i)W_i\) using late positive times and approximation of its square root. The full reading is then a reflected norm. The uniform closure used here contains products by fixed-position spatial clustering followed by approximation, as at (54). The partition of unity construction after (133), now with \(B\) factors, gives the asserted probability law. In particular the proof does not assume equality in (176) or independence of its arguments.


Now go back to ordinary time. Let \(0\le\chi_j\le1\) be a selection of initial slots, constant on each eigenspace of \(R\). It can depend arbitrarily on the whole list of tests, \(P\) and the mesh. In our applications the selectors use only eigenvalues and the thermal probabilities. For a combined cylinder with time slab \(V\) of width \(b'\), average over the positions the expression
\[
                         \sum_j \chi_j w_j r_j^{-b'} V_{jj}.                 \tag{177}
\]
The width here is an integer chosen for this cylinder. Enlarging it or translating all the groups in time by a common integer amount has no effect, by the individual diagonal elements of the empty transfer factors. Common spatial translations have no effect by invariance of the selection. In particular inserting a marked slab at the first position amounts to unitary conjugation of that slab, with the same counts as at zero.

Pass to common subsequences as in (131). The limiting expression is an exchangeable **subprobability** \(\mathcal R_B^\chi\le\mathcal R_B\) evaluated on the same functions \(d_i\). Here is a proof. The Cauchy–Schwarz bound on (177) uses the square root of \(\sum\chi_j w_j\) and the square root of the ordinary averaged reflected norm with all weights. Translate the whole cylinder late in time by any fixed integer \(T'\) before using this bound, with the empty length next to the reflection. By the result just proved for the reflected groups, then \(T'\to\infty\), the latter factor becomes
\[
                    \bigg(\int\prod_{i=1}^B |d_i(\xi_i)|^2
                                             \,d\mathcal R_B\bigg)^{1/2}.
\]
Thus the expression depends only on the \(d_i\) and extends as above. Positivity on products follows by the same reflected representatives, since on a combined pair \(V^*V\) each selected diagonal element is nonnegative. This applies also to the complement \(1-\chi\), proving domination. All the one-coordinate marginals of \(\mathcal R_B^\chi\) equal a common \(\nu_\chi\le\lambda\) of total mass \(\lim\sum_j\chi_j w_j\). For disjoint selections their marginals sum to at most \(\lambda\), by taking the common subsequence. This argument does not assume that any individual finite-volume eigenstate converges to a vacuum phase.

All statements about measures can be read on the compact image of the phase coordinates in use, as after (133). For precision, the subsequences need only cover countably many tests. Start with the finite lists and the countable approximations used in the proof below. Include their reflected and shifted readings at each fixed integer, the graded approximations to products, and polynomials and uniform approximations with rational real and imaginary coefficients. Repeat these inclusions countably often. For the selections used below the numbers in (177) are bounded by the ordinary reflected readings, so the extraction works equally for them. This implements the argument even without assuming a countable family of fields separating the entire phase space. Estimates for an open set can use a finite union of neighborhoods defined by such coordinates, as in (130).

For a continuous \(0\le f\le1\) in this closed algebra and \(r=q+1\le B\), it follows that
\[
       \left(\int f\,d\nu_\chi\right)^r
                 \le \int\prod_{i=1}^r f(\xi_i)\,d\mathcal R_B^\chi
                       + \binom r2/B .                                     \tag{178}
\]
Indeed take the \(r\)-th moment of the mean of \(f\) on all \(B\) coordinates. Jensen gives the left lower bound, adjoining missing probability at value zero. Terms with distinct indices have the indicated joint integral. Repeated indices cost at most the displayed union bound. This is the reason to use an arbitrarily large *fixed* number of positions even to test just two or three of them.

### Two prices for the same projected columns

**PROVED.** For a marked test, keep the bins and \(\Pi_l\) of (167). Take \(r=q+1\) of the above positions, the first for a central word, the others for \(q\) spectator words with differences (129). The slab \(V\) of these \(r\) groups has some fixed width \(b'\). Choose the central placement of \(A\) at \(X_1\). Use \(\Pi_l\) at this placement too. All three objects may depend on the positions, while the **ranks** are translation invariant. Let \(\chi\) select only slots with
\[
                             n_j<\eta P^{3q/2}.
\]
The following estimate holds uniformly for small \(u\), with \(C\) depending on the fixed words, \(B\), the window and the bin width:
\[
        \mathbb E_X\sum_j\chi_j w_j r_j^{-2b'}
                  \|\Pi_{l(j)} V e_j\|^2\ \le\ C\eta .                      \tag{179}
\]
The expectation \(\mathbb E_X\) is just the positional average, separate from the Wilson integral. All inequalities hold for sufficiently large periods and fine meshes. It suffices to consider bins containing selected slots, so their ranks are less than \(\eta P^{3q/2}\).

First fix the permutation and the central position. Index the remaining \(q\) independent uniform positions by \(Y\), omitting the unused positions, and let \(M\) be the number of choices. Form the Gram matrix of the \(M\) Hilbert–Schmidt vectors
\[
                                 V_Y R^{P/2-b'} .
\]
Its norm is at most \(C M P^{-3q}\). Here this is a simple version of (87)–(88). In a given coordinate each of the \(q\) spectator words in one tuple is separated from all the others in both tuples and both central words by at least \(P/(2B)-O(1)\), **except** for its partner in the same box in the other tuple. Use the fourth differences in this coordinate, retaining them when the partner distance is large. The argument by simultaneous discs in (88) bounds the entry by \(C\prod_i(1+d_i)^{-4}\), where \(d_i\) is the circle distance of that pair in this coordinate, capped at \(P/(4B)\). For small distances expand the differences and enlarge the constant. The temporal margins keep the two copies separated when the locations agree. Taking the geometric mean over the three coordinates gives exponent \(4/3>1\) on each of \(3q\) independent distances on averaging the other tuple. Each factor has average \(O_B(1/P)\). Thus all absolute row and column sums have the asserted bound. This argument uses (84) for the fixed words, choosing the test bumps inside small cells as in (85), which is possible in all the section approximations by density and separated continuity. Integer translates preserve those margins.

In particular, for **every** initial \(j\) and every unit output vector \(v\) fixed at the chosen central position, this gives
\[
        \mathbb E_Y\, w_j r_j^{-2b'}
                     |\langle v,V_Y e_j\rangle|^2 \le C P^{-3q}.
\]
Indeed test the matrix of Hilbert–Schmidt columns against the unit matrix \(v e_j^*\). For slots with \(w_j\ge P^{-3q/2}\) there are at most \(P^{3q/2}\) choices of \(j\), and for each of them fewer than \(\eta P^{3q/2}\) orthonormal vectors in the output projection if selected. This proves (179) on those slots.

For \(w_j<P^{-3q/2}\) instead use \(\|V_Y\|_{\rm op}\le C\) from (84) and the fixed word shape. In each bin the sum of squared projected norms before applying weights is at most \(C^2\operatorname{rank}\Pi_l\), by summing first on an output basis. For \(E_*=(3q/2)(\log P)/P\) the sum over bins of the maximal weights \(w_j r_j^{-2b'}\) for these slots is at most
\[
         \sum_{l\ge0} e^{-(P-2b')\max(ld,E_*)}
                           \le C' P^{-3q/2} .                                \tag{180}
\]
In fact \(E_*<d\) eventually, the first term has this bound and the rest are geometric. This proves (179) on the remaining slots. All the estimates are independent of the central position. In this argument summing one price on all slots, without the switch at \(P^{-3q/2}\), would not give the claimed power.


### From the two prices to (172)

**PROVED.** Fix one \(\xi_0\in G\), put \(\Lambda=U_{\xi_0}(L)\) and choose \(h_0>m_{\xi_0}\) with \(\Lambda e^{-2Lq h_0}=a\). Use (165) on a neighborhood with \(f=1\) on a smaller neighborhood of \(\xi_0\), taking \(\epsilon\) so small that \((q+1)\epsilon<\delta/8\). Write \(Z=v_{\xi_1}\otimes w_{\xi_2}\otimes\cdots\otimes w_{\xi_r}\). Telescoping with the scalar \(\Lambda\) at the first position and contractions at all other positions gives
\[
   \left\|\left(S_{\xi_1}(u)\otimes
                  \bigotimes_{i=2}^r e^{-2L H_{\xi_i}}-a\right) Z\right\|
               \le (\delta/4)\|Z\|,\qquad \|Z\|^2=\prod_{i=1}^r f(\xi_i) .   \tag{181}
\]
This is uniform for sufficiently small \(u\), by the norm convergence after (169). The tensor notation describes the independent *actions* on vectors of specified phases. The phases are distributed by \(\mathcal R_B^\chi\) and may be correlated.

Approximate these sections by the fixed words used in (179), retaining all the differences on the remote positions. The selected version of the sum in (179) with the projection replaced by the identity tends, up to the word approximation, to the integral of \(\|Z\|^2\) against \(\mathcal R_B^\chi\), by (177) with the reflected pair. On subtracting (179) the selected version of (168) bounds what remains. Its squared error, again by (177) applied to each expanded term, tends up to approximation to the integral of the **squared** left norm in (181). All these readings use the same selection at the outside arc. As in (169), the empty \(R^{2L}\) on the right of \(V\) leaves each group unchanged. The marked time interval on the left acts by its one mark on the central word and by heat on every other word. In particular, the bound is relative to the very same integral of \(\|Z\|^2\) as on the left. We get
\[
            \frac34\int\prod_{i=1}^r f(\xi_i)\,d\mathcal R_B^\chi
                                  \le C\eta+\epsilon' .                     \tag{182}
\]
Here \(\epsilon'>0\) can be chosen arbitrarily before fixing the word approximations. Indeed the effect of approximating finitely many vectors is uniform over the phases by their uniform norm bounds, (95) and the contraction of the heats. The price \(C\) can then depend on the approximation. There is no uniform bound needed on \(C\) as \(\epsilon'\) tends to zero.

The unmarked version (173) follows by the same proof. More precisely choose \(h_0>m_{\xi_0}\) so \(qh_0\) is interior to \(I\), take \(L=1,\ A=R^2,\ a=e^{-2qh_0}\), and use a sufficiently narrow positive \(\delta<a\) so that
\[
                       |e^{-2x}-a|<\delta\quad\Longrightarrow\quad x\in I.
\]
The marked count with this replacement of \(A\) is bounded by the count in (173). For the central vector use \(\sqrt{f(\xi)}\,\Omega_\xi\), with \(\Lambda=1\), using the section approximation of (54). All other choices are as above. There is no need for the whole interval \(I\) to be centered at \(qh_0\). Thus the proof works locally at every phase in (173)'s set.

Finally, for each requirement choose finitely many of these neighborhoods whose smaller neighborhoods cover its \(G\) up to an arbitrarily small error in \(\lambda\). This uses regularity and compactness as in (130). Use a disjoint selection \(\chi\) for each requirement by assigning each initial slot failing one or more requirements to the **first** it fails. This depends only on its unmarked energy at the given cutoffs. Apply (178) and (182) to each neighborhood and the selection for its requirement. The selected marginal has arbitrarily small mass on the smaller neighborhoods, since \(f=1\) there. Explicitly, for the finite collection first take \(B\) large enough to make \((\binom r2/B)^{1/r}\) sufficiently small, then take \(\epsilon'\) sufficiently small and choose the words, then \(\eta\) sufficiently small for all the resulting \(C\)'s. These choices work for all small fixed \(u\), by the uniform bound in (181). For each such \(u\) the joint extraction is performed at that \(u\), with the additional ordinary readings needed in (177) and (182). Thus on the covered part of the intersection of the \(G\)'s the **sum** of the selected marginals is arbitrarily small. Outside that part it is at most \(\lambda\). Its total mass is the limiting fraction of slots failing at least one requirement. This proves (172), including the order of all its limits, by applying the argument to any cofinal violation. No common coupling across different \(B\), \(u\) or approximation choices is required.

**ARGUED.** In S the single law is built to survive several readings, and in E a remote supply allows a separating experiment. The useful operations here were to let the failing intervals select subsets of a **common** law, and to turn a one-coordinate scarcity into a many-coordinate scarcity using (178). The replacement for fresh arithmetic inputs is the proved comparison (175)–(178) from heat and reflection positivity. This distinction matters. A conjecture that arbitrary distant Gibbs samples in a moving box are independent would have made this a much shorter argument. It would also have inserted unproved information about the phase structure.


## A spin-two test that ignores every scalar contribution and every massless pole

**ARGUED.** A's null profiles and B's changes of cover suggest trying something quite different from another arrangement of the same heat weights. Can one **annihilate** an entire possible nuisance in the stress spectrum while retaining the exact identity that makes the test conclusive? A time-only filter cannot do this. A tensor differential operator can. There is a further gain. One can choose a polynomial *after* seeing the mass distribution, just as an auxiliary height test can depend on the adversary. Its coefficients have to be paid for on the other part of the comparison. This leads to a bound on how concentrated the spin-two spectrum can be.

### Theorem 21. A different current with the same translation charge

**PROVED.** Work in a nontrivial character with the hypotheses of (19), allowing separated derivatives as in (105). The October assumptions give these derivatives. Write \(d=4\), \(\Delta=\sum_a\partial_a^2\) in Euclidean coordinates, \(\tau=\sum_a J_{aa}\). The following is a **derived tensor**, with no change in the physical stress convention:
\[
 \begin{split}
     W_{ac}&=\Delta J_{ac}
                +\frac{1}{d-1}(\partial_a\partial_c-\delta_{ac}\Delta)\tau,\\
     K_{bc}(x)&=\tfrac12|x|^2\delta_{bc}-x_b x_c,\qquad
                                Y=W_{11}-W_{22}.                            \tag{183}
 \end{split}
\]
Here \(W\) is a local field, unrelated to earlier uses of \(W\) for a word or a partition sum. It is symmetric, conserved and traceless. For fixed other insertions write \(\Phi_b(J)=-\int (\partial_a\chi) J_{ab}\) inside their reading, summing repeated indices. As usual require the compact cutoff \(\chi\) to be constant in neighborhoods of all those insertions. Then
\[
             \boxed{\quad
             -\int(\partial_a\chi)K_{bc} W_{ac}=(d-2)\Phi_b(J).\quad}        \tag{184}
\]
The origin of \(K\) is arbitrary. The polynomial vector in each row is a special conformal vector field, up to sign and normalization. There is **no assumption of conformal symmetry**.

The positive-energy vacuum measure of \(W\) lives entirely on **timelike** momenta, in the sense of zero measure on the null cone. On the timelike part it sees just the spin-two part of the stress. Define \(\mu_Y\) as in (18) with \(Y\) in place of \(X\). Then
\[
                              m\le\mu_Y\le 2m .                             \tag{185}
\]
More is true. The same inequality holds with \(Y\) replaced by \(p(\Delta)Y\) for *every* real polynomial with \(p(0)=1\). Thus for every \(b>2m\) the vacuum measure of \(Y\) at \(0<E<b\) cannot be carried by finitely many invariant masses. This gives infinitely many distinct **strictly positive** invariant masses arbitrarily close to zero if \(m=0\), and a finite accumulation point in \([m,2m]\) if \(0<m<\infty\). An atom in the mass variable here can be a whole hyperboloid in energy and momentum. We make no claim of particle poles, isolation or absolute continuity.

### Proof of the current identity

**PROVED.** Suppress the fixed word in a separated reading and its expectation. All differentiations of \(J\) in (183) are in its own coordinate \(x\). Symmetry, the equation \(\partial_a J_{ac}=0\) and tracing give the three stated tensor properties directly. In the part of (184) with \(\Delta J\), move the Laplacian to the smooth coefficient. Its derivatives are supported away from the word. We have
\[
    \Delta K_{bc}=(d-2)\delta_{bc},\quad
    (\partial_a K_{bc}) J_{ac}=-x_b\tau,\quad
    (\partial_a\partial_e K_{bc}) J_{ac}=-\delta_{be}\tau .
\]
The latter two are contractions of derivatives of \(K\) alone. For example
\(\partial_a K_{bc}=x_a\delta_{bc}-\delta_{ab}x_c-x_b\delta_{ac}\), and the first two terms cancel by symmetry. Thus the part in question is
\[
 \begin{split}
  (d-2)\Phi_b(J)
     &-\int [2(\partial_e K_{bc})\partial_a\partial_e\chi
                               +K_{bc}\partial_a\Delta\chi]J_{ac}\\
   &=(d-2)\Phi_b(J)-\int(2\partial_b\chi+x_b\Delta\chi)\tau ,
 \end{split}
\]
after moving the \(a\)-derivative in the two remaining terms and using conservation. The scalar part gives precisely the opposite extra integral. Indeed
\[
  (\partial_a\partial_c-\delta_{ac}\Delta)(K_{bc}\partial_a\chi)
                 =-(d-1)(2\partial_b\chi+x_b\Delta\chi).
\]
To check this last equality the third derivatives cancel. Use \(\partial_c K_{bc}=-d x_b\) and \(\Delta K_{ba}=(d-2)\delta_{ba}\) on the first derivatives of \(\chi\). On its second derivatives the contraction of \(\partial_a K_{bc}\) with its Hessian is \(-x_b\Delta\chi\), leaving \((-d+1)x_b\Delta\chi\) after the three terms. This proves (184). The only integrations by parts have compact coefficients with support away from the points. No contact term, choice of a primitive at a point, or product of distributions on a diagonal occurs.

Now replace \(J\) by \(p(\Delta)J\). In \(\Phi_b\), a term of positive Laplacian order \(j\) just replaces the window by \(\Delta^j\chi\), which is supported away from all points. Its contribution is zero by conservation. Thus the right of (184) is unchanged, and the left uses \(p(\Delta)W\). This checks the normalization for **every** polynomial in the assertion.

### Why only positive invariant mass of spin two remains

**PROVED.** Use the positive matrix of contravariant Minkowski component measures as at (64), with time index written \(t\) and metric \((+---)\). In these signs the Wick version of \(\tau\) is \(T^{tt}-\sum_j T^{jj}\), \(j\) spatial. On a vacuum column the Euclidean Laplacian multiplies by
\[
                               s=E^2-|\mathbf p|^2 .
\]
At a rest momentum of positive mass the time row of \(T\) is zero by conservation. The only entries of \(W\) there, after undoing the Wick signs, are \(s\) times
\[
                           T^{ij}-\delta_{ij}\sum_k T^{kk}/3 .
\]
This is the symmetric traceless spatial tensor, the spin-two representation of spatial rotations. The calculation is an identity on tensor values satisfying the conservation constraint. Thus it applies pointwise to the ranges of the matrix densities after bringing each timelike momentum to rest, without assuming any measure on a single rest momentum. In particular any scalar part is killed at *every* positive mass. The tensor and its derivatives have the required covariance because differentiation of covariant distributions transforms the derivative indices by the same tensor law with the Wick factors. Equivalently on timelike momenta the multiplier is \(s T^{ab}+(p^a p^b-g^{ab}s)\tau/3\) in Minkowski notation, \(g\) the indicated metric.

The null case requires an argument, since \(p^a p^b\tau\) need not be zero by an algebraic contraction at \(s=0\). Restrict the mixed measures of \(T^{ab}\) against \(\tau\) to \(E>0,\ s=0\), writing them as \(M^{ab}\), and put
\[
        \nu=M^{tt}-\sum_j M^{jj},\quad
        A(u)=\int e^{-uE}dM^{tt},\quad V(u)=\int e^{-uE}d\nu,\qquad u>0.
\]
Thus \(\nu\) is a positive trace-field measure. The restricted measures are covariant under boosts, since the set being restricted to is invariant. They obey \(\sum_j p_j\,dM^{tj}=E\,dM^{tt}\). Apply the boost differentiation in (64) to the \(tj\) entry and \(e^{-uE}\), in direction \(j\), and sum. The variation of that entry is \(M^{tt}+M^{jj}\), and the exponential contributes \(-u p_j\). This yields
\[
                            0=4A(u)-V(u)+uA'(u).
\]
Apply it instead to \(M^{tt}\) with weight \((p_j/E)e^{-uE}\). The variation of the entry is \(2 M^{tj}\). Since \(\sum_j (p_j/E)^2=1\) on this set, summing now gives
\[
                            0=4A(u)+uA'(u).
\]
The differentiations are justified by the bounded velocity ratios, the exponential majorant from (64) and matrix-measure Cauchy–Schwarz, including at arbitrarily small positive energy. Thus \(V(u)=0\). Positivity kills the trace-field vacuum column on the null set. Both parts of \(W\) therefore vanish there. The ordinary vacuum expectation also vanishes, by differentiation. A spectral gap test based on this tensor can ignore **all** massless-pole contributions, including any scalar improvement in the original stress.

### Recovering the full edge

**PROVED.** Run (20)–(25) with \(p(\Delta)W\) and its spatial difference. For clarity, the component support argument uses just covariance and conservation of this new tensor, with the same Wick factors. The transverse and original time orderings give (21) and the same polynomial strip bound since a *fixed* finite number of derivatives just increases the order of the tempered distributions. Thus (23) holds for every component appearing on the left of (184). The extra factor \(K\) costs at most a fixed power of \(1+L+|\mathbf x|\). The exponential in the tail of (21) absorbs this power also in the remote cutoff terms of (24)–(25). Use (184) instead of (17) on the slab window, and divide by \(d-2\). This now estimates exactly the **same** simultaneous translation derivative of an arbitrary left-hand word. The last positive Laplace argument in (25) is unchanged, giving (185) and its polynomial form. All of this applies also to the periodic infima as in (26), by full support and continuity for the differentiated labels.

If the indicated part of the measure were carried by finitely many positive masses \(m_i\), take \(p(s)=\prod_i(1-s/m_i^2)\), including the empty product. By the null result this kills the entire positive vacuum column of the difference below \(b\). This contradicts (185). For \(m>0\), all invariant masses in the positive measure are at least \(m\), since a timelike support momentum can be boosted to rest in the joint spectrum. The massless case at \(m>0\) is likewise excluded by boosts to arbitrarily small energies. Taking \(b\downarrow2m\) now gives the assertions about accumulation.

**ARGUED.** A statement about the spectrum of a single tensor could have failed by missing a scalar particle, a hidden sector, or a massless representation. The proof used a new local current to implement the full translation on the original words, without having to create those states by the test. A massless-pole-only explanation for the low end of this derived signal is ruled out by the two different boost identities. This is appreciably stronger than an inference from the sign of a stress two-point function alone.


## Paying for every coefficient in the annihilating test

**ARGUED.** The last polynomial could have been very badly conditioned. A polynomial changing with the separation is more like the auxiliary test in the arithmetic papers. In this problem its degree costs some of the analyticity width, and its coefficients cost part of the exponential gain on the other side of a contour. Both costs can be paid at once. This gives a quantitative version with an elementary logarithmic size in place of an arithmetic height.

### Theorem 22. A polynomial lower bound in the sense of a norm on polynomials

**PROVED under Theorem 21's hypotheses.** Write \(\sigma_Y\) for the positive vacuum measure in (20) of \(Y\) without the padding or time difference. For a fixed physical \(b>0\), let \(\nu_b\) be its restriction to \(0<E<b\), pushed forward by
\[
                            u=(E^2-|\mathbf p|^2)/b^2 .
\]
This is a finite positive measure on \([0,1]\), with no atom at zero. A sharp energy endpoint may be used here. For \(n=1,2,\ldots\) define
\[
 \mathcal C_b(n)=
      \inf_{\substack{P(0)=1,\ \deg P\le n\\\sum |P_j|\le e^n}}
                      \int |P(u)|^2\,d\nu_b(u),\qquad
                         P(u)=\sum_j P_j u^j ,                              \tag{186}
\]
using real polynomials. For each \(0<r<1/2\) there is a **numerical** \(D_r>0\) such that
\[
       \boxed{\quad m<rb\quad\Longrightarrow\quad
                       \mathcal C_b(n)> e^{-D_r n}
                                \quad\text{for all sufficiently large }n .\quad} \tag{187}
\]
The starting index may depend on the theory, phase, \(b,r\) and the units of the measure. The exponent need only depend on \(r\). In particular superexponential smallness on **any** subsequence implies \(m\ge b/2\). Existence of such smallness at some \(b>0\) is equivalent to a gap, since the measure below the gap is zero. For a fixed \(b\) it is enough to beat the one indicated exponential for a specified lower bound \(rb\). Formula (187) is a bound *for all the polynomials at once*. It also holds with \(\inf_\xi m_\xi\) and the **periodic** measure in place of the individual ones, increasing \(D_r\) if needed.

### The estimate with growing degree

**PROVED.** Suppose for a sequence \(n\to\infty\) there are admissible \(P=P_n\) with integral at most \(e^{-D n}\). A minimum exists by finite-dimensional compactness. In (184) use
\[
                        W_n=P_n(\Delta/b^2) W .
\]
Its charge is unchanged. Choose numbers
\[
                     2r<\gamma<\gamma'<1 .
\]
On \(0<E\le\gamma' b\) the vacuum measures of **all** components of \(W_n\) have total mass at most \(C_{\gamma'} e^{-D n}\), in the fixed normalizations. Indeed repeat the argument below (20) with finitely many rotations and boosts so small that this band is sent inside \(0<E<b\). The invariant \(u\) is unchanged. Control squared norms of the finite linear combinations by the sum with a fixed constant, using the bounded velocity ratios when solving the conservation equation. These are estimates on the matrix measures, so no pointwise choices of bases are required. On the rest of the cone use
\[
       |P_n(u)|\le e^n \max(1,u)^n \le e^n (1+E/b)^{2n}.                    \tag{188}
\]

Take the two words of (21) at times shifted by \(\pm L\), now
\[
                              L=K n/b ,
\]
where \(K>0\) will be a sufficiently large number depending only on \(r\) and the choices below. Use \(0<\epsilon<1/10\) small and \(B>10\) large, both fixed before \(K\). Here \(B\) is a number, independent of the words. We will use the same square-root comparison on the smaller strip of half-width \(D_L=(1-\epsilon)L\), inside the circle of radius \(BL\). The following estimates are valid for all the components, with an extra factor polynomial in \(1+L\) suppressed in each. Powers and multiplicative constants in that factor may depend on the fixed words and other fixed data, including \(b\).

* In the strip inside the circle, the bound is \(e^n\) times that polynomial. To check it without a derivative estimate of order \(2n\) with a fixed short-distance constant, use the original tempered distribution for the **fixed** label \(W\) and the two words in the time ordering before inserting \(P_n\). The multiplier in the two adjacent increments is \(P_n\) of the invariant square of their momentum difference divided by \(b^2\). On the product cone this argument has absolute value at most \(C(E_-+E_+)^2/b^2\), where \(E_\pm\) are the two adjacent energies. The same bound with \(E_-+E_++O(1/L)\) holds within distance \(O(1/L)\) of the cone. There is a spare real damping of at least \(\epsilon L/2\) on each of these increments for large \(L\). On the neighborhood used in the proof of (19), bound the polynomial and each of its *fixed finite number* of derivatives for the distribution seminorm by
\[
          e^n\,C_b(1+n)^k
              \left(1+C_0\,(E_-+E_++O(1/L))/b\right)^{2n}.
\]
  Here energies on the right can be taken at a nearest cone point, and \(C_0\) is numerical. This bound follows by differentiating the powers of one quadratic form. Each fixed differentiation costs powers of \(n\) and the fixed inverse scale, and the remaining factors have total degree at most \(2n\). Since \(\log(1+x)\le x\), the last large factor is absorbed by the spare damping, leaving at least a fixed positive amount for the remaining seminorms, once \(K\) is large in terms of \(\epsilon\). The \(O(1/L)\) displacement costs a bounded factor. The cutoff derivatives and the plane waves cost only powers as before. Thus no constant of order \((2n)!\) on unit balls has entered.
* In the transverse half-planes at \(2\epsilon L\le|\Re z|\le BL\) the bound is
\[
                   e^{-D n/2}+ e^{\,n-\gamma b|\Re z|}                     \tag{189}
\]
  times a polynomial. Indeed the low band uses the small vacuum masses just proved and the contraction of heat. At \(E\ge\gamma' b\) use (188). For \(x=|\Re z|\ge2\epsilon L\), by increasing \(K\), one has
\[
        2n\log(1+E/b)+C_{\rm pad} E
                          \le x(E-\gamma b),\qquad E\ge\gamma' b ,
\]
  for all sufficiently large \(n\). Here \(C_{\rm pad}\) pays for a fixed time before and after reserving one unit of damping. This follows from \(E-\gamma b\ge(1-\gamma/\gamma') E\). The remaining norm with fixed damping is finite. The endpoint word bound used in (21) does not involve \(P_n\). Thus (189) holds without restricting \(\Im z\) beyond what is needed for the contour.

The transverse analytic domain itself still starts at a fixed real part. Use only the transverse parts beyond \(2\epsilon L\) in the maximum principle, so the growing degree has already been paid for there. Fix \(D\) large enough that \(D n/2\ge\gamma b B L\). Multiply the holomorphic reading by \(\exp(\gamma b\sqrt{z^2+D_L^2})\). On the inward horizontal and vertical edges its modulus is bounded by a polynomial times
\[
                  \exp\big(n+C\gamma b\sqrt\epsilon\,L\big) .
\]
Indeed at the ends \(|x|\le2\epsilon L,\ |y|=D_L\) the modulus of the root is \(O(\sqrt\epsilon\,L)\), and on the vertical edges the real part decreases with \(|y|\), as checked for (22). On the outer arcs the real part is at most \(|\Re z|+L/B\) by the same product identity there. The first term in (189) is small enough on this whole circle. The maximum principle consequently gives, at real positions \(|\mathbf x|\le 5L\) on the middle section \(|x_3|\le1\), the upper bound
\[
        \exp\left\{-bL
          \left[\gamma(1-\epsilon)-1/K-C\gamma\sqrt\epsilon-\gamma/B\right]
                                                        +o(L)\right\}.     \tag{190}
\]
Choose \(\epsilon\) small, \(B\) large, then \(K\) large for the previous absorptions and for the bracket to be strictly above \(2r\). Finally choose \(D\) as specified. All these choices, including an absolute constant in the root estimate, can be made in terms of \(r\) alone.


There is an important modification of the Ward step. **Keep the outer cutoff finite.** In (25) take \(\chi=\eta(x_3)\kappa(x/L)\), where the smooth radial \(\kappa\) equals one on the ball of radius four and vanishes outside radius five. In the term involving \(\eta'\) use (190). On the outer annulus read radially, with a plane beyond all the word projections at distance \(L+O(1)\) from the origin, leaving fixed padding. The remaining distance for the inserted field is at least \(3L-O(1)\), so (189)'s proof gives a bound by a polynomial times \(e^{-Dn/2}+e^{n-3\gamma b L}\). The reflected word norms have polynomial bounds by the fixed minimum separations. The area or volume factors and \(K_{bc}\) in (184) cost only powers of \(L\). There is no use of a positive lower bound on the energies contributing the first term of (189). That small error need not be integrable to spatial infinity.

Thus (184) gives a bound \(e^{-\zeta b L+o(L)}\) on the translation derivative in (25), with \(\zeta>2r\). The tested words are fixed while \(n\) increases. The same positive spectral restriction and totality argument as for (25) implies \(m\ge\zeta b/2\). This proves (187).

For the periodic statement the required measure really is the average of the individual measures. One way to see it is to use the reflected two-point function with a fixed extra time padding and all spatial translations. The finite measures are determined uniquely by polynomials in \(e^{-E}\) and Fourier testing in space, as at (53). More explicitly, integrate spatial characters against the Fourier transform of a compactly supported smooth test, using the finite mass and Fourier inversion. Approximate a continuous function of \(e^{-E}\) by polynomials. These continuous tests give measurability and equality of the averaged and periodic measures, also on Borel sets by monotone approximation. Remove the fixed padding on the bounded energy interval in question. If the periodic (186) is at most \(e^{-2D n}\) on a subsequence, use its same polynomials in every phase. The probability of a phase cost greater than \(e^{-D n}\) is at most \(e^{-D n}\). By summability almost every phase meets the preceding test eventually on that subsequence. Hence \(m_\xi\ge rb\) almost everywhere. The open set \(m_\xi<rb\) must be empty. This proves the periodic version.

### What the bound excludes

**PROVED.** In a gapped character take any \(b>2m\). In the variable \(u\) the support of \(\nu_b\) lies in \([a,1]\) for \(a=(m/b)^2>0\). Let \(h_k\) be the minimum of the squared \(L^2(\nu_b)\) norm over monic polynomials of degree \(k\). Then, for some \(C>0\),
\[
       h_k\ge e^{-C k}\quad(k\text{ sufficiently large}),\qquad
       \det\left[\int u^{i+j}d\nu_b\right]_{0\le i,j\le k}
                                       \ge e^{-C'(1+k)^2}.                 \tag{191}
\]
The constant in the first estimate can depend on \(b/m\) alone. If \(b\) is a fixed multiple of \(m\), the second also has that dependence alone on a sufficiently late tail, after enlarging it. Indeed the support is infinite by Theorem 21. The monic minimizer exists by positive definiteness of the Gram matrix. All its roots are real in \([a,1]\), since projecting an outside root onto that segment decreases pointwise distance everywhere except possible endpoints of equality, and one can use conjugate pairs. A polynomial with finitely many zeros cannot mask this strict decrease on the whole infinite support. Its constant coefficient has absolute value at least \(a^k\), and after division by that coefficient the sum of absolute coefficients is at most \((1+1/a)^k\). Use (187) with \(m/b<r<1/2\) and \(n=\lceil k(1+\log(1+1/a))\rceil\). This proves the first estimate. Triangular orthogonalization gives the determinant as \(\prod_{i=0}^k h_i\), proving the second, with all small indices absorbed as stated.

In particular this compact support has **positive logarithmic capacity**. Here is a direct version of the assertion. On \(k+1\) variables the integral of the squared Vandermonde against the product measure equals \((k+1)!\) times the determinant in (191), by expanding the two alternating sums. Thus for some choices of \(u_i\) in the support the mean of \(\log(1/|u_i-u_j|)\) over distinct indices is bounded independently of \(k\). The factor from the total mass raised to \(k+1\) has logarithm only linear in \(k\). Take a weak limit of the empirical probabilities on \([a,1]\). For each fixed \(M\) the kernel \(\min(M,\log(1/|u-v|))\), with value \(M\) on the diagonal, is continuous and nonnegative. Its product integral at the limit has the same upper bound, since the added diagonal terms cost \(M/(k+1)\). Increase \(M\) to infinity by monotone convergence. The limiting probability has finite logarithmic energy, which is the asserted positivity of capacity. In particular the closed support cannot be countable, since a probability on a countable set has an atom. This argument does **not** require absolute continuity of the original measure, and does not prove it.

**PROVED, the other regime.** When \(m=0\) one cannot divide by \(a^k\) in that proof. There is nevertheless a cost for removing exceptional masses. For instance suppose in \(0<E<b\) all positive invariant masses are carried by a decreasing sequence \(M_i\downarrow0\). Put \(u_i=(M_i/b)^2\). At each large \(k\) use
\[
            P(u)=\prod_{i\le k}(1-u/u_i),\qquad
            n_k=\left\lceil k+\sum_{i\le k}\log(1+1/u_i)\right\rceil .
\]
The degree and coefficient cost fit (186). On the remaining spectrum \(|P|\le1\). Consequently for each fixed \(0<r<1/2\)
\[
                      \nu_b([0,u_{k+1}])>e^{-D_r n_k}                       \tag{192}
\]
eventually. More generally one may use the actual squared residual of **any** such polynomial when the support is only close to a listed set. A bound for just the number of listed masses, with no price for how near they are to zero, would not justify the strip estimate. Neither (191) nor an assumed formula for particle levels was used in (192).

**ARGUED.** These are tests on the original translation stress through its derivatives. The rest-frame reduction discards even a possibly dominant spin-zero signal. The price \(\sum\log(1+1/u_i)\) is real and is charged once for the entire comparison. It is the size of an actual polynomial multiplying a tempered distribution. This is where the arithmetic auxiliary-test strategy gives a useful question and a calculable answer. I do not know a Yang–Mills estimate making (186) sufficiently small.


## Optimizing the representative of the charge

**ARGUED.** There is also a way to make a **positive** test like (144) less dependent on the operator chosen to represent the charge. This answers a question suggested by A's search for inexpensive changes having prescribed effect on a small number of constraints. How far can the stress be changed, at no cost to the charge, to make one heat-sandwiched norm small? With no degree bound and no coefficient bound on the changes, the exponential rate of the optimum below is **exactly the full mass**. The proof is different from (187). It is essential here that the estimate on a complex angle used only a growth *order*, so each change of the current may have its own, arbitrarily large, short-distance constant.

### Theorem 23. An absolute estimate uniform over derivative changes of any finite order

**PROVED under Theorem 16's assumptions.** In a phase with finite \(m\ge0\) consider all
\[
         \widehat J_{ab}=p(\Delta)J_{ab}
                   +(\partial_a\partial_b-\delta_{ab}\Delta)O ,             \tag{193}
\]
where \(p\) is a real polynomial with \(p(0)=1\). The optional \(O\) is any real scalar field in the common system with the assumptions of (95) and the covariant continuation there, including finite sums and Laplacian derivatives of such fields. Zero suffices. These are auxiliary currents. We do not assert they have the original ultraviolet normalization. Put
\[
       S=i e^{-LH}\widehat J_{31}(0)e^{-LH},\quad
       U=\|S\|,\qquad Y_+=\|P_+ S P_+\|,\qquad P_+=1-P_\Omega .
\]
These quantities depend on the choice (193) and on \(L>0\). With a numerical \(c_*>0\),
\[
             \boxed{\qquad
              U\ge Y_+\ge c_*\,L^{-4}(1+mL)^{-4}\exp(-2mL).
                          \qquad}                                         \tag{194}
\]
In particular, with the infimum at each \(L\) taken separately,
\[
            \boxed{\qquad
            m=\lim_{L\to\infty}-\frac1{2L}
                      \log \inf_{\widehat J}Y_+(L,\widehat J).\qquad}        \tag{195}
\]
The optimizing sequence may have arbitrarily rapidly increasing degree. The conclusion holds if \(S\) ranges over the operator norm closure of the stated family at each \(L\), or if one uses any subfamily containing the unmodified \(J\). Uniformity in (194) is stronger than taking an infimum of the fixed-field rates (159), which would not justify (195).

### Why the charge and the constants survive

**PROVED.** Translation costs of the polynomial terms were checked at (184). For a rotation about the tested point, write the flux with \(\partial_a(\chi G_b)\) where \(G\) is an infinitesimal skew linear rotation about that point. Its derivative on the affine factor contracts to zero with every symmetric tensor here. For a positive power of the Laplacian one may therefore replace \(\chi G_b\) by \(\Delta^j(\chi G_b)\), supported off the word because \(G_b\) is affine. More explicitly one first symmetrizes \(\partial_a(\chi G_b)\) in \(a,b\), which gives a test supported off the points, and then integrates by parts. Conservation makes the result zero. For the scalar term in (193) use the identity
\[
                 (\partial_a\partial_b-\delta_{ab}\Delta)
                       [(\partial_a\chi)G_b]=0
\]
for a constant or infinitesimal rotation \(G\). In fact one can replace the argument by \(\partial_a(\chi G_b)\) after symmetrization, and the divergence of this scalar differential operator vanishes identically. Thus both fluxes are unchanged for every spectator label. The spin action on the new tested label is the tensor action, since the Laplacian commutes with rotations and the Hessian transforms tensorially. The derivative labels and spin law used here are at `YM/Euclid/Differential` 55–72, 118–140 and `YM/Euclid/Stress` 35–42, 83–97 at the October pin. Alternatively differentiate the translated angular identity in the center, keeping the rotation about a fixed origin by adding the constant translation there. The orbital derivative commutes with the Laplacian, and the two extra Hessian indices rotate by the product rule.

Every fixed (193) has a finite polynomial energy bound by (95)–(97), with exponent and constant allowed to increase. All the laws used in (136), (146)–(149) are consequently available to this tensor. In particular (136) uses the common translation law on the *original* generating fields. In (148) the polynomial exponent in the regularizing factor on the circle can depend on (193). The geometric radii do not. The bound there can have an arbitrarily large prefactor depending on the field and the radius. The exponential growth in the imaginary angle still has order bounded by \(\exp(C_{d,E}\exp |y|)\) times \(e^{4|y|}\), with \(d\) here the real part of the complex radius. The tensor transformation has two indices, regardless of derivative order. Thus the proof of (149), which discards that prefactor before doing the flux estimate, gives the **same numerical constants**. In particular (144) applies to \(U\) with no change. The proof of (158) applies also, so
\[
                             U\le e^{2Lm}Y_+ .                              \tag{196}
\]
Indeed removing the vacuum row and column is a finite-rank change, and the essential norm dominates the endpoint in (158).

### Keeping the sharp exponent after removing the vacuum

**PROVED.** When \(mL<1/2\), (144) and (196) suffice for (194). Suppose then \(mL\ge1/2\). Write
\[
   a_0=\min(m,1/L),\qquad s=m+a_0,\qquad K=1+Ls,\qquad
   B_+(E)=\max_{i=0,1,2}\|P_{(0,E]}\widehat J_{3i}(0)P_{(0,E]}\| .
\]
Here \(a_0\ge1/(2L)\). For \(m+a_0/2\le E<E'\le s\) write \(d'=E'-E\), so \(Ld'\le1,\ d'\le m\). We claim
\[
 B_+(E)\le C(N/d')^4
                \left[B_+(E')^2+e^{-c_0 N+C K}Y_+^2\right]                  \tag{197}
\]
for positive integers \(N\), increasing a fixed numerical minimum on \(N\) if needed. The crucial point is that the factor \(e^{C K}\) does **not** multiply \(B_+(E')^2\).

Use the rectangle of (150) with \(T=K_0 N/d'\), \(R=2T/\kappa,\ h=2L\), \(K_0\) sufficiently large. Compress the endpoints to \((0,E]\). All margins still hold by \(Ld'\le1\). In (151) the side bound now costs at most \(C R^3 e^{C K}U^2\) by (149). At the two vertical edges of the rectangle the corresponding branches have norm at most \(C R^4 e^{C K}U^2\) by the same factorization as in (150), retaining the endpoint exponentials. Hence both continued branches throughout the rectangle have that last bound. Replace \(U\) by \(Y_+\) here at cost \(e^{4Lm}\) for the square, absorbed into \(e^{C K}\).

Subtract from each branch its entire term with intermediate energies in \([0,E']\) **before** moving the contour. This subtraction is bounded on the same rectangle by \(C R^4 e^{C K}Y_+^2\) as well. Indeed unpad both matrices on \([0,s]\) at cost at most \(e^{2Ls}U\) per matrix, allow \(C R^4\) for the spatial integral, and bound the real exponentials on \(|\Re z|\le2L\) by \(e^{C Ls}\). On the two end connectors of the subtracted branches the weight of (150) is at most \((3h/T)^N\) with \(h/T\le2/(K_0 N)\). On the shifted vertical lines only the spectrum above \(E'\) remains. Use the same two heats on that spectrum, and the integral estimate after (151) with distance \(d'\). The external factors cost at most \(e^{C Ls}\). Thus the sum of all these terms is bounded by the second contribution of (197).

The subtracted parts themselves are integrated on the **original imaginary segment**, with the nonnegative probability weight \(p_N(it)/Z_N\) of (150). The intermediate energies in \((0,E']\) give the first contribution to (197), by unitarity and (98). The remaining intermediate vacuum has distance at least \(m\ge d'\) from the external spectra. Apply the same inverse in (102) and \(N\) integrations by parts on this segment. The polynomial and its first \(N-1\) derivatives vanish at both endpoints. The derivative estimate from (150) gives at most \(C\sqrt N(32 C_2 N/(d'T))^N\), exponentially small for this \(K_0\). Unpadding the two vacuum matrix elements and using (196) costs at most \(C e^{C K}Y_+^2\), with the same spatial factor. This proves (197). Had the low positive part been bounded on the shifted lines too, there would have been an additional loss exponential in \(Lm\) at *every step*.


Set \(E_n=m+a_0(1+2^{-n})/2\). Use \(E'=E_n,\ E=E_{n+1}\) and \(N=\lceil C_1(K+n)\rceil\) for \(C_1\) numerical and large. Put \(b_0=e^{2Ls}Y_+\), so \(B_+(E_0)\le b_0\). For any one fixed \(A>8\) we may ensure \(e^{-c_0N+CK}\le2^{-2An}\). Then if
\[
                               b_0\le c\,a_0^4 K^{-4}
\]
for a sufficiently small numerical \(c>0\), induction in (197) gives \(B_+(E_n)\le b_0 2^{-An}\). Explicitly \(d'=a_0 2^{-n-2}\), and \(K+n\le K(1+n)\), so the next bound is at most \(C'K^4 a_0^{-4} b_0^2\,2^{(8-2A)n}\). Take \(C'c\le2^{-A}\). Thus \(B_+(m+a_0/2)=0\). The positive open energy interval \((m,m+a_0/2)\) meets the spectrum by the orbit argument. This contradicts (136). We conclude that \(Y_+>c a_0^4 K^{-4}e^{-2Ls}\). Since \(L a_0\le1\) and \(K\le2(1+Lm)\), this proves (194).

For the upper bound on the infimum in (195), use just the original tensor and for \(L\ge1\) retain one unit of heat on each side, paying for the rest on \(P_+\) by \(e^{-2m(L-1)}\). This and (194) squeeze the rate. Both norm inequalities pass to the norm closure.

### Smooth signed profiles with no shrinking-support limit

**PROVED.** In particular one can use **any** real, smooth, compactly supported radial profile \(f\) in the open four-ball of radius \(L\), with \(\int f=1\), for the same marked insertion at the middle of the slab of width \(2L\). The condition is on its integral, with no constraint on its sign or \(L^1\) norm. The resulting matrix \(S_f\) belongs to the closure in Theorem 23. For a real displacement \(y\) relative to the center, insert at \(zy\), with \(z\) complex. The two adjacent tubes are valid whenever
\[
            |\Re z|\,|y_3|+|\Im z|\,|\mathbf y|<L .
\]
In particular the matrix is holomorphic and bounded uniformly for \(y\) in the chosen support on a disk of radius strictly greater than one, by Cauchy–Schwarz in the two real coordinates and (95) with a positive margin. Taylor expand in \(z\) at zero and integrate termwise through \(z=1\) in operator norm. Odd terms vanish. The even differential operator of order \(2k\) is the multiple of \(\Delta^k\) obtained by integrating \((y\cdot\partial)^{2k}/(2k)!\) against \(f\). Indeed its polynomial on a real vector \(v\) is rotation invariant and homogeneous, hence a multiple of \(|v|^{2k}\). The constant term is the unmodified insertion. This proves the closure assertion. In the same way one can add radially smeared scalar terms from (193), with no normalization of their profile.

The improved bound (144) for the **full** norm holds also for these profiles, reducing its numerical threshold by a factor of two if needed to take limits. In (163) and (172) replace \(U_\xi(L)\) by \(\|S_{f,\xi}\|\) and take the actual fixed profile on the lattice, omitting the outer limit \(u\to0\). The slab is Hermitian by the signed reflection, and the spectrum at continuum level is symmetric under spatial reflection. Each group has bounded total bump coefficients for this fixed test, with a fixed positive time margin. To see the required uniform bounds with a larger support, expand one bump at a time into the individual anchors for (84), as in (131). In each such choice the central marks in a squared error still have the strict time margin separating them from adjacent words and from one another. The averaged errors in (169), (181) now use exactly \(S_{f,\xi}\). The norm approximation by a point is unnecessary. For (145) one can use (96)–(108) with fixed \(f\) and the same margin. Thus even a **single fixed signed smoothing** of the Wilson stress is permitted, in particular in (174) with a smaller fixed numerical \(c\). A point limit of a high-order derivative on the meshes is unnecessary.

**PROVED, why cancellation has limits.** For **any nonzero** real radial profile \(f\) with this support, even of zero integral, the stress column \(S_{f,\xi}\Omega_\xi\) is nonzero in every nontrivial phase. On a vacuum leg the multiplier just computed is the entire function
\[
                         F_f(s)=\int f(y)e^{\sqrt s\,y_3}\,d^4y              \tag{198}
\]
of the squared invariant mass \(s\). Only even powers of the square root occur. This follows either from the rotation-invariant Taylor polynomials or from the padded spectral integral. If the vacuum vector vanished, then the positive spectral measure of \(J_{31}\) would be carried by the zeros of \(F_f\), by the strictly positive remaining heat factors. The sign or direction of the displacement in this calculation is immaterial. The same holds for every component needed for the positive-mass spin-two part, by spatial rotations, boosts which preserve \(s\), and conservation as in the proof of (147) and (65). More explicitly, on an invariant open set of masses where \(F_f\ne0\), zero of the mixed component gives zero of every \(T^{tj}\), then of \(T^{tt}\) by conservation on \(E>0\), and of \(T^{tt}+T^{jj}\) by opposite boosts. Spatial rotations finish the matrix. Thus \(Y\) would have mass support there only at zeros too. Theorem 21 forces infinitely many such zeros in a bounded mass interval. Hence \(F_f\) vanishes identically. At \(s=-k^2\) this is the ordinary Fourier transform of \(f\) at \(k e_3\), and rotation invariance and Fourier uniqueness give \(f=0\), a contradiction. This proves the assertion. In particular there is a sharp difference between preserving the *charge* for free and producing a null vector on the *vacuum*.

**PROVED, dual formulation.** There is a single bounded real linear functional on the Hermitian matrices on \(P_+\mathcal H\), with norm at most \(c_*^{-1}L^4(1+mL)^4 e^{2Lm}\), taking value \(\int f\) on \(P_+ S_f P_+\) for **all** these real radial tests, and zero on all the scalar improvements. This follows from (194) and homogeneity on linear combinations, then real Hahn–Banach extension. It also takes value \(p(0)\) on the corresponding polynomial tensors before closure. For \(m=0\) it may be taken zero on the compact operators. Indeed (161) with momenta tending to zero gives equality of essential and ordinary norms for the full operators, also on their closed real span. Compression changes only a finite-rank term. So one can define and extend the functional on the quotient first. This is a common bounded test, with no claim of positivity, countable additivity as a measure on eigenvectors, or realization by one physical state.


### Optimizing after seeing each finite spectrum

**PROVED.** Fix a positive integer \(L\). First choose a finite linearly independent list of real smooth radial test functions \(f_i\) compactly supported in the open ball of radius \(L\), with at least one nonzero integral. Use the single marked slabs \(A_i\) with those tests, \(iJ_{31}\) as before (the \(i\) on \(J\) is the imaginary unit). For \(A(c)=\sum_i c_i A_i\), \(f(c)=\sum_i c_i f_i\), consider either
\[
      V(A)=\|A\|_{P/(2L)}\qquad\text{or}\qquad
      V(A)=\big(\operatorname{Tr}[(A^*A)^q R^g]\big)^{1/(2q)}
                             \quad\text{as in (106)} .
\]
The first gives a convex minimization using the singular values of one slab. The second uses one ordinary column and works also when \(4L\) does not divide the period. Then
\[
   \liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
         \inf_{\int f(c)=1} V(A(c))
           \ \ge\ \inf_{\int f(c)=1}\ \sup_\xi\|S_{f(c),\xi}\| .              \tag{199}
\]
The search on the left is over **all real coefficients**, not a fixed box. The optimizing vector may depend on the two cutoffs.

Here is why the coefficient freedom is safe. Preserve an extra padding \(\delta=a_j>0\) as in (108). The Schatten norm of \(R^\delta A R^\delta\) with exponent \(P/(2L+2\delta)\) is bounded by \(V(A)\), by (108) or by direct Hölder. Hence
\[
      \|(R^\delta A R^\delta)R^{P/2-2L-2\delta}\|_2^2\le V(A)^2 .
\]
The left side is an ordinary reflected reading. As a quadratic form on the coefficient space it converges entrywise in the ordered limits to
\[
                      \int\|e^{-\delta H_\xi} S_{f(c),\xi}
                                                    \Omega_\xi\|^2\,d\lambda .
\]
This form is positive definite by (198), linear independence and injectivity of the heat. Its minimum on the unit sphere is positive. Thus every sequence of near minimizers with bounded cost has bounded coefficients along any cofinal sequence preserving these fixed readings. Pass to a convergent subsequence. Use (96) with the extra padding as in the proof of (107), first on fixed word combinations, then on each character. Every fixed quadratic form on the left of (96) converges also for the moving coefficients, by finite expansion. The upper bound on the right uses \(V(A)\) itself. Let the extra padding tend to zero on the limiting word readings. This gives (199) by the ordinary cofinal violation argument, choosing a countable sequence of paddings. If the lower limit is infinite nothing has to be shown.

It follows for instance that a left side at most \(c/(2L^4)\), with \(c\) from (144), implies all gaps at least \(1/(2L)\). One may increase the finite dictionary arbitrarily **before** the limits, or take an infimum of the resulting left sides. This is a test at one physical spacing with no prescribed support radius tending to zero. It admits cancellations between signed spatial and temporal displacements. No independent choices of coefficient vectors are made in different phases.

### Letting even the profile vary with the cutoffs

**PROVED, a version with explicit controls on the tests.** There is a useful enlargement of the admissible finite searches. Choose a fixed closed ball \(K\) of radius \(\rho<L\) centered at the middle, and allow arbitrary finite **real signed weights** \(\omega\) on its mesh anchors. Include all quadrature factors in those weights. Use their linear combination \(A_\omega\) of single point slabs. Require total mass one. The following two hypotheses concern only the chosen weights, not the Yang–Mills correlations.

1. For fixed finite \(M,k\) and a fixed bounded open neighborhood of \(K\), the inequality
\[
                   |\omega(\phi)|\le M\max_{|\alpha|\le k}
                                             \|\partial^\alpha\phi\|_\infty \tag{200}
\]
   holds on smooth tests there. A bounded sum of the absolute weights suffices with \(k=0\). Fixed orders of differences are also possible.
2. Every subsequential distributional limit is rotation invariant in all four coordinates. For instance require the differences on each fixed polynomial and its orthogonal transforms to tend to zero, for a countable dense set of the transformations. To see sufficiency, Taylor polynomials of plane waves converge with all derivatives through order \(k\) on the bounded neighborhood. Thus a limit has invariant Fourier transform, and testing by Fourier inversion on smooth compact functions gives invariance. Equivalently one can impose convergence of the corresponding differences on a smooth dense family of tests directly.

Then for either \(V\) in (199), if the ordered lower limit of \(V(A_\omega)\) is at most \(c/(2L^4)\), **all** phases have gap at least \(1/(2L)\). The same conclusion holds on cofinal choices satisfying the hypotheses. The degree and the number of nonzero weights on the raw grid need not be bounded. Here \(k\) in (200), the distributional order tested, stays fixed. If taking ordered lower limits, the rotation condition need only hold on joint cofinal sequences chosen to preserve the necessary fixed readings and the asserted small costs.

**Proof.** On an offending cofinal sequence take a subsequential distributional limit \(\omega_0\), using (200) on a countable dense list and extension by its bound. One may restrict to a smaller closed neighborhood in the given open set using a smooth cutoff equal to one near \(K\). Compact support is preserved. Fix \(\delta=a_j>0\) small. Take a real nonnegative radial smooth probability density \(\varphi\) supported inside the ball of radius \(\delta/2\). Average the padded slab over the mesh displacements \(y\) with weights \(a_N^4\varphi(y)\), divided by their sum, where \(a_N\) is the mesh length. Use conjugation by the spatial translation and left and right powers
\[
                     R^{\delta+y_3}\ A_\omega\ R^{\delta-y_3}
\]
with the sign chosen to displace the marks by \(y_3\). These powers are actual nonnegative integer counts of layers in the normalized notation. The resulting operator is a marked slab of width \(2L+2\delta\), smeared by the discrete convolution. Its Schatten norm of exponent \(P/(2L+2\delta)\) is at most \(V(A_\omega)\) for large periods. Indeed for the second \(V\) first reserve \(\delta/2\) of padding on each side in (108), then use Hölder on the remaining nonnegative lengths. For the first \(V\) use Hölder directly, and use the triangle inequality in this Schatten norm for the average. This argument does not treat temporal translation as unitary.

At mesh anchors the new weights are exactly the mesh volume times the values of
\[
                           x\longmapsto\omega(\varphi(x-\cdot))
\]
divided by the same Riemann normalization tending to one. These functions converge uniformly, even with any fixed finite number of derivatives, to \(f_0=\omega_0*\varphi\), by (200) and compactness of the family of translated tests on the fixed compact support. They have a common compact support inside the expanded slab. Thus all the new **fixed-arity** tests in (96) can use \(f_0\) on taking limits. To justify replacement by the uniform limit, expand the marked readings into individual anchors. With the strict margins they have a common bound by the fixed-arity version of (84), and the sum of absolute errors is at most a constant times the uniform error. Use the same argument to approximate the possible \(f_0\)'s by a countable dictionary of fixed smooth tests when choosing the cofinal sequence. This step needs no convergence theorem for the unsmoothed, moving point weights. The argument of (96) now bounds each \(\|S_{f_0,\xi}(L+\delta)\|\) by the cost limit. The convolution is radial, has mass one, and has support inside the ball of radius \(L+\delta\). Take \(\delta\) small enough that \((L+\delta)^4 c/(2L^4)<c\). The closure form of (144), with a strict margin, gives \(m_\xi\ge1/(2(L+\delta))\). Use a sequence of such \(\delta\downarrow0\). This proves the claim.

**ARGUED.** The padding in this proof is a concrete substitute for a restoration step. Measures on a changing grid cannot simply be regarded as fixed smooth continuum tests. The Schwinger estimates are used *after* smoothing, and the price of smoothing is paid in unused heat on the two sides. A very high-order coalescence of signed weights with no control such as (200) is still outside this result. I have not found a family passing (199) or its extension on the actual Wilson tori.


## Can the spin-two part be tested by a power bound alone?

**ARGUED.** Simply putting \(W\) in (144) is invalid. The charge in (184) translates a field. It does not rotate its label. A small matrix of a derivative need not imply a small matrix of the field on a spectral band, because the two endpoint energies or momenta can agree. But \(W\) is itself two derivatives of another field. The comparison below prices a narrow neighborhood of **zero transfer** by this second fact, and the rest by its translation identity. The result needs no ansatz for a low-energy spectral density.

### Theorem 24. A product inequality and a test with just the derived matrix

**PROVED under the assumptions of Theorem 23.** Use any \(\widehat J\) in (193), its Euclidean traceless part \(\widehat J^\circ\) and its tensor \(\widehat W\) from (183). For simplicity omit hats in the proof. The scalar improvement disappears from \(\widehat W\), by direct substitution, so \(\widehat W=p(\Delta)W\) for the original \(W\). Set
\[
       j=L^4\max_{a,b}\|S_{\widehat J^\circ_{ab}}(L)\|,\qquad
       w=L^6\max_{a,b}\|S_{\widehat W_{ab}}(L)\| ,
\]
with \(j_+,w_+\) the same quantities after compressing to the positive-energy space on both legs. There are positive numerical constants \(c,c'\) such that
\[
 \begin{split}
     jw\le c\quad &\Longrightarrow\quad m\ge 1/(2L),\\
       j_+ w_+ &\ge c'\,(1+mL)^{-10}e^{-4mL}.                               \tag{201}
 \end{split}
\]
In both lines one may instead use **only** the \(31\) component of each tensor, changing the first lower bound on \(m\) to \(1/(2C_h L)\) by (147). For the second line with just these components one obtains directly the version with \(mL\) replaced by \(C_h mL\) on the right and adjusted constants. The stated exact rate below uses all components.

For the original fixed stress, a sufficient condition for a gap in the character is therefore
\[
                  \liminf_{L\to\infty} L^{10}\|S_{W_{31}}(L)\|=0 .           \tag{202}
\]
Indeed the norm of the other factor before multiplying by \(L^4\) is bounded for \(L\ge1\) by (95). The same condition on a uniform upper bound over phases gives a common gap, by the uniformity in (95). No unknown constant enters this version of the test. The full norms and the compressed ones serve different purposes. In particular, (201) gives the further rate formulas
\[
     m=\lim_{L\to\infty}-\frac1{4L}\log\inf_{\widehat J} j_+w_+
       =\lim_{L\to\infty}-\frac1{2L}\log w_+(L,J) ,                          \tag{203}
\]
where the last \(J\) is fixed. To see this, use the upper bounds \(C L^4 e^{-2mL}\) and \(C L^6 e^{-2mL}\) on the unmodified pair of compressed norms by keeping one unit of heat at \(L\ge1\), then (201). In particular even though \(W\) has zero ordinary translation flux, a full matrix of its positive-energy transitions sees the exact edge.

### How to use the new charge on energy windows

**PROVED.** In (99) take the tested letter \(A\) to be any one of the \(W\) components and use
\[
       Q_R(z)=\frac1{d-2}
             \int\chi(\mathbf x/R)
                   \sum_c K_{bc}(\mathbf x,z) W_{3c}(\mathbf x)\,d^3x .     \tag{204}
\]
Here \(z\) enters the polynomial coefficient. The propagation to that time still uses the exponentials in (100). The derivatives of the two branches coincide in the holomorphic disk exactly as before. In fact \(\partial_a K_{bc}\) contracts to zero with \(W_{ac}\) by its tracelessness and symmetry, so only the spatial side with \(\partial_a\chi\) remains. By (184) the constant jump is now the matrix of \(\partial_b A\) for **any** \(b\), including time. Upon time integration the polynomial is evaluated at \(it\). Each weak convergence argument in (101) still works since at most two powers of \(t\) occur on a fixed compact support and the fixed \(W\) has a polynomial energy bound. The same derivation works for any original letter \(A\) and spectators.

We will use that simultaneous vanishing of all \(P(U)W_{3c} P(U)\) on a positive open window as in (136) implies that it misses the joint spectrum. Here are details for that application. Average (204) at real time with the \(f_R\) of (138) and choose \(b=1\). The proof of (138) has cost \(R^5\) in place of \(R^3\). The polynomial in \(it,\mathbf x\), after removing a common factor \(R^2\), is a fixed polynomial in \(t/R,\mathbf x/R\), so all derivative gains in that proof remain available. On \(U\) all its conjugated component matrices vanish by hypothesis. For the commutator with \(O_h(\mathbf y)\) in (139) one must account for the origin of \(K\) when translating the tested point in time. Identity (184) holds for any translated polynomial \(K(x-a)\), and hence by polynomial equality for complex \(a\) too. At fixed real time shift \(t_0\) use \(K(\mathbf x,i(t+t_0))\) on the unshifted formula with shifted averaging function, then conjugate by the time translation, obtaining (204) at the desired actual time. The spatial cutoff can remain centered at zero for all the fixed test positions, as in (140). Thus the same commutator implements spatial differentiation on every product in (140). The decay for every graph seminorm just proved gives (140), and the vacuum projection and rank-one argument there are unchanged. This proves the needed window assertion, without having to generate the Hilbert space by \(W\).

### Bounding a first derivative without an ultraviolet constant

**PROVED.** We use two versions of the same estimate. In version I take \(s=1/L\) and the intervals \(I_E=[0,E]\) for \(s/2\le E\le s\). Use \(j_0=j,\ w_0=w,\ K_0'=1+Ls\). In version II take \(mL\ge1/2\) and use \(s=m+a_0,\ a_0=\min(m,1/L)\) as in (197). Take \(I_E=(0,E]\) for \(m+a_0/2\le E\le s\) and \(j_0=j_+,\ w_0=w_+,\ K_0'=1+Ls\). In both put
\[
 \begin{split}
    j_*&=e^{2Ls} j_0,\qquad w_*=e^{2Ls} w_0,\qquad P'=1_{I_E}(H),\\
    b(E)&=L^6\max_{a,c}\|P' W_{ac} P'\|,\qquad
    v(E)=L^7\max_{a,c,l}\|P'(\partial_l W_{ac})P'\| .
 \end{split}
\]
In particular \(b(s)\le w_*\). For \(E<E'\) of the indicated range, \(d'=E'-E\), one has
\[
             v(E)\le C\big(N/(Ld')\big)^5
                \left[b(E')^2+e^{-c_0 N+C K_0'}w_*^2\right] .              \tag{205}
\]

Indeed apply the proof of (197) to (204), using (149) for \(W\) on both sides of the product. The proof of (149) for this tensor needs only the supplied maximum of all its component norms, since boosts act tensorially. For version II, use (161) for each component to estimate the full norm by \(e^{2Lm}\) times the compressed one. This is legitimate for non-Hermitian multiples as well. On the sides of the rectangle the remaining polynomial coefficient times the cutoff derivative is \(O(R)\), giving the spatial integral \(O(R^4)\) before integrating the derivative in \(z\). On the vertical edges the coefficient is \(O(R^2)\), giving \(O(R^5)\) after spatial integration. Consequently the full-branch and low-part bounds on the rectangle are \(C R^5 e^{C K_0'} L^{-12} w_*^2\). For the integration by parts on the shifted segments expand the polynomial in \(z\) inside (204). Apply the Cauchy estimate after (151) to the weight times each of \(1,z/R,z^2/R^2\). These extra factors are bounded by a numerical constant on the disks of radius \(T/32\), and preserve the endpoint zero of order \(N\) on the unshifted segment. All bounds by \(e^{-c_0N}\) therefore hold with the same kind of constants. The low part on the imaginary segment costs \(C R^5 L^{-12} b(E')^2\). In version II separate the vacuum as in (197), using \(d'\le m\). In version I include the vacuum in the low part. Finally multiply by \(L^7\), which leaves the fifth power of \(R/L\). This proves (205).


### Estimating the almost constant part separately

**PROVED.** For every \(\eta>0\) there is a bound
\[
                         b(E)\le C(\eta^2 j_*+\eta^{-1}v(E)).                \tag{206}
\]
To see it, use the identity
\[
       W_{ab}=\Delta J^\circ_{ab}
          -\frac d{d-1}\partial_a\partial_c J^\circ_{cb}
          +\frac{\delta_{ab}}{d-1}\partial_c\partial_e J^\circ_{ce},
\]
from \(\partial_c J^\circ_{cb}=-\partial_b\tau/d\). These are identities also between finite-energy matrices. They follow on ordered positive-time words with heat margins by differentiation and conservation, then on bounded ranges by density as for (99). Average each compressed \(W_{ab}\) over **real Minkowski** spacetime translations with a fixed smooth compact probability kernel scaled to length \(L/\eta\) in every direction. Both projections commute with the translations. The difference from the unaveraged matrix is at most \(C(L/\eta)L^{-7}v(E)\), by integrating first derivatives along segments. The Euclidean time derivative differs from the real time derivative by a unit factor. On the average itself put the two derivatives in the displayed identity on the kernel by integration by parts. This gives \(C(\eta/L)^2 L^{-4} j_*\), by removing the two heats on \(I_E\). Multiplication by \(L^6\) proves (206). No inverse of a difference of two arbitrarily close energy or momentum values was taken.

Use \(a_0=1/L\) in version I only, and in both use \(E_n=s-a_0/2+a_0 2^{-n-1}\), \(E'=E_n,\ E=E_{n+1}\). Set \(N=\lceil C_0(K_0'+n)\rceil\) so the small term in (205) has coefficient at most \(2^{-2An}\) for a fixed \(A>20\). The fifth power is at most \(C(K_0')^5 2^{10n}\) since \(La_0\ge1/2\). With \(j_*,w_*>0\) take
\[
               \eta=c_1\sqrt{w_*/j_*}\ 2^{-A(n+1)/2}
\]
for a sufficiently small fixed \(c_1>0\). If \(b(E_n)\le w_*2^{-An}\), the first term of (206) is then at most half the next target. The second is at most
\[
                C_A (K_0')^5 \sqrt{j_* w_*}\ w_*\,
                                    2^{(10-3A/2)n}.
\]
Thus if \((K_0')^{10} j_* w_*\) is sufficiently small by a numerical constant, induction from \(b(s)\le w_*\) gives exact zero at \(s-a_0/2\). When \(w_*=0\) this is immediate, and for \(j_*=0\) use (206) with \(\eta\to\infty\). By the window assertion after (204), this implies \(m\ge s-a_0/2\). In I this is the first line of (201). In II it is impossible, proving the second line for \(mL\ge1/2\) since \(s\le m+1/L\). For \(mL<1/2\) use version I and the two essential-norm comparisons (161). This completes the proof of (201)–(203). The proof works with arbitrarily high but fixed derivative orders at each \(L\), exactly as for (194).

**PROVED, one Wilson implementation.** The two single components in (201) may be smeared with the same smooth real radial profile of mass one inside the width-\(2L\) slab, including signed profiles. Use the Taylor approximation after (195) simultaneously on \(J\) and \(W\). The same polynomial occurs, and (183) commutes with that polynomial. A strict threshold therefore suffices. In particular the second marked field can use just two smearing operations on the original multiplet, \(\Delta f\) on \(J_{31}\) and \((\partial_3\partial_1 f)/3\) on \(\tau\), by integration by parts in separated readings. Use the reflected Hermitian signs as before. Implementing (202) with point labels can instead use the registered derivatives and (107). The growth allowed by (95) changes only the fixed-\(L\) constants in its proof. A lower limit of \(L^{10}\) times this last column statistic equal to zero as \(L\to\infty\) would suffice for a common positive gap. The test involves no subtraction of a chosen massless pole from a finite-volume eigenvalue list.

**ARGUED.** The first power bound here still needs the original traceless matrix at one scale. The pure spin-two test (202) spends four extra powers of \(L\) by using only its boundedness for \(L\ge1\). A scale-independent lower bound on \(L^6\|S_{W_{31}}(L)\|\) alone in a gapless phase is not proved by this argument. I have no estimate (202) for Yang–Mills.


## Closing the countable-support loophole at zero

**ARGUED.** There is an escape in (192). The masses that remain after the first \(k\) can be extremely small without their total weight falling fast enough to give a contradiction. Dividing a polynomial by its value at zero can destroy its usefulness. The way around that division is to test **two different invariant squares of the same amplitude**, just as B changed a configuration where one test had become too cheap. This time the amplitude is a commutator, its two squares are the incoming and outgoing ones on the vacuum side, and the external momentum is nonzero but very small. We will move polynomials from one side to the other without normalizing them at zero. The final incompatibility is geometrical.

### Theorem 25. An absolute lower bound for all polynomials, including in the gapless case

**PROVED under the hypotheses of Theorem 24.** Take the original \(W\) of (183), \(Y=W_{11}-W_{22}\), and the positive measure \(\nu_b\) of (186) on \([0,1]\). Write \(h_n\) for the least squared norm in \(L^2(\nu_b)\) of a monic real polynomial of degree \(n\), allowing zero as an infimum. For every \(0<r<1/2\) there is a numerical \(D_r>0\) such that
\[
 \boxed{\begin{split}
 m<rb\quad\Longrightarrow\qquad
   &\int_{[0,1]}\left|\sum_{j=0}^n c_j u^j\right|^2\,d\nu_b(u)
          \ \ge\ e^{-D_r n}\left(\sum_{j=0}^n|c_j|\right)^2\\
   &\hspace{25mm}\text{for all sufficiently large }n
                                  \text{ and all complex }c_j .
 \end{split}}                                                              \tag{207}
\]
As in (187), only the exponent is universal. In particular the **least eigenvalue** of the Hankel matrix in (191) is at least \(e^{-D_r n}\) eventually. Its determinant has the lower bound there even if \(m=0\). This is stronger than positivity of each finite moment matrix. There is no condition on the constant coefficient, roots, or size of coefficients of the adversary's polynomial. For the averaged measure the same assertion holds with \(m=\inf_\xi m_\xi\).

**PROVED, implications.** By the Vandermonde argument after (191), for **every** \(b>2m\) the closed support of \(\nu_b\) has positive logarithmic capacity, even in the gapless case. A single \(b>0\) at which this fails implies \(m\ge b/2\). A closed countable low support therefore suffices, with no condition on weights or rates of approach to zero. This includes a sequence descending to zero. Also, if the measure is carried by a list \(u_i\) and \((\sum_{i>n}\nu_b(\{u_i\}))^{1/n}\to0\) along a subsequence with distinct entries, then \(m\ge b/2\), **even if the list is dense**. Indeed use \(\prod_{i\le n}(u-u_i)\), bounded by one on the interval, padding with further roots in \([0,1]\) if the list ends. This test concerns the invariant squared mass divided by \(b^2\). An isolated particle of fixed mass can already have a continuum of energies. No absolute continuity of \(\nu_b\) follows here.

**ARGUED.** The basic change from (187) is to make two polynomial factors small on different sides of a commutator. Their product nearly removes the jump across a real box. One can then carry divisibility by a factor around a complex mass surface to the other side and separate the factors there. Finally a Ward identity detects an exact zero. A first route used a genuine missing band and logarithmic tube continuation modeled on [Bros and Epstein](https://arxiv.org/pdf/hep-th/0107240#page=12), pp. 9–13, `scratch/pdf-BE/009.txt` 19–35, `010.txt` 5–11, `012.txt` 1–56, `013.txt` 1–15. Their unshifted result requires a real spacelike coincidence region that the shift below need not preserve. **CITED for method only.** The argument here uses a local quantitative crossing in place of that step and needs no missing band. The proof is independent of any conjectural spectral regularity.

### Causal distributions and their two cuts

**PROVED.** First we prove a uniform bound \(h_n\ge e^{-D n}\) eventually when \(m/b\) is smaller than an absolute constant. Measure momenta in units of \(b\), so \(b=1\) until the end. Changing units can change fixed constants in the estimates. Suppose otherwise that, along an unbounded sequence of degrees \(n\), the real monic minimizers \(P_n\) satisfy
\[
                    \left(\int |P_n|^2 d\nu_1\right)^{1/2}\le\epsilon^n     \tag{208}
\]
for a sufficiently small **fixed numerical** \(\epsilon>0\) to be chosen. The support is infinite by Theorem 21, since we will have \(m<1/2\). As in (191), all roots lie in \([0,1]\), and the sum of absolute coefficients is at most \(2^n\). On any fixed bounded complex region the polynomials are thus bounded by a fixed exponential, including any fixed finite number of derivatives on a smaller region. Use the boost argument before (188) for this **invariant** multiplier. On the vacuum, up to energy \(1/2\), for every component of \(W\) the norm after applying \(P_n\) of the invariant mass squared is at most \(C\epsilon^n\). Positivity and conservation, not division by the value at a possibly very small mass, justify this statement.

**PROVED, convention for constants.** In this proof a bound of exponential size means \(\limsup\|\cdot\|^{1/n}\le C\) on the sequence in (208). A small error means this upper limit is at most \(C\epsilon^\alpha\), \(\alpha>0\). The \(C,\alpha\) in this convention depend only on dimensions and on the fixed numerical regions specified in the proof. They may change a finite number of times. The norm is a supremum on the stated smaller compact boxes unless a distribution seminorm or other weight is indicated. Factors independent of \(n\) before taking roots can depend on the theory, on the units and on fixed derivative orders. A power \(n^l\) with \(l\) fixed costs nothing in this convention. Products of an exponential size and a small error remain small errors. Small errors of holomorphic functions of exponential size propagate through any fixed finite chain of overlapping balls, staying in the interior of the domain. Indeed three circles retain a fixed positive fraction of the exponent at each step, using the maximum over complex lines and over scalar evaluations of norm one. This convention will let us choose a single \(\epsilon\) after the geometric choices, including when those choices require a very small neighborhood.

Use real Minkowski coordinates, \(q^2=q_0^2-|\mathbf q|^2\), and write \(p\) for the joint momentum on the external ket. A choice of signs of the three spatial generators fixes the pairing \(q\cdot x=q_0 x^0-\mathbf q\cdot\mathbf x\). Denote a component of \(W\) with the corresponding Wick factors by \(A\) or \(B\). Use the convention \(A(x)=e^{i p\cdot x} A(0)e^{-i p\cdot x}\) with the translation generators on the two legs. Consider
\[
 C^\vee(x)\psi
       =\langle\Omega,[A(x),B(0)]\psi\rangle,
       \qquad \psi\in\mathcal H_h=\mathbf1_{[0,h]}(H)\mathcal H ,
\]
and its Fourier distribution \(C(q)\) with inverse waves \(e^{-i q\cdot x}\), suppressing a common Fourier normalization. It takes values in the space of bounded linear functionals on \(\mathcal H_h\). Equivalently work weakly for all unit \(\psi\) with uniform bounds. Take \(h>0\) sufficiently small as specified below. In the two orders respectively the intermediate momenta are
\[
 \begin{array}{lll}
  L & q,   & q\in\overline V_+,\qquad s=q^2,\\
  R & p-q, & p-q\in\overline V_+,\qquad t=(p-q)^2.
 \end{array}                                                               \tag{209}
\]
Here \(C=L-R\). Only \(L\) is possible when \(q_0>h\), and only \(R\) when \(q_0<0\).

Here are distributional details of (209). Use the unit energy decomposition of (101), with one endpoint the vacuum and the other below \(h\). Each product has at most polynomial growth in the intermediate energy index by (95), with the finite extra derivatives in \(W\). Real translations are unitary. Integrating by parts in the time of \(A\) gives arbitrary inverse powers of that index against a Schwartz test. Thus both are tempered distributions in the dual norm. On each bounded frequency region only a bounded intermediate range is needed, by the two formulas for the waves. More explicitly a smooth compact test of the intermediate and external momenta acts between the joint projections by expanding it into a Fourier series on a larger box with cutoffs. Each separated term uses just bounded spectral calculus and a bounded matrix. The series converges absolutely in norm, bounded by a fixed finite smooth seminorm times the matrix bounds, since the Fourier coefficients decay by integration by parts in the box. This also justifies the formula for a test of \(q\) by Fourier inversion of the translation unitaries. Terms on a product of spectral supports where the multiplier vanishes in a neighborhood are zero, by a partition of unity into smaller product boxes. In particular a smooth multiplier in \(q\) and the commuting **external** variables \(p\) can be placed on the right of \(C(q)\). The same action is obtained by expanding it in \(q\) and using spectral calculus in \(p\). In the \(R\) term a factor \(P_n(t)\) then acts exactly as \(P_n\) of the intermediate mass squared on the vacuum row. All these statements can first be made with bounded projections on every leg. They use no density for a distribution at a sharp external momentum.

By (146)–(148), \(C^\vee\) is supported in the closed double light cone. Indeed (148) identifies the two boundaries about nonzero purely spatial displacements. Real boosts and covariance of the real-time forms in that proof do this near every spacelike displacement, allowing a larger finite external ceiling for each fixed boost. For joint spatial testing one may use the common bounds for radii in a compact subinterval of \((0,\infty)\) in the Cauchy proof of (148), then integrate the equality. The boundary convergence after time smearing is uniform there by (101). This proves locality in exactly the sense needed here.

Take \(h\le1/16\). In \(|q_0|,|\mathbf q|<1/4\) each possible intermediate energy is less than \(1/2\). By (208) and (209) we have **three** small errors, as distributions in real \(q\),
\[
 \begin{array}{ll}
    P_n(s)P_n(t)\, C &\text{on this whole box},\\
    P_n(s)\, C       &\text{on the part } q_0>h,\\
    P_n(t)\, C       &\text{on the part } q_0<0 .
 \end{array}                                                               \tag{210}
\]
The notation always places the external \(p\) dependence on the ket, even in a scalar-looking formula. In each term put **one** polynomial on the bounded vacuum row, where it costs \(C\epsilon^n\). In the first line the other polynomial on the compact spectral ranges costs at most an exponential by the Fourier-series estimate. To be explicit, take a smooth spectral cutoff about the required intermediate energies within \(1/2\), expand the remaining test-multiplier in eight real coordinates of the two momenta, and integrate by parts using \((1-\Delta)^6\) to give summable bounds \(C(1+|l|^2)^{-6}\). Thus a fixed finite seminorm, for example derivatives through order 12 of a test in a smaller box, suffices for the small-error norm. Derivatives of the other polynomial of these fixed orders have at most an additional power of \(n\) times an exponential. **No derivative of the small polynomial on its vacuum leg** is taken.

### Crossing a small jump in a fixed neighborhood

**PROVED, local crossing.** There are holomorphic functions \(F_\pm\) on \(\Im q\in\pm V_+\) whose boundary difference is \(C\). Split \(C^\vee=C_+^\vee-C_-^\vee\) into tempered distributions with support in the respective closed cones. For explicitness choose a smooth degree-zero angular cutoff off the origin equal to one about the future directions and zero about the past directions. Before multiplying a Schwartz test by it, subtract a fixed compactly cut off Taylor polynomial at zero of order greater by at least two than the local distribution order. The product extends with the needed finite derivatives at zero and the pairing is defined by smooth approximation in that norm. This gives the future part. Subtract \(C^\vee\) to give the past part. Contact ambiguities do not change the difference. The transforms with \(e^{i q\cdot x}\) give \(F_\pm\), by the same cone cutoff argument as in the proof of (19). They are polynomially bounded in the inverse distance of \(\Im q\) to the edge of its cone on bounded sets. Indeed on the supporting cone the exponential decays at least as \(e^{-c\,\mathrm{dist}(\Im q,\partial V)|x|}\), and a fixed-width smooth enlargement costs only a bounded factor on a bounded set. They have the indicated tempered boundary values along each strict timelike direction.

**PROVED, approximate crossing lemma.** Let \(G_{n,\pm}\) denote the two functions \(F_\pm\) multiplied by the same one or two factors as in one line of (210), continued as polynomials of the complex momenta. Their boundary difference is the corresponding line. On bounded strict subtubes their size is at most exponential, also up to the real face after multiplying the norm by a fixed sufficiently large power of the distance of the imaginary part to the cone boundary. Work at a real center inside the indicated box. There is a holomorphic \(H_n\) on a fixed complex neighborhood of the center such that
\[
 \begin{split}
       & H_n \text{ has exponential size},\\
       & |\Im z|^N
          \big\|H_n(z,\mathbf k)-G_{n,\pm}(z,\mathbf k)\big\|
                 \text{ is a small error}
       \quad (\mathbf k\ \text{real},\ \pm\Im z>0),                         \tag{211}
 \end{split}
\]
where \(q=(z,\mathbf k)\) and \(N\) is fixed. The size of the neighborhood needs only a lower bound on the margin in the real box. The exponent loss in the small error is numerical for fixed margins, irrespective of the theory and of \(N\).

Here are details. Work in a time disk \(|z-z_*|<R\) centered on the real axis, with the real diameter and a surrounding real product box strictly inside the input region. Write
\[
             d(y)=(1-(y-z_*)^2/R^2)^J
\]
with a fixed integer \(J\) larger by at least 20 than the orders in the distributional estimates and the inverse-distance estimates on this disk. On \(|z-z_*|<R/2\), for real spatial coordinates in a smaller box, set
\[
       H^0_n(z,\mathbf k)
           =\frac{1}{2\pi i\,d(z)}
             \int_{|y-z_*|=R}
                  \frac{d(y)G_{n,\operatorname{sgn}\Im y}(y,\mathbf k)}
                       {y-z}\,dy.                                          \tag{212}
\]
On this circle \(|1-(y-z_*)^2/R^2|=2|\Im y|/R\). Thus the integral is absolutely convergent and has exponential size, including real spatial derivatives through order ten by tube Cauchy estimates. The powers of \(R^{-1}\) from fixed differentiations are harmless. In particular \(H^0_n\) is holomorphic in time.

For nonreal \(z\) the difference \(G_{n,\pm}-H^0_n\) on the corresponding side is the Cauchy integral of the jump on the real diameter with kernel
\[
       \frac{d(y)}{2\pi i\,d(z)(y-z)} .
\]
For example first smooth in all real coordinates by a compact approximate identity, use the two half-disk Cauchy formulas and pass to the limit as distributions in \(\mathbf k\). The smoothed functions are continuous to the respective edges by distributional convergence on compact families of translated tests. On the circle the same integrable bound applies uniformly in the smoothing. On the diameter extend by zero past the endpoints. The zeros give enough finite smoothness for convergence against the boundary distributions, by approximation in their finite-order seminorm on a slightly larger compact. The kernel and the indicated spatial derivatives of a test cost only powers of \(1/|\Im z|\) on the smaller disk. By (210), after such a fixed power is allowed this difference is a small error in a real spatial distribution norm of order at most 12.

It is also a pointwise small error for real spatial coordinates after allowing a fixed inverse power of \(|\Im z|\). Indeed smooth in the three spatial variables at radius \(\rho\). The distribution estimate costs at most a factor \(C\rho^{-15}\), and removing the smoothing costs \(C\rho\) times an exponential and an inverse power of \(|\Im z|\), by the first derivative bound from the tube and (212). For an initial small-error rate \(A\epsilon^\beta\), use \(\rho=\epsilon^{\beta n/16}\). This gives the asserted estimate on any smaller real box with a numerical positive exponent.

It remains to obtain joint holomorphy without magnifying the error too far. In each of the three real spatial coordinates use \(k_j=k_{*j}+cR\cos\theta_j\) for small fixed \(c>0\) fitting the box. The Fourier coefficients \(a_l(z)\) of (212) have an exponential-size bound times \((1+|l|)^{-8}\) by real differentiation. On a small disk about \(z_*+iR/20\), the true \(G_{n,+}\) is holomorphic for the angles in a fixed strip by the strict tube inequalities, taking \(c\) small. Shift all three Fourier contours slightly and use the pointwise approximation just proved on the real angles. Thus the coefficients on this time subdisk have bounds of the form
\[
                  C_1^n\big(e^{-c_1 |l|}+\epsilon^{\beta_1 n}\big)
\]
for positive constants, for all sufficiently large \(n\). On a smaller time disk about \(z_*\) they satisfy a bound of this same form with new positive constants. This is three circles centered at \(z_*+iR/20\) with radii, for instance, \(R/80,R/10,3R/20\), as in (148). Use the geometric interpolation of the bounds termwise, with the outer bound of exponential size. The strip, interpolation fraction and resulting \(\beta_1>0\) in this argument are fixed by geometry and the bounded order in (210).

Truncate the series at \(|l|\le c_2 n\log(1/\epsilon)\) for fixed \(c_2>0\), and use a sufficiently narrow but fixed complex angle strip. The \(e^{-c_1|l|}\) gain absorbs the strip cost there. For the second term choose the strip so that this cost is at most \(\epsilon^{-\beta_1 n/2}\). The truncated series has exponential size. On the real angles the omitted tail is a small error. Indeed take the geometric mean of the displayed bound and the bound by \(C_2^n(1+|l|)^{-8}\) before summing. The square-root power \((1+|l|)^{-4}\) is summable in three dimensions and the other factors give a fixed positive power of \(\epsilon^n\) on the tail. Invert the cosines about \(\pi/2\). This gives \(H_n\) in (211). The proof uses the kernel order \(J\) only for fixed differentiations and power weights, so it need not be known numerically.

**PROVED, two consequences.** Approximate holomorphic representatives for the same weighted functions differ by small errors on smaller overlapping neighborhoods of real points. Indeed on a time disk a fixed distance above the real axis and for real \(\mathbf k\) the error is small by (211). Extend smallness to a complex spatial neighborhood and then through the overlap by the holomorphic propagation already stated. For the first extension one can take a rectangle on one side of a real segment in each variable successively. With horizontal coordinate \(x\) from its left edge, vertical distance \(y\) from that segment, width \(l\) and height \(d\), the harmonic function
\[
        \sin(\pi x/l)\sinh(\pi(d-y)/l)/\sinh(\pi d/l)
\]
is zero on the other three edges and between zero and one on the given segment. The maximum principle for log moduli retains a fixed positive fraction of the exponent on an interior disk. This proves the claim also for identities between representatives after multiplying by a polynomial of exponential size on the complex sets in question.

With **exactly zero** jump on a real open box, \(F_\pm\) themselves extend holomorphically through interior points. For completeness, (212) applied to \(F_\pm\) then agrees exactly with both on their half-disks for real \(\mathbf k\). In the angles the estimate above has just geometric decay in \(|l|\), with no second term. Sum the full series on a smaller strip. This also proves that integrating \(C\) against any polynomial of the time momentum between two real endpoints with zero neighborhoods gives a real analytic function of the spatial variables locally. Take the difference of the integrals just above and below the interval and join at the endpoints. It is, up to orientation, the contour integral in the two tubes and the endpoint neighborhoods. Pass to the boundary after testing in the spatial variables, with a smooth time cutoff whose transitions lie in the zero neighborhoods. The endpoint pieces converge by ordinary holomorphy. A fixed such contour proves analyticity. If all those moments vanish, the distribution in the interval is zero. After spatial testing the time distribution has compact support away from the endpoints and its Fourier transform is entire with all Taylor coefficients zero. Fourier uniqueness proves the assertion.

### Carrying divisibility through a complex surface

**PROVED, division lemma.** The following elementary version is useful because roots can collide and can approach zero without restriction. Say a sequence \(E_n(z,w)\) of holomorphic functions of exponential size is divisible by \(P_n(z)\) up to small error on a neighborhood if
\[
                    E_n=P_n(z)D_n+\text{small error}                       \tag{213}
\]
there, with \(D_n\) holomorphic of exponential size. All estimates may be on smaller compact neighborhoods. If this holds at one point of a compact path with \(z=z_0\) fixed, it propagates along that path in the other complex variables \(w\), provided \(E_n\) continues in fixed neighborhoods there. It suffices even to have local representatives agreeing up to small error on overlaps.

For any monic polynomial \(P\) of degree \(d\) and \(r_0>0\) there is a radius \(r_0\le\rho\le2r_0\) such that
\[
                 \min_{|z-z_0|=\rho}|P(z)|\ge e^{-C_{r_0}d}.               \tag{214}
\]
Indeed the negative part of each \(\log|\rho-|z_i-z_0||\), for a root \(z_i\), has integral at most \(2\) on the interval, by integration on the unit neighborhood of zero. Average the sum and use the reverse triangle inequality, taking \(C_{r_0}=2/r_0\). On a small product neighborhood use such a circle for \(P_n\) and set
\[
       D_n(z,w)=\frac1{2\pi i}\oint
                    \frac{E_n(y,w)}{P_n(y)(y-z)}\,dy,\qquad
                                      |z-z_0|<r_0/2 .                       \tag{215}
\]
This is holomorphic of exponential size. Choose the original radius small enough that the circle fits in the starting region of divisibility. There Cauchy's formula and (214) make \(E_n-P_n D_n\) a small error. Propagate **this difference** along the \(w\)-path by three circles, uniformly on a smaller \(z\)-disk. Repeat on finitely many charts as necessary, reducing radii by fixed amounts. Nothing depends on the spacings of the polynomial roots. This proves the lemma.

**PROVED, the two readings of the same product.** Apply (211) first to the product in (210) about \(q=0\), using the common box there for every \(h\le1/16\). Denote the representative by \(H_n\). Choose an absolute \(0<\delta<1/1000\) so small that its complex neighborhood contains the closed polydisk of radii \(50\delta\). For this application the margin comes from the box of radius \(1/4\), not from \(h\). Now take \(h=\delta/16\). Use the second and third lines of (210) on small real boxes inside \(|q|<30\delta\) about points with \(q_0>\delta/8\) and \(q_0<-\delta/8\), respectively, writing \(H_{L,n},H_{R,n}\) for the local holomorphic representatives. Here \(|q|\) in a box size can use the ordinary Euclidean norm of the components. By (211) and the overlap argument,
\[
 \begin{array}{lll}
        H_n=H_{R,n} P_n(s)+\text{small error}
                      &\text{in the negative boxes},\\
        H_n=H_{L,n} P_n(t)+\text{small error}
                      &\text{in the positive boxes}.
 \end{array}                                                               \tag{216}
\]
The \(t\)-multiplier always acts on the external leg.

Consider any real target
\[
                \delta/4\le q_0\le2\delta,\qquad |\mathbf q|\le2\delta
\]
and let \(s_0=q^2\) at this target, so \(|s_0|\le4\delta^2\). Use the coordinates
\[
        u=q_0+q_1,\qquad v=q_0-q_1=(s+k'\cdot k')/u,\qquad
                                     k'=(q_2,q_3) .                         \tag{217}
\]
The product in \(k'\) is bilinear in complex coordinates. Hold \(s=s_0,\ k'=0\), and run \(u\) around the semicircle from \(-20\delta\) to \(20\delta\) of that radius. Both \(|q_0|\) and \(|q_1|\) stay below \(11\delta\) since \(|v|\le\delta/5\). Thus there is a common complex neighborhood inside the domain of the product representative. At the start it is divisible up to small error by \(P_n(s)\), by the first line of (216). By (213)–(215) it remains so near the positive end. Hence in a fixed neighborhood of that end we have
\[
                  H_{L,n}\,P_n(t)=D_n P_n(s)+\text{small error}.             \tag{218}
\]
This is why just bounding a single factor on its own half-cone would lose information.


### Separating the factors at nonzero external momentum

**PROVED.** Fix the **numerical** reference point \(p_*=(h/4,-h/4,0,0)\). Restrict the external spectrum to a small open box about it. The size will be chosen before using any information on the presence of states in it. In (217)
\[
   t=s+p^2+2\mathbf p_\perp\cdot k'
         -(p_0-p_1)u-(p_0+p_1)(s+k'\cdot k')/u .
\]
At \(p=p_*\) the partial derivative in \(u\) with \(s,k'\) fixed is \(-h/2\), nonzero independently of the actual lowest invariant mass. Thus on a fixed smaller product neighborhood we can use \(s,t,k'\) as independent complex coordinates with \(p\) as parameter. This follows by solving the quadratic in \(u\) at a simple nonzero root, using the local square root with the indicated branch. Equivalently use the holomorphic inverse function theorem there. Write \(t_0\) for the value at our endpoint and \(p_*\).

For precision about the operator parameter, for a holomorphic family of bounded functionals \(Z(\zeta,p)\) on \(\mathcal H_h\) in a complex neighborhood of \(p_*\), expand
\[
       Z(\zeta,p)=\sum_\alpha Z_\alpha(\zeta)(p-p_*)^\alpha .
\]
On the smaller external box replace the monomials by the joint spectral powers on the **right** and sum. Cauchy bounds give absolute convergence in norm on a box of at most half the coordinate radii, with a fixed factor on the original bound. All such compositions preserve exponential size and small error. This substitution respects multiplication by scalar holomorphic functions of \(p\) via the same calculus, by the absolutely convergent Cauchy product. It also respects successive holomorphic changes in \(\zeta\) depending on \(p\). To check the latter, expand first jointly about the interior point of the product disks. Shrink both disks so that the images of the smaller closed disks are strictly inside the convergence disks and the series for the inner increments have sums of coefficient norms times powers of the radii smaller than the outer radii. This is possible by absolute convergence and vanishing of the increments at the center. The substituted series can then be multiplied and rearranged absolutely, giving the usual composition identities on the spectral box. Hence one may change to \(s,t,k'\) and back in (218), without evaluating a matrix element at an individual \(p\).

In those coordinates take a fixed small \(t\)-disk about \(t_0\) and a circle as in (214) inside it. On the circle divide (218) by the scalar \(P_n(t)\). The error is still small. Integrate with the Cauchy kernel in \(t\) for points of a smaller disk. The left side gives \(H_{L,n}\) in these coordinates. On the right \(P_n(s)\) comes outside and its coefficient, the Cauchy integral of \(D_n/P_n(t)\), is holomorphic of exponential size on the smaller disk. We never invert \(P_n(t)\) inside the circle. Return to the original coordinates. This proves that **\(H_{L,n}\) itself is divisible by \(P_n(s)\) up to small error** near the positive endpoint, on the stated external box.

Now remain at \(s=s_0\) and move the spatial momentum to the real target along the positive branch \(q_0=\sqrt{s+|\mathbf q|^2}\). First rotate the spatial vector at its initial radius and then change its length to the required one. For a target at zero spatial momentum just change the length. Time stays between \(\delta/4\) and \(11\delta\), and we stay in the indicated positive region. There are local complex coordinates \(s,\mathbf q\) along the entire compact path, with the analytic branch of the square root. Apply the division lemma again, now to the positive representatives \(H_{L,n}\) of (216). They agree up to small error on overlaps. In a neighborhood of the real target, in ordinary variables \(z,\mathbf k\), we obtain
\[
                      H_{L,n}=D'_n P_n(z^2-\mathbf k\cdot\mathbf k)
                                      +\text{small error},                  \tag{219}
\]
with \(D'_n\) holomorphic of exponential size. The only polynomial left here has **no external parameter**.

### From exponential approximation to an exact hole

**PROVED.** Take a time disk of fixed small radius about the target time \(z_*\) and nearby real \(\mathbf k\). For each such \(\mathbf k\) and \(n\) take a circle centered at \(z_*\) with radius \(\rho\in[r_0,2r_0]\) inside this disk, as in (214) for the monic polynomial \(P_n(z^2-|\mathbf k|^2)\) of degree \(2n\). It can depend on \(\mathbf k,n\) but is common to the entire external spectral box. By (211), (219) and division **on the circle**, the bound
\[
                 |\Im z|^N\|D'_n-F_{\operatorname{sgn}\Im z}\|
                                   \le C_\epsilon\,\theta^n                \tag{220}
\]
holds on its nonreal points for some \(\theta<1\), after choosing \(\epsilon\) sufficiently small. Here \(N\) may be enlarged by a fixed amount and the bound is on the restricted external leg. The original \(F_\pm\) themselves have bounds \(C|\Im z|^{-N}\) there independent of \(n\). Multiply \(D'_n\) by \((1-(z-z_*)^2/\rho^2)^N\) and apply the maximum principle including the two real crossings by continuity. It follows that \(D'_n\) is **uniformly bounded** on the disk of radius \(r_0/2\), independently of \(n,\mathbf k\). No bound on the spacing of roots is required.

On small disks about \(z_*+i r_0/4\) and \(z_*-i r_0/4\) the modulus of each factor \(z^2-|\mathbf k|^2-u_i\) is bounded below by a fixed positive number, where \(u_i\) are the real roots of \(P_n\). Indeed the imaginary part is \(2\Re z\Im z\) and \(z_*\ge\delta/4\). Thus the error also tends to zero there by (211) and (219), taking \(\epsilon\) sufficiently small for this second fixed cost. For each real \(\mathbf k\) and unit external vector, a subsequential holomorphic limit of \(D'_n\) on the smaller disk now gives **one continuation of both \(F_\pm\)**, by agreement on those two open subdisks. Such a limit follows from Cauchy estimates, finite nets and a diagonal subsequence on smaller disks. Its values are unique and the bound uniform in \(\mathbf k\) and the external vector. Consequently the jump distribution \(C\) is zero in a neighborhood of the real target, by bounded convergence as the imaginary time tends to zero in the two tubes. No inference about convergence of rational approximants on a dense set of real poles has been used.

Here is the order of choices in the uniform exponent. The first real box, \(\delta,h,p_*\), the two semi-axis endpoints, all path margins and the \(s,t\) coordinate changes are fixed using only the geometry just specified. For each target use smaller neighborhoods in (211)–(220) with strict room. This gives an open cover of the indicated compact positive target set. Take a finite subcover, the common smaller external box \(U\) about \(p_*\), and the finitely many required propagation steps and circles per chart. In (214) the radii vary with \(n\), but the intervals of radii and the exponential prices were fixed first. All exponential sizes are numerical in the root convention after (208). Thus the finite list of final bounds consists of rates \(C_i\epsilon^{\alpha_i}\) with \(C_i<\infty,\alpha_i>0\) numerical. Choose \(\epsilon\) so small that all needed rates, including both uses of division in (220), are strictly below one. This suffices also for all the components, whose number is fixed. This construction is the reason for using a common reference point on the **null** cone in the change of variables, even though \(W\) has no vacuum mass on that cone. A rest vector taken arbitrarily close to the origin would lose the uniform lower bound on the coordinate derivative.

We have proved the exact zero for positive \(q_0\) in the target. For \(-\delta\le q_0\le-\delta/3\) and \(|\mathbf q|\le3\delta/4\) exchange \(A,B\) and use \(p-q\) in place of \(q\). The two waves in (209) exchange and the commutator changes sign. The new argument is in the positive target, shrinking \(U\) if needed, since \(0\le p_0\le h\) and \(|\mathbf p|\le h\). The assertion for the moving argument follows from the separated-multiplier rule after (209), testing the exchanged zero distribution with a smooth function of \(p-q\) supported there. Thus both time endpoints \(\pm\delta\) have zero neighborhoods for \(|\mathbf q|<3\delta/4\), using the room in the positive target for endpoints with slightly larger absolute value. Near \(|\mathbf q|=\delta/2\) even the missing central interval \(-\delta/3\le q_0\le\delta/4\) is empty by the cones in (209). Integrate all polynomial time moments from \(-\delta\) to \(\delta\). By the exact crossing observation after (212) these moments are real analytic in the spatial ball. They vanish on an open subset, hence throughout, and determine the distribution. In particular on the common external box \(U\)
\[
                      C(q)=0\quad\text{near }q=0                           \tag{221}
\]
for every pair of components of \(W\).

This time use (204) to test component \(B\), between the vacuum and the external box, using \(3\) for the time derivative index. Take the smooth time average \(R^{-1} f(t/R)\) supported in \((-R/10,R/10)\) of integral one. Every commutator term in the integrated charge tends to zero. Indeed the Fourier tests are rescalings at scale \(1/R\) of Schwartz functions times fixed powers of \(R\), including the quadratic \(K_{3c}(\mathbf x,it)\). By (221) cut the tests off away from zero, where every fixed Schwartz seminorm tends to zero by arbitrary power decay. The commutator sign and Wick constants do not affect the zero. The jump identity therefore kills the time derivative of every component on the vacuum row on \(U\). This is the original vacuum row times energy, up to sign or a unit factor, and energy is bounded away from zero on a sufficiently small \(U\). Thus **all** components have zero vacuum measure in that open box.

This is impossible for \(m\) smaller than a fixed numerical \(r_*>0\). Indeed for all sufficiently small masses \(0<\mu<3r_*\), the point
\[
               \big(\sqrt{(h/4)^2+\mu^2},-h/4,0,0\big)
\]
lies in \(U\), by continuity, with energy below \(h\). Choose \(r_*<1/4\) this small. If \(m<r_*\), Theorem 21 supplies positive timelike support of some component of invariant mass less than \(3r_*\). A point in the open band can be taken in the support, since the band has positive measure. Boost it to the indicated point. The union of the component supports is invariant by the invertible tensor law, so the zero on \(U\) is a contradiction. This proves that (208) is impossible on an unbounded sequence, and establishes the asserted numerical monic bound for small \(m\).

### Returning to the full polynomial norm

**PROVED.** Restore \(b\). For \(r_*\le m/b<r<1/2\) the proof of (191) has uniform exponential constants by using \(a=r_*^2\) as the lower endpoint for the root bound, and (187) with the given \(r\). For \(m/b<r_*\) use the proof just given. Hence \(h_j\ge e^{-C_r j}\) for all sufficiently large \(j\), with each \(h_j>0\) by Theorem 21. For a polynomial \(Q\) of degree at most \(n\) expand in the monic orthogonal polynomials \(P_j\), including \(P_0=1\). Orthogonality of the minimizers to lower degrees follows by varying their lower coefficients. Their coefficient sums are at most \(2^j\), as for (208). Cauchy–Schwarz therefore gives
\[
         \sum |Q_j|\le
         \|Q\|_{L^2(\nu_b)}
                     \left(\sum_{j=0}^n 4^j/h_j\right)^{1/2},
\]
where \(Q_j\) are the original power coefficients. The sum on the right grows at most exponentially with the indicated uniform rate after absorbing the fixed initial part. This proves (207). For the periodic assertion, if \(m<rb\) then \(m_\xi<rb\) on a nonempty open set of positive measure. Almost every phase there satisfies the personal bound for all sufficiently large \(n\), with the same exponent. The conditions can be tested on countably many polynomials with rational real and imaginary coefficients, so the sets of phases satisfying them from a specified index on are measurable by the measure argument after (190). One such set has positive measure. Integrate there and absorb its fixed mass into the exponential by increasing \(D_r\). This proves the periodic statement.

**ARGUED.** There is no longer a price for the reciprocal of \(P_n(0)\). A single order of the commutator would have given only one of the two local factorizations. A missing band away from zero would help in drawing a contour, but I have no deduction of (208) or of a gap from such a band alone. Nor have I proved smallness of any of these polynomial norms for Yang–Mills. The test can tolerate many exceptional low masses only if the rest of the measure is correspondingly small. A low spectral continuum with substantial weight will typically defeat it.


## An obstruction specific to the proposed missing-band shortcut

**ARGUED.** It is tempting to use a real gap in the mass spectrum in place of the very small norm (208). For the analytic-continuation argument one might reason that a shifted hyperboloid of a low mass would eventually intersect the gap on boosting, so its coefficient in a causal commutator must vanish. The following exact example shows why that reasoning needs another input. The real branches can bend. I specify precisely how much of the problem the example models.

### An explicit two-tensor test of the inference

**PROVED, example at the level of one commutator with external momentum.** Fix a positive number \(A\) in **squared mass** units. Let \(p=(M,\mathbf0)\) with \(0<M^2<A\) as small as desired. Write \(q=(q_0,\mathbf k),\ s=q^2,\ r=p-q,\ t=r^2\). Put
\[
       D(q)=(A-s)(A-t)-A(A-M^2),\qquad
       C(q)=\sum_{D(q_0,\mathbf k)=0}
                       \frac{\delta(q_0-\omega)}{\partial_0D(\omega,\mathbf k)} ,
                                                                            \tag{222}
\]
where the sum is over the distinct real roots \(\omega\) in the first variable, with spatial Lebesgue measure. Set \(w=q_0-M/2\), \(l=|\mathbf k|\). The four roots have
\[
                     w^2=l^2+A+M^2/4\ \pm\sqrt{A^2+M^2 l^2}.
\]
Indeed \(D=(A+l^2-M^2/4-w^2)^2-M^2w^2-A(A-M^2)\). The lower squared value is at least \(M^2/4\), since \(\sqrt{A^2+M^2 l^2}\le A+M^2l^2/(2A)\). Thus all roots are simple, smooth, polynomially bounded with polynomially bounded reciprocal derivatives for fixed \(M\). The distribution changes sign under \(q\mapsto p-q\).

For \(w>0\) one has \(q_0\ge M\) and \(s\ge t\). On the lower branch,
\[
             s=A+M^2/2+Mw-\sqrt{A^2+M^2 l^2}
               =A-\frac{A(A-M^2)}{A-t}.
\]
Here \(A-t=\sqrt{A^2+M^2 l^2}-M^2/2+Mw\ge A\). Hence \(M^2\le s<A\). On the upper branch the square root has plus sign in the formula for \(s\), so \(s>2A\). Thus \(q\) is future timelike with squared mass outside \((A,2A)\). For \(w<0\) exactly the exchanged statement holds for \(r\). This is the two-order spectral restriction (209) with the same fixed open band missed in **both** orders.

The inverse transform \(c(x)\) of \(C\) is causal. Here is a direct proof. For fixed \(\mathbf k\), the sums \(\sum_\omega\omega^j/\partial_0 D(\omega,\mathbf k)\) equal zero for \(0\le j<3\) and one for \(j=3\). This follows by interpolating \(y^j\) at the four roots with the Lagrange polynomials and comparing cubic coefficients, since \(D\) is monic. Thus the first four time data, through the third derivative, are supported at the spatial origin. Use \(\square=\partial_0^2-\sum_i\partial_i^2\). With the inverse waves of (209), the equation \(DC=0\) gives the coupled system
\[
           (\square+A)c=v,\qquad
           (\square+2iM\partial_0+A-M^2)v=A(A-M^2)c .
\]
All initial data for this pair are supported at the origin. Smooth them and the solution in the spatial variables by a compact mollifier of radius \(\epsilon\). For a backward light cone integrate the sum over the two fields \(u=c,v\) of
\(|\partial_0u|^2+|\nabla u|^2+|u|^2\) over the contracting ball. The boundary terms are nonpositive, since the cross flux is at most the sum of the two derivative squares. In the interior integrate by parts and use the equations and \(2|ab|\le |a|^2+|b|^2\) to bound the derivative of the integral by a constant times that integral. Starting at time zero with a ball disjoint from the smoothed initial support gives zero all the way to the vertex by the integrating factor. Reverse time for negative times. The solutions used here are smooth after spatial mollification by the root bounds and their Fourier formulas. Letting \(\epsilon\downarrow0\) proves the causal assertion.

One can even include the symmetric conserved tensor, the traceless derivative and a nonzero charge. Use metric \(g=(+---)\). Fix any nonzero symmetric spatial traceless polarization \(E^{ij}\), extended by zero in the time row and column. Define
\[
 \begin{split}
  N^{ab}(q)&=2A p^a p^b+(t-2A)(q^a p^b+p^a q^b-g^{ab}p\cdot q),\\
  Z^{ab}(q)&=(s\delta^a_i-q^a q_i)(s\delta^b_j-q^b q_j)E^{ij},\\
  C_{JJ}^{ab,cd}(q)
       &=\big[N^{ab}(q) Z^{cd}(r)+Z^{ab}(q) N^{cd}(r)\big]\,C(q).
 \end{split}                                                               \tag{223}
\]
For \(N(r),Z(r)\) interchange \(s,t\). One has \(q_a Z^{ab}=0\) and \(q_a N^{ab}=p^b D\), since \(D=2A p\cdot q+s(t-2A)\). Thus this is conserved on both legs and antisymmetric on exchanging the legs and \(q,r\). Polynomial multiplication preserves causality and the support restrictions. Apply the Wick version of (183) on each leg, namely
\[
                   V^{ab}\longmapsto sV^{ab}
                            +(q^a q^b-g^{ab}s)\operatorname{tr}_g V/3
\]
on the first leg, and the analogous map with \(r,t\) on the second. The resulting \(C_{WW}\) is still causal and conserved and is traceless on each leg.

To check the charge, first act only on the second leg, calling the result \(C_{JW}\). At \(\mathbf k=0\) the first time row of \(Z(q)\) vanishes. There \(N^{0b}(q)=p^b D(q)/q_0\) as a polynomial identity. The only surviving root in (222) is zero, which is simple. At that root the second-leg image of \(Z(p)\) is \(M^6 E^{cd}\). Consequently
\[
                 C_{JW}^{0b,cd}(q_0,\mathbf0)
                                 =p^b M^6 E^{cd}\,\delta(q_0) .             \tag{224}
\]
In real space, up to common Fourier normalization this is a constant nonzero total time charge for \(b=0\) and a suitable polarization entry. It is visible also after the first-leg derivative using the quadratic weight. Indeed denote that real-space column by \(J^{ab}\), its trace by \(\tau\) and its first-leg image by \(W^{ab}\). At time zero the weight \(K_{0c}\) in Minkowski signs has only the entry \(-|\mathbf x|^2/2\). Write \(\Delta_x\) for the spatial Laplacian. By conservation
\[
        W^{00}=-\partial_i\partial_j J^{ij}+\Delta_x J^{00}
                                      -\Delta_x\tau/3 .
\]
Thus integrating \(-|\mathbf x|^2 W^{00}/2\) gives the integral of
\(\sum_i J^{ii}-3J^{00}+\tau=-2J^{00}\). Spatial integrations by parts are legitimate since the time slices are smooth in time as distributions by (222) and compactly supported in space by causality. This verifies the same nonzero quadratic charge mechanism, up to the sign of the Wick convention.

**ARGUED, limit of the example.** This is a distributional counterexample to inferring incompatibility from causal support, the two order restrictions with a fixed missing band, conservation, exchange, spin and the displayed charge alone. The same \(A\) works for a sequence \(M\downarrow0\). I have not constructed even one positive Wightman hierarchy containing these amplitudes. There is no joint positivity or consistency proof for different choices of the external state. It is therefore **not** a counterexample in Yang–Mills or even to the unrestricted one-band question in vacuum theories. In particular this example does not meet the premise of the polynomial argument.


## An angular current made from a single spatial curl

**ARGUED.** The issue in (202) suggests changing the *order of differentiation of the charge*. Two derivatives suffice to kill the scalar channel in a symmetric tensor. With only one derivative the result need not be symmetric. The extra indices permit an angular charge. This both retains the cancellation and restores a dimensionless test. The observed component is particularly simple. It has no trace subtraction and **no matrix elements at zero transverse momentum transfer**, including between distinct states with those two momentum coordinates equal.

### Theorem 26. A one-scale spin-two test

**PROVED under the assumptions of Theorem 23.** In the Euclidean conventions above set \(d=4\),
\[
 \begin{split}
      B_{bc}&=J_{bc}-\delta_{bc}\tau/(d-1),\\
      C_{ab,c}&=\partial_a B_{bc}-\partial_b B_{ac},
        \qquad Z=C_{12,3}=\partial_1 J_{32}-\partial_2 J_{31}.
 \end{split}                                                              \tag{225}
\]
Here \(C\) is a field, not the earlier scalar correlation. Write
\(V(L)=\|S_Z(L)\|\). One has, with positive **numerical** constants,
\[
 \boxed{\qquad L^5 V(L)\le c_5\quad\Longrightarrow\quad
                          m\ge 1/(2L).\qquad}                               \tag{226}
\]
The bound holds also for \(p(\Delta)Z\) with **arbitrary** real polynomial \(p(0)=1\), and with a strict margin for arbitrary smooth signed radial smearings of total one as in (198). All scalar improvements in (193) vanish from these tests. On a vacuum leg \(Z\) has only the positive-mass spin-two part of \(J\). With \(\mu_Z\) defined as in (18), using the Hermitian \(iZ\) and its reflected adjoint,
\[
                         m\le\mu_Z\le 2m .                                  \tag{227}
\]
For \(0\le m<\infty\) there is a further absolute bound, again allowing \(p\) of unrestricted degree,
\[
    L^5\max_{a,b,c}\|P_+ S_{p(\Delta)C_{ab,c}}(L)P_+\|
          \ \ge\ c'_5(1+mL)^{-5}\exp(-2mL).                                \tag{228}
\]
In particular the optimum of the left side has exact rate \(m\) with the divisor \(2L\) as in (195).

### Two exact charges of the first derivative

**PROVED.** The tensor \(C\) is antisymmetric in \(a,b\), has vanishing cyclic sum, every metric trace zero and \(\partial_c C_{ab,c}=0\). These follow respectively by subtraction, symmetry, \(\partial_b B_{ab}=\partial_a\operatorname{tr} B=-\partial_a\tau/(d-1)\), and commuting derivatives. Also \(\partial_a C_{ab,c}=W_{bc}\). For a scalar improvement the change to \(B\) is just a Hessian, which disappears. The following calculation is in separated readings with \(\chi\) as in (184).

For a constant vector \(G\), or for \(G=g x\) with \(g\) skew, take respectively
\[
 F_{ab}=x_aG_b-x_bG_a
  \quad\text{or}\quad F_{ab}=x_aG_b-x_bG_a+\tfrac12|x|^2g_{ab}.
\]
Write \(\partial_c F_{ab}=\delta_{ca}G_b-\delta_{cb}G_a+H_{cab}\). The remainder \(H\) is zero in the first case and is \(x_a g_{bc}+x_b g_{ca}+x_c g_{ab}\) in the second, totally antisymmetric. Thus the local current
\[
            D_c=-\frac{1}{2(d-2)} F_{ab} C_{ab,c}
 \quad\text{satisfies}\quad
    \partial_c D_c=0,\qquad
       -\int(\partial_c\chi) D_c
                         =-\int(\partial_c\chi)G_b J_{bc}.                 \tag{229}
\]
Indeed the contracted derivative of \(F\) against \(C\) vanishes by the traces and cyclic sum. To check the integral with its sign, start with
\[
 \frac12\int\partial_c\chi F_{ab}C_{ab,c}
 =-\int\partial_a\partial_c\chi F_{ab}B_{bc}
                   -\int\partial_c\chi(d-1)G_b B_{bc}.
\]
The trace subtraction in the first term contracts to zero by skew symmetry. Move the \(c\)-derivative there, using conservation of \(J\). The result is \(\int\partial_a\chi(G_b J_{ba}-G_a\tau)\). The trace term cancels the remaining trace contribution, leaving \(-(d-2)\int\partial_c\chi G_b J_{bc}\), as required. These equalities use only tests with derivatives away from the other points. Under \(p(\Delta)\) use (229) with the changed stress and apply the affine flux calculation following (195). Thus **both** translation and rotation have the exact original normalization.


### Why the curl suffices

**PROVED.** The Lorentz transforms of the one component \(C_{12,3}\) span all the components needed in the proof. Here is a real linear-algebra verification after the fixed Wick factors, with \(t\) now the time index. Consider any complex tensor with the stated algebraic symmetries in signature \(+---\) for which the indicated component in every frame vanishes. In each frame \(C_{ij,t}=0\) for spatial \(i,j\). Differentiate a boost along \(i\), \(i\ne j\), giving
\[
                              C_{tj,t}+C_{ij,i}=0 .
\]
Use the convention transforming arguments, with \(e_t,e_i\) varied to \(e_i,e_t\) respectively. The trace \(C_{tj,t}-\sum_i C_{ij,i}=0\) gives \(C_{tj,t}=0\). Thus \(C(u,v,u)=0\) for every timelike \(u\) and arbitrary \(v\), by scaling and antisymmetry. By polynomial identity it holds for all \(u\). Polarizing implies skew symmetry also in slots one and three. Total antisymmetry and the cyclic sum give zero. This annihilator argument in a finite-dimensional space proves the span claim. In particular, just as in (147), for some absolute \(C_h\)
\[
            \max_{a,b,c}\| S_{C_{ab,c}}(C_h L)\|\le C V(L).                  \tag{230}
\]
One can take a fixed finite list of frames. The argument works for \(p(\Delta)C\), and with the projections \(P_+\), which are invariant. In the following write \(C\) for the changed tensor too.

For later use, the finite list may even be taken from any open neighborhood of zero rapidities, together with spatial rotations. Indeed if the tests vanish there they vanish on all boosts by analyticity. More quantitatively use products of boosts and rotations for a fixed spanning list, multiplying all rapidities by \(\theta\) while leaving spatial rotations fixed. Select a maximal independent minor at \(\theta=1\). Its determinant is analytic at zero and is not identically zero. Thus for all sufficiently small positive \(\theta\) the coefficient cost of the span is at most \(C\theta^{-k}\) by cofactors, for a fixed finite \(k\). The heat dilation is at most \(e^{C\theta}\).

There is no spatial rotational scalar in these tensor components. In detail, an invariant tensor could have \(C_{ti,j}\) proportional to \(\delta_{ij}\), \(C_{ij,k}\) proportional to \(\epsilon_{ijk}\), and the two spatial vectors \(C_{ti,t}\), \(\epsilon_{kij} C_{ij,t}\) zero. This list follows by the spatial half-turns about coordinate axes followed by the quarter-turns. The trace and cyclic sum exclude the two coefficients. The space of components is spanned by infinitesimal spatial rotations applied to components. Otherwise a tensor annihilating that span would be invariant for the connected rotations, which the calculation just excluded. Fix one such finite linear expression for each component. All coefficients are numerical.

**PROVED, vacuum statement.** At timelike rest momentum the only possibly nonzero components apart from skew signs are \(C_{ti,j}\), proportional to the mass times \(T^{ij}-\delta_{ij}\sum_k T^{kk}/3\) by conservation and the Wick rule. This is exactly the spin-two part. The null calculation takes one extra step beyond (185). On the positive null cone denote the entries of the stress vacuum column by \(T^{ab}\), writing products of entries for their matrix measures. Use the already proved vanishing of the trace there. Put \(n_j=p_j/E\), and \(B_0(u)=\int e^{-uE}|T^{tt}|^2\). As in the proof of (185), differentiate boosts along \(j\) on the \(tt,tt\) measure with weight \(n_j e^{-uE}\) and sum. The change of the ratios sums to \(3-1=2\), and the change of the two tensor entries contributes \(4\) by conservation. This gives \(6 B_0+uB_0'=0\). Instead differentiate the real mixed \(tj,tt\) measure with weight \(e^{-uE}\) and sum. This gives
\[
                 4 B_0+2\int e^{-uE}\sum_j|T^{tj}|^2+u B_0'=0
\]
since the trace is zero. Subtract. Positivity and \(\sum_j n_j T^{tj}=T^{tt}\) now give \(T^{tj}=n_j T^{tt}\) as column identities. One can take densities of the matrix measure relative to the sum of its diagonal measures for this inference. To see the remaining components, this relation holds also with all indices and momenta transformed by any fixed boost by covariance. Use a countable sequence of rapidities tending to zero in each direction so all equalities hold almost everywhere together. Differentiating \(T^{tj}=n_j T^{tt}\) along \(i\) gives
\[
       T^{ij}+\delta_{ij}T^{tt}
          =(\delta_{ij}-n_i n_j)T^{tt}+2n_j T^{ti}.
\]
Hence the entire tensor is proportional to \(p^a p^b\) there. Its curl vanishes. This proves the claimed exclusion of all massless contributions. To obtain (227), zero on an invariant mass set for \(Z\) implies zero there for all the components by the same finite span as (230). Taking boosts identifies the infimum of the vacuum energy with that of invariant mass for this purpose. More explicitly if the infimum of the joint support of the **whole** column occurs at energies approached in a given frame, one also needs the one component arbitrarily close in energy. The span works with arbitrarily small boosts. A missing interval \(0<E<b\) for the single component therefore gives \(0<E<b'\) missing for the whole tensor for each \(b'<b\). Apply (20)–(25) now with the first, linear, choice of \(F\) in (229). The polynomial factor costs just one power of the displacement on the side and tail, so the proof at (185) applies verbatim with this charge. This proves (227) also after any fixed allowed polynomial.


### Closing the angular estimate

**PROVED.** Take \(E\le s=1/L\) and set \(b(E)=L^5\max\|P_E C_{ab,c}P_E\|\), using all components. Let \(w=L^5 V(L)\). Then \(b(s)\le C w\) by (230). We claim on \(s/2\le E<E'\le s\), \(d'=E'-E\),
\[
        b(E)\le C\big(N/(Ld')\big)^5
                 \big(b(E')^2+e^{-c_0 N} w^2\big) .                         \tag{231}
\]
For each label of \(C\) and a basis of spatial rotations apply the angular jump (99) with the quadratic coefficient in (229), then take the fixed linear combinations recovering each label. The jump has **no derivative on the right-hand label**. The curl transforms tensorially, including the index from a derivative. This follows by differentiation as for (193). At the side of the cylinder the divergence calculation is (229), so the derivative of the two branches agrees and contains only the derivative of the cutoff. On the vertical edges take \(h=2C_h L\), using (230) to supply all the sandwiches. In (149) applied with base length \(C_h L\) the angular growth factor is now at most \(C e^{6|y|}\) for two rank-three tensors. It is absorbed by the same exponential of the cosine with a changed absolute constant. Consequently the side derivative bound is \(C R^4 V(L)^2\) and the bound throughout the rectangle for each primitive is \(C R^5 V(L)^2\). The constants include \(e^{C C_h L E}\), bounded here by a number. The coefficient is quadratic in \((\mathbf x,z)\), so the remaining estimates are exactly those detailed at (205) for \(1,z/R,z^2/R^2\). Take \(T=K_0 N/d'\) and \(R=2T/\kappa\) with \(K_0\) enlarged to cover \(C_h\). This gives (231) on multiplying by \(L^5\). In particular the estimate has cost \((R/L)^5\), and does not require estimates on any components of \(J\).

With \(E_n=s(1+2^{-n})/2\), \(N=\lceil C_0(1+n)\rceil\) and \(A>10\), the same induction as at (197) gives \(b(E_n)\le C_1 w\,2^{-An}\) if \(w\) is sufficiently small. Indeed the fifth power costs \(C 2^{10n}\), the error coefficient can be made at most \(2^{-2An}\), and one takes \(C_1\) to cover the initial bound. Thus all component matrices vanish on \([0,s/2]\). In (138)–(140) use the **linear** choice of \(F\) with \(G=e_1\) in (229). The cost is \(O(R^4)\) there in place of \(O(R^3)\), with the same arbitrary derivative gains, and the translation is on all original letters. Changes of the origin of the linear coefficient are allowed by (229), as in (204). This proves (226).

For (228), \(Lm<1/2\) follows from (226) and (161). Otherwise use the intervals of version II at (205), now with all \(C\) in the two factors, and use \(h=2L\). Put \(w_+=L^5\max\|P_+ S_C(L)P_+\|\), the maximum over components understood, and \(b(E)\) as in (231) with \(0<H\le E\). Exactly the subtraction in (197) gives (231) with the last summand \(e^{-c_0 N+C(1+Ls)}w_+^2\), \(s=m+\min(m,1/L)\). Indeed the low positive part is integrated on the original segment with the bounded polynomial in \(\mathbf x/R,it/R\). The vacuum has distance \(m\) from this range as needed for the integrations by parts, and (161) bounds the full norms by \(e^{2Lm}\) times the compressed ones. Using \(N=\lceil C_0(1+Ls+n)\rceil\), the fifth power costs at most \(C(1+Ls)^5 2^{10n}\). The initial bound is \(e^{2Ls}w_+\). Thus a sufficiently small \((1+Ls)^5e^{2Ls}w_+\) forces exact zero on the final interval by the same induction. This contradicts the window assertion from (229) on \((m,m+\min(m,1/L)/2)\). This gives (228). The upper rate follows by retaining one unit of heat on the unmodified tensor.

**PROVED, exact rate also on the single component.** In (230) on the positive subspace take \(\theta=\theta_0/(1+mL)\) in its quantitative version and apply (228) at \(e^{C\theta}L\). The extra cost in the exponential is bounded by a numerical factor. Thus
\[
       L^5\|P_+ S_{p(\Delta)Z}(L)P_+\|
                      \ \ge\ c(1+mL)^{-5-k} e^{-2mL}.                      \tag{232}
\]
This gives the exact rate also for the infimum on the one component. The signed profile assertions follow by the operator norm Taylor argument at (198), which uses the same polynomial simultaneously on all the curl components. The lower bounds of course hold through the closure. These arguments do not force a fixed-order polynomial or a fixed basis of tests in the continuum.


### Corollary 4. One square, with the original stress and no derivatives

**PROVED.** There is a finite implementation with **fixed nonzero** spatial length and thickness. First choose a real smooth radial probability bump \(f\) of support of radius less than \(L/4\) in four dimensions, for example by dilation of a single fixed shape. Let \(D_{j,f}\) be the Hermitian width-\(2L\) slab with \(iJ_{3j}\) smeared by that bump about the middle in the continuum. Write \(\alpha_x\) for spatial translation of an operator by \(x\). Take the centered unit square \(Q\) in the \(1,2\) plane, with the boundary oriented positively. Form the **linear** circulation
\[
             A_Q(L)=\oint_{\partial Q}
                          \sum_j\alpha_{Lx}(D_{j,f})\,dx_j .                 \tag{233}
\]
It uses dimensionless line elements and the two tangential components. It is a signed sum of stress insertions, with no ordered product or holonomy on the square. For a numerical \(c_\square>0\),
\[
          \boxed{\quad L^4\|A_Q(L)\|\le c_\square
                         \quad\Longrightarrow\quad m\ge 1/(4L).\quad}       \tag{234}
\]
In particular ordinary longitudinal variations of the momentum density do not affect this test. Between spectral windows with equal momenta in directions 1 and 2 it vanishes by (225), or by direct integration around the square.

**Proof.** Use real spatial rotations \(U\in SO(3)\). All rotated copies \(A_{UQ}\) have the same norm. Let \(\boldsymbol C_f\) denote the spatial curl vector of the \(D_{j,f}\), where differentiation is of the physical displacement, so its normal component for \(Q\) uses \(iZ\). Norm derivatives exist by the strict heat margins and the cone bound. With \(n_U\) the rotated unit normal, the ordinary boundary integral theorem, or integration along parallel lines, gives
\[
                 A_{UQ}(L)=L\int_{UQ}\alpha_{Lx}
                                       (n_U\cdot\boldsymbol C_f)\,d^2x .
\]
At dimensionless transfer \(k=L(\mathbf p-\mathbf p')\) this has row multiplier \(L\,b_U(k)n_U^{\mathsf T}\), \(b_U(k)=\int_{UQ}e^{ik\cdot x}d^2x\). Changing the sign of \(k\) has no effect. With probability Haar on rotations, put
\[
             M(k)=\int |b_U(k)|^2 n_U n_U^{\mathsf T}\,dU .
\]
For an absolute \(c>0\),
\[
                              M(k)\ \ge\ c(1+|k|)^{-4} I .                  \tag{235}
\]
Indeed on a cap of normals of angular radius \(h=c_0/(1+|k|)\) about \(k/|k|\), using an arbitrary axis at zero, the projection on the plane has size at most \(c_0\). Hence \(|b_U|\ge1/2\) for every in-plane direction. The integral of \(nn^{\mathsf T}\) on the cap has eigenvalues bounded below by constants times \(h^2\) on the axis and \(h^4\) in the two perpendicular directions. This follows by integrating \(\cos^2 t\sin t\) and \(\sin^3 t\) for \(0\le t\le h\) and averaging the azimuth. This proves (235). In particular zeros of an individual square's Fourier transform cost only a power in this inversion.

All derivatives of \(b_U\) are bounded uniformly at each fixed order. Thus \(M^{-1}\) and its derivatives through any fixed finite order have at most polynomial growth by differentiating the inverse. We detail the operator norm implication to avoid treating a bounded pointwise multiplier as a bounded matrix operation. On a pair of spectral bands \(a\le LH<a+1,\ b\le LH<b+1\), \(a,b\) nonnegative integers, \(|k|\le a+b+2\) by the cone. Multiply
\[
                    M(k)^{-1} n_U\overline{b_U(k)}
\]
by a fixed smooth cutoff equal to one on twice the unit ball, dilated by \(a+b+2\). The inverse Fourier transform has \(L^1\) norm bounded by \(C(1+a+b)^D\) for fixed \(D\), uniformly in \(U\). Indeed integrate by parts with \((1-\Delta_k)^2\) and use the volume and the derivative bounds. Each such multiplier acts on this operator block by integrating its spatial translates at \(Lx\) against the inverse transform, at that same norm cost. The multiplier identities can be checked first on finite partitions of both joint spectra using representative points. The spatial unitaries converge uniformly on the bands for each fixed displacement as the diameters go to zero. The bounds on the integrals give the limit by dominated convergence. In particular composition multiplies the symbols there. Average these multipliers applied to the \(A_{UQ}\). The defining identity of \(M\) gives exactly the block of \(L\boldsymbol C_f\). Hence it costs at most \(C(1+a+b)^D\|A_Q\|\). Restoring two further heats \(e^{-LH}\) costs \(e^{-a-b}\) on the block. Absolute summation proves
\[
                  L\,\|S_{iZ,f}(2L)\|\le C\|A_Q(L)\| .                     \tag{236}
\]
The center and bump in the left member have just been padded equally on both sides. Now use (226) for the fixed radial smear, with a strict margin. This proves (234).

**PROVED, finite Wilson reading.** For a fixed positive integer \(L\), use in (106) one marked slab of width \(2L\) with the smooth tests
\[
                      f_j(y)=\oint_{\partial Q} f(y-Lx)\,dx_j               \tag{237}
\]
at its middle, pairing these with \(iJ_{3j}\) and summing. Here the fourth coordinate of \(x\) is zero. These are ordinary fixed compact tests, even in time. In the orientation chosen only \(j=1,2\) occur. With \(U_{\square,L}\) the resulting column root, a sufficient condition for the full positive gap in every character is
\[
                 L^4\liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
                                  U_{\square,L}\ \le c_\square .            \tag{238}
\]
The lower bound on the gap is \(1/(4L)\). There is no limit of shrinking bumps, shrinking differences, or rotated lattice orientations. To check passage use (108) then (96) with the extra padding and the two fixed smears. Their absolute weight sums are bounded at fixed \(L\). The uniform word estimates used for replacing tests follow as after (200), with a strict time margin. Phase localization and then removal of the slack give the upper bound on \(\|A_Q\|\) simultaneously for **all** characters. Spatial rotations were used solely on the limiting character. Similarly one can use the fixed tests \(-\partial_1 f,\partial_2 f\) on \(iJ_{32},iJ_{31}\) to implement (226) directly with the power five. Formula (237) has the advantage that it uses only bounded translates of the original bump.

**ARGUED.** This last test is one way to look expressly for a gain from cancellations. Estimating the four contributions by norms before summation returns to a single local momentum test. Moving to the transverse circulation deletes all gradient contributions, however large, and precludes any diagonal zero-mode term. The integral of each \(f_j\) alone is zero. I have no Yang–Mills upper bound of the required size on the column. The square is not a test of the area law for a Wilson loop.


## A spacelike response on the space generated by one field

**ARGUED.** The zero on the diagonal of (233) suggests a question further away from Euclidean operator bounds. Can one drop **both** the zero-transfer region and the whole timelike region from the measured matrix? Merely removing scalar and null contributions from its vacuum leg cannot do this. The test below instead removes the vacuum leg entirely. It uses only three-point data, and two of the three states in its matrix description are created by a *single* stress derivative each. The part to be tested lies a fixed distance from the light cone in units of the energy ceiling. A second change of frame, now in momentum space, is essential.

### Theorem 27. A necessary spacelike transition away from the cone

**PROVED under the assumptions of Theorem 26.** Use the original \(C\) of (225). In this section time is the first coordinate of real Minkowski momentum. Write \(\Pi(B)\) for the joint spectral projection on a Borel set, and let \(\mathcal K\) be the reducing space for translations generated by the vacuum columns of the components \(C_{ab,c}\) with any positive heat, including all their translates. Equivalently take the closed span of their joint spectral projections. The same space results with every positive heat since the multiplier can be undone on bounded ranges. It is orthogonal to the vacuum and to the massless spectrum, and is invariant under Lorentz transformations by the law at (146). Put \(P(B)=\Pi(B)|_{\mathcal K}\), also viewed as an orthogonal projection on the full space.

There are numerical \(0<\lambda_0,\lambda_1<1\) with the following property, for **every** physical energy \(b>0\). If \(m<\lambda_0 b\), there exist bounded open momentum boxes \(B_1,B_2\) with
\[
 \begin{split}
       &0<p^0_i<b\quad(p_i\in\overline B_i),\\
       & (p_1-p_2)^2<-\lambda_1^2 b^2
             \quad (p_i\in\overline B_i)
 \end{split}
\]
such that
\[
                     \boxed{\quad P(B_1)\, Z(0)\,P(B_2)\ne0 .\quad}        \tag{239}
\]
Here \(Z=C_{12,3}\) with the fixed Wick convention. Even the requirement of one particular middle component is legitimate. The constants here are qualitative universal numbers constructed by a finite chain of neighborhoods. No useful size for them is asserted.

**PROVED, meaning as a test.** One may impose also a fixed positive lower bound on both \(p_i^0/b\), decreasing \(\lambda_1\) or the bound if necessary. On the cone one has \(-(p_1-p_2)^2\le4p_1^0p_2^0\), so this follows by shrinking about support points. To test (239) it suffices to test matrix elements between the projected, heat-damped **one-field** vectors and their translates, using all components for these two outer vectors. This is precisely a support question about ordered three-point functions. Indeed, on bounded joint sets the two intervening spectral multipliers can be tested by smooth functions supported in the prescribed boxes and approximated strongly up to the projections. A countable union of smaller boxes, smooth cutoffs and a dense list of translates suffice. The fields in the middle are bounded matrices there, and translation characters span densely in the scalar \(L^2\) of a finite measure by Fourier uniqueness. Equivalently use the Fourier–Laplace transforms of the two increments as at (209). No reconstruction of scattering states or evaluation at a sharp momentum is needed. A hole in this particular collection of **spacelike transfers**, with its indicated size, would give a positive gap even if the positive vacuum measure seen in (186) is hard to estimate. An arbitrary narrow missing band is not what (239) says.


### The compact continuation needed for (239)

**CITED for method.** The two geometric devices below are versions of the real double cone and complex hyperbola arguments of [Bros and Epstein](https://arxiv.org/pdf/hep-th/0107240#page=9), pp. 9–13, `scratch/pdf-BE/009.txt` 1–35, `010.txt` 5–11, 36–41, `011.txt` 1–9, `012.txt` 1–56, `013.txt` 1–15. The global hypothesis of coincidence for **all** spacelike momenta in their Property C is unavailable here. In particular taking the time boundary of a low-energy compression as if covariant under arbitrary boosts would be invalid. I prove the compact version, including what happens at the vertex, since the energy and separation conclusions use this distinction.

**PROVED, a double cone.** Let \(F_\pm(q)\) be two holomorphic functions on the tubes \(\Im q\in\pm V_+\) with the boundary bounds and distributional jump of (211). They may be bounded-functional-valued with those estimates. Where the jump is zero in a real neighborhood we have a common holomorphic continuation, with the neighborhood size for an interior box determined by geometry alone. This follows from the exact case of (211)–(212). Equivalently smooth in the real variables, glue first in complex time where the two smoothed boundary values agree, and use the circle weight and Chebyshev expansion there, with bounds uniform in smoothing on a smaller complex box. In particular an open neighborhood of coincidence about the entire segment
\[
                \{(q^0,\mathbf a): |q^0|\le r\},\qquad r>0,
\]
implies coincidence for \(|q^0|+|\mathbf q-\mathbf a|<r\).

Here is a proof of this last implication. Work along any fixed spatial unit vector about \(\mathbf a\), with displacement \(x\) along it and small real displacements \(k'\) in the other directions. Write \(u=q^0+x,\ v=q^0-x\). On the real square \(|u|,|v|<r\) use coordinates
\[
              u=r\tanh(z+\eta),\qquad v=r\tanh(z-\eta).
\]
For \(\eta\) real, the values at \(0<\pm\Im z<\pi/4\) lie in the corresponding tubes, since both imaginary parts have the required strict sign. As \(\Re z\to\pm\infty\) the two coordinates go to the same respective endpoints \(\pm r\). On any fixed compact range of real \(\eta\), choose \(R\) so large that the two ends \(\Re z=\pm R\) lie strictly inside the endpoint crossing neighborhoods for \(|\Im z|\le\pi/8\). This uses the exponential formula for \(\tanh\), uniformly for the bounded shifts. For every nonnegative integer \(j\) integrate \(z^j F\) around this rectangle. Use the upper and lower functions on their respective horizontal edges and the common continuations at the ends. The result is analytic in \(\eta\) on the compact interval, since the tubes have strict margins on the horizontal edges including their endpoints. It vanishes near \(\eta=0\) by the original crossing, for \(k'\) sufficiently small. For this assertion the interior of the rectangle is covered by the two tubes and the real crossing, and the whole real segment with \(x\) small lies inside that crossing. Thus all the integrals vanish throughout the interval, taking the interval to contain zero.

The jump in the new real coordinates is the original distributional jump pulled back by this diffeomorphism. One justification for taking this boundary is as follows. At \(z=t+i\delta\) the imaginary velocity is the future timelike derivative in \(t\), uniformly interior on the fixed real compact. Deform this approach to the one with real part equal to the real map and imaginary part \(\delta e_0\) by interpolating the two displacements. The intermediate imaginary parts stay a fixed multiple of \(\delta\) inside the cone for \(\delta>0\). To see equality after testing, change real variables to the original real coordinates and extend the smooth compact density in those coordinates by its Taylor polynomial in the imaginary directions, matching the Cauchy–Riemann equations to order \(N+1\) where the tube bound costs at most \(|\delta|^{-N}\). Explicitly use \(\sum_{|\alpha|\le N+2}(iy)^\alpha\partial^\alpha f(x)/\alpha!\) at \(x+iy\), including the real Jacobian in \(f\). Stokes on the interpolating surfaces for the product of this extension with \(F\) and the holomorphic volume form costs \(O(|\delta|^{N+1}|\delta|^{-N}|\delta|)\) or less, with compact support and bounded derivatives of the maps. The density and volume pullback at the displaced endpoint differ from the desired real test by \(O(|\delta|)\) in every fixed smooth seminorm. To justify dropping this difference, the boundary families in the new variables have a uniform distribution bound on compacts. Indeed at fixed real \(\eta,k'\), a holomorphic function of \(z\) with this power bound has an \((N+2)\)-fold primitive bounded and continuous up to the smaller real interval. Integrate from an interior point horizontally at fixed height and then vertically, using the iterated kernel \((z-w)^{N+1}/(N+1)!\) on the vertical segment. Its product with the bound is integrable uniformly even at the real edge. Integration by parts against the real test gives the uniform distribution bound. This also applies on the lower side and supplies the assertion for real coordinate changes of this kind.

Therefore the integrals test all the \(z\)-moments of the jump, up to sign. After localization in the other variables it is a compactly supported distribution in the real segment away from the endpoints, so the moments determine it as after (212). This proves zero throughout the indicated real square with small transverse offsets. Each point in the double cone is in one of those squares. The local crossing statement restores holomorphy there. In particular, if \(|\mathbf a|<r\) there is a neighborhood of the **origin** with zero jump.

**PROVED, finite tube completion.** We need a local version of taking a convex hull of imaginary parts. Let \(B\subset\mathbb R^j\) be connected open, with base point \(y_0\). To continue from
\[
                     |\Re z|_\infty<D,\qquad \Im z\in B                     \tag{240}
\]
to a neighborhood of any prescribed compact box of real parts and compact set of imaginary parts interior to \(\operatorname{conv} B\), it is enough to have \(D\) sufficiently large but **finite**. The continuation agrees on prescribed compact overlaps in the original tube. Finitely many compact connecting paths can be included in the target. Only a bounded connected portion of the base is needed. Additional holomorphic parameters can be kept on smaller compact neighborhoods.

For a proof take the entire approximants as \(N\to\infty\)
\[
 (N/\pi)^{j/2}\int_{[-D',D']^j}
    F(X+i y_0)\exp\!\left[-N\sum_\ell(z_\ell-X_\ell-i y_{0,\ell})^2\right]dX ,
                   \qquad D'<D .                                          \tag{241}
\]
On prescribed compact regions of the original tube shift the integration box along paths from \(y_0\) to \(\Im z\) in \(B\). The side integrals are exponentially small if the distance of the target real parts from the faces exceeds the largest Euclidean imaginary displacement along those paths by at least one. This follows by taking real parts of the squares. The deformation follows by integrating the closed holomorphic top form on the swept box. A finite choice of paths with small terminal extensions covers the compact parameters. The shifted integral converges locally uniformly to \(F(z)\) by the ordinary Gaussian approximate identity.

For each interior convex-hull point \(y\) choose finitely many points of \(B\) with \(y\) interior to their convex hull. A smooth closed curve in \(B\) parametrized on the unit circle has mean \(y\) if we put plateaus at those points and join them by smooth paths constant near their ends, using a sufficiently small fixed fraction of the total parameter length for the paths. Indeed the remaining mean required of the plateaus stays interior, so positive lengths can be assigned to them. Extend this imaginary boundary data to a holomorphic disk with prescribed real center. For Fourier coefficients \(c_k\) of the boundary data use \(i c_0+2i\sum_{k>0}c_k \zeta^k\) plus the real center. Smoothness gives uniform convergence up to the boundary. Its real parts are bounded. Small translations give nearby centers with boundaries still in the original tube. Use finitely many such disks and their small translates to cover the target. Choose \(D'\) sufficiently large for the shifted-box argument on their boundaries. The maximum principle even gives uniform Cauchy convergence of (241) at these centers from convergence on the compact boundary sets. Include compact connections and the required overlaps in the same construction. This proves (240) with finite choices and works in the bounded-functional norm, since the scalar estimates are uniform. The construction needs the domain on just a neighborhood of the finitely many paths and compact sets used.


**PROVED, passing a hole between opposite null points.** In this lemma fix any real neighborhood of \((1,e_1)\), with \(e_1\) a spatial unit vector. There is a compact subset \(K\) of \(\{q:q^2<0\}\) such that if the jump vanishes on the given neighborhood and near \(K\), it vanishes on a fixed neighborhood of \((-1,-e_1)\). The conclusion and the choice of \(K\) use just the initial neighborhood and the tube geometry. They do not use the bounds of the functions or the distribution order. We include a little room about the compact spacelike boxes required in the construction when specifying \(K\).

Use \(u=q^0+q^1,\ v=q^0-q^1\) about the origin now. Initially take the other two spatial momenta \(k'\) zero. Use logarithms
\[
                      X=\log(u/2),\qquad Y'=\log(v/2).
\]
The tubes give holomorphy over the following squares of imaginary parts,
\[
 \begin{split}
 &(2j\pi,2j\pi+\pi)\times(-2j\pi,-2j\pi+\pi),\\
 &(2j\pi-\pi,2j\pi)\times(-2j\pi+\pi,-2j\pi+2\pi),
                                          \qquad j\in\mathbb Z .             \tag{242}
 \end{split}
\]
These squares join via neighborhoods of their shared vertices \((l\pi,(1-l)\pi)\) by real crossing, since there \(u,v\) are real nonzero of opposite signs. For any **finite** width of real parts in (240) the real crossings needed here are on a compact spacelike set. The connecting radius in the logarithms can be chosen independent of that width. In fact normalize \(u,v\) separately by their positive absolute values, scaling both transverse components by the reciprocal of the geometric mean of those values. This preserves the two cones. Require the zero on the inverse images of small closed real boxes of fixed size at the normalized spacelike points, inside the open spacelike region. Local crossing then gives open connecting disks of a fixed smaller size in the logarithms. The union of the required real boxes is compact for a finite width, and we may ask for a small closed enlargement still inside the spacelike set. Small complex \(k'\) may be retained on every **finite** collection of compact sets, by the strict tube and crossing margins. Thus first the connected base in (242) may be specified, then the finite width, then \(K\).

The convex hull contains \(0<\Im X+\Im Y'<2\pi\), since each parallel line there meets squares arbitrarily far in either direction. With \(w=X,\ z=uv\), choose \(Y'=\log(z/4)-w\) with argument of \(z\) in \((0,2\pi)\). By (240) one obtains holomorphy over any prescribed compact part of \(w\in\mathbb C,\ z\notin[0,\infty)\), for a sufficiently large compact \(K\). This is a compact assertion. It does not yet include \(z=0\).

At \(w=0,z=0\) the original real hole gives a fixed product disk with \(|w|<2r_0,\ |z|<4r\), taking \(0<r_0<1\). Expand at \(w=0\) with coefficients \(a_j(z,k')\). On \(|z|\le3r\) they are bounded by \(C r_0^{-j}\). On the part with \(|\Im z|\ge\epsilon\), the continuation just proved with \(|w|\le12\) instead gives \(C_\epsilon 12^{-j}\). Indeed for \(z\) in the upper half-plane one may take \(0<\Im w<\arg z\) sufficiently small to see the original first tube near \(w=0\). For the lower half-plane use a small negative imaginary part and the second square of (242). Include these compact overlaps in the construction, using the strict angular margins away from the two real axes on the indicated compact. The expansions therefore agree.

For each \(|z_*|\le r/2\), take the sub-mean bound for the log modulus on the circle of radius \(r\) centered at \(z_*\). The fraction with \(|\Im z|<\epsilon\) tends to zero uniformly, since both crossings have uniformly nonzero vertical velocity. For small enough fixed \(\epsilon>0\), geometric interpolation gives \(|a_j(z_*,k')|\le C' 7^{-j}\), using scalar evaluations. The series now continues through \(z=0\) for \(|w|<6\), in particular about \(w=i\pi\). The real image of this center is \((-1,-e_1)\). To confirm agreement with **both** original tubes there, for \(z\) near \(-ir/4\) use \(w\) with imaginary part just below \(\pi\). Both \(u,v\) are in the upper half-plane. For \(z\) near \(ir/4\) take \(\Im w\) just above \(\pi\), with both in the lower half-plane. These are original squares in (242) and can be included among the overlaps. With \(w\) so chosen one may shrink these values of \(z\) toward zero inside the respective tubes. Holomorphic agreement therefore holds also arbitrarily near the final center, and then in a small ordinary box intersected with either tube by connectedness. The same holds for the transverse parameters, by the open overlaps. This proves real crossing at the negative point. In this argument one first selects \(r,r_0,\epsilon\), then uses (240) **away** from \(z=0\) on a compact set, and only then asks for the real spacelike zeros. In particular all required spacelike invariant magnitudes are bounded away from zero.


### Putting the two cuts on the same three-point function

**PROVED.** Use dimensionless momenta for the moment. Put \(p_*=(1,e_2)\) with \(e_2\perp e_1\). Restrict the external ket in (209) to \(\mathcal K\) on a sufficiently small open box \(U\) about \(p_*\). For \(A,B\) any two components of (225) consider the jump
\[
            D_{AB}(q)=\mathcal F_x
                 \langle\Omega,[A(x),B(0)]\,P(U)\,\cdot\,\rangle            \tag{243}
\]
with the convention at (209). It has the stated tube representations by that proof, which used just polynomial energy bounds, tensor covariance and locality. For the curl all three follow by the earlier arguments, with only an extra derivative. External energy here is bounded by two. In the two possible orders in (209) the intermediate projection on the vacuum side can be taken in \(\mathcal K\) by its definition. Thus on any compact region of \(q,p\) in these ranges, either of the following conditions gives a neighborhood of zero jump if the corresponding spacelike transitions on \(\mathcal K\) are absent:
\[
              q^2<0,\qquad\text{or}\qquad (p-q)^2<0 .                     \tag{244}
\]
Here is the precise reasoning. In the first case the \(L\) order is absent by the vacuum spectrum. In \(R\) the intermediate momentum is \(p-q\), so the **other** letter \(A\) has spacelike transfer \(q\) up to sign. If the intermediate is in the forward cone and its energy is below the chosen ceiling, the missing compression kills this term. In the second case \(R\) is absent and in \(L\) the other letter \(B\) has spacelike transfer \(p-q\). Missing transitions on open boxes suffice by finite covers of compact subregions with strict margins and smooth partitions as at (209). Both endpoints in any such potentially contributing pair have positive energy bounded below on these compact spacelike transfer sets by the cone estimate after (239). This is why no vacuum-to-stress transition at spacelike momentum is being postulated.

Select the missing regions as follows.
1. First take fixed small closed neighborhoods of both \((1,\pm e_1)\). On them \((p-q)^2<0\) uniformly for \(p\) near \(p_*\), since its value at either center is \(-2\). Ask for missing transitions as in the second case of (244).
2. For the positive point \((1,e_1)\) take the compact spacelike set of (242) and the argument following it. Require the first case of (244) there, with the slight enlargement used in that proof. Then the jump is zero near \((-1,-e_1)\), with the size of a real box fixed by the geometry.
3. On the line \(\mathbf q=-e_1\) we now have both endpoint neighborhoods at \(q^0=\pm1\). Between them is only a compact portion of the **strictly spacelike** region left to cover, since \((q^0)^2-1<0\) on the interior. Require the first case there, with a small margin. Thus the jump vanishes in a neighborhood of a segment with center \(-e_1\) and time radius \(r>1\). The double cone just proved contains zero in its interior.

This fixed list of conditions makes (243) zero near zero on one external box \(U\), for every pair of labels. There are only finitely many components. Apply the linear translation charge of (229) with \(G\) in the time direction to each tested \(B\), between the vacuum and \(P(U)\), as after (221). The cutoff may be a smooth time average of integral one on \(|t|<R/10\), with spatial cutoff \(\chi(\mathbf x/R)\) and \(F\) evaluated at the corresponding imaginary time. The Fourier tests against (243) are Schwartz rescalings with fixed polynomial powers of \(R\) and converge to zero in every Schwartz seminorm after cutting out the hole. Thus the charge jump is zero. It equals the time derivative on the original tested letter up to a fixed nonzero Wick factor. Since the external energy stays away from zero, this gives
\[
                        \langle\Omega,B(0)P(U)\rangle=0
                              \quad\text{for every component }B.           \tag{245}
\]
Restriction to \(\mathcal K\) does not weaken (245) on a vacuum row of such a component.

Finally choose a finite ceiling \(D>2\) strictly above all external and possible intermediate energies in the compact list, and \(d_0>0\) strictly below all the required spacelike magnitudes \(\sqrt{-q^2}\) or \(\sqrt{-(p-q)^2}\) there. Make both choices with room for an additional small boost. If \(Z\) alone has no responses on the slightly enlarged energy range and slightly lowered transfer threshold, the span proof of (230) using small boosts and spatial rotations shows that every middle component is zero on the required boxes. Here one transforms both endpoint projections, using the invariance of \(\mathcal K\), and covers the transformed compacts by smaller boxes with strict margins. Spacelike squared length does not change. Increasing \(D\) and decreasing \(d_0\) once accommodates this argument.

Use physical unit \(b/D\) for the dimensionless momenta and set \(\lambda_1=d_0/D\), reducing it to be below one if needed. If (239) fails we have proved (245). But there is a numerical \(r_*>0\) so small that \((\sqrt{1+\mu^2},e_2)\in U\) for all \(0<\mu<3r_*\). If \(m<r_* b/D\), (227) provides a positive timelike support momentum of a vacuum component of dimensionless mass \(<3r_*\). A Lorentz transformation places it at the preceding point, and the union of the component supports is invariant. This contradicts (245). Taking \(\lambda_0=r_*/D\) proves (239). None of the bounds on the magnitudes of the transition amplitudes in (239) have been estimated **from below** by this proof. The zero test is exact.


## Arbitrarily narrow spacelike tests recover the exact threshold

**ARGUED.** There are two avoidable losses in (239). Its required missing region might be very wide, and the mass conclusion looks like a small fraction of an energy. A timelike curve in the **spacelike** region removes the first loss. Choosing the external state close to the very bottom of the relevant spectrum removes the second. There is also a way to ask for a flat zero at **one** spacelike invariant, using compactly tested distributions. This does not require the existence of form factors at specified sharp particle momenta.

### Theorem 28. Two spectral thresholds from the same momentum density curl

**PROVED under the same hypotheses.** Use two versions, \(i=1,2\), of the endpoint spaces and testing rows. Their bottoms are
\[
 \begin{array}{c|c|c|c}
   i&\mathcal H_i & B\ \text{for the vacuum row }\langle\Omega,B
                   & M_i=\inf\sigma(H|_{\mathcal H_i})\\ \hline
   1&\mathcal K&\text{components of } C & \mu_Z\\
   2& \Omega^\perp&\text{centered local words}& m .
 \end{array}                                                               \tag{246}
\]
The first identity follows from (227)'s component argument including small boosts. The words in row 2 are finite linear combinations of products of fields smeared in **real** spacetime by compact smooth functions, with vacuum mean subtracted. Use the original joint system of fields. They and their adjoints are total on the vacuum after including constants by the argument at (140), (146). In either version use the **same middle component** \(Z\), and write \(P_i(B')\) for joint spectral projection on the specified space.

Define \(\mathcal S_i(b)\) as the closed support of spacelike magnitudes
\(\rho=\sqrt{-(p-r)^2}>0\) of this middle matrix with \(0<p^0,r^0<b\), taking closure **inside** \((0,\infty)\). Precisely, to omit an open interval \(I\) means that every \(P_i(B_1) Z(0) P_i(B_2)\) is zero on box pairs as in (239) with all these magnitudes in \(I\) and the two energies strictly between zero and \(b\), including on the closures. The complement of the support is the union of all such omitted intervals. This is also the support detected by the scalar tests below.

There is a numerical \(c_0>0\) such that for \(i=1,2\) and every \(b>M_i\),
\[
              \boxed{\quad (0,c_0(b-M_i))\subseteq\mathcal S_i(b).\quad}    \tag{247}
\]
Consequently, with the infimum of the empty set interpreted as infinity,
\[
 \begin{split}
      b_i(\rho)&=\inf\{b>0:\rho\in\mathcal S_i(b)\},\\
      \max\{\rho/2,\sqrt{M_i^2+\rho^2/4}\}
            &\le b_i(\rho)\le M_i+\rho/c_0,\qquad
                 \lim_{\rho\downarrow0} b_i(\rho)=M_i .                     \tag{248}
 \end{split}
\]
In the lower bound every joint support point has invariant mass at least \(M_i\) by invariance of the space and boosts, including the zero-bottom case. Thus \(|\mathbf p-\mathbf r|\le2\sqrt{b^2-M_i^2}\) for contributing boxes in the limit of small boxes. If a box pair has nonzero compression, it contains arbitrarily small pairs with nonzero compression, by partition and taking smaller interior sets in the spectral limit. This proves the lower bound. The upper bound follows by taking \(b>M_i+\rho/c_0\). In particular one can recover the **full mass** from interior-to-interior matrix elements, separated from both the energy diagonal's zero four-transfer and the entire timelike cone, with no determination of the vacuum weight at that mass. A fixed interval omitted below \(b\) in version 1 gives \(m\ge (b-\rho/c_0)/2\) for any \(\rho\) in that interval by (227), and version 2 gives \(m\ge b-\rho/c_0\). The implication is useful when the right hand side is positive.

**PROVED, stronger scalar version.** Take \(\psi\in\mathcal H_i\) of bounded energy, a row as in (246), and an arbitrary complex smooth compact test \(g(r,p)\) in
\[
          0<r^0,p^0<b,\qquad (p-r)^2<0 .
\]
Use the distribution in the **one real variable** \(\rho>0\) specified on smooth compact tests \(\phi\) by
\[
 \int\phi(\rho)\,dT_{B,\psi,g}(\rho)
       =\int g(r,p)\,\phi(\sqrt{-(p-r)^2})\,
             \langle\Omega,B\,P_i(dr) Z(0) P_i(dp)\psi\rangle .              \tag{249}
\]
Integration on the right has the separated-multiplier meaning at (209). In particular it is not the assertion of a finite-variation measure on the product of the two spectra. Each (249) has a **smooth density** on the spacelike line. At each \(\rho\) in (247) at least one of these densities has a **nonzero derivative of some finite order**, allowing order zero. Hence throughout that interval the radii where all the densities vanish in value have no accumulation point **inside** it. Otherwise successive difference quotients, or the Taylor expansion at a first nonzero derivative, would contradict the assertion at an accumulation point. There is no claim of a universal lower bound on a density. The finite order can depend on the theory, \(b\) and the radius.

### Smoothness and the meaning of the spectral tests

**PROVED.** For either version take
\[
                 D(q)=\mathcal F_x
                     \langle\Omega,[A(x),B]\,\psi\rangle ,
\]
where \(A=Z\) or another component, and \(\psi\) is in the indicated bounded range. In the spacelike region \(q=p-r\) only the negative of the second order occurs. For row 1 this was proved at (243). For row 2, (139) gives the graph bounds and summability, also for products of smeared fields. The commutator is supported in the **union of the double cones through the compact supports** of the smears, by locality and the product rule on the graph domain. For specificity, the real-time commutator of two fields smeared at mutually spacelike separation vanishes on the common word domain by the Wightman identities, and extends by the graph bounds and density at (146). Locality here can also be obtained for all the field pairs by the argument at (148), first for a strictly spacelike pair with a small neighborhood and then with test functions and graph limits. For the latter argument the finite-dimensional boost matrices on each fixed set of labels are bounded at every fixed boost, which is all that is needed. The enlarged past and future cones fit inside translates of the ordinary respective cones. Split the tempered distribution into future and past parts, for instance by a smooth cutoff in time equal to one for times greater than one and zero below minus one. Each part is then supported in a translate of its corresponding cone, enlarging the translation to cover the bounded middle. Fourier transformation gives the very same tubes with polynomial boundary growth on bounded sets. Translating a cone only costs a bounded exponential there. The enlargement can depend on \(B\). It does not change the geometry of continuation. Subtracting the mean makes the intermediate vacuum component vanish. Both endpoint projections in (249) are thus legitimate in (209)'s argument.

Here is a local proof of the needed smoothness, including the flatness implication used below. Parametrize spacelike \(q\) by a direction \(n\) on the spatial unit sphere, real rapidity \(z\) and logarithmic radius \(w\) relative to a prescribed \(\rho_*>0\),
\[
            q=\rho_* e^w(\sinh z,\ \cosh z\,n).                             \tag{250}
\]
In this formula the two null variables along \(n\) are \(\rho_* e^{w+z},-\rho_*e^{w-z}\). On compact real coordinate sets the functions \(F_\pm\) of the causal splitting are holomorphic in \(z,w\) for small imaginary parts with \(\pm\Im z>|\Im w|\), \(n\) real. They have a uniform bound of the form \(C|\Im z|^{-N}\) on \(|\Im w|\le|\Im z|/2\). In fact the imaginary displacement has both null components of the appropriate strict sign, by the sine formulas, with a common margin on those compacts. Pullback of the jump is valid as in the double cone proof, using the timelike \(z\)-direction. It is a smooth function of \(w,n\) with values in distributions in real \(z\). Indeed derivatives of any fixed order on the two sides satisfy power bounds by Cauchy estimates in the indicated variables, allowing small complex variations in a real analytic chart of \(n\) too. Integrate sufficiently many times in \(z\) as in that proof to get uniform distributional boundary limits, also for the fixed parameter derivatives. Integration in the parameters or the fundamental theorem of calculus then gives smooth dependence. The bounds hold in the external dual norm.

A smooth compact \(g(p-q,p)\) multiplier, including dependence on the external generators, is legitimate in this argument. Expand in the bounded external variables with a larger smooth cutoff as after (209). The coefficients and each of their fixed \(q\)-derivatives decay faster than every power of Fourier index. Each external character has norm one, so the distribution estimates with the needed finite parameter derivatives remain summable. On \(q^2<0\) this is exactly the tested second order. Integration in real \(z,n\) on compact sets, including the smooth change-of-variable Jacobian and a partition of unity, gives the asserted smooth densities in \(\rho=\rho_* e^w\). This argument does not assume any invariant mass density for vacuum-to-field states.

The union of supports of these tests, closed in the positive line, is \(\mathcal S_i(b)\). Vanishing of the box matrices implies vanishing of all the tests by covers and separated expansion. Conversely if the tests vanish on an open interval, take \(g\) to be products of cutoffs inside an admissible box pair and \(\phi=1\) on the compact radii in use. In version 1 the cutoffs applied to the vacuum rows of the components are total on the left box, by joint spectral generation. In version 2 use totality of the centered rows and interior cutoffs tending strongly to the projection. The right legs are arbitrary on their box by the same cutoffs. This proves zero of the compressed matrix.


### A flat zero implies a hole

**PROVED.** Suppose all the densities in (249) vanish to infinite order at \(\rho_*\). Take a compact portion of the hyperbola \(w=0\) in (250), an external spectral box, and strict energy margins below \(b\) for the external and potentially contributing intermediate momenta \(r=p-q\). We can allow \(r^0\le0\) without a lower margin on that number if we keep the upper margin. In fact for spacelike transfers in such a compact set, all contributions have both endpoint energies bounded away from zero by the cone bound \(\rho^2\le 4p^0r^0\). Thus one can insert a cutoff at small positive energies without changing the distribution. In the following first work on smaller charts with the strict margins.

The hypothesis kills every normal derivative
\[
                     \partial_w^j D\big|_{w=0}=0                            \tag{251}
\]
as a distribution in \(z,n\) for \(A=Z\), on those charts. Indeed choose the tested smooth multipliers in (249) to cancel the nonvanishing coordinate Jacobian including the change to \(d\rho\), and prescribe an arbitrary test of \(z,n\), constant in \(w\) near zero. The external leg can be restricted to any smaller box, taking cutoffs equal to one on it. The sign of \(D\) on spacelike momenta is immaterial. The preceding smoothness gives (251) even at each fixed \(n\) with distributional \(z\). This argument also works for **all** middle components when the margins allow an additional small boost. The jointly tested matrices are covariant under these transformations, including transformation of the rows and of the external vectors. In row 2 the transformed word is still a compactly smeared centered word. In row 1 the transformed vacuum row is a linear combination of the allowed ones. The radial variable is invariant. Apply the small-boost span at (230). Only finitely many boosts and rotations are used.

Fix \(n\) and expand each tube function in \(w\) at \(w=0\), writing \(a_{j,\pm}(z)=\partial_w^j F_\pm(z,0)/j!\) in the coordinates (250). For real \(z\) in a compact interior segment and small nonzero imaginary part on the corresponding side one has
\[
                    \|a_{j,\pm}(z)\|
                         \le C\, 2^j |\Im z|^{-N-j}                         \tag{252}
\]
by Cauchy. The boundary distributions coincide by (251). Hence the two coefficients glue to a single holomorphic \(a_j\) across a real subinterval, by the exact one-variable crossing used above. Take a fixed small disk of radius \(r\) centered at a real interior point \(z_*\) with real diameter inside the interval. On its boundary use (252) after multiplying by
\((1-(z-z_*)^2/r^2)^{N+j}\), whose absolute value is \((2|\Im z|/r)^{N+j}\). Continuity gives the resulting bound also at the two crossings. The maximum principle and division on the half-disk give an exponential bound \(C' (C''/r)^j\) for \(a_j\) there. The series in \(w\) now glues the functions on a common neighborhood. Indeed it agrees in each tube near \(w=0\) by Taylor's theorem, hence throughout a smaller intersection by holomorphy. The bounds are uniform on smaller charts in \(n\), and on unit external vectors. It follows that the jump is zero in an **open** neighborhood of this portion of the hyperbola. The flatness need not be assumed in an open interval. Merely vanishing in value at one radius would not justify (251).

### From a single hyperbola to a compact spacelike set

**PROVED.** In dimensionless momentum units let \(K_0\) be **any fixed compact subset** of the strictly spacelike region. Include a small closed enlargement in the region. For \(0<\rho_*\le1\), along a direction \(n\) put \(x=\mathbf q\cdot n\) and use
\[
           U=\log((q^0+x)/\rho_*),\qquad
           V=-\log((x-q^0)/\rho_*) .
\]
The hyperbola \(w=0\) has \(U=V=z\). All points of \(K_0\) are obtained with \(n\) their spatial direction and \(|U|,|V|<R\) for
\[
                     R=R_0+\log(1/\rho_*),
\]
where \(R_0\) is fixed by \(K_0\), since \(|\mathbf q|\pm q^0\) are both bounded above and away from zero there. The entire segment \(U=V,\ |U|\le R\) has
\[
                        |q^0|+|\mathbf q|\le \rho_* e^R=e^{R_0}.            \tag{253}
\]
Thus the radius may be arbitrarily small without increasing the required energy ceiling.

If \(D\) is zero near that segment, it vanishes on the whole open square \(|U|,|V|<R\). To verify this, use the double cone proof with \(U=R\tanh(z'+\eta),\ V=R\tanh(z'-\eta)\) in place of the two affine null coordinates. The actual null coordinates are \(\rho_* e^U,-\rho_* e^{-V}\). For horizontal contours choose the height in \(z'\) sufficiently small, depending on \(R\), so that both \(|\Im U|,|\Im V|<\pi/2\). The two imaginary null components then still have the same strict sign on each horizontal edge. For fixed finite \(R\) and compact \(\eta\)-intervals the endpoint crossings are unchanged and the imaginary velocity of the real curve is timelike on compact segments. The contour-moment proof and boundary justification therefore apply. One may keep a small real transverse displacement throughout since the initial zero has a neighborhood and the two imaginary components remain strict. This proves the assertion. Taking all directions gives zero on \(K_0\) with the room supplied by its enlargement. This step uses no lower bound on the width of the original hole. Together with (251)–(252) it uses only tests at one radius.

### Locating the bottom

**PROVED.** First, in version 1 take the fixed compact list of spacelike transfers needed at (244), including both \(q\) for the first case and \(p-q\) for the second, with strict room in both. One may enlarge it to a compact spacelike region bounded in Euclidean norm and bounded away from the cone. Missing transitions on the second set can also be tested by the preceding argument. Exchange the letters and the two orders in (243), replacing \(q\) by \(p-q\). The new jump is the negative of the old one with that change, exactly as after (220). Vanishing on open boxes for that variable implies the required statement for the old one by the smooth separated-multiplier rule there. Thus both required zeros follow by applying (250)–(253) to these compact sets with external momentum in \(U\). All energies to be allowed in this argument, including along the hyperbolas and after the small boosts of the span, are bounded by a fixed numerical \(D_1\) by (253), since \(p^0<2\). For instance choose \(D_1\) larger than four times \(2+e^{R_0}\) and enlarge it to cover the original list as well. Use physical unit \(s=b/D_1\). For each radius \(0<\rho\le s\) the dimensionless radius \(\rho_*=\rho/s\) is allowed. Flatness of all (249) there gives exactly the contradiction after (245) whenever \(m<r_*s\). It gives the same contradiction for version 2, either by using the corresponding box zeros or by the following argument. For the latter version the compactly tested rows first give \(D=0\) for all those rows on the spacelike patches. On these patches only the second order occurs. Taking products of spectral tests as after (249) and using totality now gives zero **full** positive matrix on all smaller pairs in the patches. That implies the version 1 zeros too. This handles both versions when \(m<r_* b/D_1\), including \(m=0\). When testing patches with varying external \(p\), take \(K_0\) to include the full compact set of their transfer values, and use the strict margins to admit a slightly enlarged external box.

There is a separate and sharper argument when \(M=M_i>0\). Write \(D_2\) for a sufficiently large numerical constant specified by the same geometry. Take physical unit
\[
                        s=\min(M,b-M)/D_2
\]
and restrict \(\psi\) to energies in \([M,M+s/4)\) in \(\mathcal H_i\). We now use \(q\) in units of \(s\), keeping external energies in physical units. Restrict in (243) to \(A\) a curl component and \(B\) any testing row in the chosen version. On fixed small neighborhoods of \((1,\pm e_1)\) **neither order is possible**. In \(L\) the intermediate comes from the curl vacuum row and has energy at least \(M_1\ge M\), whereas \(s q^0<M\). In \(R\) the intermediate energy is less than \(M\), since \(s q^0>s/4\), and the centered row of \(B\) has support only at energies at least \(M\). These statements use the two bottoms from (246), without a one-particle hypothesis.

All remaining zeros required in steps 2 and 3 after (244) are on a fixed compact spacelike set of \(q\)'s. Take its \(R_0\) as in (253). For every \(0<\rho\le s\), the hyperbolas needed there have all possible intermediate energies at most \(M+s/4+s e^{R_0}<b\) for sufficiently large numerical \(D_2\). The same holds for the external energies. If \(M\) is very close to \(b\), use boosts sufficiently small for the **remaining** margins in (251), which is allowed because an exact span has no price for its coefficients in a zero test. No growth in \(D_2\) is needed. Thus flatness of all the densities forces zero near \(q=0\) by the same compact continuation proof.

Apply the time translation charge as after (245). For the second version with \(B\) a product, the charge commutator implements the **simultaneous** time derivative. To justify this use (229) for \(G\) in the time direction. Its linear coefficient may have arbitrary origin. Translate the point identities, shifting the averaging function by the bounded real time of the point, as after (204), and integrate the compact smears. All times in the supports lie strictly inside the allowed interval for large \(R\) after taking a narrower initial averaging bump. The graph estimates (139) justify the product rule as at (140). The centered subtraction commutes. Hence in either version
\[
                 \langle\Omega,B\,H\,\mathbf1_{[M,M+s/4)}(H)
                               |_{\mathcal H_i}=0 .
\]
Use spectral testing to remove \(H\), bounded away from zero here. In version 2 the rows are total, an impossibility by the definition of \(M\). In version 1 one may also apply all spatial and temporal translates to the resulting zero, since the projection commutes with translations. Their projected rows generate the entire projected \(\mathcal K\), again impossible. This proves the assertion for \(0<\rho\le\min(M,b-M)/D_2\).

Finally if \(m\ge r_* b/D_1\), then \(M_i\ge r_* b/D_1\), so \(\min(M_i,b-M_i)\ge(r_*/D_1)(b-M_i)\), taking \(r_*/D_1<1\). The two arguments give (247) and its stronger scalar assertion with a single numerical \(c_0>0\), for example the smaller of \(1/D_1\) and \(r_*/(D_1 D_2)\). This proves (248) as well. In particular neither an on-shell particle state at the bottom nor a density of such states is being used.


## One quantitative use of very thin bands on the actual tori

**ARGUED.** A zero test is vulnerable to a small uncontrolled remainder. In (249) there is nonflatness in one variable. It implies a lower bound by **some finite power of the width**, for a statistic on the unmodified sequence of Wilson ensembles. This version needs only triples. It also illustrates a limitation of replacing a matrix by its vacuum norm. A middle insertion filtered to an exclusively spacelike transfer annihilates the vacuum, even in a gapless theory.

### Theorem 29. A three-stress statistic with all diagonal transitions removed

**PROVED under the same October inputs.** Use version 1 of (246) on the periodic table. Write
\[
           m_{\min}=\inf_\xi m_\xi,\qquad
           M=\inf_\xi\mu_{Z,\xi},\qquad m_{\min}\le M\le2m_{\min}.
\]
Choose \(b>0,\ \rho>0,\ 0<\delta<\rho/2\), in physical units. Let \(\eta\) be a nonzero nonnegative smooth compactly supported function on \((0,1)\). Use the weight on real pairs \(r,p\) of four-momenta
\[
 \begin{split}
   G_\delta(r,p)&=u_b(r)u_b(p)\,
                \eta\left(\frac{\sqrt{-(p-r)^2}-\rho}{\delta}\right),\\
   G_{\delta,l}(r,p)&=G_\delta(r,p)\exp(2\pi i\,l\cdot(r,p)/T_b),
                                                    \qquad l\in\mathbb Z^8 . \tag{254}
 \end{split}
\]
Extend by zero outside spacelike transfers. Take \(u_b\) smooth nonnegative, supported on \(0\le r^0\le b,\ |\mathbf r|\le 2b\), strictly positive for \(0<r^0<b,\ |\mathbf r|\le b\), vanishing to all orders on the boundary. Take \(T_b>8b\) so these supports lie strictly inside a period cube. The exponential uses the ordinary coordinate dot product. The one-sided interval for \(\eta\) avoids losing an odd Taylor coefficient.

Form width-two slabs \(A_a,A_Z,A_c\) with the Wick factors, for components \(a,c\) of the tensor (225) on the outside and **just \(Z\)** in the middle. All have the same real smooth radial probability bump about the middle of the slab, supported in a ball of radius \(u<1/4\) with \(u\) sufficiently small as a function of \(b\) only. On the lattice implement each derivative by differentiating its test, with the minus sign from integration by parts, on the original stress entries, including the trace terms if needed. There is no difference quotient with shrinking step. Fix this bump. In the orientation of (30) one may use the adjoint on the first slab to ensure the vacuum bra convention. Use \(A_a^*,A_Z,A_c\) in that order. Choose simultaneous eigenvectors of the unmarked transfer and all spatial shifts. For each pair of slots write
\[
         p_{ij}=(E_i-E_j,\ \mathbf k_i-\mathbf k_j),
\]
with \(\mathbf k\) the spatial generator in radians of the mesh translations, using the sign that agrees with (209). Spatial differences are taken modulo \(2\pi h\) in each coordinate using centered representatives, \(h\) the reciprocal mesh length. In the following large-\(h\) formula this convention is equivalent to periodizing the smooth multiplier in those coordinates.

Define
\[
 \begin{split}
    B_{ac,l}(\delta)
        &=\sum_{j,i,k} r_j^{P-6}\,
           (A_a^*)_{ji}\,(A_Z)_{ik}\,(A_c)_{kj}\,
                             G_{\delta,l}(p_{ij},p_{kj}),\\
    H_{P,N}(\delta)&=\sum_{a,c}\sum_{l\in\mathbb Z^8}
                                   2^{-|l|_1}|B_{ac,l}(\delta)|^2 .         \tag{255}
 \end{split}
\]
The \(r_j\) in this formula are (29)'s numbers. The momentum argument denoted by \(r\) in (254) is a four-vector. The sums of matrix entries mean the multilinear spectral multiplier, or equivalently finite spectral truncation followed by a limit as justified below. In particular no absolute values are taken inside the triple sum. The original temporal and spatial zero modes, or enormous counts of exactly elastic diagonal entries, do not contribute to this test at zero transfer.

With the same numerical \(c_0\) as in (247), one has the implication
\[
 \begin{split}
        M<b,\quad 0<\rho<c_0(b-M)
         \quad\Longrightarrow\quad
          H(\delta):=\lim_{P\ {\rm refined}}\lim_{\rm mesh}H_{P,N}(\delta)
                       \ \ge\ C\,\delta^{\,d}
                    \quad\text{for all sufficiently small }\delta>0 .      \tag{256}
 \end{split}
\]
Here \(d<\infty\) and \(C>0\) may depend on the theory and the tests. Interpret ordered limits along the chosen extraction at fixed period where that extraction specifies the mesh subsequence, or by the equivalent upper and lower limits on jointly good meshes discussed below. In particular superpolynomial smallness on **any sequence** \(\delta\downarrow0\) in (256), with \(b,\rho\) fixed, implies
\[
                       m_{\min}\ge (b-\rho/c_0)/2 .                         \tag{257}
\]
If the statistic is zero at **one** width, the same conclusion holds with \(\rho\) replaced by any radius in the interior where the last factor of (254) is positive. One may eliminate the unknown numerical scale by obtaining the superpolynomial conclusion at arbitrarily small fixed radii at the same ceiling \(b\). This gives \(m_{\min}\ge b/2\).

### Why the periodic and smoothed versions suffice

**PROVED.** The periodic case in version 1 requires a little care because averaging signed three-point functions could in principle cancel. Apply the argument to the periodic vacuum itself. One can realize its vectors as sections with the mean squared norm, using the phase Gram identities. Take the closed span of the projected curl vacuum columns and their translates there. All have zero component on the entire zero-energy space, since the curl is a derivative in every character. The joint spectral measures on this space are the corresponding averaged ones. Their lower edge is \(M\) by exactly the weak-continuity and full-support argument of (26) for the differentiated labels, including the component proof of (227). Tensor covariance holds on the generated space, which is invariant by the column transformation law. In detail the finite-energy and heat restrictions can be made first with continuous multipliers, using the countably generated sections of the point Gram space, and then by strong spectral limits. Measurability of joint spectral readings follows by approximating on bounded sets by the algebra of heat and spatial translation characters as at (141). The point sandwiches are uniformly bounded by (95), and the real smears have uniform graph estimates by (139). Thus the causal identities, tube bounds on compacta and charge jumps used for these columns hold after averaging and extension by continuity, also when tested against a section in that closed span. Alternatively compute (243) first against finite sums of projected columns and use the uniform bounds to complete. No claim that the periodic vacuum is the only ground vector is needed. The union of supports is invariant and the projection generated by these columns is exactly the one used in (245). Those are all the vacuum properties used in version 1. The small-\(M\) contradiction uses \(M<3r_*b/D_1\) directly, reducing \(c_0\) if necessary. This proves (247) and nonflatness for that periodic test.

On a spectral pair the radial smear multiplies the centered point insertion by (198) at squared transfer, by the same Taylor argument or direct integration between the two joint projections. All Wick factors are fixed and nonzero. On the first and last legs the squared transfer is nonnegative and bounded by \(b^2\) for the target. On the middle leg it lies between \(-4b^2\) and zero on the cone in (254). Choose the bump so small that the multiplier is strictly positive throughout that compact interval, for example \(2bu<1/2\), by the integral of the cosine for negative argument. The two interior gaps between centers supply positive factors \(e^{-2r^0-2p^0}\), also smooth and invertible on this bounded set. Thus these changes do not destroy the flatness or nonvanishing tests. The same observations apply to extra fixed heat margins.

For fixed \(a,c\), the limiting quantity in the first line of (255) is the scalar ordered reading of these three smeared components against \(G_{\delta,l}\) in the two intermediate joint momenta. Subject to the multipliers just described, these Fourier characters detect every needed compact test in (249). To see this, at the specified radius positive and bounded away from zero, one can restrict to a compact subset with both energies strictly in \((0,b)\), with open room where the two \(u_b\)'s are positive. Only these neighborhoods are needed for nonflatness or to detect a nonzero box matrix. The external vector there can be made from the finitely many projected curl columns by smooth spectral multipliers. Indeed such vectors are dense in the projected space by definition, and each fixed derivative of the tested density is continuous in \(\psi\) by the distribution bounds at (250). Use larger smooth cutoffs still in the interior and a smaller support if necessary. Divide the desired tests by the nonvanishing factors, including the two \(u_b\)'s there, and expand in the periodic Fourier series on the cube of side \(T_b\). All fixed-order derivatives converge uniformly by repeated integration by parts. The densities with the **full** cutoff \(u_b(r)u_b(p)\) are smooth at positive radii as well. In (250) the energy bounds can be taken slightly larger, permitting the closed outer boundary of that support. Thus if every Fourier test were flat, so would be every compact interior test. Similarly if every Fourier coefficient at one width is zero, the entire distribution times \(G_\delta\) is zero by Fourier uniqueness and separated expansion.


### The multilinear limit

**PROVED.** Here is a verification of the cutoff passage for (255). It is important because a positive measure on the **pair** of momenta cannot be assumed for three letters. Use \(R\) from (30), with the choice of spatial generators in (254). First insert the separate multipliers
\[
   e^{-z(E_i-E_j)+i x\cdot(\mathbf k_i-\mathbf k_j)},\qquad
   e^{-z'(E_k-E_j)+i y\cdot(\mathbf k_k-\mathbf k_j)}
                                                                            \tag{258}
\]
for mesh translations \(x,y\). In the trace place the corresponding two spatial unitaries in the two inner gaps, with the inverse of their product in the outer gap. Insert \(R^z,R^{z'}\) there, leaving power \(P-6-z-z'\) in the outer gap. When real parts are negative this is a prescription for changing the lengths of already present empty intervals, not applying an unbounded inverse transfer. Indeed choose a fixed small grid length \(\tau=a_l\) for which each slab is \(R^\tau A^0 R^\tau\) with positive room on both sides of all marks inside \(A^0\). Then
\[
                  \|A^0\|_{P/(2-2\tau)}\le C .
\]
For example decompose into slabs of width \(a_l\), applying (84) at that width with the finer centered prices after (95), choosing for each anchor an offset of the subdivision within the empty margins if needed. More explicitly for a point anchor choose an interval of that grid width centered within one mesh step of the mark, contained in the slab. Its Schatten norm at exponent \(P/a_l\) is bounded by alternating replication, exactly as for (95). The two remaining empty lengths, even if unequal, cost one in the corresponding norms. Sum the absolute weights of the prescribed smears, bounded for this fixed \(b,u\). This proves the estimate without requiring all anchors to be away from the same subdivision faces. The power \(P/a_l\) is even on the cited calendar.

On the common domain \(|\Re z|,|\Re z'|<\tau\) all three gaps after that decomposition are strictly positive for late \(P\). Their real lengths and the three reduced widths add to \(P\). By (84) and Hölder the absolute trace has a common constant bound there, uniform also in the imaginary parts and the translations. Spectral truncations converge there locally uniformly by the same estimates, so it is holomorphic. This gives meaning to (258) at imaginary times including the strictly unitary multipliers used next. All these statements include only positive transfer slots, since there is actual propagation in every gap.

For fixed physical \(x,y\) let the mesh representatives tend to them. On real \(z,z'\) from the dense union of the fixed grids inside that strip, these are ordinary three-slab readings, with consecutive spatial increments \(x,y\) up to the common generator convention and temporal gaps \(2+z,2+z'\) between centers. The positions follow by commuting the spatial translations through the unmarked layers and using the cyclic trace. Fixed bumps make rounding harmless. Indeed translate the compact tests instead, and their error in the sums of absolute mesh weights is \(o(1)\) by uniform continuity and bounded support. Use (84) with the fixed temporal separations. The real readings therefore converge in the specified order. The limiting functions are the corresponding vacuum readings with the two intervening joint spectral multipliers, holomorphic on the same strip by (95) with the spare margins. It follows that the convergence holds also for \(z,z'\) purely imaginary. For detail, on any cofinal violation sequence choose periods and meshes preserving convergence on a countable dense list of real tests. Boundedness gives subsequential locally uniform convergence by Cauchy estimates and finite nets. Apply the identity theorem first in one variable, then in the other. The result is unique. For simultaneous spatial tests one can use a countable dense list and the same uniform translation estimate on compact sets. This proves the assertion with ordered upper and lower limits even if the complex readings were not originally defined as part of the extraction.

For (254), perform ordinary Fourier inversion in the two energy variables and periodic inversion in the six spatial ones. Equivalently take the real inverse Fourier transform on \(\mathbb R^8\), sample the six spatial variables on the mesh with mesh-volume weights and integrate in the two remaining variables, with the same Fourier normalization as in (258). To check that equivalence, integrate the compactly supported multiplier over a spatial frequency period against each Fourier character. Unfolding its periodization gives exactly the sampled transform. The Fourier series is absolutely convergent by integration by parts, so it equals the periodization. For large \(h\) the support stays strictly inside the centered frequency period. This proves the finite formula, including the handling of aliases. At fixed \(\delta,l\) the inverse transform is Schwartz. Thus the trace bound on (258) gives summable tail bounds uniform on fine meshes. On compact sets the integral and the Riemann sums converge by the preceding paragraph, or by extending each mesh value to its cell and using dominated convergence. At fixed mesh the same argument justifies the spectral truncation convention and its basis independence. For the sum over \(l\), differentiation of (254) through any fixed order costs at most a polynomial in \(1+|l|\), with constants depending on \(b,\rho,\delta\). Choose the order large enough for an integrable bound in eight dimensions, using the Fourier decay after integration by parts. The resulting polynomial bound on the absolute trace and its square is summable against \(2^{-|l|_1}\). This proves the limit in (256). All time differences in (258) were computed against the *same* initial slot \(j\). Dropping the two compensating outer factors, or using a positive spectral cutoff on the unshifted lattice energies instead, would not prove this limit.

Finally, by nonflatness and the Fourier test argument, some fixed limiting density \(f_{ac,l}\) without the last factor \(\eta\) has a first nonzero Taylor coefficient of order \(j\ge0\) at \(\rho\). For those fixed indices the limiting first line of (255) equals
\[
     \delta^{j+1}\frac{f_{ac,l}^{(j)}(\rho)}{j!}
                      \int_0^1 \eta(v)v^j\,dv+o(\delta^{j+1}) .
\]
The moment is strictly positive and the coefficient nonzero. The corresponding squared term gives (256) with \(d=2j+2\). This proves (257) by contraposition. In particular an estimate \(\exp(-1/\sqrt\delta)\) along an unbounded sequence of inverse widths would more than suffice. A bound with just one predetermined power would need information on \(j\). Neither a polynomial estimate at one fixed set of Fourier probes nor floating-point zeros of truncated sums verify these hypotheses.

**ARGUED.** A new feature of (255) is the simultaneous positive-energy filter on two transitions and a **spacelike** filter on the third side of their triangle. It is not a condition on the number of small absolute energies. Nor does the vacuum spectral condition itself force it to vanish. It permits interference within a scalar three-point reading, keeps all its translates, then uses a sum of squares. The last expression has no unknown phase distribution as an input. An upper bound at the required rate on the actual Wilson integrals remains open.


## A static test with no derivative on any lattice mark

**ARGUED.** One can remove both the time derivative in a mark and the need to search over energy transfer in (255). In a suitable frame the transfer is exactly **static**. There is a potential error in asking directly for entries between eigenstates of exactly equal energy on each torus. Such entries can vanish for purely finite-volume reasons. Instead test a smooth density after the two physical limits. The following statement uses only the original stress, one transverse component in the middle. It will use the earlier causal geometry with a fixed ratio of energy ceiling to the tested momentum.

### Theorem 30. An interval of static responses

**PROVED under the hypotheses of Theorem 29.** There are numerical \(A>1,\ a>0\) such that at ceiling \(b>0\) one can form a nonnegative smooth function \(\mathcal D_b(k)\) for \(k>0\) as follows. In (255) use outer labels all the components of the original stress \(J\), and a single middle component \(iJ_{32}\). Use only the original smooth probability bumps there, with no differentiation. Replace (254) by
\[
     u_b(r)u_b(p)
         \exp(2\pi i\,l\cdot p/T_b)\,
           \epsilon^{-4}\chi\!\left(\frac{p-r-Q_k}{\epsilon}\right),
      \qquad Q_k=(0,k e_1),\qquad l\in\mathbb Z^4 ,                          \tag{259}
\]
where \(\chi\) is any smooth compact probability bump of unit support radius on real four-momentum. As before, \(p,r\) are both relative to the **same** starting slot. Define \(\mathcal D_b(k)\) as the sum of the squared absolute limiting readings with weights \(2^{-|l|_1}\), taking the ordered limits of the tori first and then \(\epsilon\downarrow0\) in each reading. Equivalently one may sum first, as shown below. If the common lower edge is \(m_{\min}\), then
\[
        \boxed{\quad m_{\min}< a k,\qquad A k<b\quad\Longrightarrow\quad
                  \mathcal D_b\text{ is not flat at }k .\quad}               \tag{260}
\]
Being flat at \(k\) means that the value and **every** derivative there vanish. For \(m_{\min}=0\) this gives \(\mathcal D_b(k)>0\) throughout \((0,b/A)\) except possibly at a relatively closed discrete subset. In particular **any sequence of distinct zeros tending to a fixed \(k\in(0,b/A)\)** proves \(m_{\min}\ge a k\). So does decay faster than every power of \(|k'-k|\) on such a sequence of \(k'\ne k\). Conversely if \(m_{\min}\ge b\) then \(\mathcal D_b\) is identically zero. In this last assertion a possible spectral mass right at the endpoint is killed by \(u_b\), whose derivatives all vanish there.

### Why the static density exists

**PROVED.** Remove bump and heat factors temporarily. Use the distribution on \(r,p\) of the ordered product with one stress on each leg as at (249), including the vacuum column on the right. It is defined on any bounded energy region by the separated expansion there. Its value on general compact tests uses a finite seminorm bound as at (209). Under simultaneous real Lorentz transformations of \(r,p\) it transforms by the three tensor matrices, by the bounded-energy covariance proof in (146). On spacelike \(q=p-r\) it is, with fixed sign, the second order of the causal commutator. Ground components are immaterial on the compact spacelike regions of interest, by the cone and the compact endpoint energy bound. The same assertions apply in the periodic table, using the uniform estimates in the proof of Theorem 29. In particular all tensor components are included before restricting to one.

We claim that multiplying by any smooth compact function of the two endpoints and integrating in \(p\) at fixed \(q\) gives a **smooth density in all four components of spacelike \(q\)**. More precisely take the pushforward in the distribution sense. The argument of (250) gives smoothness in \(w=\log(\sqrt{-q^2}/\rho_*)\) with values in distributions of the other variables, tested also in the external momentum. One can take the external vacuum column with a cutoff equal to one on the required compact, and use the smooth external multipliers as in (250). To upgrade this to joint smoothness, use the three infinitesimal Lorentz generators spanning the tangent space to a spacelike hyperboloid on a small chart. For example at \(e_1\) take the boost in direction 1 and the two rotations mixing 1 with the other spatial indices, and conjugate to other points. Each such derivative on the pushforward can instead be applied to the joint smooth test and the three tensor matrices by covariance. The ambient Lorentz vector fields have zero divergence, and in local coordinates any change of density supplies only smooth coefficients. Arbitrary products of these tangential derivatives therefore produce the same class of pushforwards. Their distribution order on a fixed smaller compact is bounded by a **fixed** order, independent of the number of tangential derivatives, since the extra derivatives hit only the prescribed smooth multipliers. For each fixed number of \(w\)-derivatives the same is true, with a possibly larger fixed order, by the parameter bounds in (250).

For detail one may use local coordinates \((w,z,n)\) in (250), where the generators tangent to the unit hyperboloid have coefficients independent of \(w\). Express each coordinate derivative tangent to it in their span with smooth coefficients and iterate. After multiplying by compact chart cutoffs, apply these bounds to Fourier coefficients in the three tangent variables in a larger periodic box. A fixed distribution order costs at most a fixed power of their frequency, while arbitrarily many tangential derivatives gain arbitrarily high powers by integration by parts. For each prescribed number of \(w\)-derivatives the series and all its required tangential derivatives therefore converge uniformly on smaller compacts. This proves the smoothness claim. It also gives for any fixed derivative order bounds by a fixed finite smooth seminorm of the joint test. No differentiability of individual momentum eigenvectors is involved.

The torus passage for every fixed \(\epsilon\) in (259) is exactly (258) with the new smooth compact multiplier. In the limit the extra factors are \(e^{-2r^0-2p^0}\) and the three factors of (198) at \(r^2,(p-r)^2,p^2\). They are smooth and nonvanishing where needed as in (255). Apply the pushforward result. The limit as \(\epsilon\downarrow0\) is the value of this density at \(Q_k\), independent of \(\chi\). The bounds on compact subintervals of \(k>0\) before and after this last smoothing grow at most polynomially in \(1+|l|\) for every fixed derivative order. Indeed the only \(l\) dependence in the tested density is in a smooth multiplier on the fixed compact. Hence the weighted sum of squares is smooth and the last limit may pass through it. If the energy support below \(b\) is empty in every phase all readings are zero there, proving the converse assertion. This proof has not taken a torus trace with an exact equal-energy constraint.


### Recovering all the spacelike tests from one static component

**PROVED.** Suppose \(\mathcal D_b\) is flat at \(k\). Each individual Fourier reading as a function of \(k'\) must then be flat at \(k\), since its square with a positive fixed weight is bounded by \(\mathcal D_b(k')\). As in Theorem 29 the Fourier tests allow arbitrary smooth localization of \(p\) on the interior energy region. In the present case \(r=p-Q_{k'}\), so only the four Fourier variables of \(p\) are needed. More explicitly expand an arbitrary smooth compact test there after dividing by the nonvanishing factors, allowing its coefficients to depend smoothly on \(k'\). All finite derivatives converge by the Fourier estimates and the joint smoothness just proved. Thus the static \(J_{32}\) density is flat at \(k\) against every such localized test. This assertion first uses full sets of the two outer labels.

At \(q=Q_{k'}\) the middle tensor \(T\) in Minkowski signs satisfies \(q_a T^{ab}=0\) by conservation. At the level of a single middle matrix this holds between the joint spectral projections by the separated conservation argument at (206). It holds also for the tested densities by smoothness, since multiplication by \(q\) commutes with integrating in the other momentum. Thus row and column 1 vanish. On the remaining space \(q^\perp\) with signature \((+--)\), the traceless symmetric part is spanned, as a space of observations, by transforms of \(T^{t2}\) under the Lorentz group fixing the first spatial direction. Indeed the planar rotations give the other mixed component. Differentiating boosts in the two transverse directions gives the sums \(T^{tt}+T^{jj}\) for each of the two indices \(j\) and the off-diagonal spatial entry. Together these annihilate exactly the multiples of the metric on that space. This is a finite-dimensional span proof, so a finite list of arbitrarily small boosts with rotations suffices. One may pass to derivatives in the span since it is closed in finite dimension. The static transfer is fixed under all these transformations. The transformed endpoints and labels still have the permitted tests as long as an interior energy margin is kept. The resulting statements apply to flatness in \(k'\), since the transformations fix the entire ray.

The middle curl in (225) is \(q\) wedged into the tensor with its transverse trace removed, up to fixed Wick factors and the derivative factor. To check this, the trace of the full tensor equals the trace on \(q^\perp\) by conservation. The subtraction by the full metric is the transverse subtraction plus a term proportional to \(q\otimes q\), killed by the wedge. Therefore **all** middle curl entries have flat tested density at the static radius. Derivative changes on the two outer legs to obtain curl components just multiply the rows by linear combinations of the endpoint momentum coordinates, which are among the admissible multipliers.

Apply Lorentz covariance again, now moving the static transfer along its hyperboloid. For \(q=k(\sinh z,\cosh z\,n)\), transformations with energy cost at most \(e^{|z|}\) suffice. They can be taken independent of the neighboring radius \(k'\). Hence for any fixed \(R>0\), flatness gives vanishing of all the radial derivatives for these transformed tests on \(|z|\le R\), with endpoints restricted to energies below \(b/(2e^R)\), allowing the small boosts of the preceding span. This also gives (251) against any external vector in the cyclic curl space needed for (243) in that range. Indeed take first smooth multipliers on the outer vacuum columns, then use their density with the bounded-functional distribution estimates after (250), integrating the flat identities on compact tangent charts before the approximation. The transformations of the outer energy cutoffs are harmless under the strict margin. This last step is about radial derivatives as distributions in the *other* variables. It does not assert pointwise estimates uniform over all sharp external vectors.

Finally use physical unit \(k\) in the compact argument after (244). Use the union of the two compact spacelike sets in the proof of Theorem 28 and the corresponding \(R_0\) of (253) with \(\rho_*=1\). All external and intermediate energies on the needed segments are below \((2+e^{R_0})k\), increasing \(R_0\) for strict room. Choose \(A>2e^{R_0}(2+e^{R_0})\), enlarging for any original compact margins. If \(A k<b\), the flatness just proved covers those segments. Steps (251)–(253) give the exact spacelike holes, and the proof of (245) on the periodic curl space is unchanged. It is impossible when \(M<3r_* k\) with the \(r_*\) there. Use \(M\le2m_{\min}\), taking for example \(a=r_*\). This proves (260) and its zero-set consequences by Taylor expansion at the accumulation point.

**ARGUED.** The two versions answer slightly different questions. The angular test at (238) asks for a **small nonzero number** at one spacing. The static three-point test allows arbitrarily poor rates in the physical limits and uses only fixed arity. But it eventually asks for a flat zero or an accumulation of zeros in a positive range. There is no estimate of either kind in this note for the specified running coupling. In particular an ordinary small static response at one momentum is insufficient. The current changes \(p(\Delta)\) in (193) could even give it an arbitrary finite-order zero at a prescribed nonzero momentum by the factor \(p(-k^2)\), with no change to the charge or the mass spectrum. This is a negative control on inferring more from the Ward law alone.


## A dimensionless test on the twice differentiated tensor

**ARGUED.** There is a stronger way to restore the missing power in (202). A first attempt at subtracting two far separated readings of (204) only gains **one** derivative. The result is linear in the quantity one needs to iterate, with a coefficient growing at each step. What works is to subtract from **both** inputs, placing the three new pairs where the jump is exactly zero. This resembles a four-corner cancellation in the comparison arguments. Here it is locality that makes three corners cost nothing. There is a new issue at the side of the integration cylinder. I handle it by using the freedom to change the paths joining the marks.

### Theorem 31. Two differences of the same charge give a quadratic estimate

**PROVED under the hypotheses of Theorem 23, with no use of angular flux in the new jump.** Write \(W'=p(\Delta)W\) for the tensor (183) with any real polynomial \(p(0)=1\). Denote by \(w,w_+\) the two dimensionless heat norms of \(W'\) in (201). Put
\[
          d=L^7 \max_{a,c,l}\| S_{\partial_l W'_{ac}}(L)\| ,
\]
with \(d_+\) the corresponding compression to the positive spectrum. The maximum includes the time derivative. There are positive numerical constants such that
\[
  \boxed{\quad
      \min(w,d)\le c \quad\Longrightarrow\quad m\ge 1/(2L),
      \qquad
      \min(w_+,d_+)\ge c'(1+mL)^{-8}e^{-2mL}.
                  \quad}                                                  \tag{261}
\]
The second statement uses finite \(m\). Thus (202) holds with **six** in place of ten, by (147). Either of \(w_+,d_+\), even optimized over the polynomials separately for each \(L\), has exact exponential rate \(m\) with divisor \(2L\). Every conclusion holds in the norm closure on the tested components, in particular for fixed signed radial probability-normalized profiles as in (198), with strict margin for a sufficient smallness test. The \(W\) in this result retains the complete deletion of scalar improvements and the absence of a massless pole on a vacuum leg.

### Placing the three extra pairs

**PROVED.** Use versions I and II and all their notation from (205), with \(W'\) understood in place of \(W\) and \(d'\) still the energy separation. Use \(M=w\) or \(d\) in I and respectively \(w_+\) or \(d_+\) in II, with
\[
        M_*= C_1 K_0'e^{2Ls} M,\qquad K_0'=1+Ls .
\]
Then \(v(s)\le M_*\) for a numerical \(C_1\). For the undifferentiated test this uses that a first spatial or Euclidean time derivative between the indicated projections is a commutator with a generator of norm at most \(s\), up to a unit factor. We claim
\[
       v(E) \ \le\ C\left(\frac{N}{L d'}\right)^7
             \left(v(E')^2+e^{-c_0 N+C K_0'}M_*^2\right).                   \tag{262}
\]
The exponent of \(v(E')\) is the point.

Use the rectangle and weights of (197), \(T=K_0 N/d'\), \(R=2T/\kappa\), \(h=2L\), with \(K_0\) sufficiently large and \(\kappa\) sufficiently small. Write \(A\) for the tested \(W'_{ac}\) at zero and \(Q\) for (204) with direction \(l\). Let \(\alpha_{\mathbf x}\) translate only the field positions, leaving the coefficients of an integral unchanged in its integration variables. Use
\[
       A-\alpha_{\mathbf a} A,\qquad Q-\alpha_{\mathbf b} Q,\qquad
       \mathbf a=6R e_1,\quad \mathbf b=-6R e_1                              \tag{263}
\]
as the inputs in (100). The original pair gives the jump \(\partial_l A\) by (184) and (204). In **each** other pair the distance in space between the test and any point integrated in the charge is at least \(4R\). Hence the two branches agree throughout the rectangle by (148). Translation of both points is unitary conjugation on this energy range. The three other jumps are zero. Both branches still differentiate to their respective side integrals as at (204). In the translated charge the special conformal coefficient is centered at its own new center, as required for this calculation.

On the original imaginary segment subtract the intermediate spectrum \([0,E']\) as in (197). Its contribution from \(I_{E'}\) is at most
\[
                      C R^7 L^{-14}\,v(E')^2 .
\]
Indeed each difference is bounded on the two low legs by \(6R\) times the largest norm of the spatial derivatives there, by integrating along its segment. The time evolutions at \(it\) are unitary and the \(L^1\) cost of (204) excluding the field is \(C R^5\). In II the remaining vacuum is at distance at least \(d'\) from \(I_E\), so its contribution gets the exponential factor by (197), with the same polynomial coefficient argument as at (205). For this and all crude bounds in II, (161) bounds the full heat norms at cost \(e^{2Lm}\) on either tested family of components. This also holds for derivatives by the same distant-spectator proof, with linear combinations or Wick factors allowed.

For clarity the high-energy error, including the two short connectors of the rectangle, must be estimated **using just the chosen \(M\)**. With \(w\) use (149) at all four side positions and the heat factorization on the shifted lines. All four side separations are at least \(R\). The bound on either continued branch and on its entire low subtraction on the rectangle is \(C R^5 L^{-12}e^{C K_0'}M_*^2\). The power \(R^5 L^{-12}\) is at most \(R^7 L^{-14}\). On the two shifted lines use the high spectral separation and integration by parts at (197) with the extra quadratic polynomial as at (205), retaining the exponential saving. This gives the claimed error before multiplication by \(L^7\).


### Moving the paths on the side

**PROVED.** With \(d\) use first the **straight** paths between the translated points on each shifted line. Both fields have a spatial derivative and the extra total cost in length is \(C R^2\). The factorization at the high intermediate spectrum on either line uses just the derivative heat matrices with the same two heats, since space translations commute with the spectral projections and the heat. The polynomial and integration by parts argument is unchanged. On the same lines each whole branch costs \(C R^7 L^{-14}e^{C K_0'}M_*^2\). The entire low subtraction has this bound throughout the rectangle by using the straight paths between low spectral projections.

To bound the continued branches on the connectors we need their common side derivative. Direct use of the straight paths can now pass through coincidence. For each \(R\le|\mathbf x|\le2R\) there exist **two disjoint polygonal arcs** from \(0\) to \(\mathbf a\) and from \(\mathbf x\) to \(\mathbf x+\mathbf b\) respectively, each of length at most \(C R\) and at mutual distance at least \(\gamma R\) with numerical \(\gamma>0\). To see this scale to \(R=1\). The four endpoints are distinct. Choose a broken line of two segments between the first pair avoiding the other two points. For either of the remaining endpoints, the set of intermediate vertices that would make the segment hit this broken line lies in a finite union of affine planes or lines, by taking the cones from that endpoint over the two segments. Choose a common vertex outside these sets for the second broken line. Compact disjoint paths have positive distance, which persists with half its value in a neighborhood of \(\mathbf x\) keeping both intermediate vertices fixed. Use a finite cover of the compact annulus.

At fixed \(\mathbf x\) represent the four terms of the side derivative by integrating the two spatial derivatives, one along each of these arcs. This identity holds first in the open time tubes by the fundamental theorem of calculus in operator norm between bounded-energy endpoints. The integrations act **only** on positions of the two letters. Neither the cutoff nor \(K\) is varied. Along the arcs the separations are from \(\gamma R\) to \(C R\). Choose \(\kappa\) small and \(K_0\) large for this margin in (148) and (149). The identity persists by continuation, with bound \(C R^2 L^{-14}e^{C K_0'}M_*^2\) before integration against the side coefficient. Indeed (149) works for the full tensor of first derivatives with a maximum over components at base heat \(L\), since the boosts of the two labels now cost at most \(C e^{6|y|}\) as in (231). Only a pointwise estimate at each \(\mathbf x\) is needed, so no derivative of a choice of arcs is taken. The side coefficient has integral of absolute value at most \(C R^4\). Integration of the common derivative from the shifted lines supplies the bound \(C R^7 L^{-14}e^{C K_0'}M_*^2\) throughout the rectangle. The end weights thus give the same exponential gain as at (197). This proves (262) after multiplication by \(L^7\).

Use \(E_n,N\) of (206) with a fixed \(A>14\), taking the multiplier in \(N\) large enough to absorb \(e^{C K_0'}\) and give \(2^{-2An}\). The seventh power in (262) is at most \(C (K_0')^7 2^{14n}\). If \((K_0')^7 M_*\le c_1\) with \(C c_1\le 2^{-A}\) for the resulting constant, induction from \(v(s)\le M_*\) gives \(v(E_n)\le M_* 2^{-An}\). This kills every first derivative on \(I_{s-a_0/2}\). Now take \(\eta\downarrow0\) in (206) for the fixed current. Its \(j_*\) is finite, with **no requirement** on its size. Thus \(W'\) itself vanishes on that range and (204)'s window argument gives \(m\ge s-a_0/2\). In I this gives the first conclusion in (261). In II it is impossible, so \(M\ge c'(1+mL)^{-8}e^{-2mL}\) by the definition of \(M_*\). For \(mL<1/2\) use (161) and I. The upper rate uses one fixed representative and one unit of retained heat. The Taylor proof at (198) applies also to the differentiated tensors, establishing the closure claims.

**ARGUED.** The difference between this proof and using only the first derivative of a correlation is quantitative. Two distant subtractions have turned the derivative estimate itself into a **quadratic** inequality. A fixed bound on the price of the undifferentiated field, even one depending on every detail of the chosen polynomial, is needed only *after* exact vanishing. No estimate of the size of that price enters (261).


### Corollary 5. One fixed spatial difference suffices

**PROVED.** For a spatial unit vector \(u\) use \(W'_{3u}=\sum u_j W'_{3j}\). Set \(e=e_1,\ u=(e_1+e_2)/\sqrt2\) and
\[
         D(L)=\big\|\,(\alpha_{Le}-1) S_{W'_{3u}}(L)\,\big\|.
\]
For a numerical \(c_D>0\) and \(C_D<\infty\),
\[
               L^6D(L)\le c_D\quad\Longrightarrow\quad
                                m\ge 1/(C_D L).                             \tag{264}
\]
One may use the same signed radial profile on both terms, with a strict margin. No small increment limit is needed. The oblique choice of displacement will let a **single** reading capture a full array of derivatives.

To check this first recover the spatial derivatives of all \(W'_{3j}\) with a further heat on each side, in the given frame. At dimensionless spatial transfer \(k=L(\mathbf p-\mathbf p')\), the row for a spatial rotation \(U\) of the test is
\[
                            (e^{ik\cdot Ue}-1)(Uu)^{\mathsf T}
\]
up to a common sign convention for \(k\). For \(|k|\le1\) multiply by \(it/(e^{it}-1)\), \(t=k\cdot Ue\), with the removable value at zero. We now have all rows \(i(k\cdot Ue)(Uu)^{\mathsf T}\). The tensors \((Ue)\otimes(Uu)\) span all nine entries. In fact after fixing \(Ue\) the two opposite choices of the perpendicular part of \(Uu\) give both the parallel and any desired perpendicular vector by taking the sum and difference. A finite list suffices, with fixed coefficients.

For \(|k|\ge1/2\) the Gram matrix of these **original** rows averaged over probability Haar is bounded below by a numerical positive multiple of the identity. Conditional on \(Ue=n\) the average of \((Uu)(Uu)^{\mathsf T}\) is \(nn^{\mathsf T}/2+(I-nn^{\mathsf T})/4\). The remaining scalar average is \(2(1-\sin |k|/|k|)\) by integration along the axis of \(k\). Its infimum is positive in this range by strict inequality on compact sets and its limit at infinity. Invert this Gram matrix and use the adjoint rows to recover all components, then multiply by \(i k_j\). Use a smooth partition of unity in the overlap with the first construction. All the multipliers and their derivatives at each fixed order cost at most a polynomial in \(1+|k|\) uniformly in rotations, by the inverse identity and the bounded angular displacements. Exactly the Fourier-integral estimate and the summation over the two heat indices at (235)–(236) therefore give
\[
           L\max_{i,j\ {\rm spatial}}\|S_{\partial_i W'_{3j}}(2L)\|
                                      \le C D(L).
\]

To recover all derivative components use real boosts as in (147). In Minkowski indices take a possible annihilator \(V_{a,bc}\), symmetric and traceless in the last two slots, such that \(V_{k,tj}=0\) in every frame for spatial \(k,j\). Differentiating boosts along \(i\) gives
\[
                 \delta_{ki}V_{t,tj}+V_{k,ij}+\delta_{ij}V_{k,tt}=0 .
\]
Interchange \(i,j\) and choose \(i=k\ne j\). This gives \(V_{t,tj}=0\). Now trace in \(i,j\), using \(V_{k,tt}=\sum_i V_{k,ii}\). It gives \(4V_{k,tt}=0\), hence \(V_{k,ij}=0\). Thus every spatial first-slot component vanishes in every frame, forcing the time ones to vanish as well. This proves the required finite span. Paying a fixed heat dilation for the finite boosts gives \(L\max\|S_{\partial_l W'_{ac}}(C L)\|\le C' D(L)\). Apply (261) at \(C L\) with the \(d\) test. As at (198) all the steps pass through polynomial approximation with one common choice for all the components. This proves (264).

**PROVED, finite implementation.** Take integer \(L\), choose one smooth real radial profile \(f\) of mass one and radius below \(L/4\) and use the original \(W\). In a single marked slab use \(g=f(\cdot-Le)-f\) at the middle, entering \(\Delta g\) on \(iJ_{3u}\) and \(\partial_3\partial_u g/3\) on \(i\tau\). Both use the original joint family and the indicated reflection parity makes the combined reading Hermitian. They have ordinary compact smooth supports with a fixed time margin. Replace \(D(L)\) in (264) by the ordered lower limit of the column root (106) with these marks. The passage in (238) gives the sufficient test for every character. The two terms have opposite total contributions even before the differentiations, and every matrix element at equal first momentum cancels in the continuum. Neither this test nor (238) has been estimated on the running tori here.


## A lower bound away from zero momentum transfer in a prescribed energy interval

**ARGUED.** The integral about a square cancels only a fixed order at small momentum. A comparison closer to a many-layer annihilator in A would suppress an **entire interval** there without altering a charge. The separated positions in (263) make this possible. The price is the absolute sum of the extrapolation coefficients. It has to be compared to the high-energy cutoff in the same estimate. This produces a statement about sharp spectral bands, without any long heat in its hypothesis.

### Theorem 32. A transverse component on separated momentum boxes

**PROVED under the hypotheses of Theorem 12.** Fix \(0<a<d<\infty\) and any \(\epsilon>0\). Let \(b>0\) decrease to zero in one fixed system of physical units. Write \(p^1\) for the first indicated spatial coordinate, and let
\[
  \mathcal B_\lambda(b)=
      \sup_{U,V}\|\Pi(U)J_{32}(0)\Pi(V)\| ,
\]
where \(U,V\) are momentum boxes in \(a b<p^0<d b\) with \(|p^1-r^1|>\lambda b\) for all \(p\in U,r\in V\). Here and below one can use open boxes with the strict inequalities on their closures. Projections on smaller Borel boxes then cost no more. The momentum separation is perpendicular to the index of the momentum density. There are \(\lambda=\lambda(a,d,\epsilon)>0\) and \(b_0>0\) such that
\[
   \boxed{\qquad
         0<b<b_0,\quad m_\xi<a b
              \quad\Longrightarrow\quad
                    \mathcal B_\lambda(b)> b^{4+\epsilon} .
                  \qquad}                                                  \tag{265}
\]
The threshold \(b_0\) may depend on the fixed theory and units and can be common to the October characters. There is also the following choice, for each fixed \(\eta>0\), at sufficiently small \(b\):
\[
                 m_\xi<a b \quad\Longrightarrow\quad
       \mathcal B_{b^\eta}(b)> \frac{c_\eta b^4}{(1+|\log b|)^4(1+\log(1+|\log b|))}.                  \tag{266}
\]
Here \(c_\eta>0\) can depend on the fixed data. In particular a power gain over four at all fixed nonzero separations, even along one sequence of scales, gives the full gap. Both tests allow **arbitrary** entries in the untested low-transfer region and arbitrary behavior near the vacuum. In (265) one can choose the relative width of the prescribed energy interval as small as desired before choosing \(\lambda\).

### Paying for a whole interval of small frequencies

**PROVED.** Use physical units for the estimates of matrix size and dimensionless momenta \(p/b\) when specifying boxes. Fix a closed interval \(I\) strictly inside \((a,d)\) of positive length. There is a useful slightly stronger estimate than needed: if the upper bound excluded by (265) holds, then
\[
       \max_i\|\Pi(H/b\in I) J_{3i} \Pi(H/b\in I)\|
                        \ \le\ b^{4+\epsilon}                              \tag{267}
\]
for all sufficiently small \(b\), after fixing \(\lambda\) sufficiently small. We use notation \(\Pi(H/b\in I)\) also for an energy-only projection. For (266) the analogous conclusion has a small prescribed constant times \(b^4(1+|\log b|)^{-4}\). We give the details since a singular-value truncation or throwing out a neighborhood of \(q=0\) from the charge itself would invalidate its identity.

Use the spatial rotation in (99) in the \(1,2\) plane. Take the third spatial axis, called \(0\) in the Euclidean convention of this note, as a common direction \(e\) perpendicular to both component indices. Rotations in the continuum allow the bound on \(\mathcal B_\lambda\) for either component with this choice of separating coordinate. In (263) use instead the two linear combinations
\[
        \sum_{j=0}^l c_j\alpha_{s_j e}A,\qquad
        \sum_{j=0}^l c_j\alpha_{-s_j e}L_R .
\]
Here \(s_0=0,\ c_0=1\). For \(1\le j\le l\) take \(s_j=R(6+j/l)\), and take \(-c_j\) to be the Lagrange interpolation weight at zero on these \(l\) nodes. Thus \(\sum c_j s_j^v=0\) for \(0\le v<l\), including the constant with the usual convention. Also
\[
                         \sum_{j=0}^l|c_j|\le C^l
\]
for a numerical \(C\). Indeed the \(j\)-th absolute weight is at most \((7l)^{l-1}/((j-1)!(l-j)!)\). Sum by the binomial formula and use \(r!\ge(r/e)^r\) by the integral of \(\log t\). Only the pair at the origin contributes to the jump. For every other pair of terms the separations exceed \(4R\) on the whole support of the charge. One can use the same small constant in the allowed time support as in (263). The coefficient of the translated angular current uses the translated center.

Use \(N=\lceil C_0(1+|\log b|)\rceil\), \(R=C_2 N/b\). In (99) use the convolution in (102)–(103), with the first distance a fixed small multiple of \(b\) below the distance from \(b I\) to the complement of an enlarged closed \(b I'\) still strictly inside \(b(a,d)\). Use a fixed multiple of \(b\) also as the scale in the remaining averages. Choose \(C_2\) large enough for the time support. The intermediate energies outside \(b I'\) cost at most
\[
                         C_{\rm th} C^{2l} R^4\,2^{-N}.                    \tag{268}
\]
In fact the lower and upper outside intervals up to a fixed large multiple of \(b\) both have the required ordered separation. Apply (102) and the uniform bound (97) there. Above that multiple use dyadic intervals and the additional fixed number of averages as in (103), summing the polynomial bound (97). All shifts commute with the projections and multiply the norm price by at most the stated coefficient sums. \(C_{\rm th}\) can use the uniform phase bound.

On the intermediate and external ranges partition the momentum along \(e\) into intervals of length \(\lambda b/2\). One can pack the remaining coordinates in a fixed bounded box in the scaled variables by the cone. There are \(O_{a,d}(1+\lambda^{-1})\) intervals on each side. On any pair separated by more than \(\lambda b\) with room, either differenced field matrix costs at most \(C^l\mathcal B_\lambda(b)\). For a pair not so separated the two spectra lie in one interval of length at most \(3\lambda b\), enlarging the constant if endpoints touch. The centered generators in the translation conjugation therefore have norm at most \(3\lambda b\) on these blocks. Its Taylor remainder after \(l-1\) derivatives, in **operator norm**, costs at most \((6\lambda b |s_j|)^l/l!\) times the original block norm. Use the integral remainder along the real segment and the unitary left and right factors, taking the same centering on both sides. The first \(l\) Taylor terms cancel. By (97) this bounds the low-transfer blocks after the sum by
\[
                     C_{\rm th}\left(C_3\lambda N/l\right)^l .             \tag{269}
\]
Spatial positions inside the charge and real time shifts have no effect on either bound. They only give commuting unitary conjugations.

For (265) first take \(C_0\) sufficiently large to make (268) \(o(b^{4+2\epsilon})\) even with \(C^{2l}\le b^{-\epsilon/2}\). Then take \(l=\max(1,\lfloor\delta N\rfloor)\) with \(\delta>0\) sufficiently small that \(C^l\le b^{-\epsilon/4}\) eventually. Finally take \(\lambda>0\) sufficiently small that (269) is \(O(b^{5+\epsilon})\). With \(\mathcal B_\lambda(b)\le b^{4+\epsilon}\), summing the fixed number of blocks gives \(O(b^{4+3\epsilon/4})\) for either modified component. Their product costs a further \(C R^4\) by (98). It is \(o(b^{4+\epsilon})\). This proves (267) for the output component and hence all three by rotation.

For (266) \(l\) can instead be fixed so large that \(\eta l>6\), with \(C_0\) large in (268). Here one must avoid a loss from summing a growing number of blocks. For the close pairs, summing even by the triangle inequality over all \(O(b^{-2\eta})\) pairs suffices if \(l\) is increased so that \(\eta(l-2)>6\). For the distant pairs one must use that the box hypothesis also holds on **larger** separated boxes.


Take a common dyadic grid starting from a single fixed interval containing the possible components of momentum in units of \(b\), and descending to lengths comparable to \(\lambda\), stopping just above \(2\lambda\). Take each pair the first time their intervals are neither identical nor adjacent. At each level the parents were equal or adjacent, so the two separating intervals of length \(h\) have distance at least \(h>\lambda\) and joint diameter at most \(4h\). The leftover pairs have diameter \(O(\lambda)\), handled by (269) with that constant change. Each interval at the separating level is paired with at most a fixed number of intervals on the other side and conversely. Thus at a level the operator norm costs at most a fixed multiple of the largest block bound. Indeed apply Cauchy–Schwarz to the sum in each output interval and use orthogonality and the bounded number of reuses of an input interval. Endpoints can be assigned by half-open intervals, with room for the larger open boxes. Applying **both** the coefficient bound and the Taylor estimate to these separated pairs gives at most
\[
                  C_l \min\{1,(C N h)^l\}\,\mathcal B_\lambda(b)
\]
per level. Summation costs \(C_l'(1+\log N)\mathcal B_\lambda(b)\), by the geometric sum below \(1/N\). Taking \(\lambda=b^\eta\) and the upper bound excluded by (266) therefore gives \(C c_\eta b^4(1+|\log b|)^{-4}\) on each modified input, up to smaller errors. The factor \(R^4\) on the product still leaves \(C' c_\eta^2 b^4(1+|\log b|)^{-4}\) on the jump. This proves the asserted version of (267), with its constant as small as desired by choosing \(c_\eta\).

### Closing a window with two boundaries

**PROVED.** Here are details on the use of this smallness away from zero. On \(I=[u-v,u+v]\) put \(I_t=[u-t,u+t]\), \(v/2\le t\le v\), and let \(B_t\) denote the largest norm of \(J_{3i}\) compressed to \(b I_t\). The proof of (103) with the two outside ranges of (268) and **no** distant marks now gives, for \(v/2\le t<t'\le v\),
\[
       B_t\le C\left(\frac{N+1}{b(t'-t)}\right)^4
                            (B_{t'}^2+C_{\rm th} 2^{-N}) .                  \tag{270}
\]
This uses projections onto intervals, not a deletion of individual exceptional states. With \(t_n=v(1+2^{-n})/2\) and \(D\) a sufficiently large fixed multiple of \(1+|\log b|\), take \(N=\lceil D+2A n\rceil,\ A>8\). If \(B_v\le c b^4(1+|\log b|)^{-4}=b_*\), ensure \(C_{\rm th}2^{-D}\le b_*^2\) for small \(b\) by the choice of the multiple. The bound on \(B_{t_{n+1}}\) assuming \(B_{t_n}\le b_*2^{-An}\) is at most \(C'' c b_*2^{(8-2A)n}\) exactly as at (104). Choose \(C''c\le2^{-A}\) once. This gives \(B_{v/2}=0\). But for \(m_\xi<a b\) every open subinterval of \(b I_{v/2}\) meets the spectrum by the Lorentz orbit of a positive spectral point below \(a b\). This contradicts (136). Both (265) and (266) follow.

**ARGUED.** This is a power lower bound on a matrix element between some normalized states in separated momentum boxes. The arbitrarily small loss in (265) is bought by allowing a very small fixed \(\lambda\). Testing just one prescribed pair of boxes would make a different assertion. Also the separation in momentum does not ensure the transfer is spacelike. The next result addresses the latter problem.


## A power test in a small prescribed neighborhood of a static transfer

**ARGUED.** Here one can combine the two parts of the method. The low-energy estimate (265) puts an unavoidably large signal somewhere away from the diagonal. Which member of a family of angular tests can charge this signal? In (243) a vacuum row forced the choice of external momentum to come from a possibly very small spectral measure. We can instead allow **two arbitrary external legs**. The targets are now all the differences in (265). Each difference is nonzero. That fact makes a compact list of spacelike comparisons possible. The other change is to transport an approximate coincidence of two analytic functions rather than an exact one. The estimates are given below because qualitative analytic continuation alone would yield no power.

### Theorem 33. A small spacelike box at every low scale

**PROVED under the hypotheses of Theorem 16.** Use the original momentum density \(iJ_{32}\). Fix \(0<\delta<1/4\), and measure a transfer in Minkowski coordinates in units of \(b\). Use the ordinary Euclidean norm for the size of a neighborhood. Put
\[
       \mathcal O_\delta
           =\{q: |q-(0,e_1)|<\delta\}.
\]
In particular all these transfers are strictly spacelike. For \(K>1\) let
\[
        \mathcal S_{\delta,K}(b)=
                \sup_{U,V}\|\Pi(U)iJ_{32}(0)\Pi(V)\|,                       \tag{271}
\]
where \(U,V\) are momentum boxes with closures inside \(b/K<p^0<Kb\), and \((\overline U-\overline V)/b\subset\mathcal O_\delta\). There is a finite **numerical** \(K\), independent of \(\delta\), and for each \(\delta\) a finite \(D_\delta>0\) such that for sufficiently small \(b>0\)
\[
       \boxed{\qquad m_\xi<b\quad\Longrightarrow\quad
                         \mathcal S_{\delta,K}(b)>b^{D_\delta} .\qquad}      \tag{272}
\]
One may take \(D_\delta\) numerical for the degree-four bound (97), with \(b\) sufficiently small depending on the uniform bound and on the units. In the October setting the small-\(b\) threshold is common to all characters. I give no useful value of the power. In return for this loss relative to (265), one can specify the direction, the approximate magnitude **and** that the energy change is small compared with the spatial momentum change. Even one fixed open patch of these transfers on which the matrix is smaller than every power along a sequence \(b\downarrow0\) gives a common gap if the upper bound holds for all characters in common. A smoothed finite-torus version below avoids putting \(K\) in the statistic at all.

### The contradiction to be obtained

**PROVED.** Write \(n=\log(1/b)\), not necessarily integral. On a sequence \(n\to\infty\), call a nonnegative error negligible if for every \(A>0\) it is eventually \(\le e^{-A n}\). Use the word bounded in the exponential estimates below to mean \(\le e^{C n}\) for a fixed \(C\) on the indicated compact set, unless another bound is specified. Take a putative sequence with \(m_\xi<b\) and negligible \(\mathcal S_{\delta,K}(b)\). The characters may vary. The only required uniformity is a polynomial bound such as (97) allowing even an extra factor \(e^n\) on the sequence. Below \(K\) is chosen by geometry first, independently of this sequence.

Use (265) with \(a=1,d=2,\epsilon=1\). It gives norm \(>b^5\) somewhere between the two boxes there. Restricting to smaller boxes will suffice. Indeed partition the two bounded cone regions in the scaled coordinates into finitely many sets of diameter at most a fixed small \(r\), intersect the blocks in (265) with this partition and sum their norms. At least one surviving norm is \(\ge c_r b^5\). All their scaled differences belong to the compact set
\[
    \mathcal H=\{h=p-p':1\le p^0,(p')^0\le2,\quad
                     p,p'\in\overline V_+,\quad |h^1|\ge\lambda\} ,
                                                                            \tag{273}
\]
using the \(\lambda>0\) there and the convention that both energies lie in \([1,2]\). It is enough to show that near **each** \(h_0\) of this compact set, every such matrix on a pair of boxes with all differences there is negligible in operator norm. Use a finite subcover and take \(r\) small enough for it. In fact if no positive such common diameter worked, sets of diameter tending to zero with points of a subsequence tending to some \(h_0\) would violate the open cover property. All estimates below are uniform for arbitrary unit vectors on the two restricted projections.

For these endpoints use in place of (243) the Fourier jump
\[
  C_b(q)=\mathcal F_x\,
       \Pi(U_1)[A(x/b),B(0)]\Pi(U_2),                                      \tag{274}
\]
where \(x\) is now dimensionless and \(A,B\) are components \(J_{3i}\), with fixed Wick factors allowed. Let \(p,p'\) be the dimensionless momenta on the left and right respectively, and \(h=p-p'\). Use inverse waves \(e^{+i q\cdot x}\) with the Minkowski pairing and the convention at (209), so the transfers on \(A,B\) in *both orders* are respectively \(q,h-q\). In particular \(U_1,U_2\) here are the external boxes in physical units. All compact restrictions and approximations will be made at a fixed dimensionless scale.

By (97), (139), (146) and locality proved at (209), the inverse transform is causal, supported on the double cone. There are two holomorphic functions \(F_{b,\pm}\) on the tubes with boundary difference \(C_b\). The sign change from (209) just interchanges which half-cone is used in forming each holomorphic function. On compact sets in the real momenta and bounded imaginary parts, the estimates are
\[
        \|F_{b,\pm}(q)\|\le e^{C n}
                    \big(1+\operatorname{dist}(\Im q,\partial V_\pm)^{-M}\big)
                                                                            \tag{275}
\]
inside the respective tubes for fixed \(M\). The jumps have a global tempered seminorm estimate with the same kind of prefactor and a fixed order. To check uniformity, one may use unit intervals of the **scaled** intermediate energy. The bound (97) on the interval of index \(j\) against the two endpoints costs at most \(C_{\rm th}(1+j)^5\) for each field when \(b\le1\). Translation oscillations are in the scaled momentum. Removing the integer part of the intermediate frequency and integrating in time gives arbitrary inverse powers of \(1+j\) as in (101), with the remaining generators for the oscillations bounded at a fixed cost. This gives the uniform tempered bound. Splitting by a fixed angular cutoff with the Taylor subtraction at zero as at (210)–(211) gives (275). All arguments can be made on scalar matrix elements, with constants uniform on the two unit balls. In particular no total dimension factor for an energy range occurs here.

### Which small errors can be moved

**PROVED.** We give details of the analytic estimate used for (274). On a fixed real open box on which the jump in (275) is negligible in a fixed finite distribution order on compacta, one has the following property in smaller complex neighborhoods of its real points.

* For each prescribed exponent \(A>0\) there are holomorphic representatives \(H_b\) there of norm at most \(e^{C n}\), with \(C\) and the neighborhoods independent of \(A\). They differ from \(F_{b,+}\) and \(F_{b,-}\) by at most \(e^{-A n}\) on designated compact interior portions of the respective tubes. One can specify any finite list of such portions within the smaller neighborhoods. The representatives may depend on \(A\) and on that list.

Call this the approximation property. Statements are for sufficiently late members of the sequence. The same property passes to overlapping representatives. More precisely a comparison to any desired exponential accuracy on a smaller compact overlap follows from requiring sufficiently high initial accuracy on a ball there inside a common tube, followed by three circles in finitely many overlapping interior balls. Work on smaller common polydisks or on the relevant connected component. A fixed finite chain preserves the assertion **for every prescribed exponent**, since it retains a fixed positive fraction of the initial exponent, with an additive loss depending on \(C\) and the chain. This applies also to additional complex variables on smaller compact sets.

Here is the proof of the property at the starting boxes. Apply (211)–(212) with no polynomial factors and the bound (275). The jump tested on the diameter can be made \(O(e^{-B n})\) for every \(B\), with the inverse powers of the distance paid there. A fixed finite distribution order \(l\) takes the place of 12, and the smoothing cost in three coordinates is \(\rho^{-l-3}\) instead of \(\rho^{-15}\). Hence an arbitrary exponent is available in the pointwise error. In the Chebyshev step take the truncation at \(C' n\) with \(C'\) large depending on the required exponent, taking a yet larger exponent in the diameter estimate. The geometric part of the bound sums on a fixed smaller complex strip, at cost at most \(e^{C n}\) with \(C\) independent of \(C'\). The nongeometric part there, including the strip loss \(e^{O(C'n)}\), can be made at most one. The omitted tail on the real angles has the arbitrary requested gain by the same geometric mean with the differentiable bound as at (212). This gives the error first at real spatial momenta on compact time subdisks of either half. To extend that accuracy to interior complex sets use the real-segment estimate following (212) and then overlapping balls. This proves the starting assertion. A utility of this formulation is that later continuations need no estimate at the real boundary, only (275) on the original functions.


**PROVED, approximate version of the two double cones.** The approximation property propagates through the real diamonds constructed before (240) and at (253). We detail the Cauchy argument. If it is available near the real segment used there, take the rectangle in \(z\) from the proof, with the real parameter \(\eta\) in a compact interval, including the paths from zero to the required centers. One can also allow a sufficiently small complex transverse neighborhood. Close the rectangle with the available holomorphic representatives at its two ends. Use the appropriate tube functions on the horizontal edges. Instead of testing polynomial moments, integrate these boundary values against
\[
                          \frac{d z}{2\pi i (z-\zeta)}
\]
in positive orientation. This gives **one** holomorphic function at interior \(\zeta\), with an \(e^{C n}\) bound on smaller compacta. It is holomorphic also in \(\eta\) near its real interval, since the end positions stay in their crossing neighborhoods and the horizontal edges use fixed strict tubes after the change of variables. A discontinuity between formulas at a vertex of the contour is harmless to this integral.

For \(\eta\) sufficiently near zero the interior is covered by the original tubes and the neighborhoods of the segment. The integral therefore agrees to arbitrary exponential accuracy with the respective tube values on designated interior disks just above and below the real line. To see this, subdivide the closed contour region into finitely many small rectangles, each with one formula holomorphic on a neighborhood, using the representatives in a band about the real line. Choose band subdivisions at real centers inside the given cover, so neighboring representatives agree to the desired accuracy on the shared edges by the preceding overlap argument. The upper and lower outer boundaries of that band are strictly inside the tubes. Sum Cauchy's formula on the pieces. On internal edges the two integrals cancel up to the specified error times a fixed length and kernel bound. At the evaluation point use a piece containing a small closed disk strictly inside. One can make the same comparisons on the two end edges. These choices persist for small complex perturbations of \(\eta\) and of the transverse variables, by using strict margins. This proves the claimed accuracy there.

Now move \(\eta\) along the real compact interval by three circles, comparing the integral with \(F_{b,\pm}\) on those interior disks. The comparison is between holomorphic functions throughout the motion with the requisite exponential bounds, since the disks stay strictly in their tubes. This recovers the approximation property locally near the real images, by the analytic coordinate change (including \(\eta\) as a complex variable) and propagation on compact subsets inside either tube. The change is locally invertible since the two \(\tanh\) derivatives in the null directions are nonzero there, as are the extra exponential derivatives in (253). Thus the result applies to the entire open square in either set of null coordinates. A finite choice suffices on a compact target. No estimate of a pointwise boundary value of the jump has been used.

### Continuing past opposite null directions with errors

**PROVED, an accurate version of the finite tube completion.** In (240) suppose that on each of the fixed compact regions used in that proof there are local holomorphic representatives, of norm at most \(e^{C n}\), matching on smaller overlaps to any desired exponential accuracy by the choice of representatives. We require only a finite collection of charts along the contours, paths and specified overlaps, all with strict margins, on which such choices can be made simultaneously. Then there is a **single** holomorphic function on a neighborhood of the compact target of that proof, still bounded by \(e^{C' n}\) with \(C'\) independent of the requested accuracy, and matching the given representatives to arbitrary exponential accuracy on specified compact overlaps with the original tube. The real width required is still finite and determined by the geometry alone.

Here are the details replacing the qualitative approximation in (241). In real dimension \(j\), put
\[
  G_\lambda(z)=(\lambda/\pi)^{j/2}e^{-\lambda\sum z_i^2},\qquad
  K_{\lambda,N}=\sum_{l=0}^N\frac{1}{l!}
                                  \left(-\frac{\Delta}{4\lambda}\right)^l
                                                    G_\lambda,\qquad
  \lambda=C_0 N .                                                          \tag{276}
\]
Integration against the kernel on the real space reproduces at the origin every polynomial of degree at most \(2N+1\). Indeed its Fourier transform is
\[
               e^{-|k|^2/(4\lambda)}
                     \sum_{l=0}^N (|k|^2/(4\lambda))^l/l!,
\]
by the elementary Gaussian integral and integration by parts. This has constant term one and all other indicated Taylor coefficients zero. For constants depending only on dimension,
\[
     |K_{\lambda,N}(z)|\le C^N C\lambda^{j/2}
                 \exp\{-c\lambda|\Re z|^2+C\lambda|\Im z|^2\}.              \tag{277}
\]
In fact the Taylor coefficients at \(t=0\) through order \(N\) of \(G_{\lambda/(1-t)}(z)\) sum to the kernel at \(t=1\) in the **truncated** series. This follows by differentiation in \(t\), using \(\partial_t G_{\lambda/(1-t)}=-\Delta G_{\lambda/(1-t)}/(4\lambda)\). Apply Cauchy's estimate at \(|t|=1/4\), using the real part of \(\sum z_i^2/(1-t)\) and absorbing the cross term into the two squares. This proves (277).

On the base of (241) integrate against \(K_{\lambda,N}\) instead of \(G_N\), using the available representatives on a fixed subdivision. Take \(D'\) large enough for (277) to give exponential decay in \(\lambda\) on the sides in the desired shifts of the integration box, allowing a fixed positive margin. This needs only to exceed the real-part bound plus a fixed multiple of the imaginary diameters plus a fixed margin, before choosing \(C_0\). Shift the box toward the desired imaginary part in the original base, on the finite paths used in (241). Stokes' formula still holds up to face errors as small as desired. Subdivide the swept boxes into fixed small pieces inside the charts, on each of which the holomorphic top form is closed. Internal face differences cost at most the chosen overlap error times \(e^{C_2 N}\), by (277) on this compact set with \(C_0\) fixed. Use the same argument at initial or terminal subdivisions. The finitely many paths, with small terminal extensions, admit a common finite subdivision in their parameters by compactness. In particular for a disk boundary compact set one uses a finite cover with these small extensions, not a number of charts increasing with \(N\).

On the shifted real slice through each target in the original tube let \(r>0\) be a common smaller radius of holomorphy of a local representative, using a finite cover. It is harmless to use that one representative throughout a smaller real ball, by the overlap bounds just paid. On the ball of radius \(r/2\) the Taylor remainder after degree \(2N\) costs at most \(2e^{C n}2^{-2N}\) by Cauchy on each line. If needed shrink this ball by a fixed factor so its bound absorbs \(C^N\) in (277) with an exponential gain. Outside this smaller ball the Gaussian bound absorbs the Taylor polynomial too, by taking \(C_0\) sufficiently large. In detail at displacement of length \(s\) the polynomial is bounded by \(e^{C n}(2N+1)\max(1,(s/r)^{2N})\). On \(s\ge c' r\) the quantity \(2\log^+(s/r)/s^2\) is bounded. One can retain half the Gaussian for integration and still gain \(e^{-c_1 N}\) after all fixed-base exponential factors. This also handles the part of the polynomial integral outside the shifted box. By reproduction the total error on the projected compacta of the original tube is at most
\[
                e^{C n-c_1 N}+e^{C_2 N}\,(\text{overlap error}),
\]
enlarging constants. Thus take \(N\) a sufficiently large fixed multiple of \(n\) depending on the requested accuracy, and require still greater initial agreement on overlaps.

The resulting entire function is bounded by \(e^{C' n}\) on the compact boundaries of the disks in the convex-hull argument of (241), by the approximation just proved there. The maximum principle gives that same bound inside and on the neighborhoods of the desired centers obtained by small shifts. This proves the asserted version of (240), with \(C'\) independent of the requested exponent. The same reasoning preserves holomorphic dependence on extra small complex parameters. The correction in (276) matters. Ordinary Gaussian smoothing of an analytic function by itself need not have exponentially small error.


**PROVED, opposite null points.** The conclusion just before (242) about moving a hole from \((1,e_1)\) to \((-1,-e_1)\) holds with the approximation property at the input and output neighborhoods and at the requisite compact spacelike set. To see this, the logarithmic square domains in (242) use the genuine tube functions. Join them near the opposite-sign vertices using the available representatives at strictly spacelike points. On compact overlaps one has arbitrary exponential accuracy, by the property and the overlap argument. Use separate normalizations of \(u,v\) as at (242). For the applications to spacelike compacts obtained through (253), the sizes of the available neighborhoods could now depend on how narrow the original spacelike tests were. Here is how to avoid any circular choice of a width in (240).

It is enough to use a **fixed** family of disks with imaginary boundary in the open squares and the joining vertices, allowing the connecting arcs to pass straight through those vertices. More explicitly for the finite convex-hull target take plateau points strictly inside finitely many squares, with interior room in their convex hull as at (241). Connect them by smooth paths in the squares, reaching each common vertex, stopping smoothly there and leaving into the next square. Use fixed parameter times and plateaus with the required means. These curves and the real widths of their holomorphic disks can be bounded independently of the eventual radii of crossing **at the vertices**. One can for example vary just the plateau lengths for nearby means, keeping the connecting paths and times fixed. The plateau weights have a continuous affine local choice near any interior mean, by starting with positive weights and solving the linear equations for small perturbations. All boundary curves on the resulting compact center charts have uniformly bounded derivatives through order two, hence uniformly bounded analytic real parts by the absolutely summable Fourier series. The paths for the integration-box shifts also have bounded imaginary diameters, through those vertices. One may thus choose a finite real width first. On that width require the approximation property on the compact real spacelike regions of the joins with a little room. Compactness then supplies whatever positive chart radii are available. The finite cover and subdivisions for (276)–(277) may depend on those radii. This is enough for the compact overlaps and estimates, with a sufficiently small transverse neighborhood chosen last.

There is another radius in this argument, that of the starting **null** crossing in \(w,z\) just after (242). To keep the list of real spacelike sets independent of the accuracies, fix its geometric size first, as specified in the application below. In \(|w|<2r_0,\ |z|<4r\) use a representative from that crossing and denote its series coefficients in \(w\) by \(a_j(z,k')\). The bound on \(|z|\le3r\) is \(e^{C n}r_0^{-j}\). For \(|\Im z|\ge\epsilon_0\) there, use the just-proved continuation on \(|w|\le12\), with a little extra room. The two functions agree to arbitrary exponential accuracy on compact interior overlaps near \(w=0\), by comparing on the strict original tubes and propagating over the overlap, as in the exact proof. Thus for any fixed \(B\), taking sufficiently high starting accuracy gives
\[
           |a_j(z,k')|\le 2e^{C n}12^{-j},\qquad 0\le j\le B n,
                  \qquad |\Im z|\ge\epsilon_0,\quad |z|\le3r .
\]
Indeed the coefficient error on a smaller fixed \(w\)-circle is at most \(e^{-A n} c_0^{-j}\), absorbed by this bound by choosing \(A>B\log(12/c_0)+1\) on that overlap.

For \(|z_*|\le r/2\) apply the same log sub-mean estimate as at (242) to each of these coefficients on the circle of radius \(r\) about \(z_*\). The same small fixed \(\epsilon_0\), determined by \(r,r_0\), gives \(2e^{C n}7^{-j}\). Truncate at \(\lfloor Bn\rfloor\). On \(|w|<6\) the sum is bounded by \(e^{C'n}\) independently of \(B\). On compact overlaps where \(|\Im z|\ge\epsilon_0\) it agrees to arbitrary required exponential accuracy with the large-\(w\) continuation. Indeed the omitted tail of the latter costs \(C e^{Cn}2^{-\lfloor Bn\rfloor}\), and the coefficient errors through the truncation can be made still smaller even after multiplication by \(6^j\). Choose \(B\) first for that tail and the earlier accuracies afterwards.

Use the two strict tube overlaps near \(z=\mp ir/4\) and \(\Im w\) just to either side of \(\pi\) as after (242), with \(\epsilon_0<r/8\). Interior propagation along a fixed path inside the respective tubes and the truncated domain takes these comparisons to interior balls arbitrarily near \((-1,-e_1)\). For example one can decrease \(|z|\) along each indicated ray at the fixed nearby imaginary angle, then take the angle closer to \(\pi\) while retaining the strict signs. The paths need only reach fixed interior balls. Three circles on compact connections inside each tube then gives the property on a fixed small neighborhood of the negative point. A neighborhood in the **two longitudinal variables** can be fixed using \(r,r_0\) alone. For the other two coordinates a sufficiently small positive radius after the compact choices suffices. The constants in the exponential bounds do not involve the requested accuracy. This proves the opposite-point assertion with errors.

### Where the spacelike readings are used

**PROVED.** For fixed \(\delta\), negligible (271) gives negligibility of every momentum density component \(J_{3i}\) between any two sufficiently small boxes with transfer in a fixed compact patch of the hyperboloid
\[
                    q^2=-1
\]
and with endpoints bounded in the scaled cone. This includes small open neighborhoods of the patches with the following energy proviso. A spatial rotation and a boost carry the central transfer at each patch to \((0,e_1)\), with a bounded factor on the endpoint energies for the prescribed compact. Keep room for small additional boosts and rotations taking a sufficiently small neighborhood inside \(\mathcal O_\delta\). The linear span of the transformed labels for these additional transformations contains all traceless components, by (147). Indeed annihilation on any open neighborhood of the identity implies annihilation for every finite product of boosts and rotations, by analyticity in their parameters. At the preceding fixed transformation the traceless space is preserved and the action is invertible. A finite spanning list therefore suffices. Use covariance between arbitrary bounded-energy vectors as at (146), covering each transformed compact pair by smaller boxes inside the target. Norms add over any fixed finite partition. Constants can depend on \(\delta\). All boost costs in energy are bounded independently of \(\delta\), since one can take the additional transformations arbitrarily small. Endpoint upper bounds imply positive lower bounds here by \(-(p-r)^2\le4p^0 r^0\) in the two cones. Thus it suffices to choose \(K\) large enough for the compact sets in question, independent of the neighborhood thickness.

Consequently the jump (274) is negligible in a fixed distribution order wherever either \(q\) or \(h-q\) is in those neighborhoods. This is the assertion for both orders of the product. On the given compact momenta the intermediate spectral range is bounded. Partition the three spectral ranges into sufficiently small boxes. For the first transfer condition the block on the \(A\) leg is negligible, for the second the block on the \(B\) leg is. The other block has (97). A smooth function of \(q\) inserted against (274) is a multiplier of the difference across \(A\). After restricting to the boxes it costs a fixed smooth seminorm by the absolutely summable Fourier expansion as at (209), with arbitrary external projections on **both** sides. Equivalently integrate translated copies of the first matrix against the inverse Fourier transform of the test, with the aid of the spectral restrictions just described. A piece whose transfer support misses the test is zero, by the separated expansion or by partition with room. This proof works uniformly on smaller patches for all \(h\) sufficiently close to the fixed \(h_0\), using the second condition in neighborhoods of \(h_0-q\) and shrinking the external boxes as needed. It avoids any operator-valued substitution into a distribution at one sharp external difference.

Apply the approximation property first in \(q\) and then separately in \(h_0-q\) near these unit hyperboloids. The analytic tubes are invariant up to interchange under the latter **fixed** translation and sign. By the logarithmic diamond (253) with \(\rho_*=1\), we can obtain that property near any required compact strictly spacelike sets in either variable. Importantly, the sizes of the **target** neighborhoods can be fixed by the length of the real segments requested in (253), independently of the thickness of the original patches, for purposes of the next step. We justify this detail.


**PROVED, restoring the neighborhood size.** Suppose every point of a closed real box, with some room, has the approximation property on possibly very small complex neighborhoods. At interior points it also holds on disks with sizes determined only by the real margins, with constants in the accuracy estimates still allowed to depend on the original complex cover. To see it, use first a time rectangle of real half-width \(r\) and imaginary half-height \(r\), with the real diameter interior to the box, allowing a real spatial box of comparable width. Use the Cauchy integral of its boundary as in the double cone proof. On each short vertical piece around the two real endpoints take the available representatives, elsewhere take the strict tube values. Cover the real spatial parameters by finitely many charts for the endpoint choices. On overlaps one may average with a fixed smooth real partition of unity. Retain ten bounded real spatial derivatives, at cost at most \(e^{C n}\) by Cauchy's estimates on those finitely many smaller charts. Thus the center function is holomorphic in time on a disk of radius \(r/2\) and has those real spatial bounds. It approximates either tube function on fixed smaller time disks off the real axis to any desired exponential accuracy for all the real spatial parameters. This follows by the same contour subdivision over the diameter, since the original property is available **everywhere along it**. In particular for the short pieces one may choose their lengths by a finite cover after fixing \(r\).

Use the Chebyshev argument of (211) now on a real spatial box fixed by \(r\), starting in a time disk about the point at imaginary height \(r/20\). The true tube has a fixed angular strip there by the strict tube condition. The approximation on real spatial coordinates can have any desired exponential accuracy. The same Fourier bound, three circles and truncation as in the starting property therefore give joint holomorphic representatives about the center with **geometric radii depending only on the real margins**. They approximate both functions first on real spatial parameters and compact time subdisks off the real axis, then on interior complex sets by propagation. This proves the assertion. It is not an inference from smallness in a finite number of real derivatives.

**PROVED, geometry for all the external differences.** If \(h_0\) is strictly spacelike, the property near \(q=0\) already follows by using \(h_0-q\) there. Otherwise \(h_0\) is nonzero and timelike or null by (273). Reverse all signs if necessary so its time component is positive. Choose a spatial direction perpendicular to its spatial part and rotate notation so it is \(e_1\). Choose \(Q>0\) large enough that
\[
            (h_0-(Q,\pm Q e_1))^2=h_0^2-2Q h_0^0<0 .
\]
Apply the property in \(h_0-q\) to get the two positive null neighborhoods in \(q\). After restoring the sizes as just proved, use the opposite-point argument at scale \(Q\) on one of them to give the negative endpoint as at (244). The compact list for the joins in that argument uses the property in \(q\) at strictly spacelike points. Fill the interior of the segment at \(\mathbf q=-Q e_1\) by the same property in \(q\). It only needs a compact part strictly inside the cone's exterior, since the two endpoint intervals in the time variable have fixed positive lengths. The ordinary double cone now extends the property to a neighborhood of zero. This works also for a neighborhood of \(h_0\) as a restriction on all external differences. The scale \(Q\), the rotation and the centers used in the changes of variables stay fixed on such a neighborhood.

Here is a precise order of compact choices, including the quantifier on \(K\). First do the real geometry for each \(h_0\) and a small macroscopic neighborhood of it, using room inside the strict spacelike sets, with (273) fixed. For a timelike or null center one may prescribe fixed real boxes about the two positive null points which stay strictly spacelike after subtraction from the center or any sufficiently close difference. Restore complex crossing sizes using these real boxes. Choose the finite logarithmic strip geometry for the opposite point, then the needed real spacelike sets and the middle of the segment as above. The final longitudinal radius used to specify its uncovered middle is fixed by that geometry. These choices for \(h\) concern distances to the null cone, not yet the thickness \(\delta\). One may move the center **within** the chosen small macroscopic neighborhood, using \(h_{\rm new}-q\) in the second comparison instead. The necessary real sets for that comparison stay inside a compact spacelike enlargement. All the geometric choices can thus be covered by a finite list by compactness of (273). Enlarge the spacelike sets once more by small fixed margins, choose the lengths in (253), then an upper bound on all the energies (including those in the transformations to the static frame). For the hyperboloid tests the preceding positive lower bound applies as well. Fix \(K\) with room for both.

For the given \(\delta\) take the actual neighborhoods of the hyperboloid readings and further subdivide the external differences into **finitely many** much smaller sets as necessary. In each use a center in that set. This ensures that the condition on \(h-q\) holds on the needed patches about \(h_0-q\). The inclusion in the larger compact spacelike list already chosen is preserved. All the continuation estimates are then made at fixed radii before sending \(b\) down. In particular the geometry does not require testing larger and larger energies in units of \(b\) as an approximation becomes more accurate. This proves the claimed approximation property at zero for (274).


### From an approximate crossing to the actual rotation

**PROVED.** We need to turn the property at zero into a statement about the **unsmoothed** jump of the original matrix. We give the last test explicitly. In the dimensionless displacement variable of (274) use
\[
   f_N=f^{*N},\qquad
   \chi_N=\chi(\cdot/(C_0N))*g^{*N}.
\]
Here \(f,g\) are nonnegative smooth compact probability bumps in the unit time interval about zero and the unit spatial ball, positive near their origins, and \(\chi\) is the cutoff of (98), \(C_0\) a sufficiently large numerical constant. Then \(\chi_N=1\) on the ball of radius \((C_0-1)N\), with support inside radius \((2C_0+1)N\). The support of \(f_N\) lies in \([-N,N]\). The angular jump calculation at (99) applies by dilation to these windows, since it needs only a constant core, a smooth cutoff and the strict side margins, enlarging \(C_0\) if needed. The physical matrix of the output \(J_{3j}\) between the external boxes is thus a fixed linear combination of the jumps (274) tested with the transforms, with signs according to the convention, of
\[
                     b^{-4}\, f_N(x^0)\, x_i\chi_N(\mathbf x) .              \tag{278}
\]
Indeed the time weight has integral one and the spatial element and linear coefficient give \(b^{-3}\) and \(b^{-1}\). We have not inserted a dilation law for the quantum fields.

Omit the factor \(b^{-4}\) momentarily. Outside any fixed neighborhood of the origin, every fixed weighted Fourier seminorm of the transforms in (278) is at most \(C N^{C}\theta^N\), with \(\theta<1\) depending on the neighborhood. To verify this, the Fourier transforms of the probability bumps have modulus strictly below one off zero by the equality case of the triangle inequality on an open set. They tend to zero at infinity by integration by parts. Their \(N\)-th powers retain exponential decay outside the neighborhood after any fixed number of derivatives, with polynomial factors in \(N\), reserving finitely many of the original factors to give any required inverse power at infinity. The spatial cutoff contributes at most fixed powers of \(N\) to these estimates. Multiplication by \(x_i\) is one additional derivative. On a compact interval of the real time frequency away from zero this exponential bound persists for all \(|\Im q^0|\le c_0\) with \(c_0>0\) sufficiently small, by continuity. For arbitrary bounded real part, height at most \(c_0\) instead costs at most \(C N^{C} e^{c_0 N}\) by compact support.

Work inside a small product box at zero given by the approximation property. Insert spatial and time cutoffs supported in the box, both one on smaller neighborhoods of zero. The remainder costs \(e^{C n}C N^{C}\theta^N\) by the global distribution bound. On the compact piece shift the two time contours to \(\Im q^0=\pm c_0\), reducing \(c_0\) to fit. Here is the justification with the nonanalytic time cutoff \(\phi\). Extend it at \(x+iy\) by \(\sum_{j=0}^{M+2}(iy)^j\phi^{(j)}(x)/j!\), with \(M\) enlarged to cover (275). Its \(\bar\partial\) is \(O(|y|^{M+2})\) and supported in the transition strips away from zero in real part. Apply the integral form of the Cauchy–Riemann equations to this product against each holomorphic function, starting at height \(\pm\epsilon'\) and letting \(\epsilon'\downarrow0\). The boundary convergence applies to this family of tests tending smoothly to the real test at fixed \(b,N\), by the distributional bounds as in (211). Subtract the **same** approximating holomorphic representative from both functions first, which leaves the boundary difference unchanged. On the transition strips (275) and the exponential Fourier estimate just proved bound the error integral by \(e^{C n} C N^C\theta^N\), enlarging \(\theta<1\) if necessary. The \(\bar\partial\) power makes the bound integrable down to the edge. On the two displaced horizontal contours the remaining costs are at most \(C N^C e^{c_0 N-A n}\) by the approximation property. All these estimates are on the unit balls of the two external projections.

For any fixed requested power of \(b\), first take \(N\) a sufficiently large multiple of \(n\) to pay the exponential tails, then \(A\) sufficiently large to pay the horizontal contours, including \(b^{-4}\) throughout. Thus the matrix of each output \(J_{3j}\) is negligible. This contradicts (265) as explained at (273).

Finally this contradiction gives some **finite** \(D_\delta\) in (272). If none worked, take successively larger integer exponents and smaller \(b\) witnessing failure, giving the negligible sequence. The exponent can even be chosen independently of the fixed polynomial prefactor in (97). Indeed if for each integer exponent a different system with a fixed such bound failed arbitrarily late, select one failing \(b\) in each so small that the prefactor is at most \(e^n\). The estimates (268)–(270) in the proof of (265) work along this sequence with that additional factor, increasing the fixed multiple in \(N\) and \(D\) there and decreasing \(\lambda\) once. More explicitly allow \(e^{2n}\) on products of the two crude field bounds before choosing \(C_0\) in (268), \(e^n\) on (269) and \(e^{2n}\) on the high-energy term of (270). All are absorbed with fixed numerical choices for \(a=1,d=2,\epsilon=1\). Use **this** \(\lambda\) from the outset in (273), hence also in choosing \(K\). The analytic argument used just the resulting fixed-order bounds (275). It gives the same contradiction. This completes the proof of (272).


### Corollary 6. One filtered Wilson column

**PROVED.** Fix a smooth \(0\le g\le1\) supported inside \(\mathcal O_\delta\), identically one on \(\mathcal O_{\delta/2}\). Fix a real smooth radial probability bump supported in a ball of radius \(<1/4\). For integer \(L\ge1\), let \(A\) be the normalized slab of width \(2L\) marked once at its center by this bump on \(iJ_{32}\), in the same conventions as (106) and (255). Form the matrix on the **original** transfer spectrum
\[
            (\widetilde A_L)_{ij}=A_{ij}\,
                   g\big(L(E_i-E_j),L(\mathbf k_i-\mathbf k_j)\big).         \tag{279}
\]
Use (255)'s convention on positive transfer slots and periodize the spatial multiplier as there. The other slots contribute zero because of the strict margins. We use \(\mathcal U_L\) for the ordered \(\liminf_{P\ {\rm refined}}\liminf_{\rm mesh}\) of the root in (106) with \(\widetilde A_L\) in place of \(A\). Use the same data for all \(L\). Then
\[
   \boxed{\quad
        \inf_\xi m_\xi=0\quad\Longrightarrow\quad
                \mathcal U_L\ge c L^{-D_{\delta/2}}
                         \quad\text{for every sufficiently large }L .
                      \quad}                                               \tag{280}
\]
In particular faster decay than every power along **any sequence** of integers suffices for a common positive gap. Only one field component and one compactly supported transfer multiplier are needed. The mark in (279) is generally not Hermitian. The use of \(\widetilde A_L^*\widetilde A_L\) in the alternating column is intentional. Filtering is a spectral operation on the finite-volume transfer, not a modification of the action. It can equally be made by integrating spatial and real-time conjugations of the one insertion as below. There is no criterion on the size of an entry of an unnormalized kernel.

Here are details of the passage. On the continuum space in each character let \(\widetilde S_L\) be the same transfer multiplier on the heat-sandwiched, smeared insertion, implemented by integrating its translates under the real spacetime unitaries against the inverse Fourier transform. Fix Fourier signs so that its blocks have (279). This is a bounded map on operators with norm at most the \(L^1\) norm of the inverse transform, independent of \(L\) by scaling. One can first use weak operator integrals, or integrate the norm-continuous translates here by the heat margins. On bounded joint spectral ranges the block rule follows by approximating the unitaries by finite spectral lists as in (236). On the tori use the sampled inverse transform for spatial translations, exactly as at (258), with the time unitary from imaginary powers of \(R\). At fixed \(L\) the sums of its absolute integral weights are uniformly bounded for all sufficiently fine meshes. The time unitary only acts on positive slots and the overall normalization of the energies cancels. The spectral formula is independent of choices inside an eigenspace. Norm bounds on the marked slabs with a little time to spare follow from (84) as at (258), since unitary conjugation preserves each Schatten norm.

The column passage gives
\[
                        \|\widetilde S_{L,\xi}\|\le\mathcal U_L             \tag{281}
\]
in every character. To see it, apply (108) to the filtered matrix with a common extra heat \(a_j>0\) on each side, then (96) to a fixed word vector as in (107). The left squared norm of (96) is a two-copy measurement of the padded filtered mark between the original word and its reflected adjoint. Expand the two integrals of translates **before** taking the limit. Each conjugation is insertion of opposite time and spatial translations in the neighboring gaps of that mark. The two real time parameters enter by imaginary time-length changes with the real parts of the available empty intervals unchanged. The total time remains \(P\). Thus the complex argument at (258) applies to these two changes as well. More explicitly each of the two parameters may vary with real part less in absolute value than one quarter of the smallest reserved margin. The strict gaps and the common Schatten bounds give a holomorphic trace with a uniform bound, including on the imaginary axes, by (84). For dense real shifts inside these margins it is the ordinary separated reading of translated bumps. This also holds for the bumps approximating the two words, which remain at fixed positive distances. The identity theorem, the translation estimates on compact sets and the summable tails of the sampled transform give the limit by precisely the argument after (258). Linear combinations and then the point-word approximation give the resulting periodic norm inequality.

To see phase localization directly, on sections the operator is the integral of the translates of the uniformly bounded sandwich, hence acts in each character by its own \(\widetilde S_{L,\xi}\). For instance the real-time unitaries on the padded vectors can be approximated strongly by continuous functions of \(e^{-H}\) with a large-energy cutoff, while the spatial translations translate the actual point words. These operations agree on the periodic section space by their Gram entries. The integral is therefore the indicated operator there. The squared norm with a fixed word on the left is continuous in the character. For compact displacements use the same analytic extension at fixed positive margins, this time with (95) uniform over characters and continuity of ordinary real Euclidean readings. The same compact convergence argument and the inverse-transform tails apply. The section multiplications used after (96) are available on the input vector. The filtered operator commutes with those scalar multiplications on sections, since its action is character by character. Thus testing the inequality on the input multiplied by the positive part of a proposed violation, approximated as at (54), gives the character inequality. Equivalently the continuous squared norm just described is a limit of functions of Gram entries, by taking real Euclidean approximations on the compact space and using the same uniqueness argument. Finally remove the extra heat on word vectors. This proves (281).

If \(m_\xi<1/L\), apply (272) with \(b=1/L\) and \(\delta/2\). On the resulting boxes the multiplier of (279) is identically one. The two heat factors may be removed there at total cost at most \(e^{2K}\). The bump multiplier in (198) is uniformly near one on these shrinking transfers and is invertible there as a matrix multiplier at bounded cost. Indeed the norm of each translation-generator commutator on the two scaled boxes in physical units is \(O(K/L)\), by the cone. The integrated conjugation, also for the bounded Euclidean displacements of time, therefore differs from the identity map in operator norm on this block space by \(O(K/L)\), and its inverse is given by the norm-convergent geometric series for large \(L\). Thus (281) gives \(\mathcal U_L\ge \tfrac12 e^{-2K}L^{-D_{\delta/2}}\). If the infimum gap is zero there is such a character for every \(L\), even when no single character has zero gap. This proves (280).

**PROVED, exact status of the converse.** On the continuum side, common exponential suppression of the filtered matrix in (281) does follow from a common gap. The vacuum row and column are killed by the spacelike support, by the spectrum condition. For \(L\ge1\) keep unit heat on each side of the fixed smear and use the remaining heat on the positive spectra at cost \(e^{-2(L-1)\inf_\xi m_\xi}\). The filter costs a uniform constant and commutes with both heats. In particular the condition of decay faster than every power on a sequence for the supremum of these **continuum** norms is equivalent to a common gap. We have only a **sufficient** condition with the actual finite column root. The limiting inequality (281) goes in one direction. There is no assertion that exceptional states on the tori have disappeared from that root.

**ARGUED.** The distinction from (256) and (260) is useful. Here the width is a fixed fraction of a shrinking momentum. One needs only a rate in that momentum, and there is no exact zero hypothesis. In exchange the two legs are allowed to be arbitrary states. Replacing the norm by a single vacuum norm would give an identically zero measurement for the elementary spectral reason just used. For Yang–Mills I have no upper bound meeting (280)'s contrapositive.


## A static transfer can use the whole interval up to the energy ceiling

**ARGUED.** There is a way of making (247) and (260) substantially more precise. It also gives a much shorter way to pass through the vertex for these applications. The key change of frame is to measure the two endpoint energies **after** making the transfer static, before imposing a ceiling. A timelike path then gives zeros away from the origin. Just taking its ordinary double cone can miss the origin. I use an extra spatial variable for a wave equation, and the **union** of two regions of zero to supply a full set of zero Cauchy data. I give details for centered local products, for which the Fourier support needed in the wave construction is allowed to stick out of the cone by a bounded translation.

### Theorem 34. Explicit spacelike and static tests

**PROVED under the inputs of (246)–(249), using the additional periodic inputs of Theorem 30 just for its reading.** Put \(A=M_1=\mu_Z\) for the curl threshold. In either version of (246) let \(M=M_i\). Then
\[
                 M\le A\le 2M .
\]
For every \(\rho>0\), improve (248) to
\[
  \boxed{\quad
  \sqrt{M^2+\rho^2/4}\ \le\ b_i(\rho)\ \le\
  B_i(\rho)=
    \begin{cases}
       M\sqrt{1+\rho^2/A^2},&M>0,\\
       \rho,&M=0 .
    \end{cases}
  \quad}                                                                   \tag{282}
\]
For every \(b>B_i(\rho)\) the densities of (249) **cannot all be flat** at \(\rho\). In particular when \(M>0\) the excess energy in this test is at most quadratic for small \(\rho\). If \(A=2m>0\) the two bounds coincide for the full space. This last statement is conditional on the indicated equality of thresholds. There is no assumption of an isolated particle or elastic scattering.

On the periodic table take \(A\) to be its positive curl threshold. For the statistic (259) with its stated order of limits, for every \(0<k<b\),
\[
   \boxed{\quad
        \mathcal D_b\text{ flat at }k
              \ \Longrightarrow\quad
          A\ge\sqrt{b^2-k^2},\qquad
          \inf_\xi m_\xi\ge\tfrac12\sqrt{b^2-k^2} .\quad}                   \tag{283}
\]
Thus the accumulating-zero and faster-than-all-powers tests after (260) apply anywhere in \(0<k<b\), with this explicit conclusion. The periodic version of (282) for the curl applies as well. In a character the corresponding flatness test in version 2 even gives \(m\ge\sqrt{b^2-\rho^2}\) for \(0<\rho<b\), using \(A\ge m\). That version uses all the indicated rows. For (283) one still uses only three original stress labels with a single choice in the middle. Throughout, flatness is of the limiting tested functions. No exact matching of two finite-box energies is needed.

### A lifted equation for the jump


**CITED for method.** See [Bernd Kuckert, *Spin & Statistics, Localization Regions, and Modular Symmetries in Quantum Field Theory*, §3.3](https://www.physik.uni-hamburg.de/th2/ag-fredenhagen/dokumente/desy-thesis-98-026.pdf#page=19), Lemma 3.3.2 and the proof sketch of Theorem 3.3.4. Local `dl/kuckert-complete/desy-thesis-98-026.pdf`, SHA-256 `cd9f02483cf684f15f92fc7aba78b679eadc04f67ac8c13f5fca424d70cd08d7`, `scratch/pdf-K/3.txt` 1–15, `19.txt` 20–45, `20.txt` 1–15 and 46–57, `21.txt` 1–21 with some OCR errors. The cosine extension and Cauchy surface idea are the Asgeirsson and Jost–Lehmann–Dyson methods there. Here the wave runs in **momentum**. I prove the needed version, including the support enlargement, and do not use a general assertion about admissible hyperboloids or existence of a suitable surface. The first download under `dl/kuckert-1998/` timed out. Only the complete second download was used.

**PROVED.** Take a scalar testing of \(D\) from (250) with any bounded external vector in the prescribed support. In these arguments \(D\) denotes the Fourier jump, \(q=(t,\mathbf k)\), and \(x\) is the original spacetime variable. Its inverse transform \(D^\vee\) is tempered and supported where
\[
                   x^2\ge -C(1+|x|_{\rm Euclidean})
\]
by the possibly translated cones at (250). We shall use only finitely many compact straight segments in the **open zero set** of \(D\), all timelike. For each segment form its open double cone between the same endpoints in the enlarged space with one extra spatial coordinate \(s\), putting the endpoints at \(s=0\). Here and below the open double cone between two timelike ordered points means the intersection of the strict future of the earlier point with the strict past of the later point.

Suppose that at some \(T>0\) the union of these enlarged open double cones contains
\[
                  \{t=T,\ |\mathbf k|^2+s^2\le T^2\}.                     \tag{284}
\]
Then \(D\) vanishes in a neighborhood of \(q=0\). The neighborhood can be taken the same for a family with the same segments. In particular no estimate of the constants in the cone enlargement is needed to fix that neighborhood.

To prove it, regularize \(D\) by convolution in \(q\) with a smooth approximate identity supported in balls of radii tending to zero, whose Fourier transforms and each fixed number of derivatives have decay \(C e^{-c|x|^{2/3}}\), constants allowed to depend on the smoothing. Here is a construction. In one dimension convolve the uniform probabilities on centered intervals of half lengths \(j^{-3/2}\), \(j\ge1\). The sums of the independent variables converge absolutely in a bounded interval. The characteristic function is the product of sinc functions. For the first \(\lfloor(|x|/2)^{2/3}\rfloor\) factors the moduli are at most \(1/2\), and all others are at most one. The same estimate with different constants applies to each fixed arithmetic subsequence of indices. Split the sequence into \(h+1\) such subsequences to take \(h\) derivatives. One undifferentiated factor always remains, and the differentiated characteristic functions are bounded by compact support. Fourier inversion gives a smooth density. Take products in the four coordinates and rescale. Write \(f\) for one of the smoothers, with the sign and Fourier normalization chosen to give \(f*D\) below.

Define
\[
             F(q,s)=\mathcal F_{x\to q}
                   \big[\cos(s\sqrt{x^2})\ \widehat f(x)D^\vee(x)\big],
        \qquad
            (\partial_t^2-\Delta_{\mathbf k}-\partial_s^2)F=0 .            \tag{285}
\]
The cosine is entire in the square. On the indicated support and a slight enlargement it and any fixed number of derivatives grow at most polynomially times \(e^{C' \sqrt{1+|x|}}\) for \(s\) on compact real sets. For instance use Cauchy's formula in the square with complex radius one, and differentiate in \(s\) first, which costs only powers. On the radius-one circle the imaginary part of a square root is at most \(\sqrt{1+\max(0,-x^2)}\) for real original square. One may insert a smooth cutoff in \(x^2/(1+|x|_{\rm Euclidean}^2)^{1/2}\) equal to one near the support and zero below a sufficiently negative constant. Its derivatives have polynomial growth. The decay of \(\widehat f\) now justifies all operations on the tempered distribution, including any fixed derivatives and evaluation at every real \(q,s\). This proves smoothness and (285) by differentiation. At \(s=0\) the value is \(f*D\), the first \(s\)-derivative zero, and the higher derivatives are obtained from these by (285). For sufficiently small support of \(f\) **all** jets vanish on the segments.

For completeness, this implies zero in each enlarged double cone. By a translation and real Lorentz change of coordinates in \(1+4\) put the segment on the time axis. For any partial derivative of \(F\), let \(u(t,r)\) be its spherical mean at spatial radius \(r\). Then
\[
                    u_{rr}+3u_r/r=u_{tt}.
\]
This follows by the divergence theorem or by averaging the Laplacian in polar coordinates. The value at radius zero on the segment is zero and \(u_r(t,0)=0\). If the time interval is \([\alpha,\beta]\), integrate \(|u_r|^2+|u_t|^2\) on \([\alpha+r,\beta-r]\). Its derivative in positive \(r\) is nonpositive by integration by parts. The interior contribution is \(-6\int |u_r|^2/r\) and the endpoint terms are negatives of squares. Its limit at zero is zero, so \(u=0\) in the open triangle. This proves zero of all such spherical means. To see pointwise vanishing, induct on the degree of a polynomial weight in the spatial coordinates of a sphere. If the result holds through degree \(j\) for every derivative \(V\), integrate \(\partial_i(PV)\) over the ball for a monomial \(P\) of degree \(j\). The integral is zero by the result through degree \(j\) on its concentric spheres. The boundary integral is that of \(P V\) times the \(i\)-th coordinate divided by the radius. This proves the next degree. Polynomial density on the sphere proves the assertion.

The union in (284) is open and contains the compact ball. Thus at \(T\) both Cauchy data of the wave vanish on a slightly larger ball. Finite propagation backwards gives zero near the origin. Directly, integrate the usual wave energy \(|F_t|^2+|\nabla F|^2\) on balls shrinking at speed one in backwards time. The derivative is a boundary flux minus the boundary energy, nonpositive by \(2ab\le a^2+b^2\). Thus all derivatives of first order there vanish and the zero initial value gives the result. Restrict to \(s=0\), and send the smoothing radius to zero. This proves (284)'s implication.

### The price in the frame in which the transfer is static

**PROVED.** Work with external momenta \(p\) in a sufficiently small box at \((h,\mathbf0)\), \(h>0\). First take curl components on both sides as in (243). We also consider the case \(h=M>0\) with an arbitrary row \(B\) of version 2, always using a curl component in the variable \(x\). When \(h=M\) use only the relevant subspace of (246). We claim the following rule. Suppose all the densities in (249) are flat at \(\rho\), or in the periodic curl case that (259) is flat there. If
\[
                h\sqrt{1+\tau^2/\rho^2}<b,\qquad \tau>0,                   \tag{286}
\]
then \(D\) vanishes near compact subsets of the following open region, writing \(l=|\mathbf k|\),
\[
 \begin{split}
             |t|&<l,\qquad
             t+l>d,\qquad l-t<\rho^2/d,\\
             d&=\sqrt{\rho^2+\tau^2}-\tau .                                \tag{287}
 \end{split}
\]
In the case \(h\ne M\) used below we take \(h<\tau\). When exchanging the two curl letters we may also impose (287) on \(p-q\), with both variables in compact sets having strict room. This uses the second-order exchange in (244). All these statements allow a smaller external box depending on the compact sets.

Indeed on \(l=\sqrt{\rho^2+t^2}\) boost along \(\mathbf k\) with velocity \(t/l\) to put the transfer at zero time component. For \(p=(h,\mathbf0)\) both transformed endpoint energies now equal \(h\sqrt{1+t^2/\rho^2}\). The same strict margins for (286) hold for nearby external momenta and \(-\tau\le t\le\tau\), by compactness. Use a little less of the interval if needed. All boosts are finite. The middle curl tests in the new frame have flat normal densities there, by (251) and the small-boost span at (230), or by the static proof following (259). The latter proof uses only the transformed endpoints being interior. Its rough upper bound on the cost of a boost near (260) can be replaced by the actual transformed energies. More explicitly, on each smaller compact chart use the boost fixed by a point of the hyperbola and use the same transformation on neighboring radii. In version 2 it carries compactly smeared centered rows to rows of the same kind. In the static test one uses the little group argument at (259) on the static ray and then varies the Lorentz transformation along the hyperbola. All transformed endpoint multipliers are arbitrary on the interior, and smooth on the compact charts. This gives zero of every normal derivative as a distribution in the tangential variables, by integrating on the charts as in (251) and (259). The argument at (252) gives an open zero. For \(t>\tau\) on this hyperbola the first order is still absent since \(q\) is spacelike. In the other order either \(h<\tau\) and the intermediate energy is negative, or \(h=M\) and it is below \(M\), with a margin for the external box. Thus the zero holds up the positive part of the hyperbola as far as required.

Use the coordinates \(U,V\) after (252). The available diagonal \(U=V\) now starts at \(\log(d/\rho)\) and goes arbitrarily high. Every compact interior interval on it gives the square on that interval by (253), translating the center of the interval in both logarithms before using the two hyperbolic tangents. The union of the squares is precisely (287). Only finitely long intervals are needed for the stated compact uses.

For the zero-bottom application of version 2 this rule will be used with curl rows. To justify them, take a compact real spacetime smearing of each curl component with Fourier multiplier nonzero on the compact intermediate region in the transformed frame. A smooth probability bump sufficiently close to the origin works there by continuity. The curl is a derivative combination of the original fields, so this is an allowed centered row. On the compact region divide by that smooth multiplier in (249), using a slightly larger cutoff. The right leg may be taken in \(\mathcal K\). This gives the version 1 hypothesis where needed, including for the exchanged pair. In particular the different rows have not been assumed to create the same single mass.

### When the bottom is positive

**PROVED.** Let \(M>0\), \(b>M\sqrt{1+\rho^2/A^2}\). Take \(h=M\) and choose
\[
         \rho^2/A<\tau_0<\tau,\qquad
         M\sqrt{1+\tau^2/\rho^2}<b,\qquad
         \rho^2/\tau_0<2T<u_*<A .                                          \tag{288}
\]
Restrict the external vectors to \(\mathcal H_i\) with energies in \([M,M+\epsilon)\). The spatial momenta are uniformly near zero for small \(\epsilon\) by the lower bound \(M\) on their invariant masses. By the two orders the entire slab
\[
                              \epsilon<t<A
\]
is free of the jump. Indeed in the first order the curl vacuum threshold is \(A\), in the second the intermediate energy is below \(M\). This remains true for any row of the chosen version, centered as in (246).

Under the flatness assumption the following **straight** segment at \(s=0\) is also free of the jump with a neighborhood, for sufficiently small \(\epsilon\),
\[
          (-\tau_0,\sqrt{\rho^2+\tau_0^2}\,n)
                    \quad\text{to}\quad (u_*,\mathbf0)                     \tag{289}
\]
with one fixed unit \(n\). The segment is timelike since \(2u_*\tau_0>\rho^2\). Through \(t=0\) and a little beyond, it lies in (287). In fact \(t+l\) is strictly increasing and \(l-t\) strictly decreasing and the initial inequalities are strict by \(\tau_0<\tau\). The rest is in the empty slab. This check is needed when the spatial displacement is large. The existence of two separate endpoint holes would not suffice.

The enlarged double cone of (289) contains both poles \((T,\mathbf0,\pm T)\) strictly, since
\[
                 (T+\tau_0)^2>\rho^2+\tau_0^2+T^2,\qquad u_*-T>T .
\]
The rest of the ball in (284) is covered by vertical segments in the empty slab. Indeed choose a small fixed \(\epsilon'>0\) and take endpoints at \(\epsilon'\) and \(u_*\) over arbitrary spatial centers at \(s=0\). On the time slice \(T\) these cover \(|s|<T-\epsilon'\). Outside small open neighborhoods of the two poles in the compact ball one can take \(\epsilon'\) small enough to cover all remaining points. Use a finite subcover and then take \(\epsilon<\epsilon'\) sufficiently small for all conditions above. Apply (284) to conclude zero of \(D\) near \(q=0\).

The time charge of (229), exactly as at the end of the proof of (248), forces the rows to vanish on the chosen external projection. They generate it by translations in version 1 and are total on it in version 2. But this projection is nonzero by definition of the bottom. This contradiction proves the positive-bottom upper bound, including nonflatness.

### When the bottom is zero

**PROVED.** Now suppose \(M=0\), so \(A=0\), and take any \(b>\rho\). Work on the curl space for either hypothesis, as justified above. There are rest support points \((h,\mathbf0)\) of the union of the curl vacuum rows for arbitrarily small **positive** \(h\), by (227) and the exclusion of null masses there. This also holds for the periodic table by the support argument at (255). Take \(\rho<b'<b\), and set
\[
              \tau=(\rho/h)\sqrt{(b')^2-h^2},\qquad T=h/2 .
\]
Then (286) holds, and
\[
            d=\frac{\rho h}{b'+\sqrt{(b')^2-h^2}},
                \qquad d/T\longrightarrow\rho/b'<1 .                       \tag{290}
\]
Fix \(\theta\) strictly between \(\rho/b'\) and one. Choose a fixed \(C>1\) so large that
\[
                 C+1-\theta>\sqrt{C^2+1},
\]
possible by rationalizing \(\sqrt{C^2+1}-C\). Put \(l=CT\). For sufficiently small \(h\) we have \(d<\theta T,\ \tau>h\) and \(2l+h<\rho^2/d\). At each of the **two** spatial positions \(l n,-l n\) the jump vanishes near the whole time segment
\[
               |t-T|\le l+(1-\theta)T .                                  \tag{291}
\]
To check this at the central external point, for \(t<l\) the strict inequalities of (287) hold for \(q\), since \(t\ge-l+\theta T\). For \(t>h-l\) they hold for \(p-q\), since \(h-t\ge-l+\theta T\). As \(l>T\), the two pieces overlap. By compactness they cover the two segments with neighborhoods and strict margins also for the external box made sufficiently small. Apply the exchange of the two curl components on the second piece. In this argument evaluating an inequality at the center only fixes the geometry. There has been no evaluation of a distribution on a single external momentum.

The enlarged vertical double cones cut \(t=T\) in two open balls of radius \(l+(1-\theta)T>\sqrt{l^2+T^2}\). Their union covers (284), since for any point of that ball its squared distance to the nearer center is
\[
                       |\mathbf k|^2+s^2+l^2-2l|\mathbf k\cdot n|
                             \le T^2+l^2 .
\]
Thus the jump is zero near the origin even though the direct double cone at one of the two centers could miss it. Use (245) with time derivative on this external box, where the energy is bounded away from zero. It kills every curl vacuum row there, contradicting the choice of \(h\). We obtain nonflatness whenever \(b>\rho\). This argument works also under the periodic hypothesis in (283). It uses the two spectral orders separately and does not require positivity of the jump.

Combining the two cases proves (282) and (283), using \(A\le 2\inf_\xi m_\xi\) on the periodic table. Nonflatness gives membership in the closed support because omission of an open interval would imply vanishing of all its tests. The lower end of (282) is the kinematic bound already proved in (248).

**ARGUED.** This comparison makes the reason for using simultaneous readings quite concrete. Requiring a separate energy bound **before** a boost can lose an unbounded factor when \(h\) is small. In (290) the two readings are required for exactly the same external box, with an explicit overlap which survives as \(h\) decreases. The price is still a test of actual flatness. Smoothness, a small value on a grid and a decay prediction from short distances supply no such zero.


## How small an ordinary three-point reading can be relative to a pair

**ARGUED.** The last test still had the problem that zeros of a continuum function can be very difficult to establish. Here is a way of replacing them by a **power comparison of two positive numbers**, using only two and three stress insertions per reading. In particular the power on the right will be independent of how little weight the chosen phase or the low states have in the periodic vacuum. One must keep that weight in the comparison. I do not have an absolute lower bound for it.

### Theorem 35. A relative test on a fixed open patch at one scale

**PROVED under the same hypotheses as Theorem 30.** Use one fixed physical system of units. Take any \(0<\lambda<1\). At ceiling \(0<b\le1\) measure near the static transfer \(b(0,\lambda e_1)\). The open patch may be arbitrarily small in units of \(b\), fixed for the theorem. Here are explicit definitions of the two numbers.

* Use \(X=J_{11}-J_{22}\), with its vacuum measure \(\sigma_X\) in (20) **before** the padding and differencing, in the periodic limiting table. Fix \(a>0\) sufficiently small as a function of \(\lambda\), as specified below. Let \(f\) be smooth, nonnegative, supported on \([a/2,a]\) and strictly positive on its interior. Put
\[
                       V_b=\int f(E/b)\,d\sigma_X(E,\mathbf p).             \tag{292}
\]
* Take the triple in (255) with **original undifferentiated marks**. Take all the original stress components on the two outer slots and just \(iJ_{32}\) in the middle, with the fixed smooth radial probability bumps of (259), radius less than \(1/8\). Use scaled momenta \(r=p_{ij}/b,\ p=p_{kj}/b\). Replace (254) by
\[
     u_1(r)u_1(p)\,\chi(p-r)
          \exp(2\pi i\,l\cdot(r,p)/T_1),\qquad l\in\mathbb Z^8,               \tag{293}
\]
where \(u_1,T_1\) are (254)'s choices at unit ceiling, and \(\chi\) is a fixed smooth compact cutoff in the patch, positive near its center. Restrict its support to strictly spacelike transfers. With \(B_{ac,l}\) defined by this replacement, take
\[
           H_b=\lim_{P\ {\rm refined}}\lim_{\rm mesh}
              \sum_{a',c'}\sum_l(1+|l|_1)^{-12}|B_{a'c',l}|^2 .             \tag{294}
\]
The primed indices avoid confusion with the energy parameter. The weights here are important. As in (255) all terms use the **same** unmarked thermal data and the same starting slot within a summand of a triple.

There exist \(c>0,\ D<\infty\), independent of \(b\), with
\[
                \boxed{\qquad H_b\ \ge\
                      c\,[b\min(1,V_b)]^D .\qquad}                         \tag{295}
\]
The constants may depend on the fixed data, patch, filters and units. In particular if for arbitrarily small \(b\)
\[
                    H_b\le [b\min(1,V_b)]^{D_b},
                                    \qquad D_b\longrightarrow\infty ,       \tag{296}
\]
then **every** character has a common positive gap. Conversely a common positive gap gives (296), since both numbers are then zero on a tail. If \(c,D\) have been bounded, just the upper inequality with \(c/2,D\) at one \(b\) gives every character a gap of at least \(a b/2\). A proof of the comparison at small scales would not have to rule out a tiny nonzero \(V_b\) beforehand. A bound by powers of \(b\) alone in (296) would have no such justification.

**PROVED, interpretation of the data.** Indeed \(V_b>0\) whenever \(m_{\min}<ab/2\). There is then a positive point below \(ab\) of the support of a stress vacuum component, by (26). The union of those supports off zero is invariant under boosts, by (146) or by the measure argument of (20). Hence some component has positive spectral mass inside the open band of (292). If \(X\) had no mass there, work on each smaller open subinterval and use rotations, arbitrarily small boosts and conservation exactly as after (20) to kill all those components. This proves the assertion. In particular \(V_b=0\) forces the indicated gap. If \(V_b>0\), the two inequalities (295) and (296) are incompatible for sufficiently small \(b\), since \(b\min(1,V_b)\le b\). This proves the implications for gaps.

One may use (258) with two marked slabs, the \(X\) weights and one variable, for (292). Include a spatial cutoff one on the scaled cone in the indicated band and compactly supported in \(|\mathbf p|/b<2\). Divide by the known positive multiplier \(e^{-2E}\) and the two factors of (198) on this support, narrowing it about the band cone as needed. Equivalently the positive measure is fixed by the two-point readings as in (20). For (294) the proof at (258) gives the ordered limit for each \(l\). In this case the absolute trace bounds at fixed \(b\) are even uniform in \(l\). In Fourier inversion the characters simply translate the inverse transform of the fixed smooth multiplier. Its integral in the two continuous variables and mesh-weighted absolute sum in the other six are uniformly bounded under arbitrary such translates, by a fixed integrable rapid-decay majorant centered at the translated origin. For the sampled variables compare with the integral on each mesh cell of a power of \(1+\text{distance}\) in the denominator, using the bounded cell diameter. Thus the new summable weights suffice. The assertion uses fixed-\(b\) ordered limits, with no required speed of convergence. The continuum distributions in (293) use the pushforward under division by \(b\), without any rescaling of the fields.

### Obtaining a small causal jump from (294)

**PROVED.** Suppose (295) fails. Take a sequence of violations with \(c=e^{-j-j^2},\ D=j\). Then \(V_b>0\) and \(H_b\le e^{-jn}\) at entry \(j\), where
\[
                   n=1+\log(1/b)+\log^+(1/V_b)+j.
\]
Thus \(n\to\infty\) and \(H_b\) is negligible in the sense after (275), with this \(n\) in place of \(\log(1/b)\), while \(bV_b\ge e^{-n}\). Any fixed inverse power of \(b\) or \(V_b\) costs at most \(e^{C n}\). This convention of negligibility will be used throughout this proof.

On the interior of (293)'s cutoffs the full ordered three-point distribution with the indicated components is negligible in **fixed distribution order**. Indeed every Fourier coefficient after the multipliers has modulus at most \((1+|l|_1)^6\sqrt{H_b}\). Expand the testing function after division by the cutoffs and the heat and bump factors on smaller compact sets. Those divisions have bounded derivatives of each prescribed order there independently of \(b\). The physical increments are \(br,bp\), the heat lengths remain fixed and the bump arguments shrink. Fourier coefficients of the resulting smooth tests decay, for example, with inverse power twenty at cost of a fixed number of derivatives, enough to sum the products in eight dimensions.

This statement carries to **all** middle components on compact patches around transfers transformable strictly inside (293), provided the boosted endpoints have energies strictly between zero and one in scaled units. To see this, first change frame. All outer labels were included. As (293) uses an open set of four-transfers, small additional boosts and rotations are available. Thus all traceless observations in the middle are controlled by the finite span argument at (147). To recover even the trace on this patch, write the Minkowski tensor as \(T^\circ+g\operatorname{tr}_g T/4\). Conservation gives
\[
                 \operatorname{tr}_g T
                     =-4q_\mu q_\nu(T^\circ)^{\mu\nu}/q^2,
                     \qquad q^2<0 .
\]
This is a smooth multiplier on the smaller patches. The distributional conservation used here was checked at (259). A finite subcover with smooth partitions suffices. There is no zero-transfer term in this inference.

Use dimensionless \(q=(t,\mathbf k)\) as in (287), now for the scalar jump
\[
             \mathcal F_x\,
             \langle\Omega,[J_{33}(x/b), X(0)]\,v_b\rangle,\qquad
                  v_b=\phi(P_{\rm joint}/b)X(0)\Omega .                     \tag{297}
\]
Use the real-time fields with the fixed Wick factors, choosing the phase of the outer column for a positive two-point reading. The symbol \(P_{\rm joint}\) here is the joint four-momentum, and \(\phi\) is a fixed smooth compact function localizing to a small box about an external momentum on the scaled cone with \(a/2\le p^0\le a\). The vector is well-defined by (95) between bounded energies. We shall sum finitely many such tests. By (275)'s proof the jumps have fixed-order tempered bounds with prefactors \(e^{C n}\), the inverse transforms have causal support, and the two tube functions have the bounds of (275). This uses just the uniform bounds in the character and the periodic realization given at (255). In particular there is no lower bound on \(\|v_b\|\) being assumed.

On a spacelike patch of \(q\) only the second order is possible, and the measured transfer in that term is \(q\). On a spacelike patch of \(p-q\) only the first order is possible, and the measured transfer is \(p-q\). When the patches and their boosts are as above we have negligible jumps in either case. Indeed (297) is obtained by testing the joint distribution against \(\phi(p)\) and a smooth function of \(q\) or of its expression in the two intermediate variables, as in (209) and (244). Small boxes are used to handle the variable \(p\), and both signs and any permutations of the tensor indices cost only fixed factors.

### Two long segments with a uniform price, even for nearly null endpoints

**PROVED.** Choose
\[
       \lambda<\beta<1,\qquad \lambda/\beta<\theta<1,\qquad
        C+1-\theta>\sqrt{C^2+1},\qquad
        \beta(1+2/C)<1,\qquad C>2 .                                       \tag{298}
\]
Take \(C\) sufficiently large after the first two choices. At the center \(p_*=(h,\mathbf p_*)\), \(|\mathbf p_*|\le h\), take \(e\) a spatial unit vector perpendicular to \(\mathbf p_*\). Use
\[
 \begin{split}
        T=h/2,\qquad l=CT,\qquad
        \tau=(\lambda/h)\sqrt{\beta^2-h^2},\qquad
        d=\lambda h/(\beta+\sqrt{\beta^2-h^2}) .
 \end{split}
\]
Take \(0<a<1\) so small that for **every** \(0<h\le a\),
\[
     h<\beta,\qquad \tau>2h,\qquad d<\theta T,\qquad 2l+3h<\lambda^2/d .
\]
This is possible by the limits at zero. For each center with \(a/2\le h\le a\) consider the two segments (291) with spatial centers \(\pm l e\). We shall establish the approximation property of Theorem 33 near these segments.

For the \(q\) variable, on the comparison hyperbola \((t,\sqrt{\lambda^2+t^2}\,e')\) use \(e'=\pm e\). For the \(p_*-q\) variable use instead the spatial direction of \(\mathbf p_*\mp l e\). The two required comparisons have **different directions**. In both cases \(|\mathbf p_*\cdot e'|\le 2h/C\), since in the second pair the numerator in the scalar projection is \(|\mathbf p_*|^2\) and the length is at least \(l\). For \(|t|\le\tau\), boosting this hyperbola point to static and rotating to the target gives the common transformed energy
\[
              h\sqrt{1+t^2/\lambda^2}
                       -(t/\lambda)\mathbf p_*\cdot e'
                          \le\beta(1+2/C)<1.                               \tag{299}
\]
There is also a strict positive lower bound, by \(C>2\) and the formula, or by the two endpoints and \(\lambda^2\le4p^0r^0\) in that frame. For the exchanged comparison the other endpoint is now \(q\), with the same transformed energy at the center. For \(t>\tau\) on either hyperbola the order requiring an intermediate energy near \(h-t\) is absent and the spacelike order on the vacuum is impossible. These facts apply on neighborhoods with a sufficiently small external box, on each fixed compact length of the hyperbolas. For the second comparison translate the independent variable by the **fixed** center, using \(p_*-q\), so that the tubes simply interchange. The actual argument \(p-q\) remains inside the open patches by the external localization. Noncontributing points of the spectral product may just be omitted. Thus the jump is negligible to fixed distribution order there, by the discussion of (297).

Use the initial approximation property and its logarithmic-diamond propagation proved immediately before (276). Exactly as at (287) this gives the property on smaller compact spacelike sets with the two indicated strict null-coordinate inequalities, with \(\lambda\) in place of \(\rho\). For \(t<l\) on (291) the \(q\) condition is satisfied. For \(t>h-l\) the second is satisfied, since the substituted spatial length is between \(l\) and \(l+h\), and the upper bound in the choice of \(a\) has room for that increase. The two portions overlap. Work with slightly shortened pieces still covering the full compact segments. This proves the assertion with open margins. The geometry used no lower bound on the invariant mass of the external momentum. Restricting the proof of (290) to momenta at rest would have lost this uniformity.

All choices at a center work in a neighborhood of the center. Take a finite cover of the compact portion of the scaled cone with energy in \([a/2,a]\). Use a smooth partition times \(f(p^0)\) for \(\phi\) in (297), with a supplementary compact cutoff one near the needed cone portion. These are fixed choices. We next show that the charge jump obtained from **each** such (297) is negligible. This will contradict \(bV_b\ge e^{-n}\).

### Propagating exponential accuracy by the wave equation

**PROVED.** We need an error estimate for (284), only for **vertical** segments. Denote (297) by \(D\), and let
\[
          \nu=M_0 n,\qquad
          F_\nu(q,s)=\mathcal F_{x\to q}
                 [e^{-|x|_{\rm Euclidean}^2/\nu}
                         \cos(s\sqrt{x^2})D^\vee(x)] .                      \tag{300}
\]
The number \(M_0\) can be arbitrarily large and fixed. In this proof constants in bounds \(e^{C n-c\nu}\) have \(c>0\), and \(C,c\) are independent of \(M_0\), after choosing the geometric neighborhoods. Threshold indices can depend on it. We use the actual causal support here. In particular \(F_\nu\) and every fixed number of real derivatives have bounds \(e^{C n}(1+\nu)^C\) on fixed real compact sets, and on all real \(q\) allowing an additional polynomial in \(|q|\) for bounded \(s\). Indeed on a smooth enlargement \(x^2\ge-1\) of the causal cone the differentiated cosine at real \(s\) costs only powers by the argument of (285). The cutoff can be taken in \(x^2\) itself. Use the fixed-order tempered bounds, paying powers of \(\nu\) for the Gaussian. The resulting functions are entire in \(q,s\) by Gaussian domination on compacta. Each fixed polynomial cost in \(\nu\) below can be absorbed by reducing a positive exponential saving.

At \(s=0\) there is a bound \(C'e^{C n-c\nu}\) on a **complex** neighborhood of each segment. To see this, near a fixed point of it the value is convolution of the jump with
\[
                (\nu/(4\pi))^2
                         \exp[-\nu\textstyle\sum (q_j-q'_j)^2/4] .
\]
Localize \(q'\) smoothly inside the given approximation box. All discarded parts cost \(e^{C n-c\nu}\) in the distribution estimate when \(q\) is sufficiently near the center in complex space, by the real distance and Gaussian decay. Use a product cutoff in the four real variables, each one on a smaller box. On the remaining part subtract one common representative as at (278), then move the two time contours to small fixed heights of opposite signs. At the cutoff transitions choose heights sufficiently small compared to the real distance from the center. The Cauchy–Riemann error there is bounded by \(e^{C n-c\nu}\) using precisely the almost analytic time cutoff after (278), with a fixed finite order, and the Gaussian estimate also for the small complex \(q\) displacement. On the horizontal parts the cost is at most \(C'(1+\nu)^C e^{C_0\nu-A' n}\), by the approximation property on the strict interior domains. Take \(A'\) sufficiently large after \(M_0\), which leaves the representative size and neighborhood unchanged. A finite cover proves the assertion.

Consider one such segment over spatial center \(\mathbf k_0\), in a time interval \([\alpha,\beta']\). Write \(y=(\mathbf k-\mathbf k_0,s)\) for the four spatial wave variables. The preceding estimate gives for any spatial multi-index \(\gamma\) of degree \(j\) and \(d'=0,1,2\)
\[
   |\partial_t^{d'}\partial_y^\gamma F_\nu(t,0)|
         \le e^{C n-c\nu}\,C_1^{j+1}(j+2)! .                              \tag{301}
\]
Indeed the odd \(s\)-derivatives vanish and every even pair is replaced by \(\partial_t^2-\Delta_{\mathbf k}\) at \(s=0\). Apply the Cauchy estimate in the fixed boxes. Here the second argument zero denotes \(y=0\), using the shifted spatial center. The bound is for **every** \(j\) with the displayed factorial cost.

For the spherical means of these spatial derivatives at radius \(r\) the same bound, increasing \(C_1\), holds without \(t\)-derivatives on smaller compact double cones. In detail one may shorten the time segment by an arbitrarily small positive amount at both ends. In the radial energy argument of (285), \(u_r(t,0)=0\) and \(u_t(t,0)\) is bounded by (301). The energy on every shrinking interval is at most its initial bound. The \(L^2\) norm of \(u\) there is bounded by the initial \(L^2\) norm plus the integral of those bounds for \(u_r\) by the triangle inequality on the smaller interval. A uniform bound on \(u\) follows from that norm and the \(L^2\) bound on \(u_t\) by the fundamental theorem of calculus on intervals whose lengths are bounded below. For points of a compactly smaller cone, or their concentric smaller radii at fixed \(t\), these lengths for the original segment have such a lower bound.

One must control enough angular moments **without a factorial cost in their degree**. For the normalized sphere integral of \(\omega^\kappa\partial_y^\gamma F_\nu(t,r\omega)\), \(|\kappa|=k\), the bound is
\[
             e^{C n-c\nu}\,C_1^{j+1} C_2^k
                                      \frac{(j+k+2)!}{k!} .                \tag{302}
\]
The case \(k=0\) was just proved. To add one coordinate factor \(\omega_i\), integrate the divergence of \(y^\kappa \partial_y^\gamma F_\nu\) in direction \(i\) on the ball as after (285). After division by the surface factor and \(r^k\), the two bounds to use are those for \((j+1,k)\) times \(r/(4+k)\), and for \((j,k-1)\) times \(\kappa_i/(3+k)\), by radial integration. Ignore a zero coefficient. Dividing their sum by the proposed bound for \((j,k+1)\) gives at most \(r C_1/C_2+C_2^{-2}\). Choose \(C_2\) large on the fixed compact. This proves (302), also at \(r=0\) by continuity.

To pass to pointwise estimates, put \(K=\lfloor\epsilon\nu\rfloor\), with \(\epsilon>0\) small. On each real sphere the function \(F_\nu\) is within \(e^{C n-c'\nu}\) of a polynomial in \(\omega\) of degree at most \(K\) with sum of absolute coefficients at most \(e^{C n+C_3\eta\nu}\), where \(\eta>0\) is fixed sufficiently small compared to \(\epsilon\). First insert a smooth cutoff in (300) at \(|x|_{\rm Euclidean}\le2\eta\nu\), equal to one up to \(\eta\nu\). On the real sphere the discarded part has the asserted error by the Gaussian and the real cosine estimates, retaining half the Gaussian for the fixed seminorm. On \(|\omega_i|\le2\) in complex coordinates, use the cutoff part of (300) at \(y=r\omega\). It is bounded by \(e^{C n+C_3\eta\nu}\) times a fixed polynomial in \(\nu\). This follows by bounding the complex exponentials and the cosine on the stated support, using the square as in (285) for all fixed derivatives. The polydisk Taylor series through total degree \(K\) now has the claimed coefficient bound and a tail at most
\[
               e^{C n+C_3\eta\nu}(1+\nu)^C 2^{-K}
\]
on the real sphere. This proves the approximation with \(c'>0\) for sufficiently small \(\eta\), absorbing the polynomial cost.

Use the conjugate polynomial against \(F_\nu\) to estimate its squared spherical \(L^2\) norm. By (302) at \(j=0\), the polynomial part costs at most
\[
           (K+2)^2 e^{C n-c\nu} C_2^K e^{C_3\eta\nu}.
\]
The remainder is bounded by \(e^{C n-c'\nu}\) times the crude real bound. Take \(\epsilon\) small first relative to \(c,\log C_2\), then \(\eta\) small. We get an exponential saving on the sphere. This implies one in the uniform norm, possibly reducing the exponent. Indeed a maximum of size \(m_0\) persists up to a factor two on a spherical cap of radius \(c\min(1,m_0/L_0)\), with \(L_0\) the crude bound for the first derivatives increased to at least one. Its normalized area is at least a fixed multiple of the cube of that radius, by ordinary local charts. The bound is uniform on every compactly smaller double cone. The first derivatives are also \(O(e^{C n-c''\nu})\) there for some \(c''>0\), by applying the same argument to a slightly larger compact and using a real difference quotient of step \(e^{-c_4\nu}\) with the crude second derivative bound, choosing \(c_4\) sufficiently small. This proves the needed quantitative form of propagation within the vertical cones.

At time \(T\) the two cones of (291) cover the closed ball (284) with strict room. Thus the Cauchy data are exponentially small as just proved on a ball of radius greater than \(T\). The shrinking-ball energy estimate after (285) gives the corresponding \(L^2\) estimates for the gradient and time derivative backwards to times a little below zero on a fixed small spatial ball. The values have the same kind of \(L^2\) bound by time integration. Use the crude derivative bound again, this time with small ordinary balls in four dimensions, to pass to a uniform bound near the origin. In particular, at \(s=0\),
\[
                    |F_\nu(q,0)|\le C'e^{C n-c_5\nu}
                             \quad\text{for }|q|<c_6 ,                     \tag{303}
\]
where \(c_5,c_6>0\) are independent of \(M_0\). Notice that a bound exponential in the number of angular coefficients **per degree** was affordable. A \(K!\) in place of the \(C_2^K(K+2)^2\) estimate would have lost the required scale.

### Removing the Gaussian on the charge

**PROVED.** Use the time translation identity with the scaled cutoff functions \(f_N,\chi_N\) after (277), now with \(N=\lfloor\epsilon'\nu\rfloor\), \(\epsilon'>0\) small. In (297) we need the same jump with the spatial integral of the energy density. Thus the spacetime test is \(b^{-3}T_N(x)\) with
\[
                            T_N(x)=f_N(x^0)\chi_N(\mathbf x).
\]
The measure of the time averaging is unchanged by the scaling, while the spatial volume contributes \(b^{-3}\). This is the constant translation version of the charge preceding (245), with the original \(J\), also following from (17) by the argument of (99). It gives the time derivative on \(X\) up to a fixed nonzero Wick factor. There is no derivative of \(f\) in (292).

To use (303), test the Gaussian-damped inverse transform against \(e^{|x|_{\rm Euclidean}^2/\nu}T_N(x)\), which exactly restores \(T_N\). Its Fourier transform is
\[
         (\nu/(4\pi))^2\int_{\mathbb R^4} e^{-\nu |y|^2/4}
                                   \widehat T_N(q+i y)\,d^4y                \tag{304}
\]
up to reflections in the coordinates for the pairing convention. This is the real Gaussian integral, justified for each compactly supported test before any passage to limits. On all real \(q\), (304) is bounded by \(C(1+N+\nu)^C e^{C_7 N^2/\nu}\) by support and the \(L^1\) bound on \(T_N\). On \(|q|\ge c_6/2\) it is exponentially small in \(\nu\), with any fixed inverse power of \(1+|q|\) as well. Here are details of the latter point.

For \(|y|\le d_0\) sufficiently small, in at least one of the time and space variables an \(N\)-th power from the convolution in \(T_N\) costs \(C(1+|q|)^{-j'}\theta_0^{N-1}\), \(\theta_0<1\), reserving a factor for the indicated decay in the larger variable. This follows as at (278), by compactness and rapid decay extending to bounded imaginary translates. The other factors together cost at most \(C(1+N)^C e^{C_8 N d_0}\). Shrink \(d_0\) using a previously fixed \(\theta_0<1\). For \(|y|>d_0\), integrate by parts in the real Fourier transform of \(e^{\pm x\cdot y}T_N\). The cost for any fixed \(j'\) is at most
\[
       C_{j'}(1+N+|y|)^{C_{j'}}(1+|q|)^{-j'} e^{C_8 N|y|},
\]
since the fixed derivatives can act on just one convolution factor and on the cutoffs and exponential. The Gaussian beats this by a fixed exponential in \(\nu\) once \(\epsilon'\) is sufficiently small. This proves the claim.

Take also \(C_7(\epsilon')^2<c_5/2\). On the small ball use (303) and the first bound on (304). Outside, use the exponential tail on (304) and the crude polynomially growing real bound on \(F_\nu\). Thus the tested jump including \(b^{-3}\) is bounded by \(C e^{C'n-c_9 M_0 n}\) for a fixed \(c_9>0\). We may make \(M_0\) arbitrarily large, making the charge negligible. All approximation exponents at the initial patches were available after that choice.

Sum over the finitely many external cutoffs in (297). The absolute value of the resulting time derivative is, with our vacuum normalization,
\[
              \int E f(E/b)\,d\sigma_X(E,\mathbf p)
                          \ \ge\ (ab/2)V_b\ \ge\ (a/2)e^{-n}.
\]
This uses the same nonnegative sum on the original external leg after all the continuations, with no absolute values inside a three-point test. The contradiction proves (295).

**ARGUED.** In (283) there is a sharp distinction between order zero and vanishing of every derivative. Here one can take a patch of nonzero width and a nonzero error, in exchange for comparing to the soft pair (292). The quantitative proof does not presume that the signal in (292) decreases at a controlled rate. This helps explain why an absolute upper bound with no information on that pair would be a different proposal. The measured upper comparison (296) on Yang–Mills and any useful numerical exponent in (295) are missing.


## Returning to the last fold on the Wilson boxes

**ARGUED.** There is a smaller-scale version of the simultaneous comparison idea that changes the admissible bound in (2). It requires neither continuum field theory nor analytic continuation. The important product here is between the slope of a pressure and the weight with which that slope can occur. The errors from the two readings of a cube must be paid out of the **same** spectrum as the gain on the shorter time. This suggests using nearly equal lengths in the propagation, even when the two lengths in the input differ by a factor of two.

**CITED for predecessors.** See `library/gap-seed-shape.md` 45–91, 114–140, 186–203 for the shape and enlargement method, `library/gap-afield-a-max.md` 716–748 for the scale derivative as an entropy on a continuous limiting family, `library/cmtew-crux-fable-5-2.md` 42–49, 51–96 for the credit to the earlier purity bootstrap, the last fold and the doubled-side proof. The last file gives \(1/100\) on the last log fold, or \(1/200\) on the excited trace, with the next full defect already below \(1/100\). The price of the gain below is permission to use a larger **bounded multiple** of the physical side for the output and, for the sharpest version, sufficiently many lattice steps in the original lengths. I do not assume existence of a continuous theory of partition functions in their lengths.

### Theorem 36. A larger one-box entrance

**PROVED.** Use a symmetric unnormalized integral with positive counting transfers in all four axes as in (5), with time and sides at least three. Only the **rectangular** transfers are needed. Hold the cutoff and coupling fixed in all steps. With integer time \(T\), spatial side \(b=rT\), define
\[
  S=\sum_{i\ne0}(\lambda_i/\lambda_0)^T,\qquad
  D=\log Z(T,b,b,b)-r^{-1}\log Z(b,b,b,b),\qquad
  d_r(s)=\log(1+s)-r^{-1}\log(1+s^r).                                      \tag{305}
\]
Delete just one copy of a maximal eigenvalue. Here \(r>1\) is a **shape ratio**, distinct from the integer physical size in (1). For \(r=2\), \(S=\theta(T;(2T)^3)\) and the team's last fold is \(2D\).

* At \(r=2\) either of
\[
                \boxed{\qquad S\le 1/36\qquad\text{or}\qquad 2D\le1/18\qquad} \tag{306}
\]
  for \(T\) sufficiently large, with a numerical lower bound on \(T\) independent of the transfer, suffices for (1) at a fixed dyadic multiple of \(T\).
* In general fix any rational \(r>1\). Let \(s_r\) be the unique root in \(0<s<1\) of
\[
      \log(1/s)\left(1-\frac{4s^{r-1}(1+s)}{1+s^r}\right)
                 =3\,\frac{(1+s)\log(1+s)}s .                              \tag{307}
\]
  Fix any \(0<s_0<s_r\). If
\[
                           D\le d_r(s_0)                                   \tag{308}
\]
  then at dyadic multiples of \(T,b\) this same \(D\) decreases at least geometrically, uniformly, provided the initial \(T\) exceeds a constant depending only on \(r,s_0\). In particular (1) follows at a fixed multiple of \(b\) depending only on those choices. The sufficient condition \(S\le\exp(d_r(s_0))-1\) needs no value at the longer time. The root describes a sufficient bound from the comparison, without an optimality claim.

For existence and uniqueness, on the part with positive parentheses the left side in (307) is strictly decreasing from infinity to zero. Indeed \(s^{r-1}(1+s)/(1+s^r)\) increases to one, by differentiating or comparing the log derivatives and using \(s^r\le s\). The right side increases from three, since \(\log(1+s)<s\). In particular \(s_r<e^{-3}\). For (306) one may take \(s_0=1/34\). Here are elementary comparisons. We have \(\log 2>2(1/3+1/(3\cdot3^3))>69/100\) by integrating the geometric series, and \(\log(17/16)>1/17\) by integrating \(1/x\). Thus \(\log34>7/2\). At \(s_0\) the subtracted fraction on the left is less than \(1/8\), since \(32\cdot35<34^2\). The right hand side is at most \(3(1+s_0/2)<(7/2)(7/8)\), by integrating \((1+s)/(1+x)\le1+s-x\) for \(0\le x\le s\). Also \(d_2(s_0)\ge s_0-s_0^2>1/36\) by the integral bounds for the logarithm. Finally \(D\le\log(1+S)\le S\).

### Proof on integer tori

**PROVED.** Write \(F=\log Z\) and, for this one box before enlargement,
\[
 w_i=(\lambda_i/\lambda_0)^T\quad(i\ne0),\qquad
 S_x=\sum w_i^x,\qquad g_x=\log(1+S_x).
\]
Thus \(S=S_1,\ D=g_1-g_r/r\). The inequality \(D\ge (1-1/r)g_1\) always holds. For \(S\le1\), \(D\ge d_r(S)\) since \(S_r\le S^r\). The latter uses counting multiplicities, by summing \(w_i^r\le S^{r-1}w_i\). The function \(d_r\) increases strictly up to one. For \(S\ge1\), \(D\ge(1-1/r)\log2=d_r(1)\). Thus (308) forces \(S\le s_0\).

Put \(u=1+h\) with \(h>0\) small, and \(v=1-\eta\) with \(\eta>0\) small. Require \(uT,ub,vb\) integral, \(1<u<rv\), \(h/\eta\) small. Denote by \(D^+\) the quantity (305) at \(uT,ub\). Shortening one spatial length on a rectangle increases the log integral per site by counting norm monotonicity. Therefore
\[
 D^+\le u^3(g_u-u g_r/r)+A_4/r,\quad
 P_j=F((ub)^j,b^{4-j}),\quad A_j=u^j P_0-P_j .                              \tag{309}
\]
The superscripts in the argument of \(F\) count sides. We used \(F(uT,(ub)^3)\le u^3 F(uT,b^3)\), with the top terms canceling.

By convexity of log sums of powers in the next length, the secant slope from \(b\) to \(ub\) is at least the one from \(vb\) to \(b\). The shorter rectangle in this second slope has log integral at most \(u^j F(vb,b^3)\), again by monotonicity in the other lengths. Thus
\[
 P_{j+1}\ge (1+h/\eta)P_j-(h/\eta)u^j F(vb,b^3),\qquad
 A_{j+1}\le(1+h/\eta)A_j+(h/\eta)u^j(g_{rv}-v g_r).
\]
In particular, with \(B=\sum_{j=0}^3(1+h/\eta)^{3-j}u^j\),
\[
 D^+-D\le (u^3-1)g_1-u^3(g_1-g_u)
    +\frac{hB}{r\eta}(g_{rv}-g_r)
    +\frac{hB-(u^4-1)}r g_r .                                               \tag{310}
\]
The last coefficient divided by \(h\) tends to zero as \(h,\eta,h/\eta\) tend to zero. The two differences preceding it have **opposite** signs in (310).


**PROVED, joint bound on the two differences.** Uniformly for \(S\le s_0\),
\[
 \frac{g_{rv}-g_r}{r\eta}
       \le \rho\,\frac{g_1-g_u}{h},\qquad
   \rho=\frac{s_0^{rv-u}(1+s_0)}{1+s_0^{rv}}.                               \tag{311}
\]
Indeed \(s_0^r<r-1\). To see this, (307) and strict slack give \(s_0^{r-1}<1/4\), hence \((r-1)\log(1/s_0)>\log4>1\), while \(s_0^r\log(1/s_0)<1\). We may take \(u s_0^{rv}<rv-u\). For \(1\le x\le u,\ rv\le y\le r\), at each \(0<w=w_i\le s_0\)
\[
 \frac{w^{y-x}(1+S_x)}{1+S_y}
 \le (1+s_0)\frac{w^{rv-u}}{1+w^{rv}}\le \rho .
\]
Here \(w^y/(1+w^y)\) decreases in \(y\), and the derivative in \(w\) in the last comparison has sign \(rv-u-u w^{rv}>0\). Multiply by \(w^x\log(1/w)/(1+S_x)\) and sum. This compares \(-g'_y\) to \(-g'_x\) with factor \(\rho\). Differentiation is justified, for \(T\ge6\), by summability at \(x=1/2\) and the spare power. Zero slots have no effect. Average over the two intervals to obtain (311). This is an estimate even when there is no uniform upper bound at all on the short-time entropy.

For the paying difference we have
\[
  \frac{g_1-g_u}{h}\ \ge\ g_1\,c(u),\qquad
  c(u)=\frac{1-\log(1+s_0^u)/\log(1+s_0)}h
          \longrightarrow
              \frac{s_0\log(1/s_0)}{(1+s_0)\log(1+s_0)} .                   \tag{312}
\]
Use \(S_u\le S^u\). For \(0<S<1\) the log derivative of \(\log(1+S^u)/\log(1+S)\) with respect to \(\log S\) is \(u m(S^u)-m(S)>0\), where \(m(S)=S/((1+S)\log(1+S))\) decreases by \(\log(1+S)<S\). This proves (312), with the case \(S=0\) immediate.

In (310), \(u^3-B\rho>0\) for all sufficiently small steps, by the positivity of the parentheses in (307) at \(s_0\). Using (311), (312), \(g_r\le g_1\), the upper bound for \((D^+-D)/(h g_1)\), when \(g_1>0\), tends to
\[
    3-\left(1-\frac{4s_0^{r-1}(1+s_0)}{1+s_0^r}\right)
                    \frac{s_0\log(1/s_0)}{(1+s_0)\log(1+s_0)} <0 .
\]
All parameters of the upper bound are functions only of \(r,s_0,h,\eta\). Thus for some \(\gamma>0\), \(D^+\le D-\gamma h g_1\le(1-\gamma h)D\). This statement holds also if \(g_1=0\) by (310). In particular (308) propagates.

**PROVED, discretization and landing.** Write \(q\) for the denominator of \(r\) in lowest terms. Take \(N\) so large that \(h_*=2^{1/N}-1\) is sufficiently small. Use successive times
\[
                T_j=q\lfloor 2^{j/N}T/q\rfloor,\qquad j\ge0.
\]
In each step set \(u=T_{j+1}/T_j\), use the current \(b=rT_j\), and choose \(\eta=\lfloor\sqrt h\, b\rfloor/b\). For \(T\) sufficiently large all steps have \(h_*/2\le h\le 2h_*\) by the rounding error \(<q\) at each end, and \(\sqrt h/2\le\eta\le\sqrt h\). These are admissible choices in the preceding estimates, with \(\gamma h<1\). At every \(N\)-th step the dyadic times and sides are exact. Hence \(D\) and then \(g_1\le rD/(r-1)\) become as small as desired at fixed dyadic multiples, uniformly.

At \(r=2\) use the earlier \(2D\le1/100\) consumer cited above. For other \(r\), at the new \(T,b\) increase the spatial sides to \(2b\) one by one, keeping time \(T\). The multiplier on the upper bound for the vacuum-normalized log trace is at most \(2b/(b-T)\) per change by the cited enlargement lemma at `gap-seed-shape.md` 58–70. Increasing the time to \(b\) can only decrease this log trace. Thus (2) with \(D\) there equal to this \(b\) holds after sufficiently many steps, giving (1) at \(2b\). This proves Theorem 36.

**PROVED for the two orders of choices at the start of this file.** In (306) with \(T=r_{\rm phys}L^k\) on the SA family, the original sides already tend to infinity. A fixed dyadic multiple still has the required integer alignment. For the October sufficient test one may use (306) with \(T\) above the same numerical threshold and \(T\le r_{\rm phys}/a_N\), on the required cofinal periods and arbitrarily fine joint meshes. Increase the fixed physical bound by the output multiple and take periods larger than that bound before taking meshes. All comparisons at one cutoff use its same coupling. In both cases the entrance is open. The transformation has used all states, including any competing phases and electric sectors. In a model with a multiplicative constant integer factor \(k>1\) per connected torus from a frozen spectator, (305) increases by \((1-1/r)\log k\), so this smallness requirement would still fail. In particular this improvement of a threshold cannot be read as a proof of smallness.


## One prescribed momentum, including exactly zero

**ARGUED.** Theorem 10 leaves open which momentum bins can be empty. Even the conclusion of Theorem 20, taken by itself, permits a missing bin. A small number of missing bins could matter disproportionately for a proposed test on the tori. I use the comparison at two orders once more. The projection to one momentum costs the whole spatial volume. Its error can be estimated by making a second copy of a **sum of pairs**, and translating this copy independently. The exceptional arrangements where there is no unpaired projection now have to obey pairings in each of three directions separately. This is a version of the question in A and E of which joint configurations can actually lose the gain. The proof uses (84), not a number-theoretic bound.

### Theorem 37. A count at a single spatial transfer on the thermal tori

**PROVED under the hypotheses of Theorem 20.** Work in the notation of (29), on a joint eigenbasis also for all spatial translations by mesh vectors. Put \(a=1/h\). The momenta are in \((2\pi/P)\mathbb Z^3\) modulo \(2\pi h\mathbb Z^3\). Use the sign for which translating a cylinder by \(x\) multiplies entry \(ij\) by \(\exp(i(\mathbf p_i-\mathbf p_j)\cdot x)\). Fix
\[
          I=(\alpha,\beta)\subset(0,\infty),\qquad
          0\le k_0<\beta<\infty .
\]
At each torus choose **one** \(k\in(2\pi/P)\mathbb Z^3\), \(|k|\le k_0\), arbitrarily, including \(k=0\). For a divisor \(H\) of \(h\) count
\[
       n_j(H)=\#\{i:E_i-E_j\in I,\
                 \mathbf p_i-\mathbf p_j=k\bmod 2\pi H\mathbb Z^3\}.         \tag{313}
\]
The prescription of \(k\) is common to all initial slots \(j\). There is no choice of frame or observed cylinder in the test. At \(H=h\) it uses the **actual** mesh momentum. At \(H=1\) it uses just the phases of the three physical unit shifts. The equal-electric-label restriction described after (34) is also allowed in its setting.

For \(q\ge2\) put \(G_q=\{\xi:(q m_\xi)^2+k_0^2<\beta^2\}\). Then

1. For **every** fixed \(K<\infty\),
\[
     \boxed{\quad
           \lambda(G_2)\ \le\
                \liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
                         \sum_{j:n_j(h)\ge K}w_j .\quad}                     \tag{314}
\]
2. For \(q>3\) and a fixed \(H\) dividing the meshes on the tail,
\[
           \lambda(G_q)\ \le\
              \lim_{\eta\downarrow0}
                \liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
                \sum_{j:n_j(H)\ge\eta P^{3(q-3)/2}}w_j .                    \tag{315}
\]
   One may let \(H\) grow as \(P^{o(1)}\) if the exponent in (315) is reduced by any fixed positive amount. Such a choice tending to infinity exists, using reciprocals of the fixed calendar scales in (84), increasing sufficiently slowly with \(P\), and taking sufficiently fine meshes at each \(P\).
3. As in (172), a finite list of these requirements on the same tori can be imposed on the **same** initial slot with the measure of the intersection on the left. In particular \(k\) in each test may be the grid point minimizing its passing weight for that torus. The claim does not exchange that minimum and the sum over \(j\).

For example if, on weight tending to one cofinally, the number of higher slots in \(I\) at the **identical mesh momentum** stays bounded by an arbitrary fixed constant, then every character has \(m_\xi\ge\beta/2\). A polynomial bound with arbitrary fixed exponent at identical unit-shift phases also gives a positive common gap, using a sufficiently large \(q\). For weight \(p\) instead, the gap holds on a set of phase measure at least \(p\). Full support is used only at \(p=1\), as after (174). The tests do not require the energy or momentum of the initial slot itself to approach zero. A count only above the torus ground state would require an additional argument.

### Projecting a moving collection of words

**PROVED.** In (175)–(178) put the \(B\) intervals in the first eighth of the period by scaling their endpoints by \(1/8\). The gaps are still at least \(c_B P\), including around the circle. Choose the first \(q\) of the randomly permuted positions, \(X=(X_1,\ldots,X_q)\). Use one fixed positive-time word or linear combination at each, differenced to order \(p>12\) in **each spatial coordinate** in physical unit steps. Use small smooth smears strictly within the cells of (84). Such words, called \(W_l\), have zero expectation in every phase. Each difference translates a whole local word. Their product gives a slab \(V_X\) of common physical width \(b\) with positive padding. Write \(v_{l,\xi}\) for the one-word vector including its differences. Spectator copies separated in every spatial coordinate by the stated margins allow the electric cut for (34) to miss them all, since \(q\) is fixed.

Selections \(0\le\chi_j\le1\) may be diagonal in the full joint basis. The proof of (177) still applies. Its needed invariances are commutation with the time transfer and with translations, and positivity on each diagonal of a reflected square. Take a subsequence giving the selected law \(\mathcal R_B^\chi\) there and on which \(k\to k_\infty\). For nonnegative integer \(t\), consider
\[
       P^3\,\mathbb E_X\sum_{j,i:\ \mathbf p_i-\mathbf p_j=k\bmod 2\pi h}
       \chi_j w_j r_j^{-2b} |(V_X)_{ij}|^2 (r_i/r_j)^t.                    \tag{316}
\]
The meaning of the sum is over both \(j\) and \(i\). We will prove its limit is
\[
 \int d\mathcal R_B^\chi
   \int_{\mathbb R^3} e^{-i k_\infty\cdot u}
               \prod_{l=1}^q
               \langle v_{l,\xi_l},e^{-tH_{\xi_l}}
                                   U_{\xi_l}(u)v_{l,\xi_l}\rangle\,d^3u.    \tag{317}
\]
Here \(U_\xi\) denotes the spatial representation in a phase. For the discrete projection let \(G=(a\mathbb Z/P\mathbb Z)^3\), using least-distance representatives, let \(\tau_u\) denote conjugation on slabs by the spatial unitary, and put
\[
        D_{u,X}=V_X^* R^t\,\tau_u V_X,\qquad d=2b+t .
\]
In (316) the exact projection including \(P^3\) is
\[
            a^3\sum_{u\in G}e^{-ik\cdot u}
                \mathbb E_X\sum_j\chi_j w_j r_j^{-d}(D_{u,X})_{jj}.          \tag{318}
\]
This follows by summing the spatial characters. With \(u\) in a fixed compact set, (177) gives the integrand of (317), grouping the two copies at each position together. Convergence can first be required for a countable dense list of \(u\)'s, using nearest mesh vectors. It holds uniformly on compacta. Translate the smearing functions, which changes their absolute mesh coefficient sums in the difference by at most \(C|u-u'|\) for neighboring mesh translations. In bounding a selected diagonal reading, apply Cauchy–Schwarz as at (177) with the unselected reflected reading and (84). The supports remain separated by the time margins and spatial gaps. This proves the asserted continuity estimate, and the compact Riemann sums converge.

Here are two details about this use of (84). First, general mesh translates can fall across the original small-cell faces. In an expanded site product choose the origin of the cell grid for that product. There are a fixed finite number of marks, their mutual separation in the configurations used is bounded below, and the spatial translations preserve the time margins. Take the grid spacing smaller than this lower bound in maximum norm. In each coordinate omit offsets within a fraction \(1/(4n)\) of a cell width of each of the \(n\) marked positions modulo the cell width. Their union has length at most half the period of this choice. One can use a mesh offset on the remaining intervals for all sufficiently fine meshes, reducing the margin by a factor two. Choose the price level after that margin. The proof of (84) in a specified axial direction now uses the unit slab grid with this same offset, by translation of the whole torus. Integer displacements in a difference preserve the margins. When working in ordinary time with the original slab endpoints, the original time grid can be kept, since all the additional displacements are spatial. Second, fixed translated smooth words and their copies in (175) can also be approximated by words inside small cells. One can partition the smears into finitely many smaller bumps and use an offset for each configuration, or use the fixed-position convergence and the preceding uniform estimate directly. The alignment of a group inside an integer-width slab in (175) requires margins at the slab ends only, which can be added outside the group.

For the continuum factors in (317) one has a bound \(C_t(1+|u|)^{-p}\) uniformly in the character. For example use the heat in a coordinate of largest displacement, between the two separated groups. For a single word all its phase norms at a fixed positive padding are uniformly bounded by continuity on the compact character space. The \(p\)-th integer difference between the groups costs at most \(C_p(1+|u|)^{-p}\) for large separation by the spectral bound on \((1-e^{-H})^p e^{-sH}\) at \(s\) comparable to \(|u|\). The transverse translates have norm one. Bounded displacements use the ordinary time cut. Thus this integral converges absolutely. In contrast the corresponding pointwise estimate on the **selected** lattice reading is not assumed. Control of its summed tails is the main issue.


### Tails with a selected starting population

**PROVED.** In (318) restrict to \(|u|_\infty>L\). For each \(X\) form
\[
      A_X=a^3\sum_{u\ {\rm restricted}}e^{-ik\cdot u}
                   \frac{a^3}{P^3}\sum_{y\in G}\tau_y D_{u,X}.
\]
This leaves the diagonal readings unchanged by the averaging in \(y\). For any fixed positive integer \(z\), the squared modulus of the selected sum is bounded by
\[
            \mathbb E_X
                 \operatorname{Tr}(A_X^*R^{2z}A_X R^{P-2d-2z}).            \tag{319}
\]
Indeed Cauchy–Schwarz on \(X,j\) leaves the diagonal part of this positive sum with weight \(\chi_j\le1\), and all the off-diagonal summands are nonnegative. Thus we have two copies of a pair, with a time gap at least \(2z\) between them and the other gap tending to infinity. Expansion of (319) and removal of one common translation give the measure
\[
                P^{-3}\,a^9\sum_{u,u',y}
\]
on the four spatial shifts \(0,u,y,y+u'\), up to swapping the two pairs. Both \(u,u'\) are restricted. Bound the coefficients of the expansion in modulus. In particular the phases in (318) have disappeared *after* taking the four copies. All estimates below are uniform for the allowed \(X\).

In one spatial coordinate take the \(4q\) projected positions \(X_l\) plus these four shifts, retaining multiplicities. Let \(D_*\) be the largest nearest-other-point distance, maximized also over the three coordinates, using circle distances. By the argument of (88) the absolute unselected reading is bounded by
\[
                              C(1+D_*)^{-p}.                               \tag{320}
\]
For large \(D_*\) use just one of the isolated groups in that coordinate, expand all other differences, and apply the disc estimate leaving the full time padding. The tiling observation after (318) makes this uniform in fractional shifts as well. Bounds for smaller distances follow directly from (84). Neither \(t\) nor \(z\) increases the price, since the temporal windows of the four groups are disjoint. All limits here have \(t,z\) fixed before \(P\to\infty\).

We give the counting argument in physical volume, so that it applies even for arbitrarily fine meshes. At \(D_*\le D_0\) in one coordinate put an edge between two of the four copies when some projected positions in them are within \(D_0\). Take \(1\le D_0<c_B P/3\). There are no isolated vertices, since a position cannot have a neighbor within its own copy. Along any edge the difference of shifts belongs to at most \(q^2\) intervals of length \(2D_0\) around the differences of the \(X_l\)'s. Change variables from \(u,u',y\) in that coordinate to the three nonfixed shifts, a counting-measure bijection. For a connected graph the measure with factor \(a^3\) of the three shift coordinates is \(O_B((1+D_0)^3)\), by a spanning tree rooted at zero. For two disjoint pairs it is \(O_B(P(1+D_0)^2)\), since the other component has one free shift. The bounds include the finite number of trees and the rounding of the interval endpoints. In particular, after the \(P^{-3}\) normalization, the total measure in three coordinates is \(O_B((1+D_0)^6)\). For \(D_0\ge c_B P/3\) this last bound follows from the unrestricted volume. By (320) the part \(D_*>D_0\) can therefore be made arbitrarily small uniformly, by summing dyadic shells and choosing \(D_0\) large. At fixed \(D_0\) the part with a connected graph in even one coordinate tends to zero. These arguments also bound (319) with no restriction on \(u,u'\).

We must still treat two pairings in each coordinate. Within a matched pair all \(q\) positions have to find neighbors in the paired copy. For \(P\) sufficiently large the two shifts then agree modulo \(P\) to within \(D_0\). Indeed the shifts differ by at most \(P/8+D_0\) in a suitable lift from one matched position. Lift both copies together, since their combined span is less than half the circle and no near match wraps in this lift. Comparing the extreme positions at the two ends gives the assertion. In particular for \(L>D_0\) at least one coordinate has a **cross pairing**, matching the first two copies to the last two. This uses the restriction on \(u\).

In each coordinate the two pairs, internally aligned to \(D_0\), have a free relative displacement. Discard configurations where it comes within \(\epsilon P+4D_0\) of any difference \(X_i-X_j\) in that coordinate. The discarded normalized volume is \(O_{B,D_0}(\epsilon)+o(1)\) by the same interval counting, now restricting the one free shift. This holds for any fixed sufficiently small \(\epsilon>0\). In a cross-paired coordinate the remaining configuration can be read as \(2q\) blocks at distances at least \(c_{B,\epsilon}P\), each containing **two** words with the same \(l\), one from each time pair. Their displacement in that coordinate is bounded by \(D_0\). Their time separation tends to infinity with \(z\), up to fixed offsets. In either transverse spatial coordinate their separation is bounded by \(D_0\) or at least \(c_{B,\epsilon}P\), according to the pairing in that coordinate.

Here is why the absolute readings of these configurations tend uniformly to zero, in the order mesh, period, then \(z\to\infty\). Use Hölder in the cross-paired direction as before (175), with a fixed \(n\) so large that the length \(P/(2n)\) fits separately about each block with ample room. Put each block in a fixed-width slab by translating its center to an integer window with margins. Its two positions in that coordinate range in a compact set. The spacelike displacements of the individual words elsewhere along the transverse torus cause no problem for Hölder. Use (175) with a further fixed integer padding \(T_0\), eventually smaller than the available padding. Each of the resulting traces has \(2n\) alternating copies with **fixed** separations set by \(T_0\). There are two cases.

* With both transverse offsets bounded, pass to fixed limits of all internal offsets after a common translation. For fixed \(z,T_0\) these are ordinary readings by the compact translation argument after (318). Send \(T_0\to\infty\) first in the upper bound. This gives the phase \(L^{2n}\) bound in (176) for the pair expectation. Send \(z\to\infty\). That expectation tends to zero by time clustering and the vanishing mean of either differenced word. The convergence in these two steps can be taken uniformly in bounded internal offsets. For the first step keep \(z\) fixed. Use compactness in offsets, uniform continuity for translated smooth smears and the uniformly bounded prices (84) in each fixed-arity reading. For the second step one can use time heat on centered vectors and compactness as in (54).
* With a transverse offset at least \(c_{B,\epsilon}P\), the trace in (175) consists in that transverse direction of two groups separated macroscopically. Each group contains \(2n\) copies of **one** word, with internal displacements fixed up to compact choices. A reflection in the first chosen direction changes no transverse coordinate or time. For each fixed \(T_0,z\) apply Hölder and (175) again in this transverse direction, with a new fixed exponent and padding, then send this new padding to infinity. As in (176) this bounds the result by products of phase norms of the two single-word arrays. Each individual array uses only fixed separations and one common time translate, which can be removed from its expectation. Send \(T_0\to\infty\) to get zero by clustering along the first direction. Every copy has zero phase mean, also after the axial reflections. The integer-window margins and the preceding compact-offset argument again apply.

In the second case the **groups**, even if displaced from one another along a further transverse axis, separately have all their relative positions in compact sets at fixed \(T_0,z\). This is sufficient for the second use of (175), since the individual norm traces remove any common transverse translation. These estimates prove uniformity over the configurations by taking subsequences of any offending offsets in the compact sets and using the same norm bounds. In (319) the time \(z\) was arbitrary, with the left side independent of \(z\). We can therefore make the cost of all remaining configurations tend to zero. Let \(\epsilon\downarrow0\), and take \(D_0\) arbitrarily large before taking \(L>D_0\). This proves the required negligible tails in (318), and hence (317).

**ARGUED, limitation of the proof.** The same argument with \(k=k_j\) varying freely over the selected columns would lack the single \(A_X\) in (319). Throwing away the Fourier signs *before* the square would cost an uncontrolled sum. This is why the choice of a common \(k\) was included in the statement.


### Energy selection and what is positive at the chosen momentum

**PROVED.** Regard (316) as the \(t\)-th moment of a positive weighted measure on \(s=r_i/r_j\). Each fixed moment converges. The limiting values in (317) are bounded independently of \(t\) for \(t\ge0\). To see this, each one-word vacuum spectral measure on energy and spatial momentum, weighted by \(e^{-tE}\), has a continuous bounded spatial density by Fourier inversion and the integrable bound after (318). Here and below one may verify inversion by multiplying the integrable transform by \(e^{-\delta|u|^2}\) and then sending \(\delta\downarrow0\). The density is bounded pointwise by the one at \(t=0\) by domination of positive measures and continuity. Thus (317) is \((2\pi)^3\) times an average of the convolution densities at \(k_\infty\), bounded by their \(t=0\) counterparts. The same assertions apply to continuous energy filters in \(e^{-E}\), by uniform polynomial approximation on \([0,1]\) and domination by a constant times the unfiltered density. For the convolution of the \(q\) measures we may filter **the sum** of the energies, using the same approximation in the product of the \(q\) exponentials. These densities at the chosen \(k_\infty\) depend continuously on the specified characters. For polynomial filters this follows by the uniform integrable bound in the Fourier integral and continuity of fixed word readings, then use uniform approximation.

Consequently (316) also converges with \(s^t\) replaced by \(\varphi(-\log s)\) for \(\varphi\) continuous with compact support in \(I\), to the integrated convolution density with energy filter \(\varphi\) just described, times \((2\pi)^3\). Indeed the positive measures are tight on \([0,\infty)\) by the first moment, all their fixed moments pass to any weak limit by the next higher moment, and the bounded sequence of limiting moments implies support in \([0,1]\). Polynomial approximation there gives uniqueness. To extract a subsequence directly one can use the compactification by \(s/(1+s)\), diagonal extraction on a countable dense set of continuous functions and positivity. The function of \(s\) used here extends by zero near both ends. This reasoning keeps the initial selection in force even for the moment at zero.

At any fixed \(\xi\in G_q\) one can choose \(q\) such words and a nonnegative \(\varphi\le1\) as above giving **strictly positive** density at \(k_\infty\) for the tuple \((\xi,\ldots,\xi)\). Here are details avoiding any single-particle hypothesis. Take \(E_*\) interior to \(I\) with
\[
                       E_*^2>|k_\infty|^2+(q m_\xi)^2 .
\]
By definition of the gap there is a positive-energy support point with invariant mass \(m_0<\sqrt{E_*^2-|k_\infty|^2}/q\). Its whole future Lorentz orbit belongs to the joint support. Choose \(q\) vectors on that orbit with sum \((E_*,k_\infty)\). In the rest frame of the sum use equal energies \(\sqrt{E_*^2-|k_\infty|^2}/q\) and a regular polygon of spatial momenta of the resulting positive common length, opposite momenta for \(q=2\). Rotate generically and boost back. None of the resulting spatial coordinates need lie in \(2\pi\mathbb Z\). Indeed each prescribed coordinate is an affine function of a rotating nonzero vector with nonzero linear part, by invertibility of the spatial block of the boost. Each of the finitely many relevant forbidden values has zero area on the sphere, hence zero probability under uniform rotation. The construction also works for \(m_0=0\).

Take small open spatial balls around these momenta and corresponding compactly supported continuous energy windows between zero and one, positive on the orbit above each ball. Make the balls avoid the forbidden coordinates and the sums of the energy supports lie inside \(I\), where we may take \(\varphi=1\). For each ball the union of strict positivity sets of these filtered spatial densities over differenced words is open and dense in it. Indeed every smaller open ball contains some joint support in the region where the filter is positive. Totality of the original smeared words gives nonzero mass there for one such vector. The differences multiply by a nonvanishing factor on the ball. Continuity of the density gives the assertion. Totality here uses times above one as for (53) and permits bump supports inside small cells by that same approximation.

Since \(q\ge2\), vary the first \(q-1\) spatial momenta and put the last equal to \(k_\infty\) minus their sum. Each of the \(q\) maps from this open parameter set to its ball is open, also the last by varying the first momentum. The inverse images of the open dense sets are open dense, so their finite intersection is nonempty. Choose one word at each of the resulting momenta giving strict positivity. The integral of the product of their densities over the first \(q-1\) momenta is positive by continuity near the chosen tuple. The sum-energy filter dominates this product of energy filters. This proves the claim.

The integrated density of (317) with this filter is thus bounded below by
\[
              c\int \prod_{l=1}^q f(\xi_l)\,d\mathcal R_B^\chi,\qquad c>0,  \tag{321}
\]
for some continuous \(0\le f\le1\) supported in a neighborhood of \(\xi\), equal to one in a smaller neighborhood, by the continuity just proved. Such \(f\)'s may be chosen in the algebra of (178). Use polynomial filters and finitely truncated Fourier integrals, approximated by finite sums of fixed word coefficients uniformly in the characters, to obtain smaller product neighborhoods of strict positivity specified by finitely many phase readings. Continuous cutoffs in those readings suffice. In particular (321) need not be large uniformly over the light phases.

If \(\chi\) selects only slots with \(n_j(h)=0\), the corresponding filtered (316) vanishes. For a finite list of claims assign each failing initial slot to its first failure. Use (321) and (178) and take \(B\) large, as after (182), to see that each selected marginal gives arbitrarily little mass to the corresponding light set. In detail cover that set up to any specified measure error by finitely many smaller neighborhoods before choosing \(B\). For each of them the mass under the selected marginal is at most \((\binom q2/B)^{1/q}\). Disjoint selected marginals sum to at most \(\lambda\), so their total mass is at most one minus the measure of the intersection of the light sets, up to the errors. This argument is valid on any cofinal failure sequence with the finitely many \(k\)'s tending to limits, by the selection in (177). It proves (314) for \(K=1\). For general \(K\), restrict first to a slightly smaller upper endpoint \(\beta'<\beta\) in \(I\), and choose at least \(K\) disjoint open subintervals above it, each with upper endpoint above \(\beta'\). Apply the finite-list result with \(q=2\). The outputs are distinct by energy separation. Send \(\beta'\uparrow\beta\) for the measure of the light set. This proves (314).


### How many slots can be forced at one label

**PROVED.** Let \(d_0=3(q-3)/2\), \(\kappa=(3q+3)/2\). For (315) let \(\chi\) be supported on \(n_j(H)<\eta P^{d_0}\). We bound (316) with the filter of (321), taking **only the actual mesh momentum** on the left. All those entries are also included in (313). This distinction in the direction of the upper bound is useful.

For each fixed \(i,j\),
\[
            \mathbb E_X w_j r_j^{-2b}|(V_X)_{ij}|^2\le C P^{-3q}.            \tag{322}
\]
Use the Hilbert–Schmidt Gram argument at (179), now with all \(q\) positions variable and no central position. The \(q\) boxes are distinct after conditioning on the permutation, have lengths comparable to \(P\) in each direction, and the higher order of differences still gives a summable power in each coordinate. There are at most \(P^\kappa\) initial slots of weight at least \(P^{-\kappa}\). By (322) their total contribution to the filtered quantity, including the normalization, is at most
\[
                        C\eta P^{3+\kappa+d_0-3q}=C\eta .
\]

Use the other price in (179) for \(w_j<P^{-\kappa}\). Bin \(E_j\) in intervals of fixed width \(d'\) less than half the distance from the support of \(\varphi\) to the exterior of \(I\), and split further by the initial label modulo \(2\pi H\). Within any one resulting class with a selected slot, the union of the contributing outputs has at most \(\eta P^{d_0}\) members. Indeed compare to one selected slot there. Every contributing energy difference stays in \(I\) on making the replacement, and the momentum congruence stays the same. If retaining the electric label, split into the fixed finite number of those labels too. By the operator bound on \(V_X\) from (84), the sum of its squared entries on this class and those outputs is at most \(C\eta P^{d_0}\). There are at most \((PH)^3\) momentum labels in each energy bin. Summing the maximum weight \(w_j r_j^{-2b}\) for the light part over energy bins costs \(C P^{-\kappa}\), by (180) with \(\kappa\) replacing \(3q/2\). The total is bounded by
\[
                       C\eta H^3 P^{6+d_0-\kappa}=C\eta H^3.                 \tag{323}
\]
Thus for fixed \(H\) we may take \(\eta\) sufficiently small after making the finite choices in (321) and (178). With \(H=P^{o(1)}\) take the stated positive exponent loss to absorb \(H^3\). The disjoint-selection proof of (314) now proves (315) and the joint version. For instance, on a putative violation with \(\eta\downarrow0\) extract the limits of the requested momenta, choose the finite covers and \(B\), then pass to a further subsequence with the selected law on these tests. Equations (322)–(323) then give the same zero in (321) as for the absence test. This completes the proof.

**ARGUED.** The factor \(H^3\) in (323) is a real limitation if one wants a power of \(P\) on the exact mesh labels. It becomes unbounded even at fixed period when taking \(H=h\). A bound on the number of possible initial momenta carrying nearly all the weight would suffice to replace it. Theorem 1 is about a different family on bounded spatial boxes with energies measured from the top. It does not give this assertion in the order used here. I get no estimate that the unmarked Wilson lists actually have any of the shortages in (314)–(315).


## What the older entrance would buy on the full October family

**CITED for scope and predecessors.** `library/cmtev-skeleton-r1.md` 90, 96, 98–100, 104 lists S1a, S2, S4, S5, S6 and S10. Compare `library/cmteh-thermalport-astra62.md` 5–54, 70–125, 157–247 on the SU(2) consumer, `library/gap-phi-engine-astra62.md` 42–74 on the all-group finite inequality and `library/cmtew-crux-fable-5-2.md` 51–96 on the last fold. The scope issue in S5(ii) is whether the finite estimate continues to the actual fields and actor at each group. The paragraph after (35) already gives a conditional hand implication. Here is a sharper one, with the constants, rank-one argument and construction dependence explicit. It uses the infinitesimal comparison of Theorem 36 and a choice of **two different enlargements**. One recovers a large exponential rate. The other transfers it almost losslessly to the target period without any divisibility condition.

### Theorem 38. A quantitative all-group implication on the October witness

**PROVED conditional on the October input specified below.** Fix **one** of the groups in the October construction, with its actual matrix representation of dimension \(d\). Choose one construction witness, refinement and the full-mesh separated-word and phase data used in Corollaries 2 and 3. Assume for some \(R_*>0\), cofinally in the refined periods \(P\), and at each such \(P\) on arbitrarily fine jointly good meshes \(a=1/h\), that there exists an integer \(T\) with
\[
 \begin{split}
       3\le T\le\min(R_*h,Ph),\qquad
       \ell(T)&=2\log Z(T,(2T)^3)-\log Z((2T)^4)\le 1/100.                 \tag{324}
 \end{split}
\]
Here \(Z\) is the untwisted unnormalized product probability Haar integral, with each unoriented plaquette counted once and factor \(\exp[-\beta(1-\operatorname{ReTr}U_p/d)]\). Both boxes use the **target's own** \(\beta=\beta_{N,P}>0\), with no retuning. In particular the October hypothesis (1) at \(D=T\) suffices since its last fold is nonnegative and at most \(\Phi_2(T)\).

Then the periodic mixed table agrees on every separated registered word with every character table. Each reconstructed time generator has its simple vacuum and **nonempty** positive spectrum, with
\[
                 \boxed{\qquad m_\xi\ \ge\
                    \frac{\log 200-13/4}{R_*}\ >\ \frac{2}{R_*}.\qquad}     \tag{325}
\]
Thus the implications are per group with the same sufficient numerical threshold and the displayed dependence on its own \(R_*\). The physical bound \(R_*\) need not be common across groups. Theorem 36 followed by (324) also gives a positive bound from (306), now dividing by the fixed enlargement factor as well. More generally the hypotheses of (308) at a bounded physical side with its stated minimum number of steps suffice. There is no assertion that any of these hypotheses actually occurs.

**CITED and CHECKED by this reader at statement level.** Use the October pin and paths recorded before (19), (26), (27). The finite input is the action, meshes, running data, representation, full mixed limits of products of smeared raw tokens with mutually separated supports, and their reflection and translation rules. Specifically see `PublicTheory` 16–46, `PublicWilson` 20–57, 73–90, `WilsonBridge` 20–45, `YM/Source/Construction` 24–44, 64–98, `YM/Extraction/Orders` 20–47, `YM/Lattice/Scale` 28–41, 60–76, `HierarchyBridge` 16–55 and `YM/Euclid/Null` 80–91, 138–168. On the continuum side use the compact full-support law and continuity of each separated expectation, the phase Gram and heat identities onto the full actors, with simple vacua, and the selected centered-trace positive amplitude. See the citations immediately before (26) and `YM/EveryPhase/Pack` 108–132, `YM/EveryPhase/Projection` 30–50, 91–109. These are construction inputs, including the stronger witness where the all-character attachment is needed. There is no invocation of an all-group kernel replay by the lane. In particular the argument does not substitute the public existential endpoint alone for its underlying data. The analytic proof of (19) and its stress Ward identity are **unnecessary** here.

### Propagation at fixed lattice parameters

**PROVED.** The proof of (28) applies to every rectangle with integer periods at least three. It gives the same \(Z\) in each of the four directions and trace powers of a compact positive operator in that direction. It uses \(2\operatorname{ReTr}\) as the character of a direct sum, so there is no reality restriction on the representation, no center condition and no need to compare sectors or different global forms. In particular there is no free prefactor in a trace. The Perron vector need not be identified. In this proof we delete one individual maximal slot and **deduce** uniqueness when needed.

First we record a slightly looser form of the dyadic bound cited above, to make the constants used here self-contained. Write \(F=\log Z\), let \(D_i\) double side \(i\) and \(d_i(p)=2F(p)-F(D_i p)\). These numbers are nonnegative. For \(z=d_i(p)\) we have \(e^{-z}=\sum p_j^2\) with the individual probabilities in the counting trace in that direction. At the next doubling those probabilities become \(p_j^2 e^z\). The inequality \(\sum_{j<k} p_j^2p_k^2\le(\sum_{j<k}p_jp_k)^2\) gives
\[
         1-e^{-d_i(D_i p)}\le (e^z-1)^2/2.
\]
For \(0\le z\le1/10\), use \(e^z-1\le z/(1-z)\) and \(-\log(1-u)\le u/(1-u)\). This gives \(d_i(D_i p)\le z^2/[2(1-z)^2-z^2]\le z^2\).

Starting from four sides \(2T\), double them successively to \(4T\). Let \(b_j\) be the drop in the next direction **starting at \(T\)** with \(j\) spectators already doubled to \(4T\) and the remaining spectators \(2T\), and \(e_j\) the drop with that next side starting at \(2T\). Thus \(b_0=\ell(T)\) and \(e_3=\ell(2T)\). We have \(b_{j+1}\le 2b_j+e_j\) by permutation symmetry and
\[
       d_i(D_k p)=2d_i(p)+d_k(D_i p)-2d_k(p),\qquad i\ne k.
\]
With \(\ell=\ell(T)\le1/100\), successive bounds on \(b_j\) are \(\ell,(21/10)\ell,(43/10)\ell,9\ell\), all at most \(1/10\). Indeed each step on the coefficient \(c\) costs at most \(2c+c^2/100\) by the just-proved square estimate. Consequently
\[
      \ell(2T)\le81\ell(T)^2,\qquad
      81\ell(2^jT)\le(81\ell(T))^{2^j}.                                    \tag{326}
\]
The constant 37 on the record is better. The weaker (326) will be used only to preserve an already obtained exponential rate and to handle bounded numbers of lattice steps.

**PROVED, taking many short steps before doubling.** Put \(D=\ell(T)/2\) as in (305), and \(w=\log(1/D)\) with \(+\infty\) at zero. For any fixed \(A=2^j\ge1\) and any sufficiently small \(\epsilon>0\), uniformly for \(T\) sufficiently large in terms of \(A,\epsilon\), (324) implies
\[
         \log(2/\ell(AT))\ \ge\
            A(\log200-13/4-\epsilon)+13/4+\epsilon .                         \tag{327}
\]
Here and in the rest of this subsection we use the finitary part of Theorem 36 only, at this same cutoff. Indeed at \(0<D\le1/200\) put \(s=d_2^{-1}(D)\) on the increasing branch. Then \(0<s<1/160\) by \(d_2(s)\ge s-s^2\), and the current \(S\le s\). In (310)–(312) take \(s_0=s\). In the limit of small steps the upper bound on \((D^+-D)/(h' g_1)\), writing \(h'=u-1\) to avoid conflict with the mesh, is
\[
         3-\left(1-\frac{4s(1+s)}{1+s^2}\right)
                         m(s)\log(1/s)\ \le\ -w+13/4 .
\]
In fact \(m(s)=s/((1+s)\log(1+s))\ge1-s\), so the product of the two factors before the logarithm in the negative term is at least \(1-6s\). Also \(w\le\log(1/s)+2s\), and
\(6s\log(1/s)+2s\le(6\log160+2)/160<1/4\)
by monotonicity there and \(160<(5/2)^6<e^6\). Finally \(\log 200=7\log 2+2\log(5/4)>7(69/100)+4/9>21/4\) by the same integrated series as for (306).

While \(w\) stays below the desired right side of (327), the admissible \(s\) lie in a fixed compact subinterval of \((0,s_2)\). All the short-step bounds are uniform there by their displayed continuous formulas, with an extra \(\epsilon\) in the upper bound. As \(g_1\ge D\) and the upper bound is negative, \(-\log x\ge1-x\) gives
\[
                w^+\ \ge\ (1+h')w-h'(13/4+\epsilon).
\]
Once \(w\) reaches the desired ceiling, use the uniform monotonicity from Theorem 36 with \(s_0=1/34\) for subsequent steps. Zero defect stays zero. Use the rounded discretization following (312), with a sufficiently large fixed number of steps per doubling. The factors \(1+h'\) multiply to exactly \(A\). This proves (327) without differentiating a changing list of eigenvalues.

### Keeping the rate on the actual spatial torus

**PROVED.** Fix \(0<c'<c<\log200-13/4\). Choose \(\epsilon\) small and then \(A\) so large in (327) that for \(B=AT\) and all sufficiently large \(T\)
\[
       81\ell(B)\le e^{-d_B},\qquad
       d_B\ge\log(100/81)>0,\qquad d_B\ge c\,aB/R_* .                         \tag{328}
\]
Indeed the loss \(\log162\) from (327) to \(-\log(81\ell(B))\) is fixed and \(aT\le R_*\). For the remaining bounded \(T\) take \(B=T,\ d_B=\log(100/81)\). This works on all sufficiently fine meshes. Thus \(B\le A R_* h\) throughout. Put \(X=Ph\). Take \(k\) with
\[
            M=2^k\le\sqrt{X/B}<2M,\qquad Y=MB .
\]
Here \(M\to\infty\) uniformly on the allowed meshes as \(P\to\infty\), and \(M\le X/Y<4M\). By (326), \(\ell(Y)\le e^{-M d_B}/81\).

Write \(g(y;C)=\log(Z(y,C)/\lambda_0(C)^y)\) on a spatial rectangle \(C\). We need
\[
     g(Y;X^3)\ \le\ (X/Y)^3g(Y;(2Y)^3)\ \le\ (X/Y)^3\ell(Y).                \tag{329}
\]
The last bound is \(g_1\le2D\) in (305). To see the first, fix the two spectator sides and write \(F(y,v)\) for the log integral on the other two, \(e(v)=\lim_{t\to\infty}F(t,v)/t\) for the log top. With \(p=\inf F(y,v)/(yv)\), put \(\kappa(v)=e(v)-pv\). The infimum is finite by the elementary per-plaquette bounds at fixed coupling. The per-site monotonicities give \(e(t)/t\to p\) and \(\kappa(v)\ge0\). In fact
\[
          \kappa(v)=\lim_{t\to\infty}g(v;t)/t
\]
by interchange of directions, with spectators implicit. Thus \(\kappa\) decreases weakly because \(g(v;t)\) does, by the definition from the same normalized spectrum at different times \(v\). Subtract the two top terms from \(F(y,v)=F(v,y)\) to get
\[
       g(y;v)=v\kappa(y)-y\kappa(v)+g(v;y)\ge(v-y)\kappa(v)\quad(v>y).
\]
Consequently \(F(y,X)\le (X/v)F(y,v)\) for \(X\ge v>y\) implies
\[
       g(y;X)\le (X/v)\big[g(y;v)+y\kappa(v)\big]\le Xg(y;v)/(v-y).
\]
Apply this with \(v=2Y,\ y=Y\) in each of the three changes. This proves (329), also the special case of the earlier enlargement lemma used here, without an extra simplicity assumption.

Let \(S_Y=\sum_{i\ne0}(\lambda_i/\lambda_0)^Y\) on the **actual** spatial box \(X^3\). By (329) and \(X/Y<4M\) we have, eventually,
\[
       S_Y\le C M^3e^{-M d_B}
               \le \exp[-(c'/c) M d_B]\le\exp[-c'aY/R_*] .                 \tag{330}
\]
The first inequality uses \(e^v-1\le 2v\) for all sufficiently small positive \(v\), the second the **uniform** positive bound on \(d_B\). Deleting just one maximal copy, the bound is less than one, so the maximum is unique. Taking individual \(Y\)-th roots and also summing the \(X/Y\)-th powers (a real exponent at least one), we get
\[
    (\lambda_i/\lambda_0)^h\le e^{-c'/R_*}\quad(i\ne0),\qquad
                    1-w_0\le S_Y^{X/Y}\le e^{-c' P/R_*}.                   \tag{331}
\]
This is why the factor two from bracketing an entire target cube between consecutive dyadic cubes need not divide the final rate. The intermediate length \(Y\) pays a polynomial cost for the enlargement while retaining a long enough time for that cost to disappear in the root.


### Passing to the full actor

**PROVED under the stated construction input.** Use the padded Wilson realization \(V\) of any fixed word as in (30), now **without** a spatial difference. Finite sums of words with common slab width \(b\) and padding are allowed. Center each by its actual periodic mean by subtracting that mean times \(R^b\), where \(R\) is the normalized one-physical-unit heat of (30). This is the same empty-slab subtraction as after (35). Write \(V\) for the centered result. Then
\[
  \sum_j w_j r_j^{-b}V_{jj}=0,\qquad
  C(t)=\sum_{i,j}w_j r_j^{-2b}|V_{ij}|^2(r_i/r_j)^t .
\]
Use any **fixed** nonnegative integer \(t\). With \(Q_t=V^*R^t V\), Cauchy–Schwarz and the nonnegative diagonal terms as in (31) give
\[
       C(t)_{j\ne0}\le \sqrt{1-w_0}
           \left(\operatorname{Tr}(Q_t R Q_t R^{P-4b-2t-1})\right)^{1/2}.
\]
The trace contains exactly the diagonal weights \(w_j r_j^{-4b-2t}|(Q_t)_{jj}|^2\). The squared outputs are summable by the positive trace powers with open arcs. The trace and \(C(0)\) stay bounded in the required limits since after expansion they are fixed separated mixed tests and products of such tests. Centering gives \(C(t)_{i=j=0}\le(1-w_0)C(0)/w_0\). By (331) the remaining terms satisfy \(C(t)_{j=0,i\ne0}\le e^{-c't/R_*}C(0)\). These estimates use all the multiplicities of the same \(T\), with no comparison of distinct couplings. At each good period the first two coefficients can be bounded uniformly on arbitrarily fine good meshes, then sent to zero with the period. The actual limiting table thus satisfies
\[
                        C_{\rm per}(t)\le e^{-c't/R_*} C_{\rm per}(0).       \tag{332}
\]
Only finitely many fixed shifts need be handled for each inequality. In particular there is no moving-support limit hidden in (330)–(332).

Pass to separated point words by small compact bumps and the continuity of the limiting mixed table. For a positive-time word \(W\), use \(v_\xi(W)\) for its OS vector, \(d_\xi\) for its vacuum expectation and \(\bar d\) for its periodic expectation. The left side of (332) for the point word is
\[
 \int\langle v_\xi(W)-\bar d\Omega_\xi,\,
        e^{-tH_\xi}(v_\xi(W)-\bar d\Omega_\xi)\rangle\,d\lambda(\xi)
               \ \ge\ \int |d_\xi-\bar d|^2\,d\lambda(\xi).
\]
The right side of (332) tends to zero. Full support and continuity give \(d_\xi=\bar d\) at **every** character. Translate any separated word to the allowed time window and use translation invariance. In particular the statement applies to the separated pairing of any two such words. Thus the entire inequality (332) holds in each phase separately with its own centering. The span of words padded by at least one time unit is dense, since \(e^{-sH_\xi}\) is injective with dense range for any fixed \(s>1\) and the unpadded positive-time span is total. Centering projects this span densely onto the vacuum complement. At \(t=1\), continuity gives the operator inequality on that complement, and the full heat attachment in the cited construction transfers it to the actual actor. The spectral theorem and \(c'\uparrow\log200-13/4\) prove the lower bound. The selected positive trace amplitude rules out a constant time-axis pair there as in (26), and equality on separated words rules it out in every phase. Hence the excited part is nonempty. This completes the proof.

**ARGUED.** This is a written conditional solution of the *implication* in S5(ii), including groups with trivial center. It supplies neither S6 replay nor S7 formalization. In particular the working assumption of this implication is the as-yet-unproved entrance of S1a or S2, weakened to the last fold in (324). No global-form descent is used. No part of S4 that requires new perturbative identification follows from phase equality alone.

### Small exact comparisons used in Theorems 36 and 38

**CHECKED by this reader, Lean kernel only for these computations.** Positive denominators cleared in the order of the estimates in (306)–(307), (327), (326). See [R2463.lean](scratch/R2463.lean), [successful transcript](scratch/lean-integers.log) and [version](scratch/lean-version.log). Script SHA-256 `671d95d74d12eb739bc0f8866c231fbf87edbff03faac164c713acecd6288a8c` identical at both ends. Lean 4.36.0, `-j1 -M 4000`, in the prescribed `r2463` directory, free 69%, load averages 2.66, 2.68, 2.55 before launch. Each theorem uses plain `decide` and is immediately followed by `#print axioms`. The two-sided clearings and the analytic estimates themselves are by hand. The [initial attempt](scratch/lean-finite.log) failed on reduction of `Rat` division. The error-generated declarations have no evidentiary use. That log preserves the failed run's diagnostics and axiom lines. Here is the complete successful axiom output verbatim.

```text
'R2463.logTwoLower' does not depend on any axioms
'R2463.logThirtyFourLower' does not depend on any axioms
'R2463.shortDifference' does not depend on any axioms
'R2463.rootMargin' does not depend on any axioms
'R2463.seedMargin' does not depend on any axioms
'R2463.fineMargin' does not depend on any axioms
'R2463.logCeiling' does not depend on any axioms
'R2463.slopeLoss' does not depend on any axioms
'R2463.rateMargin' does not depend on any axioms
'R2463.dyadicLoss' does not depend on any axioms
'R2463.firstRound' does not depend on any axioms
'R2463.secondRound' does not depend on any axioms
'R2463.thirdRound' does not depend on any axioms
'R2463.staySmall' does not depend on any axioms
```


## Selecting a different momentum on each incoming state

**ARGUED.** The restriction after (320) came from squaring too early in the positions and too late in the displacement. S's question of a single law serving an adversarial family suggests reversing these two choices. For this step it is important that each momentum is a **transfer**. Its dependence on the initial slot may be arbitrary. Independence of positions is available as part of the test, without independence of the fields.

### Theorem 39. Every point in a momentum ball on the same incoming list

**PROVED under the hypotheses of Theorem 37.** In both (314) and (315), including their finite-family version, replace \(n_j(H)\) by
\[
           \boxed{\quad \min_{k\in(2\pi/P)\mathbb Z^3,\ |k|\le k_0}
                \#\{i:E_i-E_j\in I,\
                         \mathbf p_i-\mathbf p_j=k\bmod 2\pi H\mathbb Z^3\}.
                     \quad}                                                \tag{333}
\]
All conclusions still hold. In particular at the **native mesh** resolution, on at least the indicated thermal fraction, however large a fixed multiplicity is demanded, every grid point in this ball must have that many outputs. The assertion uses only \(q=2\) in the threshold there. A failure at one arbitrarily chosen point per incoming slot counts fully against it. No \(P^3\) is lost in taking the union of failure events. The positive-power result for coarse resolutions still has the exponent of (315).

We prove the uniform tail estimate first. This will also give convergence for tests selected separately in each column, not just an estimate of their sum.

### The two averages in the opposite order

**PROVED.** Use (316) with any \(k_j\) in the indicated ball, fixed on each initial slot before choosing positions. For each individual mesh displacement \(u\) put
\[
    A_u=\mathbb E_X D_{u,X},\qquad
    d_j(u)=w_j r_j^{-d}(A_u)_{jj},\qquad d=2b+t.
\]
We claim the strong estimate
\[
    \lim_{L\to\infty}\limsup_{P\ {\rm refined}}\limsup_{\rm mesh}
          a^3\!\!\sum_{|u|_\infty>L}\sum_j |d_j(u)|=0 .                    \tag{334}
\]
Unlike the earlier bound, this one does allow absolute values **before** the \(u\) sum. By Cauchy–Schwarz,
\[
 \begin{split}
   \left(\sum_j |d_j(u)|\right)^2
        &\le\operatorname{Tr}(A_u^* R^{2z} A_u R^{P-2d-2z})\\
        &=\mathbb E_{X,Y}\operatorname{Tr}
                     (D_{u,X}^* R^{2z}D_{u,Y} R^{P-2d-2z}) ,               \tag{335}
 \end{split}
\]
with \(z\) any fixed sufficiently large positive integer, using the same diagonal comparison as (319). Now \(X,Y\) are **independent** with the same law. Bound the right side by the mean of the absolute unselected readings. The projected positions come from \(2q\) independent anchors, each at two shifts \(0,u\), after conditioning on the two permutations. The density in each spatial coordinate of each integer anchor is bounded by \(C_B/P\) in counting measure. Set \(D_*\) again equal to the largest nearest-other-point distance among the projected positions, maximized over axes. Estimate (320) applies by exactly the same disc argument, with fixed arity and temporal margins. We may take any difference order \(p>12\).

Fix \(D_0\ge1\). In a coordinate with \(|u_a|>D_0\), suppose \(D_*\le D_0\). Make a graph on the **\(2q\) anchors**. Join two if any of their two projected positions are within \(D_0\). There are no isolated vertices since the two positions at one anchor cannot serve each other in this coordinate. Hence a spanning forest has at least \(q\) edges. On an edge the anchor difference belongs to one of three intervals of length \(2D_0\) modulo \(P\). At fixed \(u\), sum from the leaves of the forest toward the roots, and take the finite union over forests. The probability costs at most \(C_{B,q}((1+D_0)/P)^q\). In a coordinate with \(|u_a|\le D_0\) use just one as a bound. All three coordinate estimates multiply by conditional independence. Thus
\[
      a^3\sum_{u\in G}\mathbb P(D_*\le D_0)^{1/2}
                \le C_{B,q}(1+D_0)^3 .                                    \tag{336}
\]
Indeed each long coordinate costs at most \(CP((1+D_0)/P)^{q/2}\) after the square root and integration. If it exists then \(D_0<P/2\). Each short coordinate costs \(C(1+D_0)\) including rounding. No factor of \(h\) remains. By subadditivity of the square root, (320) and dyadic shells in (336) make the contribution of \(D_*>D_0\) as small as desired, uniformly for \(z\) fixed and \(P\) sufficiently large. The price is bounded by a constant times \((1+D_0)^{3-p/2}\). The constant in (320) here does not depend on the empty temporal gaps.

For \(D_*\le D_0\) fixed, \(L>D_0\) requires a long coordinate. If \(q>2\) even one such coordinate costs \(O_{B,q,D_0}(P^{1-q/2})\) in (336). This proves (334) in that case.

**PROVED, the endpoint \(q=2\).** A long coordinate with a forest having more than two edges is still negligible. It remains that in each long coordinate the anchors form two disjoint pairs. The two positions of each anchor must both be within \(D_0\) of positions on its mate, and conversely. The anchors then differ by at most \(D_0\) for large \(P\). In detail, match the two points using the available near edges. A bipartite graph on two points on each side without an isolated vertex has a full matching. An aligned matching gives the assertion. A swapped matching forces \(2u_a\) within \(2D_0\) of zero modulo \(P\), and \(u_a\) is within \(D_0\) of a difference of anchors in the first eighth. Thus \(|u_a|\le D_0\), contrary to the long-coordinate assumption. Since the two \(X\)'s are far apart and so are the two \(Y\)'s, both pairs are between \(X\) and \(Y\). The matching can change with the coordinate.

For each long coordinate discard configurations with \(u_a\) within \(\epsilon P+4D_0\) of any difference between two \(X\) anchors in that coordinate, including zero. In a short coordinate discard \(|X_{i,a}-Y_{j,a}|_P\le\epsilon P+4D_0\) for any \(i,j\), where the subscript denotes circle distance. The cost in (335) after the square root and integration is \(O_{B,D_0}(\sqrt\epsilon)+o(1)\). For the short coordinates this follows by independence. For the long ones the two \(Y\)'s still cost \(C_{B,D_0}P^{-2}\) given the \(X\)'s by the alignment, independently of \(u\). The discarded \(u_a\)'s have physical length \(O(\epsilon P+1)\) for each \(X\). Apply Cauchy–Schwarz in the \(u_a\) integral to take the square root of this fractional loss. We can take \(\epsilon\) arbitrarily small after the period limit.

Now read in one long coordinate. There are four blocks with macroscopic separation, each consisting of one word from \(X\) and one from \(Y\) with bounded displacement in that coordinate. Their transverse spatial displacements are each bounded or macroscopically large, since each other long coordinate matches the two lists and the short-coordinate exceptional sets have been removed. Their time separation tends to infinity with \(z\) after the period limit. This is exactly the geometry used after (320). For two bounded transverse offsets, (175) in the chosen direction gives the phase norm of the pair expectation, which tends to zero by time clustering as \(z\to\infty\). For a macroscopic transverse offset, apply (175) also there on the finite reflected arrays before increasing the first padding. This leaves only single-word arrays and gives zero by clustering as the first padding grows. The two words can be different, since each mean vanishes separately. Compactness and the smearing continuity as in that argument give uniform bounds tending to zero in the specified order. Their square roots are multiplied by a bounded volume factor by (336). Since the left side of (335) is independent of \(z\), this finishes (334) also for two words.


### Finishing the simultaneous assertion

**PROVED.** Let \(\chi_j\) be any failing selection and mark the selected slots with one of their bad momenta \(k_j\). In (177) use also the selections \(\chi_j f(k_j)\) with \(0\le f\le1\) continuous on the compact momentum ball \(K\). On subsequences there is an exchangeable positive law on the \(B\) phase coordinates **and** \(K\), with marginal on the phase coordinates dominated by the original \(\mathcal R_B\). To construct it take common limits for a countable dense family of \(f\)'s and the readings used there. Apply the proof of (177) for positivity and domination on each nonnegative \(f\), then use a partition of unity in \(K\) as for the phase coordinates. For detail, for a finite sum \(\sum_i f_i(k)g_i(\boldsymbol\xi)\), approximate all \(f_i\) on common partitions with sampled values. On the resulting partition sum the absolute functional is bounded by its uniform norm times the total mass, since each partition member gives a positive law of its own and their masses add. The error tends to zero by the separate coordinate bounds. This also proves positivity and extension to the compact coordinates in use. Write the resulting law as \(\mathcal R_B^\chi(d\boldsymbol\xi,dk)\).

Equation (318) now uses \(k_j\) in the summand. On compact displacements the proof is unchanged with \(f(k)=e^{-ik\cdot u}\) by linearity and the uniform modulus on compacta. Equation (334) takes care of the rest. Hence in (317) one simply integrates also in \(k\), replacing \(k_\infty\) by that variable. The polynomial moment argument gives the same result for every continuous compact energy filter in \(I\). The convolution densities there are jointly continuous in \(k\) and the characters by the same integrable majorant and uniform approximation. For each \((\xi,k)\in G_q\times K\) the strict positivity argument of (321) works with this \(k\), and therefore on some product neighborhood using one choice of words and filter. On that neighborhood in \(k\) the lower bound can be taken as \(c\prod f(\xi_l)\) as before.

Cover a compact part of \(G_q\) of arbitrarily large relative measure, times **all** of \(K\), by finitely many smaller such neighborhoods. For each take a nonnegative continuous cutoff \(g\le1\) in \(k\) supported in its larger neighborhood and equal to one on the smaller one. The bound now includes \(g(k)\). Use (178) on the **subprobability** \(g\,d\mathcal R_B^\chi\), which has the same exchangeability. As in (321) this forces the selected one-phase marginal, including its momentum coordinate, to give arbitrarily little mass to the covered set when the filtered (316) vanishes and \(B\) grows. Thus the all-momenta version of (314) follows for one slot, and for arbitrary \(K\) in the notation of (314) by using disjoint intervals as before. This last \(K\) is a multiplicity, unrelated to the compact ball.

For (315), failure means some \(k_j\) has fewer than \(\eta P^{3(q-3)/2}\) outputs as counted in (313). Use a common choice on each class in the light-slot proof, as follows. First shrink \(I\) to an interior interval \(I'\) and correspondingly use the light set at the smaller upper endpoint. Bin the starting energies with width less than \(\operatorname{dist}(I',I^c)\) and keep the momentum labels modulo \(2\pi H\), and the electric labels if used. In each class having any failing member choose the bad momentum of one such member for **all** the selected slots there. Any of their outputs for \(I'\) at this momentum in the actual mesh is counted for the chosen member in \(I\), since the energy difference changes by less than the margin and the congruence is the same. This restores the union bound used in (323). It also gives the needed individual count in (322). The estimates therefore hold for filters supported in \(I'\), with the extra \(g(k_j)\) if desired. Send \(\eta\) to zero, then exhaust \(I\) by \(I'\)'s. The disjoint assignment of failures in (182) works with all these finite selections on a common subsequence. This proves (333).

**ARGUED.** The proof makes the distinction between choosing a test after seeing the starting population and choosing one on **each** of its members consequential. For example a hole at a momentum varying with the member could have probability one while every particular momentum has failure probability tending to zero. The refinement still leaves the \(H^3\) in (323). It supplies no positive power in the multiplicity in (333) at native resolution without another estimate, and supplies no actual hole in a Wilson spectrum.


## How much the energies outside a sharp window cost

**ARGUED.** Here is a further use of simultaneous comparisons. It concerns a real loss in going from (144) to a sharp window. In (94), or in the proof at (270) with a window strictly away from the vacuum, the fourth power of the logarithm comes from estimating a whole rotation in a large ball. A translation costs only three powers of its radius, but acting on a local field it produces a derivative. This can be very small for matrix elements with nearly equal momenta. First use the translation identities on **all pairs together**, with a weight that grows as one goes inwards from the untested region. The resulting exponential estimate allows the rotation argument to be used just once with distant subtractions. The power of the main logarithm becomes three. Below I give a reason why even the freedom to choose an improved stress cannot in general reduce that power further.

### Theorem 40. An almost sharp price for a hard energy cutoff

**PROVED under the hypotheses of Theorem 23.** Use any one of the representatives (193), including the original tensor. Use \(U(L)\) from (194) for this representative. Fix \(0\le a<1,\ 0<\beta<1\). For \(s>0\) put
\[
 \begin{split}
    B_a(s)&=\|\mathbf1_{(as,s)}(H)\,\widehat J_{31}(0)\,
                                      \mathbf1_{(as,s)}(H)\| ,\\
    D&=1+\log^+\big(s^{-4} U(1/s)\big),\qquad \log^+0=0 .
 \end{split}
\]
There is \(c_{a,\beta}>0\), independent of the theory, of \(s\), and of the choice and degree in (193), such that
\[
       \boxed{\quad
        B_a(s) \le c_{a,\beta}\,
                  \frac{s^4}{[D(1+\log D)]^3}
                        \quad\Longrightarrow\quad m\ge\beta s .
              \quad}                                                       \tag{337}
\]
There are **no vacuum entries** in this test even at \(a=0\). For the original October tensor at small \(s\) one may replace \(D\) by \(1+|\log s|\) with a change of the constant and a starting scale uniform over the characters. Indeed \(U(1/s)\) is bounded there by (95). The same normalized smallness on **one** such compression in the periodic space suffices for every phase, with a common heat bound, by the continuous cutoff argument after (104). For this last statement use a slightly smaller interior window with upper endpoint still strictly above \(\beta s\), and rescale the constants. This criterion does not assert smallness on a Wilson table.

### Two elementary estimates on a fixed energy interval

**PROVED.** Measure energies in units of \(s\), distances in units of \(1/s\), and all tensor components in units of \(s^4\). This keeps both charge identities unchanged by the change of variables, including the derivative in the translation jump. We now have \(s=1,\ U(1)\le e^D\). Suppress the hat, write \(D_i=J_{3i}(0)\) and \(P=\mathbf1_{(a,1)}(H)\). By spatial rotations \(B=B_a(1)\) bounds all \(P D_i P\). We may assume \(B\le1\). Use fixed nondegenerate closed intervals
\[
       I_3\Subset I_2\Subset I_1\Subset I_0\Subset(\max(a,\beta),1).
\]
All inclusions leave strictly positive room on both sides. Constants can depend on these choices. Write \(P_j=\mathbf1_{I_j}(H)\) just in this proof.

First record a version of the charge estimate. Use either an angular density as in (98), or the following density for translation in direction \(i\), with a fixed \(j\ne i\) and \(R\) large:
\[
 Q=\int \sum_k g_k(x) D_k(x)\,d^3 x,\qquad
   g_i=\partial_j[x_j\chi(x/R)],\qquad
   g_j=-\partial_i[x_j\chi(x/R)],\qquad g_k=0\ (k\notin\{i,j\}).               \tag{338}
\]
Here and in this argument \(x\) in charges is spatial. The radial cutoff is one on the unit ball and zero outside the ball of radius two. The coefficient vector is constant \(e_i\) inside \(R\), divergence free everywhere, and has \(L^1\) cost \(C R^3\). The translation jump with \(A=D_k\) at the origin is therefore its spatial derivative, up to the fixed sign. In detail, subtract the usual translation cutoff with the same inner value. The difference is supported on the side and gives zero jump by (148). On differentiating the continued branches the side tensor is contracted with \(\partial_l g_k\), which has zero trace. Thus (149) applies with no bound on the trace. One may move the origin of (338) by any vector of norm below \(R/4\), leaving the jump unchanged.

For a fixed interior spectral interval inside a larger one, both in \([0,1]\), use external energies in the smaller one. Assume a fixed positive distance from its energies to all omitted energies. For (338) use \(I_0\) inside \((a,1)\). Average the charge at real times by the polynomial weight of (150), supported in \([-T,T]\), \(T=K_0 N/d\), where \(d>0\) is at most the separation and \(N\) is an integer proportional to \(R\). Take \(K_0\) sufficiently large first, and \(R/T\) a sufficiently large fixed constant. One may translate the time average by up to \(c_0 R\) for some fixed small \(c_0>0\). Write \(Q^{\rm av}\) for this average, including any further probability average of the allowed spatial and time translations. With just the larger spectral projection kept in the intermediate slot, the error in the jump has norm at most
\[
                        C R^j e^{-cR+2D},
        \qquad j=3\ \text{for (338)},\quad j=4\ \text{for (98)} .             \tag{339}
\]
In this formula \(j\) denotes the power, unrelated to the second component of (338).

Indeed use (197)'s subtraction on \([0,1]\), before moving the lines by \(\pm 2\) in Euclidean time. On the full rectangle the side derivative costs \(C R^{j-1}U(1)^2\) by (149), since the allowed translations preserve a fixed fraction of the spatial distance there. The contour need only be centered at the translated time and the same jump holds on its whole middle segment. On the two shifted lines the full branches cost \(C R^j U(1)^2\), and unpadding on \([0,1]\) gives the same estimate with a constant for the subtracted parts throughout the rectangle. This pays for both end connectors. Above 1 the integration by parts of (150) gives \(e^{-cN}\) on the shifted lines. On the omitted part of \([0,1]\) the same argument on the original segment works on each side of the larger interval, as for the vacuum at (197). The additional real time translation is just a unitary conjugation of the averaged charge on those blocks. This proves (339). One can take any sufficiently large real \(R\) by rounding \(N\) down, keeping the strict support margins. In the angular case the same estimate with no additional shifts holds for one of the distant pairs of (263), separated by at least \(4R\) with the coefficient centered at the translated center. The target jump is then zero. This follows as there by (148), with the same side bound. The estimates do not grow with a further increase in that separation.

Second, there is a probability measure supported in \([-C M(1+\log M),C M(1+\log M)]\), for each sufficiently large integer \(M\), such that the corresponding conjugation average of a matrix between two ordered spectral intervals at distance \(0<d\le2\) costs at most
\[
                               C e^{-c M d}                                \tag{340}
\]
times its norm. For \(0\le l\le\lceil\log_2 M\rceil\) convolve \(\lceil M 2^{-l}\rceil\) copies of uniform probability on \([-4\cdot 2^l,4\cdot 2^l]\). The sum of support radii has the indicated bound. Choose the first \(l\) with \(2^{-l}\le d\). If there is none, \(M d\le1\) and the bound is trivial with larger \(C\). Otherwise each of these copies gains at least a factor \(1/4\) by (102), and their count is at least \(M d/2\). All other averages are contractions. This proves (340), including for arbitrary spectral multiplicities. Only this step spends the extra factor \(1+\log D\) in the radius.



### An exponential bound between separated momentum cells

**PROVED.** Take
\[
                     R=C_0 M(1+\log M)
\]
with the constant large enough to use (340) independently in all four coordinates for the further probability average in (339). Partition the joint cone with energies in \((a,1)\) into half-open cells of side \(1/M\), intersected with this set. Use their original grid centers \(p_u\) and joint projections \(E_u\), writing \(\mathbf p_u\) for the spatial part. We can use any translate of the grid. Put \(\delta(u,v)=|p_u-p_v|_\infty\). With the indicated further average,
\[
               \|E_u Q^{\rm av} E_v\|
                      \le C R^3 B\,\exp(-c M\delta(u,v)) .                 \tag{341}
\]
Before the extra averages this follows without the exponential from \(P D_i P\) and the absolute integral in (338). Every spatial translation here is of the **whole** charge, including its center. Choose the coordinate with the largest separation and apply (340), losing at most \(1/M\) in distance and absorbing this into \(C\). The other conjugations commute with it and are contractions.

Fix a small constant \(\lambda>0\), to be chosen below. Choose a closed interval \(I\) strictly inside \(I_0\) with \(I_1\) strictly inside \(I\). Set
\[
 \begin{split}
    d(u,v)=\min\big\{&
          (|\mathbf p_u-\mathbf p_v|_\infty-\lambda)_+,\ 
          \operatorname{dist}(p_u^0,I^c),\
          \operatorname{dist}(p_v^0,I^c)\big\},\\
     Z&=\max_{u,v,k} e^{\gamma M d(u,v)} \|E_u D_k E_v\|,
 \end{split}
\]
using \(\gamma>0\) sufficiently small compared with the \(c\) in (341) and (339). Notice that \(d\) changes by at most \(\delta\) on changing a single argument. For \(d(u,v)=0\) the quantity maximized is at most \(B\). Otherwise the two cells are inside \(I_0\) in energy, and the \(i\)-th spatial generators in the two cells have ordered spectra at distance at least \(\lambda/2\) for some \(i\), once \(M\) is sufficiently large. Thus the norm of the jump for \(D_k\) in direction \(i\) on this block is at least \((\lambda/2)\|E_u D_k E_v\|\). This uses the same integral inverse of the generator difference as (102).

Apply (339) with (338) on this pair. For the product through a cell \(w\) with the charge on the right, after multiplication by the weight the bound from (341) is
\[
                        C R^3 B\, Z\,e^{-(c-\gamma) M\delta(w,v)} .
\]
For the opposite order use \(\delta(u,w)\). Both sums of exponentials are bounded by a constant since the centers are in a four-dimensional grid of spacing \(1/M\). Since \(0\le d\le1\), (339) gives
\[
               Z\le B+C_\lambda R^3 B\,Z+
                         C_\lambda R^3 e^{-c'R+2D} .                       \tag{342}
\]
This is the step at which it matters that *the same unknown* controls both orders and all possible intermediate cells. Taking an unweighted supremum on the second field would yield only one power of improvement in \(B\). Taking \(M\) sufficiently large compared with \(D\), and \(R^3B\) sufficiently small, gives \(Z\le C\). Consequently cells meeting \(I_1\) in energy with \(|\mathbf p_u-\mathbf p_v|_\infty\ge 2\lambda\) have all their \(D_k\) blocks bounded by \(C e^{-c_\lambda M}\), for \(c_\lambda>0\) independent of \(M\).

### Using the gain before the angular iteration

**PROVED.** Take a second radius \(R_1=K D\) for the rotation in (339). Here \(K\) will be a sufficiently large fixed number. Use external energies \(I_2\), intermediate \(I_1\). For each wanted component take the usual angular jump with another component for \(A\). Use (263) on both factors, with the multiple shifts of (268) in one fixed spatial direction \(e\) along a grid axis. Explicitly use \(s_0=0,\ c_0=1\), \(s_j=R_1(6+j/l)\) for \(1\le j\le l\), and \(-c_j\) the interpolation weights at 0 from these \(l\) points, using
\[
                      l=\lfloor\eta R_1\rfloor .
\]
Use \(s_j e\) for the tested field and \(-s_j e\) for the charge, with the same coefficients. The only nonzero jump is at the original pair. By the coefficient sum estimate above (268) the cost of the high part and of the lower outside interval in (339) is at most
\[
                         C R_1^4 e^{-cR_1+2D+C'l}.
\]
Choose \(\eta>0\) small enough that \(C'\eta<c/4\).

On pairs of cells meeting \(I_1\) in energy, the price of either modified field without the angular integration obeys the following alternatives.
* If \(|\mathbf p_u-\mathbf p_v|_\infty\ge 2\lambda\), the price is at most \(C e^{-c_\lambda M+C'l}\) by (342).
* Otherwise both generators in direction \(e\) lie in one interval of length at most \(3\lambda\), for large \(M\). By cancellation of the first \(l\) Taylor terms as at (269) the price is at most \(B(C''\lambda R_1/l)^l\). The same estimate holds with either sign of the shifts and after any common conjugation.

Choose \(\lambda>0\) sufficiently small, depending on \(\eta\), so the second alternative is exponentially small in \(R_1\). Now take \(M=\lceil C_1 R_1\rceil\) for \(C_1\) sufficiently large, fixing all constants in (342). Choose \(K\) sufficiently large to meet all lower bounds, including that on \(R/D\) in (342). There are \(O(M^4)\) cells, so that even the sum over all pairs costs only a fixed polynomial against the two exponential estimates. The angular integral costs \(C R_1^4\) and the time average has mass one. The result on every component is
\[
             \|P_2 D_k P_2\|\le C e^{-c_1 K D},\qquad c_1>0,                \tag{343}
\]
provided \(R^3 B\) is sufficiently small. In particular (337)'s premise suffices with a properly chosen \(c_{a,\beta}\). The constants in (343) can be taken independent of a further increase in \(K\) if the premise is adjusted accordingly.

For clarity, to close the iteration use nested intervals shrinking from \(I_2\) to \(I_3\) with endpoints approaching those of \(I_3\) geometrically with ratio \(1/2\). If \(B_n\) is the maximum norm of the three compressions at step \(n\), the two-boundary version of (150) gives
\[
     B_{n+1}\le C (2^n N)^4\big[B_n^2+ e^{-cN+2D}\big],\qquad N\ge N_0 .
\]
In fact take \(d\) proportional to \(2^{-n}\) in the subtraction and shifted-line proof of (339) for the rotation. The high averages still gain \(e^{-cN}\) with fixed \(c\), by the choice \(T=K_0 N/d\) in (150). The low retained term costs just \(B_n^2\) before its spatial integral. With \(N=\lceil C_2(D+n)\rceil\) it follows that \(B_n\le b_*2^{-An}\) for every \(n\), for a fixed \(A>8\) and \(b_*=c_* D^{-4}\) sufficiently small, if it holds at zero. For instance choose \(c_*=\epsilon C_2^{-4}\), first taking \(\epsilon\) small for the quadratic term as at (104), then \(C_2\) sufficiently large for \(e^{-cN+2D}\le b_*^2 2^{-2An}\) throughout. Choose \(K\) in (343) large enough for that starting bound. Therefore \(P_3 D_k P_3=0\). If \(m<\beta\), the orbit of a positive-energy spectral point of energy below \(\beta\) meets the interior of \(I_3\) and (136) gives a contradiction. This completes (337).



### How much of (337) can fail for improved currents

**PROVED, lower limit on the power in this class.** In (337) the power three on \(D\) cannot be replaced by any smaller power, even with any fixed power of \(1+\log D\) in the denominator, for a result based only on the local field, spectrum, energy bounds and charge hypotheses used here. This holds even using **all** matrix entries up to energy 1, vacuum included, and even for a fixed arbitrarily small strictly positive mass. These examples have varying high-order short-distance behavior. They preserve the charge. They do not have the required Yang–Mills normalization at short distances.

Use the free scalar after (25) with fixed mass \(0<m<\min(\beta,1/2)\), \(s=1\). In addition to that verification of (17), the rotation flux is obtained by multiplying the same divergence by the infinitesimal rotation vector. The term differentiating the vector contracts to zero by symmetry. Differentiating in the positions of elementary spectator fields gives the tensor action on their derivatives. Products in the Wick prescription transform by the same product rule since the subtracted pair contractions are rotation invariant under simultaneous transformation of both factors. This gives the law also for the stress labels. More explicitly one can separate the factors in a small ball on which the flux cutoff is constant, use the identity simultaneously on them, subtract the contractions, and take the coincidence limit in the smooth remaining external contractions. Thus the two laws for the polynomial changes follow as at (193).

The Wick quadratic \(J_{3i}\) has one number-preserving kernel and the two mutually adjoint kernels for pair creation and removal, up to Wick phases. When replacing \(J\) by \(p(\Delta)J\), the kernels are multiplied by \(p(u)\), with
\[
       u=(p_1-p_2)^2\quad\text{or}\quad u=(p_1+p_2)^2
\]
respectively for the difference and the pair, using Minkowski squares of future mass-shell momenta. This follows by differentiating the plane waves. At energy at most 1, all the momenta involved have \(|\mathbf p_i|\le1\). The difference variable satisfies
\(-u\ge c_m |\mathbf p_1-\mathbf p_2|^2\) since the energy gradient has norm strictly less than one on the ball. The pair variable is at least \(4m^2\) by passing to the rest frame of one of the particles. All the unmodified kernels are bounded by \(C_m\) in ordinary Lebesgue momentum measure there. Put
\[
         x=u(u-2m^2)/C_m',\qquad
         p_n(u)=\left[\frac{U_{n-1}(1-x)}{n}\right]^4,\quad n\ge1 ,
\]
where \(C_m'\) is sufficiently large that \(0\le x\le1\) on both ranges. Here \(U_{n-1}\) is the Chebyshev polynomial of the second kind, unrelated to the heat norm. The addition formula gives \(U_{n-1}(\cos t)=\sin(nt)/\sin t\) by the polynomial recurrence. Consequently \(p_n(0)=1\) and
\[
              |p_n(u)|\le C(1+n\sqrt{x})^{-4}.
\]
Use \(|\sin(nt)|\le n|\sin t|\) and \(\sin^2 t=2x-x^2\ge x\).

The difference kernel now has absolute row and column integrals \(O_m(n^{-3})\), by integrating \((1+c_m n|\mathbf p_1-\mathbf p_2|)^{-4}\) in three dimensions. This bounds its operator norm by Cauchy–Schwarz with those weights. The pair kernels have \(L^2\) norm \(O_m(n^{-4})\). On the compression there are at most \(1/m\) particles. Summing the one-particle kernel on each particle and symmetrizing the pair tensor products, with the usual factors at most the particle count plus two from the two creation or annihilation operations, gives
\[
         B(1)\le C_m n^{-3},\qquad
         1+\log^+ U(1)\le C_m n\log(n+1).                                  \tag{344}
\]
For the heat bound the coefficient sum of \(p_n\) is at most \(C_m^n\) by the same two-term polynomial recursion, and its degree is at most \(8n\). At ceiling \(E\ge1\) use \(|u|\le C E^2\), the polynomial growth of the original kernels, ball volume and the particle count, giving \(C_m^n(1+E)^{C n}\) for the compression. For instance the kernels in Lebesgue measure are bounded by a constant times \(\sqrt{p_1^0 p_2^0}\) from the two derivatives and the two factors \((2p_i^0)^{-1/2}\). Sum over unit energy blocks with indices \(j,k\) using \(E=1+j+k\) and \(e^{-j-k}\) from the two heats. Bounding \((2+j+k)^{C n}e^{-(j+k)/2}\) at its maximum proves (344). This also gives the polynomial energy estimates needed individually for the modified fields. The remaining spacelike continuation for the free fields follows from their ordered Wick products and the same density and tilt argument as (148), or by applying finitely many derivatives to those products. The scalar covariance used here is the positive mass-shell integral at a positive Euclidean time gap. It is rotation invariant by the four-dimensional Fourier kernel \((|p|^2+m^2)^{-1}\), integrating in the time momentum, and the Gaussian pairing rule gives the reflected Fock inner products. The one-letter vectors span the one-particle space by spatial Fourier uniqueness with a fixed positive heat. Wick subtraction then gives the dense symmetric tensors. Thus no assumption about particle asymptotics in Yang–Mills enters this check.

Equation (344) makes \(B(1)D^\gamma(1+\log D)^h\to0\) for each fixed \(0\le\gamma<3\) and any fixed \(h\). Yet the same positive mass stays strictly below \(\beta\). This proves the assertion about the main power. It does not decide the iterated logarithm.

**PROVED, even testing for a strictly positive gap.** For the free **massless** scalar the infimum of \(B(1)\) over the same polynomial changes is zero as well. Here the conclusion is just about deleting the heat cost entirely. Take \(p_n(u)=(1-u^2/C)^n\) for large fixed \(C\), so the multiplier has modulus at most one and tends to zero off \(u=0\) in the compact ranges. The difference and sum have \(u=0\) only on a set of Lebesgue measure zero, since the momenta must be parallel or one must vanish. To account for unbounded particle count, write \(\omega_p=|\mathbf p|\) and \(a(p)\) for the annihilation map, on finite particle functions first. In the energy compression the kernel \(k_n(p,q)\) of either term can be restricted to \(\omega_p,\omega_q\le1\). Then
\[
      \left\|k_n(p,q)/\sqrt{\omega_p\omega_q}\right\|_2\longrightarrow0
\]
by the derivative bound above and dominated convergence. The norm of the compressed term is at most this quantity up to a fixed factor. In the number-preserving term apply Cauchy–Schwarz with \(\int\omega_p\|a(p)v\|^2\,dp=\langle v,Hv\rangle\) on the two sides. For the pair use
\(\iint\omega_p\omega_q\|a(p)a(q)v\|^2\,dp\,dq\le\|Hv\|^2\), obtained on each particle number by summing over distinct particles. Creation follows by adjunction. These estimates extend by density and give polynomial bounds at higher energies for each fixed change by the same argument, even with \(m=0\). The Green kernel is locally integrable at zero momentum in four dimensions, so the Wick and charge arguments above still apply. This example precludes an absolute small-constant test solely on the sharp compression even if the conclusion were weakened to existence of *some* gap. In contrast, the heat test has the uniform lower bound (194).


## Recovering the full three-dimensional volume in the pressure test

**ARGUED.** In (87) a point can be isolated in a cut only if its **projection** is isolated. This is a serious obstruction to using \(P^3\) words. There is a different way to do the comparison, suggested by the two layers of the arithmetic annihilators. Keep a single real word in both copies, but do **different interpolation in them**. Arrange that one factor is odd and the other even for a pair of independently placed time reflections. On the linear term the simultaneous reflection then nearly negates the product. The quadratic term is dangerous because both marks at a given spatial site can now be very close. Its scale price has an exponent independent of the order of interpolation. This gives an almost quadratic bound for a spatial replication root. It is important in the last step to exploit a *square sum*, not its square root as an operator norm estimate.

### Theorem 41. A three-dimensional pressure bound at the full mass rate

**PROVED conditional on the October realization of Theorem 11 with the additional difference bounds specified below.** Work on that realization, at the **original target coupling of each torus**. Use
\[
 m=\inf_{\xi}m_\xi,\quad
 G_P(\tau)=\log\sum_i r_i^\tau,\qquad r_i=(\lambda_i/Z_P^{1/(Ph)})^h ,
\]
with \(Z_P\) the unnormalized integral on the target \(P^4\) torus in physical units as in (29). All transfers in this section have the *target's* spatial side \(P\). For each \(\gamma>m\) there are constants \(c_\gamma>0,\ \tau_0>0\) such that on the ordered tail, simultaneously for the indicated times,
\[
    \boxed{\qquad
      G_P(\tau)\ \ge\ c_\gamma P^3 e^{-\gamma\tau}
                  \qquad(\tau_0\le\tau\le P/2).
          \qquad}                                                         \tag{345}
\]
The tail is all sufficiently late refined periods and at each all sufficiently fine good meshes. The time can be a real power in physical units. At integer numbers of layers one may replace \(G_P(\tau)\) by either
\[
       F_P(\tau)=\log Z_{\rm vac}(\tau)
              \quad\text{or}\quad D_P(\tau)=2\log Z_\tau-\log Z_{2\tau}.
\]
In fact \(D_P\ge F_P\ge G_P\) by the observation after (90). In particular
\[
   \boxed{\quad
      \liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
          \frac{\log(1+D_P(c\log P))}{\log P}
             \ \ge\ \max(0,3-cm),\qquad c>0 .
         \quad}                                                            \tag{346}
\]
Rounding \(c\log P\) down to integer layers works. A bound by \(P^{3-\sigma+o(1)}\) on **the last log fold** at this time, \(0<\sigma\le3\), even cofinally, gives \(m_\xi\ge\sigma/c\) for every character. More generally an upper bound by \(P^3 e^{-\delta \tau+o(\tau)}\) at any times \(\tau\to\infty,\ \tau\le P/2\) in the ordered limits gives \(m_\xi\ge\delta\). One can also use a thermodynamic reading. If
\[
   p_-(t)=\liminf_{P\ {\rm refined}}\liminf_{\rm mesh} P^{-3} D_P(t)
         \quad (t\text{ a positive integer}),
         \qquad
    \limsup_{t\to\infty}\frac{-\log p_-(t)}{t}\ \ge\ \delta>0 ,              \tag{347}
\]
then the same conclusion holds. This does not assume convergence to a thermodynamic function. It uses two ordinary partition functions and no choice of top state. In particular if one character is gapless the lower limit at **each sufficiently large fixed \(t\)** is strictly positive and cannot be exponentially small even along a sequence of such \(t\)'s. The linear volume power in (82) is superseded by three, and the coefficient of the mass in the pressure exponent is one. No bound in the required upper direction has yet been used.

### A spatial replication norm

**PROVED.** Use a grid of \(n=P^3\) spatial cells of side **one physical unit**, each extending over the entire time circle. They are indexed by the three coordinates modulo \(P\), with a site plane between neighboring cells. Only fields in the interior in space will be used. Write \(F_x\) for the copy in cell \(x\) of a real test \(F\) from the first cell by successive reflections across the faces. The alternating orientation in each coordinate is consistent since \(P\) is even. Allow also two independent copies of the torus with product law and use the same spatial operations in both. Write
\[
                  [F]=\left(\mathbb E\prod_x F_x\right)^{1/n} .
\]
Then for bounded real tests
\[
       \left|\mathbb E\prod_x(F^x)_x\right|\le\prod_x [F^x],
         \qquad [F+H]\le[F]+[H],\quad [1]=1.                               \tag{348}
\]
Every test at fixed cutoff will be bounded, with no uniform bound on its pointwise size required. The root is of a nonnegative reading by reflection in a spatial face. A site-plane reflection is positive since, conditioning on the spatial tangent links in that plane and the opposite plane, the two halves of the Wilson weight are products of reflected factors. Sharing the plane plaquettes with equal halves gives the same conclusion. Each coordinate here can be read as the reflection direction. In a product measure the two time planes for a **time** reflection may be positioned independently, by this very argument or by translating first.

For (348) fix a finite list of tests. Divide each configuration's absolute reading by the product over its cells of \([F^x]+\epsilon\), with \(\epsilon>0\). At a positive maximum among all lists of these choices, both duplications across any plane are also maximizing, by reflection Cauchy–Schwarz. In one coordinate take a longest consecutive run of equal slices, each slice a full array of choices of test names, among these maximizers. If it has length less than \(P/2\), reflect about its endpoint, retaining the half containing the run. This strictly lengthens it. If it has length at least \(P/2\), a duplication makes all slices equal in that coordinate. Repeating over coordinates preserves constancy in the previous ones. The reflected tests have exactly the copying rule above, so the final homogeneous maximum is at most one. Take \(\epsilon\downarrow0\). A zero maximum needed no argument. Multilinear expansion and the binomial theorem give the triangle inequality. Homogeneity uses absolute values. In particular this construction does not need \(P\) to be a power of two. Time and spatial reflection signs of labels are part of the reflected tests.

**CITED and CHECKED by this reader at the declaration level, unrefereed.** In addition to (84)'s inputs I use `YM/FullVolume/Literal` 21–34, in particular `Run.financed`, for the same `Run G`. The definitions in `YM/FullVolume/Hits` 15–29, 34–45 are essential. They say that a hop is the actual forward difference of the **literal field**, divided by the actual spacing \(a=1/h\). They iterate for an arbitrary fixed finite list, with a fixed stencil for the result. The conclusion `Funded` for those hops is at `YM/FullVolume/Rent` 16–28, with filter at `YM/FullVolume/Sluggish` 12–19. In particular it is **stronger** than the last fixed-arity assertion in `YM/FullVolume/Discrete` 48–52. See `YM/FullVolume/Cohort` 17–31 and `YM/Cells/Embedded` 25–38 for offset, copying and planting, and `YM/Extraction/Center` 21–23, 38–40 for the sharper scale price on the original letters. I use these declarations as inputs. I have not built the project.

**PROVED from these inputs.** The following two consequences describe exactly the small-scale control needed.

1. Choose a fixed finite list of distinct spatial points strictly inside the unit cell and approximate them by sites. Use one letter at each, at arbitrary bounded time offsets. At a point one can instead take an arbitrary fixed normalized forward difference in time of the letter, of any fixed order. A monomial of this form has bounded \([\,\cdot\,]\), uniformly on the ordered tail. This holds in either replica and for products with the other. It also holds with any **fixed** number of time groups at fixed positive separation at the same spatial points. The constants may depend on all the fixed orders and distances. Indeed, in the full spatial replication the points stay separated. Their residues in a grid of side \(a_j\), with \(j\) fixed and sufficiently large, range over a fixed finite number of offsets in each coordinate, since \(1/a_j\) is integral and there are only finitely many orientations. Choose a translated grid with these offsets a fixed positive fraction of \(a_j\) from all its faces. This is possible by excluding a fraction smaller than one in each coordinate, and rounding the base on fine meshes. Choose \(j\) with diameter small compared with the point separations, then a further fixed level with three times its side smaller than this margin. Use the `Funded` centered bounds there and plant the marks in the distinct cells. Reflections can reverse forward differences, giving signs and shifted anchors, or one can use the oriented version in the copying rule. The price is \(C^n\) before the root. Uniformity under further small changes in the positions follows from the same argument. In a product law the bounds multiply.
2. Suppose the two time groups at each spatial site have distance at least \(u\), with \(u\) small. If the groups consist only of the original **undifferenced** letters, there is an upper bound \(C u^{-B_0}\) for the root, with finite \(B_0\) depending on the fixed list. Here \(u\) can be chosen after \(P\), before the mesh limit. To see this, choose \(a_j\) the first grid size smaller than a sufficiently small constant times \(u\). Choose the finer level as in part 1, a bounded number of additional steps later, since each blocking factor is at least three. The cost per original letter there is bounded by a fixed power of \(1/u\) by `Wcmain` and the ratio of consecutive logarithms used at (95). For example take an exponent twice \(d+1\) at degree \(d\), increasing the constant. The number of marks per spatial cell stays fixed even if a high-order interpolation rule creates many *summands*. Apply the triangle inequality after bounding **one summand at a time**. The mesh threshold may depend on \(u\). There is no joint mesh and volume limit being interchanged here.



### Two opposite reflection signs

**PROVED.** In one cell choose real letters \(A_i\) at different spatial points, with each letter transforming by a sign under time reflection. Write \(U(t)\) for a product of prescribed time derivatives at these points, with all times \(t\), and \(W(t)\) for its derivative under **common** time translation. At the lattice level use normalized forward differences for all these derivatives, including the last common one. We use these letters \(U,W\) locally in the present proof. In continuum notation they are
\[
        U(t)=\prod_{i=1}^j \partial_t^{d_i} A_i(t),\qquad
        W(t)=\frac{d}{dt} U(t).
\]
The \(d_i\) are orders, not the engineering degrees. Space coordinates are suppressed. At the lattice level the product rule uses translated copies and differences of individual factors, so part 1 controls both expressions. In the continuum, if \(U\) has reflection sign \(\epsilon\), then \(W\) has sign \(-\epsilon\). We will implement this fact with an error estimate at finite mesh even though a one-sided difference is not an eigenvector of reflection.

The key claim for **two independent tori** is that, for every \(0<\eta<1\),
\[
          [1+z\, W(0)\otimes W(0)]
                  \le 1+C_\eta z^{2-\eta},\qquad 0<z\le z_\eta .            \tag{349}
\]
Either sign of \(z\) works using \(|z|\) on the right. Time translates and the time reflection of both factors work as well. The constants are independent of \(P\) sufficiently large, and the inequality holds on sufficiently fine meshes for each \(P,z\). All products marked with \(\otimes\) are in different copies.

Here are interpolation details for working with the actual differences. Fix a desired accuracy order \(l\). At any time origin approximate a derivative of order \(v\) by a linear combination of values at times \(j u,\ 1\le j\le J\), with \(u>0\) a multiple of the mesh, \(J\) sufficiently large depending on \(v,l\). Use coefficients \(u^{-v}\) times the weights for the derivative at zero of the Lagrange interpolant on \(1,\ldots,J\). Use reflected negative nodes as well when needed. For products use the corresponding tensor products of the coefficients, and for the common derivative sum the product-rule terms. The coefficient cost is \(C u^{-v}\) for total order \(v\), with \(C\) allowed to depend on \(l\). The error against the normalized mesh derivative is
\[
                           O_l(u^l)+o_{\rm mesh}(1)                         \tag{350}
\]
in the spatial seminorm, also in products with fixed derivatives in the other replica. All the \(o_{\rm mesh}(1)\) here are for fixed \(P,u,l\). We explain why the first constant is uniform, since smooth limits at fixed arity alone would not justify (350).

For a function \(f\) on a time grid, valued for example in the functions of the links, let \(\nabla=(T_a-1)/a\) with \(T_a\) the one-step translate. On forward nodes \(j a\) the exact discrete Taylor expansion up to order \(J-1\) has terms \(\binom{j}{r}a^r\nabla^r f(0)\) and remainder of seminorm at most \(\binom{j}{J}a^J\sup\|\nabla^J f\|\), with the supremum over the intervening nodes and the norm meaning the seminorm in use. This follows by telescoping successively, summing the binomial coefficients, and also applies with backward steps. The backward difference for the reversed coordinate is \(-T_{-a}\nabla\), so its \(r\)-th power at 0 differs from \((-1)^r\nabla^r f(0)\) by \(O_r(a)\) with the next difference bounded. For shifts \(j u\) the Taylor coefficients tend to \((j u)^r/r!\) as \(a\to0\). Interpolation keeps just the desired derivative, with error \(O_l(u^{J-v})\) and an error tending to zero on fine meshes. For several slots expand in each coordinate, or telescope the replacement of each derivative and take \(J\) larger than the total order plus \(l\). Terms with remainders in one slot can use the absolute sums of the other coefficients. Every bound used is a bound on a **product** of differences at spatially distinct points in each replica, given by part 1. No submultiplicativity for coincident fields is assumed. The finite common difference of \(U\) is a sum of the indicated derivative products up to \(O(a)\), by its product rule and one further difference. This proves (350). The same proof applies to common translation of \(U(t)\) by itself, using part 1 on the successive common differences.

Take independent time origins \(0,t\). Let \(M=W(0)\otimes U(t)\), and use the positive-node approximations to both factors, denoting the result by \(M_u\). Let \(\Theta\) reflect across these two origins in the respective replicas. The reflected approximation uses the opposite nodes with the signs on the undifferentiated labels. By (350) and the opposite total signs,
\[
 \begin{split}
       [M-M_u]+[M_u+\Theta M_u]&\le C_l u^l+o_{\rm mesh}(1),\\
       [M_u\Theta M_u]&\le C_l u^{-B_1}.                                    \tag{351}
 \end{split}
\]
The second bound follows from part 2 and the coefficients, since **all** nodes in each interpolant are on a single side and at least \(u\) from its reflecting plane. In each summand there is one raw mark per spatial point and side, in each replica. We may take \(B_1=B_0+2(1+2\sum_i d_i)\), with \(B_0\) large enough for part 2 in both replicas together. This \(B_1\) is independent of \(l\). The support of the original letter in mesh units is fixed. Mesh fineness is chosen so these separation statements and the fixed small time range for the nodes hold.

Apply time reflection positivity to the entire spatial product with one factor \(1+y M_u\) per cell, against 1, for **real** \(y\). The two reflections commute with the spatial copying rule. Taking the \(n\)-th root and using (348),
\[
 \begin{split}
       [1+y M_u]^2
       &\le [(1+y M_u)(1+y\Theta M_u)]\\
       &\le 1+|y|(C_l u^l+o_{\rm mesh}(1))+C_l y^2 u^{-B_1}.
 \end{split}
\]
Taking the square root and replacing \(M_u\) by \(M\) therefore gives
\[
             [1+y\,W(0)\otimes U(t)]
              \le 1+C_l(|y|u^l+y^2 u^{-B_1})+|y|o_{\rm mesh}(1).             \tag{352}
\]
The separate origins are important. There is no requirement that \(t\) be large compared with the width of the approximants in the **other** copy.

Approximate the second \(W(0)\) by a common time difference \(\sum_j c_j U(ju)/u\) of accuracy (350), with \(\sum |c_j|=C_l'\). In the term with coefficient \(c_j\) use (352) with \(t=ju,\ y=\operatorname{sgn}(c_j)C_l' z/u\). **Average including the 1** with weights \(|c_j|/C_l'\). The triangle inequality gives
\[
       [1+z\,W(0)\otimes W(0)]
                  \le 1+C_l(|z|u^{l-1}+z^2 u^{-B_1-2})+o_{\rm mesh}(1).
\]
Take \(u\) comparable to \(|z|^{\eta/(B_1+2)}\), rounding to the mesh, and \(l\) large enough for the first term to be \(O(|z|^{2-\eta})\). The remaining mesh error can be made at most \(|z|^{2-\eta}\). This proves (349). The derivative in the **second** copy could not simply have been reflected together with the first. The product of their two reflection signs is positive, which would have left a linear term.



### From the root to a square sum over all subsets

**PROVED.** Move \(W\) to time 2, say, in a common slab of integer width \(b\ge4\), with the reflecting plane at zero. For every subset \(X\) of the \(n\) sites in the spatial array put \(W_X=\prod_{x\in X} W_x\) and write \(V_X\) for the corresponding slab. Use the empty slab for the empty set. The time Gram matrix is
\[
        H_{XY}=\mathbb E[(\Theta_0 W_X)W_Y]
          =\sum_{i,j} r_j^{P-2b}\overline{(V_X)_{ij}}(V_Y)_{ij}.
\]
Here \(\Theta_0\) is the ordinary reflection of a single replica. The matrices are indexed on the positive transfer subspace. The padding kills any null slots. All the \(W_X\) are real. Part 1 and (84) give \(\|V_X\|_{\rm op}\le C^{|X|}\) by time replication. Indeed the finite common difference product rule expands \(W\) into a fixed list of products of normalized hops at distinct points with bounded coefficients, and the repeated slabs preserve fixed separations. The same bounds give \(H_{XX}\le C^{|X|}\).

Expand in two independent copies, with \(\Theta_0\) now acting on both. Put \(M=W\otimes W\) at time 2. We obtain
\[
       \sum_{X,Y} z^{|X|+|Y|}|H_{XY}|^2
         = [(1+z\,M)(1+z\,\Theta_0 M)]^n
         \ \le\ \exp(C_\eta n z^{2-\eta}).                                \tag{353}
\]
The equality uses identical subset indices in the two copies and the reality of the expectations. For the inequality split the constant and the linear terms as the average of \(1+2zM\) and \(1+2z\Theta_0 M\). Use (349), then bound the term in \(z^2\) by part 1 since its time supports in each copy are separated by a **fixed** positive distance. This step would fail with the same choice of cell but no time padding.

For every fixed \(\gamma_1>m\) we may choose \(U\), and hence \(W\), so that for some \(a_0>0,\ 0<\gamma_0<\gamma_1\),
\[
                    C_s(W)\ge a_0 e^{-\gamma_0 s}                          \tag{354}
\]
on the tail for each fixed integer \(s\ge0\), in the notation of (85). Here is justification for this choice and the lattice passage.

Take a character with spectrum in the open band \((0,\gamma_1)\), and a nonnegative continuous test of the energy supported in a compact subinterval giving a nonzero projection-weighted operator there. The span of equal-time spatially separated point words **with arbitrary individual time derivatives**, using just spatial points in the open unit cell and time 2, is total. Indeed if a vector is orthogonal to them, all the time Taylor coefficients vanish for words at different spatial points of that cell. The vector analyticity argument at (105) gives orthogonality for all positive times at those positions. With strict time order one can now vary the spatial points arbitrarily, by real analyticity, and then use continuity at separated ties. Use the totality from the reconstruction. One can perturb the chosen spatial points to make each coordinate distinct within the cell. Decompose the labels linearly into real ones and then into the two eigenspaces of time reflection. The real structure commutes with the time reflection, and these identities hold on the actual lattices by `YM/Source/Construction` 70–98. Thus some such product of definite sign works for the energy test. The common time derivative multiplies the vector by \(-H_\xi\), preserving positive weight on that test.

By continuity and full support the periodic spectral average still gives positive weight on the compact interval. For example, approximate the continuous test uniformly by polynomials in \(e^{-H_\xi}\), and the derivative words by time differences. The common convergence for the derivatives follows also from the next argument applied to the periodic squared norm, or from the uniform analytic estimates at (95), (105) on these separated configurations. In detail, one can use derivatives at the chosen common time in (105)'s real-analytic Gram kernel. The bounds on the tilted strictly ordered configurations used there are uniform for these finite lists over the characters, by (95) and the same rotation and strictly positive gaps on a small neighborhood. This gives uniform convergence of finite differences by the derivative estimates for those kernels, hence continuity. The test is therefore detected on a set of positive measure.

For (354) it suffices to pass to the ordered limits for the *single* bilocal at each fixed \(s\). The finite normalized differences of the literal letters can be replaced at error \(O(u)+o_{\rm mesh}(1)\) by fixed-width differences at step \(u\), with the step rounded to the mesh. Use (350)'s binomial argument and the fixed separation estimates for the two groups before and after reflection. One may use the actual periodic expectations since the estimates follow by planting the fixed number of hops. For those fixed-width readings, passage to separated continuum points follows from the smeared limit by taking narrow bumps. Uniform approximation by these bumps follows by telescoping the actual normalized first differences on a compact separated neighborhood, bounded by `Literal` 62 and `Discrete` 48–52. Finally send \(u\) to zero and use continuity of the derivatives on separated configurations. Integrate just the indicated compact positive-energy part and take half its mass for the eventual lower bound. Increase \(\gamma_0\) slightly within \((0,\gamma_1)\) if necessary. No assertion at an arity increasing with \(P\) follows by this limit. For that we use the finite estimates.

### Making a spatial volume of simultaneous tests

**PROVED.** Let \(r\) be a power of two, \(k=r^3\), and \(L=\lfloor P/(8r)\rfloor\ge1\). In each spatial direction use \(r\) adjacent intervals of \(L\) cells each, starting at zero. Among the \(n\) cells this selects \(k\) disjoint subcubes. Make a family \(\mathcal X\) of subsets by choosing exactly one spatial cell from each, independently and uniformly, with
\[
               M=|\mathcal X|= L^{3k}\ \ge\ (c n/k)^k .
\]
Start with \(r=1\) in the construction, at this **same** interval length \(L\). The average of \(C_s(W_x)\) is the same single-cell value, by spatial reflection invariance. Double the array in the first direction repeatedly, and likewise in the other two. At each stage reflect about the site plane at the end of the existing array. The mirror of every choice is a choice on the other half with exactly the prescribed orientations. Apply reflection Cauchy–Schwarz against 1 to the average of \((\Theta_0 W_X)\tau_{hs}W_X\), as in (86). This doubles the array with **independent** choices and gives at least the square of the previous average. The array fits within the required half-period at every reflection. We have proved
\[
 \begin{split}
       A(t)&=\frac1M\sum_{X\in\mathcal X} C_t(W_X)
                  =\sum_{i,j} (r_i/r_j)^t h_{ij},\\
       h_{ij}&=\frac1M\sum_{X\in\mathcal X} r_j^{P-2b}|(V_X)_{ij}|^2,\\
       A(s)&\ge(a_0 e^{-\gamma_0 s})^k,\qquad A(0)\le C^k .
 \end{split}
\]
As before extend to real \(t\) by the positive moments themselves. Choose \(s\) sufficiently large and fixed, then pass to the ordered tail. Hölder as in (89) proves
\[
                A(t)\ge e^{-\gamma_1 kt},\qquad s\le t<P-2b .              \tag{355}
\]
The sum is finite by trace powers with open gaps and bounded slabs. This uses the *entire same family* at the two times.

From (353), with \(z=(k/n)^{1/(2-\eta)}\) and \(k/n\) sufficiently small, we get
\[
 \begin{split}
    h_{ij}&\le C^k r_j^{P-2b},\\
    \sum_{i,j} h_{ij}^2
       &\le M^{-2}\sum_{X,Y\in\mathcal X}|H_{XY}|^2\\
       &\le \left(C_\eta (k/n)^{\alpha}\right)^k,\qquad
           \alpha=2-\frac{2}{2-\eta}.                                     \tag{356}
 \end{split}
\]
For the middle inequality take the matrix with columns \(r_j^{(P-2b)/2}(V_X)_{ij}\). The diagonal squared sum for its product with its adjoint is bounded by the full squared Hilbert–Schmidt norm, which is the same for the product in the opposite order. This proves the inequality also with infinite spectral lists since the number of columns at each cutoff is finite. Unlike a maximum estimate for individual pairs, (356) retains a power tending to **one** on the *square sum*. At each fixed \(P\) all these estimates hold together on the fine tail for the finitely many choices of \(k\).



### Keeping the full rate in the last comparison

**PROVED.** Put \(q=2t/(P-2b)<1\) and \(\tau=2t/(1+q)\). In (355) use the pointwise bound in (356) on \(h_{ij}^q\), leaving \(h_{ij}^{1-q}\) for Hölder with exponents \(2/(1-q),\,2/(1+q)\). We obtain
\[
   e^{-\gamma_1 k t}\le A(t)\le
      C^{kq}\left(C_\eta (k/n)^\alpha\right)^{k(1-q)/2}
                               e^{(1+q)G_P(\tau)} .
\]
In fact the two remaining powers before Hölder are \(r_i^t r_j^t\). This gives the useful finite comparison
\[
             2G_P(\tau)\ \ge\
        k\left(\alpha\,\frac{1-q}{1+q}\log(n/k)-\gamma_1\tau-C_\eta'\right).
                                                                            \tag{357}
\]
It costs a factor two in time in (355) to exploit the square sum, but this factor is **recovered** in the time on the left of (357). There is no second use of the mass threshold of a vacuum stress pair. The total family of derivative words supplies \(\gamma_1\) arbitrarily near \(m\).

Take \(m<\gamma_1<\gamma_2<\gamma\), with \(\eta>0\) small enough that \(\alpha\gamma_2>\gamma_1\). For \(\tau\ge\tau_0\) such that \(n e^{-\gamma_2\tau}\ge1\), choose the largest power of eight \(k\le n e^{-\gamma_2\tau}\). Then \(k>n e^{-\gamma_2\tau}/8\). Take \(t=\tau/[2(1-\tau/(P-2b))]\), so that \(q=\tau/(P-2b-\tau)=o(1)\) uniformly in this range as \(P\) increases. Choose \(\tau_0\) sufficiently large that \(t\ge s\) and all the smallness requirements on \(k/n\) and \(z\) hold. For sufficiently late periods the bracket in (357) then exceeds a fixed positive multiple of \(\tau\), increasing \(\tau_0\) for the additive constant. This proves (345) in this range.

For completeness suppose \(n e^{-\gamma_2\tau}<1,\ \tau\le P/2\). If \(G_P(\tau)\ge1\) there is nothing to prove. Otherwise
\[
           1>G_P(\tau)=F_P(\tau)-(\tau/P)F_P(P)\ \ge\ F_P(\tau)/2.
\]
Choose \(m<\delta<\gamma_2\) and \(d>0\) with \(d+\delta<\gamma_2\). By Theorem 10, \(\sum w_j D_j(\delta)\ge c n\) on the ordered tail. The population with \(\varepsilon_j>d\) weighs at most \(e^{2-(P-\tau)d}\) as in (81), with \(\varepsilon_j\) measured from the top. Since \(D_j\le n\), some slot with \(\varepsilon_j\le d\) must therefore have at least \(c n/2\) distinct available bins. These give at least that many excited slots of energy below \(d+\delta\) measured from the top. Hence
\[
          2G_P(\tau)\ge F_P(\tau)
                     \ge \log(1+(c n/2)e^{-\gamma_2\tau})
                     \ge c' n e^{-\gamma_2\tau}
\]
with a fixed \(c'>0\). This proves (345) throughout. Taking the indicated limits proves (346)–(347).

**ARGUED.** This solves the projection problem noted after (90). In particular a purported gapless component invisible in the pressure per spatial volume at all sufficiently low fixed temperatures would violate (345). The argument used real signed insertions, a pair of nearly opposite readings and a common square sum. It used neither independence of spatial cells in the Gibbs state nor the presence of stable one-particle states. It still allows ordinary gapless behavior \(D_P(\tau)\) of order \(P^3\) times an inverse power of \(\tau\) at \(\tau\ll P\). Excluding that behavior for the Wilson action remains a substantive physical requirement.


## Bounding the full squares for individual incoming states

**ARGUED.** There is a way around the loss of \(H^3\) in (323), even if the mesh is taken arbitrarily fine at a fixed period. In (353) the two copies are independent. Put them in the **same** time circle, diametrically opposite. This allows the same incoming state in the two copies at a cost paid by the time lengths. It creates a new obstruction. The two reflecting planes in (352) must now move together. The comparison below uses the cost of relative displacement on that same circle, the positivity of the coefficients of a polynomial, and many successive time derivatives. It gives powers on the native labels. The analytic estimate in this section does not use a spatial momentum restriction itself.

### Theorem 42. Larger powers and a power at every exact momentum

**PROVED under the hypotheses of Theorems 39 and 41.** Write \(n=P^3\). In the **same** finite-family comparison, for any fixed \(\epsilon>0\), take any of the following tests, with the stated set \(G\) of phases. All the constants, windows, \(q\)'s and the number of tests are fixed independently of the torus. Threshold numbers in a count can always be rounded up.

* In (172), marked interval, or (173), unmarked interval, require
\[
                       n_j\ \ge\ n^{q-\epsilon}                             \tag{358}
\]
  with the respective \(G\) unchanged, \(q\ge1\).
* In (333), **including \(H=h\)**, require
\[
 \boxed{\quad
     \min_{\substack{k\in(2\pi/P)\mathbb Z^3\\ |k|\le k_0}}
       \#\{i:E_i-E_j\in I,\ \mathbf p_i-\mathbf p_j=k\bmod 2\pi h\}
              \ \ge\ n^{q-2-\epsilon},\qquad
     G=\{\xi:(q m_\xi)^2+k_0^2<\beta^2\},\quad q\ge3 .
       \quad}                                                              \tag{359}
\]
  Here \(0\le k_0<\beta=\sup I\). One can retain any of the fixed-multiplicity \(q=2\) tests of (333) in the same family.

In formulas the lower bound is
\[
          \liminf_{u\downarrow0}\liminf_{P\ {\rm refined}}\liminf_{\rm mesh}
                \sum_{j:\text{all tests pass}} w_j
                        \ \ge\ \lambda\!\left(\bigcap G\right),              \tag{360}
\]
omitting the \(u\) limit for unmarked data alone. The electric restriction of Theorem 37 remains possible in (359) under its hypotheses. In particular if, on weight tending to one even cofinally, **some** momentum in the ball per incoming state has count \(O(P^d)\), then every character satisfies
\[
                   m_\xi\ge\sqrt{\beta^2-k_0^2}/q
                       \qquad \text{whenever } d<3(q-2).
\]
Use the earlier \(q=2\) result for a bounded count. For (358) the power in the sufficient condition after (173) becomes \(d<3q\). There is no lower bound on the weights of the individual incoming states, nor is their energy required to lie in a specified band.

### Opposite time planes in one torus

**PROVED.** Use the notation and seminorm of (348), in **one** copy. Take \(U\) as at (349), with normalized *centered* differences \(\partial_c=(T_a-T_{-a})/(2a)\), \(a=1/h\), for its individual derivatives. Let
\[
      W_j(t)=\partial_c^j U(t),\qquad
      \Theta:\ t\mapsto P/2-t,\qquad v_t=W_J(t)\,\Theta W_J(t).
\]
The \(j\) here is a derivative index, not a slot. As before the common derivative acts on the entire word. Time reflection acts on labels too. The plane \(P/4\) is a site plane by the divisibility at (84). We will show that for any small \(\delta>0\) one can fix a sufficiently large order \(J\ge1\), depending only on \(\delta\), so that
\[
       [1+z v_t]^n\le C,\qquad z=c_0 n^{-1/2-\delta},\quad c_0>0,             \tag{361}
\]
uniformly on bounded time ranges on the ordered tail. This holds for any fixed \(c_0\), with starting periods and meshes allowed to depend on it. Differences of order \(J\) at ordinary finite separations can be very expensive in the constant. Neither the starting scale nor this constant will be used to define a spectral test.

With \(S(z,t)=[1+zv_t]^n\), write
\[
        S(z,t)=\sum_{k=0}^n z^k a_k(t),\qquad a_0=1 .
\]
Each \(a_k\) is a sum over \(k\)-element subsets, each term a reflected square across \(P/4\). On the range \(|t|\le P/8\) it is a positive sum of real exponentials \(e^{\omega t}\) with \(\omega\) of either sign. To see this, place the product of the marked words of the subset in a fixed symmetric window around time 0, and write its reflected trace in time. The two empty gaps change by \(-2t,2t\), multiplying a squared entry by the corresponding powers of the ratio of transfer eigenvalues. This gives the representation for mesh shifts and defines it at intervening real times by the same absolutely convergent sum. A null space contributes zero by the open gaps. The sum is even by the definite reflection parity of the product at zero, or by reflecting the whole configuration through zero. We will only need the evenness at the center for a tangent estimate. By (348) and the separated prices used in (350),
\[
       a_k(0),\ a_k(\pm t_*)\le {n\choose k} C^k,
                 \qquad t_* = a\lfloor P/(8a)\rfloor.                       \tag{362}
\]
Indeed \([v_t]\le C\) for each of these positions, since the two groups have macroscopic separation. The price proof uses only their finitely many offsets modulo the small-cell grid. It applies to time separations increasing with \(P\).

We record two bounds on this positive sum. At \(z=c_0 n^{-1/2-\delta}\), use the probability on \(k,\omega\) given by the weighted terms at \(t=0\), normalized by \(S(z,0)\). For any fixed \(A>0\),
\[
 \begin{split}
      \frac{\partial_t^2 S(z,0)}{S(z,0)}
         &\le C_A \frac{\log^2 n}{P^2}\,\mathbb E k^2 + O(n^{-A}),\\
      \mathbb E k^2
         &\le C n^{1/2}\mathbb E k+O(n^{-A}).                               \tag{363}
 \end{split}
\]
For the first, retain \(|\omega|\le C_A k\log n/P\) at \(k\ge1\). Use (362) at the two outer times for the rest, where the cost of moving back to zero is at most \(e^{-t_*|\omega|}\). Half this exponent absorbs any fixed power of \(\omega\), the other half makes the sum over \(k\) smaller than \(n^{-A}\) by increasing \(C_A\). The term \(k=0\) is constant. This proof works also for two mesh steps of differentiation, with an \(o_{\rm mesh}(1)\) error at fixed \(P\) by the same outer-time bound on fourth derivatives. For the second use \(k\le n^{1/2}\), then sum the tail with \(\binom nk(Cz)^k\le (e C n z/k)^k\) and \(S(z,0)\ge1\). Likewise, uniformly for bounded \(t\),
\[
                        S(z,t)\le S(2z,0)+O(n^{-A}) .                        \tag{364}
\]
Indeed the retained exponentials have size at most \(2^k\) there for large \(P\), while the discarded sum is still negligible. All expectations in (363) concern the one polynomial and its nonnegative spectral weights.

Put \(\Phi=1+z v_0,\ \Lambda=[\Phi]\ge1\), and define on one-cell tests
\[
   \mathcal L(F)=\Lambda^{1-n}\mathbb E_{\rm Wilson}
                    \!\left[F\,\prod_{x\ne 0}\Phi_x\right],
       \qquad K(A,B)=\mathcal L(A\,\Theta B).
\]
Here \(A,B\) have bounded time support around zero. By (348), \(|\mathcal L(F)|\le [F]\). The real symmetric form \(K\) is positive semidefinite by time reflection positivity across \(P/4\), after expanding the other factors as reflected pairs with nonnegative coefficients. In particular
\[
 \begin{split}
    K_j&=K(W_j(0),W_j(0))\in[0,C_j],\qquad X=K_J,\\
    \mathcal L(1)&=\Lambda-zX,\qquad
    X=\frac{\Lambda}{n z}\mathbb E k .                                      \tag{365}
 \end{split}
\]
The bound uses the separated prices, and the last equality follows by differentiating \(S(z,0)\) in \(z\). All the cells give equal contributions, by spatial reflection in successive faces. We have \(\Lambda\le1+Cz\) as well.


### Controlling opposite changes of time by common changes

**PROVED.** Suppose \(X\ge n^{-1/2}\). For \(1\le j\le J+1\) consider
\[
                  f_j(t)=K(W_{j-1}(t),W_j(-t)).
\]
This translates both groups of the underlying test in the **same** direction, to \(t,P/2+t\). That test has odd total parity about the pair of planes through those two positions. Thus for any fixed \(0<\eta<1\), real \(y\) of sufficiently small modulus, and bounded \(t\) on the mesh,
\[
        [1+y W_{j-1}(t)\,\Theta W_j(-t)]
                                  \le 1+C_\eta |y|^{2-\eta}.                \tag{366}
\]
To justify the use of (351)–(352) here, at the first plane take interpolation nodes on its positive side, at the second plane on its **negative** side. They lie in the same open half of this time circle with margins. Reflection about the first plane is also reflection about the other. The centered derivatives have the required signs at the centers, and give the same (350) error since each differs from the forward version by \(O(a)\) in all separated products in use. For the term quadratic in \(y\), the two groups at each end are at distance at least the node spacing from their reflected partners. The two ends stay macroscopically far apart. Part 2 before (349) applies, with a power of the inverse spacing independent of the accuracy order. This proves the estimate at (352) here. Choose the spacing a sufficiently small fixed positive power of \(|y|\), then the accuracy order large as at (349), and take the fine-mesh tail. In particular this proof does **not** translate the two reflection planes independently.

Apply \(\mathcal L\) using both signs and \(\mathcal L(1)\ge1-zX\). With \(y=n^{-1/2-\delta/2}\),
\[
                    |f_j(t)|\le C_\eta y^{1-\eta}+zX/y
                                     \le C X n^{-\delta/4}                  \tag{367}
\]
by taking \(\eta\) small depending on \(\delta\). We use \(0<\delta<1/4\) throughout, which suffices. Estimate its first derivative at zero by (350), at step comparable to \(n^{-\delta/16}\) with order so large that the error is at most \(n^{-1/2-\delta/4}+o_{\rm mesh}(1)\). More explicitly, \(\mathcal L\) is fixed for all the shifts, so the high differences used in that estimate are bounded by (348) and the separated product prices, with the second group shifted along with the first. The differentiated expression differs from \(K_j-K(W_{j-1}(0),W_{j+1}(0))\) by \(O(a)\) by the product rule, since the minus sign in the second time argument differentiates with that sign. Consequently
\[
             |K_j-K(W_{j-1}(0),W_{j+1}(0))|
                                  \le C X n^{-\delta/8}.                    \tag{368}
\]
All orders are fixed when taking \(P\) large. The \(o_{\rm mesh}(1)\)'s can be absorbed in the displayed bounds uniformly for \(X\ge n^{-1/2}\) by sufficiently fine meshes at each \(P\).

Next the two groups move in **opposite** directions. By the supporting inequality for \(\mathcal L\),
\[
     \mathcal L(1)+zK(W_J(t),W_J(t))\le S(z,t)^{1/n},
\]
with equality at zero. Take symmetric second differences at zero. By (350)'s product rule and (362)'s fixed-\(P\) derivative bounds this gives
\[
   2z \{K_{J+1}+K(W_{J+2}(0),W_J(0))\}
            \ \le\ \frac{\Lambda}{n}
                     \frac{\partial_t^2 S(z,0)}{S(z,0)}+o_{\rm mesh}(1).    \tag{369}
\]
In detail the symmetric second difference with step \(a\) of the product contains two first derivatives and the two second-derivative terms. The centered first derivatives can replace the two one-sided ones with \(O(a)\) error by part 1 after (348), and likewise \(\partial_c^2\) replaces the ordinary symmetric second difference by bounding the third differences. The concave \(n\)-th root is bounded above by its tangent at \(S(z,0)>0\). Thus no differentiation of a lattice inequality at nonmesh arguments is needed.

By (363), (365) and \(P=n^{1/3}\), the right side of (369) is bounded by
\[
                C z X n^{-1/6}\log^2 n + O(n^{-A})+o_{\rm mesh}(1).
\]
Use (368) at \(j=J+1\) in the left side. Choosing \(A\) large, there is a number \(\rho>0\) depending on \(\delta\) alone such that for sufficiently large periods and fine meshes
\[
       K_{J+1}\le n^{-\rho}X,\qquad
       K_j\le \sqrt{K_{j-1}K_{j+1}}+n^{-\rho} X \quad(1\le j\le J).          \tag{370}
\]
For example take \(\rho=\delta/32\). The second assertion is (368) and positivity of \(K\). With \(J\) fixed and \(n\) large these force \(K_{J-l}\ge n^{\rho l/2} X\) successively for \(1\le l\le J\). Indeed the first ratio \(K_J/K_{J+1}\) is at least \(n^\rho\). Each downward step multiplies the preceding lower bound for the ratio by at worst \((1-n^{-\rho})^2\) as long as \(K_j\ge X\). If a denominator vanishes the preceding inequality is already impossible. The product of these losses over the fixed number of steps tends to one.

Take \(J>1/\rho\). The resulting lower bound for \(K_0\) diverges under our supposition on \(X\), contradicting (365). Hence \(X<n^{-1/2}\). Since \(\mathcal L(1)\le1\), it follows that
\[
                   1\le S(z,0)\le \exp(c_0 n^{-\delta}) .
\]
Use this also at \(2z\) and apply (364). This proves (361). The comparison at order two in (369) is essential to this argument. Just the first-order displacement cost \(1/P\) against a fixed price would be too large compared with \(n^{-1/2}\).


### A square bound without a price for the number of incoming labels

**PROVED.** Take \(q\) moving positions in the separated boxes of (175), conditionally independent given their box assignments. At each position place a \(W_J\) as above in the open unit cell, at time 2. The base words and spatial offsets in those cells can differ. Allow fixed integer translates of each moving group, as in expanding differences (129), with the boxes translated accordingly. Optionally keep a further central position in its own box, fixed in the following average, with a fixed product of jets at distinct spatial points in its cell, at time 2, or the empty word. All these insertions on the positive time side go into a slab \(V_X\) of fixed integer width \(b\) with margins. Here \(X\) denotes the tuple of the \(q\) moving positions. Denote its copy with independent choices in the **same** boxes by \(Y\).

For each initial slot define the positive operator on output vectors
\[
       M_j=\mathbb E_X\, r_j^{-2b}(V_X e_j)(V_X e_j)^* .
\]
We claim, uniformly in the central position and assignments, that
\[
 \begin{split}
     \sum_j w_j\operatorname{Tr} M_j^2
       &=\mathbb E_{X,Y}\sum_j r_j^{P-4b}|(V_X^* V_Y)_{jj}|^2\\
       &\le\mathbb E_{X,Y}\sum_{j,l} r_j^{P/2-2b}r_l^{P/2-2b}
                                      |(V_X^* V_Y)_{jl}|^2\\
       &\le C n^{-q+2q\delta}.                                             \tag{371}
 \end{split}
\]
The first equality is the rank-one product formula. The first inequality just adds the off-diagonal squares. The middle expression is a **single** torus integral averaged over \(X,Y\), with the group \(V_X^*V_Y\) around zero, and its reflection across \(P/4\). In particular the negative-time mark of \(X\) near zero is repeated at \(P/2+2\), the positive-time mark of \(Y\) at \(P/2-2\). This assignment uses the adjoint of the whole slab. The signs and spatial positions are exactly those of the reflected pairs in (361), also for the time-reflected base at \(-2\).

To prove the last inequality, at every eligible spatial cell use the product
\[
             (1+z v_{-2}^{\, -})(1+z v_{2}^{\, +}),\qquad
                       z=n^{-1/2-\delta},
\]
where the superscripts indicate the time-reflected and direct choices. Use the actual spatial orientation and offsets of the desired translates there, pulling them back to the first cell by the spatial copying rule when taking the seminorm. This only requires a fixed finite list of profiles. At the central cell use the fixed two groups and their opposite partners. Elsewhere use 1. Expand the full integral. **Every coefficient is nonnegative**, by reflection through \(P/4\), since it is a sum of terms \(F\Theta F\) with real \(F\) inside that half-circle. For \(F\) here one can take arbitrary chosen subsets on the two sides of zero, together with the fixed central factor. Thus the required sum over \(X,Y\) times \(z^{2q}\) is bounded above by this integral. Fixed shifts keep the different boxes disjoint for large periods. A simultaneous choice \(X_i=Y_i\) is included by the mixed term in that cell.

By (361) at \(2z\), the bound for the sum of the constant and linear terms in each cell is \(1+O(1/n)\) in the seminorm, by averaging the two separate tests including their constants. The mixed term costs \(C z^2\) by the fixed positive time separations. The central cell has fixed bounded price by the same argument. By (348) the integral is bounded by a constant. There are at least \(c n^{2q}\) equally likely pairs. Dividing proves (371). The argument also works for boxes scaled to the first eighth as in (316). The constants can depend on the number of boxes, which is fixed first.

Consequently for **any** projections \(\Pi_j\) of ranks at most \(d\), allowed to depend on the central placement, the whole spectrum and the initial slot but fixed before the moving positions,
\[
       \mathbb E_X\sum_j w_j r_j^{-2b}\|\Pi_j V_X e_j\|^2
                               \le C\sqrt{d\, n^{-q+2q\delta}}.              \tag{372}
\]
Indeed apply Hilbert–Schmidt Cauchy–Schwarz, then weighted Cauchy–Schwarz with \(\sum w_j=1\). Selection weights at most one are harmless and the projection can be set to zero on unselected slots. This last bound survives finite linear combinations of the above tests by the triangle inequality for the square root of the left side. In particular it survives the expansions of arbitrary fixed **whole-word** spatial differences. There is no sum over bins of initial momenta. The positions in (371) need independence only within a fixed assignment. We can now average (372) over the random assignment and central location.


### Keeping the positive limiting tests

**PROVED.** We justify the restriction to those special insertions. For the central word in (181) it suffices to use linear combinations of equal-time products of jets at time 2 in the unit cell, including the empty product. For the moving words one can in addition demand the common time derivative of order \(J\) as in (361). For (181) this applies to the sections made with positive-energy cutoffs supported strictly away from zero. Here are details for uniform approximation, since density in one character by itself would not justify the comparison of selected laws.

Use the supremum norm of sections over the characters and its closed subspace spanned by the allowed sections. The vector analyticity proof at (105) holds in the supremum norm. In fact on a neighborhood of each fixed separated configuration the two-slot Cauchy estimates in that proof are uniform by (95) on the fixed tilted configurations, as in (354). Positive common translation derivatives of any fixed order have the same analyticity by differentiating the series. Thus the closed span of the jets with common derivative \(J\) contains **that derivative of every separated positive-time point word**. To see this, take distinct spatial positions in the cell and vary all the times by the Taylor series at common time 2. Every coefficient belongs to the span by the allowed individual jets. Continue through the connected time domain at those positions, then with strict time order through all spatial positions. Extend by continuity to the remaining separated points. One may equivalently apply a continuous functional vanishing on the span and the identity principle. Decomposing real labels into time parity types is legitimate both here and on the lattice by the argument at (354). This proves the stated central assertion by \(J=0\) and the section approximation in (130).

For a positive-energy cutoff \(\psi\) continuous and supported in a compact subinterval of \((0,\infty)\), write on any fixed word section \(v\)
\[
             \psi(H)v=\big[\psi(H)(-H)^{-J}\big]\,(-H)^Jv ,
\]
with the bracket set to zero at the vacuum. Approximate its scalar function uniformly by polynomials in \(e^{-H}\). Each power translates the differentiated word to a later time, so belongs to the closed span just obtained. The comparison is uniform since \(\|H^J v\|\) is uniformly bounded for that word. Approximation before applying \(\psi\) therefore works on the whole section closure. In particular one can first take the scalar localizations and norm normalizations in (165) or (181), which lie in that closure by (54), then apply a cutoff equal to one on the chosen energy support. For the remote factor choose that support strictly inside \((0,\infty)\) around \(h_0>0\). The operator (129) commutes with the cutoff and can be applied after approximating the preimage. In the unmarked test with no central word the same argument applies to all \(q\) words. For (321), at a single character, any open positive part of the joint support is likewise detected by one of the allowed jets, since one may first apply such an energy cutoff and the fixed spatial differences do not vanish on the chosen open balls. Thus the density and the finite-cover argument there still work, also jointly in the compact momentum variable.

For clarity about the lattice limits, all uses of (175)–(178), (317), (334) and (168) with the new tests are at **fixed** arity before any continuum approximation. At fixed separation, common and individual centered time differences expand into sums of products of normalized hops at separate spatial points with a bounded number of small shifts, by the product rule. The prices from `Run.financed` used after (348) therefore apply in any axial direction for (84), also after an axial reflection. The proof of (84) can be used with any fixed margins by choosing the grid offset as after (318). In particular the disc bound (320) still holds when retaining the separate high-order spatial differences of the entire product. The ordering of transfers in that bound uses only the positions of the whole local groups. For limits on compact sets of displacements, replace the fixed-order normalized temporal derivatives by fixed-width differences with arbitrarily small error, as in (350) and (354), using the product bounds at fixed separation. Alternatively the normalized next differences in every coordinate give the required uniform translation continuity by telescoping. In the selected readings these replacements follow by Cauchy–Schwarz against the unselected reflected readings, with the reflection separated by the padding. The traces arising in (175) have those margins as well, by taking the fixed auxiliary padding large. In (335) and the powers of (175) the words of the different copies are separated by the time or axial margins, and the points in each single jet product are separated in space. These are the only configurations needed to control the tails. The moving anchors within each tuple stay macroscopically separated. Thus it is legitimate to use the new fixed tests both for limit identification and for the uniform bounds, without inferring a growing-arity limit from point convergence.

For (358), use (372) in place of (179), selecting the failures and setting \(d\le n^{q-\epsilon}\). The bound tends to zero for \(2q\delta<\epsilon\). For a marked test use, for example, \(\Pi_{l(j)}\) from (167), with \(l(j)\) the initial energy bin. Its rank has this bound by (162). The approximation and relative error argument in (181)–(182) therefore gives the zero required there, letting the section approximation improve after taking limits. For (359) choose a bad \(k_j\) separately on each selected slot, and let \(\Pi_j\) project to precisely its outputs in \(I\) at this transfer. Take \(d\le n^{q-2-\epsilon}\). Even after multiplying (372) by the full \(n\) in (316) the bound still tends to zero with the same choice of \(\delta\). The compact filters in (321) are bounded by one. Apply (334) and the proof of (333) with those \(k_j\)'s. When using the electric restriction the slab has the corresponding selection rule, so these are all the entries needed. The native projection is counted also by every quotient label. Finally assign each failure to the first failed test, take common subsequences, and apply (178) and the finite covers to the disjoint selections as in (182), using (333) as before for \(q=2\). The total selected marginal is dominated by \(\lambda\). This gives (360), as claimed.

**ARGUED.** Formula (371) answers a different question from an ordinary count of energy levels above the torus ground state. It estimates the sum of the squares **before mixing the columns**. In particular, an arbitrarily diffuse beginning of the transfer list is no longer by itself an obstacle to a power in (359). There is still a loss of two powers of the spatial volume in (359) because the exact projector costs \(n\) in a first moment and the estimate uses a square root. A direct upper bound on the multiplicities for the actual Wilson action is missing.


## Recovering the missing spatial volume at a prescribed momentum

**ARGUED.** That loss can be halved. Compare the **relative translation** used in the projector with a second, common translation that has no effect at all on a diagonal element. In each coordinate, a short common translation can be charged to the square bound in that dimension alone. A long one consumes freedom in the two lists of positions unless a special matching occurs. In the latter case the relative translation itself is constrained, and using this constraint before Cauchy–Schwarz gives the missing volume. This is the closest use here of the device in E of obtaining a further gain by distinguishing the actual coincidences among several constraints.

### Theorem 43. A full relative volume per free spatial position

**PROVED under the same hypotheses.** In (360) one can use
\[
 \boxed{\quad
     \min_{\substack{k\in(2\pi/P)\mathbb Z^3\\ |k|\le k_0}}
       \#\{i:E_i-E_j\in I,\ \mathbf p_i-\mathbf p_j=k\bmod 2\pi h\}
              \ \ge\ n^{q-1-\epsilon},\qquad
     G=\{\xi:(q m_\xi)^2+k_0^2<\beta^2\},\quad q\ge2 .
       \quad}                                                              \tag{373}
\]
Here \(\epsilon>0\) is arbitrary. In particular at exactly zero transfer, a count \(O(P^d)\) cofinally on weight tending to one forces a common gap at least \(\beta/q\) whenever \(d<3(q-1)\). In this statement a count up to \(P^{3-\eta}\) for **any** \(\eta>0\) gives the bound \(\beta/2\), for instance. The analogous implication for a set of positive thermal weight gives the same lower bound on phase measure as in (174). Fixed electric labels in the setting of (34) are again allowed. The exponent \(q-1\) is what one gets by giving \(q\) spatial positions independent volume, then fixing a total momentum. No claim that these are \(q\)-particle states is involved.

**PROVED, reduction.** Use the tests of (316) with the jets of (361) at time 2, and use a difference of large order \(p\) in *each* spatial direction, in steps of one physical unit, on each moving word. Single such choices at each place suffice for the strict positivity argument of (321). Make the original jets inside a small common open subcube strictly within the unit cell. This leaves the density proof after (372) unchanged. Work conditional on a permutation of the \(q\) boxes in the first eighth. Write \(\Pi_j(k_j)\) for projection onto the entire spatial transfer \(k_j\) from the initial momentum \(\mathbf p_j\). The \(k_j\)'s can be chosen arbitrarily before the positions, separately on the different slots. For \(M_j\) as in (371), we will prove for any small \(\eta>0\), by choosing \(J,p\) sufficiently large and fixed,
\[
      \sum_j w_j\operatorname{Tr}
             \big(\Pi_j(k_j) M_j \Pi_j(k_j)\big)^2
                             \le C_\eta n^{-q-1+\eta}.                      \tag{374}
\]
Here and below this trace is the trace of the square. Given (374), for a failing slot project within \(\Pi_j(k_j)\) to the outputs in \(I\), for its chosen bad \(k_j\). As in (372), the upper bound on the mass in (316) with \(0\le\varphi\le1\) supported in \(I\) is
\[
                  C_\eta n\sqrt{n^{q-1-\epsilon} n^{-q-1+\eta}}
                              \longrightarrow0\qquad(\eta<\epsilon).
\]
Apply (334) and the last argument of Theorem 42. This gives (373).

### Two translations and three kinds of coordinate

**PROVED.** Let \(X,Y\) be independent choices in the same \(q\) boxes, and let \(u\) be uniform on the full group of mesh shifts. Write
\[
       D_{u,XY}=V_X^*\tau_u V_Y,\qquad
       g(u,X,Y)=\sum_j r_j^{P-4b}|(D_{u,XY})_{jj}|^2 .
\]
The Fourier formula at (318), now for each matrix element with \(X,Y\) possibly different, and the triangle inequality in the weighted square norm over \(j\), bound the left side of (374) by
\[
                  \mathbb E_{X,Y}\big(\mathbb E_u\sqrt{g(u,X,Y)}\big)^2 .   \tag{375}
\]
In fact each trace of the square is the average of the squared modulus of the entry of \(V_X^*\Pi_j(k_j)V_Y\), times \(r_j^{-4b}\). On that entry the multiplier of \(D_{u,XY}\) has modulus one, even with \(k_j\) chosen separately.

For a second, *common* translation \(w\) use uniform **integer** shifts modulo \(P\) in all three coordinates. Drop the subscripts of \(D\) temporarily and write
\[
    B=R^{P/4-b} D R^{P/4-b},\qquad
    F(w)=\operatorname{Tr}(B^*\tau_w B).
\]
Averaging \(B\) over \(w\) preserves its diagonal and is an orthogonal projection in Hilbert–Schmidt norm. It follows that
\[
             g\le \mathbb E_w F(w)\le \mathbb E_w|F(w)|,\qquad
                         |F(w)|\le F(0).                                   \tag{376}
\]
Upon expanding the trace, \(F(w)\) is a four-group reading with the time placements of (371), and the two groups near the opposite time translated in space by \(w\). Its \(4q\) spatial anchors are
\[
                       X,\quad Y+u,\quad X+w,\quad Y+u+w .
\]
Each anchor stands for one of the differenced words. In each coordinate project these positions to the circle and retain multiplicities. As in (320), with \(D_*\) the largest of the nearest-other-point distances over all these projections,
\[
                          |F(w)|\le C_p(1+D_*)^{-p}.                         \tag{377}
\]
This uses the differences **before expansion** at a projected position that is isolated. The two groups on each side have fixed time separation, the opposite groups are far apart in time, and each original list has the prescribed separations within it. Thus the same fixed prices apply as for (320), also at \(w=0\). We will also use (376)'s alternative bound \(F(0)\) after **expanding** those differences, but only in the coordinates where (377) no longer gives enough information.

Choose \(D_0=P^\nu\), \(0<\nu<1\) small, and later choose \(p\) large. On \(D_*>D_0\) the bound (377) alone costs \(O(P^{-p\nu})\) in (375). We can treat a finite splitting of the nonnegative bound inside its square root separately, by \((\sum_{i=1}^r a_i)^2\le r\sum a_i^2\).

In each spatial coordinate separately on \(D_*\le D_0\), write \(A_1,\ldots,A_{2q}\) for the anchors of \(X,Y+u\) in that coordinate, without their common translates. All distances are circle distances. The following three cases suffice.


1. **Short.** \(|w|\le D_0\) in this coordinate. Keep only this event, of probability \(O(D_0/P)\), and keep the anchors in this coordinate free.
2. **Matched.** \(|w|>D_0\), and the \(2q\) anchors can be paired within \(D_0\) without using any shift by \(w\). For fixed \(u\) this costs \(O((D_0/P)^q)\) in the anchors. Conversely for fixed anchors of \(X,Y\), the allowed \(u\)'s in this coordinate have probability \(O(D_0/P)\). Indeed all pairs must be cross pairs by the separation of the \(q\) boxes. Even one such match restricts \(u\) to at most \(q^2\) intervals of length \(2D_0\).
3. **Remaining long.** The probability in \(w,X,Y\) conditional on \(u\) is \(O((D_0/P)^{q+1})\), as shown next.

In case 3, on the \(2q\) anchors put an edge when two anchors or their translates by \(w\) come within \(D_0\) of one another. Every point has a neighbor but no anchor can use its own translate, so there are no isolated vertices. When a spanning forest has at least \(q+1\) edges, each costs \(O(D_0/P)\) for fixed \(w,u\), by summing from the leaves and using the \(O(1/P)\) point probabilities of the independent integer anchors. Indeed an edge restricts their difference to intervals about \(0,\pm w\), at most three intervals. Take the finite union over forests. Otherwise all components are pairs. For each pair both points at each of its two anchors have a neighbor across it. As at (336), a matching of those two points to the other two exists. If all pairs allow aligned matches this is case 2. Any swapped match forces \(|2w|\le 2D_0\). This restricts the integer shift to \(O(D_0/P)\) of its choices. The \(q\) edges still cost \(O((D_0/P)^q)\) given the shift. This proves the bound in case 3. All costs for the mesh translation use probability, so that even the finest grid produces no extra factor. The spatial coordinates are independent here conditional on the box assignment.

### Paying for just the short coordinates

**PROVED.** Suppose \(d\ge1\) coordinates are short. With all the **other coordinates** fixed arbitrarily, and at fixed \(u,w\), we have
\[
         \mathbb E_{X,Y\ \text{in short coordinates}} F(0)
                                  \ \le\ C (P^d)^{-q+2q\delta}.             \tag{378}
\]
This is a lower-dimensional use of the **middle** expression in (371). We supply the details because a bound averaged over all coordinates there would not multiply by the probabilities just found.

Replicate only over the \(P^d\) unit cells of the short coordinates. A cell includes the whole torus of the remaining spatial directions and of time. Formula (348) follows by just those \(d\) reflection arguments. Each of the profiles used at a cell still has fixed prices. In each other coordinate it has finitely many offsets mod the small-cell width, independently of the repeated positions, and the small reference cell of the original jet is translated rigidly in those coordinates. A fixed number of distinct groups in the same spatial test cell is used only at fixed positive or macroscopic separations in time. In particular the small-node estimate before (351) still has an exponent independent of interpolation order. In (361)–(370) put \(P^d\) in place of \(n\). The time lengths and the cost \((\log n/P)^2\) in (363) are unchanged in form, and \(n^{1/2}/P^2\le n^{-1/6}\) remains true. The proof thus works for every nonempty choice of coordinates, with uniform constants in the other, possibly moving, positions.

In \(F(0)\) we compare the group \(V_X\) with \(\tau_u V_Y\) on that same torus. Expand all the spatial differences inside \(D\) and bound the squared Hilbert–Schmidt norm of the sum by a constant times the sum of the squares. The fixed integer shifts of whole words preserve their fractional offsets. For each such term choose the origins of the short unit grids so that the small common subcube of the original words **and** its translate by \(u\) in each coordinate stay inside cells with fixed margins. This is possible by making the original subcube of side less than \(1/8\), excluding the two short arcs plus a fixed small margin, and using mesh rounding. Each eligible cell then has at most one possible \(X\) profile and one possible \(Y\) profile, because within each individual family the boxes are separated in every short coordinate. The fractionally translated profiles can cross the *old* faces without any effect. In a common cell even profiles of different shapes, and at completely different transverse positions, can be used at the opposite time offsets \(-2,2\). The mixed term in the proof of (371) uses only their time separation. The lower-dimensional version of (361) applies to each linear term, uniformly in its offset by the foregoing price proof. Choose \(z=(P^d)^{-1/2-\delta}\) and retain in the expansion just one choice per box on each side as there. The normalization now has at least \(c(P^d)^{2q}\) choices for the pair of lists. This gives (378). For \(d=0\) simply use the fixed bound for \(F(0)\) from (377).

**PROVED, combining the estimates.** Fix the three types for the three coordinates, with \(d\) short, \(e\) matched and \(f\) remaining long. In (375) with this part of (376)'s bound, first apply Cauchy–Schwarz in \(u\) at **fixed \(X,Y\)**. The support restriction of the matched coordinates contributes a factor \(C(D_0/P)^e\) outside the resulting mean of \(|F(w)|\). In this mean replace \(|F(w)|\) by \(F(0)\). Keep the events defining the long coordinates and drop everything except the short restrictions on \(w\) in the short coordinates. Use (378) on the free short coordinates. On averaging the others at fixed \(u\) we now get the product bound
\[
    C (D_0/P)^e
       (D_0/P)^{d+qe+(q+1)f}
                    P^{-dq+2dq\delta}
             \ \le\ C P^{-3(q+1)+3(q+1)\nu+6q\delta}.                      \tag{379}
\]
The exponent uses \(d+e+f=3\). Choose \((q+1)\nu+2q\delta<\eta\), then \(p\nu>3(q+1)\) as well as \(p>12\). The high integer difference powers preserve the target nonvanishing in (321). Summing the fixed number of cases proves (374) and hence (373).

**ARGUED.** The two ways to pay for a coincidence are important here. Bounding (375) by a single Cauchy–Schwarz estimate before distinguishing the matched coordinates would forfeit the factor \((D_0/P)^e\). Paying for the short directions by a full three-dimensional average would forfeit conditional costs on the remaining long ones. Even with (373) I have no proof of an upper count of this kind for any interval of the target transfer.


## Removing both constant multiplicity and the ground energy from the pressure test

**ARGUED.** A constant factor per connected torus can prevent (306) even in a theory with a gap. It can also dominate (346) if the number of almost degenerate states grows rapidly. A useful target is the curvature of the **same** log integral in the time side. The right difference kills both a constant and a linear term. A first reason this might fail is that the two starting slots in the square argument of (356) are unrestricted. The single-torus estimate in (371) contains precisely the replacement needed. We also have to make that estimate work over a range of densities, including positive fixed densities. We give the proof since a rank bound for each fixed number of insertions would not justify this step.

### Theorem 44. Three boxes, including arbitrarily close time lengths

**PROVED under the hypotheses of Theorem 41.** Fix the same witness, refinement and coupling at each cutoff, and the **same spatial cube** of physical side \(P\). At mesh-aligned \(x\) write \(Z_x\) for the unnormalized integral with time side \(x\) in physical units. For other \(x\) use transfer powers as at (345). Define
\[
 \begin{split}
       C_P(\tau)&=\log \frac{Z_{\tau}Z_{2P-\tau}}{Z_P^2}
        =G_P(\tau)+G_P(2P-\tau),\\
       m&=\inf_{\xi}m_\xi,\qquad n=P^3 .
 \end{split}
\]
For every fixed \(\gamma>m\) there exist \(c_\gamma>0,\ \tau_0>0\) such that on the ordered tail
\[
      \boxed{\quad
          C_P(\tau)\ \ge\ c_\gamma \min(1,(P-\tau)^2)\,n e^{-\gamma\tau}
                          \qquad (\tau_0\le\tau\le P).
          \quad}                                                           \tag{380}
\]
At \(\tau=P\) the lower bound for \(C_P/(P-\tau)^2\) holds by continuation, so in particular
\[
            \operatorname{Var}_{w}(\log r_j)\ge c_\gamma n e^{-\gamma P}.
                                                                            \tag{381}
\]
The variance is that of the transfer energies under the \(P\)-thermal weights and is insensitive to a common normalization. Use of real powers in this statement is dispensable. For example \(P-\tau\) can be a single **mesh** step, with the price its physical square.

**PROVED, implications.** A cofinal upper bound \(C_P(c\log P)\le P^{3-\sigma+o(1)}\) implies \(m_\xi\ge\sigma/c\) as before. One may replace \(D_P\) by \(C_P\) in (347). A bound \(C_P(P-u)\le u^2 e^{-\delta P+o(P)}\) at **any** \(0<u\le1\), including a varying \(u\) on the joint tail used, gives \(m_\xi\ge\delta\) for all phases. The time-shift test is exact even with large pressure terms of both signs. It uses unmarked integrals at one coupling and requires no separate control on the top of a transfer or on a vacuum sector. It is weaker as an upper-bound hypothesis than its counterparts with \(G_P(\tau), F_P(\tau)\) or \(D_P(\tau)\) because \(G_P(2P-\tau)\le0\) for \(\tau\le P\). For example an arbitrary multiplicative factor in \(Z_x\) independent of \(x\), even if it varies with \(P\), cancels exactly. So does multiplication by \(e^{a_P x}\). The pressure comparison with three boxes in `library/gap-seed-shape.md` 178 instead uses lengths \(a,2a,3a\) with coefficients \(1,1,-1\), and retains a constant multiplicity term.

### A uniform version of the one-torus generating estimate

**PROVED.** Keep the spatial and field definitions before (361). We first strengthen its conclusion. For any small \(0<\eta<1/4\), with a sufficiently large fixed common time derivative order \(J\), for each \(z\) in the following range and bounded mesh translations \(t\),
\[
              [1+z v_t]\le1+C_\eta z^{2-\eta},
                              \qquad n^{-1}\le z\le z_0.                    \tag{382}
\]
A small enough constant \(z_0>0\) is allowed. For application one only needs a finite list of \(z\)'s at each \(P\), which can be taken together. We give the uniform estimates. The frequency argument used in (363)–(364) gives, for \(|t|\le t_0\) fixed and any \(A>0\),
\[
               S(z,t)\le S(e^\Delta z,0)+O(n^{-A}),
                     \qquad \Delta=C_{A,t_0}(\log n)/P .                    \tag{383}
\]
Indeed on the retained frequencies \(|\omega t|\le k\Delta\), and the outer-time estimate (362) handles the rest, uniformly even for \(0\le z\le1\).

Write \(\mu(z)=\mathbb E k=\partial_{\log z}\log S(z,0)\). It increases weakly by the variance formula. We claim \(\mu(z)\le n z^{2-\eta}\) for all sufficiently small \(z\) in the range, with starting period and mesh chosen as above. Suppose the reverse strict inequality. Then \(\mu(z)\ge n^{-1}\). There is \(z'\in[z,2z]\) such that \(\mu(e^\Delta z')\le 2\mu(z')\), with \(\Delta\) in (383) for \(t_0\ge1\) and \(A\) large. Otherwise doubling at each step of log length \(\Delta\) would exceed \(n\) in \(O(\log n)\) such steps, of total length \(o(1)\). At \(z'\) take the supporting functional of (365). Thus
\[
      X=K_J\ge c z^{1-\eta},\qquad
      K(W_J(t),W_J(t))\le X+C X\Delta \quad (|t|\le1).                     \tag{384}
\]
For the upper bound apply (383) and the supporting inequality before (369). The log of the ratio of the two roots at zero, at \(e^\Delta z'\) and \(z'\), is at most \(2\Delta\mu(z')/n\). The \(O(n^{-A})\) error is absorbed since \(z\ge n^{-1}\). Use (365) for \(X\). No estimate of the curvature by the **uncentered** second moment of a number of order \(n\) is needed here.

Here are full details of a higher-order form of the argument at (368). Write \(K_{r,s}=K(W_r(0),W_s(0))\). For any fixed finite range of the indices,
\[
         |K_{r,s}-K_{r-1,s+1}|\le C X z^{\eta/8}
                       \quad(r\ge1,\ s\ge0,\ r+s\ {\rm even}).             \tag{385}
\]
Apply (366) to \(W_{r-1}(t)\Theta W_s(-t)\), whose parity is odd. Use \(y=z^{1-\eta/2}\) and take the power loss in (366) less than \(\eta/8\). By \(\mathcal L(1)\ge1-z'X\) and (384), the absolute value of the resulting \(K\) entry is at most \(C X z^{\eta/4}\), as in (367). Differentiate at zero by (350) at step comparable to \(v=z^{\eta/16}\) with sufficiently high fixed accuracy that the error is at most \(O(z^2)+o_{\rm mesh}(1)\). This gives (385), using a further small power of slack for the mesh rounding. The constants depend on the finite range of indices. The steps in the interpolation proofs of (350), (366) and here are bounded from zero by positive powers of \(1/n\) at fixed \(P\), up to constants. Thus the mesh errors can be made uniform for these choices, or one can use a finite list of \(z\)'s with the finite doubling grids just used.

For \(h(t)=K(W_J(t),W_J(t))\), the formal even derivative of order \(2l\) at zero computed by the product rule is
\[
              \sum_{i=0}^{2l}\binom{2l}{i}K_{J+i,J+2l-i}
                         =4^l K_{J+l}+O_l(X z^{\eta/8}).
\]
Indeed move the two indices to their common midpoint by (385) and symmetry. In particular every leading term is nonnegative. The Taylor formula using these coefficients to any fixed order has the indicated next-power remainder and \(o_{\rm mesh}(1)\) by the binomial proof of (350), applied to both entries of \(K\) together. Apply it at \(\pm v\) after rounding \(v\) to the mesh. Retain the second order lower bound, use nonnegativity for the remaining even terms and take the order so high that the remainder divided by \(v^2\) is \(O(z^2)+o_{\rm mesh}(1)\). By (384),
\[
              K_{J+1}\le C X (z^{\eta/8}+\Delta/v^2).
\]
Since \(n=P^3,\ z\ge n^{-1}\), the second term in parentheses is at most \(C z^{\eta/8}\). Thus (370) holds with \(z^{\eta/16}\) in place of \(n^{-\rho}\) by reducing \(z_0\), using (385) also for its other inequalities. Take \(J\) so large that \(J\eta/32>1\). The same descending ratio proof gives \(K_0\ge X z^{-J\eta/32}\), impossible by (384) for \(z_0\) sufficiently small. All choices of derivative and accuracy orders precede that of \(z_0\). This proves the claim about \(\mu\). At \(z\) itself, \(\Lambda-1\le zX=\Lambda\mu(z)/n\) by (365). This yields (382) at time zero. Use (383) or (364) with the zero-time estimate at \(2z\), reducing the range by a constant, to finish.


### Curvature at separations through order \(\log P\) in the short time

**PROVED.** Fix \(m<\gamma_0<\gamma_1<\gamma_2<\gamma\). Take \(\eta\) in (382) so small that
\[
             \alpha=2-\frac{2}{2-\eta},\qquad
                        \alpha\gamma_2>\gamma_1 .
\]
Choose \(J\) as there, and choose a single real jet \(W=W_J\) with positive periodic energy weight strictly between zero and \(\gamma_0\) by (354). The extra common derivatives multiply its vacuum vectors by the corresponding powers of \(-H\), leaving the positive band detected. Use the family \(\mathcal X\) and placements of (355), with this \(W\) and centered derivatives, \(k\) a power of eight and \(k/n\) small. Put
\[
                        M=\mathbb E_X V_X R^{P/2-2b} V_X^* .
\]
By the single-torus expansion of (371),
\[
                     \operatorname{Tr} M^2
                            \le \big(C_\eta(k/n)^\alpha\big)^k .             \tag{386}
\]
Indeed \(F(0)\) of (376), with \(u=0\) and these \(X,Y\), averages to this trace. Use \(z=(k/n)^{1/(2-\eta)}\) in (382), also at \(2z\) for the split of the constant term. The expansion with a negative and a positive side around zero has integral at most \(\exp(C_\eta n z^{2-\eta})\), as for (353), since the mixed term in one cell has bounded price. All coefficients are nonnegative by the reflection across \(P/4\) of (371). The desired pairs of \(k\)-element subsets therefore cost at most this bound times \(z^{-2k}\) before dividing by \(|\mathcal X|^2\ge(cn/k)^{2k}\). This gives (386), free of any constant depending separately on \(k\).

Let \(\tau=2t<P\). In the definition of \(A(t)\) above (355), retain only the initial slots
\[
              r_j^{P-\tau}\le e^{C_* k}\operatorname{Tr} R^{2P-\tau} .
                                                                            \tag{387}
\]
Their complement has thermal probability at most \(e^{-C_* k}\), by summing against \(w_j\). The same retained list will be used even at a **fixed** time \(s<t\). We have
\[
                    A_{\rm retained}(t)\ge e^{-\gamma_1 kt}                \tag{388}
\]
for \(t\ge s\), taking \(s\) and then \(C_*\) sufficiently large and fixed. For the proof, the removed contribution to \(A(s)\) is at most \(C^k e^{-C_* k(1-(2b+s)/P)}\). This follows by applying trace Hölder to \(V_X^* R^s V_X R^{P-2b-s}\) with the last factor restricted to the removed slots, using \(\|V_X\|_{P/b}\le C^{k/2}\) by (84) with a change of constant. The unselected lower bound from (354) and the spatial doubling is \((a_0 e^{-\gamma_0 s})^k\). The retained moment at zero is at most \(C^k\). Choose \(s\) large enough that the loss in \(\gamma_1-\gamma_0\) covers these constants even after halving the lower bound, and \(C_*\) large enough to leave at least that half for all sufficiently large \(P\). Interpolation of the retained positive moments between 0 and \(t\) at \(s\) gives (388). All estimates hold for a selection depending on \(\tau\) and \(k\).

On the retained part one has
\[
 \begin{split}
      A_{\rm retained}(t)
       &\le e^{C_* k/2}\big(\operatorname{Tr} R^{2P-\tau}\big)^{1/2}
                                                \operatorname{Tr} R^t M\\
       &\le e^{C_* k/2}\exp(C_P(\tau)/2)(\operatorname{Tr}M^2)^{1/2}.
 \end{split}
\]
In the sum for \(A(t)\) the power of \(r_j\) is \(P-2b-t\). Keep \(P/2-2b\) for \(M\) and use (387) on the remaining \((P-\tau)/2\), then Hilbert–Schmidt Cauchy–Schwarz. Combining gives
\[
                   C_P(\tau)\ge
          k\big(\alpha\log(n/k)-\gamma_1\tau-C'\big).                       \tag{389}
\]
When \(n e^{-\gamma_2\tau}\ge1\), use the largest power of eight up to this number as at (357). The bracket exceeds a positive fixed multiple of \(\tau\) for \(\tau\) sufficiently large, uniformly in \(P\), since \(\alpha\gamma_2>\gamma_1\). This proves (380) in that range.

### The exponentially small part and the limit at the cube

**PROVED.** Suppose \(n e^{-\gamma_2\tau}<1\). We give the argument also for \(u=P-\tau\) close to zero. Set
\[
      c=\sum_j w_j\log r_j,\qquad x_j=\log r_j-c,\qquad
      L_-=\log\sum_j w_j e^{-u x_j},\qquad L_+=\log\sum_j w_j e^{u x_j}.
\]
All moments used at \(P\) are finite by the spare trace powers. Both logarithms are nonnegative by Jensen and \(L_-+L_+=C_P(\tau)\).

First let \(u\ge1\) and \(L_-\le1\). Then
\(\sum_j w_j |u x_j|\le 2e\), since the two signs have equal first moments and the negative part is bounded using \(e^{-u x_j}\). We can also assume \(\sum w_j x_j^2\) bounded by a sufficiently small constant depending on the chosen energy band, **or** \(u\) sufficiently large to make the following good-set estimate hold. We explain both alternatives explicitly.

At \(k=1\) in the preceding family there exist numbers \(c_1>0,\ 0<d<\gamma_0\) such that
\[
         \mathbb E_X\sum_{j,i:\ d\le E_i-E_j\le\gamma_0}
                  r_j^{P-2b}|(V_X)_{ij}|^2\ge 2c_1 .                        \tag{390}
\]
Use the fixed positive band in (354) with compact support strictly above zero and the moment argument of (317)–(321), here without any spatial projection or growing prefactor. Concretely the moments in \(r_i/r_j\) are the single reflected readings at fixed \(s\) in (354), which converge to vacuum heat moments of the mixture. They are independent of the spatial replication orientation by symmetry. The next moment supplies tightness and the limiting moments on \([0,1]\) determine the measure, giving (390). Removing initial weight \(\epsilon'\) costs at most \(C(\epsilon')^{1-2b/P}\) as in the proof of (388). Fix \(\epsilon'>0\) so small that this is at most \(c_1\) on the ordered tail.

For \(u\ge1\) and \(L_-\le1\), choose \(C_1\) large enough that \(|u x_j|\le C_1\) except on weight below \(\epsilon'/2\). For \(u\ge 2C_1/d\) this already implies \(x_j\le d/2\). For \(1\le u<2C_1/d\), if the variance is sufficiently small, remove also \(|x_j|>d/2\) at cost below \(\epsilon'/2\) in weight, by Chebyshev. Otherwise the desired result already follows from
\[
    e^{C_P(P-u)}-1
       =\sum_{i,j} w_i w_j [\cosh(u(x_i-x_j))-1]
                            \ \ge\ u^2\sum_j w_j x_j^2 .                    \tag{391}
\]
In fact a fixed positive variance gives a fixed positive lower bound for \(u\ge1\), whereas \(n e^{-\gamma\tau}<1\). The same conclusion is immediate for \(L_->1\).

On the retained initial slots of (390) the outputs have \(x_i\le-d/2\). Insert \((r_i/r_j)^{\tau/2}\ge e^{-\gamma_0\tau/2}\) into that sum, then use \(r_j^{u/2}\le e^{uc/2+C_1/2}\). As in the trace comparison following (388), now with the output projection to these \(i\)'s, we obtain
\[
     c_1 e^{-\gamma_0\tau/2}
            \le e^{C_1/2}(\operatorname{Tr} M^2)^{1/2}
                     \left(\sum_{i:x_i\le-d/2} w_i e^{-u x_i}\right)^{1/2}.
                                                                            \tag{392}
\]
Indeed \(r_i^\tau e^{uc}=w_i e^{-u x_i}\), so even an arbitrarily large pressure slope cancels exactly. For \(x_i\le-d/2\) and \(u\ge1\), the summands \(e^{-u x_i}-1+u x_i\) dominate a positive constant depending on \(d\) times \(e^{-u x_i}\). They are nonnegative elsewhere and have weighted sum \(e^{L_-}-1\). Hence by (386) at \(k=1\),
\[
                C_P(\tau)\ge L_-\ge c_2 n^\alpha e^{-\gamma_0\tau}
                                      \ge c_2 n e^{-\gamma\tau}
\]
in the case \(L_-\le1\) under consideration. The last step uses \(\log n<\gamma_2\tau\) and \((1-\alpha)\gamma_2<\gamma-\gamma_0\).

For completeness one can prove (381) directly. If the variance exceeds the fixed small constant there is nothing to prove for large \(P\). Otherwise in (390) retain just \(|x_j|\le d/2\). Repeat (392) at \(u=0,\ \tau=P\). This gives
\[
                   \sum_{x_i\le-d/2}w_i\ge c_3 n^\alpha e^{-\gamma_0 P}.
\]
On these indices \(x_i^2\ge d^2/4\). This proves (381). Now (391) for \(0<u<1\) gives (380) also there, using \(\log(1+y)\ge y/2\) for \(0\le y\le1\) with the small lower bound for the variance, and \(e^{-\gamma P}\ge e^{-\gamma} e^{-\gamma\tau}\). This completes the proof. All choices were made with the period tending to infinity **after** the fine-mesh estimates at that period. In particular the use of \(k=1\) near the cube did not assume a uniform convergence rate for a continuum reading at separation tending to infinity.

**ARGUED.** This test would accommodate a time-independent multiplicity contribution however large, unlike a last-fold entrance that requires concentration on one state. For the actual Wilson action I have proved the necessary lower bound, with the rate of the lightest phase up to arbitrary slack, and no matching upper estimate. In particular (381) is compatible with a polynomially small variance in a gapless theory.


## A finite set of boxes with no requirement of a single low state

**ARGUED.** The preceding curvature test was designed to tolerate an arbitrary multiplicity independent of the time length, but it asked for estimates on large tori. Here is a finite entrance that can leave **any specified finite number of low levels entirely uncontrolled**, including their splittings and quantum numbers. A small last fold is unsuitable for this. Even two equal leading eigenvalues force it above the thresholds discussed earlier.

The analogy with A is more specific here. Use a polynomial that sees a rank defect with multiplicities. At one length its value has a good sign and a bound improves by taking powers. On changing direction its representation acquires both signs, but first remove a tail on the crossed side. The remaining expression has boundedly many frequencies. Interpolate on these frequencies, including when they are nearly coincident. Keep the *polynomial* small through the iteration. Estimating the original tail after each step would lose the rate. S suggests imposing enough tests simultaneously for all the auxiliary boxes to be available at the moment of crossing. What makes this possible in the present problem is exactly integer multiplicity in a positive trace in **each** direction.

**CITED for comparison.** `library/gap-crux-restate.md` 268–276 compares two exterior squares for an untwisted and a twisted transfer on different spaces. I do not have that inequality. Here there is only one unmarked action. The method of `library/gap-seed-shape.md` 56–102 and (305)–(312) focused on suppressing the whole excited trace on enlargement. Below we will use (71)–(73) to pass even when the first several states have survived.

### Theorem 45. Propagation of a small exterior trace

**PROVED.** Assume the rectangular trace hypotheses of Theorem 36, with positive top eigenvalue. No simplicity is required. Work in lattice units, so lengths are integers at least three. Fix \(H\ge1\), the number of slots to leave free, and put
\[
        d=H+1,\qquad M=\sum_{\pi\in S_d} H^{c(\pi)},\qquad
                  A=2d,\qquad B=A+M ,
\]
where \(c(\pi)\) counts cycles including singletons. For a time \(T\) and spatial rectangle \(D\), use the unnormalized \(Z(jT,D)\) to form
\[
 \begin{split}
      N(T,D)
      &=\frac1{d!}\sum_{\pi\in S_d}\operatorname{sgn}(\pi)
             \prod_{C\ {\rm cycle\ of}\ \pi}
                   \frac{Z(|C|T,D)}{Z(T,D)^{|C|}}\\
      &=e_d\!\left(\frac{\lambda_i(D)^T}{Z(T,D)}:\ i\ge1\right),\\
      E(T,D)&=e_d\!\left((\lambda_i(D)/\lambda_1(D))^T:\ i\ge1\right).
                                                                            \tag{393}
 \end{split}
\]
Here \(e_d\) sums products over \(d\) distinct **indices** without ordering. In this section order eigenvalues decreasingly starting with 1. The formula follows by expanding the cycle sums. Each ordered assignment of indices to the \(d\) positions carries the sum of signs of the permutations preserving it. When an index repeats, composing with a transposition cancels this sum. Otherwise only the identity occurs. Absolute convergence follows by the finite trace powers. In particular \(d!N\) is the probability of seeing \(d\) different indices in \(d\) independent draws from the indicated normalized spectrum.

There is a constant \(K=K_H>1\), specified below, for which the following is sufficient. At one \(T\ge3\), for all triples \(\mathbf l=(l_1,l_2,l_3)\) of integers with \(2\le l_i\le B\), require
\[
                E(T,T\mathbf l)\le e^{-a}/K,\qquad a>0 .                   \tag{394}
\]
One can use only unmarked partition functions by instead requiring
\[
            N(T,T\mathbf l)\le
             \min\!\left\{\frac{2^{-H}}{d!},
                          \frac{e^{-a}}{(2H)^d K}\right\}.                   \tag{395}
\]
All tests use the same cutoff and coupling. A smaller set of required triples is described below. The constants are conservative.

Then for every integer \(X>BT\), let \(m\ge0\) satisfy \(B2^m T<X\le 2B2^m T\). On the spatial cube \(X^3\),
\[
 \begin{split}
    E(2^{m+1}T,X^3)&\le K^{-1}\exp(-a\,2^{m+1}),\\
    \sum_{i>H}(\lambda_i/\lambda_1)^{2^{m+1}T}
        &\le C_H\exp(-a\,2^{m+1}/H).                                       \tag{396}
 \end{split}
\]
One may also use spatial rectangles whose three sides lie in that same enlargement interval. There is no divisibility restriction on \(X\). In particular even if some of the first \(H\) energies approach each other at an unknown rate, the entire rest of the spectrum is separated from the top by at least \((a/H-o(1))/T\) in lattice units as \(X/T\to\infty\).

**PROVED, implication at the physical target.** In the October setting of (29) and (73), take fixed \(H\), \(a>0\), \(R<\infty\). Require (394) or (395) at some \(T\ge3\), \(T/h\le R\), on a cofinal choice of the very same good meshes and refined periods, with \(h\) still the inverse physical mesh. Then
\[
                    \boxed{\qquad m_\xi\ge a/(H R)
                                      \quad\text{for every character}.\qquad} \tag{397}
\]
For each group use its own constants and witness. This is an all-field implication at the scope of the October assumptions. To prove it put \(X=Ph\). Then \(m\) in (396) tends to infinity uniformly at late periods. The thermal weight of \(i>H\) is bounded above by the second sum in (396), since \(X\ge 2^{m+1}T\) and the top term in the normalized denominator is one. For each \(i>H\) taking its single summand gives the stated lower energy bound. Among the first \(H\) slots those of physical energy above the top by any fixed \(\epsilon>0\) weigh at most \(H e^{-\epsilon P}\) in all. Thus for any \(\delta<a/(HR)\), choosing \(\epsilon\) small, on a set of weight tending to one all the outputs in (71) are among the first \(H\). Apply (72)–(73) and increase \(\delta\). This is a statement about a gap in each phase. It does **not** identify all phases with one another. Positive spectrum of the selected phase uses the October input as before.


### Proof of the enlargement

**PROVED, three facts.** For a decreasing positive list with top normalized to one, write \(S\) for its sum and \(Y\) for the sum after the first \(H\). Then
\[
 \begin{split}
        (Y/S)^H&\le d!\,N,\qquad E=N S^d,\qquad N\le E,\\
        N\le\theta:=2^{-H}/d! &\Longrightarrow
              S\le2H,\qquad Y\le C_H E^{1/H},
                           \quad C_H=2H(d!)^{1/H}.                         \tag{398}
 \end{split}
\]
For the first inequality use sequential draws. Until \(d\) distinct outcomes have been reached, avoiding the previous at most \(H\) indices has probability at least \(Y/S\) at each step after the first. The conclusions follow since \(S-Y\le H\). Also for real \(v\ge1\)
\[
                 E(vT,D)\le E(T,D)^v.                                      \tag{399}
\]
Indeed the left is the sum of the \(v\)-th powers of the individual nonnegative summands defining \(E(T,D)\). No constants are lost here.

Finally, if \(p(x)=\sum_{i=1}^m c_i b_i^x\), \(m\le M,\ 0<b_i\le1\), with arbitrary signed coefficients, then for \(B\le x\le2B\),
\[
        |p(x)|\le L\max_{0\le j<M}|p(A+j)|,\qquad
                 L=\sum_{j=0}^{M-1}(4B)^j.                                 \tag{400}
\]
Collapse equal bases. Interpolate the function \(v^{x-A}\) in \(v\) at the remaining bases. Its divided difference of order \(j<m\) is bounded in modulus by \((2B)^j\), by the derivative formula obtained by subtracting the interpolant and applying Rolle's theorem \(j\) times. Here \(x-A\ge M\) so these derivatives are bounded up to zero. Each Newton basis product of \(j\) linear factors has coefficient absolute sum at most \(2^j\). Hence the coefficient absolute sum of the interpolant is at most \(L\). Multiply its values at \(b_i\) by \(c_i b_i^A\) and sum. This proves (400) with no inverse spacing of the bases.

**PROVED, one doubling.** Denote the old threshold on \(E\) by \(\epsilon\) at time \(T\). At time \(U=2T\), permit each spatial side to be either an old tested side \(lT\) or **any integer** in \((BT,2BT]\). We need only the old multiples \(l\) in the set
\[
                       \{2,4,\ldots,2d\}\ \cup\ \{A,A+1,\ldots,B\}.
\]
It contains all the \(2j,\ 1\le j\le d\), and doubling any of its elements either stays in the set or lands in the new interval. Prove the new bound by induction on the number of sides in the new interval. With none it is \(\epsilon^2\) by (399). Let \(\delta\le\theta\) bound \(E(U,\cdot)\) with one fewer or still fewer new sides. Fix the two other sides \(D'\), allowing all the permitted long sides there, and vary one new spatial length \(x\). We show a bound \(K_0\delta\) for \(E(U,(x,D'))\) with \(K_0\) depending only on \(H\), provided \(K_0\delta\le\theta\).

For \(1\le j\le d\) use the crossed reading in direction \(x\)
\[
       Z(jU,x,D')=\sum_i \mu_{j,i}^x,\qquad
                 \Lambda=\mu_{1,1},\qquad \mu_{j,1}\le\Lambda^j .
\]
For the inequality use \(Z(jU,x,D')\le Z(U,x,D')^j\) in direction \(U\) for all integers \(x\), then take \(x\)-th roots and send \(x\) to infinity. For a positive trace the limit is the top eigenvalue, by bounding the other powers by the sum at a fixed time times the remaining top power. Put
\[
         z_j(x)=\Lambda^{-jx} Z(jU,x,D'),\qquad
         p_j(x)=\sum_{i\le H}(\mu_{j,i}/\Lambda^j)^x ,
\]
omitting missing or zero entries. For \(AT\le x\le2BT\) we have
\[
 \begin{split}
          1\le z_1(x),\quad 0\le p_j(x)\le z_j(x)&\le 2H,\\
                     z_j(x)-p_j(x)&\le C_H^B\,\delta .                     \tag{401}
 \end{split}
\]
Indeed the spatial sides \(jU,D'\) in the crossed trace have at most the previous number of new sides. So (398) applies there at time \(U\). At time \(x\) its normalized tail is at most \((C_H\delta^{1/H})^{x/U}\), again by raising the sum to a power. The ratio \(x/U\) lies in \([d,B]\), paying for the root in (398). The normalization by \(\Lambda^j\) can only reduce the result.

Use the signed cycle polynomial of (393) with entries \(z_j(x)\), without additional denominators, and call its value \(Q(x)\). Thus
\[
                Q(x)=N(U,(x,D'))\,z_1(x)^d\ge0 .
\]
Replacing the entries by \(p_j(x)\) gives \(p(x/T)\), a signed sum of at most \(M\) exponentials of bases in \((0,1]\), after grouping powers. By telescoping the products in the polynomial, (401) gives
\[
             |Q(x)-p(x/T)|\le C_2\delta,\qquad
                      C_2=d(2H)^d C_H^B.
\]
For each sample \(x=(A+j)T,\ 0\le j<M\), we also have \(Q(x)\le(2H)^d\delta\) by the induction hypothesis in the original time direction. Apply (400) and (401) on the new interval. We obtain
\[
             N(U,(x,D'))\le Q(x)
                   \le [C_2+L(C_2+(2H)^d)]\delta.
\]
If this is at most \(\theta\), (398) implies the desired upper bound for \(E\), with
\[
             K_0=(2H)^d [C_2+L(C_2+(2H)^d)],\qquad
                         K=\max(K_0^3,\theta^{-1}) .                        \tag{402}
\]
All powers and constants are finite. There are at most three extension steps. With \(\epsilon\le e^{-a}/K\), every intermediate bound including the new one is at most \(K\epsilon^2\le\theta\), so these uses are justified.

The old family at \(2T\) in the new units, including the smaller set of triples just specified, is among the boxes covered. After \(m\) such doublings the bound is \(K^{-1}\exp(-a\,2^m)\). The next extension covers \(X\) and yields (396) by (398). This proves Theorem 45. In particular the real-power interpolation in (400) only interpolated a finite auxiliary sum, without assuming a Wilson integral defined at noninteger lattice sides.


## Reducing the finite family to one spatial box

**ARGUED.** It is possible to remove the large set of triples from the input. This uses two features together. In one direction the trace is analytic as a function of its length. In the other the exterior powers are again positive counting traces. Merely knowing that a nonnegative analytic function is small at one point would not do this. The vanishing orders are themselves constrained by all the time readings at once. Integer order and concavity then leave no room for a new state to enter from zero at an isolated length. This is another application of comparing an integer invariant with a continuous family, as in the question about S and A.

### Theorem 46. One exterior trace at one shape

**PROVED under the rectangular hypotheses of Theorem 45.** Fix
\[
                  H\ge1,\qquad 1<r_-\le r_+<\infty,\qquad a>0 .
\]
There are \(\epsilon_*>0,\ T_*<\infty\), depending only on these choices, such that
\[
        \boxed{\qquad
              T\ge T_*,\quad r_- T\le b\le r_+ T,\quad
                                N(T,b^3)\le\epsilon_*
                          \qquad}                                         \tag{403}
\]
implies (394) with time **\(b\)**, \(H\) unchanged, and the given \(a\). Consequently (396) holds with that time. The input is just (393) at \(H+1\) time lengths on the **same spatial cube**. It is also sufficient that the thermal weight outside the leading \(H\) states at that one time be sufficiently small. Indeed, for \(d\) distinct draws at least one must be in that tail, so \(d! N\) is at most \(d\) times its weight. There is **no** condition on the distribution of the leading \(H\) weights. Constants in (403) are proved to exist, without numerical values.

In particular fix \(H\) on the October witness, with the same ordered cofinal requirement as in (397), \(b/h\le R\), and impose (403). Then **all characters have full gap at least \(a/(HR)\)**. At \(b=2T\) this includes gap tests on the original last-fold geometry with an arbitrary specified number of exceptional levels. At \(H=1\), \(N\) equals one half of one minus the purity, and (306) gives a useful explicit test. For \(H>1\), near degeneracy of several low states can keep (306) far from passing at the same time that (403) passes. The example of multiplying every torus integral by a constant integer \(H\) illustrates the distinction. This repeats every eigenvalue \(H\) times, adding \(\log H\) to \(2D\) at ratio two. If the original thermal list tends in weight to its first state, the new list has \(N\to0\). This observation uses just the rectangular hypotheses. It does not insert a spectator into the proposed Yang–Mills theory.

### A one-side rigidity lemma

**PROVED.** Hold two other lengths fixed at each cutoff. They may vary in a sequence of problems. Use an argument length unit \(T\to\infty\) in lattice steps, \(b/T\to r>1\). With the two suppressed lengths held the same on both sides of every equality, assume
\[
                        N(T,b)\longrightarrow 0 .
\]
For any length sequences \(X/T\to x>r,\ Y/T\to y>1\) we claim
\[
                        N(Y,X)\longrightarrow 0 .                           \tag{404}
\]
The first argument in \(N\) is time and the second is the changing spatial side. This claim is uniform on compact subranges of the two strict inequalities. The other two sides need only be admissible. All \(Z\) in the proof are unmarked.

At each cutoff let \(\lambda_b\) be the top transfer eigenvalue in the first direction with spatial side \(b\). Write, in symmetric order for the two variable lengths,
\[
                   W(X,Y)=Z(X,Y)\lambda_b^{-XY/b}.
\]
This normalization preserves symmetry and the counting trace property in both directions. We have \(1\le W(X,b)\le 2H\) for all \(X\ge T\) eventually, by (398) at \(T\) and monotonicity of the top-normalized trace. For \(X\ge T,\ Y\ge b\),
\[
           W(X,Y)\le W(X,b)^{Y/b}\le (2H)^{Y/b}.                            \tag{405}
\]
For \(X\le b\) in the same range, \(W(X,Y)\ge W(b,Y)^{X/b}\ge1\). Both estimates follow by raising a positive list to powers with multiplicities counted. For \(X>b\), log convexity in the first length yields
\[
       \log W(X,Y)\ge\log W(b,Y)
           +\frac{X-b}{b-T}\big(\log W(b,Y)-\log W(T,Y)\big)
             \ge -\frac{X-b}{b-T}\frac{Y}{b}\log(2H).
\]
These estimates hold also after interchanging \(X,Y\). Thus in the open set
\[
                 \mathcal D=\{x>1,\ y>r\}\ \cup\ \{x>r,\ y>1\}
\]
of **scaled** lengths the log values are bounded on compacta uniformly on the fine tail. In particular there is an actual open interval in \(x\) about \(r\) at every \(y>r\).

Take a common subsequence with a continuous positive limit \(W_\infty(x,y)\) on \(\mathcal D\) for all approaching integer lengths in the two variables. For detail, inside either rectangle of the union, use slightly larger compact rectangles. Along one coordinate the finite differences of the logs are monotone. Bounding both secant slopes out to the ends of the enlarged interval bounds changes by a constant times the distance in scaled units on the smaller one. Apply in both coordinates and extract on a countable dense set, then use the bounds for all convergent sequences there. This constructs the limit on both rectangles and agrees on the overlap. No continuity across different couplings is assumed.

For each fixed \(y>r\), \(W_\infty(x,y)\) is a sum of powers with integer multiplicities in \(x>1\), in particular real analytic there. Indeed choose approximating \(Y\)'s. For the transfer in \(X\), take the decreasing list \(b_i\) of its eigenvalues **raised to \(T\)**, including the linear normalization. Its sum is bounded by (405) at \(X=T\). If this bound is \(C\), then \(b_i\le C/i\). On every compact set with \(\Re x>1\) the series of \(b_i^x\) has a uniform tail tending to zero. Take a subsequence convergent in each index and omit limiting zeros. This gives the claim by absolute locally uniform convergence and the already determined real values. A zero contributes identically zero. The same holds in \(y>1\) for fixed \(x>r\). For \(1<x\le r\), the representation in \(y>r\) still holds. Use the sum bound at \(Y=b\), or at any fixed scaled length \(r'>r\), and use powers rescaled by that length. At \(Y=b\) the bound \(W(X,b)\le 2H\) was already available for \(X\ge T\), so this gives a **single** list for all \(y>r\). The choice of subsequence for a representation can depend on the fixed other variable because it represents an already fixed function.

Define on \(x>1,y>r\) the **unnormalized** signed polynomial
\[
           Q(x,y)=\frac1{d!}\sum_\pi\operatorname{sgn}(\pi)
                            \prod_{C\ {\rm cycle}}W_\infty(x,|C|y).
\]
This is real analytic in \(x>1\) for each \(y>r\). For every fixed \(x>1\) it is also a sum of powers \(b^y\) of positive numbers, by (393) in the other direction. It is identically zero there if the time list has fewer than \(d\) positive slots and strictly positive there otherwise. At \(x=r\) it vanishes for every \(y>r\). Indeed at the original side \(b\), (398) gives \(E(T,b)\to0\), and (399) extends this at all larger times. Since \(W(b,Y)\) uses precisely the top normalization in that direction, the polynomial at these lengths tends to zero.

Suppose \(Q\) is positive at some point. At its \(x\) it is then positive for every \(y>r\). Consequently for each \(y>r\), the analytic function in \(x\) has a finite **positive integer** order \(\nu(y)\) at \(x=r\). For \(y_1,y_2>r\), \(0<\theta<1\), we have
\[
 \begin{split}
   Q(x,\theta y_1+(1-\theta)y_2)
            &\le Q(x,y_1)^\theta Q(x,y_2)^{1-\theta},\\
                   Q(x,2y_1)&\le Q(x,y_1)^2 .
 \end{split}
\]
The first is Hölder, the second uses the unit counting coefficients. Inserting the leading powers of \(|x-r|\) gives
\[
 \begin{split}
      \nu(\theta y_1+(1-\theta)y_2)&\ge
                           \theta\nu(y_1)+(1-\theta)\nu(y_2),\\
                           \nu(2y_1)&\ge 2\nu(y_1).                         \tag{406}
 \end{split}
\]
A finite concave function on an open interval is continuous, by bounding its secant slopes near each point by secants out to fixed points on either side. Being integer valued it is constant. The second line then contradicts its strict positivity. Thus \(Q\) vanishes identically. For \(x>r\) the representation in \(y>1\) now has at most \(H\) slots since it has at most that many when read at \(y>r\). Its polynomial therefore vanishes on all \(y>1\). Taking the limits of the normalized expressions (393), whose denominators there have positive limits, proves (404). The argument applies on every subsequence and so proves the asserted convergence, including uniformity by subselection on compact sets.

### From rigidity to (403)

**PROVED.** If the assertion failed there would be examples with \(T\to\infty,\ N(T,b^3)\to0\) and a failure of (394) at time \(b\) for some one triple in the finite list. Pass to a subsequence with the triple fixed and \(b/T\to r\in[r_-,r_+]\). Increase the testing time from \(T\) to \(b\) in three steps with fixed limiting ratios strictly greater than one, for example using the two intervening lengths nearest the one-third and two-thirds points. At each step change one of the still unchanged lengths \(b\) to \(l_i b\). Its ratio to the original length is at least two. Use (404) in units of the **previous** testing time, with the other sides unchanged during that step. The ratio of the unchanged length \(b\) to that previous time still has limit strictly greater than one, even on the last step. The conclusion after the third change is \(N(b,b\mathbf l)\to0\). Equation (398) then gives \(E(b,b\mathbf l)\to0\), a contradiction. This establishes existence of \(T_*,\epsilon_*\) with the stated order of dependence and proves Theorem 46.

**ARGUED.** The assumption \(r_->1\) in this proof buys space on **both** sides of \(x=r\) in the limit. At \(r=1\) a uniform bound only at \(x\ge r\) would not justify using integer orders at the edge. The argument has also not converted a bound at intermediate bare coupling into one on the running family. The unpaid requirement in (403) is a uniform small probability of \(H+1\) different outcomes for some fixed \(H\), on the prescribed cofinal family. It can be much smaller than a fixed tolerance chosen before \(H\) is known.


## Which phase does the neutral test see?

**CITED.** A second concrete question on the record is whether S11 reaches the **selected** phase. See `library/cmtev-skeleton-r1.md` 92, 105, `library/cmtei-oneneutralphase-opus.md` 322–356 and `library/cmtej-checkneutralprop-astra62.md` 66–86. With the neutral hypotheses the earlier argument identifies *an* atom of weight at least \(1/8\) for \(SU(2)\). A direct sum of two positive transfers with identical spectra and different means shows the danger of silently identifying this atom with the selected one. See also `library/cmtej-checkoneneutralphase.md` 146, 149–159 on the limitations of this example and the precise hypotheses N1–N3.

**ARGUED.** This is a good place to try B's change of the distinguished place and S's insistence on simultaneity. Instead of estimating a small probability of electric flux, seek a single positive test whose **whole neutral projection** can be compared with the unprojected test by moving the exceptional cut. A marked integral with temporal twists seems to have the wrong sign for this. Reflect it in **two spatial directions**. The first direction makes a sum nonnegative. The second prevents the terms kept from that sum from canceling each other. No cost of an isolated twist is needed.

### Theorem 47. The neutral phase measure dominates a fixed fraction of the entire measure

**PROVED, conditional on the same October input as Theorem 38.** Fix a finite subgroup \(A\) of the center of the actual matrix group. Use the ordinary untwisted spatial slice, \(D=|A|^3\), and the projection \(P_0\) to invariants of the three electric cut actions of \(A\) on that slice. Use the actual cubes, mesh first. Denote by \(\nu_0\) any limiting measure on phase readings obtained by retaining the initial thermal slots in \(P_0\), **without** renormalizing. Then
\[
                       D^{-1}\lambda\ \le\ \nu_0\ \le\ \lambda .           \tag{407}
\]
The comparison is on separated-word expectations, or equivalently their joint compact image, so it does not distinguish duplicate names for identical tables. It holds with no spectral hypothesis on the neutral transfer. In particular a normalized neutral limit cannot miss a phase visible on any open set of these readings.

Suppose in addition that for cofinally many refined periods \(P\), and arbitrarily fine jointly good meshes at each, the **neutral** transfer on the spatial box \((Ph)^3\) has a simple positive top \(\lambda_{0,0}\) and
\[
  \lambda_{i,0}/\lambda_{0,0}\le e^{-m/h}\quad(i>0),\qquad
  \lim_{P\to\infty}\limsup_{\rm good\ mesh}
                  \sum_{i>0}(\lambda_{i,0}/\lambda_{0,0})^{Ph}=0           \tag{408}
\]
for a single \(m>0\), with the limits restricted to those choices. Then **all** phase tables on separated words coincide with the periodic and normalized neutral limits. Every one has positive spectrum with infimum at least \(m\), including the selected phase. For this assertion about nonemptiness use the cited October nonzero selected trace test. The largest slot in the neutral sector is the full top by positivity, as in the cited row 2280 line 159. The proof below only needs the neutral top in (408).

### Finite comparison on the marked integrals

**PROVED.** Use axes \(0,1,2\) for space and \(3\) for time. Write \(n=Ph\). Fix one transverse seam in each direction, on a step near the point opposite 0 on that circle. All marks and their stencils will be in a fixed physical region around 0, far from all seams. For \(z=(z_0,z_1,z_2)\in A^3\) insert a central factor \(z_k\) into each plaquette in the \(3,k\) plane crossing **both** chosen steps in those two coordinates. Use the same ordering of the directions on each such sheet. Inverting \(z_k\) throughout a sheet just changes the indexing of the sum. Write \(J_F(z)\) for the unnormalized integral with a cylinder \(F\) and these face weights. Use additive 0 in the argument of \(J\) to denote all identity twists.

In the original time direction this is exactly a cut insertion in an empty part of the trace. Multiply every spatial \(k\)-link crossing the designated step by \(z_k\), on the slice to one side of the temporal seam in the layer comparison. A changed link in a temporal plaquette contributes \(z_k\) or \(z_k^{-1}\), consistently. Both parallel links of a spatial plaquette change together or neither does. Haar measure and the spatial half-weights are invariant. Centrality permits the multiplication to pass the temporal gauge averages. Equivalently the transfer at that step is the ordinary transfer times the slice unitary for the simultaneous cut, with an orientation choice. The cut commutes with the transfer by applying it at both ends. Hence
\[
       D^{-1}\sum_z J_F(z)=\operatorname{Tr}(P_0 K_F),\qquad
       J_F(0)=\operatorname{Tr} K_F ,                                     \tag{409}
\]
where \(K_F\) is the full ordinary product around the circle opened in the empty interval there. Indeed a finite unitary group average is the orthogonal projection to invariants. The operator of a marked time slab with all stencils avoiding the spatial cuts commutes with them by the same simultaneous change. In particular the electric sector is preserved between its endpoints. For \(F=1\), all \(J_1(z)>0\) by the positive integrand. Thus \(\operatorname{Tr}(P_0T^n)/Z\ge1/D\).

Take distinct spatial axes \(i,j\). Write \(\Theta_i\) for the reflected complex conjugate at the site plane 0, including reversal of links, and likewise for \(j\). Choose a bounded cylinder \(B\) supported strictly in \(x_i,x_j>0\) near 0, including all its links in that region. Set
\[
                    F=B\,(\Theta_i B)\,(\Theta_j B)\,
                                              (\Theta_i\Theta_j B).
\]
Reflections on the links commute. The insertions are ordinary commuting functions of the lattice variables. We claim
\[
                  0\le J_F(0)\ \le\ \sum_z J_F(z).                         \tag{410}
\]

Read in direction \(i\), keeping the \(z_k,\ k\ne i\), fixed. Their modified plaquettes lie within each slice and are identical from slice to slice. They give real strictly positive half-weights. The comparison across layers is unchanged except at the opposite step. The ordinary transfer \(T'\) with these modified slice weights is positive self-adjoint by exactly (28)'s Gram proof. The temporal-link cut on this slice multiplies links in direction 3 crossing its chosen step. It preserves even the modified spatial weights by the same parallel-link cancellation. Its unitary commutes with \(T'\), and its insertion in the opposite step produces precisely the \(z_i\) sheet, up to inversion. Thus summing \(z_i\) inserts \(|A|\) times an orthogonal projection \(Q\) commuting with \(T'\).

Let \(U\) be the slab from 0 to a site \(b_*\) containing \(B\,\Theta_j B\) strictly within it in direction \(i\), with \(2b_*<n\). The other slab, from \(-b_*\) to 0, gives \(U^*\) since reversing \(i\) leaves the static weights unchanged. Closing the trace through the empty part gives, in cyclic order and with an immaterial choice of slab convention,
\[
             \sum_{z_i}J_F(z)
                    = |A|\operatorname{Tr}(U^*U\, Q(T')^{n-2b_*})
                    \ \ge\ 0 .                                            \tag{411}
\]
Indeed both factors inside the trace are positive, and one can use the squared Hilbert–Schmidt norm after taking the positive square root of the second. No twist is placed at the marked reflection plane. No evenness of the empty length is required. Retain only the summand of (411) with all \(z_k,\ k\ne i\), trivial, dropping other **sums**. For this retained sum read each term separately in direction \(j\). Now there is no closure twist and the \(3,i\) modification is static. The same formula with identity in place of \(Q\), using the positive-side mark \(B\,\Theta_i B\), proves positivity of each term in this sum. Retain the identity. This proves (410). In particular no claim about positivity for a general signed marked cylinder was made.

**CHECKED by this reader, scope of the lattice statement.** In the October application \(B\) can be a finite linear combination of smeared separated words, with constants. Boundedness is required only on each individual finite lattice. The signed coordinate and conjugation formulas for the calibrated labels are `YM/Source/Construction` 70–98, the stencil and gauge clauses `ChallengeSpec` 11–22, with the identifications used in (28), (84). A fixed integer displacement acts by its actual \(h\)-multiple. On the strict interior around 0 the reflections match the nonwrapping lifted smears, `YM/Lattice/Site` 45–63. The modifications in (411) act only in the integration measure. One never needs any convergence of fields measured at an individual twisted coupling.


### Passing (410) to a statement about *all* characters

**PROVED.** We detail the one-group case of (177) to specify exactly what kind of selection is allowed. Diagonalize the unmarked time heat together with \(P_0\). At each mesh use \(w_j,r_j,R\) of (30), and write \(j\in0\) for slots retained by the projection. For a word or linear combination \(B\) with normalized time slab \(V\) of width \(b\), its neutral reading with **full** denominator \(Z\) is
\[
        L_0(B)=\operatorname{Tr}(P_0 K_B)/Z
                   =\sum_{j\in0} w_j r_j^{-b} V_{jj}.                     \tag{412}
\]
This is invariant under common time shifts and changing the empty end padding. Transverse shifts of the cuts, if needed, are obtained by a vertex gauge transformation on a strip, hence induce the same action on the physical slice. This selection can split eigenspaces. For one group, commutation with heat suffices.

Write \(d_B(\xi)\) for the phase expectation. On a countable list take mesh subsequences first and then refined-period subsequences for (412). Cauchy–Schwarz with all the slots on the second factor bounds it by the square root of the ordinary reflected norm. Move \(B\) late in time by any **fixed** integer \(t\) before applying the bound. The latter squared norm has the ordinary limit \(\int\|e^{-tH_\xi}v_\xi(B)\|^2\,d\lambda\) for an initial positive-time placement. Send \(t\to\infty\) to obtain
\[
             |\lim L_0(B)|\le \|d_B\|_{L^2(\lambda)} .
\]
Thus these limits depend only on the expectations. On their uniform closure both \(L_0\) in the limit and the complementary limit are positive. Indeed a reflected square of a late positive-time word has nonnegative diagonal readings for **either** selection by (30). Its phase expectation converges uniformly to the squared absolute value of that word's expectation, by the compactness argument of (54). Products are available in the uniform closure by spatial clustering there, and complex conjugation by reflection and the empty-word Gram identity. Approximate square roots of nonnegative functions in the closed algebra by word expectations. This proves positivity. On the compact image of these phase coordinates the closed algebra is all continuous functions by Stone–Weierstrass. The positive functionals give \(\nu_0,\lambda-\nu_0\). As at (178), it suffices to take countably many approximations and fixed shifts, enlarging the list for those used below. Equivalently this proof applies to each finite list and all its approximations. No convergence of a particular eigenstate has been assumed.

Take \(B\) to be one such fixed cylinder translated a large **fixed** integer \(s_i,s_j\) into the positive quadrant. Apply (410) and (409), divide by \(Z\), then take these same ordered limits. The four-copy test is a legitimate single group of separated insertions for each choice. Now send \(s_i\to\infty\), then \(s_j\to\infty\). In each direction the two half groups are translated apart in that axis. The reflected expectations are conjugates, by reflection positivity with the empty word. The oriented heat and unique vacuum give clustering, uniformly for the fixed groups by the compactness argument of (54). We obtain
\[
               \int |d_B|^4\,d\lambda\ \le\
                             D \int |d_B|^4\,d\nu_0 .                      \tag{413}
\]
The approximation by fixed smears can be made before taking large separations, or one can first pass from fixed smears to separated points for each displacement, using \(\nu_0\le\lambda\) and continuity on the separated set. This proves the inequality on the uniform closure. Approximate the fourth root of any nonnegative continuous function, obtaining (407). The argument can also be restricted to polynomials in a single \(d_B\) and its conjugate. Thus no separability of the entire field list is needed to conclude equality on each word below.

### Applying only the neutral hypotheses

**PROVED.** Suppose (408) and put \(p=\nu_0(1)\ge1/D\). For an arbitrary fixed positive-time \(B\), center by its *finite normalized neutral* mean \(c_{N,P}=L_0(B)/L_0(1)\), bounded on the extracting sequence, with limit \(c\). Write \(V\) now for this centered slab, subtracting \(c_{N,P}R^b\). At integer \(t\ge0\) the neutral reflected reading with full denominator is
\[
             C_0(t)=\sum_{i,j\in0} w_j r_j^{-2b}|V_{ij}|^2(r_i/r_j)^t .
                                                                            \tag{414}
\]
Only neutral rows occur since every such slab preserves the cuts. With \(j_*\) the neutral top, \(w_{j_*}\to p\), and \(s=\sum_{j\in0,\ j\ne j_*}w_j\to0\) by (408). As in (332) the part with \(j\ne j_*\) is bounded by
\[
             \sqrt{s}\,
              \big(\operatorname{Tr}(Q_t R Q_t R^{P-4b-2t-1})\big)^{1/2},
             \qquad Q_t=V^*R^tV.
\]
The ordinary four-copy reading is bounded for each fixed \(t\). Centering and Cauchy–Schwarz give the bound \(s C_0(0)/w_{j_*}\) for the top diagonal. Every other term with \(j=j_*\) costs at most \(e^{-mt}\) times the corresponding term at zero. In particular
\[
     \int\langle v_\xi(B)-c\Omega_\xi,\ e^{-tH_\xi}(v_\xi(B)-c\Omega_\xi)
                                             \rangle\,d\nu_0(\xi)
          \ \le\ e^{-mt}\int\|v_\xi(B)-c\Omega_\xi\|^2\,d\nu_0(\xi).        \tag{415}
\]
This uses (412) on the reflected products at **fixed** separations, so excited multiplicities need no estimate at a shorter time than \(P\).

The left side dominates \(\int|d_B-c|^2\,d\nu_0\). Send \(t\to\infty\) and apply (407). Full support of \(\lambda\) and continuity imply \(d_B=c\) at every character. This applies to all separated words by translation and approximation. In particular it applies to each reflected reading, so (415) divided by \(p\) holds in **each** phase with its own centering. Now use \(t=1\), totality, and the nontriviality argument after (332). This proves Theorem 47. It does not assert that the finite flux-sector traces coincide, or that the thermal fraction of charged slots tends to zero.

**CITED for the earlier implication, PROVED here for the extension.** Specifically, assume S1c of `library/cmtev-skeleton-r1.md` 92 exactly as stated, including one witness and refinement, the same \(\beta\), \(n_r=rh\) integral divisible by four and \(n_r\ge 2^{70}\), on cofinally many periods and arbitrarily fine jointly good meshes. Its hypothesis is
\[
       \operatorname{Tr}(P_0 T^u)/\lambda_0^u-1\ \le\ 1/2,
       \qquad u=\lfloor n_r/512\rfloor,\quad \text{spatial box } n_r^3.
\]
Use the finite twisted propagation cited in `library/cmtej-neutralprop.md` 184–204 with the correction and quantifiers of `library/cmtej-checkneutralprop-astra62.md` 66–86, which gives (408) on the **target** boxes with \(m=2\log(52)/r\). That part, including its earlier finite comparisons, is a citation. Then (410)–(415) give
\[
           S1c\quad\Longrightarrow\quad
                m_{\rm selected}=m_\xi\ge 2\log(52)/r
                              \quad\text{for every }\xi .                  \tag{416}
\]
One can avoid the finite propagation citation by taking N1–N3 themselves as the hypotheses of (415). In the two-block example from row 2279 the neutral measure has zero weight on a second expectation of positive periodic weight. Thus it fails (413) with the first expectation subtracted, even if it has all the indicated temporal properties. This locates exactly the additional input. The open hypothesis in (416) remains S1c. Identifying the gapped phase with the one used for the selected short-distance information still leaves the open part of S4.


## The aspect-two neutral question

**CITED.** The precise question EV-STEP is `library/gap-flux-exercise.md` 523–541, 551–560, with the correction on the required volume sequence in `library/gap-flux-exercise-check.md` 516–522. See also `library/cmtej-neutralprop.md` 225–247. A neutral trace in ordinary time has unit multiplicities. In a spatial direction its positive coefficients can be fractions. For \(SU(2)\) one has a factor \(1/4\) in front of a sum of crossed sector traces. The direct enlargement estimate in row 731 lines 535–541 consequently does not contract. The question asks if there exist **some** positive tolerance and minimum size so that a neutral seed on just \(T\times(2T)^3\) still propagates. This is a question about the implication, separate from establishing the hypothesis at physical couplings.

**ARGUED.** Fractional coefficients obstruct taking powers on the crossed side. They are harmless for analyticity on that side if the denominator stays bounded. Use the integer invariant in *ordinary time only*, and change all three sides just once. This permits a finite change to a much wider shape, where an earlier propagation theorem is available.

### Theorem 48. EV-STEP, including every sufficiently large integer target

**PROVED here with the earlier wide-box implication cited below.** For Wilson \(SU(2)\), let \(s_0(u;D)\) be the neutral trace at \(u\) in full vacuum units on the spatial rectangle \(D\), less one. There exist \(\epsilon_0>0,\ T_0<\infty\), independent of \(\beta>0\), such that
\[
       T\ge T_0,\quad s_0(T;(2T)^3)\le\epsilon_0
           \quad\Longrightarrow\quad
       s_0(b;(512b)^3)\le1/2,\qquad b=2T .                                  \tag{417}
\]
Here and below use precisely the same \(\beta\) on every rectangle. In fact for **any** finite central subgroup as in Theorem 47, replacing 512 by any fixed integer \(L>1\), \(1/2\) by any given \(\epsilon>0\), and \(b=2T\) by \(r_-T\le b\le r_+T,\ 1<r_-\le r_+<\infty\), there is such an implication with the input on \(b^3\). The thresholds can depend on these fixed choices and the order of the subgroup.

Consequently in the \(SU(2)\) case of (417), put \(n_*=512b\). At **every integer** spatial side \(X\ge n_*\), write \(D_X=2^j n_*\le X<2D_X\). Then
\[
 \begin{split}
       s_0(D_X/2;X^3)&\le 52^{-2^j}/71 ,\\
       -\log(\lambda_{i,0}(X)/\lambda_0(X))&
                       \ge 2\log(52)/n_*\qquad(i>0).
 \end{split}                                                               \tag{418}
\]
The time \(D_X/2\le X/2\), and the first bound goes to zero as \(X\to\infty\) at fixed seed. This gives the two conclusions of EV-STEP with a lattice gap uniform in the target size. For the October application take \(b/h\le R_*\) fixed as an upper bound, with the cofinal quantifiers of Theorem 38. One gets
\[
                  m_\xi=m_{\rm selected}\ge 2\log(52)/(512 R_*)            \tag{419}
\]
and equality of the separated tables. No uniform choice of which flux branch occurs is needed.

### A neutral version of the analytic change of one side

**PROVED.** Write \(N_0\) for (393) on the neutral subspace with its own trace denominator and \(H\) free slots. The following applies to every fixed \(H\ge1\). Suppress the other two lengths as in (404). At each cutoff choose the same center and let \(Z_0(X,Y)\) denote the neutral partition function with **time \(Y\)** and spatial side \(X\). It need not be symmetric. The ordinary unprojected function \(Z(X,Y)\) **is** symmetric. We have
\[
                  D^{-1}Z(X,Y)\le Z_0(X,Y)\le Z(X,Y)                       \tag{420}
\]
by (409) with no insertion. In the \(X\) direction \(Z_0\) is \(1/|A|^2\) times a positive counting trace. Indeed of the three independent temporal twists, two become static in the crossed frame. Fix them, sum the third to get \(|A|\) times a commuting projection as in (411) and take the direct sum of these restricted static transfers over the two choices of twist coordinates. For a given \(Y\) and the two suppressed lengths this list works for **all** \(X\). The normalization of the gauge projection in the slice integral is Haar probability. There is no extra factor per layer or per sector.

Take any sequence \(T\to\infty,\ b/T\to r>1\) with
\[
                           N_0(T,b)\longrightarrow0 .
\]
Then
\[
            N_0(Y,X)\longrightarrow0
                    \quad (X/T\to x>r,\quad Y/T\to y>1).                    \tag{421}
\]
Here arguments of \(N_0\), unlike \(Z_0(X,Y)\), put time first. To prove it use the **full** top \(\lambda_b\) and the same scaling as (405) on both partition functions, giving \(W,W_0\). This top is neutral. Indeed a positive continuous strictly positive-kernel transfer has a simple strictly positive top eigenfunction, fixed by every cut symmetry as in the proof cited at (408). Then (398) in the neutral sector yields \(1\le W_0(b,X)\le 2H\) for \(X\ge T\) eventually. By (420) and **ordinary** symmetry,
\[
                        1\le W(X,b)\le 2HD\quad(X\ge T).
\]
Thus every bound for \(W\) in (405) and the following secant argument holds with \(2HD\) in place of \(2H\). By (420), on the same open domain \(\mathcal D\) the logarithms of \(W_0\) are bounded on compacta as well. They are separately convex on the integer lengths, by the two trace representations. The extraction by secant slopes there gives a continuous positive limit \(W_{0,\infty}\).

For fixed \(y>r\) the sum bound in \(X\) at \(T\) controls the \(T\)-th powers of the crossed list by \(C|A|^2/i\) in decreasing order. The fixed divisor in front of the sum therefore preserves the locally uniform convergence and real analyticity in **\(x>1\)** of the limiting function. For fixed \(x>1\) the list in \(y>r\) has **unit** coefficients, controlled by the bound at \(b\) in place of \(T\) if needed. For \(x>r\) it represents the function even for \(y>1\), using the bound at \(T\). All these sum bounds follow from (405), symmetry of \(W\), and (420), with the linear scaling included in the individual powers. Consequently the same signed polynomial \(Q\) of the functions \(W_{0,\infty}(x,|C|y)\) as in (406) is analytic in \(x>1\) at fixed \(y>r\). It is a positive counting trace or zero in \(y>r\) at fixed \(x>1\). It vanishes on \(x=r,\ y>r\), since at the original side \(b\) the neutral top is normalized to one and (398)–(399) apply. If nonzero anywhere it would have a strictly positive finite order in \(x-r\) for every \(y>r\), concave and at least doubled at \(2y\) by (406). The same constant-integer contradiction proves identical vanishing. For \(x>r\) the time list now contains at most \(H\) nonzero slots even on \(y>1\). Positive limiting denominators give (421) on every subsequence, proving the claim.

### Completion of the aspect change

**PROVED.** Start at the cube of side \(b\), with \(T\to\infty,\ b/T\to r>1\) and \(N_0(T,b^3)\to0\). As after (406) take three steps in time ending at \(b\), using the two intermediate thirds rounded to integers. At each step change one spatial length from \(b\) to \(Lb\), using (421) in units of the previous time. The other two lengths are suppressed and may have changed in earlier steps. At each application the side to be changed is strictly longer than the previous time by a factor with limit greater than one, and the new time is strictly larger than the previous time by such a factor. Thus
\[
                N_0(b,(Lb)^3)\longrightarrow0 .                            \tag{422}
\]
For \(H=1\), \(s_0\to0\) implies \(N_0\to0\) since the maximum thermal probability tends to one. Conversely use (398), with just the first slot retained, to obtain \(s_0\to0\). If the asserted thresholds for the general version of (417) did not exist, there would be counterexamples with \(T\to\infty\), input tending to zero and \(b/T\) converging on the stated compact interval. This contradicts (422). This is an existence proof for the tolerance. It does not give permission to use any previously suggested numerical tolerance at aspect two.

**CITED for the large-aspect step.** Increase \(T_0\) so \(n_*\ge2^{70}\). By construction \(4\mid n_*\), \(\lfloor n_*/512\rfloor=b\). Apply `library/gap-solve9-astra62.md` 215–227, checked in `library/gap-solve9-check-opus.md` 158–186, then the finite part of the corrected argument cited for (416), specifically `library/cmtej-checkneutralprop-astra62.md` 66–83. This gives (418) for the Pfaffian trace above its top and hence the stated bounds on its neutral direct summand. These are previous results about one coupling at a time. No fixed physical length or continuum identification enters their use here.

**PROVED.** For (419) take \(X=Ph\) eventually larger than \(n_*\), which can now vary on the good pairs. The trace at \(X\) is bounded by the one at \(D_X/2\), and \(2^j>X/(2n_*)\ge P/(2\cdot512 R_*)\). The bounds are thus uniform in the required mesh-first order and give (408) at the stated rate. Apply Theorem 47. This answers the implication asked in row 731 even with row 732's stronger volume quantifier. It supplies **no** example of a qualifying size in the physical band. In particular it does not show that the implication is numerically more useful there than going directly to S1c.


## A direct propagation for every finite center

**ARGUED.** One can actually do the neutral step without any branch classification, parity of the lattice sides, Pfaffian identity or aspect-512 theorem. The price is a nonexplicit threshold. The crucial point is to put **two different rates** on a simultaneous list of inequalities. To keep the fast rate in the neutral sector it suffices to have a much slower one in all the other sectors. One crosses sufficiently long lengths to pay the difference. This was suggested by the uneven division of the available gain in B and E, and by the interpolation on a common set of places in S.

### Theorem 49. A bounded number of neutral levels and no other hypothesis on flux

**PROVED with the finite Wilson hypotheses of Theorem 47.** For any fixed finite central subgroup \(A\), \(H\ge1,\ 1<r_-\le r_+<\infty,\ a>0\), there are \(t_0>0,\ T_0<\infty,\ C<\infty\) with the following property. Constants can depend on those choices. For integer lengths at any \(\beta>0\), assume
\[
       T\ge T_0,\qquad r_-T\le b\le r_+T,\qquad
                         N_0(T,b^3)\le t_0 .                               \tag{423}
\]
Use \(H+1\) in the neutral exterior trace of (421). For every integer \(X>C b\) there is a time \(X/C\le u\le X/2\) so that on the spatial cube of side \(X\), ordering the neutral levels from 1,
\[
           \boxed{\quad
              \sum_{i>H}(\lambda_{i,0}/\lambda_0)^u
                         \le \exp(-a u/b).\quad}                            \tag{424}
\]
The top on this box is \(\lambda_0\). No estimate of any individual one of the first \(H\) energies other than maximality of the top is needed. At \(H=1\) this gives EV-STEP, with \(a\) arbitrarily prescribed **before** \(t_0,T_0,C\). At \(H>1\) the assertion permits extra neutral states at arbitrarily small energies.

With the same October input as in Theorem 47 and \(b/h\le R_*\) on the jointly good cofinal choices, (423) gives
\[
                       m_\xi\ge a/R_* \quad\text{for all }\xi .             \tag{425}
\]
For \(H=1\) the separated tables coincide. The assertion for larger \(H\) allows different phases. In particular one could use an arbitrarily small upper bound on the probability of \(H+1\) distinct outcomes of \(H+1\) draws **within the neutral ensemble** of one shape, without a small last fold there or in the full ensemble. The required tolerance depends on \(H\), which must be fixed.

### All sectors used in the proof

**PROVED.** Put one central twist on the crossing of the two chosen steps of each of the six coordinate planes, as in (409), with the other two coordinates free. In a chosen time frame write \(m\in A^3\) for the three spatial twists and \(z\in A^3\) for the temporal ones. For this proof let \(\sigma=(m,\chi)\), \(\chi\) a character of \(A^3\), and let 0 as a sector denote trivial values of both entries. Denote the unnormalized sector trace by \(Z_\sigma\). It is the Fourier coefficient in \(z\) of the ordinary integral \(J(m,z)\) at fixed \(m\). Indeed the static weights and the three commuting closure unitaries are exactly as in (411), with static twists in any spatial planes now permitted. Average against \(\overline{\chi(z)}\) to project onto that character. Commuting finite-order unitaries split the space by these projections, by the geometric sum for each cyclic generator. Thus \(Z_\sigma\) is a positive counting trace, allowing an empty list. Fourier inversion and a permutation of the six oriented sheets convert each \(Z_\sigma\) into a fixed linear combination of the sector traces in any other time frame. Reversing some plane conventions inverts the corresponding group elements. The coefficients are independent of all lengths and couplings and have bounded absolute sum in terms of \(|A|\) alone.

In every box, at every integer time \(v\ge3\), in units of the periodic top,
\[
     Y_\sigma(v):=Z_\sigma(v)/\lambda_0^v,\qquad
     0\le Y_{m,\chi}(v)\le Y_{m,1}(v)\le Y_0(v).                            \tag{426}
\]
The first upper inequality uses positivity of the individual \(J(m,z)\). For the second, sum over the three temporal twist coordinates. Choose any spatial direction \(i\) as the new time. Fix the other two temporal twists, which are now static. Summing the twist in plane \(3,i\) gives \(|A|\) times the projection to invariants for the cut in direction 3. The remaining closure twists, those of \(m\) incident on \(i\), give commuting unitaries. Removing them increases or preserves the real part of the trace against the positive operator, by diagonalizing the commuting operators or by the unitary bound. Repeat for the remaining spatial directions. This gives precisely the sum with \(m=0\). This is the extension of `library/gap-solve9-astra62.md` 48–53 to finite central subgroups. Sending \(v\) to infinity on this fixed box proves that every sector eigenvalue is at most the periodic top. The proof of (426) uses no involution assumption.

Put \(d=H+1\) and
\[
       E_\sigma(v)=e_d\big((\lambda_{i,\sigma}/\lambda_0)^v:i\ge1\big).
\]
Here **all** top normalizations are by the periodic top on the relevant spatial box. Equation (399) holds separately for each \(\sigma\). If \(E_0(v)\le\theta=2^{-H}/d!\), then (398) and (426) give \(Y_\sigma(v)\le2H\) for every \(\sigma\). We shall also use
\[
        \sum_{i>H}(\lambda_{i,\sigma}/\lambda_0)^v
                           \le (d!\,E_\sigma(v))^{1/d}.                    \tag{427}
\]
In the expansion over ordered distinct indices, after any fewer than \(d\) choices the available mass is at least this tail, including on the first draw. This proves (427) even for a sector with no eigenvalue at the full top.

### The two rates

**PROVED.** Fix \(0<c<d\log(d/H)\), then choose \(f>c\) so \(f/d>a\). The following suffices on a finite list of spatial boxes. Choose an even integer \(A_*\ge2d\) with \(A_*/(4d)\ge f/c\). There will be constants \(K\ge1\) and \(B_*>A_*\), depending on these choices and \(H,|A|\), independent of the base time \(V\) and of \(b\). Use the integers
\[
         \mathcal I=\{2,4,\ldots,2d\}\ \cup\
                             \{A_*,A_*+1,\ldots,B_*\}.
\]
For the moment take \(A_*\) also large enough that the first set is below \(B_*\). We will enlarge this sample set slightly for closure under doubling. Suppose at time \(V\) on every spatial triple \(V\mathbf l\) in that set one has
\[
                 E_0(V)\le K^{-1}e^{-f V/b},\qquad
           \max_\sigma E_\sigma(V)\le K^{-1}e^{-c V/b}.                    \tag{428}
\]
Then these same bounds with time \(2V\) hold after doubling the spatial sides. They also hold at \(2V\) on all triples in the new interval \((B_*V,2B_*V]\) in each coordinate.

Here are the details, including the constants needed for uniformity. In (400) take the sample start \(A_*\). Write \(J=|A|^6\) for the number of sectors and take
\[
       M=\sum_{\pi\in S_d}(JH)^{c(\pi)},\qquad B_*=A_*+M .
\]
Use as the actual \(\mathcal I\) the displayed set together with all repeated doubles of its members that are at most \(B_*\). This is a finite set contained in \([2,B_*]\) and every doubled member either belongs or lies in the new interval. The constants in (400) use \(A_*,B_*,M\). No larger original grid is needed.

As in (401) allow old sides \(V\mathcal I\) and sides in the new interval. At time \(U=2V\), on all-old triples (399) supplies bounds \(K^{-2}e^{-fU/b}, K^{-2}e^{-cU/b}\). Induct on the number of new sides. Suppose at all earlier stages the respective bounds are
\[
                  \delta_0=h_* e^{-f U/b},\qquad
                  \delta=h_* e^{-c U/b},\qquad 0<h_*\le1 .
\]
Both are to be sufficiently small in a way specified below. Fix the other two sides, which can include the previously changed ones. In the new direction \(x\) write \(\Lambda\) for the periodic top with the remaining sides \(U\) and those other two. For \(j=1,\ldots,d\), form
\[
                  z_{j,\sigma}(x)=\Lambda^{-jx}Z_\sigma(jU,x).
\]
In the crossed direction, let \(\mu_{j,\rho,i}\) be the eigenvalues in sector \(\rho\) with remaining side \(jU\). Each is at most the crossed periodic top \(\mu_{j,*}\le\Lambda^j\) by (426) and the full trace inequality preceding (401). Use the crossed linear combination proved above. Replace the sum of powers in each of its sectors by the first \(H\), denominators still \(\Lambda^j\), calling the result \(p_{j,\sigma}(x)\).

For every sample or output \(x\) in \([A_*V,2B_*V]\) the crossed spatial side \(jU=2jV\) is old. Thus the estimates at the preceding stage apply there at time \(U\). With \(\delta\le\theta\), all the normalized traces at \(U\) are bounded by \(2H\). The omitted sum after scaling and raising to \(x/U\) is bounded by
\[
           \big[(d!\,\delta)^{1/d}\big]^{x/U}
                  \le\delta^{A_*/(4d)}\le\delta_0                          \tag{429}
\]
if \(\delta\le (d!)^{-2}\). We used \(x/U\ge A_*/2\) and \(h_*\le1\). This is where a weaker bound in all twisted sectors gives even the **stronger** accuracy in the neutral calculation. If \(C_1\ge1\) bounds the absolute row sums of the change of frame, then \(|p_{j,\sigma}|,|z_{j,\sigma}|\le 2H C_1\) and \(|p_{j,\sigma}-z_{j,\sigma}|\le C_1\delta_0\).

Use (393)'s signed cycle polynomial without denominators on the \(z_{j,\sigma}\) and separately on the \(p_{j,\sigma}\). The first value is
\[
          Q_\sigma(x)
           = e_d\big(\lambda_{i,\sigma}(x)^U/\Lambda^x:i\ge1\big)
           = t(x)^d E_\sigma(U,x),\qquad
                     t(x)=\lambda_0(x)^U/\Lambda^x .
\]
The second value differs by at most \(C_2\delta_0\), where \(C_2=d C_1(2HC_1)^d\) suffices by telescoping. It is a sum of at most \(M\) exponentials with bases in \((0,1]\) as a function of \(x/V\), since the individual bases are the \(V\)-th powers of \(\mu_{j,\rho,i}/\Lambda^j\) or their products. Omit zero entries. Complex coefficients are allowed in (400) since only interpolation of the *real* power function in the bases is used. At the samples \(x/V=A_*+l,\ 0\le l<M\), one has \(t(x)\le z_{1,0}(x)\le2HC_1\). Thus \(Q_0\) is at most \((2HC_1)^d\delta_0\) and every \(Q_\sigma\) at most \((2HC_1)^d\delta\) there. Equation (400) gives at the outputs
\[
            Q_0\le C_3\delta_0,\qquad
        \max_\sigma Q_\sigma\le C_3\delta,\qquad
           C_3=C_2+L\big(C_2+(2HC_1)^d\big).                                \tag{430}
\]


The lower bound for the top at the output needs care. The **full** trace divided by \(\Lambda^x\) is at least one by the crossed periodic top at \(j=1\). Hence \(z_{1,0}(x)\ge1/D\) by (420). If \(C_3D^d\delta\le\theta\), then \(N_0(U,x)=Q_0(x)/z_{1,0}(x)^d\le\theta\). Equation (398) in the neutral sector implies \(z_{1,0}(x)\le2H t(x)\). In particular \(t(x)\ge1/(2HD)\). Dividing (430) by \(t(x)^d\) therefore costs a fixed factor in either estimate.

Take \(K_0=\max(1,(2HD)^d C_3)\) and
\[
           K\ge\max\{K_0^3,\theta^{-1},(d!)^2,C_3D^d/\theta\}.
\]
Use \(h_*=K_0^l/K^2\) after \(l=0,1,2\) sides have changed. It is at most \(1/K\), so every smallness requirement above holds. After at most three changes the bounds have prefactor at most \(1/K\). This proves (428) at the next scale and on the new interval, without any smallness requirement on the first \(H\) eigenvalues in a crossed trace.

### Initialization and the continuum conclusion

**PROVED.** Take \(V=k b\) for a sufficiently large fixed integer \(k\) chosen as follows. In any counterexample sequence with \(T\to\infty,\ N_0(T,b^3)\to0\), pass to a subsequence with \(b/T\to r\) and apply (421) three times as in (422), now with the three distinct fixed factors \(k l_i>1\), allowing repetitions. This gives
\[
                E_0(b,V\mathbf l)\to0,\qquad
                Y_0(b,V\mathbf l)\le H+o(1)
\]
for all the finitely many triples, by (398) and the bound one on each leading weight. The first bound of (428) follows for any such fixed \(k\) from (399). For the second, (426) gives \(Y_\sigma(b)\le H+o(1)\). Each product of \(d\) distinct weights at time \(b\) is at most \(((H+o(1))/d)^d\) by the arithmetic-geometric mean. The sum of products is at most \(Y_\sigma(b)^d/d!\). Hence
\[
         E_\sigma(k b)\le
              \frac{(H+o(1))^d}{d!}\left(\frac{H+o(1)}{d}\right)^{d(k-1)}.
\]
Since \(c<d\log(d/H)\), choose \(k\) so that the right side with the errors omitted is strictly less than \(K^{-1}e^{-ck}\). This choice precedes the sequence. Then (428) holds eventually in every such sequence. Failure of a uniform choice of \(t_0,T_0\) for initialization would give a counterexample sequence of this very kind. This proves existence of the constants.

For \(B_*2^m V<X\le 2B_*2^m V\), set \(u=2^{m+1}V\). The conclusion on the new interval gives \(E_0(u,X^3)\le K^{-1}e^{-f u/b}\). Equation (427), \(K\ge d!\) and \(f/d>a\) give (424). We have \(1/B_*\le u/X<2/B_*\le1/2\), and one can take \(C=B_* k\), increasing \(A_*\) if necessary at the outset. This proves the finite assertion directly.

**PROVED.** In the October application take \(X=Ph\). Every neutral level after the first \(H\) is at least \(a/R_*\) above the top in physical energy by its term in (424). Their total thermal probability is at most \(e^{-a P/R_*}\), by raising the sum in (424) to \(X/u\), using full denominator at least one in top units. For \(H=1\) apply (408). For \(H>1\) the following short argument avoids a possible difficulty about phase weights with only neutral columns available.

Pass to the same subsequences as (412). For each of the at most \(H\) retained neutral slots take limits of its energy above the top in \([0,\infty]\), padding missing slots at infinity. Such limits can be included in both the mesh and period extractions. Write \(\mathcal F\) for the finite set of the resulting energies in \((0,a/R_*)\). For any fixed positive-time smeared word \(B\) as there use the **uncentered** version of (414). At each fixed integer \(t\), initial slots \(j\) whose thermal probabilities tend to zero contribute zero in the limit, by the four-copy inequality after (414). The same applies to the entire tail of initial slots. Thus only the first \(H\) initial slots with limiting energy zero above the top need be kept. Indeed a fixed positive energy costs an exponential of the physical period. One may implement this restriction after the two limits using the finite list of limiting energies and a small positive separation from its nonzero members.

For these remaining columns the finite positive measures in \(r_i/r_j\), with masses \(w_j r_j^{-2b'}|V_{ij}|^2\) for slab width \(b'\), have bounded total mass and support eventually in \([0,2]\) since the excess energies of the initial slots go to zero. Each such measure has no limiting support in
\[
              \{e^{-E}:0<E<a/R_*,\ E\notin\mathcal F\}.
\]
Indeed each compact subinterval there avoids the finitely many limiting energy ratios and the entire tail for all sufficiently late good pairs. Taking subsequences as needed, their combined limiting moments at \(t=0,1,\ldots\) are exactly the moments of the neutral phase integral of the spectral measures of \(e^{-H_\xi}\) on \(v_\xi(B)\), by (412), (414). Polynomial approximation on \([0,2]\) identifies the measures. The finite set of limiting energies can be fixed before considering \(B\) by further subselection, so the same exclusion holds for all such words. Here one may equivalently take a diagonal sequence realizing the countably many fixed moments and recorded limiting energies, first selecting the periods, then sufficiently fine good meshes at each.

By (407), full support, continuity of the word Gram entries and uniform approximation of continuous heat tests, the excluded open spectral set has zero projection on these vectors at **every** character. Pass to the total domain by the argument after (332). A joint spectral point with energy strictly between 0 and \(a/R_*\) would supply an interval of such energies by Lorentz covariance. For positive timelike momentum use boosts along the spatial momentum or any axis at rest, and for a null momentum use boosts along it. One can stay in the open energy window and avoid the finite set. If the energy projection in the window is nonzero there is such a joint support point, by the spectral theorem. This contradiction proves (425). It permits finitely many extra near-zero modes without assigning any of them to a chosen phase by hand.

**ARGUED.** The use of (407) is substantive even though it costs only a constant. Without it a conclusion restricted to neutral columns could leave the selected phase outside the lower bound. The use of (429) is also essential in this proof. Directly asking for rapid decay in twisted static sectors would put back part of the unknown seed. The all-group proposition above concerns a finite central subgroup of the given matrix group, including the trivial one. It involves no transfer of Wilson pressures to another global form.


## What a nearly empty neutral trace forces at that very shape

**CITED.** Compare the two \(SU(2)\) alternatives in `library/gap-solve9-astra62.md` 111–148 and its short-time-count variation at 209–211. Those arguments use a time much smaller than the side and a vanishing derivative of forbidden coefficients, with compensated magnetic translations. In the case of a trace actually tending to its vacuum term, the following different argument works up to **any fixed aspect strictly above one**. It describes all finite central subgroups. It is independent of the large-volume propagation step of Theorem 49.

### Theorem 50. Subgroup description of all the limiting twists

**PROVED.** Suppose \(T\to\infty,\ b/T\to r>1\) finite and
\[
                       s_0(T;b^3)=Y_0(T;b^3)-1\longrightarrow0 .            \tag{431}
\]
Keep \(A\) fixed, and let \(\lambda_b\) be the periodic top on \(b^3\). On any subsequence there is a further subsequence and a subgroup \(B\subset A\) such that at *every* sequence of times \(v/T\to y>1\) one has
\[
 \begin{split}
    J(m,z;b^3,v)/\lambda_b^v &\longrightarrow
        |A/B|^3\,{\bf1}_{\{m\in B^3,\ z\in B^3\}},\\
    Y_{m,\chi}(v;b^3)&\longrightarrow
                   {\bf1}_{\{m\in B^3,\ \chi\in(B^\perp)^3\}} .             \tag{432}
 \end{split}
\]
Here \(B^\perp\) is the subgroup of characters trivial on \(B\). In a sector with limit one **one individual level** accounts for this limit. The group \(B\) is the set of central elements for which the ratio of the integral with a single sheet to the ordinary integral tends to one at the cube \(b^4\). In particular for \(SU(2)\) one obtains the two previous alternatives, without any side divisibility requirement. This is a necessary pattern, with no assertion that the hypotheses are attained in either branch.

### Counting multiplicities in one direction while varying a power continuously in the other

**PROVED.** Return to the limit \(W_{0,\infty}(x,y)\) in (421) with \(H=1\) and the other lengths both \(b\). At every \(x>1\) the ordinary time list has exactly one nonzero slot for \(y>r\), by the zero-order argument there and positivity. Thus \(W_{0,\infty}(x,y)=f(x)^y\) for some \(f(x)>0\). At fixed \(y>r\) the function
\[
                           |A|^2 f(x)^y                                   \tag{433}
\]
is a counting trace in \(x>1\), since we retained the exact divisor in the crossed formula (420). This is stronger than being a Laplace transform of a positive measure.

Fix \(y_0>r\) and take \(x\to\infty\). The leading base and coefficient of the trace at \(y_0\) give \(f(x)=c\,g^x(1+o(1))\) with \(c,g>0\). Leading coefficients for all \(y>r\) must therefore be \(|A|^2 c^y\). Since they are positive integers, continuity gives \(c=1\). If there is a second distinct positive base at \(y_0\), for \(0<\rho<1\) its ratio to the top, the next term of \(f(x)/g^x\) has the form \(a\rho^x+o(\rho^x)\), with \(a>0\). These expansions follow by factoring out the base under consideration and using summability at any fixed smaller positive allowed power for dominated convergence. At each \(y>r\) the next coefficient of (433) would then be \(|A|^2 ya\), again a positive integer. This is impossible. Thus \(f(x)=g^x\) exactly. The top normalization and (431) give \(f(r)=1\), so \(g=1\).

Consequently \(W_{0,\infty}=1\) for \(x>1,\ y>r\), and also for \(x>r,\ y>1\) by the time representation. At the actual time \(Y=b\) pass to a further subsequence of the crossed lists. The bound at \(X=T\) is still available. Their limiting counting trace in \(x>1\), including the divisor, equals one for \(x>r\) by the second domain. It thus equals one throughout \(x>1\) by analyticity. In particular the direct sum before division has exactly \(|A|^2\) nonzero limiting bases, all equal to one. Indeed a positive counting trace constant on that interval has top base one and no smaller positive bases, by taking \(x\to\infty\). This step avoids using continuity of a two-variable limit at a corner not covered by its construction.

### Determining which sectors survive

**PROVED.** Use additive notation for \(A\) and write 0 for the trivial character as well. Now work at the **symmetric cube**. Extract common limits of its finitely many sector weights and twist ratios, and of the sorted lists of \(T\)-th powers in each sector. The latter are bounded in sum by (426) and (431), so at any power strictly greater than one the tails are uniformly summable. In a chosen time frame index the three static twists \(m_i\) by the spatial direction orthogonal to their planes. Write \(X_{m,\chi}\) for the limiting sector weights at \(b\). For each spatial coordinate \(i\) we have
\[
    m_i=0,\quad\chi_i=0
       \quad\Longrightarrow\quad X_{m,\chi}\in\{0,1\},\qquad
                 \sum_{m_i=\chi_i=0}X_{m,\chi}=|A|^2 .                      \tag{434}
\]
Indeed use \(i\) as the original time axis of (433) and the chosen time as its crossed spatial direction. The other two twists from that star range over the two spatial planes containing \(i\) in the chosen frame. The crossed cut projects only the \(i\)-th electric character to zero. The other two characters are free. This gives exactly the sum in (434), including all slots, by the preceding paragraph. At most one unit slot in any one sector is possible by (426) and (431). Permutation of axes allows all three applications at the same cube. Inversions of oriented twists preserve all zero and subgroup restrictions below.

Let \(p(m,z)\) be the limit of the twisted integral divided by the ordinary integral. It lies in \([0,1]\). Deleting all twists containing one coordinate can only increase \(p\), by the commuting unitary bound in that frame. In particular \(p\) is at most the ratio for any single edge of its six plane coordinates, by deleting the other two axes. Write \(q(a)\) for that single-plane ratio at value \(a\in A\). The cube symmetries and reflection give the same real \(q\) on all such planes and either orientation. On the temporal star \(p(0,z)\) is the expectation of \(\chi(z)\) under the limiting distribution of periodic electric sectors, by Fourier inversion. Thus
\[
                         B=\{a\in A:q(a)=1\}
\]
is a subgroup. In fact \(a\in B\) iff every character of positive probability is one on that element in the indicated coordinate, since a convex combination of unit phases equals one only when each contributing phase equals one. This argument also shows \(p(0,z)=1\) for \(z\in B^3\).

Fix \(i\) and an index from (434) with weight one. Equality holds throughout
\[
                            X_{m,\chi}\le X_{m,0}\le X_{0,0}=1 .
\]
Fourier inversion with nonnegative integrals implies \(\chi(z)=1\) whenever \(p(m,z)>0\). Since \(m_i=0\), all possibly nonzero static planes contain \(i\). The second inequality was obtained in (426) by deleting their twists after summing the temporal coordinate \(z_i\), for **each** fixed choice of the other two \(z\)'s. All the differences in this operation were nonnegative and their sum vanishes in the limit. Hence
\[
               \sum_{a\in A}p(m,z'+a e_i)
                    =\sum_{a\in A}p(0,z'+a e_i)\quad(z'_i=0),              \tag{435}
\]
where \(a e_i\) denotes the tuple supported at \(i\). No choice of a seam depending on a sign is made.

At \(z'=0\) we have \(p(m,a e_i)\le q(a)\) term by term, so equality holds for every \(a\). In particular \(p(m,0)=1\) forces both static entries into \(B\), and \(\chi_i\) is trivial on \(\{a:q(a)>0\}\). For \(k\ne i,\ z'=b' e_k,\ b'\in B\), the right side of (435) is positive since its \(a=0\) term is one. Some \(a\) on the left therefore gives \(p(m,z'+a e_i)>0\). This implies \(q(a)>0\), so \(\chi_i(a)=1\), and then \(\chi_k(b')=1\). It follows that all the unit slots in (434) are among
\[
       m_i=\chi_i=0,\qquad m\in B^3,\qquad \chi\in(B^\perp)^3 .
\]
There are exactly \(|B|^2|A/B|^2=|A|^2\) such indices, by decomposing the finite abelian quotient into cyclic factors. Thus every one occurs.


In particular all periodic electric characters supported in one coordinate with value in \(B^\perp\) have \(X_{0,\chi}=1\), by using a different \(i\). This forces \(q(a)=0\) for \(a\notin B\), since a character of \(A/B\) separates any such element from zero. Hence \(p\) vanishes if **any** plane value is outside \(B\). When \(m\in B^3\) has a zero coordinate, \(X_{m,0}=1\) forces \(p(m,z)=1\) for every \(z\in B^3\). Indeed the sum over all \(z\) equals \(\sum_z p(0,z)=|B|^3\), its maximum given the just-proved support. If all three static entries are nonzero in \(B\), the ratios \(p(m,0)\) and \(p(m,b' e_k)\), \(b'\in B\), still equal one. Read in the frame with \(k\) as time. Among the three new spatial twists there is at most the one on the two old spatial axes different from \(k\). The previous case applies. Now \(p(m,z)/p(m,0)\) is a characteristic function of a probability on electric characters, by positivity of the sector traces for that static twist. Its value one on the three copies of \(B\) gives value one on \(B^3\). This proves the full indicator claim at the cube.

Averaging over the temporal star gives \(Z_0/Z\to |B|^3/|A|^3\), while \(Y_0(b)\to1\). Fourier inversion now gives (432) at \(b\). To change \(b\) to \(v\) as in the statement, use \(\sum_i(\lambda_{i,\sigma}/\lambda_b)^T\le1+o(1)\) by (426). On any subsequential list of these weights, a sum of \(r\)-th powers equal to one requires exactly one limiting weight one. Indeed \(r>1\) and all entries are at most one. A sum zero requires no positive limiting weight. The same conclusions therefore hold at every exponent tending to \(y>1\), by the \(C/i\) tail bound. This completes the proof of Theorem 50.

**PROVED, another implication when \(A=B\oplus C\).** In this case use
\[
                   Z_C= |C|^{-3}\sum_{z\in C^6}J(z) .                      \tag{436}
\]
It is symmetric and a positive counting trace in every axis, summing the \(C\)-invariant sectors over the static \(C\)-twists. It contains the ordinary \(A\)-neutral block and its top, and (426) bounds all other tops by that same top. Only the identity term of (436) survives in (432), with \(|A/B|=|C|\). Thus \(Z_C/\lambda_b^v\to1\) for any \(v/T\to y>1\). In particular at \(b=2T\), one can use a rational aspect strictly between one and two, with integer lengths on a suitable subfamily, or use (421) first to choose a side divisible by the desired numerator and a slightly longer time. This provides a symmetric seed without the wide-box theorem. Existence of a complementary subgroup is automatic for elementary abelian \(A\), by extending a vector-space basis. There is no such general splitting assumption in Theorem 49.

**ARGUED.** This calculation compares two integer invariants. First a zero has integral order while one of the lengths ranges continuously. Then the multiplicity of the first subleading term would have to vary continuously through integers. The second comparison uses the denominator that prevented direct contraction. It is another example where retaining the exact arithmetic of the unwanted reading improves the result. Neither comparison tells us the size of a nonzero neutral thermal trace at a chosen physical length.


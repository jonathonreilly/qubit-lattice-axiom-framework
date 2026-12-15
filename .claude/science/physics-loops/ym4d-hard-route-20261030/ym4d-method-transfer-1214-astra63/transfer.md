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


# Phase X · Where I would attack the Yang–Mills gap

**My choice is to work backwards from the last time fold of the untwisted SU(2) partition function.** I would first test a way of allowing large interactions inside a time slab. It bounds how much a single spatial slice can respond to the slab on either side. It makes a numerical prediction on an eight-site spatial period at coupling 17/20. I would use the result to decide whether to attempt a comparison of the original and modified seams of the slab. The comparison at a bounded physical length is the major unsolved problem.

**Keep S1–S16 under r8.** This is a proposed way to supply S1a. The fixed-box result below is a hand argument for a restricted class. It has no independent check yet. I have no proof of a physical entrance, no change to either band endpoint and no claim of a mass gap.

## Source checkpoint

The lane in this report is `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/`. Row numbers refer to its `FINISH.md` and library paths are relative to that lane. Committee paths are relative to `~/ym4d-lead/committee/`. I used the local checkout at `71b7461228e3222559b949f4654560248b940f27` through row 2434. During writing the local checkout advanced to `5ebca609dbf6c1aa1a4cd2b873605cce3bb7308c`. Its only lane change was to append the three dispatch rows 2435–2437. I checked those against the Phase X instructions and `prompt-X-codex.txt`. Row 2437 is running. I have used no result from it.

Open obligations in descending order of difficulty are transport of the pressure through the physical crossover, a slice estimate with spatial plaquettes present, and an independent check of the Haar calculation. A fit of the plaquette coefficient alone leaves the first obligation untouched. The immediate decision is whether the second has enough margin to justify a proof attempt.

## What has to cross the scales

The spectral question is whether low-energy gauge-invariant states survive at arbitrarily small **positive physical energy** in the same vacuum representation in which we construct the fields. A positive gap on one finite lattice, a short range for one glueball channel, or a running coupling cannot answer that. Even control of the second eigenvalue leaves a multiplicity problem if we use a thermal trace to pass to the limit. The trace is a sufficient strategy. A direct proof on a total set of physical vectors can avoid the counting problem.

I would keep SU(2) first. It has a concrete transfer operator, a manageable representation ring, and both a full-field and a scalar line of attack in the record. I would spend the group's special structure on estimates and keep the final spectral argument as general as possible. [Jaffe and Witten, §§3–5 and §6.1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) ask for nontrivial quantum Yang–Mills and a positive mass gap for each compact simple group. The excitation need not be an isolated particle. A proof of confinement would be valuable, but I would not put it on the critical path.

**The quantitative target I would try to prove.** Use probability Haar per link, one factor \(\exp[-\beta(1-\operatorname{Re\,tr}U_p/2)]\) per geometric plaquette, periodic untwisted boundary conditions and unnormalized integrals. Let \(F=\log Z\). Put

\[
 h(D)=2F(D,(2D)^3)-F((2D)^4),\qquad
 \Phi_2(D)=16F(D^4)-F((2D)^4).
\]

Fix one October SU(2) construction witness and refinement. Seek one finite \(R>0\) such that for cofinally many refined periods \(P\), at arbitrarily fine jointly good meshes \(N\) **for each such \(P\)**, one has

\[
 3\le D,\qquad 2D\le\min(R/a_N,P/a_N),\qquad h(D)\le1/100.
 \tag{1}
\]

Here \(a_N=1/d_N\). Use the same positive \(\beta_{N,P}=C.\mathrm{path.beta}\ N\ p\ N\) on both auxiliary shapes and all comparison rectangles. The mesh limit comes first. \(D\) may depend on the pair. The factor two reserves space for the output seed.

**Why this target.** With \(T\) on \((2D)^3\) and its leading eigenvalue \(\lambda_0\), \(h\) is minus the log purity of \(T^D/\operatorname{Tr}T^D\). If the full excited sum \(\theta=\operatorname{Tr}(T/\lambda_0)^D-1\) is at most \(1/200\), then \(h\le2\log(1+\theta)\le1/100\). Rows 2431/2434 give \(\Phi_2(2D)\le68h(D)^2\) in this range. The four last folds agree **in the original isotropic Wilson theory**. This is what allows us to do just one time direction in a possibly anisotropic calculation below. Conversely \(h(D)\le\Phi_2(D)\) by the fold telescope. Thus the improvement is real at one box. With the physical radius free, either entrance gives the other after at most one doubling on a cofinal tail.

S12 then squares a sufficiently small defect under doubling. Subject to the October declarations, transfer and reconstruction hypotheses of S10, the mesh-first propagation yields a simple vacuum, a nonzero excitation and \(m\ge\log(10/7)/(2R)\) on the registered fields of the selected theory. The open step is to get below the threshold before the lattice side in physical units escapes to infinity.

Sources for (1) and its use are rows 2361/2363, `library/cmtev-skeleton-r1.md` S1a, S10 and S12, rows 2431/2434, `library/cmtew-crux-fable-5-2.md` §§2–4 and `library/cmtew-crux-fable-5-2-check.md` lines 74–85, 130–163, and rows 2245/2260/2274, `library/cmteh-thermalport-astra62.md` lines 5–9, 246–256, `library/cmtei-checkthermalport-opus.md` and `library/cmtei-selectedfields-opus.md` §7. I use the conditional hand implications at their stated scope.

## A calculation worth doing now

The open question I would put to a model is about **one three-dimensional Gibbs law with a fixed external field**. This is a proposed strong-coupling estimate for effective actions. Its importance is the freedom it gives to the law in the middle of the slab. No truncation to a fitted Wilson action there is required.

### The slice test

Let \(G\) be the nearest-neighbor spatial torus \((\mathbb Z/8)^3\) with one orientation of each edge. Write \(x(g)=\operatorname{Re\,tr}(g)/2\), \(k_s(g)=e^{s x(g)}/\int e^{s x}dg\), and \(\nu_b(dA)\propto e^{b\sum_p x(A_p)}dA\) on its spatial links. For a fixed array \(U\) of spatial links define

\[
 Q_U(A)=\int\prod_{e=xy} k_s(A_e g_y U_e^{-1}g_x^{-1})\,\prod_x dg_x,\qquad
 f_U=Q_U/\nu_b(Q_U).
\]

All Haar measures here are probabilities. This is the exact average over the temporal links of one layer. My first conjecture is

\[
 \boxed{\quad \sup_U \log\frac{\nu_b(Q_U^2)}{\nu_b(Q_U)^2}\le 1/16,
             \qquad b=s=17/20 .\quad} \tag{2}
\]

The spatial period 8 counts **coarse lattice sites**. It specifies no physical length. The proposed strength exceeds the recorded bare endpoint. The conjecture concerns a fixed slice and a positive density, with the denominator inside the test. It says nothing about thermal traces along the cutoffs by itself.

### What (2) buys exactly

**Hand implication, cross-check requested.** Let \(\pi\) be any symmetric probability on pairs \((U,V)\), including a measure supported on \(U=V\), and on \(L^2(\nu_b)\) set

\[
 K=\int |f_U\rangle\langle f_V|\,d\pi(U,V).
 \tag{3}
\]

One may multiply \(K\) by the same positive scalar each time it is used. Any finite positive symmetric weight on the two inner faces can be incorporated by absorbing \(\nu_b(Q_U)\nu_b(Q_V)\) into that weight and normalizing it. This admits strong, long-range, many-link couplings within the slab. It assumes that **all** communication between successive slabs goes through the displayed common slice. An extra variable transmitted alongside it is outside the hypothesis.

The integral is trace class by the rank-one trace norm formula. Symmetry gives self-adjointness. In the displayed normalization \(\langle1,K1\rangle=1\) and \(\|K\|_1\le e^{1/16}\le16/15\). Take a largest eigenvalue \(\lambda_0\ge1\). The sum of absolute values of all other eigenvalues is at most \(1/15\). In particular, without assuming positivity of every eigenvalue,

\[
 2\log\operatorname{Tr}K^2-\log\operatorname{Tr}K^4
 \le 2\log\left(1+\sum_{i>0}|\lambda_i/\lambda_0|^2\right)
 \le 2/225 .
 \tag{4}
\]

This leaves \(1/1000\) of safe error in the log combination since \(2/225+1/1000=89/9000<1/100\). The proof also works with an average of \(\|f_U\|_2\|f_V\|_2\) under the **reweighted** \(\pi\) at most \(16/15\). Thus a bad external field would have a sharply limited consequence.

For an exact check on the geometry use the unnormalized kernel \(\int Q_U(A)Q_U(B)\nu_b(dU)\). Inserting a complete intermediate spatial layer gives the two-step transfer on \(L^2(\nu_b)\). A ring of two such kernels has four time layers and a ring of four has eight. Each spatial slice appears once and every temporal bond is integrated. Link and slice normalization constants are powers of a common scalar and cancel in (4). At \(s=b\) these are precisely the two Wilson shapes for \(h(4)\). More generally one can integrate out any fixed positive symmetric middle transfer between these two layers. In an ordinary time strip of length at least two with unchanged spatial graph, removing the two end layers leaves exactly such a middle law, including its spatial weights. The wider class (3) is the reason to do the calculation. A single additional bare value by itself would have little value for the gap.

**Relation to the record.** Row 1600, `library/gap-wmix-solve-fable.md` lines 157–178, uses the relative variance of the kernel under two independent slices. Here one end is arbitrary, normalization is conditional on that end, and the two-step factorization allows the entire middle law to change. I claim no ordering between the two tests. Rows 2092/2107/2115, `library/gap-cells-carbon.md` §3, `library/gap-cells-check-astra62.md` and `library/gap-cells-repair-astra62.md` lines 42–60, document why counting only simple fundamental loops would be dangerous. The mixed paths with labels \(1,1,2\) already have nonzero weight. The proof below uses every representation and every admissible pairing. I found no proof of (2) in the material I checked.

### A control case with a margin

**Hand derivation for \(b=0,\ s=17/20\).** I get \(\sup_U[\nu_0(Q_U^2)-1]<1/16\). This calculation has no simulation input. I have not run Lean or had the argument reviewed. The first check brief asks for a separate derivation and arithmetic receipts before relying on it.

1. **Square the gauge average before bounding anything.** Haar gives \(\nu_0 Q_U=1\). In the square, change the spatial links to remove the first set of vertex gauges. Convolution on every link leaves a single vertex integral with edge function \((k_s*k_s)(U_e g_y U_e^{-1}g_x^{-1})\), up to inversion. Label the irreducibles by highest weight \(n=0,1,\ldots\), \(d_n=n+1\). With \(\chi_n(\theta)=\sin((n+1)\theta)/\sin\theta\), the edge coefficients of \(k_s\) are \(d_n r_n\) where \(r_n=I_{n+1}(s)/I_1(s)\). Indeed integrating the character against \((2/\pi)e^{s\cos\theta}\sin^2\theta\) gives \(I_n-I_{n+2}=2(n+1)I_{n+1}/s\), before dividing by the constant coefficient. The identity follows by integrating the derivative of \(e^{s\cos\theta}\sin((n+1)\theta)\). Convolution replaces \(r_n\) by \(r_n^2\) by matrix orthogonality. In the positive series for \(I_m\) the \(j\)-th term is \((s/2)^{2j+m}/[j!(j+m)!]\). Comparing to \(I_1\) term by term gives
   \[
   d_n r_n^2\le\frac{(s^2/4)^n}{(n+1)!\,n!}\le\frac{z^n}{n!},\qquad z=s^2/8=289/3200 .
   \]
   These bounds also give absolute convergence on the finite graph.

2. **Keep the vertex constraint.** For fixed labels the character integral without the edge coefficients is a trace on the tensor product of the edge representation spaces. Orient from black to white on this even torus. The black vertex integrals give a tensor product of invariant projections, and the white ones give a second such product conjugated by the tensor product of the \(U_e\) matrices. This follows by putting the two factors of each character trace on the corresponding sides of the bipartition. Inverses cause no change in the Haar averages. By Hilbert–Schmidt Cauchy–Schwarz its absolute value is at most \(\prod_v\sqrt{m_v}\), with \(m_v\) the dimension of the invariant space at \(v\).

   Give edge \(e\) exactly \(n_e\) distinguishable strands. The number of pairings of incident ends at \(v\) with no pair from the same edge is at least \(m_v\). To see this, multiply the incident characters in a fixed edge order. The sine formula gives \(\chi_a\chi_b=\sum_{i=0}^{\min(a,b)}\chi_{a+b-2i}\). Every path of intermediate labels ending at zero gives a pairing. When label \(b\) arrives, pair its first \(i\) ends with the first \(i\) still unmatched earlier ends in a fixed order. Retain the others. The resulting pairing determines the number paired backwards at each step and hence the path. This also covers \(m_v=0,1\). Thus the number of local pairings majorizes \(\sqrt{m_v}\).

3. **Count all pairings together.** Each configuration splits into unoriented cycles without immediate reversal, including at the closing step. Let \(N_k\) count oriented cyclically nonbacktracking closed walks of length \(k\) with marked start on the torus. The sum with edge prices \(z^{n_e}/n_e!\) and all local pairings, including the empty configuration, is
   \[
       \exp S,\qquad S=\sum_{k\ge4,\ k\ {\rm even}}\frac{N_kz^k}{2k}.
   \]
   For an ordered list of rooted oriented walks, assigning the distinct edge labels to the occurrences gives \(\prod_e n_e!\) choices. Conversely a labelled pairing with \(j\) cycles is read in \(j!\prod_i(2k_i)\) ways, since each occurrence carries its own strand label. This double count includes repeated walks and intersecting cycles. The tail converges since \(5z<1\).

4. **Refund only the configurations consisting of a single square.** For four fundamental edges forming one square, the integral of the four characters has modulus at most \(1/4\). Three successive integrations of the bivalent vertices give a factor \(2^{-3}\) and leave the integral of a character of a unitary product of dimension two, bounded by 2. Equivalently the remaining integral is \(|\chi_1(U_p)|^2/2\). This square was charged \(z^4\) with one pairing. With \(a=3\cdot512z^4\) we therefore have
   \[
   \nu_0(Q_U^2)-1\le e^S-1-3a/4 .
   \]
   No square attached to other edges receives this subtraction.

5. **A short hand count suffices.** \(N_4/512=24\), \(N_6/512=264\). For the second count let \(A\) be spatial adjacency. Nonbacktracking walks have matrices \(B_0=I,B_1=A,B_2=A^2-6I\), then \(B_k=AB_{k-1}-5B_{k-2}\), deleting a reversal of the first step. The sixth diagonal is \(1860-26\cdot90+165\cdot6-150=360\). The three ordinary return counts for \(2j=6,4,2\) come from \(\sum_{p+q+r=j}(2j)!/(p!q!r!)^2\), since no walk this short winds. Subtract \(6(24-4-4)=96\) walks having a reversal at the join. They go out, traverse a square avoiding that edge at both ends and return. For \(k\ge8\) the last edge back to the origin is forced if it exists, even for winding walks. Thus \(N_k\le512\cdot6\cdot5^{k-2}\), and
   \[
      S\le a+\frac{512\cdot264}{12}z^6+
       \frac{512\cdot6}{25}\frac{(5z)^8}{16(1-(5z)^2)} < 127/1000.
   \]
   For ease of checking, the three terms are respectively less than \(103/1000,7/1000,17/1000\), and \(a>1/10\), by clearing positive denominators. Hence
   \[
      e^S-1-3a/4\le S+\frac{S^2}{2(1-S)}-3a/4
        <\frac{106921}{1746000}<\frac1{16}.
   \]
   This implies the log bound as well. The Haar case uses the squared character coefficients. Replacing them with the coefficients of a single layer would lose the estimate.

### The first missing estimate

At \(b>0\), let \(Z_j(U)\) integrate the spatial weight times \(j\) copies of the temporal factors in \(Q_U\), with independent vertex fields and the **same** spatial links. The logarithm in (2) is exactly
\[
 \log Z_2(U)-2\log Z_1(U)+\log Z_0 .
 \tag{5}
\]
Expand with separate switches for the two copies. In a connected expansion of the log, every term missing either copy cancels. This identity holds coefficientwise near zero. Using it at \(17/20\) requires convergence with bounds there, or an exact interpolation with bounds on its remainder. No assumption of positive connected coefficients is justified. I would keep the Haar contractions on shared spatial links and price unmatched strands by the spatial faces needed to close them. The task is to bound the contributions touching both copies, including the changes to the square term. Taking three absolute free-energy errors before the cancellation would squander the margin.

The cheap test uses only one copy. For real \(H\) of nonzero variance,
\[
 \frac{(\nu_b(f_U H)-\nu_b H)^2}{\operatorname{Var}_{\nu_b}H}
       \le \nu_b(f_U^2)-1 .
 \tag{6}
\]
This is Cauchy–Schwarz, and a covariance matrix gives the optimized version for a fixed finite list. For gauge-invariant \(H\), absorb the vertex gauges into \(A\) when sampling \(\nu_b f_U\). The resulting tilted law uses ordinary single-link factors \(k_s(A_eU_e^{-1})\). This avoids estimating two tiny normalizers. A certified value above \(e^{1/16}-1\) refutes (2) for that \(U\). Sampling only provides a diagnostic. A small value leaves the orthogonal complement and the untested backgrounds completely open.

## How to find out whether this helps the continuum problem

The danger with any coarse action is that a noisy observation can be made almost independent of the fine field while the whole free-energy defect sits in the normalization. Here is the comparison I would require. It gives a way of catching that failure even if (2) is proved.

**First try the following literal cuts.** Write \(D=2m\), so the two fine time periods are \(2m,4m\) and the spatial period is \(4m\). We can search on the subfamily \(m=2\cdot3^j\) if useful for alignment. This is a choice of sufficient subfamily, with no claim of necessity. Take \(A=T^m\) on the original spatial Hilbert space with Haar measure and spatial half-weights in \(T\). Use the gauge-projected nonnegative kernel. For a spatial map \(B\) to \(8^3\) and a positive square-integrable function \(w\) on fine slices, set
\[
 C(X,V)=w(X)f_{B(X)}(V),\qquad L=CC^*,\qquad K=C^*AC .
\]
Use gauge-invariant \(w\) and a gauge-equivariant \(B\). For a first test use products along straight spatial segments of length \(3^j\) on a subgrid, with \(w\) the spatial Wilson half-density. Compare to a spatially smeared version before inferring anything from that choice. The seven-path map in row 2189 is four-dimensional. Detours in time cannot be silently treated as functions of a single slice.

By the positive kernel of \(A\), this \(K\) has form (3) up to a common scalar, with latent weight the pushforward of \(w(X)A(X,Y)w(Y)dX\,dY\). The exact missing quantity is
\[
 \delta_i=\log\operatorname{Tr}A^i-\log\operatorname{Tr}K^i,\quad
             2\delta_2-\delta_4\le1/1000 . \tag{7}
\]
All extensive scalar factors common per slab cancel. Equations (2), (4), (7) on the family of (1) would suffice. One could also compare against a more general effective action of type (3) with the same error budget. A matching calculation needs the same normalization convention and same kernel at both time periods. It cannot set two free constants by matching the two partition functions.

**Why (7) is still hard.** For \(L_t=(1-t)I+tL\), put \(M_t=A^{1/2}L_t A^{1/2}\), \(B_0'=A^{1/2}(L-I)A^{1/2}\) and \(b_i(t)=\operatorname{Tr}(M_t^{i-1}B_0')/\operatorname{Tr}M_t^i\). Cyclicity and differentiation under the trace give
\[
          2\delta_2-\delta_4=4\int_0^1[b_4(t)-b_2(t)]\,dt .
\]
The identity follows for bounded \(L\) and positive trace-class \(A\) here. At \(t=1\) use equality of nonzero spectra of \((A^{1/2}C)^*(A^{1/2}C)\) and its reverse. There is no sign assertion. The physical work would be to replace the seam **locally in scale and position**, cancel the common short returns first, and bound the residual responses from paths that can distinguish two slabs from four. I would track the signed integral for each replacement and require a summable upper budget through the last few scales. It is an error to count the identity or a demand for (7) as a new physical estimate. A direct attack on (7) with an arbitrary smoothing already contains the hard low-energy question.

For example, append a completely unobserved independent two-state factor with transfer eigenvalues \(1,q\), \(0<q<1\), per slab. Use its top vector in \(C\). The extra cost in (7) is \(2\log(1+q^2)-\log(1+q^4)\), tending to \(\log2\). The slice test is unchanged. This is also where a photon, a slow electric sector or phase coexistence must be detected if present. A method using only equivariance, positivity and normalized pins could pass the terminal test in the wrong theory.

**A concrete way to separate the costs.** On the straight subgrid there is an exact sequence of seam changes. Work first on all spatial links with product Haar. Insert the spatial half-weight \(w\) on both sides of the identity one plaquette at a time. Next replace the identity between those weights by conditional expectation onto the retained links. In a ternary step integrate out unused links individually and replace each disjoint retained triple by its ordered product. This last conditional expectation samples two links with independent Haar and fixes the third by the product. The coarse products again have product Haar, so repeat. If \(J\) pulls back functions along the final spatial map, the resulting seam is \(M_w JJ^* M_w\), where \(M_w\) multiplies by \(w\). Finally replace the identity on the retained \(8^3\) graph by \(F_* F_*^*\), with \(F_*\) mapping \(L^2(\nu_b)\) to coarse Haar space by kernel \(f_U(V)\). This gives exactly \(CC^*\). These are positive operators and preserve nonnegativity. The conditional integrations specify the seam operator only. The surrounding Wilson weight remains in the trace.

For each individual change \(L_{\rm old}\to L_{\rm new}\) apply it at every join in each ring. Write
\[
 r_i=\left(\frac{\operatorname{Tr}[(A L_{\rm new})^i]}
                     {\operatorname{Tr}[(A L_{\rm old})^i]}\right)^{1/i}.
\]
Then (7)'s left side is exactly \(4\sum\log(r_4/r_2)\). In particular a common loss per boundary is free. One prospective budget is to spend \(1/2000\) on the final smoothing and ask at spatial spacing \(3^\ell\) for
\[
 4\sum_{\text{changes at }\ell}[\log(r_4/r_2)]_+
       \le \frac{1}{3000}\,3^{\ell-j},\qquad 0\le\ell<j .
\]
Include the plaquette insertions at level zero for \(j\ge1\). The geometric sum is below \(1/2000\). This is my deliberately strong diagnostic, with no proof. There are order \(3^{3(j-\ell)}\) changes at that level. A per-change estimate only of inverse spatial volume would lose a factor of the number of levels. The first computation on an actual decimation should identify the scale at which the two ring responses cease to cancel. One can retain signed cancellations or change the boundary weight if the positive-part budget fails.

**Next decision after the finite test.** Even before a grand iteration I would insist on a comparison for a genuine nontrivial decimation, with all scalar factors recorded. Start with \(j=1\) and the actual two lengths \(12,24\) on spatial side 24. Compare the straight and smeared seams to the exact one, at matched couplings chosen by a measured coarse observable, and track the two pressures separately. This is a diagnostic of a proposed map. No bare coupling so chosen substitutes for \(\beta_{N,P}\). If replacing the seam destroys nearly all the fold, an improvement to (2) has little leverage. I would move the effort to what the seam failed to transmit. If the loss comes from a small number of explicit fields, retain those fields and redo the variation estimate with them included. If no source of a summable error emerges, my proposal has produced only a finite strong-side result. I would not start a sequence of improvements to its constants.

The preference for this test is a judgment under substantial uncertainty. A proof would give a terminal criterion that accepts arbitrary induced weights **between two specified boundary layers**. It puts no smallness condition on individual interactions inside the slab. The price is a severe restriction on the boundary layers and the need to prove (7) or an equivalent matching estimate. I have no evidence yet that a physical blocking will have that property. The test below the physical scale can be useful because it can also reveal that even the intended terminal layers cannot meet the budget.

## What I take from W and the alternatives

1. **Keep a direct physical estimate as the highest-value parallel opportunity.** The new-model run already assigned as row 2437 has this role. I would change priority immediately for a credible Wilson-specific estimate at bounded physical length, even a partial upper estimate on the uncontrolled states with an explicit residual. I would not duplicate that run. An alternative without any pressure seed is S1f. For one physical phase prove \(\langle v,e^{-\tau H}v\rangle\le q\|v\|^2\), \(\tau>0,\ q<1\), on a dense linear subspace of the vacuum complement. Boundedness extends the estimate and the spectral theorem gives \(-\log(q)/\tau\). One still needs a genuine excitation and totality, including mixed words. This avoids a cutoff multiplicity bound. I see no comparably concrete supplier in the record. Row 2430, `library/prior/october-readable-read-2026-12-11.md` lines 34–55, 66–71, located displacement and power-decay estimates. Neither the reported search nor a power upper bound settles the existence of exponential decay.

2. **Use the new one-fold constant, including on the neutral branch if that is where dynamics first appears.** Rows 2432/2433, `library/cmtew-crux-carbon.md` §5 and `library/cmtew-crux-carbon-check.md` lines 89–108, 156–182, give a useful way to combine the W returns. For \(\kappa\) use \(W_\kappa=2^{-3}\sum_{h\in\mathbb F_2^6}(-1)^{\mathrm{Pf}(h)}Z^h\). In each time frame the Pfaffian pairs the three temporal twists with the three complementary magnetic twists. Fourier summation selects the matching electric character for each magnetic background. This gives a sum of eight positive sector traces with unit counting weights, invariant under permutations. The last-fold algebra of 2431 applies to \(\log W_\kappa\) as well. A last fold at most \(1/100\) thus gives a \(\kappa\) seed at twice the side, to which the **pressure-rate** conditional one-phase argument of 2433 applies. One cannot replace this by putting the untwisted electric-neutral projector in each frame. A neutral success can suffice for one identified phase without identifying it with the publicly selected phase. An additional twist estimate is needed for some full-trace arguments. It is not a universal second obligation for a mass gap. See also rows 2280/2281/2297, `library/cmtej-checkoneneutralphase.md`, `library/cmtej-neutralprop.md` §§5–7 and `library/cmtej-checkneutralprop-astra62.md` lines 55–86. No signed-sum estimate at a physical size follows from the algebra. I favor untwisted (1) for its broader group reach and selected-phase conclusion.

3. **Retain the seven-path calculation as a calibration of a weak step.** Rows 2189, 2389, 2404, 2423, 2425 and 2428 are `library/gap-wpar-astra62.md` lines 467–529, 567–595, `library/redo-2022-1.md` and `library/redo-2022-1-check.md`, `library/cmtew-block-guide.md` §§6.4, 9, `library/cmtew-block-sign.md` lines 15–50, 957–967, 7131 and `library/cmtew-block-sign-check-fable.md` lines 12–30, 74–85. At \(s=y=Y=2^{2^{41}}\), conditional on the row 2389 expansion, the first long-wavelength Hessian has \(Y-D_Y\ge0.344716\). The second induced increment near \(-0.503\) is a one-loop guide. The first drift contains a sizeable scheme contribution. Even a negative second drift would give neither the interacting tower nor its time of arrival. The quadratic regular-part contraction \(579/625\) leaves the massless pole. The next weak-side result I would value is a bound on the return of the other interactions and the normalization on **both** shapes, with the interacting remainder at a named lower stiffness. The proposal in `codex-W/report.md`, lines 24–47, and the scale and exit objections in `W-opus/report.md` §5 are the two judgments I compared (rows 2422, 2429). I favor testing the exit first.

   Row 2427 still says running in the pinned ledger. The separate committee file `codex-W/return-block-check-xai.md` lines 163–218 reports a surviving one-sided sign conditional on the expansion, elliptic completion and ghost-tail sign. I do not infer ledger acceptance or an unconditional theorem from it.

4. **Retain the Sussman–Alpoge (SA) route when its exact family is essential.** On the common construction's admissible odd \(L\), its own \(M,\delta\), fixed \(0<g_0<\delta\) and one fixed positive integer \(r\), S1b asks for \(\Phi_2(rL^k;\mathrm{betaAt}(L,M,k,g_0))\le1/100\) infinitely often. With \(L=3^b\) admissible, a descent of the actual stiffness from \(\beta_k\) to order one in \(bk+O(1)\) ternary steps would require an asymptotic mean drop at least \(11\log3/(3\pi^2)\) if the stiffness starts at \(\beta_k+O(1)\). Even the correct leading slope allows a diverging excess step count. The S14 finite bound \(S_0 n^4\) leaves both the crossover and small threshold open. S9 buys the smeared plaquette-energy sector. S3 is still needed to transport to the actual October family or supply all the fields on SA. See rows 2344/2348, `library/cmteu-kernel-seed-check.md` lines 7–47 and rows 2350/2352, `library/cmteu-campaign-check-1.md` lines 82–125, 152–167, and S1b, S3, S9, S13–S15. Equal leading slopes do not identify the two measures.

5. **Avoid confusing local stiffness with control of the low states.** In 2432 §4 the collinear rotor argument gives a genuine pointwise quadratic defect estimate. For deterministic frames on a link touching a free vertex the mean squared defect is exactly 2 by gauge averaging. The variance cancellation is unpaid. Gauge fixing a non-invariant integrand with fixed generators also invalidates the proposed general quantum obstruction in §3. See 2433 lines 68–88, 109–118. I would not infer a no-go for field-dependent changes of variables. In a different stiffness problem, rows 2252/2263, `library/cmteh-nexito-astra62.md` lines 139–171 and `library/cmtei-checkcrossing-opus.md` items 7–8, show why an all-event crossing estimate can already contain a neutral physical box gap, with index and constant qualifications. It still leaves trace multiplicity to pay.

6. **Use strong coupling to define an attainable output of blocking.** The recorded bare result is \(0.816009490\) on the stated even periods at least 26, and the weak threshold is existential with \(y_F>2^{2800}\). Neither identifies the coupling of a generated action. Rows 2186/2187 and 2194/2197, `FINISH.md` yardstick, `library/gap-effkp-astra62.md` and `library/gap-effkp-check-opus.md` lines 109–127, give a full effective-action class. Its example at head \(0.7\) prices a single cell at about \(10^{-137}\). I know no proof of entry. My proposal trades general volume and perturbation control for a fixed geometry and flexibility inside slabs. It would not supersede that theorem or move its endpoint.

## The rest of the problem and the stopping decisions

**No skeleton change.** S1 already admits this experiment, either W refinement and a direct full-phase proof. I would put (1) in the working notes of whoever is attacking S1a. Making the slab conjecture or the stiffness decrement a prerequisite would exclude legitimate proofs. S16 is useful for keeping the SA quantifiers honest. A failed search at any finite list of radii does not prove its failure branch.

While working on the gap I would keep a separate dependency list for the rest of the theorem, with the same choice of witnesses and phase throughout.

* For S6 and S10, verify the October declarations actually used, their conventions and the transfer from separated words to the reconstructed space. Keep the full Osterwalder–Schrader target, including Euclidean \(O(4)\), distributional and linear growth bounds, reflection positivity and reality, permutation symmetry and clustering. Alternatively verify the corresponding full Wightman reconstruction. Check all mixed local gauge-invariant curvature and covariant derivative fields, their identities and allowed mixing, the common domain, cyclicity, vacuum and the surviving excitation. Neither a public theorem name nor a scalar continuum limit identifies pure Yang–Mills on that space.
* For S4, compare renormalized mixed insertions with the short-distance expansion in the same phase, including the stress tensor, Ward identities and OPE coefficients and singularities. A leading trace coefficient and degree estimates leave this comparison open. I would try to identify the recursive subtraction and normalization conditions on both sides order by order. Under the standing interpretation, full-scope agreement at every finite order suffices. A finite truncation without a verified discrepancy can be deferred. JW specify no explicit loop number. The order convention is a team interpretation.
* For S2/S5 repeat the quantitative entrance on each group's own trajectory. Prove the positive rectangular transfer normalization and propagation constants for that action. For a proposed generalization of the slice estimate replace the SU(2) multiplicities and coefficients by the actual group data. Test a trivial-centre case such as \(G_2\) before depending on electric twists for generality. For S8 either work directly on the required global form or justify descent, the required identities in the sector used, and a nonzero excitation in the cyclic subspace. Trivial-bundle changes of variables alone do not compare all sectors.

This uses row 2403, `library/cmtev-contract-r8.md` §0, especially §§0.1–0.2, and rows 2361/2363, `library/cmtev-skeleton-r1.md` S2–S8, S15–S16. Per the correction **in row 2371**, the perturbative and compact-connected-simple-Lie-algebra conventions including central quotients are Neon's recommendations adopted by the lead. The owner wrote “These are not my decisions”. I have not verified the October release or reconstructed the full theory here.

**What would change my allocation.** A new physical upper bound takes priority over the experiment. For the experiment the fastest mathematical failure is an external field and observable in (6) whose certified quotient exceeds the budget. It would concern the uniform test only. An oversized positive expansion or one divergent series diagnoses that calculation. A large seam error for the straight map diagnoses that map. None of these would refute a mass gap. I would not spend the two machines on further bare endpoint decimals, a long sequence of perturbative sign checks without an exit estimate, more equivalents of the seed, or formalizing the conjectural continuum argument. Use one machine for small discriminating tests and the other for short exact receipts, with independent derivations of normalization, counts and quantifiers. A second run of one script does not provide that independence.

**Scope of the Phase W stop.** I would leave the duplicate broad runs unscheduled on their merits. The instruction in `W-opus/index.md` lines 32–34 concerned two returns containing only restatements of the core or a failure of a single proof style. The two checks in 2433–2434 found no new physical input proved or checked strictly weaker. The latter finding alone does not establish the literal former condition. The returns contain useful finite inequalities and local calculations. Both checks came from one provider. They do not supply the two fresh highest-effort provider derivations of a pinned adverse test required by rule 14(b). I would read row 2434 as scheduling information, give W credit at scope, and take the owner's Phase X instruction as authority for this review. I have not found that a completion test was false or certified the registry of earlier rejections. If a test is found wrong, redo the items it actually rejected in registry order before new work of that kind.

The sources for these decisions are `FINISH.md` rules 12–14 and rows 2337, 2340, 2417, 2433–2434, `library/cmteq-owner-decisions-neon.md` lines 58–71, `library/test-registry.md` (test definitions and rejections), `committee.log` lines 254–256 and the supplied Phase X dispatch (2435–2437). The [dispatch list](index.md) is a recommendation. I ran no proposed probe, commissioned no check and applied no adverse verdict. For the Haar control I sanity-checked a few return counts by a directed-walk recurrence and scalar bounds with fractions. Those checks are guides only. The argument above gives the short counts by hand. No Lean receipt or independent review is claimed.


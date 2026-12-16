# A coherent color-score obstruction at exponential Wilson scales

16 December 2026 UTC, R22 OpenAI Codex matching worker. Same-lineage working argument. Uses the actual ordinary isotropic probability-Haar Wilson SU(2) measure and the same-color rooted Ward flow of [matching21](matching21.md); the elementary moments, rectangle sorting and bounded-cell Gaussian comparison in [heat17](heat17.md), [ward10](ward10.md), [norm17](norm17.md) are inherited working inputs. This tests a concrete all-frequency extension of the previous large-radius singleton score method. **It finds a positive polynomial-size zero-mode cost in the actual common-frame score covariance, not a physical gauge-invariant spectral edge.**

## Statement and normalization

Take beta=lambda², lambda sufficiently large, equal periodic dyadic side L>=C lambda (integer power of two), V=L⁴. The moment and local comparison premises have their margins in these boxes. Independent of the Wilson links choose a common dyadic root chart by a uniform lattice translation and uniform signed permutation of axes. The chart includes all L⁴ vertices of the torus, with the tree paths in [signed11](signed11.md), W11.2, from the chart corner, and no wrap edges on the tree. Every edge and face is represented in the chart's directed orientation and then transported to canonical positive-oriented cells with its orientation sign. This is one shared random **coordinate chart** on one Wilson configuration, not an independent sample per score. In that frame fix one imaginary unit quaternion xi. For a directed chart edge e define

    S_e = lambda D_(delta_e xi) H,
    X_p = lambda <xi, Im(G_x U_p G_x^(-1))>,

where H=sum_p (1-Re U_p), x is the chart base corner of the face and D is the zero-Haar-divergence rooted field of W11.2. Include the orientation signs when mapping variables to canonical cells. Expectations below include the independent chart and the original normalized Wilson measure. D differentiates only links at the chosen chart. Means are zero by Ward integration and root gauge rotation. Let C=Cov(S,S), B=Cov(X,S). With counting inner products and torus cochain differential d from edges to faces, there are real coefficients a, cP, cC, mu depending on beta,L such that

    B = a d,
    C = mu I + cC d* d + (cP-cC) Dpar,                                  (CW22.1)
    |a-1| + |cP-1| + |cC-1| <= C_0/lambda,
    c_0/lambda² <= mu <= C_0/lambda.                                   (CW22.2)

Here Dpar is the operator diagonal in edge direction i, summing the positive one-coordinate Laplacians in the three directions j!=i; its Fourier symbol is sum_(j!=i) 4sin²(k_j/2). In particular mu is the actual covariance Rayleigh value per V of a constant-in-one-direction edge score. The lower bound uses a genuinely local **different-color mixed derivative** and conditional orthogonality; it is not read off a same-color Hessian error or a positivity argument alone.

For the Hilbert-space projection Pi_S onto the linear span of all S_e (coefficients deterministic, on this one common random-chart law), the normalized Fourier face curvature q has

    ||Pi_S <q,X>||² = q* B C^dagger B* q
                   <= C lambda² |k|² ||q||²      for |k|<=c/sqrt(lambda),     (CW22.3)

where C^dagger is the Moore-Penrose inverse and k is a torus momentum (use its centered representative). In particular for k=O(1/n), n=exp(c beta+o(beta)), c>0, this projection has vanishing squared norm on unit-norm coherent packets, even with arbitrary dyadic box lengths L>=Cn. This is an obstruction to the **linear score portion** of a Gaussian or nontrivial coherent reconstruction at the physical scale. It is not a statement that the X covariance, optimized residual, or any gauge-invariant physical Wilson sector vanishes. Under the one-point upper energy premise of QW21.4 the mean-square residual per face nevertheless tends to zero (CW22.6 below), identifying why a trace budget cannot be promoted to a uniform low-frequency estimate.

## 1. Exact local covariance even though the common frame spans the entire torus

For fixed chart and real edge form h, write G_x for the rooted path product, V_e=G_x U_e G_y^(-1), b_x=sum of h along the path. The paths are binary-coordinate prefix trees, contain no outgoing edge from their final vertex and no wrap edge, so D_(h xi) has zero Haar divergence and (D_h G_x)G_x^-1=b_x xi. The exact flow is V_e(t)=exp(t(b_x+h_e)xi) V_e exp(-t b_y xi); it also works on wrap links, whose paths are determined by their endpoints. For a face word, interior b's cancel leaving only the four boundary insertions exp(±t h_e xi), and one outer conjugation exp(t b_x xi). Re and the xi-component of Im are invariant under the outer conjugation. All same-color D_h commute: conjugating the generator xi by the moving G_x preserves G_x^-1 xi G_x along any same-color flow. Thus their mixed derivatives can also be computed by polarization of the local face second derivative.

At fixed chart the exact probability Ward law is E[S_h W]=lambda^-1 E[D_h W]. Taking W=S_g or X_p gives

    Cov(S_h,S_g)=E[D_h D_g H],
    Cov(X_p,S_h)=lambda^-1 E[D_h X_p].

The first entry vanishes if two distinct edges do not share a plaquette; the second vanishes unless the edge belongs to the face. This exact locality matters: deriving covariance by simply subtracting arbitrary field means would not give this support. At identity B has the incidence of d, C that of d*d. The single-color quaternion cancellations from QW21.9--10 bound each remaining entry difference by a fixed sum of squared local edge deviations |1-V_e|². For example if h=delta_e, g=delta_f the Hessian bound follows by polarization on the at most finitely many incident faces (apply the local face formula only; disjoint face derivatives vanish). No unequal-color cancellation is used here.

For a uniformly translated dyadic grid a fixed non-wrap edge meets a seam of smallest common side s with probability <=C/s. A wrap edge has probability 1/L. On non-wrap sides s<=lambda, W10.6--7 gives E|1-V_e|²<=C s²/lambda² (the rectangles fit, since L>=C lambda). At larger s and on wrap edges use |1-V_e|<=2. Summing the dyadic probabilities gives averaged expectation <=C/lambda uniformly in L, including exponential L. The same estimate applies to finitely many local neighboring edges. Therefore each nonzero-support entry of B,C differs from its Gaussian incidence value by <=C/lambda. The translation and signed-permutation average gives exact covariance under the hypercubic cell isometries: the face and edge orientation signs are transformed as cochains (including the changed face basepoint in the chart). It follows that B is a scalar times incidence: oriented face-edge incidences are one orbit, with sign equal to boundary incidence. Off-diagonal S pairs sharing a face are two orbits, perpendicular incident pairs and opposite parallel pairs; in each the signed value is cC or cP times the product of the two boundary incidence signs. For L>=4 every such distinct pair belongs to just one elementary plaquette. Diagonal entries are all cD, close to 6. This proves CW22.1 with mu=cD-6cP, and the upper bounds on coefficients and mu. In particular mu>=0 follows by applying C>=0 to constant edge fields. The lower bound is not automatic; we prove it now.

## 2. Actual local noncommuting witness for mu>=c/lambda²

Work first in a fixed chart, with directions nu<mu_dir in the chart order. Take the deterministic edge form h equal to one on all mu_dir edges, zero on the others. (mu_dir is a direction label, not the coefficient mu.) Its lattice curl is zero. Fix another imaginary unit eta perpendicular to xi. In each aligned side-four cell with lower corner at zero in its own coordinates, hold the other two coordinates at zero and look in the (nu,mu_dir) plane. Consider e, directed along nu, from (nu=0,mu_dir=1) to (1,1). Side-four cell root paths set high bits before low bits and axes in increasing order within each level. Inside this cell:

* e is non-tree since the path to (1,1) is nu then mu_dir, not mu_dir then nu;
* in the unit face to the right of e (in +mu_dir), the two edges a from (0,1) to (0,2) and b from (0,2) to (1,2) are tree edges, so V_a=V_b=1;
* c from (1,1) to (1,2) is non-tree, with V_c the rooted rectangular 1-by-2 loop (path nu then mu_dir twice, followed by the inverse path mu_dir twice then nu);
* the left neighboring face's left edge d_left from (0,0) to (1,0) is tree.

All these paths concern only the fixed cell after a common prefix, even in an arbitrarily large torus. For a mu_dir-by-nu directed face word V_a V_b V_c^-1 V_d^-1 (use this order for the calculation, regardless of canonical face order), the constant-direction h differentiates H_p exactly as

    D_h H_p = -Re[xi W V_d^-1 - W xi V_d^-1]
            = -2 <xi, Im W cross Im V_d>,       W=V_a V_b V_c^-1.

This follows by cyclicity of Re and the imaginary quaternion commutator; the outer b's canceled before taking the derivative. At the right face W=V_c^-1 and d=e. At the left face d=d_left is tree so this entire derivative vanishes identically. No other face containing e responds to h. Since e is non-tree no path G_x uses e, and D_(e eta) acts as left generator eta on V_e, leaving all other V's unchanged. (This step deliberately uses a different color; no same-color Hessian cancellation is asserted.) Consequently

    f_e := lambda D_(e eta) D_h H
         = 2lambda <xi, Im V_c cross Im(eta V_e)> .                   (CW22.4)

The local finite-area paths give ||1-V_c||_4+||1-V_e||_4<=C/lambda by the elementary fourth moments and the finite path product inequality. Thus f_e differs in L² from 2<xi, (lambda Im V_c) cross eta> by at most C/lambda. The bounded-cell Gaussian comparison at fixed side four from N17 (its final Gaussian-product assertion) gives a nondegenerate marginal for the scaled non-tree variable V_c: its fundamental-cycle covariance has lower edge at least 1/16, uniformly at weak coupling. This comparison applies to a side-four cell with a compatible smaller surrounding frame of radius ~sqrt(lambda). The norm of Im V_c is unchanged on moving to the full torus frame: internal paths are identical, only the common prefix conjugation changes. Each frame's rooted variable has conjugation-invariant marginal by the independent root gauge rotation of the ordinary law, so its norm determines all its one-color marginal second moments; alternatively use a bounded truncation of the norm and its positive Gaussian expectation. Thus E f_e²>=c>0 uniformly for large lambda,L. Also ||f_e||_4<=C and ||lambda^-1 D_(e eta) f_e||_2<=C directly from CW22.4. No Gaussian approximation across the full torus is used.

Let G_e=lambda D_(e eta) H; its L4 norm is bounded by C from elementary moments (each local derivative magnitude <=|Im Q_p| and at most six faces). The test

    Z_e = G_e f_e - lambda^-1 D_(e eta) f_e

has E[Z_e | all links other than e]=0 exactly by the conditional Ward identity. Its L² norm is at most C. Its pairing with the full same-color score is

    E[S_h Z_e] = lambda^-1 E[f_e D_(e eta) S_h]
               = lambda^-1 E[f_e²] >= c/lambda .                    (CW22.5)

Here S_h=lambda D_h H, and f_e=D_(e eta) S_h; the scale lambda^-1 survives. The formula is integration by parts in *the actual normalized law*, not in a Gaussian substitute.

Take these e in all side-four cells (or just one side-eight sublattice if extra separation is desired). They are pairwise separated so no plaquette touches two. None is ever on the tree globally. All frame paths and f_e coefficients in CW22.4 other than V_e are unchanged by varying any of the selected e; in particular c is a different orientation. At fixed common complement the Gibbs density separates over the selected e because the action is a sum of plaquettes and the Haar reference is a product. Each Z_e depends on just its selected e and this complement and has conditional mean zero there, by the conditional Ward identity (or the tower property). Thus the Z_e are orthogonal in the true L², even though not independent unconditionally. There are V/4⁴ such tests. Bessel gives E S_h² >= sum_e |E S_h Z_e|² / E Z_e² >= c V/lambda². Averaging over chart translations preserves the bound; after signed permutation, any fixed physical direction is mapped to an order with at least one earlier nu in a fixed positive fraction of the charts, with the sign irrelevant to variance. Other charts have nonnegative variance, so mu=V^-1 Var(S_h)>=c/lambda² in the averaged law. This is the lower bound of CW22.2. It uses only bounded-cell comparison and one exact local nonlinear witness per disjoint actual region; there is no extrapolated mixed Hessian premise or independence assumption at physical scale.

## 3. Optimal coherent score and the cost of removing it

At k=0, d(k)=0 and Dpar(k)=0. In CW22.1 cC>0 eventually, ||Dpar(k)||<=|k|² and ||d(k)||<=|k|. Hence for |k|²<=c/lambda with small absolute c, C(k)>=mu I-C_0 lambda^-1 |k|² I >= (mu/2) I by CW22.2. The least-square projection onto the linear span of the S variables is exactly B C^dagger B* as a covariance matrix, by orthogonal projection of a finite Gram family (null vectors give zero B columns). Translation invariance makes the covariance Fourier block diagonal (orthogonal covariance blocks, not statistically independent fields), so the normalized projection obeys CW22.3. This also bounds the sum over a coherent band by the supremum squared momentum times the actual Fourier squared weight. It allows arbitrary nonlocal scalar linear coefficients on S, not merely Green potentials. The assertion concerns the averaged law and such deterministic coefficients; a projection using chart- or field-dependent extra random coefficients is a different Hilbert space and is not ruled out by CW22.3. The same estimate holds for the deterministic **all-three-color linear score span**: at each fixed chart the ordinary Wilson law is invariant under conjugation of all rooted variables by an arbitrary root SU(2) gauge rotation, and X and S both transform in its real three-dimensional rotation representation. Their two-point color matrices are scalar multiples of the identity. This remains true after the chart average; hence the full color covariance is a direct sum of three identical C,B blocks. A field-independent edge color form is just a linear combination of these coordinate directions, so its inclusion cannot remove the low-frequency obstruction. This direct sum expresses covariance orthogonality only.

There is meanwhile a simultaneous trace residual budget. Let P=d d* Delta^-1 on torus exact forms, with inverse zero at zero momentum, h_p=d* Delta^-1 delta_p. Then dh_p=P delta_p and ||h_p||²<=C uniformly L in dimension four by summing |k|^-2/V over the nonzero torus grid. For the suboptimal residual X_p-S_(h_p), the exact Ward quadratic identity and CW22.1 give

    E|X_p-S_(h_p)|²
      = E X_p² - 2 a <delta_p,dh_p> + <h_p,C h_p>
      <= E X_p² - P_pp + C/lambda.

P_pp=(1-L^-4)/2 by orientation symmetry and rank three at each nonzero k. Gauge color invariance and the quaternion action identity of QW21 show E X_p² <= (2/3) beta E(1-Re U_p). Admit the inherited ordinary mean upper bound |beta E H/V -9/2|<=epsilon_lambda ->0 at the stated volumes; this is the only step using that premise. Since the optimal projection is at least as good as this suboptimal choice,

    (6V)^-1 sum_p E|X_p-Pi_S X_p|² <= C(epsilon_lambda+lambda^-1+L^-4).  (CW22.6)

At physical k the score projection is negligible, so any putative noncontact curvature weight there must remain in the residual. CW22.6 only controls its total mean-square density, not its value on an exponentially tiny band. For engineering-normalized gauge-invariant action, the unknown correlations of products of this residual on the same field remain decisive. Multiplying an epsilon trace bound by a volume or a reciprocal band fraction loses control at n=exp(c beta). This is stronger failure information about the coherent Ward route than a pointwise toy correlated residual: CW22.2 is an actual Wilson estimate showing an unavoidable polynomial covariance cost in this fixed common-frame linear score mechanism.

## Controls, source use, next

Exact-form Gaussian Maxwell has X=F in one real color, S=d*F, B=d, C=d*d; thus mu=0, and B C^dagger B*=P at every nonzero momentum. Its physical Wick-square sector is massless, as in [action14](action14.md). The new polynomial mu lower bound needs actual noncommuting SU(2) quaternion terms; applying it to the Gaussian linearized model would be wrong, while even mu>0 in a frame-dependent score is not a gauge-invariant spectral gap. A Fourier PSD residual supported only at k_min with fixed O(1) covariance and negligible O(1/V) normalized trace illustrates why CW22.6 leaves CW22.3 compatible with a nontrivial slow curvature residual. It is an abstract control, not a Wilson counterexample. Similarly a mass parameter in C with B=a d produces a small score projection at k~1/n but permits adding a separate massless field to the residual; the projection suppression itself gives no dynamical edge. A compactly supported score integration by parts is exterior-orthogonal exactly, so taking a locally supported score alone cannot witness noncontact reflection. Full chart S is not supported in a physical local positive-time region.

The exact compatible-family norm accounting uses the separate saved [OpenAI](reading-openai.md) primary Euclidean and arithmetic, adelic and simultaneous comparison and Dedekind tensor-cost readings (pinned locations and limits in [magnetic21](magnetic21.md)); the exact oriented Gram coefficient comparison does not import any arithmetic theorem. Separately the [Alpöge](reading-alpoge.md) November original outline pp.1,4 (iterated theta lifts, multiplicity/common-period comparison) and December collaborative Lean-source readings/mirror caveat remain distinct. Here symmetry averages at the **same normalized Wilson period** and Bessel is in the actual conditional-zero family; replication costs are explicit: independent full experiments give a direct sum or tensor over whole laws; the V/4⁴ tests belong to one field and orthogonality comes only from conditioning its shared complement. No claim of a fresh primary-source replay or proof of either zeta result. Source/work-record overlap: [matching21](matching21.md) only controls singleton Hessians and QQ residuals; [norm17](norm17.md) only compares bounded cells; CW22 uses neither to assert large-support Gaussian behavior. [Diagnostic](matching22.py) checks binary-tree paths, exact quaternion mixed derivative, covariance symbol/projection and massless failure controls; it is not independent or formal proof verification.

Next attack the *orthogonal residual itself*, e.g. a genuinely gauge-covariant derivative family not restricted to one fixed same-color common root and deterministic linear coefficients (re-derive the normalization rather than presume a covariant Laplacian estimate), or a noncontact gauge-invariant engineering-normalized construction. The polynomial obstruction to coherent scores does not rule out such directions. Isotropic SU(2) spacetime continuum matching, unique continuum vacuum, positive physical lower spectral edge and general group problem remain open.

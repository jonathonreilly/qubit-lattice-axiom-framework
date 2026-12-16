# BL27D: simultaneous Haar erasure of a dense long-path graph, including straight-path blocking at vanishing physical spacing

Same-lineage R27 companion to [BL27](independent27.md), with the same finite-cutoff actual isotropic SU(2) Wilson law and the same all-degree exact single-link bound q_beta=4 beta/(4 beta+1). This removes the factor r in BL27.2's generic path allocation, and proves a stronger obstruction specifically for naive straight-product real-space blocking. No additional dynamical hypothesis. No claim about smeared or other block transformations.

## Balanced graph allocation for many path labels

Keep edge-disjoint paths P_j with L_j undirected links, each visited at most once in the path, arbitrary shared vertices. Let the finite plaquette conflict graph on their union have closed-neighborhood size at most 19. Independently assign a uniform [0,1] priority to each vertex of this conflict graph (auxiliary selection randomness only, not Wilson randomness). Take a link iff its priority is strictly smallest in its closed neighborhood. There are almost surely no ties, and two adjacent links cannot both be chosen. For a fixed path j let X_j count its selected links. Every link has selection probability 1/size(neighborhood)>=1/19, so E X_j>=L_j/19.

Here is an explicit simultaneous probability bound. For each priority v in the union of neighborhoods of path j, changing only that priority can alter X_j by at most c_v, where c_v is the number of links of path j whose closed neighborhoods contain v. We have c_v<=19 and sum_v c_v<=19 L_j. Thus sum_v c_v^2<=361 L_j. Revealing independent priorities one-by-one yields a Doob martingale whose conditional increment has interval length <=c_v: compare the two priority levels with the same unrevealed priorities, then average. Conditional Hoeffding's lemma (bounded centered increment of range length c has log moment generating function <=s^2 c^2/8) and iterated expectation give a lower-tail bound exp(-2 t^2/sum c_v^2), by exponential Markov with s=4t/sum c_v^2. In particular

    Pr(X_j < L_j/38) <= exp(- L_j / 260642).                      (BL27D.1)

The denominator is 38^2*361/2=260642. Therefore whenever

    sum_j exp(-L_j/260642) <1                                    (BL27D.2)

there exists a deterministic compatible independent selection with at least floor(L_j/38) links in *every* path. Fix such a selection before inspecting the field. This probabilistic method does not pretend that the counts X_j themselves are independent; all tail costs are paid by one union bound. It uses only the graph; no Wilson normalizer or ensemble is being sampled.

Repeat BL27.2--6 with M_j=floor(L_j/38). For all degrees together and for the whole graph tuple, at fixed full exterior of the selected links the actual density relative to Haar product has error bounded by

    delta <= product_j (1+B(q_beta^(M_j))) -1,
    B(x)=(1+x)/(1-x)^3 -1.                                       (BL27D.3)

In particular for beta->infinity, L_min=min L_j and varying path count r, sufficient conditions for this uniform relative error to vanish are (BL27D.2), M_min>=1, and

    r exp[-floor(L_min/38)/(4 beta+1)] ->0 .                      (BL27D.4)

For example r bounded by any fixed power of a large lattice length n=exp(c beta+o(beta)), and L_min>=C beta^2 with sufficiently large constant (depending on c and that power; strict inequality), satisfy all conditions eventually. This permits a polynomially dense collection of long straight or bent edge-disjoint graph segments rather than merely finitely many paths. A graph of overlapping paths must again use its common segments only once, and the smallest such segments may be microscopic, invalidating the premise. No inference about arbitrary functions of all microscopic links.

## Explicit straight-path blocking, with substantially better constants

On a periodic four-dimensional box of side lengths L_1,...,L_4, put a coarse rectilinear lattice using an integer partition of each coordinate circle into K_i>=2 intervals with lengths b_i^k>=b>=3. Equal block length b when divisible is one choice; when L_i/b>=2, K_i=floor(L_i/b) with intervals of lengths floor(L_i/K_i), ceil(L_i/K_i), all >=b and <=2b suffices. At each coarse coordinate vertex for each positive axis, replace the corresponding coarse link by the **straight ordered product** of its fine links across that one interval. There are r=4 product_i K_i such coarse links, with disjoint underlying fine link sets.

For each coarse link, select all its fine links except the first and last. The union of selected fine links has no plaquette conflicts:

* Two selected fine links parallel to one another but on distinct coordinate rows are separated transversely by at least b>=3, whereas a unit plaquette's opposite links are distance one. On the same row two distinct links cannot both be opposite sides of a plaquette.
* Two perpendicular links in one elementary plaquette must share a vertex. Two perpendicular coarse coordinate rows can meet only at a coarse vertex, i.e. where their coordinates both belong to the coarse coordinate sets, and the selected links have neither endpoint at such a coarse vertex. Hence no perpendicular pair conflicts either.

This is true across periodic coordinate seams as well. Each coarse link has at least b-2 selected independent microscopic links. The same argument applies to a coarse spatial lattice in a fixed time slice with r=3 product_(i=1)^3 K_i; no temporal link need be selected. Any subgraph's selected links are conflict-free too. Unlike the generic balanced-priority estimate, no probabilistic existence or factor 38 is required.

For the **entire** blocked link field B(U), without gauge fixing its coarse distribution, BL27.3 now yields

    || d Law(B(U) | all unselected microscopic links) / d Haar^r -1 ||inf
          <= (1+B(q_beta^(b-2)))^r -1 = delta_b.                (BL27D.5)

The letter B in the density notation denotes the straight-product map, and B(x) on the right the Fourier sum from BL27.2. This includes the actual normalized blocked measure itself by integrating over the true exterior. For the true neutral twist mixture include its label before conditioning on the selected edges; the same bound holds. All statements involve the usual SU(2) probability Haar coarse reference, not a new Wilson measure with its normalizer guessed.

Let beta>=1 tend to infinity along boxes whose side lengths are <=exp(C_i beta) for fixed C_i>0, and assume all relevant L_i are large enough to accommodate the chosen intervals. Put D=sum_i C_i (use only spatial axes for the spatial slice). Take b=ceil(K beta^2) with fixed K>4D. Then r<=4 exp(D beta), and

    (b-2)/(4 beta+1) - log r >= (K/4-D) beta - O_K(1) -> infinity.

Thus delta_b->0 exponentially in beta uniformly under these box constraints. If a(beta) b(beta)->0 (in particular any exponential proposed spacing), this erases the complete straight-product coarse gauge field at *vanishing physical coarse spacing*, not only at fixed physical scale. One may let b grow faster so that the error beats prescribed exponential or polynomial losses subject to the geometric constraint b<<L_i. The exact finite bound rather than a matched spacing assumption is the result.

This is a direct negative test of a simple RG proposal: a naive straight path block spin, even leaving a number of variables increasing very quickly with fine volume, produces a joint probability density uniformly close to independent Haar. It has eliminated physical information, rather than derived a confining strong-coupling effective theory with established continuum matching. For any true centered L2-bounded function of the *entire coarse spatial field* (arbitrary gauge-invariant spin networks, loops and nonlinear decoding), the stationary step covariance and projection bound BL27.6 hold with delta_b. For a coarser positive-time graph and its reflection, the connected reflected pair bound BL27.4 holds even for cutoff-dependent normalized functions of all its coarse links. Both statements use the relevant geometry to keep the reflected or next-slice links outside the selected set. Hence no nontrivial bounded-equal-time-L2 reflected construction or low-energy detector can be based solely on this unrenormalized straight-path coarse field along these trajectories. No assumption about the true low-energy subspace being exhausted by such fields is justified, so no positive spectral gap follows. Renormalized graph marks of diverging ordinary L2 norm are not excluded; quantitative variance costs follow from BL27.4. Neither stout-smeared links, genuine transverse averaging, gradient-flow coarse links, nor any block variable nonlinear in unselected interior links has the sequential conditional product used here. They are open alternatives.

## Controls, scope and costs

In the massless Gaussian Maxwell example of BL27.4, line integrals on a collection of disjoint contractible loop currents with lengths L_j have covariance lower bound diag(L_j)/(16 beta); the aggregate characteristic weights of their circle reductions vanish at these long lengths. This example meets the same type of UV erasure, not a physical gap. Do not apply that Gaussian closed-loop statement to arbitrary open coarse links, whose covariance can depend on the gauge; the actual Wilson blocked-density proof above is independent of gauge fixing. A single bare square of side one has no selected internal link under the b-2 choice, and the true loop distribution at weak coupling can be tightly near identity; the large-length condition is necessary. Backtracking and shared path-reuse controls from BL27 persist. In straight blocking, any plaquette of coarse links is a long loop of fine links, but a shared coarse link participates in several coarse plaquettes, so independent Haar *links* do not imply independent Haar *all coarse plaquette holonomies*; word constraints are retained.

The relative probability density error controls actual normalized joint expectations, both forward and reverse KL to the product graph measure when delta_b<1, via the argument of BL27.5. One whole-field synthetic coarse iid Haar sample needs r independent Haar draws and does *not* sample the microscopic Wilson law or its true slow states. k independent actual microscopic fields require k independent full draws and the true AL26P finite oracle's cost (not a claim of physical efficiency). Their blocked densities compare to the product Haar reference with accumulated relative error <=(1+delta_b)^k-1. No replication for free. The source motivations and exact prior-work credit are those in independent27.md, including direct primary OpenAI simultaneous tensor decomposition and the distinct Alpöge original outline and December mirror qualifications. The relevant mathematical gain here is simultaneous compatibility of actual normalized random variables at a common cutoff, not applicability of any arithmetic theorem. [Finite diagnostics](independent27-dense.py) stress the allocation, verify no conflict between selected straight segments including uneven periods and seams, compare exponents and show a path-reuse control. Same-lineage only; these are finite checks, no independent/formal audit.

Next: design a *thick* coarse gauge-covariant block variable with a quantitatively nonvanishing reflected signal at a chosen physical flow scale, and control its conditional normalization against the microscopic Wilson measure. The straight-product block map demonstrably cannot serve as that bounded-L2 construction. Nontrivial isotropic matched continuum, unique vacuum and positive physical spectral edge remain unresolved for SU(2), separately from the full compact simple group problem.

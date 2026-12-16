# Exact symmetry-permutation constraint on the full slow band (SP25)

R25, 16 December 2026 UTC, same-lineage extension of [TP25](tensor25.md). A bounded heat and a sufficiently isolated near-top band force its spatial symmetry representation to be an **exact permutation representation**, not merely a sum of bounded-order characters. On the actual SU(2) torus, analyticity then permits a common exactly equivariant partition retaining the whole-interval rare-cell bounds. This does not prove the heat premise or rule out symmetric slow phases.

Use TP25.1--4, with r=rank P, exact r-cell partition C_j, p_j=pi(C_j), e_j=1_Cj/sqrt(p_j), and ||P-Q||^2<=E. Let a finite group G act on the slice by pi-preserving transformations, commuting with the actual R, preserving the gauge-neutral space (e.g. spatial translations, cubic rotations, their finite semidirect group). Write U_g for the unitary representation on L2(pi), with conventions U_g U_h=U_gh. Let J:R^r->L2(pi) have orthonormal columns e_j. Thus Q=JJ*. No group average is treated as independent sampling.

## SP25.1. The exact representation

Since U_g commutes P, ||Q-U_g Q U_g^-1||<=2 sqrt(E) uniformly over the entire group. The matrix B(g)=J* U_g J is entrywise nonnegative, with

    ||I-B(g) B(g)^*|| <=4E,    ||I-B(g)^* B(g)|| <=4E.

For example the second is the Gram of (I-Q)U_g J. Every row has squared norm >=1-4E; distinct row scalar products <=4E. Set alpha=sqrt((1-4E)/r); assume E<1/16 and alpha^2>4E. Each row maximum >=alpha, and different rows must select distinct columns (else their scalar product >=alpha^2). This identifies a bijection j->sigma_g(j) from columns to matched rows. Every off-matched entry <=4E/alpha by the dot product with the row matched to that column. Consequently every matched entry is >=sqrt(1-D), where

    D=4E+(r-1)(4E/alpha)^2.
    ||U_g e_j - e_(sigma_g(j))||^2 <= 2D.                  (SP25.1)

Assume D<1/32. The match is unique since otherwise one row could not have norm <=1. For g,h, the triangle inequality shows e_(sigma_(gh)(j)) differs from e_(sigma_g(sigma_h(j))) in norm by <=3 sqrt(2D)<sqrt(2); distinct orthonormal indicator vectors have distance sqrt(2). Thus sigma_gh=sigma_g sigma_h exactly. This derives a finite permutation action from the nonnegative normalized overlaps, even if cell masses vanish in the cutoff limit.

Let V=PJ:R^r->S. Group-average the linear map:

    W = (1/|G|) sum_g U_g V sigma_g^-1.

It intertwines the exact representations U on S and sigma on R^r. By SP25.1 and P commuting with U_g, each summand differs from V in operator norm by <=sqrt(2rD) (bound by HS norm of all columns). Hence ||W-J||<=h=sqrt(E)+sqrt(2rD). If h<1, W is invertible as a map onto S (injective and ranks equal). This proves the exact permutation representation on S. In particular the multiplicity of the trivial representation equals the number of permutation orbits; if no translation-trivial excitation besides vacuum lies in S, the phase action is transitive. For the spatial translation subgroup Z_n^3 with prime n>r, every permutation action is trivial (the order of a permutation divides r!, and each generator's order divides n). For arbitrary n its kernel has index <=r!, and S is pointwise invariant under this kernel. High-order character exclusions from TP24 are consistent with this stronger simultaneous restriction. Connected-group claims in the physical limit are not being made.

We can also polar-normalize W: U=W(W*W)^(-1/2), isometry with image S, still intertwining since W*W commutes sigma. The singular values of W lie in [1-h,1+h], so ||U-W||<=h and ||U-J||<=2h. Set psi_j=U std_j, an orthonormal basis of S permuted exactly by every U_g. This need not be an eigenbasis, but is an orthogonal change from the TP25 eigenbasis. Pointwise write Psi=(psi_1,...,psi_r), I=(e_1,...,e_r). Then

    int ||Psi-I||^2 dpi <= B=4r h^2,                      (SP25.2)
    E max_(0<=t<=u) ||Psi(X_t)-Psi(X_0)||^2 <=66r delta,

the second by basis-independent Euclidean norm and the actual TP25.2 martingale estimate.

## SP25.2. Exactly equivariant rare-cell partition on the true SU(2) slice

The Wilson transfer kernel is real analytic on the connected finite product SU(2) spatial slice, including gauge and flat-sign averaging: the spatial half multipliers and temporal mixed Boltzmann factors are exponentials of polynomial trace functions, and compact group integration has locally uniformly bounded analytic extensions. Thus each nonzero-eigenvalue eigenfunction of T is analytic by the integral equation. Its positive Perron eigenfunction has no zeros; multiplication by its reciprocal gives analytic eigenfunctions of R. In particular all psi_j are real analytic. This justification is at fixed finite cutoff, not a uniform complex-neighborhood assertion. The zero set of a nonzero real analytic function on a connected analytic manifold has measure zero in Haar volume (locally the usual analytic zero-set fact), hence also in pi. For different j,k, psi_j-psi_k is nonzero by orthogonality; finite score ties between them have zero probability. We only require ties in the fallback rule below. In abstract nonanalytic kernels this tie claim must not be assumed.

Matched overlap also gives p_(sigma_g(j))/p_j in [(1-D)^2,(1-D)^(-2)]: the intersection mass >=sqrt(1-D) sqrt(p_j p_(sigma_g(j))) in fact, and is <=min of the two masses; using 1-D instead suffices for the stated interval. Take bar p_j to be the average of the p's on j's permutation orbit. It is orbit-constant and satisfies the same ratio bound. Define a_j=bar p_j^(-1/2), and disjoint robust caps

    G_j={x: ||Psi(x)-a_j std_j|| < a_j/4}.

They are disjoint because distinct center vectors have distance sqrt(a_i^2+a_j^2)>(a_i+a_j)/4. They transform exactly by sigma, as the diagonal scales are orbit-constant and Psi transforms by permutation at a.e. slice. Assign the complement of their union to the cell whose psi_j is largest **among the orbit with largest bar p_j** (choose one fixed orbit if tied). This is an exactly equivariant rule, up to the null score ties just proved. It creates a full partition D_j containing G_j, with every cell gauge-neutral. The selected orbit has bar p_j>=1/r. No rare cell outside this orbit receives leftover mass. The fallback is necessary: using argmax over all j without amplitude control can turn a small absolute error into a huge relative rare-cell error.

For x in C_j, I(x)=p_j^(-1/2) std_j, so its distance to a_j std_j is at most a_j D/(1-D)<=a_j/31. On C_j, any path with initial ||Psi(X_0)-I(X_0)||<=a_j/16 and max_t ||Psi(X_t)-Psi(X_0)||<=a_j/16 stays inside G_j throughout 0<=t<=u. The stationary path bounds in SP25.2, divided by p_j a_j^2=p_j/bar p_j >=(1-D)^2, give conditional failure probabilities at most 300 B and 20000 r delta respectively (256/(1-D)^2 <=300 and 256*66/(1-D)^2 <=20000). In particular pi(C_j\G_j)<=300 B p_j, and discarded fallback mass <=300 B. On G_j\C_j, psi_j>=3 a_j/4 while e_j=0, so pi(G_j\C_j)<=16 bar p_j B/9. For the largest orbit, p_j>= (1-D)^2/r allows the fallback mass to be charged relative to that cell. Thus, uniformly even for p_j arbitrarily small,

    pi(C_j\D_j)/p_j<=300 B,
    pi(D_j\C_j)/p_j<=(4+330r) B.                          (SP25.3)

Choose B<1/600, so pi(D_j)>=p_j/2. Combining the whole-path cap stability on C_j with SP25.3 proves the exact equivariant label has

    Pr(any exit from D_j during 0..u | X_0 in D_j)
          <= 2[(304+330r) B + 20000 r delta].              (SP25.4)

The new projection Q' onto the D_j partition also satisfies ||P-Q'||<=sqrt(E)+2sqrt(r K) for K=(304+330r)B<=1/2. Indeed normalized indicator overlap between C_j and D_j is at least (1-K)/sqrt(1+K)>=1-2K, so the column distance squared <=4K; use equal rank and triangle. Thus TP25.5--8 apply to this equivariant partition with E,eta replaced by the new norm-square and whole-interval error. In the hypothesized fixed rank regime delta->0 these vanish.

The positive normalized path trace on any complete period is invariant under the exact symmetry, so cells in the same orbit have *exactly equal* killed-sector spectra, stationary weights and finite-period acceptance probabilities. This is unlike approximate equality across different orbits, which requires TP25's long-period bounds. For a transitive translation action all r stationary cell weights equal 1/r (so rare-state overhead vanishes in that case); if the slow space contains extra translation-trivial modes, several orbits may still have vastly different masses. This identifies a concrete symmetry restriction on the collective zero-mode obstruction. Still no reason established that Wilson's entire slow space is trivial or rank one, and no uniform heat proof.

Controls: TP25's two-state phase chain with independently refreshed spatial label yields the trivial permutation action, including arbitrarily rare slow phases. A three-state symmetric lazy refresh chain with cyclic shifts has exact transitive permutation representation and slow spectrum consisting of vacuum plus the conjugate pair of cubic characters; it is gapless under lambda=exp(-a^2) at u~1/a. Both obey these constraints and are not microscopic Wilson kernels. Regulated massless oscillator with frequency/a->0 again fails the bounded-heat premise. Thus permutation structure itself cannot prove a gap; use microscopic Wilson transfer to rule out persistent phase partitions, or independently establish continuum and uniform heat.

Same source reading scope as TP25 (fresh direct OpenAI Euclidean/arithmetic/adelic/simultaneous/Dedekind sections, separate Alpöge November and December records and mirror caveats). The adaptation uses one common slow space and exact compatible permutations, not an arithmetic comparison theorem. Independent true period costs and unknown sampler/eigenfunction oracle are exactly as TP25. [Diagnostic](tensor25-symmetry.py) exercises approximate nonnegative overlaps, exact averaged intertwiner and relative rare-cell caps. Same-lineage finite check, no formal or independent verification.

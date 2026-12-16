# A common third half selects the zero decoded block (TR28)

16 December 2026. Working proof on the supplied isotropic SU(2) interpolation. Same-lineage derivation and adversarial reading, no independent or formal verification. This addresses the **individual block** question after [F20](flux20.md), [MS21](sector21.md), [SR22](sector22.md) and [KT27R](decoded27-rotate.md), including positive fugacities of both kinds. It does not establish a spectral gap within that block.

## Claim and inputs

Use [PT20.1](polymer20.md), raw SU(2) probability Haar links and uniform face bits, periodic spatial side n **even**, N=n³, time period P. The density is proportional to

    exp(-β Σ_f h_f^b) ∏_c a_c^((db)_c),   h_f^b=1−(−1)^b_f Re U_f.

Real part is half trace, each a_c in [0,1] is constant by cube orientation, and 0^0=1. This is the enlarged model, including the all-closed and adjoint endpoints. Use the F20 nearest-closed label g of the preferred spatial plaquette signs at one time. Minimize Hamming distance over all closed binary spatial face cochains, take their magnetic class in H²(T³,F₂) if unanimous, else ⊥. Coordinates are plane sums xy,xz,yz. Changing the raw lift adds an exact cochain and preserves g. Zero trace ties are null. Let G multiply by 1_(g=0), T be the unnormalized PT20 positive compact transfer, B=GTG, r=||T|| and s=||B||. Take β sufficiently large, K=floor(β^(1/4)), n,P≥8K+20. With absolute positive constants, uniformly in the fugacities, write

    ε = C N [exp(−c β^(5/4)) + exp(−c n β^(1/4))].

We allow enlarging C and decreasing c finitely often. For every magnetic label v,

    Q_P(g=v) ≤ Q_P(g=0)+ε,       Q_P(g=0) ≥ 1/8−ε,                 (TR28.1)
    Tr B^P / Tr T^P ≥ 1/8−Pε,    1 ≥ s/r ≥ 1−ε.                  (TR28.2)

The useful regime has small ε. For n=exp(aβ+o(β)) even and P=exp(bβ+o(β)) with any fixed a,b>0, Pε vanishes faster than every exp(−Lβ). No physical matching of those scales is assumed. No lower bound for the other seven sectors follows.

## Sparse errors under the original normalized law

Use the intrinsic KT27R.1 bound E exp((β/4) Σ_S h) ≤ 2^(3|S|/4) on **arbitrary deterministic sets** of distinct faces, in the full law. It applies to these orientation fugacities by the PT20 crossing Fourier product. Each defective cube costs α=6−3√3 on its six faces by the transported cube identity, and incidence is ≤4. A specified set of k defect cubes costs probability ≤[2^(9/2) exp(−αβ/16)]^k. The F20.3 rooted connected subset count 14^(2(k−1)) gives probability ≤5N exp(−cβK) that a defect component of ≥K edges meets the spatial cubes of a fixed pair of consecutive slices or their intervening mixed cubes.

On the complementary event E use the F20.3–5 repair. Fill just components meeting this slab, by commuting steps of short lifted dual circuits. The resulting b' is closed on it, with the same class on both slices. On either slice put F=supp(hat b + b'), where hat b is the preferred sign word. Each F-face has either h≥1 or a defect cube within distance 2K+4. Spatial basepoints more than 8K+20 apart in the periodic max metric have disjoint source face sets. Thinning l given faces retains at least l/[C(K+1)^3]. Cost per retained source including choices is at most C(K+1)^4 2^(9/2) exp(−αβ/4). Thus for each deterministic set L of l faces,

    Q_P(E, L ⊂ F) ≤ exp(−c β^(1/4) l).                            (TR28.3)

Take any deterministic minimizer m. Components of supp(m+b') are Eulerian dual edge sets. Each has at least half its edges in F, by toggling that component in m. Consequently **every component** of

    J = F ∪ supp(m+b')

has at least half its edges in F, since all extra edges belong to F. In particular supp(m+hat b) ⊂ J. A wrong class in any minimizer requires an Eulerian component of length ≥n. Counting connected supports of length j by 3N·12^(2j), choosing error subsets at cost ≤2^j and applying TR28.3 gives the F20 mismatch and ⊥ probabilities ≤ε. No conditioning on successful decoding occurs in a probability estimate.

## Three pairwise gluings

Cut in x at 0 and n/2. Condition on **all** tangential links and tangential face bits on both three-dimensional spacetime cuts, including time. Let R have their actual marginal. Given R the two half cylinders are independent with identical laws on folding the second by reflection. Indeed every remaining interaction lies in one half, boundary-only factors are fixed, Haar is invariant under orientation reversal and binary signs are unoriented. Hard constraints give the same disintegration for almost every feasible R. Draw A,B₁,C independently from that conditional law given R. Use indices 1,2,3 for them. Each pair ij with i<j unfolds to the actual original torus law. The three pairs are dependent.

Fix the same time in all pairs. On H=[0,n/2]×T² fold their spatial cochains. Write m_ij^i,m_ij^j for the two restrictions of a chosen minimizer. The two restrictions agree tangentially at both ends. For a shared half i the preferred cochain is identical in its two uses, including the ends, because the raw links there are identical after folding. There is no need for a reflection-equivariant minimizer. Write the pair class as (t_ij,u_ij) where t=yz and u=(xy,xz).

Fold all three J sets into H. In the dual graph a tangential end face maps to a stub from the adjacent cube to a **separate terminal for that face**. The two cubes adjacent to a cut face before folding map to the same cube. Thus images of connected components stay connected, degrees stay bounded, and each edge has at most two preimages per pair. Except with probability ≤ε all three repairs succeed and every component of the folded union has size <n/2. Indeed for a component W with j edges, all original J components that contribute lie wholly over W. They contain together ≥j/2 F occurrences. One pair has ≥j/6 such errors in a deterministic preimage of ≤2j faces once W is fixed. Union bound over three pairs, at most 2^(2j) subsets, and ≤CN C₀^j possible connected W, then apply TR28.3 and sum j≥n/2. This argument uses only the three correct *marginals*. It never applies an unconditional sparse bound to a fixed boundary.

On this event sum the six restrictions over F₂. The result d is closed, vanishes tangentially at the ends by pairwise gluing, and is supported in the folded union since each half's preferred signs cancel twice. Its dual has only closed circuits. Any nonzero sum on a relative xy or xz cylinder requires a circuit winding around the complementary periodic direction, of length ≥n. Indeed such a sum counts mod two crossings of the corresponding coordinate section by dual edges, which is the winding parity by lifting a circuit. The sum of d on each such cylinder is exactly the sum of the three full plane fluxes. Also the difference of two restrictions on any shared half is closed and supported in that union. Its yz sums are constant along x by closure. A nonzero sum requires an odd number of stubs on one end, hence a component touching both ends by even degree at all internal vertices. Such a path costs ≥n/2. We obtain, outside probability ≤ε including all ⊥ events,

    t_12=t_13=t_23,                u_12=u_13+u_23.               (TR28.4)

## Normalization and selection

Assign arbitrary fixed ordinary bits on ⊥ for this calculation only. Given R and half 3, the labels of 13 and 23 are iid with some law p(t,v). For any z,w, TR28.4 gives

    Q_P(t=z,u=w) = E Σ_v p(z,v)p(z,v+w) + O(ε)
                  ≤ E Σ_v p(z,v)^2 + O(ε)
                  = Q_P(t=z,u=0) + O(ε).

This is an **unconditioned** additive error by coupling, even when a label is rare. Restore ⊥ at cost ≤ε. A separate experiment cutting in y now clears the remaining yz bit while leaving xz=0. Thus zero dominates each label up to ε, proving TR28.1. The trace ratio is exactly the chance of zero on all P slices. Subtract P−1 adjacent mismatches.

At fixed cutoff let P→∞ in the *one- and two-slice* statements only. Let Π be the full r-eigenprojection and d₀ its finite rank. By the compact PSD spectral theorem T^(P−1)/r^(P−1) converges in trace norm to Π (T² trace class). Thus q=Tr(ΠG)/d₀≥1/8−ε and

    q−ε ≤ Tr(ΠGTG)/(d₀ r) ≤ (s/r) q,

the last inequality from GTG≤sG. For small ε this proves TR28.2 after changing constants, and for larger ε enlarge C to make it trivial. There is no use of simplicity or a P-independent lower bound for the all-zero event as P→∞.

## What the common variable costs

Reuse [the OpenAI record](reading-openai.md). R28 reading of OpenAI/math at d8a83e95f2784780115951f4e26343f0de305676 in preprints, build files, by manuscript. Euclidean intro.tex 118–200 treats direct sums and wire costs. Arithmetic main.tex 2065–2140 uses a common auxiliary wire, a limiting flat and selection costs. Adelic main.tex 452–505 concerns archimedean corrections and trace randomization. Simultaneous main.tex 915–1000 uses neighboring exterior degrees and a joint midpoint. Dedekind main.tex 6000–6070 starts the activation comparison with common characteristic-zero data. The useful design choice here is a shared auxiliary half, with a single compatible marginal across observations. No integral minor, place comparison or arithmetic activation hypothesis has been verified for this measure.

Separately, [Alpöge](https://alpo.ge/remark.pdf) p.4 items 8–10,12,14–16 prices iterated theta lifts, multiplicity and averaging over a common period. The December project-zeros verification table at MIT lines 0–20 is distinct. See [the record](reading-alpoge.md) for module and mirror limitations. Our extra averaging is over a third conditional half with the same boundary, with no arithmetic identity invoked. At fixed R with reference half measure ν and weight W_R of integral Z_R, the three-half law relative to the actual R marginal times ν³ has density ∏ W_R(i)/Z_R³. Sampling R itself uses a pair, whose weight includes Z_R². Simply multiplying three half weights with the original boundary weight biases the cut by Z_R. One independent triangle costs one full pair plus one extra conditional draw. For example rejection for the latter takes mean 1/Z_R proposals with W_R≤1, positive for feasible R. There is no efficiency claim. Independent repetition m times needs m independent boundary samples and m such additions. A union bound costs mε. Three pairwise probabilities cannot be multiplied.

A tensor product with an independent symmetric two-state transition of flip probability a², for lattice spacing a→0, leaves all label comparisons unchanged while −log(1−2a²)/a→0. This is a limitation of the estimate, not an SU(2) counterexample. The symmetric-offset test in triangle28.py also shows why reflection symmetry alone does not imply the triangle equation. Scope search for magnetic flux decoder in main and open PRs, plus de Forcrand and Jahn on twisted SO(3)/SU(2) as in F20, yielded no matching decoder comparison in the returned material. No priority claim. Next apply this denominator and top bound to true compressed spatial and mixed marks, then attack short-component connected response.

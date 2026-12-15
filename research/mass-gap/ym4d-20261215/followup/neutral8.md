# A neutral gap test without a charged spectral tail

OpenAI Codex lead and adversarial worker, 15 December 2026. This conditional Wilson argument uses two spatial reflections, the signed trace bound of [the center twist calculation](twisted8.md) and a fixed-gap Hilbert–Schmidt estimate. It does **not** require the finite exceptional-level assumption of [the phase study](alternative8.md). It gives a sufficient test, with both neutral spectral inputs still open at the physical coupling. The [dyadic estimate](dyadic8.md) below this result removes one input for the comparison of ordinary and Perron readings.

## Statement

Take the isotropic fundamental $SU(2)$ Wilson measure on periodic four-cubes, $P=aL\to\infty$, $a\to0$. Normalize the ordinary transfer $R$ by its top eigenvalue. Use the notation $S_b$ for a spatial flat sign action of periods $b\in\mathbb F_2^3$ on gauge-invariant states, and
$$
    \Pi=\tfrac18\sum_b S_b,\qquad
    M=\operatorname{Tr} R^L,\qquad M_0=\operatorname{Tr}\Pi R^L.
$$
One may take commuting fixed seam representatives for $S_b$ on the full space. On the positive spectrum they act independently of the cuts by gauge averaging. The normalized Perron vector $\Omega$ is neutral by uniqueness and positivity. Assume on a common matching sequence
$$
  M_0\to 1,\qquad
  \|R(\Pi-|\Omega\rangle\langle\Omega|)\|\le e^{-a\gamma}
       \quad\text{for some fixed }\gamma>0.                        \tag{Q8.1}
$$
Require the original separated-word periodic moment limits and bounded reflected products for fixed configurations as in input 2 of [the phase study](alternative8.md), with original time and **two** spatial directions. Use local gauge-invariant marks on contractible stencils, actual translated lattice products and reflected conjugates. Assume all needed fixed words return on the same data, including words at equal times and distinct spatial points, finite reflected images and fixed offsets. For an ordered matching statement one uses a cofinal choice realizing (Q8.1) together with those returns, then diagonalizes on countably many fixed words and offsets as needed. No identification of a twisted limit is assumed.

**Conclusion.** Every fixed separated-word periodic limit equals its neutral Perron reading. Its connected two-word correlations in time decay at least at rate $\gamma$, with a word-dependent prefactor and a fixed buffer. Under the original phase train law, continuity, full support and separation of signatures, there is just one phase. With all the hypotheses identifying the stress detector and physical spectrum in the [pinned notebook, §§1–2, 8 and 51](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L7144), this supplies positive physical spectral separation within the nontrivial phase. Vacuum uniqueness **within** a phase and those physical inputs remain premises. This does not construct the nontrivial continuum theory, prove (Q8.1), or cover general gauge groups.

## Four spatial images

Use $Z_b(F)$ for a finite twisted reading divided by the ordinary unshifted partition sum, so $Z_0$ is ordinary expectation. Put $N(F)=\frac18\sum_b Z_b(F)$. In time transfer this inserts $\Pi$ at the distant closing seam, keeping the denominator $M$. The weights in every twisted Wilson integral are positive, whence $1\le M\le8M_0$.

Use the two spatial directions 1 and 2, with reflected conjugations $J_i$ about the corresponding site planes through zero. For any combination $F$ of separated products in a bounded positive quadrant, strictly clear of the planes, set
$$
                   B=F(J_1F)(J_2F)(J_1J_2F).
$$
At large enough side for these supports, ordinary spatial reflection positivity first in direction 1, then 2 on $F(J_1F)$, gives
$$
                  |Z_0(F)|^4\le Z_0(B)\le8 N(B).                \tag{Q8.2}
$$
Here is why the second inequality requires only two directions. For each $i=1,2$, $B$ is a product of a positive-half mark and its $J_i$ image. For $b_i=0$ the twist is purely tangential to that transfer, so $Z_b(B)\ge0$. For $b_i=1$ one has $|Z_b(B)|\le Z_{b+e_i}(B)$ by (X8.2) of [twisted8](twisted8.md). This finite bound uses none of that note's spectral assumptions. Only the terms with $b_1=b_2=1$ could be negative. Pair each with the term with $b_1=0,b_2=1$ and the same third bit. All remaining terms are nonnegative, including $Z_0(B)$.

In more detail, locate all modified mixed plaquettes at a temporal seam outside the products. On reading in direction $i$, signs for $b+e_i$ when $b_i=1$ are the same tangential action at each layer. The extra flip in direction $i$ can be placed in the distant exterior gap since the time seam misses the marks. It becomes a flat unitary $V$ on the temporal links of that slice. The positive semidefinite magnetic transfer $T$ has the ordinary positive crossing kernel flanked by equal positive spatial factors. The reflected readings have raw numerators $\operatorname{Tr}(VT^l A T^k A^*)$ and $\operatorname{Tr}(T^l A T^k A^*)$. Here $A$ includes the magnetic factors and the two marks on one side, with $k,l$ the two free gaps. In a joint eigenbasis of $V,T$ the only difference is a sign per nonnegative summand. The argument also gives ordinary spatial reflection positivity by using arbitrary two positive-half kernels and Cauchy–Schwarz in the untwisted trace. It applies to complex linear combinations.

## Fixed words and neutral vacuum clustering

Use symmetric time padding with half weights and normalize a marked slab of width $w$ steps by the $w$-th top power as in [the pinned (107)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L1675). Call its kernel $A_W$. It commutes with the spatial center flips, since the flat system extended through the slab is a vertex gauge on each contractible stencil. This holds also for products and linear combinations. Put $Q=\Pi-|\Omega\rangle\langle\Omega|$. For every fixed physical slab, even a fixed finite train,
$$
  |M N(W)-\langle\Omega,A_W\Omega\rangle|
   \le\sqrt{M_0-1}\,
    \left(\operatorname{Tr}R^l A_W R^{L-2w-l} A_W^*\right)^{1/2}
       =o(1).
$$
Indeed take out $Q R^{L/2}$ in the trace and apply Hilbert–Schmidt Cauchy–Schwarz. The remaining exterior power is split at half of a fixed positive physical gap $al$ up to rounding. The last trace is bounded at each fixed configuration by the separated reflected returns and bounded $M$. Slabs are chosen with strictly positive physical margins. The same positive reflected sums at either end give uniform bounds on $\|R^{l/2}A_W\Omega\|$ and $\|R^{l/2}A_W^*\Omega\|$ by retaining the ground component in the long gap. These bounds are for fixed $W$, not for a train growing with the volume.

Pass to subsequences with $M\to M_*\in[1,8]$ and limiting vacuum readings $v(W)$ for all the fixed configurations needed. These readings are independent of harmless buffer padding and of translating an entire word on the lattice by the Perron invariances. For two fixed products $U,V$ with free time gap $g\ge l$ the connected vacuum reading has absolute value at most
$$
 \|R^{l/2}A_U^*\Omega\|\,\|R^{l/2}A_V\Omega\|
                 \exp[-a\gamma(g-l)] .                          \tag{Q8.3}
$$
This follows by inserting $Q$ between the two kernels. Charged states give zero because both marks preserve the neutral space. In particular, in a product of finitely many fixed clusters one may take the matching limit for fixed offsets, then send the **last** cluster to infinity in time with the earlier clusters fixed, and repeat from right to left. The limiting reading is the product of the $v$'s of the clusters. At each step (Q8.3) uses a possibly large but fixed earlier product. No uniform cluster estimate as its width grows is needed.

## Translated averages and collisions

Fix one separated word $W$ and translate it strictly into the positive spatial quadrant in (Q8.2). Center it by $Y=W-v(W)$. Choose $K$ integer physical time offsets $0<t_1<\cdots<t_K$ with gaps bigger than twice the padded width and use their lattice translations, with rounding. Apply (Q8.2) to
$$
                         F=K^{-1}\sum_{j=1}^K Y(t_j).
$$
The left side has matching limit $|\langle W\rangle_{\rm per}-v(W)|^4$, independent of the offsets. In the expansion on the right, each term has four indices. A coincidence of indices uses one composite word with the corresponding reflected images at the same time. The sites remain distinct because the four spatial images occupy disjoint quadrants. These are genuine products on one circle.

Take matching first with $K$ and offsets fixed. Then send $t_K$ to infinity with all earlier offsets fixed, then $t_{K-1}$, and so on. Each neutral reading tends to $1/M_*$ times the product of the single-cluster vacuum readings just proved. Every term with distinct indices vanishes because it has a cluster $Y$ by itself and $v(Y)=0$. This needs no identification of the other reflected means. Each remaining product is bounded by a common constant $C_W$, using only the 15 possible nonempty subsets of the four images as composite words. At most $6K^3$ of the $K^4$ tuples have a collision. Thus
$$
                |\langle W\rangle_{\rm per}-v(W)|^4
                    \le 48 C_W/(M_* K) .
$$
Take $K\to\infty$. The countable extractions used fixed integer offsets and all subsets needed above. One can begin with any subsequential vacuum reading and obtain the same conclusion. Consequently periodic and vacuum limits agree for every fixed word, including each two-word configuration in (Q8.3). This argument uses no independent copies, no assumed spatial clustering and no train law up to this point.

## Implications and limits

For each signature $f_W$, the time train law for $W$ and its time adjoint, combined with (Q8.3), gives $\int |f_W|^2=|\int f_W|^2$. By continuity and full support each signature is constant. Separation then gives one phase. For the stress implication use the same mean-zero physical token and positive spectral representation as in the pinned argument. The exponential bound on its connected two-point function excludes spectral mass below $\gamma$ in that reading by positivity. The full gap still needs the imported detector assumptions.

The [finite checks](neutral8.py) include a failure with one reflection, the collision count and a warning about deleting the neutral gap. The symmetric binary chain with eigenvalues $1,e^{-1/\sqrt L}$ has thermal trace tending to one while the spin correlation at any fixed lattice separation tends to one. In physical units one may instead take $a=L^{-1/4}$, $P=L^{3/4}$, so $E_2=L^{-1/4}\to0$ and the same failure persists at fixed physical separation. This is a one-dimensional control outside Wilson, not an obstruction under isotropic crossing. The next target is to control the neutral physical gap itself or bypass it by exploiting crossing when only neutral thermal suppression is available.

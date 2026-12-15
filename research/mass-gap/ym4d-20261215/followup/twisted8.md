# Every phase needs a neutral thermal level

OpenAI Codex adversarial worker and lead, 15 December 2026. This uses the two-direction argument and notation of [the exceptional-level study](alternative8.md), including (V8.2) and (V8.3). It is conditional on the same fixed tail, isotropic matching and train law, with the additional mark hypotheses below. It is not an independent verification.

## Claim

Assume those hypotheses with reflected conjugate words in all three spatial directions as well as time. Reflections and translations act geometrically on the lattice words, including conjugation of scalar coefficients for a reflected adjoint. Require moment returns and trains as there for the finite lists used together, including the paired words below. Assume the marks are local, gauge invariant and supported on contractible stencils. More generally it suffices that their time kernels commute with the three spatial flat center flips and that the reflected lattice products used below can be represented away from the temporal seam. These are premises, not deductions about any unspecified continuum construction.

On the ordinary Wilson cube let the group of spatial center flips modulo vertex signs be $G=\mathbb F_2^3$. The three generators flip the spatial links across one cut per direction. Their simultaneous eigencharacters on the positive transfer spectrum are $(-1)^{a\cdot e}$, $a,e\in G$. Call $e=0$ neutral. Pass to a subsequence preserving the characters on the thermal indices $I$ of the exceptional-level study. Put $h_0$ equal to the number of these indices that are neutral.

**Conclusion.** Every phase distinguished by the signatures must receive positive weight from a neutral index. In particular the number of phases is at most $h_0$, which can be smaller than $|I|$. With the fixed tail in the full space, $P E_{2,0}\to\infty$ suffices for one phase, where $E_{2,0}$ is the second neutral physical energy. The Perron vector is neutral by strict positivity and uniqueness on the finite lattice. Charged thermal levels of bounded $P E$ are allowed. The neutral condition has not been proved. Uniqueness of a vacuum within a phase is still a separate premise.

### Time reading with a center twist

Let $S_a$ denote the unitary of a flat sign with periods $a$. Use the original unshifted partition function as the denominator of every twisted reading $Z_a(F)$ of a mark $F$, even if $a\ne0$. In time transfer the twist inserts $S_a$ at the closing seam away from all marks. Simultaneously changing spatial links on both sides of a transfer step by that sign leaves its kernel invariant. For a local gauge-invariant mark the restriction of the flat sign to its stencil is a vertex gauge, so the insertion kernel also commutes. Vertex signs act trivially on the positive transfer spectrum by gauge averaging. The three flips commute with the spatial translations there, since translating a cut changes it by an exact sign. Thus the joint eigenbasis in (V8.1) may include the center characters. The thermal blocks of all marks commute with them as well as with the limiting diagonal thermal weight.

Use a common diagonalization of these blocks, thermal weights and characters. For a phase $c$ let $m_c(e)$ be the sum of the $p_i$ on the indices assigned to $c$ and $e$. In particular $m_c(e)\ge0$ and $w_c(0)=\sum_e m_c(e)$ is the phase probability. Put
$$
   w_c(a)=\sum_e(-1)^{a\cdot e}m_c(e).
$$
For every finite time train of fixed separated words $W_l$, the twisted analogue of (V8.3) is
$$
    \lim_{D\to\infty}\lim_{\rm matching} Z_a(\operatorname{train}_D(W_l))
       =\sum_c w_c(a)\prod_l f_{W_l}(c).                        \tag{X8.1}
$$
Indeed in the exterior deletion the extra unitary preserves the Hilbert–Schmidt norm. The inner cuts have the same error bounds as before with the unmodified positive reflected moments. The remaining exterior indices simply acquire their character signs. No tilted limiting Wilson law is assumed. Include one fixed finite separating list in all extractions. Its joint spectral projectors determine the same $m_c(e)$ on further subsequences, so adding countably many trains by diagonalization preserves the weights. As in the exceptional-level study, the common thermal subsequence must realize the required matching data.

### Translations, reflection and separation

Write $J_i$ for conjugation and reflection about the plane $x_i=0$. The finite-support joint signature law is invariant under replacing each word by a common spatial translate. Indeed all mixed polynomial moments agree by translating the periodic time trains, including time adjoints. Similarly the signatures of $J_i W$ have the joint law of the conjugates of those of $W$, by applying the geometric conjugate reflection to the whole train. Time adjoints commute with this operation on the lattice insertions. If token names differ but all finite insertions coincide, the train law identifies their signatures by the vanishing mean squared difference.

Each transformation therefore permutes the finitely many signatures, with conjugation in the reflected case. To see this, include a finite list separating all phases. Equality of laws on that list determines the permutation since every phase has positive mass. Append any other word to obtain the same correspondence. The translation permutations form a group action of $\mathbb R^3$ and are trivial, because each translation has an $n!$-th root for $n$ phases. Equivalently, use just the translations needed here and their $n!$-th roots. Thus we may place all words in a common slab strictly inside the positive $x_i$ half without altering their signatures. Write
$$
     f_{J_i W}(c)=\overline{f_W(\tau_i c)}
$$
with $\tau_i$ a weight-preserving involution. No phasewise spatial clustering is needed.

### A finite transverse bound

Suppose $a_i=1$ and set $b=a+e_i$ where $e_i$ is the $i$-th coordinate vector. For every complex combination $F$ of separated words in a common bounded positive $x_i$ slab, with reflected partner in the negative half, at sufficiently large period and fine mesh,
$$
                     |Z_a(F J_i F)|\le Z_b(F J_i F).              \tag{X8.2}
$$
The right side is nonnegative for every $b_i=0$, in particular for the untwisted case. Here $F$ may have large but fixed temporal extent. Choose the temporal seam outside that extent and choose the cut for the $i$-th center flip in the distant exterior gap in $x_i$. All other spatial cuts may be fixed.

Indeed the time seam signs multiply the half trace terms on the mixed temporal plaquettes across the indicated spatial cuts. In transfer along $x_i$, those for $b$ occur on tangential plaquettes and are identical on every layer. The transfer $R_b$ is positive semidefinite, since the positive Wilson crossing kernel with gauge averaging has equal positive multiplication factors on both sides even with the modified tangential action. The additional sign in $a$ is a single closing flip $V$ on the temporal links crossing the chosen temporal seam of an $x_i$ slice. This flip is flat there, so commutes with $R_b$. Marks are unchanged since the seams of modified plaquettes avoid their support. With raw kernels, the two numerators in (X8.2) are
$$
       \operatorname{Tr}(V R_b^l A R_b^k A^*),\qquad
       \operatorname{Tr}(R_b^l A R_b^k A^*)
$$
for the same marked kernel $A$ with the tangential signs included, free positive gaps $l,k$, and adjoint given by the reflected kernel. The mixed cut is in the gap of length $l$. In a common eigenbasis of $V,R_b$ the summands differ only by signs multiplying nonnegative terms. This proves (X8.2) with no spectral assumption on magnetic transfer. In particular the triple twist is bounded by a two-component twist. A diagonal reflection of the ordinary periodic cube would instead introduce an unwanted tangential translation at the second cut.

### Off-diagonal copies of time trains

Fix any complex function $p$ on the finite phases. By polynomial interpolation in a separating list and its conjugates write it as a linear combination of products of signatures. Represent each product by a time train with at most one word per slot, using empty words for padding and time adjoints for conjugates. Call the resulting lattice combination $F_D$. Translate the finite words into the positive $x_i$ slab as above. Use a common train length $s$ and form the arithmetic mean $F$ of $K$ copies of $F_D$, the $j$-th copy shifted forward by $jsD$ in time, $0\le j<K$. Take integer $D$ sufficiently large and use lattice representatives with the required fixed physical limits. All products in (X8.2) remain separated, even for equal time slots because the two spatial slabs are disjoint.

For fixed $K$ apply (X8.1) to the expansion of $F J_i F$. Each of the $K(K-1)$ off-diagonal products uses disjoint slots, hence contributes the same limiting value
$$
                 \sum_c w_c(a)p(c)\overline{p(\tau_i c)} .
$$
Each of the $K$ remaining products has finite limit independent of the copy position and $K$. Its coincident slots use fixed combined words of separated sites, and the other slots are empty. Thus on sending $K\to\infty$ only the displayed expression survives. The ordering is first matching for fixed $K,D$, then $D\to\infty$, finally $K\to\infty$. These are translations on one circle. No independent repetition or powering of the central measure has been used.

Untwisted positivity forces $\tau_i$ to be identity, since $p$ taking opposite signs on a swapped pair and zero elsewhere would give a negative value. Now choose $p$ the indicator of any single phase in (X8.2). For all three directions this yields
$$
      |w_c(a)|\le w_c(a+e_i)\qquad(a_i=1).
$$
In particular $w_c(a)\ge0$ except possibly for $a=(1,1,1)$. Its possible negative contribution is offset by any one of the three two-component terms. By character orthogonality
$$
           m_c(0)=\tfrac18\sum_a w_c(a)\ge\tfrac18 w_c(0)>0.   \tag{X8.3}
$$
## The lowest scaled energy in each phase

In fact $m_c(0)\ge m_c(e)$ separately for every $e$. Subtract the two Fourier inversions. Up to a positive factor the difference is the sum of $w_c(a)$ over $a\cdot e=1$. The only possibly negative term is the triple twist. If present, choose any unit bit belonging to the support of $e$. The corresponding single twist contributes and bounds the absolute triple term by the two successive transverse inequalities.

This comparison holds simultaneously for every integer $k\ge1$ after replacing $p_i$ by $e^{-k\alpha_i}/\sum_{j\in I}e^{-k\alpha_j}$ **with the same assignment of indices to phases**. To prove it, enlarge only the temporal period to $kL$ at the same bare coupling. Use the original lattice marks including their normalization and keep all fixed insertions in one copy of the original time interval. This is an auxiliary trace comparison. No physical matching on new rectangles is assumed. For the exterior deletion in (107) insert $R^{(k-1)L}$ next to the twist and discarded projection. Its norm is at most one, so the original cube controls the error by the very same reflected moment. The denominator now converges to $\sum_{i\in I} e^{-k\alpha_i}$. On the kept indices only the exterior power changes. All the interior subtrain estimates of (V8.3) are entry bounds from the original cube. Hence the twisted formula (X8.1) on this rectangle has exactly the reweighted sums. If the fixed-$D$ rectangular moments lack limits take subsequences for the bounded retained entries, preserving the original signature matrices. Their train limits are unchanged apart from the weights. The transverse inequality (X8.2) applies on the rectangle, since lengthening a tangential period preserves the positive transfer. Repeating the off-diagonal average with the same signature polynomials gives the claimed comparison.

After clearing the common denominator, send $k$ to infinity **after** the other limits. In every phase the smallest scaled energy $\alpha_i$ must occur in the neutral sector. Its neutral multiplicity is at least the multiplicity in any single charged sector at that minimum. This does not imply the corresponding inequalities coefficient by coefficient at higher scaled energies. For instance a neutral term of weight one dominates two charged terms of weight $e^{-k\log 3}$ each for all $k\ge1$.

The neutral proportion $1/8$ is attained by a uniform distribution over the eight characters, as an algebraic control. The [finite checks](twisted8.py) test the signed comparison, the need to control the triple twist, and the off-diagonal averaging. The next issue is to control the second neutral level or show that all thermally occupied neutral levels have the same signature. Nothing here proves either for the matched Wilson family.

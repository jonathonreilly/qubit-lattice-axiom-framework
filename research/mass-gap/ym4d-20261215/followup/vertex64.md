# VE64. One Wilson law for all diagonal cuts from vertex spins

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Starting revision](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/2a41749b6e6f3b0a13b21c541aad27126034d504). Working proof, self-check only. No framework axiom or empirical input.

At each fixed $0<\beta<\infty$ there exists a translation-invariant infinite-volume Gibbs law of four-dimensional isotropic pure Wilson SU(2) which is symmetric and reflection positive for **all six** coordinate swaps and their lattice translates. The law may also be chosen jointly translation ergodic with the same tests. This supplies the simultaneous diagonal input in [MA63 §1](match63.md) by another construction. For axial bond positivity on Wilson components I still use [CU52 §§1–3](continuum52.md). Below I separate the part of the infrared application that needs no such input.

The inverse in [MA54 §§1–3](match54.md) concerned coupled bridges. Here each crossing consists of independent matrices controlled by a shared row. Conjugation has **exactly finite range** at fixed alphabet. The comparison of pressures follows MA54 §4. This replaces the inverse argument for existence and does not certify the old expansion or assert the result in every Wilson state.

## 1. Converting vertex spins to links

Let $p$ run through odd primes and use one uniform spin $a_x\in A=\mathbb F_p^{10}$ per vertex. Take the nondegenerate alternating form
$$
 [a,b]=\sum_{i=1}^5(a_i b_{i+5}-a_{i+5} b_i).
$$
Choose $u_p:\mathbb F_p\longrightarrow{\rm SU}(2)$ with $u_p(0)=1$, $u_p(-t)=u_p(t)^{-1}$ and empirical measures tending weakly to probability Haar. For example take the first $(p-1)/2$ terms of a fixed Haar equidistributed sequence on positive representatives and reflect. Such a sequence exists by the strong law on a countable uniformly dense family of continuous functions. Set
$$
 U_{xy}=u_p([a_x,a_y]).
$$
Reversing an edge inverts it. Every spatial relabeling acts on scalar site variables with no permutation inside a spin. Use exponent
$$
 \beta \sum_\square \tfrac12\operatorname{ReTr} U_\square
    +\delta_p\sum_{\{x,y\}\ {\rm face\ diagonal}}1_{a_x=a_y},\qquad
 \delta_p=1/p.                                                     \tag{1}
$$
Include both diagonals of each unit square once. Take an infinite-volume stationary spin Gibbs measure, for instance a subsequential local limit on even periodic cubes. Translation invariance and the finite-range conditional identities pass at fixed $p$.

**Local estimate.** Under (1) the conditional probability for one spin to lie in a given subspace of dimension at most seven, prescribed by the other spins, is at most
$$
               e^{48\beta+24\delta_p}p^{-3}.                       \tag{2}
$$
Indeed there are 24 incident faces and 24 diagonal neighbors. The ratio to uniform density is at most the exponential of the conditional oscillation. In particular any specified list of at most eight distinct sites has linearly dependent spins with probability at most eight times (2), by testing successive membership in the preceding span. The zero spin counts as dependent.

Let $V$ be any fixed finite vertex set and $E(V)$ all edges touching it, including those with just one endpoint in $V$. Fix exterior spins. Order $V$ and treat exterior vertices as earlier than all of it. Exclude the exteriors for which at some vertex its **exterior** neighbor list is dependent. By (2) this costs at most $8|V|e^{48\beta+24\delta_p}p^{-3}$ in probability. On every other exterior draw the spins in $V$ first under uniform product measure. At each new vertex with independent earlier neighbors $b_1,\ldots,b_k$ the map
$$
              a\longmapsto ([a,b_1],\ldots,[a,b_k])
$$
has rank $k$, since the form is nondegenerate. All $k$ new field labels are then jointly uniform conditional on the past, also after changing any orientation signs. The probability that any earlier list fails independence is at most $8|V|p^{-3}$ under the uniform draws. For each such list start with the fixed external vectors and expose the internal ones in order, testing membership as above. This argument does not condition the draws on later success. Couple with fresh independent labels by using the actual labels when the rank test succeeds and fresh ones otherwise. This gives the stated failure bound in total variation for the entire label vector relative to product uniform.

Now reweight the interior by all terms touching $V$. The diagonal terms change normalized expectations of unit bounded functions by at most $e^{24|V|\delta_p}-1$. Every face meeting $E(V)$ touches $V$ and conversely. The Wilson reweighting thus depends only on the edges in $E(V)$ and finitely many exterior links, with ratio of maximum to minimum at most $e^{48\beta |V|}$. Normalizing the coupled integrals costs at most four times that ratio times the failure probability. For continuous cylinder tests the remaining product empirical integrals approach product Haar integrals uniformly in exterior link data. The integrands for numerator and denominator range over compact families in supremum norm, so use finite nets. The denominators are uniformly bounded below at fixed $V,\beta$.

Consequently every local weak limit of these link laws as $p\to\infty$ obeys the Wilson conditional identities for $E(V)$, by integration against continuous exterior tests. Any smaller finite edge set is covered by some $E(V)$ and conditioning again inside that finite Haar integral gives its own identity. This proves the Dobrushin–Lanford–Ruelle (DLR) property. Compactness supplies a limit. Finite vertex gauge invariance follows by change of variables in the resulting conditional integrals. Exact Haar independence would be false at finite $p$, in particular on an exterior with two equal neighboring labels.

## 2. The diagonal cut at fixed alphabet

Take $h=x_i-x_j$. Only an $ij$ square and its transverse diagonal can meet both open sides of one level. Its shared vertices are $x,x+e_i+e_j$ of height $m$, with spins $a,b$. Its other vertices are $x+e_i,x+e_j$ with spins $s,t$ on levels $m+1,m-1$. Put $v_s=U(a,s)U(s,b)$ using the link rule above. In real unit-quaternion coordinates the crossing is
$$
 K_{a,b}(s,t)=\exp(\beta v_s\cdot v_t+\delta_p 1_{s=t}),\qquad
 K_{a,b}\ \ge\ (e^{\delta_p}-1)e^\beta I                           \tag{3}
$$
in quadratic form. Expand the first exponential in tensor powers for positivity. The second adds exactly the displayed diagonal. Without the correction, $a=b$ makes every $v_s=1$, so invertibility really would fail.

As $x$ ranges over the level each outer vertex occurs exactly once on its side. Use a row space with a shared level and one outer level, identifying the two outer levels by reflection. A crossing $C_m$ identifies the two copies of the shared spins by Kronecker deltas. In each fixed shared block it is the tensor product of (3) over $x$. Thus $C_m^\alpha$ for $\alpha=1,-1,1/2,-1/2$ is a product of commuting gates, each acting on one outer spin, controlled diagonally by the two shared spins. This follows blockwise by positive functional calculus. A local matrix, even one changing shared spins, conjugated by this product enlarges its support by at most the gates meeting the original support. All disjoint gates cancel first, by commutation. The norm cost is finite at fixed $p,\beta$ and fixed support, independently of the torus.

Assign factors meeting only two consecutive levels to that slab and split within-level factors equally between adjacent slabs. Each slab is a positive diagonal on that row pair, followed by exchanging the row roles with the required coordinate identification. The uniform counting weights can be assigned by the same rule. Its inverse conjugation and forward conjugation also preserve locality by cancellation and relabeling. There is no inverse of a deterministic copying map here. The shared identity is square on the common row coordinate.

## 3. From a comparison torus to one law

For this pair only, compare to a torus with periods $n(e_i-e_j),n(e_i+e_j)$ and $ne_k$ on the two remaining axes. It has $2n$ levels of $n^3$ spins. Use origins $l(e_i-e_j)$ on level $2l$ and $l(e_i-e_j)+e_i$ on level $2l+1$. Reflection through a level exchanges its neighboring origins and fixes tangential displacements. Split each $C_m$ into its positive square roots. Empty propagation from split to split is a matrix $P$ alternating with $P^*$, since the reflection reverses a slab and its half crossings and translation by $e_i-e_j$ repeats the chart. This identification closes at the final seam. The empty partition function is $\operatorname{Tr}(P P^*)^n\ge\|P\|^{2n}$, and $\log\dim P=2n^3\log|A|$.

For a local real half reading $F$, expand into products of spin multipliers on the successive rows. Shared-level multipliers may be put on the adjacent half. In the product from the central split outwards move the multipliers back to the split by conjugating by the intervening empty matrices. In symbols, with $Q_l$ the empty product up to the $l$th multiplier, the new insertion is the ordered product of $Q_l M_l Q_l^{-1}$, followed by the entire empty product. Sum over the expansion. Section 2 gives a local bounded insertion $B_F$ with support and norm independent of $n$ for all sufficiently large $n$. Reflection supplies the adjoint. Hence a reflected square inserts $B_F^*B_F$ between the empty propagations. A real reflection-odd cylinder inserts a skew-adjoint operator by expanding in antisymmetrized pairs of half readings. Such pairs span by splitting each configuration indicator and taking its odd part. On disjoint enlarged tangential supports these replacements multiply exactly. This follows from conjugation preserving products and commutation on disjoint supports at each step.

Let $G$ be a real reflected square or an odd reading, scaled to $|G|\le1$, and $K$ a bound on its insertion norm. Put $M\asymp n^4$ translates on a grid of fixed sufficiently large pitch with disjoint enlarged supports at each central level and disjoint normal slabs for distinct centers. Use even normal offsets. Omit boundary tiles in a parallelepiped of representatives. For $0<t\le1/2$, $tK\le1$, the inserted $1-tG$ costs norm at most one for a square and at most $\sqrt{1+t^2K^2}$ for a skew-adjoint mark. Taking the trace bound by dimension times norm and dividing by the empty partition function gives
$$
 \log E_{\rm torus}\prod_{b=1}^M(1-tG_b)
        \le 2n^3\log|A|+Mt^2K^2/2 .                                \tag{4}
$$
All these factors are pointwise positive. For any stationary spin Gibbs law $\rho$ of (1) its conditional density in the parallelepiped differs from that on this torus by at most $e^{O_{\beta,p}(n^3)}$ in ratio, since only boundary interactions change, including normalization. By $\log(1-tG)\ge-tG-t^2$ and Jensen,
$$
 -tM\rho G \le \log E_\rho e^{-t\sum_bG_b}
      \le O_{\beta,p}(n^3)+Mt^2(1+K^2/2).
$$
First let $n\to\infty$, then $t\downarrow0$. Hence $\rho G\ge0$. Both signs for odd readings give symmetry and real polarization gives the complex tests. The comparison torus depends on the selected pair, but $\rho$ stays fixed. This proves all six tests on one law. Spin half-space tests include all link tests with both endpoints in the closed half. Passing to the link limit in §1 preserves all tests on continuous cylinders and then by raw norm approximation.

## 4. Phase selection and an even-stride control

For the cube choice in §1 there is also axial **site** symmetry and positivity, directly. At fixed $p$ a coordinate axis interaction meets at most two consecutive levels. On an even periodic cube the two fixed site planes separate reflected halves conditional on their spins. Integrate squares, then take the two limits in the given order.

Here are details of the component step, including a version avoiding a bond-plane premise. Let $H$ be the full group of translations, or $2\mathbb Z^4$, and $\mathcal I_H$ its invariant algebra. For each axial site or diagonal reflection $J$ and every bounded odd local reading, average $k$ translates in the normal direction, at sufficiently large fixed even spacing. Use $e_i$ for site planes and $e_i-e_j$ for swaps. The midpoint of each pair is an allowed translated plane. Its reflection takes one mark to the negative of the other, and the two supports are on opposite sides. By positivity their raw inner product is nonpositive. The squared norm of the average is at most the original squared norm divided by $k$. Projection on $\mathcal I_H$ is unchanged by the averaging, so kills the odd reading. Since $J$ normalizes $H$, it commutes with this projection and fixes all invariant functions by density.

For a bounded invariant multiplier approximate in raw second norm by uniformly bounded local functions and translate them by elements of $H$ fully into the chosen half. They still approximate the multiplier. Apply positivity to their products with a bounded half reading. The limit gives positivity weighted by the squared modulus of the multiplier. Symmetry also disintegrates because the multiplier is invariant under $J$. Use a countable dense class and countably many planes. Moreover invariant multipliers can be approximated off any finite set in the same way, so the DLR identities disintegrate. Thus almost every $H$-ergodic component has the claimed tests, for the respective group. This uses the midpoint argument of [OB52 §4](oblique52.md) with translation **normal** to the chosen plane. Tangential translation would leave each mark straddling the plane and give no such test.

* With $H=\mathbb Z^4$, apply CU52 to the resulting stationary Wilson Gibbs components for axial bond positivity on gauge-invariant words. This gives the assumptions of [MA53 (2)](match53.md) and MA63 on one jointly ergodic component.
* With $H=2\mathbb Z^4$, even without CU52 one gets the infrared estimate in two-site units. The one-site forward shift need not act on that component. In the reflected form through zero the two-step translation is symmetric and positive, since its quadratic form is the reflected square through the site plane one step forward applied to the word translated two steps. Equivalently reflect the original word through the plane one step **behind** zero. The contraction proof iterates Cauchy as in MA53 using even translations only. Use those translations for $U,W$ in MA53 (3), measuring its padding $d$ in two-site units rounded up. The swap and time involutions act on them exactly as in that proof. Hence the same spectral cone holds for two-step energy and angles. Enclose any box in one aligned on even sites of width $2w$ with $w$ even. All parities, stride correlations and tangential tests of MA63 §§2–3 now use only even translations and site reflections. Positivity of the two-step transfer excludes nonzero point frequencies of this group on local words by convergence of the powers. $H$-ergodicity removes the remaining common atom after centering on the component. Thus MA63 (1)–(2) apply with $w,h,n$ measured in these units. This separate check gives no unit-stride bond assertion.

Neither (2) nor (4) is uniform in the alphabet and coupling together. There is no change of the prescribed spacing, no control of the pressure at a long period and no mass estimate here. The construction cannot be applied inside a fixed Gaussian display or to assert exact swap positivity on the ordinary periodic cube.

[Finite controls](vertex64.py) and [output](VERTEX64.txt) test the uniform label law, a bad exterior, a singular crossing, exact localized conjugation and all cut incidences. These are self-checks. The comparison uses the earlier lane's trace argument. For context see the distinct axial result of [Osterwalder and Seiler](https://www.sciencedirect.com/science/article/pii/0003491678900398) and the [reflection positivity survey](https://arxiv.org/abs/math-ph/0610025). No outside diagonal theorem is assumed.

# Repo search

FINISH row 1908, checkout `3a02e0740`. I searched Markdown and TeX on `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). Terms included `CA-FAIL`, `BC-gen`, `stationary Lyapunov`, clipped blocks, Dobrushin–Shlosman, private plaquette links, Gaussian domination and the Watson integral. The exact-label search found no proof of the link on those refs. The relevant hits supplied these steps.

| Source | Statement and use here |
|---|---|
| Main, `research/mass-gap/library/gap-ds-gauge.md` 83–97. Main, `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/sources/connected-response-literature-scan-20261109.md` 169–207 | Theorem W uses directional sums of couplings for whole translated cubes to prove uniqueness and decay. The scan distinguishes this kind of comparison from tests on boundary shells in *every* finite domain. |
| All five refs, `docs/GAUGE_VACUUM_PLAQUETTE_MIXED_CUMULANT_AUDIT_NOTE.md` 54–76 | A plaquette with a private Haar link has Haar holonomy conditional on the other links, before the tilt. This integration supplies the counterexample below. |
| Main, the vacancy-law note (T2, T4) and the cubic-walk note (V1–V3) | T2 and T4 give the component Fourier estimate and the torus sum rule for their spin menus. V1 gives the cubic return identities. V3's sharper numerical enclosure uses a 1,000-term external certificate. We use V1 and small hand bounds. |
| Lane, [Lemma SLAB](gap-invent-selective-max.md) 220–226, [CA-FAIL](gap-bridge-exercise-opus.md) 337–339, 368, and checks [1074](gap-bridge-exercise-check-astra.md) 94–164 and [1075](gap-bridge-exercise-check-opus.md) 257–301 | Two fixed spatial slices leave a three-dimensional $O(4)$ spin law. Check 1074 measures distance to changed pins. Check 1075 gives the spatial-average contradiction. [Row 1000](gap-d2-inputs.md) 54–58, 111–148 and [its check](gap-d2-inputs-check-astra.md) 137–177 supply the spin reflection argument used below. |
| Lane, [row 1867](gap-band-mid-fable.md) §2.2, [row 1889](gap-strong-planar-astra62.md) 17–19, 722 and [row 1907](gap-constraint-audit-opus.md) A1–A3 | Row 1867 applied the slab bound to thin blocks. Row 1889 distinguishes its fixed path rule from all planar criteria. Row 1907 identifies the missing implication. The three block suppliers and their checks are identified below. |

The two main sources for the integral are `docs/ADMISSIBILITY_RULE_RECORDS_THAT_MOVE_WITH_VACANCIES_THE_INFRARED_STIFFNESS_IS_SET_BY_THE_BINDING_SCALE_LONG_RANGE_ORDER_ABOVE_THE_NEUTRAL_SCALE_AND_NO_FULL_BOUND_AT_IT_BOUNDED_THEOREM_NOTE_2026-09-24.md` (T2, T4) and `docs/ADMISSIBILITY_RULE_CUBIC_WALK_RETURN_SUM_AND_SPHERE_STATIC_MAGNETIZATION_SUFFICIENT_BOUND_BOUNDED_THEOREM_NOTE_2026-09-15.md` (V1–V3).

The task-specific prior file was absent. The [November 8 digest](prior/repo-search-2026-11-08.md) covers other RG obligations. The [registry](open-registry.md) gave no competing owner for this implication. The [outline index](sa-index/README.md), [chunk 02](sa-index/chunk-02.md) lines 79–82 and 121–123, its [obligations](sa-index/obligations.md), and the [account index](sa-index/ca-full/README.md) locate the underlying law and symmetry. Sussman and Alpoge, with Claude and Codex, give the finite-bond Wilson conditional in `YM4_sketch_500.tex` 2094–2110. Lines 2614–2618 and `theorem_0_complete_account_raw_I.tex` 559–583 give the Haar gauge symmetry. Those statements contain no bound on mixing after pins. The supplied source revision is `31a47c543775`.

## Decision

**PROVED by hand.** The common whole-block comparison does not imply strong mixing after arbitrary common pins. The counterexample uses the same $SU(2)$ links, Wilson plaquettes, chord metric and planar blocks. It changes the plaquette couplings. At $\beta=6/5$ Neon's unweighted $8\times8$ cover contracts in this model, yet the pinned slab has long-range order. With positive weights the whole-block test works there at every finite $\beta$.

**PROVED by hand for the isotropic action.** Each of the three *printed comparison rules* requires $\beta<1$. Their nonnegative coefficients give this upper bound directly. In the conventions of check 1074 the slab threshold satisfies
$$
                   1<2I_3<6/5.
$$
Thus each printed rule already fails throughout the CA-FAIL range. There is no proved common ceiling here for all ways to estimate an intact planar block of the **isotropic** action. A same-coupling implication special to that action would need an additional Wilson theorem. The counterexample does not decide that implication.

This is research text. **PROVED** marks a written argument. **CITED** identifies a source used at its stated scope. **ARGUED** and **GUESSED** mark weaker readings. The plan was to compare the quantifiers, test the restriction, and bound the rules themselves. No new kernel computation enters the proof.

## 1. Which links may move?

Write $d(u,v)=|u-v|$ on the unit quaternions and $\delta_e h$ for the separate chord Lipschitz constant. Let $\gamma_D^\eta$ denote the canonical Wilson conditional on a finite free link set $D$. It has a positive continuous density for every exterior $\eta$, including exteriors of probability zero.

The property needed for the contradiction is already weak in its choice of test. For a coordinate $f$ on one temporal link $e$ it asks for $C,m>0$ such that
$$
 \big|\gamma_D^\eta f-\gamma_D^{\eta'}f\big|
      \le C e^{-m\,d_{\rm lat}(e,j)}
 \quad\text{if the two exteriors differ only at }j.                    \tag{1}
$$
The constants may depend on $\beta$. They must work for all $D,e,j$ and all common pins. Here $d_{\rm lat}$ can be the lattice sup distance between link midpoints. A bound for several changes follows by telescoping. Full strong spatial mixing implies (1). The common spatial pins touch the temporal test link. A bound in terms of the distance to the *entire* boundary therefore gives no decay as the changed rim recedes. The witness uses a raw temporal coordinate and a specified exterior. It leaves mixing for gauge-invariant tests, restricted pin classes excluding this exterior, and typical boundary data open.

For the whole-block test, fix a bounded vertex shape. Each block $B_a$ contains **all** links incident to its vertices. Use translated blocks on tori large enough to embed them. Let $n_j$ count the blocks containing $j$. For positive weights $v_e$, let $r_j^a(v)$ bound the chord Wasserstein cost inside $B_a$ divided by $d(\eta_j,\eta'_j)$ for one change outside $B_a$. The cost of a pair of samples is $\sum_{e\in B_a}v_e d(U_e,U'_e)$. Equivalently one can test all $h$ with $\delta_e h\le v_e$. A common condition is
$$
 \sum_{a:\,j\notin B_a} r_j^a(v)\ \le\ q\,n_jv_j
 \qquad\text{for every }j,\qquad q<1.                                \tag{2}
$$
Use fixed finite block range, uniformly bounded weight ratios and one $q$ for the stated tori. One random block update erases a change at $j$ in $n_j$ blocks. The sum in (2) bounds the cost created in the remaining blocks. This proves weighted contraction by a factor at most $1-(1-q)\min_j n_j/|\mathcal A|$, by telescoping single-link changes. It controls full link-Lipschitz tests.

| Row | How it supplies (2) | Domain of the outer update |
|---|---|---|
| [1854](gap-strong-bigblock-astra62.md) §§1, 8 and [check 1865](gap-strong-bigblock-astra62-check-opus.md) (a), (d) | The forest depends on the changed link. A child may use a fresh Haar gauge. Its directional estimate is $D_n^{-1}Kv\le qv$. | Whole translated squares. At the largest certified edge the two planar periods are at least $2^{72}+2$. The source takes the other periods at least six. Check 1865(e) allows three for the block bound. |
| [1840](gap-strong-edge-neon.md) 213–239, 305–328 and [check 1871](gap-strong-edge-neon-check-opus.md) §§6–8 | GF2 bounds the joint unweighted cost $R_j^a$. Over the six planes the event sum is at most $600\alpha_0$ with $n_j=600$. Thus (2) holds with $v=1$ when $\alpha_0<1$. | Whole $8\times8$ squares. Every period is at least ten. |
| [1885](gap-band-carbon.md) §§2.1–2.3 and [check 1894](gap-band-carbon-check-opus.md) F4, F6, F9, F10, F14 | Joint corner-pair updates give the directional rows in (2). Use the checker's corrected root transpose and large-square estimates. | Whole $4\times4$ and $8\times8$ squares, or two planar periods at least $2^{34}+2$ or $2^{40}+2$ for the height estimates. |

All three comparisons allow fixed centre signs. The Haar integral restores the forest coordinates in the block law. The full-link estimates and the torus period restrictions both survive that integral. The transfer and purity statements in these sources use untwisted tori.

**PROVED.** Restricting a certified response to the free coordinates can fail even for the *isotropic* Wilson conditional. Put $Q$ in spatial directions 1 and 2 at time zero. Let $e$ be a temporal spoke from $x\in Q$ and $j$ its parallel translate one step in spatial direction 3. Then $j\notin B(Q)$ and the two links share one face. For every exterior of $B(Q)$ the marginal of $U_e$ is Haar, by the gauge at $x$. One can even fix $e$ as a gauge coordinate and lift with the same Haar variable in both copies. The measured response at $e$ to $j$ can be zero.

Now leave just $D=\{e\}$ free. Set every other link to $1$ and change $j$ from $1$ to $-1$. The densities of $U_e$ are proportional to $\exp(6\beta\operatorname{Re}U_e)$ and $\exp(4\beta\operatorname{Re}U_e)$. The mean of $\operatorname{Re}U_e$ increases strictly with its field, since its derivative is its positive variance. Hence the response is positive for every $\beta>0$. This is a failure of the restriction of the response coefficient. It does not require long-range order.

[Theorem R(d)](gap-blockcrit-opus.md) 130–152 and [Theorem R-W(d)](gap-strong-edge-neon.md) 315–328 charge every block whose conditional has changed. Relative to the unpinned torus, a block touching a *common* spatial pin already has a different conditional. Such blocks meet the test link itself. A comparison that works uniformly for the intersections $B_a\cap D$ would instead allow the two pinned laws to be compared directly. Only blocks meeting a changed exterior link, or its plaquette neighbours, would then carry a discrepancy. The cited rules check the intact $B_a$.

**PROVED for the stronger premise.** Suppose (2) holds with the same constants for $B_a\cap D$, for every $D$ and every fixed common exterior. This premise implies (1). To see it, fix the test link $e$, scale the smallest $v_i$ to one, and use weights $v'_i=v_i\exp[-t\,d_{\rm lat}(e,i)]$. Locality and bounded block size give a fixed $R$ from each influencing link to every output of an affected block. Thus the clipped comparison with weights $v'$ has factor $q'=q e^{tR}<1$ for small $t>0$. Only finitely many blocks meet a finite $D$. Call their number $b$. The resulting averaged update contracts the weighted distance by at least the fraction $(1-q')\min_j n_j/b$.

Now change just the fixed exterior link $j$. Starting from the same free configuration, only blocks with an output on a plaquette containing $j$ can see the change. Their number is bounded independently of $D$. Their total weighted diameter is at most $C_0 e^{-t d_{\rm lat}(e,j)}$, by the same range bound and the bounded weight ratios. Apply one averaged update to each stationary law. The triangle inequality bounds their distance by its contracted value plus $C_0 e^{-t d_{\rm lat}(e,j)}/b$. Solving this inequality cancels $b$ and proves (1), since the output weight at $e$ is at least one. This identifies the additional uniform estimate that would connect a block test to CA-FAIL.

## 2. A Wilson plaquette model that separates the conditions

**PROVED.** On a four-torus keep the temporal plaquettes from time 0 to time 1. Give them coupling $\beta$ and give the other faces coupling zero. For a spatial bond $xy$, write $A_{xy},H_{xy}$ for its bottom and top links. Let $T_x$ be the temporal link between them at $x$. The active weight, with fixed signs $\sigma_{xy}$, is
$$
 \prod_{\langle xy\rangle}
 \exp\!\left[\beta\sigma_{xy}\operatorname{Re}
       (T_x H_{xy}T_y^{-1} A_{xy}^{-1})\right].                       \tag{3}
$$
Each active spatial link appears in just one factor. This is a finite-range, gauge-invariant, positive Haar density. On an even temporal torus one may also activate every layer $2k\to2k+1$. Each spatial copy is still private and each input sees only its own active layer. All the bounds below then hold for a fixed period-two interaction.

Consider any intact $B(Q)$. If $T_x$ is free, one of its two endpoints is in $Q$. Thus on **every** spatial bond from $x$, at least one of the two copies is free. At fixed temporals, integrating either free copy gives the same constant
$z_\beta=\int\exp(\beta\operatorname{Re}U)\,dU$, independently of all remaining links in that face. The private copies can be integrated separately. Any factor with both copies fixed has both temporals fixed. Hence all free temporals are independent Haar, for every exterior. Conditional on them, the spatial pairs are independent.

A pair with one free copy has a translated law $\nu_M$, with density $z_\beta^{-1}\exp(\beta\langle U,M\rangle)$, $|M|=1$. The centre $M$ is a product of the three other links, with the sign and inverses dictated by the face. If both copies are free, draw one Haar, then draw the other from $\nu_M$. Draw links belonging to no active face independently Haar.

These rules give a joint comparison. Use the same free temporals and the same first Haar copy in each pair. In $\nu_M$ one can couple a common Haar mass $a=\exp(-2\beta)$ identically since $z_\beta\le e^\beta$. The residual law is the left translate by $M$ of a fixed law. Translating the same residual sample by $M,M'$ costs exactly $d(M,M')$. Thus the expected cost of the second draw is at most $c\,d(M,M')$, $c=1-a<1$. At $\beta=0$ use identical Haar samples throughout. Multiplication by a fixed unit quaternion and inversion preserve the chord distance.

An exterior spatial link can change only the free partner on the same bond. An exterior $T_y$ can affect at most one output on each of six incident spatial bonds. Every temporal output has cost zero. For the translated covers in §1 give spatial links weight 1 and temporal links weight $24 n_{\max}/n_{\min}$. For a spatial input $j$, its copy belongs to $n_j$ blocks, since the two links are translates. Its sum in (2) is at most $cn_j$. For a temporal input $j$, the union of blocks containing either copy on the six bonds counts at most $12 n_{\max}$ with multiplicity. Thus (2) holds with $q=\max(c,1/2)<1$ at **every finite** $\beta$. The output-indexed BC-gen of row 836 also follows directly. Give temporal inputs left weight $(1-c)/4$ and spatial inputs weight 1. Into a spatial output at most one other spatial copy and two exterior temporals contribute, with weighted sum at most $c+2(1-c)/4<1$ per block. Into a temporal output the sum vanishes.

**PROVED for the exact unweighted cover of row 1840.** Take $\beta=6/5$, all six coordinate-plane orientations and $N=8$. The row's own one-link input gives $W_1(\nu_M,\nu_{M'})\le(\beta/4)d(M,M')$. Its hand proof applies to every field on $S^3$. In each face above, changing one link by $d$ therefore costs at most $3d/10$. One may apply the dual bound to one independent pair at a time. [Corollary V1](gap-vmf-lip.md) 202–220 and [its check](gap-vmf-lip-check-opus.md).

For a temporal input at $y$, project the part of $Q$ at times 0 or 1 to a set $X$ of spatial sites. An input outside the block has $y\notin X$. A spatial bond from $y$ can then cost something only if its other endpoint belongs to $X$. Summing over spatial translates counts every edge from $X$ to its complement once. The relevant time translates and counts for each plane are as follows. All periods are at least $N+2$.

| Plane of $Q$ | Relevant time translates | $\lvert X\rvert$ | Outgoing spatial edges per translate |
|---|---:|---:|---:|
| Two spatial axes | $2$ | $N^2$ | $2N^2+4N$ |
| Time and one spatial axis | $N+1$ | $N$ | $4N+2$ |

The square has two normal neighbours per site and $4N$ side edges. The line has four normal neighbours per site and two end edges. There are three planes of each type. For $N=8$, the time multiplicities and site counts give $n_j=3(2\cdot64+9\cdot8)=600$ for a temporal link. The number of affected pairs, summed over blocks, is at most $3(2\cdot160+9\cdot34)=1878$. With $v=1$ the directional ratio in (2) is at most
$$
                 \frac{3}{10}\frac{1878}{600}=\frac{939}{1000}<1.      \tag{4}
$$
A spatial input has ratio at most $3/10$. An inactive input has ratio zero. These bounds hold for every exterior, all fixed signs, all periods at least ten and all couplings from zero to $6/5$. Equation (4) supplies the outer test by direct integration. The specific GF2 majorant used to certify the isotropic model is analyzed in §4.

The separation also holds with **strictly positive strengths on every plaquette** at $\beta=6/5$. Give each inactive face strength $\varepsilon\beta$. For a fixed $8\times8$ block, its normalized conditional density and its first exterior derivatives converge uniformly to those at $\varepsilon=0$. Indeed the density is a ratio of finite integrals of smooth functions on compact sets, and its denominator has a positive minimum. The local face and sign patterns form a finite list for these periods. For a unit Lipschitz test subtract its value at one block configuration, so its supremum is at most $2|B|$. Integrate the derivative of the density difference along the changed link's great-circle arc. Its length is at most $\pi/2$ times the chord. Each exterior response in (4) thus increases by at most $o(1)$, uniformly over tests and exteriors. Only finitely many translated block events meet a given link, uniformly in the torus. Some $\varepsilon>0$ preserves the strict margin. The new faces contain no $T_x$ from the active layer. They leave its pinned law below unchanged.

**Which hypothesis separates the models.** Set all signs positive. Pin the spatial links at both times to 1 and leave the $T_x$ free. Equation (3) becomes $\exp(\beta\sum_{\langle xy\rangle}T_x\cdot T_y)$. This conditional is **identical** to the slab conditional of the homogeneous isotropic Wilson action at the same $\beta$. Section 3 proves that it violates (1) at $6/5$. Thus even a strict whole-block contraction, on the same finite shapes and on all sufficiently large tori, can coexist with precisely the CA-FAIL witness. The example uses unequal plaquette strengths away from the slab. It proves a failure of implication from the common comparison premise, without asserting a new edge for homogeneous Wilson theory.

## 3. The slab obstruction above $2I_3$

**PROVED at the scope needed here.** Let $s_x=T_x\in S^3$ with normalized Haar measure. Put
$$
 D(k)=\sum_{i=1}^3(1-\cos k_i),\qquad
 I_3=\int_{[-\pi,\pi]^3}\frac{1}{D(k)}\,\frac{d^3 k}{(2\pi)^3}.
$$
On even periodic cubes of side $L\ge4$, count each unoriented bond once. Put $V=L^3$ and $\bar s=V^{-1}\sum_x s_x$. Then
$$
 \liminf_{L\to\infty,\ L\ {\rm even}}\mathbb E_L|\bar s|^2
       \ \ge\ 1-\frac{2I_3}{\beta}.                                  \tag{5}
$$
This is the Fröhlich–Simon–Spencer argument. Row 1074 cited their theorem. The repository already proves the reflection step and the finite spin sum rule at neighbouring scopes. The dimension and the number of spin components enter as follows. [Row 1000](gap-d2-inputs.md) 54–58, 111–148 and [check of the spin sum rule](gap-compress-check-astra.md) 67–93.

Fix a unit $u\in\mathbb R^4$ and a real site field $h$. Let $Z(h)$ integrate $\exp[-\frac{\beta}{2}\sum_{xy}|s_x-s_y-u(h_x-h_y)|^2]$. At $h=0$ this is the spin weight up to a constant. For any bond-bisecting reflection, let $h^+$ and $h^-$ copy each half of $h$ to its mirror. The crossing factor has vectors $a=s_x-uh_x$, $b=s_y-uh_y$ and kernel
$$
 e^{-\beta|a-b|^2/2}=e^{-\beta|a|^2/2}e^{\beta a\cdot b}e^{-\beta|b|^2/2}.
$$
The middle exponential is a positive Gram kernel by its tensor power series. Products of the crossing kernels have the same property. Absorb the remaining factors into the two half integrals. Their product Haar reference measures agree under reflection. Cauchy–Schwarz gives $Z(h)^2\le Z(h^+)Z(h^-)$. This verifies Lemma RP of row 1000 for reflections in each of the three lattice directions.

Fix $h(0)=0$. A maximum exists. Indeed $Z$ is continuous, and as $\|h\|_\infty$ tends to infinity on this finite connected graph, the largest bond difference tends to infinity. Each spin difference has norm at most two. That bond drives $Z(h)$ to zero while the other factors are at most one. Among maximizers take one with the fewest nonzero bond differences. If any such bond exists, reflect through it and the opposite cut of the even torus. Both copies attain the maximum. Their total numbers of nonzero differences are twice the old number off the cuts. At least one copy has fewer. Subtracting its value at the origin restores the normalization. This contradiction proves $Z(h)\le Z(0)$.

Differentiate $Z(th)$ twice at zero. The finite spin integral has bounded derivatives near zero. With $\mathcal L$ the positive graph Laplacian, summation over unoriented bonds gives
$$
 \beta\,\mathbb E\!\left[\left(\sum_x(s_x\cdot u)(\mathcal L h)_x\right)^2\right]
             \le \langle h,\mathcal Lh\rangle .
$$
For a real unit eigenvector of eigenvalue $\lambda>0$, the spin coefficient along it has second moment at most $1/(\beta\lambda)$. The Laplacian eigenvalues, with multiplicity, are $2D(k)$, $k\in(2\pi/L)\mathbb Z^3$ modulo $2\pi$. Parseval over the four spin components leaves the constant mode and gives
$$
 \mathbb E|\bar s|^2\ge
 1-\frac{4}{\beta V}\sum_{k\ne0}\frac1{2D(k)} .
$$
For the limit use $D(k)\ge2|k|^2/\pi^2$ on the centered cube, by concavity of sine on $[0,\pi/2]$. The shell $\|m\|_\infty=j$ for $k=2\pi m/L$ has at most $24j^2+2$ points. The normalized sum from $0<\|k\|_\infty\le\delta$ is $O(\delta+1/L)$, by summing a constant times $(24j^2+2)/(Lj^2)$. Away from zero ordinary Riemann sums converge. This proves (5).

To apply (1) on $\mathbb Z^4$, take the spatial cube of radius $r$ about $x$ inside a spin torus with $L>4r+4$. Conditional on the outside spins, its interior law is the open Wilson slab conditional with the two spatial slices pinned. Only the one-site spatial rim enters. Its number of sites is at most $(2r+3)^3-(2r+1)^3$. For a component of $s_x$, (1) would bound the oscillation in rim values by this number times $Ce^{-mr}$. Its unconditioned mean is zero by spin inversion. Thus its conditional mean has absolute value at most that oscillation. For $y$ outside the cube, each component covariance with $s_y$ has the same bound. The fraction of sites inside the cube is $(2r+1)^3/V$, where $|s_x\cdot s_y|\le1$. First let $L$ tend to infinity, then $r$ tend to infinity. Averaging $s_x\cdot s_y$ gives $\mathbb E|\bar s|^2\to0$, contrary to (5) at every $\beta>2I_3$. The argument uses spatial averages. By $O(4)$ symmetry each component contributes one quarter of the same second moment. Equality at the threshold stays open in this test.

### A hand comparison with the two rational couplings

**PROVED.** Write $\phi(k)=\frac13\sum_i\cos k_i$, and write $E$ for normalized integration on the momentum cube. By the cubic-walk identity V1, $3I_3=E\big[(1-\phi)^{-1}\big]$. For $p_{2n}=E\phi^{2n}$ the first five numerators over $6^{2n}$ are $1,6,90,1860,44730$. The count is $\sum_{a+b+c=n}(2n)!/(a!^2b!^2c!^2)$, since a closed walk takes equal numbers of steps in each pair of opposite directions. Odd moments vanish by a shift by $(\pi,\pi,\pi)$. The five terms have sum
$$
 S=\frac{2187882}{1679616},\qquad \frac{651}{500}<S<\frac{131}{100}.
$$
These small counts were already used in [the spin comparison](gap-compress-check-astra.md) 114–145. The following bounds replace the large arithmetic certificate for the comparisons needed here.

The finite geometric identity leaves remainder $E[\phi^{10}/(1-\phi)]$ after these terms. It is nonnegative. The ball of radius $\sqrt6$ lies in the cube since $\pi>3$, from $\sin(\pi/6)<\pi/6$. On $|k|\le\sqrt6$, $\phi\ge1-|k|^2/6\ge0$. Radial integration on this ball gives
$$
 3I_3\ \ge\ S+\frac{3\sqrt6}{\pi^2}\int_0^1(1-t^2)^{10}\,dt .
$$
Integration by parts gives the integral as $\prod_{j=1}^{10}2j/(2j+1)=262144/969969>27/100$. Use $\sqrt6>22/9$ and $\pi^2<10$, so $3\sqrt6/\pi^2>11/15$. For the elementary upper bound on $\pi$, polynomial division gives $\int_0^1 x^4(1-x)^4/(1+x^2)\,dx=22/7-\pi>0$. Thus $3I_3>651/500+(11/15)(27/100)=3/2$.

For the upper bound, pair the integrals at $\phi$ and $-\phi$. The resulting nonnegative geometric series gives $3I_3=\sum_{n\ge0}p_{2n}$. On $\phi\ge0$ use $\phi^{2n}\le e^{-2n(1-\phi)}$. The three coordinates separate and give
$$
 p_{2n}\le 2J_n^3,\qquad
 J_n=\frac1\pi\int_0^\pi e^{-(2n/3)(1-\cos t)}\,dt .
$$
On $[0,\pi/2]$, concavity of sine on $[0,\pi/4]$ gives $1-\cos t\ge4t^2/\pi^2$. On $[\pi/2,\pi]$ it is at least one. Extend the first Gaussian integral to infinity. For $n\ge5$,
$$
 J_n\le \sqrt{\frac{3\pi}{32n}}+\tfrac12e^{-2n/3}<\frac{3}{5\sqrt n}.
$$
Indeed $\sqrt{3\pi/32}<11/20$. The function $\sqrt n\,e^{-2n/3}$ decreases for $n\ge5$, and $e^{10/3}\ge\sum_{j=0}^5(10/3)^j/j!>24>10\sqrt5$. Hence
$$
 3I_3 < \frac{131}{100}+\frac{54}{125}\int_4^\infty t^{-3/2}\,dt
       =\frac{131}{100}+\frac{54}{125}<\frac95 .
$$
Together these inequalities give $1<2I_3<6/5$. The sufficient ordering threshold remains $2I_3$. The critical coupling is a separate quantity.

## 4. Direct upper bounds for the three isotropic rules

These bounds apply to the displayed positive comparison matrices. They do not bound the optimal coupling of the block laws. Put $x=\beta/4$.

### Row 1840, GF2 with one-, two- and three-link plaquette updates

**PROVED.** GF2 with its printed zero-lower-field prices on a nonempty full vertex block requires $\beta<1$. The forest, the partition and the Lyapunov vector may depend on the exterior event.

Reuse the corrected forest count of [check 841](gap-blockcrit-check-astra.md) 332–353. A tree with $k$ vertices in $Q$ and an outer root has degree sum at most $2k-1$ over $Q$. A tree with no outer root has degree sum $2k-2$. Thus some vertex in $Q$ has forest degree at most one. Select seven free links there and call this set $S$.

Each output $u\in S$ has at least five perpendicular inputs $i\in S$. Each such pair determines one plaquette. If $u$ belongs to a pair or triple, its designated update face can contain at most **one** such $i$, since only two edges of that face meet the vertex. For every other perpendicular $i$, that input lies outside the designated face and outside the update. The GF2 right side for input $i$ then contains at least $xv_u$.

Here the lower bound is on the **formula for the price**. For a singleton it is the printed $xv_u$. For a pair the external-staple term contains $\beta a_{11}(0,q)v_u$. At zero lower field, $a(0)=1/4$, $c_{\rm mid}\ge1$ and the correction in $a_{11}$ is nonnegative. For a triple the external term contains $s_3v_u$, with the same zero lower field and a nonnegative error allowance. Thus $s_3\ge x$ whenever its estimates are defined. The value $1/4$ is also the zero-field component variance. The four equal coordinate second moments on the unit sphere sum to one. The terms for several outputs touched by the same input add in the stated GF2 sum. [Row 1840](gap-strong-edge-neon.md) 127–134, 156–164, 182–192, 219–227.

Sum $v_i\ge1+\sum_{c\not\ni i}\mathcal M_c(i;v)$ over $i\in S$. Keep only those external-face terms. Every $v_u$ occurs at least four times, so
$$
                  \sum_{i\in S}v_i\ \ge\ 7+4x\sum_{u\in S}v_u .
$$
No positive vector passes at $\beta\ge1$. The older one-link result $4/(2+\sqrt{10})$ uses every perpendicular contact. Importing that older ceiling into GF2 would discard the effect of the grouped face.

### Rows 1854 and 1885, nested square updates

**PROVED.** Both rules must solve their last axial row. Before its one pin, a leaf of $N$ sections has four normal spokes and two rungs per section, and two outward axial end links. Its contact graph has $6N+2$ vertices of degree six. At an interior section a transverse link has four perpendicular contacts and two matching axial neighbours. At a row end the outward axial link replaces the missing axial neighbour. The end link meets the six transverse links there. Removing the one pin leaves $6N+1$ vertices and $18N$ undirected contacts. These are the leaf counts proved in [row 1854](gap-strong-bigblock-astra62.md) 267–271 and [check 1865](gap-strong-bigblock-astra62-check-opus.md) (d).

Row 1885 groups at most two disjoint normal pairs per section. Delete each paired contact. Its face contains only the paired links inside this block. Every surviving contact in either direction is a singleton step of price $x$, or an external-staple step with self coefficient $c_{\rm self}\ge x$. The latter follows from the zero lower field term in (2.2)–(2.3) of that row. The cross coefficient is nonnegative. Thus the leaf comparison dominates $xA$ entrywise, where $A$ is the symmetric adjacency after deletion. There are at least $16N$ surviving contacts. The leaf rule requires a convergent nonnegative walk sum, equivalently a strict spectral-radius margin in this test. A supersolution $v\ge{\bf1}+Lv$ for its matrix $L$ gives such a margin by bounding $\max_i(Lv)_i/v_i<1$. See [row 1885](gap-band-carbon.md) 115–121, 146–160, and [its finite leaf implementation](../carbon5/generate_and_verify_strong_edges.py) 274–297.

The constant-vector Rayleigh quotient gives $\rho(A)\ge32N/(6N+1)$. Since $L\ge xA$, positivity gives $\rho(L)\ge x\rho(A)$, for example by taking powers. Hence the two-link leaf requires
$$
             \beta<\frac{6N+1}{8N}.
$$
For $N=4,8$ these bounds are $25/32$ and $49/64$. On growing squares the upper bound tends to $3/4$. The row's large-square estimates must cover the same open leaves. With singleton updates only, all $18N$ contacts remain. This recovers row 1854's stronger necessary condition $\beta<(6N+1)/(9N)$. A different leaf solve can change either bound.

**CITED, sharper for one rule.** For the specified one-link pin choice of row 1854 and $N\ge2^{72}$, its reverse certificate already excludes
$$
                 \beta\ \ge\ b_{\rm hi}=\frac{125531150839}{250000000000}.
$$
Its hand comparison already excludes $\beta\ge13/25$ there. The maximum of its *fixed upper table* and the upper bound on the *rule* are distinct. The [proof](gap-strong-bigblock-astra62.md) §§6–7, [check](gap-strong-bigblock-astra62-check-opus.md) (c)–(d), and [Lean receipt](../lean/strongedge/RECEIPT-BigBlockEdge.md) specify the distinction. The receipt covers the integer inequalities using Lean's kernel and `Init`, with no axioms reported for the five declarations. The analytic passage to the finite square is a hand proof.

**PROVED for the isotropic action at small coupling.** Without gauge fixing, the one-link comparison has price $x$ for each shared plaquette. Each link has six plaquettes with three other links each. In every free set the matrix therefore has row sum at most $\alpha=18x$. For $\beta<2/9$ the nonnegative comparison series converges uniformly, with the same bound for every choice of common pins. A changed exterior link at lattice distance $d$ can enter only after at least $\lceil d\rceil$ plaquette steps. The mean discrepancy of a unit Lipschitz test on one link is bounded by $2\sum_{k\ge\lceil d\rceil}\alpha^k$, using chord diameter two. This gives (1) in that range. Here deletion only removes terms from the same one-link matrix. [Lemma DC](gap-vmf-lip.md) 222–313 and [its check](gap-vmf-lip-check-opus.md).

## Ladder update

- **PROVED.** Keep CA-FAIL on the rung that requires mixing of the full link specification for all finite free sets and all exterior data. Its sufficient obstruction is $\beta>2I_3$. The hand bounds $1<2I_3<6/5$ suffice for both decisions here.
- **PROVED.** Remove CA-FAIL as a ceiling on the common whole-block test (2). Even the unweighted $8\times8$ test can pass with the CA-FAIL slab in the same plaquette system. For the isotropic Wilson action, the three printed rules have the separate necessary bounds in §4. One is therefore an upper bound for those literal rules. On the isotropic action, (1) follows directly at $\beta<2/9$. For larger couplings where a whole-block rule passes, the implication on that action alone remains open here.
- **ARGUED.** A stop on every future isotropic planar estimate would need a Wilson-specific obstruction for the exact block response, or a proof that it controls arbitrary interior pins. No such result was found. **GUESSED.** A different isotropic block estimate might reach a larger edge. Its threshold is open.

RESULT: Whole vertex-block contraction does not imply all-pinnings strong mixing as a criterion. The three printed isotropic rules each require beta < 1 by their own inequalities. The slab obstruction starts at beta > 2 I_3, with 1 < 2 I_3 < 6/5. A common cap for arbitrary planar estimates of the isotropic Wilson action remains open.

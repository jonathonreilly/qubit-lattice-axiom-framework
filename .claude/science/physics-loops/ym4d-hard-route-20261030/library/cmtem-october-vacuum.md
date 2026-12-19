# The first October vacuum increment on a periodic cover

FINISH row 2320. Record revision `b44922bd98da453025c391b694b097d3caddd7f3`. The October source pin is `3456e5e75cf8d4cd558955a5c7638fba2d68f464` in `yang-mills-group/OpenAI-YM-20261028`. Claim labels distinguish a written proof (PROVED), a source or numerical check by the author (CHECKED), a source statement (CITED), an argument with a gap (ARGUED), and a conjecture (GUESSED).

**PROVED.** The determinant contribution of the flat Wilson action on rooted gauge coordinates decays faster than any inverse power of the coarse side. The full branch sum obeys the boundary-layer bound (13). A uniform estimate on the signed difference of the two interacting log expectations in (11) remains open.

## Cover controls specified before calculation

Use a four-dimensional nearest-neighbor scalar on a periodic box of side 2 and its side-4 cover. Compare a real-space matrix on the cover with the sixteen signed boundary matrices on the box. Keep both parallel bonds when the side is 2. Test mass squared 1 and 0. In the massless case integrate in orthonormal coordinates on the Euclidean mean-zero hyperplane with measure `dx/sqrt(2 pi)` per coordinate. Omit exactly the constant eigenvalue in each connected periodic torus and none in a nontrivial character. Also test pinning one site to zero with the same normalized measure on the remaining site coordinates. With an orthonormal measure the Gaussian log integral is minus one half the prime log determinant. Reject the proposed bookkeeping if the nullities, cover determinant, sign of the log-integral difference, site pinning correction, or responses to the two multipliers disagree. Multiply the integral once per site and once per connected torus to distinguish a bulk factor from an orbit factor. These floating-point controls test the method only.

## Scalar observations and their normalization

**CHECKED by Codex.** The coordinate matrix was assembled by adding an outer product for each forward bond. The independent Fourier calculation used the eigenvalues $m^2+\sum_i[2-2\cos((2k_i+\eta_i)\pi/L)]$. The sixteen boundary matrices and their Fourier symbols agreed to the test tolerance $2\cdot10^{-9}$. Cholesky factors of actual principal minors supplied the pinning check. The script and full output are in the lane's `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtem-october-vacuum/cover_controls.py` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtem-october-vacuum/cover_controls.out`.

| Mass squared and measure | Direct $16\log I_2-\log I_4$ | Sixteen characters or pinning correction |
|---|---:|---:|
| 1, all modes | 11.901211327070 | 11.901211327070 |
| 0, orthonormal mean-zero measure | 10.461692127941 | 10.461692127941 |
| 0, pin one site per torus | 29.869813183620 | pin minus mean zero = 19.408121055678 |

**PROVED.** For a connected periodic Laplacian on $V$ sites, the normalized null vector is ${\bf1}/\sqrt V$. In its eigenbasis the adjugate has just one nonzero entry, the product of the positive eigenvalues. Each diagonal cofactor is therefore $\det'\Delta/V$. Pinning multiplies the mean-zero integral by $\sqrt V$. Its contribution to this difference is $(16\log V_2-\log V_4)/2$. Only the trivial character contains a constant. Dropping one mode in *every* character fails the dimension and determinant tests. The normalized Haar convention in the Wilson problem must be worked out independently of both scalar prescriptions.

**PROVED (mass check).** On a plane wave the squared forward difference in direction $i$ contributes $|e^{\mathrm{i}(2k_i+\eta_i)\pi/L}-1|^2$. For unit mass squared in four dimensions the Fourier symbol is in $[1,17]$. The matrix $1-H/17$ has range one and norm at most $16/17$. A trace of degree below the base side $L$ cannot distinguish a boundary sign. Summing the logarithm series from degree $L$, with $L^4$ coordinates per character, bounds the absolute scalar cover difference by $15L^4(17/L)(16/17)^L$. For the massless periodic cover the first positive eigenvalue is $4\sin^2(\pi/(2L))$. Prime determinants alone do not give the uniform floor in the massive argument.

**PROVED and CHECKED by Codex.** A per-site multiplier $c^{s^4}$ shifts the difference by zero. A single multiplier $c$ per connected torus shifts it by $15\log c$. Both scalar runs gave zero and 7.959423765933, respectively, at $c=1.7$. Neither numerical experiment bounds a Wilson integral.

## Domain, coupling and the flat value

Source shorthand below uses paths relative to the [pinned October release](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464). WG paths identify the files in the [pinned working-group checks](https://github.com/yang-mills-group/YM/tree/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks). The row and replay artifacts belong to the record revision above.

**CITED.** Fix $\kappa>0$ once, for instance 1, one SU(2) witness $C$ of `constructed` with this penalty, and its refinement. Take $r=(C.S.\mathrm{period}(0)).\mathrm{val}$, a fixed positive multiple of four. Both auxiliary sides meet the numerical guard inequalities `Fits.sizeT` and `Fits.fitsPatch` at every stage since they are the index-zero schedule sizes and their doubles, respectively. Arbitrarily large refined target periods exceed $2r$. The first-step estimates below also hold for any fixed positive integral $r$, for example 4, on the fine tail. `YM/RG/History.lean:97–110` and `YM/Lattice/Scale.lean:28–34,67–76` give these size facts. Write $m=N-1$, $J=\mathrm{clock}.J(N)$, $b=b_m$, $d_N=b\,d_m$, $l=r d_m$, $D=bl$. For a target period $P=\mathrm{period}(p)$ use $\beta=C.\mathrm{path}.\beta(N,p,N)$ twice. Here $\beta$ multiplies $1-\operatorname{Re}\operatorname{tr}(U_p)/2$. The working-group LGT coefficient multiplying $2-\operatorname{Re}\operatorname{tr}(U_p)$ is $\beta/2$. The release's penalty coefficient in the noise exponent is $\beta\kappa$. The cutoffs `frame_cut`, `predictor_cut` and `axial_factor` are the fixed kernel fields. The target scale $a_N=1/d_N$ and the equality to `bar` at level zero have different indices. Sources are `Construction.lean:13–24`, `YM/Source/Construction.lean:24–45`, `YM/RG/History.lean:63–91,201–249`, `YM/Lattice/Scale.lean:28–41,67–79,99–104`, `YM/Gauge/MatrixGroup.lean:112–117,187–193`, `YM/Wilson/Law.lean:24–31,52–59,71–75`, WG `submissions/openai-20261028/checks/AcceptanceSpec.lean:32–52` and `submissions/openai-20261028/checks/LGTWilsonBridge.lean:66–98`.

**PROVED (extension).** For either $c=l$ or $2l$, put $f=bc$. In `RG.StepData c f` take `patch := (clock.op m p).patch`, `kernel := clock.kernel`, and as `sizes` supply $f=c\,b$. The expression for `op` makes the patch literally $(b,J,\mathrm{adm},\mathrm{block\_large},\mathrm{block\_odd})$, independent of $p$. Its branch proof is `(C.path.levels.blocks m p).branches` unchanged. Its quantifiers range over configurations on the integer cover and connectors on a single patch. Neither torus side occurs in that proposition. `expandAt` reads each auxiliary periodic configuration on this cover. Patch points, their weights, all coordinate orders, the anchor at the block center, and the joins of two rooted frames by a straight length-$b$ path therefore have exactly the same prescription. Even when two reads coincide modulo the period they use the same fine link. The same physical site tag is reused at every bond incident to that site. With this new size proof `StepData.isKernel` applies for every real input coupling. For the branchwise gauge covariance one can use the any-side lemma `choice_gauge`. This avoids transporting the schedule-typed `BlockControl.gauge` to another side. CITED `YM/RG/History.lean:88–91,120–134,158–159`, `YM/RG/Patch.lean:29–57,85–103,143–185`, `YM/RG/Block.lean:21–51,123–136,146–163,197–208`, `YM/Lattice/Path.lean:224–225`, `YM/Lattice/Subdivision.lean:23–31,85–117`, `YM/Lattice/Crossing.lean:33–55` and `YM/Push/SECTOR_MEASURE/Gauges.lean:23–41`.

**PROVED (base and vacuum).** On either torus the initial function is `Wilson.bare β` on `Config G f`. It is defined for every positive side. This extends the physical input exactly since `Selected.starts` is a pointwise equality to that same formula on the scheduled side. A path data field can be evaluated at different sides where its definitions are side-polymorphic, but the `Rep.activities` and the equality for its full `eval` have a size index. Even for the first auxiliary side $r=\mathrm{period}(0)$, the scheduled rep begins at its own coupling indexed by 0. Porting that rep to the target coupling, or porting its estimates, would require additional evidence. No such port is needed for `bare`. Write $L_t(U)$ for likelihood, $q_e(U,t)$ for prediction, $p(g)=1-\operatorname{Re}\operatorname{tr}(g)/2$, and

$$
 z=\int_G e^{-\beta\kappa p(g)}\,dh(g),\qquad
 S_t(U)=E_f(U)+\kappa\sum_{e\ {\rm coarse}}p(q_e(U,t)^{-1}).
$$

For the rest of the note $\Delta X=16X(D)-X(2D)$ for a log quantity. With $c=f/b$ the exact identities are

$$
 e^{Q(f)}=z^{-4c^4}\int\sum_t L_t(U)e^{-\beta S_t(U)}\,d{\rm prior}(U),
 \quad
 Z_\beta(f)=\int (\mathrm{push}_\beta\,\mathrm{bare}_\beta)(V)\,d{\rm prior}(V).
 \tag{1}
$$

For SU(2) the same one-link normalizer is $z=(2/\pi)\int_0^\pi\sin^2 u\,e^{-\beta\kappa(1-\cos u)}du$. At $\beta=0$ it equals 1, and both physical $Q$'s vanish. The first equality in (1) is the definition at the specified point $V=1$. Finiteness holds on every slice. Strict positivity follows from $z>0$, $\sum_t L_t(U)=1$, $L_t\ge0$, and the positive bounded exponential. At $U=1$ all predictions equal 1, so the joint integrand there is $z^{-4c^4}$. Only $V$ is fixed throughout the first integral. The second equality uses unit *coarse* mass and Fubini. On a scheduled represented step, `flat_density` and `reveal` identify the log of the stripped flat push with the difference of vacuum scalars times their respective site counts. On each auxiliary torus (1) is a flat push whether or not a lawful output representation has been constructed. CITED `YM/RG/Block.lean:44–79,114–136,146–155`, `YM/RG/Push.lean:16–24,37–43`, `YM/RG/History.lean:164–182,223–249`, `YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean:67–83` and `YM/SectorNext/VACUUM_NORMALIZATION/Composition.lean:19–47`.

## Haar coordinates and counts

**PROVED.** Use centered $b^4$-site blocks. Within each block move the first nonzero residue coordinate one step toward zero. This same tree at each center instantiates `Repeated.axisRule` and `Repeated.forest` on both ratios. It lifts under the deck translations. Its paths stay in their blocks and have length at most $4b$. In a block each nonroot has one outgoing trunk toward smaller height. Distinct children give distinct unoriented trunk bonds, since a repeated bond from its other endpoint would decrease height both ways. Iterating the parent reaches the unique block root. Removing the $f^4-c^4$ trunks leaves

$$
 n_c=4f^4-(f^4-c^4)=(3b^4+1)c^4.
 \tag{2}
$$

The release also proves this for *every* admissible forest. There are $4c^4$ coarse noise factors, $4f^4$ fine Haar factors before slicing, $6f^4$ plaquettes, and $3n_c$ real slice coordinates. The label sum has one site label from $\mathrm{Points}\times S_4$ per coarse site and one point label per coarse bond. With $M_B=(2h+1)^4$ and $h=(J+3)b$, a minimizing frame uses $1/(24M_B)$ per tag. The other branch is uniform on the eligible axial tags. A minimizing predictor uses $1/M_B$ per tag. The fallback chooses the displacement with the $J$-fold convolution weight of the uniform centered $b^4$-site block. The weight in the bond minimization itself is this same convolution weight. Conditional summation over bonds gives 1 for each fixed array of site tags, and then the site sums give 1. In particular there is no constant count of all labelings to multiply into (1). CITED `YM/Tree/Pines.lean:21–35,77–105`, `YM/RG08/Gaussian/Repeated.lean:16–36,89–104,132–139`, `YM/SectorNext/VACUUM_NORMALIZATION/ForestLine.lean:109–145`, `YM/SectorNext/VACUUM_NORMALIZATION/Factors.lean:27–36` and `YM/RG/Patch.lean:148–155,169–185`.

**PROVED.** Gauge-transform using the trunk transports with the gauge fixed to 1 at each coarse root. This makes every trunk the identity. Conditional on the trunks the free links undergo fixed left and right multiplications. Their product Haar probability is preserved. The bare action and the likelihood are invariant, and the prediction transforms at its two roots, which this gauge fixes. Fubini integrates the trunk coordinates to 1 exactly. Thus (1) uses product Haar on $G^{n_c}$ after inserting identity on trunks. The Jacobian of this Haar change is 1. The unused gauge transformations preserving $V=1$ take the same value at all coarse roots. Their common $G$ acts by simultaneous conjugation on the slice. It fixes the identity, so that the stabilizer at flat is the entire diagonal $G$. In the full field the flat orbit is parametrized once by the $f^4-c^4$ independent rooted group coordinates. The additional diagonal choice has Haar mass 1 and cancels against the stabilizer if an orbit parametrization is used. We keep global conjugation in the free-link integral and take no quotient by its varying stabilizers. There is no factor per torus from this symmetry. CITED `YM/Tree/Cut.lean:21–45,49–69,81–119`, `YM/Wilson/Law.lean:52–69` and `YM/Push/SECTOR_MEASURE/Gauges.lean:26–41`.

**PROVED (zero-action configurations).** If $E_f(U)=0$, every plaquette transport is the identity. On the integer lift any two paths between the same endpoints now have the same transport, by sorting steps with plaquette swaps and erasing backtracks. In each patch the root-to-point transports form an anchored frame of zero score. They also give zero chord in every frame test. Every connector equals the transport from the first root to the next, independently of its displacement tag. Thus zero noise cost at $V=1$ forces identity transport between neighboring roots. Products around the four coarse cycles then make the fine holonomies trivial. Transport from an origin now defines a periodic gauge with common value 1 at the roots, taking the field to identity. Conversely every rooted gauge transform of identity has zero cost. This identifies a single zero-action field on the tree slice, including all the torus holonomies.

## The Hessian of this integral

**PROVED (flat germ).** Use orthonormal SU(2) colors $i\sigma_a$ for $-\tfrac12{\rm tr}(XY)$. Then $p(\exp A)=1-\cos|A|=|A|^2/2+O(|A|^4)$. Put $h=(J+3)b$, $\mathcal B=[-h,h]^4\cap\mathbb Z^4$, and use the release's averaging orders and patch weight $w(z)$. At the identity all `usesMin` tests are strict since their chords vanish. The anchored minimizing frame is identically 1, because at zero score its values coincide at every pair of points. The unique minimizing connector prediction is 1 and `usesBest` is strict. The tests persist in a neighborhood because there are finitely many continuous frame tests and the minimum bond cost is bounded by the cost of the candidate 1. Compactness and uniqueness at flat force all minimizing frames there to approach 1 as the input tends to 1. Thus locally all tags give the same prediction and their likelihoods sum to 1. These are pointwise facts in finite volume. The radius of the neighborhood need not be uniform. CITED `YM/RG/Patch.lean:99–129,148–185`, `YM/RG/Measurable.lean:42–74` and `YM/Gauge/Colors.lean:5–10,64–75,156–163`.

**PROVED (linearized rows).** Write $A$ for a fine Lie-algebra one-cochain in counting coordinates. For a patch centered at fine root $u$, let $T^u_{xy}$ be the mean signed line integral of $A$ along all coordinate-ordered routes from $u+x$ to $u+y$. Reversing the order reverses the path, hence $T^u_{yx}=-T^u_{xy}$. Linearize the rooted frame as $g(x)=1+t k_x+O(t^2)$. The quadratic part of its score is one half of the uniform average of

$$
 |k_x+\textstyle\int_{u+x}^{u+y} A-k_y|^2,\qquad k_0=0.
$$

In the frame variables alone the quadratic form is strictly positive on this anchored subspace, since score zero forces all $k_x$ equal. The finite-dimensional implicit function theorem gives a smooth stationary frame locally. Compactness as above identifies it with the selected minimizer. Differentiating the stationary equations gives $k_x-\overline k=-\operatorname{avg}_y T^u_{xy}$. The root equation follows from the sum of all equations being zero before anchoring. Therefore

$$
 k^u_z=\operatorname{avg}_y(T^u_{0y}-T^u_{zy}).
 \tag{3}
$$

For the predictor, minimizing the bond cost to second order is minimizing $\sum_z w(z)|Y'_z-q'|^2$, with $\sum w=1$. The quadratic form in $q'$ is the identity, giving the same smooth-minimizer justification. For a coarse bond $e$ with lifted roots $u,v=u+b\hat i$, its derivative is the row

$$
 (BA)_e=\sum_{z\in\mathcal B} w(z)
 \left[k^u_z+\sum_{j=0}^{b-1}A_i(u+z+j\hat i)-k^v_z\right].
 \tag{4}
$$

Each row of the linear bond map is an average of actual lifted paths from $u$ to $v$. For (3) concatenate a random ordered $0\to y$ route and a reversed $z\to y$ route. Join such a path, the $b$ straight bonds and a reversed independent frame path at $v$, using the same $z$. Each path has length at most $24h+b$. This also proves $B\,d\phi(e)=\phi(v)-\phi(u)$ including across a periodic seam. In the release's notation $k^u_z=\mathrm{tau}(u,z)-\mathrm{tau}(u,0)$ and $\mathrm{fixRoot}(u)=-\sum_z w(z)k^u_z$. Consequently (4) also equals the actual row $\mathrm{mean}+d_{\rm coarse}\,\mathrm{fixRoot}$ in `YM/PREC/FrameResponse.lean:55–71,90–96`. The routes are defined in `YM/Lattice/Box.lean:33–46,74–82`. The source obtains the predictor derivative and square by a separate calculation in `YM/Work/F03/Flat.lean:99–128`.

**PROVED (physical matrix).** Let $I$ extend free-link coordinates by zero on the trunks and let $d_1$ be the oriented plaquette coboundary. Differentiating (1) in its common-tag neighborhood gives the unscaled action Hessian

$$
 H_c= I^*(d_1^*d_1+\kappa B^*B)I .
 \tag{5}
$$

The negative log density relative to product Haar has Hessian $\beta H_c$. Indeed the quadratic Wilson term is $\tfrac12\|d_1 A\|^2$ by the product rule at identity, and (4) gives $\tfrac{\kappa}{2}\|BA\|^2$ from the inverse prediction. Both use all three real colors with the same coefficient. The noise normalizer is field-independent. The full effective density at fixed $V=1$ can be nonsmooth at branch boundaries. Equation (5) only takes derivatives at the flat fine field.

**CITED and CHECKED by Codex.** The direct Wilson comparison `wil G` with `firstClip.direct=1` realizes the same `mainTerm` on every side in `YM/Push/STATIONARY_UNIFORM/Wilson.lean:23–52`. This identity plus `YM/PCalc/Chart.lean:56–84` and `YM/PCalc/Loop.lean:19–44` represents (5) as the released `hessian` with this explicit choice of base and the same kernel. `YM/Push/STATIONARY_UNIFORM/Wilson.lean:56–77` separately gives the normal-density equality on its supplied ball. The clip here represents the *bare energy* as an unmasked function. The witness retains its own kernel and stage choices. No equality of the witness's `Rep.path` with `wil G` follows from `Selected.starts`. In particular `History.path_shared` only compares paths on the scheduled family. The equality used in (5) comes directly from differentiating the physical integral.

**PROVED (orbit and projection).** Let $K\phi=d\phi$ on fine bonds with $\phi=0$ on every coarse root. Every $K\phi$ is a null direction of the full action Hessian by (4). Subtracting the unique such gradient that matches a given field on its trunks gives a tree-sliced representative. The lower bound below proves these are all the null directions. Thus the full nullity is $3(f^4-c^4)$, and the slice has none. Constant fine one-forms are detected through their coarse line integrals $b A_i$. A constant site gauge has zero tangent at flat. There is no constant scalar mode to delete on the slice.

The repeated tree makes both the tree projection along $K$ and the orthogonal projector $\Pi=1-K(K^*K)^{-1}K^*$ commute with deck translations, which permute the roots, colored free bonds and trunks and intertwine $K$. In tree order the trunk incidence on nonroots is triangular with unit diagonal up to signs, so $|\det[K,I]|=1$. Its Gram determinant, by the Schur complement, gives $\det(K^*K)\det(I^*\Pi I)=1$. Writing $H_{\rm full}=d_1^*d_1+\kappa B^*B$ therefore yields

$$
 \det H_c=\frac{\det' H_{\rm full}}{\det(K^*K)}.
 \tag{6}
$$

All matrices here include color. Using an orthogonal pseudodeterminant alone would omit the orbit Jacobian $\sqrt{\det(K^*K)}$ in the Gaussian integral. The finite-range estimates below use (5), which needs no inversion of $K^*K$.

## A quantitative winding bound for (5)

**PROVED.** Use the following bounds in terms of the current $b,J,\kappa$.

$$
 \rho=40(h+1),\quad M=(2\lceil\rho/b\rceil+3)^4,\quad R=2\lceil\rho/b\rceil+4,\qquad
 \mu=\frac1{8b^4\rho^4 M+2b^3/\kappa},\qquad
 \Lambda=24+4\kappa\rho^2 M .
 \tag{7}
$$

In counting norm, $\mu\,1\le H_c\le\Lambda\,1$ on both auxiliary tori. At bare coupling $\beta$, the slice Hessian has spectrum in $[\beta\mu,\beta\Lambda]$. Matrix entries connect free links whose coarse block coordinates have lifted sup-distance at most $R$. The same estimates apply to character restrictions of the cover.

1. Work on the periodic lift to $\mathbb Z^4$. For each root $u$ use the cube of radius $\rho$ at $u$, counting fine anchors with multiplicity on projection. Any fine bond or face anchor belongs to at most $M$ such cubes summed over the coarse roots, by counting multiples of $b$ in each coordinate interval of length $2\rho$. A row (4) only reads its cube. Its norm on a given field is at most $\rho$ times the largest fine-link norm there. Four rows originate at each root. Consequently $\|BA\|^2\le4\rho^2M\|A\|^2$. Each plaquette uses four signed bonds and each bond occurs in six plaquettes, so $\|d_1A\|^2\le24\|A\|^2$. Two columns in a common row have coarse root separation at most $R$, including the displacement of each anchor inside its block. The same range covers a plaquette row.
2. On the tree slice consider any forward-oriented fine bond $g$ starting in the block of $u$. Follow the tree in reverse from $u$ to its start, traverse $g$, and follow the tree from its end to its own root. If $g$ is internal this is already a closed lifted path. If $g$ crosses to the next block, close it by reversing any of the paths of (4) for that coarse bond $e$. The tree rule is repeated on the lift, so these paths have identical *lifted* endpoints, even on the faces of the chosen fundamental domain. Their total length is at most $8b+1+24h+b<\rho-1$.
3. A closed nearest-neighbor path of length $t$ on $\mathbb Z^4$ has a filling with at most $t^2$ signed unit plaquettes, counted with multiplicity. Sort its steps by axis using adjacent swaps. Each swap of distinct axes changes the path integral by one signed curl. Within each sorted coordinate run, positive and negative steps cancel by backtracking because the net displacement is zero. Every intermediate path has length at most $t$, so all face anchors are in the cube used above. Since trunk values vanish, averaging this identity over the closing paths proves

   $$
    |A_g-{\bf1}_{\rm cross}(BA)_e|^2
       \le \rho^4 \sum_{p\text{ in the cube of }u}|(d_1A)_p|^2 .
   $$

   For an internal bond the second term inside the norm is zero. This estimate uses only the finite patch and imposes no gauge or Fourier condition beyond the tree slice.
4. Each block has $4b^4$ outgoing fine-link anchors and exactly $b^3$ crossings for each positive coarse bond, one for each transverse position on its face. Using $|x+y|^2\le2|x|^2+2|y|^2$ and the overlap bound gives

   $$
     \|A\|^2\le8 b^4\rho^4 M\|d_1A\|^2+2b^3\|BA\|^2.
   $$

   This proves (7), including the holonomy directions. On the unsliced space both rows in (5) annihilate the rooted gradient matching the trunks. Subtracting it reduces the nullity calculation to the positive-definite slice.

**PROVED (signed character sum).** The real deck group of the $(2D)^4$ cover is $(\mathbb Z/2)^4$. Extend a free-link field from the small box with the boundary signs $(-1)^{\eta_i}$ and normalization $1/4$ on each sheet. Orthogonality of the characters gives sixteen orthogonal isometric copies, each of dimension $m_l=3(3b^4+1)l^4$. The tree, the routes in (3)–(4), the patch weights and the plaquette rows lift from the same integer lattice. Thus the restriction $H^\eta_D$ is the signed-periodization of (5), and $H^0_D=H_l$. There are zero omitted eigenvalues in each block. The unscaled Gaussian log-integral difference, with equal per-link units, is

$$
 {\cal D}=\tfrac12\sum_{\eta}(\log\det H^\eta_D-\log\det H^0_D).
 \tag{8}
$$

Using $\beta H$ gives the same ${\cal D}$ because all sixteen blocks have the same dimension.

Put $\chi=\Lambda/\mu$, $q=1-1/\chi$, $k_0=\lceil l/R\rceil$. The symmetric matrix $T=1-H/\Lambda$ in every sector has spectrum in $[0,q]$. In the trace of $T^k$ each lifted walk has coarse displacement at most $kR$ in the sup norm. For $kR<l$ a closed walk modulo $l$ has zero lifted displacement, and its sign is the same for every $\eta$. This argument counts individual periodized entries with their lifted displacements even if several contribute to one matrix element. For all other $k$, the absolute trace difference is at most $2m_l q^k$. The norm-convergent logarithm series, summed after the short-path cancellation, gives

$$
  |{\cal D}| \le 15m_l\,\frac{\chi}{k_0}\,(1-1/\chi)^{k_0}
        \le 15m_l\,\frac{\chi}{k_0}\, e^{-k_0/\chi}.
 \tag{9}
$$

This is a determinant bound on the actual flat action with Haar treated as the reference measure.

**PROVED (rate on the trajectory).** Formula (7) gives $R=O(J+1)$, $\chi=O_\kappa(b^{10}(J+1)^{14})$, with the full $\kappa$-dependence in (7). In particular $k_0/\chi\ge c_\kappa l/[b^{10}(J+1)^{15}]$ for a positive constant $c_\kappa$. There is no dependence on $\beta$ in (9). `Fits.mesh` gives $\log b/\log d_{N-1}\to0$, hence $b=l^{o(1)}$ at fixed $r$. The `stepSlow` clause gives $J\le J(0)+N$, and $d_{N-1}\ge3^{N-1}$. It follows from (9) that for every $0<\epsilon<1$, eventually $|{\cal D}|\le \exp(-l^{1-\epsilon})$, uniformly in the target period. To see the prefactor disappear, use the power estimate with $\epsilon/2$ first, then absorb $\log(15m_l\chi)$ into the exponent. The same growth ensures the read neighborhoods fit without multiple wraps on the fine tail. CITED `YM/Lattice/Scale.lean:28–41,115–130` and `YM/RG/History.lean:97–110`.

## What remains after the Gaussian integral

**PROVED (an exact change of variables).** In the colors used in (5), $G=\mathrm{SU}(2)$ is the unit three-sphere. Exponentiation sends $a=t\omega$ to $(\cos t,\sin t\,\omega)$. Its spherical area element is $\sin^2t\,dt\,d\omega$ and total area is $4\pi\int_0^\pi\sin^2t\,dt=2\pi^2$. Apart from the Haar-null antipode on each free link, the whole slice has coordinates $|a_i|<\pi$. The density per link is $\alpha j(a_i)d^3a_i$ with $\alpha=1/(2\pi^2)$, $j(a)=(\sin|a|/|a|)^2$, $j(0)=1$. Write $U(a)$ for the group field with trunk links 1 and free links $\exp a_i$. Let $\mathbb E_c$ use the normalized counting-coordinate Gaussian with covariance $(\beta H_c)^{-1}$. Define

$$
 W_c=\mathbb E_c\!\left[
 {\bf1}_{\max_i|a_i|<\pi}\ \prod_{i=1}^{n_c}j(a_i)
 \sum_t L_t(U(a))\exp\!\left\{-\beta
 \left(S_t(U(a))-\tfrac12 a^T H_ca\right)\right\}
 \right].
 \tag{10}
$$

This is positive and finite by (1) and (7). Multiplying out the Gaussian density cancels its quadratic exponential, giving exactly

$$
 e^{Q(f)}
   = z^{-4c^4}\,[\alpha(2\pi/\beta)^{3/2}]^{n_c}
      (\det H_c)^{-1/2}\,W_c,\qquad
 \Delta Q = {\cal D}+\underbrace{16\log W_l-\log W_{2l}}_{\mathcal I}.
 \tag{11}
$$

This proves bulk cancellation on the two physical integrals. The $z$ factors, the chart scales, the powers of $2\pi/\beta$ and any common factor per fine site cancel with their actual multiplicities. In particular an extra factor once per connected torus would survive. Equation (10) keeps the Haar Jacobian, all the branch choices, the entire compact domain and every nonquadratic term. If one instead takes the Hessian of the negative log *Lebesgue* density on the gauge slice, it is $\beta H_c+\tfrac23\,1$, since $-\log j(a)=|a|^2/3+O(|a|^4)$. Using that matrix requires moving the same Haar term out of (10).

**CITED and CHECKED by Codex (row 2313).** `YM/Further/QUANTUM_RATES_PORT/Accounts.lean:17–32,42–54,60–86` defines the excess by a log ratio, with a true full-flat reference for the specified `R.path`, `R.clip` and tag. `split` assumes a lawful coarse rep $P'$, a pointwise transfer $P'.\mathrm{eval}=S.\mathrm{push}\,R.\beta\,R.\mathrm{eval}$, $\beta>0$, a local Haar chart and a positive determinant. `YM/SectorNext/VACUUM_NORMALIZATION/Factors.lean:27–51` supplies the absolute Gaussian units and proves the exact count (2). `split` alone supplies neither a matched pair of auxiliary representations nor a determinant or excess estimate there. The scalar decomposition in (11) holds on those boxes by direct proof for the physical Wilson base. Whenever the numerator and reference of `Accounts.excess` are identified with ours, its excess is $\log W_c$. This gives the validity and the precise scope of the split proposed in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-october-anchor.md:183–211`. The winding bound (9) concerns only ${\cal D}$.

## A direct comparison with the full branch sum

**PROVED (common product space).** Attach independent uniforms to each coarse site and each positive coarse link. In a fixed ordering of the patch tags, use the site uniform and `frameMass` to choose the frame tag by its cumulative probabilities. Use the bond uniform and `predictorMass` *conditional on both endpoint frames* to select its tag. This generates exactly $L_t(U)$ for each fixed fine $U$. Use the same site choice for every incident connector. All uniforms and the fine-link Haar coordinates are independent before weighting. If the minimum is used, uniqueness identifies the frame or predictor from the data in the patch. In the fallback branch the finite eligibility, path and weight formulas use those same patches. The threshold comparison for a possibly nonunique bond minimum uses only its minimum value. This proves genuine locality despite the choices of minimizers in the definitions. No ratio of two tag probabilities is needed, including when a tag is ineligible.

Let $A_f$ be the sum of the fine plaquette costs and the coarse predicted-link costs multiplied by $\kappa$ on this product space. Then $I_c(\beta)=\mathbb E\exp(-\beta A_f)=z^{4c^4} e^{Q(f)}$.

**PROVED (gluing at the requested coupling).** Tile the cover by sixteen half-open $D^4$ boxes along fine lattice coordinates aligned with coarse roots. Index all fine bonds by their start and direction. Use one sample of the Haar link variables and the site and bond tag uniforms for both geometries. In the cut geometry each tile closes periodically on itself. This gives sixteen independent identical copies. In the joined geometry the same variables give the period-$2D$ integral. Call the two costs $A_{\rm cut}, A_{\rm join}$. For $t\in[0,1]$ take expectation $\langle\cdot\rangle_t$ reweighted by $\exp[-\beta((1-t)A_{\rm join}+tA_{\rm cut})]$. Differentiation of this bounded finite-volume integral yields the signed expressions

$$
 \Delta Q=-\beta\int_0^1\langle A_{\rm cut}-A_{\rm join}\rangle_t\,dt,\qquad
 \mathcal I=-\beta\int_0^1\langle A_{\rm cut}-A_{\rm join}\rangle_t\,dt-{\cal D}.
 \tag{12}
$$

A fine plaquette can change only when one of its two positive axes crosses a seam. This counts at most $12D^3$ per tile. A coarse link can change only if its initial root lies in the first or last $t_0=J+6$ coarse layers along an axis of its tile. Both endpoint frame patches of radius $h$, all fallback routes, the straight $b$-link connectors and the shared endpoint uniforms then fit for all the other links. The affected roots per tile number at most $\min(l^4,8t_0 l^3)$. Each cost $p$ lies in $[0,2]$. These counts give a **two-sided bound on the interacting physical increment**.

$$
 \boxed{\displaystyle
 |\Delta Q|\le32\beta\,[12D^3+4\kappa\min(l^4,8(J+6)l^3)] .}
 \tag{13}
$$

This proof pays only for a boundary layer even in the presence of zero branch probabilities. At the target coupling $\beta=O_C(1+\log D)$ uniformly in $P$, by the band and `hatBeta`. Hence (13) costs at most $O_{C,r}(D^3(1+\log D)^2)=o(D^4)$. Dividing by $16D^4$ shows that the per-fine-site discrepancy is $O_{C,r}((1+\log D)^2/D)$. The raw bound grows with refinement. The derivative in (12) is a difference of two energies under a third measure. The range estimate gives both signs and provides no uniform one-sided upper bound for $\Delta Q$.

**PROVED (which connected terms cancel).** At each fixed mesh keep its actual kernel parameters fixed while varying a numerical coupling $z'$. Label a term in $A_f=\sum_i v_i$ by its plaquette or coarse bond. Its cost is in $[0,M_0]$, $M_0=2\max(1,\kappa)$. Assign $b^4$ fine start sites to each coarse cell by half-open tiling. There are $K_b=6b^4+4$ term labels per cell. Every term reads independent coordinates in cells within sup-distance $t_0=J+6$. Join two labels when these read neighborhoods overlap (an overestimate is allowed). Their closed-neighborhood size is at most $d=K_b(4t_0+1)^4$. Using the actual tag probabilities as above avoids a factor exponential in the number of possible local tags.

The coefficient of order $k$ of $\log I_c(z')$ is $(-1)^k/k!$ times the sum of joint cumulants of ordered $k$-tuples of labels, with repetition. This follows by differentiating the logarithm of the joint exponential moment at zero. If the overlap graph of the tuple is disconnected, its generating function factors by independence and the mixed log derivative is zero. For a connected tuple with $4t_0 k<l$, lift it from an anchored label along a spanning tree. Each graph edge displaces at most $2t_0$ cells, and every closed cycle has displacement less than $l$. Including the read halos gives width at most $4t_0 k$ in each direction. Projection therefore preserves coincident variables, the finite label laws and the joint integral. Conversely projection of a connected cover tuple of that size gives the same rooted tuple in the small box, with each root having sixteen lifts. Thus all such coefficients **of the full signed difference** cancel exactly at zero coupling.

For an explicit convergence test, take

$$
 z_*=\frac{\log(1+1/(4{\rm e}\,d^2))}{M_0},\qquad k_*=\left\lceil l/(4t_0)\right\rceil .
$$

On $|z'|\le z_*$, expand the bounded factors $1+(e^{-z'v_i}-1)$. For a connected occupied label set $S$, its weight is the expectation of the product of the second terms and has modulus at most $u^{|S|}$, $u=e^{|z'|M_0}-1$. Occupied components with disjoint neighborhoods of input variables factor. The number of connected sets of size $k$ through a root is at most $d^{2(k-1)}$ by an ordered depth-first traversal of a spanning tree. For completeness, let $Z(T)$ denote the integral with just a subset $T$ of labels, and $N[S]$ the set of labels in $S$ or adjacent to it. Sorting configurations by the occupied component of $i\in T$ gives

$$
 Z(T)=Z(T\setminus\{i\})+\sum_{i\in S\subseteq T\ {\rm connected}}w(S) Z(T\setminus N[S]).
$$

Inductively suppose all smaller single-removal ratios $Z(T')/Z(T'\setminus\{j\})$ lie within $1/(2d)$ of 1. Their inverses have modulus at most $e^{1/d}$. Removing at most $d|S|$ labels bounds $|Z(T\setminus N[S])/Z(T\setminus\{i\})|$ by $e^{|S|}$. The displayed recursion bounds the new ratio's distance from 1 by ${\rm e}u/(1-d^2{\rm e}u)\le1/(3d^2)$. The induction starts with $Z(\varnothing)=1$. In particular no zero is crossed, and summing the anchored logs of the removal ratios yields $|\log Z(T)|\le |T|/d$. Cauchy's coefficient bound and the cancellation just proved give, for $0\le\beta<z_*$,

$$
 |\Delta Q|\le\frac{32K_b l^4}{d}\,
 \frac{(\beta/z_*)^{k_*}}{1-\beta/z_*}.
 \tag{14}
$$

The bulk noise factors cancel identically, so this test uses just $I_c$.

**CHECKED by Codex (failure at the target).** The release gives $\beta_{N,P}/\log d_N$ tending to a positive slope uniformly in $p$, and $J\to\infty$. The small disk in (14) does not reach this coupling on the fine tail. In fact the supremum of a single raw plaquette Mayer factor on the real axis is $1-e^{-2\beta}$, tending to 1. An expansion about the Gaussian in (10) would need a summable bound on its connected terms under the correlated Gaussian, including the Haar factors, chart boundary and fallback branches. For example, if after summing decorations the absolute total per root at size $k$ were at most $A q_1^k$ with $q_1<1$, and small supports had common lift coefficients with range $R_1$, the uncancelled bound would be at most $32l^4 A q_1^{\lceil l/(4R_1)\rceil}/(1-q_1)$. The $b,J,\beta$ dependence of such an $A,q_1,R_1$ must pay for $l^4$. Equations (7)–(9) alone bound a Gaussian link variance only by $3/(\beta\mu)$ and do not bound the exponential in (10). The calendar has allowance $\widehat\beta_m^{-11/10}$ and a separate forced allowance, but `Conv.good` spends them on a size-indexed represented field with regular activities vanishing at flat and gas equal to 1 there. This does not identify vacuum connected coefficients common to our boxes. The first missing **quantitative** step is a uniform upper or two-sided comparison for $\mathcal I$ in (10)–(12) at $\beta_{N,P}$. The estimate (14) leaves that comparison undecided. CITED `ChallengeSpec.lean:12–14`, `Construction.lean:15–24`, `YM/RG/History.lean:79–85,97–114,213–230`, `YM/RG/Activities.lean:62–82,125–142`, `YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean:67–74` and `YM/Further/QUANTUM_RATES_PORT/Accounts.lean:26–32,49–54`.

## Later steps and the final coarse integral

**PROVED.** For each physical side $a\in\{r,2r\}$ set $F_N^a=\mathrm{bare}_{\beta_{N,P}}$ on side $a d_N$. For $j=N-1,\ldots,0$ use the same size construction as in (1) for the ratio $b_j$. One concrete choice of subsequent kernel inputs is the scheduled target sequence $\gamma_j=C.\mathrm{path}.\beta(N,p,j+1)$. This defines actual Markov kernels on the auxiliary sides without any claim that $\gamma_j$ is a running coupling derived on those sides. Put $G_j^a=T_{j,\gamma_j}F_{j+1}^a$, $q_j^a=\log G_j^a(1)$, and $F_j^a=G_j^a/G_j^a(1)$. Here $T$ is the unnormalized-function push. Strict positivity and boundedness propagate at each finite step by the normalized tag mixture, the bounded positive noise and the probability prior. Coarse mass preservation gives

$$
 \log Z_{\beta_{N,P}}(a d_N)
    =\sum_{j=0}^{N-1} q_j^a+
       \log\int F_0^a(V)\,d{\rm prior}_{a}(V).
 \tag{15}
$$

Indeed $\int F_{j+1}^a=e^{q_j^a}\int F_j^a$ at each step. On a represented history the increments coincide with the scalar jumps by `YM/SectorNext/VACUUM_NORMALIZATION/Composition.lean:27–47,65–79`, with the stripped functions identified using pointwise transfer. This is also a direct identity for the auxiliary integrals when no such representations have been identified.

**PROVED (what a paid step buys).** The $j=N-1$ term in $16\log Z(D)-\log Z(2D)$ is precisely (11). All $j<N-1$ terms $16q_j^r-q_j^{2r}$ still enter with the same sign convention, now with the full normalized functions $F_{j+1}^a$ inside the pushes. The final contribution is

$$
 16\log\int F_0^r\,d{\rm prior}_r-\log\int F_0^{2r}\,d{\rm prior}_{2r}.
$$

These terms require collective control or bounds summable over the steps and a bound on the final integral difference. No bound for them comes from the first Hessian, from $F_0^a(1)=1$, or from `reaches` at the target period. For an upper pressure bound all these signed contributions have to be included. The downstream entrance asks for a raw defect at most $1/100$ at an allowed side, for cofinally many refined $P$ and arbitrarily fine $N$ for each such $P$. Even a mesh-uniform constant for (11) alone would leave this entrance open. CITED `YM/RG/History.lean:223–249`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkthermalport-opus.md:13–38,172–183` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-october-anchor.md:143–179,255–279`.

## Verification

**CHECKED by Codex.** The controls ran with nice priority and one BLAS thread on matrices of size at most $256$. Peak resident memory was 30,523,392 bytes in the recorded run. The numerical guide is reproducible by running `python3 cover_controls.py` with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1` under `nice -n 10` in the artifact directory. An initial use of `slogdet` on pinned minors emitted numerical-library warnings. The recorded script uses positive-definite Cholesky on those minors and exits without warnings.

**CHECKED by Codex.** The finite arithmetic file `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtem-october-vacuum/R2320.lean` was replayed in the assigned `r2320` folder on the Mac mini using Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, `-j1 -M 4000`. `memory_pressure -Q` showed 68% free immediately before the final job. The SSH alias failed to resolve from the Mini and loopback SSH authentication was unavailable. The replay ran directly on the assigned machine and volume. The first draft used a combinator absent from `Std` and failed. The final file enumerates the face pairs with lists. Final exit code 0. Verbatim `#print axioms` output from `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtem-october-vacuum/R2320.out` follows.

```text
'R2320.deckOrder' does not depend on any axioms
'R2320.siteScale' depends on axioms: [propext]
'R2320.torusSurplus' does not depend on any axioms
'R2320.axisPairs' does not depend on any axioms
'R2320.localCounts' does not depend on any axioms
'R2320.curlCountingBound' does not depend on any axioms
'R2320.pathLengthAllowance' does not depend on any axioms
'R2320.su2NormalCountExample' does not depend on any axioms
```

**CHECKED by Codex.** The source statements above were read at the pinned revisions. All 31 distinct October source files cited by line were matched to their Git blob hashes at the release pin. The October development was inspected without rebuilding it. The new analytic estimates are written proofs by the author. The numerical controls and Lean arithmetic have only the scopes stated above.

RESULT: PROVED an any-side October first push at the same target bare coupling, the flat-point identity, the rooted Haar orbit and all bulk multiplicities, the exact excess (10), and the winding estimate (9) for the actual constrained Wilson Hessian. Its determinant defect decays at least as fast as exp(-l^(1-epsilon)) for every fixed 0<epsilon<1 on the fine tail. PROVED the surface bound (13) for the full interacting increment and the small-coupling winding bound (14). The latter fails to reach the October coupling. The target mesh-uniform C(r) remains unproved. The first unpaid estimate is a uniform bound on 16 log W_l - log W_(2l) at beta_(N,P). Later increments and the final coarse integral in (15) also remain open.

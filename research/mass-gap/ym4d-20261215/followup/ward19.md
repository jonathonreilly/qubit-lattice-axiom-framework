# A summed electric Ward residual and extensive slow auxiliary directions

16 December 2026 UTC, r19 working argument on the supplied isotropic pure four-dimensional Wilson SU(2) model. Inputs as in [flow18](flow18.md), [slab18](slab18.md), [ward10](ward10.md), [signed11](signed11.md) and [norm17](norm17.md). All are same-lineage and none confers independent or formal standing. This improves the time-slab obstruction and its multiplicity without using a passing seed. It does not identify a physical matching scale, a vacuum, a physical mass edge or a result for general compact simple groups.

## Result

Write $\lambda=\sqrt\beta$, fix $0<\alpha<1/3$, let $m$ be dyadic, $R=m^2$, and take $m\to\infty$, $m\le\lambda^\alpha$ with all even periods $L>C\max(R,\sqrt\lambda,\log(2\beta))$ as in F18.1 (with an enlarged absolute geometric margin). Constants below may depend on the fixed profile and $\alpha$, and log exponents are fixed absolute powers. Use exactly the spatial thin magnetic packets of flow18:
$$
 f(\mathbf x)=m^{k-1}\nabla_3^k[\varphi(\mathbf x/m)],\quad k=3,\qquad
 g_t=\operatorname{sinc}(|Y_t|),\quad
 Y_t=\sum_{\mathbf x}f(\mathbf x) F_{12}(t,\mathbf x).
$$
The $F$ in each $Y_t$ are rooted in that spatial slice alone. The marks are bounded by one, gauge invariant and flat-sign neutral. They are in a spatial cell of side $4m$, and have variance at least a constant $c>0$ for sufficiently large $m$, by F18.9. We prove, uniformly for **every** $1\le\tau\le m$,
$$
 \mathbb E|g_\tau-g_0|^2\le C_{\alpha}\tau/m.\tag{W19.1}
$$
This removes SL18.2's restriction $\tau\le m^\gamma$, $\gamma<1/\alpha-3$, which came from applying the singleton Ward residual (N17.5) before summing over the slab. At width comparable with $m$ this is only a constant bound.

There is in addition an exterior $L^2$ conditional mean estimate. For the sigma field $\mathcal E$ of all links outside a deterministic enlarged patch of side $C_0R$ about the packet,
$$
 \|\mathbb E[g_0\mid\mathcal E]-\mathbb E g_0\|_2
 \le C\left(m^3\lambda^{-1}\log^C(2\lambda)+m^{-1}\right)=:\delta.
 \tag{W19.2}
$$
We use this on radial marks, not on full colored fields. The patch contains every allowed randomly shifted dyadic grid, and the exterior does not include any varied link. The resulting multiplicity statement concerns an exact block heatbath of the full normalized finite Wilson law. Let $P_A$ be expectation given all links with starting times $0,\ldots,\tau-1$, and $P_B$ expectation given their complement. Set $K=P_AP_BP_A$ on $\operatorname{ran}P_A$. Pack $s\ge c_0(L/R)^3$ deterministic packet locations in the spatial directions in time zero, with other packet supports exterior to each enlarged patch. This is possible by taking centers on a grid with spacing a sufficiently large fixed multiple of $R$, and the period above with large enough constant. On the centered gauge-invariant, flat-neutral space, for an appropriate constant $C_1$,
$$
 \operatorname{rank}1_{[0,\,C_1(\tau/m+\delta^2)]}(I-K)\ge s/2.\tag{W19.3}
$$
Thus at $\tau=o(m)$ an extensive number of distinct slow directions survives actual normalized slab updates. The earlier obstruction to a universal slice Poincare comparison was a single mark; here removing a finite number of directions, or even fewer than half the packing number of dimensions, cannot restore a uniform estimate. This does not prove the actual transfer prediction row has substantial overlap with those directions. In a separate fixed-spatial Perron passage, section 6 gives the actual unseeded neutral heat lower bound (W19.10); it is not obtained by identifying the auxiliary update with the Wilson transfer.

## 1. One aggregate electric Ward test

Use one $4m$ aligned dyadic cell with time lower face zero. In a common four-dimensional root frame telescope F18.10 in time over $0,\ldots,\tau-1$. The linear terms give an electric test $X_q=\langle q,F\rangle$ per constant unit color, where $q$ consists of the two signed first spatial differences of $f$ (backward differences) on orientations 01 and 02, identically repeated on these $\tau$ layers. In particular
$$
 \|q\|_\infty\le C m^{-2},\quad \|q\|_1\le C\tau m,\quad
 \|q\|_2^2\le C\tau/m .
$$
Unlike SL18.4, form its *single* Hodge test before estimating Ward remainders:
$$
 h_0=d^*\Delta^{-1}q,\quad l_0=d\Delta^{-1}q,qquad
 h=\chi_R h_0,\quad l=\chi_R l_0,
$$
where $\chi_R$ is one through radius $R$ and zero beyond $2R$, with first differences $O(1/R)$. Work on $\mathbb Z^4$ for the deterministic form kernels then embed the finite tests in the torus. The exact-form projection is $P=dd^*\Delta^{-1}$; on the marked faces $dh=Pq$ since the cutoff is identically one there.

Use the Green estimates of W10.5. In radius $20m$, sum $(1+|z|)^{-3}$ against the support of $q$. On any one time layer there are at most $Cr^2$ sites at spatial radius $r$, yielding a log bound; summing its translate on all $\tau$ layers is safe even when the observation is off those layers. In shells at $r\ge20m$, move both the $k=3$ spatial differences and the further electric spatial difference onto the Green kernel, taking $m$ large enough for their shift lengths to be negligible compared with $20m$. The resulting inner and outer bounds are
$$
 \sup_{|x|\le20m}(|h_0(x)|+|l_0(x)|)\le C\tau m^{-2}\log(2m),\qquad
 |h_0(x)|+|l_0(x)|\le C\tau m^{k+2}r^{-k-4}\ (r\ge20m).\tag{W19.4}
$$
Indeed after moving all $k+1$ differences the source has size at most $\tau m^3m^{k-1}$ in first norm; the first-difference Green kernel now has decay $r^{-3-k-1}$. The cutoff defect $r_q=q-dh-d^*l$ comprises only annular terms, with first norm at most
$$
 (C/R) R^4\tau m^{k+2}R^{-k-4}
 =C\tau m(m/R)^{k+1}= C\tau m^{-3}.\tag{W19.5}
$$
These estimates also apply to each real color coefficient. The analogous estimates for the single thin magnetic test $f_0$ are F18.7: replace $\tau m^{-2}$ by $m^{-1}$ in the inner estimate, $\tau m^{k+2}r^{-k-4}$ by $m^{k+2}r^{-k-3}$ in the outer estimate, and the cutoff first norm by $C/m$.

## 2. Mean of the second-norm remainders under one grid

Use the W10.7/F18.8 random shifts preserving the $4m$ cell containing every mark in the slab. The grid side is $16R$; in each axis the lower corner is one fixed offset minus a random multiple of $4m$ in $0,\ldots,4R-4m$. Taking the time lower face of the fixed cell at zero and moving spatial origin to a packet location preserves those arguments. Every potential and marked face lies well inside the outer grid and every possible grid is contained in a deterministic patch of side $C_0 R$ with $C_0$ fixed. Write $s_e$ for the side of the smallest common dyadic cell of an edge. Count seams as in W10.7: for $r\ge m$, the deterministic small seams and expected larger seam contributions give
$$
 \mathbb E_{\rm grid}\sum_{e:\ |e|\le r}s_e\le C r^4\log(2R).
$$
The same bound holds with edges in any fixed-radius neighborhood of cells, changing constants. This is an average of *norms* after Wilson averaging, not an estimate of a mean of their squares.

For the rooted derivative $D_h$ used in W11.2, the exact Haar identity (divergence-free since the path to a positive edge's start avoids the edge) gives the random signed error
$$
 A_q=X_q-\lambda D_h H_W,qquad
 \mathbb E[X_q Z]=\mathbb E[A_q Z]+\lambda^{-1}\mathbb E[D_hZ].
$$
Use the local L2 transport-error estimate proved in N17.5/F18.10. For detail set $H=\log(2\lambda)$ and $a_p=\lambda|1-Q_p|$ for the relevant rooted plaquette. Rectangular L2 moments give $\|1-V_e\|_2\le Cs_e/\lambda$. Interpolating with $|1-V_e|\le2$ and taking the elementary moment $\|a_p\|_{2H}\le C\sqrt H$ bounds each local product by $C\sqrt H s_e/\lambda$ in L2, because $\lambda^{1/H}\le e$. Cube nonlinear product terms have L2 norm $C/\lambda$ by fourth moments. Together with the linear identity $q=dh+d^*l+r_q$, and $\|\langle r_q,F\rangle\|_2\le C\|r_q\|_1$, this gives
$$
 \|A_q\|_2\le C\|r_q\|_1+
 \frac{C\sqrt H}{\lambda}\sum_x (|h(x)|+|l(x)|)
       \left(1+\sum_{e\ \text{local to }x}s_e\right).
$$
This only uses Minkowski and elementary moments; it does not demand cancellation of the random signs. For the electric $q$, the inner sum averaged over grids is $C\tau m^2\log^2(2m)$ by W19.4 and the seam count. On outer dyadic shells its bound is $C\tau m^{k+2}r^{-k}\log(2R)$, summable at $k=3$ with total $C\tau m^2\log(2R)$. Therefore
$$
 \mathbb E_{\rm grid}\|A_q\|_2
 \le C[\tau m^{-3}+\tau m^2\lambda^{-1}\log^C(2\lambda)].
 \tag{W19.6}
$$
For the magnetic $f_0$ the identical reasoning gives
$$
 \mathbb E_{\rm grid}\|A_{f_0}\|_2\le C[m^{-1}+m^3\lambda^{-1}\log^C(2\lambda)].
 \tag{W19.7}
$$

The differentiated aggregate test retains its actual deterministic Green potential. Set $B_q=\lambda^{-1}D_hX_q-\langle Pq,q\rangle$. On a marked face we have local transport cost at most $C(m/\lambda)\sup |h|$ in L2, since all four edges are internal to its fixed $4m$ cell. The additional frame commutator after scaling costs $C\lambda^{-1}\sum_{e\,{\rm on\ path}}|h_e|$ in L2. The full monotone root path meets a radius-$r$ ball in at most $Cr$ edges. For the electric potential the inner path sum is $C\tau m^{-1}\log(2m)$ and the outer tail is $C\sum_{r\ge20m}\tau m^{k+2}r^{-k-3}\le C\tau/m$ over dyadic radii. With $\|q\|_1\le C\tau m$, we obtain on **every** allowed grid
$$
 \|B_q\|_2\le C\tau^2\lambda^{-1}\log(2m),\qquad
 \|B_{f_0}\|_2\le Cm^2\lambda^{-1}\log(2m).\tag{W19.8}
$$
This follows the actual local face insertions and the common-prefix derivative, rather than ignoring the root dependence. The cutoff stays one throughout the $4m$ cell. The constants are uniform over constant unit colors.

## 3. Summed residual closes the slab width restriction

For each of three coordinate colors, use the exact identity with $Z=X_q$. All variables are bounded at each finite cutoff, so this is permissible. Select one allowed grid where the sum of the three L2 norms in W19.6 is bounded by their average, enlarged by a fixed factor if desired. Now Young and the deterministic $\langle Pq,q\rangle\le\tau C/m$ give, summing colors,
$$
 \mathbb E|X_q|^2\le C\left[\frac\tau m+
 \tau^2 m^{-6}+\frac{\tau^2m^4}{\lambda^2}\log^C(2\lambda)
 +\frac{\tau^2}{\lambda}\log(2m)\right].\tag{W19.9}
$$
The covariance scale $\tau/m$ uses the whole electric test at once. It is important that only after selecting a grid do we square the controlled residual norm.

On this grid the cube terms in F18.10 sum to at most $C\tau m^2\lambda^{-1}\log^C(2\lambda)$ in L2 by the spatial and temporal seam counts of slab18, which are deterministic inside the fixed cell. Return from the common frame to the true slice-$\tau$ frame by the time-strip stable sorting of SL18.5; its square-vector error costs $C\tau m^5\log(2\lambda)/\lambda^2$, with only a common root-line conjugation left. Use Lipschitzness and conjugation invariance of sinc. This yields
$$
 \mathbb E|g_\tau-g_0|^2\le C\left[\frac\tau m+
 \tau^2 m^{-6}+\frac{\tau^2m^4}{\lambda^2}\log^C(2\lambda)
 +\frac{\tau^2}{\lambda}\log(2m)+\frac{\tau m^5}{\lambda^2}\log(2\lambda)\right].
$$
Each extra error divided by $\tau/m$ tends uniformly to zero for $1\le\tau\le m\le\lambda^\alpha$ with $\alpha<1/3$: the powers bounding the ratios are $m^{-4}$, $m^6/\lambda^2$, $m^2/\lambda$, $m^6/\lambda^2$ respectively, up to fixed logs in the last three. Thus W19.1. This differs from SL18.4: the squared term $\tau^2m^2/\lambda$ has been replaced using the signed aggregate Hodge potential, rather than by choosing a smoother singleton cutoff.

## 4. An L2 conditional mean estimate, not total variation of a large cell

Let $A$ be any real or complex exterior scalar with $\|A\|_2\le1$ under the normalized Wilson law. For fixed constant unit color $\xi$, set $X=\xi\cdot Y'_0$ in one grid's common frame. Use the exact Ward equality with $Z=Ae^{itX}$, $0\le t\le1$. It is valid for measurable $A$, by freezing all exterior variables; all differentiated links belong to the outer patch. At each finite cutoff the density on the compact product is smooth strictly positive, and integrability permits the same argument by approximating $A$ as needed. The field derivative of $A$ vanishes. The residual and differentiated-phase errors now use Cauchy--Schwarz in L2 with $A$ and estimates W19.7--8; unlike a bounded-multiplier argument they are uniform over the full L2 unit ball. Writing $\psi(t)=\mathbb E[Ae^{itX}]$, $v_m=\langle Pf_0,f_0\rangle$, we obtain
$$
 |\psi'(t)+t v_m\psi(t)|\le\|A_{f_0}\|_2+\|B_{f_0}\|_2.
$$
Solve with $\psi(0)=\mathbb E A$ and integrating factor bounded by one in the forward solution. Average over the grid and then independent uniform unit color $\xi$. At fixed field the color average is exactly the same radial mark $g_0$ in every grid, regardless of how its common root orientation depends on the exterior. Thus
$$
 |\mathbb E[A(g_0-e^{-v_m/2})]|\le\delta_*/2
 \quad\text{for all }\|A\|_2\le1,
$$
where $\delta_*=C[m^{-1}+m^3\lambda^{-1}\log^C(2\lambda)]$ with a suitable constant. The same bound with $A=1$ controls the difference of $\mathbb E g_0$ from $e^{-v_m/2}$. Take the L2 dual supremum over $A$ in the exterior sigma field to obtain W19.2. The exterior is outside the **union** of all possible grids, not just outside the thin packet. No unweighted or uniform conditional moment estimate is used.

## 5. Extensive slow directions of the actual normalized auxiliary update

Take $s$ widely separated packets $g^{(j)}_0$ and their true translated marks $g^{(j)}_\tau$ as in the statement. Let $\mathcal F_{j-1}$ be generated by the previous time-zero scalar readings and define
$$
 v_j=g^{(j)}_0-\mathbb E[g^{(j)}_0\mid\mathcal F_{j-1}].
$$
These centered variables all lie in $\operatorname{ran}P_A$ and are exactly mutually orthogonal by the martingale-difference identity. They remain invariant under gauge and flat signs, since their generating scalar readings are invariant. Because $\mathcal F_{j-1}$ contains only exterior readings of the current packet, (W19.2) gives $\|\mathbb E[g^{(j)}_0\mid\mathcal F_{j-1}]-\mathbb E g^{(j)}_0\|_2\le\delta$. Hence
$$
 \|v_j\|_2^2\ge c-\delta^2\ge c/2.
$$
Further, $g^{(j)}_\tau$ belongs to the complementary sigma field by its genuine spatial-only support, so the projection-minimization inequality and W19.1 give
$$
 \langle v_j,(I-K)v_j\rangle=\|(I-P_B)v_j\|_2^2
 \le\left(\|g^{(j)}_0-g^{(j)}_\tau\|_2+\delta\right)^2
 \le C(\tau/m+\delta^2).
$$
This uses the full *conditional* Gibbs refresh with its configuration-dependent normalization, not link Haar or independent Wilson samples. No factor $s$ occurs per martingale difference. Normalize the $v_j$ to an orthonormal family $w_j$, and denote by $E_\theta$ the spectral projection of $I-K$ on $[0,\theta]$. The spectral theorem yields
$$
 \sum_{j=1}^s\|E_\theta w_j\|_2^2
 \ge s-\theta^{-1}\sum_{j=1}^s\langle w_j,(I-K)w_j\rangle.
$$
Choosing $\theta=C_1(\tau/m+\delta^2)$ large enough gives the lower bound $s/2$. The left side is at most the dimension of the projection range (Bessel), proving W19.3, without assuming compactness. The intended space is the invariant centered subspace; the projections preserve it by symmetry. For $\tau=o(m)$, $\delta=o(1)$ and the threshold tends to zero; any complementary subspace after deleting fewer than $s/2$ dimensions necessarily intersects this low-deficit spectral space. In particular there is no volume-uniform all-vector improvement obtained simply by removing a few slow modes. A comparison (R6) may still be viable on the actual prediction row if its summed squared overlap with this subspace can be bounded. We have not shown such a bound or its failure on genuine prediction rows.

## 6. A separate unseeded lower estimate for the actual Perron transfer

There is a consequence for the physical transfer (not the auxiliary heatbath) when one takes a long temporal period first, without a continuum limit. Fix the spatial box of side $L$, the coupling and $m$ under the same hypotheses, and take even temporal periods $T\ge L$ to infinity. All the bounds in sections 1--4 are unchanged in this geometry: the needed uniform elementary and rectangular estimates on such cylinders are stated in [plaquette14](plaquette14.md) (with [cylinder11](cylinder11.md)) and [heat17](heat17.md). The dyadic patch fits in every period. This does not use hypercubic equal-period law symmetry on an anisotropic box. Apply the usual finite-spatial Perron passage at this fixed coupling and box, as there. Pass the variance and time-sector square differences by the fixed finite packet readings. For W19.2 restricted to the sigma field of previous packet readings, it suffices to pass the bound against bounded continuous functions of those finitely many scalar marks (all are continuous), then take the L2 supremum by density of continuous functions for their compactly supported Borel marginal. Thus there is no claimed uniform convergence of arbitrary conditional expectations on exterior sigma fields as $T$ increases.

Let the resulting stationary slice measure be $\Omega^2\,dU$ with unit Perron vector $\Omega>0$, and $R$ the **actual** ordinary one-step transfer divided by its own top. To distinguish this operator from the deterministic Hodge radius used above, denote its Markov representative by $\mathscr R g=\Omega^{-1}R(\Omega g)$. This is a positive self-adjoint contraction on the stationary slice space; multiplication by $\Omega$ is unitary to the original transfer Hilbert space, preserving neutrality and taking constants to the Perron vector. The real stationary time-lag pairing is $\mathbb E[w(X_0)w(X_\tau)]=\langle w,\mathscr R^\tau w\rangle$. These normalizations are essential.

In this stationary slice law define the same martingale differences $v_j$ (using conditional expectations now in that law) and their normalized versions $w_j$. The variance estimate, packing, and orthogonality from section 5 still hold. Let $v_j(t)$ denote the translate of the **same** function of its packet readings to time $t$. The stationary prior conditional-mean terms minus their constants have L2 norm at most $\delta$ at both times separately. Thus
$$
 \|v_j(\tau)-v_j(0)\|_2
 \le\|g^{(j)}_\tau-g^{(j)}_0\|_2+2\delta,
 \qquad
 \langle w_j,(I-\mathscr R^\tau)w_j\rangle
 =\tfrac12\|w_j(\tau)-w_j(0)\|_2^2
 \le C(\tau/m+\delta^2).
$$
This last identity uses the *transfer* time correlation, not the alternating heatbath projection. Set $\tau=\lfloor\kappa m\rfloor$ for a sufficiently small fixed $\kappa>0$. As $m\to\infty$, eventually $C(\tau/m+\delta^2)\le1/4$. The spectral dimension bound of section 5, now for $I-\mathscr R^\tau$ and threshold $1/2$, gives rank at least $s/2$ on the centered gauge-invariant, flat-neutral slice space. Because the actual finite-volume transfer is compact, this gives at least $s/2$ nonvacuum neutral eigenvalues of $R$ at least $2^{-1/\tau}\ge e^{-C_2/m}$. Consequently for every integer $u\ge4$,
$$
 \boxed{\operatorname{Tr}(\Pi R^u)\ge 1+c_2(L/m^2)^3e^{-C_2u/m}.}\tag{W19.10}
$$
This is an **unseeded** lower thermal estimate at the genuine Perron normalization, on the stated polynomial-scale regime, not an auxiliary gap assertion. In particular an excess at most $\varepsilon$ forces $u\ge(m/C_2)\log(c_2(L/m^2)^3/\varepsilon)$ whenever this log is positive. It does not show that a passing sequence cannot have $u$ much larger, or that $1/m$ times the inverse physical lattice spacing is small in a matched limit. Nor does it give a physical edge *lower* bound. This complements the stronger conditional, differently scaled estimates of [entropy16](entropy16.md) and [multiplicity16](multiplicity16.md); its useful new feature is requiring no passing seed and deriving multiplicity directly from local conditional means and a lag of equal-time radial marks. It remains much too weak when the physical matching lattice scale is exponential in coupling.

## 7. Arbitrarily small fixed slack in the packing length

In W19.1--10 it is not necessary to use exactly $R=m^2$ or exactly three spatial differences. Fix **any** $0<b\le1$, then choose an integer $k\ge3$ with $bk>2$. Use the same thin packet formula with this fixed $k$ and the first dyadic $R\ge m^{1+b}$. For large enough $m$ (depending on $b,k$), $R\ge20m$ and the finite difference stencils still stay strictly inside their $4m$ cells. Keep even $L>C\max(R,\sqrt\lambda,\log(2\beta))$ and for the Perron argument even $T\ge L$, with fixed geometric margin. The random-grid shifts still run through $R/m$ integer offsets per axis and the seam counts are unchanged; all Hodge potentials, their cutoff derivatives and all marks fit in the embedded patch of side $C_0R$ and all possible grids have union inside that patch. In particular the enlarged period condition is tied to this radius, not to a time lag of order the period.

Here are the only error changes. The near-field Green bounds in W19.4 and section 1 have the same $m,\tau$ powers; the tail bounds after moving the $k$ (or $k+1$) differences still sum geometric shells with total weighted costs $O(m^3\log^C(2\lambda))$ and $O(\tau m^2\log^C(2\lambda))$ since $k\ge3$ and $\log R=O(\log m)$. The magnetic cutoff norm becomes $C m^2(m/R)^k\le C m^{2-bk}$; the electric one becomes $C\tau m(m/R)^{k+1}\le C\tau m^{1-b(k+1)}$. In W19.9 the squared electric cutoff term divided by $\tau/m$ is now at most $C m^{4-2b(k+1)}\to0$. The derivative, cube and frame errors are unchanged in their powers. This proves W19.1 without restriction on $\gamma$ or additional restriction on $\alpha<1/3$, and W19.2 with
$$
 \delta_b=C_{b,k}[m^3\lambda^{-1}\log^C(2\lambda)+m^{2-bk}]=o(1).
$$
For completeness the single-packet variance is not an extra assumption for this modified profile. Apply the magnetic characteristic-function comparison of section 4 with $A=1$, any fixed color of length at most two (uniform constants there), and the new cutoff error. The covariance formula F18.5 and its limiting integral F18.6 follow with this fixed $k$ by the same Fourier dominated convergence; the limiting integral is finite and strictly positive, since the smooth profile has positive integral. Average the characteristic functions over one independent uniform sphere direction for the first moment of $g_0$ and over the sum of two independent uniform directions for its second moment, on the same field. Their limits are the first and second moments of sinc of the norm of a nondegenerate three-color Gaussian. That function is not constant under its full-support law, so the variance is bounded below. This supplies the input to W19.3 and W19.10 without assuming the old $k=3$ packet still has the desired law.

The martingale construction, stationary passage and spectral dimension arguments are then literally the same with $\delta_b$ and $R\asymp m^{1+b}$. In particular,
$$
 \operatorname{Tr}(\Pi R_{\rm transfer}^{u})
 \ge1+c_b(L/m^{1+b})^3 e^{-C_bu/m},\qquad u\ge4,\tag{W19.11}
$$
where the subscript distinguishes the true normalized transfer from the dyadic Hodge cutoff. The constants may deteriorate when $b\downarrow0$ because $k$ must grow; there is no claim at $b=0$, nor uniformity in $b$ varying with $m$. This brings the unseeded spatial multiplicity within any fixed power slack of $(L/m)^3$; it provides no improvement of the polynomial limit $m\le\lambda^\alpha$ or proof of passing at physical scale.

## Control, source separation, and remaining obligation

For the exact massless three-color closed Gaussian form, the time-lag magnetic difference has the multiplier in slab18 and is at most $C\tau/m$ at all integer lags; the same equal-time variance remains positive. The L2 exterior estimate follows in this control by the exact Gaussian Ward identity with compact $h$ (the $d^*l$ pairing vanishes) and the cutoff-annulus residual, with no transport errors, for tests in the sigma field of exterior curvature variables. Thus the slow-subspace phenomenon also passes a gapless model; it is a negative test of the auxiliary comparison, not a positive-edge inference. The finite script [ward19.py](ward19.py) checks the power accounting, actual martingale-difference spectral dimension using correlated finite Gibbs samples, and replication normalization; finite checks do not establish the Wilson prerequisites.

Reused and kept distinct the saved primary reading records [reading-openai](reading-openai.md) and [reading-alpoge](reading-alpoge.md): Euclidean shared-alphabet cost, arithmetic/adelic prescribed local weights and simultaneous common comparisons, and Dedekind auxiliary-residue/activation cost; separately the original November note p.4 items 8--10,12,14--16 on iterated theta lifts, multiplicity and common-period averaging, and the December mirror limitations in those records. This calculation tests the Euclidean/Hilbert--Schmidt idea via an orthonormal martingale family and the common-period idea via *one* grid family and the exact conditional projections on a single Wilson field. The conditional mean comparison charges per packet $\delta$, and rank uses squared per-packet errors; it does not manufacture independent samples. The conditional independent two-copy squared distance for each normalized direction is twice its conditional variance, whereas on independently sampled entire fields it is twice its full variance. No multiplication of probabilities of a common grid, and no number-theoretic height, theta-lift theorem, adelic comparison, or zeta claim, has been imported. No new primary retrieval was performed in this lane; the lead handles further primary reading.

The next concrete obligation is either a row-specific R6 bound that controls projection onto the now-extensive slow eigenspace or an estimate on the actual normalized neutral transfer heat at physical aspect. This lane improves a polynomial-scale obstruction only: it does not rule out comparisons with a suitable high-order row weight, or growth beyond those scales.

Repository cross-check, r19: scoped connector searches for open PRs with "adjoint Wilson" and '"mass gap" "Wilson"' returned no continuous-adjoint heat estimate. Read the descriptions of [#10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133) (CW/CW' crossover still open, Prop. S conditional on OL-S1, no MG row closed) and [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114) (separate paused RG effort; scoped GH64–70 chart-conditioned positive Hessian and simultaneous tails at terminal identity/zero source, general complement/history and all-depth estimate open). No new claim of reading their full linked sources or independent certification of this lane; neither description supplies the missing estimate. PR #10135 is fixed strong-coupling truncated-Hamiltonian work, not a matched Wilson continuum. Do not write to or restart those separate branches.

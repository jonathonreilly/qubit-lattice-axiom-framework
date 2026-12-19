# Two separated cuts in the October first flat push

FINISH row 2324. The record revision is `c445d5a74adffb2082f65409dc748232b7a250b4`. Paths starting with `YM/` and `Construction.lean` refer to the pinned October repository. [October source at 3456e5e75](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464)

**PROVED (signed bound at the running coupling).** Equation (16) bounds the first increment after subtracting one explicit covariance per direction. Its cut observables depend only on neighborhoods of exceptional cells, and only their slow spectral component is unpriced. The error tends to zero uniformly in the target period. A uniform upper bound for their signed weighted sum is open.

## Rejection criteria recorded before the controls

Use two labeled copies and reconnect the ends of the bonds crossing each chosen cut. For a massive real scalar, compare all four log integrals on the rewired graph with single-circle and double-circle determinants. Reject the interpolation if its integrated covariance differs from the four-corner mixed log by more than $10^{-8}$, or if its mixed log differs from twice the directional log fold. For a slow two-state chain, sum the rewired spin weights and compare with the normalized transfer spectrum. Reject if the fold differs from $(1+x)^2/(1+x^2)$, or fails to tend to 2 when the second eigenvalue of a full circuit tends to 1. Check a multiplier per vertex and a multiplier per connected circle. Reject any normalization which charges the first multiplier, or misses a factor $c$ in the fold and $c^2$ in its exponential mixed difference for the second multiplier.

For the Wilson argument, a corner mismatch, a mixed term omitted from the action, or a change of product measure invalidates the covariance formula. An inverse Hessian at the identity alone does not establish decay for the interpolated measure. A restricted estimate must keep its probability correction with its sign. To establish the requested upper bound, the estimates must hold at the witness's coupling, pay the count of both cuts, and include configurations outside any chosen chart. Labels below distinguish written proofs, source statements and diagnostic checks.

## Controls

**PROVED.** Number layers modulo $L$ and sheets modulo 2. An edge from $(i,a)$ goes to $(i+1,a\oplus e_i)$, with $e_i$ a chosen bit at either cut and zero elsewhere. A circuit exchanges sheets exactly when the sum of its bits is odd. Relabeling one arc toggles both bits. The component counts in order $00,10,01,11$ are consequently $2,1,1,2$. For a two-state transfer with one-step eigenvalues $1,y$ and $x=y^L$, tracing around each component gives directional fold $(1+x)^2/(1+x^2)$ and mixed log twice its logarithm. The fold tends to 2 as $x\uparrow1$. Independent transverse chains multiply their folds. For the scalar with mass squared $m^2>0$ and measure $du/\sqrt{2\pi}$ per vertex the corner log is $-\tfrac12\log\det H$. The circle eigenvalues are $m^2+4\sin^2(\pi k/L)$ by evaluating the two differences on a plane wave. For the rewired matrices $X=H_{10}-H_{00}$ and $Y=H_{01}-H_{00}$, the mixed log derivative is $\tfrac12\operatorname{tr}(H^{-1}XH^{-1}Y)$. A multiplier $c$ per component adds $\log c$ to either directional fold in log units and $2\log c$ to the mixed log. A multiplier per vertex cancels. The full four-direction fold therefore shifts by $15\log c$.

**CHECKED by Codex.** Both controls used edges with exchanged endpoints. At $m^2=1.25$ and $L=5$, the log fold was $0.00965280034751$ and the integrated derivative was $0.019305600695$. At $L=8$ the corresponding values were $0.000393388745087$ and $0.000786777490174$. Spin enumeration at $L=5$, $y=0.999$ gave fold $1.99998748762$. At $y=1$ it gave 2 and mixed log $1.38629436112$. The site and component tests passed at $c=1.75$. Neither guide gives an upper or lower comparison for the Wilson law. The spin example exhibits a slow mode that a separation estimate has to detect. The diagnostics and their full output are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmten-pinned-cuts/sheet_controls.py` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmten-pinned-cuts/sheet_controls.out` in the lane.

## Domain and the four physical integrals

**CITED.** Fix $\kappa>0$ and one SU(2) witness $C$ with that penalty. Take $r$ to be its index-zero period. At $N\ge1$, $m=N-1$, put $b=b_m$, $J=J(N)$, $\ell=r d_m$, $D=b\ell$, $P=\mathrm{period}(p)$ and $\beta=C.\mathrm{path}.\beta(N,p,N)$. The same $\beta$ enters both the bare energy and the first noise. The calendar has one kernel, and the patch of `op m p` uses just $b,J$. The branch hypothesis quantifies over configurations and connectors on the cover. The constructions below work for every $p$ on a tail of $N$ uniform in $p$, hence on the specified cofinal periods and arbitrarily fine jointly good indices. The refinement maps are strictly increasing. They use the lifted bare action and kernel on each auxiliary box. Sources are `Construction.lean:13–24`, `YM/Source/Construction.lean:24–45`, `YM/RG/History.lean:64–91,97–110,120–134,201–240`, `YM/RG/Patch.lean:181–185`, `YM/Lattice/Scale.lean:28–41,67–78,99–104,115–130` and `YM/Extraction/Orders.lean:20–47`. Stage and period indices in the earlier anchor are discussed in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-october-anchor.md:79–104,141–156,183–196`.

**PROVED.** Write $\mathcal{V}_j=2^j\ell^4$ for the coarse volume of $B_j$. Lift its fine field periodically to $\mathbb Z^4$ and use the shifted field at $bu$ for a coarse root $u$. Shifting the chosen lift of $u$ by a coarse period shifts the reads by a fine period. This defines the rectangle integral, and on a cube it reproduces `expandAt (embed u)` and `StepData` with size proof $f=bc$. With $p(g)=1-\operatorname{Re}\operatorname{tr}(g)/2$, $z=\int e^{-\beta\kappa p(g)}\,dh(g)$ and $dH$ fine-link product Haar probability, the flat push is
$$
 e^{Q_j}=z^{-4\mathcal{V}_j}\int dH(U)\sum_\tau L_\tau(U)
  \exp\!\left[-\beta\left(\sum_f p(U_{\partial f})
                 +\kappa\sum_e p(q_e(U,\tau)^{-1})\right)\right].
 \tag{1}
$$
Here $e$ runs over positive coarse bonds and $f$ over fine positive axis pairs. The conditional site masses multiply. The bond masses multiply after specifying the frames at both endpoints. The two successive sums give mass one. Use fixed orders of patch-relative tags and inverse cumulative sums of independent uniforms, first one at each site and then one at each bond. At a cumulative endpoint use any consistent convention that skips zero-mass tags, with a fixed convention on the null uniform endpoints. Every use of a site reads the same frame. Minima on the selected branches are unique, eligibility and all fallback data are local, and $0\le p\le2$. This produces (1) even when some tags have probability zero. Sources are `YM/RG/Block.lean:21–51,53–79,84–136,146–155,203–208`, `YM/RG/Patch.lean:85–115,121–129,131–185`, `YM/Gauge/MatrixGroup.lean:112–117`, `YM/Wilson/Law.lean:24–31,55–59`, `YM/Lattice/Path.lean:224–225` and `YM/Lattice/Subdivision.lean:21–31`.

**PROVED (choice of common coordinates).** Partition the fine lattice into centered $b^4$-site blocks. In each, moving the first nonzero residue one step toward zero defines a rooted tree, since the taxicab distance decreases strictly. Use the gauge equal to one at each root that makes all its tree links one. Conditional on trunk links this acts on each free link by left and right translations, preserving its Haar law. At each corner the plaquette prices are gauge invariant. The local frame masses and bond masses are individually invariant for given tags, and the prediction transforms at its roots. These statements follow by substituting gauged path transports, or by the cover lemmas in `YM/Branch/Transport.lean:96–133` and `YM/Branch/Predict.lean:54–63`, assembled on cubes in `YM/Push/SECTOR_MEASURE/Gauges.lean:26–36`. Trunk integration gives one. There are $3b^4+1$ free links per cell, and no quotient by global conjugation. Gauge-fix each corner first, then identify the free-link variables by their **start** and direction. This defines an interpolation on the common slice. Interpolating in all original fine links also gives the corner identity below. Equality of those two interior laws would need a common field transformation across a rewired endpoint and is not used.

**PROVED (corners and halos).** In one short direction cut at the block interfaces before layers 0 and $h_0=\lfloor\ell/2\rfloor$. Number every free link and uniform by its block and sheet. Continue a lifted read onto the other sheet whenever it crosses an active interface, for both signs of travel. The one-swap geometry unwinds to $B_{j+1}$ by following one short circuit and then the other sheet. Exchanging the labels of **all** variables in layers $[0,h_0)$ intertwines the two-swap geometry and two disjoint copies. Trees lie inside the blocks. Both maps are coordinate permutations. Each corner thus has the same prefactor $z^{-8\mathcal{V}_j}$, product Haar on $2(3b^4+1)\mathcal{V}_j$ free links, and unit uniform measures on $2\mathcal{V}_j$ sites and $8\mathcal{V}_j$ bonds. The unsliced count would be $8b^4\mathcal{V}_j$ fine Haar factors. With all constants included,
$$
 F_{00}=F_{11}=2Q_j,\qquad F_{10}=F_{01}=Q_{j+1}.
 \tag{2}
$$

Put $w=J+6$, $K_b=6b^4+4$. The frame uses a box of fine radius $(J+3)b$. All coordinate-ordered routes stay in the bounding rectangle of their endpoints. The other endpoint and the straight connector add at most $b$. The plaquette, eligibility test, axial fallback and bond uniform all fit within $w$ coarse layers of the label anchor. Thus only labels within $w$ of an interface change. Their **inputs** fit within $2w+1$ of that interface. Work on the tail $h_0>4w+4$, so the two input halos are disjoint. There are at most
$$
 n_* = 2(2w+3)(2\ell)^3 K_b
 \tag{3}
$$
affected labels per cut, including both sheets. With $V_i=A_{\text{swap }i}-A_{00}$, put $M_0=2\max(1,\kappa)$. Then $|V_i|\le M_0n_*$. Each local cost reads at most one active cut, hence $A_{11}-A_{10}-A_{01}+A_{00}=0$ pointwise including all tag selections. The range statement uses `YM/RG/Patch.lean:49–57,102–115,131–179`, `YM/RG/Block.lean:36–51` and `YM/Lattice/Box.lean:33–46`. The tail exists since $d_m\ge3^m$, $J(N)\le J(0)+N$.

**PROVED (full mixed derivative).** On this common product probability let $A(s,t)=A_{00}+sV_0+tV_1$, and $\nu_{s,t}$ have density proportional to $\exp[-\beta A(s,t)]$. Set $F(s,t)=\log\int e^{-\beta A(s,t)}-8\mathcal{V}_j\log z$. Boundedness at fixed mesh permits two derivatives under the integral regardless of branch discontinuities in $U$. The fundamental theorem of calculus gives
$$
 D_j:=2Q_j-Q_{j+1}=\frac{\beta^2}{2}\int_0^1\!\int_0^1
               \operatorname{Cov}_{\nu_{s,t}}(V_0,V_1)\,ds\,dt,\qquad
 16Q_0-Q_4=\sum_{j=0}^3 2^{3-j}D_j .
 \tag{4}
$$
On a shorter lattice the bilinear corner interpolation has $M=A_{11}-A_{10}-A_{01}+A_{00}$. Its mixed derivative is $\beta^2\operatorname{Cov}(V_0+tM,V_1+sM)-\beta\langle M\rangle$. On the tail used in (4), $M=0$. No likelihood was put inside a logarithm.

**CHECKED by Codex against the notes and the October source.** Row 2323 accepted (1), the rooted Hessian, the determinant rate and the separated-cut quadratic extension. It rederived the lower spectral bound by row 2320's method and independently bounded the upper spectrum. Its first six-node scalar quadrature missed tolerance and the refined runs passed. It left the nonlinear covariance open. Row 2320's surface estimate (13) counts up to $12D^3$ plaquettes per tile (two boundary faces per positive axis pair), in addition to its coarse boundary layer. Its absolute bound grows with $D$. Row 2288 proved signs on diagonal subsquares for its homogeneous, unpinned Wilson seam and left its size open. That seam operator does not include the shared endpoint frames. The estimates below start from (1)–(4). See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmten-check-pinned-push.md:238–253,285–289,309–349,442–477`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-replica-response.md:9–18,90–102,104–126` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtem-october-vacuum.md:169–198,202–218`.

## Curvature and cut derivatives on the rooted slice

**PROVED (flat input and where the pins enter).** Use the color metric $-\operatorname{tr}(XY)/2$ and let $I$ insert zeros at the trunks. For a patch at $u$, write $T^u_{xy}$ for the average signed integral of a fine one-form along the ordered routes from $u+x$ to $u+y$. Reversal permutes the orders. In anchored frame coordinates the second-order score is $\tfrac12\operatorname{avg}_{x,y,l}|k_x+T^{u,l}_{xy}-k_y|^2$, $k_0=0$. The stationary equations give $k_x-\bar k=-\operatorname{avg}_y T^u_{xy}$ and $k^u_z=\operatorname{avg}_y(T^u_{0y}-T^u_{zy})$. The predictor minimizes the weighted mean squared displacement at this order. Thus $(Ba)_e$ averages $k^u_z+\sum_{j'=0}^{b-1}a_i(u+z+j'\hat i)-k^{u+b\hat i}_z$ with patch weight $w_z$. This is an average of line integrals from root to root of length at most $24(J+3)b+b$. The smooth selection justifying the differentiation is proved below. On each corner the unscaled Hessian is $H=I^*(d_1^*d_1+\kappa B^*B)I$. The interpolated flat Hessian is the bilinear convex combination of these four corner matrices by (4). The release defines the candidate derivative property, and the calculation above identifies the derivative. See `YM/PREC/FrameResponse.lean:55–71,90–105`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtem-october-vacuum.md:68–104` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmten-check-pinned-push.md:144–193`.

Use the following actual mesh constants throughout:
$$
 T=1+(J+3)b,\quad \rho=40T,\quad M=(2\lceil\rho/b\rceil+3)^4,\quad R=2\lceil\rho/b\rceil+4,
\quad \mu=(8b^4\rho^4M+2b^3/\kappa)^{-1},\quad
 \Lambda=24+4\kappa\rho^2M .
 \tag{5}
$$
On the slice $\mu I_{\rm id}\preceq H\preceq\Lambda I_{\rm id}$, with coarse-cell range $R$. Indeed a row of $B$ has magnitude at most $\rho$ times the maximum link norm in its cube. Each fine anchor is in at most $M$ cubes, counting lifts. Each curl uses four links and each link six curls. For the lower bound, close a fine link by the tree paths from and to its block roots and, if it crosses a block face, by a reversed path of its $B$ row. The resulting lifted loop has length less than $\rho$. Sorting the steps by axis fills it with at most $\rho^2$ signed faces within the cube. With zero trunk coordinates this bounds $|a_e-\mathbf1_{\rm crossing}(Ba)_{\rm coarse}|^2$ by $\rho^4$ times the cube sum of squared curls, by averaging the closing paths. There are at most $4b^4$ link anchors per block and $b^3$ crossings per outgoing coarse bond. Summing gives $\|a\|^2\le8b^4\rho^4M\|d_1a\|^2+2b^3\|Ba\|^2$. The argument lifts in every corner. This last term is the physical coarse pin. With its coefficient set to zero, the curl alone vanishes on root-to-root gradient directions on this slice. The calculation checks the use of `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtem-october-vacuum.md:119–146`. Its (9) follows by expanding $\log H$ in $1-H/\Lambda$ and canceling all walks of length less than $\ell/R$ in the character difference. Its (10)–(11) follow by inserting the normalized Gaussian density in the full principal chart and canceling its quadratic exponential. Equal total site, link and color counts cancel the corresponding powers. Neither step estimates the change in the Wilson action away from flat. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtem-october-vacuum.md:148–192`.

**PROVED (a quantitative neighborhood for the physical branch).** All constants denoted by $C$ below may be enlarged by fixed numerical factors. Their only nonnumerical dependencies are indicated. A coarse prediction reads $O(T^4)$ fine links. Let $n=(2(J+3)b+1)^4$ be the number of frame points. In every read assume the three components of each principal link logarithm have magnitude at most $\delta$. All ordered paths have length at most $8(J+3)b$. A product of at most this many links differs from 1 by at most $CT\delta$ in quaternion distance, by telescoping. The axial loops in `usesMin` satisfy the same estimate. The identity frame has score at most $C(T\delta)^2$. For any anchored minimizer, retain in its score a single pair $(0,y)$ and one order. Its weight is $1/(24n^2)$ and all prices are nonnegative. Since $|q-v|^2=2p(qv^{-1})$ for unit quaternions, every minimizing frame value is within $CnT\delta$ of 1. Thus its principal logarithms together have Euclidean norm at most $C n^{3/2}T\delta\le CT^7\delta$. The connector is within $CnT\delta$ of 1 at every displacement. The SU(2) minimizing predictor is $\bar Y/|\bar Y|$, where $\bar Y=\sum_z w_z Y_z$ in $\mathbb R^4$, because $p(Y_zq^{-1})=1-Y_z\cdot q$. The cost at candidate 1 bounds its minimum. For $\delta\le c_{\rm ker}T^{-18}$, with $c_{\rm ker}>0$ sufficiently small for the fixed cutoffs, both tests are strict and $|\bar Y|\ge1/2$.

Here and below derivative norms are Euclidean multilinear operator norms, with counting norm on all input and frame coordinates. For orders $1\le q\le4$ the score derivatives in $(k,a)$ are bounded by $C_qT^q$. To see this, differentiate each path product. A derivative of a link exponential in real skew-Hermitian directions is an ordered integral of unitary factors interlaced with those directions, summed over their orders. Its norm is bounded by a fixed constant in every order used. This follows by differentiating the exponential power series, or inserting the directional matrices at ordered times on $[0,1]$. There are at most $C_q T^q$ differentiated products for unit counting-norm directions, and averaging preserves the bound. At zero the frame Hessian on $k_0=0$ has floor $2/n^2$, since $\sum_{x,y}|k_x-k_y|^2=2n\sum|k_x|^2-2|\sum k_x|^2$. On the segment to any of the minimizing frames just bounded, the Hessian variation is at most $CT^3(CT^7\delta+CT^2\delta)\le CT^{10}\delta$. Decreasing $c_{\rm ker}$ leaves a floor $1/n^2$. This also gives uniqueness in the common near-identity ball. Compactness and uniqueness make the selected minimizer continuous here, and the implicit function theorem identifies it locally with the smooth stationary branch. These are estimates on the selected physical minimizer, including the cutoff tests in `YM/RG/Patch.lean:102–129,153–184`.

Write $F=\partial_k\mathrm{score}$. The inverse of $F_k$ has norm at most $CT^8$. The bounds for $D^qF$ are $CT^{q+1}$, $q\le3$. Implicit differentiation of $F(k(a),a)=0$ gives
$$
 \|Dk\|\le CT^{10},\qquad \|D^2k\|\le CT^{31},\qquad \|D^3k\|\le CT^{52}.
$$
Indeed the second derivative costs $CT^8 T^3(1+\|Dk\|)^2$ and the third costs $CT^8[T^4(1+\|Dk\|)^3+3T^3(1+\|Dk\|)\|D^2k\|]$. With both frames still independent variables, the predictor price has derivatives through order three bounded by $C_qT^q$ by the same product estimate and normalization on $|\bar Y|\ge1/2$. Substitution yields a first derivative at most $CT^{11}$ and a third at most $CT^{53}$. The Wilson plaquette has bounded first and third derivatives by the four-link version of the product estimate. For either type of local term, including $\kappa$, its Hessian therefore changes from its flat value by at most $C(1+\kappa)T^{55}\delta$ on the cube, since the local input has norm at most $CT^2\delta$.

Define
$$
 \Gamma=4K_b(2w+3)^4,\quad
 \delta_N=c_{\rm ker}\min\left\{\tfrac14,\ T^{-18},\
       \frac{\mu}{(1+\kappa)\Gamma T^{55}}\right\},
 \qquad G_*=C(1+\kappa)T^{11}.
 \tag{6}
$$
Choose $c_{\rm ker}$ also smaller than the reciprocal of twice the numerical Hessian-error constant. It can be taken as a sufficiently small universal constant times $\min(1,\mathrm{frame\_cut},\sqrt{\mathrm{predictor\_cut}})$, independently of $b,J,N,P$. A link belongs to at most $\Gamma$ term neighborhoods per corner by (3)'s cell count in all four directions. For any vector $v$, sum the errors in the quadratic forms on its local restrictions using $\sum_{\alpha}\|v_{\mathrm{reads}(\alpha)}\|^2\le\Gamma\|v\|^2$. This proves a total Hessian error at most $\mu/2$ wherever all relevant reads are small. A **difference** of two single-cut local prices has gradient norm at most $G_*$ after enlarging its numerical constant. Its gradient can occur only in its read halo.

## Keeping the exceptional configurations

**PROVED (conditional domain).** Use the principal logarithm on every free SU(2) link. The only omitted point per link is the Haar-null antipode, also null in every finite tilted law. Writing an SU(2) matrix by its first row $(z_1,z_2)$ identifies it with $|z_1|^2+|z_2|^2=1$. Quaternion multiplication preserves spherical area, giving normalized Haar. The density in logarithms is $(2\pi^2)^{-1}j(a)\,d^3a$ with $j(a)=(\sin|a|/|a|)^2$ on $|a|<\pi$, from the surface element on the unit three-sphere. Mark a coarse cell bad if either sheet has a free logarithm with a component outside $[-\delta_N,\delta_N]$. Using the coarse sup-distance on the base rectangle, ignoring the sheet index, let $Z$ contain all cells at distance at most $2w+2$ from a bad cell. Let $\mathcal E$ record the bad-cell indicators and all fields and uniforms in $Z$. Write $M_{\rm free}$ for the other cells. This is a disintegration of the **true** $\nu_{s,t}$ at each $(s,t)$.

Every term touching a mobile link has only small reads, since any two read cells are within $2w+2$. All its frame and predictor tags then give the physical minimizing result. Any term reading a bad cell is fixed, including its uniforms. The remaining uniforms integrate to one. Conditional on $\mathcal E$, each mobile logarithmic component ranges independently over $[-\delta_N,\delta_N]$ as a coordinate domain. The density couples the mobile coordinates. Indeed the indicator for a cell depends only on its own coordinates, and $Z$ is determined by these indicators. For any fixed pattern and frozen data, only terms involving mobile coordinates survive in the normalized conditional action. Comparing the principal Hessians with the four flat principal matrices via (6), throughout this whole product of intervals, gives
$$
 m_* I_{\rm id}\preceq \beta D^2_{\rm mob}A(s,t)\preceq L_* I_{\rm id},
 \qquad m_*=\beta\mu/2,\quad L_*=\beta(\Lambda+\mu/2),\quad
 \chi_*=L_*/m_*=1+2\Lambda/\mu .
 \tag{7}
$$
The range is at most $R$. This holds with arbitrary frozen large fields because a term seeing one is constant in the mobile variables. The additional negative log Haar Hessian is positive semidefinite and diagonal by link. For radial potential $h(v)=-2\log(\sin v/v)$, $h''(v)=2(\csc^2 v-v^{-2})\ge0$ and $h'(v)/v\ge0$ since $\sin v-v\cos v\ge0$ on $[0,\pi)$. The limits at zero are $2/3$. The same principal bounds hold if further mobile variables are fixed anywhere in their cubes.

**PROVED (spatial covariance inequality).** Suppose a smooth potential on a product of finite intervals has Hessian $M(x)+D(x)$, where $mI_{\rm id}\preceq M(x)\preceq LI_{\rm id}$, $M$ has index range $R$, and $D\ge0$ is diagonal by link. For functions $f,g$ with gradients supported on link sets at distance $d$, its Gibbs law has
$$
 |\operatorname{Cov}(f,g)|\le
   \frac{\|\nabla f\|_{L^2}\|\nabla g\|_{L^2}}{m}
       (1-m/L)^{\lceil d/R\rceil}.
 \tag{8}
$$
Distance refers to the indices of the differentiated coordinates. The gradient values may depend on the whole field. This is the finite-range, reflecting-box form of the Helffer–Sjöstrand covariance argument. The proof below supplies the boundary conditions and range estimate used here. [Helffer and Sjöstrand, 1994, pp. 349–409](https://link.springer.com/article/10.1007/BF02186817)

For a proof, write $\mathcal L=-\Delta+\nabla\Phi\cdot\nabla$ with reflecting boundary. Solve $\mathcal L u=g-Eg$ weakly on mean-zero functions by its Dirichlet form. At each fixed mesh the density is positive and bounded above and below on the box, so the ordinary box Poincaré inequality gives coercivity (one-dimensional integration along coordinate lines and iteration suffice). Integration by parts gives $\operatorname{Cov}(f,g)=\langle\nabla f,\nabla u\rangle$. Differentiating the equation in component $i$ gives
$(\mathcal L_{\rm vec}+\Phi'')\nabla u=\nabla g$. Here the $i$ component vanishes at its own two normal faces and has the natural reflecting condition at the other faces. To justify the weak differentiation, evenly reflect $u,\Phi,g$ in every face onto a doubled periodic box. The reflected potential is Lipschitz and the weak equation gives $\Delta u\in L^2$, hence $u\in H^2$ by the Fourier series. The normal derivative has zero trace at a reflecting face. Differentiation in distributions therefore drops the possible surface term from the jump of the reflected normal drift times that derivative. Testing in the corresponding odd/even parity classes gives the vector Dirichlet form $\sum_i\int|\nabla v_i|^2+\int v^T\Phi''v$ with the stated normal trace. Smooth tests and density give the formula for smooth $f,g$ on the original box.

Put $\mathcal A=\mathcal L_{\rm vec}+D+LI_{\rm id}$, $\mathcal B=LI_{\rm id}-M$. Then $\mathcal A\ge L I_{\rm id}$ and $\mathcal A^{-1/2}$ preserves each link-index subspace. The positive operator $\mathcal A^{-1/2}\mathcal B\mathcal A^{-1/2}$ has norm at most $1-m/L$ and index range at most $R$. Expand the inverse of $\mathcal A-\mathcal B$ in its norm-convergent, symmetrically sandwiched Neumann series. Degrees less than $\lceil d/R\rceil$ have zero matrix element between the gradient supports. Summing the tail gives (8), including the prefactor $1/m$. This argument retains a varying Hessian under the integral. Replacing it by the inverse of the Hessian at a single configuration would not prove (8).

**PROVED (first interacting contribution).** Put $d=h_0-4w-4>0$. For every $\mathcal E$, (7)–(8) apply to all the mobile parts of the actual insertions, even if the frozen data are on fallback branches. A fixed cut term contributes zero to the conditional covariance. After paying $\beta^2/2$ and both counts, one obtains
$$
 \left|\frac{\beta^2}{2}\int_{[0,1]^2}
          E_{\nu_{s,t}}\operatorname{Cov}(V_0,V_1\mid\mathcal E)\right|
 \le \frac{\beta^2 n_*^2G_*^2}{2m_*}\,
            e^{-d/(R\chi_*)}.
 \tag{9}
$$
If there are no mobile variables the covariance is zero. In particular (9) averages over every exception pattern. The other term in total covariance is $\operatorname{Cov}(E[V_0\mid\mathcal E],E[V_1\mid\mathcal E])$ with a **plus** sign. It can be appreciable even when every conditional covariance vanishes.

### Localizing the conditional means

**PROVED.** There is a local, signed observable for each changed price that vanishes if its neighborhood contains no bad cell. Their covariance accounts for the remaining response up to an error smaller than every inverse power of $\ell$. The construction below specifies the observables without reference to an unknown infinite-volume measure.

Set
$$
 u=\left\lceil 10R+4R\chi_*\,\log^2(2+\ell)\right\rceil,\qquad
 n_y=6(3b^4+1)\mathcal{V}_j .
$$
For a single price difference $v_\alpha$, with anchor $c$, keep the data in $\mathcal E$ fixed. Integrate over the mobile cells of the coarse ball $N_u(c)$, with all exterior **mobile** logarithms set to zero. Keep every frozen value that enters these terms, and use (7)'s actual conditional density, including Haar. Call the resulting normalized mean $g_\alpha$. Only action terms touching the integrated variables need enter its normalized density. If the insertion is entirely frozen, return its actual value. For a mobile exterior boundary value $\xi_y$ replace zero temporarily by its true value while staying inside its allowed interval. At distance greater than $w$ the insertion has no explicit boundary derivative. Differentiating the normalized local mean gives minus its covariance with $\partial_{\xi_y}(\beta A)$, using only terms touching the integrated variables. The gradient of this second observable on the interior is the $y$th mixed Hessian column of $\beta A$ restricted to the interior. Its norm is at most $L_*$ by (7) on all mobile variables and its support lies within $R$ of $y$. Haar has no mixed derivative across links. The two gradient supports are separated by at least $u-w-R$. Use (8), vary the exterior coordinates one at a time through distance at most $\delta_N$, and finally average their true conditional values. This proves, uniformly in the frozen data,
$$
 \left|E_{\nu_{s,t}}[v_\alpha\mid\mathcal E]-g_\alpha\right|
   \le e_{\rm loc}:=n_y\,\delta_N G_*\chi_*
       \exp[-(u-w-R)/(R\chi_*)] .
 \tag{10}
$$
Using the count of all coordinates for $n_y$ overestimates the number that enter. No bound on the probability of $\mathcal E$ occurs in (10).

To compute $g_\alpha$, the relevant action reads stay in $N_{u+2w+2}(c)$. Which of those cells are frozen is determined inside $N_{u+4w+4}(c)$. Thus $g_\alpha$ is a measurable function of the original fields and uniforms in this last ball, by finite integration. When that ball has no bad cell, it is a deterministic number $c_\alpha$ from the same finite integral with zero mobile exterior and no frozen cells. Define
$$
 h_\alpha=g_\alpha-c_\alpha,\qquad W_i=\sum_{\alpha\ {\rm at\ cut}\ i}h_\alpha.
$$
One has $|h_\alpha|\le 2M_0$ and $h_\alpha=0$ unless $N_{u+4w+4}(c)$ meets the bad set. The deterministic quantities and local functions here depend on $(s,t)$. All expectations below use that same parameter. Two different bad components at the two ends can still be correlated.

By total covariance and (10),
$$
 \boxed{\ \left|D_j-\frac{\beta^2}{2}\int_{[0,1]^2}
            \operatorname{Cov}_{\nu_{s,t}}(W_0,W_1)\,ds\,dt\right|
       \le E_j:=\frac{\beta^2 n_*^2G_*^2}{2m_*}e^{-d/(R\chi_*)}
                    +\beta^2 M_0n_*^2 e_{\rm loc}.\ }
 \tag{11}
$$
Indeed each of $\sum g_\alpha$ and $E[V_i\mid\mathcal E]$ is bounded in absolute value by $M_0n_*$. Their difference costs at most $n_*e_{\rm loc}$ in either covariance slot by Cauchy–Schwarz. Subtracting $\sum c_\alpha$ changes neither slot's covariance. Formula (11) prices a signed, genuinely interacting difference at the running coupling. In particular it retains large configurations in the law of the residual on its left. Total covariance is applied at fixed $(s,t)$, so this comparison needs no derivatives of the local functions $h_\alpha$ in either parameter.

**PROVED (schedule and both cut counts).** From `YM/RG/History.lean:79–85,97–110,213–218` and `YM/Lattice/Scale.lean:28–41,115–130`,
$$
 b=\ell^{o(1)},\quad J\le J(0)+1+\log_3(\ell/r),\quad
 0<\beta\le2(\mathrm{bar}+G.\mathrm{slopeConstant}\log d_N)
               =O_C(1+\log\ell).
$$
In (5), $R=O(J+1)$ and $\chi_*=O_\kappa(b^{10}(J+1)^{14})$. Thus $u=\ell^{o(1)}$, $n_*^2=\ell^{6+o(1)}$, $n_y=\ell^{4+o(1)}$ and $d/(R\chi_*)=\ell^{1-o(1)}$. In (10) the exponent is at least $4\log^2(2+\ell)$ by choice of $u$. All remaining factors, including $\beta^2/m_*=2\beta/\mu$, grow at most polynomially in $\ell$. Consequently $E_j=o(\ell^{-a})$ for every fixed $a>0$, uniformly in $p,j$. No comparison between a positive power of $b$ and $\beta$ was made.

**PROVED (the all-good probability with its sign).** Let $p_j$ be the probability under the true normalized flat push on $B_j$ in these rooted coordinates that every logarithmic component belongs to the cube (6). It is positive at each finite mesh. For the corresponding restricted log $Q_j^G=Q_j+\log p_j$ the corner events match by permutations. Applying (8) on the common, entirely small cube bounds $|2Q_j^G-Q_{j+1}^G|$ by the first term in $E_j$. In particular
$$
 D_j=2Q_j^G-Q_{j+1}^G-2\log p_j+\log p_{j+1}.
 \tag{12}
$$
Equations (11)–(12) locate the signed probability correction in the explicit covariance of the local $W_i$, up to at most $E_j$ plus the first term in $E_j$. They do not assign a sign to the correction or require either probability to be close to one.

### The full Haar factor in the Gaussian comparison

**PROVED.** There is also a component of row 2320's exact excess which can be priced without any small-field cutoff. Let $Z_j^H$ be (1) on the rooted slice with its whole Haar prior and its action replaced by $\tfrac12 a^TH_ja$, evaluated on the full principal ball of each link. Keep the same $z^{-4\mathcal{V}_j}$. This interacting measure in the logarithms has the *exact* nonquadratic density factor $\prod_e j(a_e)$ and the finite chart boundary. Its two-cut action interpolates the four pinned matrices. For a cut $i$ the insertion is $\tfrac12 a^TX_i a$, $X_i$ the Hessian difference at that cut. It has $\|X_i\|\le2\Lambda$ and is supported in a strip of at most $s_*=2(4w+7)(2\ell)^3(3b^4+1)$ free links, including endpoint layers. Hence $\|\nabla v_i\|\le2\pi\Lambda\sqrt{s_*}$ on the full product of link balls. Estimate (8) applies with $m=\beta\mu$, $L=\beta\Lambda$ and the diagonal Hessian of $-\log j$. For clarity about the boundary, extend $h(v)$ after $v=\pi-\epsilon$ by its tangent quadratic with the same second derivative. The extension is nonnegative and convex as a radial function on $\mathbb R^3$. First apply (8) on finite boxes, then exhaust Euclidean space and let $\epsilon\downarrow0$. The extensions converge to $h$ in the ball and to $+\infty$ outside it. In each fixed dimension the pinned Gaussian dominates the density and the squared linear gradients in these limits. This yields
$$
 \left|2\log Z_j^H-\log Z_{j+1}^H\right|
  \le \frac{2\pi^2\beta\Lambda^2s_*}{\mu}
                  \exp[-d\mu/(R\Lambda)] .
 \tag{13}
$$
Combined with the determinant bound checked in (5), this prices the full-chart Haar part of `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtem-october-vacuum.md:169–192`. Explicitly the remaining factor $e^{Q_j}/Z_j^H$ is the $Z_j^H$-normalized expectation, including the original uniforms, of $\exp[-\beta(A-\tfrac12 a^TH_j a)]$. The compact reference in (13) by itself gives no comparison in either direction for this factor. Equations (9)–(11) use the actual Wilson action.

**PROVED (why the local restriction matters for curvature).** On the tree slice set every link to 1 except links crossing each block face in one fixed direction, all equal to $\exp(t\,i\sigma_3)$, $0<t<\pi$. Use identical fields on both sheets. Plaquette holonomies are 1. On the lift all paths have the same transport between given endpoints, so the unique zero-score anchored frame is root-to-point transport. Every connector of a bond is its root-to-root transport, with zero minimum bond cost. Both minimizing tests hold throughout. The action along this straight line of logarithms is $2\mathcal{V}_j\kappa(1-\cos t)$ in every corner. Its second derivative is negative for $\pi/2<t<\pi$. Thus the uniform positive Hessian claim for the unscaled **action** on the whole minimizing branch would be false. Haar adds its own positive Hessian. The example neither gives a sign for the full Lebesgue-density Hessian on the chosen schedule nor a lower bound for the fold.

## Which part of the exception covariance can still propagate

**PROVED (a bound under the unrestricted interpolated law).** The residual in (11) can only contribute, up to a vanishing signed error, through the slow spectral band of an explicit conditional resampling operator. This also applies directly to $V_i$. It gives a test of the residual even if exceptions are frequent.

Put $a_0=4w+4$. Along the short direction partition the cyclic coarse layers into $2\lfloor\ell/(2a_0)\rfloor$ consecutive slabs of as equal widths as possible. On the tail their widths are between $a_0$ and $2a_0$. Include both sheets, every transverse cell and all uniforms in each slab. Let $P_0,P_1$ on $L^2(\nu_{s,t})$ take conditional expectation given the slabs of the *opposite* parity, i.e. integrate out all slabs of the indicated parity. The density is positive with finite-range action relative to a product probability. No term reads two nonadjacent slabs, so the resampled slabs are conditionally independent given the others. Each $P_i$ is an orthogonal projection. The operator $K=P_0P_1P_0$ is a positive selfadjoint contraction since $\langle f,Kf\rangle=\|P_1P_0f\|^2$.

There are two spatial facts. Applying $P_i$ to a function supported on a set of slabs enlarges that set by at most its immediate neighbors. This follows by separately normalizing the conditional density in each integrated slab. Also $\langle f,(1-P_i)g\rangle=0$ for functions of disjoint slab sets, by their conditional independence given the retained slabs. Take the nominal supports of the two $W_i$ to be all slabs intersecting the strip of radius $\sigma=u+6w+6$ about its cut. Write $D_s$ for the graph distance of these two sets on the cycle of slabs. Since $\sigma=\ell^{o(1)}$, $D_s\asymp\ell/(J+6)$ on the fine tail. Let $k=\lfloor(D_s-1)/3\rfloor$. For any polynomial $p$ of degree at most $k$ with $p(1)=1$ and centered $f=W_0-EW_0$, $g=W_1-EW_1$,
$$
 \langle f,g\rangle=\langle f,p(K)g\rangle .
 \tag{14}
$$
Indeed telescope $1-K^h$ for $h\le k$ into terms $(1-P_i)$ times a suffix of at most $3h-1$ projections, using the identity that for factors $B_1,\ldots,B_m$ one has $1-B_1\cdots B_m=\sum_i(1-B_i)B_{i+1}\cdots B_m$. A suffix applied to $g$ cannot reach $f$. The second spatial fact kills each pairing. This proves (14) by linearity, including signs. This locality argument uses the exact tilted conditional densities and requires no smoothness.

Let $B_*=2M_0n_*$, which bounds $\|f\|_2,\|g\|_2$. Set
$$
 H_0=\log[(2+\ell)^2(2+\beta^2 B_*^2)],\quad
 \eta=(H_0/k)^2,\qquad
 p_k(x)=\frac{\mathsf T_k(2x/(1-\eta)-1)}
                    {\mathsf T_k((1+\eta)/(1-\eta))},
$$
using the degree-$k$ Chebyshev polynomial. Eventually $0<\eta<1$ and $\eta=O_C(((J+6)\log(2+\ell)/\ell)^2)$. On $[0,1-\eta]$ the numerator has modulus at most one by $\mathsf T_k(\cos t)=\cos(kt)$. The denominator is at least $\tfrac12 e^{2k\sqrt\eta}$ by $\mathsf T_k(\cosh t)=\cosh(kt)$ and $\operatorname{arcosh}((1+\eta)/(1-\eta))=2\operatorname{atanh}\sqrt\eta$. On $[1-\eta,1]$ the filter is positive and at most one. Let $\Pi=\mathbf1_{(1-\eta,1]}(K)$, with $K$ evaluated at the same $(s,t)$ as the inner product. Define the signed number
$$
 \mathcal R_j=\frac{\beta^2}{2}\int_{[0,1]^2}
        \langle\Pi f,p_k(K)\Pi g\rangle_{\nu_{s,t}}\,ds\,dt .
 \tag{15}
$$
All kernels used in the finite conditional integrations are measurable. For the spectral cutoff one may identify the $L^2$ spaces by multiplication by the square root of the density relative to the common product, then approximate the bounded interval indicator pointwise by uniformly bounded continuous functions, themselves uniformly approximable by polynomials. The bounded spectral calculus thus gives measurable matrix elements in (15).

By (14) and the spectral theorem, the complementary term of the **filtered** pairing has absolute value, including $\beta^2/2$, at most $\beta^2 B_*^2 e^{-2H_0}\le(2+\ell)^{-4}$. There is no sign requirement on the unfiltered fast spectral projection. Inserting (11) gives the signed bound for the original tori
$$
 \boxed{\quad
 \left|16Q(D^4)-Q((2D)^4)-\sum_{j=0}^3 2^{3-j}\mathcal R_j\right|
 \le\sum_{j=0}^3 2^{3-j}\bigl[E_j+(2+\ell)^{-4}\bigr].
 \quad}
 \tag{16}
$$
Every term on the right tends to zero uniformly in the target period. The projections in (15) act on the centered *local* observables, which before centering vanish in the absence of nearby bad cells. Centering only subtracts deterministic means. The spectral parameter is for conditional resampling of coarse slabs under the actual two-cut measure. It has no asserted identification with the Yang–Mills transfer spectrum. The pin enters (7), (9) and the replacement of the physical insertions by these local functions in (11). The final spectral filter alone applies to any positive finite-range law.

**PROVED (unsliced interpolation).** One may also use the native product of all fine links and uniforms throughout (4). Its slab conditionals have exactly the finite range used in (14). With $f=V_0-EV_0$, $g=V_1-EV_1$, nominal support strips of radius $2w+1$ and $B_*=M_0n_*$, the same polynomial proof gives (16) with $E_j=0$ and (15) formed from these unsliced insertions and this unsliced law. That residual retains every changed price. The localization of the residual to exceptional cells in (11) uses the rooted interpolation. Both integrated expressions have the common physical corners (2).

## The remaining inequality

**ARGUED (attempt at the unpaid estimate).** The first bound still needed in (16) is a uniform **upper** bound for the signed sum of (15). A sufficient stronger, directly testable inequality is
$$
 \sum_{j=0}^3 2^{3-j}\,\frac{\beta^2}{2}\int_{[0,1]^2}
        \|\Pi(W_0-EW_0)\|_2\,\|\Pi(W_1-EW_1)\|_2\,ds\,dt
 \ \le C(r).
 \tag{17}
$$
Here $C$ and $\kappa$ are fixed with $r$. Cauchy–Schwarz on the slow subspace proves the implication since $\|p_k(K)\Pi\|\le1$. The unconditional norm bound $B_*$ used for the fast term would cost $\beta^2B_*^2/2$ here. A local inverse Hessian gives (10), but it does not bound the weights or mutual dependence of frozen data in (17). This is the first failed inequality of the slab estimate. Signs of the four integrated remainders could still pay the requested upper bound without (17).

For a connected-set attempt, join bad cells at coarse distance at most $2w+2$. The number of connected sets of size $s$ through one specified cell is at most $d_B^{\,2(s-1)}$, $d_B=(4w+5)^4$. A deterministic depth-first traversal of a spanning tree encodes the visited set in $2(s-1)$ steps. A set joining the two endpoint neighborhoods requires $s\ge 1+(h_0-2\sigma)/(2w+2)$ up to integer rounding. An estimate based on weights $e^{-\tau s}$ would have to pay $2\log d_B$ per cell as well as endpoints, $\beta^2$, and both cut counts. Such weights and a connected representation of the covariance between distinct bad components have not been proved. The schedule condition controls $\log b/\log\ell$. Obtaining $b^q\ll\beta$ for fixed $q>0$ would require a stronger estimate. No bad-cell probability or comparison of the two individual probabilities in (12) was supplied as a premise.

**PROVED (a probability estimate under the actual interpolation).** There is a direct check on how much an all-small restriction can cost. Rotate the gauge by the same $g\in\mathrm{SU}(2)$ throughout one base block on both sheets, and by 1 elsewhere. This preserves the slice, product Haar and all uniforms. Because both sheets use the same rotation at every possible endpoint, this particular transformation is a gauge transformation in all four corners. Every plaquette and each conditional tag mass is invariant. Only the predictions on the incident coarse bonds change price. There are at most sixteen such bonds in each corner. With the fields fixed, their reweighted dependence on $g$ is $\exp[\beta\kappa\,v\cdot g]$ times a constant, with $|v|\le16$ in unit-quaternion coordinates. Indeed, left or right multiplication by a fixed quaternion is orthogonal, inversion is real-linear, and the interpolation is a convex average of the corner actions. By Haar invariance one may first average on this gauge orbit, with its normalized tilted density, and then integrate the orbit averages. For $t=\beta\kappa|v|$, that density has supremum at most $C(1+t)^{3/2}$. Indeed a cap of angular radius $(1+t)^{-1/2}$ about the maximum has Haar mass at least $c(1+t)^{-3/2}$ by the spherical area formula and on it the exponent loses at most one. A given outgoing crossing link must have logarithm in the cube if the block is good. Its image under $g$ is a left translate of that link, so the allowed cap for $g$ has Haar mass at most $C\delta_N^3$. Consequently
$$
 \nu_{s,t}(\text{a specified base cell is good})
       \le \min\{1,C(1+16\beta\kappa)^{3/2}\delta_N^3\}.
$$
This is an **upper** bound on good-cell probability. It supplies no favorable bad-cell tail. Equations (9)–(16) continue to hold if most cells are exceptional.

**PROVED (attempt to exclude the slow band by positivity).** Across the whole doubled system $A(s,t)$ lies between 0 and $L_A=2\mathcal{V}_j K_b M_0$. Put $c=e^{-\beta L_A}$. The normalized density relative to the product lies in $[c,c^{-1}]$, and the conditional density when either parity is updated is at least $c$ relative to that parity's product reference. After updating both parities the transition therefore dominates $c^2$ times the full product, hence $c^3\nu_{s,t}$. Updating the first parity once more preserves that minorization by stationarity. Thus $K\ge c^3\mathbf1\otimes\nu_{s,t}$ as a **kernel**. Writing the remaining kernel as $(1-c^3)$ times a stationary Markov kernel bounds $\|K\|$ on mean-zero functions by $1-c^3$. This proves a finite-volume gap, but its certified size $e^{-3\beta L_A}$ is much smaller than the bandwidth $\eta$ in (15) on the actual tail. For another direct test, $\|\Pi(W_i-EW_i)\|_2$ is at most $2M_0\sum_{\alpha\text{ at }i}\sqrt{\nu_{s,t}(\text{bad cell in }N_{u+4w+4}(c_\alpha))}$ by support and the triangle inequality. Neither bound gives (17). The scheduled representation's activity allowances have the domain of `YM/RG/History.lean:164–183,201–225`. The release's vacuum comparison defines its interacting excess and explicitly allows extensive estimates in `YM/Further/QUANTUM_RATES_PORT/Accounts.lean:17–32,49–70`.

**PROVED (scope).** If (15) were paid, (16) would bound just the first flat increment. Dividing each subsequent auxiliary push by its own flat value and using coarse mass preservation at each step gives the sum of the later log flat values plus the final log coarse integral. Their signed fold contributions remain. The iteration is explicit in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtem-october-vacuum.md:248–267` and the mass identity is `YM/RG/Push.lean:37–43`. A first-step bound would not establish the pressure entrance.

## Verification

**CHECKED by Codex.** Source statements were inspected at the record and October revisions above. The October development was not rebuilt. The proofs of (6)–(17) are hand arguments without independent review. The controls ran at nice priority with one BLAS/OMP thread and peak resident usage of 27,803,648 bytes. The first preflight invocation encountered a missing sparse-checkout copy of `scripts/automation_lock.py`. Repeating it with a copy matching the pinned Git blob gave clearance, and the controls ran under the numeric lease. No control failed its recorded tolerance.

**CHECKED by Codex after the analytic derivation.** A four-dimensional massive scalar on sides $(5,2,3,2)$ gave log fold $0.0104449826424$ by real-space rewiring and Fourier comparison. Integrating the slow spin covariance at $y=0.999$ gave $1.3862818487$, agreeing with the mixed corner log. On a separate inhomogeneous sixteen-site spin ring, enumeration in floating point gave covariance $0.607944837095$. The degree-two slab filter split it into $0.615481849605$ on the slow band and $-0.00753701251008$ on the complementary band. This tests the sign and projection ordering in (14). Peak resident usage of this supplementary run was 34,078,720 bytes. The script and output are `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmten-pinned-cuts/interpolation_checks.py` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmten-pinned-cuts/interpolation_checks.out`.

**CHECKED by the Lean 4.36.0 kernel.** The final replay used the assigned Mac mini and work folder, `lean -j1 -M 4000 R2324.lean`, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The requested SSH alias failed to resolve on the Mini itself, so the replay ran directly there. Free memory was 69 percent immediately before the final run. Exit code 0. The finite statements check spin weights on a rewired four-layer two-sheet graph, its two-cut relabeling, the plaquette count, the four telescope weights and the derivative power arithmetic. Verbatim output from `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmten-pinned-cuts/R2324.out` follows.

```text
'R2324.rewiredSpinCorners' does not depend on any axioms
'R2324.twoCutRelabel' does not depend on any axioms
'R2324.plaquettesPerSite' does not depend on any axioms
'R2324.directionalCoefficients' does not depend on any axioms
'R2324.derivativePowers' does not depend on any axioms
```

RESULT: PROVED the normalized four-corner identity for the full tag law and the signed estimate (16) at the actual running coupling. The conditional nonlinear propagation and the error in replacing both cut insertions by local functions of exceptional cells are smaller than every inverse power of the side. The filtered fast contribution of those functions costs at most $(2+\ell)^{-4}$ per direction. The first unproved step is a uniform upper bound on the signed slow covariance (15) summed over the four directions, for which (17) would suffice. The full first-increment bound, later increments and the final coarse integral remain open.

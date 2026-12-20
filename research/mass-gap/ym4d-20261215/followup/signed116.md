# SC116. Thermal sign and a curl conditioned on its complement

20 December 2026 UTC. Same-family working argument, OpenAI GPT-6.3 Astra max, signed worker. No independent check. Read [DC115 §§1,5,6](cubes115.md), [IN111i §§1–3](interior111i.md), [CT111i §§1,4,5](crossing111i.md). Use the genuine three-dimensional periodic Wilson row with all spatial actions, two identical translated **single plaquette** crossing graphs $P$ (any fixed orientation) in DC115, and its actual $F_P,M_P,A_N=A_{P,N},J=J_P,\chi,V=s^3$. Thus $L=2$ and $s\ge 1000\lceil\beta^{1/32}\rceil$ even. The restriction is only in the temporal crossings. This does not assert a bound on the full four-dimensional pressure.

For sufficiently large $\beta$ and every sufficiently large even $B$, write $q=\Lambda_1/\Lambda_0$ for the **actual** single crossing, $U=(A_B+A_{2B})/2$, $D=(A_B-A_{2B})/q^B$, and $b_\beta=\beta^{-1}\log^{32}(2\beta)$. Absolute constants suffice for
$$
 \chi(A_B)-\chi(A_{2B})
   =2q^B\chi(D,U)\ \le\ q^B[-c+C V b_\beta],\qquad
 \chi(J)\le C(1+V b_\beta).                                      \tag{1}
$$
Consequently the signed sum in DC115 (18) is bounded **above** by $Ce^{-cB}(1+Vb_\beta)$. Both tests hold with no volume cost when $V b_\beta\le c_0$ for a sufficiently small $c_0$. The sign assertion concerns the susceptibility difference, not the full signed defect. At fixed $\beta$ and $V\to\infty$ the outstanding term is extensive.

## 1. A local estimate that keeps the normalizer

Set $\lambda=\sqrt\beta$, $R_*=\lfloor\beta^{1/8}/\log(2\beta)\rfloor$, and $u=K\log(2R)$, $K$ fixed sufficiently large. For a lifted patch cube of radius $R\le R_*$ and $R\le s/10$ about a plaquette, condition on the exterior including all boundary tangential links. Use large integer $R$, absorbing bounded cases. Tree the four corners using three edges of the plaquette. The remaining link is $\exp(Y/\lambda)$ up to inversion in tree frames, where $Y$ is the central additive curl in the scaled log chart. Put $v=(dd^+)_{pp}=2(1-s^{-3})/3$ for this unit face $p$ in the periodic scalar projection. The equal diagonal follows by symmetry and the Fourier rank two at nonzero frequencies. For a radial bounded mark $g(Y)$ taking values in a real Hilbert space, $\sup\|g\|\le C$, denote by $\gamma$ the Gaussian $N(0,vI_3)$. Write $\mathcal E$ for the exterior. We claim
$$
 \|E[g\mid\mathcal E]-E g\|_{L^2}
 \le C R^{-j}u^{3j},\qquad
 \begin{cases}
 j=2&\text{always},\\
 j=4&\text{if }\int (|Y|^2/v-3)g(Y)\,d\gamma=0 .
 \end{cases}                                                    \tag{2}
$$
The true mean in (2) is under the Wilson law. For the extension of a mark to Gaussian arguments use its value on the exponentiated link. The proof also bounds the difference to the Gaussian mean by the same right side. Orthogonality is imposed at the actual periodic Gaussian variance.

**The chart.** Use the tree in DC115 §5 with vertical columns perpendicular to the plaquette. A surface tree uses the bottom face, vertical sides and top interior lines to one side. Interior vertical columns join the bottom, with the bounded modification at the central plaquette joining its three-edge tree by just one lower column, keeping the other lower parts to just below the plaquette and retaining all upper parts. Every link circuit has a filling by a bounded number of rectangles, with coefficient norms $\|b_e\|_1\le CR^2,\ \|b_e\|_2\le CR$. This follows by interchanging the bounded list of straight segments of length $O(R)$ in its tree loop. In particular $X_e=\langle b_e,dX\rangle$ for tree-gauged scaled link logs $X$. Write $F=dX$ only in this local calculation.

Here the range in DC115 (17) needs an extension. By the OA64 chord bound and the fillings, initially the maximum scaled plaquette chord is $O(\sqrt u)$ and $H_0=\max_e|X_e|\le CR^2\sqrt u$, except with probability $\le e^{-cu}$. Before estimating it by the initial bound, the error between $F$ and scaled imaginary plaquettes is $O(H_0^2/\lambda)$, and replacing the sheet transports of IN111i (3) by the tree frame costs $O(R H_0\sqrt u/\lambda)$ per face by the path length. Thus, for the deterministic arrays $b=b_e$ or $b=(P_f-P_0)e_p$ of IN111i (4)–(6), the sheet estimate with odd order comparable to $u$, Cauchy over the $O(R)$ planes and the polynomial union bound give
$$
 |\langle b,F\rangle|\le C u\sqrt R\,\|b\|_2+
 C\|b\|_1(u^2R+H_0^2+R H_0\sqrt u)/\lambda .
$$
These events use the actual gauge-invariant lengths of the transported sums prior to the deterministic frame error. For $b_e$ the two terms involving $H_0$ are absorbed into its left-hand maximum since $C(R^4+R^3)\sqrt u/\lambda=o(1)$ uniformly for large $R$ in the given range. Hence $H_0\le C R^{3/2}u$, and $\max_p|F_p|\le C\sqrt u$. For the other test use $\|b\|_1\le C,\ \|b\|_2\le CR^{-3/2}$ by IN111i (5). This gives $|m|=|[(P_f-P_0)F]_p|\le C u/R$ since $\lambda\ge R^4u^2$ for sufficiently large $R$. All exceptions still cost $\le e^{-cu}$ after choosing $K$. No Gaussian assumption was made on the exterior.

**A deterministic direction.** In the conditional additive Gaussian of IN111i (4) regress every free link on $Y=F_p$. Write $v_0=(P_0)_{pp}$, so $0\le v-v_0\le C R^{-3}$ by the cutoff proof of IN111i (5) or DC115 (4), and $v_0\ge c$. The scalar derivative $h_e=\partial X_e/\partial Y$ acts identically on the three colours. It vanishes on tree and boundary tangential links and
$$
  dh=P_0e_p/v_0,\qquad
  \|dh\|_1\le C\log(2R),\quad \|dh\|_\infty\le C,\quad
  \|h\|_\infty\le C,\quad \|h\|_1\le C R\log(2R).                 \tag{3}
$$

For detail, $|(P_0)_{ap}|\le C(1+\operatorname{dist}(a,p))^{-3}$ on this cube. Reflect through its six faces to a periodic cube of twice the side in links, using minus the geometric pullback at each coordinate reflection. Tangential boundary edges are zero, and every zero-tangential potential extends by those signs. In the opposite direction every potential of that parity restricts to one with zero tangential boundary. Curl commutes with the geometric action. Averaging a primitive over the signed reflections shows that every periodic exact form of this parity is the curl of such a potential. The extension multiplies squared face norms by eight since any fixed tangential boundary face is zero. Thus the projection of the eight signed copies of $e_p$ restricts to $P_0e_p$. The periodic projection entry between two unit faces at distance $d$ is $O((1+d)^{-3})$ by the disjoint-patch positive projection argument of DC115 (4) with bounded cubes. Each reflected central copy is at least as distant up to a fixed additive constant, giving the claim. This proves the first estimates in (3).

To see the potential estimates, first use the vertical forest without modification. Interior vertical links vanish up to the last links into the top. A horizontal link at transverse distance $a$ from the central column is obtained by summing the corresponding vertical curls up from the zero bottom link, at cost $C(1+a)^{-2}$. These links cost $O(R\log(2R))$ in total. The top vertical links have first horizontal differences bounded by the same quantity from the last vertical faces, and vanish at a side column. For each link sum in the first horizontal direction from the nearer side, at cost $C(1+|y-y_p|)^{-1}$ where $y$ is its other horizontal coordinate. Their total satisfies the claimed bound. To change the forest, perform a zero-boundary gradient shift making the three central edges zero and keep the chosen attachment. The potential shifts by a bounded constant on the upper part of each of at most four columns and vanishes elsewhere. This changes only $O(R)$ links by $O(1)$ each. The same $dh$ is retained, proving (3).

**Conditional on the complement.** In the affine section of free link logs hold fixed all coordinates transverse to $h$, equivalently $X-hY$ and the exterior. Denote these data by $W$. The prior linear energy splits as a constant plus $|Y-m|^2/(2v_0)$ by orthogonal projection. The Jacobian is constant. Under the true measure, by conditional Markov on the chart estimates, outside a set of $W$ of probability $\le e^{-cu/2}$, good completions have conditional probability $\ge1-e^{-cu/2}$. In particular one exists and has $|Y|\le C\sqrt u$. Varying this completion on a fixed ball $|Y|\le C'\sqrt u$ preserves $\max|X|\le H=C R^{3/2}u$, $\max|F|\le C\sqrt u$ by (3) with enlarged constants. It stays in the principal domain. The ball captures the true conditional probability up to the same exception, as well as the Gaussian up to an arbitrarily small exponential tail.

On this ball let $\ell$ be the log density against $\gamma$, up to an additive constant. For $1\le k\le4$,
$$
                         \|\nabla^k\ell\|\le C R^{-k}u^3.          \tag{4}
$$
The Gaussian part follows from $m,v_0$. To verify the rest, write each scaled four-dimensional quaternion chord as its imaginary linear part $F_a$ plus $E_a$, embedding the latter linear part in four dimensions. Put $H_a'=\sum_{e\subset a}|h_e|$. Product differentiation and Taylor give
$$
 |E_a|\le C H^2/\lambda,\qquad
 |\partial^k E_a|\le C_k(H_a')^k H^{2-k}/\lambda,\quad 1\le k\le4 .
$$
For $k\ge2$ the direct bound is $C_k(H_a')^k\lambda^{1-k}$. The first derivative uses cancellation of the linear term at zero. In the sum of $F_a\cdot E_a+|E_a|^2/2$ the $k$th derivatives are consequently bounded by
$$
 C\left[(\sqrt u+H^2/\lambda)R\log(2R) H^{2-k}/\lambda
       +\log(2R) H^{3-k}/\lambda\right]
$$
using (3) and $\|H'\|_\infty\le C$. Haar log Jacobians from $\log(\sin(t)/t)^2$ in the principal charts cost at most $C R\log(2R)H^{2-k}/\lambda^2$. Substitution gives (4).

Divide the relative density by its value at zero. It is between $1/2$ and $2$ on the ball for large $R$, and its derivatives of order $k$ cost $C R^{-k}u^{3k}$ by (4). Integrate its Taylor polynomial through order $j-1$ against $g-\int g\,d\gamma$. Odd terms vanish, the constant vanishes, and for $j=4$ every quadratic vanishes by radial invariance and (2)'s restriction. Extending the polynomial from the ball costs only the Gaussian tail. The Taylor remainder costs $CR^{-j}u^{3j}$ by Gaussian moments. The same density integral on the ball without the mark is bounded below by a positive constant. This gives the bound on the normalized conditional mean, paying the exceptional conditional probability for the omitted part. Average back over $W$ using conditional expectation contraction and take $K$ large for the exceptional set. This proves (2).

## 2. The sign of the normalized thermal variation

The single plaquette kernel is a function of the two trace coordinates since vertex gauges reduce each loop to one conjugacy class. Its canonical Gram feature, $F_P$ and $A_N$ are consequently radial. CT111i (1) bounds the diagonal and thus $\|F_P\|_{\rm HS}\le C$. For comparison the Gaussian crossing in the standardized variable $z=Y/\sqrt v$ has a single singular direction per colour with $\sigma^2=v/4$. Indeed the unit cycle has the four signed coefficients $1/2$. Put $a=(1+v)^{-1/2}$ and $t=(1-a)/(1+a)$. The invariant ground and first excited **squared** normalized eigenfunctions are, by CT111i §5,
$$
 G(z)=a^{-3/2}\exp[-(a^{-1}-1)|z|^2/2],\qquad
 H(z)=G(z)(|z|^2/a-3)^2/6 .
$$
Both levels are simple on the nonzero range. Rotation-invariant polynomials of a single three-vector are polynomials in its squared length, giving ratios $1,t^2,t^4,\ldots$.

Here are details ensuring uniformity for arbitrarily late $B$. By (2) with $j=2$, the actual radial law of the scaled principal plaquette angle differs in total variation from the radial Gaussian by $o(1)$ as $\beta\to\infty$, uniformly in admissible $s$. Use $R=\lfloor\min(R_*,s/10)\rfloor$ and radial indicators, paying the Gaussian wrapping tail. In the tree representative with one nontrivial link the kernel converges uniformly on fixed compact $Y,Y'$ sets to CT111i (2). In CT111i §4 the three auxiliary tree logs have Gaussian total variation error $O(\beta^{-1})$, the remaining chord linearization error is bounded in mean by $C(1+|Y|+|Y'|)^2/\lambda$ on compact arguments, and (8) there integrates this linearized expression. Put the two radial measures over their sum and conjugate the respective kernels by the square roots of their densities. The Hilbert–Schmidt difference is $o(1)$ by tightness, the bounded kernels and $(\sqrt x-\sqrt y)^2\le|x-y|$. The two simple normalized eigenfunctions therefore converge in that representation up to signs, by spectral projection around fixed separated circles. For their continuous eigenfunction versions, the eigenvalue equation, the same square-root comparison and compact convergence of the kernels give uniform convergence on compact arguments, also with uniform bounds everywhere since the two eigenvalues stay above a constant. In particular $q=t^2+o(1)$ and the second excited ratio divided by $q$ stays below some $\eta<1$.

For an actual orthonormal basis of positive modes $\psi_i$ and ratios $q_i$, the true normalization gives
$$
 A_N=\frac{\sum_i q_i^N\psi_i^2}{\sum_i q_i^N}.
$$
Indeed $\psi_i(x)=\langle e_i,\phi_P(x)\rangle/\sqrt{\Lambda_i}$ for orthonormal eigenvectors of $M_P$. Bessel gives $\sum q_i\psi_i^2\le C$ and $\sum q_i\le C$. Therefore uniformly in sup norm
$$
 U=\psi_0^2+O(q^B),\qquad D=\psi_1^2-\psi_0^2+O(\eta_1^B),\quad \eta_1<1 .
$$
This uses the exact $q^B$ before taking any limit. Gaussian replacement of that power at arbitrarily large $B$ is unwarranted. Thus $U,D$ are uniformly bounded and converge on compact standardized arguments as $\beta,B\to\infty$ to $G,H-G$ respectively, with $v\to2/3$.

For $\mathcal L(g)=\int(|Y|^2/v-3)g\,d\gamma$ one has $\mathcal L(G)=3(a-1)<0$, $\mathcal L(H-G)=4a>0$ by the first three chi-square moments. Hence
$$
           \alpha=-\mathcal L(D)/\mathcal L(U)\in[c,C],
           \qquad Z=D+\alpha U,\qquad \mathcal L(Z)=0 .          \tag{5}
$$
These coefficients use the actual marks, not their limiting substitutes. Regressing in this single radial direction makes (2) available at order four.

The finite-distance sign also survives. For two standard three-vectors $z,z'$ with cross covariance $bI$, $|b|\le1$, reweight both by $G$. The variance of $z$ in that probability is $a r$ per component with
$$
 r=\frac{1-(1-a)b^2}{1-(1-a)^2 b^2},\qquad
 \operatorname{Cov}((H-G)(z),G(z'))=
 E[G(z)G(z')]\frac{(r-1)(5r-1)}2 .                               \tag{6}
$$
This follows by completing squares in each correlated pair and inserting the chi-square second moment, with endpoints by continuity. Since $1/(2-a)\le r\le1$, this is nonpositive and is strictly negative at coincident points. For each fixed finite list of displacements the two Wilson marks converge jointly in expectations of their products to this calculation up to $o(1)$ with the respective periodic $b$. Indeed put both plaquettes in one fixed cube and use IN111i (1). The four log circulation is precisely the periodic projected Gaussian curl there. The tree-frame link bound in IN111i §2 implies the scaled group chord differs from that curl by $o(1)$ on the good event, hence so does its scaled principal angle from the curl length by tightness. The row weight tends to one in $L^1$. Use the compact convergence just proved and the uniform bounds. This comparison only needs finitely many displacements after their radius is fixed.

## 3. Summing without losing the negative term

For disjoint patches of radius $R=\lfloor\min(d/10,R_*)\rfloor$ about plaquettes at torus distance $d$, the two interiors are conditionally independent given the common exterior. Their conditional means depend only on their own boundary tangential links by locality. Applying (2) at both ends gives
$$
 |\operatorname{Cov}(Z(0),Z(r))|\le C R^{-8}\log^{24}(2R),\qquad
 \|E[X_P(0)\otimes X_P(r)]\|_{\rm HS}\le C R^{-4}\log^{12}(2R) .    \tag{7}
$$
Use trivial bounds at bounded distances and DC115's centered $X_P$. The squared second bound sums to $C(1+V b_\beta)$ by shell counting and the definition of $R_*$. DC115 (18)'s replica identity proves (1)'s overlap estimate.

Fix a large integer $h$ independent of $\beta,s$. Denote the centered conditional mean given the exterior of radius $h$ at each translated point by $Y_g(x)$ for any mark $g$. For $d\ge 4h$ the covariance equals that of the corresponding $Y$'s. On the omitted near set the sum of absolute covariances of $Y_D,Y_U$ is $\le C h^{-1}\log^{12}(2h)$ by (2), and of $Y_Z,Y_Z$ is $\le C h^{-5}\log^{24}(2h)$. The first bound of (7) on the remote set gives
$$
 \chi(Y_Z)\le C[h^{-5}\log^{24}(2h)+V b_\beta] .
$$
The signed remote sum is thus at most
$$
 \begin{aligned}
 \chi(Y_D,Y_U)+C h^{-1}\log^{12}(2h)
 &\le -\tfrac12\alpha\chi(Y_U)
       +(2\alpha)^{-1}\chi(Y_Z)+C h^{-1}\log^{12}(2h).
 \end{aligned}                                                  \tag{8}
$$
This is Cauchy on the entire translated sums after (5). For the true near sum (6) gives an upper $\le -c_1$ for large $\beta,B$ at fixed $h$, with $c_1$ independent of $h$ from the coincident term. Choose $h$ first large to absorb the two decaying errors in (8) and only then choose $\beta,B$. This proves (1). In particular, estimates on the residual and the full signed sum must not discard the common normalization or apply a positive sign assumption to individual Wilson cross covariances.

## 4. A volume-free alternative for the overlap and an obstruction

Define the one-row positive covariance operator $S(k)$ of $V^{-1/2}\sum_x e^{ikx}X_P(x)$ on the complexified Hilbert–Schmidt feature space. For every admissible $s$,
$$
 \chi(J)\le C\{1+\beta^{-1/2}\log^{16}(2\beta)\|S(0)\|_{\rm op}\}.
                                                                    \tag{9}
$$
Indeed $S(k)\preceq S(0)$ in quadratic forms. In any direction a real scalar component of $X_P$ is a function of the trace and is invariant under slab reflection. For a width-one slab the fixed-transverse-frequency autocovariance at longitudinal separation $1\le l<s$ has the nonnegative expansion in [the transfer argument of coarse18](coarse18.md), a sum of $r_i^{s-l-1}r_j^{l-1}|A_{ij}|^2$ divided by the transfer trace in the same normalization. Here the insertion $A$ with transverse Fourier weights has opposite-frequency insertion its adjoint by reflection. For the direction perpendicular to the square the mark is on a slice, giving powers $s-l,l$ instead. Thus replacing the longitudinal Fourier factor by one only increases the quadratic form. Apply in all three directions. Real components suffice since each translated cross-covariance matrix is real symmetric by spatial inversion about the plaquette center and stationarity.

Take $h=R_*$ if $R_*\le s/10$. The near part $d<4h$ in the overlap costs $O(1)$ by (7). At larger distances one may replace just $X_P(0)$ by its exterior conditional mean $Y_X(0)$. Extend the sum of squared norms with that replacement to all distances. In Fourier variables its value by Parseval is bounded by
$$
 V^{-1}\sum_k \operatorname{Tr} S_{Y_X}(k)\,\|S(k)\|_{\rm op}
 \le \|S(0)\|_{\rm op}\, E\|Y_X(0)\|^2 .
$$
For the first inequality factor the cross covariance through the two maps into $L^2$ of the row and use the Hilbert–Schmidt norm on the first, operator norm on the second. Apply (2). If $R_*>s/10$ the full sum costs $O(1)$ by (7) directly. This proves (9). It is a one-row alternative at the same coupling, not a bound on the remaining susceptibility itself.

**Controls and reversal.** In the Gaussian single-loop crossing, retain the exact one-site radial law $\gamma$ but condition each site on a symmetric hidden sign $\sigma$ by $(1+\epsilon\sigma g)d\gamma$, for bounded radial $g$ annihilating constants and $|z|^2-3$. Choose $\int g G\,d\gamma$ and $\int g(H-G)\,d\gamma$ both positive. Such a bounded $g$ exists since $1,|z|^2-3,G,H-G$ are linearly independent (compare the large-radius polynomial terms, then the two Gaussian factors). The four integrals on bounded radial functions thus map onto $\mathbb R^4$. Rescale and use small $\epsilon>0$. The one-site crossing and all its normalized marks stay identical. With independent signs the product spatial row has no off-site terms and the negative coincident sign survives for large $B$. With one common sign and conditionally independent sites the off-site $\operatorname{Cov}(D,U)$ is $+\epsilon^2(\int gD)(\int gU)$, strictly positive for large $B$, and the off-site squared feature correlation is a strictly positive constant times $\epsilon^4$ since $U$ is a linear functional of the feature. This is a zero-energy hidden bit versus an independent refresh, both with reflection-positive spatial laws by conditioning on the common variable. Taking $\epsilon$ small enough to mimic a finite-resolution plateau does not cure the volume divergence. These controls do not obey the Wilson conditional specification. They falsify an inference from local normalizers, reflection positivity and suppression of the quadratic response alone. For positive collapsing energies use a symmetric Markov sign independently on each vertical line with transition eigenvalue $e^{-m}$ and uniform stationary prior, periodic trace normalization. The off-site sign covariance on the same line is $(e^{-ml}+e^{-m(s-l)})/(1+e^{-ms})$, zero on different lines. Its sum stays bounded for fixed $m>0$ and diverges for $m\downarrow0$, $s\to\infty$. This tests vanishing positive energies separately.

Next try to make (8)'s $\chi(Y_Z)$ small relative to $1+\chi(Y_U)$ in the spatial limit. For the replica route (9) requires only a one-row response, though it may be larger than the replica response. Reverse the moment cancellation strategy if an actual Wilson low-frequency direction orthogonal to the quadratic response survives with positive thermal sign. The fixed-coupling and unrestricted-mask problems remain open.

Search record. Pinned followups DC115, CT111i, IN111i, GA30, coarse18 and sources115-slow. Main search “Wilson overlap susceptibility” returned no code match. Open PR search “Wilson mass” included #10133, #10114 and #10135 with different hypotheses. Searches of weak-coupling three-dimensional Wilson covariance and reflection positivity gave no applicable isotropic uniform estimate used here. The signed-label averaging proof in [OpenAI, Arithmetic tensor geometry, lines 2362–2419](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2362-L2419) uses a modular spectral flat hypothesis and fresh draws for the squared approximation error. Here the rotation cancellation is deterministic on the central Gaussian density, and independent copies are used only in the replica identity. No spectral flatness is imported.

## 5. Fixed connected graphs with one cycle

The sign and plateau in (1), including its signed displacement upper, extend with graph-dependent constants to a fixed connected graph with exactly one cycle in a bounded lifted cube, and identical translates. Here (9) is still stated only for the single elementary square. First integrate attached trees from their leaves in CT111i (1). Each integration gives the constant $b$ there, cancelled by the vertex factor, and the tree count is the cycle length $n$ in either graph. One may use the minimal Gram feature of the cycle kernel because any two features with the same pairwise inner products are related by an isometry of their closed spans. Thus the overlap is unchanged as well. Select a fixed finite filling $l$ by oriented faces with $d^t l$ the oriented cycle vector and let
$$
       Y=\langle l,F\rangle,\quad v=\langle l,dd^+l\rangle,\quad
       v_0=\langle l,P_0l\rangle .
$$
Use the upper bound $v\le \|l\|^2$ and $v\ge n/12$ by $\|d\|\le\sqrt{12}$ and $d^t dd^+l=d^t l$. Choose a fixed central cube containing the cycle and filling. Extend the cycle with one edge removed to a spanning tree of that cube. Adjoin only one entering lower vertical column to its root on the lower face, with the other lower parts ending just below the cube and the upper parts attached above the cube. The link left over in the cycle is the exponential of $\pm Y/\lambda$. All loop paths still have a bounded number of segments depending on the fixed cube. Changing the vertical section for (3) is again a gradient shift bounded on this cube and its finitely many upper columns, by which the new tree edges become zero. The harmonic mean and $v-v_0$ estimates follow by a fixed linear combination and positive-form Cauchy over the filling. In (3) replace $dh$ by $P_0l/v_0$, applying the same decay bound to its finitely many source faces. The compact kernel argument now uses the unit circulation with coefficients $\pm1/\sqrt n$, giving $\sigma^2=v/n$ and $a=(1+4v/n)^{-1/2}$ in §2. This remains in a compact subinterval of $(0,1)$ for the fixed graph, so (5)–(8) still hold. For nearby translated cycles use the same link linearization on the fixed common cube. Summation in §3 does not need a spatial reflection symmetry of the individual graph. This extension does not handle a growing family or the additional invariant directions of a graph with two independent cycles.

## 6. The replica estimate on every fixed graph

The second inequality in (1) holds for **any fixed connected crossing graph inside a fixed cube**, with a graph-dependent constant. In particular it applies to a fixed solid cube. For arbitrary two such graphs the remainder of DC115 (18) is at most $Ce^{-cB}(1+Vb_\beta)$, and without a sign one has the weaker absolute bound
$$
 \sum_r |f(r)|\le Ce^{-cB}\{1+V\beta^{-1/2}\log^{16}(2\beta)\}. \tag{10}
$$
This is not uniform as the graphs grow.

Indeed use the central tree of §5, now any spanning tree of the central cube. Retain an orthonormal coordinate list $Y$ of all additive curls of the central cube on its open curl image, separately in each colour. The free Gaussian covariance $\Sigma_0$ and periodic covariance $\Sigma$ on this fixed space are bounded below by positive constants by extending a central potential by zero inside the patch after taking a fixed right inverse. Their difference has norm $O(R^{-3})$ by the same diagonal cutoff argument. Each component of the harmonic mean costs $O(u/R)$ by the same finite array bounds. The derivatives of the regressed links have curls $P_0 E^*\Sigma_0^{-1}$ with $E$ the restriction to these coordinates. Every component is a bounded linear combination of the sources used in (3). Thus (4) holds with constants for the fixed cube, relative to $N(0,\Sigma)$, with the same proof and a fixed-dimensional ball.

The central link logs are determined by $Y$ on the tree section. Evaluate the canonical $F_P$ at the exponentials of those linear reconstructions. It is bounded and invariant under simultaneous colour rotations, so its integral against every linear polynomial times the centered Gaussian density is zero. Indeed the only fixed vector of the defining three-dimensional rotation representation is zero. Thus the $j=2$ estimate in (2) holds on this feature as well. The second estimate in (7) now follows for arbitrary fixed $P,Q$ in place of the two plaquettes. Use the replica identity for its square. For (10) use the individual derivative and remainder bounds of DC115 §6 on each retained displacement, with the linear term bounded by $C e^{-cB}\|\Gamma_r\|_{\rm HS}$ and the squared term absorbed since $\|\Gamma_r\|_{\rm HS}\le C$. Sum (7) in dimension three, with no sign assertion.

## 7. Narrow strips improve the radius

For a single elementary plaquette the preceding argument works with
$$
 R_*=\left\lfloor\frac{\beta^{1/6}}{\log(2\beta)}\right\rfloor,
 \quad b_\beta=\beta^{-4/3}\log^{32}(2\beta),
 \quad \beta^{-2/3}\log^{16}(2\beta)
 \ \text{in place of the coefficient in (9)} .                    \tag{11}
$$
This part uses a special axial cancellation at the top of the patch. We verify the modified inputs to §1. Use $\lambda\ge R^3u^2$ for sufficiently large $R$ in this range, with a logarithmic reserve. All probability statements below omit a set of mass $\le e^{-cu}$ with $K$ chosen sufficiently large.

**True links.** A coordinate strip of width one and length at most $CR$ has scaled holonomy chord at most $C\sqrt R u$. Indeed write its successive lower and upper links as $x_j,y_j$ and its transverse links as $g_j$. Its plaquettes are $x_j g_{j+1} y_j^{-1}g_j^{-1}$ up to inversion. The partial holonomies $x_0\cdots x_{j-1} g_j (y_0\cdots y_{j-1})^{-1}g_0^{-1}$ show by division that the strip product uses the plaquettes conjugated by just the lower prefixes, with reversed multiplication order. Apply IN111i (3) to their imaginary sum at odd order comparable to $u$. Here the $O(R)$ unit coefficients are in one sheet crossing the width direction. The resulting size is $O(u\sqrt R + u^2R^2/\lambda)$. Replacing each chord by its imaginary part costs $O(Ru/\lambda)$ after scaling, and the difference of the product chord from the sum of chords costs $O(R^2u/\lambda)$ by telescoping unit quaternions and the individual OA64 chord bounds. These fit the stated bound. Translation, reflection and inversion allow the indicated orientations. The number of strips in the patch is polynomial so that the same estimate holds for all of them. A general coordinate rectangle costs $CR^{3/2}u$ by concatenating strips, since internal rails cancel after the necessary conjugations.

In the unmodified forest take ordered coordinates on the bottom, vertical links at the sides, upper interior lines parallel to the first axis joining one side, and interior vertical columns stopping just before the top. Call a link exceptional if it is the last vertical link into the upper face. Then
$$
       |X_e|\le C\sqrt R u\quad\text{off the exceptional links},
       \qquad |X_e|\le CR^{3/2}u\quad\text{everywhere}.            \tag{12}
$$
Each bottom non-tree link is closed by a width-one strip. A horizontal link below the upper face compares to its bottom link by a vertical strip. On the upper face the transverse links between the parallel lines compare to a side link by a horizontal strip. The last horizontal edge of a parallel line at the opposite side may instead need a large rectangle. Include these $O(R)$ final horizontal edges in the exceptional set, along with the $O(R)$ transverse links from interior lines to the two side lines at the extreme second coordinates. The latter links have only one endpoint on an interior line. All remaining vertical links are tree links. Any exceptional link has a circuit filled by a bounded number of general rectangles as in §1. Principal log norm is at most a fixed multiple of chord norm after scaling. Modifying the central tree for three plaquette edges changes the frame only by products of a bounded number of ordinary links on at most four upper column segments, leaving these estimates valid.

We give additional detail on the exceptional set because the spatial position of the large links matters. Every face touching this set is in the last layer or on the upper face. There are $O(R^2)$ such faces, all a distance $\gtrsim R$ from the central source. A coordinate path of length $O(R)$ between any two vertices in a sheet needs at most a bounded number of exceptional links if chosen by ordered coordinates, since those links end in the last layer in their respective directions. Thus the transport cost per face in the sheet estimate is at most $C R^{3/2}u^{3/2}/\lambda$. An edge on the *side* of the upper face parallel to the first direction already has the side vertical strip bound. Every remaining transverse edge either lies on the side itself or has both endpoints on lines reaching it from the same initial side. Thus the transverse comparison for such edges uses no exceptional cost. These choices also work with either orientation of the strip.

**Harmonic mean.** For $c=(P_f-P_0)e_p$ we need in addition to IN111i (5)
$$
                     |c_a|\le CR^{-3}\quad
       \text{on the faces touching the exceptional set}.
$$
For $P_0$ this is (3)'s reflection estimate. For $P_f$ reflect evenly by geometric pullback through the planes half a step beyond the extreme vertex planes. In a box $[0,N]^3$ the new period is $2(N+1)$. Extend every potential to the reflected cubes, setting each crossing link between duplicate vertex planes to zero. These links are fixed up to inversion and must vanish in the even subspace. Curls on crossing faces vanish by equality of the duplicate tangential links. All other faces are copied eight times. Conversely the average of any periodic primitive under these reflections is such an extension, so the same orthogonal projection argument as for $P_0$ applies. All reflected copies of the central source remain at distance $\gtrsim R$ from the tested faces. This proves the estimate.

The maximum of $|F_a|$ remains $O(\sqrt u)$ because even the crude scaled nonlinear chord error is $C R^3u^2/\lambda$. On ordinary faces that error costs only $C R u^2/\lambda$. On exceptional faces use $\sum_{\rm exc}|c_a|\le C/R$. Hence the total nonlinear chord error paired with $c$ costs $C R^2u^2/\lambda$. The preceding transport estimate and the direct sheet bound in §1 now give $|m|\le C u/R$ within the enlarged range. The ordinary bounds are on the actual conditional chart before regression.

**An axial cancellation.** For the horizontal plaquette and the unmodified vertical forest, the last vertical links of $h$ are identically zero. Test $dh=P_0e_p/v_0$ against $d\zeta$, where $\zeta$ takes the same value $g(x,y)$ along every vertical link of each column and vanishes on horizontal links. Take $g=0$ on side columns. This is a zero-tangential variation and $(d\zeta)_p=0$. On summing over height, the horizontal terms in $dh$ telescope to zero by the top and bottom boundary conditions. What remains is the two-dimensional inner product of gradients of $g$ and of the column sums of $h$. Those sums vanish on the sides. Taking $g$ equal to the sums forces them to vanish throughout. Each column in the unmodified forest has only its last vertical link possibly nonzero. The central modification affects only finitely many of these last links. The extra exceptional horizontal links are tangential boundary links and have zero variation. In particular
$$
          \sum_{a\ {\rm touching\ exceptions}} H'_a\le C\log(2R),
          \qquad
          \sum_{a\ {\rm touching\ exceptions}} |(dh)_a|\le C/R .
$$
Indeed the ordinary horizontal links one layer below the top cost $C\log(2R)$ in total by the transverse decay in (3), including the bounded number modified there. The second bound follows by the reflected central decay.

**Density variation.** On the regressed ball the two sizes (12) persist by (3) and $|Y|=O(\sqrt u)$. In the derivative estimate of §1 split the faces according to whether they touch the exceptions. For ordinary faces use $H=C\sqrt R u$, $\sum H'_a\le CR\log(2R)$ and $\sum|(dh)_a|\le C\log(2R)$. For the other faces use $H=CR^{3/2}u$ and the two improved sums just proved. For $k=1,2$ the resulting bounds are $C R^{-k}u^3$ directly, including the Haar logarithms. For $k=3,4$ use the direct bound $|\partial^k E_a|\le C(H'_a)^k\lambda^{1-k}$ as well. The term with $d h$ costs at most $C\log(2R)\lambda^{2-k}$, and the remaining differentiated products cost at most
$$
 C R\log(2R)
 \left[(\sqrt u+H_{\max}^2/\lambda)\lambda^{1-k}
           +H_{\max}\lambda^{1-k}+\lambda^{2-k}\mathbf1_{k=4}\right],
 \qquad H_{\max}=C R^{3/2}u .
$$
Here the last term with two second derivatives occurs only at $k=4$. These costs fit (4) at $\lambda\ge R^3u^2$. Haar derivatives of order $k\ge2$ cost $C R\log(2R)\lambda^{-k}$. All subsequent normalizations and sign calculations are unchanged. This proves (11). At fixed coupling the volume dependence still remains.

**Reproduction.** Run [signed116.py](signed116.py) then [signed116-extra.py](signed116-extra.py) with Python 3 in the same directory. The two-cell controls give $5/12$ and $5/6$ for the indicated projection entries. They check finite projection, radial and axial identities, without verification of the analytic estimates or a Wilson simulation.

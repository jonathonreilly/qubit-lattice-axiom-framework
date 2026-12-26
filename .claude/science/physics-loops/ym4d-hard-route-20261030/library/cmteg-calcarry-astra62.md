# Calibration and the adjacent Wilson pressure defect

Committee Phase G, FINISH row 2233. Source revision `620d30ec3365cc8f805225af90c3be1f8b2739e6`.

**PROVED in this note.** Calibration removes an exactly common change of coupling at the two largest roots, including a nonlinear reparametrization. At a pure Wilson endpoint the positive rectangle insertion from one blocking step has mean of order $D^4/b$ at fine bare coupling $b$ and lattice period $D$. A positive expansion of the same Wilson integral prices histories with specified long uncut plaquette paths at $C_A n^4 L^{-AK}$ for every $A>0$. The signed response of the remaining fields at the original roots is (23). Its fixed-side carry is open.

Throughout, bare derivatives keep the finite lattice, the test functions and Haar normalization fixed. PROVED denotes a written derivation. CHECKED identifies who performed the check. CITED marks an imported result.

## 1. The two scores and a coefficient one can fix in advance

**CITED.** Write $a=L^{-K}$, $q=L^3,\ Q=q^4$, $\ell=2L^M$. Fix the admissible odd $L\ge13$ of the CUB witnesses. On the torus of lattice side $D$, with one positive link in each direction at each site and product Haar probability $dU$, put

$$
 A_D=\sum_{p=(x,\mu<\nu)} e_p,\qquad
 e_p=1-\tfrac12\operatorname{ReTr} U_{\partial p},\qquad
 Z_D(b)=\int e^{-bA_D}dU .
$$

On the reference period only, $X=\sum_p e_p\sum_{z\in\mathbb Z^4} f(x_p+\ell z)$, $Y$ uses $f(\cdot-3e_0)$, and $x_p=a[x+(\hat\mu+\hat\nu)/2]$. Here $f(x)=\mathrm{smoothTransition}(2-\sum_i[(32/(6/5))x_i]^2)$ is the release bump. There is no mesh-volume factor in either smear. $R=\langle XY\rangle-\langle X\rangle\langle Y\rangle$, with all three expectations taken on $D=\ell/a$. The level is $r_*=R_*=(9g_0^4/\pi^4)\int f(x) f(y-3e_0)|x-y|^{-8}\,dx\,dy$. The pressure comparison is $\Phi_K(b;n)=Q\log Z_{n/a}(b)-\log Z_{qn/a}(b)$. The positive inverse-coupling root $b_K$ is the **largest** one on the eventual least-root witnesses. [Release definitions, Challenge.lean, lines 58–112](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/Challenge.lean#L58-L112) · [Root quantifiers, row 1453, lines 24–28](sa-ym4-lean-trajectory-check-astra62.md#L24-L28)

**PROVED.** Let $\mathcal D u=Q u_{n/a}-u_{qn/a}$, acting only on comparison-period quantities at this mesh. Write $\widetilde H=H-\langle H\rangle$ in the law in question, and $\kappa(X,Y,H)=\langle\widetilde X\widetilde Y\widetilde H\rangle$. Then

$$
 \partial_b\Phi=-\mathcal D\langle A\rangle
   =6(qn/a)^4(\langle e_p\rangle_{qn/a}-\langle e_p\rangle_{n/a}),\qquad
 \partial_b R=-\kappa_{\ell/a}(X,Y,A).                                      \tag{1}
$$

The one-plaquette form uses translation and axis symmetry of the isotropic cube. Differentiating the quotient defining each expectation gives $-\operatorname{Cov}(H,A)$ for a fixed $H$. Applying this to $XY,X,Y$ and using the product rule gives the centered third moment. Equivalently $R'_K=-\sum_{p,p',p''}f_{\ell,p}g_{\ell,p'}\langle\widetilde e_p\widetilde e_{p'}\widetilde e_{p''}\rangle_{\ell/a}$, where $f_{\ell,p},g_{\ell,p'}$ are the two periodized weights. The integral is finite, $0\le A\le12D^4$, both smears are bounded at fixed cutoff, and on each compact parameter interval all differentiated integrands are dominated. In particular an additive constant in $A$ drops out of the reference score. A common per-site constant drops out of the pressure score. A derivative of a normalized partition function of mass one would lose the pressure score.

**CITED and PROVED.** Fix the release table, $H,M,\delta,g_0$ and the calibration onsets as in row 2061. Use $d=11\log L/(3\pi^2)$ and $b^\#=b_K+d$. The predictor uses only the coarse root and the known slope. Row 2061 (2) with stride one gives $|b_{K+1}-b^\#|\le E=2C+2c+2Q_{\rm tab}/d$, where $Q_{\rm tab}$ bounds the second-step table. In particular all points of this integration segment have $b/[(K+1)\log L]\to g_1=11/(3\pi^2)$ uniformly. Root brackets alone only give bounded length. [Row 2061, lines 14–47](gap-scalelock-astra62.md#L14-L47)

Let $r_{\max}=c_{\rm ref}\delta^4$, with $c_{\rm ref}=r_*/g_0^4$. Fix $\omega=\min(r_*,r_{\max}-r_*)/4$ and the two auxiliary levels $r_\pm=r_*\pm\omega$ on the same reference torus. Write $u=b_K(r_*)$, $z_+=b_K(r_+)$, $z_-=b_K(r_-)$ for their largest roots. Then $z_+<u<z_-$. Indeed $R_K(b)\to0$ as $b\to\infty$, so a lower positive level is crossed strictly to the right of the last crossing of a higher level. For the cold limit at fixed cutoff, $A\ge0$ vanishes at the identity, and the Haar mass of $\{A<\eta/2\}$ is positive. Thus $\mathbb P_b(A\ge\eta)\to0$ for every $\eta>0$. Each bounded test-weighted energy is bounded by a constant times $A$. The common bare-centre estimate bounds $z_--z_+$ uniformly. Fix

$$
 \lambda_K(n)=\frac{\Phi_K(z_-;n)-\Phi_K(z_+;n)}{r_--r_+}.                       \tag{2}
$$

This uses two Wilson pressure integrals on each period at the **coarse cutoff** at auxiliary calibrations. Both pressure values at the requested roots can be withheld from this calculation. Its denominator is fixed even at a stationary or multiple root. Equivalently $\int_{z_+}^{z_-}(\partial_b\Phi_K-\lambda_K\partial_b R_K)\,db=0$. This is one cancelled finite marginal displacement. The fine displacement and its local tangent can differ from this secant. The elementary bounds on (1) and $z_--z_+$ already give $|\lambda_K(n)|\le C(nL^K)^4$. [Row 1461, lines 65–90](gap-crux-direction-astra62.md#L65-L90)

**PROVED, a tangent option with a certified denominator.** Alternatively choose $z_\dagger$ as the leftmost maximizer of $-R'_K$ on $[z_+,z_-]$, using only the coarse reference law. Integrating $-R'_K$ gives $r_+-r_-$, so continuity and the uniform upper bound on $z_--z_+$ give $-R'_K(z_\dagger)\ge (r_+-r_-)/(z_--z_+)\ge c_I>0$. Thus $\lambda^\dagger=\partial_b\Phi_K(z_\dagger;n)/R'_K(z_\dagger)$ annihilates the coarse Wilson action response at this particular point and is $O_I((nL^K)^4)$. For the secant (2), Rolle's theorem also gives a point of zero projected derivative, which may have both derivatives zero. At the prescribed root itself the cold-side test gives $R'_K(u)\le0$ and permits equality. The arguments below use (2). Neither coefficient has been shown to annihilate the action response throughout both fine legs.

**PROVED.** Write $P=\Phi-\lambda_K R$, holding (2) fixed through the comparison. The requested decomposition is $P_{K+1}(b^\#)-P_K(u)+\int_{b^\#}^{b_{K+1}}\partial_b P_{K+1}\,db$. Its sum is the adjacent pressure change because the two endpoint reference terms are identical. At fine parameters the second integrand is $-\mathcal D\langle A\rangle+\lambda_K\kappa_{\ell L^{K+1}}(X,Y,A)$ with $\mathcal D$ at the fine mesh. The two pressure periods and the reference period each use their own law. If one comparison period equals the reference period the laws there agree, and the energy and the three-point insertion are still different observables.

## 2. One exact block on the three periods

**PROVED.** Start, for instance, on physical sides $s=2L^m,qs$ in the weak-box test of row 2061, with the reference side $\ell$ as above. On common coarse side $2L^{m+3+r}$ the stops are $K-r-3,K-r$. Fix the lag $r$ before the test so the interval drift $H+\lambda_{\rm flow}r-c_r$ meets the chosen weak inverse-coupling floor. This controls the scalar at these two stops. We track the first bare blocking step on the same physical tori. The following integration works on these boxes without a small-field approximation and extends to every integral physical side $n\ge1$ at late cutoff. Use fine mesh $a_f=L^{-(K+1)}$. On a torus of fine period $D$, a multiple of $L$, retain the product of the $L$ fine links in each straight positive coarse edge with origin on the $L$-grid. These paths have distinct fine edges. On each path change its last integration variable to the product, using Haar invariance. The retention map sends product Haar to product Haar, with an explicit independent Haar fibre. On this space $A_f$ is the fine action and $A_0$ the sum of $L$-square energies on the aligned coarse grid. The integral of $e^{-uA_0}$ is exactly $Z_{D/L}(u)$. The coarse reference variables $X_0,Y_0$ use the large squares, their own barycentres and the original periodized tests. Denote the fine ones by $X_f,Y_f$. This choice of integration coordinates for the Wilson integrals requires no identification of the release's effective coupling with a straight-product coupling. [Weak-box scalar and mesh, row 2061, lines 65–80](gap-scalelock-astra62.md#L65-L80) · [Straight-product integration, row 2065, lines 311–325](gap-uvrate-astra62.md#L311-L325)

Interpolate the negative log weight by $uA_0+tH$, $H=b^\# A_f-uA_0$, and the two tests by $X_t=X_0+t\Delta X,\ Y_t=Y_0+t\Delta Y$, where $\Delta X=X_f-X_0$, likewise for $Y$. The pressure uses $D=n/a_f,qn/a_f$, the source uses $D=\ell/a_f$. For a family of insertions $T$ made by the same rule on these three tori put

$$
 {\cal J}_t(T)=-\mathcal D\langle T\rangle_t+
                 \lambda_K(n)\,\kappa_{\ell/a_f,t}(X_t,Y_t,T).
$$

The predictor leg of §1 is exactly

$$
 \int_0^1\!\left\{{\cal J}_t(H)-\lambda_K(n)
  [\operatorname{Cov}(\Delta X,Y_t)+\operatorname{Cov}(X_t,\Delta Y)]
                         \right\}dt .                                        \tag{3}
$$

The two covariances are on the reference law at $t$. Differentiate the three bounded normalized integrals as in (1), this time also differentiating the tests. For a second derivation, insert $e^{s_1 X_t+s_2 Y_t}$ in the mass. Its log has mixed derivative $R_t$ at $s_1=s_2=0$. Commuting the three finite-integral derivatives gives (3), including the two test terms. One may use $b_{K+1}$ in place of $b^\#$ and take the single straight leg between the roots.

**PROVED, the vacuum subtraction.** For a field-independent term $c$ per fine site, ${\cal J}_t(cD^4)=0$ identically. The same holds per coarse cell because $Q(D/L)^4=(qD/L)^4$. This removes the constants from writing $e_p=1-\operatorname{ReTr}(U_p)/2$, including the different numbers of plaquettes before and after blocking. It also removes any scalar repeated once per translated cell with the same period-independent rule and multiplicities. A scalar depending on a winding history, a test position, or the global period has to be evaluated. Holding coarse links $V$ fixed and then integrating out their fibre amounts to taking a conditional expectation. The mixed source derivative of the log fibre mass gives $\operatorname{Cov}(X_f,Y_f\mid V)$, and the full $R_f$ adds $\operatorname{Cov}(\mathbb E[X_f\mid V],\mathbb E[Y_f\mid V])$. Even a contractible field-dependent term can have different expectations on the two pressure periods.

### A Wilson insertion whose classical leading term cancels

**PROVED.** For offsets $o\in(\mathbb Z/L)^4$ let $A_o$ denote the translated coarse action, $\bar A=L^{-4}\sum_o A_o$, $T=A_f-\bar A$ and $\Theta=A_0-\bar A$. Thus

$$
              H=(b^\#-u)A_0+b^\#(T-\Theta).
$$

For every field $T\ge0$, with the following expression. Tile each oriented $L$-square $B$ with $m=L^2$ fine squares. Write its boundary as $V_1\cdots V_m$ with each $V_i$ a fine holonomy conjugated to the base. To obtain such a word, grow the square along consecutive rows, adding faces along their shared boundary arc. Replacing that arc in the contour inserts its fine plaquette word conjugated by the path to the arc. Iteration gives the factorization, with paths of length bounded in terms of $L$. In the real Hilbert space of matrices with norm $\|W\|^2=\operatorname{ReTr}(W^\dagger W)/2$, put $z_i=V_1\cdots V_{i-1}(V_i-I)$. Telescoping gives $\|\sum z_i\|^2=2e_B$ and unitarity gives $\|z_i\|^2=2e_{p_i}$. Expanding squares gives

$$
  T=\frac1{2L^4}\sum_{B}\sum_{i<j}\|z_i-z_j\|^2 .                            \tag{4}
$$

The outer sum is over every fine origin and positive axis pair. Each fine face is counted $m$ times in the corresponding tiled squares. Thus summing $m\sum_i\|z_i\|^2-\|\sum_i z_i\|^2$ gives exactly (4), since $m^2=L^4$ in four dimensions. The identity includes rough fields.

On a sector with $\|V_i-I\|\le B_0 a_f^2$, $\|V_i-V_j\|\le B_1 a_f^3$ on every such square, the variation of a prefix product inside the square is $O_L(B_0 a_f^2)$. Thus $\|z_i-z_j\|\le B_1a_f^3+C_L B_0^2a_f^4$ and $T\le C(L,B_0,B_1)n^4a_f^2$ on side $n$. Fixed periodic smooth connections with uniformly bounded potential and its first two derivatives in a common smooth gauge provide examples. Expanding parallel transport along an edge to order two and multiplying around a fine square gives $I+a_f^2 F_{\mu\nu}(x)+O(a_f^3)$ in a consistent orientation. Transport over $O_L(1)$ edges conjugates it by $I+O_L(a_f)$, and the curvature changes by $O_L(a_f)$ across the square. The gain in (4) is a squared difference of transported fine curvatures. The one-link estimate below also bounds the Wilson mass of this sector.

**PROVED, price of choosing an aligned grid.** The shift $\Theta$ has mean zero in the translation-invariant law of $\bar A$. With $G(t)=\log\int\exp[-u(\bar A+t\Theta)]\,dU$, differentiate twice on each single torus. This gives

$$
     G(1)-G(0)=u^2\int_0^1(1-t)\operatorname{Var}_t(\Theta)\,dt.             \tag{5}
$$

Replacing $A_0$ by $\bar A$ therefore introduces a variance cost in the log mass. Its two-period difference has no sign from (5). Reference tests anchored at a particular location require their source terms in (3). Bounding the signed response ${\cal J}_t(T)$ in the integrated Wilson law is a further step.

**PROVED, both tests on smooth fields.** On parallel transports of periodic smooth connections with uniform bounds through six derivatives, the *aligned* actions satisfy $|A_f-A_0|\le C_L n^4 a_f^2$. Both reference smear differences satisfy $|\Delta X|+|\Delta Y|\le C_{L,\ell}a_f^2$. To see the extra power, parameterize a square by its centre $x$ and signed side $s$. Changing $s$ to $-s$ changes the starting vertex to the opposite corner of the same oriented loop, so its energy is even. The edge expansion used above gives leading term $s^4\|F_{\mu\nu}(x)\|^2/2$. Taylor's theorem through order five, with a uniform sixth derivative from the parallel-transport ODE, bounds the remainder by $C|s|^6$. Sum at $s=a_f,L a_f$, multiplying by the periodized test for a smear. For each orientation the shifted grid gives a midpoint sum for its smooth density. Integration on cubes centred at the sample points cancels the linear Taylor term and gives a quadrature error at most $C n^4 s^2$. Both meshes thus approximate the same integral. This fixes the normalization of the common classical action and of each tested energy.

**PROVED, an extensive lower bound in the actual weak box.** On a single torus throughout the real interpolation (3), the positive insertion (4) satisfies

$$
        \langle T\rangle_t\ \ge\
        \frac{6D^4}{L^4}\,\frac{m k-1}{1+2B_t},\qquad
        m=L^2,\quad k=L\lfloor L/2\rfloor,\quad B_t=(1-t)u+t b^\#.             \tag{5a}
$$

The same bound holds on the pure fine retuning leg with $B_t=b$. In each of the $L$ rows of a tiled square pair adjacent faces, starting from the left. Choose the common edge of each pair. The $k$ chosen edges lie off the square boundary, and no face of the square contains two of them. With the complement fixed, the energy sum of the two faces at edge $e$ is $2-U_e\cdot H_e$, using unit quaternions $U_e\in S^3$ and $|H_e|\le2$. Inverting an occurrence of $U_e$ or multiplying by fixed links preserves real linearity. All $H_e$ are fixed by the complement. Write $D_B=m\sum_{p\subset B}e_p-e_B=C_B-m\sum_e U_e\cdot H_e$. The pointwise positivity in (4), evaluated at simultaneous maximizing orientations of the chosen links, gives $C_B\ge m\sum_e|H_e|$. Discarding the nonnegative unpaired face energies and using $e_B\le2$ gives the other bound $D_B\ge 2mk-2-m\sum_e|H_e|$.

The one-link conditional density is proportional to $\exp(U\cdot H)$, $|H|\le6B_t$. A link occurs in six unit plaquettes and belongs to at most one retained coarse edge, in turn used by six coarse plaquettes. Each occurrence is linear with a unit staple. All coarse periods here are at least three. If $h=|H|$, symmetry gives conditional mean $k(h)\widehat H$, with $k(0)=0$ and $k(h)\ge0$ by pairing hemispheres. Haar measure on $S^3$ projects on the axial coordinate $z$ with density proportional to $\sqrt{1-z^2}$. Integrating the derivative of $e^{hz}(1-z^2)^{3/2}$ on $[-1,1]$ gives

$$
  3k(h)=h\,\mathbb E(1-z^2)\le 2h[1-k(h)],\qquad 1-k(h)\ge 3/(3+2h).
$$

Set $s=3/(3+12B_t)$ and $H_\Sigma=\sum_e\mathbb E|H_e|$. Condition on *all* the other links for each chosen edge separately. Since $\mathbb E(U_e\cdot H_e)\le(1-s)\mathbb E|H_e|$, the two bounds on $D_B$ give $\mathbb E D_B\ge msH_\Sigma$ and $\mathbb E D_B\ge2mk-2-mH_\Sigma$. Their convex combination with weights $1/(1+s)$ and $s/(1+s)$ is $(mk-1)/(1+2B_t)$. This argument permits dependencies between the chosen links in their conditional Wilson law. Sum over the six axis pairs and $D^4$ origins and divide by $L^4$ as in (4). Thus pricing $T$ by its positive expectation on each period costs at least volume divided by $1+B_t$ with the full exterior integrated. The displayed lower bound itself cancels as a common density if subtracted on both periods. It gives no lower bound on their difference.

A version of (5a) even holds conditional on the retained coarse products $V$. In each square omit pairs whose chosen vertical edge could lie on an aligned coarse edge. Among the internal transverse coordinates of those edges at most one is $0\bmod L$, so at most $L$ pairs need be omitted. The others are outside all retained paths. Fixing $V$ places no constraint on any such link given the remaining fine links. The same proof gives (5a) with $k-L$ in place of $k$, uniformly on the explicit Haar fibres of §2.

The same conditional density has supremum at most $C(1+h)^{3/2}$ relative to Haar. Integrate over a spherical cap of radius $(1+h)^{-1/2}$ about its maximizer to lower-bound its normalizer by $c e^h(1+h)^{-3/2}$. With the other links fixed, a fine plaquette holonomy is a Haar isometry of this one link. Hence the probability that even one *prespecified* plaquette satisfies $\|U_p-I\|\le B_0 a_f^2$ is at most $C_{B_0}(1+B_t)^{3/2}a_f^6$, by the cap volume. The smooth sector in (4) is contained in this event and its Wilson probability tends to zero in the calibrated window.

**PROVED, an upper bound at the pure fine endpoints.** For $b\ge1$,
$\langle T\rangle_b\le\langle A_f\rangle_b\le C D^4\log(2+b)/b$.
Restrict every link to a Haar ball of radius $(1+b)^{-1/2}$ about the identity. Its Haar mass is bounded below by $c(1+b)^{-3/2}$ by the spherical volume element, and telescoping four factors gives $b e_p\le C$. The resulting lower bound on $Z_D$ gives $-\log Z_D(b)\le C D^4\log(2+b)$. Since $\partial_b\langle A_f\rangle_b=-\operatorname{Var}_b(A_f)\le0$ and $Z_D(0)=1$, one has $b\langle A_f\rangle_b\le-\log Z_D(b)$. The stronger single-face exponential moment in row 1863 yields $\langle A_f\rangle_b\le 18(\log 2)D^4/b$ by Jensen, since $\mathbb E_b e^{b e_p/4}\le 2^{3/4}$. Together with (5a) this fixes the order of the positive rectangle insertion at a pure fine endpoint, uniformly in the period for fixed $L$. [Row 1863, lines 88–97](gap-weak-e2-astra62.md#L88-L97) · [Checked scope, lines 37–41](gap-weak-e2-astra62-check-opus.md#L37-L41)

## 3. A uniform price for part of the interacting Wilson integral

**PROVED.** The following cut is inside the unrestricted Wilson integral, including its exterior links. It works along both legs in §1 and on every integer physical side $n\ge1$. It prices propagation around one class of fine columns, including its effect on the pressure and both source derivatives. Related conditional-column estimates for a covariance are in row 2216's local spectral note. Its proof uses one temporal plaquette joining two successive deleted links. Here a positive expansion at fixed bare parameters also bounds the lost *log mass* on either period. [Column conditional law, lines 71–95](cmte-localspec-astra62.md#L71-L95) · [Earlier single-sheet pressure estimate, lines 58–75, 101–112](cmte-exactblock-astra62.md#L58-L112)

Write $j=K+1$, $D=n L^j$, and use time direction 0, the axis of separation of the reference tests. Select direction-1 links with $x_2,x_3=1\bmod L$, at every $x_0,x_1$. None lies on a coarse edge. Given all other links, two selected variables occur in the same plaquette only on a 01 face joining successive times on the same column. A 12 or 13 face contains at most one selected link since its transverse base coordinates differ by one. The same-color columns are therefore independent given the exterior, even with the factor $e^{-(1-t)uA_0}$ in (3). There are $D^3/L^2$ columns.

Fix $2g_1<\gamma<\sigma<1$, $g_1=11/(3\pi^2)$. The strict inequality $2g_1<1$ and the full-tail slope are used here. At late $j$, the fine plaquette coefficient $v$ satisfies $0\le v\le \gamma j\log L/2$ throughout (3) and on the fine retuning segment. The same upper bound holds on any fixed-width bare window about the common release centre at $j$. Put

$$
 \epsilon_j=\tfrac12 L^{-\gamma j},\quad h_j=L^{\lfloor\sigma j\rfloor},
 \quad d_j=\exp(-\epsilon_j h_j)
       \le\exp[-L^{(\sigma-\gamma)j}/(2L)] .                                 \tag{6}
$$

The scale $h_j$ divides all three periods and $h_j L^{-j}\to0$. [Full-tail slope, lines 40–56](sa-ym4-lean-trajectory-check-astra62.md#L40-L56) · [SU(2) slope threshold, line 112](cmte-exactblock-astra62.md#L112)

On each selected 01 face split its Wilson factor $w_p=e^{-v e_p}$ into the two positive weights $\epsilon_j$ (a cut) and $w_p-\epsilon_j$. Positivity follows from $w_p\ge L^{-\gamma j}=2\epsilon_j$. Summing these binary marks recovers the exact law. Conditional on the *whole fine field*, the marks are independent with cut probability $\epsilon_j/w_p\ge\epsilon_j$. Partition each circular column into disjoint fixed windows of $h_j$ bonds, using the same grid origin on each period. Keep histories $G$ with a cut in every window. Write $Z_D^G$ for the kept mass in any of these integrals. There are $M_D=D^4/(L^2 h_j)$ windows. Their conditional probabilities multiply, giving, uniformly in the whole field,

$$
 (1-d_j)^{M_D}\le {\mathbb P}(G\mid U)\le1,\qquad
 0\le\log Z_D-\log Z_D^G\le M_D[-\log(1-d_j)].                                \tag{7}
$$

This extensive bound holds even when the probability of at least one missed cut on a very large torus is close to one. It uses the product lower bound before integrating. On the two periods $M_{qD}=Q M_D$, so the absolute error in $\Phi$ is at most $Q M_D[-\log(1-d_j)]$. At the coarse end of (3), $v=0$ and the retention probability is the field-independent number $[1-(1-\epsilon_j)^{h_j}]^{M_D}$. Its log cancels in $\Phi$, and the normalized reference law there is unchanged.

For fixed $\ell$, the sup norms of $X_t,Y_t,\Delta X,\Delta Y$ are bounded by $C_\ell L^{4j}$ by counting the plaquettes and bounding the periodized weights. On the reference torus the total variation distance (supremum over events) between the joint marked law and its conditional law on $G$ is $\mathbb P(G^c)\le M_{\ell L^j}d_j$. For bounded $X,Y$ this changes the connected covariance by at most $6\|X\|_\infty\|Y\|_\infty\mathbb P(G^c)$, by estimating each expectation in the covariance. Consequently

$$
      |R-R^G|\le C_\ell L^{12j}d_j.                                           \tag{8}
$$

At the true fine root this compares to $r_*$. No root of a truncated model is substituted. On either predictor endpoint, or at the true fine root, (2), (7) and (8) imply, for every $A>0$,

$$
        |(\Phi-\lambda_K R)-(\Phi^G-\lambda_K R^G)|
                            \le C_A n^4 L^{-Aj}.                              \tag{9}
$$

Indeed $n^4 L^{16j}d_j$ times a fixed constant suffices at late $j$, and the stretched exponential in (6) beats every such power. All constants and the onset are independent of $n$. The same estimate thus prices the *sum* of the two legs if one computes both legs in the kept measure at the original endpoints.

**PROVED, a derivative version.** Freeze $\epsilon_j,h_j$ throughout the parameter interval. For $v$-differentiation, a selected 01 face has score zero if cut, and $e_p w_p/(w_p-\epsilon_j)$ if uncut. An unselected fine face has score $e_p$. The score convention is the derivative of the negative log weight. Averaging the marked score given $U$ recovers the original action. Conditional on $G$ the same marked score differentiates $Z^G$, including its normalization. It is bounded by twice the bare action range. The $t$-score on the first leg multiplies the fine score by $b^\#$ and subtracts $uA_0$. Thus the absolute score is bounded by $C(1+j)D^4$ on both legs. Applying the preceding total variation estimate on each of the three periods bounds the difference of their projected *integrands* by $C_A n^8 L^{-Aj}$ for every $A$. For the pressure, one multiplies the score bound by $2 M_D d_j$ on its own period. For the reference, expand the third cumulant into products of expectations. Each difference costs at most a constant times $\|X_t\|_\infty\|Y_t\|_\infty\|\mathrm{score}\|_\infty M_{\ell L^j}d_j$. The moving-test covariances have the same bound with the score factor omitted. Finally use (2). The sharper $n^4$ in (9) suffices for endpoint carry.

**PROVED, what was removed.** Given the exterior links and the marks in $G$, the selected links have product laws on open segments of time length at most $2h_j$. On a cut face the weight is constant in the two links, and all remaining factors couple only neighbours on a single segment or act at one site. The coarse terms involve only the exterior. The two reference supports are separated in circular time by a fixed positive physical distance on $\ell\ge8$. This follows from the compact bump in §1 and its translation by three. For late $j$, even after allowing a bond at each end, no segment meets both source supports. A source may still *read* a cut face and both segments on its two sides. Including both endpoints leaves the two sets of segments disjoint. Hence

$$
  \operatorname{Cov}(X_t,Y_t\mid \xi,G)=0,\qquad
  R^G=\operatorname{Cov}_{G}(\mathbb E_G[X_t\mid\xi],
                               \mathbb E_G[Y_t\mid\xi]),                       \tag{10}
$$

where $\xi$ comprises the exterior and the marks. The marked score at fixed $\xi$ is additive over segments plus an exterior number. Its conditional third cumulant with the two sources vanishes for the same reason. In the full third cumulant the covariance of a conditional source-score covariance with the *other* conditional source mean survives, in both orders, as does the third cumulant of the three conditional means. This follows by expanding the centered product about conditional means. It is essential to retain those terms. Equation (7) prices the discarded long uncut runs for this choice of variables. Winding through the exterior, and propagation between segments after the marks and exterior are integrated, can still contribute to the pressure.

**PROVED, including paths that turn.** One can strengthen $G$ and still get (9). Split *every* fine plaquette with the same $\epsilon_j$. Call a run a sequence of distinct faces in a single coordinate plane obtained by repeated unit translations in one fixed in-plane direction. Consider paths of $h_j$ distinct plaquettes formed from successive runs, with consecutive runs sharing an edge at the junction (their end faces share that edge). From a fixed first face the number of such paths with at most $m$ junctions is at most $(C h_j)^{m+1}$ for an absolute $C$. Encode the run lengths, the initial direction and the choice of neighbouring face and new direction at each junction. Each direction and neighbour has boundedly many choices, and each run length has at most $h_j$ choices. Enlarging $C$ sums the shorter encodings. Choose $m_j+1=\lfloor\epsilon_jh_j/[4\log(C h_j)]\rfloor$, positive at late $j$ and tending to infinity. Require at least one cut on *each* such path with at most $m_j$ junctions, on the actual periodic lattice. This includes the earlier straight windows. The number of tests is at most $6D^4 e^{\epsilon_jh_j/4}$. Each fails with conditional probability at most $d_j$ because its faces are distinct.

The events that a path contains a cut are increasing functions of independent Bernoulli marks given $U$, even when paths overlap. Their intersection probability is at least the product of their probabilities. For completeness, positive covariance of two increasing functions follows by induction in the number of marks. Condition on the last mark, apply induction, and note that the two conditional means are increasing functions of one Bernoulli variable, whose covariance is nonnegative. Iterating with the intersection indicators proves the product bound. Therefore the additional restriction, denoted $G_{\rm path}$ including the straight tests, satisfies

$$
  -\log\mathbb P(G_{\rm path}\mid U)
       \le 6D^4 e^{\epsilon_jh_j/4}[-\log(1-d_j)]
       \le 12D^4 e^{-3\epsilon_jh_j/4}                                        \tag{11}
$$

eventually. This prices the contribution of *all discarded marked histories to the logarithm with the full exterior present*. The argument allows arbitrary other active plaquettes. The reference error and derivative estimates follow as in (8)–(9) by the union bound over tests on the respective period, with $e^{-3\epsilon_j h_j/4}$ in place of $d_j$. At $v=0$ the mark-only retention probability is independent of the field. For overlapping path tests its two-period log may have a finite-size part, which (11) prices at both endpoints. A winding path of distinct uncut faces can survive this test only if each stretch of $h_j$ faces fails the specified low-turn description. Networks that change direction often, or pass through transverse links in the retained integral, still occur. The statement is about this positive expansion of the Wilson weight, with no identification of a marked history with a gauge-field topological sector.

## 4. Eliminating a common scalar without an inverse derivative

**PROVED, the linear test.** Write $m_t(T)=-\mathcal D\langle T\rangle_t$, $s_t(T)=-\kappa_{\ell/a_f,t}(X_t,Y_t,T)$, and $m_c(z)=\partial_z\Phi_K(z;n)$, $s_c(z)=\partial_z R_K(z)$. The projected marginal term has the exact test

$$
 {\cal J}_t(A_0)=
   \frac{\int_{z_+}^{z_-} [m_t(A_0)s_c(z)-s_t(A_0)m_c(z)]\,dz}{r_--r_+}.              \tag{12}
$$

This follows by integrating the coarse scores and using (2). On the retuning leg the same identity uses the fine $A_f,X_f,Y_f$. Thus collinearity with the coarse *integrated* response vector would remove the common action contribution. Equation (12) specifies the signed determinant to bound when collinearity is approximate. Nonlinearity along a pure one-parameter Wilson family can already make this determinant nonzero pointwise. The endpoint argument below removes even a nonlinear scalar reparametrization.

**PROVED, the bracket at the largest roots.** Write $b_i(r)$ for the last inverse-coupling root of level $r$ at cutoff $i$. Let $r$ be interior to a fixed compact interval of admitted positive levels. Prespecify an increasing comparison of bare coordinates $s=\psi_K(b)$ on the two relevant windows, covering the coarse roots used below. The simple choice $\psi_K(b)=b-d$ is defined on a translated bare window. An improved action coefficient needs its own definition and order proof. Put $b_1=b_{K+1}(r)$, and take $\eta>0$ with $r\pm\eta$ admitted. It suffices to establish both reference comparisons in (13).

$$
 R_K(\psi_K(b_1))\ge r-\eta,\qquad
 R_{K+1}\big(\psi_K^{-1}(b_K(r+\eta))\big)\ge r.                              \tag{13}
$$

Use a strictly increasing map with inverse at the stated point. To prove the upper bound below, recall that $R_K$ is strictly below $r-\eta$ to the right of its last root at that level, by continuity and its cold limit. For the lower bound, the second point has a fine root of level $r$ at it or to its right, again by the cold limit. Greatest-root selection and order preservation now give

$$
 b_K(r+\eta)\ \le\ \psi_K(b_1)\ \le\ b_K(r-\eta).                             \tag{14}
$$

Neither a monotone response nor a lower bound on its derivative was used. If the reference responses match under $\psi_K$ at the two test points with $\eta=0$, the same argument gives equality with $b_K(r)$, including at a multiple root. A uniform reference comparison of accuracy $\eta$ in the relevant window is sufficient for (13), but comparison just at a trial root can miss the second inequality.

Let $E_{K,P}(b;n)=\Phi_{K+1}(b;n)-\Phi_K(\psi_K(b);n)$ at a *matched scalar*, and set $J_K(r,\eta)=[b_K(r+\eta),b_K(r-\eta)]$. With (13),

$$
 \begin{split}
 \Phi_{K+1}(b_1;n)-\Phi_K(b_K(r);n)
  \ \le\ &E_{K,P}(b_1;n)\\
   &+\sup_{z\in J_K(r,\eta)}[\Phi_K(z;n)-\Phi_K(b_K(r);n)].                  \tag{15}
 \end{split}
$$

The absolute version uses the absolute matched error and the oscillation on $J_K(r,\eta)$. For an exact reparametrization in both observables up to a common vacuum density, the right side with $\eta=0$ vanishes. This cancels a possibly order-one change of the marginal coupling *to all orders* in that special case. For Wilson, (13) and the matched pressure error need estimates from the same block.


**PROVED, a check on what is gained by matching.** On the set of selected fine roots one can even define $\psi_K(b_{K+1}(r))=b_K(r)$ for all $r\in I$. This is well defined and strictly increasing on that set because both largest-root maps are strictly decreasing in $r$. It uses reference data alone and makes (14) exact there. At these same points (16) then equals the desired adjacent pressure change by definition. A saving still has to come from the Wilson insertion. The estimate (11) supplies one such saving for a specified part of the interaction.

**PROVED, the source and pressure tests for that block.** Write $N=nL^K$. At a fine $b$ integrate the straight-product fibre of §2 at fixed coarse field $V$. Express its strictly positive unnormalized density as

$$
 D_{N,b}(V)=\exp[c_K(b)N^4-\psi_K(b) A_N(V)-W_N(V)] .
$$

Use the same scalar functions $c_K,\psi_K$ on all periods, fixed independently of the desired adjacent difference. One may set $c_K=0$. This equation defines the remaining interaction $W_N$, without a smallness assertion. On each coarse period let $\mu_t$ be its normalized Wilson law at $\psi_K(b)$, tilted by $e^{-t W}$. The matched pressure error is exactly

$$
                     E_{K,P}(b;n)=-\int_0^1\mathcal D\langle W\rangle_t\,dt .   \tag{16}
$$

Indeed the coarse-site density $c_K(b)$ cancels and the log of the remaining mass ratio is the integral of its logarithmic derivative. On the reference fibre define $x=\mathbb E_b[X_f\mid V]$, $y=\mathbb E_b[Y_f\mid V]$, $c_{xy}=\operatorname{Cov}_b(X_f,Y_f\mid V)$. On the coarse reference period $\ell L^K$ this gives

$$
\begin{split}
 R_{K+1}(b)-R_K(\psi_K(b))
  ={}&-\int_0^1\kappa_t(X_0,Y_0,W)\,dt+\langle c_{xy}\rangle_1\\
    &+\operatorname{Cov}_1(x-X_0,Y_0)+\operatorname{Cov}_1(X_0,y-Y_0)
                     +\operatorname{Cov}_1(x-X_0,y-Y_0).                     \tag{17}
\end{split}
$$

The tilted law at 1 is precisely the blocked fine law. Conditional covariance plus the covariance of conditional means gives the fine response. Add and subtract $\operatorname{Cov}_1(X_0,Y_0)$, expand bilinearly, and integrate its tilt derivative. In (10) the conditioning retained all exterior links and the marks. This conditional independence does not set $c_{xy}$ in (17) to zero after conditioning on coarse products alone. Equations (16) and (17) expose the exact period transfer that the scalar flow by itself does not supply.

**PROVED, uniformity at fixed $V$.** Bounds (7) and (11) were obtained for every $U$, so the same bounds hold after integrating the fine links on *any* straight-product fibre. In particular $0\le W_N^G(V)-W_N(V)\le M_{LN}[-\log(1-d_j)]$ for (7), using the same vacuum and coupling conventions. For (11) the upper bound is $12(LN)^4 e^{-3\epsilon_j h_j/4}$. The reference estimates for $x,y,c_{xy}$ hold in sup norm over $V$ by the same bounded-test argument, now using the conditional missing probability. Thus the deletion controls an actual part of the blocked interaction and its source data before integrating the exterior. The remaining differences in (16)–(17) involve that exterior law at its own period.

## 5. How accurately the reference level must be transported

**PROVED, an averaged bound using Wilson pressure variation.** Take compact level intervals $I\Subset I^+$ inside the release range and $0<\eta<\operatorname{dist}(I,\partial I^+)$. The coarse last roots of $I^+$ lie in a bare interval $J$ of bounded length centred at the prescribed release table value, uniformly in $K$. Put $N=n L^K$. At each $r\in I$ write $\Omega_{K,n}(r,\eta)$ for the oscillation of $b\mapsto\Phi_K(b;n)$ on $J_K(r,\eta)$ of (15). Then

$$
 \int_I\Omega_{K,n}(r,\eta)\,dr
     \le 2\eta\int_J|\partial_b\Phi_K(b;n)|\,db
     \le C_I\eta\,N^{7/2}\sqrt{w_K v_K},                                    \tag{18}
$$

where $w_K=(1+K)^{-3/16}[\log(2+K)]^{9/8}$ and $v_K=(1+K)^{-1}$. Constants may depend on the fixed release data and $q,I^+$. The estimate is uniform for $n\ge1$ and all sufficiently late $K$.

For the first inequality, $r\mapsto b_K(r)$ is strictly decreasing by the cold-limit crossing argument in §1. For each $b$, the set of $r$ for which $b\in J_K(r,\eta)$ has length at most $2\eta$. Two such $r$'s more than $2\eta$ apart have disjoint ordered brackets. Integrating $\int_{J_K(r,\eta)}|\Phi_K'|$ in the other order proves the result, including jumps of the last-root map.

For the second inequality use $J+[0,1]$, still at $b\asymp K$. The single-cutoff Wilson pressure excess bound gives $0\le\Phi_K\le C_Q w_K N^3$ there, because the size condition $N\ge2(\lfloor b^{1/4}\rfloor+1)^2$ holds uniformly. This bound also gives $|\lambda_K(n)|\le C_{I,q}w_K N^3/(r_+-r_-)$ in (2), taking a compact level interval containing its endpoints. For $F_D=\log Z_D$, $F_D''=\operatorname{Var}(A_D)\ge0$ and $-F_D'=\langle A_D\rangle$. Integrating both nonnegative variances and using the single-face moment bound of §2 at the left endpoint gives $\int_{J+[0,1]}|\Phi_K''|\le C_Q N^4 v_K$. Taylor's formula on $[b,b+h]$, integrated over $J$, now gives

$$
  \int_J|\Phi_K'|
   \le 2|J|\sup_{J+[0,1]}|\Phi_K|/h
                   +(h/2)\int_{J+[0,1]}|\Phi_K''| .
$$

Use $h=\sqrt{w_K/(Nv_K)}\le1$ eventually, uniformly in $n$. This half power of $N$ beyond the bare $N^4$ Lipschitz price uses both the surface size of the pressure and the positivity of the *individual* action variances. [Single-cutoff pressure bound and size threshold, row 2065, lines 498–516](gap-uvrate-astra62.md#L498-L516) · [Underlying surface estimate, row 1153, (16)](gap-solve6-astra62.md#L256-L276)

For example, reference transport of accuracy $O(L^{-\zeta K})$ in (13) costs $O(n^{7/2}L^{-(\zeta-7/2)K}\sqrt{w_Kv_K})$ in level integral. Even the suggested source accuracy $O(L^{-2K})$ leaves a growing upper bound by this argument. For shrinking physical boxes the same proof does give a smaller-side test. If $L^{\theta_0K}\le N\le L^{\theta_1K}$, $0<\theta_0\le\theta_1<4/7$, both the size threshold and $h\le1$ hold, and that $O(L^{-2K})$ accuracy would cost $O(L^{-(2-7\theta_1/2)K}\sqrt{w_Kv_K})$ in level integral. These physical sides $N/L^K$ do not include a frozen positive even side. Equation (18) is an integral over reference levels. It assigns no small error at a prescribed level. For a bound uniform in all integer sides at almost every level, fix $\nu>0$, multiply the estimates by $n^{-9/2-\nu}$, and sum over $n$. Markov's inequality and summation of $L^{-\delta K}$ give, for each $\delta>0$, the common eventual bound $n^{9/2+\nu}L^{-(\zeta-7/2-\delta)K}$ outside a null set of fixed levels. This conclusion concerns the oscillation term in (15) alone.

**PROVED, application with actual rerooting of (7) or (11).** There is a partial two-observable comparison at exact calibrations within a single cutoff. Keep $I,I^+$ as above and use the original fine law at $j$, or its law conditional on $G$ (also valid for $G_{\rm path}$). On its bounded-width bare window $J$, let $\eta_j>0$ majorize the right side of (8), using $e^{-3\epsilon_j h_j/4}$ for the path test. This is uniform on $J$ and smaller than every power of $L^{-j}$. On this window use the *same* $\epsilon_j$, independently of the root. The kept response is continuous there because it is a finite sum of integrals of positive continuous weights with a positive denominator. For $r\in I$ the kept response exceeds $r$ at $b_j(r+2\eta_j)$ and is below $r$ at $b_j(r-2\eta_j)$ and everywhere further to its right in $J$. Thus its greatest root **in $J$** exists and obeys

$$
 |\widehat b_j(r)-b_j(r)|\le b_j(r-2\eta_j)-b_j(r+2\eta_j).                    \tag{19}
$$

There is no assumption about a continuation of the auxiliary model outside $J$. All bounds (7)–(11) at the original prescribed roots hold without rerooting.

The integral over $I$ of the right side of (19) is at most $4|J|\eta_j$ by the same ordered-bracket argument. For every integer $A>0$ the measures of the sets where it exceeds $L^{-Aj}$ consequently have finite sum in $j$. The measure of their tail union tends to zero. Intersect the resulting full-measure sets over $A$. For almost every *fixed* reference level, the two roots then differ by less than every prescribed power eventually. By (1), $|\partial_b\Phi_j|\le12Q(nL^j)^4$, so (7) or (11) and (19) give

$$
 |\Phi_j^G(\widehat b_j(r);n)-\Phi_j(b_j(r);n)|
                       \le C_A(r)n^4L^{-Aj}\qquad(n\ge1) .                   \tag{20}
$$

Take a higher power in (19) before applying the derivative bound. The onset may depend on $r,A$ and is independent of $n$. For such a level the difference of two accumulated tails, from $K_*$ through $J-1$ at a common $n$, is bounded by $C_A(r)n^4(L^{-A K_*}+L^{-A J})$ by telescoping (20) at the endpoints. This transfers a kept-model upper tail with slack for this expense on the same witness cutoffs. For the given $g_0$, (19) itself is the available rerooting test. The cost (9) at its *original* roots is unconditional. No passing cutoffs for the required full pressure have been identified by this level argument. [Earlier last-root level integral, row 1461, lines 125–140](gap-crux-direction-astra62.md#L125-L140)

## 6. The price at a frozen side

**CITED.** On the actual roots the present unconditional whole-defect estimate on the required tori is

$$
 |\Phi_{K+1}(b_{K+1};n)-\Phi_K(b_K;n)|
            \le C_Q n^3 L^{3K}(1+K)^{-3/16}[\log(2+K)]^{9/8}.                \tag{21}
$$

This follows by applying the single-cutoff excess bound used in (18) at $N=nL^K,LN$ and bounding the absolute difference of two nonnegative numbers by their maximum. The earlier $p=4,\alpha=2$ bound on the whole increment requires $m\ge h^5\max_{i=K,K+1} w(b_i)$, with $m=nL^{k_T}$, $h=L^{K-k_T}$ and $w(b)=b^{-3/16}[\log(2+b)]^2$. Thus $n$ must be at least $L^{5K-6k_T}\max_i w(b_i)$, which grows with $K$. Row 2220's boundary-density constant cancels exactly, and its stated pin/deletion discrepancy costs at most $7Q(1+L^{-32})m^4 h^{-32}$ on its specified range. Those estimates concern different decompositions. Equation (9) prices a further identified part of the unrestricted Wilson integral, with the original roots, without adding overlapping payments. [Row 2065, lines 440–457, 481–538](gap-uvrate-astra62.md#L440-L538) · [Row 2220, lines 114–144](cmte-carry-opus.md#L114-L144)

**PROVED, the signed budget.** Write $\phi_K(n)=\Phi_K(b_K;n)$, $\Delta_K(n)=\phi_{K+1}(n)-\phi_K(n)$. Fix the release witnesses, any side family, $L,q,\tau$, the error constants and their common onsets before the first success. Suppose an exit at $K_*$ gives the even physical side $n_*$ with $\phi_{K_*}(n_*)\le\tau/2$. Price every intervening integer cutoff for that *same* side. A one-sided bound $\Delta_K(n)\le C n^p(1+K)^sL^{-\alpha K}$, $\alpha>0,\ s\ge0,\ p\ge0$, gives for every later partial sum

$$
 \sum_{K=K_*}^{J-1}\Delta_K(n_*)\le
 C n_*^p(1+K_*)^s L^{-\alpha K_*}
                   \sum_{t\ge0}(1+t)^s L^{-\alpha t}.                       \tag{22}
$$

If the reference lattice side grows as $L^{(\lambda+o(1))K_*}$, with $\lambda\ge1$, then rounding gives $n_*\le 2+C_\varepsilon L^{(\lambda-1+\varepsilon)K_*}$. Choose $\varepsilon>0$ with $p(\lambda-1+\varepsilon)<\alpha$. Estimate (22) then fits $\tau/2=(q-1)/162$ at sufficiently late successes. Row 2082 takes $n_{*,j}=2\lceil C_{\rm exit}B_j/(2L^{K_j})\rceil$ and freezes it at one success after all common onsets. Its conditional band gives $\lambda=3/(2+3\eta_0)$, so $p=4,\alpha=2$ has strict margin for $\eta_0>0$. The rounded side can be even without being a multiple of four. [Rounded exit, witnesses and tail, row 2082, lines 77–102](gap-p4-band-carbon-check-astra62.md#L77-L102)

A weaker sufficient condition is that on infinitely many indices $j$ of the **same release witness subsequence**, the signed partial sum to $J=K_j$ is at most $\tau-\phi_{K_*}(n_*)$. The telescope gives $\phi_{K_j}(n_*)\le\tau$ there. A liminf strictly below that allowance suffices. At equality, all finite sums could approach the allowance from above. With the stated Inputs and admissibility, CUB then yields the mass gap at $\mathrm{gapRate}(2qn_*)$ and unique vacuum for the specified centred field. No inference about a different continuum witness is needed. [CUB predicate and theorem, lines 169–178, 204–211](../ym4d-term/GapChain/CubicSeed.lean#L169-L211)

Equations (9) and (11) can fit any prescribed positive fraction of the half-budget at sufficiently late exits. Take $p=4$ and fix $A>4(\lambda-1)$ before choosing the exit. For example allocate $\tau/4$ to this error and $\tau/4$ to the kept pressure. The bound in (21) on the remaining problem supplies no finite tail allowance. The pointwise $a_f^2$ in (4) and the reference-level integral (18) do not change that conclusion for a fixed $g_0$.

### First estimate still needed

**GUESSED, open on the Wilson family.** Here is the remaining signed quantity with both calibrations already imposed. Work in the kept marked laws of §3. Write ${\cal J}^G_{t}$ for (3)'s functional using their normalized expectations and cumulants, and $S_t^G$ for the sum of the two moving-test covariances in (3), in those same laws. Write $A^{\rm mark}_{f,v}$ for the fine score at fine plaquette coefficient $v$ from §3. The retuning-leg functional ${\cal J}^G_b$ uses $X_f,Y_f$. With all signs kept, the residual is

$$
\begin{split}
 {\cal E}_K^G(n)={}&\int_0^1\!\big\{d\,{\cal J}^G_t(A_0)
       +b^\# {\cal J}^G_t(A^{\rm mark}_{f,tb^\#}-A_0)
       -\lambda_K(n)S_t^G\big\}\,dt\\
 &+\int_{b^\#}^{b_{K+1}}{\cal J}^G_b(A^{\rm mark}_{f,b})\,db .                \tag{23}
\end{split}
$$

**PROVED.** Integrating the kept scores gives the difference of the two kept $\Phi-\lambda_K R$ values at the original roots. The unrestricted reference difference is zero. Equations (7)–(11) give $|\Delta_K(n)-{\cal E}_K^G(n)|\le C_A n^4 L^{-AK}$ for every $A>0$, also for $G_{\rm path}$. No derivative of a cutoff-dependent restriction has been discarded. The coarse action term in (23) can be tested by the signed determinant (12) using the kept laws in its first column. To pay the rest, a bound on the **signed sum** ${\cal E}_K^G(n)\le C n^p L^{-\alpha K}$ with the strict margin, or the partial-sum allowance in §6 including its endpoint error, would suffice. Bounding these integrands individually is stronger.

**ARGUED from (5a).** Already the unsubtracted quantity $b^\#\langle T\rangle_t$ on the small period is bounded *below* by a constant times $D^4$ throughout (3) at late $K$, since $u,b^\#\asymp K$. Relative to that term alone, a total bound $n^p L^{-\alpha K}$ requires a signed cancellation of order $n^{p-4}L^{-(4+\alpha)K}$ or better. The target $p=4,\alpha=2$ costs six powers in this comparison. Subtracting a rigorously common local density first could pay much of that price. The positive rectangle identity gives its bare origin, and (11) treats some winding, but neither identifies a common density for the expectations over the surviving exterior. The alternative is to control the matched pressure (16) and the actual reference tests (13), (17), with a sufficiently small coarse pressure oscillation in (15).

## No-Go Discipline Gate

**CHECKED by the author.** This is a partial estimate. The following checks limit the conclusion about the attempted cancellation.

| Check | Finding |
|---|---|
| N1. Routes tried | At every late cutoff and integral side, the secant removes a specified coarse marginal displacement. The order argument removes an exact common scalar reparametrization. In the Wilson block the unsigned one-period dispersion costs (5a), while the probability of the discarded marked paths costs (11). The signed exterior estimate is open. |
| N2. Dependencies | (13) and an upper bound on (16) with control of the coarse oscillation imply (15). Equations (3) and (23) allow cancellations between these effects. No independence of missing estimates is claimed. |
| N3. Assumptions | The bracket and slope use the same release table and positive reference levels. The $a_f^2$ proof uses uniform smoothness. The cut proof uses $2g_1<1$. The almost-every-level result has a level-dependent onset. The exit and band assumptions enter only the downstream implication. |
| N4. Earlier residuals | Row 2220, lines 114–144, has the same unrestricted adjacent pressure target and prices different deleted histories. Row 2216, lines 71–95 and 127–147, conditions on selected links for a source covariance. Its result has no two-pressure-period estimate. |
| N5. Resolutions | The single-link integral proves a lower bound per tiled square and hence in one-period expectation. The path bound is for an explicit positive expansion on an entire torus. Neither proves a sign for the adjacent difference. |
| N6. Partial closure | (9) holds at all original prescribed roots. Equation (20) also allows a separately recalibrated kept law for almost every level. An exact scalar shift consumes zero calibration budget under (13) with zero error. |
| N7. Strongest remaining route | After blocking, transport a common coefficient by a reference-independent local action calculation. Bound (16) by a signed difference of expectations of the surviving interaction and bound the conditional insertions in (17) on the reference period. It is possible for (23) to be small even when both of its legs are large. |
| N8. Prior comparisons | Row 2065, lines 170–207, distinguishes estimates with common formation maps, local nonwrapping terms and unmatched histories. The present cuts do not construct such maps for the exterior. Row 2082, lines 91–102, needs only the signed upper budget on the eventual frozen side in the argument of §6. |

### Repository sources

**CITED.** The paths and line numbers below are relative to the pinned checkout. The public release definition is linked in §1.

| Record | Repository-relative path | Lines |
|---|---|---|
| Assignment | `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md` | 2316 |
| 1453 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/sa-ym4-lean-trajectory-check-astra62.md` | 24–28, 40–56 |
| 1461 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-direction-astra62.md` | 65–90, 125–140 |
| 2061 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-scalelock-astra62.md` | 14–47, 65–80 |
| 1863 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-weak-e2-astra62.md` | 88–97 |
| Check of 1863 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-weak-e2-astra62-check-opus.md` | 37–41 |
| 1153 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve6-astra62.md` | 256–265 |
| 2065 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-uvrate-astra62.md` | 170–207, 311–325, 440–457, 481–538 |
| 2216 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-localspec-astra62.md` | 71–95, 127–147 |
| 2217 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-exactblock-astra62.md` | 58–75, 101–112 |
| 2220 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-carry-opus.md` | 114–144 |
| 2082 | `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon-check-astra62.md` | 77–102 |
| CUB | `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-term/GapChain/CubicSeed.lean` | 169–178, 204–211 |

**Verification.** PROVED statements are analytic hand proofs by the author, with imported results marked CITED. The normalization and the signs in (1) and (3) were also checked by differentiating the log with two independent sources. At product Haar the expectation of each unit and each $L$-square energy is one, since one boundary link is independent Haar and occurs once. Thus $\langle T\rangle=6D^4(1-L^{-4})$ there, consistent with (4) and (5a). There was no second reviewer. No numerical test, finite enumeration or external kernel result is used as a new proof step. The requested remote free-memory preflight returned “Operation not permitted” before a memory reading. No Lean job ran or produced axiom output.

RESULT: PROVED the exact two-observable blocking and retuning identities, elimination of an exactly shared marginal coordinate at the largest roots, an extensive Wilson lower bound for the unsigned rectangle insertion, and a uniform $C_A n^4L^{-AK}$ price for the discarded column and low-turn path histories for every $A>0$. The full fixed-side carry and an infinite passing set for the specified witnesses remain unproved. The first unproved step is a signed bound on the surviving projected Wilson response (23), or estimates (13), (15)–(17) at a common matched scalar strong enough to place its tail within the remaining share of $\tau/2$.

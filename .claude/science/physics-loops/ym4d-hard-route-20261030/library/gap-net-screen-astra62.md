# Repo search

FINISH row 2064. Pinned checkout `51413d238`. GUIDE research text by Codex. PROVED marks a hand proof in the stated model. This note grants no status.

The row-specific prior screen is absent. The registry assigns the full ultraviolet running to other rows. I found no owner for the conditional slab step.

The five search refs were `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Markdown and TeX searches covered the whole repository. Terms included “projected current variance”, “moving Coulomb frame”, “net logarithmic response”, conditional SF determinant, spectator momentum shell, and Dirichlet-to-Neumann stiffness. The narrow statement and method searches returned no matches. The broader Schrödinger-functional search returned the SF notes below and unrelated matches. The item in `briefs/items/gap-net-screen-astra62.item` contains no separate list of repo hits.

- **CITED.** Lüscher, Narayanan, Weisz and Wolff define their coupling by differentiating the full effective action on a finite slab. Their Theorem 1 gives the Abelian minimizer up to gauge in its stated angle and size range. Row 714, `library/prior/gap-fullread-1.md` §8, records the scope. The main-branch hit `research/mass-gap/library/prior/gap-seed-lit.md` lines 59 and 113 records Sint and Vilaseca’s SU(2) and SU(3) step-scaling analysis with one-loop cutoff improvement. Row 720, `library/gap-phys-seed.md` Q6, records the boundary-to-boundary transfer matrix element and leaves the exit to a periodic seed open. These sources give no price for releasing interface data.
- **CITED.** Row 1011, `library/gap-pinned-cell-gauge-max.md` §§3.2 and 4.5, gives the extension-independent Hessian and the exact thin-sheet model. Row 1009, `library/prior/gap-o4-pinned-cell-read-opus.md` §3.7 reading, gives the O(4) gain. Row 2060, `library/gap-engine-screen-astra62.md`, computes the projected score and fixes the units and the two-face Cartan move. Row 2047, `library/gap-crux-sketch-neon.md` §4.3, computes the full charged heat trace. Its quadratic factor is $2-1/6$ in four dimensions. Row 2060 gives $2/11$ and $8/11$ for the middle-half score test, and $12/11$ for the moving-frame test on three quarters of the slab.
- **CITED.** The November 8 digest, `library/prior/repo-search-2026-11-08.md` §2, identifies the retained free covariance in `research/ym4d/library/tp1.md` on `pr/10141`. That note assumes a retained free covariance estimate through the terminal scale. The outline gives the free nested-slice projection at `YM4_sketch_500.tex` lines 26020–26036 (index chunk 24). Neither statement differentiates a constrained determinant. Ethan Sussman and Levent Alpoge, with Claude and Codex, in the supplied source snapshot `31a47c543775`, distinguish the actual lattice coefficient and its bounded cumulative error from a continuum coefficient in `YM4_sketch_500.tex` lines 20338–20369 (index chunk 19, RF10). Their `theorem_0_complete_account_raw_I.tex` lines 3882–3930 cites Tadeusz Bałaban, CMP 109, (1.22) and Theorem 3, and CMP 116, (2.41), for that running law. The registry entries C-one-loop, H-OL and OL-TRANSFER own that matching problem. The scope of Bałaban's regular-background results is recorded in `library/lit-balaban.md`. The present calculation concerns a different conditional integral.
- **CITED.** Row 2048, `library/gap-crux-skeleton-combined.md` §§0a, 3.8, 4.5–4.6 and 7, fixes the threshold. Correction C15 charges every step loss. C12 fixes the seed tolerance with a strict carry margin and the admissible side before refinement.

## The dressed class

The criterion fixed before the calculation was a net fraction greater than $2/3$, including all step costs, independent of the lift and any test window.

Take a stack of time slabs. On each interface retain tangential boundary data for long wavelengths in the directions perpendicular to the electric plane. Integrate the other interface data as well as all interior fields. Repeat at larger slab spacing with a proportionally narrower pass band. Whole released momentum sectors give a determinant per unit volume. The retained sectors have their own slab determinant. Both enter the Hessian of the marginal at the homogeneous classical trace.

## One step and what is held fixed

**PROVED below.** In four dimensions this class keeps the full one-loop rate in the bulk. The low-momentum interface contribution cancels between consecutive scales. The gain per unit log length is $11c_H/(24\pi^2)$, with margin $g_1/3$. A finite stack with ordinary pinned outer ends has a separately bounded end correction.

Use time $t$, one spatial coordinate $s$, and $m=d-2$ transverse coordinates $y$. Take flat spatial volume density. Use the real Lie algebra with the Wilson inner product. Fix a unit Cartan element $H$ and put $c_H=\operatorname{tr}((\operatorname{ad}H)^*\operatorname{ad}H)$. The background has one component $B_s=E(t-t_0)H$. The two faces of a slab of height $h$, measured from its centre, move by $-EhH/2$ and $+EhH/2$. Its only curvature is $F_{ts}=EH$. The classical normalization for the derivative in $E$ is space-time volume. On the lattice each electric plaquette has angle $a^2 EH$. The electric plaquette force is the same at every internal slice, so its two time contributions to a spatial link cancel. For a temporal link the two spatial neighbours give opposite contributions in the same Cartan direction. The other plaquettes are flat. Thus the background is critical at every internal link, including a released slice. Each interval of the stack has the same curl. Changing $t_0$ shifts the spatial momentum $k$ along $s$ in each charge sector. Its integral over the line, or over a full lattice Brillouin period, is invariant. Infinite spatial density is important here.

Use a finite height $T$ first, divisible by $Lh$, with integer $L\ge2$. Fix the outer tangential traces. In the transverse Fourier variables $p$ choose one bounded star-shaped set $D$ about zero, invariant under $p\mapsto-p$, with piecewise smooth radial function bounded above and bounded away from zero. Use $D_h=h^{-1}D$ at every scale. On each internal plane $t=jh$ keep the tangential connection in the modes $p\in D_h$. Keep its full dependence on $s$. For $p\notin D_h$ the plane transmits all modes. Temporal links, on both sides of every plane, are integrated. No norm or supremum is taken over an interface. Read the marginal density at the classical trace. The definition also gives a kernel on all retained Gaussian boundary fields. The bulk readout is the limit per unit volume through stacks of $M$ parent slabs, $T=M Lh$. Use spatial density before this limit. At lattice spacing $a$, take the Gaussian coefficient first and then $a/h\to0$ at each fixed stack. Remove the common transverse-constant fluctuation sector in the finite spatial regulator, keeping its prescribed classical background. The momentum densities below are integrable at zero.

For the disk use the spectrum of the transverse difference energy of the active $s$-links. At fixed $s,t$, join transverse neighbours if their $(j,s)$ plaquette couples the $s$-links. A coupled pinned endpoint has zero fluctuation. A plaquette of zero strength contributes no edge. Pass this scalar spatial filter to every free tangential polarization on the face. On the homogeneous lattice its frequency is $|\hat p|$, where $\hat p_j=2a^{-1}\sin(ap_j/2)$. Keep $|\hat p|\le A/h$. For the angular comparison on periodic transverse directions one can use $\hat p\in D_h$. These sets are nested at fixed mesh, lie within $|p|\le (\pi/2)\sup_D|p|/h$, and converge off the boundary to the stated continuum filter. This convention fixes how to use the same disk on a box where face pins remove degrees of freedom.

1. On a time face use a colour frame fixed through the transverse links. At the flat transverse connection its Coulomb equation has derivative $-\Delta_y$ on the nonconstant modes. Its eigenvalue at nonzero $p$ is $|p|^2$, or $\sum_j4a^{-2}\sin^2(ap_j/2)$ on the lattice. This derivative is independent of $B_s$. It gives a local slice and a background-independent orbit factor at the saddle. Fix the residual transverse constant frame separately. Equivalently, prescribe tangential representatives at retained modes and divide by gauge transformations that vanish on those faces. On the periodic transverse slices at nonzero $p$ the linear parametrization is $(v_y^\perp,v_s,\xi)\mapsto(v_y^\perp+D_y\xi,v_s+D_s\xi)$. Eliminating the $D_s\xi$ entry in the last tangential row gives the volume factor $\det(D_y^*D_y)^{1/2}$, independent of $B_s$. Use Haar tangent volume in a left frame and orthonormal Fourier coordinates. For a group-valued mean one can take the transverse mean $b$ defined by $\sum_y\log(b^{-1}U_s(y))=0$ and use the Fourier coefficients of these left logs for the other modes. At a homogeneous face the derivative in $b$ is minus the number of sites. Left translation makes the split and its volume factor identical at all $B_s$. The implicit function theorem applies there. Since the saddle is stationary across each internal interface, curvature of this chart multiplies zero first variation in the full constrained Hessian.
2. A parent keeps a subset of the child planes, and on each surviving plane keeps a subset of its modes. Integrate all deleted data with the same inherited volume. At finite regulator this is iterated integration of one density. For fixed nonzero $p$, the quadratic form and its gauge factor split by $p$, since every background coefficient is independent of $y$. In a sector with a retained trace, cutting the local action at that plane leaves the two slab kernels. A sector with no trace at that plane goes straight through it. Thus the procedure can be repeated for every positive integer power of $L$. A newly transparent sector must be sewn through every former cut.
3. For an interior chart with action $S_E$ and volume factor $J_E$, set $V_E=S_E-\log J_E$. Differentiation gives $F''=\mathbb E V''-\operatorname{Var}V'$. A change of integration variables fixing the boundary observation preserves that integral for every $E$. At Gaussian order this is also the identity $\det(C^*AC)=|\det C|^2\det A$, with the factor $|\det C|$ in the volume. The interior can use row 2060's moving Coulomb lift and its line rotation. Its Hessian agrees with that of any other interior extension. Equation (1) below uses no test current or time window.

The object carried to the next step includes the full boundary quadratic form. In physical transverse-frame coordinates write the exponent at an interface as $f_h(E)+\langle z,S_h(E)z\rangle/2$, after subtracting the common classical trace. Stationarity on the stack removes the linear term. Split $z=(u,v)$ into released and retained data. Completing the square in $u$ adds $\tfrac12\log\det S_{uu}$ to $f_h$ and gives $S_{vv}-S_{vu}S_{uu}^{-1}S_{uv}$ on $v$. The fixed-volume factors are independent of $E$. This identity holds for every remaining $v$, so the next step has the information it needs even though the stiffness is read at $v=0$. The signed change in $f_h''$ includes the average cost of the released traces and the variance of their score.

This is a slab filtration with a nonlocal spatial projection on its faces. A cubic Markov factorization for an interacting Wilson law, or a bound uniform over rough traces, would require extra estimates.

## The conditional determinant

**PROVED.** Write $q$ for an eigencharge of $\operatorname{ad}H/i$ after complexification. Its two conjugate charges are both counted in the real trace, with the factor $1/2$ for a real Gaussian. Then $\sum_q q^2=c_H$. In background divergence gauge the quadratic operator is the scalar covariant Laplacian on each component with an extra curvature action of magnitude $2qE$ between $t$ and $s$. The ghost contributes minus one scalar log determinant. Expand $F(B+u)=F(B)+D_\mu u_\nu-D_\nu u_\mu+[u_\mu,u_\nu]$. Add $\|D^*u\|^2/2$ and integrate the mixed derivatives by parts. Commuting the two derivatives gives one curvature bracket and the product of $F(B)$ with $[u_\mu,u_\nu]$ gives the other with the same sign. The Hermitian $t,s$ block has off-diagonals $2iqE,-2iqE$, up to the orientation of $s$.

The derivative of the gauge condition along $u=D\xi$ is $D^*D\xi$. Inserting a normalized Gaussian integral over the gauge condition and changing variables along the orbit gives $\det(D^*D)$ in the numerator. Criticality gives a null action Hessian along the interior orbit.

At a plane with fixed tangential representative all tangential fluctuations vanish. The infinitesimal gauge parameter vanishes there. The variational boundary term from the gauge condition is $D^*u=0$, hence $\partial_t u_t=0$ at the face. The original curl form has no normal derivative of $u_t$. These facts give Dirichlet (D) for the ghost and the $d-1$ tangential components, and Neumann (N) for the normal one. In a slab of height $b$ the charged scalar operator at spatial momentum $(k,p)$ is

$$
 -\partial_t^2+(k+qE(t-b/2))^2+|p|^2.
$$

The orbital weights of D and N in the log determinant are $(d-3)/2$ and $1/2$. The single spin pair uses one propagator of each type.

Let $K=(k^2+|p|^2)^{1/2}$, $u=\min(t,v)$, $w=\max(t,v)$. Define

$$
 G_D(t,v)=\frac{\sinh(Ku)\sinh(K(b-w))}{K\sinh(Kb)},\qquad
 G_N(t,v)=\frac{\cosh(Ku)\cosh(K(b-w))}{K\sinh(Kb)} .
$$

Each kernel satisfies the end conditions, is continuous at $t=v$, and has first-derivative jump $-1$. Define $g_b(p)$ as minus the one-loop stiffness per unit time and unit $s$-length at fixed transverse momentum. Include all colour charges. Then

$$
 g_b(p)=\frac{c_H}{b}\int_{\mathbb R}\frac{dk}{2\pi}\int_0^b dt\int_0^b dv\,
 \left[4G_NG_D-k^2(t-v)^2\{(d-3)G_D^2+G_N^2\}\right]. \tag{1}
$$

Products of kernels in (1) are pointwise at the displayed pair of times. This signed identity includes the orbital direct term.

To preserve shifts of $k$, cut off the proper-time integral at $\eta>0$. In $\log\det M$ the scalar orbital Hessian has a direct insertion $2q^2 x^2$ and two insertions $2kq x$, with $x=t-b/2$. Write $P_v=\exp(v\partial_t^2)$ with the chosen end conditions. At total time $\tau$, differentiation gives $2\operatorname{Tr}(x^2P_\tau)-4k^2\int_0^\tau\operatorname{Tr}(xP_v xP_{\tau-v})\,dv$, times $q^2e^{-\tau K^2}$.

This follows by integrating the derivative of $e^{-(\tau-v)M_0}e^{-vM_E}$ in $v$, twice. Under the $k$ integral $2$ can be replaced by $4k^2\tau$, by integration by parts in the one-variable Gaussian. The semigroup law and exchange of the two positions then replace the difference of traces by half the squared coordinate difference. The interval heat kernels are nonnegative, by the maximum principle with absorbing or reflecting ends. Let $\eta\downarrow0$. Integration over the two nonnegative heat times gives $2q^2 k^2(t-v)^2G^2$ for the orbital Hessian.

The two spin insertions in $-\tfrac12\operatorname{Tr}(G M' G M')$ give $-4q^2G_NG_D$. A single spin insertion has zero component trace. Reversing the sign to read gain gives (1). In particular a hard cutoff on unshifted $k$ before the change of variables could leave an erroneous surface term.

## The gain on a stack

**PROVED.** Use $dp/(2\pi)^m$ for transverse momentum measure and call it $d\mu(p)$. Define the finite quantity

$$
 I_d(b)=\int_{D_b}g_b(p)\,d\mu(p).
$$

It is enough to check absolute convergence at $b=1$. At $K\le1$, the formulas for the kernels give $G_D\le C$ and $G_N\le C/K^2$. This follows from $z\le\sinh z\le z\cosh 1$ on $[0,1]$. The absolute integrand in (1) is at most $C/K^2$, since $k^2\le K^2$. This is integrable in $d-1\ge3$ variables. At $K\ge1$ the bounds by exponentials below give $C/K^3$ after the two time integrations, also for the term multiplied by $k^2$. The transverse set is bounded and the remaining $k$ integral converges. Changing $t,v$ to $t/b,v/b$ and $k,p$ to $bk,bp$ gives

$$
 g_b(p)=b^2g_1^{\rm slab}(bp),\qquad I_d(b)=b^{4-d}I_d(1). \tag{2}
$$

Here $g_1^{\rm slab}$ means (1) at unit height. The running rate $g_1$ has no momentum argument.

Let $H_{h,T}$ be the stiffness per unit volume of the marginal with interfaces at spacing $h$. Differences of its Gaussian (one-loop) term have a limit even when the separate bare Hessians require a regulator. The sign of gain is $H_{h,T}-H_{Lh,T}$. With the same regulator on both levels the step is

$$
 H_{h,T}-H_{Lh,T}
 =\int_{D_h\setminus D_{Lh}}g_T(p)\,d\mu(p)
       +I_d(Lh)-I_d(h). \tag{3}
$$

Here and below an equation for $H$ refers to the Gaussian coefficient. The classical stiffness cancels. To prove (3), split into three sets. Outside $D_h$ both marginals use the one interval of height $T$. On $D_h\setminus D_{Lh}$ sewing replaces the $h$-slabs by that one interval. Inside $D_{Lh}$ it replaces the $h$-slabs by $Lh$-slabs. Add their signed log determinants and divide by total time. The classical trace on every cut is the same affine field. Thus no change of saddle or classical energy is incurred. This proof retains the normalization of every previously integrated slab. Keeping only a Schur complement for its action and dropping its determinant need not give (3).

For the bulk limit, put $G_\infty(t,v)=e^{-K|t-v|}/(2K)$. Two elementary integrals on the line give

$$
 \int G_\infty^2\,dv=\frac1{4K^3},\qquad
 \int(t-v)^2G_\infty^2\,dv=\frac1{8K^5}.
$$

Both follow by integrating a decaying exponential on a half-line. The infinite-height version of (1) is therefore

$$
 g_\infty(p)=c_H\int\frac{dk}{2\pi}
 \left(\frac1{K^3}-\frac{(d-2)k^2}{8K^5}\right)
 =\frac{c_H}{\pi |p|^2}\left(1-\frac{d-2}{24}\right). \tag{4}
$$

Indeed $k=|p|\tan\theta$ reduces the two integrals without $1/(2\pi)$ to $2/|p|^2$ and $2/(3|p|^2)$. This fixed-$p$ calculation gives an independent way to obtain the full-plane coefficient quoted in row 2047. It also gives the sign on every released complete sector.

Here is an explicit bound justifying the limit, including the physical outer ends. For $bK\ge1$ put $x=Kt$, $y=Kv$, $\ell=Kb$, and $S=e^{-x-y}+e^{-2\ell+x+y}$. On expanding the two hyperbolic formulas,

$$
 |2K(G_X-G_\infty)|\le4S,\qquad |2KG_X|\le9e^{-|x-y|}\quad(X=D,N).
$$

In the first inequality the denominator is $1-e^{-2\ell}>1/2$. Each of the terms $e^{-2\ell\pm|x-y|}$ is bounded by each reflected exponential. The second bound uses $S\le2e^{-|x-y|}$. Thus $|G_XG_Y-G_\infty^2|\le10S/K^2$. Over the scaled square, the integrals of $S$ and $|x-y|^2 S$ are at most $2$ and $12$. For the latter, use $|x-y|\le x+y$ at the left end and integrate $(x+y)^2e^{-x-y}$ over the quadrant, which gives $6$. The right end has the same integral. The part of each full-line inner integral with $v\notin[0,b]$ costs less than $1/K^4$, or $1/K^6$ with $(t-v)^2$, after integration over $t$. For each end the scaled integrals are bounded by $\tfrac14\int_0^\infty r e^{-2r}dr$ and $\tfrac14\int_0^\infty r^3e^{-2r}dr$. It follows that the two average errors are at most $21/(bK^4)$ and $121/(bK^6)$. Since $4\cdot21+3\cdot121<512$, (1) for $d=4,5$ gives

$$
 |g_b(p)-g_\infty(p)|\le\frac{128c_H}{b|p|^3},\qquad b|p|\ge1. \tag{5}
$$

Here $\int dk/(2\pi K^4)=1/(4|p|^3)$ by the same tangent substitution. The ring in (3) is bounded away from $p=0$ at each fixed step. This proves convergence on the ring. It also bounds a step taken inside a finite stack.

**Four dimensions and optimality.** By (2) the last two terms in (3) cancel exactly, for every fixed $D$. Write $\rho(\theta)$ for its radius. In the bulk, (3) and (4) give

$$
 H_h-H_{Lh}
 =\frac{11c_H}{12\pi(2\pi)^2}
    \int_0^{2\pi}d\theta
    \int_{\rho(\theta)/(Lh)}^{\rho(\theta)/h}\frac{dr}{r}
 =\frac{11c_H}{24\pi^2}\log L=g_1\log L. \tag{6}
$$

Fixing its additive value at one reference spacing $h_*$ defines the bulk Gaussian stiffness along the scale ladder. The common-regulator differences telescope before taking limits. Equation (6) gives its decrement at each specified step, including the seam term. There is no unknown per-step constant in (6). Every fixed symmetric dilate of the stated star-shaped class gives exactly this value, so its maximum and minimum are both $1$ as a fraction of $g_1$. A disk is sufficient. This comparison permits arbitrary shape and radius fixed across steps. It compares complete charge, vector and ghost sectors with this face measure and this trace. A subset of the released bulk annulus has at most its full bulk gain, by (4). That observation alone would give no such bound on a different class's full stiffness. The signed seam term in (3) is essential to the stated maximum.

### What a finite outer wall costs in four dimensions

**PROVED.** In fact $g_b(p)<g_\infty(p)$ for every $p\ne0$ and $c_H>0$. For $b|p|\ge4$ there is the sharper price

$$
 0<g_\infty(p)-g_b(p)\le\frac{3c_H}{8b|p|^3}. \tag{7a}
$$

This sign and constant give an optimality statement even before sending the outer ends away.

Keep $k$ fixed, write $G=G_\infty$, and put $U=e^{-2K\min(t,v)}$, $V=e^{-2K(b-\max(t,v))}$, $r=e^{-2Kb}$. The kernel ratios $G_N/G$ and $G_D/G$ are $(1+U)(1+V)/(1-r)$ and $(1-U)(1-V)/(1-r)$. Now $(1-U^2)(1-V^2)\le(1-UV)^2\le(1-r)^2$, while $(G_N+G_D)/2\ge G$. Thus $G_NG_D\le G^2$ and $G_N^2+G_D^2\ge2G^2$. Both comparisons lower the signed integrand inside the square in (1). The omitted part of the full-line integral also has positive total. Up to a positive constant it is

$$
 \int_0^\infty \min(z,b)\,(4-2k^2z^2)e^{-2Kz}\,dz .
$$

Under the density proportional to $ze^{-2Kz}$, the mean of $z^2$ is $3/(2K^2)$ by integration by parts. Weighting by the decreasing function $\min(1,b/z)$ can only reduce that mean because the product of the differences of the increasing and decreasing functions at two independent arguments is nonpositive. The average of the last parenthesis is therefore at least $4-3k^2/K^2>0$. This proves the sign without a pointwise sign assumption on the full-line integrand.

For the magnitude suppose $\ell=Kb\ge4$. The spin loss, before division by $b$, is at most $1/K^4$. Indeed $0\le G^2-G_NG_D\le G^2(U^2+V^2)$. For either reflected end the integral is at most $1/(16K^4)$ by integrating $e^{-2K(t+v)}/(4K^2)$ over the quadrant. The full-line spin integral outside the square adds at most $1/(8K^4)$ before the spin factor $4$. For the excess orbital cost inside, use the exact numerator

$$
 \frac{G_N^2+G_D^2-2G^2}{2G^2}
 =\frac{U^2+V^2+(UV)^2+4UV+2r-r^2}{(1-r)^2}.
$$

In $x=Kt,y=Kv$ the integral of $(x-y)^2e^{-2|x-y|}(U^2+V^2)$ is at most $1/4$. Each end costs $\int_0^\infty\int_0^\infty(x-y)^2e^{-2(x+y)}dxdy=1/8$. Since $UV=r e^{2|x-y|}\le1$, the remaining weighted numerator costs at most $7r\ell^4/6$, using $\int_0^\ell\int_0^\ell(x-y)^2dxdy=\ell^4/6$. The function $\ell^4 e^{-2\ell}$ decreases here and is less than $1/8$ at $4$, since $e^2>7$ follows from its positive power series through degree four. Hence the sum is less than $1/2$, and $(1-r)^{-2}<2$. Restoring the factor $k^2/(2K^6)$ bounds the excess orbital cost by $1/(2K^4)$. Dropping the outside orbital subtraction only enlarges the loss estimate. Integrating the total $3/(2bK^4)$ in $k$ proves (7a).

Take the disk of radius $A=2\pi$. A retained transverse mode has wavelength at least $h$. For $T\ge Lh$, the entire released ring obeys $T|p|\ge2\pi>4$, since the unit disk contains the square of area two. Equations (3) and (7a) imply

$$
 0<g_1\log L-(H_{h,T}-H_{Lh,T})
 \le\frac{3c_H}{16\pi A}\frac{(L-1)h}{T}.
$$

Divide by $g_1\log L$. The relative loss is at most
$\frac{9\pi}{22 A}\frac{(L-1)h}{T\log L}<9/44$, since $\log L>(L-1)/L$ by integrating $1/x$. Even if $T=Lh$, the *net* fraction therefore obeys

$$
             \frac{35}{44}
       < \frac{H_{h,T}-H_{Lh,T}}{g_1\log L}<1,\qquad
             \frac{35}{44}-\frac23=\frac{17}{132}. \tag{7b}
$$

The exact finite-stack value is the integral (1), (3). A finite wall gives a strict loss for every bounded admissible filter, by the sign above. At fixed $L,h,T$, disks with $A\to\infty$ approach $1$ by (7a). Thus the finite-wall supremum is $1$, and no bounded filter attains it there. The repeated-slab bulk attains it already with $A=2\pi$. This comparison concerns the signed net response on the stated filtration.

## Why the Wilson Gaussian gives this step

**PROVED, fixed stack and cutoff limit.** This comparison uses fewer ultraviolet estimates than convergence of a whole background effective action. Outside the fine-level pass band the two finite lattice integrals in (3) are identical. Inside, they differ by releasing a finite list of slices in a one-dimensional problem at each $k$. The following details control high $k$, where replacing the whole Wilson determinant by its continuum value without a bound would be unsafe.

Use spacing $a$ with integral slab heights in lattice units. Write $K_a^2=\sum_i4a^{-2}\sin^2(a k_i/2)$ for the full spatial momentum $(k,p)$. Work on a finite spatial torus first and remove $p=0$ in both marginals. Differentiate at zero field there. A sufficiently small neighbourhood exists for each positive flat precision matrix. The proof only takes limits of the derivative at zero. It does not require a homogeneous electric background to be stable at nonzero field in infinite volume.

At every free site add half the square of the background divergence. In a nonzero $p$ sector an infinitesimal gauge transformation preserving the fixed tangential representative vanishes at that plane. In fact a transverse gradient component is $i\hat p_j\xi$ in midpoint phases, so a nonzero transverse momentum precludes a residual stabilizer. At the background the orbit map in divergence gauge is the scalar site Laplacian with Dirichlet ends. Integrating a normalized Gaussian in the value of the divergence and changing variables along the gauge orbit proves the vector-minus-ghost determinant formula also in this finite lattice problem. All coordinates are orthonormal Haar tangents at the saddle. For fixed classical traces the choice of a transverse face representative made above has an $E$-independent determinant. Gauge volume or Fourier normalizations independent of $E$ disappear from the stiffness.

### Uniform bounds on each spatial mode

The following bounds have constants allowed to depend on the fixed $T,h,L$, the charge representation and $d$, but independent of $a,k,p$. Denote by $A$ either flat precision (vector or ghost), by $A'$ and $A''$ its background derivatives at zero, and put $e(u)=\langle u,Au\rangle$. On each interval,

$$
 e(u)=\|\delta_t u\|^2+K_a^2\|u\|^2,\qquad
 \|A^{-1/2}A'A^{-1/2}\|\le C_T/K_a,\quad
 \|A^{-1/2}A''A^{-1/2}\|\le C_T/K_a^2. \tag{8}
$$

The difference in the first term acts on sites for tangential D components and on time links for the N component. Expanding the flat curl and divergence squares cancels their cross terms by summation by parts. This gives the first identity, with ordinary time differences of N links across free sites.

For the derivative bounds write a link as $\exp(a u_\mu)B_\mu$. In a plaquette with parallel transport $P$, move the four factors to its base. Their coefficients $w_j$, in order, are

$$
 u_\mu,\quad \operatorname{Ad}_{B_\mu}u_\nu(x+\mu),\quad
 -\operatorname{Ad}_{P B_\nu}u_\mu(x+\nu),\quad -\operatorname{Ad}_P u_\nu .
$$

Expanding this product to second order gives a quadratic trace with $(\sum w_j)^2$ and $\sum_{i<j}[w_i,w_j]$, both multiplied by $P$ and by $a^{-2}$ in the physical quadratic form. The sign is minus the real normalized trace. In the first term $a^{-1}\sum w_j$ is the covariant difference curl plus
$a^{-1}(1-\operatorname{Ad}_P)(\operatorname{Ad}_{B_\nu}u_\mu(x+\nu)+u_\nu(x))$.
Use $P=1$ or $P=\exp(a^2EH)$. The symmetric metric in the square has first derivative zero because the trace of a skew matrix times a Hermitian square is purely imaginary. Its second derivative is $O(a^4)$. Derivatives of the spatial difference $(\operatorname{Ad}_{B_s}\,\mathrm{shift}_s-1)/a$ have norms at most $C_T$ and $C_Ta$. The extra curl term has derivative $O(a)$ and second derivative $O_T(a^2)$ for $a\le1$. The same spatial-difference bounds apply in the divergence. The commutator trace vanishes at zero field. Its first derivative is a bounded bracket form and its second derivative has bounded coefficients. Thus the two quadratic forms in absolute value are bounded by

$$
 C_T(e(u)^{1/2}\|u\|+\|u\|^2),\qquad
 C_T(\|u\|^2+a e(u)^{1/2}\|u\|+a^4 e(u)).
$$

These estimates prove (8) when $K_a\ge1$, using $aK_a\le2\sqrt{d-1}$. For $K_a\le1$, all tangential components obey $\|u_\parallel\|\le T e(u)^{1/2}$ by summing differences from a Dirichlet end and applying Cauchy–Schwarz. The first-derivative bracket with two temporal legs is the only bounded bracket term that could cost $K_a^{-2}$ in the first estimate. Its two entries at zero are $z(x)$ and $-z(x+s)$, on the same time link level. Subtract $z(x)$ in the second slot, using $[z,z]=0$ in real space. This costs at most $aK_a\|z\|^2$ after summing. Every other bracket has a tangential leg. This proves (8) also at small $K_a$. Only the spatial difference square of the scalar ghost depends on $E$.

### The finite-rank change at a cut

The trace difference for one released plane is bounded by $C_T/K_a^2$. To verify it, first keep the old divergence rows and restrict the vector matrix to fields with the newly prescribed tangential coordinates zero. In the flat energy inner product this is an orthogonal compression with finite codimension $r$ per spatial momentum, independent of $a$. The log determinant Hessian is $\operatorname{Tr}(B-C^2)$, with $B=A^{-1/2}A''A^{-1/2}$ and $C=A^{-1/2}A'A^{-1/2}$. For compression with projector $P_0$, the corresponding traces use $P_0 B P_0$ and $(P_0 C P_0)^2$. Their differences have absolute value at most $r\|B\|$ and $2r\|C\|^2$ respectively. For the latter, insert $1-P_0$ in the two missing positions and use cyclicity of trace.

Next remove the divergence row at the new fixed plane. On that plane its tangential entries are already zero and its temporal difference is independent of $E$. Restoring the row would add a constant positive matrix $U^*U$ of bounded rank. In the energy metric of the weaker, split-slab matrix, restoring it inserts $W=(1+A^{-1/2}U^*UA^{-1/2})^{-1}$ in place of each identity in the two traces. Now $0\le W\le1$ and $1-W$ has bounded rank. The same difference bounds follow by inserting $1-W$. The weaker matrix satisfies (8) on its two intervals. The ghost needs only the compression. This proves the asserted difference bound for any finite number of planes. In particular it prices the temporal and gauge rows actually removed by a cut.

### Removing the lattice spacing

The pointwise limit at fixed $p\ne0,k,T$ can be taken in each one-dimensional Hessian trace. On an interval, the flat D eigenvectors are the site sines $j=1,\ldots,b/a-1$, and the N vectors are the link-midpoint cosines $j=0,\ldots,b/a-1$. Substitution gives eigenvalues $K_a^2+4a^{-2}\sin^2(\pi ja/(2b))$. These vectors are orthogonal by summing finite geometric series and exhaust their spaces. The eigenvalues bound $c_{k,p,b}(1+j)^2$ from below for small $a$, by the chord bound on sine. The derivative in $E$ of the squared curl and divergence is a sum of one difference paired with a bounded multiplication or shift. It also has bounded zeroth-order terms. At fixed $k,p$ only the time difference is unbounded. In the normalized first derivative $C$, each one-difference term has a bounded factor $\delta_t A^{-1/2}$ on one side and an inverse square root on the other.

The squared Hilbert–Schmidt tail of that inverse square root above $J$ is at most $C\sum_{j>J}(1+j)^{-2}$. For the remaining finite set of modes, multiplication and one-site translation converge in $L^2$ by the Riemann sums for the smooth modes. The normalized time difference and its adjoint carry sines to midpoint cosines and back with bounded multipliers, converging on each fixed mode. Boundedness and approximation by finite mode lists give strong convergence on those $L^2$ inputs. This proves Hilbert–Schmidt convergence of $C$, including its adjoint terms, hence convergence of $\operatorname{Tr}C^2$.

The bounded zeroth-order part of $B$ has the same summable diagonal majorant. Its one-difference terms have coefficient $O_T(a)$, hence trace bounded by $C a\sum_{j<b/a}(1+j)^{-1}\to0$. The square-of-difference remainder costs at most $C a^4 b/a$. On fixed smooth modes the four-link expansion above gives $D_\mu u_\nu-D_\nu u_\mu$ in its curl and the continuum curvature bracket in its commutator (the word $u,v,-u,-v$ has ordered bracket sum $2[u,v]$). The gauge condition converges to the divergence. These are precisely the continuum vector and ghost forms used in (1).

The trace *difference* is dominated by the bound from (8) times the number of released rows, uniformly in $a$. On the Brillouin zone $K_a\ge(2/\pi)(k^2+|p|^2)^{1/2}$, and the participating transverse momenta lie in one fixed bounded set. This gives an integrable majorant for $d=4,5$. For the spatial density limit, near zero the lattice shells of radius $j$ contain $O((1+j)^{d-2})$ sites by comparison with unit cubes, and the normalized contribution within radius $\varepsilon$ is $O(\varepsilon^{d-3})$. A removed transverse-constant family with nonzero $k$ contributes at most $C S^{3-d}$ on a spatial torus of side $S$, by $\sum_{j\ge1} j^{-2}<\infty$. Choose piecewise smooth radial cutoffs for this lattice realization. Away from zero ordinary Riemann sums apply. This proves the claimed order of limits without a uniform lower spectrum at nonzero $E$.

Before integration over $k$, the orbital trace for either end condition equals the squared-difference term in (1), with the stiffness sign, plus $2q^2\partial_k[k\operatorname{Tr}(x^2G)]$. This follows from $\partial_kG=-2kG^2$. In the trace difference use the *same global* $x=t-t_0$ on all subintervals. The integrated total derivative vanishes because the full-line diagonal cancels at every position, and each reflected diagonal contributes $O_T(K^{-2})$ after integrating over position, by the exponential bound preceding (5). Multiplication by $k$ then tends to zero at either end. This identifies the lattice limit of the difference with the shift-invariant prescription (3). A separate hard cutoff for each recentered, unrenormalized orbital trace could produce an artificial term.

## Controls

**PROVED, four-dimensional $U(1)$.** Here $\operatorname{ad}H=0$. Both terms in (1) vanish for every $p$. At positive lattice spacing the Wilson electric plaquette multiplies its scalar curl square by $\cos(a^2 E)$ in unit charge normalization. This has zero first derivative and its second derivative is bounded in form by $a^4 A$. The finite-rank trace estimate above then bounds the difference per momentum by $C_{T,h}a^4$. Only a uniformly bounded transverse set and an $s$-momentum interval of length $2\pi/a$ contribute. This possible lattice contact term vanishes. The surviving net logarithm is zero.

**PROVED, five dimensions.** Now $m=3$, so (4) gives $7c_H/(8\pi |p|^2)$. In the bulk the whole step, including the conditioned part, is

$$
 \left[\frac{7c_H}{8\pi(2\pi)^3}
       \int_{\mathbb S^2}\rho(\omega)\,d\omega-I_5(1)\right]
       \left(\frac1h-\frac1{Lh}\right). \tag{9}
$$

These are physical stiffness units per space-time volume. The bare Wilson quadratic energy per volume carries $a^{4-d}$. Expressing a Gaussian shift against the dimensionless bare curl energy multiplies (9) by $a^{d-4}$. The radial integral is $dr$, and (2) supplies the second term. There is no logarithm. The expression concerns the bulk of the repeated conditional slabs. A finite undressed outer wall is a distinct surface observable in five dimensions. Its area divided by volume is $2/T$. For the chosen disk and $T\ge Lh$, (5) integrated in three transverse dimensions permits a surface term of order $(\log L)/T$. The order of limits in the class removes it. A bulk power count alone would not justify discarding such a term at a physical end.

**PROVED, thin positive control.** Use row 1011, Lemma EMB, on the box with short sides of lengths two and one in lattice units. The only free links are the one-link $s$ lines on the middle sheet. Every temporal link is fixed. With the flat lower face and zero strength in the plane of the two short coordinates, the active plaquette trace is
$\operatorname{Re}(q_{y'}U_e q_y^{-1})$, with the half weight on tangent boundary bonds. Hold spectator pins fixed. Thus the move of the line mean is exactly $q_y\mapsto \exp(E(t-t_0)H)q_y$. This reduction of the measure and move also holds with EMB's right twists. Evaluate the Gaussian coefficient at the homogeneous aligned sheet, $U_e=1$. There are no interior gauge sites. The zero-strength plaquettes supply no transverse edge in the short direction. The active transverse graph is a line in the long coordinate $z$, pinned at the ends of the square. Its disk filter selects Dirichlet sine modes there and Fourier modes on the infinite sheet. The time cut therefore retains spin modes in the same shrinking pass band. No $t,s$ gluon pair is available on this geometry.

The unit sphere $S^3$ gives a short calculation of the *net* response. Along the geodesic $n(t)=(\cos E(t-t_0),\sin E(t-t_0),0,0)$, let $e_1$ be its unit tangent, with $e_2,e_3$ the two fixed perpendicular directions. Write the spin to second order as $n(1-|u|^2/2)+\sum_i e_i u_i$. Since $n'=Ee_1$ and $e_1'=-En$, the quadratic energy is

$$
 \frac12\int\left(|\partial u|^2-E^2(u_2^2+u_3^2)\right).
$$

The linear term is a time difference and cancels at a stationary trace. The tangent volume at the saddle is the same along the geodesic. In this frame the entire gain can be read from the direct derivative of the Gaussian eigenvalues. With transverse momentum $p\ne0$ it is

$$
 g_b^{\rm sheet}(p)=\frac2b\operatorname{Tr}(-\partial_t^2+p^2)^{-1}_{D}
 =\frac{\coth(b|p|)}{|p|}-\frac1{b p^2},\qquad
 g_\infty^{\rm sheet}(p)=\frac1{|p|}. \tag{10}
$$

Integrating the diagonal $G_D(t,t)$ in (1) gives the middle expression. It is at most $b/3$, since the inverse at $p=0$ has diagonal $t(b-t)/b$ and each positive eigenvalue increases with $p^2$. Its integral on $|p|\le A/b$ is independent of $b$, by $p\mapsto bp$. The two conditional terms again cancel. Both signs of $p$ in the released interval then give $\log L/\pi$. This is the full O(4) gain in row 1009, equations (3.50)–(3.51).

The same logarithmic coefficient holds on the actual square of side $S=Lh$ with pinned outer boundary. Its allowed frequencies are $p_j=\pi j/S$ for $j\ge1$. The exact continuum step on the square is

$$
 \frac1S\sum_{j\le AL/\pi}
       \bigl(g_S^{\rm sheet}(p_j)-g_h^{\rm sheet}(p_j)\bigr)
 =\frac1\pi\log L+O_A(1). \tag{11}
$$

Indeed $S^{-1}g_S^{\rm sheet}(p_j)=\coth(\pi j)/(\pi j)-1/(\pi^2j^2)$. Its difference from $1/(\pi j)$ is summable by the exponential formula for $\coth$. Integral comparison bounds the harmonic sum minus $\log L$ for fixed $A>0$. The whole $h$ term is bounded by $A/(3\pi)$. The square-end correction is bounded independently of $L$.

One can check the regulator here directly in the EMB spin variables. For one time bond the tangent frame rotates by angle $aE$. Expanding the dot product of adjacent spins multiplies the longitudinal time-difference square by $c=\cos(aE)$. For each perpendicular spin it adds $(c-1)(u_{t+a}^2+u_t^2)/2$ to the usual half difference square in lattice units. Spatial differences are unchanged. With D pins the eigenvalues in physical units are $c\lambda_t+\lambda_z$ and $\lambda_t+\lambda_z+2(c-1)/a^2$ twice, where $\lambda_i=4a^{-2}\sin^2(a p_i/2)$. In the limit their determinant gives (10). The longitudinal Hessian trace per bounded $p_z$ is bounded by $a^2$ times the number of time sites, and the two perpendicular traces converge by the $j^{-2}$ sine bound. Boundary bonds with both ends fixed contribute to the classical normalization. The half weights sum to the physical width. Thus (11) tests the pin-and-release rule on the EMB box itself.

## An exact check on sewing

The following three-coordinate example checks the signs by a different finite calculation. It is a diagnostic and supplies no estimate in (1)–(11). Take normal masses $v_\pm=1+(1\pm E/2)^2$ and an internal tangential coordinate of mass four. At the cut the determinant is $v_-v_+$. Sewing the normal difference and releasing the tangential coordinate gives the symmetric matrix

$$
 \begin{pmatrix}
 v_-+1&-1&E\\-1&v_++1&E\\E&E&4
 \end{pmatrix}.
$$

By expansion its determinant is $4[(v_-+1)(v_++1)-1]-E^2(v_-+v_++4)=32-6E^2+O(E^4)$. The cut determinant is $4+O(E^4)$. The gain in half log determinant is $3/16$. Omitting the spin entries gives $-1/16$, so their contribution is $1/4$. Rescaling one integration coordinate by $1+E$ multiplies the determinant by $(1+E)^2$ and the volume by $1+E$. The two extra log derivatives cancel.

`ym4d-net-screen/verify.py` solves the rational trace equations and reproduces these three numbers. `ym4d-net-screen/NetScreen.lean` expands the three-by-three determinant in truncated rational polynomials. It also states the colour-independent factors in (4) and the rational margins in (6) and (7b). All constants used in the argument above have hand derivations. No computed output is a proof step in this note.

Run `sh ym4d-net-screen/replay.sh` from the lane. The rational trace check passed. The wrapper exited 1 before kernel replay because this checkout's environment supplies no Lean executable. `ym4d-net-screen/replay.txt` records its output. The intended trusted base for the optional certificates is the Lean 4.36.0 kernel and its imported `Init` environment. The file requests each theorem's axiom list. It uses kernel reduction only. The analytic identities and cutoff limits are hand proofs, without formal replay or independent review.

## Interpretation on the calibrated trajectory

**ARGUED.** Fix a sequence $(a_K,\beta_K)$ on the calibrated Wilson trajectory, fix $h,L,T$ as above, and take $a_K/h\to0$ through aligned time grids. The Gaussian coefficient is defined by scaling tangent fluctuations by $\beta_K^{-1/2}$ at each finite cutoff. A positive scalar multiple of the precision adds a dimension times $\log\beta_K$ to its determinant log, which drops out of its boundary Hessian. Thus the Gaussian step has the sign in (6) or (7b) along any such trajectory. For a fixed finite stack with the disk $A=2\pi$, allow error $g_1\log L/132$ in the spatial-density and mesh limits together. Their convergence above gives some sufficiently large spatial volume and sufficiently fine mesh for that tolerance at that step. The remaining margin exceeds $4g_1/33$ per unit log length. This is an existence choice of the regulators, without a uniform rate over growing stacks. Spatial volume is taken first as specified.

For a compact simple Lie algebra $c_H>0$, since a zero trace norm would give $[H,X]=0$ for every $X$, whereas its centre is a proper ideal and $H\ne0$. The positive invariant form $-\operatorname{tr}(\operatorname{ad}X\operatorname{ad}Y)$ is proportional to the Wilson metric. The eigenspaces of the self-adjoint map relating the forms are bracket-invariant, hence ideals. This proves direction independence for unit $H$, also on groups with trivial centre and on central quotients. For unit imaginary quaternions the two nonzero charges are $+2,-2$, by $[i,j]=2k$, $[i,k]=-2j$. Equations (4) and (6) then give $g_1=11/(3\pi^2)$ in the card units.

Equation (6) is an equality on the specified class. Equation (7b) is a lower bound in the gain direction and hence an upper bound on the propagated stiffness. It rules this design in at Gaussian order. The upper bound of $1$ compares only the slab filters specified here. There is no bound here on a different filter family, or on the Wilson remainder at an order-one coupling.

**GUESSED.** A corresponding finite-coupling estimate would need a bound for the full conditional boundary action on the reached Wilson traces. For example, a bound of $17g_1\log L/132$ on the total additional loss would preserve a strict margin in the continuum finite-wall inequality (7b). This includes mixing between transverse momenta when the background is rough. The Fourier split used in the proof is exact at the homogeneous saddle. Its nonlinear conditional law need not factor. A cubic proof would also have to match the P1 class, initialize that very class by P3, preserve C12's seed tolerance and preregistered admissible side, and supply the M4 exit. No order-one estimate or seed follows from the screen.

## Summary

Keeping long transverse modes on time interfaces and integrating the rest gives a closed sequence of Gaussian boundary kernels. In four dimensions the net interface terms cancel under dilation. The complete released sectors give $g_1\log L$, independent of the interior lift, test window and fixed cutoff shape. At spatial volume density, a stack with pinned time ends retaining wavelengths at least $h$ keeps more than $35/44$, even for one parent slab. The controls give zero for four-dimensional U(1), a power in five-dimensional bulk, and the O(4) coefficient $1/\pi$ on the aligned thin sheet.

RESULT: Row 2064. The dressed slab class passes the Gaussian form-A screen. Its bulk net fraction is exactly 1, with margin 1/3. Ordinary finite outer walls keep more than 35/44 for the stated disk, with margin greater than 17/132. P4 and the mass gap remain open. The exact rational diagnostic passed. Lean replay is pending. GUIDE only.

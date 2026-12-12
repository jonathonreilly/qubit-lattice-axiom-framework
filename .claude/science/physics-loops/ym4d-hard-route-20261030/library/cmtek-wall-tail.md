# Row 2303 · Wall alignment in the height-two Wilson slab

**Scope.** The spatial torus has side $n=\lceil\exp(\sqrt\beta)\rceil$ and volume $V=n^3$. The source on the moving wall is zero. The observable is the angle between two temporal column frames. The source revision is `f2855b0afb3499636dfeca5767872f2b6e9c3639`.

**CITED.** The moving-wall change of variables and the quadratic wall propagator are in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-widestiffness-astra62.md`, lines 14–31. The normalized variance consumer, Gaussian chart test and physical alignment question are in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-signed-stiffness.md`, lines 87–119. The dispatch is in `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md`, line 2386.

**PROVED (author, height two).** On every spatial torus of side $n\ge3$, for $\beta\ge1$, $0\le\eta\le\pi$ and every $x,o$,
$$
 \mathbb P_\beta\{d(w_x,w_o)>\eta\}
 \le 8\exp[-\beta\eta^2/(64\pi^2)] .
$$
Thus $L=24\pi,\ C=8,\ \epsilon=3,\ \beta_0=1$ meet the requested bound. The proof couples the two temporal links of a column through an auxiliary Gaussian integral. Reflection in space bounds the resulting partition-function ratio, and a unit current from $x$ to $o$ pays only its three-dimensional electrical resistance.

## 1. The observable and the height-two law

**PROVED.** Use the convention $U_{ab}\mapsto k_aU_{ab}k_b^{-1}$. Write $T_{0,z},T_{1,z}$ for the two forward time links and $A_{zy}$ for the middle spatial link on an oriented nearest-neighbour edge $zy$. Spatial links on the walls $t=0,2$ are the identity in the prescribed wall frames. Define
$$
 v_z=T_{1,z},\qquad u_z=T_{0,z}^{-1},\qquad
 p_z=(v_z,u_z),\qquad w_z=v_z^{-1}u_z=(T_{0,z}T_{1,z})^{-1}.
$$
Identify $SU(2)$ with the unit quaternions, so $\operatorname{Re}U=\tfrac12\operatorname{tr}U$ and $a\cdot b=\operatorname{Re}(\bar a b)$ is the Euclidean scalar product on $\mathbb R^4$. The forward time product transforms with one frame at each wall. In particular $w_z$ is invariant under a middle-site gauge transformation. With the prescribed identity walls, the residual wall rotations are spatially constant and act by $w_z\mapsto k_2w_z k_0^{-1}$.

In the moving-wall temporal frame the site multipliers at $2,1,0$ are $1,v_z^{-1},w_z$. They send both time links to 1, the middle links to $b_{zy}=v_z^{-1}A_{zy}v_y$, and the fixed-wall links to $w_z w_y^{-1}$. Substituting $u_z=v_z w_z,\ A_{zy}=v_z b_{zy}v_y^{-1}$ at fixed $v$ preserves product Haar measure. The $v$'s then integrate to one. A further Haar substitution $w_z=\widetilde w_z w_o$ for $z\ne o$ roots $\widetilde w_o=1$ and integrates $w_o$ to one. In particular $d(w_x,w_o)=\arccos\operatorname{Re}(w_xw_o^{-1})$. In the original variables its cosine is the half trace of the loop that traverses the two time columns in opposite directions. If $P_j(z,y)$ is the joining transport along wall $j$, the loop word is $w_xP_0(x,o)w_o^{-1}P_2(o,x)$. Both $P_j$'s are the identity in the prescribed frames. The word transforms by conjugation upon changing boundary frames. Basing the time products at the other wall inverts them and preserves their pairwise angles.

**PROVED (boundary weights).** In the convention omitting spatial plaquettes on both outer walls, a cut at $t=1$ carries its full magnetic Wilson weight $W(A)=\exp[-\beta\sum_{p\subset t=1}(1-\operatorname{Re}A_p)]$ once. In the convention assigning a half weight to each end of each slab, the two factors $W(A)^{1/2}$ give the same $W(A)$. The outer factors equal one at the prescribed walls in the action normalization of this probe. Undoing a periodic wall gauge transformation also identifies a flat pure-gauge representative with the identity data when the two wall joining transports are included. The seam and uniform-link descriptions of the source both give these same identity data at zero angle. **CITED** for the two kernel conventions, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md`, lines 38–50.

**PROVED (normalized law).** Let $E$ contain each positive-direction spatial edge once. For $e=zy$, put $A_e p_y=(A_ev_y,A_eu_y)$. The lower and upper electric plaquettes have scalar parts $\operatorname{Re}(u_z^{-1}A_eu_y)$ and $\operatorname{Re}(v_z^{-1}A_ev_y)$, by taking the real part of the original oriented link products. Their total action before multiplication by $\beta$ is $\frac12|p_z-A_ep_y|^2$, since $1-\operatorname{Re}(\bar a b)=|a-b|^2/2$ for unit quaternions. Thus the compact Wilson probability is exactly
$$
 {1\over Z_0}W(A)\prod_{e=zy}K_0(p_z,A_ep_y)\,dA\,dp,\qquad
 K_0(p,q)=\exp[-\tfrac{\beta}{2}|p-q|^2],                         \tag{1}
$$
where $dp=\prod_z dv_z\,du_z$ and all group integrations use Haar probability. In the moving-wall frame the same electric action on $e$ is $\frac12(|1-b_e|^2+|w_z-b_e w_y|^2)$. In (1), given $A$, $u$ and $v$ are independent with common conditional normalizer
$$
 H(A)=\int\exp[-\tfrac{\beta}{2}\textstyle\sum_{zy\in E}|r_z-A_{zy}r_y|^2]\prod_z dr_z .
$$
The middle-link marginal is $Z_0^{-1}W(A)H(A)^2\,dA$. We use the unrooted form (1) for moments of ambient quaternion components. Their final norm event is invariant under the rooting just proved.

## 2. A change of measure for a wall coordinate

**PROVED.** Fix a unit quaternion $a$, regarded as a direction in $\mathbb R^4$, and let $F(p_z)=a\cdot w_z$. On $\mathbb R^8=\mathbb H\oplus\mathbb H$ use the linear map
$$
 M(v,u)=(u\bar a,va).
$$
Right multiplication by $a$ is orthogonal, so $M=M^*$, $M^2=I$, and $M$ has trace zero by its off-diagonal form. In particular
$$
 F(p)=u\cdot(va)=\tfrac12 p\cdot Mp,\qquad M(Ap)=A(Mp)              \tag{2}
$$
for every left middle-site gauge rotation $A$. This bilinear identity is where height two enters the proof.

For $p\in\mathbb R^8$ put $\psi_p(\xi)=(2\beta/\pi)^2\exp[-\beta|\xi-p|^2]$, of unit norm in real $L^2(d^8\xi)$. Its inner product with $\psi_q$ is $K_0(p,q)$. Let $D_r f(\xi)=f(e^{rM}\xi)$, unitary since $\det e^{rM}=1$. For a real profile $g$ on spatial sites replace each electric factor by the positive integral
$$
 K_{g_z,g_y}(p,q)=\langle D_{g_z}\psi_p,D_{g_y}\psi_q\rangle,
 \qquad p=p_z,\quad q=A_{zy}p_y .
$$
Write $s=g_z-g_y$. The exact bond likelihood factor is
$$
 B_e=\frac{K_{g_z,g_y}(p,q)}{K_0(p,q)}
 =(\cosh s)^{-4}\exp\!\left\{
 \beta\tanh s\,[F(p_z)-F(p_y)]-\beta(1-\operatorname{sech}s)\,p\cdot q
 \right\}.                                                        \tag{3}
$$
In particular the magnetic action has its original coefficient throughout.

To verify the integral and its normalizer, set $\zeta=e^{g_zM}\xi,\ D=e^{-sM},\ B=I+D^2$. In this variable the two squared distances in the exponent are $|\zeta-p|^2+|D\zeta-q|^2$. Their sum is $(\zeta-m)^TB(\zeta-m)+(Dp-q)^TB^{-1}(Dp-q)$, with $m=B^{-1}(p+Dq)$. The conditional density of $\zeta$ on this bond, given the group variables, is the Gaussian with mean $m$, covariance $(2\beta B)^{-1}$ and density prefactor $(\beta/\pi)^4\sqrt{\det B}$. If such auxiliaries are retained they are conditionally independent across bonds. The prefactor left in the bond integral is $2^4/\sqrt{\det B}=(\cosh s)^{-4}$, since $B=2D\cosh s$. Expanding the minimum using $2DB^{-1}=\operatorname{sech}s\,I$ and $(I-D^2)B^{-1}=\tanh s\,M$ gives (3). Equation (2) gives $F(q)=F(p_y)$ even for an arbitrary noncommuting link.

**PROVED (conditional and total normalizers).** Set $N_g(A)=\int dp\,\prod_e K_{g_z,g_y}(p_z,A_ep_y)$ and $Z_g=\int W(A)N_g(A)\,dA$. All the integrands are positive. Under the deformed probability the likelihood ratio for $p$ conditional on $A$, the likelihood ratio for $A$, and their product are respectively
$$
 \frac{H(A)^2}{N_g(A)}\prod_e B_e,\qquad
 \frac{Z_0}{Z_g}\frac{N_g(A)}{H(A)^2},\qquad
 \frac{Z_0}{Z_g}\prod_e B_e .                                     \tag{4}
$$
Consequently $\mathbb E_0\prod_e B_e=Z_g/Z_0$. This ratio includes every middle-link configuration.

Equivalently, the unrooted effective wall density with respect to product Haar is $M_g(w)/Z_g$, where
$$
 M_g(w)=\int db\,W(b)\prod_{e=zy}
 K_{g_z,g_y}\big((1,w_z),(b_e,b_e w_y)\big).
$$
This follows by the Haar substitution of §1 and (2). At fixed $w$ the conditional likelihood ratio for $b$ is $[M_0(w)/M_g(w)]\prod_e B_e$ evaluated in this frame. At zero tilt $M_0(\widetilde w r)=M_0(\widetilde w)$ for every common right rotation $r$. At general tilt the rooted wall density is $\int M_g(\widetilde w r)\,dr/Z_g$, with Haar probability $dr$. Working with unrooted components through (10) retains this rotation integral exactly.

## 3. Spatial reflection of the deformed compact integral

**PROVED.** $Z_g\le Z_0$ for every real profile, every $\beta>0$ and every period $n\ge3$, including odd periods.

Fix one spatial coordinate direction. A spatial slice carries the pairs $p_z$, the middle spatial links $B_{zy}$ tangent to the slice, and external numbers $g_z$. Denote these data together by $d$. Let $\omega(d)>0$ be the product of the deformed electric factors on tangent edges and the Wilson factors on middle plaquettes within the slice. Write $d'$ for the next slice. The middle links $k_z$ joining them have product Haar measure. Integrating these links produces the entire crossing weight
$$
 T(d,d')=\int dk\,
 \prod_z K_{g_z,g'_z}(p_z,k_zp'_z)
 \prod_{\text{tangent }zy}
 \exp[-\tfrac{\beta}{2}|B_{zy}-k_z B'_{zy} k_y^{-1}|^2].           \tag{5}
$$
The second product counts precisely the middle magnetic plaquettes crossing between the slices. In particular it keeps the ordering of both normal links. The slice partition function is the integral over physical slice variables of the cyclic product of the $\omega(d_j)$'s and $T(d_j,d_{j+1})$'s. External profiles are fixed in this integration.

To see that $T$ is a positive semidefinite kernel on the **extended** slice data, first set $k_z=1$. Each electric factor is the Gram kernel of the real vectors $D_{g_z}\psi_{p_z}$. Each magnetic factor is also a Gram kernel, using the same normalized Gaussian packets in four real dimensions with centres $B_{zy}$ and $B'_{zy}$. Let $\Phi(d)$ be the tensor product of all these vectors. A collection $k=(k_z)$ acts by orthogonal transformations on each packet space, on site centres by simultaneous left multiplication and on an edge centre by $B_{zy}\mapsto k_z B_{zy}k_y^{-1}$. Pullback by the inverse orthogonal maps gives an orthogonal representation $U(k)$ on the tensor product. By (2) the site action commutes with every $D_r$. Hence the integrand of (5) is $\langle\Phi(d),U(k)\Phi(d')\rangle$. Haar invariance and inversion make $P=\int U(k)\,dk$ a self-adjoint projection. Thus
$$
 T(d,d')=\langle P\Phi(d),P\Phi(d')\rangle .                        \tag{6}
$$
Equation (5) also gives pointwise positivity. The packets have unit norm and the physical measures are finite, so these vector integrals exist on every finite torus.

Reflect through the midpoint of any chosen spatial bond, normal to its direction. For even $n$ there are two bond planes at the reflection cuts. For each half, multiply its internal $\omega$ and $T$ factors by $P\Phi(d_{\rm first})\otimes P\Phi(d_{\rm last})$ on its two boundary slices, in the order of the cuts, and integrate over that half. Equation (6) identifies the inner product of the resulting vectors with $Z_g$. For odd $n$ there is one bond cut and one fixed site plane opposite it. Hold the physical data of that plane fixed, give each half a factor $\omega^{1/2}$ there, and use one boundary vector $P\Phi(d_{\rm bond})$ at the bond cut. Integrating the inner product over the common plane with its product Haar element again gives $Z_g$. In both constructions the norm squared of either amplitude sews that half to its own reflection. Tangential orientations are preserved, and normal-link inversions are accounted for by the symmetry of $T$. If $g^+$ and $g^-$ denote the two profiles obtained by mirroring the respective halves, Cauchy–Schwarz gives
$$
                         Z_g^2\le Z_{g^+}Z_{g^-}.                   \tag{7}
$$
The two endpoints of a crossing bond can carry different sources because (6) is a Gram representation on the extended slice data.

For any proposed $g$, restrict the allowed site values to its finite set of values. Among the finitely many profiles maximizing $Z$, choose one with the largest number of bonds with equal endpoint values. If some bond has unequal values, use it for the reflection just constructed. Both mirrored profiles still maximize $Z$ by (7). Away from the crossing bonds their average number of agreeing bonds is the original number there, by pairing each bond with its image. Bonds lying in a fixed plane retain their original endpoint values. Every crossing bond now agrees, including the chosen one. One of the two maximizers therefore has strictly more agreeing bonds, a contradiction. The chosen maximizer is constant because the torus is connected. Constant profiles have every bond factor equal to $K_0$ by unitarity. This proves the claimed domination.

**CITED (method).** Fröhlich, Simon and Spencer give the exponential Gaussian-domination formulation for elementary nearest-neighbour spins in §2 of [Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking](https://math.caltech.edu/SimonPapers/65.pdf#page=3). The undeformed Wilson transfer and its gauge projection appear in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md`, lines 48–50, and the odd-period site/bond geometry in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-widestiffness-astra62.md`, lines 294–303. Equations (2)–(7) supply the deformed kernel for the bilinear observable under the Wilson law.

## 4. The current, the tilt and the Wilson tail

**PROVED.** Put $\nabla_e f=f_z-f_y$ on $e=zy$. Since $|p\cdot q|\le2$ and $|F(p)-F(q)|\le2$, (3) yields a pointwise estimate for every $s\in\mathbb R$,
$$
 \log B_e\ \ge\ \beta s\,\nabla_eF-(2\beta+2)s^2 .                \tag{8}
$$
Indeed $\log\cosh s\le s^2/2$, $1-\operatorname{sech}s\le s^2/2$, and $|s-\tanh s|\le s^2/2$. The three bounds follow by integrating $\tanh u\le u,\ \operatorname{sech}u\tanh u\le u,\ \tanh^2u\le u$ over $0\le u\le|s|$. Multiplying (8) in exponential form, using (4) and $Z_g/Z_0\le1$, gives
$$
 \mathbb E_0\exp\!\left(\beta\sum_e \nabla_e g\,\nabla_e F\right)
 \le\exp\!\left((2\beta+2)\sum_e|\nabla_e g|^2\right).            \tag{9}
$$
The cost is quadratic in the individual bond tilts, with no term proportional to their absolute sum.

For $x\ne o$, let $f$ be the zero-mean solution of $\mathcal L f=\delta_x-\delta_o$, where $\mathcal L=\nabla^*\nabla$ uses counting measure. Then $I_e=\nabla_e f$ has unit source and sink and $R=\sum_e I_e^2=f_x-f_o$ is the effective resistance. Substituting $g=tf/\beta$ and summing by parts in (9) gives, for **all real $t$**,
$$
 \log\mathbb E_0 e^{t(F_x-F_o)}
 \le \frac{(2\beta+2)R}{\beta^2}\,t^2 .                           \tag{10}
$$
The normalizations can be read from the Fourier representation
$$
 R=\frac1V\sum_{k\ne0}
   \frac{|e^{2\pi i k\cdot(x-o)/n}-1|^2}
        {4\sum_{i=1}^3\sin^2(\pi k_i/n)} .
$$
Use one centred representative per frequency and set $j=\max_i|k_i|$. The shell has at most $(2j+1)^3-(2j-1)^3\le32j^2$ points, also at the even Nyquist shell. The denominator is at least $16j^2/n^2$ by the sine chord inequality. Summing $1\le j\le\lfloor n/2\rfloor$ shows that the average inverse denominator over nonzero frequencies (with denominator $V$ in the average) is at most one. Thus $R\le4$. Also $R\ge1/6$ for distinct endpoints, since $\mathcal L\le12I$ and $\|\delta_x-\delta_o\|_2^2=2$.

At a one-sided component threshold $b>0$, optimize (10) at $t_*=\beta^2 b/[4(\beta+1)R]$. The same argument with $-t_*$ bounds the other tail. If $d(w_x,w_o)>\eta$, $0\le\eta\le\pi$, the quaternion chord exceeds $2\sin(\eta/2)$. One of its four real coordinates then exceeds $b=\sin(\eta/2)\ge\eta/\pi$ in absolute value. Use (10) with the four orthonormal quaternion directions in the unrooted law. The invariant event has the same probability after rooting. For $\beta\ge1$,
$$
 \mathbb P_\beta(d(w_x,w_o)>\eta)
 \le 8\exp\!\left[-\frac{\beta^2\sin^2(\eta/2)}{8(\beta+1)R}\right]
 \le 8\exp[-\beta\eta^2/(64\pi^2)].                               \tag{11}
$$
For $x=o$, or for $\eta\ge\pi$, the strict tail is empty. At $\eta=24\pi\beta^{-1/4}$, (11) gives $8e^{-9\sqrt\beta}$ whenever the event is nonempty. All arguments use the compact integrals in (1).

**PROVED (price of nonlinearity at the optimizing tilt).** For fixed $L>0$, $b=\sin(L\beta^{-1/4}/2)$ and large $\beta$, $t_*$ is of order $\beta^{3/4}$, uniformly for $x\ne o$. The tilt on a bond is $s_e=t_* I_e/\beta$, with $\|s\|_\infty\le |t_*|\sqrt R/\beta=O_L(\beta^{-1/4})$ and $\sum_e s_e^2=t_*^2 R/\beta^2=O_L(\beta^{-1/2})$. The determinant in (3) costs at most $2\sum_e s_e^2=O_L(\beta^{-1/2})$ in the log. The replacement of $\tanh s_e$ by $s_e$ costs at most $(2\beta/3)\|s\|_\infty\sum_e s_e^2=O_L(\beta^{1/4})$, since $|s-\tanh s|\le |s|^3/3$. The remaining term in the log is bounded in absolute value by $\beta\sum_e s_e^2=Rt_*^2/\beta$. In particular for $|t|=O_L(\beta^{3/4})$ the same argument refines the upper bound in (10) to $[1+O_L(\beta^{-1/4})]Rt^2/\beta$. Gauge noncommutativity is handled by (2) and the projection (6). All compact configurations enter these bounds pointwise in (8) and with their Wilson weights in (7).

## 5. Rooted Gaussian check and the variance consumer

**PROVED (free normalization).** In the framed variables of §1 take tangent coordinates $a_e$ for $b_e$ and $\phi_z$ for $w_z$ with $\phi_o=0$. Write $d_{\rm sp}$ for the oriented spatial plaquette curl on edge fields. Directly from the two electric chords and the middle magnetic plaquettes, the quadratic exponent is
$$
 \frac{\beta}{2}\left(\|a\|^2+\|\nabla\phi-a\|^2+\|d_{\rm sp}a\|^2\right)
 =\frac{\beta}{4}\|\nabla\phi\|^2+
   \beta\|\widetilde a\|^2+\frac{\beta}{2}\|d_{\rm sp}\widetilde a\|^2,
 \qquad \widetilde a=a-\tfrac12\nabla\phi .
$$
The translation in $a$ has Jacobian one and $d_{\rm sp}\nabla\phi=0$. The wall Gaussian therefore has variance $2R/\beta$ for each tangent component of $\phi_x-\phi_o$. Indeed the grounded solution is $f-f_o$, whose value at $x$ is $R$, so the diagonal of the grounded inverse Laplacian is exactly $R$ there. Its scalar log moment is $Rt^2/\beta$. This reproduces the height $h=2$ in the covariance and the leading coefficient in the moderate-tilt Wilson upper bound. Taking a maximum over sites introduces one factor $V$. **CITED** for the general-height tangent propagator, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md`, lines 21–39.

**PROVED (global event).** Let $\mathcal E$ require $d(w_x,w_o)\le 24\pi\beta^{-1/4}$ at every site. At the specified $n$, $V\le8e^{3\sqrt\beta}$, and
$$
 \mathbb P_\beta(\mathcal E^c)\le 8V e^{-9\sqrt\beta},
 \qquad
 \beta^2 V\,\mathbb P_\beta(\mathcal E^c)
 \le 512\beta^2 e^{-3\sqrt\beta}\longrightarrow0.                 \tag{12}
$$
The event is invariant under colour reversal. Equation (12) pays the wall complement multiplied by $36\beta^2h^3V$ in row 2294 §5.1. Intersecting $\mathcal E$ with that row's small-plaquette event gives a shrinking pointwise chart for both $w$ and the interior $b$'s, since the two complement bounds add. For a weaker site estimate $C e^{-k\sqrt\beta}$, $k>3$ already gives a wall chart of probability tending to one. The same crude variance estimate works for $k>6$. At the borderline $k=6$ a prefactor $o(\beta^{-2})$ would suffice. Any $k>0$ controls the expected fraction of bad sites. Discarding the bad event at one specified site changes the expectation of a bounded observable by at most its sup norm times the site probability. **CITED** for the variance inequality and the additional small-plaquette event for the interior links, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-signed-stiffness.md`, lines 87–106.

**CHECKED (Codex author, numerical guide).** A direct ordered product of original time-space plaquettes agrees with the two electric chords and the framed action. For noncommuting quaternion data a separate scalar quadrature of the packet overlaps, before completing the square, tests the sign, the determinant and the coefficient of (3). A grounded Poisson solve on periods 3, 4 and 5 checks the Fourier resistance. The largest absolute discrepancy across these checks and the crossing magnetic plaquette check was $3.6\times10^{-15}$ rounded up. The sandbox rejected shell resource overrides and the external timer's clock query. The successful run recorded inherited niceness 15, one BLAS thread and a peak resident size of 15.3 MiB. Code and full successful output are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-wall-tail/check.py`, lines 47–154, and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtek-wall-tail/check.out`, lines 1–7. The proof uses analytic identities and inequalities throughout. No exact finite computation is a proof input, so no Lean job was run. Independent review is pending.

**CITED (next obligation).** Row 2294 expresses the stiffness deficit in terms of the variance of a stencil-corrected current. Bounding the covariance of that current on the aligned backgrounds, with control of the soft spatial band, remains open already at $h=2$. The height-128 comparison and subsequent growing-height flow also remain open. The bilinear identity (2) uses the two temporal links of this slab. The background Hessian comparison is a separate issue even on an aligned wall. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-signed-stiffness.md`, lines 66–83, 116–126 and 154–166.

RESULT: PROVED for the compact height-two Wilson slab that $L=24\pi,\ C=8,\ \epsilon=3,\ \beta_0=1$ give the requested single-site tail at every $x$, and that the probability of the global wall-chart complement is $o(\beta^{-2}/V)$. Attempting reflection at fixed middle links misses the Haar projection in (6). Integrating those links supplies the required bound. The first unproved downstream step is the background-adapted soft-current covariance estimate at height two, before the height-128 comparison and growing-height flow.

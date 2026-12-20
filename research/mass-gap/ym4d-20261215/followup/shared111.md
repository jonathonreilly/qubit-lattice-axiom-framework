# SI111. Early shared inputs on a Wilson row after all the angular sums

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, working argument, independent verification open. Continue [round 110 (6)](sources110-slow.md), [SH110](shear110.md) and [CP110](period110.md). The bounds concern actual Wilson circle probabilities, including the common restrictions. They require a choice of the tree and the shared columns. They have no exponential rate in physical time.

## 1. A finite estimate

Use the isotropic four-dimensional pure SU(2) Wilson model of [OP110](tensor110.md). Haar is probability, each plaquette costs $H_p=\beta(1-\operatorname{ReTr}U_p/2)$, $\beta\ge2$, spatial torus side $n\ge4$, $V=n^3$, $N=3V$, even $B\ge4$. With the symmetric transfer including temporal integration and spatial half weights put $R_T=T/\|T\|$, $G_b=\log\operatorname{Tr}R_T^b$, $\Delta=2G_B-G_{2B}$. The single ordinary period-$B$ row has law $\nu$. On period $2B$, $Z$ is the pair of quarter rows, and $P_Z$ is the conditional law of one midpoint. All expectations over $Z$ below use its original period-$2B$ distribution unless the common restriction is explicitly imposed.

Let $Y$ denote **all** the outputs in $G$ groups of [SH110 (2)](shear110.md), with $\delta\le1/100$. In each group require that after removing its designated shared columns, the remaining matrix still satisfies the absolute Fourier sum bound $\delta$ of SH110 §2. A sufficient construction and the cost in columns are given below. The designated links in tree and frame coordinates consist of

* $K$ long chords $W$, using all three angles per chord, with fresh segments of length $L\ge\beta$ as in §2,
* $J$ chords closing unit spatial $xy$ plaquettes, using the first polar angle $\theta_i$ of each. These plaquettes are translates on a common $z$-line, separated cyclically by at least $64R$ when $J>1$.

Take $R\ge4$ dyadic, $n,B\ge 128R$, $\log\beta\le BV$. Set
$$
 \eta=G\delta+K e^{-cL/\beta},\qquad
 e_R=\log(2R)(R^{-1}+R/\sqrt\beta).
$$
The terms for an empty family are zero. For any fixed geometric bisections of $Y$, then $W$, then the $J$ polar angles to arbitrary finite depths, put $D=\prod\Lambda^{-1}$ on this prefix, with exactly the factors of round 110 (6) for **both** midpoint rows restricted to each same visited cell. In fact any finite binary observation tree on these data works. For $\ell\ge J\ge1$,
$$
 \boxed{\displaystyle
  E_\nu(1-D)\le
  C\eta+C J e_R+
       (C\ell/J)^{3J/4}\sqrt{J e_R}+C^J e^{-\ell/8}.}               \tag{1}
$$
For $J=0$ the upper $C\eta$ holds without the $R$ and $\log\beta$ requirements. There is no depth factor. If only one $xy$ plaquette is designated and no long chords are used, the first split of its angle **given every output sum** satisfies
$$
       h_v(t)=E_{Z\mid v,v}(P_Z(I=0\mid v)-t)^2
                   \le C(e_R+(G\delta)^2)                          \tag{2}
$$
at every threshold, with $t=\nu(I=0\mid v)$. This is uniform over positive output cells $v$, also as a density statement for almost every exact output list. The estimate uses an average over the two quarter rows, without a uniform weak-field assumption on them. The one-plaquette bound (1) holds even conditionally on such $v$ for the remaining polar splits, with $C\eta$ as above.

To place (1) in the full address of round 110 (6), let $D_{\rm late}$ include all factors strictly after the prefix, with their actual earlier restrictions. For deterministic widths $u_0$ as there, (1) implies
$$
 0\le E_\nu D_{\rm late}-e^{-\Delta/2}
 \le \text{right side of (1)}+C\beta NM u_0(1+\beta N).             \tag{3}
$$
Use the full product with terminal $\sqrt{c_{\rm end}}$ and the same polar seam bound. All earlier labels remain in the late posterior. Dropping the labels themselves is not justified.

## 2. Which measured sums allow the comparison

For each group choose $k$ designated shared entries. In SH110 apply the construction to $M-k$ links with $l-k$ shared and the same $r=M-l$ outputs, requiring (1) there with these reduced sizes. Append $k$ arbitrary sign columns. They merely translate the outputs at fixed designated entries. One may reserve the largest needed $k$ in every group and use fewer, since restoring columns cannot increase the Fourier envelope. This is genuine slack in the original count. It does not beat the entropy bound in SH110 §4.

Use the rooted comb tree of [CP110 §2](period110.md), with all nonwrapping $x$ lines, a $yz$ tree at $x=0$ containing every nonwrapping $y$ line, and frame chords in $x=0$. A positive $y$ link at $x=1$ then closes the unit $xy$ face based at $x=0$ whenever its $y$ step does not wrap. Conjugation or inversion does not change its polar angle. Put the $J$ such links at one nonwrapping $y$ start, separated in $z$ as above. For long chords take positive $y$ links at $x=jL$, $1\le j\le\lfloor(n-1)/L\rfloor$, on disjoint nonwrapping pairs of $y$ lines in each $z$ layer. Omit the pair supporting the short faces and any pairs meeting those lines. Integer $L$ is understood. Read these chords in increasing $j$.

Fix all raw spacetime links except the $L$ successive $x$ links from $(j-1)L$ to $jL$ on the starting line of the current chord. No two free links occur in one plaquette. Its based product in the chosen frame contains their ordered product once, up to fixed multiplications. The earlier long chords, the short plaquette angles and the frame chords avoid them. Under either $\nu$ or the bridge given $Z$, the conditional factors have independent densities proportional to $\exp(A_e\cdot u)$ with $|A_e|\le6\beta$. By the character and Plancherel calculation in [CP110 (3a)](period110.md), the conditional product density is within $C e^{-cL/\beta}$ of one uniformly in Haar. In particular the same is true after mixing given just the earlier long chords and all the short angles. This step precedes imposing the output restrictions.

For either law, **given** $W,\theta$, the joint output density relative to product uniform lies between $(1-\delta)^G$ and $(1+\delta)^G$. To see this, at each successive group condition on all links except its nondesignated entries, also fixing their other two angles. The earlier groups, $W,\theta$ and the choice of frame are measurable in what is fixed. A group on a different angle of the same links causes no exception. Use the product densities of SH110 (4) on the remaining angles, with the designated terms in the sums fixed translations. The bound survives integration and the chain rule. No use is made of those product densities after the current sums have been pinned.

Consequently, with $m$ product uniform on $Y$ times product Haar on $W$, the joint law of $(Y,W,\theta)$ under either experiment is
$$
               (1+O(\eta))\,dm\,dP(\theta) ,                       \tag{4}
$$
where $P$ is its own pre-output polar marginal. This is uniform over $Z$ for the bridge, for small enough absolute $\eta$ after adjusting constants. When $\eta$ is larger, (1) is trivial. For $J=1,K=0$, at a fixed output cell the ordinary and single-bridge angle laws therefore differ from their respective original laws by relative $O(G\delta)$. The law of $Z$ reweighted by the **square** of the output likelihood differs in the same relative sense. This explains why (2) may use the unweighted one-face result below. It also gives the conditional version of (1) by applying §4 on that cell with these same relative errors.

For example, suppose $\log n\asymp\beta\to\infty$, use $M=\lceil e^{\sqrt\beta}\rceil$, $\delta=n^{-10}$, $L=\lceil C_0\beta\log n\rceil$ with $C_0$ large, $J=O(\log\beta)$. One can put $K\asymp V/L$ long chords and the short chords in the designated columns while leaving $l$ of order $M\log\beta/\log M$ as in SH110. Indeed take a color consisting of $y$ chords at $z$ in one separated parity class with the last layer omitted, away from $x=0$. To allow all $x$ positions of the long family use even $L$, and take this color only at even $x$, a set of order $V$. Parallel $y$ links conflict only at neighboring $x$ or $z$. Use a separate color at odd $x$ on the same $z$ class for the short family. Choose their $z$ positions in this class. Both colors can be filled out to order $V$ with nontree $y$ links, and all others colored separately with boundedly many colors. Distribute designated links evenly over the complete blocks in each color. This uses $O(M/L+1)$ reserved links per block. The unassigned partial blocks can omit the designated links. These are global tree coordinates. No locality of the frame is needed for the heat test.

## 3. A local plaquette in total variation given an exterior

Here is the step dealing with a short chord. On either unmodified Wilson circle let $p$ be any unit face. Take $\mathcal E$ generated by raw links outside the radius-$32R$ cube about $p$, or any smaller sigma-field. For $U_p$ in quaternion coordinates and $t=\beta|\operatorname{Im}U_p|^2$,
$$
 \boxed{\displaystyle E\,d_{\rm TV}({\cal L}(t\mid\mathcal E),
                      \Gamma(3/2,1))\le C e_R .}                  \tag{5}
$$
The second gamma parameter is rate. The same bound holds for $\theta_p=\arccos(\operatorname{Re}U_p)$ compared with the common law $\gamma_\beta$ of $\arcsin\sqrt{\min(t_*,\beta)/\beta}$ for $t_*\sim\Gamma(3/2,1)$. Indeed $\operatorname{Re}U_p<0$ costs $C e^{-\beta/2}$ by [CP110 (2)](period110.md). The clipping atom in $\gamma_\beta$ is harmless. The two finite circles need not have identical plaquette marginals.

**Gauge and local moment estimates.** Use the quaternion conventions of [W10.2–W10.6](ward10.md) with coordinate differences $d$, counting adjoint $d^*$ and positive Laplacian $\mathcal L=dd^*+d^*d$. Work inside an embedded cube of side $16R$ containing $p$ well inside. Randomize its lower corner relative to the base of $p$ independently in the four coordinates as $-4R-j$ with $j$ uniform in $\{0,\ldots,4R-1\}$. Use the hierarchical paths of W10 from the lower corner through successive child corners, in coordinate order within each generation, down to singletons. For the path product $G_x$, write
$$
 V_e=G_x U_e G_{x+\hat i}^{-1},\quad
 A_e=\sqrt\beta\,\operatorname{Im}V_e,\quad
 F_q=\sqrt\beta\,\operatorname{Im}(G_x U_q G_x^{-1})
$$
for an edge from $x$ or a positive face based at $x$. Bars on averages below mean averaging this independent grid as well as the Wilson law where appropriate.

We use the actual one-face second moment $\|1-U_q\|_2\le C/\sqrt\beta$ from CP110 (2), since $\log\beta\le BV$. For every rectangle of sides $a,b$ used in the chart the second norm is at most $C\sqrt{ab/\beta}$ by W10.6. The same proof works with distinct periods as in [LC66 §1](local66.md). Specifically, along the second side the trace with two static color lines has a spectral sum with nonnegative squared coefficients and nonnegative powers of the ordinary and colored transfers. Log convexity with value one at length zero gives $W(a,b)\ge W(a,1)^b$ for the mean real part. Interchange the roles for the width-one rectangle. Thus $1-W(a,b)\le C ab/\beta$ at large $\beta$, the bounded range being trivial.

For any neighboring edge in the radius-$3R$ region let $s$ be its smallest common dyadic cell size. At a fixed grid $\|1-V_e\|_2\le Cs/\sqrt\beta$. Indeed cancel the common path, sort the two remaining tails and the joining step by coordinate, and cancel the result. Exchanges cost conjugated rectangular defects. The sum of square roots of segment lengths is $O(\sqrt{s})$ by the successive halvings, so summing the products of these roots gives $O(s)$. For each size the probability of crossing the corresponding child seam is at most $C/s$ by the random offsets. Therefore
$$
 \overline{\|1-V_e\|_2}\le C\log(2R)/\sqrt\beta,\qquad
 \overline{E|1-V_e|^2}\le CR/\beta .                              \tag{6}
$$
The distinction between the grid average of the norm and of its square matters. Expanding the four unit factors in the face about identity gives
$$
         \overline{E|F_q-(dA)_q|}\le CR/\sqrt\beta .               \tag{7}
$$
The imaginary parts of the reverse edges change sign exactly. The remaining terms are bounded by $C\sqrt\beta$ times the sum of the squared chord lengths on the four edges, by telescoping.

**A compact test for a face of nonzero total weight.** Take the scalar 2-form $f$ equal to one at $p$ and zero elsewhere on $\mathbb Z^4$. Let $h_0=d^*\mathcal L^{-1} f$ on the infinite lattice and $h=\chi_R h_0$ for a smooth sampled cutoff equal to one through radius $R$ and zero past $2R$, with differences of orders one and two bounded by $C/R,C/R^2$. Write $g=f-dh$. As in W10, a $j$th difference of the Green kernel is bounded by $C_j(1+|x|)^{-2-j}$. This follows by the dyadic decomposition at zero of the inverse symbol $\big(\sum_i|e^{ik_i}-1|^2\big)^{-1}$ and integration by parts on each annulus. In particular
$$
 \|h\|_\infty\le C,\quad \|h\|_1\le CR,\quad
 \|g\|_1\le C\log(2R),\quad \|d^*g\|_1\le C/R,\quad (dh)_p=1/2.    \tag{8}
$$
The fourth bound uses $d^*d h_0=d^* f$ since $d^*h_0=0$. The residual $d^*g$ is confined to the cutoff annulus with fixed padding. Its commutator terms are bounded by $C(R^{-1}R^{-4}+R^{-2}R^{-3})$ there. For the last identity the diagonal symbol of $dd^*\mathcal L^{-1}$ on the specified face is the fraction of the total squared difference symbol coming from its two axes. Its Brillouin-zone average is exactly $2/4$. The cutoff does not affect the face.

The nonzero total weight of $f$ prevents inferring a vanishing first norm of the naive annular remainder by the packet cancellation of W10. Instead use (7), summation by parts and (6):
$$
  \overline{E|\langle g,F\rangle|}
   \le \|g\|_1\,CR/\sqrt\beta
       +\|d^*g\|_1\,C\log(2R)\le C e_R.                           \tag{9}
$$
In this pairing the three colors are kept.

**Ward identity.** Write $Y_*=F_p$ in the current grid. For each color unit vector $b_j$, let $D_j$ vary each edge $U_e$ by left multiplication with infinitesimal generator $G_x^{-1}h_e b_j G_x$. Put $\mathcal H=\sum_q(1-\operatorname{Re}U_q)$ without coupling. Then
$$
 \begin{split}
 |\operatorname{div}D_j|&\le CR,\\
 \overline{E|\sqrt\beta D_j\mathcal H-(Y_*)_j|}&\le C e_R,\\
 \overline{E|\beta^{-1/2}D_jY_*-\tfrac12 b_j|}&\le C e_R .
 \end{split}                                                       \tag{10}
$$
Indeed each path uses an edge at most once and has length $O(R)$. Differentiating its coefficient on that edge costs at most $C|h_e|$, proving the divergence bound. Transport the generators in a differentiated face to the base, including the inverse step for a reverse occurrence. In the common frame the error from the signed $h_e b_j$ is at most $C|h_e|$ times the sum of $|1-V|$ on that face. In the action this multiplies $|F_q|$ of uniformly bounded second norm. Cauchy at fixed grid then (6) costs $C\|h\|_1\log(2R)/\sqrt\beta$. The linear term is $\langle dh,F^j\rangle$, which gives the second bound by (9). In the derivative of $Y_*$ there is the same transport error on a single face plus the error from its final holonomy, costing $C\log(2R)/\sqrt\beta$. The exterior path commutator contributes at most $CR\|h\|_\infty |1-U_p|$ after scaling. Use (8) for the main derivative. These arguments use the unconditioned moments, with no change of measure to a worst exterior.

For a real test $b=b(\mathcal E,t)$ bounded by one, smooth in $t$, subtract its mean against the gamma law at each exterior, obtaining $b_0$. Write $w(t)=t^{1/2}e^{-t}/\Gamma(3/2)$ and use
$$
 a(t)=\frac{\int_0^t b_0(u)w(u)\,du}{t w(t)}
     =-\frac{\int_t^\infty b_0(u)w(u)\,du}{t w(t)},\qquad
 \Psi(y)=y\,a(|y|^2).
$$
The first representation gives $|a|\le C$ at $t\le1$ and the second $|a|\le C/t$ at $t\ge1$. The equation $t a'+(3/2-t)a=b_0$ gives $|t a'|\le C$. Thus $|\Psi|+\|\nabla\Psi\|\le C$, with no bound on the derivative of $b$ required. Its value and gradient extend at zero for smooth tests. In particular
$$
         \tfrac12\operatorname{div}\Psi(y)-y\cdot\Psi(y)
                         = b_0(|y|^2).
$$
At each grid apply Haar integration by parts to $\Psi_j(Y_*)D_j$ under $e^{-\beta\mathcal H}$. The exterior data are undifferentiated. Divide by $\sqrt\beta$, sum in $j$, and average grids using (10). The scalar $|Y_*|^2=t$ is independent of grid. This gives $|E b_0(t)|\le C e_R$. To take the conditional total variation, one can use a countable dense family of smooth compactly supported tests of modulus at most one, choosing the maximizing signed test among the first $m$ measurably from $\mathcal E$, then increasing $m$. Regularity of finite Borel measures on the half-line identifies this supremum. This proves (5).

Use the $J$ separated faces in their listed order. On the long circle both quarter rows and all previous face readings are exterior to the current test. On the short circle the previous face readings alone are exterior. Telescoping conditional laws against the common product, with the true prefix on the left of each replacement, yields
$$
 E_Z d_{\rm TV}(P_Z(\theta\in\cdot),\gamma_\beta^{\otimes J})
       +d_{\rm TV}(\nu_\theta,\gamma_\beta^{\otimes J})
                    \le C J e_R .                                \tag{11}
$$
In particular (2) follows by (4), using $|P_Z(A)-\nu(A)|^2\le |P_Z(A)-\nu(A)|$ before the output increment of order $G\delta$. No factor is lost to the size of the address of the output cell.

## 4. Passing through all the angular refinements

There is a useful terminal inequality for arbitrary finite binary trees on an observed variable $x$. Write $p(x)$ and $a_Z(x)$ for its two densities with respect to a common measure. For a cell $v$ put $m_v=(E_ZP_Z(v)^2)^{1/2}$. At that cell the two long-circle midpoints conditioned to share $v$ have diagonal child probabilities $m_{vb}^2/m_v^2$. Thus $\Lambda_v=(m_{v0}+m_{v1})/m_v$ and, summing over terminal leaves $u$,
$$
 1=\sum_u D(u)m_u,\qquad
 E_\nu(1-D)\le\sum_u(m_u-\nu(u))_+
       \le\int(\|a_Z(x)\|_{L^2_Z}-p(x))_+\,dx .                   \tag{12}
$$
The first identity follows recursively, the inequalities by $0<D\le1$ and the integral triangle inequality. This keeps both the squared posterior and the ordinary path probabilities. A bound involving only marginal total variation would miss a variance.

In (12) use (4), absorbing the relative errors into $C\eta$ and a bounded factor on the polar integral. Explicitly $( (1+b)u-(1-b)v)_+\le (1+b)(u-v)_++2b v$ for $u,v\ge0$. This already proves the $J=0$ case. Write $a_Z,p$ now for the pre-output polar densities with respect to product class Haar $\sigma^J$, where $\sigma(d\theta)=2\sin^2\theta\,d\theta/\pi$. Put $q=E_Z a_Z$. By (11),
$$
  \|q-p\|_1+E_Z\|a_Z-q\|_1\le C J e_R .
$$
Also $0\le a_Z\le b^J$ with $b=C\beta^{3/2}$. Indeed freeze every link except one closing link on each specified face. These links have no common face, their conditional densities with respect to Haar have that individual upper by [CP110 §3](period110.md), and the based products use fixed translations. The remaining estimate concerns $\int(\|a_Z\|_2-q)\,d\sigma^J$.

For $H=\sum_{i\le J}\beta(1-\cos\theta_i)$,
$$
             \int e^{H/2}q\,d\sigma^J\le C^J.                     \tag{13}
$$
To verify the joint statement, first replicate in the transverse $z$ direction on the unmodified $2B$ torus. With $T_z$ the positive transfer, a marked slice contributes $T_z^{1/2}M T_z^{1/2}$ where $M$ is multiplication by the single-face $e^{H_i/2}$ in that slice. Cyclic multiplication gives exactly the required insertions. Apply Schatten Hölder with all exponents $n$ to the product with $J$ such factors and $n-J$ ordinary transfers. Relative to the original partition the upper is the fully replicated ratio to the power $J/n$. Now replicate the resulting complete line in the two in-plane directions and then in time as in CP110 (2). In-plane crossing weights have the weakened positive coupling and the time insertion is a slice multiplier. The final partition is at most the all-couplings-halved partition, so the bound is the full ratio to the power $J/(2BV)$. The tree upper and lower in CP110 (2) give (13) since $\log\beta\le BV$. The short circle has the analogous bound.

On $H\le\ell$ use $\|a_Z\|_2-q\le\|a_Z-q\|_2$, Cauchy, and
$$
 \sigma^J(H\le\ell)\le e^J\left(\int e^{-(J/\ell)\beta(1-\cos\theta)}
                                   d\sigma\right)^J
                          \le (C\ell/(J\beta))^{3J/2}.
$$
Since $|a_Z-q|\le b^J$, the resulting cost is at most $(C\ell/J)^{3J/4}\sqrt{J e_R}$. On $H>\ell$, bound $\|a_Z\|_2$ by $\sqrt{b^Jq}$, then Cauchy with (13) and $\int_{H>\ell} e^{-H/2}d\sigma^J\le e^{-\ell/4}(C\beta^{-3/2})^J$. This gives the final term of (1). The same calculation applies to the conditional comparison following (4), since both the density factors and the change in the law of $Z$ there are uniformly relative $O(G\delta)$.

## 5. An extension to the other two angles on each short link

For the comb choose the $xy$ faces centered in the $y$ direction, say $y=\lfloor n/2\rfloor$, and at distinct separated $z$ as above. Take the base $z$ line at $y=0$, and the two frame chords and their tree transports near $y=0$ in $x=0$. The two frame links can be nonwrapping $z$ links at $y=1,2$. With this geometry **all three angles on each short chord** may be used in (1) and (3), with $e_R$ replaced by
$$
                          e_R'=e_R\log(2\beta).                    \tag{14}
$$
The remaining designated coordinates of the same chord need no extra reserved links. We give the details because a vector statement would fail to follow just by using (5) for the radius.

Write $U$ for the quaternion of one short chord in the SH110 frame. It is the plaquette based at $x=0$ conjugated by the tree transport to its base and the frame rotation. Earlier short chord quaternions are measurable outside the radius-$32R$ cube about this face, since their $y$ paths are at distinct $z$ and the common $z$ path stays at $y=0$. The frame links with both transports are also exterior. In the test cube set $X=\sqrt\beta\,\operatorname{Im}U=O Y_*$ for an orthogonal matrix $O$ depending on the two transports and the exterior frame. Only the localized parts of the paths enter $D_j O$. The hierarchical path length is $O(R)$ and the tree path meets the support of $h$ in $O(R)$ edges. Hence $|D_j O|\le C R$ deterministically, even near collinear exterior frame links, since the frame itself is undifferentiated. There is no claim for arbitrary framed chords.

For a smooth bounded vector field $\Phi$ on $\mathbb R^3$ use $(O^t\Phi(OY_*))_j$ in the integration by parts of (10), allowing arbitrary fixed exterior dependence. The derivative of the field with $O$ held fixed gives $\frac12\operatorname{div}\Phi(X)$ after summing over colors. Differentiating $O$ in the two positions costs at most $C R(1+E|Y_*|)/\sqrt\beta$ times the sum of the two supremum norms, with $E|Y_*|\le C$. Thus
$$
 \left|E\{\tfrac12\operatorname{div}\Phi(X)-X\cdot\Phi(X)\}\right|
          \le C e_R(\|\Phi\|_\infty+\|\nabla\Phi\|_\infty).          \tag{15}
$$

For any exterior-dependent real $|b|\le1$ on $\mathbb R^3$, first convolve in its vector argument with a standard normal of deviation $\varepsilon=\beta^{-1}$ to get $b_\varepsilon$. For $\xi\sim N(0,I_3/2)$ write
$$
 P_s b(x)=E b(e^{-s}x+\sqrt{1-e^{-2s}}\,\xi),\qquad
 \Phi=-\int_0^\infty \nabla P_s b_\varepsilon\,ds .
$$
Its Stein operator on the left of (15) is $b_\varepsilon-E_\xi b_\varepsilon(\xi)$ pointwise. Indeed differentiating the Gaussian density gives $\partial_s P_s=(\tfrac12\mathcal L_{\rm Eucl}-x\cdot\nabla)P_s$ here with $\mathcal L_{\rm Eucl}=\sum_i\partial_i^2$. The first and second derivative bounds for $P_s b_\varepsilon$ are $C e^{-ks}(\varepsilon^2+1-e^{-2s})^{-k/2}$ for $k=1,2$ by integration against the absolute derivatives of the Gaussian density. Integration gives $C$ and $C\log(2\beta)$, justifying the calculation and (14) at the smoothed test.

To remove smoothing, fix all raw links except this closing $y$ link. The conditional density of $U$ is of the form $k_A$ in CP110 with $|A|\le6\beta$. Cut it smoothly to $\operatorname{Re}U\ge1/2$, leaving it unchanged above $3/4$. The average discarded mass is $O(e^{-c\beta})$ by CP110 (2). In the chart $u=(\sqrt{1-|x|^2/\beta},x/\sqrt\beta)$, each chart derivative costs $C/\sqrt\beta$ on this support, the log Haar Jacobian derivative is $O(1/\sqrt\beta)$, and the derivative of the cutoff is $O(1/\sqrt\beta)$. Even the crude derivative bound $|\nabla_x (A\cdot u)|\le C\sqrt\beta$ gives an integrated first derivative at most $C\sqrt\beta$ for the cut density, extended by zero. The translation bound from integrating this derivative gives error $C\varepsilon\sqrt\beta$ against bounded tests. The Gaussian comparison has error $C\varepsilon$. Since the exterior data are fixed in this last conditioning, we get
$$
 E\, d_{\rm TV}({\cal L}(X\mid\mathcal E),{\cal L}(\xi))\le C e_R'.
$$
Map $\xi$ by radial clipping to the radius-$\sqrt\beta$ ball and lifting to the positive hemisphere. The negative real event again has exponentially small probability. This supplies (11) for the full quaternion with a common law. In §4 use ordinary Haar instead of class Haar. The same $b^J$ bound, exponential moment and volume estimates hold. Applying (12) proves the asserted extension.

## 6. Scales, adverse controls and the remaining estimate

For $\log n\asymp\beta\to\infty$, $B\gg\beta^{1/4}$ take the choices of §2, $R$ dyadic comparable with $\beta^{1/4}$, $\ell=4\log\beta$ and $J=o(\log\beta)$. The estimate (1) even with (14) is
$$
                    E_\nu(1-D)\le \beta^{-1/8+o(1)} .             \tag{16}
$$
Indeed the logarithm of the volume factor is $O(J\log(C\ell/J))=o(\log\beta)$ and the long terms can be made $O(n^{-6})$. With $J=\lfloor c_0\log\beta\rfloor$ and sufficiently small fixed $c_0>0$ the bound is still a negative power since $c_0\log(C/c_0)$ tends to zero. No intensive estimate follows by multiplying this result by a number of spatial translates. If just long chords and outputs are taken, the right side can be made $O(n^{-A})$ for each prescribed fixed $A>0$ by increasing the coefficient in $L$ and the exponent in $\delta$.

The Lagrangian and the time normalization have not been changed. On a proposed running $a\downarrow0$, $S=an\to\infty$, $aB\sim C_*\log S$, $\log(1/a)\asymp\beta$ and $\log n=O(\beta)$, (16) applies. It need not give the inverse power of $S$ in [OP110 (12)](tensor110.md) or in round 110 (1). The finite inequalities first hold separately at each cutoff and period. They do not identify the running, define a nontrivial matched field, interchange any fixed-delay matching limit with a long-time limit, or supply the component hypotheses of the vacuum argument. In particular (3) lacks the lower on $E_\nu D_{\rm late}$ itself. The unresolved coordinates include the remaining shared columns after the full earlier address, and the unused links and frame data. Neither the many long chords nor a local plaquette normal approximation ensures contraction on all centered survivors.

Two obstructions clarify the role of (12).

* Let $M_*=2^d$ and take the ordinary law uniform on $d$ bits. With probability $1-\epsilon$ the bridge is uniform. Otherwise it puts all mass on a uniformly chosen common word, with that word in $Z$. The average total variation is $\epsilon(1-1/M_*)$. Every leaf has $m_u=M_*^{-1}\sqrt{1+\epsilon(M_*-1)}$ and all bit paths have identical factors by symmetry. Thus $D=(1+\epsilon(M_*-1))^{-1/2}$. At $\epsilon=M_*^{-1/2}$ the loss tends to one even as the average variation tends to zero. This is an obstruction for unrestricted paired observations. No realization by a Wilson transfer is claimed. The density and joint moment estimates in §4 address this issue at the stated sizes.
* A tensor factor with a uniform two-state Perron vector and second eigenvalue $e^{-a/S^2}$, unread on the prefix, does not affect any prefix $Q$ or $\Lambda$. Its centered direction after any normalized wait has norm ratio $e^{-aj/S^2}$ at delay $j$ and its purity multiplier is $(1+e^{-2aB/S^2})/(1+e^{-aB/S^2})^2\to1/2$. An unread massless Bose factor with zero oscillator removed has at least $(2\lfloor S/(2\pi\sqrt3\,aB)\rfloor+1)^3-1$ modes of energy at most $1/(aB)$ just by counting a cube. Each contributes at least $-\log(1-e^{-1})$ to $G_B$. These are controls outside the Wilson family. They prohibit inferring an edge from the prefix alone.

**Decision.** For short loops try to control the analogue of (12) on successive groups with the full earlier restrictions. The obstruction above rules out an iteration based solely on (11). Test (13) for a larger set and compare the conditional second moments on the same weighted rows. A proof at physical separations still has to use the long-distance dynamics.

## 7. Inputs and finite controls

I used the branch handoff at 7b0aa01a18618f004e3b7f9a511eb5ebdf607bc4, in particular SH110, OP110, CP110, W10 and LC66 at the steps indicated. Targeted GitHub searches for Wilson shear and bridge bias on the default branch, and Wilson transfer among the open PRs, gave no matching estimate used here. This was a focused search, with no claim about all other drafts. No framework axiom or observation is used.

For the positive-axis Gamma calculation I read Christian Döbler and Giovanni Peccati, [The Gamma Stein equation and non-central de Jong theorems, proof of Theorem 2.1, page 16, (2.12)–(2.13)](https://arxiv.org/pdf/1612.02279#page=16). The two integral representations control opposite ends of the half-line. Here the vector field uses $t a'$ and the radius factor, giving a bound directly for bounded tests. For the Gaussian derivatives I read Robert E. Gaunt, [On Stein factors in Stein's method for normal approximation, proof of Theorem 1.1(i), page 3, (2.7)](https://arxiv.org/pdf/2410.05475#page=3), published in 2025. That calculation moves a derivative onto the Gaussian and uses a smoothed sign to test sharpness in one dimension. In §5 the explicit smoothing scale keeps the integral of the second derivative finite in three dimensions. Neither paper is being used for a Wilson estimate. The newer Gamma–Stein preprint arXiv:2609.17880 by Gabriel Bailly, Ferdinand Rapin, Yvik Swan and Rainer von Sachs surfaced in search, but its full proof was unavailable to this reading and is not used.

[Finite checks](shared111.py) and [output](SHARED111.txt) test a periodic Green diagonal with its zero-mode correction, the commutator support, the radial generator, the squared posterior, a growing alphabet, an extra slow sign and the massless count. These are author-side consistency tests, without Wilson sampling or certification of the asymptotics.

# RC150i. Reversing four links tests the first full inverse

22 December 2026 UTC. OpenAI Codex. Working proof, independent check open. The four-ball identity comes from [UV149i §4](uniform149i.md). Here one needs its off-diagonal scale with the coefficient in the exponential. The large positive energy difference will be confined to a **finite** band by [IM148i (1)](moment148i.md). No continuum or blocking hypothesis.

## 1. Result

Use the ordinary isotropic four-dimensional SU(2) Wilson integral, probability Haar, cost $\beta h_p$ on each positive face, $h_p=1-\operatorname{ReTr} U_p/2$. Take a periodic spatial cube of side $s\ge6$, $\beta\ge1$ and an integer period $t\ge3$ or the ground state $t=\infty$. Use the full gauge-invariant row space. In temporal gauge the transfer is $T=DCD$, with $D$ the exponential of minus half the spatial action and $C$ the tensor product of the convolutions with kernels proportional to $e^{\beta x\cdot y}$ on unit quaternions, normalized on constants. The commuting vertex projection is understood. Put $f=1-h_p$ for one spatial plaquette. For a real transfer basis with eigenvalues $\lambda_i=e^{-E_i}>0$, set
$$
 p_j=\lambda_j^t/\operatorname{Tr}T^t,\qquad
 \mu_t=\sum_{i,j}p_j |f_{ij}|^2\,\delta_{E_i-E_j}.
$$
At infinity use unit mass on the Perron input. Scalar shifts of all energies cancel. There is an absolute $D_0>4$ such that
$$
 \boxed{\quad\liminf_{\beta\to\infty}\ \inf_{s,t}
 \frac1\beta\log\int_{[4\beta,D_0\beta]}e^{2u}\,d\mu_t(u)\ \ge\ 8 .\quad}       \tag{1}
$$
This holds verbatim for $h_p$ or a centered mark since the interval is positive. The total moment has log at most $C\beta$ by IM. Thus the growth order at inverse power one is exponential in the bare coefficient, well inside the finite-moment range $a<5/4$ of IM for $e^{2au}$. No optimal constant is asserted. In the vacuum the cut is directly on the outgoing excitation energy. At finite temperature it moves with the incoming energy.

## 2. A real boundary calculation

Denote the one-link convolution by $C_1$ and multiplication by a real quaternion coordinate by $M_j$. The index here runs from 0 to 3. Write $A_j=C_1^{-1}M_j C_1$ on smooth functions. If $v$ solves $(\Delta-\beta^2)v=0$ in the four-ball with boundary value $\phi$, then on the unit sphere
$$
 A_j^*\phi=\beta^{-1}\partial_j v,\qquad
 A_j g=\beta^{-1}(-\nabla_j g+3x_jg+\mathcal D(x_jg)).                \tag{2}
$$
Here $\nabla_j$ is the $j$-th component of the tangential gradient and $\mathcal D$ is the outward normal derivative of this Dirichlet solution. Indeed for boundary values $C_1 h$ the solution is the same integral with the first coordinate allowed inside the ball, giving $C_1 M_j h$ after differentiation and division by $\beta$. Each finite harmonic sum is a convolution of another finite sum by strict positivity of the multipliers. The radial factor in degree $l$ is $r^{-1} I_{l+1}(\beta r)/I_{l+1}(\beta)$, by substitution in the radial equation. Its derivative at one is $l+\beta I_{l+2}(\beta)/I_{l+1}(\beta)\le l+\beta$, by the series and the logarithmic derivative of $\int_{-1}^1e^{\beta z}(1-z^2)^{l+1/2}dz$ for the ratio. Thus the identities pass by smooth expansion. The second follows by tangential integration by parts and Green's identity. This also realizes the formal inverse on smooth inputs, since $C_1 A_j g=M_j C_1 g$.

Two estimates will be used. Write $d$ for Euclidean chord. If $0\le\phi\le1$ is supported outside $d(x,z)<h$, $0<h\le2$, then for every $0<\eta<1$,
$$
 0\le -\mathcal D\phi(x)\le C_\eta h^{-1} e^{-(1-\eta)\beta h}.       \tag{3}
$$
Choose a finite net of unit vectors $v_i$ such that $\max_i v_i\cdot y\ge(1-\eta/2)|y|$. The sum of
$\exp(\beta[v_i\cdot(w-x)-(1-\eta/2)h])$
dominates the data and solves the equation. In the ball intersected with $|w-x|\le r=\eta h/2$ the solution is therefore at most $M=C_\eta e^{-(1-\eta)\beta h}$. There the harmonic function
$2M(1-r^2/|w-(1+r)x|^2)$
is a nonnegative supersolution. On the artificial boundary its denominator is at least $2r^2$ since $x\cdot(w-x)\le0$. It vanishes at $x$. Comparing derivatives proves (3).

For a fixed nonnegative smooth cap bump $\phi\le1$ of positive integral and its rotations, at every $x$ outside its support,
$$
                    -\mathcal D\phi(x)/\beta\ge e^{-2\beta-o(\beta)}.             \tag{4}
$$
The center value is at least $e^{-\beta}\int\phi$ by spherical averaging, since the average of $e^{\beta v\cdot w}$ over unit $v$ solves the radial equation with value one at zero and at most $e^\beta$ on the boundary. At radius $r_0=1/(4\beta)$ the same lower holds up to a constant. Indeed the solution times $\cos(\beta y)$ in one more variable is positive harmonic within radius $1/\beta$ about zero and the mean over a ball of radius $1/(2\beta)$ at the new point contains the central ball of radius $1/(4\beta)$. On $r_0\le r\le1$ compare from below with a small constant times
$$
             e^{-\beta}r_0^3(r^{-3}e^{-\beta r}-e^{-\beta}).
$$
The operator $\Delta-\beta^2$ on the first radial term in parentheses multiplies it by $3/r^2+3\beta/r$, and the constant subtraction adds a positive term. The boundary derivative gives (4). In particular the sign and the leading exponential both hold on a whole cap at the other pole.

## 3. The test and the cost of the wrong sign

Write $z$ for the four active links, $o$ for all others. Set $V(z,o)=\frac12\sum h_q$ on the thirteen spatial faces meeting these links. There is the marked face and there are three other faces per edge. With $d_l=e^{-\beta V}$,
$$
       B\psi_j:=T^{-1} f T\psi_j=d_l^{-1} F d_l\psi_j,\qquad
       F=C_{\rm act}^{-1} f C_{\rm act}.                           \tag{5}
$$
Indeed $f$ is the multilinear real part of the quaternion product with conjugations on reversed edges. Substitute $A$ of (2) on its four slots to obtain $F$. All half weights outside $d_l$ commute with it. Multiplying (5) by $T$ proves the identity on the smooth eigenvectors. All maps in (5) preserve joint gauge invariance. In particular $\sum_j p_j\|B\psi_j\|^2=\int e^{2u}d\mu_t$.

For each active edge choose one of its three external staples $g_e=g_e(o)$ in the orientation for which its face costs $1-z_e\cdot g_e$. Write $g$ for this list. Take a small fixed $\delta>0$. Call $o$ admissible if each of the other staples is within chord $\delta$ of its corresponding $g_e$ and $f(g)\ge1-\delta$. On these exteriors take $\phi_o$ the product of four identical smooth nonnegative bumps of support radius $\delta$ centered at $-g_e$, height at most one and positive integral per factor. On the support each of the twelve exterior faces costs at least $2-O(\delta^2)$, whence
$$
 \|d_l\phi_o\|_{L^2(dz)}\le e^{-(12-O(\delta^2))\beta}.               \tag{6}
$$
Choose a small fixed $\rho>0$ and write $U=\{\max_e d(z_e,g_e)<\rho\}$. On $U$, for $\rho,\delta$ small, $f(z)\ge1/2$. Each coordinate derivative of the extension in (2) at a point off its bump is the corresponding coordinate of the point times the same negative normal derivative. Four negative signs cancel. Therefore
$$
       H_o(z):=d_l(z,o) F^*\phi_o(z)
                \ \ge\ \tfrac12 d_l(z,o)e^{-8\beta-o(\beta)}\quad (z\in U).      \tag{7}
$$
All estimates are uniform in the admissible exterior. Outside $U$ we claim
$$
                       |H_o(z)|\le e^{-(8+c_\rho)\beta}                       \tag{8}
$$
for large $\beta$ with $\delta$ chosen sufficiently small **after** $\rho$. In fact (3) on each slot gives a decay cost $(1-\eta)(d(z_e,-g_e)-2\delta)_+$ in units of $\beta$, with a fixed prefactor. Within twice the support radius use the uniform bound from the fixed smooth harmonic expansion in (2). The external faces in $V$ contribute at least $\frac34\sum_e d(z_e,g_e)^2-O(\delta)$. For $0\le a\le2$,
$$
           \tfrac34 a^2+\sqrt{4-a^2}\ \ge\ 2+\tfrac14 a^2.
$$
This follows by bounding the square root below by its chord as a function of $a^2$. One slot has $a\ge\rho$. Take $\delta,\eta$ small enough to keep a strict surplus. No estimate on the sign of a harmonic coefficient at the reversed point has been used.

## 4. Keeping the thermal weight

Let $V\le\epsilon$ define $U_0(o)$, with $\epsilon>0$ so small that it implies admissibility and membership in $U$. Indeed every incident chord is then at most $2\sqrt\epsilon$ and the fourfold product is Lipschitz in the sum of the chords. Set the test to zero off admissible $o$. Pair $\langle d_l\phi_o,B\psi_j\rangle_z=\langle H_o,\psi_j\rangle_z$ with $\langle\mathbf1_{U_0},\psi_j\rangle_z$, integrate $o$ and average with $p_j$. By (6) and Cauchy the absolute result is at most
$$
       e^{-(12-O(\delta^2))\beta}\left(\int e^{2u}\,d\mu_t\right)^{1/2}.
$$
The contribution outside $U$ costs at most (8), again by Cauchy. On $U$ the paired kernel is $K_t(z,o;z',o)=\sum p_j\psi_j(z,o)\psi_j(z',o)$, nonnegative by the projected Wilson path integral. This sign is needed since individual excited vectors can change sign. Spectral summation here is justified also by integrating first, since the partial test maps are bounded on row space and the thermal density has trace one.

Restrict $z'$ to $V(z',o)\le\epsilon/2$ and $z$ to the product of chord balls of radius $1/\beta$ about $z'$. For large $\beta$ these lie in $U_0$. There
$K_t(z,o;z',o)\ge e^{-C}K_t(z',o;z',o)$
by changing the four first-row links in just one spatial half and one temporal step at fixed temporal links. The ball price is at most polynomial, since each Haar ball has mass at least $c\beta^{-3}$. The diagonal gives the ordinary thermal row law. By [TM138 (1)](tails138.md), the probability of the indicated restriction tends uniformly to one. These facts also hold at $t=\infty$ by the finite-volume Perron limit. Thus (7) contributes at least
$e^{-(8+\epsilon)\beta-o(\beta)}$.
For $\epsilon<c_\rho/2$ the discarded part is smaller. Letting $\epsilon,\delta$ be arbitrarily small gives the lower rate 8 for the full moment.

Finally, below $4\beta$ the contribution is at most $1+e^{4\beta}\int e^u d\mu_t\le 1+C e^{4\beta}$. For this last bound [BL132i (5)](band132i.md) applies also to the degree-one mark at $\beta\ge1$ since its shift is at most $\lfloor\sqrt\beta\rfloor$. Use the single-block replacement of [TM138i §1](thermal138i.md) before passing to the positive trace kernel, with no flat projection and $T^{t-1}$, valid also for $t\ge3$. Above $D_0\beta$ the contribution is at most $e^{-D_0\beta/4+C\beta}$ by IM at $a=9/8$. Both bounds pass to the ground input by Fatou. Taking $D_0$ sufficiently large proves (1). It further gives a strictly positive exponential rate for some $a<1$ on the same band, by multiplying the integrand by at least $e^{-2(1-a)D_0\beta}$. The calculation does not give the optimal rate or a positive physical lower edge.

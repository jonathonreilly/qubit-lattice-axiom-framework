# RS184i. A sharp short strip without deleting the spatial crossings

23 December 2026 UTC. OpenAI Codex. Working argument using [LA184i](aspect184i.md) and [RT184i](reflect184i.md). This extends the short-strip result of [FT183i](fourth183i.md) from $n^{57}\log^9(2\beta)=o(\beta)$ to
$$
                     \beta\ge n^{26+\epsilon}                        \tag{1}
$$
for every fixed $\epsilon>0$. The powers describe where the estimates work. There is no lower bound on the necessary coupling here.

Take the ordinary isotropic four-dimensional SU(2) Wilson model, with $n=2j\to\infty$, $a=j-k,b=j+k$, $1\le k=o(n)$, $i=a$ or $b$, $m=2i$, $c=n-i$. Under the changed law take the spatial pins at separation $i$ on period $n$, then two independent $i$-step bridges between them given the pins. Compare with period $m$ split into two such arms. Write $D_i$ for the divergence in this direction and $d_i(h)$ for its mean conditional part on erasing the two prefixes of length $h$ including the common start and their temporal links, retaining both tips and the terminal pin. Use [SL183i §1](loss183i.md) for the exact kernels. We obtain for $1\le h=o(n)$
$$
 \boxed{\displaystyle
      D_i/s^3\sim (8\pi^2/5) k^2 n^{-5},\qquad
      d_i(h)/s^3\sim 8\pi^2 k^2 h n^{-6}.}                          \tag{2}
$$
For each equivalent take the limsup in even spatial side $s$ of the absolute relative error at fixed parameters, then let $n$ grow. Both hold also uniformly at multiples of $2L$ in RT (1). This includes $k=h=1$. The constant $5$ in $n d_i(h)/(h D_i)$ follows. The nonasymptotic order upper $C k^2 h n^{-6}$ per site holds through $h\le i/2$ in the same sense.

## 1. Integrating an indefinite row quadratic

Use RT's $J,L,V,M,N,R$, and its $C_f,C,C_q,\eta,Pz,u^0,D,T_0$. In this section $D$ without a subscript is the row approximation error. On the $2L$ torus put a quadratic $\tfrac12 v^T A v$ on the transverse rows of the eight boxes, possibly with an added constant. Work in the flat frames of RT. The following details justify use with both signs of the statistic. Assume
$$
  -W\le A\le W,\qquad C_f^{1/2} A C_f^{1/2}\le o(1)I
$$
with $W\ge0$. There is **no** small norm assumption on the negative part. First use $v=Pz$ without the deterministic term. If $G_A(B)$ is the log moment of the quadratic at centered covariance $B$, then
$$
       G_A(C_q)\le G_A(C_f)+
       C'\operatorname{Tr}W(C_f-C)+C'\eta\operatorname{Tr} W C_f.      \tag{3}
$$
Indeed on the segment from $C_q$ to $(1+\eta)C_f$ the derivative matrix of $2G_A$ is
$$
          A+A B^{1/2}(I-B^{1/2}AB^{1/2})^{-1} B^{1/2} A\ \ge A
$$
by the Gaussian determinant formula, valid by continuity also at singular covariances. Use RT (5) on the positive increment. For the change from $C_f$ to $(1+\eta)C_f$ diagonalize the free whitened quadratic. Only positive eigenvalues can raise its moment, and their sum is bounded by $\operatorname{Tr} W C_f$. This proves (3).

Including $u^0$ changes the integral by a factor at most $\exp(o(1)(1+T_0^2))$, even with the errors of RT (4). In detail write $Pz=C_f^{1/2}B g$ with $g$ standard in the full Gaussian inputs, $\|B\|\le\sqrt{1+\eta}$. The translated quadratic minus $\|g\|^2/2$ is at most $o(1)T_0^2-\|g\|^2/4$ by RT (3). At its maximizer $g_*$ this bounds the change of log integral from translation by completing the square. The resulting Gaussian has covariance at most twice the original in input units. The error bound in RT (4) adds at most $o(1)(1+T_0^2+\|g_*\|^2)$ to log integral, by splitting off the mean exactly as there. Absorb the last term at the maximizer and retain $o(1)(1+T_0^2)$. This handles even a large negative rotation penalty. The original constant action $-T_0^2/2$ in the exponent pays for these terms.

In applications first replace $u$ by $Pz+u^0$ in the quadratic. For any $0<\tau\le1$ the upper cost is
$$
       C'\tau (Pz+u^0)^T W(Pz+u^0)+C'\tau^{-1}D^T W D               \tag{4}
$$
by Cauchy in $W$. When $\tau^{-1}\|W\|$ is at most a fixed log power use RT (4) on the second term. When $\tau\|C_f^{1/2} W C_f^{1/2}\|=o(1)$ include the first term in (3). Its additional free log moment costs at most $C'\tau\operatorname{Tr} W C_f$ by differentiating in the quadratic and using that the tilted covariance is at most twice the free one.

Thus for a fixed choice of rotations or test matrices the normalized ordinary Wilson moment is estimated on the chart by the product of the normalized free twisted moments times $K(a^c)$, with these errors and $O(J)$ in log, using LA §§2–3 for the measure and ordinary lower bound. Take a supremum over the allowed constant tuples **after** multiplying by $K$. One may sum over $\beta^{O(1)}$ choices at cost $O(J)$. With marks clipped at $nV$ per box the action tail off LA's covering is negligible by increasing its fixed $K$ cutoff. We justify clipping in each application. These calculations concern the full ordinary periodic integral before any conditioning on pins.

## 2. Two retained rows and both tips

Use the notation $l=i-h$ with $0\le h\le i/2$, $\rho,u_\pm,C_i(l),f,F$ in [RP183i §§1–3](pins183i.md). Use the same clipped row test as there with the following change. Keep only modes
$$
                             n\omega\ge n^{-3/8} .
$$
Apply this also to the constant of the log ratio. Use either a single pair with separation $l$, or at $m$ take the half sum over both tips against the terminal pin as in [TT183i §1](tips183i.md) when $h>0$. Denote the one-pair clipped test by $W_l$ and its Gaussian log ratio by $f_l$ here. Set $\theta=1/(nJ)$. Use multiplier $\alpha=-\theta$ on period $n$ and $1$ on period $m$. The following errors, in log moment per box, are
$$
                          o(|\alpha| k^2 N/n^3).                     \tag{5}
$$

For the upper when the inserted cross coefficient is positive, choose a rotation net as in RP §3. When it is negative use the flat rotation along the complementary arm for a single test, along the $l$-arm for each tip in the two-tip insertion. These are upper bounds on the **actual** row function for every chart tuple because its signed extremum is over all rotations. A mesh $\beta^{-4}$ suffices by the principal balls. The absolute quadratic is bounded as forms by $W=|\alpha|\mathcal W$ in RT (7), with large constant, since the two length arguments in the coefficient differences are comparable to $n$. Its upper relative to free precision is $O(|\alpha| k/n)$ by FT §2. Explicitly with diagonal difference $d$ and cross difference $b'$ including the multiplier, rewrite as
$$
 -b'|x-U y|^2/2+(b'-d)(|x|^2+|y|^2)/2 .
$$
Use $|b'-d|\le C|\alpha| k\omega^2 e^{-c' n\omega}$, the free endpoint bound $C n(1+(n\omega)^{-2})$ times energy, and for $b'<0$ telescope along the chosen arm. On the retained modes the same endpoint bound gives $\|C_f^{1/2} W C_f^{1/2}\|\le C|\alpha|(k/n)n^{3/4}$. Take $\tau=k/(n^2 J)$ in (4). Its inverse times $\|W\|$ is $O(J)$. Equations (3)–(4) and RT (7) now cost at most
$$
        C J+C|\alpha|(k/n)N\{\log(2L)/R+\eta+\tau\},
$$
which satisfies (5) since $R=n^2J^2+O(1/n)$, $\eta\le CL J^{1/4}/\sqrt\lambda$, $k\ge1$.

For the resulting free integrals use RT (9) to include the factors $J_t(O)/J_t(I)$ on **all** boxes. Then RP (5) and TT §1 give an upper by the normalized identity moments of the unmaximized tests. Indeed the combined scalar cross coefficients on the corresponding arms stay nonnegative, including after halving. Hence singular values in RP, or the trace expansion over the three retained rows in TT, give the determinant comparison on each mode. Omitted modes have no insertion. Clipping from below can be bounded by adding $e^{-|\alpha| nV}$ for a single test, or with half this exponent per missing tip. Expand over the bounded number of choices. Half-marked integrals at identity are bounded by Cauchy between empty and single full integrals, and a full two-tip log integral is at least $-C k^2N/n^2$ by Jensen. At $n$ use RP (4). Thus all terms introduced by clipping and the discarded action tail fit (5). The $O(J)$ term covers the nets and (2) of RT.

Under the changed law either retained single pair has its ordinary $n$ marginal. Jensen with the negative tilt, using RP (4), gives its expected test per box at least $C_i(l)-o(k^2 N/n^3)$. Indeed $C\theta k^2 N/n^2$ fits, and the omitted modes number $O(N n^{-9/8})$, each contributing $O(k^2/n^2)$. Under the reference, the log moment per box is at most $o(k^2 N/n^3)$ for a single pair, and at most $-H_*+o(k^2 N/n^3)$ for both tips with $H_*$ as in TT (2) **on the retained modes**. Use entropy duality for the whole sum of boxes. For $h=0$ this gives $D_i/s^3\ge C_i(i)/V-o(k^2 n^{-6})$ in the stated limits.

The sum $D_a+D_b$ is exactly the log curvature in LA (1) before dividing by $s^3$. At the larger $L$ here, LA (4) identifies it per site with $6$ times the second difference of $I$ up to $O(J/V)$. Its difference from $2 C_i(i)/V$ is $o(k^2 n^{-6})$. To see the precision, write the integral with integrand $-\log(1-\rho^2)$ using RP §5. In the scaled momenta $np$ this function and its radial gradient bound are $O((k/n)^2(1+|np|)^C e^{-c'|np|})$ by the hyperbolic ratios, extending at zero by the power series. The octant mesh is $\pi/R$, so cube summation by the gradient bound and the coordinate-plane multiplicity error together cost $O((k/n)^2 n^{-3}/R)$. This proves the assertion and the matching upper for each $D_i$. The leading constant follows by LA (1).

Taking the exterior divergence away from $D_i$ gives SL (1) with the improved range, and for both tips
$$
       d_i(h)/s^3\le [C_i(i)-C_i(l)-H_*]/V+o(k^2 n^{-6}) .           \tag{6}
$$
SL (4) gives the first difference equivalent and TT (4)–(5) give $H_*/V\ge(8\pi^2-o(1))k^2 h n^{-6}$ for $h=o(n)$. TT uses nonnegativity outside each fixed annulus, and every such annulus survives our cutoff. This proves the upper in (2).

## 3. Compact frequencies on an ordinary arm

For the lower we need [CF183i (3)–(4)](frame183i.md) with an error $o(n^{-3/2})$ relative to $N$. Here use the readings $Y$ of RT (8) on a fixed finite union of compact annuli in $0<n\omega<\infty$, on one ordinary arm of length $i$ transported to its starting frame. For deterministic real symmetric $B$ of bounded norm,
$$
       E |Y^T B Y-E_I Y^T B Y|\le C N/n^2 .                          \tag{7}
$$
Use an upper limit in $s$ as in (2). The subscript $I$ denotes the identity free Gaussian. The statement also holds for the reflected tiles since their ordinary laws agree by reflection.

For a gauge-invariant upper test take the maximum absolute deviation over common starting rotations, keeping the identity mean fixed. Use multiplier $\alpha=n^{-2}$ and clip the absolute deviation at $K_0 nVJ$ before multiplication for a sufficiently large fixed $K_0$. Thus the total exponent is at most $8 n^{-2}K_0 nVJ$, negligible against the large action cutoff. On the small torus take a rotation net and the two signs. The mesh $\beta^{-4}$ costs $O(J)$ in log by the principal balls and bounded reading maps. Use (3)–(4) with $W$ a constant times $\alpha$ times the squared reading form, and $\tau=n^{-2}$. The reading map on raw rows has bounded norm on the annuli, also with the actual transports, and replacing it by flat readings uses the transported error of RT (3). By RT (8) the costs are $O(J+\alpha R^2+\alpha(\eta+\tau)N)$. The centered free log moment at fixed winding is $O(\alpha^2N)$ since the reading covariance has bounded norm and dimension $O(N)$. The mean differs from the identity mean by $O(N\|O^n-I\|_{\rm F})$ by the two-endpoint covariance comparison and common conditional bridge in CF §2. RT (9) absorbs this linear cost after multiplication by $\alpha$, at price $O(\alpha^2 N)$ by completing the square. The clipped positive test is bounded above by the unclipped one on the chart.

Apply RT (2), then Jensen and divide by $\alpha$. This gives (7) for the clipped variable. On the true large torus its clipping loss is negligible. In a box with internal action at most $C_0 n V J$ the linear energy at the actual roots is $O(nVJ)$ by FT (2)–(4), since $L^2\sqrt{nVJ}/\lambda=o(1)$. The squared readings are bounded by a constant times that energy, by the compact-band spatial mass and telescoping for endpoint evaluation and differences as in RT (8). Choose $K_0$ large enough for this set, including the $O(N)$ identity mean. On its complement the expectation is negligible by CF §1's $\exp(-c nVJ)$ tail for a sufficiently large fixed $C_0$, since the readings are bounded by fixed polynomials on the principal balls. This proves (7) on all the stated sides.

In particular use (7) on a second annulus to estimate the relative rotation from the two pins as in CF §3. The denominator there is comparable to $n N$. Taking the nine entries and projecting to the Frobenius ball gives $E\|\widehat R-R_{\rm arm}\|_{\rm F}=O(n^{-2})$ for either individual arm. Replacing the transported terminal reading by $\widehat R z_{\rm pin}/\sqrt n$ in (7) costs $O(N/n^2)$ by CF's mean and absolute deviation argument. This does not require a joint Gaussian comparison on the duplicate.

## 4. Moving the erased variables

Use exactly the constrained band displacement, temporal compensation and triangular Jacobian of [MV183i (2)–(4)](move183i.md). The number of scalar constraints $O(L^2)=o(N)$ still suffices since $n^3/L\to0$. The arm force in MV §4 times $\sqrt h$ uses just RT (8). Thus (7) gives the MV (5) error $O(N n^{-2}\sqrt h\, k n^{-3/2})=o(Nh k^2 n^{-3})$ for the mean work, and the stated smaller relative error for the quadratic cost. In particular $E Q_{\rm shift}=O(Nh k^2 n^{-3})$ before conditioning, by the compact-band second moments.

Here the action and Haar errors need a new estimate. Use success at linear energy at most $C_1 n V J$ on the two arms together as in MV §3. Failure costs at most $2e^{-c nVJ}$ by CF §1 and the implication from actual to linear energy used above on each ordinary arm. On success the old and new linear energies are $O(MJ)$ by MV (4). On the two arms with endpoints given their combined weights all scaled log coordinates $z'$ then have length at most $C\sqrt{LMJ}$ by the additive tree strips. Thus both sets of coordinates are strictly inside their principal balls. The Haar error is $O(L M^2 J/\lambda^2)$ per box. For any such list the face Taylor remainder in norm is at most $C\||z'|^2\|_2/\lambda$, with squares pointwise. Its ratio to $\sqrt{M J}$ is $o(1)$ by the maximum bound and (1). Hence the action error is bounded by $C\sqrt{M J}\||z'|^2\|_2/\lambda$.

On the original ordinary arms $E\||z'|^2\|_2\le C\sqrt M L^2 J$ by CF §1 and the union bound on the maximum scaled face chord, since each tree strip has length $O(L)$. For the displacement list $\Delta$ alone, $\max|\Delta|\le C\sqrt{L Q_{\rm shift}}$ and $\|\Delta\|_2\le C L^2\sqrt{Q_{\rm shift}}$. The latter follows by Cauchy on each strip within a layer and at most $CL^3$ uses of any face there, including the temporal deviations. Thus $\||\Delta|^2\|_2\le C L^{5/2} Q_{\rm shift}$. Use the sum of twice the two square lists for the moved coordinates. The total expected error on success, including Haar, is at most
$$
 C L M^2 J/\lambda^2+
 C M L^2 J^{3/2}/\lambda+
 C L^{5/2}\sqrt{M J}\, E Q_{\rm shift}/\lambda
             =o(N/n^3)+o(1)E Q_{\rm shift}.                          \tag{8}
$$
Indeed $M L^2=O(n^{16}J^{10})$, $N/n^3\ge n^3$, and $L^{5/2}\sqrt M=O(n^{25/2}J^8)$. All powers have fixed slack by (1).

Now MV §3's partition by the moved boxes costs at most $\log 2$ per box. Crossing faces are unchanged. Only the starting band contributes a determinant. Failure indicators can again be removed from polynomially bounded linear expressions. MV §4's integration by parts in the identity Gaussian gives net work $h/4$ times the projected endpoint score square, up to $o(Nh k^2 n^{-3})$ by (7)–(8). Removing the projection loses at most $O(h L^2 k^2 n^{-3})$ by TT (5). Consequently MV (6) holds under (1), and taking compact annuli to the full radial interval after the scaled liminf gives the lower coefficient $8\pi^2$. This completes (2).

**Scope.** [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round184i.md) and RT for prior work. The same summation as SL (5) and MV §4 applies to adjacent signed losses with (1) at the largest period, space first. No assertion here about the whole width profile, the fixed-coupling tail, a continuum construction or vacuum uniqueness. Independent checks requested.

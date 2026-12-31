# VA316. How a second vacuum would distribute zeros of a two-box Wilson source

31 December 2026 UTC. Same-lineage working argument with [finite controls](vacuum316.py). The Wilson application uses [VP232 §§1–3](vacuum232.md), [VG264 §§1–3](vacuum264.md) and [SH229 §3](shell229.md) with their geometric and limit inputs. No empirical input or independent verification. The required Wilson estimate remains open.

## 1. The source and the test

Use pure isotropic four-dimensional Wilson SU(2), probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. All law comparisons at a given cutoff use the same $0<\beta<\infty$. Write $d=d_\beta(r)$ for the supremum total variation distance on the internal links of $B_r=[-r,r]^4$ between two translation-invariant infinite-volume Gibbs laws. Total variation is the supremum over events.

Take integers $r\ge1$, $N\ge8r+2$. Draw **two independent free** Wilson boxes of side $N$. At each center whose translate of $B_{2r}$ fits, use the tangential links on the outer cubical surface as boundary conditions. Compute the normalized conditional law on the inner $B_r$ by integrating the other interior links as in VP232 §1. Average these probability laws over all $V=(N-4r)^4$ centers after identifying the inner boxes by translation. Let $F$ be the total variation distance between the two resulting averages. The order matters. In particular $0\le F\le1$.

Put
$$
 M(z)=\mathbb E\cosh(zVF),\qquad h=Vt,\qquad
 \lambda=\frac1h\sum_{M(\zeta)=0}\delta_{\zeta/t},\qquad t>0,
$$
counting multiplicity. This is the entire source of one extra fair sign multiplying the **whole** reading. Its complex variable tilts the two-box experiment. The Wilson coupling stays real. Set
$$
 A=\{1<|z|<2\},\qquad
 \eta=\left|\lambda(A)-\frac2\pi\right|,\qquad
 D=1-\frac{\log M(t)}h,\qquad b=C_0\frac{\beta}{Nt}+\frac{\log 2}{h}.
$$
With absolute constants,
$$
 \boxed{\qquad c\eta^2\le D\le 1-d+b .\qquad}                         \tag{1}
$$
Either a deficit or an excess in a **single** annulus suffices for the diameter test below. It permits positive densities of zeros. For a fixed smooth compactly supported weight the analogous lower on $D$ is linear in the discrepancy.

For the right inequality, the restrictions of any two stationary Gibbs laws cost at most $C\beta N^3$ in total log density against the two free boxes. Indeed only incident faces crossing the boundary change and each cost lies in $[0,2\beta]$. Include the two normalizers before averaging over exterior pins. In the product competitor the two mean predictions are the corresponding $B_r$ laws by the Gibbs specification and stationarity. Thus the mean of $F$ is at least their distance. Use $\cosh x\ge e^x/2$, change measure and apply Jensen. Take the supremum over competitors and use $V\ge N^4/16$. This does not pay the probability of either phase in any original mixture.

## 2. Counting zeros with sharp annular boundaries

This section only requires $0\le F\le1$, $V,t>0$. Write
$$
 u(z)=h^{-1}\log|M(tz)|,\qquad v(z)=|\Re z|-u(z)\ge0,\qquad
 \sigma(\phi)=\pi^{-1}\int_\mathbb R\phi(iy)\,dy .
$$
Both $u,v$ are even and $0\le D=v(1)\le1$. Local factorization gives $\Delta u=2\pi\lambda$ as distributions. Indeed each zero of order $k$ contributes $(k/h)\log|z-z_0|$ up to a harmonic summand, and the outward flux of $\log|z|$ across every centered circle is $2\pi$. Also $\Delta|\Re z|=2\pi\sigma$.

On the unit disk put $z=(1+w)/(1-w)$ and apply Jensen at zero to $e^{-hz}M(tz)$. Its modulus is at most one. The mean of $v(z)$ on every $w$-circle centered at zero is at most $D$. Integrating the radii with planar area, passing to the boundary by Fatou and retaining the Jensen zero term respectively give
$$
 \int_{\Re z>0}\!\frac{4v(z)}{|1+z|^4}\,d^2z\le\pi D,\qquad
 \int_\mathbb R\frac{v(iy)}{1+y^2}\,dy\le\pi D,\qquad
 \int_{\Re z>0}\!\log\left|\frac{1+z}{1-z}\right|\,d\lambda\le D .
$$
For the boundary use $z=i\cot(\theta/2)$ and nonnegativity, omitting the single point at infinity. For the last integral use monotone convergence of the disk Green functions. Since the logarithm is at least $2\Re z/|1+z|^2$, evenness gives
$$
 \int_{|z|\le4}|\Re z|\,d\lambda\le25D,\qquad
 \int_{|z|\le R}v\,d^2z\le\frac\pi2(1+R)^4D .
$$
In particular for $\phi\in C_c^2$ supported in $|z|\le R$,
$$
        |(\lambda-\sigma)(\phi)|
          \le \tfrac14(1+R)^4 D\|\Delta\phi\|_\infty .              \tag{2}
$$
For example the weight $(|z|-1)^3(2-|z|)^3$ on $A$, zero elsewhere, has reference integral $1/(70\pi)$.

Direct smoothing of the annulus in (2) would cost two inverse powers of the smoothing width. To save one, let $0<a<1/8$. On the imaginary axis take smooth cutoffs $0\le f_\pm\le1$ as follows.

* $f_+=1$ for $1-a\le|y|\le2+a$ and vanishes outside $1-2a<|y|<2+2a$.
* $f_-=1$ for $1+2a\le|y|\le2-2a$ and vanishes outside $1+a<|y|<2-a$.

Take fixed rescaled transitions with second derivative bounded by $C/a^2$. For either function set $g(x+iy)=(P_{|x|}*f)(y)$, with $P_s(y)=s/[\pi(s^2+y^2)]$ and trace $f$ at $x=0$. This function is harmonic off the axis and its normal derivative from the right is
$$
 g_x(0+,y)=\int_\mathbb R
 \frac{f(y+q)+f(y-q)-2f(y)}{2\pi q^2}\,dq,\qquad
                  \|g_x(0+,\cdot)\|_\infty\le C/a .
$$
Subtract $f(y)$ before taking the derivative by the difference quotient. Split at $|q|=a$ and bound the second difference by $\min(4,Cq^2/a^2)$. The same integrable bound after division by $2\pi q^2$ works for the derivative at $x>0$ by differentiating the kernel. Tangential derivatives extend continuously by convolution. In $3\le|z|\le4$, $g$ and its first derivatives on either side are bounded independently of $a$ by the distance to the support of $f$ on the axis.

Choose a smooth radial $0\le\chi\le1$ equal to one up to radius three and zero beyond radius four. The Laplacian of $\chi g$ consists of a uniformly bounded function supported in the outer ring plus $2\chi(iy)g_x(0+,y)$ times line measure. Pairing with $v$ as in (2) gives
$$
 \left|\lambda(\chi g)-\frac1\pi\int f(y)\,dy\right|\le CD/a .
$$
To justify the pairing, mollify $\chi g$ by a smooth symmetric approximate identity first. The left measures see uniform convergence. On the right the mollifications of $v$ converge locally in area $L^1$ and also in line $L^1$ on the axis. For the latter there are only finitely many local logarithms on a fixed compact set. A translated logarithm at an axial zero has absolute line integral on an interval of radius $\delta$ about the zero bounded by $C\delta(1+|\log\delta|)$ for translations smaller than $\delta/2$, by dropping the transverse distance in the negative part. Elsewhere use uniform convergence.

If $|x|<a/2$ then $\big||y|-|z|\big|\le|x|$. On $A$ the upper cutoff therefore equals one within at least $a/2$ of $y$. Off $A$ the lower cutoff vanishes within that distance. The Poisson tail there is at most $C|x|/a$. For $|x|\ge a/2$ this bound with a larger constant is automatic. Thus
$$
 \chi g_- - C|x|1_{\{|z|\le4\}}/a
 \ \le\ 1_A\ \le\
 \chi g_+ + C|x|1_{\{|z|\le4\}}/a .
$$
Integrate against $\lambda$ and use the first moment off the axis. Both line integrals differ from $2/\pi$ after normalization by at most $Ca$. This gives $\eta\le C(a+D/a)$. Take $a=\sqrt D/16$ for $D>0$, or let $a\downarrow0$ if $D=0$. This proves (1), also with either endpoint convention.

## 3. The fixed-coupling density

At **fixed** $\beta,r$ with $N\to\infty$, $t\to0$ and $Nt\to\infty$, there is an exact pair of limits
$$
             \lambda\ \longrightarrow\ d\sigma
         \quad\text{vaguely},\qquad \lambda(A)\longrightarrow 2d/\pi.       \tag{3}
$$
Here use [VP232 (2)](vacuum232.md), which compares the finite positive tilt to the diameter by a tile argument and a subsequent large-tile limit. At any fixed real $s\ne0$ apply it at $|s|t$, losing at most $\log(2)/h$ for the sign. Thus $u(s)\to d|s|$ uniformly on compact real intervals, since each $u$ there is 1-Lipschitz by the bounded reading. Equivalently this argument can be applied to every decreasing subsequence of $t$ when the input is stated for decreasing $t$.

In the right half-plane $u(z)\le u(\Re z)$. Repeat the area argument on any fixed concentric Cayley disk $|w|\le\rho<1$, using $e^{-hdz}M(tz)$ in place of $e^{-hz}M(tz)$. The expression $d\Re z-u(z)$ is bounded below by $-o(1)$ there and tends to zero at the center. Jensen bounds its integral from above by $o(1)$. Hence $u\to d|\Re z|$ locally in area $L^1$ off the axis by exhaustion and evenness.

To include the axis fix $R>0$, $0<a<1$. On disks of radius $5a$ centered at $c$ the area mean of $v$ is at most $v(c)+5a$ by subharmonicity of $u$. Integrate over centers in $2a<\Re c<3a$, $|\Im c|\le R+a$. Each point in $|x|<a$, $|y|\le R$ is covered by centers of area at least $2a^2$. Thus the integral of $v$ on this strip is at most $25\pi/2$ times the integral of $v(c)+5a$ on the center rectangle. For fixed $a$ the latter tends to $O_R(a^2)$ by the off-axis convergence. Let $a\downarrow0$ to get local area $L^1$ convergence everywhere. Apply the distributional Laplacian, then use positivity and smooth cutoffs to pass to continuous compactly supported functions and the annulus, whose boundary has zero $\sigma$ mass. This proves (3). No rate uniform in $\beta,r$ follows. The moving-cutoff application below uses (1) alone.

## 4. From a deficit in diameter to every raw second norm

Let $\mu$ be **any** stationary Wilson Gibbs law at the comparison coupling, and $\Pi$ conditional expectation on joint translation invariants. For any gauge-invariant square-integrable $f$ in a cube of even side $\ell\le r$,
$$
 (1-d)\operatorname{Var}_\mu(\Pi f)
          \le C(\ell/r)^2\operatorname{Var}_\mu(f) .                   \tag{4}
$$
This only needs the fixed-coupling geometry and angular density of VG264 §§1–2. It uses none of the compact heat bounds of VG264 §3.

Average the translates of $f$ over $r^4$ consecutive placements inside $B_r$, giving $Y$. Then $\Pi Y=\Pi f$. The raw translation measure of the centered reading off the common atom has density at most $C\ell^4(1+(\ell|q|_\infty)^{-2})\operatorname{Var}_\mu f$ by [VG264 (1)](vacuum264.md). The squared multiplier is bounded by $\prod_i\min(1,C/(r|q_i|)^2)$. Substitute $p=rq$ in the integral. The product bound times $1+|p|_\infty^{-2}$ is integrable in four dimensions. Therefore
$$
       \mathbb E_\mu|Y-\Pi Y|^2
              \le C(\ell/r)^2\operatorname{Var}_\mu f .
$$

Take any finite partition by invariant events of positive masses $p_i$. The conditional laws $\mu_i$ are stationary and Gibbs for the same specification. For each finite box translate local approximants of the invariant indicator outside the box, preserving their errors in the original law. This makes the indicator exterior measurable modulo null sets, which preserves the conditional specification. On $B_r$ each pair of restricted laws has a common submeasure of mass at least $1-d$, obtained by taking the smaller of their densities against their sum. For $m_i=\mathbb E_i Y$, integrate $|m_i-m_j|^2\le2|Y-m_i|^2+2|Y-m_j|^2$ against this common measure. Thus
$$
 (1-d)|m_i-m_j|^2\le2(\operatorname{Var}_iY+\operatorname{Var}_jY).
$$
Average with weights $p_ip_j/2$. Take finite invariant partitions whose conditional means approximate $\Pi Y$ in second norm, using simple function approximation. The result is $(1-d)\operatorname{Var}_\mu(\Pi f)\le2\mathbb E_\mu|Y-\Pi Y|^2$, proving (4). No lower probability for a phase or measurable choice of all extreme laws is required.

## 5. Application to the unselected limit

At inverse spacing $m$ take stationary time with temporal links integrated, both spatial half weights and true Perron normalization $R=T/\|T\|$, then the local spatial limit at fixed cutoff. Keep the entire resulting stationary law. Use the same $\beta_m$ for the source. On any such sequence choose $r_m/m\to\infty$, $N_m\ge8r_m+2$ and $t_m>0$. A sufficient condition for simplicity is
$$
        b_m=o(\eta_m^2),\qquad (r_m/m)\eta_m\longrightarrow\infty .   \tag{5}
$$
A fixed positive discrepancy at $\beta_m\asymp\log m$, $r_m=\lceil m\log m\rceil$, $N_m=\lceil m^2\rceil$, $t_m=m^{-1}$ would suffice. These are test parameters only. The auxiliary boxes require no comparison of the spatial limit to a torus at these sizes. Alternatively for a fixed smooth weight in (2) replace $\eta_m^2$ in the first condition by its absolute discrepancy and $\eta_m$ in the second by the square root of that discrepancy.

For a centered gauge-invariant future reading in a box of width $\ell=O(m)$ with bounded raw second norm let $V_m f$ denote the reflected vector. By (1), (4) and the atom identity and positive-band estimate of VG264 §2, on (5) one has eventually
$$
 \left\|1_{[0,E]}(-m\log R)V_m f\right\|^2
 \le C\left[(\ell/(r_m\eta_m))^2+(\ell E/m)^2\right]\|f\|_2^2 ,
                   \qquad E>0.                                    \tag{6}
$$
Here $R$ denotes the induced positive axial contraction on the stationary limit. A forward buffer preserves the atom and can only decrease the positive contribution. The second term uses the reflection and coordinate-swap geometry and the cone bound. It is essential for positive eigenvalues approaching zero.

Pass to fixed positive-delay translated Grams on one common subsequence, or to the [SH229 §3](shell229.md) all-family buffered completion at a fixed free ultralimit. At delay $T$ the remaining energies contribute at most $e^{-TE}\|f\|_2^2$ up to mesh rounding. Take the cutoff limit first, then $T\to\infty$, then $E\downarrow0$. Thus every such centered generator is orthogonal to the full kernel. With constants and these generators total, the kernel is one-dimensional. For the all-family space each family may have its own finite raw bound and fixed physical support. The conclusion also holds on any invariant matched subspace generated this way and containing constants.

There is also a quantitative converse obstruction. If the completion has a second invariant, totality gives a centered generator with nonzero projection on it. By the atom identity and the positive-band estimate without (5), the squared projection on the kernel equals the limiting $\operatorname{Var}(\Pi f_m)$ for the raw generator, by the same order of limits. Indeed at every cutoff the difference between the centered correlation at delay $T$ and that variance lies between zero and $C\|f_m\|_2^2[(\ell E/m)^2+\exp(-\lfloor mT\rfloor E/m)]$. Thus no convergence of the atom masses has to be assumed separately. The variance stays bounded below on a tail or on a set in the chosen ultrafilter. Hence (4) and (1) force
$$
       1-d_{\beta_m}(r)\le C_f (m/r)^2,\qquad
       \eta\le C_f m/r + C\sqrt b                                      \tag{7}
$$
for **all** $r$ at least the support width and all admissible $N,t$ on that set. Constants may depend on the surviving family. The argument imposes no minimum phase weight.

### Matching common observables across laws

For (5) take any two stationary Gibbs laws at the same cutoff and let $p,q$ be their densities on a cube of side $\ell=O(m)$ against product Haar. Then
$$
    \int(\sqrt p-\sqrt q)^2\le
    \int\frac{(p-q)^2}{p+q}
       \le C\big(\ell/(r_m\eta_m)\big)^2 .                              \tag{8}
$$
As in [VG264 §4](vacuum264.md), use their equal mixture and $f=(p-q)/(p+q)$, assigning zero at a common zero. The densities are gauge invariant by local gauge changes in the specification. The mean of $f$ in the mixture vanishes and its second moment is half the middle integral. Its two separate means differ by that integral. The two Radon–Nikodym derivatives of the full laws against the mixture are invariant by stationarity. Their difference has modulus at most two, so the squared mean difference is at most $4\operatorname{Var}(\Pi f)$. Apply (4) in the mixture and (1). The first inequality is pointwise.

For a common local reading $g$ with bounded second norm under one law and $\|g\|_\infty=o(r_m\eta_m/m)$, the two second norms differ by $o(1)$ by the triangle inequality applied to $g\sqrt p,g\sqrt q$. Apply this to sums with reflections and fixed physical translates and polarize. Thus all fixed reflected Grams and means transfer along the **same** subsequence. Each product retained as a reading must obey both norm conditions. One may enlarge an odd support width by one lattice unit to use the even-cube estimate. In (7) the range below the enlarged support is automatic by increasing the constant. This comparison does not assert transfer of every singular raw family.

On the [UV235 §§1–3](outside235.md) run, **given** its construction and uniform matching inputs, the same-law fixed-stage columns have a positive Gram on $[1,2]$ for $\ell_j H$ by UV235 (6) for sufficiently large fixed $j$. Their raw bounds depend on $j$, which stays fixed during the cutoff limit. If (5) holds on that run the simple-vacuum space therefore has a nonstatic vector, and (8) transfers the fixed-stage bounded products using common representatives. Centering and normalization by their own moments give the same limits whenever their fixed-stage denominators are bounded away from zero as in UV235 §2. This gives no identification of the finite-radius columns with native interacting fields or proof of totality in a separate candidate continuum theory. Simplicity does not give exponential decay at positive energies.

### Optional change of reference at a smaller boundary price

On the additional [PM295 (1)](pins295.md) collar and heat inputs, take odd $N$ and choose its pin radius parameter $R=(N+3)/2$ so that $B_{R-2}$ has side $N$. Use two independent draws from its one common finite mixture of **normalized** pinned Wilson laws on this inner box in place of the two free boxes. Compute exactly the same $F$ and form the new $M$ and $\eta$. The diameter comparison now holds with
$$
             b'= C\beta/(N^{20/17}t)+\log(2)/h
$$
for sufficiently large $N$, $\beta\ge2$. Indeed each competitor is dominated pointwise by this reference at log cost at most $C\beta R^{48/17}$, to be paid twice and divided by $h\ge N^4t/16$. The competitor still has the same conditional predictions. Thus (1), (2), (4)–(8) apply with this replacement wherever the boundary term is used. This does **not** give the smaller price for the original free sampling law. The fixed-coupling identity (3) above was stated for the free experiment.

[ZE296 §3](zeros296.md) used the pin mixture and a count polynomial with a shared observable index, measuring an average across scales near one. Here the test uses the distance of two entire averaged conditional distributions and counts at just one annulus of their signed Laplace transform. The conditional laws are inputs. One pair of boxes supplies one value of $F$, not $V$ independent draws. For example at purely imaginary argument independent averaging of $k$ such pairs has absolute mean square error at most $1/k$ by boundedness of the cosine. This gives no uniform relative error near zeros and no root count from a finite sample.

## 6. Controls and failure modes

These are comparisons for the inferences in the proof. None asserts a Wilson realization.

* A frozen binary label with two possible pure laws has diameter one. If the two independent reference samples have label probability $p$, the conditional inner laws are their point masses. Then $F$ is the disagreement bit of parameter $a=2p(1-p)$ and $M(z)=1-a+a\cosh(Vz)$. For $0<p<1$ its zeros satisfy
$$
      V\zeta=\pm\operatorname{arcosh}((1-a)/a)+(2k+1)\pi i ,
                            \qquad k\in\mathbb Z .
$$
  At $p=1/2$ the two lists coincide and both multiplicities must be counted. If $h\to\infty$ and $\log(1/a)=o(h)$ the density in (1) tends to $2/\pi$. At $a=e^{-3h}$ the annulus eventually has no zeros, but the log cost of representing the rarer phase in the reference is now of order $h$. This violates the cheap comparison used in (1), even though $F$ still takes only two values. The prior of a rare invariant in the **target** law can be arbitrarily small when the comparison reference remains balanced.
* For a spin analogue, take independent stationary binary reset chains in the time direction at each spatial site. Use $J_m$ independent channels with stationary masses $\pi_j$ positive on both states and retentions $\rho_j=e^{-E_j/m}$ for $E_j>0$. Write $\rho_*=\max_j\rho_j$ and $p_*=\min_{j,x}\pi_j(x)$. In each column the conditional law on $[-r,r]$ given endpoints $a,b$ at $\pm2r$ has density against its stationary restriction
$$
 \frac{L_r(a,X_{-r})L_r(X_r,b)}{L_{4r}(a,b)},\qquad
 L_n(x,y)=1+\rho_j^n(1_{\{x=y\}}/\pi_j(y)-1).
$$
  This follows by taking powers of the reset matrix. The product over $(2r+1)^3J_m$ columns and channels has log density bounded in absolute value by $C(2r+1)^3J_m\rho_*^r/p_*$ when $\rho_*^r/p_*\le1/2$. At each fixed $m$ choose $r_m$ sufficiently large that this bound tends to zero and $r_m/m\to\infty$. Then $F=o(1)$ uniformly for the analogous inner conditional readings, and Jensen at radius four gives $\lambda(A)\le4\|F\|_\infty/\log2=o(1)$ for every $t$. The boundary error for this spin analogue can be made arbitrarily small by enlarging the exterior box at each fixed cutoff.
* With $J_m=m$ and balanced channels, take $E_j=1$ throughout or $E_j=2^{-j}$. For the fixed-channel limit on one column, products of finitely many distinct centered unit signs form an orthonormal basis, with energy the sum of their $E_j$. They span by finite-coordinate approximation. Both vacua are simple. The first spectrum has an edge and the second has energies down to zero. Both pass the same annulus test. In the second example an enlarged all-family space admits an additional vacuum by taking channel index $j=m$.
* More directly take one channel with $E_m\downarrow0$ arbitrarily fast and any stationary rare mass $p_m\downarrow0$. Its centered indicator divided by $\sqrt{p_m(1-p_m)}$ has unit raw norm and correlation tending to one at every fixed physical time. It violates the positive-band estimate in (6) at $E=E_m$ for a reading on one time slice even though the box test can pass. Tensoring with a fixed energy-one channel gives unit columns with correlation $(1-\epsilon_m^2)e^{-T}+\epsilon_m^2 e^{-E_mT}$ at mesh times, for arbitrarily small nonzero $\epsilon_m$. At fixed cutoff a normalized late wait still isolates the slow mode. Thus the angular input cannot be dropped, and small absolute overlaps on a chosen subspace do not give relative contraction for all waits.

## 7. Sources and decision

Compare Marek Biskup, Christian Borgs, Jennifer T. Chayes, Logan J. Kleinwaks and Roman Kotecký, [Proposition 2.4, (2.20)–(2.22)](https://arxiv.org/pdf/math-ph/0304007#page=12) and [§4.3, (4.32)–(4.47)](https://arxiv.org/pdf/math-ph/0304007#page=32). On a two-phase arc their comparison equations have roots spaced by increments $2\pi/L^d$ in the relative argument. They use the tangent derivative and the two-root count error in (4.46) before shrinking the observation disk. We use no analytic phase decomposition or location theorem. Here a bound on a single real tilt controls the imaginary-axis discrepancy of an artificial signed source at a moving scale. Searches on main and open PRs for Wilson vacuum zeros, Laplace zero-free vacuum and Lee–Yang zeros returned no matching proof. Compare the real pressure test of VP232 and the complex **coupling** test [ZF315](zeros315.md), which concerns a different analytic variable and the slowest finite-side level.

**Decision.** Test (5) or (2) on the same real trajectory as the unselected match. A proof must control the conditional inner laws after averaging, including the normalizers. A count near saturation gives no conclusion in the moving regime. The real pressure deficit of VP232 remains available and the zero test does not show that the coupled reading is easier to estimate. The sufficient discrepancy, total interacting identification and positive physical edge remain open.

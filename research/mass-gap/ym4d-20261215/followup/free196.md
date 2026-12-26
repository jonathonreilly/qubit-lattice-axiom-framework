# FM196. The equality count on two massless free fields

26 December 2026 UTC. A continuum comparison system for [MV196](match196.md) and the [TS196](stack196.md) private signs. It passes the compact loss ratio, misses the absolute compact pressure margin at every aspect, and fails the smaller equality-count information upper on a single bounded local difference. The oscillator at zero spatial momentum is omitted throughout. This choice permits the usual time reflection and Gaussian bridges. No spatial reflection theorem for this prescription, or identification with Wilson theory, is used.

## 1. Compact spectral data

Take two independent real massless scalar fields on the three-torus of physical side $D$. The positive modes have frequency $|k|$ at $k=2\pi n/D$, $n\in\mathbb Z^3\setminus\{0\}$. Each pair $\pm n$ counts two real oscillators per field. Write $c=2\pi/D$. Relative to the infinite-volume reference, use Abel subtraction of the zero-point energy. The excess of bulk over compact ground energy, per unit time, is
$$
       d_D=\frac{Z}{\pi^2D},\qquad
       Z=\sum_{n\ne0}|n|^{-4}.                                     \tag{1}
$$
Indeed the two half energies add to one. With Fourier integration $d^3k/(2\pi)^3$ the transform of $e^{-a|k|}$ is $a/[\pi^2(a^2+|x|^2)^2]$ by radial integration. Differentiate in $-a$, giving $(3a^2-|x|^2)/[\pi^2(a^2+|x|^2)^3]$. Periodization of this integrable transform converges absolutely and uniformly on a compact cell by its fourth-power tail. Its Fourier coefficients are the original exponentially cut off values divided by $D^3$. Evaluating at zero and removing the bulk term gives minus $D^3$ times the sum over $x=Dn\ne0$. Send $a\downarrow0$ by summable domination.

The first shell in max norm contributes $6+3+8/9$. Shell $r\ge2$ contributes at most $(24r^2+2)/r^4$. Hence
$$
                   .15<\kappa=d_D/c=Z/(2\pi^3)<.42 .
$$
For temporal period $b$ the compact log heat above the Perron term is $G_b=-2\sum_{n\ne0}\log(1-e^{-bc|n|})$. At $x=bc>0$ the compact excess over bulk is at least
$$
       b d_D+G_b\ge .15x+12e^{-x}\ge .15(1+\log80)>\log2 .        \tag{2}
$$
For the original spatial side $L\to\infty$ take circumference $H\asymp\log L$. Its pressure approaches the same bulk reference. Indeed (1) divided by $L^3$ is $O(L^{-4})$, and the thermal pressure is $O(H^{-4})$ by expanding the logarithm and summing $\sum_{n\ne0}e^{-y|n|}\le C y^{-3}$ by shells. At each fixed $D$ choose $H_0\to\infty$ with $H_0/H\to0$. Then the continuum version of MV196 (1) tends to $d_D$, since both compact heats vanish. Now let $D\to\infty$. The normalized loss over one unit is $1-e^{-c}\sim c$. These are precisely the scalar tests in physical units. Equations (1)–(2) compare spectra and pressures, without importing a finite-lattice spatial inequality into this zero-mode prescription.

## 2. A local mark and its prediction

Use just the first field, a real test $f\in C_c^\infty(\mathbb R^3)$ with $\int f=1$, and the translated periodization $g_x$ of $g=\partial_1 f$. Write $Y_x(t)=\phi_t(g_x)$. Now use the full time stack of TS196. In physical units take $D=H^{1/2}$. By (1) and the thermal pressure estimate,
$$
  \theta=D^3[p(H,D)-p(H,L)]=Z/(\pi^2D)+O(D^3/H^4+D^3/L^4) .
$$
Thus TS196 allows $u\asymp H^{1/4}$ and $W\asymp H^{7/8}$. Take $r=H/8$, $l=H/4$ and put $r_i=r-4ku$ for $0\le k\le\lfloor W/(4u)\rfloor$ at each spatial site of a regular torus grid of pitch $2D$ with $\lfloor L/(2D)\rfloor$ sites per coordinate. List the $N=L^{3+o(1)}$ marks in increasing time with any fixed tie order. At each location take
$$
          F_i=\tfrac12[\sin Y_{x_i}(r_i)-\sin Y_{x_i}(r_i-\Delta)]
$$
for $\Delta=1$. Draw private signs $S_i$ of means $F_i$, and predict by $p_i=E[S_i\mid X_0,S_{<i}]$, with the full pin at zero. Then
$$
  \sup_i E p_i^2\le C\big[H^{-4}+
               (u^{-4}+(1+W/u)D^{-4})^2\big]=o(1).                 \tag{3}
$$

The single-oscillator periodic covariance at separation $t\in[0,H]$ is
$\cosh(|k|(H/2-t))/(2|k|\sinh(|k|H/2))$, obtained by summing the free exponential images. Projecting either time onto its value at zero therefore gives, after smearing, variance bounded by
$$
 C L^{-3}\sum_{k\ne0}(|k|+H^{-1})e^{-b H|k|}=O(H^{-4})
$$
for a fixed $b>0$, by $|\widehat g(k)|\le C|k|$ and the same shell sum. The residual Gaussian has Dirichlet time covariance on $(0,H)$ because conditioning the Green function at zero subtracts its rank-one boundary value and leaves the same interior inverse equation. Its on-site two-time covariance tends to a strictly positive matrix with diagonal $C(0)$ and off-diagonal $C(\Delta)$, where
$$
 C(t)=\int \frac{|\widehat g(k)|^2 e^{-t|k|}}{2|k|}
                                      \frac{d^3k}{(2\pi)^3}.       \tag{4}
$$
Indeed the extra images cost $O(H^{-4})$ by the same estimate, and the free sums converge by Riemann approximation and rapid decay. Here $0<C(\Delta)<C(0)$.

For different spatial centers at displacement $z$, each conditional covariance entry costs at most
$$
                    C_f\sum_{n\in\mathbb Z^3}|z+nL|^{-4}.
$$
To verify it, integrate the heat kernel product of the Dirichlet time interval and spatial torus over heat time $v>0$, the inverse by the eigenfunction expansion. The omitted spatial constant is killed by $g$. The Dirichlet factor at time difference $b$ is at most $(4\pi v)^{-1/2}e^{-b^2/(4v)}$ by comparison with the free line. Move both spatial derivatives to the Euclidean Gaussian in each spatial image. Its second derivative is bounded by $C v^{-5/2}\exp(-|z+nL|^2/(C v))$ after allowing both fixed smearing supports, for $D$ sufficiently large. Integration proves the bound. The total at other sites for one layer is $O(D^{-4})$ by packing the lifted centers in three-dimensional shells of width $D$. At the same spatial site, distinct layers $k,k'$ are separated in time by at least $2u|k-k'|$ even with the difference mark. For the central image retain the time exponential and use the spatial derivative bound $C v^{-5/2}$. Integration gives $C/(u|k-k'|)^4$. All other images there cost $O(L^{-4})$ per layer. Thus the absolute row sum outside the on-site two-time block is $O(u^{-4}+(1+W/u)D^{-4})=o(1)$ over the **whole stack**. The covariance matrix for any set of earlier pairs after conditioning on the pin has inverse norm bounded uniformly, by the on-site lower bound and this row estimate. The current cross row has Euclidean norm at most the same row estimate.

Gaussian regression onto the pin and all earlier two-time values now costs at most the right side of (3) in prediction variance. For a sine the conditional expectation is the sine of the predicted mean times the exponential of minus half the residual variance. Its absolute value is bounded by the absolute predicted mean. The private coins add no information given the earlier values. Conditional contraction proves (3). The estimate holds uniformly across choices of the layer time in the indicated interval.

## 3. The private count detects the failure

Let $U_i=S_i-p_i$, $D_i=F_i-E[p_i\mid\text{field}]$. Write $B_{D_i}(t)$ for the return with empty gap $t$ after $r_i$. The predictor only uses the field through $r_i$. Mirror the experiment by $t\mapsto 2r+l-t$, so the individual gaps are $l_i=l+2(r-r_i)$. Use independent coins on the reflected side, and then independent signs with respective means $U_i/2,U_i'/2$. Each side separately consists of independent fair signs by sequential conditional centering. If $K$ counts agreements across the sides, then
$$
 E K/N=1/2+\bar B(l)/8,\qquad
 \bar B(l)=N^{-1}\sum_i B_{D_i}(l_i),\qquad
 D_{\rm KL}(\mathcal L(K)\Vert\operatorname{Bin}(N,1/2))
                         \ge N\bar B(l)^2/32 .                      \tag{5}
$$
The mean follows by conditional independence of coins. Exponential tilting the binomial to the actual mean and binary Pinsker give the lower bound. No independence between sides is used.

For fixed $t>0$ equation (3) and raw Cauchy give the same limit for $B_{D_i}(t)$ as for the marks alone, uniformly in $i$. The Gaussian sine formula makes this limit
$$
 \frac{e^{-C(0)}}4\{\sinh C(t)-2\sinh C(t+\Delta)
                                 +\sinh C(t+2\Delta)\}.
$$
Every odd power in the expansion is a positive Laplace transform by (4). Retain the linear term. Its second difference inserts $(1-e^{-\Delta|k|})^2$ into (4). Integrate on $1/t\le|k|\le2/t$ with $|k_1|\ge |k|/2$ and $|\widehat f|\ge1/2$ for large $t$. This gives a lower bound $c_f t^{-6}$ for every sufficiently large fixed $t$, with $c_f>0$ depending also on $\Delta$.

Each residual return is log convex over $0\le t\le H-2r_i$ by the positive time transfer on the circle, and $B_{D_i}(0)\le1$ by raw contraction and $E U_i^2\le1$. For infinitely many modes, approximate each bounded slab function in raw $L^2$ by conditional expectations on finitely many oscillators on its slab. Their returns converge at each gap by raw Cauchy, preserving the log convex inequalities. Each finite oscillator system has the positive Ornstein–Uhlenbeck transfer with eigenvalues $e^{-t\sum n_k|k|}$, or equivalently its symmetric Gaussian kernel with the two end weights. The thermal return is a positive sum of exponentials in the inserted gap.

Here $2r_i+l_i=2r+l\le H$ and $l_i\le l+2W=O(\log L)$. For any $\epsilon>0$ choose $t$ fixed with $c_f t^{-6}/2>e^{-\epsilon t}$. Eventually
$B_{D_i}(l_i)\ge B_{D_i}(t)^{l_i/t}\ge e^{-\epsilon(l+2W)}$ for every entry. Hence (5) costs at least $L^{3-o(1)}$ in the sense of lower logarithmic exponent three. It is at most $N\log2$ since every reference count probability is at least $2^{-N}$. This failure holds for the whole stack with the same prefix rule. It does not extrapolate a fixed-time free-field formula to a growing time.

[Finite controls](free196.py) use elementary shell bounds, Dirichlet Gaussian regression and an explicit equality-count law. The controls use floating point with Python 3 and NumPy, flags `-B -W error`. The argument is a comparison on the specified free system. No independent or formal verification.

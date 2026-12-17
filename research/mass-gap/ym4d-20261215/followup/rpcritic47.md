# PC47. Clipping the change of a Wilson plane

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, rpcritic47. Fresh same-family reading of [RP47](rect47.md), [CP47](plane47.md) and [SL47](lag47.md) at [24b21d33](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/24b21d33760ca0aebd9414447609fb7cdbce11a3). Working proof using the diagonal transfer of [DT40 §2](diagonal40.md), [GA30.3](activation30.md) and the repeated-coordinate estimate of [ZC46 §2](zcritic46.md). No independent check or formal verification.

## 1. The finite statement

Use the ordinary isotropic Wilson SU(2) measure in four dimensions with probability Haar, half trace, $\beta>0$. Start with CP47, periods $(2n,2n,p,2n)$ in $(0,x,y,z)$. Write $B=(2n,p,2n)$, $R$ for the ordinary physical time transfer divided by its actual Perron top on $B$, $Z_i(B)=\operatorname{Tr}R^i$. Use even $n,p,d$, $p>2d+2$, $d\asymp m$, $m\to\infty$, $L=n/m\to\infty$. The real gauge-invariant mark $|F|\le1$ has endpoints in $[0,d]\times[-d,d]^3$. Take the mean $G$ of its translates on an $r\times r$ grid in $x,z$ of even pitch $p_0\asymp m$, $r\ge1$, $rp_0\le n/2$. By translation invariance take the first anchor at the origin. These are copies on one field.

To state the interface also allow time period $2bn$ with integer $b\ge1$, the same spatial sides and ordinary periodic law $Q$. Suppose each of the four diagonal readings in $e_0\pm e_i$, $i=x,z$, has the following properties.

* The levels are $t\pm x_i$ modulo $2n$ with $n$ two-level steps, a positive semidefinite transfer with nonnegative kernel dominating bounded marked insertions as in DT40, and a unitary closing translation.
* The unshifted diagonal trace divided by the actual raw partition is at most $\mathcal D$, with
  $\mathcal D\ge Z_{bn}(B)/Z_{2bn}(B)\ge1$.

At $b=1$ these are the CP47 §2 inputs with $\mathcal D=D_B=Z_n(B)^2/Z_{2n}(B)$. Indeed the unshifted skew periods in the selected plane are $2n(e_0\mp e_i),n(e_0\pm e_i)$. Reading in time drops a unitary. Reading the resulting spatial length $4n$ as two multiples of $2n$ bounds the raw trace by the square of the raw partition at time $n$ on $B$. The real denominator has time $2n$ on $B$, so the Perron powers cancel. In the general interface a price $Z_n(B)^{2b}/Z_{2bn}(B)$ also covers the stated ordinary time cost by monotonicity and $Z_n(B)\ge1$. The proof below only needs these inputs.

Put $K=(r^2/(bL))^{1/3}$. For fixed $0<\delta<1$, every even $0\le\ell\le bn$, and $K$ sufficiently large,
$$
   \boxed{\displaystyle
   Q(|G-U_0^\ell G|\ge\delta)
     \le C_\delta (1+bL)\mathcal D\, e^{-c_\delta K}.}                \tag{1}
$$
Constants depend only on $\delta$ and fixed pitch and support bounds. Here $U_0$ is a single time translation. There is **one** price $\mathcal D$. The time trace and the diagonal trace bound two different terms in a probability sum. The estimate applies to grid planes and even lags, a restriction from the more general CP47 second moment. No heat upper is assumed to prove (1).

## 2. All moments of a short difference

Let $G_+,G_-$ be the even and odd parts under time reflection about $d/2$, reversing time links. Write $h=8d$. For any **even** $h\le s\le 2h$, put $U=U_0^s$, $\Delta=1-U$. For either sign and every integer $v\ge1$,
$$
            Q|\Delta^8 G_\pm|^{2v}
                  \le \mathcal D (C v/r)^{2v}.                       \tag{2}
$$
This is the one-pool count of ZC46 with two axes. Here are the details to track its power, projection ties and price.

First suppose the pitch is a sufficiently large fixed multiple of $d$. Expand $2v$ grid labels independently **before** the field expectation. Fix their ordered list. For one axis $i$ use
$$
 \Delta^8=((1-A_+)+A_+(1-A_-))^8,
       \qquad A_\pm=U_{e_0\pm e_i}^{s/2}.
$$
In the expansion before either diagonal estimate, keep the two commuting difference factors in each binomial term. For each term and label $a$, let $k_a$ be the number of plus differences, with $8-k_a$ minus differences. In the plus reading keep only the plus differences on singleton projected levels. Expand other differences into shifts, grouping ties as a single insertion. All resulting shifts and base supports fit a slab of common integer width $w=O(d)$ in transfer units about the anchor, including both orientations of $F$. All anchor levels can be taken even. The label's nearest other grid distance in this coordinate, cyclic on the $r$ indices, is $D_a$, zero at a tie. The actual spacing is at least $p_0D_a$ levels, hence at least $p_0D_a/2$ transfer steps. The same holds for the minus reading at the original anchors.

For clarity the singleton bound uses complex displacements of radii $c p_0 D_a$ in transfer steps at the corresponding slabs, with $c>0$ small. The two adjacent gaps change by opposite amounts, with simultaneous shifts telescoping. Large pitch ensures positive real gaps greater than $2w$ and room for all eight displacements of stride $s/2$ inside the half radii. A seam can be placed in an empty gap. For the largest dyadic $q\le n/w$ reserve $n/q-w<w$ from each following gap. GA30.3 bounds each padded slab in Schatten $q$ norm by $W^{1/q}$, $W$ the plain diagonal trace. For the remaining gaps of real length $u$ use Schatten $n/u$ norm at most $W^{u/n}$. The reciprocal exponents sum to one. Imaginary powers are contractions and the closing translation is retained. Thus the normalized holomorphic bound is $\mathcal D$. Integer displacements give the actual shifted insertions. Cauchy and integration of each retained derivative give, after the bounded coefficient costs, at most
$\mathcal D C^{2v}\prod_a(1+D_a)^{-k_a}$.
With a single occupied level every label is tied and the trivial bound suffices. Real gap positivity gives holomorphy by spectral calculus. The Gaussian split of DT40 works with these spectator lengths because a private standard normal is attached to each crossing plaquette and the internal paths share ordered endpoints.

The minus estimate on the **same binomial term**, now expanding the plus differences into ordinary translates, has exponent $8-k_a$. Their geometric mean gives exponent four per label. After summing the expansions use the geometric mean of the two axis bounds on the original product. This gives exponent two in each coordinate, with a single factor $\mathcal D$.

In each axis, for $2v$ independent uniform indices the expectation of $\prod_a(1+D_a)^{-2}$ is at most $(Cv/r)^v$. For $v>r$ use one. Otherwise order cyclically with at most $r(2v-1)!$ starts and label orders. Use the sum of the two incident gap weights for each nearest factor. Each term uses at least $v$ distinct gaps since each serves at most two labels. Keep $v$ of them and sum freely at bounded cost per gap. At most $\binom{r+v-1}{v-1}$ choices remain for the other gaps. Divide by $r^{2v}$ and use $(2v-1)!/(v-1)!\le (2v)^v$. Ties only add overcounting. The coordinate lists of grid indices are independent, giving the square of this estimate. This proves (2). For smaller pitch split each coordinate into residue classes modulo a sufficiently large **fixed** integer. Each nonempty subgrid has coordinate sizes comparable to $r$ with constants depending on this integer. The proof applies with the two sizes separately, since the actual span is unchanged and the wrap gap suffices. Convexity on recombining proves the same bound with an adjusted $C$.

## 3. Recovering the first difference with no loss in moment order

For a real gauge-invariant variable $f$ in one time half, let $\theta$ reflect through its boundary slice on the circle. Conditional on the two opposite slices the halves are independent and identically distributed after this reflection. This follows by splitting the Wilson weight into the two slabs, retaining the common tangential links. If $a$ is the conditional mean of $f$ on these slices, conditional expectation gives for $1\le P<\infty$
$$
   \|f+a\|_P\le\|f+\theta f\|_P,\qquad
   2\|a\|_P\le\|f+\theta f\|_P,
   \qquad \|f\|_P\le\tfrac32\|f+\theta f\|_P .                      \tag{3}
$$
The first inequality conditions on the first half, the second only on the cuts.

Apply (3) to $f=\Delta G_+$ at the cut $(3s+d)/2$. The mark anchors $0,s$ map to $3s,2s$. Hence
$f+\theta f=(1-U)(1-U^2)G_+$ and
$\|\Delta G_+\|_P\le3\|\Delta^2G_+\|_P$.
Apply (3) to $f=G_-$ at the cut $(s+d)/2$. Now $f+\theta f=\Delta G_-$, so $\|G_-\|_P\le(3/2)\|\Delta G_-\|_P$. Both cuts are integer slices, the opposite cut is $bn$ away, and all base marks lie strictly in the required halves since $s>d$ and $bn\gg d$. This is where even lags at the short step are used.

For either sign put $a_i=\|\Delta^i G_\pm\|_P$. For every integer $N\ge1$,
$$
           a_{i+1}\le 2a_i/N+(N-1)a_{i+2}/2.
$$
Indeed average the first $N$ translates of $\Delta^{i+1}G_\pm$, telescope, and bound each error by its translation count times $a_{i+2}$. Whenever $a_i\le C_i a_{i+1}$ take $N=\lceil4C_i\rceil+1$ and absorb the first term. Iterating a fixed number of times costs a constant uniform in $P$, even for growing $v$. With (2) this proves
$$
 \max\{Q|\Delta G_+|^{2v},\, Q|G_-|^{2v}\}
           \le\mathcal D(Cv/r)^{2v}.                                \tag{4}
$$
In particular each of the two absolute values reaches or exceeds $u>0$ with probability at most $C\mathcal D e^{-c r u}$, by choosing $v=\lfloor ru/(2C)\rfloor$ when this is positive and using the trivial probability bound otherwise. No contact identification of overlapping time slabs is needed.

## 4. Clipped consecutive increments

For $0<u\le1$ write $\phi_u(x)=\max(-u,\min(x,u))$ and define
$$
           J=\phi_u(G_+-U_0^hG_+).
$$
The insertion is in a slab of width $w=h+d$. It is odd under reflection through $w/2$, since that reflection interchanges the two even readings. Write $T_\lambda$ for the operator of the insertion $e^{\lambda J}$ divided by the true Perron value to power $w$, for real $\lambda$. In the ordinary time Hilbert space,
$$
 T_\lambda=B_0+\lambda A+E_\lambda,\quad B_0=R^w,\quad
 A^*=-A,\quad \|A\|\le u,\quad
 \|E_\lambda\|\le \tfrac12 e^{|\lambda|u}\lambda^2u^2 .
$$
The adjoint is reflection, including the two boundary half weights. The norm bounds follow from pointwise kernel domination by the corresponding scalar bounds times the nonnegative kernel of $R^w$. The same bounds hold after conjugation into stationary coordinates.

For a unit vector $x$, $0\le B_0\le I$ gives
$\|(I-B_0)x\|^2\le1-\|B_0x\|^2$.
In $\|(B_0+\lambda A)x\|^2$ the cross term equals
$2\lambda\operatorname{Re}\langle (B_0-I)x,Ax\rangle$.
Bound it by $\|(B_0-I)x\|^2+\lambda^2u^2$. Thus
$$
               \|T_\lambda\|\le \exp(C\lambda^2u^2)
                           \quad (|\lambda|u\le1).                   \tag{5}
$$
This uses the positive semidefinite transfer, including its possible zero spectrum. It is uniform without a gap.

Suppose $k\ge1$, $kh+d\le bn$. Split the $k$ consecutive clipped increments $U_0^{ih}J$, $0\le i<k$, into even and odd $i$. In each class slabs have width $h+d<2h$ and at least $h-d$ empty steps between them. The entire occupied arc has width at most $kh+d$. For the class sum $S'$ the actual trace formula and (5) yield
$$
 Q e^{\lambda S'}
 \le \frac{Z_{bn}(B)}{Z_{2bn}(B)}
          \exp(C k\lambda^2u^2),\qquad |\lambda|u\le1 .              \tag{6}
$$
Indeed use the trace norm on the unoccupied closing arc of length at least $bn$, and operator norms on the remaining powers and tilted insertions. The denominator is unchanged. Empty classes obey the same bound. Both signs of $\lambda$ and a union bound over the two classes suffice. In particular for any fixed positive threshold $\eta$ the probability that the absolute total clipped sum reaches $\eta$ is at most
$$
     4\mathcal D\exp[-c_\eta\min(1/u,1/(k u^2))] .                   \tag{7}
$$
Choose $|\lambda|=\min(1/u,\eta/(4Cku^2))$ in (6) for the class threshold $\eta/2$. There is no assumption of independent increments.

## 5. The tail through the whole half circle

Take $u=K/r=(rbL)^{-1/3}$, so $ru=K$, $(bLu^2)^{-1}=K$ and $u^{-1}\ge K$ eventually by $r\lesssim L$, $b\ge1$. For even $\ell\ge h$ take $k=\lfloor\ell/h\rfloor-1$. The residual $\ell-kh$ is even in $[h,2h)$. The first $k$ steps obey $kh+d\le bn$ and $k\le C bL$. On the event that all these increments of $G_+$ have modulus at most $u$, their sum is exactly their clipped sum. The probability of any clipping is bounded by $Ck\mathcal D e^{-cK}$ by (4). Use (7) at threshold $\delta/4$ for the sum, omitting it for $k=0$. Use (4) at the fixed threshold $\delta/4$ for the one remaining even increment and for the two odd parts at the endpoints. Translation invariance suffices in these three bounds. Their exponents cost order $r\gtrsim K$. For $0\le\ell<h$ compare both endpoints with the reading at $2h$, using strides $2h,2h-\ell$ in (4) and the odd endpoint bounds. This proves (1).

At $b=1$ the product of the price in (1) and the spatial price in RP47 (7) is exactly the left side of RP47 (4) before the logarithm. Thus for $r\asymp_t L/D$, $D=1+\log Z_{n/2}$ on the original cube, and any polynomial $H_j$ there, the exponent $K\gtrsim_t L^{1/3}/(1+\log L)^{2/3}$ dominates the combined logarithmic price. This observation concerns the initial plane event. The spectral extrapolation has its own cost.

## 6. Scope and tests

I found no failing step in the stated RP47 comparison or CP47 stencil at the pinned text with their cited inputs. In RP47 (4) the cancellation uses the transfer top on each actual rectangle. In CP47 §3 the reverse arc supplies the factor $1-z^{M-3i}$, including its zero at coincident levels. In RP47 (8) the Borel pair at lag $d$ requires the common boundary slice, and every fixed multiplier tolerance is chosen before taking cutoff limits. The long-wait statement is absolute on the matched bounded local completion under positive-time Gram convergence to a strongly continuous system. An unobserved slow factor can still spoil a sufficient budget. For the omitted-zero free Bose control each mode with $1\le T|p|\le2$ contributes at least $-\log(1-e^{-2})$ to log heat. For $N=\lfloor L^3\rfloor$ independent equal-energy bits, $C_*E>3$ implies $Ne^{-TE}\to0$ and $-\log(1-e^{-TE})\to0$ for the top nonconstant weight. These controls concern the heat criteria. No bound at the interacting crossing or continuum construction follows.

I used the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and the linked branch proofs. A main code search for “Wilson clipped antisymmetric transfer increments” and an open PR search for “clipped antisymmetric transfer” returned no hits. A literature screen covered gauge reflection positivity, including [Pietro Menotti and Andrea Pelissetto](https://doi.org/10.1016/0920-5632(88)90171-5), and concentration for antisymmetric additive functionals. No theorem from these searches enters the proof.

[Finite controls](rpcritic47.py) · [output](RPCRITIC47.txt). Run with `python3 rpcritic47.py`. The two-state circle has time length 28, normalized transfer $\left(\begin{smallmatrix}a&1\\1&a\end{smallmatrix}\right)/(a+1)$ with $a=1,3,7$, and reading $(X_0+X_1)/2$ on $[0,2]$. The test uses short step four, since the time algebra alone only needs $s>d$. Exact weighted path sums give conditional iid pairs at both cuts, the moment comparisons through degree 32 and the two tilted class integrals. These integrals also follow from separately contracted width-six kernels, with 36 path and trace comparisons in all. For $a=3,7$ the tests detect omission of the opposite cut and moving one step between gaps. For $a=1$ these changes are invisible because the transfer has rank one. Losing the sign in the clipped tilt violates the quadratic norm control for all three. On grid sizes two through five the nearest-distance sums for $2,4,6$ labels agree with a rooted gap enumeration with tie multiplicities. Dropping the tie divisor changes every sum. These tests check finite algebra only.

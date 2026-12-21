# WD139. Polynomial shells and the relative normalization of Wilson rows

21 December 2026 UTC. Working argument, same-family review only. On the branch at 160433eaf002a6be87584392f171be238a65c74a use ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar and exponent $\beta$ times the sum of plaquette half traces. Polynomials use the four real quaternion coordinates per link, with **total** degree counting multiplicities. Coefficients may depend on the cutoff. No empirical input. The physical neutral heat estimate is open.

## 1. A polynomial family total on the buffered completion

For $\beta\ge2$ take a fixed physical support in the strictly positive time half-space at lattice spacing $1/m$, with a fixed positive time buffer. Let $F$ be any gauge-invariant complex reading of finite raw second norm there. Use a box enclosing that support with room for two extra lattice layers and a remaining strictly positive physical buffer. Its dimensions are $O(m)$. In any ordinary Wilson Gibbs law, stationary cylinder or torus with this neighborhood embedded, one can replace $F$ by a gauge-invariant polynomial $B$ of total degree at most $C L$ on the **boundary layer and its plaquette neighbors**, where
$$
 L\ge C_0(1+\beta m^3),\qquad
 \|B\|_{\rm raw}\le(1+e^{-cL})\|F\|_{\rm raw},\qquad
 \|[F]-[B]\|\le e^{-cL}\|F\|_{\rm raw}.                         \tag{1}
$$
Use the last inequality for a reflection-symmetric law with positive reflected form. Keep the box closure and both extra layers strictly inside its positive half. Constants may depend on the enclosing physical box. The same polynomial works across these laws. In particular (1) has no exceptional set of small marginal probability.

Integrate all links incident to vertices strictly inside the box. Only exterior links of plaquettes meeting this set can be needed in the result. Call these exterior links $X$, with $|X|\le C m^3$. The Gibbs conditional expectation $f(X)$ is the same function in every law up to null sets, and Jensen gives $\|f\|_{\rm raw}\le\|F\|_{\rm raw}$. Every reflected past test is exterior. Thus $[F]=[f]$, using the Gibbs rule also on each translated support with the same margins. The argument needs no factorization on an infinite row.

Now condition on **all links other than** $X$, writing $Y$ for their finite part sharing plaquettes with $X$. Against product probability Haar $dx$ on $X$, write the conditional density as $e^{V_Y(x)}/Z_Y$. Use only faces touching $X$. Then $|V_Y|\le M=6\beta|X|$ and $V_Y$ is a polynomial of degree at most four jointly in $x,Y$. Hence $e^{-M}\le Z_Y\le e^M$ and the conditional density lies between $e^{-2M}$ and $e^{2M}$. In particular $f$ is Haar square-integrable. Let $P_D$ be the orthogonal projection in Haar second norm onto restrictions of polynomials of degree at most $D=4\lceil L\rceil$. Put
$$
       B_*(x,Y)=e^{-V_Y(x)/2}P_D(e^{V_Y/2}f)(x).
$$
This is an orthogonal projection of $f$ for the **conditional** second norm, since multiplication by $e^{V_Y/2}/\sqrt{Z_Y}$ is unitary from that space to Haar space. Furthermore
$$
 |E(f-B_*\mid Y,\text{other exterior})|
 \le \|f\|_{2\mid Y}\,
           \|(1-P_D)e^{V_Y/2}\|_{2,dx}/\sqrt{Z_Y}.                 \tag{2}
$$
This follows by moving the complementary projection onto the constant's Haar representative.

Use the Taylor polynomials of $e^{\pm V_Y/2}$ through order $\lceil L\rceil$ both in (2) and to form $B$ by substitution in $B_*$. The uniform error is at most $e^{M/2}(e M/(2(\lceil L\rceil+1)))^{\lceil L\rceil+1}\le e^{-4L}$ by increasing $C_0$. Thus (2) costs at most $e^{-4L+M/2}\|f\|_{2\mid Y}$. In replacing both factors in $B_*$ the conditional norm error is at most $3 e^{-4L+3M}\|f\|_{2\mid Y}$ by Haar contractivity, converting the input and output norms at cost $e^M$ each. The inner Taylor polynomial has degree at most $D$ in $Y$, whose coefficients after applying $P_D$ have degree at most $D$ in $x$. The outer Taylor polynomial adds at most $D$, giving degree at most $3D$. Each vertex gauge acts by real orthogonal maps on individual links. It commutes with the Haar projection on $X$ by invariance of the degree space. Thus the polynomial is gauge invariant.

Every past test is measurable off $X$. In particular $\overline{\theta(f-B)}$ is such a test, with raw norm at most $C\|F\|_{\rm raw}$ under reflection symmetry. Apply (2), Cauchy and the substitution bound, then take a square root. This proves (1) with adjusted $c$. For the Gibbs comparison the construction uses reflection symmetry on the law when passing to the reflected norm. The raw and conditional inequalities need no such symmetry.

At [AP138 §1](application138.md)'s finite first crossing the [MP112 (2)](match112.md) upper $\beta_m\le C m^6\log^2(2m)$ therefore permits total degree $\le m^9\log^3(2m)$ eventually on each fixed support class. For the whole completion of [AP138 §2](application138.md), the span of these shell polynomials with bounded raw second norms, translated as needed, and constants is dense. Indeed use (1) on each whole buffered word before taking the common refinement. Each polynomial is itself an allowed reading. This includes the moving vector on those inputs. The approximation applies to each **whole product** meeting the support and norm bounds. It does not factorize a nonlinear shell mark into a bounded number of local factors or put it on a single spatial row. The approximation does not require the neutral bound. Its interpretation as an identification of the three constructions uses AP138.

In particular a bounded moving CQ111 witness on the original finite torus has a polynomial shell replacement with raw norm at most $1+o(1)$ and reflected contrast at least $\delta/2-o(1)$ before any neutral test. Apply (1) to the reading and its translates with the same margins, and use reflected Cauchy for each return. The new reading need not be uniformly bounded pointwise.

## 2. Arbitrary repetitions on a single row

On an even spatial cube of side at least four, use stationary infinite time, $\beta\ge2$, the true physical transfer $R$ including the two spatial halves, integrated time links, gauge projection and actual Perron divisor, conjugated to the stationary row law $\pi$. For every gauge-invariant row polynomial $f$ of degree at most $d$, also with a constant subtracted, an absolute $C$ gives
$$
 \boxed{\quad \langle f,Rf\rangle_\pi
          \ge e^{-C d\log(2+d/\beta)}\|f\|_\pi^2.\quad}             \tag{3}
$$
For momentum or flat-sign restrictions take polynomials in that subspace. There is no volume cost. The inequality concerns the Rayleigh quotient. It needs no invariance of the polynomial space under $R$. It also passes at fixed $\beta$ on local polynomials to limits of the stationary cylinders having the positive axial transfer, in particular on [NF138 §2](match138.md)'s hypotheses. Compare [MA49 §§1–2](multiaffine49.md) for degree at most one separately per link and [PH70 §2](phase70.md) for a fixed polynomial inverse without a uniform cost.

### 2.1. A single extension for every conditional density

Use a one-link probability $\rho(dx)\propto e^{s N\cdot x}\,dx$ on $S^3$, with $|N|=1$, $0\le s\le6\beta$ and probability Haar $dx$. Denote homogeneous harmonic extensions of the spherical harmonics of $f$ by $h_k$, so that $f=\sum_{k\le n}h_k$ on the sphere for degree at most $n$. Put $K=\lfloor\epsilon\beta\rfloor$ for a sufficiently small fixed absolute $\epsilon>0$. With the dot product extended bilinearly and the rising factorial convention, use
$$
 Q f(z)=\sum_{k\le n}h_k(z)\sum_{j=0}^K
              \frac{(k/2)_j}{j!}(1-z\cdot z)^j .                    \tag{4}
$$
The term at $j=0$ has coefficient one, so $Q1=1$. This is a fixed linear extension independent of the density and degree bound. Let $G,G'$ be independent standard real four-dimensional normals and $\Delta=(G+iG')/\sqrt\beta$, independent of $X\sim\rho$. Rotation of the common complex phase kills every positive homogeneous noise degree in a holomorphic polynomial. Consequently $E_\Delta Qf(x+\Delta)=f(x)$. We prove
$$
          E|Qf(X+\Delta)|^2
                \le [C(1+n/\beta)]^{C n}\|f\|_\rho^2 .             \tag{5}
$$

Take $n\ge1$ and $\|f\|_\rho=1$. Rotate $N$ to the north pole and put $a=\min(1,\sqrt{n/(1+s)})$. In stereographic coordinates $x(u)=(1-u\cdot u,2u)/(1+u\cdot u)$, the expression
$$
        P(u)=(1+u\cdot u)^n f(x(u))
$$
is a polynomial in three variables of degree at most $2n$. On $|u|_\infty\le a/10$ the density of $\rho$ in these coordinates is at least $c(1+s)^{3/2}e^{-Cn}$. Indeed the Haar Jacobian is comparable to one there. Removing $e^s$ leaves the weight $e^{-s|x-N|^2/2}$, of Haar integral comparable to $(1+s)^{-3/2}$ by radial integration with sphere element proportional to $\sin^2\theta\,d\theta$, $|x-N|=2\sin(\theta/2)$. Thus $P(av/10)$ has second norm on $[-1,1]^3$ at most $C^n$ since $a^3(1+s)^{3/2}\ge1$. Its coefficient sum in absolute value is also at most $C^n$. In fixed dimension this follows by expansion in tensor Legendre polynomials. Each ordinary degree-$j$ Legendre polynomial has coefficient sum at most $3^j$ by the three-term recurrence, normalization costs $O(\sqrt{j+1})$, and the number of terms is polynomial in $n$.

Dividing by $(1+|u|^2)^n$ on the real chart now yields $\|f\|_\infty\le C^n a^{-2n}$, including the omitted pole by continuity. On the real unit ball $|h_k|$ is bounded by $(k+1)\|f\|_{2,dx}$ by homogeneity and the constant projector diagonal of dimension $(k+1)^2$. Apply the coefficient bound again on a fixed cube inside that ball to get
$$
       |h_k(z)|\le C^n a^{-2n}(1+|z|)^k
$$
on complex arguments, with Hermitian length $|z|$.

If $n>K/2$, then $a^{-1}\le C_\epsilon$ and $K<2n$. Using $(k/2)_j/j!\le2^{k/2+j}$ from the binomial series at $1/2$, we have $|Qf(x+\Delta)|\le C_\epsilon^n(1+|\Delta|)^{5n}$. The $10n$-th moment root of $|\Delta|$ is at most $C\sqrt{n/\beta}$ by the eight-dimensional Gaussian radial integral. This gives (5).

For $n\le K/2$ first take $|\Delta|\le c_0$ with fixed small $c_0>0$. Write $z=x+\Delta$. The infinite series in (4) gives the continuation of $f(z/\sqrt{z\cdot z})$ on the branch near one. Since $|1-z\cdot z|\le3|\Delta|$, the omitted tail is bounded by
$$
        C^n a^{-2n}(6|\Delta|)^{K+1}
             \le C'^n a^{-2n}|\Delta|^{2n},
$$
using $6c_0<1$ with slack. Near $N$ the inverse chart $u=z_{\rm tan}/(\sqrt{z\cdot z}+z_0)$ has size at most $C(|x-N|+|\Delta|)$ and $|1+u\cdot u|$ is bounded away from zero. Here $z_0$ denotes its north coordinate. The estimate for $P$ gives
$$
       |Q f(x+\Delta)|\le C^n(1+(|x-N|+|\Delta|)/a)^{2n}.
$$
Away from a fixed neighborhood of $N$ the coarse harmonic bound gives the same estimate. The $4n$-th moment roots of both $|X-N|$ and $|\Delta|$ are at most $Ca$. For $X$ use the same cap integral, bounding the radial moment by the Gaussian integral of $r^{4n+2}e^{-c s r^2}$ for $s\ge1$ and using the diameter when $n\ge1+s$. For the noise use $n\le K/2$, $s\le6\beta$. This proves the desired estimate on the small-displacement event.

For $u=|\Delta|>c_0$ use $|Qf|\le a^{-2n}[C(1+u)]^{C(n+K)}$ with absolute constants. Fix $\epsilon$ so small that the squared bracket with its exponent is bounded by $\exp(\beta u^2/4)$ throughout this range, possible since $n+K\le3\epsilon\beta/2$. Integrating the Gaussian density costs at most
$$
       C a^{-4n} e^{-c\beta}
         \le C(1+6\beta/n)^{2n} e^{-c\beta}\le C'^n
$$
by maximizing in $\beta/n$. This proves (5), with constants absolute after fixing $\epsilon$. Degree zero is exact.

### 2.2. The product and the true stationary seam

For each one-link conditional law decompose by orthogonal polynomial degrees $n$, meaning the orthogonal difference of consecutive degree spaces in that law. The map $f\mapsto Qf(X+\Delta)$ preserves the mean. Thus images of constants and of centered inputs are orthogonal. Applying Cauchy with weights $2^{-n}$ over $n\ge1$ to the sum of the other images, its squared form is dominated by the diagonal weights
$$
          1\quad(n=0),\qquad
          2^n[C(1+n/\beta)]^{Cn}\quad(n\ge1).
$$
Tensor these inequalities on a product probability, since tensor products preserve positive order on positive operators. It suffices to do this on the finite polynomial spaces in question. A polynomial of total degree at most $d$ uses only degree multiindices with sum at most $d$. Indeed expanding any monomial in the separate orthogonal differences cannot raise its degree in any coordinate. The resulting squared norm cost is at most $\exp(C d\log(2+d/\beta))$, regardless of the number of unused links.

Color the row links by the three spatial directions and parity of their starting vertex as in MA49 §1. Conditional on all other spacetime links, any one color has a product law of the form in §2.1. No plaquette contains two of its links, including through the even wraps. Each incident half trace is a unit linear form, so $s\le6\beta$. Apply the product comparison to one color at a time, integrating out that color's noises and removing its extension. The corrections on the other colors do not raise the degree on the current links. Their independence of the one-link density in (4) matters here. This gives, for the product extension $\mathcal Q$, the squared norm comparison
$$
     E_{\pi,\Delta}|\mathcal Q f(X+\Delta)|^2
          \le \exp(Cd\log(2+d/\beta))\|f\|_\pi^2 .                 \tag{6}
$$
Every link has its own independent pair of normals. The six conditionings may first be made in the ordinary periodic spacetime law, with temporal length at least four. The resulting one-row inequality passes to the stationary cylinder as temporal length diverges. We have imposed no product property on the marginal row.

Use the raw seam of MA49 §2. Its row pair $X,X'$ has density proportional to $h(x)h(x')e^{\beta x\cdot x'}$, where $h$ is the spatial half weight times the Perron vector. The raw Perron vector is gauge invariant by positivity, simplicity and gauge equivariance. The gauge projection does not change the one-step pairing on gauge invariants, by moving the temporal transports to one row. The common Perron normalization gives both marginals $\pi$. Conditional on $Z=X+X'+G/\sqrt{\beta}$ for fresh independent standard normal entries, the rows are independent and identically distributed. The mixed term cancels against that in the Gaussian density and the two squared row lengths are fixed. Set
$$
     g(Z)=E(f(X')\mid Z),\qquad
     U=\mathcal Q f(Z-X+iG'/\sqrt\beta)
$$
with $G'$ private and independent. Circular symmetry and then the conditional factorization give
$$
    \|f\|_\pi^2=E[\overline{f(X')}U]=E[\overline{g(Z)}U],
    \qquad E|g|^2=E[\overline{f(X)}f(X')]=\langle f,Rf\rangle_\pi .
$$
Cauchy and (6) prove (3). For every integer $j\ge0$, Jensen in the spectral probability of a nonzero $f$ gives
$$
       \|R^j f\|_\pi^2
            \ge e^{-2C j d\log(2+d/\beta)}\|f\|_\pi^2.             \tag{7}
$$
This uses positivity of the physical transfer. It does not apply (3) to a propagated polynomial.

## 3. Relative matching after a common delay

Use the actual [CQ111 (5)](calibrate111.md) first finite crossing, $m\to\infty$ dyadic and $s=m^{12}$. Impose the full inputs of [AP138 §§1–2](application138.md), in particular one of its **open** neutral estimates at these couplings, for example [G4](four138.md) with $n=O(m)$. Write $\mu$ for its unique translation-invariant Gibbs law. Place an arbitrary gauge-invariant polynomial $f$ of total degree at most $d$ on a single spatial row in a fixed bounded physical box. Use a common delay $j=O(m)$ steps from the reflection plane, with
$$
          j d \log(2+d/\beta_m)=o(m^{11}).
$$
In particular $d=o(m^{10}/\log m)$ suffices at every fixed physical delay. Write $Q_\nu(f)$ for its squared reflected norm under $\nu$ at this placement. Allow the ordinary periodic $s^4$ law and the stationary cylinder of spatial side $s$ in addition to $\mu$. For a possibly smaller $c'>0$,
$$
     |Q_\nu(f)-Q_\mu(f)|\le C e^{-c'm^{11}}Q_\mu(f).               \tag{8}
$$
Indeed (7) holds on $\mu$ by passing (3) on the stationary cylinders to that law at **fixed** cutoff. For a row reading the squared reflected norm is the correlation at distance $2j$ and equals $\|R_\mu^j[f]\|^2$. At $j=0$ the norm is raw. The absolute error from AP138 (1), by raw Cauchy, is at most $C e^{-c m^{11}}\|f\|_{\rm raw,\mu}^2$. Now use (7). This is relative order on the **entire quadratic form**, allowing arbitrarily severe coefficient cancellations at the same age. Minimizing over added constants gives the centered version. It also bounds mixed errors at different ages or against the original raw-bounded families after each polynomial is normalized by its own reflected norm, by the raw cross bound and (7). This latter conclusion is additive. It gives no relative guarantee on subsequent cancellations between different ages.

Take a common refinement of these normalized vectors, allowing an extra fixed positive physical time buffer on each, together with the original AP138 families and constants. The additional buffer is applied **after** normalizing at $j$, with no further normalization needed. It gives squared high-energy tails $O(e^{-2bE})$ above physical energy $E$ for any $b$ strictly below its width. Alternatively admit vectors without the extra buffer whose normalized energy measures are uniformly tight in the Gibbs transfer. On compact energies rounding costs vanish and tightness removes the tails. Apply AP138 (1) and (7) to each translated pairing. The common strongly continuous time completion has a simple vacuum and centered lower edge at least $1/D_*$ of AP138 (2), by [NF138 §3](match138.md) in $\mu$. Its relative norm contraction holds after arbitrary prior waits on nonzero survivors, since the centered cutoff contraction is a norm bound on the entire reflected space before taking limits. The bounded motion gives the same upper on the edge as in AP138 (2). With [MA53 (2)](match53.md)'s cone, spatial rounding and continuity follow on the same compact energy intervals. No raw amplitude restriction is imposed on a row normalized at its specified delay. The enlarged space need not coincide with the original buffered completion.

## 4. Checks, limits and reading

**A Wilson obstruction to combining the two statements.** On a sufficiently large box choose a boundary link $e$ in $X$. All six plaquettes touching it belong to the thickened shell in §1. Write $Y$ for an incident half trace and $V$ for the sum of the six half traces times $\beta$. With the Laplacian convention $\Delta_e Y=-3Y$ on the unit sphere of that link, the reading
$$
                Z=\Delta_e Y+\nabla_e V\cdot\nabla_e Y
$$
is gauge invariant and polynomial of total degree at most eight. Indeed each of $V,Y$ is linear in the chosen link. The tangent inner product is the inner product of their linear coefficients minus $VY$. Vertex gauges act isometrically. At the all-identity configuration $Z=-3$, so the raw second norm is positive by strict local density. Against the actual conditional density proportional to $e^V$, $Z$ has mean zero by integrating $\operatorname{div}_e(e^V\nabla_e Y)$ over the sphere. Every reflected pairing over a strictly positive gap therefore vanishes. One can add arbitrary multiples of this polynomial without changing the reflected vector. Thus **no positive raw-to-reflected lower bound at fixed degree eight** holds on the whole thickened shell class. Compare [CF133 §5](contact133.md)'s conditional residual. This is why (8) is proved for a common row and (1) uses a norm upper on the approximants.

For $f(x)=1-x_0$ under $s=\beta$ north pins, the cap integral gives $\|f\|_\rho^2=O(\beta^{-2})$. Direct substitution of $x+\Delta$ in that affine representative adds $2/\beta$ to the second moment. Thus mere unbiasedness fails to give (5). For a bare convolution on one sphere with kernel $e^{\beta x\cdot y}$ divided by its Haar integral, [PH70 §2](phase70.md)'s series gives degree-$n$ log eigenvalue $-n\log n+O_\beta(n)$ at fixed coupling. An exponential with a fixed base in degree would fail on that control.

A hidden centered eigenstate of lattice energy $o(1/m)$ makes (3) easy to satisfy and breaks a fixed positive physical centered gap. The distinct gapless Wilson running of [SF97a §1](filters97a.md) on its stated inputs even permits arbitrarily slowly growing raw budgets for time-filtered families creating extra limiting invariants. Hence no physical upper follows from (3), and (1) gives no rate on its own. The actual AP138 seed, identification of interacting fields and totality on any larger intended construction remain open.

**Method search.** The default branch and open PR searches for Wilson multiaffine transfer, Hermite deconvolution and Wilson polynomial inverse Gaussian supplied no substitute. Compared MA49, PH70, [CF133 §4](contact133.md), SF97a and AP138. The measurement-error correction in §2.1 is the Gaussian case in Nicholas Woolsey and Xianzheng Huang, [§2.1, Theorem 1 and Lemma 1](https://doi.org/10.1007/s10463-026-00984-x), 18 June 2026, crediting Stefanski. Their displayed proof uses independent Gaussian errors of equal variance and expands an entire function. The polynomial argument here has finite moments and a finite expansion in each dimension. No extension to general entire functions is used. See also Yihong Wu and Pengkun Yang, [equation (21), Lemma 5 and proof §8.4](https://arxiv.org/pdf/1807.07237), on Hermite corrections in an additive Gaussian model. No statistical estimate from either paper enters.

[Exact finite controls](degrees139.py) exercise the radial truncation, circular correction, degree support, conditional projection, centering and delay tests. They do not certify the asymptotics or the neutral input.


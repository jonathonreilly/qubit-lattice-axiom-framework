# FZ132. Comparing Fisher zeros at two Wilson periods

21 December 2026. Working argument on the supplied isotropic four-dimensional SU(2) Wilson law, probability Haar, ordinary gauge projection and both spatial half weights. Use the spatial torus of even side $s\ge6$, $V=s^3$, even $n\ge4$. Write
$$
 Z_t(z)=\int\exp\left(z\sum_f\tfrac12\operatorname{ReTr}U_f\right)dU,
 \quad \ell_t(z)=\frac{\log |Z_t(z)|}{tV},
 \quad \nu_t=\frac1{tV}\sum_{Z_t(\zeta)=0}\delta_\zeta .
$$
Here $t$ is the time period, $z$ the complex coupling and zeros count with multiplicity. The omitted exponential of $-6ztV$ changes neither the zeros nor the pressure difference. At real $\beta$ let $A_s(n)=V^{-1}\log\operatorname{Tr}P_s^n$ for the time transfer divided by its own Perron value. Then
$$
 \frac{A_s(n)}{2n}\le \ell_n(\beta)-\ell_{2n}(\beta)
      =\frac{2A_s(n)-A_s(2n)}{2n}\le\frac{A_s(n)}n .                 \tag{1}
$$

## 1. The finite bound

For $\beta\ge1$ put $r=1/(36\sqrt3)$, $R=\beta^2/r$ and $h=\min(r,2/n)$. Set $D_{s,n}$ equal to the supremum of $|\int f\,d(\nu_n-\nu_{2n})|$ over real 1-Lipschitz functions on the complex plane vanishing on $|z|\ge R$ and harmonic on
$$
                  r<|z|<R,\qquad |z-\beta|>h .
$$
Equivalently, each test inside this intersection is the harmonic extension of its values on the circles of radii $r,h$ about $0,\beta$ and zero on the outer circle. Only finitely many zeros enter at each volume. With an absolute constant,
$$
 \boxed{\quad A_s(n)\le C n\left[\beta^2(r/\beta)^{4n}
                                +\beta\sqrt{D_{s,n}}\right].\quad} \tag{2}
$$
Equal extensive densities of zeros can cancel. Even when no zeros coincide, averaging against harmonic functions can be much cheaper than transporting each zero to a nearby one.

**Initial disk and exact order.** Alexander Barvinok, [On the zeros of partition functions with multi-spin interactions](https://sites.lsa.umich.edu/barvinok/wp-content/uploads/sites/1434/2026/02/multispin.pdf#page=2), Theorem 1.1, gives nonvanishing through $|z|\le r$. Apply it to $\phi_f=\operatorname{ReTr}U_f/4$ and parameter $2z$. Changing one coordinate changes $\phi_f$ by at most one, each term uses four independent Haar coordinates, and each coordinate occurs in six terms. In §2.4, (2.4.7)–(2.4.9), changing one term after fixing a coordinate requires controlling at most three remaining coordinates by the induction's angular estimate. This works at the stated radius. Recentring at positive coupling would replace Haar by a dependent law.

The holomorphic germ of $\log Z_n/(nV)-\log Z_{2n}/(2nV)$ at zero begins with
$$
                       \frac3n(z/4)^{4n}.                           \tag{3}
$$
Indeed in temporal gauge the transfer is spatial half multiplication on both sides of product link convolution and the commuting vertex projection. On spin $j$ the single-link convolution eigenvalue is $\int\exp(z\chi_{1/2}/2)\chi_j\,dU/(2j+1)$, of order at least $2j$ by tensor powers. For $j=1/2$ it starts at $z/4$. On an invariant nonconstant sector the nonzero edges have no vertex of degree one, hence contain a cycle. A shortest one has four edges. Order four therefore consists precisely of the $3V$ elementary squares with all four spins $1/2$, one invariant contraction each. This Taylor argument is valid in Hilbert–Schmidt norm at fixed side by uniform kernel analyticity and orthogonal expansion. Including the half multiplications gives a rank-one analytic term plus $(z/4)^4$ times the orthogonal square projection at zero, with remainder $O_s(z^5)$.

The simple eigenvalue at one continues analytically near zero. Its spectral projection differs from that of the rank-one term by $O_s(z^4)$ in operator norm by the resolvent identity on a small fixed circle. Compress on both sides by the complementary spectral projection. The rank-one term now costs $O_s(z^8)$, and the square projection stays unchanged at leading order. Taking the $n$th trace power of the compression gives leading term $3V(z/4)^{4n}$ by Hilbert–Schmidt multiplication. The simple eigenvalue cancels in the log difference. This proves (3) with no uniform radius required of the eigenprojection.

**Removal of the interior zeros.** Use the Green function of a disk, subtracting its value at zero. Write
$$
 W_t(z)=\int_{|\zeta|<R}\left[\log|1-z/\zeta|-
         \log|1-z\bar\zeta/R^2|\right]d\nu_t(\zeta),
 \qquad H_t=\ell_t-W_t.
$$
The difference extends harmonically to $|z|<R$ and vanishes at zero. Its expansion $H_t=\operatorname{Re}\sum_{k\ge1}b_{t,k}z^k$ has $|b_{t,k}|\le C R^{1-k}$. To verify this, $\ell_t(z)\le6|z|$ and its circular mean is nonnegative by Jensen at zero. Jensen at $2R$ gives $\nu_t(|\zeta|\le R)\le CR$. For $u<R$ the mean absolute value of $\log|1-ue^{i\theta}/\zeta|$ is at most $C+\log^+(u/|\zeta|)$ by factoring out the larger radius and using zero mean of the remaining log and positive part at most $\log2$. The integral of the last positive logarithm is at most $6u$ by Jensen. The second log in $W_t$ has zero mean and positive part at most $\log2$. Bound the Fourier coefficients and take $u\uparrow R$. Roots on the outer circle cause no problem.

For $1\le k<4n$, (3) gives
$$
 |b_{n,k}-b_{2n,k}|
   =\left|\int_{|\zeta|<R}\frac{\zeta^{-k}-\bar\zeta^k/R^{2k}}{k}
               \,d(\nu_n-\nu_{2n})\right|
   \le C D_{s,n}r^{-k-1}.
$$
The real and imaginary tests vanish on the outer circle. Extend by zero outside and through $|\zeta|<r$ by replacing $\zeta^{-k}$ there by $\bar\zeta^k/r^{2k}$. Their Lipschitz constants follow from the derivatives on each piece. Thus the low powers at $\beta$ are bounded termwise by
$$
 C\min\{R B^{-k},(D_{s,n}/r) B^k\},\qquad B=\beta/r .
$$
The two geometric sums on opposite sides of their crossing cost at most $C\sqrt{R D_{s,n}/r}$. The tail from $4n$ costs $C R B^{-4n}$. This is the reason for the quadratic outer radius.

**Endpoint.** In $W_t(\beta)$ replace $|\zeta-\beta|$ by $\max(|\zeta-\beta|,\epsilon)$, $0<\epsilon\le h$, and $|\zeta|$ by $\max(|\zeta|,r)$. The latter costs zero. For the former Jensen at $\beta$ bounds the price by $6\epsilon$ since $|Z_t(\beta+w)|\le Z_t(\beta)e^{6tV|w|}$. The modified kernel vanishes on $|\zeta|=R$ by the image term. Extended by zero it has Lipschitz constant $C/\epsilon$ and is harmonic on the test region. Its difference costs $C D_{s,n}/\epsilon$. Use $\epsilon=\sqrt{D_{s,n}}$ if this is at most $h$, taking a limit at zero. Otherwise $n\sqrt{D_{s,n}}\ge\min(4r,2)$ and $A_s(n)\le A_s(2)\le C\beta$ directly by the action range and the constant trial vector. Combining with (1) proves (2).

## 2. Physical rate, adverse estimate and hidden states

At fixed $\beta$ let $D_n=\liminf_{s\to\infty}D_{s,n}$. A sufficient target on some unbounded sequence of even $n$ is
$$
                    D_n\le \exp[-(2g/m-o(1))n].                    \tag{4}
$$
On [DB130 (3)](doubling130.md)'s phase, information, tail and matching inputs this gives physical edge at least $\min(4m\log(\beta/r),g)$ at that cutoff. The heat limit exists there, so the spatial liminf suffices. A common $g>0$ and the nontrivial total match remain open.

The [LC66 (1)–(2)](local66.md) inputs give a constraint in the reverse direction. Write $M\asymp\beta^{1/6}\log(2\beta)^{-1/3}$ for its dyadic length and $L$ for its larger box scale. For all sufficiently large fixed $\beta$ and $s,n\ge CL$,
$$
 A_s(n)\ge\frac{c}{nL^3}e^{-Cn/M}.
$$
At all sufficiently late $n$ depending on $\beta$, (2) forces
$$
                 D_{s,n}\ge\frac{c}{\beta^2 n^4 L^6}e^{-C'n/M}.     \tag{5}
$$
In particular the signed discrepancy cannot have an exponential rate bounded away from zero as $\beta\to\infty$. On the moving-mark inputs of DB130 (5) its spatial-first upper exponential rate is at most $2E_+/m$ once $4m\log(\beta/r)>E_+$. A massless comparison with $A(n)\gtrsim n^{-3}$ and the same estimate (2) needs $D_n\gtrsim_\beta n^{-8}$.

For an alternative covering **all finite torus levels**, on a joint refinement require for one even period with $n/m\to\infty$ that
$$
         Vn[\beta^2(r/\beta)^{4n}+\beta\sqrt{D_{s,n}}]
                    \le e^{-(g-o(1))n/m}.                         \tag{6}
$$
Then the sum of all normalized $n$th powers except the Perron term is $e^{V A_s(n)}-1\le e^{-(g-o(1))n/m}$. Thus the entire centered transfer obeys the rate after any wait. Passage uses a total centered Gram limit on those same tori. Taking volume first in (4) cannot exclude an extra subextensive sector by itself.

## 3. How narrow a strip must contain zeros?

The large disk in (2) also tests distant zeros. Here is a separate estimate localizing a necessary count. For $0<d\le\beta$ let
$$
 f(w)=d\operatorname{atanh}w,\quad q=\tanh(\beta/d),\quad
 Q=(1+q)/2,\quad u=\min(1/4,r/(2d)),
 \quad \Omega=f(\{|w|<Q\}).
$$
Thus $|\operatorname{Im}z|<\pi d/4$ and $|\operatorname{Re}z|\le \beta+O(d)$ on $\Omega$. Write
$$
 B_{s,n}=(\nu_n+\nu_{2n})(\Omega),\quad
 \gamma=\log(Q/q),\quad \chi=\log(q/u),\quad
 \theta=\frac{\gamma}{\gamma+\chi}.
$$
Then
$$
     A_s(n)\le C_{\beta,d} n\left[e^{-4\gamma n}+B_{s,n}^{\theta}\right].       \tag{7}
$$
Indeed apply the same Green subtraction on $|w|<Q$ to $Z_t(f(w))$. The map is injective there, $|f|\le r$ through $|w|\le u$, and its maximum on $|w|\le(1+Q)/2$ is finite. Thus the preceding Jensen and coefficient estimates apply with constants depending only on $\beta,d$. The low powers at $q$ now cost at most $C_{\beta,d}\min(e^{-k\gamma},B_{s,n}e^{k\chi})$ by the total count. Sum at the crossing. For sufficiently small positive $B_{s,n}$ clip at radius $B_{s,n}$ about $q$. The derivative of $f$ near $q$ is bounded at fixed $\beta,d$, so the endpoint costs $O_{\beta,d}(B_{s,n}(1+|\log B_{s,n}|))$ including the clipped integral, absorbed in (7). For zero count the integral is empty. Larger counts use the action range.

Choose fixed $b>12$ and $d=b\beta/\log\beta$ at sufficiently large $\beta$. Here $\gamma\asymp\beta^{-2/b}$, $\chi\asymp\log\beta$ and $M\gamma\to\infty$. Comparing (7) to LC66 gives, for each sufficiently large fixed $\beta$, all sufficiently late even periods and every even $s\ge CL$,
$$
          B_{s,n}\ge \exp[-C_b\beta^{-1/6+2/b}
                                     (\log\beta)^{4/3} n].          \tag{8}
$$
Indeed the first term in (7) is eventually smaller than half the LC66 lower bound. The remaining polynomial factors and fixed-cutoff constants can be absorbed by increasing the constant multiplying $n/(M\theta)$ in the exponent. At least half of this count lies on $\operatorname{Re}z\ge0$. On the even torus multiply each positive $\mu$-link based at $x$ by the central sign $(-1)^{\sum_{\nu<\mu}x_\nu}$. The product around each plaquette is $-1$, so Haar invariance gives $Z_t(-z)=Z_t(z)$ and $\Omega$ is centrally symmetric. In particular the strip of the stated width with $0\le\operatorname{Re}z\le d\operatorname{atanh}Q$ cannot stay empty on those inputs. The full absolute count ignores cancellations allowed in (2).

On the moving-mark inputs one may instead take $d=b\beta/\log m$, $b>2$, for large $m$. Then $m\gamma\to\infty$. At each such cutoff (7) and DB130 (5) force
$$
 \limsup_{n\to\infty,\ n\ {\rm even}} -n^{-1}\log
    (\liminf_{s\to\infty} B_{s,n})\le E_+/(m\theta).
$$
In particular the necessary strip has bounded width if $\beta=O(\log m)$ on that calibration. No such calibration is assumed.

## 4. Tests and what to estimate next

Consider the two-level transfer $\operatorname{diag}(1,c z^4)$ per spatial site at $\beta=1$, $0<c<1$. Its zeros have radius $a=c^{-1/4}$ and angles $(2j+1)\pi/(4t)$. With $1<a<R$, a fixed annular neighborhood of the ring lies inside the harmonic region for late $n$. On the two boundaries of a narrower concentric annulus the tests are bounded by $R$. In log radius each angular mode $k\ne0$ solves $u''=k^2u$. Thus on the central ring its coefficient is $O_R(e^{-d|k|})$ for some $d>0$. Equal angular quadrature cancels every mode below $4n$ in absolute frequency, including the constant since both normalized masses are four. Hence $D_{s,n}=O_R(e^{-4dn})$. Dropping harmonicity gives discrepancy at least $c_a/n$ by distance to the first grid capped at the nearest intergrid distance and vanishing outside a surrounding disk. Requiring exponential transport of individual zeros can fail even for fixed positive energy.

Take instead site fractions $p_j\propto j^{-4}$, $c_j=e^{-1/j}$, $j\ge1$, realized by rounding down $Vp_j$ and assigning leftover sites to $j=1$. Then $A(n)=\sum p_j\log(1+e^{-n/j})\asymp n^{-3}$, by the tail $j\ge n$ and dyadic shells below $n$. For late $n$, the period-$2n$ zeros from species $j\ge n$ at angle $\pi/(8n)$ lie within $1/n$ of 1. Their distance to **every** $n$ zero is at least $c_0/n$ by angular separation. A nonnegative test equal to the minimum of distance to the union of the $n$ rays and $(2/n-|z-1|)_+$ shows $D_n\ge c' n^{-5}$. Adding just one factor $c_s=e^{-1/s}$ to the first gapped example changes the discrepancy by $O_R(1/V)$ while creating a level of energy $1/s$. This tests why (6) keeps $V$.

[Finite checks](outside132.py) enumerate the shortest invariant supports, compare angular quadrature with exact products, and perturb the projection, multiplicities and period weights. They also check the even-torus signs, their failure on an odd side and the strip map. These are finite controls. No empirical inference or independent verification.

The interpolation step was prompted by Guus Regts, [Absence of zeros implies strong spatial mixing](https://arxiv.org/pdf/2111.04809#page=8), Lemmas 1–2 and their disk composition proof. That bound compares bounded holomorphic functions with matching Taylor coefficients. Here the logarithms can be singular, so the zero subtraction and endpoint price are essential. The concrete zero-free input is Barvinok's product-space result above. Searches for Fisher zeros, Barvinok, Blaschke and zero-free Wilson on the default branch, open PRs and the local record yielded no matching estimate used here. An initial cutoff left all tests unrestricted on an outer annulus. The image term removes that annulus. Next estimate the two boundary averages and the contribution from $|z-\beta|\le h$ at both Wilson periods. If interlacing at the outer circle still spoils (4), retain the signed inverse moments and clipped Green function in §1 before taking a supremum.

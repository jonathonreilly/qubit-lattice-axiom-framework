# AZ212c. Sharp directional powers and a hidden product vacuum

26 December 2026 UTC. Use **exactly** [AX211b §§1–2](axes211b.md)'s volume-first assumptions for the ordinary isotropic four-dimensional Wilson SU(2) model. The cone, positive reflected transfers, axial symmetries and same-law identification remain inputs. In particular the transfer includes both spatial half weights, temporal integration and its own Perron normalization. No cone is imposed on a finite torus. These results concern simplicity on a matched family, not the positive edge.

## 1. A shell bound

Use $r=3$ or $4$ selected axes including time. In the definitions of $A(n),D(n)$ there use all $2^r$ parities and subtract $r\|\Pi h\|^2$. Require the cones to **all** transverse axes at zero, including any omitted one. For all integers $N\ge n\ge2w+2$,
$$
                   D(N)\le C(n/N)^{r-2}D(n).                       \tag{1}
$$
At $r=4$ the power two is attained in the massless scalar scaling limit.

Fix one parity and write $g$ for its raw translated autocorrelation as in AX211b (3), $\sigma_i$ for its normal sign and $\nu_i$ for its positive spectral measure after moving clear of plane $i$. The zero component in $g$ is the same constant in every direction by averaging and the cones as in AX211b §2. Write $d\omega_i=e^{-(n-2w)E}1_{0<E<\infty}d\nu_i$ and $d_i=\int d\omega_i$. Let $x\in\mathbb Z^{r-1}$ use the other selected coordinates and take
$$
 F_i(x)=\sigma_i[5g(n e_i+x)-8g(2n e_i+x)+3g(3n e_i+x)].
$$
This is the Fourier transform of the projection onto those momenta of
$(1-z)(5-3z)d\omega_i$, $z=e^{-nE}$. In particular $|F_i(x)|\le 5d_i$.

For $R=|x|_\infty\ge2n$, instead use the normal $j$ attaining $R$. Autocorrelations of one parity are even in each selected coordinate. Thus in this representation the three terms have the common exponential $e^{-(R-n)E}$ against $\omega_j$ and the factor
$$
       5\cos(np_i)-8\cos(2np_i)+3\cos(3np_i).
$$
The constant and quadratic terms vanish. Its modulus is at most $C\min(1,(nE)^4)$ by the cone for $E\le1$ and the trivial bound above. Hence $|F_i(x)|\le C(n/R)^4d_j$. Since $r-1<4$, summing yields $\sum_x|F_i(x)|\le C n^{r-1}\sum_j d_j$.

By absolute Fourier inversion the projected measure has density at most this sum against normalized Haar. For $0<u\le1/n$ the shell $u/2<E\le u$ maps into a cube of volume at most $Cu^{r-1}$ by the cones. The multiplier is at least $cnu$ there. Consequently
$$
              \omega_i(u/2<E\le u)\le C(nu)^{r-2}\sum_j d_j.       \tag{2}
$$
Sum dyadic shells down to zero. For $N\ge2n$, integrate $e^{-(N-n)E}$ using the resulting distribution bound, which extends trivially to $u>1/n$. For $N<2n$ use monotonicity. Sum over parities to obtain (1). This gives the power in place of an unspecified doubling exponent without any bound on the raw amplitudes.

## 2. An alternative using just one orientation

Let $m\to\infty$ be the inverse spacing and $v_m$ a centered finite-norm time-reflected vector on the volume-first laws. Its squared norm may grow with $m$. Use its time transfer $R_0$, spatial translations $U_x$ and integer $n_m/m\to h>0$. Suppose
$$
  \|\mathbf1_{\{R_0=1\}}v_m\|\to0,\qquad
  m^{-3}\sum_{x\in\mathbb Z^3}
     |\langle v_m,U_x(I-R_0^{n_m})v_m\rangle|^2\le C.            \tag{3}
$$
The first condition concerns **actual** cutoff atoms, e.g. from the ergodic hypothesis and the argument of AX211b §2 for local marks. For the second, Parseval gives an $L^2$ density of norm $\le C^{1/2}m^{3/2}$ for the spatial projection of the spectral measure weighted by $1-e^{-n_m E}$. Each shell $u/2<mE\le u$ projects into volume at most $C'\min(1,(u/m)^3)$, by the cone up to $u=m$ and trivially beyond. Dividing by the multiplier gives unweighted shell mass at most
$$
                   C''u^{3/2}/\min(u,1).                          \tag{4}
$$
Constants here can depend on $h$. Thus after **any further fixed positive time buffer**, the squared norms are bounded and the tails at large physical energies are uniformly small by dyadic summation. Infinite energies are killed. Returns have limsup $O(T^{-1/2})$ for $T\ge1$. The cone gives spatial continuity on bounded energy bands. The diagonal Gram extraction in AX211b §4 applies to any countable list after buffering. A strictly positive lower limit of the expression inside the modulus at $x=0$ for a buffered vector gives a nonconstant vector on that match.

For real bounded marks the pairing at each lag is a mixed derivative at zero of the log moment generating function with the two reflected sources, taking their difference for (3). For square-integrable marks the covariance itself suffices. The sum over any finite set in (3) is the mean squared signed sum of the pairings with independent fair signs. In this identity the pairings are computed first. For a product estimator use two independent fields at fixed signs and independently repeat whole batches. If the two marks are bounded by $M$, a signed sum using the two lags on one field is bounded by $2k M^2$ on $k$ sites for centered marks bounded by $M$. A product has second moment at most $16k^4 M^8$, so $\lceil16k^4M^8/(\epsilon^2\zeta)\rceil$ batches suffice for absolute error $\epsilon$ at failure probability $\zeta$. This supplies no efficient infinite-volume sampler or variance bound for unrestricted amplitudes.

## 3. A product exposes a missing vacuum

Take the subsequence and real even $S_m$ of [AX211b §5](axes211b.md), linear combinations of $m\phi_0$ in the fixed physical square of the plane $x_0=x_1=0$ there. Here $\phi_\delta$ is a centered Gaussian field on $\mathbb Z^4$ with covariance multiplier
$[\delta^2+2\sum_{i=0}^3(1-\cos k_i)]^{-1}$. Write $s_m(t,x)$ for the covariance of $S_m$ at displacement $(\lfloor mt\rfloor,x)$. The tiny-disk approximation there gives $s_m(t,0)\to1$ for every $t>0$, also under bounded changes of the rounding by monotonicity. Independently take $Y_m=m\phi_{\mu/m}$ with $\mu>0$. The product law is mixing under translations at each cutoff by covariance decay and polynomial density. Reflection positivity and the cones pass to independent products by addition of energies, the triangle bound for the sine and superadditivity of $\sinh$ on the positive ray.

Set $h_m=S_mY_m$ pointwise in the translation parameter. The covariance of $Y_m$ is $y_m(t,x)$ with spatial multiplier $m^2 e^{-\lfloor mt\rfloor\omega}/(2\sinh\omega)$, where $\cosh\omega=1+\mu^2/(2m^2)+\sum_{i=1}^3(1-\cos p_i)$. Thus
$$
 y_m(t,0)\to y(t)=\int_{\mathbb R^3}
 \frac{e^{-t\sqrt{|p|^2+\mu^2}}}{2\sqrt{|p|^2+\mu^2}}\frac{d^3p}{(2\pi)^3},
 \qquad \sum_x|y_m(t,x)|^2=O_t(m^3).
$$
Scale $p$ by $1/m$ and use $\omega\ge c|p|$ on the original zone, with the integrable three-dimensional singularities of orders one and two. These bounds include $\mu=0$. Since $|s_m(t,x)|\le s_m(t,0)$ by reflection, (3) holds on $h_m$ with any positive buffer. Its linear span has a nonzero response and a limiting time edge at least $\mu$. The massless $Y_m$ alone also passes (3) and has $y(t)$ proportional to $t^{-2}$.

Fix $d>0$, $d_m=\lfloor md\rfloor$. Center the product $h_m(-d_m e_0)h_m(d_m e_0)$. For separation $T>2d$ its axial return tends by Wick's rule to
$$
 3[y(2d)^2+y(T)^2+y(T-2d)y(T+2d)]-y(2d)^2
                           \ \longrightarrow\ 2y(2d)^2>0.          \tag{5}
$$
These marks are even in time. A buffer with reflected separation greater than $2d$ gives bounded norms, and a slightly smaller such buffer gives tightness. Thus the product supplies a nonzero centered invariant component despite the good linear test. It cannot obey (3) with this buffer. This is a Gaussian control, not a Wilson counterexample.

**Decision and checks.** Use the square sum when other axes are too expensive. Test it on products as well as generators at the same tuning. A nonzero interacting total family and a fixed-interval physical loss remain open. The recent Ising preprints by [guochen wang, generated by OpenAI Codex](https://hexagonmath.org/pdf/2612.02303v2) §2 Lemma 2.1 (transverse waves with summability and two reflected planes) and [Dave Goel](https://hexagonmath.org/pdf/2612.03270v1) (5.5) and §6.1 (two increasing linear majorants, association and reflection log convexity) suggest testing the spatial Fourier measure and the extension to products separately. No Ising result or order comparison is imported. [Finite checks](shell212c.py) cover the stencil, a changed stencil, Parseval and Gaussian quadrature. Same-family work without independent or formal verification.

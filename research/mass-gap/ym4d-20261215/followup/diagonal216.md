# DG216. From coordinate cones to the Euclidean momentum cone

27 December 2026 UTC. Working argument at fixed cutoff on the **same** stationary infinite-volume Wilson laws as [MT200 §1](match200.md). Assume the axial transfers, the signed coordinate swaps and their reflection positivity from [QR129i (1)](rigidity129i.md), and [MA53 (2)](match53.md) for each ordered pair. Use the reflected completions of bounded local gauge-invariant future words. No mass gap or phase uniqueness is assumed. This does not claim rotational covariance or full relativistic locality.

For lattice energy $E_i=-\log R_i$ in direction $i$ and principal tangential momentum $\mathbf p$, for every $\epsilon>0$ there exists $\delta>0$ independent of the law and cutoff such that on the joint spectrum
$$
                E_i\ge(1-\epsilon)|\mathbf p|_2
                         \quad (|\mathbf p|_2<\delta).               \tag{1}
$$
Consequently $H\ge|\mathbf P|_2$ on a physical match with the positive-buffer tightness of [AX216 §2](axis216.md), by passing bounded spectral bands there. The proof amplifies a symmetric Laurent polynomial. Its inverse has a pole **inside** the unit circle. A raw correlation estimate is required before the truncation can be removed.

## 1. Raw decay in two directions at once

Write $U,W$ for raw shifts in axes $i,j$. Let $Q$ be a spectral projection of shifts in a subset of the **other** coordinates, using the same Borel set in each representation. Suppose that in both axial reflected spaces over $Q$ one has $E_i,E_j\ge\omega>0$, respectively. For local words $A,B$ put
$$
                  c(n,l)=\langle A,U^n W^l Q B\rangle_{\rm raw}.
$$
Here and below one can approximate the indicator by trigonometric polynomials in the spectator shifts in second norm for the finite sum of the raw and relevant reflected vector measures. The shifts do not change support in $i,j$. Thus all the pairing identities extend to the indicator.

For $n>h$, with $h$ larger than twice the two support radii, axial reflection gives
$$
 c(n,l)=\int e^{-(n-h)E_i+ilp_j}\,d\nu,\qquad E_i\ge\omega .       \tag{2}
$$
Indeed move the earlier word into the past with its last possible time at zero, reflect it and use the joint spectral resolution between it and the later future word, assigning the spare fixed shifts to the ends. The complex measure has finite variation. The same representation holds with the two axes exchanged and for negative tails by reversing the corresponding ordering. In particular $|c(n,l)|\le C e^{-\omega\max(|n|,|l|)}$ with constants allowed to depend on all fixed data.

For any $0<b<1/\sqrt2$, when $\omega$ is sufficiently small depending only on $b$, we claim, for every $\sigma>0$,
$$
             |c(n,l)|\le C_\sigma
                 e^{-(b\omega-\sigma)(|n|+|l|)} .                  \tag{3}
$$
Form the Fourier series with coefficients $c(n,l)e^{-\sigma(|n|+|l|)}$. With either real argument fixed the function is holomorphic in the other argument $z$ off the rays
$$
                  2\pi\mathbb Z+i\{y: |y|\ge\omega\}.
$$
Indeed sum the two geometric tails of (2), leaving finitely many central frequencies. On compact subsets of the slit plane the geometric denominators stay away from zero, uniformly for $E_i\ge\omega$. The remaining real-frequency sum costs at most a constant times $\sum_l e^{-\sigma|l|}$. This last smoothing avoids any density assumption on transverse spectral measures.

Here are details of the joint continuation. Choose $\alpha$ with $2\arcsin b<\alpha<\pi/2$, then a sufficiently large fixed $R$ and put $s=\operatorname{arsinh}(\alpha/R)$. For each real center $x\in[-\pi,\pi]$, use one of the following $2\pi$-periodic maps from the closed strip $|\Im\theta|\le s$:
$$
 z(\theta)=
 \begin{cases}
 \omega\sinh(u+R\sin\theta),\quad u=\operatorname{arsinh}(x/\omega),
                                            & |x|\le\omega^{1/3},\\
 x+\sqrt\omega\,R\sin\theta,                & |x|>\omega^{1/3}.
 \end{cases}
$$
Both map the real line into the real line and the strip away from the excluded rays. In the first case the inner argument has imaginary part at most $\alpha$ in modulus, the real part of $z$ is $O_R(\omega^{1/3})$, and when it is zero one has $|\Im z|<\omega$. In the second case the real displacement is $O_R(\sqrt\omega)$, smaller than the distance to $2\pi\mathbb Z$.

After these substitutions in both variables the double Fourier coefficients in the real $\theta$ variables are bounded by
$C\exp[-s\max(|n|,|l|)]$. Move the contour of just the larger frequency, keeping the other argument real. Thus the Fourier series is jointly holomorphic for $|\Im\theta_1|+|\Im\theta_2|<s$, agreeing on the real plane by Fourier uniqueness. The inverse near $\theta=0$ reaches the whole segment $z=x+iy$, $|y|\le b\omega$. Indeed in the first case
$$
 \left|\operatorname{arsinh}((x+iy)/\omega)-u\right|
     \le\arcsin(|y|/\omega)
$$
by integration along the vertical segment, since $|1+(v+it)^2|\ge 1-t^2$. Invert the sine near zero. This gives $|\theta|\le(\arcsin b)/R+O(R^{-3})<s/2$. In the second case the inverse is $O(\sqrt\omega/R)$. There is strict slack throughout, so each real center admits a small open rectangle around its entire segment. Products of these rectangles glue on overlaps by uniqueness from real intervals, also across periods. Shifting the original two Fourier contours by $b\omega$ with the corresponding signs proves (3), including the removal of the smoothing factor at cost $\sigma$. No constant in (3) must be uniform as $\sigma$ decreases.

## 2. A truncated inverse across the swap

Choose $0<a<b\omega$ and then $\sigma$ with $b\omega-\sigma>a$. Write $J$ for axial time reflection in $i$ and $S$ for the swap of $i,j$. Define
$$
  q(z)=2\cosh a-z-z^{-1},\qquad
  h_L(z)=\left[q(z)^{-N}\right]_{\text{Taylor at }0,\ \deg\le L}.
$$
At fixed integer $N\ge1$, the Taylor series starts at degree $N$ since
$q(z)^{-N}=(-z)^N(1-e^az)^{-N}(1-e^{-a}z)^{-N}$.
The coefficients of degree $l$ are $O_{a,N}((1+l)^{2N}e^{al})$ by binomial expansion. For $L\ge 2N$,
$$
     q(z)^N h_L(z)=1+\sum_{r=L+1-N}^{L+N}d_r z^r,
                    \quad |d_r|\le C_{a,N}(1+L)^{2N}e^{aL}.         \tag{4}
$$

For a local future word $F$ with $j$-coordinates in $[-d,d]$, put $c_0=d+1$ and
$$
                      G=U^{c_0} h_L(U) q(W)^N QF .
$$
Its support in the two displayed coordinates is in $x_i>|x_j|$. Indeed the time powers start at $N$ and the other exponents range from $-N$ to $N$. Thus $G,SJG$ are on the positive side $x_i>x_j$ for the swap, including before the spectator approximation limit. As in [MA53 (4)](match53.md), with $D(A,B)=\langle SA,B\rangle_{\rm raw}$,
$$
            \|[G]_i\|^4\le D(G,G)\,D(JG,JG).
$$
The first right factor is the raw pairing of $SF$ with
$$
 U^{c_0}W^{-c_0}\,[q(U)^N h_L(U)]\,[q(W)^N h_L(W^{-1})]\, QF .
$$
The second uses $SJF,JF$, reversed prefactor and interchanges the inverse signs in the two Taylor factors. These formulas follow by moving the left multiplier to the right and using $q(z^{-1})=q(z)$ and real coefficients. With $N$ fixed, (4) and (3) kill every remainder as $L\to\infty$. A term with two remainders costs $O_{a,N}((1+L)^{4N}e^{2aL})$ but gains $e^{-2(b\omega-\sigma)L+O(1)}$. The single remainders have the analogous one-coordinate saving. Each limiting factor is bounded by $\|F\|_{\rm raw}^2$.

On the reflected left, $h_L(R_i)Q$ converges in norm on the projected subspace since $R_i\le e^{-\omega}<e^{-a}$ there. Hence the joint measure of $[F]_i$ satisfies
$$
 \int_Q e^{-2c_0 E_i}
       \left|\frac{q(e^{ip_j})}{q(e^{-E_i})}\right|^{2N}d\nu_F
                   \le \|F\|_{\rm raw}^2 .
$$
The infinite-energy integrand is zero. Only now send $N\to\infty$. By density, everywhere on the projected finite-energy space in spectral measure,
$$
                         \cosh E_i\ge 2\cosh a-\cos p_j .           \tag{5}
$$
Replacing (3) by axial decay alone would justify only $2a<\omega$ in this proof, losing part of the spectator term.

## 3. Iteration

Induct on the number of tangential coordinates in (1). The one-coordinate case follows uniformly from MA53 (2). Suppose the bound holds for that many coordinates, denoted by $\mathbf q$. Add another, $j$, to the estimate for axis $i$. For $0<\eta<1/2$ use the common spectral filter
$r\le|\mathbf q|_2\le\delta_\eta/2$ on the spectator shifts. The induction hypothesis in **both** axes gives $\omega=(1-\eta)r$. Choose $a=(1-\eta)\omega/\sqrt2$ and $b$ strictly between $(1-\eta)/\sqrt2$ and $1/\sqrt2$. Shrink the upper radius if needed, uniformly in the law, for (3). Taking countably many rational $r$ approaching $|\mathbf q|_2$ from below in (5) gives
$$
       \cosh E_i\ge 2\cosh((1-\eta)^2|\mathbf q|_2/\sqrt2)-\cos p_j .
$$
At $\mathbf q=0$ use MA53 (2). Taylor expansion of the right member at zero and monotonicity of $\cosh$ yield (1) on shrinking the radius again and taking $\eta$ sufficiently small. Closed support gives the statement on the spectrum inside the open ball. Two such additions suffice. No diagonal transfer generator is required.

**Scope and check.** The prior proof step is MA53 (3)–(4). For the separate extension compare [Jan Boman, Proposition 1, pp. 137–138, (2)](https://staff.math.su.se/jabo/Siciak_2017.pdf) and [MC214 §7](match214.md). Boman deforms one coordinate at a time in a localized Fourier integral to exclude nonzero analytic wavefront directions. Here the explicit one-coordinate contours, strip width and two-frequency summability supply the quantitative constant. [Finite diagnostics](diagonal216.py) test the slit geometry, truncation, crossed pairing and a massive lattice dispersion. No physical lower at zero momentum follows. Independent review of the slit continuation and both cancellation identities, including all inputs, remains open.

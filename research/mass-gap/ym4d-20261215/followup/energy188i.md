# EC188i. A signed test, a joint square and an earlier trace

23 December 2026 UTC. OpenAI Codex. Working argument. [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round188i.md). We try to transfer the reciprocal-time estimate of [OL188i](link188i.md) to the joint square in the long-period regime. The first result uses the heat at **any earlier even period**. The second refutes a volume-free power comparison from positivity, a bounded current-period trace and single-coordinate regularity alone.

## 1. An upper at fixed coupling

Use the full ordinary pure Wilson law of OL §1. Normalize the transfer $T$ by its top eigenvalue, $Z_t=\operatorname{Tr}T^t$, $K_t=T^t$, and use the same spatial link at $x=X_0$ and $z=X_j$ on period $2j$. Denote the mixed three by three block of $\log K_j$ by $B$, its signed supremum over separate identical unit-bounded vector fields by $A$, and the full opposite-link redraw variance by $D$, as in OL. Thus $x,z$ have density $K_j^2/Z_{2j}$ where the square is pointwise. Put $U=\beta^2$. For all integers $4\le k<j$,
$$
 \boxed{\qquad
   2D\le E\|B\|_{\rm F}^2
     \le U E\|B\|_{\rm F}
     \le C U^2 Z_{2k}(A/U)^{1-k/j}.\qquad}                          \tag{1}
$$
In particular use $A/U\le C/j$ by OL (1). At fixed coupling on any growing sequence with $\log Z_{2k}=o(j)$ and $k/j\le1-\delta$ for fixed $\delta>0$, an exponential upper on $A$ gives one on $D$ with at least $\delta$ times the exponent. The earlier power can be **closer to the actual period** than the half-period in [SL187i (3)](single187i.md). No ratio of pointwise diagonal and off-diagonal kernels is estimated.

For example if $\log Z_{2k}\le(\delta-\epsilon)\log j$ with $\epsilon>0$ on those sizes, (1) gives $D\le C U^2 j^{-\epsilon}$. On larger volumes a trace bound may be unusable. The trace in (1) has no spatial divisor.

To see the initial inequalities note that $B$ is a conditional cross covariance of the two incident temporal scores on one bridge, each of norm at most $\beta$. The Hilbert–Schmidt bound $U$ follows by conditional Cauchy. For the first inequality apply the gap 2 uniform in the tilt on the single-sphere fibres of [SC119 §1](singular119star.md). In the other direction for each integer $m>1$,
$$
                   A^2\le E\|B\|_{\rm F}^2\le C_{\beta,m}D^{1-1/m}.  \tag{2}
$$
Indeed on that sphere subtract the Haar average from $\nabla_{x_e}\log K_j$ while holding the other links fixed. Its integrated squared second norm with Haar on the active coordinate is at most $C_\beta D$ by the lower bound on the conditional density. All fixed derivatives there are bounded by $C_{\beta,m}$, by differentiating the incident positive weights under the integral and dividing by the kernel, then using the log derivative rule. Use Hölder on the spherical harmonic sum between order zero and order $m$ for the first derivative, average by concavity and return to the true density by its upper bound. Thus exponential smallness of $D$ always gives that of $A$ at half rate by taking time roots before $m\to\infty$.

## 2. Cutting the sum of two energies

Use the real orthonormal eigenfunctions $\phi_a$ on the positive spectrum with eigenvalues $e^{-E_a}$. The matrix kernel
$$
 L_j(x,z)=K_j(x,z)^2 B(x,z)/Z_{2j}
   =Z_{2j}^{-1}\sum_{a<b} e^{-j(E_a+E_b)} v_{ab}(x)v_{ab}(z)^t,\quad
 v_{ab}=\phi_a\nabla_e\phi_b-\phi_b\nabla_e\phi_a                    \tag{3}
$$
is positive by expansion of the two by two determinant. Its signed norm is exactly $A$. Unlike the integration of an absolute value of $B$ alone, the joint mean $E\|B\|_{\rm F}$ is exactly the product-Haar first norm of $L_j$. All finite powers used below have smooth kernels. The series can first be truncated in the eigenbasis. Indeed both $\sum_a e^{-k E_a}|\phi_a(x)|^2$ and its version with $|\nabla_e\phi_a(x)|^2$ are bounded at fixed size by Parseval or Bessel on the one-step kernel and its derivative at $x$, since $k\ge 2$. Thus the positive series in (3) has finite trace and converges in product first norm as well.

Any positive subkernel of (3) of rank at most $d$ has product first norm at most $C\sqrt d\,A$. Indeed write it as $V(x)V(z)^t$ with three row vectors $v_i(x)$ in $\mathbb R^d$. For every unit $u$, $\int |v_i(x)\cdot u|\,dx\le\sqrt A$ by testing in just coordinate $i$ with the corresponding sign, using positive domination. Integrate this bound over a standard Gaussian direction without normalizing, to get $\int |v_i|\le C\sqrt{d A}$. For each entry first integrate in $z$ using $u=v_i(x)/|v_i(x)|$ when nonzero, then in $x$.

Here is a continuous split that controls the rest without a factor growing with $j$. Put $l=j-k$ and choose a threshold $H\ge0$. From each pair at energy $b=E_a+E_{a'}$ keep in the high part the weight
$$
                    e^{-lH}e^{-kb} e^{-l|b-H|}.
$$
It agrees with $e^{-jb}$ on $b\ge H$ and lies between zero and that weight otherwise. Thus the complementary low part is positive with rank at most $e^{2kH} Z_{2k}^2$ by counting pairs. Its cost is at most $C e^{kH}Z_{2k} A$.

Use $e^{-|v|}=\int_{\mathbb R} e^{itv}\,dt/(\pi(1+t^2))$, the elementary Fourier transform of the two-sided exponential. The high part is therefore an average, times $e^{-lH}/Z_{2j}$ and phases of modulus one, of the determinants
$$
             K_w\,\nabla_x\nabla_z^t K_w
                      -(\nabla_x K_w)(\nabla_z K_w)^t,\qquad w=k-itl
$$
in the designated coordinates. Each has product first norm at most $C U Z_{2k}$. To verify, the squared second norm of $K_w$ is $Z_{2k}$. A one-end derivative has squared second norm the same as at $k$ by orthogonality at the other end. For the two-end derivative the squared second norm is at most that at $k$. Its sum has coefficients $e^{-k(E_a+E_b)}|\langle\nabla_e\phi_a,\nabla_e\phi_b\rangle|^2$ times phases, with vector inner product integrated over the row. At real $k$ the absolute derivative bounds are $C\beta K_k$ and $C\beta^2 K_k$ by bounded incidence at disjoint ends. Product Cauchy proves the claim and the same estimates allow truncation and passage to the limit. This Fourier calculation uses both complex powers with the **same** phase.

As $Z_{2j}\ge1$ the total is bounded by
$$
       C Z_{2k}\left(A e^{kH}+ U e^{-(j-k)H}\right).
$$
Take $H=j^{-1}\log(U/A)$, which is nonnegative. At $A=0$ increase $H$ indefinitely. This proves (1). The large-rank loss measures how much a signed test with separate fields can miss.

## 3. A positive transfer counterexample at bounded current trace

The following is a comparison class. It has a single sphere coordinate, homogeneous positive reversible steps, a bounded one-coordinate likelihood ratio under replacements and a bounded trace at the period measured. It has **nonlocal** interactions, no Wilson plaquette or gauge structure and a rapidly growing row. It refutes an inference using only those first properties. It makes no assertion about a Wilson gap.

Use product probability on two sign lists $\sigma,\tau$ of lengths $m=4^j$ and $d=2j^2$, with one independent round $S^3$ coordinate $u$. Write $x=(\sigma,\tau,u)$ and $z=(\sigma',\tau',u')$, with
$$
 f(x)=\tanh\left(\textstyle\sum_i\tau_i+\operatorname{Re}u\right),
 \quad P_r=\prod_{i=1}^m(1+r\sigma_i\sigma_i'),\qquad
 C_\pm(r)=(P_r\pm P_{-r})/2 .
$$
Use the same step rule at all sizes with $\rho=1/2$,
$$
                   T(x,z)=C_+(\rho)+f(x)f(z)C_-(\rho).
$$
This is strictly positive pointwise by the two product terms with factors $1\pm f(x)f(z)$. It is Markov and positive semidefinite by the sign characters. Each change of one $\sigma_i$ costs a ratio at most three. A change of one $\tau_i$ or of $u$ changes either $1\pm f(x)f(z)$ by at most a fixed ratio, since the log derivative in the argument of the tanh is bounded by 2. The same is true of every fixed-order log derivative on the sphere with an order-dependent constant. For example write $1+b\tanh t=((1+b)e^t+(1-b)e^{-t})/(2\cosh t)$ with $|b|\le1$. Thus the sharp variation below does not require a divergent force on the observed coordinate.

Let $\lambda=E f^2$ under the single product row. For $j\ge4$,
$$
    1-\lambda\asymp j^{-1},\qquad E|\nabla_u f|\asymp j^{-1},
                         \qquad E|\nabla_u f|^2\asymp j^{-1}.
$$
The binomial atom at zero is comparable to $1/j$ by the central binomial estimate and is maximal. Sum the exponentially decreasing tails of $\operatorname{sech}^2$ over even values of the sign sum. Restricting $|\operatorname{Re}u|\le1/2$ at zero proves the lower bounds. Consequently $\alpha=\lambda^{j-1}$ stays between two constants strictly inside $(0,1)$. Put $r=\rho^j$. The even sign characters have the constant projection in the other variables and the odd characters use the rank-one kernel $f(x)f(z)$. Hence
$$
        K_j=C_+(r)+\alpha f(x)f(z) C_-(r),\qquad
        Z_{2j}=a+\lambda^{2j}b,\quad
        (a,b)=\left(\frac{(1+r^2)^m\pm(1-r^2)^m}{2}\right)_{+,-}.
$$
Here $a=E C_+^2$, $b=E C_-^2$ with independent product rows. Both are comparable to one since $m r^2=1$. Yet $Z_{2k}\ge(1+\rho^{2k})^m/2$ for any $k$, unbounded very rapidly already at $k=\lfloor(1-\delta)j\rfloor$ for $0<\delta<1$.

Take the definitions of $A,D$ on coordinate $u$. We get
$$
            \boxed{\qquad A\asymp 2^{-j}j^{-2},\qquad
                       D\asymp j^{-2}.\qquad}                        \tag{4}
$$
Indeed the determinant kernel in (3) is exactly
$$
   (\alpha/Z_{2j}) C_+(r)C_-(r)
                   \nabla_u f(x)\nabla_{u'} f(z)^t .
$$
The sign kernel product equals $(1+r^2)^m C_-(2r/(1+r^2))/2$. The top character eigenvalue of the latter $C_-$ is $2r/(1+r^2)$, attained on a single sign. For fixed $\sigma$, contracting $\nabla f$ against a bounded field and integrating out the other variables gives at most $E|\nabla f|$ in absolute value. Equality with the desired sign is obtained by the unit gradient times $\sigma_1$ (zero where undefined). Thus
$$
           A=(\alpha/Z_{2j})(1+r^2)^m
                       \frac{r}{1+r^2}(E|\nabla f|)^2 .
$$

For the square and redraw write $h=C_-(r)/C_+(r)$. The first derivative at $x$ is
$$
              \nabla f(x)\frac{\alpha h f(z)}
                                     {1+\alpha h f(x)f(z)} .
$$
The scalar fraction as a function of $f(z)$ has absolute derivative between $c|h|$ and $C|h|$ with constant sign. Given the whole exterior of $u'$ on the circle, including both **actual neighboring rows**, the sphere law is comparable to uniform by the ratio bound on both incident steps. The two-copy variance formula therefore compares the conditional variance of this vector, above and below, with
$$
         |\nabla f(x)|^2 h^2\,\operatorname{Var}_{u'} f(\tau',u') .
$$
Averaging only needs the ordinary opposite rows $K_j^2/Z_{2j}$, comparable to $C_+(r)^2/Z_{2j}$. The sign integral of $C_+^2 h^2$ equals $b$ and the average sphere variance over $\tau'$ is comparable to $1/j$ by the same central atom and tail estimates. This gives (4). By a direct derivative the joint mixed square is of the same order as $D$.

In particular no uniform upper $D\le C A^\gamma$ with $\gamma>0$ fixed follows from these controls, even allowing a polynomial in $j$ and any bounded function of the current trace. This is compatible with OL. The signed test can be small on separate row functions when the joint response uses many modes. The obstruction in this example is not an exhibited low positive Wilson energy. It is the failure of the **reverse** comparison from signed to squared without more spatial or spectral data.

The [finite control](checks188i/energy.py) evaluates a cut and its discarded determinant, the optimized sign test and the conditional neighbor variance in a finite version. Neither the power comparison on smaller volumes nor this counterexample gives the desired exponential upper for the Wilson law.

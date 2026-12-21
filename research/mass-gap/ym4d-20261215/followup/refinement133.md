# RF133. A smaller radius and period in the shell estimate

21 December 2026 UTC. Working refinement of [SM133](shellmore133.md) and [SH133](shell133.md). Keep their ordinary pure isotropic four-dimensional Wilson SU(2) law, probability Haar, plaquette cost, phase hypotheses, transported rows, common exterior and auxiliary second norms. The positive rate on the log trace remains open.

## 1. Width and radius

Let $M=\log R\to\infty$ for exterior radius $R$. Put
$$
 h=2w\ge4,\quad U=1+\beta,\quad \beta\ge1,\qquad
 W_*=U h^6+h^7,\qquad
 \rho=\frac{W_*}{U h^6}=1+\frac hU,\qquad
 D=1+\frac{\log(2+h)}{\log(2+\rho)}.
$$
The prediction estimate SH133 (2) holds under
$$
                           W_* D^3=o(M).                            \tag{1}
$$
In particular $U w^7=o(M)$ suffices at arbitrary coupling. Indeed $W_*D^3/(U h^7)=\rho D^3/h$ is bounded. For $\rho\ge\sqrt h$ use $D=O(1)$ and $\rho\le1+h$. Otherwise use $D=O(\log(2+h))$ and $\rho/h\le1/\sqrt h$. If $U\le C h^{1-\delta}$ with fixed $C,\delta>0$, then $D=O_{C,\delta}(1)$, so $w^7=o(M)$ suffices. At any coupling $D\le C'\log(2+h)$.

Choose
$$
 H=\log(2+M/U),\qquad d=1+\frac{H}{\log(2+\rho)},\qquad
 r_*=w+\lceil C_0 h^2 d\rceil+4,\qquad b=U(1+r_*)^2.                \tag{2}
$$
Here $C_0$ is a sufficiently large absolute constant fixed at the end. For $K=M/W_*$ one has $K\to\infty$ and $H=\log(2+K h^6\rho)\le C\log(2+h)+\log(2+K)$. Thus $d\le C[D+\log(2+K)]$ and $W_*d^3=o(M)$ by (1). In particular $b=o(M)$ and $r_*^3=o(M)$.

Use $D_j(r)$ of SM133. The terminal log bound in SM133 §1 costs at most
$$
 C\{h(1+r_*)^3+\beta[(1+r_*)^3+h(1+r_*)^2]\}
       =O_{C_0}(W_*d^3)=o(M).
$$
The width-one comparison costs $O(\beta(1+r_*)^3)=o(M)$ in addition to its $-M/32$. Thus $f_j(r)=\log\max(D_j(r),e^{-M})$ satisfies $f_j(r)\le o(M)$ and $f_1(r)\le-M/32+o(M)$ uniformly on $1\le j\le2h$, $w\le r\le r_*$. The radial comparison in SM133 gives $\sigma=f_j(r+1)-f_j(r)\ge-C_2 b$.

## 2. Approximation at the actual coupling

For $2\le j\le2h-2$ and $w\le r<r_*$ we claim
$$
  2 f_j(r)\le f_{j-1}(r+1)+f_{j+1}(r+1)
                     +C_3 H b\sqrt{\rho}+C_4 d\,\sigma .            \tag{3}
$$
In SM133 (2) retain the two shell measure changes, the Haar terminal variables and the prior endpoint weight $V(x,z)$. Above the floor put $\tau=\max(0,\sigma)$ and use Taylor degree
$$
             \ell=\left\lceil C_1\,\frac{b+\tau}{\log(2+\tau/b)}
                     \right\rceil .                                \tag{4}
$$
Let $|\log V|\le A b$. For any required fixed $A'>0$ the uniform error replacing $V$ by this polynomial is at most $e^{-A'b-\tau}/16$ for sufficiently large $C_1$. Indeed with $x=\tau/b$ the ratio $(1+x)/[\sqrt{2+x}\log(2+x)]$ has positive infimum. Thus $\log[(\ell+1)/(e A b)]\ge\frac12\log(2+x)$ for large $C_1$. Bound the remainder by $e^{Ab}(e A b/(\ell+1))^{\ell+1}$. Choose $A'$ large enough for all inverse shell weights and factors of SM133 (2). The resulting error in $p$ in the $W_I$ norm is at most $\|\sqrt W p\|_2/8$ since $D_j(r+1)\le e^\tau D_j(r)$ above the floor and $D_j(r)\le e^{Cb}\|\sqrt Wp\|_2$.

The other approximation is unchanged. For $k=\lceil M\rceil$ project the output on the shell-adjacent inner links $B$ to total degree at most $k$. The affine exponential $V K_B$ in those output variables has exponent bounded by $O(b)$. Its Taylor error through degree $k$ is at most $e^{-3M}$ eventually by $b=o(M)$. Hence the second-norm error of the harmonic projection in $p$ is at most $e^{-2M}$ using SM133 (2), the Haar second-norm contraction of $K_I$ and the terminal bound. This is negligible against $\|\sqrt W p\|_2\ge e^{-M-C b}$.

For degree $a$ the ratio of successive one-link convolution eigenvalues is $I_{a+2}(\beta)/I_{a+1}(\beta)$ as in SP132. We need
$$
 0<\frac{I_{a+2}(\beta)}{I_{a+1}(\beta)}\le1,\qquad
 \frac{I_{a+1}(\beta)}{I_{a+2}(\beta)}\le1+\frac{2(a+2)}{\beta}.       \tag{5}
$$
For the first take the logarithmic derivative in $\beta$ of
$$
 \int_{-1}^1 e^{\beta x}(1-x^2)^{a+1/2}\,dx
   =\sqrt\pi\,\Gamma(a+3/2)(2/\beta)^{a+1} I_{a+1}(\beta).
$$
The identity follows by expanding the exponential and integrating the even powers by the beta integral. The right log derivative equals $I_{a+2}/I_{a+1}$ by the defining positive series. The left log derivative is a biased mean of $x$ in $(0,1)$. For the reciprocal use $I_{a+1}-I_{a+3}=2(a+2)I_{a+2}/\beta$ and the first bound at the next degree.

Use $\Pi$ and $P_\zeta$ of SM133 with (4). The log norm of $K_B^{-1}\Pi P_\zeta K_B$ is at most
$$
        C b+C(1+r_*)^2\log(2+M)+C\ell H\le C H(b+\ell).              \tag{6}
$$
Indeed $\tau\le M+o(M)$, hence $\ell=O(M)$. On each spherical harmonic block pair multiplication by the polynomial costs at most $e^{A b}$ and vanishes unless the sum of absolute degree changes is at most $\ell$. Every relevant degree is at most $k+\ell$, so (5) charges at most $C H$ per unit change. The number of block pairs is at most $(k+\ell+1)^{2|B|}$ with $|B|\le C(1+r_*)^2$. These are operator norms on the full degree spaces. Finally $\log(2+M)\le\log U+H\le C U H$, giving (6).

If $\tau/b\le\sqrt\rho$, then $\ell\le C b\sqrt\rho$. Otherwise $\log(2+\tau/b)\ge\frac12\log(2+\rho)$ and $b\le\tau$, so $H\ell\le C d\,\tau$. All remaining inverse shell factors in SM133 cost $O(b)$ in log. The weighted Cauchy estimate of SM133 §3 gives the error $C H b\sqrt\rho+C d\,\tau$ in (3) before replacing $\tau$ by $\sigma+C_2 b$. At the floor the same inequality with $\tau$ is automatic. Since $d\le C H$, increasing $C_3$ proves (3) everywhere. These constants are independent of $C_0$, since all local geometric costs use $b$ and $\ell=O(M)$ holds eventually for each fixed $C_0$ with the same eventual upper multiple.

## 3. Accumulation and physical period

Put $a=C_4 d$. Move $-a f_j(r)$ to the left in (3) and divide by $2+a$. Use the SH133 walk that increases radius by one each step and changes width by $+1,-1,0$ with probabilities $1/(2+a),1/(2+a),a/(2+a)$. Stop at widths $1,2h-1$ or after $\lceil2(2+a)h^2\rceil$ steps. Choose $C_0$ in (2) to accommodate this many steps. The mean unrestricted exit time from width $h$ is $(h-1)^2(2+a)/2$, so a lower exit by truncation has probability at least $1/4$ by symmetry and Markov's inequality. The cost per step is at most $C H b\sqrt\rho/(2+a)$. Its total is at most
$$
 C h^2 H b\sqrt\rho
 \le C' U h^6 d^3 \sqrt\rho\,\log(2+\rho)
 \le C'' W_* d^3=o(M),                                               \tag{7}
$$
using $H\le d\log(2+\rho)$ and $\log(2+\rho)\le C\sqrt\rho$. The terminal bounds give $f_h(w)\le-M/128+o(M)$. The return to ordinary densities in SM133 §1 costs $O(h w^3\log U)=o(M)$ in log. The reflections and translation average in SH133 §4 apply since $\beta w^4=o(M)$.

Use SH133 §5 on its selected phases, reflection, information and refinement premises. Put $W_m=(1+\beta_m)m^6+m^7$ and $D_m=1+\log(2+m)/\log(3+m/(1+\beta_m))$. For a single even $n$ per cutoff the sufficient period and conclusion become
$$
 t=n/m,\qquad W_m D_m^3=o(t),\qquad
 H_{\rm centered}\ \ge\ \liminf_m \frac{-\log a_{\beta_m}(n)}{t}.       \tag{8}
$$
For example choose $t\sim W_m D_m^3\log\log(10+m)$ and round $n$ to even. Enlarge the mark width to $w=\lceil c m\rceil$ with fixed $c>0$ sufficient for the fixed physical window. Then $W_*,D$ are comparable with $W_m,D_m$ up to constants depending on $c$. Thus (1) holds at $M=\log\lfloor e^{\eta t}\rfloor$ for fixed $\eta>0$. The cost $e^{C\beta_m w^4}$ in SP132 (5) is subexponential in $t$. Use the ordinary transfer with full gauge projection, both spatial halves, all time links and its own Perron divisor, taking the spatial limit first at each cutoff as in SH133 (6). This gives (8) on exactly that centered completion. The two-step period shift in the positive entropy test is allowed since $\log n=o(t)$ and $t/(1+\beta_m)\to\infty$. No positive value for the right side of (8) is established.

[Finite checks](refinement133.py) test the two shell laws and the need to distinguish a Haar endpoint from a transition, and sample the Taylor costs in both parameter regimes. They do not prove convergence or uniformity.

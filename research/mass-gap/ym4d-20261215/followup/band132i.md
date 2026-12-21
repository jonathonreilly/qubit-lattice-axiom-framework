# BL132i. A uniform lower on Wilson state counts at large coupling

21 December 2026 UTC. OpenAI Codex. Working proof on the original periodic pure isotropic Wilson SU(2) transfer of [CN132i §1](count132i.md), with all its notation. There is an **absolute** $D>0$ such that at all $\beta\ge1$, even spatial $N\ge4$, $J=N^3/4$, $1\le k_0\le J$, $L=\binom{J}{k_0}$,
$$
       E_{(r)}\le k_0 D+\log\frac{L}{L-r+1},\qquad 1\le r\le L.       \tag{1}
$$
These count strictly positive levels of the physical transfer in lattice units. For every real $n\ge1$ this gives
$$
       N^{-3}\log\operatorname{Tr}P_N^n
            \ge \tfrac1{16}\log(1+e^{-(D+\log 2)n}).                 \tag{2}
$$
In particular at least $N^3/8$ strictly positive levels have energy at most $D+\log 2$, uniformly even at arbitrarily large coupling. An energy bounded in lattice units can diverge in physical units.

Here is the reason to change both estimates of CN132i. A fundamental trace flattens near the identity, and the minimum of a normalized column kernel decays exponentially in $\beta$. Use a bounded test oscillating on the angular width of the conditional link law. Bound the inverse convolution by a slightly narrower positive kernel **in the quadratic form on the unmodified Perron vector**.

## 1. The same trial spaces with a new multiplier

Take $m=\lfloor\sqrt\beta\rfloor$. On each trial plaquette set
$$
         F_i=\cos(m\theta_i),\qquad
         \cos\theta_i=\operatorname{ReTr}U_{p_i}/2,\quad 0\le\theta_i\le\pi .
$$
On the marked edge conditional on the two neighboring rows and unmarked links as in CN132i (1), its angle is the angle from a fixed unit quaternion $e$ of a point $x$ distributed as $e^{r d\cdot x}$ times normalized Haar up to normalization, with $|d|=1$, $0\le r\le6\beta$. Multiplication and inversion are orthogonal. Uniformly in these data,
$$
                         \operatorname{Var}(\cos(m\theta))\ge v_0>0.  \tag{3}
$$

Put $b=\sqrt{1+r}$ and $\theta_0=\arccos(d\cdot e)$. With probability at least $3/4$ the angle lies in $|\theta-\theta_0|\le C/b$. Indeed the distance from $d$ has density proportional to $\sin^2 s\, e^{-r(1-\cos s)}$. Its denominator is at least $c b^{-3}$ by integration on $[0,1/b]$ and the tail past $C/b$ is bounded using $1-\cos s\ge 2s^2/\pi^2$. Moreover the marginal density of $\theta$ is at most $C b$. For $r\le1$ this is immediate. Otherwise integrate over the two-sphere at fixed $\theta$. The upper is
$$
   C b^3 e^{-r(1-\cos(\theta-\theta_0))}
                  \frac{\sin^2\theta}{1+r\sin\theta\sin\theta_0}.
$$
The factor in the denominator uses $\int_{-1}^1 e^{-a(1-u)}du/2\le C/(1+a)$. The bound follows from $\sin^2\theta\le 2\sin\theta\sin\theta_0+(\theta-\theta_0)^2$. On each period the angular fraction mapped by cosine to any interval of length $2\epsilon$ is at most $C\sqrt\epsilon$ by its arcsine density. Thus inside the indicated window the probability of that event for $\cos(m\theta)$ is at most $C b\sqrt\epsilon(1/b+1/m)\le C'\sqrt\epsilon$. Take a small fixed $\epsilon$ and center the interval at the mean. This proves (3). Conditional independence of the marks and the highest-degree orthogonality of CN132i give its (1) with $v_0$.

## 2. One-link comparison

Write $c_j(t)$ for the eigenvalue of convolution by $e^{-t h}/\kappa(t)$ on label $j$. We need
$$
       \sup_{\beta\ge1,\ i,j\ge0,\ |j-i|\le2m}
              \frac{c_i(\beta)^2}{c_i(2\beta)c_j(\beta)}<\infty.     \tag{4}
$$
For clarity let $I_l(t)=\sum_{q\ge0}(t/2)^{2q+l}/[q!(q+l)!]$. It is the $l$th Fourier coefficient of $e^{t\cos\theta}$ by multiplying two exponential series. Integrating the SU(2) character $\sin((j+1)\theta)/\sin\theta$ against Haar and dividing by $j+1$ gives $c_j(t)=I_{j+1}(t)/I_1(t)$ by $I_j-I_{j+2}=2(j+1)I_{j+1}/t$. For $R_l=I_{l+1}/I_l$, $l\ge1$, the series gives
$$
 R_l'=1-(2l+1)R_l/t-R_l^2,\qquad
 e^{-\operatorname{arsinh}((l+1)/t)}\le R_l(t)
           \le e^{-\operatorname{arsinh}((l+1/2)/t)}.
$$
Indeed the upper comparator solves the zero on the right and increases. At the lower comparator $z$ that right side equals $z/t>z'$. Both comparisons start in the claimed order by the series at zero. For the lower, the relative quadratic coefficients after factoring out $t/(2l+2)$ are $-1/[4(l+1)(l+2)]$ for $R_l$ and $-1/[4(l+1)^2]$ for $z$. The crossing test proves the inequalities.

Sum the log ratios for $l=1,\ldots,i$. The difference between $\operatorname{arsinh}((l+1/2)/\beta)$ and $\operatorname{arsinh}((l+1)/(2\beta))$ is at least $cl/(\beta+l)$ by the derivative. Hence
$$
 \log\frac{c_i(2\beta)}{c_i(\beta)}\ge\frac{c i^2}{\beta+i},\qquad
 \log\frac{c_i(\beta)}{c_j(\beta)}
       \le 2m\operatorname{arsinh}((i+2m+1)/\beta).
$$
For $i\le\beta$ the last upper is at most $C(1+i/\sqrt\beta)$ and for $i>\beta$ at most $C\sqrt i$ by $\operatorname{arsinh} u\le C\sqrt u$. Subtract the first lower in each case to get (4).

## 3. The inverse on disjoint plaquettes

Let $K'$ be $K$ with coupling $2\beta$ on just the $4k_0$ selected edges of $S$. Multiplication by $F_S$ has norm at most one. Its change of Peter–Weyl label on each selected edge is at most $m$, since the Chebyshev polynomial is of degree $m$ in a function linear in that quaternion, and a fundamental factor changes the label by one. Unselected labels are unchanged. Then
$$
              \|K^{-1/2}F_S K(K')^{-1/2}\|\le C^{k_0}                \tag{5}
$$
initially on finite harmonic sums. Indeed partition the selected labels into consecutive blocks of $m$ integers on each edge. Each block tuple interacts with at most $3^{4k_0}$ others in either direction. Within an interacting pair, the *largest* input multiplier $c_i(\beta)/\sqrt{c_i(2\beta)}$ times the *largest* output multiplier $1/\sqrt{c_j(\beta)}$ is bounded per selected edge by (4), since even independent choices within the blocks differ by at most $2m$. The unselected multipliers cancel. Sum using Cauchy on the blocks to get (5). This step avoids paying per individual label. By closedness of $K^{-1/2}$, approximation of $\phi$ by finite harmonic sums gives
$$
 \|K^{-1/2}F_S K\phi\|^2\le C^{2k_0}\langle\phi,K'\phi\rangle
                                  \le C_1^{k_0}\lambda .
$$
The last inequality uses $\phi\ge0$ pointwise and the kernel ratio bound $\kappa(\beta)/\kappa(2\beta)\le C$ on each selected edge by the Haar density of [CF132i §1](floor132i.md). No such pointwise argument was applied to a signed trial.

Now apply the centered dual Gram argument of CN132i (2a) with $D=\log(C_1/v_0)$ enlarged to be positive. For (2) the number of positive energies at most $k_0(D+\log2)$ is at least $L/2$ by taking $r=\lceil L/2\rceil$. Integrate this counting function against $n e^{-nE}dE$ on the disjoint intervals from $k_0(D+\log2)$ to $(k_0+1)(D+\log2)$, $1\le k_0\le J$. With $q=e^{-n(D+\log2)}\le1/2$ this yields
$$
         \operatorname{Tr}P_N^n-1\ge (1-q)((1+q)^J-1)/2.
$$
Concavity of the logarithm in the mixture (equivalently weighted arithmetic-geometric mean) gives (2). At each fixed $\beta\ge1$, the spatial limit also gives the sharper single-degree bounds $a_\beta(n)\ge\tfrac14\log(1+e^{-nD})$ and $s_-(x)\ge H(4x/D)/4$ for $0<x<D/4$ as in CN132i. Together with [UP132i](uniform132i.md) these confine the possible heats between an exponential lower and a power upper. The upper at a positive physical exponential rate is still missing.

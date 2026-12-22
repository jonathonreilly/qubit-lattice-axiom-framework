# WS158i. The limiting count of ordinary Wilson transfer levels

22 December 2026 UTC. OpenAI Codex. Working deduction from [CT158i](torus158i.md). This sharpens a finite-temperature count such as [NT150i (1)](count150i.md) in a different range of aspects and couplings. It concerns the actual Perron normalization. A number of states need not be a local spectral weight.

## 1. Uniformity over logarithmic aspects

In CT (1) the same limit holds for $R\le J^d$ for **every fixed** $d>0$. Here is the extra step. In the heat-trace proof of CT (10), at each time $z$ split the directions into short ones $n_i\le\sqrt z$ and the other ones. Let $a,b'$ be the two parts of $\mu_\theta(0)$. Write $T_\theta$ for the full trace. Drop the twist on the long directions, as their positive trace is bounded by the untwisted one. The common untwisted long factor is at least one. The trace difference on the short directions is nonnegative. Consequently
$$
 T_0-T_\theta-1+e^{-z(a+b')}
 \ \ge\ - C\sum_{n_i\le\sqrt z}e^{-cz/n_i^2}
         - C\sum_{n_i>\sqrt z} z/n_i^2 .                              \tag{1}
$$
Indeed keep the zero-index terms of the short traces and bound their nonzero-index twisted tail by the first sum via the product of four or fewer one-dimensional Gaussian sums. The missing exponential costs at most $z b'$. Empty products are one. Each right-hand term integrates against $dz/z$ to a bounded number on its indicated interval. This is the ordered-length version of NT §2. Hence $K(a^c)\le C$ in CT (8) for all aspects. Every other loss there is at most polynomial in $R$ against a power saving in $\beta$ or against $\exp(-\sqrt J)$ in the inner region. The outer annulus now costs only $O(\sqrt J+\log R)=o(J)$. This proves the assertion, retaining $\beta\ge N^{8+\epsilon}$.

## 2. Perron comparison

Use the Wilson transfer $T_s$ on the spatial torus $s^3$, $s\ge4$. The kernel before gauge projection is the product of the spatial half weights and $\exp[-\beta\sum_e |X_e-Y_e|^2/2]$. It is positive semidefinite by expanding the exponential of the scalar products, commutes with the vertex gauge average and has a strictly positive continuous projected kernel. Integration of temporal links implements that average. Thus $P(t,s,s,s)=\operatorname{Tr}T_s^t$ for integer $t\ge4$ by kernel composition. The operator is Hilbert–Schmidt and has a simple top eigenvalue $\lambda_0$ by strict positivity (taking absolute values strictly increases the Rayleigh numerator of a sign-changing real maximizer). Count positive eigenvalues with multiplicity and put $E_i=-\log(\lambda_i/\lambda_0)$, $Z_s(t)=\sum_i e^{-tE_i}$.

Assume $\beta\to\infty$, $\beta\ge s^{8+\epsilon}$ for some fixed $\epsilon>0$. Use
$$
 \omega_s(p)=2\operatorname{arsinh}\sqrt{\sum_{j=1}^3\sin^2(\pi p_j/s)},\quad
 F_s(t)=\sum_{p\ne0}-\log(1-e^{-t\omega_s(p)}),\quad
 C_*=\frac1{16\sqrt{2\pi}} .
$$
The indices are on the spatial Fourier torus. For integer $t\ge4$ with $J^{-d}\le t/s\le J^d$, $d>0$ fixed,
$$
 \boxed{\quad
  Z_s(t)=(1+o(1))C_*\,\beta^{3/2}J\,(s/t)^{9/2}\exp(6F_s(t)).
 \quad}                                                               \tag{2}
$$
In particular the error is relative even at small $t/s$.

To see this multiply the eigenvalues along time as in CT §3. The zero spatial frequency contributes $\prod_{k=1}^{t-1}4\sin^2(\pi k/t)=t^2$ by the derivative of the roots polynomial at one. Thus
$$
 D=t^2\exp(t\sum_{p\ne0}\omega_s(p)-2F_s(t)),\qquad
 \ell_s=3s^3\log c_\beta-3\sum_{p\ne0}\omega_s(p).
$$
Substitution in CT gives (2) for $P(t,s,s,s)\exp(-t\ell_s)$ since $c_\beta^{-3}\beta^{-3}/(8\pi^2)=C_*\beta^{3/2}$. Any fixed extra log powers in time are allowed by using $\epsilon/2$ in CT. Set $u=\lceil s J^{d+3}\rceil$. For $P(v)=P(v,s,s,s)$,
$$
 \frac{\log P(2u)-\log P(u)}u \le \log\lambda_0\le\frac{\log P(u)}u .
$$
This follows by bounding each $\lambda_i^{2u}$ by $\lambda_0^u\lambda_i^u$ and retaining the top term. Since $\omega_s(p)\ge c|p|/s$ in least absolute representatives, $F_s(v)$ is bounded for $v\ge s$. The bracket gives $|\log\lambda_0-\ell_s|\le C_d J/u$. Multiplication by $t$ gives $o(1)$, proving (2) without imposing a ground energy by hand.

## 3. From heat to counts

Take $s\to\infty$ first along any simultaneous sequence as in §2. On compact subintervals of $[0,\infty)$ the following measures converge weakly against continuous compactly supported tests, also giving interval counts for all fixed endpoints,
$$
 \boxed{\quad
  \frac{\sum_i\delta_{s E_i}}{C_*\beta^{3/2}J}
      \ \longrightarrow\
   \sum_{\nu}
     \frac{(x-2\pi\sum_{p,a}|p|\nu_{p,a})_+^{7/2}}{\Gamma(9/2)}\,dx .
 \quad}                                                               \tag{3}
$$
The sum ranges over finitely supported nonnegative integer occupations of $p\in\mathbb Z^3\setminus\{0\}$ and $1\le a\le6$. Only finitely many terms contribute on each compact interval. In particular the number with $0<sE_i\le x$ for $0<x\le 2\pi$ is asymptotic to
$$
                   C_*\beta^{3/2}J\, x^{9/2}/\Gamma(11/2).
$$
At longer times let $r\to\infty$, $r\le J^d$, with $s$ either fixed or growing. Then
$$
 \frac{\sum_i\delta_{rs E_i}}{C_*\beta^{3/2}J\,r^{-9/2}}
                  \ \longrightarrow\ \frac{x^{7/2}}{\Gamma(9/2)}\,dx .        \tag{4}
$$
For example $sJ^d E_1\to0$ for every fixed $d>0$, where $E_1$ is the first positive energy. For each fixed $x>0$ use a positive interval inside $(0,x)$ in (4). The denominator diverges, and the single vacuum is immaterial.

For (3), at $t/s\to\tau>0$ dominated convergence in $F_s$ gives $\sum_{p\ne0}-\log(1-e^{-2\pi\tau |p|})$. The Laplace transform of the displayed count thus tends to $\tau^{-9/2}\prod_{p\ne0}(1-e^{-2\pi\tau|p|})^{-6}$ by (2), squeezing arbitrary real times between neighboring integers by monotonicity of $Z_s$. Expand the geometric series and integrate the shifted powers to identify (3). In (4) the corresponding $F_s$ tends to zero by the exponential majorant and the transform becomes $\tau^{-9/2}$. For a direct convergence argument multiply each measure by $e^{-x}$ and push it to $[0,1]$ by $y=e^{-x}$. All nonnegative integer moments, including the total mass, converge to those of the stated candidate. Polynomial approximation gives convergence there. Undo the weighting on compact energy intervals, whose endpoints carry no limiting atoms.

These are complete positive-level counts in the specified windows. No thermodynamic multiplicity is identified with the vacuum of a phase, and (3) alone gives no matrix elements in a proposed continuum Hilbert space.

# TP104. An explicit exponent for the conditional path exchange

20 December 2026 UTC. Working extension of [TL104](theta104.md). The same Wilson law, normalization, notation and prior inputs apply. Independent checking remains open. Let $b=\beta^{1/3}$ and
$$
       q=\max\{b^{-1/11},(b/s)^8\}.
$$
For $q$ sufficiently small, with an absolute constant,
$$
          -\log(1-r_1)\le C V q^{3/20}.                            \tag{P1}
$$
In particular this is $CV\beta^{-1/220}$ if $s\ge\beta^{89/264}$. We quantify the two limiting steps of TL104 separately. No numerical constants from sampling are used.

## 1. Endpoint cost at a moving cutoff

Fix $q\le c\le c_0$ with sufficiently small absolute $c_0$, $K=\lfloor cb\rfloor$. In TL104 §2 replace the fixed polynomial by
$$
 P(x)=\frac{\sqrt{1+x/4}}{\sqrt{x+c^2}},\qquad
 r(t)=\frac{t}{\sqrt{t^2+c^2}} .
$$
Then (7), nonnegativity and all conditional Gaussian estimates there still apply. We show that the error in (5) satisfies
$$
 |E[Q^+(z)-Q(z)]|
       \le C V\big(c^{-1}K/\sqrt\beta+c^{-10}\sqrt{K/\beta}\big)
       \le C V c^{3/2}.                                          \tag{P2}
$$
Here $b\ge c^{-11}$. The first term bounds the final curvature linearization by the same Cauchy argument, $\|P\|_\infty\le C/c$. To compare the two operators applied to the true terminal curvature $a'=a(X_K)$ put $B_X=I-LL^*/C_0$ with $C_0$ fixed above the entire squared spectrum. This is a contraction of bounded propagation on face coordinates. Put $B'=B_{X_K}$. Each possibly nonzero entry of $B_X-B'$ has second norm at most $C\sqrt{K/\beta}$ by the finite products and the temporal displacement bound. Every component of $B_X^j a'$ or $(B')^j a'$ has fourth norm at most $C(1+j)^{3/2}$. In fact its row has Euclidean length at most one and support in a ball of $O((1+j)^3)$ real coordinates, so pointwise Cauchy followed by the fourth-moment bound suffices. No independence from $a'$ is needed. Telescoping $n$ powers, using Hölder with exponents $4,2,4$ at each entry of the difference, yields
$$
 E\left|\langle a',(B_X^n-(B')^n)a'\rangle\right|
                  \le CV(1+n)^4\sqrt{K/\beta}.
$$
The coefficients of $P(C_0(1-u))$ in $u$ have absolute values at most $C e^{-\kappa c^2 n}$ at degree $n$ for absolute $\kappa>0$. Indeed expand $(1-C_0u/(4+C_0))^{1/2}$ and $(1-C_0u/(c^2+C_0))^{-1/2}$, with bounded prefactor. Both binomial coefficient magnitudes before their geometric factors are at most one. The ratio of the two bases is bounded below one uniformly. Hence the sum against $(1+n)^4$ costs $O(c^{-10})$, proving (P2).

For (6), $f(t)=\log(1+r(t)\tanh(K\omega(t)))$ has Lipschitz constant $C/c$ on the singular interval. Use $r(t)\le t/c$, $\omega(t)\ge\kappa t$, and boundedness of $x\operatorname{sech}^2 x$. Its singular-value trace changes by at most $C\sqrt{V w(X)}/c$ from identity after the minimizing gauge. To see this without a perturbation assumption, take the symmetric off-diagonal dilations of the two derivatives. Pair their eigenvalues using the squared overlap of their orthonormal eigenbases. The row and column sums are one, and the weighted sum of squared eigenvalue differences is exactly the squared Hilbert-Schmidt distance by expansion. Apply Cauchy to $f(|t|)$ and divide by two. Thus the average cost is at most $CV/(bc)$. At identity the missing correction at $t>0$ is at most $1-r(t)\le c^2/t^2$ and at $t=0$ is zero. The sum is $O(V c^2)$ by the three-dimensional Fourier count in TL104. The original determinant comparison still costs $O(V c^2)$. In (4) improve the Riemann-sum error to $O(s^{-2})$ per unit volume. On the periodic momentum grid use cells centered at each grid point. The dispersion $2\operatorname{asinh}(\sqrt{\sum_i\sin^2(p_i/2)})$ has Hessian of norm at most $C/|p|$ with $|p|$ the periodic distance from zero, as follows by differentiating the Euclidean norm of the sine vector off zero. The bounded number of cells within $10/s$ of zero costs $O(s^{-4})$ in total by Lipschitz continuity and their volumes. On all other cells the linear term averages to zero and the quadratic remainder is at most $C/(s^2 |p|)$ at a cell centered at $p$. The weighted sum of $1/|p|$ is bounded by three-dimensional shell counting. Thus in (4) times $K$ use
$$
   C V K(1/s^2+\beta^{-1/2}\log^{5/2}(2\beta))\le CV c^{3/2}
$$
from TL104's pressure input and $K/s^2\le c/b$. Consequently (9) holds with $CV c^{3/2}$ and no extra remainder.

## 2. Two path lengths

Use (10) with $\alpha=c^{3/2}$. For $r>1/2$ the singular value exceeds $c/\sqrt3$. The initial homogeneous term there costs at most $CV c^{-2}\exp(-\kappa b c^{7/2})$ on this suffix. Indeed its initial data have expected sum of squares at most $CV/c^2$, and the sum of squared differences and magnetic terms for a decaying solution is bounded by a constant times its initial square. As $b\ge c^{-11}$ this costs at most $CV c^{3/2}$. Thus (10) and the temporal split in (11) give, uniformly for all the stated $c$,
$$
 E H(B_{\lfloor\alpha K\rfloor:K})\le CV c^{3/2},\qquad
 E\max_{j\le K}\sum_e |B_{j,e}-X_e|^2
                             \le C V c^{3/2} K/\beta .            \tag{P3}
$$

First take $c=q$. The smoothed row argument of (11) gives $E w(X)\le C V q^{1/4}/b^2$, including the torus error $V/s^2\le Vq^{1/4}/b^2$. Then take $c=q^{1/10}$, eventually within the indicated range. The initial row law does not depend on path length, so (P3) gives
$$
 E\max_{j\le K}w(B_j)\le C V(K/\beta)(q^{1/4}/c+c^{3/2})
                          =O(V (K/\beta)c^{3/2}).
$$
Use this $K$ in the exchange of TL104 §4. The joining cost in (14) is now at most $CV c^{3/2}$ in excess of the original prefix, by (12) and the two selected rows' curvature bounds. The right side of (18) is bounded by $CV(c^3+c^{3/2})/\beta$. In particular (19) costs at most $CV c^{3/2}$, since its Cauchy factors are bounded by $C\sqrt{V/\beta}$ and $C\sqrt{VK^3}$. In (17) the Gaussian squared cost is at most $CVc^3$ and the absolute coefficient sum at most $CVc^{3/2}$ as before. Both two-column and three-column entropy bounds in (16) now cost at most $CV c^{3/2}$, using $D\le CV c^{3/2}$. The $O(K+1)$ entropy terms and $\log j$ fit this bound since $s\ge b$ and $c\ge b^{-1/11}$. Averaging the two (20) inequalities therefore proves (P1).

## 3. Consequence and limit

The terminal period in TL104 §5 can be taken with logarithm at most $C V q^{3/20}$, including the logarithm of the prefactor in that heat estimate. This remains superpolynomial as a sufficient period. For $\beta=s$, $a=s^{-1/2}$ and $m=e^{-\sqrt V}$ the two-level example there still passes (P1), as $\sqrt V=o(V\beta^{-1/220})$. A rate uniform in physical units or the [GA30](activation30.md) upper at logarithmic physical time would require a different estimate. The endpoint calculation gives no such premise. [Finite checks](theta104power.py) and [output](THETA104POWER.txt) cover elementary algebra only.

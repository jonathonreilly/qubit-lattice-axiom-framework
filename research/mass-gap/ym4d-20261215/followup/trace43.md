# ST43. Antisymmetric weights in a finite trace

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, fancheck43. Bootcheck43 reached a closely related argument at nearly the same time. Working estimate motivated by [SP43 §2](spread43.md). No gauge-theory premise enters the operator inequality.

## 1. Statement

Let $K$ be a real symmetric nonnegative square-integrable kernel on a probability space. It can have negative eigenvalues. For an antisymmetric measurable $H$ with $|H|\le d$ put $A(x,y)=K(x,y)e^{tH(x,y)}$ for real $t$ and $u=|t|d$. For each integer $j\ge1$,
$$
 \|A^j\|_{HS}\le \exp(u+Cju^2)\|K^j\|_{HS}
                   \le e\exp(C'ju^2)\|K^j\|_{HS}.                  \tag{1}
$$
For each even integer $N\ge4$ and $0\le M\le N$,
$$
 0\le\operatorname{Tr}(A^M K^{N-M})
       \le \exp(\mathbf 1_{M\ {\rm odd}}u+CMu^2)
                                      \operatorname{Tr}(K^N).      \tag{2}
$$
All constants are absolute. More generally a product in any order of $N$ factors grouped into runs $A_i^{M_i}$, with each $A_i$ a tilt of the same $K$ by its own $H_i,t_i$, costs the product of the factors on the right of (2). This includes untilted runs. A two-link period can be handled by pointwise domination and reversal. The statements compare traces of the same total length. They do not justify rounding a nonintegral block count inside a trace.

## 2. A dimension-free estimate

Use Schatten norms $\|\cdot\|_p$, with $2\le p<\infty$. If $S\ge0$ in operator order and $B^*=-B$, then
$$
 \|S+B\|_p\le
 \frac{\|S\|_p+\sqrt{\|S\|_p^2+8\|B\|_p^2}}{2}.                   \tag{3}
$$
Assume the right side is finite. The positive eigenvalues of the self-adjoint dilation of $S+B$ are its nonzero singular values. Changing to sum and difference coordinates gives the first matrix here,
$$
 \begin{pmatrix} S&-B\\B&-S\end{pmatrix}\ \le\
 \begin{pmatrix} S&-B\\B&0\end{pmatrix}.
$$
Thus it suffices by min-max to bound the $\ell^p$ norm $X$ of the positive eigenvalues $s_i$ of the second operator. For corresponding orthonormal vectors $(a_i,b_i)$ one has $s_i b_i=B a_i$ and
$$
 s_i^2=s_i\langle a_i,S a_i\rangle+2\|B a_i\|^2 .
$$
Multiply by $s_i^{p-2}$ and sum. Since $\sum_i a_i a_i^*\le I$ and $\|a_i\|\le1$, convexity of powers in the spectral measure, completed by a mass at zero, gives
$$
 \sum_i\langle a_i,S a_i\rangle^p\le\operatorname{Tr}S^p,\qquad
 \sum_i\|B a_i\|^p\le\operatorname{Tr}|B|^p .
$$
Hölder yields $X^p\le X^{p-1}\|S\|_p+2X^{p-2}\|B\|_p^2$, including $p=2$ with the last power interpreted as one. This proves (3).

## 3. Pairing the steps

Take $N=2p$ even with $p\ge2$ integer and set $k=\|K\|_N=(\operatorname{Tr}K^N)^{1/N}$. Pointwise domination $|L(x,y)|\le aK(x,y)$ gives $\|L\|_N\le ak$ by taking absolute values in the cycle integral for $\operatorname{Tr}(L^*L)^p$. All such integrals are finite by the Hilbert–Schmidt product bound, or by truncation followed by monotone convergence on the positive majorant. This use of an **even** norm is important.

We give an explicit variant for any decomposition $A=K+B+E$ with skew-adjoint $B$, $\|B\|_N\le b k$ and $\|E\|_N\le e_0 k$. For example, pointwise bounds on their kernels by $bK,e_0K$ suffice. Expand
$$
 A^2=K^2+(KB+BK)+D,\qquad
 \|D\|_p\le[2e_0+(b+e_0)^2]k^2 .
$$
Here $K^2$ is positive semidefinite with $p$-norm $k^2$, and $KB+BK$ is skew-adjoint of $p$-norm at most $2bk^2$, by Schatten Hölder. By (3) and $\sqrt{1+x}\le1+x/2$,
$$
             \|A^2\|_p\le(1+8b^2+2e_0+(b+e_0)^2) k^2 .             \tag{4}
$$
In particular $p$ itself may be odd. The same proof covers a self-adjoint $K$ on an abstract Hilbert space with finite $N$-norm and the displayed norm hypotheses. When $K$ is already positive semidefinite, (3) directly gives $\|A\|_N\le(1+2b^2+e_0)k$.

For the tilt, use entrywise $B=K\sinh(tH)$, $E=K(\cosh(tH)-1)$, so $b=\sinh u$, $e_0=\cosh u-1$. When $0\le u\le1$, (4) gives $\|A^2\|_p\le e^{Cu^2}k^2$. For $u>1$ the same estimate follows from $\|A\|_N\le e^u k$ and Hölder. In each run pair adjacent factors, costing $e^{Cu^2}$ per pair. A remaining single costs $e^u$. In (2) use Hölder for the trace with each pair in Schatten class $N/2$ and each single in class $N$. In (1) use $N=2j$ and apply the same argument to $j$ factors with output class two, noting $k^j=\|K^j\|_{HS}$. For $j=1$ use pointwise domination. This proves both bounds.

For a negative control let $K$ exchange two points and let $A$ have opposite off-diagonal weights $e^u,e^{-u}$. Then $\|A\|_N/\|K\|_N=\cosh(Nu)^{1/N}$ tends to $e^u$ as even $N$ grows. A uniform quadratic exponent at one step would fail. Meanwhile $A^2=I$ exactly.

Targeted main and open-PR searches for Schatten with skew and a literature query on positive operators plus skew-adjoint perturbations did not supply the trace estimate used here. The [diagnostic](trace43.py) and [output](TRACE43.txt) test the dilation, pair and trace inequalities, including an odd intermediate Schatten exponent. No Wilson limit is inferred by the diagnostic.

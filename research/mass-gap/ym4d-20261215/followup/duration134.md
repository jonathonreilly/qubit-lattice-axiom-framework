# DU134. A minimum delay at the phase crossing

21 December 2026 UTC. Working implication on the phase inputs of [CR125 §§1–2](critic125.md). Use the same isotropic Wilson SU(2) action, and inverse spacing $m$ dyadic. At $\beta_{\rm ph}$ choose the high phase of [MP112 (1)](match112.md) in infinite volume first. Use the actual gate, spatial smoothing and time average of that calibration. No inference about the periodic crossing is made.

Take $0<e_0<E_0<E_\xi$ furnished by CR125 (1). Here $E_\xi$ is the upper root at the motion threshold $\delta$ of
$$
 e^{-x/4}\left((1-e^{-\xi x})/(\xi x)\right)^2
          (e^{-4x}-e^{-8x}).
$$
For any even auxiliary spatial side $s$ with $S=s/m\to\infty$, put $G_s(n)=\log\operatorname{Tr}(T_s/\|T_s\|)^n$ with all time links, both spatial halves and every sector. Uniformly for integers $2\le n\le s/2$ and some fixed $c>0$,
$$
 G_s(n)\ge\log(1+c S^3 e^{-nE_0/m}).                              \tag{1}
$$

**Why the side may move.** In CR125 (4)–(5) the displayed choice was $s=m^{12}$. The extension of [PE55 (1)–(2)](period55.md) works for every even $s\ge8$. Write $d_s$ for its pressure loss. For $md_s\le a_*$, the translated smoothed marks fit on a grid at stride $2m$ strictly inside a half-side cell with $L\asymp S^3$ sites. The extension comparison for the calibrated filter uses only times up to $9m$ and endpoints at most $2m$ further on either side. Its square root errors are $O(\sqrt{md_s})$ independently of $s$. Thus each transferred column has squared band projection bounded below as in CR125 for a small enough fixed $a_*$. The raw Gram argument there uses only the coarse grid, giving $c' L\le C L\min(1,(k/L)^{2/3})$ where $k$ is the sum of the projected history weights in this band. Each weight is at most one. Count these eigenvalues and add the separate vacuum. For $md_s>a_*$, PE55 gives $G_s(n)\ge s d_s/14>a_* S/14$, dominating the right hand side for large $S$. No identification of a periodic stationary state with the selected phase is needed.

**Alarm test.** At $s=2M$, $M=A m\log m+O(m)$ divisible by four with $A>0$, [ST134 (1)](stopped134.md) and [AL134 (1)](alarms134.md) give
$$
 p_M+2\epsilon\ \gtrsim\ C_M\ \gtrsim\ (\log m)^3 m^{-AE_0}.
$$
Indeed the argument added to one in (1) tends to zero and $1-(1+t)^{-1/2}\gtrsim t$ there. Consequently $p_M+\epsilon=O(m^{-b})$, $b>0$, requires **strictly** $A>b/E_0$. The logarithmic volume factor excludes equality for this rounding. At the fixed window $M/m\to A$ the premise $S\to\infty$ fails. Instead [HD54 (1)](hard54.md) and the phase passage of [DL133 (4)](delay133.md) at each cutoff imply that a successful ST134 (3) requires
$$
 A\ \ge\ (-\log s_0-3.775)/E_0,\qquad s_0=(1-6/550)^{-2}-1<1/44 .
$$
The physical lattice edge forced by this seed is at least $m(-\log s_0-3.775)/M$ and the occupied phase band puts it at most $E_0$.

**Six delayed comparisons.** Use DL133's $M=64n_0+63D$ and $s=2M$. At $n_0$ the diverging lower (1) forces $C_{n_0}\ge1/6-o(1)$ and an order-one alarm probability for $\epsilon\to0$. At $M$ the density satisfies
$$
 x_6\gtrsim m^{-3-63AE_0}.
$$
DL133 (1)–(2) would give $x_6=O(m^{-3-299/352})$. Thus the six steps need $A\ge299/(352\cdot63 E_0)>299/(352\cdot63 E_\xi)$. Below the first threshold, if the first five bounds hold, the last fails. With $63AE_0<1$ the additive $O(m^{-4})$ cannot absorb the lower, and the last step alone requires $x_5\gtrsim m^{-(3+63AE_0+1/32)/2}$.

**Checks and decision.** Reproduce the exponents and seed check with Python 3 using exact rationals.

~~~python
from fractions import Fraction as Q
r = Q(1, 11)
for j in range(6):
    r = 2*r - Q(1, 32)
    assert r < 4
assert r-3 == Q(299, 352)
assert (1-6*Q(1, 550))**(-2)-1 < Q(1, 44)
~~~

A short delay can fail just because the motion required by the calibration survives. Seek the signed upper with a sufficiently large fixed physical interval first. Neither the existence of such an interval nor a uniform gap follows from a lower bound.

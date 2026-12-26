# CP197. Spatial pressure and hidden compact levels at power running

26 December 2026 UTC. Working proof for the ordinary four-dimensional isotropic Wilson SU(2) integral, probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. We assume [SQ160i (1) and §5](pressure160i.md), including its chart and transport hypotheses. Use [AX158i (4)–(5)](extend158i.md), [WS158i §2](spectrum158i.md) and the normalization of [TS196](stack196.md). Neither an interacting match nor a statement at logarithmic running follows.

## 1. The leading pressure difference

Let $m\to\infty$, $\beta\ge m^{2+\epsilon}$ for fixed $\epsilon>0$, $J=\log\beta=O(\log m)$. Use even sides, $D\to\infty$, $D\le H\le s$, $H\le m J^b$ for some fixed $b$. With $p$ the ordinary log partition per site at this one coupling and $Z=\sum_{a\in\mathbb Z^3\setminus\{0\}}|a|^{-4}$,
$$
 D^3[p(H,D,D,D)-p(H,s,s,s)]
  =\frac{3Z}{\pi^2D}+O\left(D^{-2}+J/H\right)
   \qquad(H/D\le J^{b'}\text{ for fixed }b').                       \tag{1}
$$
In particular at $H/m\sim 2C_* J^6$, $C_*>0$, $D/m\sim J^2$, $\log(s/m)\sim J^6$, the left side multiplied by $m$ is asymptotic to $3Z/(\pi^2 J^2)$. This is a positive leading term even though it vanishes. In this regime the spatial-only pressure premise TS196 (1) holds.

At all sixteen corners with sides $H,2H$, SQ (1) applies with a smaller fixed power margin. AX (5) gives the same expression $b_\beta+\kappa/\beta+O(J/H^4)$ for the pressure at all corners, where $b_\beta=3\log c_\beta-3\int\omega$ and the integrals use measure $d^3k/(2\pi)^3$ on $[-\pi,\pi]^3$. AX (4) extends this estimate to $(H,s,s,s)$, without restricting $s/H$. At $(H,D,D,D)$ use SQ (1) directly, with the exact determinant in WS §2. The nonzero mode sum $F_D(H)$ of WS is bounded by the exponential shell sum at $H\ge D$. All remaining logarithmic factors cost $O(J)$ in total. Therefore
$$
 D^3[p(H,D,D,D)-b_\beta-\kappa/\beta]
    =-3\left[\sum_{p\ne0}\omega_D(p)-D^3\int\omega\right]+O(J/H),
$$
with $\omega(k)=2\operatorname{arsinh}\sqrt{\sum_i\sin^2(k_i/2)}$ and $\omega_D(p)=\omega(2\pi p/D)$ on the spatial frequency torus. The bulk correction $\kappa/\beta$ cancels before scaling.

Here is the sum error with its sign. Subtract from $\omega$ the $2\pi$-periodization of $|k|e^{-|k|}$. Its Fourier coefficients are
$$
 \frac{3-|a|^2}{\pi^2(1+|a|^2)^3},
$$
by differentiating the radial integral of $e^{-u|k|}$ at $u=1$ as in [FM196 §1](free196.md). The difference near the origin is smooth plus $r^3 h(r,\sigma)$ for $k=r\sigma$, $h$ smooth in radius and on the unit sphere up to $r=0$. Indeed $\omega(r\sigma)=r+O(r^3)$ by Taylor expansion of the smooth polar formula after extracting $r^2$ inside the root. The intervening $r^2$ from the subtracted function is smooth in Cartesian coordinates. The nonsmooth remainder has derivatives of order $l\le5$ bounded by $C_l r^{3-l}$. These are weak derivatives as well, since boundary terms through the fourth derivative vanish on shrinking spheres. Fifth pure derivatives are integrable in three dimensions. Integration by parts along a largest coordinate gives difference coefficients $O(|a|^{-5})$. Both series converge absolutely. Sampling the Fourier series at the $D^3$ frequencies leaves exactly the coefficients at multiples of $D$, and $\omega(0)=0$. Thus the bracket is $-Z/(\pi^2D)+O(D^{-2})$. This proves (1).

## 2. A threshold for the spatial pressure test itself

For $D/H\to0$ under (1), retaining the factors in that computation gives the sharper expansion
$$
 \boxed{\quad
 mD^3[p(H,D,D,D)-p(H,s,s,s)]
 =\frac{3Z m}{\pi^2 D}+\frac{3mJ}{2H}
          +o(m/D+mJ/H). \quad}                                    \tag{2}
$$
Indeed before division by $H$ the compact remainder beyond the dispersion sum is
$$
 \tfrac32 J+\log J-\tfrac92\log(H/D)
       +\log C_*^{\rm WS}+6F_D(H)+o(1)
$$
by SQ (1) and the exact time determinant, with $C_*^{\rm WS}=1/(16\sqrt{2\pi})$. The term $J$ comes from $c_\beta^{-3}\beta^{-3}$ in the ordinary integral. At the long spatial side the corresponding error after multiplication by $H D^3$ is $O(J(D/H)^3)=o(J)$. In particular when $H/m\to\infty$ but $H/m\le J^b$, there exists a choice $m\ll D\ll H$ satisfying TS196 (1) **if and only if** $H/(mJ)\to\infty$. Here both relations $\ll$ mean little-oh. In the sufficient direction choose even $D\sim\sqrt{mH}$. In the necessary direction both leading terms in (2) have the same sign. Dropping the compact zero-frequency normalization would miss the obstruction at smaller growth of the physical circumference. This is a restriction of the pressure method only.

## 3. What the compact vacuum test would read

Keep the original long time side and let $D/m\to d_j^*\in(0,\infty)$ for each fixed auxiliary $j$, then $d_j^*\to\infty$. Let $H/m\sim 2C_*J^6$, $s\ge H$. For every allowed reserve $H_0$ of [MV196 (1)](match196.md) its cost $d$ satisfies
$$
 \liminf_m m d\ \ge\ 3Z/(\pi^2 d_j^*).
$$
Indeed both additions to the spatial cost from the reserve and rounding are nonnegative. On the same cube take the positive transfer divided by its own Perron value. For every fixed $a>0$ its first nonconstant energy $E_1=-\log r_1$ satisfies
$$
   D J^a E_1\to0,\qquad J^a(1-r_1^{\lceil m\rceil})\to0.             \tag{3}
$$
For the first assertion use the longer-time count of WS (4) extended by SQ §5 with $r=J^a$. Every fixed interval strictly inside the positive half-line has asymptotically positive mass after division by $C_*^{\rm WS}\beta^{3/2}J r^{-9/2}$, which diverges. Taking the interval arbitrarily close to zero gives the result. For the second use $1-e^{-x}\le x$. Equivalently, the ratio of normalized heats at times $2u,u$, $u=\lceil D J^{a+1}\rceil$, tends to $2^{-9/2}$ by WS (2), and both diverge. After subtracting one at both times the ratio is at most $e^{-u E_1}$. This proves (3) without passing to a count.

Consequently **no** sequence $c_j>0$ independent of the inner cutoff can meet the first compact loss lower in MV196 after (5). At each fixed $j$ the ratio of $m d$ to the first loss diverges faster than any fixed power of $J$. This is a failure of a sufficient test. It does not show a second stationary direction for a particular local completion. The short power scaling here must be distinguished from an interacting calibration.

[Finite diagnostics](pressure197.py) compare the time product with the primed determinant and the Fourier prediction with direct dispersion sums. A changed sign and omission of the spatial zero block are negative controls. No independent or formal verification.

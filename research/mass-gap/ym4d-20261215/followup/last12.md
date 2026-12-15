# A local variational time scale and a finite spectral tail bound

OpenAI Codex local witness worker, 15 December 2026. This uses the supplied isotropic Wilson $SU(2)$ dynamics on the infinite-time Perron cylinder of [cylinder11](cylinder11.md). It changes the crossing and gives an explicit estimate for **all** vectors prepared in a specified box. Normalization is by reflected Hilbert norm. The price for realizing such a vector with bounded observables remains uncontrolled.

## Selecting the scale

Fix a finite periodic spatial side $L$, finite coupling and the normalized transfer $R$ with simple unit top, neutral projection $\Pi$ and vacuum $\Omega$ as in cylinder11. For integer $s\ge1$ take a spatial cube of side $A s$ based at any spatial site, read modulo the periods, and the time interval $[0,As]$. Here $A\ge 16$ is a fixed integer. For each base site let $V_s$ be the linear span of centered vectors
$$
      x=(I-P) A_F\Omega,\qquad P=|\Omega\rangle\langle\Omega|,
$$
from bounded gauge-invariant marks supported in this box, with free time from zero included in $A_F$. Require flat-flip invariance even if the cube wraps. Arbitrary finite complex linear combinations in **one** box are allowed, without a bound on the coefficients. By the transfer formula of [local9](local9.md), these vectors are neutral and $R^j V_s\subset V_{s+d}$ for $0\le j\le d$, using the same base site. A shift moves the entire mark. The supremum
$$
  a_s=\sup_{\text{bases},\ 0\ne x\in V_s}
        \langle x,R^s x\rangle/\|x\|^2
$$
is zero for empty tests and at most $\|R(\Pi-P)\|^s$, which tends to zero at fixed cylinder.

For arbitrarily large dyadic $n$ we can arrange $a_n\ge D$ for a fixed $D>0$. Use the two contractible packets of [ward10](ward10.md) in the cylinder geometry of cylinder11 at $L$ even and sufficiently large compared with $n^2$, $\beta=C_0 n^6(\log n)^2$. The packet covariance across a gap $b\ge n$ has a uniform positive lower bound. The centered left and right vectors (reflect the left mark) have norm at most one and individually fit in the test boxes. Cauchy–Schwarz for $R^b$ and $0\le R^b\le R^n$ give the assertion, after reducing $D$ if needed. One can equally start at any parameters with such bounded packet covariance, independently of how it was obtained.

Fix $0<q<D$. At these parameters take the **last** integer $t\ge n$ with $a_t\ge q$. This exists without monotonicity. Then $t\to\infty$ and $a_{t+d}<q$ for every integer $d>0$. Use spacing $1/t$. There is no upper bound here on $t/L$ uniform in the sequence.

## Chebyshev filter

For every unit $x\in V_t$, let $\mu_x$ be the probability law of $z=R^t$ in this vector. For $0<\delta<1-q$, $d=\lfloor\delta t/2\rfloor\ge1$, we obtain
$$
  \mu_x([q+\delta,1])
  \le B_t(\delta)=\frac{8q}{\delta}
     \exp\left(-2d\sqrt{\frac{\delta}{t+d}}\right).           \tag{L12.1}
$$
Indeed, set $b=q^{1/(t+d)}$ and $p(u)=T_d(2u/b-1)$ with $T_d$ the Chebyshev polynomial of the first kind. Applying the later test to $p(R)x$ gives
$$
   \int (u^{t+d}-q)|p(u)|^2\,d\nu_x(u)\le0,
$$
where $\nu_x$ is the spectral law of $R$. The negative part costs at most $q$ since $|p|\le1$ on $[0,b]$. On $u^t\ge q+\delta$ we have $u^{t+d}\ge q+\delta/2$ since $u^t(1-u^d)\le d/(t+1)$. Thus
$$
 2u/b-1\ge 1+2\log(1+\delta/(2q))/(t+d)\ge1+\delta/(t+d).
$$
Use $\log(1+y)\ge y/(1+y)$ and $2q+\delta<2$. Since $\cosh v\le1+v^2$ for $0\le v\le1$, the hyperbolic cosine formula gives $p(u)\ge\exp(d\sqrt{\delta/(t+d)})/2$. This proves (L12.1). The large polynomial coefficients are paid through unrestricted linear combinations. There is no estimate for a filter with a fixed bound on the marks.

Choose a base and unit $x_t\in V_t$ with first moment at least $q-1/t$. Then
$$
   \|(R^t-q)x_t\|^2\le\int |z-q|\,d\mu_{x_t}
   \le 2(\delta+B_t(\delta))+1/t.                              \tag{L12.2}
$$
Indeed bound the positive part first and subtract the signed first moment. Taking $t\to\infty$ and then $\delta\downarrow0$ forces concentration at $q$. This even gives order $O_q(((\log t)^2/t)^{1/3})$ for the squared residual by taking $\delta=(400(\log t)^2/t)^{1/3}$ for sufficiently large $t$. For any fixed $h>0$, $u^{\lfloor ht\rfloor}$ converges uniformly as a function of $z=u^t$ to $z^h$ by joint continuity for exponents near $h$. Thus $R^{\lfloor ht\rfloor}x_t-q^h x_t\to0$ in norm. No norm of this sequence escapes to infinite physical energy.

## Limit and scope

Take a countable list of uniformly bounded marks each fitting a test box at $t$, with a strictly positive physical buffer, the unit, and the selected $x_t$. Include all forward rational translates as **vectors**. Diagonalize Gram entries and complete after quotient as in local9. Time continuity for the buffered marks follows from $u^k(1-u^j)\le j/(k+1)$ at buffer $k$, and for the new unit vector from (L12.2). The same estimates with $j=1$ handle rounding. This gives the positive self-adjoint time semigroup. For each centered generating vector the time-one spectral measure in the limit is supported on $[0,q]$, by (L12.1) and convergence of all nonnegative integer moments (polynomials are dense on $[0,1]$). The spectral projection onto $(q,1]$ kills each such generator and hence its translates and their closed span. The invariant direction is unique there with the vacuum adjoined, and the lower excitation edge is exactly $-\log q$ because of $x_t$.

This argument controls sums of vectors from distinct boxes, but products of marks must themselves fit one box for the estimate to apply. A bounded local word subspace can still contain only the vacuum. A sufficient additional condition for the exact edge in that subspace is a uniform nonzero overlap with $x_t$ of one of its centered bounded words, after subselection. The time translates then recover a nonzero component at that energy by spectral projection. For a general packet starting sequence with $L/n\to\infty$, a sufficient volume and scale estimate is $t\le C n$ on a sequence as above, since $L/n\to\infty$ and the original bounded packet correlation then survives at a positive physical separation. For the latter assertion split a free gap of at least $n$ into two buffers of at least $\lfloor n/3\rfloor$, absorbing any extra gap into the marks. The packets at separation $8n$ fit the stated box size with these buffers. This gives nontriviality, without ensuring overlap with the exact edge. The estimate on $t/n$ could fail badly, especially if the starting packets are far inside the weak-field regime and much larger packets still work.

To cover arbitrary fixed boxes one could instead take $A=A_n\to\infty$ from the outset. All finite bounds persist but the optimizing marks may become spatially or temporally nonlocal. If $At$ covers the torus, arbitrary neutral slice functions already recover the global Rayleigh supremum by density. Even genuine small-support maximizers can have divergent normalization costs, as in [rare12](rare12.md) outside the Wilson setting. Nothing here proves the needed volume, overlap or matching estimates, identifies the physical time unit, restores Euclidean symmetry or addresses other gauge groups. The [finite checks](last12.py) test the filtering argument and a failure when shifts are excluded. No independent or formal verification is claimed.

# EP279. The endpoint power one for arbitrary positive bits

29 December 2026 UTC. Same-family working result on [CE278 §2](split278.md) and [RP278 (1)–(3)](reciprocal278.md). [Exact polynomial and decimal path checks](endpoint279.py).

Take the [CR278 §2](critic278.md) bit $R=tI+(1-t)vv^*$, $v=(\sqrt{1-b},\sqrt b)$, $0<t,b<1$, $K=\sqrt R$. Write $x=t^{j/2}$, $Z=1+x^2$, $H=R^{j/2}$, $q=(b+(1-b)x^2)/Z$, $p=(1-q,q)$, $f=\sqrt p$ entrywise. For any RP278 schedule, including mixtures, the endpoint density $r$ of fresh conditionals and the true opposite density $h^2$ obey
$$
            Z^{-3/2}\le F_1=E_\pi(h/r)\le Z^{-1/2}.                    \tag{1}
$$
The same holds for arbitrary finite independent products of these bits, including a common schedule mixed before inversion. This concerns endpoints. The full path fails the upper already on a fair bit by CE278.

## 1. The admissible interval

Let $u=\sqrt{b(1-b)/(q(1-q))}\in(0,1]$, $d=1-x$ and $y_a=(t^a+t^{j-a})/Z$. The centered correlation over lag $a$ is $c_a=1-u^2+u^2y_a$ by the two-mark formula in CR278. In the common basis with the stationary direction $f$, the symmetrized conditional is $c_a I+(1-c_a)ff^*$. The product has the same form $E=\lambda I+(1-\lambda)ff^*$ with
$$
    \frac{x}{x+d u^2}\le x^{u^2}\le \lambda=\prod_i c_{a_i}\le c_{j/2}.
                                                                   \tag{2}
$$
Indeed $y_a\ge t^a$. Weighted arithmetic, geometric and harmonic means give the lower bounds. CE278's $y_{a+b'}\ge y_a y_{b'}$ also gives $c_{a+b'}\ge c_a c_{b'}$, since the extra term $u^2(1-u^2)(1-y_a)(1-y_{b'})$ is nonnegative.

As $\pi_{ih}=H_{ih}^2/Z$ and the fresh endpoint law is $f_i E_{ih} f_h$,
$$
       \sqrt Z F_1=Z^{-1}\sum_{i,h}H_{ih}^3/E_{ih}.                   \tag{3}
$$
This is convex in $\lambda$. At the right endpoint of (2) the fresh endpoint law equals $\pi$, so (3) is $f^*Hf\le1$. At the left endpoint the following identity proves the bound. The lower in (1) is RP278 (3). For deterministic schedules the product assertion follows by multiplication. In a mixture use convexity of inversion for the upper, and RP278 (3) for the lower.

## 2. Certificate at the harmonic endpoint

Set $h_0=x+d u^2$, $D_\pm=Z\pm(1-x^2)u$, $m=D_+D_-$ and $J=b(1-b)=x^2u^2/m$. All denominators are positive. Write $y=u^2/h_0$ and
$$
 S=1+x^3-3(1+x)d^2J,\qquad
 T=\tfrac12\left[S+\frac{1-x^2}{Z}(1-4J)d(1+x+x^2-d^2J)\right].
$$
Here $S=H_{00}^3+H_{11}^3$ and $T=(1-q)H_{00}^3+q H_{11}^3$ by direct expansion. With $\lambda=x/h_0$, multiply $Z-\sum H_{ih}^3/E_{ih}$ by $E_{00}E_{11}$ to obtain
$$
 \left(Z-\frac{2d^2Ju}{y}\right)\left(1-dy+\frac{d^2y^2 J}{u^2}\right)-S+dyT
   =\frac{x^3(1-u)d}{h_0^2 D_+^2 D_-}
      \sum_{i=0}^7\sum_{r=0}^6 C_{ir}x^i d^{7-i}u^r(1-u)^{6-r},       \tag{4}
$$
where the rows in increasing order are
$$
  C=\begin{pmatrix}
 0&0&0&0&1&2&0\\
 1&8&27&46&42&20&1\\
 6&46&149&250&223&96&11\\
 18&134&419&688&617&280&47\\
 32&234&718&1170&1065&512&101\\
 36&260&786&1270&1158&566&116\\
 24&172&512&812&724&344&68\\
 8&56&160&240&200&88&16
 \end{pmatrix}.
$$
One can check (4) by expansion. Equivalently multiply through by $2Zm^2h_0^2$ and cancel denominators to get polynomials of bidegree at most $(15,8)$, compared in the runner on the full integer grid $[0,15]\times[0,8]$. Interpolation in each variable proves the identity. Nonnegativity now follows termwise. Using just $\lambda\ge x$ fails this convexity test for rare weights, as the control illustrates.

**Decision.** Restrict this extension to the stated bit class. [HC279](cube279.md) defeats it for general positive half factors. On these products $F_{1/2}$ has second moment bounded by one and first moment between $Z^{-5/4}$ and $Z^{-1/4}$ by RP278 (3) and Jensen, independent of depth. Absolute accuracy $\epsilon$ at failure probability $\zeta$ costs at most $\lceil1/(\zeta\epsilon^2)\rceil$ independent endpoint trials given exact densities. A hidden near-static bit of [CR279 §2](critic279.md) still multiplies the deterministic-schedule upper by $2^{-1/4}+o(1)$ at that power. The common two-dimensional conditional basis is a special input. Neither (1) on general Wilson endpoints nor the actual physical heat upper, interacting match or vacuum simplicity follows. Main and open-PR searches for Wilson endpoint reciprocal rare sign Markov and Wilson two-state half-kernel conditional power endpoint found no matching argument.


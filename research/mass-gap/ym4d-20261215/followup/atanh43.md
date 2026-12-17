# AH43. Moving a path average with a long middle section

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, circaudit43. Same-family working proof using the two-end geometry of spread43, [FK36 (3)](fock36.md) and [FC43 §§3–4](fancheck43.md). The tilt below keeps an exact monotone function of the observed coordinate.

## 1. Two bounds

Use the ordinary isotropic pure four-dimensional Wilson SU(2) torus of FC43 with half trace, probability Haar, $\beta\ge2$, all integer periods at least four. Take distinct axes $x,y,z$, with even period $N$ in $y$. Take integers $1\le s\le l\le b\le\beta$, $l\le N/2$. Require the following paths of horizontal length $b$ to fit without wrapping in $x,z$. Make a deterministic average $Y$ over paths in one $xz$ plane, ordered in increasing $x$, between two points at height zero. For $b=1$ use the straight path. Otherwise take the largest dyadic integer $D\le\min(s,b/2)$. In [SP43 §3](spread43.md) use this $D$, keeping height $h_D$ constant over $[D,b-D]$. In detail, choose independent $h_d$ uniform in $\{0,\ldots,d-1\}$ at dyadic $1\le d\le D$. Start at height zero. For dyadic $d<D$ on $[d,2d]$ switch from $h_d$ to $h_{2d}$ at a column uniform in $\{d,\ldots,2d-1\}$, independent of the heights. Reflect the first $D$ columns in reverse to finish. All choices are averaged exactly. In particular the middle of length at least $b-2s$ uses just one random height.

For fixed positive integer $p$ write
$$
 U=Y\sum_{j=0}^{p-1}4^{-j}\binom{2j}{j}(1-|Y|^2)^j,\qquad
 A=b/s+\log(2s),\qquad L=\log(2\beta).
$$
The case $p=1$ gives $Y$. In temporal gauge along a $y$ arc of length $l$, use the same construction at both ends. Write $W=|U_l-U_0|$, with straight endpoint rails understood in the original gauge. Uniformly in all periods,
$$
 \mathbb E W^2\le C_p l A/\beta,\qquad
 \Pr\{W\ge v\}\le C_p\beta^3\exp(-tv/2),\qquad
 t=\frac1L\sqrt{\frac{s\beta}{bl}},\quad v>0.                    \tag{1}
$$
In particular the cost $C_q L^2\sqrt{bl/(s\beta)}$ has failure at most $C_p\beta^{-q}$ for any fixed $q>0$. At $L^3\sqrt{bl/(s\beta)}$ the failure is at most $C_p e^{-c L^2}$. No normalized heat is assumed.

## 2. Derivatives and the second moment

Every path uses distinct links and has length $O(b)$. For a link $e$ let $\rho_e$ be its probability of use. On a dyadic part the largest horizontal usage is at most $1/d$ by the two height laws, and the largest vertical usage at most $1/d$ by the column law. The total usage there is $O(d)$. Include the reflected parts and the middle with largest usage $1/D$ and length at most $b$. Since $D\ge s/4$ for $b\ge2$,
$$
                         \sum_e\rho_e^2\le C A .
$$
We use the ambient polynomial extension by quaternion conjugation for reversal, including $|Y|^2=Y\bar Y$. Let $F$ be a real quaternion coordinate of $U$. On unit links $|U|\le1$ by the nonnegative inverse square root series. For any nonempty ordered list $I$ of $k$ coordinate derivatives, with associated links $e_1,\ldots,e_k$ possibly repeated,
$$
 |\partial_I F|\le C_p^k \mathbb E\prod_{i=1}^k {\bf1}_{e_i\in S},
$$
where $S$ is the union of the links of $2p$ independent path draws. Indeed each expanded monomial uses at most $2p$ paths or their conjugates with bounded total absolute coefficients, and can be padded with unused draws. A derivative has at most $2p$ choices of occurrence, and any surviving differentiated word has norm at most one. The set $S$ has size at most $C_p b$ and $\Pr(e\in S)\le2p\rho_e$.

For a polynomial $q$ let $D(q)=\sum_{\alpha\ne0}\beta^{-|\alpha|}|\partial^\alpha q|^2/\alpha!$. Squaring the ordered-list bound with an independent $S'$ and summing, with four coordinates per link and weight $1/(k!\beta^k)$, gives
$$
 D(F)\le\mathbb E[\exp(C_p|S\cap S'|/\beta)-1]\le C_p A/\beta .  \tag{2}
$$
Here $b\le\beta$ bounds the exponent and the mean intersection is at most $C_p A$. Thus [FK36 §1](fock36.md) bounds the one-step mean square increment by $C_p A/\beta$.

For the extension to $l$ steps use the ungauged transfer $T$ of FC43 with gauge projection $P$ and simultaneous real eigenbasis. For either endpoint the coordinate second moment in this gauge is $\operatorname{Tr}(P T^N F^2)/\operatorname{Tr}(P T^N)$ by cyclicity. The cross term has $F T^l F$ in place of $F^2$ and power $N-l$ in place of $N$. Hence the mean squared difference times $\operatorname{Tr}(P T^N)/2$ equals
$$
 \sum_{i\ {\rm physical},\ \lambda_i>0}\sum_j
      \lambda_i^N |F_{ij}|^2[1-(\lambda_j/\lambda_i)^l] .
$$
The index $j$ is unrestricted. The two traces are absolutely summable since $F$ is bounded and $N-l\ge2$. For every $r\ge0$, including $r>1$, $1-r^l\le l(1-r)$. This bounds the sum by $l$ times its one-step value. Sum over all four coordinates.

## 3. A tilt without a Taylor remainder

Take $J=\max(1,\lceil2t\rceil)$, $\theta=t/(2J)\le1/4$, $q_\pm=(1\pm\theta F)^J$. At every unit configuration,
$$
        D(q_\pm)/q_\pm^2\le C_p t^2 A/\beta=:\delta .            \tag{3}
$$
To see this, assign every position in $I$ to one of the $J$ factors. After division by $q_\pm$, each untouched factor cancels. Each touched factor brings $\theta/(1-\theta)\le1$, retaining at least one factor $O(\theta)$. Use independent sets $S_j$ as above for each factor and set $w_e=\sum_{j=1}^J{\bf1}_{e\in S_j}$. Summing all assignments bounds $|\partial_I q_\pm|/q_\pm$ by $C_p^k\theta\,\mathbb E\prod_i w_{e_i}$. As in (2), the resulting cost is bounded by
$$
 \theta^2\,\mathbb E\left[\exp\left(\frac{C_p}\beta
                   \sum_e w_e w'_e\right)-1\right] .
$$
The independent copies give mean overlap at most $C_p J^2 A$. The deterministic overlap is at most $C_p J^2 b$, and $J^2 b/\beta\le C(b/\beta+s/(lL^2))\le C$. This proves (3). Also $l\delta\le C_p(1+(s/b)\log(2s))/L^2\le C_p/L$.

For large enough $\beta$, $\delta<1/2$. Apply the polarized Gram identity of FK36 to frozen rules $q_\pm(z)/q_\pm(X)$ at $X$ and likewise at $Y$. Relative to the empty contraction the sum of the nonempty terms is at most $\delta$ in absolute value by Cauchy and (3) at $Y,X$. Equal-sign empty terms are one, and the $+,-$ empty term is exactly
$$
    \exp(t(G(Y)-G(X))),\qquad G=\operatorname{arctanh}(\theta F)/\theta .
$$
Thus the equal-sign pairings are nonnegative and at most $e^{2\delta}$ times the original kernel, and the cross pairing is at least $e^{-2\delta}$ times the tilted kernel. The two endpoint gauges are fixed in the subgroup average of FC43, so both $F$ and $G$ are unchanged. Use the FC43 circle proof on the alphabet $0,\pm t$ with marks $G$. A cut across $a$ nonzero parameters costs at most $4a\delta$ in the exponent. Penalizing by $5\delta$ per marked edge forces the maximum at the zero word. The projected half-circle return and the gauge balls on the wrap give
$$
   \mathbb E e^{\pm t(G_l-G_0)}\le C\beta^3 e^{5l\delta}.
$$
The derivative of $u\mapsto\operatorname{arctanh}(\theta u)/\theta$ is at least one on $[-1,1]$. A chord at least $v$ requires a coordinate change at least $v/2$. This gives (1), enlarging $C_p$ on bounded $\beta$ since $W\le2$. Normalizing by exactly $|Y|$ would require a further comparison. This argument does not bound derivatives of that singular map.

There is a sharper threshold for any fixed $q>0$,
$$
      \Pr\left\{W>C_{p,q} L\sqrt{bl/(s\beta)}\right\}\le\beta^{-q}.     \tag{4}
$$
Indeed repeat §3 with $t=\eta_p\sqrt{s\beta/(bl)}$, $0<\eta_p\le1$. The bound on $J^2 b/\beta$ is still absolute. Now $\delta\le C_p\eta_p^2(1+\log(2l))/l$ since $s\le l\le b$. Choose $\eta_p$ small enough that $\delta<1/2$ for every $l$. Then $5l\delta\le C_p L$, absorbed along with the gauge price by increasing $C_{p,q}$ in the threshold.

Source records are those of SP43 and FC43. The comparisons here are analytic working arguments, without independent or formal verification.

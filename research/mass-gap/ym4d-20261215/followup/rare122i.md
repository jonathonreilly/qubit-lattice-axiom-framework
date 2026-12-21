# RC122i. A sharp control with no soft excitation

21 December 2026 UTC. Test of [UT122i](tails122i.md) and [FR122i](returns122i.md). Finite Markov transfers only. This example has **no spatial Wilson locality**. It tests inferences from positivity, the trace, the endpoint laws and their density contrasts. Independent verification open.

Fix $a>0$. On two counting states $0,1$ let $p_1=e^{-aV}$, $p_0=1-p_1$, $f=\sqrt p$. Use
$$
 P=\tfrac12(I+ff^*),\quad A=P^j=\rho I+(1-\rho)ff^*,\quad \rho=2^{-j}.
$$
The Perron level is simple and the first energy is $\log 2$ for all $V$. Take $q(x,y)=f_x A(x,y)f_y$ with no exterior. Both marginals are $p$. Here $U=A$, $Z=1+\rho^2$, $S=A^2/Z$ entrywise, $D_{2j}(y)=\rho^2+(1-\rho^2)p_y$ and $\nu_{2j}=D_{2j}/Z$. The normalized square has no cut or normalization error. Let $V\to\infty$ with $j\to\infty$, $j=o(V)$, for example $j=\lfloor V^{1/6}\rfloor$. The same extensive exponents hold with $V$ first at fixed $j\ge1$ and then $j\to\infty$.

At $(x,y)=(0,1)$,
$$
 i=\log(1-\rho),\quad B(1)=\log(D_{2j}(1)/p_1)=aV+o(V),\qquad
 S(0,1)=\frac{(1-\rho)^2p_0p_1}{1+\rho^2}=e^{-aV+o(V)} .
$$
Thus for any fixed $\lambda>1$ the lower log rate per $V$ of $E_S\exp(\lambda|i-B(y)|)$ is at least $(\lambda-1)a$. Equivalently a universal discrepancy probability bound with exponent $c>1$ would fail at $\epsilon$ strictly between $a/c$ and $a$. The event with endpoints exchanged gives the same failure at $x$. At order one the two off-diagonal contributions are bounded since $e^{B(1)}\le1/p_1$, and on the rare diagonal $e^{i-B(1)}=A(1,1)/D_{2j}(1)\le1/\rho$ while $S(1,1)\le(\rho+p_1)^2$. The reverse ratio there is at most one. This attains the critical order in UT122i without appealing to a Wilson estimate for the example.

At $(1,1)$ the score itself obeys $i=\log(A(1,1)/p_1)=aV+o(V)$ with $S(1,1)=e^{-o(V)}$. In contrast the unweighted log heat is $\log(1+\rho^2)$ and $E_q i\le H(p)\to0$. Directly summing the four cells gives, for each fixed $t>0$,
$$
 \lim V^{-1}\log E_q e^{t i}=(t-1)_+ a
    =\lim V^{-1}\log\sum_y p_y^{1-t}D_{2j}(y)^t .
$$
The two common-state terms at $(0,0)$ have zero log rate. Both rare diagonal terms have rate $(t-1)a$, and the off-diagonal terms in the joint experiment have rate $-a$. This also tests FR122i at its change of slope. A gap alone therefore does not imply vanishing log rates for **positive** exponential moments on the normalized square. Nor would vanishing rates suffice for a gap. Take the same two levels with $p_1=1/2$ and replace the second eigenvalue by $e^{-1/V}$. The likelihood is at most two and the edge goes to zero. A Wilson argument needs additional structure.

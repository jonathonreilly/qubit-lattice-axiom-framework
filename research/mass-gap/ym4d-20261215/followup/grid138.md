# G6. Four neutral Wilson tests with sides $n$ and $6n$

21 December 2026 UTC. Working argument using [P9.3](plateau9.md), [CR137 (3)](critic137.md) and the pressure limits of [TP65 §1](pressure65.md). At the period and smallest side of [GR137](grid137.md) this reduces the largest tested volume by a factor $(32/6)^3$. The proof retains its crossed multiplicities but bounds the entire omitted tail using a degree-six polynomial. The actual four estimates are open.

## 1. Statement

Use pure isotropic Wilson SU(2) in four dimensions with probability Haar and cost $\beta(1-\operatorname{ReTr}U_p/2)$ per face at fixed $0<\beta<\infty$. Use the full transfer $R_B$ on a periodic spatial box $B$ with both spatial halves, temporal integrations, gauge projection and its own Perron divisor. Write $\theta(t;B)=\operatorname{Tr}P_0R_B^t-1$ with $P_0$ the eight-sign average. For even $n$, $8\mid M$, $8\le M\le n/32$, assume at the same period and coupling
$$
        \theta(M;B)\le1/4\qquad\text{on the four sorted triples from }\{n,6n\}^3.       \tag{1}
$$
For $N=2^j n$, $j\ge0$, put $\epsilon_j=17^{-3}\exp[-(5/2)2^j]$ and $t_j=8M\,2^j$. Let $p(B)$ denote the ordinary log top per spatial site and $p$ its infinite-volume limit. Then
$$
 \begin{split}
 \theta(t_j;B)&\le\epsilon_j &&(B\text{ with sides in }[N,6N]),\\
 0\le p(B)-p&\le C N^{-4}e^{-5N/(32M)} &&(B\text{ with sides in }[N,6N]),\\
 \|R_{L^3}(P_0-\Pi_\Omega)\|&\le e^{-5/(16M)} &&(L\ge n).
 \end{split}                                                               \tag{2}
$$
In particular the ordinary bulk pressure excess $a(N)$ of CR137 is at most $C N^{-3}e^{-5N/(32M)}$. On [NF138 §1](match138.md) this gives uniqueness among translation-invariant Gibbs laws at this cutoff and centered edge at least $5/(16A)$ on its strictly buffered, bounded-raw-norm common refinement if $M/m\to A>0$. Use space first at fixed coupling and apply NF138 to $L=N$ in its notation. Indeed $\theta(N/2)\le e^{-5N/(32M)}$ and $Nd_N\le C e^{-5N/(32M)}$, so its interior total variation tends to zero. Existence of the physical seed, a nonzero moving state, interaction and totality beyond the indicated completion are separate.

## 2. Two endpoints and a polynomial estimate

Hold two spectator sides fixed. At integer time $x\ge4$ abbreviate $\theta(x;B_y)$ by $\theta(x;y)$. With CR137's nonnegative decreasing top correction $\kappa$, use
$$
 z(x,y)=e^{x\kappa(y)}(1+\theta(x;y))=\tfrac14\sum_i e^{y\lambda_i(x)},\qquad
 \lambda_1(x)=\kappa(x)\ge\lambda_2(x)\ge\cdots .
$$
Each surviving level has weight $1/4$, counting repetitions. Take $U_j=z(x,jN)$, $X_i=e^{N\lambda_i(x)}$, $q=X_1$ and pad with zeros. Suppose
$$
 x\le N,\qquad
 \max(\theta(x;N),\theta(x;6N))\le h\le10^{-7}.
$$
We claim
$$
                   N\kappa(x)\le\tfrac54\sqrt h .                        \tag{3}
$$
All $U_j$ through $j=6$ lie in $[1,q(1+h)]$ by convexity and the endpoints. Further, $U_6\le(1+h)U_5$ by monotonicity of $\kappa$, and $q^5\le4(1+h)$ so $q\le4/3$.

Put $P(v)=1+2v+3v^2+4v^3+5v^4$, $C(v)=3/5+3/P(v)$, and
$$
 H=\sum_{i\le4}(X_i-1)^2P(X_i),\qquad L=\sum_{i>4}X_i .
$$
Since $(v-1)^2P(v)=5v^6-6v^5+1$,
$$
 15(q-1)^2\le H
 =4+20U_6-24U_5+\sum_{i>4}X_i^5(6-5X_i)
 \le20hU_5+\sum_{i>4}X_i^5(6-5X_i).                                  \tag{4}
$$
For **each** omitted $v=X_i$,
$$
 L\le 3(q-1)+\sum_{k=2}^4(1-X_k)+4qh
     \le\sqrt{C(v)H}+4qh .                                               \tag{5}
$$
Use weighted Cauchy, $P(q)\ge15$ and $P(X_k)\ge P(v)$. The scalar bound needed is
$$
                  (6-5v)_+ v^3 C(v)\le 49/50\qquad(v\ge0).              \tag{6}
$$
Above one both positive factors $(6-5v)_+v^3$ and $C(v)$ decrease. On $[0,1]$ the polynomial $49P(v)-v^3(6-5v)(30P(v)+150)$ has coefficients in increasing order
$$
                  (49,98,147,-884,785,-240,-270,-300,750).
$$
On $[0,4/5]$ and $[4/5,1]$ its degree-eight Bernstein coefficients have minima $12189/3125$ and $26577/12500$ respectively. To reproduce, if the polynomial at $a+(b-a)s$ has power coefficients $c_i$, take $\sum_{i=0}^j c_i\binom ji/\binom8i$ for $0\le j\le8$. The identity follows by expanding $s^i(s+1-s)^{8-i}$.

For $L>0$, divide each upper tail summand in (4) by $v/L$ for $v>0$. By $v\le L$, (5) and (6) the quotient is bounded by
$$
 (6-5v)_+ v^3 L^2
 \le .98\left(1.01H+101(4qh)^2/C(v)\right)
 \le .9898H+4800h^2 .
$$
Average with weights $v/L$. The bound is immediate also for $L=0$. Hence (4) gives $H\le2700h$. Consequently $q\le1+14\sqrt h$, $U_5\le1.005$ and $L\le100\sqrt h$ by (5). Now the tail in (4) is at most $6L^5\le2h$. Thus $H\le23h$, proving (3) by $\log q\le q-1$.

## 3. A later time for the extrapolation grid

Under the same endpoint bounds at $4\le x\le N/2$, use (3) at $2x$ after powering on the same boxes. This gives $N\kappa(2x)\le5h/4$. We also have
$$
                    N\kappa(3x)\le\tfrac54 h^{3/2}.                     \tag{7}
$$
Here $3x$ may **exceed** $N$. In this paragraph use $X_i,U_j,q,H,L$ at $3x$. Since $\kappa(3x),\kappa(N)\le\kappa(2x)$,
$$
 q\le e^{5h/4},\qquad 1\le U_j\le e^{15h/8}(1+h^3)\le1+2h
 \quad(1\le j\le6).
$$
Put $p_i=X_i/q$. Then $\sum p_i\le4(1+2h)$ and $\sum p_i(1-p_i)\le4(1+2h-e^{-5h/2})\le18h$ using $U_2\ge1$. If $p_5\ge1/2$, the latter sum is at least $(5-4(1+2h))/2$, impossible. Therefore $L\le36qh\le40h$. Equation (4) at this time uses only $U_5\ge1$ and $U_6\le(1+h^3)U_5$ in the upper estimate, so $H\le20h^3(1+2h)+6(40h)^5\le21h^3$. This proves (7).

## 4. Start and propagate

Let $b=4^{-8}$, $t_0=8M$. The four input shapes have excess at most $b$ at $t_0$. At $3t_0\le n$ apply (3) with $h=b^3$ to each pair of endpoint spectators. To pass from an endpoint box $B$ to $(6n)^3$, enlarge each short side in turn. In each change the log top per site decreases by at most $\kappa(n)$ divided by the current volume. With $V=|B|$ and $p_*=p((6n)^3)$,
$$
  0\le t_0 V(p(B)-p_*)\le\tfrac14(1+1/6+1/36)\tfrac54 b^{3/2}.
$$
Use $\kappa(n)\le\kappa(3t_0)$ for those spectators. The raw neutral log partition minus $t_0 Vp_*$ is separately convex in the side lengths by the crossed expansion. Throughout the box of lengths $p(B)\ge p_*$. Thus $\theta(t_0;B)\le1.01b$ on $[n,6n]^3$. Also $17^3\cdot1.01b<e^{-5/2}$, which gives the first bound of (2) initially.

Suppose at time $t_j$ we have (2)'s first bound. Set $x=2t_j\le N/2$. Start with $h=\epsilon_j^2$ at $x$ and increase one side at a time from $[N,6N]$ to $[N,12N]$ with the current spectators. The largest input $h$ will be $17^2\epsilon_0^2<10^{-7}$. For $2N\le y\le6N$, (7) gives $x\kappa(y)\le(5/8)h^{3/2}$ since $y\ge3x$. Thus for $i=0,1,2$,
$$
  0\le A_i=z(x,(2+2i)N)-1\le(1+h)e^{5h^{3/2}/8}-1\le1.01h.
$$
In this same grid the second differences through index three are at most $1.01(A_0-2A_1+A_2)$ by the positive expansion and (3), since $e^{6N\kappa(x)}\le e^{(15/2)\sqrt h}<1.01$. Summing to grid index five gives
$$
 A_5\le -4A_0+5A_1+10.1(A_0-2A_1+A_2)
     \le16.2\cdot1.01h<17h.
$$
Use convexity between $6N$ and $12N$ and $\theta\le z-1$. After three sides the next bound is $17^3\epsilon_j^2=\epsilon_{j+1}$, covering $[2N,12N]^3$.

For $N\le L<2N$ take the $t_j$-th root to get the norm bound. For the pressure, power the first line of (2) to time $N$ and apply (3) there to get $N\kappa(N)\le(5/4)\epsilon_j^{N/(2t_j)}\le(5/4)e^{-5N/(32M)}$ for spectators in $[N,2N]$. Double the three sides successively and sum the log top per-site losses at dyadic scales as in CR137 §4. This proves the cube bound in (2) and hence the rectangular one by monotonicity. Extending two sides of the cube to infinity instead bounds $a(N)/N$ by the same upper.

The argument uses all four endpoint shapes, with no gap assumed in any charged sector. A second neutral level of physical energy tending to zero fails (1) for bounded $M/m$. The zero-deleted parity control of GR137 fails on $n^3$ since $e^{-4\pi M/n}>1/4$. The finite tests of [FR138](finite138.md) can be posed on the new four shapes because every side still grows proportionally to $m$ in its setting. The normalized law and both forecasts must be recomputed for each box. [Rational controls](grid138.py) certify (6) and the recurrence, including failure of this absorption calculation at five. Searches of main, open PRs and the literature for Wilson neutral traces and electric flux comparisons supplied no additional input beyond GR137 and CR137.

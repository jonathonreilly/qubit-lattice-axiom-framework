# G4. Four projected boxes with sides $n$ and $4n$

21 December 2026 UTC. Working sharpening of [G6](grid138.md) on exactly its isotropic Wilson SU(2) inputs and normalizations. The seed is open. Replace $\{n,6n\}$ by $\{n,4n\}$ in G6 (1) and use $[N,4N]$ in G6 (2). The hypotheses $n$ even, $8\mid M$, $8\le M\le n/32$ and **all rates** remain unchanged. The largest seed has volume $(4n)^3$. This version needs a two-variable polynomial bound. The physical interpretation still requires the stationary comparison and order of limits of [NF138](match138.md).

## 1. The half-spacing estimate

With the same spectator convention as G6, suppose $N$ is even,
$$
 4\le x\le N/2,\qquad
 \max(\theta(x;N),\theta(x;4N))\le h\le10^{-7}.
$$
Take integer $x$. We show
$$
 N\kappa(x)\le\tfrac52\sqrt h,\qquad
 N\kappa(2x)\le\tfrac52 h,\qquad
 N\kappa(5x/2)\le\tfrac52 h^{5/4}\quad(x\ \mathrm{even}\text{ for the last}).    \tag{1}
$$
Use the crossed weights of [CR137 (3)](critic137.md) at the indicated time. At first take
$$
 U_j=z(x,jN/2)=\tfrac14\sum_i X_i^j,\qquad
 X_i=e^{N\lambda_i(x)/2},\qquad q=X_1=e^{N\kappa(x)/2}.
$$
Pad the ordered list by zeros. Define
$$
 F(u)=1-8u^7+7u^8,\quad K(y)=y^5(8-7y),\quad
 H=\sum_{i\le4} F(X_i),\quad L=\sum_{i>4}X_i^2,\quad T=\sum_{i>4} X_i^2 K(X_i).
$$
Since $F(u)=(1-u)^2\sum_{i=0}^6(i+1)u^i$, the ratio $F(u)/(1-u^2)^2$ is increasing on $[0,\infty)$ with the continuous convention at one. Indeed after subtracting one, all remaining monomials divided by $(1+u)^2$ have degree in the numerator at least two. The ratio equals seven at one. By convexity and $x\le N/2$, $1\le U_j\le q(1+h)$ for $2\le j\le 8$. Also $U_8\le(1+h)U_7$ by monotonicity of $\kappa$. Therefore
$$
 \begin{split}
 q^7&\le4(1+h),\qquad q\le5/4,\\
 7(q^2-1)^2\le H&=4+28U_8-32U_7+T\le28hU_7+T,\\
 L&\le 2(q-1)-(q-1)^2+\sum_{i=2}^4(1-X_i^2)+4qh\\
  &\le q^2-1+\sum_{i=2}^4(1-X_i^2)+5h.
 \end{split}                                                               \tag{2}
$$
Every omitted $y=X_i$ is at most one. Otherwise $L>1$ while the first bound on $L$ is at most $1/2+5h$.

Here is the estimate on $y\in[0,1]$, $u\ge y$, proved below. Put $d=9/5$. Then
$$
  3F(u)\ge 3dK(y)(1-u^2)-\tfrac34 K(y)y^2+d^2K(y)^2/28 .             \tag{3}
$$
Use (3) for $X_2,X_3,X_4$ and $F(q)\ge7(q^2-1)^2\ge dK(y)(q^2-1)-d^2K(y)^2/28$. Since $y^2\le L$ and $0\le K(y)\le2$,
$$
               H\ge(21/20)K(y)L-18h .
$$
Average with weights $y^2/L$ when $L>0$, with the resulting bound automatic at zero. Thus $T\le(20/21)(H+18h)$ and (2) gives $H\le1200h$.

For the sharper bound, weighted Cauchy in (2) gives
$L\le\sqrt{(22/7)H}+5h\le62\sqrt h\le1/50$. Also $U_7\le1.01$ since $q^2-1\le\sqrt{1200h/7}$. Use the following common estimate at the first two times. If $L\le1/50$, $L\le\sqrt{(30/7)H}+5b$, $b\le10^{-7}$, then
$$
 T\le8L^{7/2}\le .023 L^2\le .11 H+7b^2
$$
by squaring with factors $1.1$ and $11$. With $b=h$ this yields $H\le33h$, proving the first assertion in (1) by $\log q^2\le q^2-1$.

## 2. Proof of the scalar inequality

For $u\ge1$ the right side in (3) is nonpositive since $K(y)/y^2=y^3(8-7y)\le2$ on $[0,1]$ with value zero at zero. For $0\le y\le1/2$ we have $K(y)\le9/64$ and $K(y)/y^2\le9/16$. If $u<3/5$, use $F(u)\ge F(3/5)>d\cdot9/64$. Otherwise the ratio in §1 gives $F(u)\ge2(1-u^2)^2$. Completing the square suffices since
$$
               d^2(3/8+1/28)(9/16)<3/4 .
$$

For $1/2\le y\le1$ and $y\le u\le1$ put $u=y+(1-y)t$. The polynomial
$$
 Q=700\big[3F(u)-3dK(y)(1-u^2)+\tfrac34 K(y)y^2-d^2K(y)^2/28\big]
$$
has degrees at most $(12,8)$ in $(y,t)$. On each of the sixteen rectangles with lower corners $(1/2+i/8,j/4)$, $0\le i,j<4$, and widths $(1/8,1/4)$, its degree-$(12,8)$ tensor Bernstein coefficients are positive. The minimum over all rectangles and coefficients is $999/4096$. This finite rational certificate can be reproduced by substituting $y=1/2+(i+s)/8$, $t=(j+v)/4$ and replacing each monomial $s^a v^b$ in coefficient slot $(k,l)$ by
$$
        \frac{\binom{k}{a}\binom{l}{b}}{\binom{12}{a}\binom{8}{b}} .
$$
The basis is nonnegative and sums to one by the binomial theorem. [The exact check](four138.py) computes the same certificate by midpoint subdivision and includes a failed larger margin.

## 3. Two later times

At time $2x$ the excess at both endpoints is at most $b=h^2$. Redefine $q,X_i,U_j,H,L,T$ at that time. We have $q^2\le e^{(5/2)\sqrt h}\le1.001$ by the first assertion of (1), $U_7\le q^2(1+b)\le1.01$. The second line of (2) holds with $b$ replacing $h$. Now
$$
 L\le 3(q^2-1)+\sum_{i=2}^4(1-X_i^2)+5b
       \le\sqrt{(30/7)H}+5b.
$$
To see $L\le1/50$ put $p_i=X_i^2/q^2$. Then
$$
 \sum_i p_i\le4(1+b),\qquad
 \sum_i p_i(1-p_i)\le4(1+b-q^{-4})\le21\sqrt h
$$
by $U_4\ge1$. Thus $p_5<1/2$, since otherwise the latter sum is at least $(5-4(1+b))/2$. This gives $L\le42q^2\sqrt h\le1/50$. Apply the common estimate of §1 to get $H\le33b$, proving the second assertion of (1).

At $5x/2$ use $b=h^{5/2}$ instead. This time can exceed $N$. Both $N\kappa(5x/2)$ and $N\kappa(N)$ are bounded by $N\kappa(2x)\le5h/2$. Thus $q^2\le e^{5h/2}$ and $1\le U_j\le e^{25h/8}(1+b)\le1+3.2h$ throughout. With the current $p_i=X_i^2/q^2$ we get $\sum p_i\le4(1+3.2h)$ and $\sum p_i(1-p_i)\le4(1+3.2h-e^{-5h})\le33h$. Again $p_5<1/2$, so $L\le66q^2 h\le70h$. The second line of (2) gives $H\le28b(1+3.2h)+8(70h)^{7/2}\le31b$. This proves (1).

## 4. Propagation and folding

Use the startup argument of G6 §4 at $t_0=8M$, $b=4^{-8}$. In (1) take $x=2t_0\le n/2$ and $h=b^2$ to obtain $n\kappa(n)\le n\kappa(4t_0)\le(5/2)b^2$. The startup top price becomes at most $(1+1/4+1/16)(5/2)b^2/4$, still giving $\theta(t_0;B)\le1.01b$ on $[n,4n]^3$ by the same separate convexity.

At $t_j=8M\,2^j$ start with the G6 bound $\epsilon_j=17^{-3}e^{-(5/2)2^j}$ throughout $[N,4N]^3$. As there put $x=2t_j\le N/2$, begin with $h=\epsilon_j^2$ and extend one side at a time, at cost at most $17h$ each. For the extension let $r$ be the least even integer at least $5N/4$ and take step $D=(4N-r)/2$. Since $N\ge256$, $r\le4N/3$, $r+5D\ge8N$. All three starting points $r,r+D,4N$ are at least $5x/2$, so (1) gives there
$$
       0\le z(x,y)-1\le(1+h)e^{(5/4)h^{5/4}}-1\le1.03h .
$$
As $e^{3D\kappa(x)}\le e^{(33/8)(5/2)\sqrt h}<1.01$, the positive second differences give the same index-five estimate as G6. The cost is at most $16.2\cdot1.03h<17h$. Convex interpolation covers $[4N,8N]$. This proves the same recurrence, including its $h\le10^{-7}$ budget, and the same norm rate on all cubes of side at least $n$.

For pressure take $x=N/2$ in (1) with $h=\epsilon_j^{N/(2t_j)}$ by powering. This gives $N\kappa(N)\le(5/2)e^{-5N/(32M)}$ for spectators in $[N,2N]$. The same dyadic sum gives G6 (2) on $[N,4N]^3$. In [NF138 (1)](match138.md) with $L=N$ we again have $\theta(N/2)+Nd_N\le C e^{-5N/(32M)}$. Thus the stationary uniqueness and strictly buffered centered rate $5/(16A)$ for $M/m\to A>0$ are unchanged on those inputs. [FR138](finite138.md) applies after recomputing the laws on these four shapes. All the adverse controls and source qualifications of G6 remain. This propagation establishes no seed or continuum identification.

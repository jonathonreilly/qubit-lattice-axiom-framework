# SQ81. Two conditional likelihoods on the normalized square

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. [Prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round81.md). Working proof using [BE80](boundary80.md) and [SE80](separate80.md) for the Wilson application. Independent check pending.

## 1. A bound with the actual normalization

Use a strictly positive pair density $q(x,y)$ with marginal densities $p(x),r(y)$ on two copies of a compact space with probability reference. Take all densities continuous. Write
$$
 U=\frac{q}{\sqrt{pr}},\quad Z=\int U^2,\quad S=\frac{U^2}{Z},
 \qquad m(x)=\int U(x,y)^2\,dy,\quad n(y)=\int U(x,y)^2\,dx .
$$
Assume $U\le e^d A$ pointwise for a continuous symmetric nonnegative positive semidefinite kernel $A$ on the same space, with $T=\int A(x,x)\,dx$. Use full support for the reference. Define the information log ratio and the two marginal terms by
$$
 i=\log\frac{q}{pr},\qquad B_x=\log\frac{m(x)}{p(x)},\qquad
 B_y=\log\frac{n(y)}{r(y)},\qquad L_x=i-B_x,\quad L_y=i-B_y .
$$
Thus $L_x$ is the log ratio of **the conditional laws of $y$ given $x$**, square over original. In particular $E_S(e^{-L_x}\mid x)=1$. Likewise with $x,y$ interchanged. Put $\Lambda=d+\log T-\log Z$. Then
$$
 \boxed{\begin{split}
 0\le E_S L_x=E_S i-\log Z-D(S_x\Vert p)&\le2\Lambda,\\
 E_S e^{|L_x|/3},\ E_S e^{|L_y|/3}&\le 1+e^{2\Lambda/3}.
 \end{split}}                                                     \tag{1}
$$
The mean bound holds at either end. In particular $\Lambda\ge0$. For $u\ge0$,
$$
 \begin{split}
 S_x\{B_x\ge h+u\}-e^{-u}
   &\le S\{i\ge h\}
   \le S_x\{B_x\ge h-u\}+\exp((2\Lambda-u)/3),\\
 S\{i<\log Z-2u\}&\le2e^{-u}.                                    \tag{2}
 \end{split}
$$
Here $S_x=m/Z$ and $S_y=n/Z$. In the first line either marginal may be used.

Indeed $W(x,y)=U^2/\sqrt{mn}$ is a contraction between the two reference $L^2$ spaces. Integrating $a(x)b(y)$ against $W$ is the $S$ expectation of $(a/\sqrt{S_x})(b/\sqrt{S_y})$. Positivity of the two-point Gram matrix gives $A(x,y)\le\sqrt{A(x,x)A(y,y)}$, using continuity and approximation by small sets when necessary. Hence
$$
 E_S e^{(L_x+L_y)/2}= Z^{-1}\int W U\le e^d T/Z.                  \tag{3}
$$
Both mean conditional costs are nonnegative, proving the first line of (1) by Jensen. Hölder with powers $3/2,3$ on $e^{(L_x+L_y)/3} e^{-L_y/3}$ gives $E_S e^{L_x/3}\le e^{2\Lambda/3}$. The negative moment at order one and exchange give the rest. Apply Markov and $E_S e^{\log Z-B_x}=1$ for (2). Using $E_q i$ in place of $E_S i$ in (1) would change the bound.

## 2. The Wilson square

Use [BE80 §1](boundary80.md) at fixed $0<\beta<\infty$ in any stationary infinite isotropic pure SU(2) Wilson Gibbs law. The two observations are all spatial links based in the same cube of side $L\ge4$ at times $0,j$, $1\le j\le L$. Condition only on the whole initial spatial exterior $b$. Use $q=q_{j,b}$, $p=f_b^2$, $r=\tau_{j,b}$, $V=L^3$, $P$ the periodic spatial transfer divided by its Perron value, $A=P^j$, $G_k=\log\operatorname{Tr}P^k$. For each $a>0$ work off a set of exteriors of probability at most $e^{-aV}$. Put
$$
 d=C_{\beta,a} V\sqrt{(j/L)\log(eL/j)},\quad
 D(x)=P^{2j}(x,x),\quad \nu(x)=e^{-G_{2j}}D(x),\quad
 R(x,y)=e^{-G_{2j}} A(x,y)^2,\quad \Delta=G_j-G_{2j}.
$$
Here $R$ is the ordinary periodic pair at opposite times. The two marginals of $R$ are $\nu$. BE80 gives
$$
 \begin{split}
 |\log(U/A)|,\ |\log(r/p)|&\le d,\quad
 |\log Z-G_{2j}|\le2d,\quad |\log(S/R)|\le4d,\\
 |\log(m/D)|,\ |\log(n/D)|&\le2d,\qquad
 \Lambda\le\Delta+3d .                                          \tag{4}
 \end{split}
$$
For example, (2) now gives an upper tail with just **one** sampled row,
$$
 S\{i\ge h\}\le e^{4d}\,
       \nu\{\log(D/p)\ge h-u-2d\}+\exp((2\Delta+6d-u)/3).
                                                                    \tag{5}
$$
The reverse bound is $e^{-4d}\nu\{\log(D/p)\ge h+u+2d\}-e^{-u}$. Beyond the cube one can include the entire remote plane as follows. By [UP80 (2)](posterior80.md) iterated on nonnegative tests, the unprojected conditional law on $(x,y,c)$ given $b$ is within factors $e^{\pm jB}$ of
$$
 f_b(x) A(x,y) f_c(y)\,dx\,dy\,M^j(b,dc),\qquad B=C\beta L^2 ,
$$
where $c$ is the remote exterior. This is the reference in SE80 §2, disintegrated at $b$. The conditional distribution of $c$ given $x,y$ and the one given $y$ are each within $e^{\pm 2jB}$ of the same normalized law proportional to $f_c(y)M^j(b,dc)$. Thus the additional information log ratio has absolute value at most $4jB$. The marginal on $(x,y)$ of the normalized square with $c$ included is within $e^{\pm 8jB}$ of $S$ by writing the unnormalized square as true law times exponential of information. No density of $c$ against an independent copy of the exterior law is needed.

For $j\to\infty$, $j=o(L)$, $\Delta=o(V)$ at fixed coupling. Indeed for fixed $k$ the spatial limit $a(k)=\lim_{L\to\infty}G_k/V$ exists and decreases to $s_*$. The cut comparison $|G_k/V-a(k)|\le C\beta k/L$ from [EL79 (2)](likelihood79.md) applies at both growing periods. Use $j\ge2$ eventually. Outside the stated exceptional sets,
$$
 \limsup V^{-1}\log S\{|i-\log(D(x)/p(x))|>\epsilon V\}
                         \le-\epsilon/3\qquad(\epsilon>0).        \tag{6}
$$
The same holds at $y$, using $p(y)$ too, and for the expanded experiment. This is uniform on the good exteriors. In particular the variance of the log need not be bounded to get this exponential estimate. For a fixed ratio $h/V$ strictly below $s_*$ the upper-tail event in (5) has probability tending to one exponentially by (2). The bound does **not** show that $s_*=0$ or that the marginal term in (5) has small upper tail above $s_* V$.

## 3. Why the marginal matters

Even the exact positive Gram bound with zero error permits the two laws to concentrate on different labels. On $M$ points with counting reference for this example, take any positive probability vector $p$, $f=\sqrt p$ and $A=(1-\delta)I+\delta f f^t$, $0<\delta<1$. Use $q(x,y)=f(x)A(x,y)f(y)$. This has both marginals $p$, $U=A$, $Z=1+(M-1)(1-\delta)^2$. The argument of §1 is unchanged for counting reference by rescaling. Let $M=\lceil e^{sV}\rceil$, $s>0$, put $1-e^{-cV}$ at one point and spread the balance uniformly, $c>0$. The true information is at most $H(p)=o(1)$, but under $S$ a diagonal pair away from that point has probability tending to one in aggregate. There $i/V\to s+c$. Yet $\Lambda=O_\delta(1)$. This example tests the kernel inference only. It has no Wilson locality. The unresolved quantity is the upper tail under $\nu$ of $-\log p(x)$ relative to the thermal marginal, with $b$ held fixed.

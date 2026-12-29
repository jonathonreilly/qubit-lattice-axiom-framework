# SW259. Two bounded comparisons for the ordinary Wilson heat

29 December 2026 UTC. Working argument on [DP256](drift256.md), with [exact finite controls](sweep259.py). Neither comparison is established on an interacting tuning.

## 1. Three periods and two independent pairs

Use ordinary isotropic pure SU(2) in four dimensions with probability Haar, action $bS$, $S=\sum_p(1-\operatorname{Tr}U_p/2)$, periodic spatial side $s$ and the same coupling at all sizes in each application of DP256. The positive symmetric transfer $T$ integrates time links and includes both spatial half actions. Write $\lambda=\|T\|$, $Z_j=\operatorname{Tr}T^j$, $u_j=Z_j/\lambda^j-1$ and $\pi_j$ for the expected volume and orientation average of the plaquette half trace. For even $h\ge4$ put
$$
 p_h(b)=\frac{Z_{2h}^2}{Z_h Z_{3h}},\qquad D_h=1/p_h,\qquad
 \frac{d}{db}\log D_h=6hs^3(\pi_h-4\pi_{2h}+3\pi_{3h}).                 \tag{1}
$$
The derivative follows by differentiating each finite integral. Both the Perron term and the action constants cancel. This uses the signed response of [NS258 (6)](star258.md) at three periods, with no stationary subtraction or sign assumption on the derivative.

Let $K=T^{h/2}$ and use kernels relative to spatial Haar. The opposite row pairs on ordinary circles of periods $h,3h$ have densities $K^2/Z_h,(K^3)^2/Z_{3h}$ where the outer squares are pointwise and the cube denotes composition. Their Hellinger affinity is $\sqrt{p_h}$ by kernel composition. Draw these pairs independently as $(x,y),(v,w)$ and put
$$
 A=K(x,y)K^3(v,w),\qquad B=K(v,w)K^3(x,y).
$$
Then $2AB/(A^2+B^2)\in[0,1]$ has mean $p_h$. Indeed exchange the **whole pairs** to average the sampling density to $(A^2+B^2)/(2Z_hZ_{3h})$ and integrate $AB$. This changes the exchange in [L29 §1](lift29.md).

For excited ratios $r_i$ write $x=u_h=\sum_{i>0}r_i^h$, $v=u_{2h}$. At $x>0$ Cauchy on the excited list and $v\le x^2$ give
$$
 D_h\ge G(x,v)=\frac{(1+x)(1+v^2/x)}{(1+v)^2},\qquad
 G(x,x^2)=F(x)=1+\frac{x(1-x)^2}{(1+x^2)^2}.                            \tag{2}
$$
For $0\le v\le x$, $G$ decreases in $v$ and increases in $x$. On $[0,1]$ the sign of $F'$ in the interior is that of $1-4x+x^2$.

## 2. At the endpoint coupling only

Take even $t\ge4$, $M=2t$, $s=2M$. Set $d=6\beta s^3$, $H=2+e^d(d+2)$. Then
$$
 \boxed{\quad p_h(\beta)>841/931\quad(h=2^jt<H,\ j\ge0)
   \quad\Longrightarrow\quad u_M(\beta)<1/31 .\quad}                      \tag{3}
$$

To bound the last period, write $T(x,y)=g(x)C(x,y)g(y)$ with $g$ the spatial half weight. The $3s^3$ time plaquettes give $\epsilon=e^{-d}\le C\le1$. Thus $\lambda\ge\epsilon\int g^2$ by testing $g$, and $\|T\|_{\rm HS}^2\le\langle g,Tg\rangle\le\lambda\int g^2$ by $C^2\le C$ pointwise. The Perron transform with strictly positive eigenvector $\Omega$ has transition density
$$
 \frac{C(x,y)g(y)\Omega(y)}{\int C(x,z)g(z)\Omega(z)\,dz}
 \ \ge\ \epsilon\frac{g(y)\Omega(y)}{\int g\Omega}.
$$
Subtract this common part to contract oscillations by $1-\epsilon$. Every nonzero excited eigenvalue has a real continuous eigenfunction, still bounded after division by $\Omega$ on the compact row space. Thus $r_i\le1-\epsilon$ and $u_h\le e^{d-\epsilon(h-2)}<4/25$ at $h\ge H$.

If $u_t\ge4/25$, take the last tested $h$ with $x=u_h\ge4/25$. Then $v\le\min(x^2,4/25)$. For $x\ge2/5$, (2) gives $D_h\ge G(2/5,4/25)=931/841$. For $4/25\le x\le2/5$, use $F(x)$, minimized on this interval at $2/5$ by its derivative and $F(4/25)=1+44100/410881$. Either contradicts (3). Therefore $u_M\le u_t^2<(4/25)^2<1/31$. There are $O(1+\beta s^3)$ tests, with potentially exponentially long individual circles.

## 3. Only periods up to $3t$, on a coupling mesh

Now $M=3t$, $s=2M$, $t$ even and at least four. Partition $[0,\beta]$ into intervals $[a,b]$. At fixed $s$ define
$$
 q(a,b)=\frac{Z_{2t}((a+b)/2)^2}{Z_{2t}(a)Z_{2t}(b)}.
$$
For independent full period-$2t$ fields $X,Y$ at $a,b$, respectively, this is the expectation of $\operatorname{sech}((b-a)(S(X)-S(Y))/2)$. Exchange the fields to average the two sampling densities and cancel the cosh. No kernel evaluation enters $q$. A sufficient condition is
$$
 \boxed{\quad\min(p_t(a),p_t(b))\,q(a,b)^2>8/9
       \quad\text{on each interval}\quad\Longrightarrow\quad
       u_M(\beta)<1/31 .\quad}                                           \tag{4}
$$

Indeed $f_j=\log Z_j$ is convex in the coupling by the action variance. The chord minus $f_{2t}$ is nonnegative concave with zero endpoints, hence bounded by twice its midpoint value, $-\log q$. In $f_t+f_{3t}-2f_{2t}$ this gives $\log D_t\le\max_{\partial[a,b]}\log D_t-2\log q$ throughout. Thus $D_t<9/8$. The continuous function $u_t$ starts at zero since $T$ at zero is a rank-one projector. At any crossing of $c=2-\sqrt3$ one has $D_t\ge F(c)=9/8$ by (2), attained for a single excited weight $c$. Therefore $u_M\le u_t^3<c^3<1/31$. For sufficiently large $t$ one can start at $9/25$ instead, when $\beta$ is larger, by [NS258 (1)](star258.md).

For fixed $\eta>0$, bisect intervals where $-\log q>\eta$. Every split requires
$$
 (b-a)(f_{2t}'(b)-f_{2t}'(a))>2\eta
$$
by bounding the two half-interval increments from the midpoint by endpoint slopes. The total derivative variation is at most $24ts^3$ by the action range. At depth $j$ at most $\min(2^j,12\beta ts^3 2^{-j}/\eta)$ intervals split. This is finite in depth and gives $O(1+\sqrt{\beta ts^3/\eta})$ total tests. This count assumes exact decisions on $q$. The endpoint $p_t$ bounds in (4) still have to hold.

## 4. Scope and controls

For $M$ sufficiently large either test supplies the **ordinary** [DP256 (1)](drift256.md) premise. With $M/m\to A\in(0,\infty)$, all integer cubes of side at least $2M$ at that coupling have centered norm ratio at most $e^{-c_0\lfloor mT_{\rm phys}\rfloor/M}$ after any previous wait with nonzero survivor, for an absolute $c_0>0$. On a common stationary total match with constants and convergent means and positive-time Grams this gives simplicity and physical edge at least $c_0/A$. No construction or interacting identification follows.

Conversely, an ordinary DP256 seed at time $M'$ sufficiently large gives (3) with $t=O(M')$. Take $t=4n_*/7$ from DP256 §2, where $u_t<10^{-5}$ at side $7t/4$. Enlarge to $4t$ by [CR141 (5)](critic141.md) at $x=t$, costing at most $4^3$ on log heat. For every $h\ge t$, $p_h\ge1/(1+u_h)\ge(1+10^{-5})^{-64}>841/931$. Thus (3) preserves a bounded physical starting duration up to a constant factor. The longest comparison can still diverge in physical units.

* A single bit with excited power $x$ at $t$ gives $D_t=F(x)$. For physical energy tending to zero at fixed physical $t/m$, $x\to1$ and this first test passes. Some dyadic period fails by (2) when the finite cap applies. A static bit passes every comparison at one coupling and violates the cap. A continuous change from zero excited weight to a weight near one crosses $c$ in (4). None of these calculations depends on the stationary probability of the bit.
* Finitely many independent fixed positive physical energies pass (3) at large enough fixed $t/m$, since $u_t\to0$ as this duration grows. Independent copies multiply $p_h$ and $q$, so increasing multiplicity can spoil the bounds. The zero-mode-deleted even scalar at $s=2M$ in [DP256 §4](drift256.md) has $u_M\ge21e^{-2\pi}>1/31$. Its decaying heat therefore fails the uncapped dyadic test.
* For $N$ prescribed bounded expectations, $\lceil\log(2N/\zeta)/(2\delta^2)\rceil$ fresh independent trials each suffice for simultaneous additive tolerance $\delta$ with failure probability at most $\zeta$ by Hoeffding. For an adaptive tree one can freeze it first and validate the leaf inequalities on fresh independent data with the realized $N$, conditional on selection. Use nonnegative lower bounds for both factors. This prices neither exact sampling nor the marginalized kernels for $p_h$. A finite estimate supplies no uniform inequality in the regulator.

**Prior scope.** The square root of $p_h$ is the thermal fidelity in Wen-Long You, Ying-Wai Li and Shi-Jian Gu, [§IV (14)](https://arxiv.org/pdf/quant-ph/0701077#page=4), crediting Zanardi, Quan, Wang and Sun. For (1) their inverse temperatures correspond to periods at fixed transfer. The identities here follow directly from the two kernels or the two field densities. [L29](lift29.md) tests a common-period purity and a lower tail, [DP256 (2)](drift256.md) uses one purity, [MX257](mixed257.md) mixes oriented twists. Targeted main and open-PR searches for Wilson thermal affinity, Hellinger Wilson transfer, Wilson purity mass gap and Wilson partition heat pressure returned no matches. No priority or independent verification claimed. Next bound the actual overlap in (3) or (4) on the same calibration.

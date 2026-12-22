# MT169i. The narrow arc with a fourth moment and two angular turns

22 December 2026 UTC. OpenAI Codex. Working proof. Use the isotropic pure Wilson SU(2) integral, $\beta>0$, probability Haar, and the full positive transfer of [PS167i](projection167i.md) in the two frames $h=1,\sqrt2$ of [DC167i](corner167i.md). The following tightens [AS169i](arcscale169i.md) by using the fourth moment in the square facing the narrow rectangle. The cost of that moment can be estimated two turns back using three powers of one operator.

## 1. Result

Write $b=\log(1+\beta)$ and $B$ for the product of two spectator periods at least four. Let $A_h(n)$ be the one-step log Perron value divided by $B$, less $n f_h$, at circumference $n$ in frame steps. Then
$$
 \boxed{\begin{aligned}
 0.2119805970&<p<0.2119805971,\quad a=1-p,\\
 0&\le A_h(n)\le C b n^{-p} \quad(n\ge4),\\
 \lim_{m\to\infty}(hm)^{-a}m A_h(2m)&=\Gamma\in[0,Cb].
 \end{aligned}}                                                       \tag{1}
$$
The upper is uniform in both spectator lengths. At fixed coupling the coefficient is common to the two frames in each of two orders, fixed spectators or both spectators taken to infinity before $m$. It may differ between orders. At the exponent in AS (1) the coefficient is zero. At the new one it could still vanish.

After space first the axial quantity is the full normalized log heat per spatial site $a_\beta(n)$. On the even periodic spatial cube of side $s$, at even $s,n\ge4$, the corresponding upper is $Cb\min(s,n)^{-p}$. The delayed bound and (5) in AS apply with the new exponent on their respective additional inputs. This power does not imply the late exponential, even combined with the new purity lower. It permits a massless law proportional to $n^{-3}$.

## 2. A second norm from three different powers

Use the notation of [TC169i](third169i.md) and [AT169i §2](transport169i.md). In particular $C$ is the scaled positive southern kernel at a fixed center pin, $X=\Phi(C)$, $G=\Phi(I)$, $D$ the scaled Gram on the input leg, $L_i=B^{-1}\log\sup\|C\|_3$, $Q_i=B^{-1}\log\sup\operatorname{Tr} C$ and $P_i$ the open square cost. A turn multiplies Euclidean side by $\sqrt2$ and exchanges the two frames. We have
$$
 \boxed{5Q_{i+2}\le 12L_i+2P_i+Cb,\qquad
                       6L_{i+1}\le 6L_i+P_i+Cb .}                     \tag{2}
$$
The second inequality is TC (1). For the first, on each unit eigenvector of $X$ denote the diagonal entries of $G,\Phi(C^{3/2}),\Phi(C^2)$ by $b_j,r_j,s_j$ and the eigenvalue of $X$ by $x_j$. The spectral measure of $C$ under the positive functional obtained from this vector gives
$$
                  x_j^5\le b_j^2 r_j^2 s_j .
$$
Indeed $0,3/2,2$ have mean one under weights $2/5,2/5,1/5$. Hölder on the index with exponents $5/2,5,5/2$ now gives
$$
 \|X\|_2\le\|G\|_2^{2/5}\|\Phi(C^{3/2})\|_4^{2/5}
                                    (\operatorname{Tr} DC^2)^{1/5}.
$$
This uses diagonal Jensen as in TC (2), and AT169i (2) for the trace. In logs per $B$ the three unpowered factors cost at most $P_i/2$, $3L_i/2+Cb$ and $3L_i$, respectively. The middle bound uses AT169i (3), and the last uses $\|D\|_3\|C\|_3^2$ since $D$ is another input kernel with its own pins by [TM168i (3)](triangle168i.md). The total cost is $(P_i+6L_i)/5+Cb$. Take the triangle inequality over the center pin. Square the resulting bound on the next second norm and apply [AT168i (1)](angular168i.md) to obtain the first inequality in (2). This step uses no comparison between eigenbases at distinct pins.

## 3. Change the moment only on the wide side

At integer widths $w,r\ge4$ take the duration $w$ cylinder of circumference $w+r$. We claim
$$
 \boxed{12 w A_h(w+r)\le2 Q_w+P_h(w,r)+5 w A_h(2r)+Cb .}              \tag{3}
$$
Use the complete singular-value split in [US169i §§1–2](unequal169i.md), including normalized sections, $D'$ equal to the copy count times $B$, and the periodic and open estimates for the narrower rectangle. On the square use instead [ES168i (2)](split168i.md) and PS (4). If the rank bound at each end is $e^{D's}$, the squared second norm of the scaled square with its column factors costs $Q_w/3+s/6+Cb$ in log per $D'$. Indeed the trace estimate uses $\|C\|_4$ and the Schatten $4/3$ norm of a rank-limited unit second-norm Gram. The scaled angular fourth norm costs at most $Q_w/2+Cb$ by AT168i (1). All these estimates allow joint factors on copies.

Put $P=P_h(w,r)$, $U=w A_h(2r)$ and $s_0=P-U$. For the upper part of the split use $s=s_0$ and the periodic rectangle bound, so by Cauchy the pairing costs
$$
                      Q_w/6+s_0/12+U/2+Cb .
$$
A band indexed by $k\ge0$ has $s=s_0+(k+1)/D'$ and the open rectangle costs $U-k/D'$. Thus add $(1-5k)/(12D')$ to the pairing estimate. The sum of the square roots costs a fixed multiplicative constant by geometric convergence. This argument uses absolute values at fixed pins and the positive seminorm after restoring the full vectors as in US. Taking tensor roots proves (3).

## 4. The new scale law

Use $c=2/(1+u),d=2u/(1+u)$ and $g=2^{a/2}$, now with
$$
 \begin{gathered}
 0=\min_{0<v\le1}D_a(v)=D_a(u),\qquad 0.45511385<u<0.45511387,\\
 D_a(v)=(6-v+2v/a)v^{a-1}+\frac{8}{5a g(g-1)}
                                      -12[2/(1+v)]^{1-a} .
 \end{gathered}                                                       \tag{4}
$$
For the rational check see [moment.py](checks169i/moment.py) using [arcscale.py](checks169i/arcscale.py). Here $v^{1+p}D'_a(v)=(2-a)v-6p+12p\,2^p(v/(1+v))^{1+p}$ is strictly increasing. At both ends of the $a$ bracket the scaled derivative has opposite signs at the two stated $v$ endpoints with absolute values below $10^{-5}$. These signs persist between those $a$ values by the negative derivative in $p$ there, $v-6+6x^{1+p}(1+p\log x)$ with $x=2v/(1+v)$. On the narrow $v$ interval the unscaled derivative is thus bounded in magnitude by $7\cdot10^{-5}$. The value at the midpoint with this allowance brackets the sign of the minimum, positive at $a=0.7880194029$ and negative at $a=0.7880194030$. Uniqueness within the bracket follows also by the strictly decreasing mass below, minimizing on the compact interval $2/5\le v\le1$. The derivative test gives the global minimum at the root.

Use $F_h$, $z$, the delayed start $K,b'$ and the integer rounding $w,r,R$ of AS §2 with these new $c,d$. In (3) unwind $2Q_w$ by (2) and then unwind $6L$ over the remaining backwards turns. The result is bounded above by **four fifths** of the sum of open square costs starting at turn **two**, through turn $2R$, plus $O(b'\sqrt z)$ by the initial and accumulated estimates of PA §2. Thus in place of AS (3) we have
$$
 \begin{aligned}
 12c F_h(z)\le{}&(6c-d)F_h(dz)+2\int_0^d F_h(vz)\,dv\\
 &+\frac85\sum_{j\ge2}\int_0^{c2^{-j/2}} F_{h_j}(vz)\,dv+O(b'z^{-1/2}).
 \end{aligned}                                                       \tag{5}
$$
Here $h_j$ alternates from $h_0=h$. In particular every nonzero length fraction is at most $\max(d,c/2)<1$. The mass after multiplying by $z^p$ and passing to log arguments is
$$
 \frac{(6c-d)d^{-p}+2d^a/a+8c^a/[5a g(g-1)]}{12c}
                 =1+\frac{D_a(u)}{12c^{1-a}}=1 .
$$
As a function of $a$ at any fixed aspect in the compact interval the mass strictly decreases because no length fraction exceeds one and the continuous part has positive mass below one. In the signed difference the $j=3$ density now overlaps the direct integral with opposite sign. The positive law still has one atom and a mixture of shifted exponentials of rate $a$ with geometrically summable weights. Since $a>1/2$, all integrability, translation smoothing, monotone squeeze and limit steps in AS §3 apply. This proves (1), including the stated orders of limits. The cube and later start conclusions use just the same sums as there.

For fixed coupling, the open square and pin-averaged costs have limit $2\Gamma/a$ when divided by $(hm)^a$ by AS §4. The direct rectangle still enters with coefficient one and $r=\lfloor dm\rfloor$ still visits every large side. Hence [PA169i (4)](paired169i.md) holds at the new $a,g,\Gamma$ by [RN169i (8)](renewal169i.md) and [OP169i (2)](opposite169i.md). If $\Gamma>0$, the scaled signed difference $(hm)^{-a}(\Delta_m-\Delta_{2m}/4)$ has liminf at least $(2-g^3/(2a))\Gamma>\Gamma/2$. This leaves the value of $\Gamma$ and the rate of decay at much later physical periods open.

# RW180i. Which angular ranks can pay for the doubled square?

23 December 2026 UTC. OpenAI Codex. Working proof for the supplied four-dimensional isotropic pure SU(2) Wilson law, probability Haar, half trace, $0<\beta<\infty$. Use [DC167i §1](corner167i.md) and [SM170i §2](side170i.md) with the **scaled** kernels. Both spectator periods are at least four, product $B$, $b=\log(1+\beta)$. Each open piece has its own bulk removed before any norm. Constants in $O(b)$ are uniform in dimensions and coupling.

## 1. An upper on the entire tail

Start at side $l\ge4$ in frame $h_-=1$ or $\sqrt2$ and turn once to side $m=l$ or $2l$ respectively in the other frame $h$. Write $P_-=P_{h_-}(l,l)$, $Q_-=Q_{h_-}(l)$, then
$$
     Q=Q_h(m),\qquad D=P_h(2m,m),\qquad N=Q+D/2 .
$$
Use $d$ independent copies, possibly with different fixed pins, $L=dB$, $\varepsilon=b+1/L$. Let $Y$ be a product of scaled angular kernels at $m$ with the off-diagonal pin duplicated on each copy. Order its eigenvalues decreasingly, counting multiplicity. Subscripts $\le s,>s$ denote the first $\lfloor e^{Ls}\rfloor$ terms and the rest, for $s\ge0$. Any orthogonal splitting of a tie works. Then
$$
 \boxed{\quad L^{-1}\log\|Y_{>s}\|_4
 \ \le\ \min\{Q/2,\ Q_-/2+P_-/4-s/8\}+O(\varepsilon) .\quad}                 \tag{1}
$$
A zero norm has log $-\infty$.

Use [AT169i §2](transport169i.md) at the preceding size, retaining the pin average. At each joint center pin split the input $C$ at eigenvalue $e^{Lx}$ as in its §3. The image of the low part is below $e^{Lx}\Phi(I)$ in operator order. The high part has second norm bounded by $e^{-Lx}\|C\|_4^2$. Consequently $Y=U+V$, with
$$
       \|U\|_2\le e^{L(x+P_-/2)},\qquad
       \|V\|_4\le e^{L(Q_--x+O(b))}.
$$
These inequalities hold after the average by the norm triangle inequalities. The fourth norm bound for the map allows a joint input by the tiling in AT169i (3), even across all copies. Truncate **the averaged $U$** to rank $k=\lfloor e^{Ls}\rfloor$. Its residual fourth norm is at most $(k+1)^{-1/4}\|U\|_2$ by bounding the remaining largest eigenvalue and summing squares. The fourth norm error for the best rank-$k$ approximation to $Y$ is no larger than for this choice. Indeed for any such approximant $E$, $s_{k+j}(Y)\le s_j(Y-E)$ by intersecting the min-max subspace with the kernel of $E$, with $s_j$ the singular values. Balance the two costs at $2x=Q_--P_-/2+s/4$. This gives the second upper plus $\log 2/L$. The first upper is [AT168i (1)](angular168i.md).

## 2. Lower ranks and two contacts

At the displaced cut $v=w=m$ of SM use $K$ for the scaled southeast open square and $Y,Z$ for the two angular insertions on its adjacent sides $u,z$. Take $d$ copies throughout. Put
$$
 I(E,F)=\langle K,(E_u\otimes F_z)K\rangle
$$
with identities on the other lists. This is nonnegative and separately additive on positive operators. SM (3) gives
$$
 I(E,F)\le e^{L(D/2+O(b))}\|E\|_4\|F\|_4,\qquad
 I(E,F)\le e^{L(D/2+O(b))}\|E\|_2\|F\|_\infty .                      \tag{2}
$$
The second follows by dropping $F$ at its norm and using the second norm of the one-side Gram. Both orders apply.

For ranks at most $e^{Ls}$ and $e^{Lt}$ one also has
$$
 I(E,F)\le e^{L(Q/3+(s+t)/12+O(b))}\|E\|_2\|F\|_2 .                  \tag{3}
$$
Here the adjacent placement needs care. Cut $K$ on the diagonal **through** the corner shared by $u,z$. They are now on separate triangles. Insert columns of $E^{1/2},F^{1/2}$ respectively, grouping each column index with the untouched leg of its own triangle. The resulting matrix is $H_1 H_2^*$ from two maps on the diagonal space. Its squared second norm is $I(E,F)$. For $M_i=H_i H_i^*$ the doubled triangle gives the same test on the same leg in both copies, duplicating that triangle's off-diagonal pin. Rotate or reflect that doubled square separately for each $i$. Thus [PS167i §2](projection167i.md) gives
$$
     \|M_1\|_4\le e^{O(Lb)}\|E\|_2,\qquad
     \operatorname{Tr} M_1\le e^{L(Q/2+O(b))}\|E\|_{4/3}
                          \le e^{L(Q/2+s/4+O(b))}\|E\|_2 .
$$
The second estimate uses the angular fourth norm on the doubled square. The same inequalities use $F,t$ on the other triangle. Apply Cauchy to $H_i^*H_i$ in second norm and $\|M_i\|_2\le(\operatorname{Tr}M_i)^{1/3}\|M_i\|_4^{2/3}$. This proves (3). No tiling with mismatched tests on perpendicular outer edges has been assumed.

For $0\le s<t$ use (3) for the two heads, and the second estimate of (2) for the first head and second tail. Since $\|Y_{\le s}\|_2\le e^{Ls/4}\|Y\|_4$ and $\|Z_{>t}\|_\infty\le e^{-Lt/4}\|Z\|_4$, we obtain
$$
 \boxed{\begin{aligned}
 L^{-1}\log I(Y_{\le s},Z)&\le
   \max\{4Q/3+(s+t)/3,\ N-(t-s)/4\}+O(\varepsilon),\\
 L^{-1}\log I(Y_{>v},Z)&\le
       N-\tfrac18[v-2P_- -4Q_-+4Q]_++O(\varepsilon)
                           &&(v\ge0).
 \end{aligned}}                                                       \tag{4}
$$
The second line uses (1) and the first inequality of (2). Both lines hold with the roles exchanged. The pin release in (2) acts on the full positive doubled marginal as in SM. There is no release inside a signed spectral truncation.

## 3. A necessary window on the actual integrals

Use $a=1-p$, $g=2^{a/2}$, $c=2/a$ and $q=(1+c)/(2(2^a-1))$ from [SH170i](heat170i.md) and [SC170i (1)](signed170i.md). At fixed coupling take fixed spectators or the spectator limit first as there. Suppose $\Gamma_h>0$ and choose the frame with larger coefficient, either in a tie. Work along the sizes admitting the previous turn. Measure log costs per $L$ in units of $W=\Gamma_h(hm)^a$. Then
$$
 Q/W\to q,\qquad D/W\to1+c,\qquad
 Q_h(2m)/W\to 2^a q=q+(1+c)/2 .
$$
The preceding costs divided by $W$ have limits at most $c/g,q/g$. By (4) the loss is strictly positive in these units at either end outside the interval
$$
 \boxed{\quad s_{\min}=\tfrac34(1+c)-q/2
       \ \le\ s/W\ \le\
       s_{\max}=(2c+4q)/g-4q .\quad}                                 \tag{5}
$$
More precisely, for any fixed $0<\eta<s_{\min}$ use $s=(s_{\min}-\eta)W$, $t=(s_{\min}-\eta/2)W$, $v=(s_{\max}+\eta)W$. In the SM integral for the doubled square retain only ranks between the two cutoffs $s,v$ on **both** legs. The removed terms together are at most $\exp[L(N-\eta W/16)]$ for sufficiently large sizes. Indeed the two head losses before errors are $\eta W/2$ and $\eta W/8$, the tail loss is at least $\eta W/8$, and the four bounds sum. This holds uniformly at all pins and hence after averaging. The full integral with maximizing outer pins has log per $L$ equal to $Q_h(2m)=N+o(W)$. Thus the excluded fraction there tends to zero exponentially in $LW$. In the spectator-first statement take the inequalities before the limit, or along sequences realizing the stated fixed-size costs to $o(W)$. One copy suffices.

Numerically $1.4341<s_{\min}<1.4342$, $1.5448<s_{\max}<1.5449$, whereas $1.5481<c-1<1.5482$. In particular the rank suggested by the square marginal's trace squared divided by its second trace lies strictly **above** the window at leading order. For the marginal at fixed pins the first trace is the squared open integral and the second is the integral obtained by the join of SM (3). Changing the finitely many vertex prescriptions in either costs $O(\beta)$ in log per $B$ at fixed coupling by SC §1, after the full joins. Their respective coefficients are $c,1+c$. This comparison gives no lower bound on the ranks needed to capture the second trace itself.

For example, on log scale $W$ take a positive diagonal marginal with $e^{xW}$ entries of size $e^{(1+c-x)W/2}$ and $e^{yW}$ entries of size $e^{(c-y)W}$, rounding counts down, where $x=3/2<c-1<y=2$. Its first trace has coefficient $c$ from the second block. Its second trace has coefficient $1+c$ from the first. The first block has exponentially vanishing trace fraction. A fourth-norm-one test flat on that block saturates the first marginal Cauchy bound of SM (3) to relative error tending to zero. This refutes the attempted inference from those two moments alone. The example is a marginal control, with no assertion of a Wilson realization. The window is nonempty. This test by itself neither improves the heat power nor proves a positive exponential.

# UC79. An unmasked current and a bounded price for its average

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof for the infinite Wilson laws in [FD79](fold79.md), on the magnetic estimates cited below. No framework premise or independent review.

Write $\lambda=\sqrt\beta$, $T=\log(2\lambda)$ and
$$
                   L_*=\lambda^{17/18}/T^A
$$
with $A$ a sufficiently large fixed constant. Let $m$ be dyadic, large, $m\le L_*$. Each of the following estimates is uniform over the stationary laws. The first-order limit uses earlier working estimates. The moment argument uses only the Gibbs rule and the Markov and reflection input of FD79.

## 1. Recover the full smooth coefficient

Use [RT70 §1](rate70.md) in a spatial cell of side $4m$, centered coordinates, lower-corner dyadic paths $G_x$ taking the axes in order $1,2,3$ at each bit. Take a smooth nonnegative nonzero $b$ supported in $(-1/16,1/16)^3$. Set
$$
 f_{12}(x)=m^{-1} b(x/m),\qquad f^*_{12}(x)=m^{-1} b(x/m-e_1/2),
 \qquad w(x)=(d_s^*f^*)_1(x)
$$
with other face components zero and $d_s^*$ the spatial curl adjoint. Use **all** first-direction links with this weight. For unit quaternions the scaled magnetic reading and velocity are
$$
 M=\sum_x f_{12}(x)\lambda\operatorname{Ad}_{G_x}\operatorname{Im}U_{12}(x),
 \quad B=\Phi(M),\quad \Phi(z)=\sin(|z|)/|z|,\quad
 H_x=m w(x)\operatorname{Ad}_{G_x^{-1}}\nabla\Phi(M).
$$
Use $\Phi(0)=1$. Take left gradients on the unit three-sphere, identifying tangent vectors by left multiplication of a link by the exponential of an imaginary quaternion. For forward and reversed incoming log step gradients $u_A,u_C$ at row zero including the half spatial score, put
$$
 O=H\cdot(u_A-u_C)/\lambda .
$$
The same letter with a time subscript denotes a translate. This is $\sqrt m$ times the normalization of RT70 for the modified weight. It is odd in time. We have $|m w|\le C/m$, $|\Delta_i(m w)|\le C/m^2$ for first spatial differences and $\sum|H_x|^2\le C m$ deterministically.

For each fixed positive multiple $a$ of four, as $m,\lambda\to\infty$ in the stated range,
$$
 E_\eta O_0 B_{am}\ \longrightarrow\
 -k(a)e^{-v}\int_{-1}^1 u e^{-u c(a)}\,du/2
 \ \ge c_0 a^{-9},                                                  \tag{1}
$$
where $dp=d^3p/(2\pi)^3$, $v=c(0)$, and
$$
 c(a)=\int (p_1^2+p_2^2)|\widehat b(p)|^2 e^{-a|p|}\frac{dp}{2|p|},
 \qquad k(a)=\int p_2^2|\widehat b(p)|^2\cos(p_1/2)e^{-a|p|}\,dp .
$$

Here are details on the input to this limit, especially the changes of law and mask. Use the reflected time-last grid of [MP69 §1](packet69.md) at fixed enlargement $F\gg a+1$. Each marked spatial cell descends after a common prefix at its time, and at $-1$ a final reversed time edge follows the descent at zero. Scalar products within a cell are unchanged. In these paths set $U(q)=\langle q,\lambda\operatorname{Ad}_G\operatorname{Im}U_{\rm face}\rangle$. Besides the magnetic sources, insert
$$
          q_{01}(x,t)=m w(x)(1_{t=0}+1_{t=-1})
$$
in a fixed color. Left variation of the two temporal plaquettes gives exactly this sum in the odd difference with the conventions of RT70. Only the two magnetic readings enter the phase $Y=\exp(iU(f_Y))$ with fixed bounded coefficients. The required estimates for $P=d_{\rm c}d_{\rm c}^*\Delta^{-1}$ are
$$
 \left|E_\eta Y U(q)-i\langle Pq,f_Y\rangle E_\eta Y\right|
                         \le C/F^2+o_F(1).                          \tag{2}
$$
They include the whole factor $m$.

* For $\lambda^{79/100}\le m\le L_*$ use [PS71 (2)](phase71.md) with [GX71 §§1–2](gibbs71.md). In PS71 the source being inserted is used via its maximum $C/m$, first norm $C m^2$, support in a fixed number of planes, and the resulting bound $C_F T/m$ on the two first differences of the cut Green convolution. The latter follows by summing the inverse third power over one three-plane. The annulus of [PC71 §4](plane71.md) uses just the first norm, with smooth differences falling on the cutoff. These bounds hold without the mask. The derivative in PS71 §1 still acts on the smooth tangential magnetic phase alone. The local action and cube errors in §§2–4 are weighted by those bounded Green differences. The Gibbs integrations, near-second rectangle bounds, signed annulus and phase inputs transfer by GX71 §2, including the reflected grid with the entire fixed collar at the join charged at the largest side.
* Below that range with $\lambda\le m^{151/100}$ use [PL70 §4](plane70.md) and [XC70 §4](cross70.md). Here $m^{5/4} T^{A_0}\le\lambda$ for any fixed $A_0$ eventually. XC70 explicitly transfers the full-box local error for weights $O(1/m)$ and the diffuse estimate of PL70, including a reflected outer tree. Thus the first bound of RT70 (4) applies to this $q$ by the same two Green and annulus bounds, absorbing logs in the power slack. In its second bound the differentiated source is magnetic. The direct and path errors use the supremum of the transported potential and the marked **spatial** seam count, unchanged. A reversed temporal edge on its own path is terminal, with zero bracket trace.
* For $\lambda\ge m^{151/100}$ use [MF70 §2](field70.md), with singleton radius comparable to $m^{3/4}$ and losses in $\log(2m)$ only. Its full-box calculation uses local weights at most $C_F\log(2m)/m$, and its annulus uses the smooth cutoff at first norm $O(m^2)$ of the original source. In the reflected grid the bounded collar adds $O_F(m^3)$ sites at side $O_F(m)$, preserving its estimate $\||w_{\rm local}|\sqrt{s}\|_2\lesssim m$ at local sides $s$. For the centered product derivatives the two suffixes across that collar have a bounded number of monotone pieces and the assigned full side as in MP69 §1. Within either marked spatial row, tangential neighbors still cancel the common prefix. The three magnetic derivative errors there, of orders up to logs $m^2/(\lambda m^{3/2}),m^2/\lambda^2,m/\lambda$, still vanish. This gives (2) also for arbitrarily slow divergence of $m$.

In each case use local adjunction with all incident action terms. No torus approximation to a chosen phase or differentiation of a small error in a characteristic function is needed. For $q=f_Y$ scale the phase by $t$ from 0 to 1 and integrate the resulting scalar differential equation as in [RE71 §1](rate71.md). Then insert the electric $q$. For unit colors $\xi,\zeta$ on the two magnetic rows and electric color $\xi$, the characteristic limit is $\exp(-v-(\xi\cdot\zeta)c(a))$. The electric pairing at zero cancels. At $am$ the difference of the two time kernels $e^{-(am\mp1)\omega}/(2\sinh\omega)$ gives $e^{-am\omega}$ with $2(\cosh\omega-1)=4\sum\sin^2(p_i/2)$. The spatial numerator has the two direction-two differences and the half-cell translation. Rescaling as in RT70 gives $(\xi\cdot\zeta)k(a)$, twice its masked value. Multiply (2) by $i$ and integrate independent unit colors to obtain (1), taking $F$ arbitrarily large. The lower follows from the ball near zero for $c(a)$ and the negative direction-two second derivative of the Poisson kernel on the two supports for $k(a)$, as in RT70 §2.

## 2. Triangular translations

No avoidance mask is needed. In increasing order of first spatial coordinate, each $H_x$ uses only earlier first-direction links and untouched links. Indeed the magnetic faces and all paths in $M$ lie strictly earlier than the support of $w$. Every first-direction link in the path to $x$ starts at a smaller first coordinate. Consequently
$$
                     X_x\mapsto\exp(tH_x/\lambda) X_x
$$
on the support, using all original field values, is invertible and preserves product Haar for **each** real $t$. One recovers the original entries in increasing order. The translations at opposite parameters need not be inverses.

Write $r_\pm(A)$ for the ratio of the forward step density evaluated after this change at $\pm t$ to its original value, including the spatial half score. Each $E_\eta r_\pm(A)r_\pm(C)=1$ by the finite Gibbs rule and the same change on both halves. By (708), given $X$ the two draws are independent and identically distributed. Hence $E_\eta r_+(A)r_-(C)\le1$ by Cauchy on the two conditional means. The second derivative of either half log weight is bounded in absolute value by $C\sum |H_x|^2$ along the indicated curves, by bounded incidence and $\lambda^2=\beta$. Taylor therefore gives
$$
          E_\eta e^{tO}\le e^{C m t^2},\qquad
          \|O\|_p\le C\sqrt{mp}\quad (p\ge2).                      \tag{3}
$$

Define $g(Y)$ to be the conditional mean given $Y=X_j$ of $-m^{-1}\sum_{l=1}^m O_{j+l}$. Then
$$
                         \|g(Y)\|_p\le C p \quad(p\ge2).            \tag{4}
$$
Indeed subtract the conditional mean given the central plane from each of the two half scores paired with $H/\lambda$. Each centered half is, up to sign, the conditional mean of $O$ given the corresponding closed half by (708). The forward terms are martingale differences in the time filtration (including intervening links), the backward terms reverse martingale differences. Their difference is $O$. For one such sum, the squared $p$-norm is at most $(p-1)$ times the sum of the squared $p$-norms. To see this add a difference $D$ to a previous sum $S$. Differentiate $\|S+tD\|_p^2$. The derivative at zero vanishes, and discarding the nonpositive term in the second derivative and applying Hölder gives at most $2(p-1)\|D\|_p^2$. At a zero norm this follows directly or by continuity. Sum, use (3), divide by $m$ and condition. Finite projections of $g$ obey (4) as well.

## 3. Retaining the signal at late times

For $t\ge2$, (708) and oddness give
$$
 Q(t)=-E_\eta O_0 O_t=\langle v_1,K^{t-2}v_1\rangle,\qquad
                   v_1=E_\eta(O_0\mid X_1).
$$
It is nonnegative, decreasing and log convex. Thus $Q(2am)\ge |E O_0 B_{am}|^2\ge c a^{-18}$ eventually for each fixed $a$. Also $Q(4m)\le C$. In the nonnegative variance of the sum of $4m$ even translates, the diagonal is at most $C m^2$ by (3), while at least $c m^2$ pairs have separation at most $4m$ and all off-diagonal terms have the same sign. Extrapolating the log secant from $4m,2am$ and using (708) at $Y$ gives, for every $j\ge2am$,
$$
 E_\eta O_0 g(Y)=m^{-1}\sum_{l=1}^m Q(j+l)
    \ \ge\ c a^{-18} e^{-c_a(j+m)/m},\qquad
 c_a=(C+18\log a)/(2a-4)\to0.                                    \tag{5}
$$
The constants $c,C$ are independent of $a$. The threshold in (1) can depend on $a$. This distinction matters when using (5) at fixed cutoff.

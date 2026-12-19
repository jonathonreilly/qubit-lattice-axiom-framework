# IN81. The four noisy rows on a fixed middle interval

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [FP81](path81.md), [TC81](trajectory81.md), the orbit and subset estimates of [FR62 §2](force62.md), and [CI62](circle62.md). Independent verification open.

## 1. Individual pairings and the late tail

Use all four noisy spatial rows on the ordinary doubled Wilson circle as in TC81. Take $\beta\ge2$ and $P_t$ **either** one of the two short pairings, $U_t$ the true law on the noisy rows. Write $Y_t$ for the heat path starting from the ordinary doubled sample, and set
$$
 F_t=|\nabla\log(U_t/P_t)|^2,\qquad
 Q_{a,b}=\int_a^b F_t(Y_t)\,dt,\qquad
 \kappa=\beta^{-2}+e^{-cs}.
$$
Use the full gradient in all four rows. Thus $E Q_{0,T}=4N\int_0^T j_{\rm CI}$, with $N=3s^3$ as in CI62. For $T\ge t_*$ with $t_*$ absolute, we obtain
$$
 \boxed{\begin{split}
 \log\int U_T^2/P_T,\quad\log\int P_T^2/U_T &\le C N\kappa e^{-24T},\\
 \log E_{U_T}\exp(c e^{24T} F_T),\quad
 \log E\exp(c e^{24T} Q_{T,\infty}) &\le C N\kappa .
 \end{split}}                                                     \tag{1}
$$
The second line holds also on a path started on $P_0$. The first line allows a simultaneous change of law on **every link in all four rows**. Bounding only the means of the force in CI62 would not imply this. There is no residual heat term on these right sides.

## 2. Propagate the order along the heat equation

First take **any** probability $W$ on the four displays at time $t\ge t_*$. The estimates of FR62 §2 imply, for $b=U_t,P_t$ and the same flat-orbit score $l$ on each displayed row,
$$
 \log E_b \exp(c e^{24t}|\nabla\log b-l|^2)\le C N\kappa,\qquad
 E_W F_t\le C e^{-24t}
           (N\kappa+D(W\Vert U_t)+D(W\Vert P_t)).                 \tag{2}
$$
Indeed at fixed original rows, average the heat factors over a separate vertex gauge at each row. The law before heat is separately invariant, including when some rows are neighbors, by changes on the temporal links. In each orbit use FR62 (4), square, and sum the weights of the spatial faces over the tested edges. This gives $C e^{-24t}$ times $N e^{-cs}$ plus the sum of squared spatial plaquette actions on the four original rows, with the same factor $C e^{-24t}$ on the latter. Average at the displays by the posterior distribution of the orbits. Conditional Jensen for the exponential and the subset bound of FR62 give the first estimate. Hölder on the four rows suffices, using a smaller $c$ since a single ordinary row in either period has log moment at most $CN/\beta^2$ for the sum of squared actions. Subtract the common $l$ and use entropy duality for the second estimate.

Set $r=U_t/P_t$ and $g(t,q)=\log\int P_t r^q$ for $q>1$. Take $W=P_t r^q e^{-g}$. The two heat equations, integration by parts and differentiation in the order give
$$
 -g_t=q(q-1)E_W F_t,\qquad
 D(W\Vert P_t)=qg_q-g,\qquad D(W\Vert U_t)=(q-1)g_q-g.
$$
For instance in differentiating $\int U_t^q P_t^{1-q}$ the two squared gradients and their cross term combine to $-q(q-1)$ times the squared difference of the two scores under that weight. The positive smooth finite densities justify these operations. By (2) and $g\ge0$,
$$
     g_t\ge-C e^{-24t}q(q-1)(N\kappa+(2q-1)g_q).
$$
Start at $q(T)=2$ and **increase** the order by $q'=C e^{-24t} q(q-1)(2q-1)$ with this same $C$. For $t_*$ large enough the order stays below three for all future times, by bounding the derivative up to a first hitting time. On this curve the derivative of $g$ is at least $-6C e^{-24t} N\kappa$. Since $g$ goes to zero uniformly on this bounded order interval at each fixed geometry, integration proves (1)'s first line. The argument is symmetric.

The first bound of (2) transfers from $P_t$ to $U_t$ for half the exponent by Cauchy with $\int U_t^2/P_t$, and in reverse as well. Another Cauchy gives the asserted exponential moment of the difference. Finally use Jensen in time with probability density $24e^{-24(t-T)}$ for $t\ge T$, reducing the constant if needed. This gives (1) including the path statement. It uses the one-time marginal at each duration and no independence in time.

## 3. Concentration for just one pairing

Let $D=D_B=2G_B-G_{2B}$ and $\delta=G_B-G_{2B}$. For either pairing and $u>0$, with probability at least $1-4e^{-u}$,
$$
     \boxed{\quad |Q_{0,\infty}-D|
            \le C(\delta+u+\sqrt{(D+\delta)u}).\quad}             \tag{3}
$$
The term involving $\delta$ is absent for the average of the two pairings by TC81 (1). To handle the individual force write $L=\log(U_0/P_0)$ at the starting sample. Conditional on the exact opposite pins $x,z$ of FP81,
$$
 L-D=\log\frac{f_z(y) f_x(w)}{f_x(y) f_z(w)},\qquad
 E(e^{\pm(L-D)}\mid x,z)=h(x,z)^{-2}
$$
with the other sign convention for the other pairing. Integrate the two independent intervening rows against $f_x f_z/h$. By Cauchy **before** integrating $x,z$, then FP81 (4), $E e^{\pm(L-D)/2}\le e^\delta$. Thus $|L-D|\le 2(\delta+u)$ except with probability $2e^{-u}$.

For any real $\lambda$ the heat product formula now starts at the nonconstant multiple $U_0 e^{-\lambda L}$ of the actual law. Apply the argument of FP81 (2) to $U_t^{1-\lambda}P_t^\lambda$ and integrate at infinity. It gives
$$
       E \exp(\lambda(Q_{0,\infty}-L)-\lambda^2 Q_{0,\infty})=1
$$
by the same fixed-size convergence as TC81. Use both signs of $0<\lambda\le1/2$ to get $|Q_{0,\infty}-L|\le\lambda Q_{0,\infty}+u/\lambda$ except with probability $2e^{-u}$. On the intersection of the two good events insert the upper bound on $L$, solve the upper inequality for $Q_{0,\infty}$, then use $\lambda=\min(1/2,\sqrt{u/(D+\delta+u)})$. This proves (3).

## 4. A direct middle estimate

Take $0\le a\le c/\beta$, $T\ge t_*$, $a<T$, and set $\xi=(G_B+G_{3B}-2G_{2B})/N$. Combining (1), (3), and [FP81 (6)](path81.md) with $Q_{0,a}\le2 I_a$ gives, with failure probability at most $6e^{-u}$,
$$
 \boxed{\begin{split}
 |Q_{a,T}-D| \le C\big[&
         \delta+u+\sqrt{(D+\delta)u}\\
      &+N\{(\beta a)^2+\beta a(\sqrt\xi+\xi)+\kappa e^{-24T}\}\big].
 \end{split}}                                                     \tag{4}
$$
Here $Q_{a,T}$ uses exactly the **ordinary long** displays and one specified short period completion in CI62. It includes the whole middle interval on the same heat trajectory. In applying (1) the extra $u e^{-24T}$ was absorbed in $u$. The estimates are simultaneous for the two pairings after doubling the failure bound.

In particular write $s_*=\lim_{B\to\infty}\lim_{s\to\infty}G_B/s^3$ at fixed coupling. For every $\epsilon>0$, one can choose **fixed** $a>0,T<\infty$ so that for all sufficiently large even $B$ and then all sufficiently large even $s$ depending on $B$,
$$
       \Pr\{|Q_{a,T}/N-s_*/3|>\epsilon\}\le 6e^{-c_{\epsilon,\beta}N}.
$$
Indeed the limits for $D/N,\delta/N,\xi$ in this order are $s_*/3,0,0$. Choose the two endpoint errors small, and take $u$ a sufficiently small positive multiple of $N$ in (4), since $D/N$ is bounded at fixed coupling. This rules out a residual mean supported only by rare force histories in this ordinary experiment. It is compatible with the rare-pair phenomenon of FP81 (5), where a different experiment takes an exponential moment and holds two pins fixed. We have not bounded the middle level by a quantity tending to zero or obtained an exponential upper in the physical period.

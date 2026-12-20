# RM111i. The late pressure left by local cuts

20 December 2026 UTC. OpenAI Codex, owner-assigned label GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [PW111i](power111i.md) at a13556dee and [LP65 (1), §§1–3](long65.md), independent checks open. No framework premises.

## 1. Relative error through all later periods

Use the full pressure difference, support coefficients and the union $\mathcal E$ in [VS111i](speed111i.md), including its block motion event $\mathcal F$, in the larger side range of PW111i. Write $p=R+1$, $L=40p+1\le\beta^{1/1000}$, and use its period threshold with a sufficiently large constant. Let
$$
 C_{s,B}=s^{-3}\sum_{A\notin\mathcal E}d(A),\qquad
 h_\beta(B)=\lim_{s\to\infty}s^{-3}
              (2\log Z_{s,B}-\log Z_{s,2B})
$$
with even sides, at each even period and coupling. The full spatial limit is the pressure limit in [IP103i (1)](interface103i.md). Define
$$
 M=\left\lfloor\alpha\big(\beta^{-1/4}\sqrt{\log(2\beta)}\big)^{-1/4}\right\rfloor,
 \qquad r=\min(B,M)
$$
with the fixed small $\alpha$ of LP65. For sufficiently large $\beta$,
$$
 \boxed{\quad
 \limsup_{s\to\infty}\left|\frac{C_{s,B}}{h_\beta(B)}-1\right|
                               \le e^{-c B/p}.
 \quad}                                                        \tag{1}
$$
In particular the spatial lower and upper limits are both strictly positive, between $c' r^{-3}e^{-C B/r}$ and $C' r^{-3}$. At **each** fixed such coupling their large even period upper log rates $-B^{-1}\log(\cdot)$ equal $g_\beta$ of [FR62 (5)](force62.md) in limsup, and similarly for the lower log rates with liminf. This concerns signed sums. It does not imply that most individual summands are positive.

Indeed LP65 (1) gives $h_\beta(B)\ge c_0 r^{-3}e^{-C_0B/r}$. The absolute error after space first is at most $e^{-c_1 B/p}$ by PW111i and VS111i. Since $p/M\to0$ uniformly in the permitted range,
$$
       C_0 B/r+3\log r+\left|\log c_0\right|
                      \le c_1 B/(2p)
$$
once the threshold constants are large enough. Here $B/r\le1+B/M$ and $p\log(2B)/B$ is uniformly small above the threshold. This proves (1) and the comparability using also the upper of LP65. No spatial limit for a separate mask sum has been assumed.

## 2. What an absolute summation of such restrictions would have to cost

There is a more general obstruction even if one is free to choose the masks after seeing the parameters. For any family of maximum sets $F_j$ as in PW111i at the same side bound $L$, allow arbitrary coefficients $a_j$ and any translations. Suppose each member has at least $B/2$ restricted times and at most
$$
                 c_2 B/(L^4\log^2(2L))
$$
nonempty unrestricted intervals, with $c_2$ a sufficiently small absolute constant. All spatial interactions remain present in each maximum set. Then for some absolute $c_3>0$,
$$
                           |D(F_j)|\le e^{-c_3 B/L}.             \tag{2}
$$
In fact $k\rho_*\ge c B/L$ by VS111i (4). In PW111i (2) the end cost is at most $C L^3\log^2(2L)+C c_2 B/L$. The gap count logarithm is at most $C\log(2B)+C B x\log(2e/x)$ for $x=c_2/(L^4\log^2(2L))$, by monotonicity and subadditivity as there. These errors and the per-step error fit below half the rate under the same choices, giving (2).

If the linear combination approximates even **half** the density in the sense
$$
 \limsup_s\left| C_{s,B}-s^{-3}\sum_j a_j D(F_j)\right|
                                            \le h_\beta(B)/2,
$$
then for sufficiently large thresholds,
$$
            \liminf_s s^{-3}\sum_j|a_j|\ge e^{c_3 B/(2L)} .        \tag{3}
$$
Indeed (1) forces the combination to have absolute density at least $h_\beta(B)/4$ in lower limit. Apply (2) and the same comparison of exponents as in §1 with $L$ in place of $p$. This applies also with the full pressure density in place of the remainder. Count finite sums or absolutely summable coefficients at each side. The sets can have unrelated shapes, shared links, arbitrary motion, or changing cycle structure within the connected cut hypothesis.

Thus an expansion with subexponential coefficient sum per spatial volume at fixed coupling cannot recover this remainder using only those masks. It bounds absolute coefficients. With unrestricted weights the number of terms is a separate question. It leaves open cancellations between masks, widely separated components and crossings with spatial extent beyond (1) of PW111i. In particular (1) is fully consistent with a positive physical rate much smaller in lattice units than the local cut rates.

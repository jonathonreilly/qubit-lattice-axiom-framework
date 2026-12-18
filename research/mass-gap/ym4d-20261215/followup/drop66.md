# HD66. A two-sided bound on the slope of the Wilson log heat

18 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Input f539aeafc. Working argument on the round 65 estimates. [Finite controls](drop66.py) and [output](DROP66.txt). Independent verification open.

Use [JT65](joint65.md)'s ordinary isotropic four-dimensional SU(2) Wilson tori at sufficiently large $\beta$ with every even spatial side $s\ge C\beta\log^5(2\beta)$. Let
$$
 G_p=\log\operatorname{Tr}(T/\|T\|)^p,\quad
 \epsilon=\beta^{-1/4}\sqrt{\log(2\beta)},\quad
 m=\lfloor\alpha\epsilon^{-1/4}\rfloor,\quad
 \Delta_p=(G_p-G_{p+2})/s^3 .
$$
For sufficiently small fixed absolute $\alpha>0$, all even $p\ge8$, and $r_0=\min(p,m)$,
$$
  \boxed{\qquad \frac{c}{p r_0^3}\,e^{-C p/r_0}
      \ \le\ \Delta_p\ \le\ \frac{C}{p r_0^3} .\qquad}              \tag{1}
$$
On $p,\beta\to\infty$ with $p^4\epsilon\to0$ we also have $p^4\Delta_p\to 2\pi^2/5$. The lower in (1) is on a **difference** at all later periods. A lower on $G_p$ alone could be paid entirely by an almost constant multiplicity. For the Gibbs weights of the transfer energies $E_a=-\log(\lambda_a/\|T\|)$, the mean energy per spatial site at $p$ is between $\Delta_p/2$ and $\Delta_{p-2}/2$ by convexity. Zero eigenvalues contribute zero at positive period.

## 1. A finite-volume subtraction

Work at period $u=2B$ with $B>2r$ and $p=B-2r$. Use the two three-row observations
$$
 A=(X_{-r},X_0,X_r),\qquad D=(X_{B-r},X_B,X_{B+r}).
$$
All rows are complete. Then
$$
       I(A;D\mid X_0)\le 2(G_p-G_u).                               \tag{2}
$$
Indeed write $R=T/\|T\|$. Bound the two $R^p$ crossings in the joint density by the geometric mean of their diagonals, by kernel positivity as quadratic forms. This leaves two identical reference weights, one per triple, each consisting of its two $R^r$ transitions times $\sqrt{R^p(x_-,x_-)\,R^p(x_+,x_+)}$ at its two ends. Their individual integrals are at most $e^{G_p}$ by contraction of $R^{2r}$. Normalizing and comparing with the resulting product gives $I(A;D)\le 2G_p-G_u$. Subtract $I(X_0;D)\ge I(X_0;X_B)\ge G_u$ by the opposite-row square root in [PA66 §3](pair66.md). This proves (2).

For any list of real row functions $0\le f_i\le1$, $1\le i\le n$, write
$$
 O_i=f_i(X_r)-f_i(X_{-r}),\quad
 P_i=E(O_i\mid X_0,O_{<i}),\quad L_i=O_i-P_i .
$$
Each $P_i$ can be chosen **odd** by antisymmetrizing in its prefix, by reflection about 0. Use the identical function at every translated triple. By the conditional chain rule, Pinsker for $O_i\in[-1,1]$ and Cauchy with $E L_i^2\le1$,
$$
   2I(A;D\mid X_0)\ \ge\
   \sum_i E|E(L_i\mid X_0,O_{<i},D)|^2
             \ \ge\ n\, c(B)^2,\quad
      c(t)=-n^{-1}\sum_i E(L_i\,\tau_t L_i).                       \tag{3}
$$
In the last inequality pair with $\tau_B L_i$, measurable on $D$. By the skew insertion of [DE64 §3](detect64.md), now using $2r$ steps, $c(t)$ is nonnegative and log convex for $2r\le t\le u-2r$. The insertion kernel integrates the middle row with the odd multiplier against both $T^r$ transitions, so transposition negates it. This also works for bounded measurable multipliers and touching windows. In particular $c(2r)\le1$.

## 2. Pay for the central row only at short range

Use [LP65 §§2–3](long65.md)'s radial row marks $f_i$ on all tiles at $1\le m\omega_i\le2$, so $n\asymp s^3/m^3$. The inputs from (4)–(5) there and [JT65 §2](joint65.md) are as follows, for any sufficiently small fixed tolerance $\eta>0$. At $u\ge Hm$ for fixed sufficiently large $H$ and sufficiently small $\alpha$,
$$
 D(\mathcal L((f_i(X_0))_i)\Vert\textstyle\bigotimes_i\nu_i)
       \le \eta n,\quad
 b(2m)-2b(4m)+b(6m)\ge c_*>0,\quad
 b(t)=n^{-1}\sum_i E[f_i(X_0)f_i(X_t)].                             \tag{4}
$$
Here $\nu_i$ are the single-time Gaussian reference radial laws. The second assertion follows by marginal divergence subadditivity, Pinsker and the uniformly positive second difference in LP65 (5). The lower $c_*$ is absolute for all sufficiently small tolerances.

Set $r=K m$ with a fixed large integer $K$. With $\mathcal F_\pm=(f_i(X_{\pm r}))_i$, compare the law of $(X_0,\mathcal F_-,\mathcal F_+)$ to the product of the true middle law and two independent copies of $\bigotimes_i\nu_i$. Its divergence is at most
$$
           2\eta n+I(X_{-r};X_r)+I(X_0;X_{-r},X_r).
$$
This is the product chain rule and data processing. For $u\ge 8r$ the first information is at most $2G_{2r}$ by LP65 (3), and the second at most $3G_{2r}$ by the identity in PA66 §3 with $k=r$. Hence, by observing the odd differences and using Pinsker successively against reference differences with mean zero,
$$
            \sum_i E P_i^2\le 4\eta n+10G_{2r}.                     \tag{5}
$$
In particular the cost of the **entire** central row can be made arbitrarily small per mode. Indeed [TP65 (1)](pressure65.md) with JT65 gives $G_{2r}/n\le C(K^{-3}+K m^4\epsilon)$. First choose the tolerance and $K$, then $H\ge 8K+16$, then decrease $\alpha$. All are independent of the subsequent period and side.

At $t_*=2r+2m$, before subtracting $P_i$ the negative correlation in (3) is
$$
       b(2m)-2b(2r+2m)+b(4r+2m)\ge c_*.
$$
In the transfer sum each term is a nonnegative coefficient times $(1-(\lambda_a/\lambda_b)^{2r})^2$, where the coefficient is its weight in $b(2m)$. This increases with $r$ from the value at $m$, for either ordering of the positive eigenvalues. Terms involving zero eigenvalues vanish at these interior times. The two predictor replacements cost at most $2(n^{-1}\sum E P_i^2)^{1/2}$ by Cauchy and projection. Thus $c(t_*)\ge c_*/2$. Log convexity from $2r$ now gives
$$
         c(B)\ge (c_*/2)^{(B-2r)/(2m)} .
$$
The subtraction was made **before** the long extrapolation. An additive small error at $B$ would not suffice.

## 3. All later periods

Given $p\ge Hm$, take $B=p+2r$, $u=2B$ above. By (2)–(3),
$$
       (G_p-G_{2p+4r})/s^3\ \ge\ c m^{-3} e^{-Cp/m}.
$$
The drops of the decreasing convex log heat are nonincreasing, so at most $(p+4r)/2$ times the first drop can occur on the left. This proves the long lower. The upper at $p$ follows by comparison with the mean drop on the preceding half interval (round to even indices), using $G_l/s^3\le C\min(l,m)^{-3}$ from LP65 and JT65.

For $8\le p\le Hm$ compare $G_p-G_{2p}$ directly by TP65 (1). On an octant ball of radius $1/p$ the difference of the logarithms in that integral is $\log(1+e^{-p\omega})\ge c$. The error is at most $C p\epsilon$, absorbed by $c p^{-3}$ after decreasing $\alpha$ again. Convexity gives the lower in (1) also on this bounded multiple of the window, with adjusted constants. Finally on the stated growing window take the secants from $p$ to even integers close to $(1\pm h)p$, $0<h<1/2$ fixed. The difference quotient $(G_p-G_{p+2})/2$ lies between the two positive secant losses per step. Apply TP65 (2) and send $h$ to zero, yielding twice $3\pi^2/15$ for the coefficient.

**Limit of the argument.** The upper at $p\gg m$ still allows a power tail. In particular the logarithmic derivative of the partition function is controlled at every size in this range, but no positive lower bound on the exponential rate follows. This argument uses the original thermal field throughout and gives no continuum identification.

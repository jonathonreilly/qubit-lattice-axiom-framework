# IH168i. The full heat bound at the two-turn exponent

22 December 2026 UTC. OpenAI Codex. Working proof on [TM168i (1)](triangle168i.md), [AT168i (1)](angular168i.md), [PS167i (1),(3)](projection167i.md) and the transfer conventions there. Use both frames of [DC167i](corner167i.md), probability Haar, full Wilson SU(2) projection and $b=\log(1+\beta)$. This proof does not assume the heat power or the existence of any scaled limit from the previous rounds.

## 1. Result

Define $a$ by a zero in $(0.8187022,0.8187023)$ of
$$
   L(x)=5\,2^x-4-2\,2^{x/2}-\frac{4\,2^{x/2}}{3x},
       \qquad p=1-a,\qquad 0.1812977<p<0.1812978 .                    \tag{1}
$$
Indeed the endpoint signs are negative and positive respectively. One rational check uses $\log 2=2\sum_{j\ge0}3^{-2j-1}/(2j+1)$, the first 24 terms with the remaining geometric upper, then the exponential through degree 20 with error at most $3/21!$ on $[0,1]$. The derivative of $5\,2^x-2\,2^{x/2}$ is positive there and $2^{x/2}/x$ decreases. In both frames for every finite $\beta>0$ and every spectator pair of periods at least four,
$$
 0\le A_h(n)\le C b n^{-p}\qquad(n\ge4).                              \tag{2}
$$
Here $A_h(n)$ is the log norm of the one-step transfer at circumference $n$ divided by spectator area $B$, less $nf_h$. In particular $n^{2\log_2 3-3} A_h(n)\to0$ at fixed coupling. The one-turn power allowed by AT (4) is excluded on the Wilson integrals.

## 2. A common argument with a delayed start

Use $K=1$, $b'=b$ for (2). We also prove a version at a start $K\ge1$, with $b'\ge b$, assuming
$$
 \sum_{k=4}^{\lfloor 16K\rfloor} A_h(k)\le C b',\qquad
 Q_h(m)\le C b'\quad(m\ge4,\ hm\le16K) .                                \tag{3}
$$
For $K=1$ this is immediate by PS §1 and DC §1. At a delayed start also suppose $A_h(n)\le C b'/K$ for $n\ge K$. All constants below may depend on those in (3) and this last estimate.

For $y=hm/K\ge1$ one first has $Q_h(m)\le Cb'y$. Indeed PS (3) bounds $P_h(u,v)$ by $Cb'[1+(u+v)/K]$ for bounded aspect ratios, by the bounded sum up to $16K$ and monotonicity above. Use DC (2)–(3) with a nearest midpoint split, whose two children have physical lengths at most $0.8hm$ for $hm>16K$. Their weights sum to one. The extra cost is $O(b'y)$, so induction gives the linear estimate. For $K=1$ one can instead use DC §4.

We prove, by induction on the discrete physical lengths $\sqrt2 hm$ in the two frames, for $z=\sqrt2 hm/K\ge1$ and $m\ge4$,
$$
 H_h(m):=3m A_h(2m)
       \le D b'\,[z^a-\tfrac12 z^d],\qquad d=3/4 .                   \tag{4}
$$
Here $D$ is a sufficiently large constant. All bounded $z$ are covered by the initial hypotheses since $2m\ge K$ and the right bracket is at least $z^a/2$.

## 3. Approximate only the last circumference

At a large target $z$, choose $r$ integral with $z^{1/4}\le z/2^r<2z^{1/4}$, and put $m'=2^r\lfloor m/2^r\rfloor$. Then $m'\le m$, $m/m'=1+O(z^{-1/4})$. Start in frame $h$ at side $m'/2^r$, at least four for large $z$. Turn $N=2r+1$ times. The penultimate node has side $m'$ in frame $h$, the last one side $jm'$ in the other frame. Write $y_i$ for each Euclidean side divided by $K$, so $y_0\asymp z^{1/4}$ and $y_N=z m'/m$. Write $Q_i$ for the adjacent trace cost and $P_i$ for the log cost of its squared norm. PS (1), AT (1), monotonicity and TM (1) give
$$
 \begin{aligned}
 H_h(m)&\le(m/m')(Q_N+Cb),\\
 5Q_{i+2}&\le 4Q_i+2Q_{i+1}+2P_i+Cb,\qquad 0\le i\le N-2 .
 \end{aligned}                                                       \tag{5}
$$
For $P_i$ at side $w$ in frame $h_i$, PS (3) costs at most $2\sum_{k=4}^w A_{h_i}(2k)+Cb$. The largest argument for induction in (4) has length $\sqrt2 h_i w/K=y_{i+1}<z$. Thus
$$
  P_i\le D b'\,[c(a)y_i^a-\tfrac12 c(d)y_i^d+C],
             \qquad c(x)=\frac{2\,2^{x/2}}{3x}.                     \tag{6}
$$
Indeed sum $(\sqrt2 h_i k/K)^x/k$ at arguments at least one, using $\sum_{k\le w} k^{x-1}=w^x/x+O(1)$ for either power. The omitted terms of this scaled sum are $O(1)$ for both signs. The actual contribution at smaller arguments is bounded by (3). The argument never rounds a diagonal square up to a nonlattice square.

## 4. Solve the forced recursion

Let
$$
      b_x=\frac{2c(x)}{5\,2^x-4-2\,2^{x/2}} .
$$
Then $b_a=1$, $b_d>1$, with both denominators positive. In (5)–(6) subtract the particular solution
$$
      D b'\,[y_i^a-\tfrac12 b_d y_i^d]
$$
from $Q_i$. The resulting sequence $E_i$ obeys $5E_{i+2}\le4E_i+2E_{i+1}+CD b'$. Its first two values are bounded above by $CDb' y_0$ by the preliminary linear bound. Adding a sufficiently large constant times $D b'$ to every $E_i$ removes the additive term, since $4+2>5$. Thus $E_N\le C D b' y_0 (y_N/y_0)^{1/2}$ by induction, since $5\sqrt2>4+2\cdot2^{1/4}$. The last expression is $O(D b'z^{5/8})$.

Multiplying by $m/m'$ in (5), we obtain
$$
 \frac{H_h(m)}{D b'}\le z^a-\tfrac12 b_d z^d+
                        O(z^{5/8}+z^{a-1/4}).
$$
Both error powers are below $d$. The strict saving $b_d-1$ absorbs them above a fixed threshold independent of $D\ge1$, closing (4). The initial bound on $D$ is chosen after this threshold. For odd periods use monotonicity, and at a delayed start use the plateau for arguments within a bounded factor of $K$. We have proved (2) and, on (3) with the stated plateau,
$$
                A_h(n)\le C b' K^{p-1} n^{-p}\quad(n\ge\max(4,K)).     \tag{7}
$$

## 5. Physical tests

* On the ordinary periodic spatial cube of even side $s\ge4$, at even $t\ge4$, the full log trace of $(T_s^{\rm cube}/\|T_s^{\rm cube}\|)^t$ divided by $s^3$ is at most $Cb\min(s,t)^{-p}$. For $s\ge t\ge8$ use the four-tile pairing of [DP167i §3](power167i.md) with rectangles $s/2,t/2$ and sum (2) in PS (3). For $t>s$ decrease $t$ to $s$ and for minimum length below eight use the bounded-size heat per site. On (3) the same proof gives the delayed bound with $b'K^{p-1}$ replacing $b$ when $\min(s,t)\ge K$, since lengths below the start in the rectangle sum cost $O(b')$.
* After space first write $a_\beta(n)=\lim A_1(n)$ with both spectator lengths tending to infinity. This identity follows from $A_1(n)=n[\pi(n,\infty,s_1,s_2)-\pi(\infty,\infty,s_1,s_2)]$ with $\pi$ the ordinary log partition per site, taking successive limits by positive transfer as in [HP162i §4](powers162i.md). On the additional short-period inputs in [HS167i §2](uniform167i.md), (3) and the plateau hold with $M=\lfloor\beta^{1/2-e}\rfloor$, $0<e<1/12$, $K=M^3$, $b'=b\log(2K)$ at large $\beta$ and spectators at least $M$. In detail $A_1(n)\le C_e b n^{-3}$ through $M$, then $C_e b/K$ by monotonicity, with $A_{\sqrt2}\le2A_1$. This gives the sum in (3) and $P=O_e(b)$ at bounded aspect up to $32K$ by PS (3). Midpoint splitting in DC down to bounded sizes costs $O_e(b)$ at each of $O(\log(2K))$ levels for $Q$.
* With the same additional inputs, including the spatial-first $O_e(n^{-3})$ through $M$ in HP §5, for every $\eta>0$ and $n\ge4$,
$$
 a_\beta(n)\le C_\eta[n^{-3}+(1+\beta)^{-3(1-p)/2+\eta}n^{-p}],
 \qquad \sup_{\beta>0}a_\beta(n)\le C n^{-p}.                         \tag{8}
$$
Use $3e(1-p)<\eta$ to absorb both logarithms in (7) and $b/K\le b K^{p-1} n^{-p}$ on $[M,K]$. For bounded $\beta$ use (2).
* By [FR62 (1),(7)](force62.md), the true mean $J_{s,n}$ on the noise interval $[0,\alpha n]$ at fixed $\alpha>0$ satisfies $\limsup_s J_{s,n}\le 2a_\beta(n)/(3\alpha n)$ at even periods. Thus the previous power $n^{-1-p_{\rm old}}$, $p_{\rm old}<0.14852033$ in DP167i, has zero coefficient uniformly in $\beta$ on the short-period inputs. At each fixed coupling (2) suffices. The full density estimate still permits $n^{-3}$ and therefore does not prove the physical exponential, construction or uniqueness.

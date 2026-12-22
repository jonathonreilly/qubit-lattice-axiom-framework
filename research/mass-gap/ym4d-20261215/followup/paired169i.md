# PA169i. A common heat coefficient in Euclidean side units

22 December 2026 UTC. OpenAI Codex. Working proof on [TC169i (1)](third169i.md) and [PS167i §§1–3](projection167i.md). Use the frame and bulk conventions of those notes. We use the scalar argument of [RN169i §3](renewal169i.md) with a different measure. We do not use RN's endpoint conclusion.

## 1. Statement

Let $a$ solve $5a(1-2^{-a/2})=1$ and $p=1-a$. The left side increases for positive $a$. [Rational enclosures](checks169i/third.py) give
$$
                0.1861947<p<0.1861948 .
$$
In both Wilson frames, for two spectator lengths at least four and every $\beta>0$,
$$
 \boxed{\begin{aligned}
 0&\le A_h(n)\le C b n^{-p}\quad(n\ge4),\qquad b=\log(1+\beta),\\
 \lim_{m\to\infty}(hm)^{-a}m A_h(2m)&=\Gamma\in[0,Cb] .
 \end{aligned}}                                                       \tag{1}
$$
The bound is uniform in the spectators. Convergence is asserted for the specified orders of limits only. The same $\Gamma$ works for $h=1,\sqrt2$ at fixed coupling and fixed spectator lengths. There is also a common coefficient with the spectators taken to infinity first, possibly different. In ordinary step units the diagonal coefficient for $m^p A_h(2m)$ is $2^{a/2}$ times the axial one. Both coefficients of [RN (1)](renewal169i.md) at its smaller exponent are zero. No positivity of the new coefficient is inferred.

The full log heat per spatial site after space first is $a_\beta(n)=A_1(n)$ in that order. The finite periodic spatial cube, delayed start, integrated force and additional short-period conclusions of [IH168i (7)–(8) and §5](heat168i.md) all hold with the present exponent under the respective hypotheses there. In particular the finite bound is $Cb\min(n,s)^{-p}$ at even period and side at least four. With the extra short-period estimates the spatial-first upper is $C_\eta[n^{-3}+(1+\beta)^{-3a/2+\eta}n^{-p}]$ for any $\eta>0$. A massless $n^{-3}$ law passes these tests.

## 2. Round in one frame and unwind in both

Set $K=1$, $b'=b$ for (1), or admit $K\ge1$, $b'\ge b$ on IH (3) and the plateau $A_h(n)\le C b'/K$ for $n\ge\max(K,4)$. For $z>0$ use
$$
 F_h(z)=\frac{K}{h}A_h(2\max(4,\lceil K\rceil,\lfloor Kz/h\rfloor)).
$$
These functions are decreasing and between zero and $Cb'$. At side $m$ in frame $h$, PS (3), TC and IH §2 give
$$
 P_i\le 2\int_0^{hm/K}F_h(u)\,du+Cb',\qquad
 L_i\le Q_i\le Cb'(1+hm/K).
$$
Indeed each interval of width $h/K$ above the initial range pays one summand $A_h(2k)$ by monotonicity. All omitted early summands cost $O(b')$ by IH (3). The factor in $F_h$ is the reciprocal of this width.

For large $z$ let $r=\lfloor(\log_2 z)/2\rfloor$ and take the last side $m'=2^r\lfloor Kz/(h2^r)\rfloor$ in frame $h$ at index $i$. Each backwards pair of turns halves the integer side in the same frame. The $2r$ backwards turns exist and end at side at least four. The frames $h_j$ at $i-j$ alternate from $h$ and the Euclidean lengths there are $hm'2^{-j/2}$. Using TC (1) first for $H_i$ and then for $L$ gives
$$
 \begin{aligned}
 10zF_h(z)&\le 10H_i+O(b'\sqrt z)\\
 &\le \sum_{j=0}^{2r} P_{i-j}+6 L_{i-2r}+O(b'(\sqrt z+r))\\
 &\le 2\sum_{j\ge0}\int_0^{z2^{-j/2}} F_{h_j}(u)\,du+O(b'\sqrt z).
 \end{aligned}                                                       \tag{2}
$$
Only $A_h$ is shortened. In the first step the loss of fewer than $2^r$ steps costs $O(b'2^r/K)$ by the plateau. The initial $L$ costs at most $Cb'(1+z2^{-r})$. Extend only the nonnegative integrals.

## 3. The sum and the difference

Write $G_h(t)=e^{pt}F_h(e^t)$. Let $\mu_j$ be the image under $v\mapsto-\log v$ of
$$
              \tfrac15 v^{-p}{\bf1}_{0<v\le2^{-j/2}}\,dv .
$$
Their sum $\mu$ has mass $1/[5a(1-2^{-a/2})]=1$. It is a rate $a$ exponential plus an independent geometric variable on $0,1,\ldots$ with successive mass ratio $2^{-a/2}$ times $(\log 2)/2$. Define $E_h=G_h-\sum_{j\ge0}\mu_j*G_{h_j}$ with convolution toward smaller arguments. By (2), $(E_h)_+$ is integrable with integral at most $Cb'$ since $a>1/2$ at the upper end and $G_h(t)\le Cb'e^{pt}$ at the lower end.

Put $S=G_1+G_{\sqrt2}$. Then $S-\mu*S=\sum_h E_h$. Exactly as in RN (5), integrating the latter to $T$ gives the nonnegative average of $\int_{T-u}^T S$ under $\mu(du)$. This proves $\sum_h\|E_h\|_1\le Cb'$ and $0\le S\le Cb'$ by using $u\ge1$ and monotonicity of $e^{-pt}S$. The convergence proof following RN (5) applies to $S$. The mean of $\mu$ is finite, and the same gamma component of shape $j$ in $\mu^{*j}$ makes fixed translates converge in first-norm distance. Thus $S$ has a limit.

For the difference put $\rho=\sum_j(-1)^j\mu_j$. Its total variation is strictly less than one since $\mu_0$ and $\mu_1$ overlap on a set of positive measure. In fact their densities coincide there. The difference $G_1-G_{\sqrt2}$ equals its convolution with $\rho$ plus $E_1-E_{\sqrt2}$. Take a fixed forward interval mean of length $\delta>0$. The error mean is bounded and tends to zero at infinity by integrability. Iterating the equation $k$ times and taking the limsup bounds the absolute mean difference at infinity by $Cb'\|\rho\|_{\rm TV}^k$. Let $k$ tend to infinity. Hence each $G_h$ has local means tending to half the limit of $S$. The monotone squeeze of RN §3 with factors $e^{\pm p\delta}$ gives that same limit pointwise.

At $z=hm/K$ this yields $H_i\le C b'(hm/K)^a$ above the start and (1) at $K=1$. The plateau and monotonicity cover the initial and odd periods. Spatial-first limits pass directly in (2) with its auxiliaries eliminated, using the fixed-period limits and spectator argument in RN §3 and geometric domination of the integrals. The cube, delayed and force conclusions follow by the summations in IH §5, which only require $0<p<1$ and the delayed bound $Cb'K^{p-1}n^{-p}$ above $K$.

## 4. What equality would cost

Take $K=1$ at fixed $\beta$. Write $x=hm$, $g=2^{a/2}$. With the same limit order as in (1), using pointwise subsequential limits of auxiliary costs if needed, we have
$$
 \lim_{m\to\infty}\frac{P_i}{x^a}
  =\lim_{m\to\infty}\frac{\bar P_i}{x^a}=\frac{2\Gamma}{a},\qquad
 \lim_{\substack{m=d2^l\\l\to\infty}}\frac{6L_i}{x^a}
                  =(10-2/a)\Gamma\qquad(d\ge4\ \text{fixed integer}). \tag{3}
$$
Indeed PS (3) gives the limsup upper $2\Gamma/a$ for $P_i/x^a$ and an upper $Cb$ at all sizes. On $m=d2^l$ apply the second line of (2) with $r=l$, no rounding and error $O(b(1+l))$ in place of $O(b'(\sqrt z+r))$. The initial $L$ is bounded above at $d$. The resulting sum of limsup uppers is $(2\Gamma/a)\sum_{j\ge0} g^{-j}=10\Gamma$ by geometric domination. The lower from TC forces equality for the first $P_i$ and then for $6L_i$ by the same sum starting at $j=1$. This argument also applies if $\Gamma=0$.

To reach every integer $m$, choose a side $m_+\ge m$ from a finite union of such rays with $m_+/m\le1+\epsilon$ for all large $m$. For instance round up on a dyadic mesh with mantissas from $D$ through $2D$ for integer $D>1/\epsilon$. The shortening proof of PS (3) stopped at $m$ gives
$$
                 P(m_+,m_+)\le P(m,m)+2\sum_{k=m}^{m_+}A_h(2k).
$$
Indeed shorten one side by one at a time, exchanging axes after each step. The error divided by $x^a$ is at most $Cb(\epsilon+1/m)$ by (1). Send $\epsilon$ to zero. The integrated cost $\bar P$ of [OP169i (2)](opposite169i.md) differs by at most $C\beta$ as in RN §4. For spatial-first auxiliary subsequences the costs at each fixed size are bounded by the same transfer estimates and TC (1) from below for $L$, so a common subsequence suffices.

Thus [RN (8)](renewal169i.md) and OP (2) give at **all** integer sizes in the limit
$$
 \begin{aligned}
 2\Gamma&\le\liminf x^{-a}\Delta_m\le\limsup x^{-a}\Delta_m\le 2g\Gamma/a,\\
 (4-2g)\Gamma/a&\le\liminf x^{-a}J_m
                        \le\limsup x^{-a}J_m\le(4/a-2)\Gamma .
 \end{aligned}                                                       \tag{4}
$$
OP gives $J_m\ge2c_\beta$ independently of the coefficient. A positive $\Gamma$ would also force the scaled difference $x^{-a}(\Delta_m-\Delta_{2m}/4)$ to have liminf at least $(2-g^3/(2a))\Gamma>0$. These estimates leave the late exponential, a nontrivial matched construction and the vacuum unresolved.

# EX125i. The best error for detecting a cyclic exchange of interiors

21 December 2026 UTC. Working proof on [MI125i §1](insert125i.md)'s Wilson limits using [RP125i (3),(5)](project125i.md). This is a comparison of the **actual single-row probabilities**, without a thermal denominator. It does not couple the raw paths of [MT56](menu56.md). Independent review open.

## 1. An absolute residual test

At fixed coupling let $p_b$ be the conditional density on the cube of volume $V=L^3$ given its full spatial exterior $b$, of law $\mu$. Use independent copies of this row. At each $k\ge2$ compare the following two probabilities against $d\mu^k\,dx^k$:
$$
      P=\prod_{i=1}^k p_{b_i}(x_i),\qquad
      Q=\prod_{i=1}^k p_{b_{i+1}}(x_i),\qquad b_{k+1}=b_1 .
$$
Thus one hypothesis assigns every interior to its original exterior and the other rotates the assignments by one. Write $Z_k(t)=\int P^{1-t}Q^t$ and $M_k=\int\min(P,Q)$. With equal prior probabilities the least possible error is $M_k/2$ by taking the larger density at each observation.

We obtain
$$
 \boxed{\displaystyle
 \frac{-\log M_k}{(k-1)V}\longrightarrow s_* ,\qquad
 \frac{-\log Z_k(t)}{(k-1)V}\longrightarrow s_*
       \quad\left(\frac{k-1}{2k}\le t\le\frac{k+1}{2k}\right).}    \tag{1}
$$
Both statements hold uniformly over integers $k\ge2$, and also conditional on the **first exterior** of almost every single infinite field, drawing all other exteriors independently. For two copies this computes the entire interval $[1/4,3/4]$. In particular the negative log of the optimal error per base tends to the absolute pressure residual. Small error at positive rate would exclude the required pressure decay.

## 2. An exterior pair, with one member fixed

Write $f_b=\sqrt{p_b}$, $\rho=E_b |f_b\rangle\langle f_b|$, and
$$
  A(b,c)=\langle f_b,f_c\rangle,\qquad m(b,c)=\int\min(p_b,p_c).
$$
As an operator on $L^2(\mu)$, $A=C^*C$ for $C(x,b)=f_b(x)$, so $\|A\|=\|\rho\|$. Put $R=\|\rho\|$, $u_b=E_c A(b,c)$, $v_b=E_c A(b,c)^2=\langle f_b,\rho f_b\rangle$. Then
$$
 E_b u_b\le R,\qquad
 E_b v_b=\operatorname{Tr}\rho^2,\qquad
 E_b v_b^{-1/2}\le\operatorname{Tr}\sqrt{\rho}.                     \tag{2}
$$
For the last bound expand in the spectral measure of $\rho$ at $f_b$ and use Jensen for the inverse square root. The average weight of any eigenvector is its eigenvalue and the weight at zero vanishes almost surely. The last trace is finite by TS73 (4).

By RP125i, $-\log R/V\to s_*$, $-\log\operatorname{Tr}\rho^2/V\to s_*$ and $2\log\operatorname{Tr}\sqrt{\rho}/V\to s_*$. Thus both $u_b,v_b$ have negative log rate $s_*$ almost surely as $L$ increases, by Markov and summability in (2) and $v_b\le u_b$. Since $m\le A$ and $A^2\le m(2-m)$ by Cauchy on the smaller and larger densities,
$$
       u_b\ge E_c m(b,c)\ge v_b/2 .
$$
In fact $E_c A(b,c)^p$ and $E_c m(b,c)^p$ have the same negative log rate for **every fixed $p\ge1$**. For $A$ interpolate orders one and two. Above two use
$E_c A^p\ge v_b^{p-1}/u_b^{p-2}$ by Hölder. Use $m\ge A^2/2$ for the other lower. The same argument works with both exteriors averaged, using the first two estimates in (2). In particular
$$
       w_b=E_c m(b,c)^2\ \ge\ v_b^3/(4u_b^2)
$$
has negative log rate $s_*$ both ways.

## 3. The minimum and a spanning path

The kernel $m$ is itself a Gram kernel of unit vectors $g_b(x,h)=1_{0<h<p_b(x)}$ with measure $dx\,dh$. Write $\sigma=E_b|g_b\rangle\langle g_b|$. First keep $b_1$ fixed. Pointwise the minimum of products dominates the product of minima. Integrating the $x_i$ gives
$$
    M_k\ge E_{b_2,\ldots,b_k}\prod_{i=1}^k m(b_i,b_{i+1})
       =\langle g_{b_1},\sigma^{k-1}g_{b_1}\rangle
       \ge w_{b_1}^{k-1} .                                        \tag{3}
$$
The last step is scalar Jensen on the spectral measure, including $k=2$. With no fixed exterior the lower is at least $(E_b w_b)^{k-1}$.

For the upper, at $t_0=(k-1)/(2k)$ each integrated factor is at most $A(b_i,b_{i+1})^{1-1/k}$ by log convexity between zero and one half. The same holds at $1-t_0$ by exchange. Their product bound is the geometric mean over the $k$ paths obtained by deleting one of the cycle edges. This includes the two parallel edges when $k=2$. With all exteriors averaged, each path integral is
$\langle1,A^{k-1}1\rangle\le R^{k-1}$. Hölder, then log convexity in $t$, give
$$
             M_k\le Z_k(t)\le R^{k-1}
                       \qquad(t_0\le t\le 1-t_0).                 \tag{4}
$$
For fixed $b_1$ each path splits there into two arms of lengths $l,r\ge0$ summing to $k-1$. Its integral is $(A^l1)(b_1)(A^r1)(b_1)$. For every $\epsilon>0$, the chance that **any** integer $l\ge1$ violates
$(A^l1)(b_1)\le e^{\epsilon Vl}R^l$
is at most $\sum_{l\ge1}e^{-\epsilon Vl}$ by the same path integral bound. Sum also over $L$ and use countably many $\epsilon\downarrow0$. This proves the conditional upper uniformly, even for growing $k$. Combining with (3) proves (1).

## 4. Check the exponents

For fixed $k$ let $H=\log(P/Q)$. Under $P$, for $\epsilon>0$,
$$
  \limsup_L V^{-1}\log P\{H\le(2ks_*-\epsilon)V\}
                   \le -t_0\epsilon .
$$
Use $Z_k(t_0)$ and Markov. Under the normalized square root $\sqrt{PQ}/Z_k(1/2)$ the analogous upper exponent for $|H|>\epsilon V$ is $-\epsilon/(2k)$ by the two endpoint moments in (1). Both assertions allow the same initial conditioning.

In [CT125i](contrast125i.md) take $d=N$, so $s_*=\log2$ for that finite comparison sequence. With probability tending to one under $P$ all $k$ fixed labels are distinct and each $x_i=b_i$. Then $H=2k\log N$. Thus the threshold under $P$ is attained. This event alone contributes $(1-o(1))N^{-2kt}$ to $Z_k(t)$. For $t<t_0$ its negative log rate divided by $(k-1)V$ is strictly smaller than $\log2$. Reversing the cycle gives the other endpoint. Extending the interval of (1) needs additional structure.

This test still allows $s_*>0$. Forcing a subexponential lower on the actual minimum in (3) for $k=2$ would rule this out. Computing the rate in terms of $s_*$ does not supply such a lower, and a zero rate would still leave the physical exponential bound open.

# AX158i. Extending the Wilson heat estimate to every spatial size

22 December 2026 UTC. OpenAI Codex. Working consequence of [CW158i (1)](cubic158i.md) and positive transfer. This goes beyond the bounded aspects of the chart. It compares to [FP150i (1)–(4)](pressure150i.md) and the spatial-first estimate [IP103i (1)–(2)](interface103i.md). No interface or limiting pressure expansion is assumed.

## 1. Bounds

Use [WS158i](spectrum158i.md) notation, $J=\log\beta$, $S_\beta=\tfrac32 J+\log J$, and
$$
 g_s(t)=\log Z_s(t),\quad
 I(t)=\int_{[-\pi,\pi]^3}-\log(1-e^{-t\omega(k)})\,\frac{d^3 k}{(2\pi)^3},
 \quad \omega(k)=2\operatorname{arsinh}\sqrt{\sum_i\sin^2(k_i/2)}.
$$
For each fixed $\epsilon,d>0$ and large $\beta$, uniformly in all integers $4\le t\le s$, $\beta\ge t^{4+\epsilon}$,
$$
      g_s(t)= S_\beta+6s^3 I(t)
                    +O_{\epsilon,d}\big(1+\log(s/t)+(s/t)^3 J^{-d}\big).        \tag{1}
$$
For $4\le B\le s/3$, $\beta\ge B^{4+\epsilon}$, $n=B\lfloor s/B\rfloor$, $v=2n-B$,
$$
 \log A=g_s(B)+g_s(v)-2g_s(n)
       =6s^3 I(B)+O_{\epsilon,d}\big(1+\log(s/B)+(s/B)^3 J^{-d}\big).           \tag{2}
$$
In particular $B^3\log A/s^3\to\pi^2/15$ whenever $B,s/B\to\infty$ in this range, without a spatial order of limits. Also $B^3[2g_s(B)-g_s(2B)-S_\beta]/s^3\to\pi^2/8$ there. For the second assertion use (1) with a smaller $\epsilon$ for $2B$, and the radial computation of [BR158i §1](ratios158i.md) for the integral. For every $\delta>0$,
$$
 0\le\log G\le C_\delta(1+s^3\beta^{-3/4+\delta}),\qquad
 p_\infty=3\log c_\beta-3\int\omega(k)\frac{d^3 k}{(2\pi)^3}
                    +O_\delta(\beta^{-1+\delta}) .                  \tag{3}
$$
Here $G$ has the periods in BR with $4\mid s$, $s\ge8$, and $p_\infty$ is the full infinite-size pressure per site. The estimates at growing periods concern a short-time window. In particular (3) still permits a spatial volume cost up to coupling-dependent factors.

## 2. Extrapolation from a finite set of lengths

Write $p$ for $\log P$ divided by four-volume. With the other lengths fixed, for any integer $l\ge M\ge4$,
$$
            2p(2M)-p(M)\le p(l)\le p(M).                             \tag{4}
$$
Indeed the $\ell^l$ norm of the positive transfer eigenvalue sequence decreases to the top eigenvalue. Compare the top to the ratio of the traces at $2M$ and $M$ as in WS §2. This holds in every direction for the ordinary Wilson torus. If $p$ differs from a common number by at most $e$ for the $2^k$ choices of $M$ or $2M$ in $k$ axes, it differs by at most $3^k e$ on **all** lengths $\ge M$ in these axes. To see this fix one axis at its new length while all remaining choices are still finite. Use (4) and the triangle inequality, then repeat. No assumption on a mixed pressure derivative enters. Monotonicity in each side and the elementary lower $p\ge-12\beta$ also give the joint limit at infinity and permit any of these new lengths to tend to infinity.

## 3. The free determinant with three long directions

Let the three spatial lengths $x_i$ be in $[M,2M]$, $t\le2M$ and $V=t\prod x_i$. Uniformly,
$$
       \log D= V\left(\int\omega(k)\frac{d^3k}{(2\pi)^3}
                                       -2 I(t)/t\right)+2\log M+O(1).          \tag{5}
$$
Average the full log determinant with three spatial twists $\theta_i$ uniform on $[-\pi,\pi]$ and time untwisted. This replaces the spatial sums by the exact integrals times spatial volume. The product over the $t$ frequencies is $e^{t\omega}(1-e^{-t\omega})^2$, giving the bulk expression. The integrable singularity at spatial zero is harmless.

Compare to the primed untwisted product. When the zero index is removed from both, introducing a spatial twist costs $O(1)$ in log, even if $M/t$ is large. Indeed in the one-axis argument of CT §3 each nonzero transverse tuple contributes at most $C/(\cosh(c|k_\perp|)-1)$, since the twisted length is at least half every other length. The transverse zero tuple costs a constant by the bounded second derivative after deletion. The restored eigenvalue has log $-2\log M+\log|\theta|^2+O(1)$ by the sine bounds. Its averaged log gives (5). The same statement with $t\in[M,2M]$ has $2I(t)/t=O(M^{-4})$, using $\omega(k)\ge c|k|$ on this cube.

## 4. Pressure at large sides and the two subtractions

Let $b_\beta=3\log c_\beta-3\int\omega(k)d^3k/(2\pi)^3$. If $\beta\ge(2M)^{4+\epsilon'}$ and $4\le t\le M$ with $M/t\le J^{d'}$ for some fixed $\epsilon',d'>0$, CW and (5) at the eight spatial corners give
$$
 p(t,x_1,x_2,x_3)=b_\beta+6I(t)/t+O(J/(tM^3)).
$$
The volume powers, the deleted eigenvalue and the absolute coupling normalization cost at most $O(J)$ in total. Equation (4) extends this to every $x_i\ge M$. At the sixteen four-dimensional corners the same calculation gives $b_\beta+O(J/M^4)$, so **every** pressure with all lengths at least $M$ has that estimate. In particular $\log\lambda_0/s^3=b_\beta+O(J/M^4)$ for the actual spatial side $s\ge M$. Thus
$$
 \left|g_s(t)-6s^3I(t)\right|\le C s^3J/M^3,\qquad
                    g_s(M)\le C s^3J/M^3.                            \tag{6}
$$
The second assertion only needs the four-dimensional corners. For (3) choose $M=\lfloor\beta^{1/(4+\epsilon'')}\rfloor$ with $\epsilon''>\epsilon'>0$ both sufficiently small depending on $\delta$. This gives the pressure bound. For $s\ge2M$ use $\log G\le4g_s(h)\le4g_s(M)$ where $h=s/2$. Indeed transfer along the second axis gives $P(h,3s)\le P(h,s)^3$, then use the top term for $P(s,s)$. For $s<2M$ use CW and the BR §2 subtraction, uniformly bounded also for bounded $s$ with $h\ge4$ by the finite sums. Nonnegativity is as in [145 §1](sources145.md).

For (1) take $M=\lceil t J^{d+2}\rceil$, with $\epsilon'<\epsilon$. For large $\beta$ the size restriction on $2M$ holds. At $s\ge M$, (6) gives the asserted error including $S_\beta$ itself. For $t\le s<M$ apply CW and WS (2) directly. Comparing (5) at spatial size $s$ with the direct time product yields
$$
 2F_s(t)=2s^3 I(t)+2\log(t/s)+t\big(\sum_{p\ne0}\omega_s(p)
                 -s^3\int\omega(k)d^3 k/(2\pi)^3\big)+O(1).
$$
The parenthesis is $O(1/s)$ by taking $t=s$ in this identity and using $F_s(s)+s^3 I(s)=O(1)$. This proves (1).

Finally take the same $M$ with $t=B$. For $s\ge2M$ use (6) and $0\le g_s(v)\le g_s(n)\le g_s(M)$ to prove (2). For $s<2M$, use BR (1) with the CW improvement, the last displayed identity and the bounded sums at $n,v\ge2s/3$. This proves the asserted uniformity on all spatial sides. At $\beta$ growing only logarithmically with $m$, the choice $M=B J^{d+2}$ for $B$ of order $m\log L$ violates the finite-corner hypothesis. Positivity alone has not paid for those corners.

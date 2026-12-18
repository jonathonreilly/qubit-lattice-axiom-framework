# CU66. The exact pin has a uniform long-period lower bound

18 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 9efd58f5b. Working argument on [PN65](pin65.md), [LP65](long65.md) and [JT65](joint65.md). [Finite controls](current66.py) and [output](CURRENT66.txt). Independent check open.

On the actual isotropic Wilson tori of JT65 (1), $\beta$ sufficiently large, even $B=2d\ge B_0$, time circle $u=2B$, set
$$
 \epsilon=\beta^{-1/4}\sqrt{\log(2\beta)},\quad
 M=\lfloor\alpha\epsilon^{-1/4}\rfloor,\quad r=\min(B,M),
 \quad L=\lceil\beta^{1/4}\sqrt{\log(2\beta)}\rceil .
$$
For sufficiently small fixed absolute $\alpha$, with absolute positive constants,
$$
 \boxed{\qquad
       c r^{-4}e^{-CB/r}
           \ \le\ J_{\rm tile}\ \le\ \frac{j_{s,B}(0)}{2\beta}
           \ \le\ C\min\{r^{-4},(B r^3)^{-1/2}\}.
       \qquad}                                                     \tag{1}
$$
In particular the lower prefactor beyond the PN65 window is now of order $M^{-4}$ in these units, replacing the uncontrolled $c_\beta$ in LP65 (2). Use the disjoint spatial tiles of side $L$ there, and define
$$
 J_{\rm tile}=\frac1{\beta N}
    \sum_{\rm tiles}\sum_{e\ {\rm internal}}
      E|E(u_{A,e}-u_{C,e}\mid X_{\rm tile},Y,Z)|^2,\qquad N=3s^3.
$$
Use [PA66](pair66.md)'s rows $X,Y,Z$ at $0,d,B$ and its adjacent steps. Here $X_{\rm tile}$ contains only that tile's internal spatial links. The full starting row gives $j(0)/(2\beta)$ by FL64 (3). The last upper is LP65 (1) with JT65. The lower uses many bounded-coefficient tests of the actual score, with no inverse convolution at long times.

## 1. An odd current in each spatial mode

For large $B$ take $m=\min(M,\lfloor B/H\rfloor)$ with a sufficiently large fixed integer $H$. The proof uses $m\ge m_0$ for an absolute $m_0$, possible by taking $B_0$ and the coupling threshold large. On all tiles keep every real transverse mode of [TP65 §2](pressure65.md) with $1\le m\omega_i\le2$. Their number is $n\asymp s^3/m^3$, counting a three-vector as one. As there, write $q_{t,i}$ for the transverse coefficient in the exponential tree chart of the spatial row at $t$. Put
$$
       f(z)=e^{-|z|^2},\quad f_i(t)=f(q_{t,i}/\sqrt m),\quad
       h_{t,i}=\nabla f(q_{t,i}/\sqrt m).
$$
This gradient is in the three-vector argument, with no $1/\sqrt m$ prefactor.

At time $t$ rotate the tangent components of $(u_A-u_C)/\sqrt\beta$ into the tree frame at their tails using the spatial row there. Apply the spatial mode projection and denote the resulting three-vectors by $V_{t,i}$. Use
$$
                          O_i(t)= h_{t,i}\cdot V_{t,i}.
$$
These are true odd one-step marks, with both adjacent steps, and are gauge invariant. The tree rotation acts on tangent components, with no differentiation of the tree. A gauge change rotates both vectors by the same root action. The tree, coefficient and projections use just the internal links of the starting tile. Logarithm cut sets are Haar null and can be defined invariantly there. The two spatial forces cancel. All marks are bounded at each finite size.

Let $R_t$ be the root rotation from time $t+1$ to $t$ on a tile and $D_{t,i}=R_t q_{t+1,i}-q_{t,i}$. In the next displays $\langle\cdot\rangle$ means true expectation averaged over modes, and over a uniform time origin if needed. By stationarity the latter is free. The raw score comparison gives
$$
    \left\langle
     | V_{t,i}-(D_{t,i}+R_{t-1}^{*}D_{t-1,i}) |^2
     \right\rangle
                  \le C m^3 L^2/\beta\le C m^3\epsilon.             \tag{2}
$$
Indeed the forward mixed face $F_t$ of PN65 §2 projects to $-D_t$ because the gradient term drops out. The negative of the sum of the forward and transported previous linear faces approximates the score difference. The previous face is inverted before differentiation, which gives the plus between increments. The squared error per internal link before mode projection is $O(L^2/\beta)$ by TP65 (7)–(8), the incoming frame estimate of PN65 §2 and JT65. Summing over the orthonormal modes and dividing by $n$ gives (2). This is a mean-square statement **before** conditioning on any display.

## 2. Tail estimate for all increments

On the comparison law of PN65 at fixed root transports, all the $D_{t,i}$ together are centered Gaussian with covariance at most identity. They are orthogonal projections of linear mixed faces in the quadratic action. For the complete face matrix $A_0$ its covariance is the projection $A_0(A_0^*A_0)^{-1}A_0^*$, since the rooted quadratic form is positive definite. No independence in time is assumed.

For any threshold $a\ge0$ and small absolute $\lambda>0$,
$$
  \left\langle |D_{t,i}|^2 1_{|D_{t,i}|>a}\right\rangle
              \le C(m^3\epsilon+e^{-c a^2}).                      \tag{3}
$$
To check this, in the exponential moment of the sum over $nu$ indices bound each factor by $1+\exp(2\lambda|D|^2-\lambda a^2)$. In the product expansion each subset of size $l$ costs at most $(1-4\lambda)^{-3l/2}e^{-l\lambda a^2}$ by Gaussian diagonalization. Thus the log moment costs at most $Cnu e^{-\lambda a^2}$, uniformly in the transports. The full divergence from PN65 (2) with JT65 is at most $Cs^3u\epsilon$. Apply entropy duality and divide by $\lambda nu$. This proves (3), including the unrestricted second moment. Paying this divergence on just one row of a long circle would fail.

## 3. A short time average recovers a radial difference

Use $\bar O_i(t,l)=l^{-1}\sum_{j=0}^{l-1}O_i(t+j)$, for $\lfloor m/4\rfloor\le l\le2m$. Then
$$
 \left\langle\left|\bar O_i(t,l)-
      \frac{2\sqrt m}{l}\{f_i(t+l)-f_i(t)\}\right|^2\right\rangle
       \le C\left(m^3\epsilon+\frac{\log^3(2m)}{m^2}\right).         \tag{4}
$$
First replace the current by (2), paying $C m^3\epsilon$ by Jensen and the bounded gradient. Each interior increment now occurs with the sum of the two gradients expressed in its starting frame. For $v=q_{t,i}/\sqrt m$, $v'=R_t q_{t+1,i}/\sqrt m$, the trapezoid estimate gives
$$
 \left|(\nabla f(v)+\nabla f(v'))\cdot D_{t,i}
            -2\sqrt m(f(v')-f(v))\right|
       \le C\min(|D_{t,i}|^3/m,|D_{t,i}|).
$$
This uses bounded third and first derivatives. Rotation equivariance makes the endpoint value $f_i(t+1)$. At the two ends of the sum remove the extra incoming term and add the missing terminal gradient term, costing $C/l^2$ in mean square by (3) at zero. For the remaining errors apply Jensen with the first bound below $a=C_0\sqrt{\log(2m)}$ and the second above it, using (3) with $C_0$ large. This proves (4) without transferring an unbounded sixth moment by relative entropy.

## 4. Extrapolate only an exact Wilson correlation

Write
$$
           A(t)=-n^{-1}\sum_i E O_i(0) O_i(t).
$$
This is symmetric, nonnegative and log convex on $[2,u-2]$ in integer times by the skew two-step trace of [DE64 §3](detect64.md). In particular it decreases to the midpoint. The negative correlation of two length-$l$ averages at lag $t$ equals the average of $A(t+j-k)$ over $0\le j,k<l$.

For $l=2m,t=4m$, the right-hand approximants in (4) have negative correlation at least $c_*/m$ after averaging over modes, by [HD66 (4)](drop66.md), the short packet estimate of LP65. Their root mean squares are at most $1/\sqrt m$. Since $m^4\epsilon\le\alpha^4$, choose $H$ large, $\alpha$ small and $m_0$ large so Cauchy with (4) leaves at least half this lower. The contributing times lie between $2m+1$ and $6m-1$, short of the midpoint. Therefore $A(2m)\ge c/m$. To bound $A(m)$ above, take $l=\lfloor m/4\rfloor$ and $t=\lfloor m/2\rfloor$. The contributing times lie in $[2,m]$, while (4) bounds the squared norm of the average by $C/m$. Hence $A(m)\le C/m$. Log convexity on this **same** circle gives
$$
          A(t)\ge (c/m)e^{-Ct/m},\qquad 2m\le t\le B.              \tag{5}
$$
The approximation error was not carried to long time.

Take the average of length $m$ starting at $d+1$, wholly in PA66's segment $\mathcal D$ since $d+m+1\le B$. Its negative correlation with $O_i(0)$ averaged over modes is at least $(c/m)e^{-CB/m}$ by (5). Its averaged second moment is at most $C/m$ by (4). In the correlation project $O_i(0)$ onto $\mathcal D$ and the internal starting row of its own tile. Conditional on $Y,Z$, the segment interior is independent of the starting row and adjacent steps, so this projection only uses $Y,Z,X_{\rm tile}$. Cauchy yields
$$
  n^{-1}\sum_i E|E(O_i(0)\mid Y,Z,X_{\rm tile(i)})|^2
                   \ge (c/m)e^{-CB/m}.
$$
Within each tile the conditioning is identical for all its modes. The bounded $h_{0,i}$ and orthonormality bound the sum on the left before dividing by $n$ by $C N J_{\rm tile}$. Thus $J_{\rm tile}\ge c m^{-4}e^{-CB/m}$. Since $c_H r\le m\le r$, this proves (1).

**Further upper and scope.** By [OR66 (1)](ordered66.md), $J_{\rm tile}\le C L^3\delta(1+\log_+(1/\delta))^3$, $\delta=\mathcal I/N$. For each relative edge position, order one such edge per complete tile last, with all other links before them. Each prefix through that edge contains its full starting tile. Sum the orders over the at most $3L^3$ positions. This loses a power of the tile size but is uniform in spatial volume and period. The lower in (1) rules out even an upper $o(\beta M^{-4})$ for $j(0)$ at any fixed multiple of $M$. It does not rule out an exponential with a longer decay length. The matching scale, a positive lower on the rate and independent verification remain open.

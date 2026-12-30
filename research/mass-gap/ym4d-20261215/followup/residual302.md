# RS302. A signed cycle for the residual Wilson heat

30 December 2026 UTC. Working argument on [TH302 §2](tensor302.md) and [CY302 §2](cycle302.md). [Exact finite checks](residual302.py). Same lineage. No independent verification.

## 1. A common scale for both parts

Use the ordinary four-dimensional isotropic pure SU(2) Wilson transfer $T$ of TH302, finite periodic spatial side $s\ge4$, $0<\beta<\infty$, probability Haar, both spatial halves and integrated time links. Let $R=T/\|T\|$, $\rho$ its largest centered eigenratio and $Z_j=\operatorname{Tr} R^j$. Fix even $B\ge2$, $M=kB$ for integer $k\ge3$, $A=R^B$, $z=Z_B\le H$. In addition to the exact independent period-$B$ pins and pinned kernels we now use the **exact short-circle integral** $I_B=\operatorname{Tr}T^B$. Put $p(x)^2=T^B(x,x)/I_B$, $\mu(dx)=p(x)^2\,dx$.

Take $0<\delta\le1/10$, $0<\eta<1$ and any integer $d\ge0$. Define
$$
 c=1-\delta/k,\qquad C=4\left(1+\frac{k}{\delta(2d+1)^2}\right),
 \quad r_0=\left\lceil\frac{4CH(k^{1/3}+2)}{\eta\delta}\right\rceil,
 \quad n=\left\lceil\frac{16H}{\eta\delta^2}\right\rceil .
$$
Train the [TH302 generalized eigenproblem](tensor302.md) at degree $d$ on $r_0$ iid pins from $\mu$. Write $L$ for its top generalized value and $b_i$ for the ratios to that top in decreasing order. Use
$$
 \bar L=L/c,\qquad D=T^B/\bar L,\qquad
 f(x)=x(1-x^3),\qquad F(x)=x^k-f(x)^k .
$$
On $k$ fresh independent groups of $n$ independent $\mu$ pins form the $n$ by $n$ matrices between successive groups, closing to group one. For a row $x$ and column $y$ use
$$
 (J_j)_{xy}=
 \frac{T^B(x,y)/\bar L-T^{4B}(x,y)/\bar L^4}{n p(x)p(y)} .
$$
Entries can be negative. With probability at least $1-\eta$,
$$
 \boxed{\begin{gathered}
 Y=\sum_i F(c b_i)+\operatorname{Tr}(J_1\cdots J_k),\\
 (1-5\delta)Z_M\le Y\le (1+\delta)Z_M,\qquad
 |b_1^k-\rho^M|\le\delta .
 \end{gathered}}                                                     \tag{1}
$$
The two terms use the **same** inflated divisor. No true vacuum information is used in the evaluation.

At fixed confidence and tolerance the independent pin count for $d=\lceil k^{1/6}\rceil$ is $O(kH)$, and the maximum width is $\max(4,2d+2)B$. At $d=0$ it is $O(k^{4/3}H)$ at width $4B$. The sufficient counts for the direct CY302 product at these widths have orders $k^{5/3}H$ and $k^2 H$ respectively. That product does not require $I_B$. The number of distinct pinned integrals here is $O(r_0^2(d+1)+kn^2)$, with the training matrix of order $r_0(d+1)$. These statements exclude the cost of exact integration, sampling, arithmetic precision and the training solve.

## 2. Controlling the random scale and the first trace

Let $a_i$ denote the eigenvalues of $A$ and $\theta_i$ its Ritz levels on the training span. Thus $L=\|T\|^B\theta_0$ and $b_i=\theta_i/\theta_0$. For positive $a_i$ use the errors $e_i=\|S\phi_i/a_i-\phi_i\|^2$ of TH302 §2, with $S=(z/r_0)\sum v_xv_x^*$ on the training pins and $v_x=T^{B/2}(\cdot,x)/\sqrt{T^B(x,x)}$. That proof, retaining its degree factor $C$ and allowing $F_{\rm filter}=1$ at $d=0$, gives
$$
 E e_i=(z/a_i-1)/r_0,\qquad
 n_\theta(ct)\ge n_a(t)-C\sum_{a_i\ge t} e_i\qquad (0<t\le1).        \tag{2}
$$
Here $n$ with a subscript counts levels at least its argument. The same dimension estimate holds on either of the first two initial subspaces.

On $[0,1]$ the increasing function $F(x)=x^k[1-(1-x^3)^k]$ satisfies
$$
 F(x)/x\le k^{1/3}x^k,\qquad F(cx)\ge c^{k+3}F(x).
$$
Use $1-(1-x^3)^k\le\min(1,kx^3)$ and concavity of $u\mapsto1-(1-u)^k$ at $u=x^3$. Hence
$$
 E\left[e_0+\delta\,1_{\{a_1^k>\delta\}}e_1+
           Z_M^{-1}\sum_i F(a_i)e_i\right]
 \le (2+k^{1/3})H/r_0 .
$$
With failure probability at most $\eta/4$ the bracket is strictly below $\delta/C$. At $t=1$ the dimension loss is below one, so $\theta_0\ge c$. If $a_1^k>\delta$, use $e_0+e_1<1/C$ on the first two directions at $t=a_1$ to obtain $\theta_1\ge ca_1$. Since $\theta_i\le a_i$ and $c^k\ge1-\delta$ this gives the last estimate in (1), as in TH302.

On this event $D=uA$ with $u=c/\theta_0\in[c,1]$. In particular $0\le D\le I$ and $(1-\delta)Z_M\le\operatorname{Tr}D^k\le Z_M$. Integrate (2) against $dF(uct)$ over $0<t\le1$. This is a deterministic inequality for each training outcome even though $u$ depends on it. The left integral is at most $\sum F(u\theta_i)=\sum F(c b_i)$. Thus
$$
 0\le\operatorname{Tr} F(D)-\sum_i F(c b_i)
 \le(1-c^{k+3})\operatorname{Tr}F(D)+C\sum_i F(a_i)e_i
 \le3\delta Z_M .                                                     \tag{3}
$$
The first inequality uses monotonicity and min-max. In the last, $k\ge3$.

## 3. A tensor estimate for every shared set

Condition on any successful training sample. Write $z'=\operatorname{Tr}D=uz$, so $D(x,x)=z'p(x)^2$. Let $g_h$ be the kernel of $f(D)^h$ in the $\mu$ representation, obtained by dividing its Haar kernel by $p(x)p(y)$. Let $Q_h$ have kernel $g_h(x,y)^2$, the **entrywise** square. We claim for $h\ge1$ integral and real $a\ge1$
$$
 \boxed{\qquad
      \operatorname{Tr} Q_h^a
       \le (z')^a\operatorname{Tr} f(D)^{(2h-1)a} .
       \qquad}                                                       \tag{4}
$$
Use a real orthonormal eigenbasis at positive eigenvalues $x_i$ of $D$ in the original space, and write $v_i(y)$ for the coordinates of the same unit column $v_y$ as above. Thus $E_\mu v_iv_j=\delta_{ij}x_i/z'$. Define a map $N$ from the twofold coordinate tensor product to $L^2(\mu)$ by
$$
 N e_{ij}(y)=\frac{\sqrt{z'}\,v_i(y)v_j(y)}{(x_i x_j)^{1/4}} .
$$
It is a contraction. Indeed in the squared norm of its adjoint on any input $w$ use $(x_ix_j)^{-1/2}\le(x_i^{-1}+x_j^{-1})/2$. For the first term, Bessel on the orthonormal functions $\sqrt{z'/x_i}\,v_i$ bounds the sum in $i$ by $\|wv_j\|^2$. Summing in $j$ gives $\|w\|^2$. The other term interchanges the indices. This balanced power matters. A one-sided division does not give both marginal bounds in the next calculation.

Expanding $g_h$ in coordinates gives $z'\sum_i v_i(y)v_i(y') f(x_i)^h/x_i$. Squaring yields
$$
 Q_h=z'N\,\operatorname{diag}_{ij}(m_i m_j)\,N^*,
 \qquad m_i=f(x_i)^h/\sqrt{x_i}\le f(x_i)^{h-1/2}.
$$
For a contraction the trace of the $a$th power of this compression is bounded by the trace with the power taken inside, including the scalar $(z')^a$. Indeed apply scalar Jensen in an eigenbasis of the compression, assigning missing mass to zero. With $w_i=f(x_i)^{(h-1/2)a}$ this gives
$$
 \frac{\operatorname{Tr}Q_h^a}{(z')^a}
 \le z' E_\mu\left(\sum_i w_i |v_i|^2/\sqrt{x_i}\right)^2
 \le z' E_\mu\sum_i w_i^2 |v_i|^2/x_i=\sum_i w_i^2 .
$$
This proves (4). One can first restrict both indices to a finite list. The positive rank-one sums increase in operator order and have bounded trace by the case $a=1$. The limit has the stated kernel by absolute convergence of the expansion using $\sum_i|v_i|^2=1$ and $f(x_i)^h/x_i\le1$. This also gives the trace by integrating the diagonal.

## 4. Integrating the signed cycles

Write $U=\operatorname{Tr}(J_1\cdots J_k)$ and $Z_f=\operatorname{Tr}f(D)^k$. The conditional mean of $U$ is $Z_f$ by gluing. Two independent choices of one index per group share $l$ positions with binomial law $(k,1/n)$. With none shared the weights are independent. With $l\ge1$, integrate unshared rows on each circle. The remaining gaps $h_1,\ldots,h_l\ge1$ sum to $k$ and occur in exactly the same order in both copies. Their squared product integrates to $\operatorname{Tr}(Q_{h_1}\cdots Q_{h_l})$, including $l=1$. Schatten Hölder with exponents $a_j=(2k-l)/(2h_j-1)$ and (4) bound this trace by
$$
   (z')^l\operatorname{Tr} f(D)^{2k-l}
       \le (z')^l v^{k-l} Z_f,\qquad
       v=\max_{[0,1]} f=(3/4)4^{-1/3}<1/2 .
$$
The group order is used here. A pointwise bound on signed products before integrating the free arcs would lose the power $v^{k-l}$. Consequently
$$
 \operatorname{Var}(U\mid\mathrm{training})
 \le Z_f[(v+z'/n)^k-v^k]\le 4(H/n) Z_M .                              \tag{5}
$$
Indeed $v+H/n\le3/4$ and $k(3/4)^{k-1}\le4$. Chebyshev gives $|U-Z_f|\le\delta Z_M$ with conditional failure at most $\eta/4$ since $Z_M\ge1$. Combine with (3), the common bound on $\operatorname{Tr}D^k$, and the training failure. This proves (1).

## 5. Discrimination and decision

Choose $k\sim\log m$ and even $B$ nearest $A_0m/k$ so $M/m\to A_0>0$. At $\beta\asymp\log m$ and even $s\ge2M$, [SH170i §4](heat170i.md) permits $\log H=C's^3\log(1+\beta)B^{-p}$, $p>0.215$. The widths above are $o(M)$ but $H$ can still be enormous. The immediate spectral cap $Z_M\le H$ is inadequate. Indeed even the residual can carry a large fraction. In the control of TH302 §3 with $K$ equal excited levels $a=K^{-1/k}$ in $A$, $Z_M=2$. If $ka^3\to0$, their contribution to $\operatorname{Tr}f(A)^k$ is $(1-a^3)^k\to1$ while their contribution to $\operatorname{Tr}F(A)$ vanishes. This tests why the signed product must be retained.

At $s=2M$, $0<\delta<1/50$, an upper $Y\le (1-5\delta)10/9$ on probability **greater** than $\eta$ would supply the [OR263](orbit263.md) ordinary seed for its larger-cube conclusion. Alternatively $1-b_1^k\ge c_*>\delta$ with that probability at each side implies $\rho^M\le1-c_*+\delta$ by intersection. This bounds the norm ratio after any prior wait on every nonzero centered survivor including arbitrarily small initial overlaps. Take stationary time first and then the spatial limit at fixed cutoff. With converging means and positive-time Grams including constants on a total interacting continuum match the latter bound would give simple vacuum and edge at least $-\log(1-c_*+\delta)/A_0$. A step ratio $e^{-\mu_0/m}$ loses $1-e^{-\mu_0 A_0}$ in the limit and $e^{-1/m^2}$ or $e^{-2\pi/s}$ with $s/m\to\infty$ loses zero.

At the separate physical time $M/m\sim C_*\log(s/m)$ and $s/m\to\infty$, (1) transfers an upper on $Y$ to the ordinary [GA30.5](activation30.md#limits-and-discrimination) test at cost $-\log(1-5\delta)$ in log heat. The many-mode massless control fails that test. A static sign changes log heat by only $\log 2$. Reusing one successful read in the $l$-copy heat costs at most $-l\log(1-5\delta)$ in absolute log error. Independent lists cost $l(r_0+kn)$ independent rows and have joint failure at most $l\eta$. Overlapping cycles on one list have already been charged in (5).

**Decision.** Test the sum of the two terms at their common scale. Conditional on training, the second term has small variance about an unknown positive trace. Its required upper remains open, as do the physical loss and interacting total match. Suppressing each individual eigenvalue does not bound the total over many weak directions.

**Sources.** The [separate primary readings](tensor302.md#5-method-checks-and-limits) motivated tracking repeated labels and the cost of both sides of a tensor. Here the actual shared-row cost is controlled by the balanced division in (4), without an arithmetic premise. Compare Raphael A. Meyer, Cameron Musco, Christopher Musco and David P. Woodruff, [Hutch++, Algorithm 1 and §3](https://arxiv.org/pdf/2010.09649#page=2), on estimating a residual after a low-rank approximation with matrix-vector queries. The present split is by two scalar spectral functions and uses thermal rows. No estimate from that paper is used. Default-branch and open-PR searches for Wilson Schur residual heat returned no matches.

## 6. Linear pin count at square-root depth

For fixed $\delta,\eta$, all sufficiently large $k$ and $H\ge k$, the following choice in the same argument yields (1) with $O_{\eta,\delta}(H)$ independent pins and maximum width $O_\delta(B\sqrt k)$. This still reads $I_B$. For $H<k$ use TH302 directly, since then $H^{1/(k-1)}\le2$ and its bounds imply (1) after replacing its tolerance by $\delta/2$.

Take the least odd $t\ge2\log k$ and use
$$
 P_t(x)=\Pr\{\operatorname{Bin}(t,x)\le t/2\},\qquad
 f(x)=xP_t(x),\qquad F(x)=x^k-f(x)^k .
$$
By monotonicity and symmetry $P_t(x)\le1/2$ for $x\ge1/2$, hence $v=\max f\le1/2$. The increasing $F$ has
$$
 F(x)/x\le(k2^t)^{2/(t+1)} x^k\le4e x^k,\qquad
 F(cx)\ge c^{k+t}F(x).
$$
Indeed $1-P_t(x)\le2^t x^{(t+1)/2}$, so bound $1-P_t(x)^k$ by the smaller of one and $k$ times that expression. Each binomial term in $1-P_t(cx)$ is at least $c^t$ times its value at $x$. Apply concavity as in §2. Use $d=\lceil\sqrt{k/\delta}\rceil$ and replace $k^{1/3}$ by $4e$ in $r_0$. Then $C\le5$, and since $t\le k$ eventually, (2)–(3) are unchanged. Equation (4) only needs $0\le f(x)\le x$.

Use $g=\lfloor k/\lceil4\log k\rceil\rfloor$ independent groups of $n=\lceil H/g\rceil$ fresh pins. Split $k$ into $g$ integer lengths differing by at most one. For length $h$ insert the kernel of $f(D)^h$ divided by $np(x)p(y)$ between successive groups. This polynomial has zero constant term and degree $(t+1)h$, so the validation widths are $O(B\log^2 k)$. All coefficients and evaluations are exact. The $l$ shared indices in two cycles now have law $\operatorname{Bin}(g,1/n)$ and their intervening powers still total $k$. The very same Hölder estimate before (5) bounds their contribution for $l>0$ by $(z')^l 2^{l-k} Z_f$. Hence
$$
 \operatorname{Var}(U\mid\mathrm{training})
 \le Z_M\,2^{-k}(1+2H/n)^g
 \le Z_M\,2^{-k}(1+2g)^g
 \le Z_M e^{-k/4}
$$
eventually, since $g\log(1+2g)\le(1/4+o(1))k$. This suffices for the same failure budget at fixed tolerances. The fresh pin count is at most $H+g\le2H$. The grouped validation requires $O(gn^2\log^2 k)$ distinct pinned integrals in addition to the training solve and its integrals. No stability for the higher degree signed coefficients is asserted.

This avoids the rank lower in TH302 by integrating a residual on additional independent rows. The filter keeps its maximum strictly below one while retaining low powers at zero, and every shared arc is charged at the actual sum of its lengths. The sufficient linear count does not provide the required Wilson upper.

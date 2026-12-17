# TH47. Calibration on a smaller box with a possible second vacuum

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, theta47. Same-family working argument. On the supplied isotropic four-dimensional pure Wilson SU(2) law (half trace and probability Haar), take ordinary stationary time first and use the ordinary physical Perron normalization on each spatial box. No empirical or arithmetic premise. Sections 1–3 use [MC35 §4](matching35.md), [MX46 §1](mixcritic46.md), [VC45 §2](vhcheck45.md), [JC46 §1](lastcritic46.md) and [HF46 (5)](filter46.md). No choice of a phase in the limit.

## 1. A lower bound even after deleting one state

Use the actual MC35 calibration $q_m\ge q>0$ on the original even spatial side $n$, with dyadic $m=1/a\to\infty$, $n/m^2\to\infty$, bridge, averaging and support as there. Keep its coupling $\beta_m$ fixed. Take **any** even $s\le n$, $S=s/m\to\infty$, even $j$ with $T=j/m\sim C_*\log S$, $0<C_*<\infty$. Use
$$
 R=R_s,\qquad H=\operatorname{Tr}\Pi_0 R^j,\qquad
 t=r_s^j,\qquad W=H-1-t,\qquad Y=S^3 \xi_m^T ,
$$
where $r_s$ is the largest neutral eigenvalue off the ordinary vacuum. Here $\xi_m=\xi_m^{(2)}$ uses the strict norm margin $M=M_2$ of HF46, and $\xi=\lim\xi_m$. Then for each fixed $H_*<\infty$ there is $c>0$ such that eventually
$$
             H\le H_* \ \Longrightarrow\ W\ge cY .
             \qquad\text{In general}\qquad W\ge c'\min(1,Y).       \tag{1}
$$
For the second claim use $H_*=3$ and $W\ge H-2$. There is no winding-size restriction, no smallness of the bounded heat, and no assumption $r_s^s\to0$. The issue is transferring the calibrated reading from $n$ to $s$ while **allowing** several very slow states. The argument transfers a one-sided test to an entire subspace on $s$. It does not assert equality of stationary expectations. With $s=n$ use JC46 and HF46 directly for their stronger unrestricted time range.

## 2. Transfer by many insertions in one time period

Suppose $H\le H_*$. Let $Q^0$ be probability on $s^4$ mixing the eight electric closures with their actual partition weights. Put their seams outside the time interval in use. Then $Q^0\ge Q_s/8$ there, since the ordinary closure is included and each twisted partition is at most the ordinary one. By MX46 (1), on a strict interior half-box,
$$
                 D(P_n\Vert Q^0)\le 16\log(8 H_*)+\log8 .
$$
Here $P_n$ is the stationary law on $n$. For a bounded real gauge-invariant mark $F$ of modulus at most a fixed $C$ in a contractible box of spans $O(m)$, use a time slab of length $d=O(m)$, reflected symmetrically, with $F$ even under this reflection. Write $K_F$ for the marked kernel with the two spatial half weights, divided by $\lambda_s^d$. It preserves neutrality by contractibility, is self-adjoint, and has norm at most $C$ by pointwise domination by $C R^d$. Put
$$
 P=1_{\{R^m\ge e^{-S^{-1/3}}\}}\Pi_0 .
$$
Its rank is at most $H_*e^{T S^{-1/3}}$, and it contains the vacuum. Uniformly on these marks,
$$
          P_n F\le \max_{\psi\in P,\ \|\psi\|=1}
                         \langle\psi,K_F\psi\rangle+O(S^{-1/6}).     \tag{2}
$$
We use $\psi\in P$ to mean its range.

Take $k=\lfloor S^{1/3}\rfloor$, $h=\lfloor s/(10k)\rfloor$, $\lambda=k^{-1/2}$. Place $k$ copies in time, padded by $h$ steps on both sides apiece. Their total span is below $s/3$ eventually. All fit in the same half-box. With $v=s-k(d+2h)\ge j$ and $B=R^h K_{\exp(\lambda F)} R^h$ on the neutral sector, entropy duality and time stationarity give
$$
 k\lambda P_n F
 \le O(1)+\log\frac{\operatorname{Tr}_0(R^v B^k)}{\operatorname{Tr}_0 R^s}
 \le O(1)+k\log\|B\|.
$$
These are repeated insertions on one field. The product formula follows by integrating the slabs in order. In the last step $\operatorname{Tr}_0 R^v\le H_*$. The norm expansion
$B=R^{d+2h}+\lambda R^h K_F R^h+O_C(\lambda^2)$ follows by the scalar remainder and positive kernel domination. The negative spectrum is bounded below by $-O_C(\lambda)$, while the vacuum Rayleigh quotient is $1+O_C(\lambda)$. Off $P$, the norm of $R^h$ is at most $\exp(-c S^{1/3})$. Thus we can compress $B$ to $P$ at this error. If the maximum in (2) is $u$, use $P K_F P\le uP$ and $R^d\le I$, obtaining
$P B P\le(1+\lambda u)P R^{2h}P+O_C(\lambda^2)P$.
This retains the correct sign even when $u<0$. Taking logs proves (2).

## 3. One tangent and the translated Gram bound

On each box let $G$ be the spatially averaged mark of MC35 with all three spatial differences $\Delta$, omitting the temporal averaging and shifting the support back by $2m$. Write $A=K_G$ on $s$, with the same initial slab convention as for $g_0$ of JC46. Use the calibrated $D$ with the extra temporal filter as in MC35 (9). Put
$$
 B_m(x)=\frac1{J+1}\sum_{i=0}^J x^{i/m},\quad J=\lfloor\sigma m\rfloor,\quad
 \phi(x)=x^4(1-x)^2B_m(x)^2,\qquad 0^0=1 .
$$
Use $u=\xi_m$, so $M\phi(u)=q$. By JC46's capped concavity the tangent in the variable $x^T$ gives, on $[0,1]$,
$$
 \phi(x)\le a_0+a_1 x^T,\qquad
 a_1=\frac{u\phi'(u)}{T u^T},\qquad a_0=\phi(u)-a_1u^T .
$$
By the HF46 strict margin the first root stays strictly below the maximizer. The derivatives converge around the limiting root by the same Riemann sums on an interior compact interval. Hence $a_1u^T\asymp1/T$ and $0\le a_0\le1$ eventually.

Use in (2) the **single signed mark**
$$
              F=(J_0D)D-a_0(J_0G)G .
$$
Its stationary expectation on $n$ is at least $q-a_0 M=M a_1u^T$ by HF46. On $s$, the first reflected insertion gives $K_D^* K_D$. With kernels acting on the input at the far end of the positive slab, and $A$ occupying its original width,
$$
 K_D=\frac1{J+1}\sum_{i=0}^J
       [ R^{2m+i} A R^{J-i+m}-R^{3m+i} A R^{J-i} ] .
$$
The shorter $G$ term has matching empty padding at both outer ends. On $P$ every far-end power of length $O(m)$ differs from identity in norm by $O(S^{-1/3})$. Consequently a maximizing unit vector $\psi\in P$ obeys
$$
 M a_1u^T - O(S^{-1/6})
 \le \langle A\psi,(\phi(R^m)-a_0 I) A\psi\rangle
 \le a_1\langle A\psi,R^j A\psi\rangle.
$$
Thus $\langle A\psi,R^j A\psi\rangle\ge (M/2)u^T$ eventually. The tangent uses the norm bound **only on $n$**. Selecting a near-vacuum input on $s$ and applying the stationary norm estimate to that input would require another argument.

Let $z$ run over the $\lfloor S\rfloor^3$ grid of VC45 §2 on side $s$ and $A_z=U_z A U_z^*$. For every coefficient array $c$ put $K=\sum_z c_z A_z$ and write $d_G$ for the width of the $G$ slab. Use a **new ordinary** time circle of length $j+2d_G$ on the same spatial box. The same finite-circle proof of VC45 §2 gives
$$
 \operatorname{Tr}(R^jK^*K)\le C Z_{j+2d_G}(s)\sum_z |c_z|^2,\qquad
 Z_{j+2d_G}(s)=\operatorname{Tr}R^{j+2d_G}\le8H_* .
$$
Indeed the normalized cross entries are ordinary reflected pairings. The maximum cyclic separation $r$ gives the bound $C(1+r/m)^{-4}$ by the two second differences in that coordinate, and the row sum is bounded. All time supports fit. Diagonalize $R$ and spatial translations together on $P$, with basis $\psi_l$, eigenvalues $\ell_l$. Changing to this shorter period matters because $\ell_l^j\ge e^{-T S^{-1/3}}$, whereas retaining the $s^4$ torus in this step could cost $\exp(O(S^{2/3}))$.

Retaining one nonnegative squared norm in the trace bounds $\|\sum_z c_z A_z\psi_l\|^2$ by $C_{H_*}\sum |c_z|^2$. Replace $A_z\psi_l$ by $U_z A\psi_l$ by absorbing its phase. Expand $\psi$ in the bounded-dimensional basis and apply Cauchy. Thus
$$
                 \sum_z |U_z A\psi\rangle\langle U_z A\psi|\le C_{H_*} I .
$$
All outputs are neutral. To remove the vacuum and the next state, choose a fixed $\gamma<1$ sufficiently near one so $\phi(x)\le a_0$ on $[\gamma,1]$ eventually. The tangent bound therefore gives the same lower $(M/2)u^T$ **with $R^j$ restricted to $R^m<\gamma$**. If $r_s^m\ge\gamma$, trace the displayed Gram estimate against this restricted $R^j$ to prove (1), since each translate contributes equally. If $r_s^m<\gamma$, $P$ is the vacuum alone. A simple largest excited eigenvalue then has a real eigenline on which translations act by signs. The spatial differences with even $m$ kill this line in the output $A\psi$, since the input is translation invariant. If that eigenvalue has multiplicity at least two, $W\ge(H-1)/2$. This proves (1) in every case. Subtracting a constant from $S^3 u^T$ after the Gram estimate would lose the result for small $Y$.

### 3a. One common input and the possible invariant space

For any common reflection-symmetric slab and half-box support of spans $O(m)$, (2) gives **one** density matrix $\rho$ on $P$ such that
$$
     |P_n F-\operatorname{Tr}(\rho K_F)|\le C S^{-1/6}              \tag{2a}
$$
simultaneously for every real reflection-even gauge-invariant $|F|\le1$ there. For a finite list, the vector of expectations lies in the compact convex image of density matrices plus a cube of that radius. Otherwise a separating functional, normalized to coefficient absolute sum one, contradicts (2) on its linear combination. The finite intersection property on the compact matrix set proves the general statement. Use a real density matrix on the real Hilbert space.

For example, suppose additionally $W\le S^{-d_0}$ at the stated logarithmic time for some fixed $d_0>0$, without a bound away from one on $t$. On any matched positive-time local completion as in PC46, the invariant subspace then has **dimension at most two including the vacuum**, and there is no spectrum in $(0,\min(3,d_0)/C_*)$. Here is a direct argument. Take a subsequence with $r_s^m$ converging. All modes other than the first two in the neutral sector have $m$-step eigenvalue at most $e^{-d_0/C_*+o(1)}$ by the bound on $W$. If $r_s^m$ stays away from one, PC46 (9) gives simplicity and rate $3/C_*$.

Suppose $r_s^m\to1$. Let $P_2$ span the first two neutral eigenvectors, so $P\le P_2$ eventually. In the stationary representation take the two nonnegative normalized sign parts $v_+,v_-$ of the real excited eigenfunction as in [L29 (2)](lift29.md). They are orthogonal and satisfy $\langle v_\pm,R^m v_\pm\rangle\ge r_s^m$ by kernel positivity, regardless of their original masses. Hence their distances to $P_2$ vanish by the fixed gap to the remaining modes. Project and orthonormalize to obtain a common real basis $u_\pm=v_\pm+o(1)$ of $P_2$. For any bounded local mark $A$ in a positive-time slab of width $l=O(m)$, the compression of $K_A$ to $P_2$ is diagonal up to $o(1)$. Indeed the absolute off-diagonal entries on $v_\pm$ are bounded by $\|A\|_\infty\langle v_+,R^l v_-\rangle=o(1)$, since $(I-R^l)v_-=o(1)$ in norm. The same bound holds in the reversed order.

For any fixed finite list of real bounded future marks $A_i$, pad their slabs at the far end to equal lengths. Apply (2a) to the symmetrized products of reflected and forward copies across a gap $2h$ with $2h/m\to w>0$ fixed. Their Gram entries are
$$
  \operatorname{Tr}(\rho K_{A_i}^* R^{2h}K_{A_j})+o(1)
$$
by time reflection and the real symmetry of $\rho$. Insert $P_2$ in the middle. This changes each entry by at most $\|A_i\|_\infty\|A_j\|_\infty e^{-w d_0/C_*+o(1)}$. On $P_2$ the intervening power tends to the identity. The resulting matrix differs by $o(1)$ from a sum of two rank-one Gram matrices, weighted by $\langle u_\pm,\rho u_\pm\rangle$. Thus first passing to the matched limit, then sending $w$ to infinity, gives rank at most two for the invariant projection on every such list. Density and complexification give the dimension bound. For the interval assertion at a fixed mark compare its returns at $w$ and $2w$ **using a single** (2a) and padding at the outer ends to a common slab. These extra powers tend to the identity on $P_2$. The leading terms cancel, so the limiting difference is $O(e^{-wd_0/C_*})$ with constant independent of fixed $w$. Positivity of $e^{-wE}(1-e^{-wE})$ rules out every compact subinterval of $(0,d_0/C_*)$ in the spectral measure. The dimension estimate allows one centered invariant, potentially locally visible. It does not decide whether such a state exists.

## 4. A common-period test with higher multiplicity

Set $C=\Pi_0 R^j/H$, with decreasing eigenvalues $x_0=1/H$, $x_1=t/H$, and remaining mass $w=W/H$. For any even integer $b\ge2$ define
$$
 h_b(x)=\tfrac12[1-(1-2x)^b],\quad g_b(x)=x-h_b(x),\quad
 D_b=\operatorname{Tr}h_b(C),\quad G_b=1-D_b .
$$
The polynomial vanishes at zero and $0\le h_b(x)\le bx$ on $[0,1]$. For $b=2$, $G_2=2p-1$ in [SP46 (1)](swap46.md). At every larger even $b$, $G_b\le G_2$. The higher tests require a stronger inequality. They cancel lower powers of the splitting between the leading pair while still charging other states at first order. In the exact two-level case $G_b=\delta^b$, where $\delta=(1-t)/(1+t)$.

For $x,y\ge0$, $x+y\le1$,
$$
 g_b(x+y)-g_b(x)-g_b(y)
   \ge 2^{-6}\min(1,bx)\min(1,by).                               \tag{3}
$$
Indeed integrate $g_b''(u+v)=2b(b-1)(1-2u-2v)^{b-2}$ over the rectangle. Keep only $u,v\le1/(4b)$ where $(1-1/b)^{b-2}\ge1/4$. Group the tail by superadditivity, then combine $x_1,w$. Thus
$$
 G_b\le |2/H-1|^b-2^{-6}\min(1,bx_1)\min(1,bw),\qquad
 G_b\le 2/H-1.                                                    \tag{4}
$$
For fixed $b$, $t\to1$ and $W\to0$, one also has $G_b=\delta^b-(b/2+o(1))W$. In fact $g_b'(1/2)=1$, $g_b'(0)=1-b$, the first two masses decrease by a total $w$, and the tail contributes $(1-b)w+O_b(w^2)$. This expansion is uniform over the tail multiplicities. It need not be uniform in $b$.

A useful fixed-constant form of (4) is the following. Suppose $W\ge w_0>0$, $z=\min(1,bw_0)$. Then
$$
           \delta^b\le 2^{-16}z
        \quad\Longrightarrow\quad d:=D_b-1\ge 2^{-14}z.             \tag{5}
$$
For $H>3$ already $d\ge1/3$. Otherwise $bt\ge1/4$ since $\delta^b\ge1-2bt$. Hence (3) charges at least $2^{-6}\min(1,bW)/36$. For $H\le2$ subtract at most $\delta^b$. For $2<H\le3$ use $d\ge 1-2/H$ and $|2/H-1|^b\le d$. This proves (5), also with $\min(1,bW)$ in place of $z$.

At the calibration of §1 write $a_*=C_*|\log\xi|$. A sufficient test is
$$
             G_b\ge -o(\min(1,bY)).                                \tag{6}
$$
It forces $H\le 2+o(1)$, so (1) applies with $w_0=cY$. In particular $a_*\ge3$ is necessary. By (5), $\delta^b\gtrsim\min(1,bY)$.

* For fixed $b$, this gives $1-t\gtrsim\min(1,Y^{1/b})$. On the original cube $s=n$, $3\le a_*<3+3b$ suffices for $S^3(-m\log r_s)\to\infty$. On a distinct auxiliary cube, $3\le a_*<3+b$ suffices for $r_s^s\to0$. At equality in these respective windows require $S^{3b}Y/T^b\to\infty$ or $S^bY/T^b\to\infty$. This follows by $-m\log r_s\ge(1-t)/T$. The $b=2$ auxiliary test, for example, admits $a_*<5$ despite the possible hidden state. These conclusions give [PC46 §4](compact46.md) on its matched bounded local completion, including the simple vacuum and edge $3/C_*$. Its separate uniform-cover premise is unchanged.
* For growing $b$, $\delta\le e^{-2t}$ gives $t\le C[1+\log_+(1/(bY))]/b$. Thus $b=S^{d_0+o(1)}$ for fixed $d_0>0$ would give $\liminf(-m\log r_s)\ge d_0/C_*$ on the **cutoff** neutral complements, hence also contraction after any cutoff wait. This applies to the tested side.

For growing $b$, (6) also forces $W=O(1/b)$ and hence $d_0\le a_*-3$ in this power example. Indeed if $x_1>2/b$ then $h_b(x_0),h_b(x_1)\ge(1-e^{-4})/2$ eventually by $H\le3$ and $1-x_0\ge x_1$. No further $x_i$ can exceed $2/b$, since $D_b\le1+o(1)$. The same tail cap is automatic for $x_1\le2/b$. On $[0,2/b]$, $h_b(x)\ge c b x$ for large $b$, proving the claim. A single larger term $t$ is allowed in $H-1$.

In both versions $\log Z_j(s)\le\log(8H)$ controls the [GA30.5](activation30.md) pressure budget on that side. No upper estimate of the required kind at the actual crossing follows just from positivity.

## 5. Bounded implementation and conditional costs

Use the true opposite-pair construction of [L29 §1](lift29.md) and [TH46 §6](theta46.md), with the neutral closure mixture and a fresh uniform flat flip on one endpoint. Draw $X$ from its first marginal. In the real slice Hilbert space let $f_X$ be the positive half-kernel row divided by its norm, $B_X=|f_X\rangle\langle f_X|$. Composition gives $E B_X=C$. Row overlaps are $K_j(x,y)/\sqrt{K_j(x,x)K_j(y,y)}$ for the fully marginalized projected power $K_j=T_s^j\Pi_0$ relative to spatial Haar. Only these overlaps are needed.

For $b$ **independent** circles use $U=\prod_{i=1}^b(I-2B_{X_i})$ in order. Then
$$
                1-\tfrac12\operatorname{Tr}(I-U)\in[1-b,1],
       \qquad E[1-\tfrac12\operatorname{Tr}(I-U)]=G_b .             \tag{7}
$$
The product is orthogonal and fixes the complement of the at most $b$ dimensional span. Thus the trace is finite. Expanding the finite product and integrating in order gives the expectation, with each nonempty term trace-class of uniformly bounded trace norm at fixed $b$. This avoids the exponential coefficient sum of a monomial estimator. For tolerance $\epsilon$, failure probability $\nu$, Hoeffding as in L29 costs $\lceil b^2\log(2/\nu)/(2\epsilon^2)\rceil$ independent groups of $b$ circles and $O(b^2)$ exact kernel evaluations per group. Reusing a single row gives $U=I$ for even $b$, falsely passing every case.

For a reveal filtration from trivial to full set $C_i=E(B_X\mid\mathcal F_i)$. The telescoping identity becomes
$$
 D_b=\sum_i E\,\operatorname{Tr}
 [g_b(C_i)-g_b(C_{i-1})-g_b'(C_{i-1})(C_i-C_{i-1})].                \tag{8}
$$
Indeed the linear terms vanish by conditioning and $\operatorname{Tr}g_b(B_X)=1$. Expand the trace difference in the two eigenbases, including null spaces. It is the sum of scalar tangent errors at eigenvalues $x$ of $C_{i-1}$ evaluated at eigenvalues $y$ of $C_i$, weighted by squared basis overlaps. The sums converge by trace-class bounds and bounded derivative. Each summand is nonnegative and at most $b(b-1)(y-x)^2$. Thus at $b=2$ this is twice the initial squared-norm decomposition in the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md). Evaluating a conditional power requires independently completed rows given the same prefix. The linear term can be omitted in expectation. One prefix per independent group still has to be drawn. For instance estimating every expected increment to $\epsilon/N$ for $N$ reveals by two conditional reads (7) costs $O(N^3 b^3\epsilon^{-2}\log(2N/\nu))$ completed circles by a union bound. The simple curvature estimate only gives $D_b\le b(b-1)(1-p)$. It loses at a hidden sign already for $b\ge4$.

### A cheaper one-sided test near the hidden state

Given $k$ independent rows, use their $k\times k$ Gram matrix divided by $k$. Its nonzero spectrum is that of $\widehat C=k^{-1}\sum B_{X_i}$. Write $\widehat G_b=\operatorname{Tr}g_b(\widehat C)$. Under the hypotheses on the **left** of (5), including $W\ge w_0$,
$$
                \Pr(\widehat G_b\ge-2^{-15}z)
                       \ \le\ C_{\rm abs}\, b/(kz).                \tag{9}
$$
Hence $O(\max(b,1/w_0))$ independent circles suffice at fixed confidence to bound this false-positive probability. This is neither an unbiased read nor a two-sided accuracy guarantee. The oracle price includes $O(k^2)$ marginalized kernels and exact draws. No efficient marginalization is claimed. At $k=1$ the statistic always equals one.

Here are the details. Put $a(x)=\min(x,1-x)$. Uniformly in the even degree, scalar tangent error is bounded by
$$
 C\frac{b^2}{(1+b a(x))^2}(y-x)^2 .
$$
Use the global second derivative bound when $ba(x)\le1$. Otherwise for $|y-x|\le a(x)/2$ the curvature is at most $2b^2 e^{-(b-2)a(x)}$. Outside that interval the error is at most $1/2+b e^{-2(b-1)a(x)}|y-x|$, since the linear part cancels. These bounds prove the estimate. As in (8), the nonlinear trace error $N$ is nonnegative. In an eigenbasis of $C$, $E(\widehat C-C)^2=(C-C^2)/k$ by the independent projectors. Hence
$$
 E N\le \frac{C_{\rm abs}}k\sum_i
       \frac{b^2 x_i(1-x_i)}{(1+ba(x_i))^2}
      \le C_{\rm abs} b D_b/k ,
$$
using $h_b(x)\asymp\min(1,ba(x))$ by the exponential bound and Bernoulli's inequality.

For the centered linear error $V=\operatorname{Tr}g_b'(C)(\widehat C-C)$, put $m_i=1-2x_i$. Subtract a scalar multiple of the identity from the gradient, and apply scalar Jensen in each unit row's spectral measure. Then
$$
 k\operatorname{Var}V\le b^2\sum_i x_i(m_i^{b-1}-v)^2
$$
for every real $v$. For $H>3$ choose $v=0$. All $x_i<1/3$, so $b x_i |m_i|^{2b-2}\lesssim h_b(x_i)$, whence the variance is $O(bd/k)$ since $d\ge1/3$. For $H\le3$ choose $v=m_0^{b-1}$. Using $(u-v)^2\le2u^2+2v^2$, $b(1-x_0)|m_0|^{b-2}\lesssim1$ for $x_0\ge1/3$ and $b x_1 |m_1|^{b-2}\lesssim1$, we get
$$
 k\operatorname{Var}V\lesssim b\left(
               |m_0|^b+|m_1|^b+\sum_{i\ge2}h_b(x_i)\right).
$$
The first two powers are at most $\delta^b+2bw$ each by shifting the two normalized leading weights from the two-state law. They are also at most one. Thus both are $O(d)$ by the stronger form of (5) with $W$. The last sum is $d+(|m_0|^b+|m_1|^b)/2$. This proves the variance bound in both regimes. Since $\widehat G_b=-d+V+N$, apply Chebyshev to $V$ and Markov to $N$ at $d/4$, using $D_b=1+d$ and (5). This yields (9).

## 6. Attempts at the upper estimate and source record

* Directly pricing (8) by squared differences of conditional means requires $1-p\le(1+o(1))/(b(b-1))$ for this method. In a uniform bit system let $\chi$ be parity and $R(x,y)=1+r\chi(x)\chi(y)$ relative to uniform measure, $0<r<1$. Every proper reveal leaves $C_i=C$ and the last costs $D_b=1-\delta^b$, $t=r^j$. Even if $t$ stays fixed below one, the curvature comparison diverges with $b$ while the actual price remains below one. Repeated conditioning or an average over reveal orders cannot remove this loss.
* A second attempt projects rows into a common plane $E$. By eigenvalue ordering, $\sum_{i\ge2}x_i\le E_X\|(I-P_E)f_X\|^2$. Bounding the leading two $h_b$ terms by $1/2$ each then gives $D_b\le1+b E_X\|(I-P_E)f_X\|^2$. With bounded $H$ the omitted cost is at least $cY$ **before** the factor $b$, by (1). Thus this route cannot supply (6) using just the plane error. One must keep a deficit on the leading pair, or estimate the signed sum directly. Conversely on an abstract row law using three orthogonal directions with probabilities $(1-w)/2,(1-w)/2,w$, no third row appears with probability $(1-w)^k$. On this event the empirical statistic is nonnegative. The true value is $-(b+o(1))w$ for fixed $b$ and small $w$. The rare-row cost in (9) cannot simply be dropped. These examples concern the bounds used in this route.
* For $\lfloor S^3\rfloor$ independent two-state modes of fixed physical energy $E>0$ and $T\sim C_*\log S$, $G_b\ge 1-2b(H-1)/H$ by keeping the vacuum separately. Thus $b=S^{d_0+o(1)}$ passes when $C_* E>3+d_0$. Add one independent neutral mode at energy $S^{-4}$ or zero. The heat is multiplied by $1+t$ with $t=e^{-TS^{-4}}$ or $1$. All moments of $C$ multiply individually under independent product replication, but $G_b$ itself does not multiply. With $C_*E=6$ and $b=2$ or any larger even $b$, the splitting is too small compared with $W\asymp S^{-3+o(1)}$ and (5) detects it. For the massless Bose control even omitting the zero mode, the cube $0<|k|_\infty\le S/(12T)$ supplies order $(S/T)^3$ oscillators with $2\pi |k|T/S\le1$. Thus $H\to\infty$ and (4) rejects every even degree.

**Reading.** Reused [the round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md), [saved reading](reading-alpoge.md), [TH46 §6](theta46.md), [L30 §6](lift30.md) on overlapping labels and [AL27](alpoge27.md) on symmetric and exterior powers. Levent Alpöge's [November outline with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12 and 14–16, describes a chain on definite unitary groups, “wins multiplicity m”, separates lift costs from divisibility and uses a Bessel period independent of the characters before further averaging. The author's qualification in n. 4 matters. Here the repeated operation is an orthogonal reflection under independent draws, on a common normalized transfer. Its multiplicity is the exact order of vanishing on the two-level law, with the separate cost (3) for the other levels.

The [December Alpöge–Anonymous–Claude distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) (opening, whole build and ExtendedRiemannHypothesisProvedB) concern distinct number-field work. Specific source reads are from the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), without archive comparison, Lean replay or full reconstruction. M29208 lines 18–39 distinguishes the nonnegative shares of total at most one, with finite prime exceptions to equality, from the displaced and exact estimates. M71675 lines 17–50 imposes simultaneous size, ideal and rational-approximation constraints. In M56340 lines 17–34, 248–282 and 291–328, w621260 uses those and further hypotheses to combine a shared estimate with separate errors, then multiplies the pointwise comparison by nonnegative shares. Lines 340–372 retain both mass and inverse-prime-weighted costs. M62381 lines 21–49, 97–127 and 132–178 take the ceiling of a square root, preserve a common second argument and absorb logarithmic losses with strict exponent slack. M94366 lines 29–45 subtracts that common term before estimating rounding. M98999 lines 12–17, 46–81 and 92–129 assumes the displaced bound and $0<\delta\le1/2$, paying separately for tail and displacement. Here the transferable operation was cancellation on the **same** data before estimating errors, particularly the common input in (2)–(3). There is no Wilson ideal or height bound and no arithmetic conclusion used.

Targeted default-branch code and open PR searches for “Householder Wilson replicas”, “Wilson rank two purity” and “heat trace permutation replicas” returned no matches. Literature screening included [CertifiedGaps.PurityCriterion](https://sirui-lu.com/CertifiedGaps/docs/CertifiedGaps/PurityCriterion.html), Setting and Main results, which uses thermal and spatial moment conditions and small initial purity defects. No external gap result or novelty claim enters.

[Finite control](theta47.py) and [output](THETA47.txt) check the padded product, failure of the exact vacuum replacement off the vacuum, a scalar tangent, a translated Gram bound, a rare two-channel input, normalized independent reflection products, prefix charges, planted reuse, rare rows and opposing spectra. Run with Python 3.12 and NumPy. The unresolved estimate is a lower bound like (6) at the unchanged calibration, with its actual conditioned rows. The finite tests supply no Wilson expectation, continuum identification or independent verification.

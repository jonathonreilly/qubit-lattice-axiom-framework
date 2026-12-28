# SP255. Uniform cancellation between complementary Wilson seams

28 December 2026 UTC. Ordinary isotropic pure SU(2) in four dimensions, probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ on each face, $\beta\ge2$, periodic spatial side $s\in 8\mathbb N$, $V=s^3$, $N=3V$. Use [GH250 §1](gauge250.md)'s spatial half weight $S=e^{-W/2}$, projection $\Pi$, Perron divisor $\lambda$ and normalized **projected** transfer $R$. Set $Z_k=\operatorname{Tr}R^k$ and $G_k=\log Z_k$. The bound applies to the actual heat at its endpoints and to specified modified seams in between.

## 1. A simultaneous comparison

For any fixed profile $a\in[0,1]^N$, put $\bar a=1-a$ and
$$
 C_a(x,y)=\exp[-\beta\sum_e a_e(1-x_e\cdot y_e)],\qquad
 A(x,y)=\int C_a(x,g y)\,dg,\qquad B(x,y)=\int C_{\bar a}(x,g y)\,dg .
$$
The scalar product is quaternion. Each averaged kernel is positive semidefinite by the exponential series, invariance under simultaneous gauge changes and commutation with the orthogonal projector. Use **independent** gauge integrations in the four factors below. For $n\ge2$ take
$$
 H_n(a)=\int\prod_{i=1}^2\left[
  R^{n-1}(x_i,y_i) S(x_i)S(y_i)/\lambda\right]
 B(x_1,y_1) B(x_2,y_2) A(x_1,y_2) A(x_2,y_1)\,d(x,y).
$$
Here $d(x,y)$ is product Haar on the four rows. Thus $H_n(0)=Z_n^2$ and $H_n(1)=Z_{2n}$. In general $AB$ pointwise differs from the projected kernel at total strength. This interpolation introduces independent temporal links on all pairings, with a normalized Haar integral on every unused pairing. It differs from taking fractional powers after gauge integration.

For $n\ge8$, integers $1\le j\le n/2$,
$$
 \begin{split}
 H_n(a)&\le Z_{2j}\, H_{n-j}(\bar a),                                      \tag{1}\\
 \sup_a |\log H_n(a)-\log H_n(\bar a)|
 &\le G_{2j}+C V\log(1+\beta)\,j/n .                                     \tag{2}
 \end{split}
$$
On the even finite cube input at the end of [SH170i §4](heat170i.md), with its $0.2151298712<p<0.2151298713$ and $k=\min(s,n)$,
$$
 \boxed{\quad \sup_a |\log[H_n(a)/H_n(\bar a)]|
 \le C V\log(1+\beta) k^{-p/(1+p)} .\quad}                               \tag{3}
$$
Use $j=\lfloor k^{1/(1+p)}/2\rfloor$ above a fixed threshold, absorbing smaller $k$ in the constant. This includes every binary mask of crossed links and all real profiles including shrinking endpoint layers. No union over masks is paid. For $s=m\mathcal L$, $\mathcal L\to\infty$, $n/m\sim C_*\log\mathcal L$, $\beta\asymp\log m$, (3) is $o(V)$. At the endpoints SH170i alone gives the stronger exponent $p$.

The proof also gives (1),(2) for the **raw** closure of [SC251 §2](seam251.md) with unprojected $R^u=T/\lambda$, $A=C_a$, $B=C_{\bar a}$ and $Z^u$ throughout. At this scaling [GH250 (1)](gauge250.md) adds only $O(Ve^{-c j/\beta})$ to the comparison at $2j$. This improves SC251 (2)'s $O(V)$ for every paired truncation of its raw interpolation. It does not identify the separately integrated direction windows.

## 2. Keep both indices before summing

Use real orthonormal eigenvectors $f_i$ of $R$ with positive eigenvalues $r_i$, multiplicities included, $r_0=1$, $f_0>0$. Define $u_i=S f_i/\sqrt\lambda$. Regarding two-variable kernels as integral operators, put
$$
 v_{ih}= A^{1/2}[u_i(x)B(x,y)u_h(y)]A^{1/2}.
$$
These Hilbert–Schmidt operators have norm at most $1/\lambda$, since both kernels are bounded by one. We have
$$
 H_n(a)=\left\|\sum_i r_i^{n-1} v_{ii}\right\|_{HS}^2,\qquad
 H_n(\bar a)=\sum_{i,h}(r_i r_h)^{n-1}\|v_{ih}\|_{HS}^2 .                   \tag{4}
$$
In the first square label the two ordered pairs of variables $(x_1,y_1)$ and $(y_2,x_2)$, reversing the second arc. The two $A$ factors contract first coordinates together and second coordinates together. In the second sum pair $(x_1,y_2)$ and $(y_1,x_2)$, so $B$ crosses and $A$ closes each arc. Both sums converge absolutely by the norm bound and finite trace. The latter also follows from the exponential tensor expansion of the temporal kernel with integrated squared feature norm one, followed by multiplication by $S$ and projection.

Cauchy with weights $r_i^j$ in the first square costs $Z_{2j}$. Its remaining diagonal sum lies inside the second sum at $n-j$. This proves (1). It gives the sharper factor $\sum_{i\ \mathrm{retained}}r_i^{2j}$ if both sums are restricted to any fixed subset of this real eigenbasis. No lower in the next paragraph is asserted for a restriction missing the vacuum.

## 3. Pay only for shortening the arcs

Both $\log H_l(a)$ and $\log H_l(\bar a)$ are decreasing and convex in integer $l\ge2$ by the second square sum in (4), using the complementary choice for the first. Both lie in $[-CV\log(1+\beta),CV\log(1+\beta)]$. For the upper drop the four kernels and the spatial weights using pointwise positivity. The two integrals of $R^{l-1}$ are each at most one by the operator norm. Also $\lambda\ge e^{-CV\log(1+\beta)}$ by testing the unprojected transfer on the normalized indicator of a product of identity caps of radius $\beta^{-1/2}$. Spatial and temporal actions there cost $O(V)$ by bounded incidence, cap Haar probability is at least $c\beta^{-3/2}$ per link, and the Perron roots agree.

For the lower keep just the $00$ term in the second sum. $A1=a_0 1$ with $a_0\ge(c\beta^{-3/2})^N$ by integrating each $y_e$ in a cap around $x_e$ after the gauge change. Because $u_0\ge0$ and $B\ge\Pi C_1$ pointwise,
$$
 \|v_{00}\|_{HS}\ge \langle1,v_{00}1\rangle
   =a_0\langle u_0,Bu_0\rangle\ge a_0\langle f_0,R f_0\rangle=a_0 .
$$
In the raw case use $B\ge C_1$ instead. Apply the secant estimate between $\lfloor n/2\rfloor$ and $n$ to bound $\log H_{n-j}(\bar a)-\log H_n(\bar a)$ by $CV\log(1+\beta)j/n$. Repeat with $a,\bar a$ interchanged for (2).

## 4. Controls, conditioning and remaining step

For a scalar path $a_e=t$, the derivative of $\log H_n(t)$ is the mean of the separate actions minus the crossed actions on the **four** added temporal fields, with their current normalized law. The score is in $[-4\beta N,4\beta N]$ and its mean increases by its variance per unit $t$. The signed log ratio in (2) is minus the integral from $t$ to $1-t$. Integrate at finite cutoff before taking limits, as required by [EP251](endpoint251.md). On a full or shorter interval $J=\lceil16\beta N/h\rceil$ equal left rectangles have deterministic error at most $h/2$. Taking $\lceil64\beta^2N^2/(J\eta h^2)\rceil$ independent exact draws at each point, independent also across points, gives error at most $h$ except with probability $\eta$ by Chebyshev. Producing a draw is unpriced. With $q$ independent copies both logs and the log of the Cauchy factor multiply by $q$. Sharing one gauge draw does not implement that tensor power. A fixed gauge in an individual factor need not even give a symmetric operator.

Tensor in independent two-state transfers with eigenvalues $1,r=e^{-g/m}$ and interpolate their positive transition entries geometrically as in EP251. Each fractional matrix is positive semidefinite since its diagonal dominates its off diagonal. Thus (4) still applies. For one sign both interpolated partitions lie between $1/8$ by EP251 (1) and four by Hölder, so each paired log ratio is bounded by an absolute constant. For $0<|j|_\infty\le\mathcal L$, $g_j=2\pi |j|/\mathcal L$, there are $O(\mathcal L^3)$ signs. On $\mathcal L=(\log m)^2$ even their sum is negligible on the scale of (3). Yet the cube $0<|j|_\infty\le c\mathcal L/\log\mathcal L$ adds $\gtrsim(\mathcal L/\log\mathcal L)^3$ to $G_n$, violating [GA30.5](activation30.md#limits-and-discrimination) for every $\delta<1$. Replacing $g_j$ by $1+g_j$ gives an added log heat $O(\mathcal L^{3-C_*+o(1)})$. A single $g=1/m$ costs at most $\log 2$ in $G_n$ but retains $e^{-1/m}$ in norm over $m$ further steps after **any** wait. A static factor keeps its entire norm and requires the support correction of EP251. These are changed models.

**Decision.** Keep (4) for complementary cuts. Retire Cauchy with the full $Z_{2j}$ as a way of proving GA30.5 by itself. In (1) the discarded off-diagonal sum can vanish at the trivial seam. Test an interior profile on which it compensates the entropy of the surviving diagonal terms, and bound the entire cost of moving back to the endpoints. A cutoff-independent truncation alone fails EP251. Uniform physical loss on the entire vacuum complement, unselected vacuum uniqueness, total nontrivial interacting matching and the general-group problem remain open.

[Finite checks](seampair255.py) test both contractions, the complementary choice, positivity and endpoint controls. Same-family working review only. [Sources and conditions](sources255sp.md).

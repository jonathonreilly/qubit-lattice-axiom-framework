# SM35. Low interaction degree in the stationary slice norm

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max assignment, same-family exploratory argument. This companion to [DG35](degree35.md) uses its actual conditional product law and **ordinary** low-degree tests in the true norm. No inverse marginal density enters the tested subspace. The powers of the logarithm below are sufficient. Their necessity is open.

## 1. Statement

Use the spatial records $H=(H_1,\ldots,H_r)$ and unselected links $Y$ of DG35 §1 at finite cutoff. Given $e=(Y,X_{-1},X_1)$, their law is $p_e\,d\nu$ with $\nu$ product probability Haar, $p_e=\prod_j h_{ej}$ and $|h_{ej}-1|\le\delta_j<1$. This is the sole channel input, from [BL27](independent27.md), [BL27D](independent27-dense.md) and [SC35 §3](contraction35.md). Put
$$
 s_j=\delta_j^2/(1-\delta_j^2),\qquad s=\sum_j s_j,\qquad q=1+s .
$$
Suppose $F(Y,H)$ in stationary $L^2$ is orthogonal in **that norm** to all functions of $Y$ and fewer than $k$ distinct records, $1\le k\le r$. Equivalently, all the corresponding conditional expectations of $F$ vanish. There are absolute $c,C>0$ such that
$$
 k\ge C q\log^2(2+q)
 \quad\Longrightarrow\quad
 \|\Pi_\rho F\|_2\le \rho^{-1}\|\mathbb E[F\mid e]\|_2
 \le \rho^{-1} C e^{-c\sqrt{k/q}}\|F\|_2 .                         \tag{1}
$$
Indeed $\|PF\|\le\|\mathbb E[F\mid e]\|$ by conditioning down to $X_{-1}$. The proof also applies to graph-only $F(H)$ orthogonal to all tests of fewer than $k$ records for the actual graph marginal. In that case keep $Y$ inside the exterior $e$ but perform no preliminary conditioning on $Y$. No spatial independence of exterior data is used.

Consequently, in the record space the conditional expectation of **every** unit slow vector onto $(Y,H)$ is within the right-hand error of the closed span of the low tests, by adjointness. The graph-only version gives the corresponding approximation on $H$. For the straight grid of DG35 §3, $s=O(r\beta^{-K/2})$, so any $k\gg(1+r\beta^{-K/2})\log^2(3+r\beta^{-K/2})$ suffices. For $n=\exp(c\beta+o(\beta))$, $c>0$, this permits $k=o(r)$ if $K>4$. This degree counts active records, with unrestricted angular resolution on each. The conclusion can be vacuous when this threshold exceeds $r$.

## 2. A scalar analytic estimate

Fix $Y$ when present, with the actual conditional exterior law. Suppress this parameter. Write $\bar p=\mathbb E_e p_e$. Normalize $F$ and any exterior test $Q(e)$ to unit norm in their actual laws, put $g(H)=\mathbb E[Q\mid H]$ and define the polynomial
$$
 A(z)=\langle F,T_zg\rangle_{L^2(\bar p\nu)},\qquad
 T_z=\prod_j [E_j+z(I-E_j)],
$$
with $E_j$ Haar averaging in coordinate $j$ and the second slot linear. The expansion has a zero of order at least $k$ at zero since each coefficient of degree $l$ is a sum of functions of $l$ coordinates. All the spaces have equivalent norms at fixed cutoff by the positive finite density bounds. No such equivalence constant is charged below. The target pairing is $A(1)$.

In $L^2(h_{ej}\nu_j)$ split off the constant line from its orthogonal complement. The one-coordinate factor has matrix
$$
 \begin{pmatrix}1&(1-z)b_j\\0&zI\end{pmatrix},
 \qquad \|b_j\|^2=\int h_{ej}^{-1}d\nu_j-1\le s_j ,
$$
by the secant bound on the reciprocal. On input $(a,v)$, apply Cauchy to the first component with squared input norm $|a|^2+(1-|z|^2)\|v\|^2$ and add $|z|^2\|v\|^2$. Multiply over coordinates, then mix over $e$ to get
$$
 \|T_z\|_{L^2(\bar p\nu)}\le
 \exp\!\left(\frac{s}{2}\frac{|1-z|^2}{1-|z|^2}\right),\qquad |z|<1 .
$$
For $0<\omega<\pi/2$, take $w=(1-z)/(1+z)$ in the sector $|\arg w|<\omega$. The ratio in the exponent equals $|w|^2/\operatorname{Re}w\le\sec^2\omega\,\operatorname{Re}w$. Multiply $A(z)$ by $\exp(-s\sec^2\omega\, w/2)$. This gives a bounded analytic function of modulus at most one, vanishing to order at least $k$ at $w=1$. Set $p=\pi/(2\omega)$. The principal power $w^p$ maps the sector onto the right half-plane. The disk Schwarz lemma with multiplicity gives
$$
 |A(z)|\le e^{s\sec^2\omega\,\operatorname{Re}w/2}
 \left|\frac{1-w^p}{1+w^p}\right|^k .                              \tag{2}
$$

## 3. A direct endpoint estimate

For $0<t<1$ put $u=t/(2-t)$. Already
$$
 |A(1)|\le
 e^{s\sec^2\omega\,u/2-2ku^p}
 +\sqrt{e^{st}-1}+\sqrt{st}.                                      \tag{3}
$$
To see this, compare $T_{1-t}$ to the product noise $U_e$ that independently resamples each coordinate with probability $t$ from its own $h_{ej}\nu_j$. At fixed subset $S$ of resampled coordinates the two averaging operators differ in $L^2(p_e\nu)$ by norm at most
$\sqrt{\prod_{j\in S}(1+s_j)-1}$, by bounding the norm of the difference of the two representing vectors on $S$. Average in the subset and use Jensen to get the middle error. With $D_j^e=I-E_j^e$ for conditional-coordinate averaging $E_j^e$ under $h_{ej}\nu_j$, orthogonal product expansion gives
$$
 \|(I-U_e)g\|_{p_e}^2\le t\sum_j\|D_j^e g\|_{p_e}^2
$$
since $(1-(1-t)^d)^2\le td$. The averaged $j$th term is at most $s_j$. In fact given all other coordinates let $g_0$ be their posterior mean of $Q$, and write $d_j=\mathbb E[h_{ej}\mid H_{\ne j}]$ as a density in coordinate $j$. Then
$$
 g-g_0=\mathbb E[(Q-g_0)(h_{ej}-1)\mid H_{\ne j}]/d_j .
$$
Integrate the squared bound by Cauchy against $d_j\,d\nu_j$, using $\int d_j^{-1}d\nu_j\le(1-\delta_j^2)^{-1}$. This proves the assertion since $D_j^e g_0=0$ and $D_j^e$ is a contraction. Combine these errors with (2) at $z=1-t$.

In particular (3) by itself proves vanishing when $k/[q\log^2(2+q)]\to\infty$. Take $\omega=\pi/2-1/[4\log(2+k)]$, $t=1/\sqrt{kq}$. Then $p-1=O(1/\log(2+k))$, $u^p\gtrsim t$ and $q\log^2(2+k)=o(k)$. The latter follows by writing $\log(2+k)\le\log(2+q)+\log(k/q)$ when $k\ge q$.

## 4. Exponential endpoint accuracy

Here are details improving (3) to (1). For a subset $S$ of size $l$ the mixed projection satisfies
$$
 \mathbb E_e\left\|\prod_{j\in S}D_j^e g\right\|_{p_e}^2
 \le 9^l(l!)^2\prod_{j\in S}s_j .                                  \tag{4}
$$
Fix $H_{S^c}$, denote posterior averaging over $e$ given these coordinates by $M$, and for $B\subseteq S$ put $h_B=\prod_{j\in B}h_{ej}$, $d_B=M h_B$, $r_B=M(Qh_B)/d_B$. Write
$r_B^*=\sum_{C\subseteq B}(-1)^{|B|-|C|}r_C$. Thus $r_B=\sum_{C\subseteq B}r_C^*$. Taking the alternating sum of $d_B r_B=M(Qh_B)$ over $B\subseteq S$ gives
$$
 \sum_{C\subseteq S}r_C^* M\left(h_C\prod_{j\in S\setminus C}(h_{ej}-1)\right)
 = M\left(Q\prod_{j\in S}(h_{ej}-1)\right).
$$
Isolate $C=S$. By induction,
$|r_S^*|d_S\le 3^l l!(M|Q|^2)^{1/2}\prod_{j\in S}\delta_j$.
The constant starts at one and obeys the majorization
$1+\sum_{i<l}\binom li3^i i!\le 3^l l!$ for $l\ge1$, by division and the exponential series. Integrate against $d_S\,d\nu_S$ using $\int d_S^{-1}d\nu_S\le\prod_{j\in S}(1-\delta_j^2)^{-1}$ by Jensen. Since $r_S=g$ and every other term of $r_S^*$ omits a coordinate of $S$, the projection on the left of (4) kills those terms. Its norm is at most one for each $e$. This proves (4).

Write $D_j=I-E_j$, $D_S=\prod_{j\in S}D_j$ and $D^e_S=\prod_{j\in S}D_j^e$. With an absolute $C_0$ we claim
$$
 \left\|\sum_{|S|=m}D_S g\right\|_{\bar p}
 \le C_0^m m! q^m,\qquad m\ge1 .                                   \tag{5}
$$
Expand $D_j=D_j^e+B_j$, with $B_j=E_j^e-E_j=B_jD_j^e$ of norm $\le\sqrt{s_j}$. For fixed $b$ group terms using $B$ on a subset $J$ of size $b$ and $D^e$ on a disjoint subset $U$ of size $m-b$. By Cauchy in $J$ the squared norm of this group, averaged over $e$, is at most
$$
 \frac{s^b}{b!}\sum_{J,U,V}\mathbb E_e\|D^e_{J\cup U\cup V}g\|_{p_e}^2 ,
$$
where $V$ has the same restrictions as $U$. This uses the exact inner product of the two commuting orthogonal projections applied to $g$. For union size $l$ there are at most $4^l$ assignments per union, since membership is in $J$, in $U$ alone, in $V$ alone, or in both $U,V$. By (4) the last sum is at most $\sum_{l=m}^{2m-b}36^l l! s^l$. Use $b+l\le2m$, $(2m)!\le4^m(m!)^2$, and sum the square roots over $b$. This proves (5).

For $1-t\le y\le1$, $0<t\le1/4$, the identity
$$
 T_y^{(m)}/m!=y^{-m}T_y\sum_{|S|=m}D_S
$$
follows by product differentiation. Thus Taylor expansion of $A$ about $1-t$ through order $m-1$ has error at $1$ at most
$e^{st/2}(2 C_0 q t)^m m!$.

Take $\omega$ as in §3. On $|z-(1-t)|\le t/8$, one has $t/4\le|w|\le t$ and $|\arg w|\le\pi/6$ by the triangle inequality on numerator and denominator. Since $p<3/2$, $\operatorname{Re} w^p\gtrsim t^p$. From (2) and $|1-v|^2/|1+v|^2=1-4\operatorname{Re}v/|1+v|^2$ it follows that
$$
 |A(z)|\le \exp(C_1 st\log^2(2+k)-c_1 k t^p).
$$
Choose a sufficiently small absolute $\epsilon>0$ first, then $m=\lfloor\eta\sqrt{k/q}\rfloor$ with $0<\eta<1$ small, and $t=\epsilon/(mq)$. Increase the threshold constant in (1) so $m\ge1$. The Taylor error is $\le e^{\epsilon/2}(2 C_0\epsilon)^m$. Also $t\ge\epsilon/k$, so $t^p\ge c_\epsilon t$. The threshold implies $k\ge C_2 q\log^2(2+k)$ for any required fixed $C_2$ after enlarging its constant, by the logarithm comparison in §3. The disk supremum is therefore at most $\exp(-c_2 k t)$. Cauchy's derivative bounds make the Taylor polynomial at $1$ at most $8^m\exp(-c_2kt)$, which is $\le e^{-m}$ upon taking $\eta$ small since $kt\ge\epsilon m/\eta^2$. This proves (1) by duality with $Q$ and integration in $Y$ when present.

## 5. Failure of a literal Bernoulli tail and the size of the necessary degree

Use a fair hidden sign $B$ and three conditionally independent signs $X_j$ of density $1+\delta B X_j$ relative to fair signs. Let $F=X_1X_2X_3/\bar p$. It is orthogonal in the true law to every test of at most two signs. Directly, $\bar p=1+\delta^2\sum_{i<j}X_iX_j$ and
$$
 \frac{|\mathbb E BF|^2}{\mathbb E|F|^2}
 =\frac{4\delta^6(1-\delta^2)}{(1+3\delta^2)(1+2\delta^2)} .
$$
This exceeds the Haar bound $\delta^6$ for small positive $\delta$. The signs can equally be read as signs of quaternion real parts under Haar. This refutes transfer of the identical bound from product-channel assumptions alone. The [finite diagnostic](smoothing35.py) checks the formula, the analytic estimate and both endpoint costs on finite channels.

For a larger control let $M$ go to infinity and choose an injective binary linear code $b\mapsto (v_i\cdot b)_{i=1}^M$ of dimension $d=\lfloor M/4\rfloor$ and minimum distance $>M/16$. Choose $a$ outside the sums of at most $\lfloor M/64\rfloor$ vectors $v_i$. Both choices exist for large $M$. Independent uniform columns send each nonzero message to fair independent bits. Union bound the forbidden weights by $2^{d-M+M H_2(1/16)}<1$, then count the forbidden sums by $2^{M H_2(1/64)}<2^d$. Here $H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$ and the binomial bound follows by weighting the lower tail with Bernoulli parameter $x$.

Take uniform hidden message $b$, test $Q=(-1)^{a\cdot b}$ and, at each position $i$, take $R=\lceil1024/\delta^2\rceil$ conditionally independent quaternion records of Haar density $1+\delta(-1)^{v_i\cdot b}\operatorname{Re}H$, with $0<\delta\le1/2$. All records are independent given $b$. The posterior $F=\mathbb E[Q\mid H]$ is orthogonal in the actual norm to all tests on fewer than $k=1+\lfloor M/64\rfloor$ records. Their likelihoods involve only characters from the selected columns' span. Yet the message is decoded with error tending to zero. Maximize the sum of real parts weighted by the proposed code signs. For each wrong message at least $MR/16$ independent true-signed real parts, in $[-1,1]$ of mean $\delta/4$ by spherical symmetry, would have to sum to a nonpositive number. Hoeffding's bound and a union bound give error $\le2^d\exp(-MR\delta^2/512)$. Thus $\|F\|^2\to1$ by optimality of conditional expectation in squared error, and $|\mathbb E[QF]|/\|F\|\to1$. Here $s\asymp M$ uniformly even if $\delta\to0$. A linear scale in $s$ is necessary in this channel class.

These controls are abstract normalized observation laws. Neither realizes the microscopic Wilson transfer. The argument above allows the same exterior to carry arbitrary latent data, as in [BL27Q](independent27-chi.md). It leaves open the logarithmic loss, the prediction from the exceptional low-degree tests, and the components of a slow vector invisible to $(Y,H)$, including paths whose individual increments must be resolved. No control of the full vacuum complement, construction, matching or physical energy edge follows.

# TL104. Exchanging two conditional Wilson paths after a stationary endpoint subtraction

20 December 2026 UTC. Working proof from the slow-sector branch at c4445f5e. Same-lineage result, independent verification open. No empirical or framework inputs. Use the ordinary isotropic four-dimensional Wilson SU(2) model with probability Haar, plaquette cost $1-\operatorname{Re} U_p$ (quaternion real part), coupling $\beta>0$, periodic spatial side $s$, $V=s^3$, $N=3V$. Write $A$ for the unprojected symmetric temporal-gauge crossing, $T$ its gauge projection, $\lambda=\|T\|=\|A\|$, and $r_1$ for the norm of $T/\lambda$ off its simple vacuum.

**Claim.** Given the inputs specified below, along every sequence $\beta\to\infty$, $s/\beta^{1/3}\to\infty$,
$$
                  -\log(1-r_1)=o(V).                              \tag{1}
$$
This improves the terminal bound of [TW97b (15)](improved97b.md). It still permits a collapsing level. All little-oh statements in the proof are uniform over the two nodal laws and over such sequences. Set $b=\beta^{1/3}$, $K=\lfloor c b\rfloor$, first taking the sequence limit at fixed small $c>0$, then $c\downarrow0$. Thus $o_c(1)$ means a bound with iterated upper limit zero.

## 1. The two inputs to the exchange

If $r_1<1/2$ there is nothing to prove. Split a real unit eigenvector at $r_1$ into nonnegative unit nodal parts $h,g$ with disjoint supports and opposite coefficients. Take continuous everywhere invariant representatives via the eigenfunction equation and the continuous gauge-projected kernel. Both parts occur by orthogonality to the strictly positive vacuum. Positivity gives $\langle h,A h\rangle,\langle g,A g\rangle\ge r_1\lambda$. Indeed the eigenvector is invariant and $A$ agrees there with $T$. The same argument applied at any integer $j$ gives
$$
             \langle h,(A/\lambda)^j g\rangle\le 1-r_1^j,          \tag{2}
$$
using the smaller of the two coefficient ratios. The cost of a tiny nodal part thus causes no loss.

Use [TW97b §§1,7,8.3](improved97b.md) for **each** part $h$ with $c_h=\langle h,Ah\rangle$, consecutive law $h(x)A(x,y)h(y)/c_h$, row law $\mu_h=hAh/c_h$ (pointwise product), path action $H$ including $\beta$ and half endpoint weights. Its reversible stationary chain has conditional path entropy minus expected action $j(\log c_h+D_h)$ over $j$ steps, with $D_h=D(\mu_h\Vert h^2)\le\log2$. Indeed the identity follows by telescoping the conditional densities, and the upper bound per step $\log\lambda$ follows by testing against the vacuum Markov chain. All entropies use Haar. The zeros of $h$ are harmless since $Ah$ is strictly positive on a compact space and $h$ bounded. The TW97b moment and mean estimates there require only $c_h\ge\lambda/2$, nonnegativity, and this stationary chain, without a pointwise comparison of $\mu_h$ with $h^2$. Specifically the fourth moments of face chords are $O(\beta^{-2})$ and temporal displacements at lag $j$ have fourth moment $O(j^2/\beta^2)$. Also, with $w(X)=\inf_u\sum_e |1-X_e^u|^2$ over vertex gauges,
$$
 E w(X)\le CV/b^2,\qquad E H(B_{0:K})\le CV .                     \tag{3}
$$
Here $X=X_0$, $z_j=\sqrt\beta\log(X_j X^{-1})$ linkwise, $m_j=E[z_j\mid X]$, $B_j=\exp(m_j/\sqrt\beta)X$. Use TW97b §8.3 once at a fixed small absolute multiple of $b$ and then restrict the same conditional mean to a prefix. Its gauge can depend on the initial row since the mean is equivariant. The same estimates hold for $g$.

The second input is the lower pressure bound
$$
 \log\lambda\ge N\log[d(2\pi)^{3/2}]
       -\tfrac12\sum_{i=1}^{3N}\omega(\sigma_i^0)-o(V/b),\quad
 d=(2\pi^2\beta^{3/2})^{-1},\quad \omega(t)=2\operatorname{asinh}(t/2),    \tag{4}
$$
where $\sigma_i^0$ are the singular values of the identity spatial curl including zeros. Indeed $V^{-1}\log\lambda\ge p_\infty$ by doubling each spatial side repeatedly in a periodic partition function, taking the time limit or spatial limit via the elementary $O(\beta/u)$ time-boundary error at period $u$. In each doubling the trace of a positive power at twice the length is at most its square. Use [IP103i (1)](interface103i.md), or the weaker $O(\log^{5/2}(2\beta)/\sqrt\beta)$ bulk error of [WP99](winding99.md) with its bulk input. The Riemann-sum error is $O(1/s)$ per site by Lipschitz continuity, using the multiplicities of TW97b §8.1.

## 2. A stationary endpoint correction

Use TW97b §§2–4 linearization about the **constant** row $X$. Let $a=(\sqrt\beta(X_p-1))_p$, $L$ be the spatial chord derivative for left logarithmic increments, $L_*$ the full space-time derivative (including temporal differences and spatial half weights). Write
$$
 Q(z)=\tfrac12\sum_{j=1}^K\|z_j-z_{j-1}\|^2+
        \tfrac12\sum_{j=0}^K w_j\|a+Lz_j\|^2,\quad z_0=0,
$$
where $w_j=1$ except $w_0=w_K=1/2$. Take a fixed real polynomial $P\ge0$ on the common squared spectral interval $[0,C_0]$ with
$$
 0\le t^2P(t^2)\le \sinh\omega(t).
$$
It can approximate the upper bound arbitrarily well away from zero, e.g. first use $\sqrt{1+x/4}/\sqrt{x+\epsilon}$ and approximate this strictly positive function from below uniformly by polynomials. Define $U_X(v)=\langle v,P(LL^*)v\rangle/2$, and
$$
 Q^+(z)=Q(z)+U_X(a+Lz_K)-U_X(a).
$$
Although the subtraction can be large on one path,
$$
             E[Q^+(z)-Q(z)]=o(V)                                 \tag{5}
$$
at fixed $P,c$. Indeed $U_{X_K}(a(X_K))$ has the same mean as $U_X(a)$. Both functionals are gauge invariant by conjugating each face at its base. The Taylor remainder in $a+Lz_K$ has squared expectation $O(V K^2/\beta)$, and the exact terminal curvature has second moment $O(V)$. For the change of $P(LL^*)$ expand each fixed power along bounded-length incidence paths. Every changed coefficient is bounded by $C_P$ times a sum of finitely many terminal link displacements. Their second norms are $O(\sqrt{K/\beta})$, while the curvature factors have bounded fourth norms. This proves (5) without a uniform-in-space small-field assumption.

Let $F^+(X)$ be the free-terminal centered Gaussian log integral including $NK\log d$ using the quadratic part of $Q^+$, $\gamma^+$ the corresponding probability and $D$ the average conditional divergence of $y=z-m$ from it. The endpoint addition to the precision is positive. For every fixed $c$, $P$ can be chosen with
$$
             E F^+(X)\le K\log\lambda + C V c^2 +o(V).             \tag{6}
$$
Here and below the constants outside fixed-polynomial remainders are absolute. To prove this, first omit the terminal addition. TW97b (5) bounds the change from identity by $CK^2 E w(X)\le C V c^2$. At singular value $t>0$, the scalar path precision for the free terminal has determinant $\cosh(K\omega)$, and terminal variance $\tanh(K\omega)/\sinh\omega$. This follows by solving the tridiagonal recurrence with initial value zero and last diagonal $\cosh\omega$, or expanding the last row. At zero these are $1,K$. Thus relative to the linear-in-$K$ right side of (4), the identity integral has an excess $\frac12\sum_i\log(1+\tanh(K\omega(\sigma_i^0)))$. The terminal addition at $X$ subtracts
$$
    \tfrac12\sum_i \log(1+r(t_i)\tanh(K\omega(t_i))),\quad
    r(t)=t^2 P(t^2)/\sinh\omega(t),\quad r(0)=0 ,
$$
where $t_i$ are singular values of $L$. After a minimizing gauge, its squared Hilbert-Schmidt difference from the ordinary curl is $O(w(X))$. Hence the expected empirical integrals, divided by $V$, of any fixed continuous function of singular values agree up to $o(1)$, by polynomial approximation in $t^2$ and telescope of traces. The summand here converges uniformly to $\log(1+r(t))$ since $r(0)=0$. Nonzero identity singular values below $\delta$ number at most $CV\delta^3$ by Fourier counting. Take $\delta^3\le c^2$ and $1-r(t)\le c^2$ on $[\delta,\sqrt{C_0}]$ to obtain (6). No missing determinant from the longitudinal modes is required.

For clarity, on a mode $t>0$ write $u_j=(a+Lm_j)_i/t$ in left singular coordinates. A one-step contribution to $Q^+(m)$ is
$$
  (1-r)q(u,v)+\tfrac12 r e^\omega(v-e^{-\omega}u)^2,
 \quad q(u,v)=\tfrac12(v-u)^2+\tfrac14t^2(u^2+v^2).                \tag{7}
$$
This follows by adding $r\sinh\omega(v^2-u^2)/2$. The left kernel of $L$ contributes constant magnetic action and the right kernel only temporal action. In particular $Q^+\ge0$. The condition $r\le1$ has to hold even on singular values not present on the identity background.

The conditional entropy argument of TW97b (10), centering $Q^+$ exactly, now gives
$$
 D+E Q^+(m)\le E F^+(X)-K\log\lambda+K\log2+o(V)
                                      + E[Q(z)-H(X_{0:K})].
$$
Here (5) has been used, and the log Jacobian of the exponential chart after removing $d$ is nonpositive. In this formula
$$
 |E[Q(z)-H(X_{0:K})]|\le D/2+C V c^{3/2}.                         \tag{8}
$$
We give details reusable in the exchange. On each face write its scaled chord as $a_*+L_*m+L_*y+\beta^{-1/2}P_2(z,z)+\mathcal R$ as in TW97b (8), where the constant temporal chords are zero. The squared whole nonlinear remainder has expectation summed over all faces $O(VK^3/\beta)$ by (3)'s fourth-moment estimates. Its cross term with the deterministic conditional part has magnitude $O(V c^{3/2})$ by Cauchy, since $E Q(m)\le CV$ by (3) and the same remainder bound. The cross term of $L_*y$ with the third-order remainder costs $O(VK^3/\beta)$ by the local cubic remainder bound and fourth moments. The same bounds cover $|\mathcal R|$ in the cross term even on large logarithms by the global estimate there.

For the remaining cubic, TW97b §4's rotations apply with $\gamma^+$. Here are the needed checks. Each coordinate of a Gaussian $G$ with that law has variance at most $K$ by comparison with independent increments. The covariance of $L_*G$ has norm at most one. Each entry of $E[(L_*G)G^*]$ has absolute value $O(1)$ by the scalar proof of TW97b (6). On spatial modes the original upper on variances persists by precision order and Cauchy. For temporal differences the positive point-source solution acquires the additional nonnegative last diagonal $t^2P(t^2)$, so the sum of the nonnegative mass terms, including this last term, is still at most one, and every difference bounded by one. At zero mass use ordinary increments.

With $X$ fixed adjoin two independent $G$ samples, independent of $y$. Rotate the three columns orthogonally with coefficient $1/\sqrt3$ for $y$ in each output $w_i$. Relative to independent reference Gaussians the divergence stays unchanged. Thus $E\|E[L_*w_1\mid X,w_2,w_3]\|^2\le2D$, by the conditional entropy inequality against Gaussian linear exponentials. For any local bounded bilinear coefficients in the last two slots, the expected contraction of $L_*w_1$ with $P_2(w_2,w_3)$ is bounded by $C\sqrt{D V K^3}$. Expanding leaves $3^{-3/2}$ times the desired all-$y$ contraction by centering and independence. For the terms with one $m$ in the last two slots rotate $w_\pm=(y\pm G)/\sqrt2$, giving twice the cross contraction plus the pure Gaussian term. The former has the same bound and the latter costs at most $CVK^{3/2}$ by the covariance bound and $E\sum|m_{j,e}|\le CVK^{3/2}$. The two-$m$ term vanishes. Multiply by $\beta^{-1/2}$ and apply Young's inequality. This proves (8), hence
$$
           D+E Q^+(m)\le C V c^{3/2}+o(V).                        \tag{9}
$$

For any fixed $0<\alpha<1$, (7) implies
$$
       E H(B_{\lfloor\alpha K\rfloor:K})\le CV c^{3/2}+o(V).       \tag{10}
$$
Indeed modes with $r\le1/2$ pay half the ordinary cost. For the others $t\ge t_0(P)>0$. Put $\rho=e^{-\omega}$, write $u_j=\rho^j u_0+\sum_{i=1}^j\rho^{j-i}e_i$, $e_i=u_i-\rho u_{i-1}$. The second term has sum of $q$ at most $C\sum e_i^2$ uniformly in $t$, since $t/(1-\rho)$ is bounded, and its differences have convolution norm at most two. The first term contributes $o(V)$ in expectation on this suffix by the fixed spectral cutoff, exponential decay and $E\|a\|^2\le CV$. Return to the nonlinear mean with squared error $CVc^3$. All fixed-cutoff errors here are taken before $c\downarrow0$.

## 3. Smoothing and a short path to a common row

Two refinements of (3) are essential:
$$
   E w(X)=o(V/b^2),\qquad
   E\max_{j\le K}\sum_e |B_{j,e}-X_e|^2=o_c(V K/\beta).            \tag{11}
$$
For the first choose a row $U$ in the middle half of the mean path minimizing $Y(U)=\sum_{p\text{ spatial}}|1-U_p|^2/2$. By (10), $E Y(U)\le (C c^{3/2}+o(1))V/(\beta K)$. TW97b §9 with length comparable to $s$ gives $w(U)\le C\sqrt{VY(U)}+CV/s^2$. By telescoping the temporal chords in (3),
$$
 E w(X)\le C(c^{1/4}+c+o(1))V/b^2 .
$$
The left side is independent of $c$, proving the first assertion. For the second split the temporal displacement at $\lfloor\alpha K\rfloor$. Its squared cost is bounded by $C(\alpha+c^{3/2}+o(1)) VK/\beta$ by (3),(10) and Cauchy. Send $\alpha$ to zero afterwards. In particular $E\max_{j\le K} w(B_j)=o_c(VK/\beta)$.

We need the following deterministic refinement of [TW97b §9](improved97b.md). For integer $1\le l\le c_*s$ with small absolute $c_*$, a row $U$ has a gauge and a path from that representative to identity in $l$ steps with
$$
 \max_j\sum_e|1-U_{j,e}|^2\le C(w(U)+l^2Y(U)),\quad
 H(U_{0:l})\le C\beta(w(U)/l+lY(U)).                              \tag{12}
$$
The change from §9 removes its background cost $V/l^3$ when the initial row is already close. Here is the proof.

Start in a minimizing gauge for $w$. Use the radii $R_x\le l$ and transported paths of TW97b (9.2)–(9.3) with $K=l$. On $R_x<l$ alone the disjoint-ball count gives $\sum R_x^{-4}\le C Y$, with no term for other sites. Thus $\sum_{R_x<l}R_x^{-2}\le C l^2 Y$. Write $P_{xz}$ for those transports, $b_x(z)=(1-2d(x,z)/R_x)_+$, $f_x$ the unit coefficient row of §9, and
$$
 t_x=\sum_z b_x(z)P_{xz}/\sum_z b_x(z),\quad
 h_x=(1-2|t_x|)_+,\qquad
 F_x=(t_x,h_x f_x)/\|(t_x,h_x f_x)\| .
$$
The denominator is bounded below by an absolute constant. Put $D_{xy}=\|F_x-U_{xy}F_y\|$. We claim
$$
 \sum_e D_e^2\le C(w+l^2Y),\qquad
 \sum_e D_e^4\le C(w/l^2+Y).                                      \tag{13}
$$
Indeed normalization costs a bounded factor and $D_{xy}$ is bounded by a constant times $|t_x-U_{xy}t_y|+h_x\|f_x-U_{xy}f_y\|$. The transport differences in either comparison, with the smaller of the two weights, are bounded by $C\sum_{a\le R}\sqrt{Y_x(C_1 a)/a}$ for dyadic $a$, $R=R_x$, exactly by the rounded-strip count of TW97b §9 and Cauchy for the normalized first-power weights. For bounded $R$ below the counting threshold and $R<l$ use $C/R$ instead. The fourth-power sum of those strip terms is $O(Y)$ by the last two inequalities of §9.1 (the radius term is separate). Their second norm is at most $C\sum_{a\le l}a\sqrt Y\le Cl\sqrt Y$, by bounded multiplicity $C a^3$ at scale $a$. The changes in normalized scalar weights cost $C/R$ by the same cutoff estimate and are paid for at $R<l$ or a neighbor with radius $<l$.

On a pair of full radii $l$, put
$$
  A_x=l^{-3}\sum_{d(x,z)\le l/2}|1-P_{xz}|^2 .
$$
Then $h_x^2\le C A_x$. In the scalar-weight comparison for $t$ subtract $1$ from both $P_{xz}$ and $U_{xy}P_{yz}$, since the two weight changes have equal total positive and negative mass. More explicitly the excess weights on the two sides are bounded by $Cl^{-4}$ on $O(l^3)$ sites and their common mass by $C/l$. Thus their cost squared is bounded by $C l^{-2}(A_x+A_y+|1-U_{xy}|^2)$, and their fourth power by this times $C/l^2$. The same bounds cover $h_x$ times the scalar-weight cost for $f$. For bounded full $l$ one can directly use $|1-t_x|^2\le C A_x$ and the single edge chord. The sum of $A_x$ over full radii is at most $C l^2 w$, by telescoping each length-$O(l)$ path, Cauchy, and translation of the same rounded path for each fixed offset (enlarge the sum to all starting sites). This proves (13).

Use the projected Gaussian gauges and variable-duration exponential path of TW97b §9.2 with coefficient rows $F_x$, including one independent Gaussian for their common first coordinate. The inverse third moments used there remain valid. In expectation the maximum squared link sum is $O(\sum D_e^2)$, temporal unscaled action $O(l^{-1}\sum D_e^2)$ and spatial unscaled action $O(lY+l\sum D_e^4)$. Equation (13) and a simultaneous choice give (12). All deterministic selections used below can be made measurable, for example by finite-dimensional compactness and nested dyadic cells on the closed set satisfying (12). The bounds themselves involve continuous $w,Y,H$.

## 4. The two crossed path integrals

Choose common deterministic integers $i\in[K/5,K/3]$, $j\in[3K/4,K]$ such that for both nodal laws and $a=i,j$,
$$
 E Y(B_a)\le (C c^{3/2}+o(1))V/(\beta K).
$$
Average the sum for the two laws in (10). Take $l=\lfloor K/8\rfloor$. Sample independent initial rows $X$ from $\mu_h$, $Y$ from $\mu_g$ and the conditional $g$-chain from $Y$, denoting its rows by $Y_n$ and its mean path by $B^g_n$. The $h$-mean path $B^h$ is a function of $X$. Use the **random** gauges of the proof of (12), independently at $B_i^h$ and $B_j^g$, denoted by $u,v$. Their Gaussian seeds are independent of the initial rows and chain. Start in the minimizing gauges before applying the Gaussian projection. In these two frames concatenate

* $(B_n^h)^u$ through $i$,
* the $l$-step path to identity from that representative, enough identity rows for padding, then the reversed $l$-step path to $(B_j^g)^v$.

Write $C$ for this length-$j$ path, $B_n=(B_n^g)^v$, $Z_n=Y_n^v$. Then
$$
       E H(C)\le E H(B^h_{0:j})+o_c(V).                            \tag{14}
$$
Indeed use (11) and the **expected** bounds in (12) on the two joining paths. The half weights agree under concatenation. For the actual trial history use
$$
        Z'_n= Z_n B_n^{-1} C_n,\qquad 0\le n\le j                  \tag{15}
$$
linkwise, and apply $u^{-1}$ as a vertex gauge to every row. Thus its first row is precisely $X$, its last row a gauge transform of the original $Y_j$. It need not have the conditional law of a Wilson bridge. For fixed $X,Y$ and seeds, each of the $j$ changes to later rows preserves product Haar exactly. The kernels in the reference integral are evaluated on this new history. In particular there is no conditional draw at a prescribed common terminal, no assumption that the new rows are independent under the two endpoint factors, and no division by a rare terminal probability.

We claim
$$
  E[H(Z')-H(Z)]=E[H(C)-H(B)]+o_c(V).                              \tag{16}
$$
Here $Z'$ denotes (15) before the common final gauge, which leaves the action unchanged. We prove (16) carefully since bounding either uncentered action costs order $KV$.

### Fluctuation cost in the changed frame

Let $y,m$ be the $g$-chain centered logs and means, in frame $v$ (left increments transform by conjugation at the base vertex). In conditional arguments include $X,Y$ and the seeds. Relative entropy against the accordingly rotated $\gamma^+$ on the whole length $K$ is still $D$ after averaging, because the additional data are independent of the chain given $Y$. In particular the original unrotated path is independent of the projection seeds given the two starts. Every Gaussian estimate in §2 applies to restrictions to $0:j$, including the half weight at $j$. For $D_0=B$ or $C$, the random path is linkwise
$$
   \exp((m_n+y_n)/\sqrt\beta)\exp(-m_n/\sqrt\beta)D_{0,n}.
$$
Expand the scaled face chord about $D_0$. Its linear part is $L_{D_0}y$, and the quadratic has only $yy,ym,my$ terms with bounded local coefficients since at $y=0$ the product is exact. Taylor's remainder bounds are those of TW97b (8) with $|m|+|y|$. As in (8) above, the squared nonlinear error costs $O(V c^3)$, its cross term with the constant chords costs $O(V c^{3/2})$ by (14),(3), and the third-order cross with the linear part costs $O(V c^3)$.

Write $L_0$ for the space-time derivative at the constant background $Y^v$, and $\Delta=L_{D_0}-L_0$. We need
$$
 E\|\Delta G\|^2\le C V c^3+o(V),\qquad
 E\sum_{p,e}|\Delta_{p,e}|\le CV c^{3/2}+o(V).                     \tag{17}
$$
The sum here and below includes time and the boundedly many real components. Entries are bounded by a constant times the sum of incident link distances from identity in the two backgrounds, by differentiating the quaternion products. The following estimate is why the projection seeds were retained. For each background link and time let $a_{n,e}$ denote its squared distance from identity averaged over the seeds **only** at fixed $X,Y$. Then for each background
$$
                    E\sum_{n,e} a_{n,e}^2\le C V K^3/\beta^2
                                + C(c^{3/2}+o_c(1))V/\beta .        \tag{18}
$$
For each anchor and its taper, §3's inverse-moment calculation bounds $a_{n,e}$ by $C D_e^2$ from (13), uniformly even at time zero. The corresponding sum is at most $CK E(Y(B_a)+w(B_a)/K^2)$ for $a=i,j$. For the other mean rows and the original row add the squared distances to the anchor in the ungauged frame. Their fourth powers have sum at most $CV K^3/\beta^2$ by the fourth moments of $m_n$ and $m_a$. This proves (18). It does **not** require the inverse fourth moment of a four-dimensional Gaussian.

For use in (17), the $o_c(1)$ term in (18) can be bounded by an absolute constant. By (11) and the second-moment part of (12), $E\sum a_{n,e}\le C VK^2/\beta$ in the iterated regime. Cauchy gives the second estimate of (17), and the first estimate by the variance bound $K$. For $y$, the lengths of its link entries are independent of the projection seeds conditional on $X,Y$ and the original path. Average the coefficients first, then apply Cauchy to (18) and $E\sum|y_{n,e}|^4\le CVK^3$. This gives the following bound:
$$
                  E\|\Delta y\|^2\le C V c^{3/2}+o(V).             \tag{19}
$$
A direct fourth-moment estimate with a fixed projected gauge could lose a logarithm.

Replace $L_{D_0}y$ by $L_0y$ in the cubic cross term at a cost $o_c(V)$ by (19) and the squared nonlinear bound. Now the rotations of §2 give $o_c(V)$ for that cubic since $D=o_c(V)$ by (9). In the squared linear part, (19) controls the square of the difference. For the remaining mixed term use the same two-column rotation, conditionally on the initial rows and seeds:
$$
 E\langle L_0y,\Delta y\rangle
   =2E\langle L_0w_+,\Delta w_-\rangle+E\langle L_0G,\Delta G\rangle .
$$
The first term costs at most $2\sqrt{2D E\|\Delta w_-\|^2}$ by the Gaussian entropy inequality. The last costs $O(E\sum |\Delta_{p,e}|)$ by the covariance estimate in §2. All these bounds are $o_c(V)$. The same remaining term $E\|L_0 y\|^2/2$ cancels between the two histories. This proves (16).

### Entropy and removal of both initial costs

Write $S_h,S_g$ for the Haar entropies of the two stationary row laws. Condition on the starting $Y$ and the independent seeds, leaving $X$ random. The entropy of the trial path including its initial row is then $S_h$ plus the conditional entropy of $Y_{1:j}$ given $Y$, by the triangular Haar-preserving construction (15). The two endpoint factors have expected logarithms $-(S_h+D_h)/2$ and $-(S_g+D_g)/2$ after averaging, since $g$ is invariant and $Y_j$ has its true stationary law. Apply the entropy lower bound on the **same** integral $\langle h,A^j g\rangle$ separately for each conditioning value, then average. By the chain identity in §1 and (14),(16),
$$
 \log\langle h,(A/\lambda)^j g\rangle
  \ge (S_h-S_g)/2 + E H(B^g_{0:j})- E H(B^h_{0:j})-o_c(V).          \tag{20}
$$
The omitted $O(j+1)$ is $o(V)$. Reverse $h,g$ in the entire construction using the very same $i,j$. Symmetry identifies the left sides, while every displayed right-hand term reverses sign. Average the two lower bounds and apply (2). Since $\log j=o(V)$, this proves (1).

## 5. What (1) tests

For every $\epsilon>0$, eventually $r_1\le1-e^{-\epsilon V}$. If $R=T/\lambda$, $f$ is centered and $R^w f\ne0$, its normalized return at any further $k$ steps is at most
$$
 \frac{\langle R^w f,R^k R^w f\rangle}{\|R^w f\|^2}
             \le \exp(-k e^{-\epsilon V}).
$$
Here $w$ is arbitrary and the space is the entire vacuum complement. Equivalently, at spacing $a$ the smallest physical energy is at least $e^{-\epsilon V}/a$. The terminal period of [PE97a §6](period97a.md) can now be taken with log length $o(V)$ by $\operatorname{Tr}R^k-1\le\exp(CV\log(2\beta)-(k-2)(1-r_1))$ for $k\ge2$, using TW97b §7. Nothing bounds the earlier signed costs in that test.

For example take $\beta=s$, $a=s^{-1/2}$ and two signs with symmetric Markov eigenvalues $1,e^{-a m}$. At $ak\to T>0$ the centered return is $e^{-akm}$ after every wait. Both $m=1$ and $m=e^{-\sqrt V}$ pass (1), with opposite limiting answers. Tensor with another independent sign at energy one and let a probe have squared weights $1,\delta$ on the unit and slow lines. For fixed $\delta>0$ any prior wait tending to infinity in physical units concentrates on the slower line at fixed cutoff. Taking $\delta$ to zero first would miss it. At the physical period of [GA30 (5)](activation30.md) one added two-level line costs at most $\log2$ in log heat, whereas the zero-oscillator-removed massless Bose gas has order $(as/\log(as))^3$ modes of bounded energy times that period. These controls change the law. A uniform physical gap, nonzero matching, totality and continuum vacuum simplicity remain open.

The averaging in (20) is deterministic. One direction of its trial law uses two independent starts, one conditional path and two independent projection seeds (one extra Gaussian quaternion and one per vertex in each). The two auxiliary Gaussian columns in (8) are fresh given the same start. Repeating the trial with fixed starts estimates a conditional quantity only. For an integrable score of variance $\sigma^2$ and independent complete repetitions, $\lceil\sigma^2/(\eta\delta^2)\rceil$ repetitions suffice for absolute error $\delta$ at failure probability $\eta$ by Chebyshev. No uniform variance, sample generator for nodal laws, or affordable relative error is asserted. The [finite checks](theta104.py) and [output](THETA104.txt) use exact identities and finite floating-point controls.

## 6. Primary steps and decision

I continued [the earlier reading](reading-alpoge.md), [TC103 §6](theta103.md) and [PM97b](permutation97b.md). The two arithmetic sources are separate.

* Levent Alpöge with Claude, [November outline](https://alpo.ge/remark.pdf#page=4), p. 1, p. 3 n. 4, p. 4 items 8–10, 12, 14–16. A chain of about $\sqrt X$ theta lifts gives multiplicity, with norm, level and divisibility costs, a common Bessel period and further averaging over characters. In the [November mirror][nov], Formalism/SharpRestriction/GrowthBounds/MultisetValuation/YEPEComm.lean 131–185 assumes preservation of integral elements, an intertwining and a duplicate-free list. It commutes the complementary factors onto the previous input and charges an inverse prime power to the selected entries at each stage.
* In that mirror under Development/AbelianVarietyTheory/Proofs, DecoratedLatticeProofs/IteratedThetaUnfoldingOfDoubleStepLastTwoSteps.lean 27–43 uses a separate terminal law after moving a right translate into the lift. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–40 alternates two nonvanishing transfers after a bottom input, using even length at the end. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 124–149 uses **one** finite coefficient list for all indices, retains the $c_V c_K c_K$ factors, exchanges two sums and applies vanishing at each argument. This conditional argument alone does not prove unweighted character independence.
* Separately, Alpöge, an anonymous collaborator and Claude, [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [December mirror][dec], M29208.lean 19–39 distinguishes arbitrary prime sets from a displaced cutoff. M56340 18–35 invokes five inputs for an error $C\ell^{2c+8}/m$. M62381 21–52 uses a further scale input, the ceiling of $\sqrt x$ and $\delta<1/2$ to absorb logarithms. M98999 46–110 controls omitted primes by $12\log(4)X/Z$ and displacement by $12\log(4)(X-x')/x'$. M13249 24–37 composes the dependencies. No archive comparison or Lean replay here.
* Multiplicity alone misses the hidden line. Here each lift is a change of the trial path keeping the same crossing integral, and reusing one period in (20) eliminates the two unmatched initial costs. The duplicate degrees of the three-copy calculation are charged by relative entropy. No arithmetic divisibility was imported. Next seek cancellation of the remaining action **difference** in (16), including the two taper costs. An absolute $o(V)$ error is still much larger than a logarithmic cost.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

# GD119. A finite Wilson heat test using ordinary link derivatives

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, singular119. Same-family working arguments. Independent and formal checks open. No continuum gap or interacting matching is proved.

Use [AP118](packing118.md)'s pure isotropic 4D Wilson SU(2) law, Haar probability, plaquette cost $\beta(1-\operatorname{ReTr}U/2)$, $\beta>0$, spatial side $s\ge4$, $V=s^3$. The full transfer $R$, with both spatial halves and the time-link integration, has true top one. Write $Z_j=\operatorname{Tr}R^j$, $G_j=\log Z_j$. On the genuine $s^3\times L$ circle let $\mathcal E_L(F)=E\sum_e|\nabla_eF|^2$, counting **all** links in unit round quaternion metrics. Write $\rho_L$ for its first nonconstant Rayleigh infimum on gauge invariants, $N_L(a)$ for the number of eigenvalues through $a$ there including the constant. The smooth strictly positive density on the compact product gives the usual discrete spectrum, also after restriction by gauge averaging. These eigenvalues describe a classical gradient form. They are different from the transfer energies.

## 1. A count and the late test

For any even $L\ge4$, integer $1\le b\le L$ and $a>0$, put
$$
 d=\frac{Z_{L-1}-Z_{L+1}}{Z_L},\qquad
 N_L(a)\ \ge\ Z_L\left(1-bd-\frac{16\beta d}{ba}\right),\quad
 1-Z_L^{-1}\le bd+\frac{16\beta d}{b\rho_L}.                 \tag{1}
$$
For instance, if $Z_L\ge 3/2$ and $d\le1/12$, choosing $b=\min(L,\lfloor 1/(6d)\rfloor)$ gives $\rho_L\le C\beta d(d+1/L)$. No stationary row law occurs in (1). A small upper on the classical eigenvalue is a necessary consequence of a persistent heat with small decrease.

Keep the open early assumption $G_{2d_0}\le S^{\delta+o(1)}$ of [LT118](late118.md) with $2d_0/m\sim C\log S$, $S=m^{11}$. Take even $L\sim m S^a$, $0<a<19/44$, $a+\delta<39/55$. One sufficient late input, still open, is
$$
          \rho_L\ge c\beta (m S^\chi)^{-2},\qquad
             0\le\chi,\quad \chi+\delta<a .                     \tag{2}
$$
Indeed convexity of the log heat gives $\Delta=G_{L-1}-G_L\le G_{2d_0}/(L-2d_0)$ and $d\le e^\Delta-e^{-\Delta}$. Take $b=\lceil m S^\chi\rceil$ in (1). Then $Z_L-1\le S^{\chi+\delta-a+o(1)}$ and LT118's late premise follows by retaining two levels. For example $\delta=1/4$, $a=2/5$ and $\chi=1/10$ fit. With the remaining inputs there this supplies the conditional bound after every wait. This is a different sufficient test with a smaller exponent range than using a known first excited transfer bound directly.

### Proof of (1)

Let $A(z,x)=c M(x)e^{-\beta|z-x|^2}$ in the $12V$ ambient real coordinates, $M$ the spatial half weight. Use Lebesgue measure in $z$ and row Haar in $x$. Choose $c$ so $A^*A$ is the temporal-gauge transfer divided by its top. Completing the square gives the crossing $e^{-\beta|x-y|^2/2}$. The strictly positive top is invariant by uniqueness. For vertex averaging $Q$ put $B=AQ$, $C=BB^*$, so $B^*B=R$ by equivariance. $C$ has the positive spectrum of $R$, is a contraction and has a nonnegative kernel invariant in each variable.

On the actual path put
$$
 W_t=(X_t+g_tX_{t+1})/2,\qquad z_t=W_t+G_t/(2\sqrt\beta)
$$
using the true time links $g_t$ to transport the next row and independent standard normals $G_t$. The $z$ density is $\prod_t C(z_t,z_{t+1})/Z_L$. Indeed the conditional normal inserts $A(z_t,X_t)A(z_t,g_tX_{t+1})$. Time-link integration averages the second factor over the row orbit, and the incoming averaged factor at each row allows averaging the first there as well. This uses distinct time links on all bonds. The constants cancel on the circle.

Set $J=C^L$, $v(z)=C^{L/2}(z,\cdot)/\sqrt{J(z,z)}$, a unit vector in the auxiliary Lebesgue space. Then
$$
 E\,v(z_0)\otimes v(z_0)=J/Z_L,\qquad
 D=1-E\langle v(z_0),v(z_1)\rangle\le d .                       \tag{3}
$$
For the second formula integrate $1-J(z,w)/h(z,w)$ against $C(z,w)C^{L-1}(w,z)/Z_L$, where $h=\sqrt{J(z,z)J(w,w)}$. This integrand is in $[0,1]$. Replacing $C^{L-1}$ by $J$ in the numerator costs at most $Z_{L-1}-Z_L$ before division. Indeed $C^{L-1}-J$ is positive semidefinite, so its absolute kernel is dominated by the product of the square roots of its diagonals, and $\|C\|=1$. For the remaining term use $J(1-J/h)\le h-J$ and $\int Ch\le Z_L$, $\int CJ=Z_{L+1}$.

At lag $k$ the cost is at most $kD$. For each scalar component $v_i$, the correlation is $\operatorname{Tr}(M_{v_i} C^k M_{v_i} C^{L-k})/Z_L$, where $M_{v_i}$ denotes multiplication. Expansion in a full eigenbasis gives nonnegative weights times $r_p^k r_q^{L-k}$, convex on the integer interval including the endpoints with $0^0=1$. Sum components and use the first secant. This retains all cyclic correlations.

Write $u(W_t)=E[v(z_t)\mid\text{path}]$, $U=b^{-1}\sum_{t=0}^{b-1}u(W_t)$. By conditional independence of the added noises and Cauchy, $1-E\|u\|^2\le D$. Consequently
$$
 E\,U\otimes U\preceq J/Z_L,\qquad
 E\|U\|^2\ge 1-\frac{D}{b}-\frac{b^2-1}{3b}D\ge1-bD,\qquad
 \mathcal E_L(U)\le 16\beta D/b .                              \tag{4}
$$
The first bound uses Jensen twice. The second sums the lag estimates. For the third, differentiating the Gaussian convolution and using Bessel on the first Hermites gives $E\|\nabla u\|_{\rm HS}^2\le 4\beta(1-E\|u\|^2)$. Each spatial row meets at most two terms, each with derivative factor $1/2$, giving total squared spatial cost at most the sum of ambient costs before division by $b^2$. Each time-link derivative meets six spatial edges. Cauchy over those six, orthogonality of the three unit tangent directions on each edge and counting both ends give at most $6\cdot 2/4=3$ times the same sum. Each component of $U$ is gauge invariant by isotropy of the noise and invariance of $v$.

The squared sum of projection norms of the components on a rank-$n$ subspace is at most $n/Z_L$ by the first bound in (4), taking the two products of the component map in opposite order. Above $a$ the squared sum is at most $\mathcal E_L(U)/a$. This proves (1), using the constant alone and the gap for its last inequality.

## 2. A count without a small slope

Let $N_L^{\rm all}$ count the classical gradient eigenvalues in all gauge sectors. With $\Delta=G_{L-1}-G_L$, for even $L\ge4$ one has
$$
  Z_L\le 2 N_L^{\rm all}(64\beta\Delta)
          \binom{12V+\lfloor64\Delta\rfloor}{\lfloor64\Delta\rfloor}.   \tag{5}
$$
In particular the extra log price is $\log 2+O(\Delta\log(2+V))$. This bound still needs the actual classical count.

Keep $Y=z_{L/2}$ and the transported pair $D_0=(x,x')=(X_0,g_0X_1)$. Then $I(Y;D_0\mid z_0)\le2\Delta$. Here is the [TS48](tensor48.md) cancellation with this different pin. Write $f_y(x)=(BR^{L/2-1})(y,x)$, $h_y(z)=C^{L/2}(y,z)=\int A(z,x) f_y(x)dx$. The joint density of $z_0,Y,x,x'$ is
$$
         A(z_0,x)A(z_0,x') f_Y(x) f_Y(x')/Z_L .
$$
This follows by integrating both remaining arcs. Give the reference conditional law of $x,x'$ at $z$ two iid factors $A(z,x)\psi(x)/a(z)$ where $\psi$ is the unit positive Perron row and $a=A\psi$. The mean divergence of the actual posterior given $z,Y$ against this reference bounds the conditional information from above by the chain rule. It equals
$$
  2E\log\frac{f_Y(x)a(z)}{\psi(x)h_Y(z)}
     \le 2\log(Z_{L-1}/Z_L).
$$
Indeed integrating $x'$ cancels $h_Y(z)$, integrating $z$ gives $A^*a=\psi$, and $\int f_y(x)^2 dx\,dy=Z_{L-1}$.

Let $W_\tau=W_0+\sqrt{\tau/(4\beta)}\,G$, $0<\tau\le1$, where $G$ is an independent standard normal. Let $v_\tau(w,y)=\sqrt{p(Y=y\mid W_\tau=w)}$ using Lebesgue densities. These are unit vectors. At $\tau=1$ they equal $v$ from (3). At every smaller variance their mean outer product has norm at most $1/Z_L$. In fact couple to the last observation by independent additional noise. Conditional Cauchy bounds each kernel entry of the earlier mean outer product above by the corresponding last entry, and both kernels are nonnegative. This argument gives operator norm control, without a claim of positive semidefinite order.

The Gaussian relative-entropy derivative gives
$$
 \int_0^1 E\|\nabla v_\tau(W_\tau)\|_{\rm HS}^2\,d\tau
 =2\beta\,[I(Y;W_{0+})-I(Y;W_1)]\le4\beta\Delta ,
$$
where $I(Y;W_{0+})$ means the one-sided limit. Indeed differentiating the conditional and marginal output densities by $\Delta_{\rm Euclidean}/(8\beta)$ and integrating by parts gives minus the mean squared posterior log gradient divided by $8\beta$. Passing first from positive variances is justified by bounded input and Gaussian tails. Data processing and the conditional information bound give the inequality.

Choose a variance with mean derivative cost at most $4\beta\Delta$. On the product of the ordinary path and an independent $12V$-normal use path energy plus $\beta$ times normal energy. By the spatial and time-link count in (4) and $\beta\tau/(4\beta)\le1/4$, the total energy of the components of $v_\tau(W_\tau)$ is at most $17\beta\Delta$. Their squared norms sum to one. Thus the rank through $64\beta\Delta$ on this product is at least $Z_L/2$. Hermite degree $j$ costs $\beta j$, so the rank is bounded above by the right side of (5) without its factor two. The independent normal need not preserve gauge invariance at a fixed value, hence the all-sector count.

## 3. Stationary path and each individual transfer level

At fixed spatial size use the actual stationary path of $b$ consecutive bonds, including its Perron endpoints. Write $\rho_{b,j}^{\rm st}$ for its $j$th gradient level on gauge invariants, ordered upwards starting with the constant at zero. For each positive excited transfer eigenvalue $r_j$, ordered downwards with the same convention,
$$
 \rho_{b,j}^{\rm st}\le
 \frac{16\beta r_j(1-r_j)/(1+r_j)}
 {2r_j^2/(1+r_j)+2\sum_{k=1}^{b-1}(1-k/b)r_j^{k+1}},
 \qquad
 \limsup_{b\to\infty}\rho_{b,j}^{\rm st}
 \le 4\beta(1-r_j)^2/r_j .                                       \tag{6}
$$
The quotient decreases on $(0,1)$ by cancelling $r/(1+r)$ top and bottom. The second bound is also valid with the limsup of ordinary periodic levels as the circle length tends to infinity at fixed spatial size. This does not assert convergence jointly in volume.

To prove this, use the temporal-gauge Perron transform $P$ on $\psi^2dx$, restricted to gauge invariants, and [OM42](outside42.md)'s stationary single-bond conditional independence of $X,Y$ given the noisy midpoint $z$. For centered $f$ in the span through level $j$, put $F(z)=E[f(X)\mid z]$, $u_f(W)=E_G F(W+G/(2\sqrt\beta))$. Then $\|F\|^2=\langle f,Pf\rangle$, and the two endpoint predictions of $u_f$ are $Pf$. Projecting $u_f$ onto sums of endpoint functions gives $h(X)+h(Y)$ with $h=(1+P)^{-1}Pf$. Its squared norm is $\langle f,2P^2(1+P)^{-1}f\rangle$. The ambient squared gradient thus costs at most $4\beta\langle f,P(1-P)(1+P)^{-1}f\rangle$ by Gaussian Bessel. At positive lag $k$, the covariance of two copies of $u_f$ is exactly $\langle f,P^{k+1} f\rangle$ by the two predictions and the Markov property. Summing $b$ consecutive copies, the energy divided by $b$ is bounded above by the numerator form in (6) and the variance divided by $b$ below by its denominator form. The latter is strictly positive for nonzero $f$. Min-max gives (6), including multiplicities. For the periodic assertion first use these same finitely many tests on a fixed interval. Their means, Grams and gradient Grams converge as the outer arc grows by the simple Perron projection in trace norm. Only then let $b$ grow.

Writing $\rho$ for a positive common lower bound on the first classical levels along arbitrarily long periods at that fixed spatial size, (6) gives $-m\log r_1\ge 2m\,\operatorname{arsinh}\sqrt{\rho/(16\beta)}$. The corresponding transfer norm bound holds on the whole centered space after every wait by the spectral theorem. In particular a bound of order $\beta/m^2$ on these classical levels would suffice for a uniform physical decay rate. Neither this lower bound nor the matching follows here. The observed finite table of [STEP117i](step117i.md) recovers $r_j$ up to its stated additive error. No ratio at an exponentially small leading singular value is estimated from an absolute singular-value approximation alone.

### A fixed interval after any wait

For any centered unit survivor $f=P^w g/\|P^w g\|$ at a nonnegative integer wait $w$, take $b\ge1$, $k=\lfloor b/2\rfloor$, $q=\|P^b f\|^2$ and $U=b^{-1}\sum_{t=0}^{b-1}u_{P^k f}(W_t)$. Then
$$
 \|U\|^2\ge q,\qquad \mathcal E_b^{\rm st}(U)\le
          \frac{4\beta}{b^2}(1-q),\qquad
 q\le \left(1+\frac{b^2\rho_{b,1}^{\rm st}}{4\beta}\right)^{-1}.       \tag{7}
$$
Indeed each diagonal term of the averaged covariance dominates the spectral power with exponent $2k+2\le2b$, and each term at positive lag $j<b$ is the power at $2k+j+1\le2b$. All dominate $q$. For the energy use
$$
  r^{2k+1}\frac{1-r}{1+r}\le \frac{1-r^{2b}}{4b}.
$$
This follows from $\sum_{i=0}^{2b-1}r^i\ge 2b r^{b-1/2}$ and $2\sqrt r\le1+r$. The last inequality in (7) needs only a Rayleigh lower bound on these sums, with the stationary marginal on this interval. It needs neither a gradient bound on the initial reading nor control of its supremum. Taking $b\sim mt$ for one fixed $t>0$, a uniform lower bound $c\beta/m^2$ would give a strict contraction on every centered survivor after every wait. This stationary interval has the true Perron endpoint factors. An arbitrary pinned interval or a short ordinary circle does not supply that lower bound.

### Controls and source scope

With only spatial derivatives in the open temporal gauge in (6) the factor four disappears from the proof. A real Gaussian row chain with kernel proportional to $\exp[-\beta\cosh(e)(x^2+y^2)/2+\beta xy]$ has Perron regression $r=e^{-e}$ and stationary covariance $r^{|k|}/(2\beta\sinh e)$. The variance per bond of a long sum of rows tends to $r/[\beta(1-r)^2]$. The inverse covariance on an ordinary circle has eigenvalues $2\beta(\cosh e-\cos p)$, so the squared rate is sharp in this comparison. Taking $e=h/m$ gives a positive physical edge for $h>0$, while $h\downarrow0$ defeats a uniform lower bound of order $\beta/m^2$. Independent species multiply $Z_L$ while the gap stays the minimum. A single classical gap alone need not bound the heat at a fixed shorter length.

Compare Hao Shen, Rongchan Zhu and Xiangchan Zhu, [Theorem 1.4, Corollary 4.4 and §4.3](https://arxiv.org/pdf/2204.12737), for small coupling, and Jack Piazza and Hao Shen, [Theorem 1.1, pp. 1–2 and §6](https://arxiv.org/pdf/2610.35286), for all fixed couplings in **two** dimensions. Their $N\beta_{\rm src}\operatorname{ReTr}$ convention at $N=2$ has $\beta_{\rm src}=\beta/4$ here. No metric constant or weak-coupling 4D premise is imported. The second paper uses a block-boundary disintegration. The independent interiors survive in four dimensions, but the induced boundary interaction has not been controlled here. Other direct inputs and contrasts are [SG34](score34.md), [OM42](outside42.md), [TS48](tensor48.md), [NE49](noise49.md), [TN51](tensor51.md) and [LT118](late118.md). Main code searches for Wilson Perron Poincare, Langevin transfer, midpoint Poincare and stochastic quantization Wilson, and an open PR search for Wilson Perron Poincare returned no matches.


[Finite controls](singular119.py) in Python 3 sum the full binary joint law with alternating factors, check the frame and both arc lengths and compare Gaussian chain energies to the projected estimate. Replacing the opposite arc by one step less fails the normalization check. These do not establish any of the missing lower bounds.

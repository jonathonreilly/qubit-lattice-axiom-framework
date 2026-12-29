# MD275. A reversible evolution of the complete pair of Wilson displays

29 December 2026 UTC. Working argument on [DC271 §§1–3](critic271.md), [TE274 §1](end274.md) and [DR275 §2](display275.md). [Finite controls](motion275.py), [source comparison](sources275.md). No phase, empirical or arithmetic premise. The evolution below changes the observation only.

## 1. Two bounds at the true thermal marginal

Use ordinary four-dimensional isotropic pure SU(2) Wilson theory with probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Use both spatial half actions, integrated time links, $R=T/\|T\|$, $Z_j=\operatorname{Tr}R^j$, $G_j=\log Z_j$ and $\Delta_j=G_{j-1}-G_j$. Use the same spatial cube of side $s=2M$, $8\mid M$, and the same $\beta\ge2$ at every tested period $8\mid j$, $M/2\le j\le M$. Write $n=12s^3$. Take the opposite full-precision outputs of DC271 on the $j$-circle, with common marginal $p=p_j$. Relative to $p\otimes p$ their density is $h(z,w)^2$, $h\ge0$. As an integral kernel on $L^2(p)$,
$$
                 \|h\|_{\rm HS}=1,\qquad \|h\|_{\rm op}=e^{-G_j/2}.
$$
In fact conjugating by $\sqrt{dp/d\gamma}$ gives the kernel $Q^{j/2}/\sqrt{Z_j}$ relative to standard Gaussian probability $\gamma$ by DR275 §2. This is the full kernel with the gauge projection.

Write $\mathcal E_A(h)=\int |\nabla_z h|_A^2\,dp(z)dp(w)$ using a positive matrix $A=A(z)$ and $|v|_A^2=v^\top A v$. Set $d=j/2$, $f(x)^2=R^{j-1}(x,x)$, $K$ the unprojected half kernel normalized by $\sqrt{\|T\|}$ as in DR275 and
$$
 \pi_z(dx)=\frac{f(x)K(x,z)\,dx}{(K^*f)(z)},\qquad
 g_x=\frac{(R^{d-1}K)(x,\cdot)}{f(x)},\quad
 m_z=E_{\pi_z}g_X,\quad \alpha_z=\|m_z\|_{L^2(\gamma)}^2,\quad
 \Sigma_z=\beta\operatorname{Cov}_{\pi_z} X .
$$
Here $X$ is the whole quaternion row. The auxiliary posterior $\pi_z$ need not be the actual one. Then
$$
 \boxed{\quad
 \mathcal E_I(h)\le\sqrt{n\Delta_j},\qquad
 \mathcal E_A(h)\le\Delta_j
 \quad\text{for } A(z)=\alpha_z (I+\Sigma_z)^{-1}.
 \quad}                                                             \tag{1}
$$
For the first assertion, differentiate the log likelihood of $D_\beta$ given the opposite display $W$. The score difference from its unconditional density is
$2\sqrt\beta(E[X\mid D_\beta,W]-E[X\mid D_\beta])$ by exchange of the two adjacent rows $X,U$ in their common temporal frame. Differentiating the square root divides that score by two. At $t=\beta$ the endpoints are conditionally iid given $D_\beta,W$. Thus $\mathcal E_I(h)=\beta c$ for the $c$ of TE274 §1, where the residual coupling vanishes. Its bound $(\beta c)^2/n\le\Delta_j$ gives (1).

For the second assertion write $H_z=h(z,\cdot)\sqrt{dp/d\gamma}$. By DR275 §2, the $g_x$ and $H_z$ are unit vectors, $H_z=m_z/\sqrt{\alpha_z}$, and
$$
 dp(z)=Z_j^{-1}(K^*f)(z)^2\alpha_z\,d\gamma(z),\qquad
 E_p(1/\alpha_z)=\langle f,R_0 f\rangle/Z_j\le e^{\Delta_j}.          \tag{2}
$$
Here $R_0=KK^*$ has norm one. Differentiating $m_z$ gives the composition of
$v\mapsto\sqrt\beta\, v\cdot(X-E_{\pi_z}X)$ into $L^2(\pi_z)$ and
$b\mapsto E_{\pi_z}[b(X)(g_X-m_z)]$ into $L^2(\gamma)$. Precomposing the first map with $(I+\Sigma_z)^{-1/2}$ gives norm at most one. The second has squared Hilbert–Schmidt norm $1-\alpha_z$. Normalizing $m_z$ costs at most $1/\sqrt{\alpha_z}$ in the derivative, so
$$
 \mathcal E_A(h)\le E_p(1-\alpha_z)
      \le E_p[-\log\alpha_z]\le\Delta_j .
$$
The factor $\alpha_z$ can be omitted at the cost of replacing this bound by $e^{\Delta_j}-1$. Compare the different stationary spherical estimate in [CR58 §1](critic58.md). There is no assumption on the largest covariance eigenvalue here.

These bounds use the original normalization. At fixed size even the second matrix is smooth and uniformly positive. Indeed the positive continuous Gram kernel $\langle g_x,g_y\rangle$ has positive minimum on the compact pair of rows. This bounds $\alpha_z$ below for all $z$. No uniform minimum across cutoffs is asserted. The trace of $\Sigma_z$ is at most $3\beta s^3$. For either choice let $P_t=\exp(-tL)$ be the reversible semigroup for the closure of $\int|\nabla v|_A^2\,dp$ on compactly supported smooth functions. Local positive smooth bounds give closability by distributional differentiation. Smooth contractions decrease the energy, and cutoffs tending to one with gradients tending uniformly to zero give conservativity since $A\le I$. Thus $P_t$ is Markov, including on densities. The same cutoff and local approximation place $h$ in the two-coordinate form domain by (1). This argument only uses finite-dimensional forms at each cutoff.

## 2. A common random time and a subdensity

Let $b=\mathcal E_A(h)$. For $\tau>0$ choose one time $T$ independent of the displays, with cumulative probability on $[0,\tau]$
$$
 F(t)=H(\sqrt{t/\tau})/H(1),\qquad
 H(u)=\int_0^u\frac{1-(1-v)^4}{v}\,dv
       =4u-3u^2+\tfrac43u^3-\tfrac14u^4,\quad 0\le u\le1 .
$$
This uses the December project-zeros profile of [M40988](sources275.md). Its derivative on the unit interval is a decreasing sum of four powers of $1-u$, starting with the zeroth power. Thus $F(t)\ge\sqrt{t/\tau}$. Given $T$, act on the two original outputs by **independent** copies of $P_T$. Forget $T$. Both marginals are still $p$ and the density and information are
$$
 k=E[(P_T\otimes P_T)h^2],\qquad D_j(\tau)=\int k\log k\,d(p\otimes p).
$$
This is a single joint experiment. The time is shared, the transition randomness is separate. It need not be implemented by quadrature over a continuum. For instance replace $T$ by its rounding down on any fixed time grid, retaining an atom at zero. The same lower bounds hold, although the upper sought on the resulting information may be harder.

For every $0<u\le\tau$ there is a number $w\le1$ with
$$
 \boxed{\qquad
 w\ge F(u)e^{-4ub},\qquad
 D_j(\tau)\ge w(G_j+\log w)-h_2(w),\qquad
 h_2(w)=-w\log w-(1-w)\log(1-w).
 \qquad}                                                          \tag{3}
$$
To prove this, keep the **amplitude**
$$
 a=\sqrt{F(u)}\,E[(P_T\otimes P_T)h\mid T\le u] .
$$
Use the actual cumulative probability for a rounded clock. Then $a^2\le k$ pointwise by Jensen twice, and $\int a\le\sqrt{F(u)}e^{-G_j/2}$ by conservation and the operator norm on unit constants. Also $w=\int a^2\ge\langle a,h\rangle^2$. For fixed $t$, the spectral theorem on the product space and Jensen give
$$
  \langle h,(P_t\otimes P_t)h\rangle
     \ge \exp(-2tb)
$$
because the two energies are equal. This proves the first bound in (3). The probability density $a^2/w$ has divergence at least $G_j+\log(w/F(u))$ by Jensen applied to its affinity with $p\otimes p$. Splitting $k$ into this component of mass $w$ and a nonnegative remainder costs at most the binary mixing entropy. Equivalently integrate $k\log k\ge a^2\log a^2+(k-a^2)\log(k-a^2)$. This gives (3), even after dropping the gain $-w\log F(u)$. No assumption on small individual entries of the kernel is used.

Taking respectively $u=\tau$ and $u=\tau/(1+8\tau b)$ permits
$$
 w\ge e^{-4q},\qquad\text{or}\qquad
 w\ge e^{-1/2}(1+8q)^{-1/2},\qquad q=\tau b.                        \tag{4}
$$
The two choices need not give the same $w$. Keeping the subdensity before squaring pays the small-time probability **once**. Using independent clocks in the two coordinates would square that probability at this step. Simply averaging amplitudes over the entire time interval and squaring can incur the same loss.

## 3. Positive-density test at fixed scale

Take [UV235 §1](outside235.md)'s $\beta\asymp\log m$ with $M/m\to A_0\in(0,\infty)$. At each cutoff choose either column below, using the same choice for all periods:
$$
\begin{array}{c|cc}
 & \alpha_z(I+\Sigma_z)^{-1} & I\\ \hline
 \tau & \eta M & \eta\sqrt{M/n}\\
 (p_*,B) & (2,10^5\tau)&(4,10^{10}n\tau^2)
\end{array}
$$
Here $p_*$ is local to this argument. Let $L_*=21/200<\log(10/9)$. For every fixed $\eta>0$, if $G_M\ge L_*$, the number of admissible $j$ with $D_j(\tau)\le 1/10$ is at most
$$
 O(\log s)+\frac{B L_*^{1-p_*}}{1-2^{1-p_*}}.                       \tag{5}
$$
In particular, for either column, at least $M/32$ such periods for $\eta=10^{-8}$ suffice for $G_M<L_*$ eventually. More generally any fixed positive proportion suffices for all sufficiently small fixed $\eta$ depending on the proportion. These constants are conservative. With $A=I$, diffusion time is of order $1/s$, compared with an independent Gaussian variance increment of order $\sqrt{\log s}/s^{3/2}$ in DR275. The drift now uses the full thermal marginal. The second comparison is not an extension of the independent-noise interval.

**Proof.** At a successful period with $G_j\ge L_*$ one has
$$
                         q\ge 10^{-5}G_j^2 .                        \tag{6}
$$
Indeed $q\le10^{-4}$ would allow $w\ge1-4\cdot10^{-4}$ in (3). Then $w\log w\ge-(1-w)$ and $h_2(w)\le(1-w)(1-\log(1-w))$ give $D_j>1/10$ using $\log 2500<8$. This proves (6) up to $G_j=3$. For larger $G_j$ use the second choice in (4). Since $wG_j\le1/10+\log 2+1/e$ by (3), we have $G_j\le2\sqrt{1+8q}$, giving (6) there as well.

By (1) each success thus uses a decrement $\Delta_j\ge G_j^{p_*}/B$. Sort the successes by period into bins $b_0\le G_j<2b_0$ with $b_0=2^kL_*$, $k\ge0$. After the first success in a bin the remaining disjoint decrements there sum to at most $b_0$, by monotonicity. So the bin costs at most $1+B b_0^{1-p_*}$ successes. There are $O(\log s)$ occupied bins by $G_2\le C\beta s^3$ from [PS274 §2](sweep274.md). Sum the geometric series to obtain (5).

A bounded information input alone is insufficient. The comparison must force a strict loss. In (5) the crucial summability would also be lost at $p_*=1$. A fixed time with (4)'s first bound alone only gives a logarithmic lower on the price of a large $G_j$.

## 4. Independent draws, replication and adverse examples

For exactly sampled output pairs the information is the mean of $\log k$. There is a crude bounded range if the density can also be evaluated. Write $R^{d-1}(x,y)\in[l,u]$ pointwise with $0<l\le u$ and $u/l\le e^{C\beta s^3}$. This follows by bounding its first and last raw steps between $e^{-C'\beta s^3}$ and one, with the same integrated middle and Perron divisor. Hence $Q^d(z,w)$ lies between $l$ and $u$ times $(K^*1)(z)(K^*1)(w)$. The joint density relative to the product of the normalized squared factors lies between $(l/u)^2$ and $(u/l)^2$. Each marginal has the same bounds. Thus $|\log h^2|\le6\log(u/l)$ relative to the **actual** product marginals. A Markov average preserves that bound on the log of the density. By Chebyshev, $\lceil 36\log^2(u/l)/(\epsilon^2\zeta)\rceil$ independent trials suffice for absolute precision $\epsilon$ at failure probability $\zeta$ when the range is nonzero. This omits the costs of exact sampling and density evaluation. A random time shared by the two outputs must be drawn afresh in each trial.

Under independent replication use the product of the **individual experiments**, with fresh times, so information, log heat and total energy add. For $r$ copies the first bound in (1) becomes $\sqrt{rn\,r\Delta_j}$. The second applies blockwise with the individual $\alpha_z$. A single factor $\prod\alpha_z$ on every block instead would slow down even an unrelated copy. A shared time across experiments would also change the information. Conditional on one common time the joint law of $r$ pairs is a power, but after forgetting it the density is $E_T k_T^{\otimes r}$ rather than $(E_T k_T)^{\otimes r}$. The two differ whenever a bounded pair statistic has nonconstant conditional mean, by its second moment. No independent sample gain follows from that reuse.

As a discrimination test retain an additional factor's complete positive half-step readings and run the identity channel on those coordinates. Its energy price is zero and (1)–(5) still apply for a product with polynomially bounded $G_2$. Its marginal information adds at least its own $G_M$. A reversible bit with positive stationary weights and ratio $e^{-1/m^2}$ adds $\log2+o(1)$ however small the lighter weight. The six zero-mode-deleted unit momentum oscillators of [CR266](crit266.md) add at least $-6\log(1-e^{-\pi})+o(1)>\log(10/9)$ at $s=2M$. Thus the actual information criterion fails for both complete controls. More generally for any evolutions of these product controls meeting (1), even if the additional outputs also move, (5) precludes the stated number of successes at the chosen times. A fixed number of massive bits with ratios $e^{-b_0/m}$, $b_0>0$, instead contributes at most twice the sum of $\log(1+e^{-b_0 M/(4m)})$ by DC271 §2 and data processing. This is small at large fixed aspect. Ignoring a whole tensor factor at the outset would invalidate the kernel norm identity in §1.

**Decision.** The new estimate avoids a likelihood comparison between different volumes of Gaussian noise. It pays by using the true marginal drift and, for the longer time, its posterior metric. Test $D_j(\tau)\le1/10$ on $M/32$ periods first in the identity-matrix column, retaining the common time. In particular test the density with the contribution of short times included, before charging an independent time to each side. The time distribution by itself proves no upper on $D_j$. Keep the independent-noise test DR275 (2) if estimates of the marginal drift require the very information bound sought.

On [OR263 (1)](orbit263.md)'s inputs the successful test gives
$\|R_l^h v\|\le e^{-ch/M}\|v\|$ for every $l\ge2M$, all integral $h\ge0$, and every vector on the cutoff Perron complement, including any survivor normalized after any earlier wait. At $h=\lfloor mT_0\rfloor$, $T_0>0$, this would pass to a factor $e^{-cT_0/A_0}$ after the spatial limit at each cutoff and then the mesh limit on a common total matched completion with the corresponding centered Gram limits. The strict information upper, interacting total construction, unselected simple vacuum and physical gap remain open. No assertion for a general group or of independent verification.

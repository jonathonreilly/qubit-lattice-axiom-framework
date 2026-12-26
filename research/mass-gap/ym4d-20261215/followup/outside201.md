# EF201. Energy fluctuations at one ordinary period

26 December 2026 UTC. Use [TA200](thermal200.md) on the supplied isotropic four-dimensional pure Wilson SU(2) law with probability Haar and cost $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. Use its positive transfer $R$ with spatial half weights, integrated time links and actual Perron normalization on the support. Write $H=-m\log R$, $Z_v=\operatorname{Tr}e^{-vH}$, $G(v)=\log Z_v$, $\langle\cdot\rangle_v$ for this Gibbs state, and
$$
 J=\int_T^\tau(u-T)G''(u)\,du,\qquad G''(u)=\operatorname{Var}_u H .
$$
Take the heat moment and scaling assumptions of TA200, including $T/\log L\to C>0$, $\tau/T\to b>1$ and $n=L^{3+o(1)}$. The extra estimates below concern only equilibrium at a single period. No assumption on observations of successive activated states enters.

## 1. A choice independent of every mark

Write $d_u=\langle|H-\langle H\rangle_u|\rangle_u$. For mesh $h=1/m$ choose $v$ minimizing
$$
 K(v)=G(v)+G(v-2h)-2G(v-h)
$$
over periods in $[T+1,T+2]$ with $mv$ even. Then
$$
 K(v)\lesssim h^2 J,\qquad d_{v-h}
 \lesssim \sqrt J+hJ.                                             \tag{1}
$$
We use the middle period $v-h$ for §2 and the upper period $v$ for §3. Indeed each second difference integrates $G''$ against a tent of height $h$. The sum of the tents is at most $h$ and their supports have $u-T\ge1/2$ eventually. There are order $1/h$ candidates. For two independent energies $D,D'$ at the middle period, $\exp K=\mathbb E\cosh(h(D-D'))\ge\cosh(hd_{v-h})$ by Jensen. Inverting yields (1). At an arbitrary chosen cold endpoint one instead has
$$
 d_\tau\le 2(J+\log 2)/(\tau-T),
$$
since $J=\log\langle\exp((\tau-T)(H-\langle H\rangle_\tau))\rangle_\tau$, and exponentiating the positive part adds at most one to the expectation. For continuous powers, minimizing $G''$ on $[T+1,T+2]$ gives $d\le\sqrt J$. The corresponding match would have to cover those powers.

## 2. One signed equilibrium sum

At any of these chosen periods $u$, take the TA200 filters $B_i=\chi(\operatorname{ad}_H)M_i$, with $\chi$ smooth and supported compactly in $(e,E)$, $0<e<E$, and translates of a self-adjoint contraction $M$. Write $w_u=n^{-1}\sum_i\langle B_i^*B_i\rangle_u$. The multiplier acts on matrix entries with argument output minus input energy. Put
$$
 A_i=(e^{u x}\chi(x))(\operatorname{ad}_H)M_i,\qquad
 X=\sum_i(A_iB_i^*-B_i^*B_i).
$$
Then for every bounded $F$,
$$
 \langle XF\rangle_u=\sum_i\langle B_i^*[F,B_i]\rangle_u,\qquad
 \langle XX^*\rangle_u=\sum_i\langle B_i^*[X^*,B_i]\rangle_u.        \tag{2}
$$
Indeed $\rho_u A_i=B_i\rho_u$ entrywise and the trace is cyclic. These are bounded operators by Fourier integration against real time translates. For integer $k\ge0$ the inverse Fourier transform of the first multiplier has absolute integral with weight $(1+|t|)^k$ at most $C_k(1+u)^{k+2} e^{uE}$ by integration by parts, and the bound for $B_i$ has no $u$. In particular the right side for the square has **one** exponential factor, including for noncommuting operators. Bounding $\|X\|^2$ directly would incur two.

One may reduce the cost further. Partition energies into intervals $I$ of width at most a fixed $\Delta<e$, or use exact levels ($\Delta=0$). Let $\pi_I=\langle P_I\rangle_u$, $x_I=\langle XP_I\rangle_u/\pi_I$ on nonempty intervals. For the rates $a_{IJ}$ of [round 200 §1](sources200.md) computed at this same $u$,
$$
 x_I=\pi_I^{-1}\sum_J\pi_Ja_{JI}-\sum_Ja_{IJ},\qquad
 S_u=\sum_I\pi_I x_I^2\le\langle XX^*\rangle_u .                    \tag{3}
$$
Apply (2) to indicators, then Hilbert–Schmidt Cauchy on each block. In particular these numbers are real and centered. They involve just the net incoming minus outgoing probability per unit weight. No exact degeneracy, lower bound on a bin probability, or change of temperature inside a bin is needed.

For all $r>0$, with a constant $D_\chi$ bounding $\|B_i\|^2$,
$$
 (e-\Delta)(w_u-D_\chi d_u/r)
 \ \le\ (r+E+\Delta)\sqrt{S_u}/n .                                 \tag{4}
$$
Indeed replace every energy by the left endpoint of its interval, subtract the actual mean, and clip at $\pm(r+E+\Delta)$. Use this bounded function for $F$ in (2). Every transition contributes a nonnegative difference. From an input within $r$ of the mean the difference is at least $e-\Delta$. The excluded input weight costs at most $nD_\chi d_u/r$ by Markov. Apply Cauchy to (3) on the left of (2). This proves (4), also for intervals containing a single energy. Without clipping, for exact levels, one gets $n^2e^2 w_u^2\le S_u G''(u)$ by approximation.

Assume $J\le L^{\delta+o(1)}$, $\delta\ge0$, and test at $u=v-h$ only
$$
 S_u\le n e^{uE}L^{\kappa+o(1)},\qquad \kappa\ge0.                 \tag{5}
$$
Put $q=3-\kappa-CE$ and take $m\ge L^{a+o(1)}$, $a\ge0$. Then
$$
 \delta<\min(q,a+q/2)\quad\Longrightarrow\quad w_{v-h}\to0 .        \tag{6}
$$
Choose $r=L^\gamma$ with $\max(\delta/2,\delta-a)<\gamma<q/2$ in (1),(4). The continuous period version requires just $\delta<q$. At $u=\tau$ itself (5) suffices when $2\delta<3-\kappa-bCE$. The different exponents matter if information is available at just one endpoint.

One sufficient input for (5) with $\kappa=0$ is the following thermal estimate for marks on a grid with a bounded number of sites in each physical unit ball. At separation $\ell$ require
$$
 |\langle M_i(t_1)[M_j(t_2)M_j(t_3),M_i(t_4)]\rangle_u|
 \le L^{o(1)}(1+\ell)^{-5},\qquad \max_k|t_k|\le c\ell
$$
for fixed $c>0$, with real time translates and the bound uniform in all pairs and indicated times. In (2) expand only $X^*$ and integrate the four filters. Inside this range use the displayed estimate. Outside it use the trivial bound two and the fifth weighted integral of at least one filter. The cost per pair is at most $L^{o(1)}e^{uE}(1+\ell)^{-5}$, summable in three dimensions. This requires just four positions counted with repetitions in one thermal expectation. [SS136 (4)](match136.md) concerns vacuum products in a different order of limits. It does not establish this estimate for the lattice logarithm.

## 3. A row version without real-time continuations

Use $v$ of §1, $P=R$, $A=e^{-(v-2h)H/2}$, with $mv$ even so the half lengths are integral. Take real gauge invariant row multipliers $M_i$ of norm at most one, and define
$$
 Y=\sum_i M_i A[P,M_i],\qquad
 D(w,y)=-Y(w,y)/(AP)(w,y).
$$
Here $w,y$ are opposite rows of the ordinary circle of length $v$. Their joint density is $(AP)(w,y)^2/Z_v$. In ordinary integrations use the full time-link averaged kernels. They are positive and the multipliers preserve the gauge-invariant space. Equivalently, with $x$ the row one step before $y$ on the arm from $w$,
$$
 D(w,y)=\sum_i M_i(w)\big[\mathbb E(M_i(x)\mid w,y)-M_i(y)\big].
$$
In particular $D$ is bounded at each cutoff. Its second moment can be computed using both neighboring rows at $y$, one from each conditionally independent arm sharing $w,y$.

One has $\operatorname{Tr}AY=0$ by swapping energies, and
$$
 Z_v\,\mathbb E D=-\operatorname{Tr}(APY)
 =\sum_{i,f>d} A_d A_f(P_d-P_f)^2\|P^{H}_f M_i P^{H}_d\|_{HS}^2 ,
$$
where subscripts on $A,P$ denote eigenvalues and $P^H_d$ are spectral projections. Indeed the two orientations give the square. Normalize $\|\chi\|_\infty\le1$. As $A_d A_f(P_d-P_f)^2=e^{-vd} e^{-(v-2h)(f-d)/2}(1-e^{-h(f-d)})^2$,
$$
 n^2e^{-(v-2h)E}(1-e^{-he})^4w_v^2
 \le(\mathbb E D)^2\le (e^{K(v)}-1)\operatorname{Var}(D).           \tag{7}
$$
To prove the upper take the positive ratio $A(w,y)/(AP)(w,y)$ and divide by its mean $Z_{v-h}/Z_v$. Its variance is $e^{K(v)}-1$ and the expectation of its product with $D$ vanishes by the trace cancellation. Use centered Cauchy. There is no division by the varying vacuum weight.

Thus under the same heat bound $J\le L^{\delta+o(1)}$, when $h^2J=O(1)$ a sufficient condition at this **upper** period for $w_v\to0$ is
$$
 \operatorname{Var}(D)\le nh^2 L^{\kappa+o(1)},\qquad
 \delta<3-\kappa-CE .
$$
Indeed $e^{K(v)}-1\lesssim h^2J$ and the two factors $h^2$ pay for the fourth power. If $h^2J$ grows one must keep the exponential in (7). If only $O(nh)$ is known the test loses a factor $m$. The centered variance is important because the mean itself can be extensive. The Wilson upper at a matched interacting calibration is open.

For either test use one and the same chosen sequence for a total family. Under the thermal spectral identification of TA200 §3, at fixed positive times before taking late waits, the vanishing of all these filtered weights excludes the corresponding open positive interval. For instance (6) gives the edge $(3-\kappa-\max(\delta,2\delta-2a))/C$ if positive, with the same exponents for all needed filters. Arbitrarily small fixed overlaps count. Only after excluding other zero states on that same construction would this give contraction by the exponential of minus that edge times every fixed increment on the full vacuum complement after any wait. Row totality, thermal matching and simplicity are separate.

## 4. Controls and sources

* Independent bits of energy $\mu$ and unit raising marks have $\langle XX^*\rangle_u=n e^{u\mu}$, exactly. Repeating one bit $n$ times gives $n^2 e^{u\mu}$ with the same one-mark weight. For (7) use the row basis in which the bit mark is diagonal and $H$ has ground and excited vectors $(1,\pm1)/\sqrt2$. Writing $z=e^{-(v-2h)\mu/2}$ and $p=e^{-h\mu}$, the one-bit mean is $z(1-p)^2/(1+z^2p^2)$ and second moment $(1+z^2)(1-p)^2/(1+z^2p^2)$ from the two diagonal entries of $Y$ in the energy basis. Variances add across independent bits. These bits have $J\le n e^{-T\mu}$. A hidden static label leaves $J$ and all displayed one-system readings unchanged, with ratios taken almost surely within each common label. A decoupled bit of energy $L^{-2}$ adds at most $\log 2$ to $J$ while marks on the first system miss it. Under the chart inputs the massless Wilson power calibration has $J$ of order $(L/T)^3$ by TA200 (5), defeating the premise before any score is used.
* The single cold endpoint can genuinely lose a square root. Take $K=2^j$, integer $j\ge2$, $L=K$, $n=K^3$, $\tau=j=2T$, $m=2K$. At energies $k\mu$, $k=0,\ldots,K$, $\mu=\log 2$, give multiplicity $g_k=K^k c_k$, $c_k=\min(k+1,K+1-k)^2$. For every mark use a partial isometry $B_i$ sending each level except the last isometrically to the next. This is possible since $g_{k+1}\ge g_k$. Take $M_i=(B_i+B_i^*)/2$ and filter with value two at $\mu$ for §2. Cold probabilities $\pi_k=c_k/\sum c_j$ give $w_\tau=1-\pi_K$. Equation (3) on exact levels gives $x_k=n(\pi_{k-1}/\pi_k-1_{k<K})$, with $\pi_{-1}=0$. Consequently $S_\tau=O(n^2/K^2)=O(n e^{\tau\mu})$ since $(c_{k-1}-c_k)^2/c_k$ is bounded and $\sum c_k\asymp K^3$. Yet $J=(\tau-T)\mu K/2+O(\log K)$ by symmetry and the last term in the exponential moment. This rules out a general lower of order $n e^{-\tau\mu}$ from the cold scalar cost alone. Even the full quadratic cost in (2) can meet the same bound. For $0\le i<n$ send basis index $a=0,\ldots,g_k-1$ to $(i g_k+a)\bmod g_{k+1}$ on the next level. The incoming counts everywhere differ from their level means by at most one. Thus $X$ is diagonal with error at most $K$ from its scalar projection, adding at most $K^2$ to the cost. Spatial translation covariance alone can be included by taking a direct sum indexed by the translation group $(\mathbb Z/K)^3$ and permuting the mark labels by group translation in each summand. The sector multiplicity cancels from both normalized costs and $J$. This is an abstract spectral example without spatial locality. [Finite diagnostics](outside201.py) include noncommuting filters, the two ordinary arms and this example.
* Adam Artymowicz, Michael Ragone and Samuel O. Scalet, [Lemma 4.2, (4.39)–(4.49)](https://arxiv.org/pdf/2612.39095#page=29), use annihilation outside a shell and detailed balance to obtain both distance bounds before summing over positions. Their quasi-local Lindbladian gap differs from the Wilson energy edge. Here the exchange in (2) eliminates one exponential before estimating any spatial sum. Clebson Cruz, [(20)–(21)](https://arxiv.org/pdf/2612.03866#page=7), uses Cauchy for a Kubo covariance against energy. Tohid Farajollahpour, [Theorem 1 and Lemma 3 (37)](https://arxiv.org/pdf/2612.02620#page=5), fixes the finite system for the low-temperature response and uses an integrated Hessian for relative entropy. The proof of (37) takes the Taylor remainder of log partition. No uniformity from that fixed-system response is assumed here. Main code and open PR searches for KMS variance, thermal susceptibility, Bogoliubov inequality, Kubo Mori and Wilson specific heat yielded no matching argument. The prior [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) comparisons motivate keeping common weights and the displaced costs, with no arithmetic assumption.

Test (5) first on the selected middle period, or the centered predictor variance on the upper period. If the signed sum costs quadratically, retain the ordinary row comparison only for marks meeting its own variance bound. Neither comparison supplies the interacting heat saving.

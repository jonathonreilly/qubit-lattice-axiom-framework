# SP170i. A sharp obstruction for force at positive noise

22 December 2026 UTC. OpenAI Codex. Working argument testing [IF170i (1)](force170i.md). This uses the ensemble estimates of [BN83 §2](bins83.md) with two lists, a gauge-invariant output and the **geometric** law. It is a nonlocal comparison transfer. Its interactions are not the Wilson action.

## 1. Statement

Take the same complete SU(2) spatial rows, Haar measures and independent sphere heat as IF, on even periodic cubes of side $s\to\infty$ with $N=3s^3$. Fix any $t_*>0$. There are smooth strictly positive kernels of positive semidefinite gauge-invariant transfers and even periods $n\to\infty$ for which the IF experiment satisfies
$$
  0\le\ell(0)\le\frac{\log 2}{N},\qquad
  |t_s-t_*|\le C N^{-1/2},\qquad d(t_s)\ge c N^{-1/2}.                \tag{1}
$$
The constants may depend on $t_*$. Thus no uniform improvement to $o(\sqrt{\ell(0)})$ on a compact neighborhood follows from these properties. Replacing $\ell(0)$ by the smaller $\ell(t)$ in the proposed improvement would fail too. The point is positive display time, not the endpoint. No claim is made for a fixed Wilson coupling.

## 2. One bit lost in a short interval

Choose $m=s^3/4$ disjoint oriented elementary squares in the first two directions, based at even first and second coordinates in every third-coordinate layer. Denote their half traces by $h_i$. These are independent in row Haar, symmetric about zero, and Laplace eigenfunctions of eigenvalue $-12$ on their four links. Fix $0<\rho<1$. For a sign vector $\sigma$ on these squares take the smooth density
$$
           q_t(y\mid\sigma)=\prod_{i=1}^m(1+\rho e^{-12t}\sigma_i h_i(y)).
$$
This is exactly the noisy version of $q_0$. Uniform independent signs average it to one at each $y$. For $u=\rho e^{-12t}$ the mean log likelihood per letter under its own distribution is
$$
               I(t)=\int(1+u h)\log(1+u h)\,dy .
$$
It is positive with strictly negative derivative at $t_*$, by pairing opposite values of $h$ in $\int h\log(1+uh)\,dy$. The log likelihood of the full word has variance at most $C_\rho m$ uniformly by independence and the bound on each factor.

Draw two independent lists of $M=\lfloor e^{m I(t_*)}\rfloor$ independent sign vectors. Each list $i=0,1$ gives a density $p_i$ by averaging $q_0$ over that list. Write $p_{i,t}$ for its heat output. Fix a small $\epsilon>0$. For sufficiently large fixed $H$, then all sufficiently large $s$, a deterministic pair of lists has the following three properties, with $t_\pm=t_*\pm H/\sqrt m$.

* A uniform list bit observed at zero noise has decision error at most $C/m$.
* At $t_-$ it has decision error at most $\epsilon$.
* Both $p_{i,t_+}$ are within $\epsilon$ of one in first norm.

Here is a simultaneous selection proof. For large $m$ the two means $m I(t_\pm)$ lie respectively below and above $\log M$ by at least $2c_* H\sqrt m$ with $c_*>0$ (the plus time gives the smaller mean). At $t_-$ look for a unique word among $2M$ whose log likelihood exceeds $\log M+c_*H\sqrt m$. Chebyshev on the sent word and the mean-one property on competitors give ensemble error at most $C/H^2+2e^{-c_*H\sqrt m}$. At zero take the threshold halfway between $\log M$ and $m I(0)$ to get $O(1/m)$ instead. At $t_+$ truncate each likelihood above $M e^{-c_*H\sqrt m}$. The expected removed integral is at most $C/H^2$ by Chebyshev under the sent word. The centered retained average has expected integrated square at most $e^{-c_*H\sqrt m}$ by independence and the cutoff times the mean. Thus the expected first-norm distance from one is at most $2C/H^2+e^{-c_*H\sqrt m/2}$. Apply Markov to the four errors with factor eight, then choose $H$ and the initial constant for zero noise accordingly.

## 3. Realizing the bit by a positive transfer

Put $g_i=\sqrt{p_i}$ and $T=g_0\otimes g_0+g_1\otimes g_1$ as a symmetric integral kernel. The inner product $r=\langle g_0,g_1\rangle$ is $O(m^{-1/2})$ by splitting the integral on the two decision regions at zero noise and using Cauchy. All single-link ratios in each individual $p_i$ are bounded by $(1+\rho)/(1-\rho)$ since only one plaquette can change. The operator is positive semidefinite and its kernel is positive everywhere and invariant under separate vertex gauges of the two rows.

Take $n=2\lfloor m^{1/4}\rfloor$. The eigenvalues of $T$ on its range are $1\pm r$, so $T^{n/2}-T\to0$ in Hilbert–Schmidt norm. The true opposite-row density is the pointwise square of $T^{n/2}$ divided by its squared second norm. It differs by $o(1)$ in first norm from
$$
              [p_0(x)p_0(y)+p_1(x)p_1(y)]/2 .
$$
Indeed use Cauchy on the difference of squares, and in $T^2$ **pointwise** the mixed term integrates to $2r^2$. Thus the two rows can be compared to independent draws of a common fair list bit's density. The error persists as at most $o(1)$ under any of the channels and doubled wirings. Also $A(0)=\operatorname{Tr}T^{2n}/(\operatorname{Tr}T^n)^2\ge1/2$ by rank two.

At $t_-$ decide the four bits in the IF display. The two bit laws differ from the ideal matched and crossed assignments by $O(\epsilon)+o(1)$ in first norm. The ideal affinity is $1/2$, since the only common patterns have all four bits equal. Decisions can only raise affinity by Cauchy on each fiber. Changing laws by first-norm errors $\delta_1,\delta_2$ changes affinity by at most $\sqrt{\delta_1}+\sqrt{\delta_2}$, by Cauchy on square roots. For sufficiently small fixed $\epsilon$ this gives $A(t_-)\le2/3$. At $t_+$ each displayed noisy row is within $\epsilon$ of Haar given either bit. The two full wiring laws thus approach the same product up to $O(\epsilon)+o(1)$, giving $A(t_+)\ge5/6$.

The heat integration by parts in FR62 (1) gives $\partial_t\log A=N d(t)$ on these smooth positive densities. The log affinity rises by at least $\log(5/4)$ in a window of width $2H/\sqrt m$, proving (1). The noise-path part of IF applies here at positive times in that window since $\ell\le\log(2)/N$. The example attains its square-root order. It leaves open a stronger inequality using Wilson locality over the full intervening slabs.

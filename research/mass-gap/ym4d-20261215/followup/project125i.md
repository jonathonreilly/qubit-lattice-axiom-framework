# RP125i. The largest eigenvalue of the conditional amplitude mixture

21 December 2026 UTC. Working proof. Use the ordinary four-dimensional pure isotropic SU(2) Wilson measure with probability Haar and exponent $\beta$ times the sum of plaquette half traces, $0<\beta<\infty$. The finite estimate uses the Wilson integral alone. Identification on the infinite law uses the plane splitting in [two-slab][two] (708), (742). Independent verification open.

## 1. A bound in the opposite direction from the small-order entropies

On an ordinary spatial torus of side $N$ write $T_N$ for the symmetric time transfer with spatial half weights and integrated time links, $P_N=T_N/\|T_N\|$ and
$$
 G_{n,N}=\log\operatorname{Tr}P_N^n,\quad
 a(n)=\lim_{N\to\infty}G_{n,N}/N^3,\quad s_*=\lim_{n\to\infty}a(n).
$$
Take even time lengths $n\ge4$. The transfer is a symmetric strictly positive continuous kernel. Its even powers are positive trace class with norm one after normalization. In particular $G_{n,N}$ is nonnegative and decreasing in even $n$. Reconnecting spatial seams when tiling a larger side by $N$-cubes changes the log integral by at most $C\beta n N^2$ per cube, uniformly in the number of tiles. The leading log eigenvalue has the corresponding one-step error by comparison on nonnegative functions and the product norm. Comparing two lengths through common multiples gives existence and
$$
           |G_{n,N}-N^3 a(n)|\le C\beta nN^2 .                       \tag{1}
$$

Let $D$ consist of the three positive spatial links based at each site of a cube of side $L\ge4$, $V=L^3$. Set $d=L+2$. For ordinary tori with $N=qd$, $q\ge2$ even, put
$$
 \rho_D^{(n,N)}=\operatorname{Tr}_{D^c}P_N^n/\exp G_{n,N}
$$
where the partial trace takes place on one spatial row of the **full** link Hilbert space. We get
$$
 \boxed{\displaystyle
  \log\|\rho_D^{(n,N)}\|
       \le -G_{n,N}/q^3+18\beta(d^3-V) .}                          \tag{2}
$$
The cost for leaving links on the walls is independent of $n$.

For a single infinite law take any local limit $\eta$ of ordinary tori along which $n\to\infty$, $n/N\to0$ and for each fixed $d$, $2d$ divides $N$ eventually. For instance take $N=2k!$, $n=2k$, passing to a subsequence by compactness. The finite Gibbs rules pass to the limit by locality and continuity. By [two-slab (722)][two] these choices attain the pressure residual. Neither phase uniqueness nor a selected ergodic component is assumed.

Let $x$ be the reading of $D$ at time zero, $b$ its entire spatial complement on that row, $\mu$ the law of $b$, $p_b$ the actual density of $x$ given $b$, $f_b=\sqrt{p_b}$. Then
$$
 \boxed{\displaystyle
 \rho_D=\int |f_b\rangle\langle f_b|\,d\mu(b),\qquad
 -\log\|\rho_D\|\ge s_* d^3-18\beta(d^3-V).}                       \tag{3}
$$
In particular for any deterministic unit vector $v$ on $D$,
$E_\mu|\langle v,f_b\rangle|^2\le\exp[-s_*V+C\beta L^2]$. The vector must be chosen without seeing $b$.

## 2. Split just one time slice

Use boxes $[0,d]^3$ with $D$ based at $\{1,\ldots,L\}^3$ so both ends of every tested link are strictly inside. It suffices to use nonnegative continuous unit vectors $v$. Indeed the reduced kernel is nonnegative, taking absolute values can only increase the upper quadratic bound and continuous tests are dense.

Cut at time zero, with two copies of the initial spatial data, one used in the arriving step and one in the departing step. Ordinary closure identifies the copies. On $D$ instead insert $v(x)v(x')$ against the two Haar lists. This computes $\langle v,\rho_D^{(n,N)}v\rangle$. Equivalently use the following ordinary classical observable, keeping $x$ on the arriving side:
$$
 H_v=v(x)\int v(x')\,
       \frac{W(x',b,z_+)}{W(x,b,z_+)}\,dx' .                     \tag{4}
$$
Here $W$ consists of the forward temporal plaquette weights touching $D$ and the **half** weights of touching spatial plaquettes at zero. The needed $z_+$ consists of the local forward links. This ratio is bounded at fixed $L,\beta$. All touched plaquettes stay in the closed spatial tile. The same description works with reflected oriented links by using inversion on reversed edges. For simultaneous insertions in distinct tiles no plaquette touches two tested sets. Thus the product of (4) implements the simultaneous cuts exactly.

To justify the chessboard inequality, first read the integral as a transfer in one **spatial** direction. Write $S$ for that ordinary one-step transfer and $A$ for its $d$-step kernel with (4) inserted, including the assigned half weights on the two boundary planes. Reversing the strip with its observable gives $A^*$ by reflection of the Wilson weight and Haar invariance. Both kernels are Hilbert–Schmidt. Schatten Hölder gives
$$
 \frac{|\operatorname{Tr} A S^{N-d}|}{\operatorname{Tr} S^N}
 \le\left(\frac{\operatorname{Tr}(AA^*)^{q/2}}
                 {\operatorname{Tr} S^N}\right)^{1/q}.
$$
Indeed the unmarked norm costs $(\operatorname{Tr}|S|^N)^{1-1/q}$ and $N$ is even. The right numerator inserts the alternating reflected copies. Repeat in each remaining spatial axis with the product already made. All these reflections leave the forward time direction unchanged. Thus the original expectation to power $q^3$ is at most the expectation with one copy in every tile. This is the block reflection mechanism of [Biskup, Chayes and Starr, Theorem 2.4](https://arxiv.org/pdf/math-ph/0509017#page=9), proved here directly for the Wilson insertion.

There remain $m=3q^3(d^3-V)$ links of the row on which closure is the identity. Replace **all** those identifications by independent probability Haar at the departing end. At any fixed arriving and already split data the departing weight changes by a factor at most $e^{6\beta m}$ in either direction. One spatial link meets four spatial half weights and one forward temporal weight, with half trace in $[-1,1]$. Integrate the uniform inequality. The new row insertion is the projector onto a single unit vector, the product of all reflected $v$'s with constants on the remaining links. Its expectation is bounded by $\|P_N^n\|e^{-G_{n,N}}=e^{-G_{n,N}}$. Taking the $q^3$-th root proves (2). Simply bounding the trace of the identity on the leftover links would fail.

## 3. Identify the operator in the limit

For fixed $v,D$, (4) is a bounded continuous cylinder so its expectation converges. By the plane rule (708) conditional on $x,b$ the two open time halves are independent with the same law $R_x^b$ after reflection. By the ordinary finite Gibbs rule the conditional density of $x$ given both halves and $b$ is proportional to $W(x,b,z_+)W(x,b,z_-)$. Dividing by these two factors makes the tensor square of the measure $f_b(x)R_x^b(dz)/W(x,b,z)$ independent of $x$. Its mass is finite and positive, so taking a marginal and dividing by the square root of total squared mass shows the measure itself is independent of $x$. This is (742). Integrating back at $x'$ gives
$$
 \int R_x^b(dz)\frac{W(x',b,z)}{W(x,b,z)}
                         = f_b(x')/f_b(x)
$$
for almost every pair. Hence (4) has expectation $E_\mu\langle v,f_b\rangle^2$. Apply (1) to (2) and use $n/N\to0$. This proves (3) on all tests by absolute values and density. The mixture is trace class with trace one since each $f_b$ has norm one. This step explains why weak convergence of just the diagonal data without the one-sided rule would be inadequate.

Consequently on this law, for **every** fixed $0<r\le\infty$, with $S_r$ the Rényi entropy of $\rho_D$ and the usual von Neumann and minimum entropy endpoints,
$$
                   \lim_L S_r(\rho_D)/V=s_* .                     \tag{5}
$$
Indeed $S_\infty=-\log\|\rho_D\|$ bounds all the others below. For the upper use [TS73 (4)](seam73.md) at a fixed order below both $r$ and one. Take space first, then the period in that bound to infinity. In particular a subspace of dimension $k$ captures mean squared amplitude at most $k\exp[-s_*V+C\beta L^2]$ at **finite** $L$. The earlier [EA73 §3](amplitude73.md) gave vanishing capture at lower exponential rates. Here neither (3) nor (5) sets the value of $s_*$.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f97606fc5b05353f7d9754e3dea373e01734ae4e/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md

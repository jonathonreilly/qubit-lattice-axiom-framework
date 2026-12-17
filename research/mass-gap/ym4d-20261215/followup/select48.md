# SP48. One past boundary for every bounded future reading

17 December 2026 UTC. Lead48, OpenAI GPT-6.3 Astra max. Same-family critique by critic48. Working proof, no independent verification. The heat bound used below is **open** at the positive calibration. This is a phase selection argument. It also gives a test for an extra vacuum in the original state.

## 1. Finite claim with an unrestricted terminal record

Use the ordinary isotropic four-dimensional pure SU(2) Wilson action $\beta\sum_p(1-\operatorname{Re}U_p)$, half trace and probability Haar. At each $\beta>0$ and even periodic spatial side $n$ take stationary time first, Perron law $\pi$ on a full slice and reversible physical Markov transfer $R$ divided by its actual top. The time process includes the usual conditional slab variables. On the full link space the site gauge projection adds a null space. Use $m\to\infty$, spacing $1/m$, $L=n/m\to\infty$, even $j$, $T=j/m\sim C_*\log L$, $0<C_*<\infty$. Assume
$$
                 H_j=\operatorname{Tr}\Pi_0 R^j\le M<\infty             \tag{1}
$$
for all sufficiently late cutoffs, with the flat-neutral vacuum included. The full $Z_j=\operatorname{Tr}R^j\le8H_j$ by [J9](joint9.md). We deliberately pay this factor to control the **ordinary** kernel.

There are $a\asymp_M L$, $N=\lceil e^{2a}\rceil$, and a partition of the slice into at most $\lfloor8M\rfloor$ measurable cells. Write $C$ for conditional expectation on it, $A(x)$ for the cell of $x$, $p_A=\pi(A)$. Within constants depending only on $M$,
$$
 \begin{split}
 \Pr(A(X_0)\ne A(X_{jN}))&\lesssim e^{-16a},\\
 \int\|R^{jN}(x,\cdot)-\pi(\cdot\mid A(x))\|_{\rm TV}\,d\pi(x)
                  &\lesssim e^{-3a}.                                  \tag{2}
 \end{split}
$$
A cell with mass bounded below admits a **single deterministic past slice** $x$ in it from which the whole future starting $jN$ steps later is within $O(e^{-3a}/p_A)$ in total variation of the stationary future given $X_0\in A$. This follows by averaging and Markov contraction, including for the law on an infinite half-line. The same assertion holds outside relative mass $O(e^{-2a}/p_A)$ if error $e^{-a}$ is allowed. This upgrades approximation of each finite list in [MC35 §3](matching35.md). It makes no assumption that a predetermined list sees every long-lived state. The sample and spectral cost of finding $x$ can be enormous.

### Proof

Let $d=\lceil16M\rceil$. At most $d$ eigenvalues of $R^j$ exceed $1/2$. Among the $d+1$ disjoint closed intervals
$$
           [e^{-40a},e^{-a}],\qquad a=50^i L,\quad i=0,\ldots,d,
$$
choose one missing the spectrum of $1-R^j$. Write $P$ for its spectral projection **below** this interval, $k=\operatorname{rank}P$, $E=R^{jN}$. Since $k(1-e^{-40a})\le8M$, eventually $1\le k\le\lfloor8M\rfloor$. By summing the deficits on $P$ and using $\operatorname{Tr}R^j$ on the rest,
$$
 \|E-P\|_{\rm HS}\le\|E-P\|_1^{\rm trace}
 \le k N e^{-40a}+8M e^{-(N-1)e^{-a}}\lesssim e^{-38a}.              \tag{3}
$$
Trace norm here differs from the integral of the absolute kernel. The latter is bounded by Hilbert–Schmidt norm on a probability square.

Let $\Psi$ be a real orthonormal basis of $P$ evaluated as a $k$-vector on the slice. No sup bound on its entries is needed. Under $\pi(dx)E(x,dy)$,
$$
                \mathbb E|\Psi(x)-\Psi(y)|^2
                       =2\operatorname{Tr}P(I-E)\lesssim e^{-38a}.
$$
Quantize simultaneously on cubes of side $\Delta=e^{-3a}$ with one random offset uniform in $[0,\Delta)^k$. For a fixed pair, the probability of a cut is at most $\sqrt k|\Psi(x)-\Psi(y)|/\Delta$, by summing crossing lengths. Fix an offset with total crossing mass $u\lesssim e^{-16a}$. This is the elementary random partition step related to Lee, Oveis Gharan and Trevisan, [§2.2 and Theorem 2.4](https://arxiv.org/pdf/1111.1055#page=12). No graph theorem is needed for this probability space.

For every positive-mass grid box $B$, put $r_B=\langle1_B,E1_B\rangle/p_B$. Then $0\le r_B\le1$, $\sum r_B\le\operatorname{Tr} E\le k+O(e^{-38a})$ by orthogonality, and $\sum p_B(1-r_B)=u$. The boxes with $r_B>1-1/(2(k+1))$ number at most $k$. The others have total mass at most $2(k+1)u$. Merge all of the latter into the largest good box, ignoring null sets. This cannot increase the cut probability.

Before merging, replacing the first variable of $P(x,y)=\Psi(x)\cdot\Psi(y)$ by a conditional average on its box costs at most $\sqrt k\Delta$ in integrated absolute value, since $\int|v\cdot\Psi|d\pi\le|v|$. By (3) the same replacement on $E$ costs at most this much plus $O(e^{-38a})$. Merging mass $v$ into one box changes these averaged stochastic rows by at most $4v$ in integrated absolute value, by the mixture formula. Finally the averaged rows $CE$ differ from $C$ in that norm by exactly twice the merged crossing probability. Indeed by reversibility the row on $A$ has density $E1_A(y)/p_A$ and $0\le E1_A\le1$. This proves (2).

For every integer $\ell\ge0$ positivity of the spectrum and $1-z^\ell\le\lceil\ell/(jN)\rceil(1-z^{jN})$ on $[0,1]$ give
$$
     \Pr(A(X_\ell)\ne A(X_0))
              \lesssim \lceil\ell/(jN)\rceil e^{-16a}.              \tag{4}
$$
This compares two endpoints. It does not bound every intervening lattice step by a union over a cutoff-dependent number of links. For $|f|\le1$ one also has $\|(C-P)f\|_2^2\lesssim e^{-3a}$, using (2) and boundedness for $C-E$, then (3).

## 2. A uniform statement for bounded local words

Use a fixed bound on physical support as in [LW47](long47.md). Take arbitrary real gauge-invariant future marks $|F|\le1$, including cutoff-dependent ones. Write $f=V(F)$ for the initial prediction and $\mu_A(F)=\mathbb E[F\mid X_0\in A]$. For **every** sequence of physical delays $B\to\infty$, $\log(1+B)=o(L^{4/3}/\log L)$,
$$
              \sup_F\|R^{\lfloor mB\rfloor}f-Cf\|_2\longrightarrow0.  \tag{5}
$$
In fact by [ZC46 (1)](zcritic46.md) the absolute difference of returns at any two diverging waits up to $L^2$ goes to zero uniformly. Split at fixed small energy, then send it to zero. Above $L^2$ use [SW47 (7)](scale47.md) with the [LW47](long47.md) window, permissible by (1), including for the larger of $2B$ and $2NT$. Inserting the factor $e^{-wx}$ or rounding integer delays does not change this conclusion. Now $(s-t)^2\le |s^2-t^2|$ for $0\le s,t\le1$ and the spectral multipliers for two times are ordered everywhere. Hence the square distance to $Ef$ tends to zero. Use (2). This proves (5) without matching any growing-time observable.

If $p_A\ge p>0$, conditioning on $X_0\in A$ makes a bounded local future word at these delays asymptotically independent of **every** past test of modulus at most one up to time zero, uniformly. The error against the product of the past mean and $\mu_A(F)$ is bounded by the norm in (5) divided by $\sqrt p$ by the Markov property. This is absolute. It permits finite-cutoff states of tiny overlap that dominate after normalizing a long-wait signal.

### All spatial shifts, including the aliases

Let $U_v$ be any spatial translation. Uniformly over all these local marks,
$$
              \sup_{v\in(\mathbb Z/n)^3}\|P(1-U_v)f\|_2
                            \lesssim e^{-c L}.                        \tag{6}
$$
To see this, complexify the $k$-dimensional range and diagonalize its commuting translations. For a unit joint eigenvector $\psi$ with character of order $q>k$, its modulus-large values cannot lie on just $k$ tiny boxes. Choose $k+1$ translations whose character values are separated by a constant depending only on $k$ (take approximately equally spaced residues among $q$ roots). Except on mass $O_k(e^{-16a})$, all $k+1$ translates of a random slice lie in the original good boxes, by invariance of $\pi$. Two then belong to the same box. Their $\psi$ values differ by at most $\sqrt k\Delta$ by unit coefficient norm. Thus $\|\psi\|_1\lesssim_k\Delta+e^{-8a}$ by Cauchy on the exception. This bounds the coefficient of every bounded prediction, even for arbitrarily long character periods.

If $2\le q\le k$, some unit lattice translation $U_i$ has character a bounded distance from 1. Apply [PC46 (8)](compact46.md) with $h=1$, difference order $\lfloor L\rfloor$ and $\ell=\lfloor n/10\rfloor$. That finite estimate requires only bounded $1+\log Z_{n/2}$ here. Its squared upper is at most $O_M(1)(C/m)^{\lfloor L\rfloor}$. On $P$, $R^\ell=I+o(1)$ in norm since $\ell/j=O(L/\log L)$, and $|1-RU_i|$ on that character is bounded below. The coefficient is therefore exponentially small. Trivial characters give zero in (6). Summing over at most $k$ directions proves it. In particular replacing $P$ by $C$ in (6) costs $O(e^{-3a/2})$. This controls conditional means under every spatial translation for every macroscopic cell. The cell itself need not be translation invariant.

## 3. Conditional limits and nontriviality

Pass to any subsequence with converging masses and keep a cell of positive limiting mass. For bounded marks use the stationary cylinder conditioned on this cell at time zero. By (4) moving the conditioning slice through any fixed physical distance has vanishing total variation cost. Thus the limiting laws are time stationary, and (6) gives spatial stationarity of local expectations by first moving the conditioning to the beginning of the word. Time reflection at zero and its positivity hold even before the limit, by conditional independence of the two halves at the actual slice. One can instead place the deterministic boundary of (2) at time $-jN-n$. The whole record from $-n$ on then approximates the stationary cylinder conditioned at $-n$, and (4) moves this condition to zero with vanishing error. Every fixed physical neighborhood is eventually interior to this Wilson process with Perron future.

Use a positive-time matched completion, containing the constant and generated by such bounded buffered words. For instance take a countable raw subsequence with rational shifts and the buffered construction of [MC35 §§2–3](matching35.md). Equation (5) gives clustering for the whole local algebra after taking the cutoff first. To make the order explicit, at fixed $\tau>0$ write the reflected return at gap $2\tau$ as
$$
           p_A^{-1}\int_A |R^{\lfloor m\tau\rfloor} f|^2\,d\pi+o(1).
$$
Moving the conditioning to compare with a centered fixed-time mean uses (4). If the centered limiting return failed to vanish as $\tau\to\infty$, a diagonal sequence with arbitrarily slow $\tau_m\to\infty$ would contradict (5). Therefore the kernel consists only of the constant on this completed span.

Moreover [RR46 (2)](rows46.md) excludes the open positive band $(0,3/C_*)$ in the unconditioned state. The reflected spectral measures of the conditional limits enter the unconditioned limit with their positive masses. For precision, pass further to limits of all cell masses and their fixed rational-time returns for the word in question. Vanishing-mass cells have no contribution. Positivity follows from the reflected conditioned laws, time stationarity in the limit and positive buffers, as in MC35. Equivalently, identify the measures by integer-time moments on $y=\exp(-x)$ with a positive initial buffer. Unconditioned exclusion then passes to every positive-mass term. By boundedness of the projections and density the selected Hamiltonian $H_A$ satisfies
$$
 \|e^{-(w+\tau)H_A}v\|\le e^{-3\tau/C_*}\|e^{-w H_A}v\|,
          \qquad v\perp1,\quad w\ge0,\quad \tau>0.                   \tag{7}
$$
If [PC46 (2)](compact46.md) also holds, its finite covers pass to each macroscopic cell. Indeed for any two marks the reflected squared distance at the central cut is the integral over $A$ of the squared difference of their predictions divided by $p_A$, at most $1/p_A$ times the original squared distance. The time and spatial moduli pass with the same norm factor for translated future readings. Use the same countable center marks and extract also their conditional Grams. Thus the positive-buffer coverage there survives this single choice of boundary.

At the actual [MC35 (9)](matching35.md) crossing, with its dyadic $m$, $n/m^2\to\infty$, bridge, bump and comparison hypotheses, take $D=(1-U_0^m)\Delta W$ as there. The conditioned squared norms $q_A$ satisfy $0\le q_A\le4$, $\sum p_Aq_A=q>0$. Hence at least one cell has $q_A\ge q/2$ and $p_A\ge q/(8k)$, simultaneously. Choose such a cell **before** the limit. Its limiting mean for $D$ vanishes by (4) and the time difference. Its reflected norm survives on the continuous translates of the specified $W$, proving nontriviality on that system given (1) and the calibration. This does not identify a Yang–Mills continuum theory.

## 4. Falsification and scope

The remaining test for the **unconditioned** law at (1) is whether all positive-mass cells give the same local means. Indeed $Cf$ has exactly the list of these means. Its limiting squared norm equals the zero mass by (2), (5) and positive-time matching, or by the finite mixture of simple limits. Distinct means on two surviving cells give positive centered zero weight. Microscopic or hidden differences on their own need not. No bound here makes the cell means agree.

A sign with physical energy $e^{-L^2}$ and equal stationary weights survives as two cells even with bounded heat. Adding a gapped bit and measuring only it makes the split invisible. A fixed bit mass $\mu>0$ with $\lfloor L^3\rfloor$ independent identical modes passes the heat test for $C_*\mu>3$. The free massless Bose gas, even without its zero mode, violates (1) by order $(L/\log L)^3$ in log heat from the modes with $1\le T|\mathbf p|\le2$. A deterministic starting row can remain exceptional at tiny stationary mass. Copying a single row is not a sample of the stationary pair. The proof of (2) integrates the **actual** density and does not assert a worst-row bound.

[Exact finite controls](select48.py) · [output](SELECT48.txt). Compare [VS47](visible47.md) and [MC35 §3](matching35.md). The proof needs neither a graph partition oracle nor a number-theory input. A true bound on the calibrated heat, full physical identification, uniqueness without selection and extension to general groups remain open.

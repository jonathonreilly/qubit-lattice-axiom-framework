# CR203. When the one-sided heat reaches every phase

26 December 2026 UTC. Working proof on the ordinary isotropic four-dimensional Wilson SU(2) law with probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. Keep the two spatial half weights, integrated time links and the actual Perron divisor. [TP202 §1](phase202.md) uses one-sided heat on unbounded sizes to test almost every selected component. Here one lattice step of overlap, on **different spatial boxes**, suffices to pass to the doubled pressure and thus to every ergodic phase of [FR62 §3](force62.md). A separate positive-transfer example shows why just touching can fail. No interacting heat estimate, construction or gap is assumed proved.

## 1. A chain at fixed cutoff

Fix $m>0$, $\beta>0$. Use lattice steps throughout this section. Write $G_s(t)=\log\operatorname{Tr}R_s^t$, $a_s(t)=G_s(t)/s^3$ and $a(k)=\lim_{s\to\infty}a_s(k)$ on integer $k\ge4$. Let
$$
 J_s(n,b)=G_s(n)-G_s(b)+(b-n)G_s'(b),\qquad b>n.
$$
This equals [TA200 §1](thermal200.md)'s cost at physical times $n/m,b/m$. Suppose a strictly increasing sequence of even positive integers $n_i$ is tested on even sides $s_i=mL_i$, with integer endpoints $b_i$, fixed $C>0$, $0\le\delta<3$, and finite $B$ such that
$$
 n_i\sim mC\log L_i,\qquad n_{i+1}+1\le b_i\le B n_i,\qquad
 J_{s_i}(n_i,b_i)\le L_i^{\delta+o(1)}.                              \tag{1}
$$
With $p$ as in the proof, under [SH170i (1)–(2)](heat170i.md) for decay at infinity and the exterior and phase hypotheses of FR62, every such jointly translation-ergodic Wilson phase has a simple time vacuum and physical edge at least
$$
                     \min(3-\delta,1+p)/C .                            \tag{2}
$$
The rate can be smaller than TP202's selected-phase rate. Neither the phases nor the local limits at different periods need coincide.

**Proof.** Use $p$ from [SH170i (1)–(2)](heat170i.md), $0.2151298712<p<0.2151298713$. At even $s\ge8$ and **all integer** $k\ge4$,
$$
             |a_s(k)-a(k)|\le C\log(1+\beta)\,k/s^{1+p}.            \tag{3}
$$
For existence first tile larger spatial sizes with smaller ones, reconnecting their periodic seams. This changes $O(ks^2)$ terms per tile of spatial side $s$, each of oscillation at most $2\beta$. The cost per spacetime site is $O_\beta(1/s)$, with remainder strips negligible as the large sides tend to infinity. This also permits successive spatial limits in any order.

For the sharper rate let $\pi$ be the unnormalized log partition per spacetime site. Remove one spatial period from $\pi(s,s,s,k)$ by taking it to infinity, holding the other three fixed. The decrease is nonnegative and at most
$$
                2P(s/2,s/2)/s^2\le C\log(1+\beta)s^{-1-p}.
$$
Indeed in [UP132i §3](uniform132i.md) use two **spatial** axes and the allowed arbitrary spectators of lengths $s,k$. The four-rectangle pairing bounds the excess of the log trace over the Perron term. Apply [PS167i (3)](projection167i.md) and sum the uniform bound in SH170i (1) up to $s/2$. For each of the remaining two spatial sides use the already infinite axis as partner. The decrease is $A_1(s)/s$ by [PS167i §1](projection167i.md) at finite spectator sizes, then by passage to the limit if another spectator is infinite. This costs the same order by SH170i (1). All these bounds are uniform in $k$. As $k\to\infty$ at each fixed $s$ the pressure tends to $s^{-3}\log\|T_s\|$ by the positive transfer trace. The limiting slopes have the same error by comparison through the spatial limit. Subtracting the slopes and multiplying by $k$ proves (3). With only the elementary seam bound the cap $1+p$ in (2) becomes one.

Write $\gamma_k=a(k-1)-2a(k)+a(k+1)\ge0$. For $n_i<k<b_i$ the second difference of $G_{s_i}$ integrates $G_{s_i}''$ against $(1-|t-k|)_+$. This tent lies below $(t-n_i)1_{[n_i,b_i]}(t)$, even at $k=n_i+1$. Hence by (3)
$$
 0\le\gamma_k\le s_i^{-3}J_{s_i}(n_i,b_i)+O_\beta(k/s_i^{1+p})
        \le \exp[-(\alpha-o(1))n_i],\qquad
 \alpha=\min(3-\delta,1+p)/(m C).                                    \tag{4}
$$
Only pressures at integer arguments were taken to infinite volume. No derivative has been passed through this limit.

Since $a(k)\downarrow0$ by SH170i, two telescoping sums with nonnegative terms give
$$
                a(n)=\sum_{k>n}(k-n)\gamma_k .
$$
All integers $k>n_j$ lie inside one or more tested intervals with index $i\ge j$. Thus $a(n_j)\le\sum_{i\ge j} O_B(n_i^2)\exp[-(\alpha-o(1))n_i]\le\exp[-(\alpha-o(1))n_j]$ by strict integer increase. Now the doubled pressure per spatial site is $2a(n_j)-a(2n_j)\le2a(n_j)$. Apply FR62 (5)–(6) and multiply by $m$. A fixed positive overlap of any size in any one admitted phase suffices for the lower in FR62, since its test radius is fixed before these periods diverge. This does not identify the vacuum of a nonergodic mixture.

Finite chains starting at arbitrarily large even $n$ also suffice if they cover every integer $k$ with $n<k\le N$, $N\ge e^{\kappa n}$, $\kappa>0$, with the errors in (1) uniform within each chain. The tail is at most $2a(\lfloor N/2\rfloor)=O_\beta(N^{-p})$ by SH170i, $0.2151298712<p<0.2151298713$. Replace (2) by $m\min(\alpha,\kappa p)$. No tests in the intervals between different chains are needed. For a matched limit one still needs a positive lower limit of the resulting physical rates, fixed-time reflected Gram and mean convergence on a total family, and nontriviality. As in TP202 the common norm bound passes first at fixed physical times, then extends by density and applies after every wait.

**Consequence even without overlap.** Suppose only that $n_i\to\infty$, $b_i/n_i\to b>1$ with the other size and heat bounds. Then the spatial-first coefficient $\Gamma_1$ of SH170i must vanish. In fact (4) makes the deviation of $a$ from its chord on the integer interval exponentially small, since each deviation is bounded by $(b_i-n_i)^2\max_{n_i<k<b_i}\gamma_k$ by telescoping slopes. If $\Gamma_1>0$, multiplying by $n_i^p$ would give a positive multiple of the strictly convex function $x^{-p}$ at the endpoints and midpoint of $[1,b]$, using nearest even integers and the inner even right endpoint. This is impossible. A zero coefficient permits many slower decays than an exponential.

## 2. A crossover that hides between two touching tests

This is an abstract model with real symmetric positivity-improving compact transfer, translation symmetry and simple finite top. It lacks Wilson locality, a common local Gibbs specification and axis interchange. It tests the use of pressure, positivity and a selected nonzero signal alone to infer an all-phase conclusion.

Set $m=C=1$, $V=s^3$ and let $n_i=2^i$ for $i\ge2$. On a spatial torus take a direct sum of the following rows.

* A real Gaussian row with independent standard normal entries. In real orthonormal Fourier modes use independent stationary Ornstein–Uhlenbeck transitions with one-step correlations $\exp(-\omega_s(q))$, where $q=2\pi k/s$ on the Brillouin grid and $\omega_s(q)=(s^{-2}+4\sum_{d=1}^3\sin^2(q_d/2))^{1/2}$. Each real direction contributes one factor. The transition maps $x$ to $\rho x+\sqrt{1-\rho^2}\xi$ with $\xi$ standard normal and $\rho=e^{-\omega_s(q)}$. Expanding the conditional expectation of $\exp(tx-t^2/2)$ in the output coordinate gives eigenvalues $\rho^j$, $j\ge0$, on the Hermite basis.
* For each $n_i\le s$ take $M_i=(1+o(1))e^{V/n_i}s^{-12i}$ row states of energy $V/(3n_i^2)$, with scalar transfer on that summand. They can be sparse arrays of one common symbol $i$ on $\lceil V/n_i\rceil$ sites, blank elsewhere. Take a union of translation orbits, stopping when the requested count is reached, with overshoot at most $V$. There are enough arrays since $\binom{V}{k}\ge(V/k)^k$ and $k=\lceil V/n_i\rceil$ has $V/k>e$ for large $s$. The relative count error is exponentially small in $s^2$ uniformly in $i$.

Call this operator $K$. Make it strictly positive by adding $\epsilon_s|v\rangle\langle v|$, $\epsilon_s=e^{-V^2}$, with any strictly positive spatially invariant unit vector, for example a normalized constant on the disjoint union with Gaussian probability and counting measures. Divide by the new top. Finally tensor independent two-state stationary symmetric signs on every site with constant eigenvalue one and sign eigenvalue $e^{-4}$. The extra tensor is common to every sector.

Here are error details. The original top of $K$ is simple with separation at least $c/s$ for large $s$. The positive perturbation moves each ordered eigenvalue upwards, the displacements summing to $\epsilon_s$ by the trace. Its new top is simple and within $\epsilon_s$ of one. Its normalized top vector has squared norm off the old top at most $C s\epsilon_s$ by the Rayleigh quotient. For $2\le t\le 3\log s$, the derivatives in $x$ of $x^t,x^t\log x$ on $[0,1+\epsilon_s]$ cost $O(t)$ and $O(1)$ respectively. Thus the traces and their time derivatives before division change by $O(t\epsilon_s)$ and $O(\epsilon_s)$. The unperturbed trace is at least one and its logarithmic derivative has magnitude at most $\log\operatorname{Tr}K^{t-1}=O(V)$ by convexity and the bounds below. Hence $J$ changes by $o(1)$. Perron division cancels exactly from $J$. Ordinary bounded multiplication readings on an integer circle differ in normalized expectation by $o(1)$ too. Indeed the expanded product of positive kernels gains total unnormalized mass exactly the trace increase, and the signs factor separately.

The Gaussian log trace divided by volume is
$$
 a_s^0(t)=V^{-1}\sum_q -\log(1-e^{-t\omega_s(q)})\le C t^{-3},\qquad t\ge1 .
$$
Expand the logarithm and use $\omega_s(q)\ge c(1+|k|)/s$ for centered grid indices. Grouping shells gives $\sum_k e^{-u(1+|k|)/s}\le C(s/u)^3$ for every $u>0$. At any fixed $t\ge1$ the limit is at least $c t^{-3}$ by taking $|q|\le1/t$. Existence follows by dominated convergence in the series after taking the Riemann limit of each exponential. The other limiting pressure is the supremum of the lines
$$
                   l_i(t)=1/n_i-t/(3n_i^2) .
$$
Indeed there are only $O(\log s)$ summands, their corrections to log weight divided by $V$ vanish uniformly for fixed $t$, and every fixed index appears eventually. The full limiting pressure is the maximum of this supremum and the Gaussian pressure, plus $\log(1+e^{-4t})$. It tends to zero since $\sup_i l_i(t)\le 3/(4t)$ by maximizing a quadratic. The doubled pressure cannot have any positive exponential rate.

Take $T=n_j$, $b=2T$ and $s$ nearest even to $e^T$. At $T$, lines $j-1,j$ tie at $2/(3T)$ and at $2T$, lines $j,j+1$ tie at $1/(3T)$. All other lines are below these maxima by at least $c/T$, by the same quadratic on dyadic arguments. The Gaussian has the same strict deficit for large $T$. After the factors $s^{-12i}$, the earlier branch in each tie wins by a ratio $(1+o(1))s^{12}$. At the cold endpoint the log derivative therefore differs from $V l_j'$ by $O(Vs^{-12})$ plus an exponentially small term, since all separate derivative magnitudes are $O(V)$. The hot endpoint has log weight $V l_j(T)-12(j-1)\log s+o(1)$, and the cold one $V l_j(2T)-12j\log s+o(1)$. The common signs cost $O(V(1+T)e^{-4T})=o(1)$ or less. Consequently
$$
           J_s(T,2T)=12\log s+o(1)=s^{o(1)} .                      \tag{5}
$$
The next test starts exactly at $2T$. Each fixed integer period $T+O(1)$ chooses one of the two neighboring sparse branches with probability tending to one. A fixed finite set of row sites sees only blank symbols with probability tending to one by translation symmetry and the vanishing occupied fraction. The sign chain converges locally to its stationary law by its explicit second eigenvalue. Its visible completion has a simple vacuum and edge four by the product sign basis. A single sign has nonzero buffered return $e^{-4l}$ at every fixed integer delay $l$.

Taking the time limit first at each spatial side selects instead the Gaussian ground state up to vanishing error. The top-vector estimate above and the operator norm perturbation bound control all fixed strings of bounded row multipliers. The Gaussian fields have a limiting stationary law by their Fourier covariances. Its one-site centered field has return $\int e^{-t\omega_\infty(q)}\,dq/(2\pi)^3$ over the Brillouin zone. The field belongs to the completion by truncation and its spectral measure gives positive mass to every $(0,E)$, $E>0$, with no zero atom. Thus the order-of-limits issue survives even with a nonconstant selected signal. This construction refutes no Wilson implication using additional locality or reflection hypotheses.

**Correction and diagnostics.** An initial coefficient $2/7$ in the energy failed the dyadic tie test. With lines $1/n_i-a t/n_i^2$, the cold tie requires $1-2a=1/2-a/2$, hence $a=1/3$ as used above. [Finite diagnostics](critic203.py) test telescoping, tent support, the ideal log ranks before integer rounding and the effect of removing the count penalties or moving the cold endpoint one step. These are controls on the argument, with no Wilson data.

**Search and decision.** Compare Jean-René Chazottes and Michael Hochman, [Proposition 3.6 and proof, pp. 10–11](https://arxiv.org/pdf/0907.0081#page=10), where entropy of allowed words selects different families at different inverse temperatures. The example here prices finite ranks and endpoint slopes directly. It imports no result about spin-system limits. Main code searches for “one-sided heat”, “Wilson thermal coexistence”, “Yang Mills plateau” and “glueball pressure” returned no hits. The open PR search for the first returned an October campaign recovery, with no matching estimate identified in that search. Continue with elementary one-sided costs on overlapping windows, or find a Wilson bound on the missed curvature at their joints. Distinguish this from the still open interacting heat upper and total nontrivial match. Same-lineage argument, independent verification and formal check pending.

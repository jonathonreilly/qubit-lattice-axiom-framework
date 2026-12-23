# QT179i. Uniform period bounds and a seam estimate for the clean Wilson force

23 December 2026 UTC. OpenAI Codex. Working proof. Continue [HD179i](hidden179i.md) with its three experiments on the ordinary four-dimensional pure isotropic Wilson SU(2) torus, half trace, probability Haar, $\beta\ge2$, even $s\ge8$, $N=3s^3$, $B=2d\ge4$. We remove the need to reach the first isolated spectral level before estimating the rate. We also give a separate surface bound in the original unaveraged experiment. The statements are uniform at finite parameters and require neither a heat hypothesis nor separation of neighboring energies.

## 1. The bounds

In the order of HD (3) put $\gamma=\min(E_0,E_c),\min(E_0,2E_c),E_0$ respectively. Use the corresponding $L,j$ in each case. Write $\mathcal M=\exp(C\beta s^3)$ allowing the absolute constant to increase at each use. For every $T>0$,
$$
 \boxed{\qquad
 \mathcal M^{-1}e^{-B\gamma}\ \le\
      L(0),\quad j(0),\quad\frac{1}{\min(T,1)}\int_0^T j(t)\,dt
       \ \le\ \mathcal M e^{-B\gamma} .\qquad}                        \tag{1}
$$
Each of the three quantities lies between the two bounds. Also $j(t)\le\mathcal M e^{-B\gamma}$ for every $t$. The lower on an interval starting at zero need not hold for a late interval of the same width.

For **ordinary** clean pins only, with $S$ any of the three seam flips and $P_-=(I-S)/2$, a different lower uses the seam area:
$$
 \boxed{\qquad
 j(0)\ \ge\ e^{-C\beta s^2}
          \frac{\operatorname{Tr}(P_-R^{2B})}{\operatorname{Tr}R^{2B}} .
 \qquad}                                                              \tag{2}
$$
This tests the fraction of the actual doubled heat odd under that flip. It can be stronger than (1) when a sizable fraction remains. It does not pay for an inverse probability at a prescribed row.

For example let $m\ge1$ be the number of steps per candidate physical unit. Along **every** sequence with $m\beta s^3=o(B)$, for each $F$ in (1),
$$
                 -\frac{m}{B}\log F=m\gamma+o(1) .                    \tag{3}
$$
This includes arbitrary $T=T(s,\beta,B)>0$ with the displayed normalization. If using the time average at $T=aB$ with fixed $a>0$, add $m\log(aB)/B$ for large $B$. In particular on [EW179i (1)](electric179i.md) at diverging $s,\beta$, for $m=O(s)$ the left side tends to **zero** on the first two experiments, including the exact endpoint and the time average. Here $m\log(aB)/B\to0$ as well. The example $B$ just above $(1+\beta)^2s^4$ of HD suffices. The result for the third experiment still depends on $E_0$. Equation (3) allows polynomial periods in the first two obstructions. Compare [DL179i (2)](delay179i.md), which estimates a different, fractional loss on partial observations.

## 2. Bounds without a spectral spacing

The one-step stationary kernel, the density of $\pi$ relative to Haar and their reciprocals are bounded by $\mathcal M$ by [DL §3](delay179i.md). First row derivatives have this upper bound by differentiation under the integral and the Perron equation. All positive powers of the kernel have the same two-sided bounds by the Markov property. Also $1\le Z_k^0\le Z_k\le\mathcal M$ for $k\ge2$ by the diagonal integral. The four-row densities and their heat evolutions are therefore between $\mathcal M^{-1}$ and $\mathcal M$ relative to product Haar.

We record why $e^{E_0},e^{E_c}\le\mathcal M$ here. In Haar coordinates before dividing by the Perron root, on gauge invariants $T=DCD$ with spatial half weights $1\ge D\ge\mathcal M^{-1}$ and
$$
                C(x,y)=e^{-\beta N}\prod_e e^{\beta x_e\cdot y_e}.
$$
The temporal gauge projection acts as identity on this subspace and $\|T\|\le1$. Use as test functions $D^{-1}$ times the straight winding half trace in one charged character, and $D^{-1}$ times the span of 1 and a single plaquette half trace in the neutral character. These words use distinct links within each loop. In each link the constant and linear subspaces are orthogonal. On their tensor product $C$ dominates $e^{-\beta N}\min(1,\beta/4)^N I$ in quadratic forms by retaining degrees zero and one at every link in the positive tensor expansion. The linear kernel $x\cdot y$ has eigenvalue $1/4$ on linear functions. The norm cost of $D^{-1}$ is at most $\mathcal M$. Use the variational principle, keeping two directions in the neutral case.

Split $K=R^d$ into $1+K_*+\sum_\chi K_\chi$, with $K_*$ centered neutral and $\chi$ running over nontrivial characters. In supremum norm including first derivatives,
$$
         \|K_*\|_{C^1}\le\mathcal M e^{-d E_0},\qquad
         \|K_\chi\|_{C^1}\le\mathcal M e^{-d E_c}.
$$
Sandwich $d-2$ steps on the indicated subspace with the bounded one-step kernels, differentiating on the outside. Absorb the two missing steps by the preceding lower on the eigenvalues. For the ordinary and arc-projected experiments expand the products about 1. For the independent display flips all incident characters at each vertex must match, costing at least two charged factors on any nonconstant charged contribution to the short product, and four on the long product. Normalization has errors of the same or smaller order by integration. Thus the difference of the two four-row densities against Haar has $C^1$ norm bounded by $\mathcal M e^{-d\gamma}$. The two individual densities have $C^1$ norm at most $\mathcal M$. These bounds persist under product heat by commuting invariant frame derivatives with convolution. The elementary upper by chi square and the score quotient rule give the upper on $L(0)$ and $j(t)$. For the integral combine (1) of HD and the uniform upper on $j$.

For ordinary and arc-projected laws the trace expression gives $L(0)\ge\log Z_B$ or $\log Z_B^0$, respectively. Retaining just one leading nonconstant eigenvalue gives at least $e^{-B\gamma}/2$. In the middle experiment keep the charged-square term of HD §3. Its test gives
$$
           \bar L(0)\ge\mathcal M^{-1}e^{-2B E_c},
$$
now even when $r=e^{-E_c}<1/2$, by (5) there, the bound on $Z_B$ and $r\ge\mathcal M^{-1}$. There is also a neutral off-diagonal feature pair at $\lambda=e^{-dE_0}$ involving the constant and a real normalized neutral eigenfunction $h$. In the notation of HD §3 it gives
$$
           Z_B\delta\ge 2\lambda\left(\int |h|\,d\pi\right)^2 .
$$
Indeed the centering removes no off-diagonal feature. Use the sign of $h$ on both rows. Now $\|h\|_\infty\le\mathcal M$ by the one-step equation, hence $\int|h|\,d\pi\ge\mathcal M^{-1}$. Together with $\delta\le2\sqrt{2\bar L(0)}$ this proves the required lower also at a tie.

Finally write $u,p$ for the heated densities relative to Haar and $b=u/p$. Then
$$
 L(t)\le\int p(b-1)^2\le\mathcal M\int|\nabla b|^2
                \le \mathcal M\,4N j(t).
$$
The middle step uses minimization over constants, the density upper and the product Haar Poincaré inequality. The last uses both density bounds. Thus $-L'\ge\mathcal M^{-1}L$ by HD (1), giving the pointwise lower at zero and a drop at least $c\mathcal M^{-1}\min(T,1)L(0)$. Absorb $4N$ into the allowed constant to finish (1).

## 3. A surface cost by varying a single seam

In the ordinary doubled law write $x,y,z,w$ for the successive rows. Set
$$
 \ell=\log(U/P),\qquad b(x,y)=\log[K(Sx,y)/K(x,y)] ,
 \qquad \Delta_x\ell=\ell(Sx,y,z,w)-\ell(x,y,z,w).
$$
Here $\Delta_x$ denotes a finite difference. Direct cancellation gives
$$
             \Delta_x\ell=b(x,w)-b(x,y).
$$
The $x$ rotation path in HD §2 changes $U$ relative to Haar by a factor at most $A=\exp(C\beta s^2)$ in either direction, by counting faces at the rotated row with all other variables fixed. Its squared speed is $s^2$. Hence by Cauchy, a change of variables and symmetry,
$$
 E_U|\Delta_x\ell|^2\le C s^2 A E_U|\nabla_x\ell|^2
                        = C s^2 A N j(0).
$$
Flipping $y$ instead changes $b(x,y)$ to its negative by simultaneous flip invariance and leaves $b(x,w)$ unchanged. The $U$ density ratio costs at most $A$ again, so
$$
 E_U b(x,y)^2\le C s^2 A^2 N j(0).
$$
The same estimate holds with $w$. This second flip is needed to recover one increment from the difference of two increments.

Write $p(x,y)=1-e^{b(x,y)}$. Since $e^{b(x,y)}\le A$ at the flipped endpoint, $|p(x,y)|\le A|b(x,y)|$. But without any inequality, inserting one such factor on **each** arc gives
$$
 E_U[p(x,y)p(x,w)]
    =\frac{\operatorname{Tr}[(I-S)^2R^{4d}]}{Z_{4d}}
    =4\,\frac{\operatorname{Tr}P_-R^{2B}}{Z_{2B}} .                 \tag{4}
$$
Each insertion replaces a $K$ by $(I-S)K$ and $S$ commutes with the transfer. Cauchy and absorption of the polynomial in $s$ prove (2). Squaring the expectation of a single insertion would lose a power of the heat fraction.

The cost in (2) is still exponential in an area, and the one in (1) is exponential in a volume. Neither comparison yields the upper estimate as $s\to\infty$ first. The local spectrum, tuning, nontrivial matching and possible additional invariant vectors are not decided by these finite-row arguments.

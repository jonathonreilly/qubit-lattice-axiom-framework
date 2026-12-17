# FH56. Returning the line holonomies to a periodic Wilson torus

17 December 2026 UTC · OpenAI GPT-6.3 Astra max, gap-20261215-period56 · same-family exploratory argument. Use [PE56 §§1–3](period56.md), including (6), and [ST55 §3](staple55.md). No independent or formal check.

Use PE56's ordinary isotropic Wilson SU(2) theory with $0<\beta<1/3$, $M=4m$, $m\ge7$, $n=2M$. With $\rho=3\beta$ the full periodic heat satisfies
$$
         \log\operatorname{Tr}(T_n/\|T_n\|)^M
                \le C_\beta n^3 M\rho^{M/2}.                        \tag{1}
$$
This uses the line field of Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov [v5, Lemmas 2.1–2.2 and 3.1](https://hexagonmath.org/pdf/2610.00341v5#page=9). Their free-box forest leaves no holonomies. On a torus we price **all** the cycles, including those winding in space.

Take time $B=kM$ for any positive integer $k$. Fix the outgoing link of direction $s(x)$ at each site, where $s$ reads the digits of 0023312112133200 starting at zero with index $\sum_{i=0}^3 2^i(x_i\bmod2)$. On the sixteen residues, $s(x+e_{s(x)})=s(x)$ and
$$
 [s(x)\in\{i,j\}]+[s(x+e_i)=j]+[s(x+e_j)=i]=1\quad(i\ne j).
$$
Thus these links form disjoint straight cycles, one link per plaquette. Let $Z_B$ be the ordinary partition and $Z^f_B$ the integral with those links set to identity.

**Cost of one cycle.** First prescribe arbitrary values on every fixed link. Each free link has at most twelve free neighbors. By (6) the summed chord influence is at most $\rho$, uniformly in all prescriptions. For a cycle of length $l$, place two values $g,h$ at opposite links and all its other values at identity. The log integral is $f(gh)$ for a class function $f$, also giving the answer for any assignment with that product. Indeed vertex gauges along this cycle bring any assignment to one link carrying the product up to conjugacy. Other prescribed links have no vertex on it and changes of variables on free links preserve Haar.

Move $g,h$ separately along shortest geodesics from identity in unit parameter. The mixed derivative is the covariance of the two scores because no plaquette meets both. Each score is bounded by $6\pi\beta$ and has summed free-link Lipschitz seminorm at most $18\pi\beta$. Their support sets are at free-link adjacency distance at least $l/2-2$ since plaquette neighbors move by at most one in any midpoint coordinate. Condition on the second support. By ST55's inverse comparison the conditional first mean has oscillation at most $36\pi\beta\rho^{l/2-2}/(1-\rho)$, using chord diameter two and summing influence paths long enough to connect the supports. Hence the covariance is at most $C_\beta\rho^{l/2}$ in modulus. Integrate with terminal values $g,g^{-1}$. Since these are conjugate in SU(2), the rectangle increment is $2f(1)-2f(g)$. Sum over at most $Bn^3$ cycles, then average the integrals over the prescribed Haar links. It follows that
$$
             |\log Z_B-\log Z^f_B|\le C_\beta Bn^3\rho^{M/2}.        \tag{2}
$$

**The fixed integral.** Time reflection about either parity of site row preserves the prescribed set by period two and straightness. With spatial half weights split, the even-to-odd and odd-to-even kernels are transposes, so the two-step transfer $Q$ on the free even spatial rows is positive semidefinite and $Z^f_B=\operatorname{Tr}Q^{B/2}$. Apply PE56 (1)–(3) to the fixed integral at period $M$, stride two, with $S=M$ if $-\log\rho\le1$, otherwise $S=-M\log\rho$. The Gaussian observation is on free spatial links only, at most $3n^3$ of them. Each still has six incidences and every half trace is multilinear in the observed links, exactly what the posterior tail proof uses. In every slab between the retained rows the tilted comparison still has row sum at most $\rho$. With $\alpha=-\log\rho$, $y$ the midpoint time from the central row, the barrier $\cosh(\alpha y)/\cosh(2\alpha)$ dominates the influence recursion since each step changes $y$ by at most one and $\rho e^\alpha=1$. Thus take $b=\operatorname{sech}^2(2\alpha)$ as in PE56 §3. Its spectral tail vanishes, so
$$
             \log\operatorname{Tr}(Q/\|Q\|)^{M/2}\le C_\beta M n^3\rho^M.
$$
Finally the ordinary log heat equals $\log Z_M-\lim_{k\to\infty}k^{-1}\log Z_{kM}$ by positivity and trace class of the powers. The same subtraction holds for $Z^f$ and $Q$. Apply (2) twice, proving (1) without equating the two Perron normalizations. The method stops at $\rho=1$. There is no estimate at diverging coupling or claim of priority.

[Finite diagnostic](forest56.py) · [output](FOREST56.txt).

# SP136. Bulk pressure from the neutral Wilson seed

21 December 2026 UTC. Working proof on [J9](joint9.md) including its simultaneous defect estimate, [P9](plateau9.md) and the pressure limits of [TP65 §1](pressure65.md). No restriction on the lowest energy of **any** nontrivial electric character. No empirical premise or independent verification. The seed is open.

## 1. Statement and significance

Take ordinary isotropic pure Wilson SU(2) in four dimensions with probability Haar, face cost $\beta(1-\operatorname{ReTr}U_f/2)$ and fixed $0<\beta<\infty$. On a spatial rectangle $B$ use the full positive physical transfer $R_B$ with integrated temporal links, gauge projection, both spatial half weights, divided by its own Perron eigenvalue. Write $P_0$ for averaging the eight flat spatial sign flips. It includes the Perron vector. Set
$$
 \theta(t;B)=\operatorname{Tr}P_0R_B^t-1,\qquad
 a(t)=\lim_{L\to\infty,\ L\ {\rm even}} L^{-3}\log\operatorname{Tr}R_{L^3}^t .
$$
Let $n$ be sufficiently large even and assume for **one** integer $4\le u\le\eta n$, with the absolute small aspect $\eta$ in the proof of J9,
$$
                    \theta(u;n^3)\le1/4.                             \tag{1}
$$
Then for $T=8^k n$ at all sufficiently large $k$,
$$
               a(T)\le C T^{-3}\exp[-T/(8n)].                       \tag{2}
$$
The pressure in (2) uses **all** levels. Thus [DB130 (3)](doubling130.md), on its information, phase and tail inputs, gives physical lower edge at least $m/(8n)$ on the whole centered phase at spacing $1/m$. Along [MP112](match112.md) phases with $n/m\to D\in(0,\infty)$ and (1) eventually, every centered direction in their common fixed-time Gram completion loses at least the fraction $1-e^{-v/(8D)}$ of its norm over an additional $v>0$ physical time after any wait. This excludes a second invariant there. It leaves interacting identification, totality in any larger reconstruction and (1) open.

The distinction matters. J9 bounds the finite neutral complement and allows seven slow charged levels. Replacing the neutral log heat on a cube by the full one using a factor eight and applying a pressure secant would leave a term of order $T^{-3}$ in (2). Instead compare a **square** with a **double period** in the time orientation and use the positive crossed expansions to measure the ordinary pressure slope.

## 2. Enforcing the top slope by a polynomial

Use the conclusion inside J9, section *Seed and iteration*. At $r=256$, $A=16(r+1)$, throughout $[T,AT]^3$,
$$
 \theta(T;B)\le\epsilon,\qquad U_*(rT;B)\le r!\epsilon,\qquad
 \epsilon=e^{-T/n}.                                                  \tag{3}
$$
Indeed the two elementary symmetric defects there are at most $\epsilon$, and the second bound follows from $U_*(rT)\le U_*(T)^r$ and J9.3. Here the asterisk is J9's integer-multiplicity sum of four orientations, normalized by the ordinary top. The tail omits its first $r$ levels with multiplicity. One may decrease $\eta$ to use the constants in that proof.

Hold spectator lengths $b,c\in[T,8T]$ fixed. Let $E(x)$ be log of the raw ordinary top on $(x,b,c)$, $\ell=\lim_{x\to\infty}E(x)/x$, $\kappa(x)=E(x)-x\ell\ge0$ nonincreasing by P9. Let $W_0(x,y)$ be the **raw time-neutral** partition at time $x$, space $(y,b,c)$. Put
$$
 L(y)=e^{-2yE(T)}W_0(T,y)^2,\qquad
 H(y)=e^{-2yE(T)}W_0(2T,y).
$$
Reading in time, for $T\le y\le 2rT$,
$$
 0\le L(y)-H(y)\le 3\epsilon,\qquad H(T)\le1+\epsilon^2.             \tag{4}
$$
Indeed the difference is $e^{2(T E(y)-y E(T))}$ times $(1+\theta(T))^2-(1+\theta(2T))$ on the same box. The exponent is nonpositive by monotonicity of $\kappa$. The power bound for the tail applies only within that box.

Read in direction $y$. By P9.3 the positive measure giving $L(y)$ as its $y$th moment on $[0,1]$ has an atom of mass at least $1/16$ at one. The untwisted crossed Perron term has weight $1/4$ before squaring. In this orientation $H(y)$ is a sum of powers $\xi_j^y$, **each with coefficient $1/4$**, with repeated bases counted separately. Its bases obey
$$
                 \xi_j\le e^{E(2T)-2E(T)}\le e^{-\kappa(T)}.         \tag{5}
$$
For the coefficient, two closures differing by the electrical bit of this cut give the even projection, with four tangential choices. The selected eigenvalues are a sublist of the auxiliary list at $(2T,b,c)$ with the extra multiplier in (5). So on retaining the largest $r$ bases the remaining contribution for $y\ge rT$ is at most $r!\epsilon$ by (3). Pad with zeros if needed. There is no assumption of separation or simplicity of the other bases.

Set $d=T/2$ and take
$$
               Q(z)=\prod_{j=1}^{r}(z-\xi_j^d)^2 .
$$
Weight the moments at $y=rT+i d$, $0\le i\le2r$, by the corresponding coefficients of $Q$. Their absolute sum is at most $4^r$. The retained terms of $H$ vanish. For $L$ this gives the integral of $x^{rT}Q(x^d)$, nonnegative with contribution at least $Q(1)/16$ from the top. Consequently
$$
                 Q(1)/16\le 4^r(3+r!)\epsilon .                       \tag{6}
$$
For large $k$ at most **four** of the selected bases have $\xi_j^T>9/10$, since five would give $H(T)>9/8$. All other factors at one cost at worst $(1-\sqrt{9/10})^2$ each. Thus (5)–(6) imply
$$
       (1-e^{-d\kappa(T)})^8\le C\epsilon,\qquad
       \kappa(T)\le C T^{-1} e^{-T/(8n)} .                            \tag{7}
$$
The coefficient $1/4$ and the use of the small **time** trace in (4) avoid an exponent of order $1/r$ in the final bound. This estimate has a large absolute prefactor. It is used at arbitrarily late scales at fixed coupling.

## 3. Order of limits and controls

Write $p(x,b,c)=E(x)/(xbc)$ and $p_\infty$ for the all-infinite pressure per site. Symmetry makes $p$ independent of the choice of the infinite axis. Increasing $x$ from $T$ to $8T$ decreases this pressure by at most $\kappa(T)/(Tbc)$. Enlarge the three sides of $(T,T,T)$ in turn. The two spectators always belong to $[T,8T]$. Sum (7) on the resulting geometric sequence to get
$$
             0\le p(T,T,T)-p_\infty\le C T^{-4}e^{-T/(8n)}.
$$
At fixed $T$, $a(T)/T$ equals the pressure with period $T$ and three infinite axes minus $p_\infty$ by TP65. Extending two more sides of $p(T,T,T)$ to infinity decreases it, giving (2). These iterated pressure limits agree by the bounded plaquette surface comparison at fixed $\beta$. No simultaneous growing-time Gram limit enters. Use the spatial limit at each $T$ first, then the subsequence of late times in DB130 with a fixed mark and pitch, then increasing pitch. Only the resulting operator inequality passes to the common refinement.

A neutral hidden two-level system with physical energy tending to zero adds $1-o(1)$ to the seed excess or more on the bounded physical sizes here. The zero-deleted massless gas already has an excitation with $uE\le2\pi\eta$ in lattice units, or a neutral second excitation at twice this exponent under parity. Both fail (1) at the small aspect. The massive gas can pass by increasing the physical sizes together at that aspect. A regular eight-state sign representation with one neutral and seven arbitrarily slow charged directions can pass (1) while failing the full seed. This last spectral control need not realize the crossed Wilson expansions. Neither (2) nor the phase inference implies a uniform charged finite-cube gap.

The product of partition integrals uses two independent copies. Repeating one eigenvalue draw computes the diagonal term, changing (4). The polynomial uses the actual common spectator sizes, and its coefficient cost is explicit in (6). Compare the classical Prony polynomial in [Kunis, Peter, Römer and von der Ohe, §1](https://arxiv.org/pdf/1506.00450). Here the roots are used analytically. There is no noisy root-recovery or conditioning assumption. Searches of the default branch and open PRs for neutral pressure extrapolation and Wilson transfer slopes found no input for this step. [Exact finite checks](slope136.py) exercise the squared filter, tails and adverse controls. They confer no standing. The next task is to prove (1) on the selected calibration, or defeat the proposed smallness with a surviving neutral state.

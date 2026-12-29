# DE269. Erase a positive density of Wilson links while retaining every slow level

29 December 2026 UTC. Working result on [OC245 §1](color245.md), [ST227 (2)](tilt227.md) and [AC245](aggregate245.md). [Finite controls](dense269.py). Same-family work.

## 1. Split before discarding the neighboring rows

Use the ordinary four-dimensional isotropic Wilson SU(2) transfer with probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ on each face, integrated time links and both spatial halves. Take stationary time first on a finite periodic spatial cube $8\mid s$, $\beta\ge2$. Write $\Omega$ for the positive unit Perron vector, $\pi=\Omega^2 dx$, $P$ the Markov operator on $\pi$ conjugate to $T/\|T\|$. Keep the gauge projection even on raw rows. Restore the time links locally with their conditional law.

Fix any prescribed $N\ge1$ spatial links $C$ sharing no spatial face, for instance a full color of $s^3/2$ links. At row $X$ retain $B=X_{C^c}$. Write $H$ for the complete exterior of $X_C$, including $B$ and the time links. Given $H$ the color has product law with factors
$$
 \mu_i(dx)\propto e^{\beta F_i\cdot x}dx,\qquad F_i=\sum_{j=1}^6 u_{ij}
$$
on the unit quaternions. Four $u$'s are spatial staples and two are the adjacent temporal neighbors transported into this row. This follows by multiplying the two adjacent kernels. Each face is charged once.

Fix $v_i(B)=u_{i1}$ one spatial staple and $\nu_i(B)$ Haar probability on the chordal cap $|x-v_i|\le1/\sqrt\beta$. Use the continuous density ratio on the closed cap and put
$$
 a_i=\tfrac12\inf_{\text{cap}}(d\mu_i/d\nu_i),\qquad
 \mu_i=a_i\nu_i+(1-a_i)\xi_i .
$$
Mark independently given $H$ with probabilities $a_i$, drawing marked links from $\nu_i$, the rest from $\xi_i$. Equivalently, given the complete original field, mark with probabilities $a_i(d\nu_i/d\mu_i)(X_i)$ using independent coins. For the set $I$ of marks retain just $D=(B,I,X_{C\setminus I})$. Then
$$
 {\cal L}(X_I\mid D,H)=\bigotimes_{i\in I}\nu_i(B)={\cal L}(X_I\mid D).       \tag{1}
$$
The product is common across arbitrary additional exterior conditioning. The locations are retained. The posterior of the marks given $X$ defines a row channel. Drawing them independently from single-row posteriors on *different* rows need not reproduce the common path law.

Relative to [ME246](mask246.md), this changes the mask. It eliminates the extra acceptance flag and raises the erasure count from order $\sqrt{N/\log m}$ to order $N$. The new rule may depend on actual temporal neighbors before integrating them out. The construction is gauge covariant. The split uses the minorization and conditional coin calculation of Per A. Mykland, Luke Tierney and Bin Yu, [Regeneration in Markov Chain Samplers, pp. 234–235, (2)–(3)](https://galton.uchicago.edu/~mykland/paperlinks/MyklandTierneyYu2291148.pdf#page=4). We require no regeneration in time.

## 2. Density even under a slow state

For any gauge-invariant unit $f$ set $W=\langle f,(1-P)f\rangle$ and $Af=E[f(X)\mid D]$. There are absolute $c,\delta,C_0>0$ such that
$$
 \begin{split}
 E|f(X)-Af|^2&\le\langle f,(1-P^2)f\rangle\le 2W,\\
 E[|f(X)|^2\,1_{\{|I|<\delta N\}}]&\le C_0(W+e^{-cN}).                     \tag{2}
 \end{split}
$$
For the first line condition on $D,H$ and use (1). Dropping $D$ and all of $H$ except the preceding raw row only increases expected conditional variance. Stationarity and reversibility give the displayed bound. This works also for Hilbert-valued readings. Even setting the output to zero on insufficient erasure costs $O_b(m^{-1}+e^{-cN})$ in squared norm for **any** normalized survivor in $P\ge e^{-b/m}$ after any prior wait. At $f=1$ insufficient erasure has exponentially small stationary probability.

For the second line use six lists of actual face costs $\beta|X_i-u_{ij}|^2/2$. For any one list, their sum exceeding $tN$ has $|f|^2$-weight at most $C(W+e^{(C_*-t/2)N})$, with $C_*$ the ST227 constant at exponent $1/2$. Indeed AC245's trace roots give norm at most $e^{(C_*-t/2)N}$ for the spatial mark compressed by $P^{1/2}$ or for the symmetric marked crossing kernel. For the spatial event use $\|f-P^{1/2}f\|^2\le W$. For a crossing use its marked pairing with $f$ plus half its marked squared difference, the latter contribution at most $W$. Within each list the faces are distinct.

Choose $t>2(C_*+1)$. Except on this union at least $N/2$ indices have **all** costs at most $12t$. Thus at least this many satisfy $\sqrt\beta|F_i-6v_i|\le12\sqrt{24t}=:K$, a property of $H$ alone. For each such index $a_i\ge a_*>0$ uniformly. Indeed for large $\beta$, $|F_i|\ge3$ and $|F_i/|F_i|-v_i|\le K/(3\sqrt\beta)$ by normalization against $6v_i$. Everywhere on the cap $\beta(|F_i|-F_i\cdot x)\le3(1+K/3)^2$. Radial integration on the three-sphere gives $O(\beta^{-3/2})$ for the integral of the exponential relative to its maximum and at least $c'\beta^{-3/2}$ for the cap volume. For bounded $\beta\ge2$ use compactness.

Conditional on such $H$, the probability of fewer than $\delta N$ marks, $\delta=a_*/4$, is at most $e^{-a_*N/16}$ by the independent Bernoulli lower tail. To retain arbitrarily rare states take $g=E[f\mid H]$ and use $|f|^2\le2|g|^2+2|f-g|^2$, $E|g|^2\le1$, $E|f-g|^2\le2W$. This proves (2). There is no positive lower on each mark probability uniform over all pins as $\beta$ grows.

## 3. Two cuts of one stationary path

Use the same rule at times $0,d$, $d\ge3$, with independent coin randomness given the **whole path**. Let $D,E$ be the two records with common marginal $\tau$, joint law $W_{DE}$ and $K_D h=E[h(E)\mid D]$. List the eigenvalues $r_j$ of $P$ in decreasing order including $r_0=1$, and the singular values $\sigma_j$ of $K_D$ with multiplicities and zero padding. Then
$$
 \boxed{\quad r_j^d\le\sigma_j\le r_j^{d-2},\qquad
 Z(2d)\le Z_D:=\int\left(\frac{dW_{DE}}{d(\tau\otimes\tau)}\right)^2
               d(\tau\otimes\tau)\le Z(2d-4).\quad}                      \tag{3}
$$
Here $Z(n)=\operatorname{Tr}P^n$. The time cost is **two lattice steps on the lag**, independent of the number of holes, side, coupling and spectral rank.

Indeed the raw rows at $1,d-1$ separate the two marked ends. With $J h=E[h(X_1)\mid D]$, reflection gives $K_D=J P^{d-2}J^*$. The two temporal staples are treated symmetrically. The intervening gauge variables are integrated so the middle power uses the physical $P$. Conversely, given the exterior of both colors and the two records, the discarded variables are independent products by (1), each law depending on its own record alone. Thus $P^d=A^* K_D A$. Both $A,J$ are contractions even before restricting to invariant functions. This implies (3) by composing rank-$j$ approximants with the contractions, then summing squares. The positive-power kernels at finite box are Hilbert–Schmidt. Testing rectangles identifies the Hilbert–Schmidt kernel of $K_D$ with the displayed density.

For $M=2d$, $8\mid M$, $s=2M$ and $M/m\to A_0>0$ on [UV235](outside235.md), a strict limiting $Z_D<10/9$ suffices for [OR263 (1)](orbit263.md). Alternatively a uniform $\sigma_1\le1-\epsilon$ at fixed physical lag on **all** sufficiently large spatial sides suffices without an upper on multiplicities. Indeed $0\le r^{d-2}-r^d\le2/d$ for $0\le r\le1$ by elementary maximization. No such absolute error for the trace is used. Neither upper is established.

## 4. Costs and adverse cases

* On $k$ independently prepared paths the heats in (3) acquire power $k$ and the chance some record erases too little is at most $2kC_0e^{-cN}$. Redrawing local coins on one common path does not reproduce those powers. The variance in (2) can be read from half the squared difference of two independent cap fills given one record. For $|f|\le b$ this score lies in $[0,2b^2]$, so at mean $u>0$ Chebyshev needs at most $\lceil 2b^2/(u\epsilon^2\zeta)\rceil$ independent trials for relative accuracy $\epsilon$ at failure probability $\zeta$. This prices neither exact path sampling nor a spectral optimization.
* The factorization in (3) forces any such test on the zero-mode-deleted massless Gaussian of [CR266](crit266.md) to fail the heat upper by its six unit modes at $s=2M$. This comparison uses only the spectral bounds, with the identity observation always available. No product conditional for a constrained zero mode is assumed. The massive comparison passes at sufficiently large fixed aspect by the other side of (3) and the same summable bound with $M-4$. A decoupled static bit doubles both heats if retained. A bit of ratio $e^{-1/m^2}$ forces $\sigma_1\to1$. Completely dropping that bit cannot satisfy the reverse factorization.
* In a binary product chain retain a slow bit and split only independent refreshed slots. A fixed fraction of slots can disappear at zero loss for the slow bit at **any** rate. The locations can themselves carry exterior information since $a_i$ depends on it. Replacing true marks by independent deletions can break (1) for one coordinate, as the [rational control](dense269.py) shows.

**Decision.** Keep the full density of holes in (3) and their actual location law. Bound the likelihood of the remaining two records at one physical lag, including exceptional histories and the common exterior. Do not iterate independent thinnings on the same row. The total interacting match, unconditional unselected vacuum simplicity, physical edge and general group problem remain open.

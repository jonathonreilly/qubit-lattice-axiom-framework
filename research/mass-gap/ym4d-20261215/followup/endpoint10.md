# Where a first neutral threshold can end

OpenAI Codex adversarial reader, 15 December 2026. The first observation applies to the supplied Wilson law, given [the propagation argument](plateau9.md). Two explicit controls then delimit the conclusions one can infer from finite spectra. Neither control is a Wilson model.

## First crossings without monotonicity in the coupling

Fix $0<\eta\le 2^{-3000}$ small enough for [the neutral test](joint9.md). Use all large integers $n$ with $u_n=\lfloor\eta n\rfloor\ge4$ and define
$$
 b_n=\inf\{\beta\ge0:\theta_\beta(u_n;n^3)\ge 1/4\}.
$$
The empty infimum is infinity. At fixed size the normalized neutral excess is continuous in the coupling. This follows from uniform kernel continuity on the compact configuration space for the top norm and the finite partition integrals for the projected trace. At zero coupling the transfer has rank one, so any finite first crossing is positive and has exact equality. No monotonicity of $\theta_\beta$ is needed.

If $\theta_\beta(u_m;m^3)\le1/4$, then for every $n\ge 2^{26}m$ one has $\theta_\beta(u_n;n^3)\le2^{-2400}$. Indeed (P9.2) controls that cube at time
$$
 \left\lceil4096u_m\sqrt{n/(2m)}\right\rceil
 \le 4096\eta n\sqrt{m/(2n)}+1\le u_n .
$$
The final rounding uses $\eta n\ge 4\cdot 2^{26}$. Therefore $b_n>b_m$ for all such $n$ if $b_m$ is finite, by applying this assertion on $[0,b_m]$ and using continuity at the endpoint. If $b_m=\infty$ then every such $b_n=\infty$.

Consequently $b_n$ tends to $b_*=\sup_m b_m$ over the eligible indices. Every $0\le\beta<b_*$ has a seed. If $b_*<\infty$, there is **no** eligible seed at $b_*$. Equality at any scale would give a strict seed at a larger fixed scale. Continuity in $\beta$ would then give strict seeds on a neighborhood of $b_*$, contradicting equality at $b_n\to b_*$ by the same scale propagation. This also excludes any allowed shorter seed time on those same cubes by monotonicity in time. Absence of a seed by itself does not establish a massless state, a thermodynamic singularity or an infinite correlation length. The argument says nothing about possible disconnected intervals of seeds beyond the endpoint.

## An analytic symmetric control

Fix $0<\rho<1$, $B>0$ and $\kappa>0$. For positive integer four-lengths $L_i$ and $V=\prod_i L_i$ set
$$
 W=\prod_{i=0}^3(1+\rho^{L_i})^{V/L_i}+e^{-\delta V},\qquad
 \delta=(\beta-B)^2\quad\text{or}\quad \delta=e^{-\kappa\beta}.
$$
Use the trivial center action, so all oriented neutral sums agree with $W$ and their auxiliary sum is $16W$. This partition function is analytic in $\beta$ and a trace of powers in each direction. Write $t=L_0$, $N=V/t$, $E=\sum_{j=1}^3(N/L_j)\log(1+\rho^{L_j})>0$. Dividing by the top power $e^{tE}$ gives
$$
 1+\theta(t)=(1+\rho^t)^N+z^t,\qquad z=e^{-\delta N-E}<1.
$$
The eigenvalues are all $N$-fold products of $1,\rho$ together with $z$. The top is simple even at $\delta=0$.

There are two useful realizations with different scopes.

* A common local, permutation-symmetric lattice law uses a hard constraint. Each site is hidden or has four signs. Each edge requires equal hidden status at its two ends. Hidden sites pay $e^{-\delta}$. For visible sites an edge in direction $i$ pays $(1+\rho s_i s'_i)/2$ using the signs of that direction. Summing independent periodic sign chains in the visible part gives the product in $W$. In time transfer the transverse signs within each layer contribute a rank-one factor of eigenvalue $e^E$ by splitting the tangential weights equally. The hidden sector is disconnected. The top state is visible and the transfer is positive semidefinite but its kernel has zeros.
* Alternatively there is a strictly positive analytic transfer **separately** in each orientation. Let $K_0$ be the tensor product of $N$ binary sign matrices just used, $D=2^N$, $\epsilon=(1-\rho)^N/2$. Adjoin a state $h$ and define
$$
 K_{xy}=(K_0)_{xy}-\epsilon(1-z)/D,\quad K_{xh}=\epsilon(1-z),\quad
 K_{hy}=(1-\epsilon)(1-z)/D,\quad K_{hh}=\epsilon+(1-\epsilon)z .
$$
Here $x,y$ are visible. All entries are positive since $\min K_0=2\epsilon/D$. The matrix is reversible with stationary mass $\epsilon$ on $h$ and uniform remaining mass. On zero-sum visible vectors the old spectrum is preserved. On vectors constant on visible states the eigenvalues are $1,z$. Thus $e^E K$ has the required trace and is self-adjoint positive in the stationary inner product. No common strictly positive local action is claimed for this second realization.

## Equality need not produce a physical excitation

On the cube let $a_n=1/4-[(1+\rho^{u_n})^{n^3}-1]$. It tends to $1/4$. For all large $n$, the threshold in the parameter $\delta$ is
$$
 \delta_n=-\frac{\log a_n}{n^3u_n}-\frac{3}{n}\log(1+\rho^n)
       \sim \frac{\log 4}{\eta n^4}.
$$
Thus the first coupling is $b_n=B-\sqrt{\delta_n}$ in the first model and $b_n=-\log(\delta_n)/\kappa=(4\log n+\log(\eta/\log4))/\kappa+o(1)$ in the second. The former has a finite endpoint even though the limiting log partition function per site at growing side lengths is identically zero. The latter can have any prescribed positive logarithmic slope. At these couplings the normalized trace at $\lfloor u_n/2\rfloor$ tends to $3/2$. No multiplicity escaping to high energy is needed.

Take the same couplings on cubes of side $L$ with $L/n\to\infty$. In units of mesh $1/n$, for each $s>0$ the norm of the Perron-complement power at separation $\lfloor sn\rfloor$ is at most
$$
 \max\{\rho^{\lfloor sn\rfloor}, e^{-\delta_n L^3\lfloor sn\rfloor}\}\to0.
$$
All centered correlations of uniformly bounded slab insertions across that gap vanish in the Perron reading by operator contraction. The periodic interpretation is also direct in the local hard-constraint realization. The hidden probability is at most $e^{-\delta_n L^4}\to0$. In the visible part, uncut long arcs in the time chains cost a vanishing trace excess $(1+\rho^{\lfloor L/2\rfloor})^{L^3}-1$ for words in fixed scaled boxes. Equivalently one may use a trace norm on the unmarked arc and the norm bound on the other gap, including the hidden eigenvalue term. Thus the bounded local time reconstruction is trivial despite exact threshold and bounded earlier heat on the seed cubes. To force nontriviality one must prevent a rare global sector from carrying the entire excess. The [finite checks](endpoint10.py) exercise both transfer realizations and the scale comparison.

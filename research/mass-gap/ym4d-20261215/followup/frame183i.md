# CF183i. Comparing the two colour frames of a Wilson bridge

23 December 2026 UTC. OpenAI Codex. Working argument. Use the tiles of [RP183i](pins183i.md) on the **ordinary** period $n$ with $\beta\ge n^{84}$, $i=j\pm k$, $c=n-i$ and $1\le k\le j/2$. Use divisible sides or take the upper limit in $s$ at fixed parameters in every bound. The goal is a displacement depending on the two spatial pins alone whose expected work can be computed in either arm. A spanning tree in each row leaves a relative rotation to estimate. We do not assume the two row gauges have already been aligned.

## 1. Entropy in one tile

Use $e,L,V,J$ of RP. Put $M=V/n^3$ and $\epsilon=(e n^3)^{1/2}+M^{-1/2}=o(n^{-2})$. Let $\nu$ be the tile marginal of the Wilson law in RP tree coordinates, keeping the root links. Take the measure
$$
        d\gamma = J_n(I)^{-1} c_\beta^{En} e^{-Q_O}\,da\,dv\,dH
$$
on the unrestricted triples and Haar root links. Its mass is at most one. Then
$$
                       D_{\rm KL}(\nu\Vert\gamma)\le C V e .          \tag{1}
$$
Divergence against a subprobability means the integral of the log density ratio with no change of normalization.

Here is a tail detail used in the argument. In an ordinary periodic box with $N$ vertices, let $H_A$ denote the action on any subset of faces. Then
$$
                E\exp(H_A/12)\le \exp(C |A| J).
$$
As in [EN55 §1](entropy55.md) and [RC55 §3](rare55.md), first use one face orientation and exponent $1/2$. In either axis of the face the marked transfer on a step has reduced coupling on a subset of its transverse links and is positive. Indeed the individual kernels $\exp(b x\cdot y)$ on unit quaternions are positive by the exponential series, the product commutes with gauge projection and the two spatial weights agree. For a transverse axis write the factor as $T^{1/2} M_t T^{1/2}$ with the positive row multiplier $M_t$. All transfers are Hilbert–Schmidt on the compact row spaces, and all multipliers bounded at fixed size. Trace Hölder along the axis bounds the marked ratio by the geometric mean of those repeating one layer throughout. Repeat in all four directions. The fraction of final patterns marked everywhere is $|A|/N$. The fully marked integral is at most one, while the ordinary integral is at least $\exp(-CNJ)$ by restricting all links to radius $\beta^{-1/2}$. Hölder over six orientations proves the bound. In particular internal action above $C_0 n V J$ in one tile has probability at most $\exp(-c n V J)$ for sufficiently large fixed $C_0$.

For (1) compare the full law to the product of $\gamma$ over tiles and unused probability Haar on the remaining variables in tree coordinates. The log Haar corrections are nonpositive. The lower partition bound of RP §4 pays $O(Ve)$ per cube. The remaining term per cube is at most the expectation of $Q_O$ minus internal action. On the event of bounded action just given, RP (6) applies. Else $Q_O\le C nV\beta$ on principal coordinates, negligible in mean there. Crossing actions only help. Relative entropy to a product dominates the sum of the marginal entropies by the chain rule, also for subprobabilities after extracting their masses. All full cubes have the same marginal by translation covariance of the within-cube construction. This proves (1), using RP's vanishing fringe cost in the limit for general sides.

## 2. What can be read in one arm

Fix a compact frequency interval $0<d\le n\omega\le b<\infty$, $d<b$. Constants in this and the next section may depend on the interval. There are order $M$ spatial modes there. On the chosen $i$-arm express every transverse row in the starting frame by the ordered products of its root rotations. Write the initial row as $x$, the terminal as $R z$, where $z$ is in its own tree frame. Write $U$ for the net rotation around the whole time circle in this convention. Let $\nu_H$ denote the conditional distribution at fixed roots, $\gamma_H$ the **normalized** Gaussian there. Then
$$
   E D_{\rm KL}(\nu_H\Vert\gamma_H)\le CVe,\qquad
                     E\|U-I\|_{\rm F}^2\le C e n^3 .                \tag{2}
$$
Indeed the root marginal of $\gamma$ is Haar times $J_n(O)/J_n(I)$. The chain rule gives the conditional divergence, root entropy against Haar, and the mean log determinant cost. With eigenphases $\theta$ of $U$ each mode before colour multiplicity contributes
$$
  \tfrac12\sum_\theta\log\left(1+
             \frac{2 e^{-n\omega}(1-\cos\theta)}{(1-e^{-n\omega})^2}\right)
$$
to the cost, by the same roots of unity product as RP (3) with phase. It is nonnegative everywhere and at least $c_{d,b}\|U-I\|_{\rm F}^2$ throughout the interval. This gives (2).

Consider a vector $Y$ of $O(M)$ real linear readings of the transported transverse arm in that interval. The coefficients in this frame are deterministic, and suppose its identity Gaussian covariance has operator norm bounded by a constant. Then for any deterministic symmetric matrix $B$ of bounded norm on these readings,
$$
       E_\nu |Y^T B Y-E_I[Y^T B Y]|\le C M\epsilon.                  \tag{3}
$$
The interval may be a fixed union. To see the uniformity, the two endpoint precision at fixed roots is the identity one with just the complementary $B_c$ cross term rotated by $U$ or its inverse. Both precisions are bounded above and below by positive multiples of $1/n$ on the interval, by the hyperbolic formulas. Their difference is $O(\|U-I\|_{\rm F}/n)$ in operator norm. The same relative covariance comparison holds after inversion. The conditional Gaussian bridge in the chosen arm given endpoints, after transport, has identical linear mean map and covariance for all roots. By total covariance the comparison therefore holds on $Y$, with absolute operator error $O(\|U-I\|_{\rm F})$. This bounds the trace error after averaging by (2).

For the conditional fluctuation diagonalize the Gaussian quadratic. For $|t|\le c$, its centered log moment at $t$ costs at most $CMt^2$ since the eigenvalues are bounded and there are $O(M)$ of them. For the absolute centered difference add $\log 2$ for the two signs. Use entropy duality under $\nu_H$ and average using (2), obtaining $(CVe+\log2)/t+CMt$ for positive $t$. Take $t=\epsilon$. This proves (3) for **absolute errors of the quadratic sums**, without requiring a bound at specified root values in the Wilson conditional.

## 3. An estimate using only the pins

Choose a second fixed compact interval of positive length in $(0,\infty)$ disjoint from $[d,b]$. On it define the $3\times3$ matrix
$$
  A=\frac{\sum_\lambda x_\lambda z_\lambda^T}
           {\sum_\lambda \cosh(k\omega_\lambda)/
                       [2\sinh(\omega_\lambda)\sinh(j\omega_\lambda)]}.
$$
The index ranges over spatial transverse modes in this second interval, with vector colours. The denominator is the identity cross covariance summed for one colour by inversion of the two-row precision at period $n$. It is comparable to $nM$. Project $A$ in Frobenius norm onto the closed ball of radius two centered at zero to obtain $\widehat R$. Then
$$
              E\|\widehat R-R\|_{\rm F}\le C\epsilon .                \tag{4}
$$
Indeed (3) on the second interval with $x/\sqrt n,R z/\sqrt n$ controls all nine entries of $A R^T-I$ before clipping. Use the polarization identity and the distance contraction of ball projection, which fixes every rotation here. The matrix itself need not be orthogonal.

For the duplicate experiment of [SL183i](loss183i.md), the **same** $\widehat R$ obeys (4) separately for the net rotation along each arm, since each has the ordinary single-arm marginal. If a quadratic sum in (3) uses $R z/\sqrt n$, one may replace that reading by $\widehat R z/\sqrt n$ at additional cost $O(M\epsilon)$ in expected absolute error. Indeed bound the change by $C\|\widehat R-R\|_{\rm F}$ times the sum of squared norms of the input readings including $Rz/\sqrt n$. Their mean under the identity Gaussian is $O(M)$, and their absolute deviations from that mean cost $O(M\epsilon)$ by (3). Use (4) on the mean and boundedness of the matrix difference on the deviations. No independence of the two intervals in Wilson theory is used.

These estimates involve only a bounded range of $n\omega$ at a time. The required interval can be enlarged **after** the limit. They supply no uniform alignment at a fixed coupling through arbitrarily late periods. Independent checks pending.

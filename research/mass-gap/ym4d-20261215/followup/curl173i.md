# CU173i. A local covariance estimate with a growing stencil

22 December 2026 UTC. OpenAI Codex. Working argument, independent check requested. Use ordinary isotropic Wilson SU(2) with product probability Haar and cost $\beta(1-\operatorname{Re} U_p)$ on each positive plaquette, real quaternion part equal to half trace. Put $\epsilon=\beta^{-1/2}$, $K=\lfloor\epsilon^{-1/70}\rfloor$, $M=K^{20}$. All periods are even and at least $64/\epsilon$. We only need sufficiently small $\epsilon$. This is a finite version of the covariance step of [FG78](fixed78.md). It uses no convergence statement for a growing field law.

## 1. Estimate

Take $F_p=\epsilon^{-1}\operatorname{Im} U_p$ at the base, positive coordinate orientations, and use the negative for reversed orientation at the same base. Bring colors to one vertex by adjoint transport. For paths of length $O(K)$ in one embedded neighborhood and two such transported faces,
$$
 \left| E F_p^a F_b^c-\delta_{ac}P_{pb}\right|\le C K^{-5},
 \qquad P=d d^*/\Delta \text{ on two-forms on }\mathbb Z^4.           \tag{1}
$$
Here $d$ is forward coboundary, $d^*$ its counting adjoint and $\Delta=d^*d+dd^*$ is the positive scalar lattice Laplacian on each component. Use the Fourier multiplier a.e. The paths are prescribed, including when a path traverses a measured link. In particular two scalar stencils of coefficient first norms $O(K^2)$ may be paired at additive error $O(K^{-1})$. We will take the color trace before making this replacement if a path-dependent large frame is present.

The estimates used below are $\|1-U_p\|_q\le C_q\epsilon$ for each fixed finite $q$ by [TM138 (1)](tails138.md), and $\|1-U_{b\times b}\|_2\le C\epsilon b$ for $b\le M$ by [LM152i (3)–(4)](motion152i.md) on a straight line. For the latter the derivative series after the first factor is bounded by $C\exp(C\epsilon^2 b)$. These estimates apply under the full periodic law. A change of path along a loop of length $O(m)$ in an embedded box changes a transport by $O_q(\epsilon m^2)$ in $L^q$ by sorting steps and filling with faces. This notation indicates a norm bound. It also applies on multiplying by a fixed number of $F$'s, by Hölder.

## 2. A discrete Poisson equation

Fix $b$ now as a face index at zero. For each first face $p$ with offset of size at most $4M$ use the shortest coordinate path to the frame of $b$ and set $C_p=E(F_p\cdot F_b)/3$ in this frame. Gauge invariance gives a scalar color covariance. Uniformly within distance $3M$,
$$
                  d^* C=d^*\mathbf1_b+O(\epsilon M^2),\qquad
                  d C=O(\epsilon M^2),                               \tag{2}
$$
where $\mathbf1_b$ is the unit two-cochain. These are additive errors per entry.

For the first identity vary one link $e$ by left multiplication in each imaginary unit direction with speed $\epsilon$. The three derivatives of the full action are the oriented sum of the scaled imaginary parts of all incident faces, based at the varying link's source. Indeed cycling to that link and differentiating gives the sign of its occurrence, using the adjacent transport for a reversed occurrence. Pair with $F_b$ transported to the same vertex by a fixed path. In the resulting inner products, changing to the paths defining $C$ costs $O(\epsilon M^2)$. By Haar integration by parts the mean pairing equals the mean sum of the corresponding derivatives of the test components. When the derivative hits a transport the cost is $O(\epsilon M)$ by counting occurrences. When it hits the face itself, moving the insertion to the common frame gives the incidence sign times the identity in color up to $O_1(\epsilon M^2)$, using the path bound and $U_b=1+O_1(\epsilon)$. Take the trace divided by three. This computation includes the derivative of the measuring frame.

On a unit cube the six oriented plaquette products transported to a common corner in boundary order multiply to one. For example attach the faces of the surface with one face removed along a boundary path, conjugating each new face by the path to its attachment and cancelling reverse steps, then close by the remaining face. The linear term in imaginary parts is the signed sum, with remainder $O_2(\epsilon^2)$ by the moment bound. Divide by $\epsilon$, transport to zero, and compare paths as above to get the second identity. Consequently
$$
              \Delta(C-P\mathbf1_b)=O(\epsilon M^2)
$$
there with a one-step margin, since $\Delta P\mathbf1_b=dd^*\mathbf1_b$.

## 3. The constant part on a finite box

Let $Q=I-\tau\Delta$ for a fixed $0<\tau<1/16$. For offsets $O(K)$ telescope through $M$ lazy walk steps. The total error in replacing $C-P\mathbf1_b$ by its $Q^M$ average is $O(\epsilon M^3)$. The average of $P\mathbf1_b$ is $O(M^{-2})$ by Fourier inversion since $\|P(p)\|\le1$ and $0\le Q(p)\le e^{-c|p|^2}$ on the principal torus.

Set $l=\lfloor M^{1/4}\rfloor$. Averaging the first face over an $l$-square in its own directions changes the $Q^M$ average of $C$ by $O(l/\sqrt M)$. Indeed the walk law changes by $O(M^{-1/2})$ in first norm under one unit shift. At each step retain a fixed positive probability of a fair choice between zero and this unit step, taking the rest from a residual law. The binomial mass for the retained steps is unimodal with maximum $O((1+\#\text{retained})^{-1/2})$ by the central binomial bound. The number retained is of order $M$ except with probability $O(1/M)$ by Chebyshev. Convolution cannot increase the first norm. This proof works also in three dimensions.

At any such offset the averaged transported field on this square has second norm at most
$$
                C(l^{-1}+\epsilon l^2+\epsilon M^2).
$$
Indeed replace the paths by the common path to the square and the paths in a plaquette tiling of its boundary holonomy. One may add strips row by row using paths of length $O(l)$ inside the square. For unit quaternions $g_i$, the error between the product minus one and $\sum(g_i-1)$ is bounded by $\sum_{i<j}|1-g_i||1-g_j|$ by telescoping. Thus after dividing by $\epsilon l^2$ the product error costs $O_2(\epsilon l^2)$. The boundary costs $C/l$ by the straight-line estimate. Pair with the fixed second face by Cauchy. Altogether the error is $O(M^{-1/4}+\epsilon M^3)=O(K^{-5})$ since $\epsilon\le K^{-70}$. Final path changes at radius $O(K)$ and translation of the second face preserve (1). This rules out a constant covariance contribution at the required accuracy without a uniform asymptotic expansion of the action.

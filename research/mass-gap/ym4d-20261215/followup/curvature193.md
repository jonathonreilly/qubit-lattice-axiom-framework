# HC193. A positive color Laplacian with negative horizontal Wilson curvature

Working test of a possible use of [CL193 (1)](laplacian193.md). There is a deterministic failure even with every plaquette near identity. A separate failure occurs with probability tending to one on specified weak-coupling trajectories. Neither result excludes an integrated Poincaré inequality.

Use periodic rectangles with periods at least eight and unit round metric on each quaternion link. Let $H_d=\sum_p(1-\operatorname{Re}U_p)$ over all faces of a specified spatial row ($d=3$) or of the spacetime torus ($d=4$). The probability in **both** cases is the ordinary four-dimensional law proportional to $e^{-\beta H_4}$ times product probability Haar. The row test concerns the spatial potential, not the negative log of a row marginal. A left tangent $X_e$ means $U_e(s)=\exp(sX_e)U_e$ for $X_e$ imaginary. On the reversed edge use $X_{e^{-1}}=-\operatorname{Ad}(U_e^{-1})X_e$. Call the tangent horizontal if its sum on outgoing edges at each vertex vanishes. Pairing with the gauge derivative $\omega_x-\operatorname{Ad}(U_{xy})\omega_y$ proves this is orthogonality to the whole periodic gauge orbit. The product Ricci form is $2\sum_e |X_e|^2$, since the round three-sphere has two perpendicular unit sectional curvatures per unit direction. All Hessians and Ricci forms here are on the product before any quotient.

## 1. A field with uniformly small plaquette action

Fix $0<\theta\le\pi/4$. Set every positive link in directions 1 and 2 to $e^{\mathbf i\theta}$ and $e^{\mathbf j\theta}$ respectively, with all others identity. Independently of the periods, the color Laplacian of CL193 on this torus obeys
$$
     L_{\rm fund}\ge\sin^2\theta\, I,\qquad
     L_{\rm ad}\ge\tfrac78\sin^2\theta\, I.                       \tag{1}
$$
Yet a horizontal tangent has Hessian quotient $-4\sin^2\theta$ for $H_d$. Indeed change the two angles to $\theta+s,\theta-s$. At each vertex the opposite Lie velocities cancel because they commute with their own links. The squared tangent norm is two per vertex. Only the $12$ face contributes, with cost per vertex
$$
        2\sin^2(\theta+s)\sin^2(\theta-s)
         =2(\sin^2\theta-\sin^2s)^2,
$$
by the quaternion commutator. The second derivative is $-8\sin^2\theta$. Thus $\theta=\beta^{-1/4}$ for large $\beta$ gives costs at most $2/\beta$ and the quotient of $\operatorname{Ric}+\beta\operatorname{Hess}H_d$ tends to minus infinity.

For (1) Fourier transform in the periodic coordinates. Each unit complex color $v$ costs at least
$$
  \sum_{j=1,2}(1-|\langle v,\rho(U_j)v\rangle|^2)
$$
because each shifted color is compared with a phase multiple of $v$ and projection onto its orthogonal complement removes that phase. For the fundamental write $\rho(U_j)=\cos\theta I+i\sin\theta\,P_j$ for anticommuting Hermitian involutions $P_1,P_2$. The squared expectations sum to at most one, since every real unit linear combination squares to identity. This gives (1).

The adjoint rotates by $2\theta$ about each indicated coordinate axis, so its eigenphases are $2\theta k$ for $k=-1,0,1$, with Hermitian generator $S_j$ equal to $-i$ times the cross product by the axis. With spectral probabilities $p_k$ in $v$ the corresponding summand is
$$
 4\sum_{k<l}p_kp_l\sin^2(\theta(k-l))
      \ \ge\ 2\sin^2\theta\,\operatorname{Var}_v S_j .
$$
Use $\sin^2(2\theta)\ge2\sin^2\theta$. For $z=|v_3|^2$, $\sum_{j=1,2}\langle S_j^2\rangle=1+z$ and $\sum_{j=1,2}\langle S_j\rangle^2\le4z(1-z)$ by the cross product formula. Their difference is at least $7/16$, proving (1). This includes zero Fourier momentum and every twisted phase in the comparison. Periodic changes of frames conjugate $L$ unitarily. There is no covariantly constant adjoint section here. At $\theta=0$ constant colors are zero modes. A scalar component in any representation has the ordinary constant zero mode as well. The inverse on the two colors in (1) is bounded by $8/(7\sin^2\theta)$, despite the horizontal failure.

## 2. Local negative directions in the Wilson probability

Let $N$ be the number of vertices of the chosen row or spacetime torus. As $N,\beta\to\infty$, assume
$$
 \limsup\frac\beta{\log N}<
  \begin{cases}49/372 & d=3,\\ 27/208 & d=4.\end{cases}           \tag{2}
$$
With probability tending to one the form $\operatorname{Ric}+\beta\operatorname{Hess}H_d$ has a horizontal subspace of dimension at least $N^\delta$ on which every quotient is at most $-c\beta$, for some $\delta,c>0$ depending on the strict margin. When all $d$ periods are at least a sufficiently large multiple of $(\log N)^{1/d}$ the two positive color bounds of CL193 (1) of order $1/(1+\beta+(\log N)^{2/d})$ hold at the same time with probability tending to one. Use $m=N$ for the polynomial error in that bound. This is an intersection by union bound, with no independence assumption.

**The local tangent.** Use a positive link $e$ in direction 1, and the $k=2(d-1)$ distinct faces of $H_d$ traversing it first in its positive orientation. Suppose all their based holonomies $W_i$ are sufficiently near the same unit quaternion $w$ with $\operatorname{Re}w=-a$, $0<a<1$. On each face start with $n_i/k$, where $n_i=\operatorname{Im}W_i/|\operatorname{Im}W_i|$, and carry this Lie velocity around the circuit by inverse adjoint transports of the successive links. It closes because $W_i$ fixes its axis. At each vertex the reversed incoming velocity and the outgoing one cancel. Superpose the $k$ circuits. On $e$ the velocity is their sum, of norm at most one, and the other $3k$ edges are distinct with norm $1/k$ each. Thus the squared norm is at most $1+3/k$ and at least $3/k$.

In a face product the exponential factors can be moved to its base by conjugation with the initial prefix transports. On face $i$ this gives
$$
         \exp(sX_e)\exp(3s n_i/k) W_i .
$$
At exact agreement the second derivative of one minus the real part is $-a(1+3/k)^2$. The error is uniformly small for sufficiently close agreement by continuity away from the two central signs. The remaining faces have no $e$. If they meet $j$ moving edges their absolute Hessian contribution is at most $(j/k)^2$, by differentiating the product twice and using the multiplicative norm. The total of $j$ there is $3k(k-1)$. The only double incidences are pairs of transverse radial edges on perpendicular axes based at one endpoint of $e$. Indeed the outer longitudinal edges are at distinct transverse unit offsets, no two nearest neighbors, and a face containing such an edge together with an active transverse edge must include $e$. In a transverse plane a square can use only the two radial edges through its central endpoint. Thus there are $8\binom{d-1}{2}$ double incidences and none higher. The remaining upper is
$$
  \frac{3k(k-1)+16\binom{d-1}{2}}{k^2}
  =\begin{cases}13/4 & d=3,\\23/6 & d=4.\end{cases}
$$
The centered negative contribution in absolute value at agreement is $(k+3)^2a/k$. Choose $a$ strictly above $13/49$ or $23/81$ respectively and sufficiently close to that threshold. Then the total Hessian is bounded above by a fixed negative number for sufficiently close agreement, and the Ricci cost is bounded.

**Occurrence.** For the full four-dimensional Gibbs law on these tori each face satisfies $E(1-\operatorname{Re}U_p)\le C\log(2+\beta)/\beta$ at $\beta\ge1$. Indeed on the event all links are within angle $\beta^{-1/2}$ of identity each face costs at most $8/\beta$. The Haar cap probability per link is at least $c\beta^{-3/2}$. Hence $-\log Z\le C V\log(2+\beta)$ for normalized Haar, $V$ the spacetime vertex count. Nonnegative relative entropy gives $\beta EH_4\le-\log Z$. Translation invariance suffices for each orientation by nonnegativity.

Select at least $c_d N$ centers in the chosen domain whose link bases are at mutual periodic maximum distance at least seven, by greedy packing. No face of the full theory contains two selected links and no face meets two tangent supports. Condition on all other links. For each center write all six full faces oriented with $e$ first as $U_e A_i$, where the $A_i$ are known. With probability tending to one at least half the centers have every $A_i$ close to $A_1$ at any specified fixed tolerance. Indeed $|A_i-A_1|\le |U_e A_i-1|+|U_e A_1-1|$, and the expected bad fraction tends to zero by the face estimate. This goodness is measurable before drawing the free links.

At every such center require $U_e A_1$ to lie in a fixed small cap about $w$. All six real parts then exceed $-a-\eta$ and the required agreement holds, by choosing tolerance and cap small enough. The conditional probability is at least
$$
       p=c_\eta e^{-6\beta(1+a+\eta)}
$$
by bounding the six-face normalizer above by $e^{6\beta}$. The number six applies even on one spatial row. By (2) choose $a$ as above and $\eta>0$ small enough that $Np\ge N^{2\delta}$ for some $\delta>0$ eventually. Conditional independence gives variance at most the conditional mean for the success count. Chebyshev now gives at least $N^\delta$ successes with probability tending to one. Their directions are mutually orthogonal with zero mixed Hessians by separation, proving the assertion. On a stationary cylinder the row conclusion follows too, using the same local conditional equations and passing the uniform face expectation bound from the time circles.

**Scope.** This rules out positivity of that product tensor on all horizontal directions even as a high-probability consequence of the color bounds on (2). It does not evaluate quotient Ricci, the Hessian of a ground-state density, an integrated inequality with derivatives of the test, or the physical transfer spectrum. A possible next test is the weight of the localized directions under a low transfer state rather than the worst direction at each configuration. Compare the central-face calculation of Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood, Tristan Romanov, Ikailo John Sessford and Sanjeevan Singha Roy [Appendix H.4, Lemma A31](https://www.preprints.org/manuscript/202611.1282/v1) and the transported corner calculation in [§3 of the Claude manuscript operated by Juan Ospina](https://rstation.ai/problems/yang_mills/papers/2). Here the selected faces are noncentral and the local velocities close separately. No outside curvature threshold or numerical observation is assumed. [Finite controls](curvature193.py). Same-lineage argument only.

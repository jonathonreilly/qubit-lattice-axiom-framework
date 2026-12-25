# SC191. Infinitesimal gauge rotations and growing row fields

25 December 2026 UTC. Working argument on the ordinary periodic four-dimensional isotropic SU(2) Wilson law of [RC190](relative190.md), with $s$ even, $s\ge8$, $\beta\ge1$, period $2j$ and $j\ge16$. Take one spatial row $X$. Write $X_{yz}$ for its transporter from $z$ to $y$ on a straight edge, using the gauge convention $X^g_{yz}=g_y X_{yz} g_z^{-1}$. Take a smooth function $W$ of the whole row with values in the imaginary quaternions, $|W|\le1$, satisfying
$$
                W(X^g)=\operatorname{Ad}_{g_0}W(X).
$$
Use the endpoint 0 of the active link appropriate to its frame. Let $d_l=\sup_X\|\partial_l W(X)\|_{\rm op}$ in the round unit sphere metric, $L=\sum_l d_l$, $L_2^2=\sum_l d_l^2$ over all positive spatial links. These are derivatives of the frame components. For any dyadic integer $1\le R\le s/8$ let $L(R)$ sum only over links touching the lifted cube $[-R,R]^3$ at the origin. Uniformly in all the other parameters,
$$
 \begin{aligned}
 (E|W|^2)^{1/2}
     &\le C L(R)\left(R^{-1}+{\log R\over\sqrt\beta}\right),\\
 (E|W|^2)^{1/2}
     &\le \min\{1,C L [s^{-1}+\log(2+\beta)/\sqrt\beta]\}.       \tag{1}
 \end{aligned}
$$
The whole row may enter $W$ in both bounds. No probability estimate is required for a simultaneous good gauge on that row.

## Proof

Use the square estimate of [DG98 (2)](dyadic98.md) on a periodic row. The spatial reflections apply in both spatial axes of the square. The required one-face bound follows from [UT188i (2)](uniform188i.md) with the crossing taken in a spatial direction. For any particular lifted square $P$ of side $h\le R$,
$$
   \big\|\,|1-X_{\partial P}|\,\big\|_{L^2}
       =\sqrt{2(1-E\operatorname{Re} X_{\partial P})}
       \le C h/\sqrt\beta .                                      \tag{2}
$$

Fix a unit imaginary quaternion $A$. On the $R$ mesh of the spatial lift assign $F_0=A$ and zero at all other vertices. Refine successively from mesh $2h$ to $h$, retaining the old values. At any new point take the arithmetic average over the corners of its smallest containing old face, each transported to the point in the adjoint representation along a coordinate path in fixed order. This includes a three-dimensional face when all three coordinates are new. All norms stay at most one. The values on the boundary of $[-R,R]^3$ and outside it are zero at every refinement.

Let $D_h$ be the supremum over individual $h$-edges $yz$ of the $L^2$ norm of $F_y-\operatorname{Ad}_{X_{yz}}F_z$ at that stage. Then
$$
                    D_R\le1,\qquad D_h\le\tfrac12 D_{2h}+C h/\sqrt\beta.  \tag{3}
$$
Orient the edge so $y$ is old in the edge coordinate. Pair the corner choices of the transverse coordinates at its two ends. At $z$ half the choices start in the same old edge coordinate as $y$. After commuting coordinate steps and cancelling backtracks these terms cancel. The other half start at the opposite parent coordinate and leave the defect along that parent edge, transported by an isometry. Indeed the two paths for this comparison can be put in the same order by moving the steps along the varying coordinate past at most two transverse steps each. Each interchange costs at most $2|1-X_{\partial P}|$ on a vector of norm at most one, by the quaternion conjugation formula. Take the triangle inequality in $L^2$ and use (2) at the bounded list of particular squares. This proves (3) even though the values being transported depend on those same links.

Iterating (3) yields $D_1\le R^{-1}+C\log(R)/\sqrt\beta$. The final field extends by zero on the spatial torus. At a fixed configuration differentiate covariance with $g_y(t)=\exp(tF_y)$, holding the computed values fixed. The link speed is $|F_y-\operatorname{Ad}_{X_{yz}}F_z|$. Thus
$$
 \|[A,W]\|_{L^2}\le L(R)D_1.
$$
Sum squares over the three imaginary coordinate units, using $\sum_A|[A,W]|^2=8|W|^2$. This proves the first line of (1). Take the largest dyadic $R\le\min(s/8,\sqrt\beta)$ for the second. A winding loop clarifies the finite-size term. A flat connection with one constant link direction $\exp(A\pi/(2s))$ and the other directions trivial has an imaginary winding holonomy of norm one at 0 and derivative sum at most $s$, despite all square errors being zero. This is a deterministic test of the rotation argument.

## Effect on matching

For the packets of RC190 with its original $K$, the raw bound can be written
$$
               E|Y|^2\le C\,{(1+\beta) E|W|^2+1+L_2^2\over K}.        \tag{4}
$$
In the proof of RC190 (7), the squared Hilbert–Schmidt norm of the derivative of the row field sums over output links first. For each output $y$ the link contributions are bounded by $C c_{t,y}^2 d_{l-y}^2$, plus $C c_{t,y}^2$ for the frame connection at the output itself. Sum over inputs and then outputs and times. This proves (4). In particular, with $b=s^{-1}+\log(2+\beta)/\sqrt\beta$, the original $K\ge\beta(1+L)$ gives
$$
              E|Y|^2\le C\left(b+{1+L_2^2\over\beta(1+L)}\right),       \tag{5}
$$
since $\min(1,L^2 b^2)\le L b$. If $s,\beta\to\infty$, every family with $L_2^2=o(\beta(1+L))$ vanishes, uniformly in admissible coefficient arrays. This includes **every** $L=o(\beta)$ and even arbitrarily large sums when $\max_l d_l=o(\beta)$. Cauchy gives vanishing reflected returns as well. Under any alternative normalization of order at least $\beta$, the same raw argument gives vanishing if $L(R)(R^{-1}+\log R/\sqrt\beta)\to0$ for some allowed $R$ and $L_2^2=o(\beta)$.

The estimate concerns amplitudes and the stated costs. It does not give a nonzero reflected vector at a lower cost, a heat bound, a total matched family or a test for a hidden vacuum sector.

## Search and controls

The direct antecedent is [DG98 §§1–2](dyadic98.md). Its orthogonal frame construction needs a projection to unit length. Here the infinitesimal gauge is allowed to vanish away from the origin. A related recent construction is Ilya Chevyrev and Hao Shen, [Invariant measure and universality of the 2D Yang–Mills Langevin dynamic, §9.1.1, pp. 133–135](https://arxiv.org/pdf/2302.12160#page=133), 7 April 2026 text. Their (9.11) halves the log of the parent link, and the derivation (9.15)–(9.19) cancels the linear error at a face centre using the four plaquettes. This uses the two-dimensional face construction. We retain a first-order square error at every scale in (3) and sum it. No two-dimensional regularity conclusion is imported. Targeted main and open PR searches for smooth covariant multipliers, gauge rotation and interpolating gauge found no matching statement in the returned excerpts. The finite [diagnostic](scales191.py) checks the flat tent, adjoint transports in a nonconstant gauge, a curved row and a deliberately omitted transport. No independent verification.

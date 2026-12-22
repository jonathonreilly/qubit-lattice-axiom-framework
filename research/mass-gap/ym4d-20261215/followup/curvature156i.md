# FC156i. A transported curvature law with distant conditioning

22 December 2026 UTC. OpenAI Codex. Working proof on [GC156i](chart156i.md). All links used by the observable are inside its own box. Compare the single-row calculation in [MP151i](packet151i.md). Here we average over four coordinates, impose vanishing moments along one of them and use the actual conditional Wilson measure. This is a different observable.

## 1. Statement

Use the isotropic SU(2) Wilson law, notation, pins and limits of GC. Let $0<\alpha<\gamma<1/4$ be fixed,
$$
 J=\lfloor\beta^\alpha\rfloor,\quad M=\lfloor\beta^\gamma\rfloor,\quad
 r=M^2/\sqrt\beta,\qquad k>2\alpha/(\gamma-\alpha)
$$
with $k$ a fixed integer. Label coordinates $0,1,2,3$. Take a real smooth compactly supported $\phi$ on $\mathbb R^4$. At a center $z$ take the **scalar** test on positively oriented 23 faces with lower corner $x$,
$$
 w_z(x)=J^{k-2}\nabla_2^k\{\phi((x-z)/J)\},
$$
using forward differences of stride one. Let $P_x$ be the ordered 23 plaquette based at $x$, $T_{zx}$ the ordered path from $z$ to $x$ in coordinate runs with axis 2 **last**, and put
$$
 B_z=\sqrt\beta\sum_x w_z(x)\operatorname{Ad}_{T_{zx}}\operatorname{Im}P_x,
 \qquad F_z=\operatorname{sinc}(|B_z|),\qquad
                   \operatorname{sinc}(u)=\sin(u)/u.                 \tag{1}
$$
Use value one at zero. Each $F_z$ is a bounded gauge-invariant real observation, with support of radius $C_\phi J$ for large $J$. One may use any of the indicated orders independently for each mark. Reflection interchanging and reversing axes 0 and 1 preserves this class with reflected bump and path.

For any fixed finite list with $z/J\to a$ bounded, the joint law of the $F_z$, **uniformly under the distant pins**, tends to the law of the same functions of centered Gaussian three-vectors. Their three components are independent copies with covariance, for a common profile,
$$
 C(a-a')=\int_{\mathbb R^4} e^{ip\cdot(a-a')}
         {p_2^2+p_3^2\over |p|^2}\,p_2^{2k}|\widehat\phi(p)|^2
                                          {d^4p\over(2\pi)^4}.        \tag{2}
$$
Use $\widehat\phi(p)=\int e^{-ipx}\phi(x)\,dx$. Products of the corresponding Fourier factors work for different profiles. In particular the limiting mean is $e^{-C(0)/2}$ and the covariance of two observations with $v=C(0), c=C(a-a')$ is
$$
                 e^{-v}\big(\sinh(c)/c-1\big),                     \tag{3}
$$
with its continuous value at zero. Average $e^{i\omega\cdot B}$ over a uniform unit vector in three dimensions, independently for each observation, to get these formulas.

## 2. Smooth part in the interior

Let $b_*$ be the classical log field of GC. In the middle half of the cube, for each fixed $i$,
$$
          |\nabla^i b_*|\le C_i r M^{-1-i},\qquad
          |\nabla^i \operatorname{Im}P_x(b_*)|\le C_i r M^{-2-i}.   \tag{4}
$$
Here and below pointwise sizes of arrays can include bounded shifts. We give details to make explicit the use of **stationarity** in this step.

Write $b=b_*$. The interior equation for the componentwise positive Laplacian is
$\Delta b=\mathcal N(b)$, where $\mathcal N$ is a finite sum of local products $b\nabla b$ and $b b b$ with smooth bounded coefficients of the nearby logs. Indeed the log derivative of the action has linear part $d^*d b=\Delta b$ by interior divergence zero. Its quadratic part at a constant log configuration vanishes. The local derivative there equals the derivative per site on a periodic constant array, whose action starts at fourth order since the constant plaquettes are commutators. Subtract the same quadratic form on values at one base vertex and telescope the bounded shifts. Taylor with remainder gives the stated cubic terms. This argument needs the full free-link equations from GC §2.

For a scalar array $u$ the interior estimate at scale $l$ is
$$
 |\nabla u(x)|\le C(l^{-1}\sup |u|+l\sup|\Delta u|)                \tag{5}
$$
with suprema in a radius-$l$ box, $l$ above a fixed constant. For example truncate the infinite lattice Green function smoothly at radius $l/2$ as in [EP155i §§3–4](endpoint155i.md). Its first difference has first norm $O(l)$ and the first difference of the cutoff error $\delta-\Delta g$ has first norm $O(l^{-1})$ by the Green difference bounds there. Convolve the identity with $u$.

For clarity, let $d_x$ be distance to the edge of the region of valid equations, omitting fixed collars, and maximize $d_x|b(x)|=A$. At a maximum with $d_x=d$ large, on the radius-$d/2$ box the amplitude is at most $2A/d$. Set $l=\lfloor c d/(1+A)\rfloor$ for sufficiently small constant $c$. If $l$ is below a fixed threshold then $A\le C(1+A)\|b\|_\infty\le C(1+A)r$ already. Otherwise on the radius-$l$ box the gradient is bounded in the middle half by $C A/(d l)$. To see this maximize the gradient times the distance $D$ to this box's boundary. At bounded $D$ use twice the amplitude. Else use (5) with radius $\lfloor D/4\rfloor$, allowing for the equation's fixed shifts. The weighted maximum is bounded by
$$
 C A/d+C l(A/d)\max D|\nabla b|+C l^2(A/d)^3 .
$$
Absorb the middle term. Thus on a box of side comparable with $l$, $|b|\ge A/(2d)$ if $A>0$. The fourth norm bound $Cr$ gives $A/(1+A)\le C r$, proving $A\le C r$. The same gradient argument now gives the first derivative bound on any fixed smaller fraction.

Iterate on nested interior fractions for any fixed number of differences. Given the bounds through order $j\ge1$, take $j$ differences of the equation. The right hand side has size at most $C_j(r/M)\sup_{\rm local}|\nabla^{j+1} b|+C_j r^2 M^{-3-j}$ by the product rule and bounded derivatives of the coefficients. Apply (5) to $\nabla^j b$ with the same distance argument, absorbing $C_j r$ at large $\beta$. Bounded distances use the order-$j$ bound for the weighted maximum. This yields (4) for the logs. The oriented sum in the linear term of a plaquette is a difference, and its remainder starts at second order, giving (4) for the face as well.

## 3. Keeping the path inside the observation

Evaluate (1) in the common chart GC (1). Root conjugations do not affect $F_z$. Put $\xi=S X$, so $b=b_*+\xi/\sqrt\beta$. We claim on the restricted law that, in first mean,
$$
                     B_z=\sum_x w_z(x)(d\xi)_{x,23}+o(1) .          \tag{6}
$$
The constants are uniform over the chart boundaries of GC. Write $w=w_z$, $R_x$ for the classical path rotation, $f_x$ for the classical imaginary face. The test has second norm $O(1)$, first norm $O(J^2)$ and sup norm $O(J^{-2})$. The final coordinate run has the recursion of multiplying by the next link, valid also for negative displacements. Hence $R_x-I=O(Jr/M)$, and differences of order $i\ge1$ in coordinate 2 are $O_i(r M^{-i})$ by (4) and the recursion. Summation by parts $k$ times bounds the background by
$$
             C\sqrt\beta J^{k+2}r M^{-2-k}=C J^2(J/M)^k=o(1).
$$

Expand the imaginary face in $\xi/\sqrt\beta$. The first-order coefficient is $d\xi+O((r/M)\sum_{\rm local}|\xi_e|)$ and the remainder costs $O(1/\beta)$ per face in first mean by GC. Expand the rotation as $R_x+L_x(\xi)/\sqrt\beta$ with remainder bounded by $C(\sum_{e\in T_{zx}}|\xi_e|)^2/\beta$, using products of rotations with bounded derivatives. Here $L_x$ is the sum of bounded linear insertions along the path. The following are the estimates for the resulting terms.

* For the rotation times the linear face, replacing the classical rotation by identity in front of $d\xi$ costs $O(Jr/M)$ by $\|dS\|=1$ and (2) of GC. The local linear error against the classical rotation costs $O(r)$ by $\|S\|\le CM$. In its product with the **change** of rotation use edge moments, giving $C J^3 r/(M\sqrt\beta)=o(1)$ after summation. The nonlinear face remainder uses the exact rotation and costs $C J^2/\sqrt\beta=o(1)$.
* The rotation remainder times $f_x$ or $d\xi/\sqrt\beta$ costs in all $C J^4(r/(M^2\sqrt\beta)+1/\beta)=o(1)$ by bounded third moments. The linear rotation against $f_x$ has coefficients on each path edge given by the insertion, the prior rotations and the remaining rotation applied to $f_x$. For an edge before the final run, its occurrence is independent of $x_2$ at fixed other coordinates. The suffix after that edge satisfies the same final-run recursion. Summing in $x_2$ by parts, the total absolute coefficient over these edges is at most $C J^3 r M^{-2}(J/M)^k=o(1)$, since $Jr/M^2=J/\sqrt\beta$. For a final-run edge, its other three coordinates are fixed and at most $C J$ terms include it. Thus the maximum absolute coefficient is $C r/(JM^2)$ and the second norm over these $O(J^4)$ edges is at most $C Jr/M^2$. Multiplying by $\|S\|\le CM$ costs $O(Jr/M)$. No concentration of the paths at their root has been discarded.
* It remains to price the quadratic term
$$
                   \beta^{-1/2}\sum_x w(x)L_x(\xi)(d\xi)_{x,23}.     \tag{7}
$$
For one real component write the unscaled sum as $X^*B X$. Its matrix has $\|B\|_{\rm HS}\le C J^{3/4}$. Indeed before multiplying on the right by $dS$ of norm one, each column is a path functional times $w(x)$, with norm at most $C |w(x)| J^{3/4}$ by the fourth norm bound on $S$ and Hölder. The variance costs $C\|B\|_{\rm HS}^2$ by the variance inequality of GC §3 applied to this polynomial and $E X X^*\le C I$. In the mean, replacing $E X X^*$ by identity costs after scaling at most $C J^{3/4}(Mr+1)/\sqrt\beta=o(1)$ by GC (2). This leaves the trace contraction.

For the trace use $G d^*=\Delta_1^{-1}d^*$, since the test faces are interior and the image of $d^*$ is co-closed. An entry from such a face $x$ to edge $e$ is at most
$$
                C(1+|e-x|)^{-3}+C M^{-2}\sqrt{\log(2M)} .
$$
To check this use the infinite scalar Green function for each of the incident source edges, truncated at radius $M/4$. At the points in question the cutoff equals one before differencing the sources. The truncation defect has second norm $O(M^{-2})$, and each row of the relative inverse has second norm $O(\sqrt{\log(2M)})$ by the diagonal estimate of GC (6). Sum the bound along each coordinate run, costing $O(1)$ per face. The trace in (7) therefore costs $C J^2/\sqrt\beta=o(1)$. Absolute values of the uncontracted terms would instead cost $O(J^3/\sqrt\beta)$. This proves (6).

## 4. Removing the outer cube

The projection $dS(dS)^*$ is onto curls of relative edge arrays. Extend these curls by zero to the full lattice, where they are still curls since the tangential boundary vanishes. The difference of the infinite curl projection and this projection applied to any of our tests is closed and co-closed in the interior and has bounded second norm. It is harmonic componentwise there, with size $C M^{-2}$ near the tests by [HC155i §2](harmonic155i.md). Pairing against any other test costs $O(J^2/M^2)=o(1)$. Thus the limiting covariance in GC (2) is computed by the infinite projection. Its 23 diagonal multiplier is
$$
          {|e^{ip_2}-1|^2+|e^{ip_3}-1|^2\over\sum_{i=0}^3 |e^{ip_i}-1|^2}
$$
by exterior multiplication by the difference symbol and its adjoint. Change variables to $Jp$ in the Fourier integral. The transforms of the tests divided by $J^2$ converge there to the translated profile transforms times $(ip_2)^k$ by Riemann sums. They decay faster than any fixed inverse power uniformly on the rescaled frequency cube by summation by parts in a largest coordinate. Dominated convergence gives (2). Use GC (2) on every fixed linear combination in (6), then integrate out the immediate exterior as in GC §1. This proves the asserted law with distant pins.

The powers of $\beta$ here concern a growing local region in lattice steps. No input identifies its size with an interacting physical length. No statement about the complete reconstructed algebra is implicit in this test.

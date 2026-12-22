# ST154i. A cost for parallel-link rotations that read both transverse planes

22 December 2026 UTC. OpenAI Codex. Working argument, independent check open. This addresses the difference between the two bounds in [FC152i (2)](floor152i.md) in the regime needed for the displacement of [ED152i](shift152i.md). The estimates use pure isotropic SU(2) Wilson tori, with no assumptions on the running coupling beyond the stated limits.

## 1. Result

Use probability Haar and action $\mathcal S=\beta\sum_f(1-\mathrm{Re}\,U_f)$, where $\mathrm{Re}$ is the scalar part of a unit quaternion. One direction is 1, and the other three are called transverse, including time. On any deterministic set of active direction-1 links take imaginary velocities $v_z$ of length at most one, zero off the set. Each velocity may be any measurable function of **all inactive links**, including the transverse links on both adjacent planes. Rotate by $X_z\mapsto\exp(\alpha v_z)X_z$ on direction-1 links, writing this full change as $R_\alpha$. It preserves product Haar. Define
$$
 D_\alpha(v)=\mathbb E[\mathcal S(R_\alpha X)-\mathcal S(X)],\qquad
 \mathcal Q(v)=D''_0(v)
       =\mathbb E\left[\left(\left.\partial_\alpha\mathcal S(R_\alpha X)
                                                     \right|_0\right)^2\right].
$$
The first quantity is a relative entropy, nonnegative even if the rotations use distant data. The second identity follows by differentiating the partition function at fixed cutoff. No smoothness of the dependence on inactive links is used.

Take $\beta\to\infty$, $J/\sqrt\beta\to\infty$, all periods at least $16J$. On a spatial cube $\Lambda$ of side $J$ and volume $M$ at zero time suppose
$\sum_{z\in\Lambda}\mathbb E |v_z|^2\ge pM$ for fixed $p>0$. Then with a constant depending only on $p$, eventually
$$
 \boxed{\qquad
 \mathcal Q(v)\ge c_p M\sqrt\beta,\qquad
 D_\alpha(v)\ge c_p\alpha^2 M\sqrt\beta
                     \quad(0<\alpha,\ \alpha\beta\to0).
 \qquad}                                                              \tag{1}
$$
Fixed changes of the side and period constants are allowed so long as the enlargement in §5 fits. In particular at speed $1/(J\sqrt\beta)$ the frozen score variance diverges at least as $c_p J/\sqrt\beta$, even with both planes available. The same lower holds for the finite entropy at that angle. For the $[J,6J]^3$ support in FC §5 cover by a bounded number of side-$J$ cubes, one of which has positive mean squared velocity density. Thus retaining the mean absolute response there precludes bounded cost throughout $\beta=o(J^2)$ with $\beta\to\infty$. This includes the range $J/\beta\to0$ where [LR152i (1)](response152i.md) alone would allow the response.

## 2. Local coercivity with a vanishing error per site

Write $\varepsilon=\beta^{-1/2}$. For a positive transverse edge from $z$ to $w=z+e_j$, let $L$ be its link, $Y$ the parallel one on the next plane, and
$$
 U=X_z Y X_w^{-1} L^{-1},\quad F_j=\varepsilon^{-1}\operatorname{Im}U,\quad
 c_j(z)=\varepsilon^{-1}(\operatorname{Ad}_L v_w-v_z).
$$
We use $F_j$ also for its limit below. Cyclically moving the final multiplier gives the scalar part of
$\exp(-\alpha\operatorname{Ad}_L v_w)\exp(\alpha v_z)U$. Exact differentiation gives
$$
 \mathcal Q(v)=\mathbb E\sum_{z,j}
       \left[(\mathrm{Re}\,U)|c_j|^2+2(v_z\times c_j)\cdot F_j\right].
                                                                         \tag{2}
$$
The linear score has mean zero for every allowed velocity. In particular at every active $z$ the conditional mean given all inactive links of
$$
          \sum_j \left(F_j(z)-
              \operatorname{Ad}_{L_{z-e_j,j}^{-1}} F_j(z-e_j)\right)
                                                                         \tag{3}
$$
is zero. Indeed vary just this active link, using Haar invariance. Dropping the signed term of (2) would give a different problem.

Let $B$ be a rectangular box of bases of volume $V$ with all lengths tending to infinity, allowing full periodic lengths. Assume $v$ supported there, still bounded by one. Along **any** sequence as $\beta\to\infty$ with every torus length tending to infinity there is an absolute $\gamma>0$ such that
$$
 \mathcal Q(v)\ \ge
  \gamma\,\mathbb E\sum_{z}\left(|v_z|^2+\sum_j|c_j(z)|^2\right)-o(V).
                                                                         \tag{4}
$$
The error is uniform over the choice of active sets and velocities along the sequence. It gives no relative estimate for vanishing-density velocities. We use it at fixed density after localization.

For a contradiction to (4) by a fixed amount per site take a subsequence and average over a uniform root in $B$ enlarged one site in each direction, so that no nonzero summand is lost. Its volume $V'$ satisfies $V'/V\to1$. By [TM138 (1)](tails138.md) the variables $F_j$ have uniformly bounded fourth moments and $\mathbb E[(1-\mathrm{Re}\,U)|c_j|^2]=o(1)$ in this average if $\mathbb E\sum |c_j|^2$ per site is bounded. More generally, on $1-\mathrm{Re}\,U>\beta^{-1/2}$ use $|c_j|^2\le4\beta$ and the exponential face tail. Off that event use $\beta^{-1/2}|c_j|^2$. By Cauchy in (2), for $\gamma<1/4$ any violating subsequence must therefore have bounded mean square gradient per site. Pass to a further subsequence where its limit is $D$.

## 3. The limit seen from the uniform root

Use an independent uniform rotation of the root frame. Compare velocities, gradients and all face colors at fixed offsets by transport back to the root. For transverse displacements in the root plane use paths in that plane only. The laws have a joint local subsequential limit by the moment bounds. For the gradients at a fixed offset use the total sum over $V'$ and zero outside. Changing a fixed path has vanishing effect in probability, since every fixed loop tends to identity by a finite plaquette filling. Shifting the root by any fixed transverse vector changes its law by $o(1)$ in total variation before transporting. The uniform frame absorbs the common rotation exactly, even for velocities with no gauge covariance. Thus the joint limit is stationary under the three transverse shifts. Since $\varepsilon c_j$ tends to zero in second norm, the limiting velocity $v$ is invariant under them.

The marginal of the rescaled face colors in this limit is the three-color centered Gaussian lattice curl of [FG78 §1](fixed78.md). Here is why the fixed-window argument also applies to these growing tori. Their laws are translation and gauge invariant. On every fixed embedded box the tree gauge construction of FG78 applies with bounded second moments from TM138. The finite Haar integration by parts of FG78 (1) therefore gives in the limit
$\mathbb E\partial_{dh}\phi=\mathbb E[\phi\,\mathcal F(dh)]$
for a finitely supported real one-form $h$ in any color, where $\mathcal F$ is the full limiting two-form. All varied links and incident faces fit before the limit. Principal logarithms and imaginary parts have the same scaled limit. The cube identity gives $d\mathcal F=0$. For a fixed $n$ the $n$-square second moment is bounded by $C n^2$ in the limit by [LM152i (3)–(4)](motion152i.md) on the straight path with the other direction as time, since $n/\beta\to0$. This rules out a zero-frequency atom. More explicitly, integration by parts gives identity covariance on compact curls against arbitrary finite tests. Closedness puts the covariance in the curl range at each nonzero frequency by the exterior algebra identity for $d$. Hence the covariance is the projection onto curls there. An additional constant mode would cost order $n^4$ for the square. Approximate the projection of a finite test by compact curls in second norm and apply the same identity to its characteristic function, as in FG78. This gives the asserted Gaussian law. This argument uses only fixed-length probes under the **unweighted** Wilson marginal.

Let $k$ denote frequency along axis 1, $q$ the three transverse frequencies and $d_\perp$ the transverse forward coboundary. Write $\omega(q)=\sum_{j\ne1}|e^{iq_j}-1|^2$. The curl field can be realized as $dA$ for independent real Gaussian link potentials per direction and color with spectral density
$$
                      (\omega(q)+2-2\cos k)^{-1}
$$
against normalized four-torus Haar, integrable in dimension four. Indeed the curl covariance is exactly the projection just identified. This marginal is ergodic under transverse shifts alone. Its covariance goes to zero along those shifts by integrability, which implies mixing first for finite Gaussian tests by characteristic functions and then by second-norm approximation. Thus $v$ is independent of the entire limiting curl field. For instance average a bounded function of that field over transverse shifts in the joint expectation against any function of $v$. Its averages converge in second norm to its mean.

Use the commuting transverse translations on second-norm random variables of the joint law. Let $\Pi$ project one-forms onto the divergence-free components at $q\ne0$, setting the zero-frequency multiplier to zero. Explicitly it is $I-D_qD_q^*/\omega(q)$ there, for the column $D_q=(e^{iq_j}-1)_{j\ne1}$. The remaining subspaces are the closure of gradients and the invariant one-forms, by this same pointwise decomposition (truncate away from zero to approximate gradients). Denote the transverse two-forms on planes 0 and 1 by $B_0,B_1$, and define $a_i$ as the unique divergence-free transverse potential with zero invariant component and with curl $B_i$. These variables are functions of the curl field, obtained by the multiplier $d_\perp^*/\omega$ on $B_i$, truncated off zero and passed to second norm. Existence and convergence follow from the Gaussian realization, in which $a_i$ is just the projection of the transverse components of $A$ on plane $i$. In particular
$$
              \Pi F=a_1-a_0,\qquad d_\perp c=2 B_0\times v,\qquad
                         \Pi c=2 a_0\times v .                        \tag{5}
$$
The first identity is $F_j=\mathcal F_{1j}$, with the gradient of the direction-1 potential annihilated. For the second, telescope the scaled covariant differences around a unit transverse square, transporting each term along the preceding edges. The result is $(\operatorname{Ad}_{U_\square}v_z-v_z)/\varepsilon$. In the common frame this tends to $2B_0\times v$. Reversed edges use the negative transported forward value, and path changes of the tight differences vanish. The third identity follows by uniqueness off zero and invariance of $v$.

## 4. Removing the gradient part of the signed term

One must keep the dependence between the selected velocities and the mixed faces. We claim
$$
                   \mathbb E\langle F,v\times c\rangle
                       =\mathbb E\langle\Pi F,v\times\Pi c\rangle,      \tag{6}
$$
with the local inner product summing transverse directions. The mixed field has no invariant component. To treat gradients let $b$ be any bounded continuous vector function of finitely many translates of $v,c$. At the finite root multiply its transported version by a continuous cutoff of $|v_z|$ vanishing near zero. This is measurable using only inactive links and the independent frame, since the transports of $v,c$ stay in the transverse plane. It vanishes at inactive bases. The expectation paired with (3) in the root frame is therefore zero. Taking the limit uses the uniform second moments of $F$. Let the cutoff increase to $1_{\{|v|>0\}}$. By density the limiting divergence is orthogonal to all second-norm functions of the transverse $v,c$ process supported on $|v|>0$. By stationarity $F$ is orthogonal to their gradients. The gradient part of $v\times c$ belongs to this closed gradient space since the process and event are shift invariant as a sigma field and event, and the gradient projection is a limit of shift multipliers there. This proves (6). No independence of $c$ and the curl field has been used.

The signed term in (2) converges to the one in (6). Indeed truncate $F$ using the fourth moments and Cauchy against the bounded second moments of $c$, then use uniform first-moment integrability of $c$. The square term has limit $D\ge\mathbb E|c|^2$ with the direction sum understood. Consequently the limit of $\mathcal Q/V'$ is
$$
 D-\mathbb E|2a_0\times v|^2+
            4\mathbb E\langle a_0\times v,a_1\times v\rangle
       =D-16 I_0\mathbb E|v|^2+16 I_1\mathbb E|v|^2,                 \tag{7}
$$
where
$$
 I_b=\int\frac{\cos(b k)}{\omega(q)+2-2\cos k}
                         \,\frac{dk\,d^3q}{(2\pi)^4}.
$$
Indeed $v\times(a_0\times v)=|v|^2a_0-(v\cdot a_0)v$. In computing the covariance the transverse projection has trace two and the color cross product leaves two directions. The signs in (7) follow from (2) and $a_1-a_0$ in (5). Also $D\ge16 I_0\mathbb E|v|^2$ by (5). We have $0<I_1<I_0$ since pairing $\cos k$ with $-\cos k$ gives a strictly positive integral for each $q\ne0$, and $1-\cos k$ gives the strict upper. Thus (7) controls both $D$ and $\mathbb E|v|^2$, with a positive absolute coefficient. Taking $\gamma<\min(1/4,16 I_1/(1+16I_0))$ contradicts the proposed violation. This proves (4). Replacing the adjacent planes by independent copies would erase exactly the positive term in (7).

## 5. Localize before imposing the initial velocity

There is no support requirement away from $\Lambda$ in (1). Fix $R>2$ independently of $\beta,J$, set $n=\lceil R\sqrt\beta\rceil$, and use a deterministic cutoff $\chi=\cos\theta$, $\zeta=\sin\theta$, $\theta\in[0,\pi/2]$. Take $\theta=0$ on $\Lambda$ at time zero and $\pi/2$ outside its $n$-neighborhood, with Lipschitz constant $C/n$ (use the maximum distance). The enclosing box has volume $O(Mn)$ as $n=o(J)$. From the face differentiation in §2,
$$
     |\mathcal Q(\chi v)+\mathcal Q(\zeta v)-\mathcal Q(v)|
            \le C\beta M/n.                                           \tag{8}
$$
The two diagonal endpoint squares add exactly. Each mixed coefficient, bounded by $C\beta$ before the cutoffs, changes by the factor $\cos(\theta_w-\theta_z)-1$. Only $O(Mn)$ bonds contribute. Hence $\mathcal Q(v)\ge\mathcal Q(\chi v)-C\beta M/n$ by nonnegativity of the complementary score variance.

Apply (4) to $\chi v$. For $b=\lfloor\sqrt\beta\rfloor$ and any spatial start, write $u_t=|\chi v|$ there. Then
$$
   u_0^2\le \frac2b\sum_{t=0}^{b-1}u_t^2
             +2b\sum_{t=0}^{b-1}|u_{t+1}-u_t|^2 .
$$
Each difference is bounded by $\varepsilon$ times the corresponding scaled covariant difference. Summing and taking expectations gives $\mathcal Q(\chi v)\ge c\,p M\sqrt\beta-o_R(M\sqrt\beta)$. Choose $R$ large depending only on $p$ to absorb (8), then send the parameters to their limits.

For the finite entropy use $D_\alpha(\zeta v)\ge0$. The difference $D_\alpha(v)-D_\alpha(\zeta v)$ involves only $O(Mn)$ bonds. Its constant and mean linear terms vanish. The quadratic coefficient is $(\mathcal Q(v)-\mathcal Q(\zeta v))/2$, bounded below using (8) and the localized estimate. The absolute Taylor remainder is at most $C\alpha^3\beta Mn$ because the changes have frozen bounded velocities. For fixed $R$ this is $o(\alpha^2 M\sqrt\beta)$ by $\alpha\beta\to0$. This proves (1).

The result rules out a bounded full score of this form at the indicated scale. It does not price the marginal after integrating links, changes reading their own active variables, or coordinated gauge motions in several directions. It gives no mass estimate by itself.

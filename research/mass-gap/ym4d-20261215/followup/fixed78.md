# FG78. Fixed lattice loops at large coupling with exterior data retained

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the single-path special case of [GX71 (2)](gibbs71.md) and the Wilson Gibbs rule. Compare [BF74 §2](buffer74.md), [DM74](domain74.md) and [CY78](loops78.md). Independent verification open.

We take $\lambda=\sqrt\beta\to\infty$ **first at fixed lattice geometry**, in any stationary infinite four-dimensional SU(2) Wilson Gibbs laws. No rate of convergence in a growing geometry is needed. The exponent in the probability is $\beta$ times the sum of plaquette half traces. All cochains below use one copy per positive orientation and unit spacing. The real coboundary is $d$, its transpose $d^*$, and $P$ on square-summable two-forms projects onto the closure of curls of compactly supported one-forms.

## 1. A finite-window limit

For a finite list of plaquettes use the three-vector principal quaternion logarithms of their holonomies, multiplied by $\lambda$, transported to one root along fixed paths. Their limit is a centered Gaussian field $F$ with independent colors and covariance $P$ per color. A finite loop with oriented spanning two-chain $q$ has scaled log limit $F(q)$ in the same frame. This includes the nonplanar loop of CY78. Singular logarithms at the negative identity can be ignored by the finite Gibbs rule.

Here are the details. By GX71 (2) for a straight path of length $n$ displaced by $n$ in a perpendicular direction, the expected squared chord of the square holonomy times $\lambda^2$ is at most $C n^2$ for every fixed $n$ and all sufficiently large $\lambda$. For $n=1$ this gives tightness and a bounded second moment also for the scaled log, since arc length is at most $\pi/2$ times chord. On any fixed cube use a tree gauge. Every remaining internal link is the holonomy of a fixed circuit conjugated to the root. A finite rectangular grid with its elementary squares filled is simply connected, as edge paths can be reordered by square moves and backtracks erased. Thus each circuit costs a finite sum of plaquette chords by multiplication and conjugation invariance. Every scaled log in this gauge has bounded second moment at fixed geometry.

Take a diagonal subsequential limit for all finite loops in a common frame. Changing finitely many paths to the root changes the transported vectors by $o_P(1)$, since each difference in transports is a fixed loop tending to identity and the vectors are tight. Root changes can leave a common rotation. At either root all the vectors have jointly rotation-invariant law by the local vertex gauges, so compare tests averaged over a common rotation to eliminate even a field-dependent change of frame. This proves stationarity of the limiting field and consistency with each finite tree choice. On bounded scaled coordinates multiplication linearizes with uniform $O(1/\lambda)$ error, hence the limit is closed by taking curls around cubes. Loop logs have the asserted linear form. Fatou gives the square moment bounds on the limit.

For a finitely supported real one-form $h$ with one specified color write $v=dh$. For every bounded smooth test $\phi$ of finitely many scaled faces with bounded first derivatives the limiting identity is
$$
                    E[\partial_v\phi(F)]=E[\phi(F)F(v)].           \tag{1}
$$
To verify it, enclose the supports strictly in a fixed four-box. Take a tree containing a tree of its entire boundary vertex graph using boundary edges, then extend to the interior. By subtracting a gradient vanishing in potential on the boundary we may set $h$ to zero on the tree. Indeed its boundary tree values are already zero, so extend this potential along the remaining branches. This does not change $dh$ and leaves every boundary edge unchanged. Condition on all tree and exterior links, including boundary edges. Gauge by the fixed tree. The remaining interior links have product Haar reference with the ordinary incident Gibbs factors. No varied link is on a boundary face, so all incident plaquettes lie in the box.

Apply left derivatives in the specified color with coefficients $h/\lambda$ on these free links. Use scaled imaginary parts in the test before passing to the limit. In tree coordinates the derivative of each such face tends to $v$ there, bounded since all letters are unitary. The derivative of the negative log weight tends in distribution to $F(v)$ by differentiating the product at links near identity. More explicitly $\lambda^2(1-\operatorname{Re}U_p)=\lambda^2|1-U_p|^2/2$, whose derivative is the inner product of the scaled chord with its derivative. It is bounded in second norm by the elementary face estimate, giving uniform integrability for this passage. Haar integration by parts proves (1). This argument differentiates neither the tree nor a path chosen from the configuration.

The mean is zero by rotation symmetry. Truncate linear tests in (1) and remove the truncation by the limiting second moments. This gives covariance equal to the ordinary inner product when one argument is a compact curl. In Fourier variables the matrix covariance measure $S$ of the stationary field thus satisfies $S\,d(p)=d(p)\,dp$ with normalized Haar $dp$ on the four-torus. Indeed test each shifted basis cochain to identify all Fourier coefficients. Closedness gives $d(p)S=0$ in the next degree. Here $d(p)$ is exterior multiplication by $(e^{ip_i}-1)_i$, with the consistent Fourier convention. Away from zero its kernel in degree two equals the previous image, by contracting with the conjugate vector divided by its squared length. These identities and symmetry give $S=P(p)\,dp$ there, with identity in color, where $P(p)=d(p)d(p)^*/\sum_i|e^{ip_i}-1|^2$. One may construct the covariance measure by the spectral theorem for the commuting spatial and time shifts. An atom at zero in any diagonal entry would give order $n^4$ in the second moment of the corresponding $n$-square sum, contrary to $C n^2$ above. Thus the covariance is $P$ everywhere in this measure sense.

For any finite source $q$, approximate $Pq$ in squared norm by compact curls. Their evaluations tend to $F(q)$ in mean square by this covariance identity, and their inner products with $q$ tend to $\|Pq\|^2$. Apply (1) to $\exp(itF(q))$ along these directions. The characteristic function has derivative $-t\|Pq\|^2$ times itself and value one at zero. This proves the Gaussian assertion for every finite list, with no residual constant color field.

## 2. A variation keeping all exterior links fixed

Let $q$ be one real finite two-chain with $\sigma^2=\|Pq\|^2>0$. Enclose the entire reading, its paths and $q$ strictly in a finite four-box. Choose a fixed one-form $h$ supported strictly inside this box with
$$
                  \langle q,dh\rangle=1,\qquad
                  v=\|dh\|^{-2}\le\sigma^2 .
$$
Let $Y$ be **all** links except those internal to the box. Let $Z_\lambda$ be the scaled logarithm of a simple loop bounding $q$, in the tree frame of §1. More generally allow a finite sum of scaled plaquette logs with weights $q$ in this frame, or transported by fixed internal paths. In the latter case it suffices that the orientation is common up to a single rotation. The conclusions below concern lengths. For every bounded Lipschitz function $f$ of the length, writing $G$ for a three-dimensional standard normal,
$$
 \limsup_{\lambda\to\infty}
  \operatorname{Var}\big(E[f(|Z_\lambda|)\mid Y]\big)
                     \le 3\,\operatorname{Lip}(f)^2 (\sigma^2-v). \tag{2}
$$
For a simple loop there is the stronger information bound, when $\sigma^2-v\le v/8$,
$$
 \boxed{\qquad
    \limsup_{\lambda\to\infty} I(|Z_\lambda|;Y)
                         \le C ((\sigma^2-v)/v)^2 .\qquad}        \tag{3}
$$
The constants for the limiting statements do not depend on how the exterior law was selected. All compactness and density arguments before passing to the limit are at fixed geometry.

Use the same boundary tree and zero the tree values of $h$. Write $u$ for the scaled principal log coordinates of all links in the tree gauge within the box, including boundary coordinates, with zeros on tree links. With $d$ now restricted to internal faces put
$$
   t=\langle du,dh\rangle/\|dh\|^2\in\mathbb R^3,\qquad
   z=u-h t .
$$
Use the three colors separately. Keep fixed the tree data, boundary, exterior and $z$. The vector $t$ has a Lebesgue density along this affine fiber. The Jacobian of the linear decomposition is constant. The other factors in the density are the product of the chart Jacobians $(\sin(|u_e|/\lambda)/(|u_e|/\lambda))^2$ for the free links and the exponential of minus the internal action, with the principal chart constraints. Terms outside the box are constant along the fiber. On $\|z\|\le H,\ |t|\le H$ for any fixed $H>0$ these constraints are immaterial eventually, the Jacobians converge uniformly to one, and the action tends uniformly to
$$
             \tfrac12\|dz\|^2+\tfrac1{2v}|t|^2.
$$
The actual $Z_\lambda$ in this chart converges uniformly with first derivatives in $t$ to $m(z)+t$, $m(z)=\langle q,dz\rangle$, by the finite products and logarithms. A common conjugation can be dropped when measuring lengths. In particular the displayed affine limit holds in the tree frame for a simple loop.

In the unconditioned limit $du$ is $F$ on the internal plaquettes. The tree coordinates themselves are fixed linear functions of these faces in the limit, by the circuit representation. Thus $t$ tends to $N(0,v I_3)$, independent of the limiting $z$. Indeed the covariance of each face with $t$ is $v dh$ in that color, since the curl extended by zero belongs to the range of $P$. Subtracting $dh\,t$ removes this covariance. The tree coordinate recovery is linear also for $z$. Hence $m(z)$ tends to $N(0,(\sigma^2-v)I_3)$.

Condition further on the event $\|z\|\le H,\ |t|\le H$ and give its indicator to the observer. On this event the conditional law of $t$ with the other coordinates fixed tends uniformly to the centered normal restricted to the ball and normalized. Use continuity radii for the limiting event. The complement has probability tending to zero as $H$ increases after the coupling limit. Thus for bounded $f$, conditioning on these extra coordinates bounds the limiting variance from above by the variance of $E_G f(|m+\sqrt v G|)$ with the indicated independent Gaussian mean $m$. This follows by convergence of both first and second moments of the conditional means on the event and boundedness off it. The latter function is Lipschitz in $m$, so comparison with its value at zero proves (2).

## 3. Entropy on a fixed fiber and its complement

For (3) independently rotate $Z_\lambda$ uniformly, obtaining $Z'_\lambda$. Its length is unchanged. For $0<\delta<1/2$ take reference density $\psi_\delta=(1-\delta)\varphi_v+\delta\,c(1+|x|)^{-6}$ on $\mathbb R^3$, with $\varphi_v$ the centered Gaussian density of coordinate variance $v$ and $c$ normalizing. Bound the information by the expected divergence of the conditional density of $Z'_\lambda$ given $Y$ from this reference. Split by the event of §2, using convexity. On the event further condition on the remaining coordinates of §2. On the complement keep only $Y$ and the event status.

For fixed $H$, the good conditional densities converge in $L^1$ uniformly in the bounded coordinates to the rotated translates by $m(z)$ of the truncated Gaussian. Indeed the map on the $t$-ball has derivative uniformly near the identity and is injective by the segment estimate. Its image differs from the translated ball only within a boundary layer tending to zero, by solving for points inside the smaller ball by contraction. Change of variables gives the assertion before averaging rotations. All densities on this event are uniformly bounded with common compact support. Relative entropies against $\psi_\delta$ therefore converge as well, by uniform continuity of $x\log x$ on bounded sets and the positive reference on that compact. The limiting expressions are continuous in $m(z)$. After the coupling limit one may increase $H$ by dominated convergence. For $H\ge1$ the Gaussian truncation normalizer is bounded below, giving a common density bound. The divergence is bounded by $C_{v,\delta}(1+|m|^2)$ by the reference and the bounded truncated second moment. Convergence at fixed $m$ follows also from domination by a constant times the untruncated shifted and rotated density and its Gaussian tails.

Here a rare complement cannot simply be ignored for entropy. Given $Y$ the density of $Z'_\lambda$ is at most an absolute constant for $\lambda\ge1$. Keep all links except a single edge of the simple loop fixed. Its Haar density is proportional to the exponential of a linear functional on the unit three-sphere of norm at most $6\lambda^2$. A cap of radius $1/\lambda$ at a maximizer has mass at least $c\lambda^{-3}$ and loses a bounded amount in the exponent. Consequently the density is at most $C\lambda^3$. Multiplication by the other letters and inversion preserve Haar, and the scaled log chart costs at most $C\lambda^{-3}$. Independent rotation makes the result insensitive to tree choices. Equivalently use the loop based at its original vertex before rotating. Average over the frozen links. If the complement has conditional probability $a(Y)$, its conditional density is thus at most $C/a(Y)$. Its weighted divergence contribution is bounded by
$$
 E[a\log(C/a)]+C_\delta E[\mathbf1_{\rm bad}(1+\log(1+|Z_\lambda|))].
$$
Both terms vanish in the successive limits by the probability bound and the uniform second moment of §1. This is why a polynomial tail was included in the reference.

It remains to bound the average divergence of the uniformly rotated $N(m,v I_3)$ from $\varphi_v$, since $\psi_\delta\ge(1-\delta)\varphi_v$ and $\delta$ can now decrease to zero. Its chi-square divergence is
$$
       E_{U,U'}\exp((Um)\cdot(U'm)/v)-1
          \le \tfrac12(|m|^4/v^2)e^{|m|^2/v}
$$
by completing the Gaussian integral, using independent Haar rotations with zero mean on vectors and the Taylor remainder. For the Gaussian $m$ in §2 with variance at most $v/8$ the expectation is at most $C((\sigma^2-v)/v)^2$. This proves (3). The cancellation uses the length observation. A general colored vector with a known orientation could have a first-order cost.

The fixed-window hypothesis is essential to this argument. It gives no estimate on the coupling required for a prescribed accuracy at increasing lattice size.

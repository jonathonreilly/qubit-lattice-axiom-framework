# WT85. Keeping the singular factor in the weak-coupling pressure

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent review open.

Use the ordinary isotropic SU(2) Wilson torus, definitions of $Z,G,D,\omega,\int$ in [TP65](pressure65.md), $s\ge8$ even, $u,B\ge4$ integers. Put
$$
 S_\beta=\tfrac32\log\beta+\log(1+\log\beta),\qquad
 e(s,\beta)=s^{-1}\log(2s)+\beta^{-1/7}\log(2\beta).
$$
For sufficiently large $\beta$, with absolute errors uniform in all sizes,
$$
 \boxed{\begin{aligned}
 (G_{s,u}-S_\beta)/s^3
   &=6\int-\log(1-e^{-u\omega})+O(u\, e(s,\beta)),\\
 (D_{s,B}-S_\beta)/s^3
   &=6\int\log\coth(B\omega/2)+O(B\, e(s,\beta)).
 \end{aligned}}                                                  \tag{1}
$$
The single copy of $S_\beta$ can be extensive even at fixed period along a joint limit. For example if $\log\beta/s^3\to c$ finite, the uncorrected density acquires $3c/2$. This is compatible with [H17.1](heat17.md). The error is larger in coupling than the spatial-first TP65 bound. The point here is **no lower bound on the rate of spatial growth**, and an entropy estimate for the pinned law.

## 1. Coordinates and comparison

Let $L=\lfloor\beta^{1/7}\rfloor$, $l=\min(s,L)$. For $s\ge L$ partition each spatial direction into $\lfloor s/L\rfloor$ intervals of lengths between $L$ and $2L$ differing by at most one. Otherwise take the single open cube of side $s$. Keep time periodic. Use the TP65 §§1–2 tree and exponential coordinates in each open box at each time. Product Haar on the tree frames, unused spatial links and temporal roots $h_t$ is the base measure before weighting. The unused links are in the transformed frames. Use the same spatial tree at all times, paths from the low corner in coordinate order. Write $V,E$ for vertex and internal spatial edge counts per box.

Recall the scaled spatial variables $x_t$ extended by zero on tree edges by $R$, rooted temporal deviations $v_t$ in $\exp(v_t/\sqrt\beta)h_t$, $O_t=\operatorname{Ad}h_t$, $A$ the spatial gradient, $C$ the curl, $\Pi$ projection off gradients, $q_t=\Pi R x_t$. Set
$$
 M_t=C R x_t,\quad F_t=R x_t+A v_t-O_tR x_{t+1},\qquad
 Q_O=\tfrac12\sum_t(|M_t|^2+|F_t|^2).
$$
Use the conditional Gaussian of density $c_\beta^{Eu}\exp(-Q_O)/J_O$ on all Euclidean coordinates per box, $c_\beta=(2\pi^2\beta^{3/2})^{-1}$. Here the number of three-vectors is $Eu$. The determinant and mode formulas TP65 (4)–(5) apply verbatim with a separate path length $l_i$ in each tensor factor, $p_i=\pi j_i/l_i$, $0\le j_i<l_i$, $n_j=(\#\{i:j_i>0\}-1)_+$ and $\lambda=4\sum_i\sin^2(p_i/2)$. Explicitly,
$$
 \log J_I=Eu\log[c_\beta(2\pi)^{3/2}]
   -\tfrac{3u}2\sum n_j\omega -3\sum_{n_j>0}n_j\log(1-e^{-u\omega}).
$$
For $\Omega=O_0\cdots O_{u-1}$, $\log(J_I/J_O)\ge0$ and for **fixed** $u$
$$
 \log(J_I/J_O)\ge c_u V\|\Omega-I\|_{\rm F}^2.                     \tag{2}
$$
Indeed the determinant ratio for each colour phase $\theta$ contributes half the logarithm of $1+2e^{-u\omega}(1-\cos\theta)/(1-e^{-u\omega})^2$. Use just the positive fraction of modes with all $p_i$ in $[\pi/3,2\pi/3]$.

Let $P$ denote the true law in these coordinates. Under $P$, uniformly in the periods, for each finite $a\ge2$ every internal coordinate has $a$-norm at most $C_a l$. The loop for an edge closed by tree paths is filled by commuting one edge past at most two subsequent runs. For a temporal deviation commute past three runs. Sum at most $6l$ face chords and apply [H17.3](heat17.md), using angle at most $\pi/2$ times chord. Thus the error between the scaled face $\sqrt\beta(U_p-1)$ and its linearization $M$ or $F$ has $a$-norm at most $C_a l^2/\sqrt\beta$ by TP65 (8). In particular both linear faces have uniformly bounded moments. With $H=\beta\sum_p(1-\operatorname{Re}U_p)$ in quaternion notation,
$$
 E_P(\textstyle\sum Q_O-H)\le C s^3 u\, l^2/\sqrt\beta .            \tag{3}
$$
Only the internal faces are needed here.

Our reference $\mathcal Q$ takes the Gaussians independently given roots, with tree frames independent Haar. It remains to specify the density $b$ on the roots and unused links relative to their product Haar. Write
$$
 \mathcal B=\sum_{\rm boxes}\log J_I-\tfrac32 u(3s^3-\sum E)\log\beta+S_\beta .
$$
We prove
$$
 |\log Z_{s,u}-\mathcal B|+
 D_{\rm KL}(P\Vert\mathcal Q)+E_P\sum\log(J_I/J_O)
       \le C s^3 u\, e(s,\beta).                                   \tag{4}
$$
Indeed the last two terms sum to at most $\sum\log J_I-\log Z_{s,u}-E_P\log b$ plus (3), by the exact density ratio and the exponential Haar Jacobian bounded by $c_\beta$ per variable. It suffices to upper bound $-E_P\log b$ and give a matching lower bound on $\log Z$.

## 2. Large boxes in the partition, $s\ge L$

Take $b=1$. The extra terms in $\mathcal B$ cost at most $C s^3 u\log(2\beta)/L$. For the lower trial use TP65 §4. For clarity, in each box take the identity Gaussian, adding half the squared norm of all internal variables incident to a crossing face, counted once each. Linear face covariance is an orthogonal projection. Inverting by the same thin strips gives variance $\le C l$ per scalar coordinate by the squared coefficient sum. The penalty decreases covariance, gives variance at most one for each extracted scalar and costs $O(u l^2\log(2l))$ per box in log determinant by Hadamard. Use the stereographic chart of TP65 §4 with Haar factor $c_\beta(1+|z|^2/(4\beta))^{-3}$ on each variable. Restrict roots and unused links to balls of radius $\beta^{-1}$ at identity. This costs $O(s^3u\log(2\beta)/L)$ in log measure. Each crossing face now costs bounded mean action. Each internal face has mean action error $O(l/\sqrt\beta+\sqrt l/\beta)$ by the fourth moment bound and the small rotation, and the log Jacobian beyond $c_\beta$ costs $O(l/\beta)$ per variable. Jensen applied to the restricted integral against the trial density gives the required lower. These counts use bounded aspect ratio only.

## 3. A single open cube, $s<L$

There are $3s^2u$ spatial wrap links. In each time row take the wrap link on axis $i$ through the origin as $G_{it}$, and put $G_i=G_{i0}$. On that axis the other links are tree identities. Use $H_0=h_0\cdots h_{u-1}$ in place of $h_{u-1}$, leaving the preceding roots Haar. This gives four initial seed variables $G_1,G_2,G_3,H_0$ with unweighted product Haar.

In $b$ first normalize the four-seed density below jointly against product Haar on $(G_1,G_2,G_3,H_0)$. Then use the following normalized wrap kernels, conditional on the roots and the indicated earlier variables. A kernel at $y$ with scale $a$ has density proportional to $\exp[-\beta|w-y|^2/a^2]$ against Haar, with integral before normalization at most $C a^3\beta^{-3/2}$ by radial integration.

* For each $t=1,\ldots,u-1$, use scale $s$ at $h_{t-1}^{-1}G_{i,t-1}h_{t-1}$ for $G_{it}$.
* For each nonaxis wrap in direction $i$ at $t$, use scale $s^2$ at $G_{it}$.
* For $u<L$ weight the four seeds by the normalized density proportional to
$$
  \exp[-\beta\textstyle\sum_{i<j}|\operatorname{Im}G_i
                    \times\operatorname{Im}G_j|^2/(s+u)^4],
       \qquad G_4=H_0 .
$$
For $u\ge L$ leave the seeds Haar.

Under $P$ every exponent costs bounded mean in absolute value. The first comparison uses the $s$ temporal faces along an axis. For the second, the wrap closed along the rooted paths lifts to a path of length $O(s)$ from the origin to its translate by $s$ in direction $i$. Sort the signed coordinate steps by at most $C s^2$ elementary swaps and cancel opposite steps. This compares the based loop to the axis loop, using the same frame at the origin. For the last comparison fill a commutator by an axis rectangle of area at most $(s+u)^2$. The chord of the quaternion commutator is twice the cross magnitude. Use the chord triangle inequality and H17.3 in each case.

The seed integral for $u<L$ is at most $C(s+u)^{12}\beta^{-3}(1+\log\beta)$ by [H17.4](heat17.md) and its integrated version. The other kernels number $3s^2u-3$. Thus
$$
 -E_P\log b\le -\tfrac32(3s^2u-3)\log\beta-3\log\beta
      +\log(1+\log\beta)+O(s^2u\log(2s)+\log(2u))
$$
for $u<L$. For $u\ge L$ the missing seed term costs at most $C\log(2\beta)$, absorbed by $u\,e(s,\beta)$. This establishes the upper comparison. In particular the scale growing with $u$ was used only for **one** integral.

For the lower comparison change frames by constant spatial rotations in successive time rows to put all root links except the last equal to identity and the last equal to $H_0$. This is Haar preserving with the preceding roots retained. The spatial tree identities are preserved. In both cases put $h=\beta^{-1/2}\le s^{-3/2}$.

* When $u<L$ restrict the four seeds in the positive hemisphere to radius $c s^{-3/2}$ in imaginary coordinates and cross magnitudes at most $\beta^{-1/2}$. This has mass at least $c'\beta^{-3}(1+\log\beta)$. In the cylinder proof of H17.4 integrate the first radius from $2\sqrt h$ to $c s^{-3/2}$, the other axial components up to $r/2$ in absolute value and perpendicular radii up to $h/(4r)$. The integral dominates $c'h^6\int dr/r$ and $1/4-3/14>0$. Restrict every other wrap to radius $h$ about $G_i$ in these rotated frames.
* When $u\ge L$ restrict $H_0$ and every wrap to radius $h$ at identity. The extra log cost over the specified benchmark is $O(\log(2\beta))$.

Use the same penalized identity trial on the internal coordinates as in §2. The comparison field with identity interior, constant wraps and one root holonomy has only commutators on seam intersections. They have chord $O(h)$. Each crossing face has bounded mean action because the additional restricted deviations have chord $\le h$ and every incident internal deviation is penalized. For internal mixed faces the last root adds at most $C s^{-3/2}\sqrt s=C/s$ in second norm of the scaled linearization error, by the variance estimate. All other trial estimates hold as before. In the first case the log mass contribution is at least
$$
 -\tfrac32(3s^2u-3)\log\beta-3\log\beta+\log(1+\log\beta)-C s^2u .
$$
Jensen therefore proves the matching lower bound in both cases. This proves (4).

## 4. Subtraction

At fixed $s,\beta$ the partition per time step tends in logarithm to $\log\|T_s\|$ by the positive transfer trace. Divide (4) by $u$ and let $u$ tend to infinity with the **same** boxes. All terms linear in $u$ in $\mathcal B$ cancel on forming $G$, and $S_\beta$ occurs once. For $D$ subtract directly. Replace the remaining weighted mode averages by twice the normalized integral as in TP65 §5. The radial logarithm is integrable, its gradient is bounded by $C/|p|$ uniformly in the period, and charging the coordinate planes and the origin cell costs $O(1/l)$ for these rectangular grids. This proves (1).

In particular if $s,\beta\to\infty$ and $B\to\infty$ with $B^4 e(s,\beta)\to0$, the corrected pressure times $B^3$ tends to $\pi^2/8$ by TP65 §5. None of the errors controls large physical periods at each fixed coupling.

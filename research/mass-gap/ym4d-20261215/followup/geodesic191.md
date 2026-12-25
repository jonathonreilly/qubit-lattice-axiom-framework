# GD191. Geodesic displacements and a nonvanishing raw Wilson current

25 December 2026 UTC. Working argument. [Prior and selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round191.md). This changes the normalization in [RC190](relative190.md). It removes second derivatives and any cost for frozen coordinates, and it treats a cyclic block of related displacements at once. The surviving lower here concerns the raw norm. It does not establish survival under reflection.

## 1. A simultaneous bound

Use the finite ordinary four-dimensional isotropic pure SU(2) Wilson torus, probability Haar, $\beta>0$ times each plaquette half trace in the exponent, even spatial side $s\ge8$, $V=s^3$, period $2j$, $j\ge16$. As in [BC190 §1](bridge190.md), $T$ includes temporal integrations, spatial half weights and division by the actual Perron eigenvalue. Use kernels $K_d=T^d$, $Z_d=\operatorname{Tr} T^d$, pins $x,z$ at $0,j$, density $p=K_j^2/Z_{2j}$ (pointwise square), $a=\lfloor j/4\rfloor$ and
$$
 b=\log{\sqrt{K_{2a}(x,x)K_{2a}(z,z)}\over K_j(x,z)},\qquad H_a=E_p b.
$$
Write $E_{xz}$ for one open arm. Choose some spatial links of each interior row $a<t<j-a$ to move. They can include every translate in one orientation. In a left frame, each has a multiplier $W_e$ with $|W_e|\le1$ on that row. Write $O_{te}=W_e\cdot(u_{+,e}-u_{-,e})$ with the outgoing and incoming step scores **before** temporal integration as in [OL188i §2](link188i.md). Allow the multipliers and choices to depend measurably on the pins. At fixed other coordinates assume $C^1$ dependence on the moving coordinates with
$$
 \|D_{\rm mov}(W_e)_e\|_{2\to2}\le d,\qquad K=1+\beta+d^2
$$
uniformly on every such fiber in every row. The derivative is of the vector of frame coefficients, with the product unit sphere metrics. Dependence on all frozen links can be merely measurable. One can always take $d$ to be the sum of the sup norms of the **moving** link derivatives of one translated formula, by row and column sums. The operator norm itself can be smaller.

For every real array $q$ fixed given both pins, with an absolute $C$,
$$
 \boxed{\quad E_{xz}\exp\sum q_{te}O_{te}\le
           \exp(b+CK\sum q_{te}^2),\qquad
     \sum |E_{xz} O_{te}|^2\le 4 CK b .\quad}                     \tag{1}
$$
The exponential bound on the full ordinary circle holds with $b=0$, arbitrary times and deterministic arrays and formulas without external pins. It implies a raw variance bound $2CK\sum q^2$ by expanding at zero. The second assertion of (1) follows by Jensen and simultaneous quadratic optimization. There is no size restriction on $q$ and no logarithmic loss in the number of entries.

### Small moves

First assume $\|q\|_\infty\le c/(1+d)$ for a small absolute $c$. For each row, with all right sides evaluated on the **original** row, put
$$
              F^\pm(X)_e=X_e\exp(\pm q_e W_e(X)).
$$
Leave the other entries fixed. Conditional on frozen entries, the left-frame derivative factors into orthogonal diagonal blocks of determinant one times
$$
 I+A_\pm,\qquad A_\pm=\operatorname{diag}\big(\pm q_e B(\pm q_eW_e)\big)D_{\rm mov}W,
 \qquad B(h)=\int_0^1\operatorname{Ad}(\exp(th))\,dt .
$$
This follows by differentiating the group product and the exponential. Thus $\|B\|\le1$, $\|B(h)-I\|\le C|h|$, $\|A_\pm\|\le c$, and $\|A_\pm\|_{\rm HS}^2\le 3d^2\sum q_e^2$. Each map is a fiber diffeomorphism. Indeed it is a local diffeomorphism on a compact connected product of 3-spheres, hence a covering of this simply connected product. By fiber integration the square root of the Haar Jacobian times pullback is an isometry on row space. For the two positive Jacobians,
$$
       \tfrac12\log(J_+J_-)\ge -C(d+d^2)\sum q_e^2 .                 \tag{2}
$$
The surviving first traces use only the diagonal blocks times $q_e(B(q_eW_e)-B(-q_eW_e))$ and cost $Cd\sum q_e^2$. Bound the remaining log series by $\sum_{k\ge2}\|A\|_{\rm HS}^2\|A\|^{k-2}/k$ on each side.

Use $F^+$ for each outgoing evaluation, $F^-$ for each incoming one, including their square root Jacobians. The change in log action is at least $\sum q O-C\beta\sum q^2$ by Taylor along these geodesics, bounded second derivatives of each face on its compact domain and bounded incidence. No derivative of the velocity enters. This includes changes at both ends of adjacent steps. After temporal integration each modified step has the form $U T V^*$ for the indicated pullbacks, hence norm at most one. Outer powers $T^a$ are untouched, so Cauchy at the two pins gives at most $e^b K_j(x,z)$ for the integral. On a circle use Schatten Hölder with exponent $2j$ on each step, giving at most $Z_{2j}$. Combine with (2) and divide by the unmodified integral.

### Large moves

For $c/(1+d)< |q_e|\le c_0$ on the nonzero entries, with an absolute $0<c_0<1/4$, replace each evaluation by a uniform draw in the sphere ball of radius $|q_e|$ about $F^\pm(X)_e$. Draw independently for all entries and the two evaluations given the original rows. No invertibility or derivative bound enters this change. If $k$ entries move in a row, its averaging operator has $L^2$ norm at most $C_0^{k/2}$. In fact row masses are one. At fixed unmoved coordinates and output, each possible input is within $2|q_e|$ of that output. Thus the column integral is at most the product of ball volume ratios at radii $2|q_e|,|q_e|$, bounded by $C_0^k$ by the sphere volume formula. Apply Jensen to the square and integrate. This argument still works when each center reads every input.

The two operators together therefore cost at most $k\log C_0$ in the log upper. The lower survives with an additional $C\beta\sum q^2$ loss. Indeed conditional on the original configuration apply Jensen to the exponential of the modified log action. Around the geodesic centers the random tangent increments have zero mean and lengths at most $|q_e|$, so the same bounded second derivatives control the average. Integrate **after** that Jensen step. The resulting extra count cost is absorbed since each moved entry has $(1+d)^2q_e^2>c^2$. Entries exceeding $c_0$ use just $|O|\le2\beta$ and $2\beta|q_e|\le(2/c_0)\beta q_e^2$.

Finally split the array according to these three ranges for $3q$. Apply Hölder with three equal exponents. Each restriction is a coordinate compression of the same derivative, and the common pin cost is paid at most once. This proves (1).

## 2. Rates and a raw lower at the same normalization

Use identical spatial translates of a covariant multiplier at one orientation, with no dependence on the pins, and the $Y,B,w,N$ of [RC190 (2)](relative190.md) but **this** $K$. Conditional independence of the two arms gives
$$
 V\sum_{t=a+1}^{j-a-1}[-E_{2j}O\,\tau_{2t}O]\le C K H_a .
$$
In particular (1) replaces both the raw bound and RC (3). The positive spectral interpolation of RC (2) now gives
$$
 B(2+l)\le C\min(1,N H_a/(Vj))^{l/(j-w-2)}
                       \quad (0<l\le j-w-2).                       \tag{3}
$$
All insertions are on one path, at $0\le t\le w\le j/4$ in $Y$, squared coefficient sum at most one. For inverse spacing $m\to\infty$, $s=mL_{\rm ph}$, $L_{\rm ph}\to\infty$, $j/m\sim C_*\log L_{\rm ph}$, $N=O(m^4)$ and $w=O(m)$, the **unproved** $H_a\le L_{\rm ph}^{\delta+o(1)}$, $0\le\delta<3$, still suffices for a lower energy $(3-\delta)/C_*$ on the limiting span, assuming matched positive-time returns. Take fixed $l/m\to T>0$ first, then let $T$ grow. RC (6) after every wait needs totality together with the identified constant. RC §3's massless shell violates the same cost, and a static label passes it.

Here is an arbitrary-support example at $K=1+\beta$. For links in direction 1 take **any** covariant unit multiplier depending only on spatial directions 2 and 3, for example the normalized imaginary quaternion of a simple transverse loop based at the active frame vertex. The loop can grow. Set the field to zero on the null set of central holonomy, Haar-null by one free loop link and hence Wilson-null. No moved derivative appears. Then for one mark
$$
          c_1\beta\le E_{2j} O^2\le C_1\beta
             \qquad (\beta\ge\beta_0) .                            \tag{4}
$$
For the lower vary just one temporal link $g$ of the outgoing plaquette. Let $P$ be its holonomy in an orientation with the active link traversed positively. Cyclically order the four factors so the active derivative inserts $W$ at the base. Vary $g$ by a unit invariant vector field $D$ that inserts the same $W$ there, by conjugating through the intervening factors, choosing sign and side if $g$ is inverted. Its coefficients depend only on other links. Since the incoming plaquette is unchanged and $W^2=-1$, $D O=-\beta\operatorname{Re}P$ up to an overall choice of sign. Concretely write the outgoing trace as $\operatorname{Re}(A g^{\pm1}B)$ starting at the insertion and vary $g^{\pm1}$ to $A^{-1}e^{tW}A g^{\pm1}$. The operator is divergence-free in $g$. For the full log weight $S$, integration by parts gives $E(DS)^2=-E D^2S\le6\beta$ and $|E O\,DS|=\beta|E\operatorname{Re}P|$. Apply Cauchy and [UT188i (2)](uniform188i.md) which gives $E\operatorname{Re}P\ge1-C/\beta$. The upper follows from (1). All arguments in $g$ allow the measurable multiplier. A constant multiplier in one global color would violate gauge covariance.

This removes a raw normalization obstacle even with unbounded support and no regularity in the other orientations. It does **not** turn a raw lower into a reflected or positive physical time lower. Spatially or temporally local fluctuations can remain at lattice energies of order one and vanish after physical delay. Next test whether the moving derivative allows a collective multiplier with a nonzero separated return and estimate the shared pin cost on that same sequence. Independent verification of the operator and matching steps is open. [Finite diagnostic](geodesic191.py).

# GB241. A forced Wilson bond cost and failure of a common inverse norm

28 December 2026 UTC. Use [PB241 §7](pin241.md) with the normalized stationary open Wilson SU(2) path, $s$ even and at least eight, $\beta\ge4$ and the same isotropic action, probability Haar, spatial half weights and temporal gauge. Keep $f,g,q,e,R,c_i,V,S,Q,N,A,J$ from there. Thus $f$ is a real centered invariant eigenunit with $0<r=e^{-E}<1$, $g=L_\pi^{-1}f$ and $v=\nabla g$ has squared norm $q$. Expectations use the actual Perron factors.

## 1. Cross term forced by tangency and gauge symmetry

Put $C=r/(1-r^2)$, $\rho=(1+38/(35\beta))^{-1/2}$. Then
$$
 b=E[e(X,Y)e(Y,X)]
   =C-\beta E[v(X)\cdot v(Y)]\ \ge\ C-\beta\rho q .              \tag{1}
$$
Indeed the joint gradient adjoint on $v(X)$ is
$$
 f(X)-z(X,Y)\cdot v(X)
   =\frac{f(X)-r f(Y)}{1-r^2}-e(X,Y),
$$
where $z$ is the transition score. Pair with the reversed adjoint and integrate by parts in $X$. The derivative of the other row's score contributes $-\beta E[v(X)\cdot v(Y)]$ by tangency. On expanding the right sides the linear terms pair to $-C$ and mixed terms vanish by conditional centering. This proves the identity.

Fix one edge. In its contribution average over gauge rotations $g_1,g_2$ at the tail and head of $X$ only. Freeze representatives $X,Y$ and tilt the two Haar variables by the temporal crossing. Inserting the rotations before weighting leaves the product of the invariant one-end factors unchanged. The normalizer of the tilt weights the representatives. Both edge-vector lengths are unchanged. For nonzero lengths put $u=v_e(X)/|v_e(X)|$, $w=v_e(Y)/|v_e(Y)|$ before rotating. By equivariance the normalized pairing is $F=\langle g_1u g_2^{-1},w\rangle$. Zero lengths give zero contribution. The quaternion $a=X_e u^{-1}$ is imaginary by tangency.

Choose an orthonormal imaginary basis $j$ starting with $a$. Take the Haar divergence-free derivative $D_j$ along
$$
 (g_1\exp(tj/2),\ g_2\exp(-t u^{-1}j u/2)).
$$
All parameters are frozen at the representatives. The rotating unit vector becomes $g_1\exp(tj)u g_2^{-1}$, hence $D_j^2 F=-F$ and $\sum(D_j F)^2=1-F^2$. Let $p$ be the normalized density of the two rotations. Then
$$
 E_p(D_j\log p)^2=-E_p D_j^2\log p\le \beta l_j,\qquad
                (l_j)=(7/2,5/2,5/2).
$$
Ten other incident links each contribute at most $\beta/4$ by half speed. On the chosen edge between the outer rotations the variable is $\exp(tj/2)a\exp(tj/2)u$. Its second derivative $(-a+j a j)u/2$ is $-X_e$ for $j=a$ and zero for either perpendicular direction. No spatial contribution enters. By integration by parts $E_pF=E_p[(D_j F)D_j\log p]$. Cauchy gives
$1-(E_pF)^2\ge\sum E_p(D_jF)^2\ge (E_pF)^2\sum_j1/(\beta l_j)$.
Multiply the resulting bound by the lengths, integrate, sum over edges and use Cauchy and stationarity. This proves (1). The different edge averages need no independence.

## 2. An unavoidable remainder

Use $\beta\asymp\log m$, $N=1+\lfloor m/\sqrt\beta\rfloor$, $0<E\le1/m$. Suppose the proposed upper $J\le(2\beta-1/100)^{-1}$ holds for this eigenunit. The one-row part of PB241 (9) and Cauchy give
$$
 q V^2/S\le q\sum c_i^2/w_i\le VJ,\qquad
 \frac{\beta q}{C}
 \le \frac{1+(\cosh E-1)Q/S}{1-1/(200\beta)}
 \le 1+\frac{0.105+o(1)}{\beta},
$$
using $\sum c_i=V$, PB241 (3) and $Q/S=(N^2+1)/5$. Thus (1) gives $b\ge(19/35-0.105+o(1))C/\beta\ge 2C/(5\beta)$ eventually. Since $E e^2\ge b$ and different bond summands of $R$ are orthogonal by PB241 §7,
$$
 \|R\|^2\ \ge\ b\sum_{i=0}^{N-1}(c_i+c_{i+1})^2
 \ \ge\ 4 b V^2/N\ \ge\ VN^2/(10\beta).                       \tag{2}
$$
Indeed $c_0=c_N=0$ and $C V\ge(1-o(1))S/2$ with $S=N(N^2-1)/6$. The estimates are uniform over the band of individual eigenunits and all allowed sides. The premise is used to bound $q$. Equivalently either that row bound already fails or the bond remainder is this large. The flat Gaussian control of PB241 has zero remainder. Its coordinate gradients can point in a common direction without the two gauge rotations.

## 3. Why the inverse needs the actual source

Let $\Pi$ project onto common-gauge invariant path functions orthogonal to every single-row reading. We have $R=\Pi R$. Yet
$$
                  \|\Pi A^{-1}\Pi\|\ge c/(\beta N) .             \tag{3}
$$
On the first bond $(x,y)$ orient the six links at one vertex outwards and put $D_j$ for rotation by $\exp(tj)$ at that vertex on $x$ alone, in a fixed unit imaginary basis. Put $S_0=\sum x_e\cdot y_e$, $L=(D_j S_0)_j$ there. For the stationary pair density $p$,
$$
 B=-p^{-1}\sum D_j^2 p=3\beta S_0-\beta^2|L|^2 .
$$
The same formula holds rotating $y$ alone by common gauge symmetry. Thus $B$ is invariant under simultaneous gauges, centered given either row by integration, and orthogonal to every row by the Markov property.

Uniformly in side, $E S_0\to6$ as $\beta\to\infty$. Indeed the unprojected kernel of [PB239 §2](bridge239.md) with $n=3s^3$ links has top $\lambda\ge e^{-Cn}\beta^{-3n/2}$ by a normalized indicator trial with each link in a radius $\beta^{-1/2}$ cap about identity. Stationarity cancels the two Perron logarithms in the mean log transition density against Haar. Hence $-\log\lambda$ is the expected bond action including both spatial halves plus a nonnegative mean relative entropy. By spatial symmetry each temporal face has expected action $O(\log(2\beta))$, proving the claim.

Integration gives $E[B S_0]=3 E S_0$, $E|L|^2=3 E S_0/\beta$. Write $h=|\sum x_e\bar y_e|$ on those outgoing edges. It is unchanged by the one-vertex rotation, so $E[B h]=0$. On averaging that rotation at fixed representative, $S_0=h u$ with $u$ the first coordinate on the unit three-sphere tilted by $\exp(\beta h u)$. For $h>0$, $\beta(h-S_0)$ has a gamma law of shape $3/2$ and rate one reweighted by the decreasing factor $(2-v/(\beta h))_+^{1/2}$ at argument $v$. Its second moment is at most $15/4$ by opposite monotonicity. At $h=0$ the difference vanishes. Thus $\|B\|\ge c\beta$ by pairing with $S_0-h$. The ordinary gradients of $S_0,L$ are bounded on these twelve links. Consequently $E|\nabla B|^2\le C(\beta^2+\beta^4 E|L|^2)\le C\beta^3$. Only rows 0 and 1 are involved, of weights at most $N$. Cauchy on $A^{1/2}B,A^{-1/2}B$ proves (3).

It follows that replacing the last term in PB241 (9) by $\|\Pi A^{-1}\Pi\|\|R\|^2$ cannot establish the proposed upper for any such eigenunit at sufficiently large $m$. Indeed that would imply its premise, but (2)–(3) make the replacement at least $cVN/\beta^2$, exceeding the entire allowance. This rules out the common cost even after imposing single-row orthogonality. It says nothing against a smaller cost specific to the time profile and bond score.

**Decision.** Retain the source inside the inverse. PB241 (2) requires $\langle R,A^{-1}R\rangle/\|R\|^2\le (5+o(1))/N^2$ even before charging the row. Test its low spectral projection with the actual coefficients vanishing at the ends. The witness here exploits the endpoint weights. Under independent replication the example can live on one path, so changing the number of copies does not remove the obstruction. Neither a Wilson gap, simple unselected vacuum, interacting construction nor general group claim is established. [Finite diagnostics](bond241.py) test signs, quaternion tangency and thresholds. This uses the simultaneous probe comparison discussed in [BC241 §5](cut241.md) by applying all three tests at the same conditional rotations. No arithmetic result is a premise. Same-lineage working argument.

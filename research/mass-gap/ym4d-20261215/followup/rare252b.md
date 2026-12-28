# RA252b. A growing physical waiting interval and a normalization threshold

28 December 2026 UTC. Same-family working argument on [RA252 §§1–4](rare252.md). Use its unselected pure Wilson law with the same Perron normalization, stationary time then space at each cutoff, $\beta\asymp\log m$ and fixed positive $\tau,b_j$. The conclusion below is **before** taking the energy-measure limit. Use traceless four-cell rows at any such coupling, with
$$
       1\le k=o(\log\beta/\log\log\beta),\qquad
       ww^t=I_k,\qquad \max_p|w_{\cdot p}|\le\beta^{-\delta}
$$
for fixed $\delta>0$ on the actual face span. As in RA252, the reading $g(W)$ is centered and has raw second norm at most one, with arbitrary processing. Put $D=\beta^{1/k}$, $\tau_m=d_0/m$, $b_{j,m}=d_j/m$ and let $\mu_m$ be its actual reflected energy measure.

## 1. Estimate

For a fixed $a>0$ sufficiently small depending on $\delta$ and the pressure and covariance constants, with $J=\lfloor D^a\rfloor$,
$$
 \int_{[0,1/\tau_m]}\min(E^{-4},J^4)\,d\mu_m(E)\le C,\qquad
 \|R^{\lceil sm\rceil} Vg\|^2\le C(1+s)^{-4}
                  \quad(0\le s\le J).                            \tag{1}
$$
Constants can depend on the fixed physical box. For fixed $k$ the interval extends to a power of $\beta$. The origin is included with weight $J^4$. This permits a limited form of normalization **after** a wait. For any integers $l_m\ge0$ with $p_m=\|R^{l_m}Vg\|^2$ and $J^4 p_m\to\infty$, the normalized vector $R^{l_m}Vg/\sqrt{p_m}$ has vanishing squared projection through energy $C_0/J$ for each fixed $C_0$. In particular its exact static fraction vanishes. The estimate does not cover arbitrary decaying denominators or every shrinking energy window.

## 2. Quantitative comparison between ends

Set $\eta=\min(1/400,\delta/2)$ and $L=\beta^{\eta/4}$. In the unweighted law the joint total variation error from $N(0,\Sigma)$ times the exterior law is $O(\beta^{-\eta})$. Indeed use [CC247 (1), (3)](critic247.md) with cube side $\lfloor\beta^{1/10}\rfloor$, smoothing $\beta^{-1}$ and [CC248 §2](crit248.md)'s trace excess $O(k\beta^{-1/180})$. The eigenvalues of $\Sigma$ are between fixed $c,C>0$. These are the inputs of [AT251 §3](alt251.md) with the whole distant exterior. The same choices work for every translated or reflected grid mark. Thus RA252 §3's centered clipping error per separated pair is $O(\beta^{-\eta/4})$. The tail event $A=\{|g|>L\}$ has ordinary probability at most $\beta^{-\eta/2}$.

Use nonnegative row ends $f,h$ of second norms at most one as in RA252 §2, and the **subprobability** $d\lambda=f(X_{L'})h(X_{R'})d\mathbb P$ with mass $Z\le1$. All comparisons first use large finite sides as there. We prove for some $\alpha>0$ independent of $k$,
$$
                         \lambda(W\in A)\le C D^{-\alpha}.       \tag{2}
$$
Here $A$ is regarded as a set of outputs. On the ball $|y|\le r\sqrt{\log\beta}$ take fixed $r>0$ with $r^2/(2c)\le\eta/16$. The comparison normal has density at least $\beta^{-\eta/8}$ there eventually, by the determinant bound and $k=o(\log\beta)$. Consequently the Lebesgue measure of $A$ inside this ball is $O(\beta^{-3\eta/8})$.

For a real unit vector $v$, AT251 (2) bounds $\int\exp(t v^tW)d\lambda$ by $\exp(C_1 t^2)$ in the spatial upper limit, uniformly at $t=O(\sqrt{\log\beta})$ since $\|v^tw\|_\infty\le\beta^{-\delta}$. Take $C_1\ge1$. Cover the unit sphere by a half-net of at most $5^k$ points using disjoint quarter-balls. A vector outside the ball has projection at least $r\sqrt{\log\beta}/2$ on one of these directions. With $t=r\sqrt{\log\beta}/(4C_1)$ the outside mass is at most $5^k\beta^{-r^2/(16C_1)}\le\beta^{-a_0}$ eventually, $a_0=r^2/(32C_1)$. Only finitely many directions and fixed parameters are needed at each cutoff before taking the spatial upper limit.

For smoothing apply [CC249 (8)](crit249.md) to the probability
$$
                      Q=(\mathbb P+\lambda)/(1+Z).
$$
The sum avoids any loss when $Z$ is very small. Every required interior Gibbs conditional is unchanged. The bound on exponential face moments follows by [LL247 (2)](local247.md) in each summand separately, uniformly in the two end functions. As in RA252 §2, the singular count and integration by parts of CC249 use exactly these local inputs. The active neighborhoods fit strictly between the endpoints. Take $\theta=\eta/16$, singular cutoff $D^{-\theta/2}$ and smoothing width $D^{-\theta}$, using $\epsilon=1/2$ in CC249. The cutoff lies between $\beta^{-1/4}$ and $1/2$ eventually. The variation cost is at most
$$
 C(kD^{-5\theta/4}+\sqrt k D^{-5\theta/8})\le C D^{-\theta/2}
$$
since $\log k=o(\log D)$. The smoothed density is at most $D^{k\theta}=\beta^\theta$. Apply this bound to the part of $A$ inside the ball, using $\lambda\le2Q$. Combined with the outside estimate this proves (2) for $\alpha=\min(a_0,\theta/2)$. All constants survive the spatial limit as in RA252. This calculation controls two completely different ends even on slabs of fixed physical thickness.

## 3. Growing grids

Use $n=\lfloor D^{\alpha/10}\rfloor$ and $N=n^4$ labels on either of the two grids of RA252. There is an elementary alternative to the largest-value cutoff there. In each realization sort the distinct occupied coordinate values on each axis. Occupied means some $v_z>0$ there. Two occupied labels are neighbors if their positions on each of these four sorted lists differ by at most one. This relation is symmetric, includes equality and gives at most $3^4=81$ neighbors per label. In $(\sum v_z)^2$ the ordered neighbor pairs contribute at most $81\sum v_z^2$ by $2ab\le a^2+b^2$. Every other nonzero product has an occupied label strictly between the two in some axis. Sum over all possible witnesses, orientations and endpoints and apply (2) to the witness between the two exterior readings. Hence
$$
 E_{\rm law}(\sum v_z)^2\le81N+C N^3D^{-\alpha}\le C N .
$$
The argument counts pairs of arbitrary sizes and incurs no inverse power of the ordinary tail probability. Apply Cauchy between the two grids as in RA252. On $1\le r\le n/2$, $\|x\|_\infty\le n/2$ the triangular count per label is at least $1/16$. The total clipping error after division by $N$ is $O(N\beta^{-\eta/4})=o(1)$. Thus
$$
  \sum_{1\le r\le n/2,\ \|x\|_\infty\le n/2}
       |\langle Vg,R^{r d_0} U_{dx}Vg\rangle|\le C .              \tag{3}
$$
Use $a=\alpha/20$ in (1). For $1\le r\le J$ choose Fejér orders $K_j=1+\lfloor r\tau_m/(2 b_{j,m})\rfloor$. All their frequencies fit in (3) for large $m$. For $E\le1/(r\tau_m)$ the exact lattice cone gives $m|q_j|\le2E$ for large $m$ uniformly. Indeed $|\sin(q_j/2)|\le\sinh(E/(2m))$ on principal angles and $E$ is bounded. When $K_j\ge2$, $K_jd_j |q_j|\le2$. Use the finite kernel bound of RA252 §4. It gives
$$
                  \sum_{r=1}^J r^3 \mu_m([0,1/(r\tau_m)])\le C .
$$
Summing cubes up to $\min(J,1/(\tau_m E))$ proves the first part of (1). On $E\le1/J$ the mass is $O(J^{-4})$. Between $1/J$ and $1/\tau_m$ use $e^{-2sE}\le C s^{-4} E^{-4}$ for $s\ge1$. Higher energies cost $e^{-2s/\tau_m}$, and for $s\le1$ use contraction. This proves the waiting estimate, including rounding. The claim after normalization follows by dividing the original band bound $C\max(1,C_0^4)J^{-4}$ by $p_m$.

## 4. Adverse controls

A single sector with energy $J^{-2}$ and weight $J^{-4}$ passes both inequalities in (1). After normalizing that sector alone it lies entirely below $1/J$. Pairing it with weight $1-J^{-4}$ at energy one, then waiting $\lceil 4m\log J\rceil$, gives the same failure at order $p_m\asymp J^{-4}$ even from a raw unit of total reflected mass one. Conversely weight $J^{-3}$ at energy $J^{-2}$ fails the truncated moment. These are tests of (1), without any claim about realization by Wilson observables. The gapped and gapless spectra in RA252 both satisfy an untruncated fourth moment. No positive edge follows.

[Finite checks](rare252b.py) use nonconsecutive occupied coordinates, an omitted-axis failure, the true finite cone inequality and a near-threshold normalization. Main and open PR searches for “Wilson polynomial waiting rare” returned no matching material. Source comparisons in RA252 apply. Same-family only. Next estimate a sole surviving pair relative to its marginal or prove a lower on an actual physical denominator strong enough for (1). A total interacting match, simple unselected vacuum and physical loss on all directions remain open.

## 5. A condition on a putative scalar match and relativistic controls

Here is a separate consequence of [RA252 (2)](rare252.md) for a specified match. Suppose one of its limiting measures has a positive contribution of Källén–Lehmann form
$$
 d\rho(s)\,\frac{|a(E,p)|^2\,d^3p}{2E(2\pi)^3},\qquad
 E=\sqrt{s+|p|^2},\qquad s\ge0,
$$
pushed to energy. This formula and any regularity of $a$ are extra premises on the proposed match. If $a$ is continuous and nonzero at the origin, then for some $s_0>0$
$$
                    \rho(\{0\})=0,\qquad
                    \int_{(0,s_0]}s^{-1}d\rho(s)<\infty .          \tag{4}
$$
Indeed for sufficiently small $s>0$ restrict to $|p|\le\sqrt s$. The fourth inverse moment costs at least $c s^{3/2}s^{-5/2}$ there. At $s=0$ the radial integral costs $c\int_0^\epsilon r^{-3}dr$. Even when $a(0,0)=0$, a massless atom is excluded if $a(r,r\omega)=r A(\omega)+o(r)$ uniformly on a solid angle of positive measure where $|A|$ is bounded below. The radial cost is then logarithmically divergent. This argument requires visibility at the origin. A gapless sector with vanishing matrix element can pass.

For a relativistic control set $\tau=b_j=1$, $M_l=2^{-l}$, $l\ge1$. Take a sum of free scalar covariances with masses $M_l$ and weights $M_l^3$. For one mass use the Euclidean kernel
$$
 C_M(y)=\int_0^\infty (4\pi u)^{-2}
                  e^{-M^2u-|y|^2/(4u)}\,du .
$$
It is nonnegative and integrates to $M^{-2}$. Fourier transformation gives $(M^2+|p|^2+p_0^2)^{-1}$ by the Gaussian integral, so this is a positive covariance. Inverting in $p_0$ gives $e^{-E|t|}/(2E)$ by the decaying fundamental solution of $-\partial_t^2+E^2$. In particular the reflected covariance is positive by factoring the exponent on the two half-lines. The sum converges in first norm. Gaussian reflection positivity for the generated polynomial readings also follows by Wick ordering on each half, since the remaining cross pairings are symmetric tensor powers of this positive form.

Choose smooth nonnegative $f$ supported in the interior of the unit four-cube with integral one, $B=\|f\|_\infty$. Smear with $f/\sqrt B$. The raw variance is at most $\sum_l M_l=1$ by integrating in the second argument with $f\le B$. Its reflected translated pairings are nonnegative. In their sum over $r\ge1,x\in\mathbb Z^3$, for fixed $(t,z)$ in the first cube, the arguments $(r+t+t',x+z-z')$ as $(t',z')$ varies over the second cube range over disjoint translated unit cubes up to null boundaries. The same integration bounds the **whole sum** by one. The limiting form factor $a(E,p)=\int f(t,z)e^{-Et+ip\cdot z}\,dt\,dz/\sqrt B$ is nonzero at the origin. Equation (4) holds since $\sum M_l^3/M_l^2=1$. The fourth moment is finite as well, by scaling $p=M_l u$ in the integral with $|a|\le1/\sqrt B$ and using integrability of $(1+|u|^2)^{-5/2}$ in three dimensions. There is positive weight at arbitrarily low energies. Keeping just the first mass gives a positive edge. In the Gaussian polynomial completions the constant is the only invariant in both cases, since all positive Wick degrees propagate with sums of strictly positive energies and finite polynomial spans generate the completion. These are continuum controls on the inferred bounds. They do not supply the Wilson limit, its interaction or the required matched observables.

For the scalar comparison see Michael Dütsch and Karl-Henning Rehren, [Generalized Free Fields and the AdS–CFT Correspondence](https://www.esi.ac.at/preprints/esi1208.pdf), (1.1) and (2.8)–(2.11). Their mass-shell decomposition gives the two-point function as a positive superposition, with squared weight in their continuous realization. The discrete masses here use the directly integrated Euclidean kernels above. No field identification or statement about the Wilson vacuum is taken from this comparison. Main and open PR searches for “Wilson Kallen Lehmann scalar inverse moment” gave no hits.
